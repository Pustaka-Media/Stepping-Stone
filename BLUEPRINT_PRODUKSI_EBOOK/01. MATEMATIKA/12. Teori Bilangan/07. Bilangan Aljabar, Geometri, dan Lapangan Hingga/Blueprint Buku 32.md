<h1>Teori Bilangan atas Polinomial dan Lapangan Hingga</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 07. Bilangan Aljabar, Geometri, dan Lapangan Hingga | Berkas: Blueprint Buku 32.md | Level: Sarjana Awal / Olimpiade Lanjut | Struktur: 18 Bab, 92 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan penguasaan aritmetika gelanggang polinomial F[x] atas lapangan hingga, algoritma Euclid dan identitas Bézout, kongruensi dan CRT polinomial (termasuk interpolasi Lagrange), uji ketakteruraian serta rumus Möbius I_q(n), konstruksi eksplisit lapangan hingga F_{p^n} = F_p[x]/(f(x)) (F₄, F₈, F₉, F₁₆), hingga aplikasi LFSR, CRC, MOLS, dan kajian kasus faktorisasi di F₂[x].</p>

<p><strong>Batas Cakupan:</strong> Berfokus pada teori bilangan polinomial satu variabel dan konstruksi lapangan hingga berukuran kecil hingga menengah. Teori kriptografi kunci publik lanjut (ECC/AES), teori pengkodean BCH penuh, serta geometri bilangan (Minkowski) diserahkan ke Buku 33 dan cabang Ilmu Komputer.</p>

<h2>Daftar Bab Buku 32</h2>
<ol>
  <li>Bab 1: Gagasan aritmetika polinomial (5 subbab)</li>
  <li>Bab 2: FPB polinomial (6 subbab)</li>
  <li>Bab 3: Kongruensi polinomial (5 subbab)</li>
  <li>Bab 4: Polinom tak teruraikan (5 subbab)</li>
  <li>Bab 5: Faktorisasi tunggal polinomial (5 subbab)</li>
  <li>Bab 6: Gagasan lapangan hingga (5 subbab)</li>
  <li>Bab 7: Lapangan hingga modulo prima (5 subbab)</li>
  <li>Bab 8: Membangun lapangan hingga dari polinom (6 subbab)</li>
  <li>Bab 9: Teorema sisa cina untuk polinomial (5 subbab)</li>
  <li>Bab 10: Tafsiran akar polinom pada lapangan hingga (5 subbab)</li>
  <li>Bab 11: Tabel polinom dan keteruraian (5 subbab)</li>
  <li>Bab 12: Kesalahan umum aritmetika polinomial (5 subbab)</li>
  <li>Bab 13: Latihan pembagian polinom (5 subbab)</li>
  <li>Bab 14: Latihan faktorisasi polinom (5 subbab)</li>
  <li>Bab 15: Soal cerita membangun lapangan kecil (5 subbab)</li>
  <li>Bab 16: Menaksir banyak elemen lapangan (5 subbab)</li>
  <li>Bab 17: Polinomial dan bilangan bulat (5 subbab)</li>
  <li>Bab 18: Kajian kasus faktorisasi polinom modulo dua (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan aritmetika polinomial</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi gelanggang polinomial K[x] atas lapangan K, derajat, algoritma pembagian Euclid, dan paralel langsung dengan bilangan bulat Z.</p>
  <details>
  <summary><h3>A. Gelanggang polinomial F[x] atas lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan F[x], koefisien, derajat polinomial, serta operasi tambah dan kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan F[x], koefisien, derajat polinomial, serta operasi tambah dan kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi F[x] dengan F berupa Q, R, atau Z_p</li>
    <li>Polinomial monik dan polinomial nol (deg 0 = −∞)</li>
    <li>Aturan derajat: deg(fg) = deg(f) + deg(g)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lapangan F, F[x] adalah daerah integral sehingga deg(fg) = deg(f) + deg(g) untuk f, g ≠ 0 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis f(x) = Σ a_i x^i dan g(x) = Σ b_j x^j. 2. Pastikan reduksi koefisien selalu dilakukan di F. 3. Periksa koefisien tertinggi tidak nol saat menentukan derajat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₅[x], (2x² + 3x + 1) + (3x² + 4x + 2) = 2x + 3 (suku x² hilang karena 2+3 ≡ 0 mod 5) sehingga derajat turun menjadi 1. Latihan: hitung hasil kali (2x + 1)(x² + 2) di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial multivariabel F[x, y] tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan bagi FPB polinomial di Bab 2 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan deg(f + g) = max(deg f, deg g) tanpa mewaspadai pembatalan suku tertinggi.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma pembagian polinomial (Euclid)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan eksistensi dan keunikan hasil bagi q(x) dan sisa r(x) dengan deg(r) < deg(g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan eksistensi dan keunikan hasil bagi q(x) dan sisa r(x) dengan deg(r) < deg(g).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan f(x) = q(x)g(x) + r(x)</li>
    <li>Syarat mutlak koefisien tertinggi g(x) terbalikkan di F</li>
    <li>Peran derajat sebagai pengganti nilai mutlak di Z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika F lapangan dan g(x) ≠ 0 di F[x], terdapat tepat satu pasang q(x), r(x) ∈ F[x] sehingga f = qg + r dengan r = 0 atau deg(r) < deg(g) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi suku tertinggi f dengan suku tertinggi g (memakai invers di F). 2. Kalikan dan kurangkan. 3. Ulangi hingga derajat sisa < deg(g).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₃[x], bagi x³ + 2x + 1 dengan x + 1: q(x) = x² + 2x, r(x) = 1 (cek: (x²+2x)(x+1)+1 = x³+3x²+2x+1 ≡ x³+2x+1 mod 3). Latihan: bagi x⁴ + 1 dengan x² + x + 1 di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagian pada gelanggang koefisien non-lapangan (seperti Z[x]) dibahas singkat di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menjadi mesin utama FPB di Bab 2 dan reduksi kongruensi di Bab 3 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi koefisien negatif ke {0, 1, ..., p−1} saat melakukan pengurangan di F_p[x].</p>
  </details>
  <details>
  <summary><h3>C. Teorema sisa dan teorema faktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan f(a) = r saat f(x) dibagi (x − a), serta a akar f ⇔ (x − a) | f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kesetaraan f(a) = r saat f(x) dibagi (x − a), serta a akar f ⇔ (x − a) | f.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi f(a) sebagai sisa bagi oleh x − a</li>
    <li>Batas jumlah akar: polinomial berderajat n punya paling banyak n akar di F</li>
    <li>Perbedaan akar di F vs di perluasan lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x) ∈ F[x] dan a ∈ F, f(a) = 0 jika dan hanya jika (x − a) | f(x) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi f(a) di F. 2. Jika f(a) = 0, bagi f dengan (x − a) memakai skema Horner. 3. Ulangi pada hasil bagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₇[x], f(x) = x² + 1 memiliki f(0)=1, f(1)=2, f(2)=5, f(3)=3, f(4)=3, f(5)=5, f(6)=2 — tanpa akar di F₇. Di F₅[x], x² + 1 = (x − 2)(x − 3). Latihan: cari seluruh akar x³ − x di F₅[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan teorema dasar aljabar di F_p.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat pengujian ketakteruraian derajat 2 dan 3 di Bab 4 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira polinomial berderajat 2 tanpa akar berarti selalu punya faktor lain (hanya derajat ≤ 3 yang pasti tak teruraikan bila tanpa akar).</p>
  </details>
  <details>
  <summary><h3>D. Polinomial monik dan unit dalam F[x]</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bahwa unit di F[x] tepat adalah konstanta tak nol F× = F \ {0}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahwa unit di F[x] tepat adalah konstanta tak nol F× = F \ {0}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi unit polinomial: deg(u) = 0</li>
    <li>Normalisasi polinomial ke bentuk monik</li>
    <li>Peran konstanta sebagai analog tanda ±1 di Z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup unit F[x]× tepat sama dengan F×; setiap polinomial tak nol berasosiasi dengan tepat satu polinomial monik (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lihat koefisien tertinggi a_n ≠ 0. 2. Kalikan f(x) dengan a_n⁻¹ di F. 3. Hasilnya adalah polinomial monik unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₅[x], invers dari 3 adalah 2 (karena 3·2 = 6 ≡ 1 mod 5). Bentuk monik dari 3x² + 2x + 4 adalah 2(3x² + 2x + 4) = x² + 4x + 3. Latihan: ubah 4x³ + x + 2 menjadi monik di F₇[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas unit gelanggang deret pangkat formal F[[x]].</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan FPB polinomial bersifat tunggal di Bab 2 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan dengan invers a_n⁻¹ saat menormalisasi FPB di F_p[x].</p>
  </details>
  <details>
  <summary><h3>E. Analogi langsung Z ↔ F[x] sebagai panduan belajar</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh konsep teori bilangan bulat ke versi polinomialnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan seluruh konsep teori bilangan bulat ke versi polinomialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan prima ↔ polinomial monik tak teruraikan</li>
    <li>Nilai mutlak |n| ↔ derajat deg(f)</li>
    <li>Z/(m) ↔ F[x]/(m(x))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baik Z maupun F[x] adalah daerah Euclidean, sehingga seluruh sifat keterbagian, FPB, dan kongruensi terbawa langsung (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setiap teorema tentang bilangan bulat, ganti pembagi oleh polinomial monik. 2. Ganti syarat 0 ≤ r < |b| oleh deg(r) < deg(g). 3. Periksa karakter khusus F (seperti karakteristik p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Teorema Fermat kecil a^{p−1} ≡ 1 (mod p) memiliki analog untuk polinomial tak teruraikan f(x) berderajat n atas F_q: x^{q^n} − x ≡ 0 (mod f(x)) dan g(x)^{q^n − 1} ≡ 1 (mod f(x)) untuk gcd(g, f) = 1. Latihan: sebutkan analog polinomial dari gcd(a, b) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat unik karakteristik p (seperti (f + g)^p = f^p + g^p) tidak memiliki padanan di Z.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kerangka pikir menyeluruh untuk Bab 2–10 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat orde total (<) pada polinomial padahal hanya derajatnya yang dapat dibandingkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: FPB polinomial</h2></summary>
<p><strong>Catatan:</strong> Menghitung FPB dan KPK polinomial dengan algoritma Euclid beserta identitas Bézout untuk mencari invers modulo polinomial.</p>
  <details>
  <summary><h3>A. Definisi FPB polinomial monik dan keunikannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat d(x) monik, d | f, d | g, serta setiap pembagi sekutu h memenuhi h | d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat d(x) monik, d | f, d | g, serta setiap pembagi sekutu h memenuhi h | d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi gcd(f, g) yang dinormalisasi monik</li>
    <li>Konsep dua polinomial saling prima: gcd(f, g) = 1</li>
    <li>Keunikan mutlak berkat sifat monik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FPB dari f, g ∈ F[x] (tidak keduanya nol) adalah satu-satunya polinomial monik berderajat terbesar yang membagi keduanya (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pembagi sekutu bernilai monik. 2. Pastikan derajatnya maksimal. 3. Jika hanya konstanta tak nol yang membagi keduanya, gcd(f, g) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], gcd(x² + 1, x + 1) = x + 1 karena x² + 1 = (x + 1)². Latihan: tentukan gcd(x³ − 1, x² − 1) di Q[x].</p>
  <h4>Batas Cakupan</h4>
  <p>FPB untuk polinomial dengan dua variabel tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung mendasari perhitungan di Bab 3 dan Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis gcd(f, g) = 2x + 2 di F₅[x] tanpa menormalisasinya menjadi x + 1.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Euclid berulang di F[x]</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pembagian berurutan r_{k−1} = q_k r_k + r_{k+1} hingga sisa nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan pembagian berurutan r_{k−1} = q_k r_k + r_{k+1} hingga sisa nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan derajat ketat pada tiap langkah</li>
    <li>Jaminan terminasi dalam ≤ deg(g) + 1 langkah</li>
    <li>Normalisasi sisa tak nol terakhir ke monik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>r_k yang dinormalisasi monik adalah gcd(f, g) saat r_{k+1} = 0 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi f dengan g. 2. Ganti (f, g) ← (g, r). 3. Ulangi hingga r = 0. 4. Normalisasi g terakhir menjadi monik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], gcd(x⁴ + x + 1, x³ + 1): x⁴+x+1 = x(x³+1) + 1. Sisa 1 membagi x³+1 habis, sehingga gcd = 1. Latihan: hitung gcd(x⁴ + x³ + 1, x³ + x + 1) di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji algoritma subresultant untuk optimasi ukuran koefisien di Q[x].</p>
  <h4>Keterkaitan</h4>
  <p>Membuka algoritma Euclid diperluas pada subbab C (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti sebelum sisa mencapai nol atau lupa melakukan reduksi modulo p di tengah langkah.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma Euclid diperluas dan identitas Bézout</h3></summary>
  <p><strong>Catatan:</strong> Mencari pasangan polinomial u(x), v(x) ∈ F[x] sehingga u(x)f(x) + v(x)g(x) = gcd(f, g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari pasangan polinomial u(x), v(x) ∈ F[x] sehingga u(x)f(x) + v(x)g(x) = gcd(f, g).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel/substitusi mundur langkah Euclid</li>
    <li>Syarat derajat deg(u) < deg(g) dan deg(v) < deg(f)</li>
    <li>Kegunaan utama: menghitung invers f(x)⁻¹ mod g(x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f, g ∈ F[x], terdapat u, v ∈ F[x] sehingga uf + vg = gcd(f, g) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan Euclid biasa sambil mencatat hasil bagi q_k. 2. Substitusi mundur untuk menyatakan sisa terakhir sebagai kombinasi linier f dan g. 3. Normalisasi bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], dari x³ + x + 1 = x(x² + 1) + 1 diperoleh 1 = 1·(x³ + x + 1) + x·(x² + 1), sehingga invers (x² + 1) mod (x³ + x + 1) adalah x! Cek: x(x²+1) = x³+x ≡ 1. Latihan: cari invers x + 1 mod (x³ + x + 1) di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan pecahan kontinu polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Vital untuk membangun invers elemen di lapangan hingga F_{q^n} pada Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti tanda minus menjadi plus saat bekerja di karakteristik 2 (F₂[x]).</p>
  </details>
  <details>
  <summary><h3>D. KPK polinomial dan hubungan gcd·lcm</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan lcm(f, g) monik dan membuktikan gcd(f, g)·lcm(f, g) = f·g untuk f, g monik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan lcm(f, g) monik dan membuktikan gcd(f, g)·lcm(f, g) = f·g untuk f, g monik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi lcm(f, g) monik</li>
    <li>Peran lcm pada modulus sistem kongruensi</li>
    <li>Pengecekan derajat: deg(gcd) + deg(lcm) = deg(f) + deg(g)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f, g monik di F[x], berlaku gcd(f, g) · lcm(f, g) = f · g (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(f, g). 2. Bagi hasil kali f·g dengan d. 3. Normalisasi menjadi monik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], untuk f = x² + 1 = (x+1)² dan g = x³ + 1 = (x+1)(x²+x+1): gcd = x+1, maka lcm = (x+1)²(x²+x+1) = x⁴ + x³ + x + 1. Latihan: hitung lcm(x² − 1, x³ − 1) di Q[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk dua polinomial (perluasan ke k polinomial lewat rekursi).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 9 (Teorema Sisa Cina polinomial) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan tiga polinomial langsung dan mengklaim hasilnya lcm padahal ada faktor berulang.</p>
  </details>
  <details>
  <summary><h3>E. Lema Euclid dan uji saling prima cepat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika gcd(f, g) = 1 dan f | gh, maka f | h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika gcd(f, g) = 1 dan f | gh, maka f | h.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan langsung dari identitas Bézout uf + vg = 1</li>
    <li>Akibat: p tak teruraikan | gh ⇒ p | g atau p | h</li>
    <li>Uji cepat gcd(f, f') untuk akar berulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(f, g) = 1 dan f | gh, maka f | h; polinomial f bebas kuadrat di F[x] ⇔ gcd(f, f') = 1 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan uf + vg = 1 dengan h: ufh + vgh = h. 2. Karena f | ufh dan f | vgh, maka f | h. 3. Untuk akar berulang, hitung turunan formal f'(x) lalu cari gcd(f, f').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], f(x) = x⁴ + 1 memiliki turunan f'(x) = 4x³ = 0! Ini menunjukkan adanya akar berulang: x⁴ + 1 = (x + 1)⁴. Latihan: periksa apakah x³ + x + 1 bebas kuadrat di F₂[x] menggunakan turunan formal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji separabilitas ekstensi tak sempurna.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke Bab 5 (faktorisasi tunggal) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira turunan formal f'(x) = 0 berarti polinomial f konstan di karakteristik p.</p>
  </details>
  <details>
  <summary><h3>F. Contoh verifikasi penuh Euclid atas F₃[x]</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan seluruh tabel pembagian dan substitusi mundur pada F₃[x] agar pembaca bebas kesalahan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperagakan seluruh tabel pembagian dan substitusi mundur pada F₃[x] agar pembaca bebas kesalahan tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua langkah pembagian berurutan di F₃[x]</li>
    <li>Konstruksi kombinasi linier u, v langkah demi langkah</li>
    <li>Uji perkalian ulang uf + vg = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam F₃[x], setiap pengurangan a − b langsung ditulis sebagai a + 2b (mod 3) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat f dan g. 2. Bagi berurutan sampai sisa 1. 3. Substitusi mundur dan langsung reduksi mod 3 setiap suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f = x³ + 2x + 1 dan g = x² + 1 di F₃[x]: f = x·g + (x + 1); lalu g = (x + 2)(x + 1) + 2. Normalisasi sisa 2 dengan inversnya (2) memberi gcd = 1 dan invers g mod f. Latihan: selesaikan substitusi mundurnya untuk menemukan invers (x² + 1) mod (x³ + 2x + 1) di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu contoh terpandu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2 subbab C (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sisa −1 alih-alih 2 di F₃[x].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kongruensi polinomial</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan kongruensi modulo polinomial m(x), gelanggang kuosien F[x]/(m(x)), kelas residu, dan aritmetika elemen invers.</p>
  <details>
  <summary><h3>A. Definisi kongruensi f(x) ≡ g(x) (mod m(x))</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kongruensi polinomial sebagai m(x) | (f(x) − g(x)) beserta sifat refleksif, simetris, dan transitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kongruensi polinomial sebagai m(x) | (f(x) − g(x)) beserta sifat refleksif, simetris, dan transitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi f ≡ g (mod m)</li>
    <li>Sifat penjumlahan dan perkalian</li>
    <li>Perwakilan unik berderajat < deg(m)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f(x) ≡ g(x) (mod m(x)) jika dan hanya jika f(x) dan g(x) memberikan sisa yang sama saat dibagi m(x) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangkan f − g. 2. Bagi dengan m(x). 3. Jika sisa 0, keduanya kongruen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x] mod (x³ + x + 1): x³ ≡ x + 1, sehingga x⁴ ≡ x² + x dan x⁵ ≡ x² + x + 1. Latihan: reduksi x⁶ + x³ + 1 modulo (x³ + x + 1) di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ideal tak utama.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi langsung Bab 8 (konstruksi lapangan hingga) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan tanda minus di F₂[x] atau lupa mereduksi derajat ≥ deg(m).</p>
  </details>
  <details>
  <summary><h3>B. Gelanggang kuosien F[x]/(m(x)) dan banyak elemennya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran |F_q[x]/(m(x))| = q^n untuk deg(m) = n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ukuran |F_q[x]/(m(x))| = q^n untuk deg(m) = n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar lengkap residu berderajat < n</li>
    <li>Ukuran tepat q^n elemen</li>
    <li>Pembedaan kapan kuosien menjadi lapangan vs hanya gelanggang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika m(x) ∈ F_q[x] berderajat n ≥ 1, maka |F_q[x]/(m(x))| = qⁿ (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan ukuran lapangan dasar q. 2. Tentukan derajat modulus n. 3. Setiap elemen unik adalah c₀ + c₁x + ... + c_{n−1}x^{n−1} dengan c_i ∈ F_q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk F₂[x]/(x³ + x + 1), ada tepat 2³ = 8 elemen: {0, 1, x, x+1, x², x²+1, x²+x, x²+x+1}. Latihan: hitung banyak elemen F₃[x]/(x² + 1) dan daftarkan seluruh elemennya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk modulus m(x) berderajat ≥ 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi struktur inti Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira F_q[x]/(m(x)) selalu menjadi lapangan meski m(x) dapat difaktorkan.</p>
  </details>
  <details>
  <summary><h3>C. Pembagi nol saat m(x) dapat teruraikan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan munculnya elemen tak nol a, b dengan ab ≡ 0 (mod m) ketika m(x) komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperlihatkan munculnya elemen tak nol a, b dengan ab ≡ 0 (mod m) ketika m(x) komposit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh (x+1)(x+1) ≡ 0 mod (x²+1) di F₂[x]</li>
    <li>Syarat ab ≡ 0 dengan a, b ≢ 0</li>
    <li>Kriteria tak ada pembagi nol ⇔ m(x) tak teruraikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelanggang F[x]/(m(x)) merupakan daerah integral (sekaligus lapangan) jika dan hanya jika m(x) tak teruraikan di F[x] (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan m = g·h dengan deg(g), deg(h) ≥ 1. 2. Maka g ≢ 0 dan h ≢ 0, tetapi g·h ≡ 0 (mod m). 3. Simpulkan m harus tak teruraikan agar bebas pembagi nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x]/(x² + 1): (x + 1)² = x² + 1 ≡ 0, sehingga x + 1 adalah pembagi nol. Latihan: temukan dua pembagi nol tak nol di F₃[x]/(x² − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori struktur gelanggang Artinian di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan syarat wajib Bab 4 sebelum membangun lapangan di Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari invers dari x + 1 modulo (x² + 1) di F₂[x].</p>
  </details>
  <details>
  <summary><h3>D. Invers modulo polinomial dan pencoretan aman</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa f(x) punya invers mod m(x) jika dan hanya jika gcd(f, m) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa f(x) punya invers mod m(x) jika dan hanya jika gcd(f, m) = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat terbalikkan gcd(f, m) = 1</li>
    <li>Pencarian invers lewat Euclid diperluas Bab 2.C</li>
    <li>Aturan pencoretan af ≡ ag ⇒ f ≡ g saat gcd(a, m) = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas residu f(x) + (m) merupakan unit di F[x]/(m) jika dan hanya jika gcd(f, m) = 1 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gcd(f, m) dengan Euclid. 2. Jika 1, gunakan substitusi mundur untuk uf + vm = 1. 3. Ambil u mod m sebagai invers f⁻¹.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x]/(x³ + x + 1): untuk menghitung (x² + x)⁻¹, perhatikan bahwa x² + x ≡ x⁴ sehingga inversnya adalah x³ ≡ x + 1. Cek: (x² + x)(x + 1) = x³ + x ≡ 1 (mod x³ + x + 1). Latihan: cari invers x² modulo x³ + x + 1 di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pada kelas residu koprima terhadap modulus.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai di Bab 8 dan Bab 9 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor bersama f(x) dari kedua ruas kongruensi ketika gcd(f, m) ≠ 1.</p>
  </details>
  <details>
  <summary><h3>E. Pangkat cepat polinomial (square-and-multiply)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung f(x)^k mod m(x) secara efisien dengan binerisasi eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung f(x)^k mod m(x) secara efisien dengan binerisasi eksponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengkuadratan berulang modulo m(x)</li>
    <li>Penghematan luar biasa di karakteristik p (Frobenius: (Σ c_i x^i)^p = Σ c_i x^{ip})</li>
    <li>Aplikasi pada uji ketakteruraian Rabin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di F_q[x]/(m), perpangkatan f^k dapat dihitung dalam O(log k) perkalian polinomial (Lidl &amp; Niederreiter, 2008, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis k dalam biner. 2. Mulai dari acc = 1, base = f. 3. Tiap bit biner, kuadratkan base mod m; bila bit = 1, kalikan acc dengan base mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x]/(x⁴ + x + 1), hitung x¹⁵ mod (x⁴ + x + 1): x⁴ ≡ x+1, x⁷ ≡ x³+x+1, dan x⁸ ≡ x²+1. Diperoleh x¹⁵ = x⁸·x⁷ ≡ (x²+1)(x³+x+1) = x⁵+x²+x+1 ≡ (x²+x)+x²+x+1 = 1. Latihan: hitung x⁹ mod (x⁴ + x + 1) di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi FFT/Karatsuba tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menguji ketakteruraian dan membangun elemen primitif di Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil kali sementara ke derajat < deg(m) sehingga polinomial membengkak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Polinom tak teruraikan</h2></summary>
<p><strong>Catatan:</strong> Mengkaji definisi, uji ketakteruraian untuk derajat rendah dan umum, serta rumus cacah polinomial monik tak teruraikan atas F_q.</p>
  <details>
  <summary><h3>A. Definisi polinomial tak teruraikan dan reduksibilitas</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan polinomial f berderajat ≥ 1 yang tidak dapat ditulis sebagai g·h dengan 1 ≤ deg(g), deg(h) < deg(f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan polinomial f berderajat ≥ 1 yang tidak dapat ditulis sebagai g·h dengan 1 ≤ deg(g), deg(h) < deg(f).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua polinomial linear ax + b pasti tak teruraikan</li>
    <li>Ketergantungan mutlak pada lapangan dasar F</li>
    <li>Contoh x² + 1: tak teruraikan di R, teruraikan di C dan F₂</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial f ∈ F[x] (deg f ≥ 1) disebut tak teruraikan atas F jika setiap faktorisasi f = gh di F[x] mengharuskan deg(g) = 0 atau deg(h) = 0 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebutkan selalu lapangan dasar F. 2. Pastikan deg(f) ≥ 1. 3. Periksa kemungkinan pemecahan menjadi faktor berderajat lebih kecil di F.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>x² + 1 tak teruraikan di R[x] dan F₃[x], tetapi teruraikan di F₂[x] = (x + 1)² dan di F₅[x] = (x − 2)(x − 3). Latihan: uji status x² + 2 di F₃[x], F₅[x], dan F₇[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji kriteria Eisenstein di Z[x] secara rinci (disinggung di Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak konstruksi F_{q^n} pada Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan sebuah polinomial "tak teruraikan" tanpa menyebutkan lapangan dasarnya.</p>
  </details>
  <details>
  <summary><h3>B. Uji cepat untuk derajat 2 dan 3: ketiadaan akar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa polinomial berderajat 2 atau 3 tak teruraikan di F[x] jika dan hanya jika tidak memiliki akar di F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa polinomial berderajat 2 atau 3 tak teruraikan di F[x] jika dan hanya jika tidak memiliki akar di F.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan: salah satu faktor dalam g·h pasti berderajat 1</li>
    <li>Pengecekan langsung untuk seluruh elemen F_q kecil</li>
    <li>Peringatan: gagal untuk derajat ≥ 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f ∈ F[x] dengan deg(f) ∈ {2, 3}, f tak teruraikan atas F ⇔ f(a) ≠ 0 untuk setiap a ∈ F (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi f(a) untuk seluruh a ∈ F_q. 2. Bila tidak ada yang bernilai 0, simpulkan f tak teruraikan. 3. Bila deg(f) ≥ 4, wajib uji pembagian oleh polinomial tak teruraikan berderajat ≤ ⌊deg(f)/2⌋.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], derajat 3: evaluasi f(0) dan f(1). Hanya x³ + x + 1 dan x³ + x² + 1 yang keduanya bernilai 1 ≠ 0, jadi tepat ada 2 polinomial derajat 3 tak teruraikan di F₂[x]. Latihan: daftarkan semua polinomial monik kuadrat tak teruraikan di F₃[x] (harus ada 3 buah).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya cukup untuk derajat 2 dan 3.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 11 dan 18 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira x⁴ + x² + 1 di F₂[x] tak teruraikan hanya karena f(0)=f(1)=1 (faktanya x⁴+x²+1 = (x²+x+1)²!).</p>
  </details>
  <details>
  <summary><h3>C. Uji derajat 4 dengan pembagian oleh faktor kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memeriksa polinomial kuartik tanpa akar di F_q dengan menguji seluruh faktor kuadrat tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara memeriksa polinomial kuartik tanpa akar di F_q dengan menguji seluruh faktor kuadrat tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cukup cek faktor linear dan faktor kuadrat tak teruraikan</li>
    <li>Contoh pada F₂[x]: hanya perlu membagi dengan x² + x + 1</li>
    <li>Daftar tepat 3 kuartik tak teruraikan di F₂[x]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial derajat 4 tanpa akar di F_q tak teruraikan ⇔ tidak habis dibagi satu pun polinomial monik kuadrat tak teruraikan atas F_q (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tidak ada akar di F_q. 2. Kumpulkan seluruh kuadrat monik tak teruraikan di F_q. 3. Cek pembagian f oleh masing-masing kuadrat tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], satu-satunya kuadrat tak teruraikan adalah x² + x + 1, dan kuadratnya adalah x⁴ + x² + 1. Maka dari 4 kuartik tanpa akar (suku konstan 1 dan banyak suku ganjil), tersisa 3 yang tak teruraikan: x⁴ + x + 1, x⁴ + x³ + 1, dan x⁴ + x³ + x² + x + 1! Latihan: verifikasi bahwa x⁴ + x² + 1 = (x² + x + 1)² di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk derajat besar digunakan algoritma Berlekamp/Cantor–Zassenhaus.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ketelitian uji di Bab 14 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa polinomial derajat 4 bisa terpecah menjadi dua kuadrat tak teruraikan (2 + 2).</p>
  </details>
  <details>
  <summary><h3>D. Rumus cacah polinomial monik tak teruraikan I_q(n) (Möbius)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tepat banyaknya polinomial monik tak teruraikan berderajat n atas F_q menggunakan inversi Möbius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tepat banyaknya polinomial monik tak teruraikan berderajat n atas F_q menggunakan inversi Möbius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas x^{q^n} − x = hasil kali semua polinomial monik tak teruraikan berderajat d | n</li>
    <li>Rumus I_q(n) = (1/n) Σ_{d|n} μ(n/d) q^d</li>
    <li>Perhitungan untuk F₂ (n=1..6) dan F₃ (n=2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak polinomial monik tak teruraikan berderajat n atas F_q adalah I_q(n) = (1/n) Σ_{d|n} μ(n/d) q^d ≥ 1 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh pembagi positif d dari n. 2. Hitung μ(n/d) dan q^d. 3. Jumlahkan dan bagi dengan n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂: I₂(3) = (2³ − 2¹)/3 = 2; I₂(4) = (2⁴ − 2²)/4 = 3; I₂(5) = (2⁵ − 2¹)/5 = 6; I₂(6) = (2⁶ − 2³ − 2² + 2¹)/6 = 54/6 = 9. Latihan: hitung I₃(2), I₃(3), dan I₅(2).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh inversi Möbius merujuk ke Buku 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan bahwa lapangan hingga F_{q^n} selalu ada untuk setiap n ≥ 1 (Bab 6 &amp; 8) (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif μ(p) = −1 atau salah memasukkan suku d = 1 pada I_q(p).</p>
  </details>
  <details>
  <summary><h3>E. Polinomial primitif dan keterkaitannya dengan tak teruraikan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan polinomial tak teruraikan biasa dari polinomial primitif (yang akarnya membangkitkan seluruh grup F_{q^n}×).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan polinomial tak teruraikan biasa dari polinomial primitif (yang akarnya membangkitkan seluruh grup F_{q^n}×).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat orde akar α tepat sama dengan q^n − 1</li>
    <li>Contoh di F₂[x]: x⁴ + x + 1 primitif (orde 15), x⁴ + x³ + x² + x + 1 tak teruraikan tetapi berorde 5 (bukan primitif)</li>
    <li>Cacah polinomial primitif = φ(q^n − 1)/n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap polinomial primitif pasti tak teruraikan, namun tidak setiap polinomial tak teruraikan bersifat primitif (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan f(x) tak teruraikan berderajat n. 2. Cek apakah x^d ≢ 1 (mod f) untuk setiap pembagi sejati d | (q^n − 1). 3. Bila ya, f primitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], f(x) = x⁴ + x³ + x² + x + 1 membagi x⁵ − 1 = (x−1)f(x), sehingga orde akarnya adalah 5 (bukan 15), jadi tidak primitif! Sebaliknya x⁴ + x + 1 berorde 15 (primitif). Latihan: uji apakah x³ + x + 1 primitif di F₂[x] (orde harus 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma LFSR penuh dibahas pada cabang Ilmu Komputer/Kriptografi.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung mendasari elemen primitif lapangan hingga di Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua polinomial tak teruraikan otomatis menghasilkan pembangkit x untuk seluruh elemen tak nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Faktorisasi tunggal polinomial</h2></summary>
<p><strong>Catatan:</strong> Membuktikan Teorema Faktorisasi Tunggal di F[x], termasuk langkah penguraian sistematis atas F_p.</p>
  <details>
  <summary><h3>A. Teorema Faktorisasi Tunggal di F[x]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap f(x) ∈ F[x] berderajat ≥ 1 tepat dapat ditulis sebagai c·p₁(x)^{e₁}···p_k(x)^{e_k} dengan p_i monik tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap f(x) ∈ F[x] berderajat ≥ 1 tepat dapat ditulis sebagai c·p₁(x)^{e₁}···p_k(x)^{e_k} dengan p_i monik tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksistensi dengan induksi kuat atas derajat deg(f)</li>
    <li>Keunikan dengan Lema Euclid Bab 2.E</li>
    <li>Peran konstanta pengali c ∈ F×</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lapangan F, gelanggang F[x] adalah daerah faktorisasi tunggal (UFD) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Keluarkan koefisien tertinggi c. 2. Pecah f menjadi faktor berderajat lebih kecil hingga semua tak teruraikan. 3. Kumpulkan faktor sama menjadi pangkat p_i^{e_i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₅[x]: 2x³ + 3x = 2x(x² + 4) = 2x(x − 1)(x − 4). Latihan: faktorkan secara lengkap 3x³ − 3x di F₅[x] dan verifikasi perkalian kembalinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup Z[x] yang bukan daerah Euclidean (meski tetap UFD).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian fondasi polinomial Bab 1–5 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor konstanta pengali c di depan ketika f(x) tidak monik.</p>
  </details>
  <details>
  <summary><h3>B. Faktorisasi bebas kuadrat (square-free factorization)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan faktor berulang menggunakan gcd(f, f') sebelum memfaktorkan lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan faktor berulang menggunakan gcd(f, f') sebelum memfaktorkan lebih lanjut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi faktor ganda lewat gcd(f, f')</li>
    <li>Keunikan karakteristik p: turunan p(x)^p = 0</li>
    <li>Pengambilan akar ke-p di F_p dengan pemetaan koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(f, f') = 1, maka f bebas kuadrat di F[x] (Lidl &amp; Niederreiter, 2008, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung f'(x) di F_p[x]. 2. Hitung g = gcd(f, f'). 3. Bagi f dengan g jika deg(g) ≥ 1; jika f' = 0 di F_p, f adalah pangkat ke-p dari sebuah polinomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], f(x) = x⁶ + x⁴ + x² + 1 memiliki f'(x) = 0; ambil pangkat 1/2 dari eksponen: f = (x³ + x² + x + 1)² = ((x + 1)³)² = (x + 1)⁶! Latihan: jalankan reduksi bebas kuadrat untuk x⁵ + x⁴ + x + 1 di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan algoritma Yun penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat Bab 14 dan 18 (Lidl &amp; Niederreiter, 2008, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f'(x) = 0 mustahil terjadi untuk polinomial berderajat ≥ 1.</p>
  </details>
  <details>
  <summary><h3>C. Faktorisasi x^{p^n} − x ke seluruh tak teruraikan berderajat d | n</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa x^{q} − x atas F_q tepat adalah hasil kali semua polinomial monik linear (x − a), dan perumumannya x^{q^n} − x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa x^{q} − x atas F_q tepat adalah hasil kali semua polinomial monik linear (x − a), dan perumumannya x^{q^n} − x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada F₂: x⁴ − x = x(x+1)(x²+x+1)</li>
    <li>Pada F₂: x⁸ − x = x(x+1)(x³+x+1)(x³+x²+1)</li>
    <li>Syarat p | x^{q^n} − x ⇔ deg(p) | n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x^{q^n} − x ∈ F_q[x] tepat sama dengan hasil kali semua polinomial monik tak teruraikan atas F_q berderajat d yang membagi n (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh pembagi d | n. 2. Kalikan semua polinomial monik tak teruraikan berderajat d. 3. Periksa total derajat = Σ d·I_q(d) = q^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₃[x], x⁹ − x = x(x−1)(x+1)(x²+1)(x²+x+2)(x²+2x+2); cek derajat: 1+1+1+2+2+2 = 9! Latihan: tuliskan faktorisasi lengkap x¹⁶ − x di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk karakteristik prima p / pangkat prima q.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tuntas asal rumus Möbius Bab 4.D (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan polinomial berderajat 2 ke dalam faktorisasi x⁸ − x (salah karena 2 ∤ 3).</p>
  </details>
  <details>
  <summary><h3>D. Algoritma faktorisasi derajat berbeda (distinct-degree)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan faktor-faktor f(x) berdasarkan derajatnya menggunakan gcd(f, x^{q^k} − x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan faktor-faktor f(x) berdasarkan derajatnya menggunakan gcd(f, x^{q^k} − x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan gcd(f_k, x^{q^k} − x mod f_k) untuk k = 1, 2, ...</li>
    <li>Pengeluaran faktor berderajat sama dalam satu produk g_k</li>
    <li>Kriteria berhenti bila deg(f_k) < 2k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap ke-k menghasilkan g_k = gcd(f_k, x^{q^k} − x), yaitu produk semua faktor tak teruraikan berderajat tepat k dari f (Lidl &amp; Niederreiter, 2008, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan f bebas kuadrat. 2. Untuk k = 1, 2, ..., hitung h = x^{q^k} − x mod f. 3. Ambil g_k = gcd(f, h) dan perbarui f ← f/g_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Faktorkan f = x⁵ + x⁴ + 1 di F₂[x]: k=1 → gcd(f, x²+x)=1; k=2 → gcd(f, x⁴+x) = x²+x+1! Bagi f oleh x²+x+1 → x³+x+1 (tak teruraikan). Latihan: jalankan algoritma ini pada x⁵ + x³ + 1 di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemisahan faktor berderajat sama (equal-degree) diringkas sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Metode komputasi utama di atas F_p[x] (Lidl &amp; Niederreiter, 2008, Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan langkah k = 2 tanpa terlebih dahulu membagi keluar faktor linear hasil k = 1.</p>
  </details>
  <details>
  <summary><h3>E. Pengecekan hasil faktorisasi melalui evaluasi dan jumlah derajat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist cepat memvalidasi hasil faktorisasi tanpa rawan salah tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun checklist cepat memvalidasi hasil faktorisasi tanpa rawan salah tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah derajat faktor harus sama dengan deg(f)</li>
    <li>Hasil kali koefisien tertinggi = koefisien tertinggi f</li>
    <li>Evaluasi di 1–2 titik acak F_q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua polinomial yang sama atas F_q harus identik koefisien demi koefisien (bukan sekadar bernilai sama sebagai fungsi!) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek Σ e_i deg(p_i) = deg(f). 2. Cek suku konstanta: Π p_i(0)^{e_i} = f(0). 3. Kalikan kembali seluruh faktor secara penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Catatan penting: di F₂[x], f(x) = x² dan g(x) = x memiliki nilai sama di 0 dan 1, tetapi f ≠ g sebagai polinomial! Latihan: periksa apakah (x+1)(x²+1) sama dengan x³ + x² + x + 1 di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perkalian penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju Bab 6 (Lapangan Hingga) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan f = g di F_p[x] hanya karena f(a) = g(a) untuk semua a ∈ F_p.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Gagasan lapangan hingga</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan aksioma lapangan hingga, karakteristik prima p, syarat mutlak ukuran |F| = p^n, dan sifat siklik grup perkalian F×.</p>
  <details>
  <summary><h3>A. Aksioma lapangan hingga dan karakteristik prima p</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa karakteristik setiap lapangan hingga pasti merupakan bilangan prima p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa karakteristik setiap lapangan hingga pasti merupakan bilangan prima p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi karakteristik char(F) = n terkecil dengan n·1 = 0</li>
    <li>Bukti char(F) ≠ 0 (pigeonhole principle)</li>
    <li>Bukti char(F) prima (tidak ada pembagi nol)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap lapangan hingga F memiliki karakteristik prima p dan memuat salinan unik F_p sebagai sublapangan primanya (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pandang 1, 1+1, 1+1+1, ...; karena F hingga, pasti ada m > k sehingga m·1 = k·1 ⇒ (m−k)·1 = 0. 2. Ambil p terkecil positif. 3. Jika p = ab, maka (a·1)(b·1) = 0, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada F₈ (konstruksi Bab 8), meski memiliki 8 elemen, karakteristiknya adalah 2 (setiap elemen x memenuhi x + x = 0), BUKAN 8! Latihan: sebutkan karakteristik dari F₉, F₂₅, dan F₂₇.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lapangan tak hingga berkarakteristik p seperti F_p(t).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan Bab 7 dan Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karakteristik F₈ adalah 8 atau Z₈ adalah lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Teorema ukuran lapangan hingga: |F| = p^n</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap lapangan hingga merupakan ruang vektor berdimensi hingga n atas F_p sehingga kardinalitasnya tepat p^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap lapangan hingga merupakan ruang vektor berdimensi hingga n atas F_p sehingga kardinalitasnya tepat p^n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur F sebagai ruang vektor atas sublapangan prima F_p</li>
    <li>Pemilihan basis {v₁, ..., v_n}</li>
    <li>Jumlah kombinasi linier = p^n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kardinalitas setiap lapangan hingga selalu berbentuk pⁿ untuk suatu prima p dan bilangan asli n ≥ 1 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan karakteristik p. 2. Pandang F sebagai ruang vektor atas F_p berdimensi n. 3. Setiap elemen unik adalah Σ c_i v_i dengan c_i ∈ F_p, memberi pⁿ elemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ukuran yang mungkin ≤ 20 adalah 2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19. Ukuran 6, 10, 12, 14, 15, 18, 20 TIDAK mungkin menjadi lapangan! Latihan: manakah di antara {21, 23, 24, 25, 27, 28, 32} yang dapat menjadi ukuran lapangan hingga?</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti eksistensi dan ketunggalan hingga isomorfisme diselesaikan pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penaksiran Bab 16 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membangun lapangan beranggotakan 6 atau 10 elemen memakai Z₆ atau Z₁₀.</p>
  </details>
  <details>
  <summary><h3>C. Identitas Frobenius (a + b)^p = a^p + b^p</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat binomial segar (freshman's dream) dan kegunaannya dalam lapangan berkarakteristik p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat binomial segar (freshman's dream) dan kegunaannya dalam lapangan berkarakteristik p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbagian p | C(p, k) untuk 1 ≤ k ≤ p−1</li>
    <li>Automorfisme Frobenius φ(x) = x^p</li>
    <li>Iterasi φ^k(x) = x^{p^k}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di setiap lapangan berkarakteristik p, (a + b)^p = a^p + b^p dan (a + b)^{p^k} = a^{p^k} + b^{p^k} (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jabarkan (a + b)^p memakai teorema binomial. 2. Setiap koefisien binomial tengah habis dibagi p sehingga nol di F_p. 3. Tersisa a^p + b^p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₃[x], (x + 2)³ = x³ + 2³ ≡ x³ + 2 (mod 3). Cek langsung: (x+2)(x²+x+1) = x³+3x²+3x+2 ≡ x³+2. Latihan: jabarkan (x² + x + 1)⁴ di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Teori Galois atas ekstensi lapangan hingga hanya disinggung sepintas.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada uji ketakteruraian Bab 5.C dan sifat akar Bab 10 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan (a + b)^2 = a^2 + b^2 di F₃ atau F₅ padahal hanya berlaku di karakteristik 2.</p>
  </details>
  <details>
  <summary><h3>D. Grup perkalian F_q× bersifat siklik</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan teorema bahwa elemen tak nol lapangan hingga selalu dibangkitkan oleh satu elemen primitif g.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan teorema bahwa elemen tak nol lapangan hingga selalu dibangkitkan oleh satu elemen primitif g.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde grup |F_q×| = q − 1</li>
    <li>Eksistensi elemen primitif berorde q − 1</li>
    <li>Cacah elemen primitif tepat φ(q − 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap lapangan hingga F_q, grup perkalian F_q× ≅ Z/(q − 1) bersifat siklik (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misal k = exponent grup F_q× (k ≤ q − 1). 2. Semua q − 1 elemen menjadi akar x^k − 1 = 0. 3. Karena polinomial derajat k maksimal punya k akar, maka k = q − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada F₈ (|F₈×| = 7 prima), setiap elemen tak nol selain 1 adalah elemen primitif (φ(7) = 6). Pada F₁₆ (|F₁₆×| = 15), ada φ(15) = 8 elemen primitif. Latihan: hitung banyak elemen primitif di F₉, F₁₃, dan F₂₅.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian elemen primitif cepat untuk q raksasa berada di cabang kriptografi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori akar primitif (Buku 10–14) dengan lapangan hingga (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis banyak elemen primitif F_q sebagai φ(q) alih-alih φ(q − 1).</p>
  </details>
  <details>
  <summary><h3>E. Struktur sublapangan F_{p^d} ⊂ F_{p^n} ⇔ d | n</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan sebuah lapangan hingga memuat sublapangan hingga lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan sebuah lapangan hingga memuat sublapangan hingga lainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pembagi d | n</li>
    <li>Keunikan sublapangan untuk setiap pembagi d</li>
    <li>Karakterisasi: elemen x ∈ F_{p^d} ⇔ x^{p^d} = x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F_{p^n} memuat tepat satu sublapangan berorde p^d untuk setiap pembagi positif d | n, dan tidak memuat sublapangan lain (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan semua pembagi positif dari n. 2. Tiap pembagi d berkorespondensi dengan satu sublapangan F_{p^d}. 3. Gambarkan diagram rantai inklusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>F₆₄ = F_{2^6} memuat sublapangan F₂ (d=1), F₄ (d=2), F₈ (d=3), dan dirinya sendiri F₆₄ (d=6), tetapi TIDAK memuat F₁₆ (karena 4 ∤ 6)! Latihan: sebutkan semua sublapangan dari F_{2^{12}} = F_{4096}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji grup automorfisme penuh di luar pembangkit Frobenius.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan penting saat menaksir struktur di Bab 16 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira F₈ adalah sublapangan dari F₁₆ karena 8 membagi 16 (salah: seharusnya eksponen 3 membagi 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Lapangan hingga modulo prima</h2></summary>
<p><strong>Catatan:</strong> Mengkaji lapangan dasar F_p = Z/(pZ), sifat Fermat kecil, teorema Wilson, invers modular, dan tabel operasi kecil.</p>
  <details>
  <summary><h3>A. Konstruksi F_p = Z/pZ untuk p prima</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kembali mengapa Z/pZ adalah lapangan sedangkan Z/nZ komposit bukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan kembali mengapa Z/pZ adalah lapangan sedangkan Z/nZ komposit bukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan {0, 1, ..., p−1} dengan tambah dan kali mod p</li>
    <li>Invers setiap elemen tak nol lewat gcd(a, p) = 1</li>
    <li>Contoh konkret F₂, F₃, F₅, F₇</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z/nZ adalah lapangan hingga jika dan hanya jika n = p adalah bilangan prima (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa p prima. 2. Lakukan penjumlahan dan perkalian biasa lalu ambil sisa mod p. 3. Untuk pembagian a/b, kalikan a dengan b⁻¹ mod p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₇: 3/5 = 3 × 5⁻¹ mod 7 = 3 × 3 = 9 ≡ 2 (mod 7); cek: 2 × 5 = 10 ≡ 3. Latihan: hitung (4 + 6)/(2 − 5) di F₇ dan (3 + 8)/(5) di F₁₁.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum F_p sebagai kasus n = 1 dari F_{p^n}.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Buku 06–07 langsung ke konteks lapangan hingga (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil bagi sebagai pecahan 3/5 dalam F₇ tanpa menggantinya dengan elemen bulat di {0..6}.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Fermat kecil dan invers cepat a^{p−2} mod p</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan a^p = a di F_p untuk menghitung invers perkalian tanpa algoritma Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan a^p = a di F_p untuk menghitung invers perkalian tanpa algoritma Euclid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan a^{p−1} = 1 untuk setiap a ∈ F_p×</li>
    <li>Rumus a⁻¹ = a^{p−2} di F_p</li>
    <li>Polinomial x^p − x = Π_{a∈F_p}(x − a)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a ∈ F_p×, berlaku a⁻¹ = a^{p−2} (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan a ≢ 0 (mod p). 2. Hitung a^{p−2} mod p memakai pengkuadratan cepat. 3. Verifikasi a · a⁻¹ ≡ 1 (mod p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₁₁: invers 2 adalah 2⁹ mod 11 = 512 mod 11 = 6 (cek: 2×6 = 12 ≡ 1). Latihan: hitung invers 3 di F₁₃ menggunakan 3¹¹ mod 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk F_p (untuk F_{p^n} gunakan a^{p^n − 2}).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada perhitungan invers polinomial di Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pangkat p − 2 ketika modulusnya komposit.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Wilson dan pasangan invers di F_p×</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan (p − 1)! = −1 di F_p melalui pengelompokan elemen dengan inversnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan (p − 1)! = −1 di F_p melalui pengelompokan elemen dengan inversnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya 1 dan p − 1 yang menjadi invers dirinya sendiri</li>
    <li>Elemen lain berpasangan (a, a⁻¹) dengan hasil kali 1</li>
    <li>Contoh di F₅, F₇, dan F₁₁</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam F_p, hasil kali seluruh elemen tak nol selalu sama dengan −1: (p − 1)! ≡ −1 (mod p) (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan x² = 1 di F_p ⇒ (x − 1)(x + 1) = 0 ⇒ x = ±1. 2. Pasangkan sisa p − 3 elemen dengan inversnya masing-masing. 3. Kalikan semua: 1·(−1)·1 = −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₇: 1·(2·4)·(3·5)·6 = 1·1·1·(−1) = −1 ≡ 6 (mod 7). Latihan: pasangkan elemen F₁₁× menjadi (1, 10) dan empat pasangan bernilai 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji perumuman Gauss pada Z_n.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi grup perkalian F_p× (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap elemen bernilai 1 sendiri saat p = 2 menghasilkan −1 ≠ 1 (faktanya di F₂, 1 = −1).</p>
  </details>
  <details>
  <summary><h3>D. Elemen primitif dan tabel logaritma diskrit kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pangkat g^k untuk F₇ dan F₁₁ guna melakukan perkalian/pembagian via eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel pangkat g^k untuk F₇ dan F₁₁ guna melakukan perkalian/pembagian via eksponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan pembangkit terkecil g di F₇ (g=3) dan F₁₁ (g=2)</li>
    <li>Aturan log_g(ab) ≡ log_g(a) + log_g(b) mod (p−1)</li>
    <li>Penyelesaian cepat persamaan x^m = c</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan pembangkit g dari F_p×, setiap elemen tak nol a memiliki indeks logaritma diskrit unik k ∈ {0, ..., p−2} (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih kandidat g. 2. Cek g^{(p−1)/q} ≠ 1 untuk tiap faktor prima q | (p−1). 3. Bangun tabel k ↦ g^k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₇ dengan g = 3: 3⁰=1, 3¹=3, 3²=2, 3³=6, 3⁴=4, 3⁵=5. Untuk menghitung 4×5: 3⁴·3⁵ = 3⁹ ≡ 3³ = 6! Latihan: gunakan tabel yang sama untuk menyelesaikan x³ ≡ 6 (mod 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah logaritma diskrit kriptografis (p ribuan bit) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Disiapkan sebagai analog tepat dari tabel logaritma F₈ di Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen g^k modulo p alih-alih modulo p − 1.</p>
  </details>
  <details>
  <summary><h3>E. Persamaan kuadrat dan jumlah elemen kuadrat di F_p</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa banyak elemen kuadrat tak nol di F_p untuk p ganjil ((p−1)/2) vs p = 2 (semua elemen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan berapa banyak elemen kuadrat tak nol di F_p untuk p ganjil ((p−1)/2) vs p = 2 (semua elemen).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada F₂: peta x ↦ x² adalah bijeksi</li>
    <li>Pada F_p (p ganjil): tepat (p−1)/2 kuadrat tak nol</li>
    <li>Rumus abc atas F_p dengan pembagian 2⁻¹</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p ganjil, persamaan ax² + bx + c = 0 di F_p (a ≠ 0) diselesaikan lewat x = (−b ± √(b² − 4ac))(2a)⁻¹ bila diskriminannya kuadrat di F_p (Lidl &amp; Niederreiter, 2008, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δ = b² − 4ac mod p. 2. Cek apakah Δ adalah kuadrat di F_p. 3. Hitung invers 2a mod p dan terapkan rumus kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₇, selesaikan x² + x + 5 = 0: Δ = 1 − 20 = −19 ≡ 2 (mod 7). Karena 3² ≡ 2 (mod 7) dan 2⁻¹ ≡ 4 (mod 7), diperoleh x = (−1 ± 3)·4 → x = 1 dan x = 5. Latihan: selesaikan x² + 3x + 1 = 0 di F₁₁.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada F₂ rumus abc gagal karena 2 = 0 (harus langsung uji x = 0, 1).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 (uji akar) ke teori persamaan lapangan hingga (Lidl &amp; Niederreiter, 2008, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus kuadrat dengan membagi 2 di karakteristik 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Membangun lapangan hingga dari polinom</h2></summary>
<p><strong>Catatan:</strong> Konstruksi eksplisit lapangan ekstensi F_{p^n} = F_p[x]/(f(x)) memakai polinomial tak teruraikan f berderajat n, termasuk operasi lengkap di F₄, F₈, dan F₉.</p>
  <details>
  <summary><h3>A. Konstruksi formal F_{p^n} = F_p[x]/(f(x))</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa bila f(x) tak teruraikan berderajat n atas F_p, maka kuosien F_p[x]/(f(x)) memenuhi seluruh aksioma lapangan dan berukuran p^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa bila f(x) tak teruraikan berderajat n atas F_p, maka kuosien F_p[x]/(f(x)) memenuhi seluruh aksioma lapangan dan berukuran p^n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan koefisien demi koefisien mod p</li>
    <li>Perkalian polinomial diikuti sisa bagi mod f(x)</li>
    <li>Keberadaan invers dari Euclid diperluas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F_p[x]/(f(x)) adalah lapangan hingga berorde pⁿ jika dan hanya jika f(x) ∈ F_p[x] tak teruraikan berderajat n (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih polinomial monik tak teruraikan f(x) berderajat n atas F_p. 2. Definisikan elemen sebagai polinomial berderajat < n. 3. Gunakan α = x + (f(x)) sebagai akar formal f(α) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada F₄ = F₂[x]/(x² + x + 1): elemennya {0, 1, α, α + 1} dengan aturan α² = α + 1. Cek: α(α + 1) = α² + α = 1, sehingga α⁻¹ = α + 1! Latihan: susun tabel penjumlahan dan perkalian lengkap 4×4 untuk F₄.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan notasi ketunggalan ekstensi hingga isomorfisme (subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Inti operasional seluruh Buku 32 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai f(x) yang masih teruraikan (seperti x² + 1 di F₂[x]) sehingga struktur yang terbentuk bukan lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Membangun F₈ dari x³ + x + 1 atas F₂</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan seluruh operasi aritmetika, pangkat primitif, dan invers di lapangan F₈ = F₂[x]/(x³ + x + 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan seluruh operasi aritmetika, pangkat primitif, dan invers di lapangan F₈ = F₂[x]/(x³ + x + 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan reduksi tunggal: α³ = α + 1</li>
    <li>Daftar pangkat α⁰..α⁶ = {1, α, α², α+1, α²+α, α²+α+1, α²+1}</li>
    <li>Pembagian cepat via eksponen α^k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam F₈ = F₂[x]/(x³ + x + 1), α³ = α + 1 dan α⁷ = 1 sehingga α adalah pembangkit F₈× (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan tabel pangkat α^k untuk perkalian dan invers. 2. Gunakan bentuk polinomial a + bα + cα² untuk penjumlahan. 3. Selalu reduksi eksponen mod 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung (α² + 1)(α² + α) di F₈: pakai tabel α⁶ · α⁴ = α¹⁰ ≡ α³ = α + 1! Cek langsung: (α²+1)(α²+α) = α⁴+α³+α²+α = (α²+α)+(α+1)+α²+α = α+1. Latihan: hitung invers dari (α² + α + 1) di F₈.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan F₈ pada kode Reed–Solomon berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh kerja lengkap menuju Bab 15 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen α^k modulo 8 alih-alih modulo 7.</p>
  </details>
  <details>
  <summary><h3>C. Membangun F₉ dari x² + 1 atas F₃</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan lapangan hingga berkarakteristik ganjil p = 3 yang mirip bilangan kompleks Z/3Z[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperlihatkan lapangan hingga berkarakteristik ganjil p = 3 yang mirip bilangan kompleks Z/3Z[i].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena −1 bukan kuadrat mod 3, x² + 1 tak teruraikan di F₃[x]</li>
    <li>Aturan reduksi i² = −1 ≡ 2 (mod 3)</li>
    <li>Mencari elemen primitif (peringatan: i hanya berorde 4, bukan 8!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F₉ ≅ F₃[i] = {a + bi | a, b ∈ F₃, i² = −1} memiliki grup perkalian siklik berorde 8 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan aritmetika seperti bilangan kompleks biasa. 2. Reduksi bagian real dan imajiner modulo 3. 3. Untuk pembagian, kalikan pembilang dan penyebut dengan konjugat (a − bi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek orde i + 1 di F₉: (1+i)² = 2i, (1+i)⁴ = 4i² ≡ −1 ≡ 2 (mod 3), sehingga (1+i)⁸ = 1! Jadi 1 + i adalah elemen primitif F₉. Latihan: hitung (2 + i)⁻¹ dan (1 + 2i)(2 + 2i) di F₉.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji kaitan penuh dengan Z[i] di atas F_p.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kontras antara p = 2 dan p ganjil (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira i di F₉ adalah elemen primitif (salah: orde i adalah 4, bukan 8).</p>
  </details>
  <details>
  <summary><h3>D. Membangun F₁₆ dari x⁴ + x + 1 atas F₂</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan lapangan biner 4-bit yang amat terkenal dan membandingkan dua pilihan polinomial tak teruraikan derajat 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan lapangan biner 4-bit yang amat terkenal dan membandingkan dua pilihan polinomial tak teruraikan derajat 4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Primitif x⁴ + x + 1 (α berorde 15)</li>
    <li>Non-primitif x⁴ + x³ + x² + x + 1 (β berorde 5)</li>
    <li>Konstruksi sublapangan F₄ di dalam F₁₆ melalui α⁵</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di F₁₆ = F₂[x]/(x⁴ + x + 1), elemen ω = α⁵ memenuhi ω² + ω + 1 = 0 dan membentuk sublapangan F₄ = {0, 1, α⁵, α¹⁰} (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan α⁴ = α + 1 untuk membentuk 15 pangkat. 2. Periksa bahwa (α⁵)³ = α¹⁵ = 1 sehingga α⁵ ∈ F₄×. 3. Gunakan pangkat α^k untuk perkalian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi α⁵ = α² + α dan α¹⁰ = (α² + α)² = α⁴ + α² = α² + α + 1. Jumlah keduanya: α⁵ + α¹⁰ = 1! Latihan: cari elemen invers dari α³ + α di F₁₆.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas F_{2^8} AES secara penuh (hanya disinggung sebagai batas).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep sublapangan Bab 6.E secara nyata (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap polinomial tak teruraikan derajat 4 di F₂[x] otomatis membuat x berorde 15.</p>
  </details>
  <details>
  <summary><h3>E. Ketunggalan F_{p^n} hingga isomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua polinomial tak teruraikan berbeda berderajat n atas F_p selalu menghasilkan lapangan yang isomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dua polinomial tak teruraikan berbeda berderajat n atas F_p selalu menghasilkan lapangan yang isomorfik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapangan pemecah (splitting field) dari x^{p^n} − x atas F_p</li>
    <li>Keberadaan isomorfisme F_p[x]/(f) ≅ F_p[x]/(g)</li>
    <li>Artinya hanya ada SATU lapangan hingga berorde q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap p prima dan n ≥ 1, lapangan hingga berorde pⁿ bersifat tunggal hingga isomorfisme (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan F_p[x]/(f) adalah lapangan pemecah dari x^{p^n} − x. 2. Gunakan ketunggalan lapangan pemecah. 3. Temukan akar f di dalam F_p[x]/(g) untuk membangun peta eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>F₂[x]/(x³ + x + 1) dan F₂[x]/(x³ + x² + 1) adalah lapangan yang sama secara struktur (isomorfik melalui peta α ↦ α⁻¹ = α² + 1)! Latihan: verifikasi bahwa β = α⁻¹ memenuhi β³ + β² + 1 = 0 di F₈.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap ketunggalan splitting field diasumsikan dari aljabar abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup inti konstruksi menuju Bab 9–10 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua polinomial tak teruraikan berbeda menghasilkan dua "jenis" lapangan F₈ yang berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Operasi pembagian dan akar kuadrat di lapangan biner F_{2^n}</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa di setiap F_{2^n}, setiap elemen memiliki tepat satu akar kuadrat √a = a^{2^{n−1}}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa di setiap F_{2^n}, setiap elemen memiliki tepat satu akar kuadrat √a = a^{2^{n−1}}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat Frobenius x ↦ x² adalah automorfisme bijektif di F_{2^n}</li>
    <li>Rumus akar kuadrat: (a^{2^{n−1}})² = a^{2^n} = a</li>
    <li>Perhitungan cepat di F₈ dan F₁₆</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap lapangan biner F_{2^n}, setiap elemen a ∈ F_{2^n} adalah kuadrat sempurna dengan akar unik √a = a^{2^{n−1}} (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan n. 2. Hitung eksponen 2^{n−1}. 3. Hitung a^{2^{n−1}} di F_{2^n}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₈ (n = 3): √a = a⁴! Untuk a = α³ = α + 1, akarnya (α³)⁴ = α¹² ≡ α⁵ = α² + α + 1. Cek: (α⁵)² = α¹⁰ ≡ α³! Latihan: tentukan akar kuadrat dari α³ dan α⁷ di F₁₆ (√a = a⁸).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk karakteristik ganjil.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sifat khusus karakteristik 2 di Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari dua akar kuadrat ±√a di F_{2^n} padahal −√a = +√a.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teorema sisa cina untuk polinomial</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan Teorema Sisa Cina (CRT) dari Z ke gelanggang F[x], beserta metode konstruksi bobot idempoten dan kaitannya dengan interpolasi Lagrange.</p>
  <details>
  <summary><h3>A. Pernyataan dan bukti CRT di F[x]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika m₁, ..., m_k saling prima berpasangan di F[x], maka sistem f ≡ a_i (mod m_i) memiliki solusi unik modulo M = m₁···m_k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika m₁, ..., m_k saling prima berpasangan di F[x], maka sistem f ≡ a_i (mod m_i) memiliki solusi unik modulo M = m₁···m_k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat gcd(m_i, m_j) = 1 untuk i ≠ j</li>
    <li>Modulus tunggal M = Π m_i</li>
    <li>Bukti eksistensi dengan bobot M_i = M/m_i dan invers N_i = M_i⁻¹ mod m_i</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>F[x]/(m₁···m_k) ≅ F[x]/(m₁) × ··· × F[x]/(m_k) ketika m_i saling prima berpasangan (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung M = Π m_i dan M_i = M/m_i. 2. Hitung N_i = M_i⁻¹ mod m_i lewat Euclid diperluas. 3. Bentuk f = Σ a_i M_i N_i mod M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x]: f ≡ 2 (mod x − 1) dan f ≡ 5 (mod x − 4): M₁=x−4, N₁=(1−4)⁻¹=−1/3; M₂=x−1, N₂=(4−1)⁻¹=1/3. Maka f = 2(−1/3)(x−4) + 5(1/3)(x−1) = x + 1! Latihan: selesaikan f ≡ 1 (mod x + 1) dan f ≡ 3 (mod x − 2) di F₅[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus modulus tidak saling prima hanya diringkas sebagai uji keselarasan gcd(m_i, m_j) | (a_i − a_j).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas CRT bilangan bulat (Buku 08) langsung ke polinomial (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil akhir modulo M sehingga derajat polinomial berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi Lagrange sebagai kasus khusus CRT</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa mencari polinomial f berderajat < k melalui k titik (x_i, y_i) tepat sama dengan CRT mod (x − x_i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa mencari polinomial f berderajat < k melalui k titik (x_i, y_i) tepat sama dengan CRT mod (x − x_i).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kongruensi f(x) ≡ y_i mod (x − x_i)</li>
    <li>Basis Lagrange L_i(x) = M_i(x) / M_i(x_i)</li>
    <li>Keberadaan invers di lapangan F_p</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi Lagrange adalah CRT pada F[x] untuk modulus linier berbeda m_i(x) = x − x_i (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis setiap titik (x_i, y_i) sebagai f ≡ y_i mod (x − x_i). 2. Bentuk L_i(x) = Π_{j≠i} (x − x_j)(x_i − x_j)⁻¹. 3. Hitung f = Σ y_i L_i(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₅[x], cari f berderajat < 3 melalui (0, 1), (1, 3), (2, 0): L₀ = (x−1)(x−2)/2 = 3(x²+2x+2); L₁ = x(x−2)/(−1) = 4(x²+3x); L₂ = x(x−1)/2 = 3(x²+4x). Hitung f = 1·L₀ + 3·L₁ + 0·L₂ = 3x²+x+1 + 2x²+x = 2x + 1 (cek: f(0)=1, f(1)=3, f(2)=5≡0!). Latihan: cari polinomial kuadrat melalui (0, 2), (1, 1), (3, 4) di F₅[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji pembagian rahasia Shamir secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori aljabar dengan interpolasi numerik (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan invers penyebut (x_i − x_j)⁻¹ di F_p.</p>
  </details>
  <details>
  <summary><h3>C. CRT untuk modulus tak linier di F₂[x]</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sistem kongruensi dengan modulus kuadrat dan linear di F₂[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem kongruensi dengan modulus kuadrat dan linear di F₂[x].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Modulus m₁ = x + 1 dan m₂ = x² + x + 1 (koprima)</li>
    <li>Perhitungan invers mod kuadrat via substitusi mundur</li>
    <li>Verifikasi sisa di masing-masing modulus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika gcd(m₁, m₂) = 1 di F₂[x], solusi unik modulo m₁m₂ dapat dicari dengan metode bobot maupun substitusi (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji gcd(m₁, m₂) = 1. 2. Gunakan substitusi f = a₁ + m₁·t(x). 3. Selesaikan m₁·t ≡ a₂ − a₁ (mod m₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x]: f ≡ 1 (mod x+1) dan f ≡ x (mod x²+x+1). Tulis f = 1 + (x+1)t. Maka (x+1)t ≡ x+1 (mod x²+x+1), langsung memberi t = 1. Jadi f = 1 + (x + 1) = x mod (x³ + 1) (cek: x mod (x+1) = 1 dan x mod (x²+x+1) = x). Latihan: selesaikan f ≡ x (mod x² + x + 1) dan f ≡ 1 (mod x) di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya di F₂[x] dan F₃[x] untuk contoh manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Euclid diperluas Bab 2.C (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan CRT pada x² + 1 dan x + 1 di F₂[x] tanpa mengecek bahwa keduanya tidak saling prima.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan CRT untuk mengurai aljabar F_p[x]/(f(x))</h3></summary>
  <p><strong>Catatan:</strong> Melihat dekomposisi gelanggang kuosien ketika f(x) terpecah menjadi faktor berbeda p₁p₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat dekomposisi gelanggang kuosien ketika f(x) terpecah menjadi faktor berbeda p₁p₂.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isomorfisme F_p[x]/(p₁p₂) ≅ F_{p^{d₁}} × F_{p^{d₂}}</li>
    <li>Pencacahan unit = (p^{d₁} − 1)(p^{d₂} − 1)</li>
    <li>Padanan tepat dengan fungsi φ(n) di Z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f = p₁^{e₁}···p_k^{e_k} di F_q[x], maka banyak unit F_q[x]/(f) tepat sama dengan Φ_q(f) = Π q^{(e_i−1)d_i}(q^{d_i} − 1) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan f menjadi monik tak teruraikan berbeda. 2. Gunakan CRT untuk memecah gelanggang menjadi produk. 3. Kalikan banyak unit masing-masing faktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], f = x³ + 1 = (x+1)(x²+x+1), maka F₂[x]/(x³+1) ≅ F₂ × F₄ dengan banyak unit Φ₂(x³+1) = (2−1)(4−1) = 3 unit! Latihan: hitung banyak unit Φ₃(x³ − x) di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji sifat fungsi aritmetik lanjut di F_q[x].</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan analog fungsi Euler φ di gelanggang polinomial (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung unit F₂[x]/(x³+1) sebagai 2³ − 1 = 7 padahal bukan lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Uji konsistensi saat modulus tidak saling prima</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah sistem f ≡ a₁ (mod m₁), f ≡ a₂ (mod m₂) memiliki solusi ketika gcd(m₁, m₂) ≠ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah sistem f ≡ a₁ (mod m₁), f ≡ a₂ (mod m₂) memiliki solusi ketika gcd(m₁, m₂) ≠ 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu &amp; cukup: gcd(m₁, m₂) | (a₁ − a₂)</li>
    <li>Modulus keunikan baru: lcm(m₁, m₂)</li>
    <li>Contoh sistem tak konsisten di F₂[x]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem f ≡ a₁ (mod m₁), f ≡ a₂ (mod m₂) konsisten ⇔ gcd(m₁, m₂) | (a₁ − a₂), dengan solusi unik mod lcm(m₁, m₂) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(m₁, m₂). 2. Bagi (a₁ − a₂) dengan d. 3. Jika sisa ≠ 0, tidak ada solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x]: f ≡ 1 (mod x² + 1) dan f ≡ x (mod x + 1). gcd = x + 1; selisih a₁ − a₂ = 1 + x = x + 1 terbagi habis oleh d, sehingga konsisten (solusi f ≡ 1 mod (x²+1)). Sebaliknya jika f ≡ 0 (mod x+1), maka 1 − 0 = 1 tak terbagi x+1 (tak konsisten!). Latihan: uji konsistensi f ≡ x (mod x²+x) dan f ≡ 1 (mod x²+1) di F₂[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada 2–3 persamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi paralel lengkap dengan CRT umum di Buku 08 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerapkan rumus M_i⁻¹ mod m_i pada modulus yang masih memiliki faktor persekutuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran akar polinom pada lapangan hingga</h2></summary>
<p><strong>Catatan:</strong> Mengkaji perilaku akar polinomial di lapangan dasar F_q versus lapangan perluasan F_{q^n}, sifat akar konjugat Frobenius, dan polinomial minimal.</p>
  <details>
  <summary><h3>A. Konjugat Frobenius dari akar: f(α) = 0 ⇒ f(α^q) = 0</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika f ∈ F_q[x] dan α akar f di suatu ekstensi F_{q^n}, maka α^q, α^{q²}, ... juga merupakan akar f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika f ∈ F_q[x] dan α akar f di suatu ekstensi F_{q^n}, maka α^q, α^{q²}, ... juga merupakan akar f.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan langsung dari (α^q)^k = (α^k)^q dan c^q = c untuk c ∈ F_q</li>
    <li>Orbit Frobenius {α, α^q, ..., α^{q^{d−1}}}</li>
    <li>Ukuran orbit = derajat polinomial minimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap f ∈ F_q[x], jika f(α) = 0, maka f(α^{q^k}) = 0 untuk semua k ≥ 0 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi f(α^q). 2. Gunakan identitas Frobenius dan sifat c^q = c untuk koefisien c ∈ F_q. 3. Dapatkan f(α^q) = f(α)^q = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₈ = F₂[x]/(x³ + x + 1), akar dari x³ + x + 1 adalah tepat ketiga konjugat Frobenius: α, α² = α², dan α⁴ = α² + α! Latihan: cari ketiga akar dari x³ + x² + 1 di F₈.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk koefisien di F_q (bukan koefisien di ekstensi lebih besar).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke konsep polinomial minimal di subbab B (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap α^q adalah akar dari f ∈ F_{q^n}[x] meski koefisiennya tidak berada di F_q.</p>
  </details>
  <details>
  <summary><h3>B. Polinomial minimal elemen α ∈ F_{q^n} atas F_q</h3></summary>
  <p><strong>Catatan:</strong> Menyusun polinomial monik tak teruraikan berderajat terkecil di F_q[x] yang memiliki α sebagai akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun polinomial monik tak teruraikan berderajat terkecil di F_q[x] yang memiliki α sebagai akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus M_α(x) = Π_{i=0}^{d−1} (x − α^{q^i})</li>
    <li>Koefisien simetris otomatis jatuh kembali ke F_q</li>
    <li>Derajat d selalu membagi n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial minimal dari α ∈ F_{q^n} atas F_q adalah hasil kali (x − β) atas seluruh elemen orbit Frobenius β dari α (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan α, α^q, α^{q²}, ... sampai kembali ke α (panjang d). 2. Bentuk Π(x − α^{q^i}). 3. Jabarkan dan verifikasi seluruh koefisien berada di F_q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₁₆ = F₂[x]/(x⁴ + x + 1), cari polinomial minimal dari β = α³: orbitnya {α³, α⁶, α¹², α⁹} (panjang 4). Perkaliannya menghasilkan x⁴ + x³ + x² + x + 1! Latihan: cari polinomial minimal dari α⁵ ∈ F₁₆ atas F₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji polinomial siklotomik penuh atas Q.</p>
  <h4>Keterkaitan</h4>
  <p>Penting untuk analisis kode BCH dan kriptografi (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua elemen tak nol di F₁₆ memiliki polinomial minimal berderajat 4 (faktanya α⁵ berderajat 2).</p>
  </details>
  <details>
  <summary><h3>C. Jumlah akar polinomial di F_q vs lapangan pemecah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa f berderajat n bisa tanpa akar di F_q namun selalu terpecah habis di suatu F_{q^k}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa f berderajat n bisa tanpa akar di F_q namun selalu terpecah habis di suatu F_{q^k}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas n akar di setiap lapangan</li>
    <li>Jika f tak teruraikan berderajat n, semua n akarnya berada tepat di F_{q^n}</li>
    <li>Kasus umum: lapangan pemecah berorde q^{lcm(d₁,...,d_r)}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f ∈ F_q[x] berderajat n tak teruraikan, maka f terpecah menjadi n faktor linear berbeda di F_{q^n}[x] (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan f atas F_q menjadi faktor tak teruraikan berderajat d₁, ..., d_r. 2. Hitung L = lcm(d₁, ..., d_r). 3. Lapangan pemecah terkecil dari f adalah F_{q^L}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = (x² + x + 1)(x³ + x + 1) di F₂[x]: d₁ = 2, d₂ = 3 → lcm = 6, sehingga f baru terpecah menjadi 5 faktor linear di F_{2^6} = F₆₄! Latihan: tentukan lapangan pemecah terkecil dari (x² + 1)(x³ + 2x + 1) di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori penutupan aljabar F̄_p secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 5.C dan Bab 8.E (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab F_{2^5} = F₃₂ untuk polinomial berderajat 5 padahal terpecah menjadi derajat 2 dan 3.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Chevalley–Warning (pengantar jumlah solusi)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas hasil tentang keberadaan akar bersama sistem polinomial multivariabel atas F_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan secara ringkas hasil tentang keberadaan akar bersama sistem polinomial multivariabel atas F_q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat Σ deg(f_i) < banyak variabel m</li>
    <li>Konsekuensi: p | N (cacah solusi)</li>
    <li>Contoh aplikasi cepat: setiap bentuk kuadrat 3 variabel di F_p punya solusi tak trivial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f₁, ..., f_r ∈ F_q[x₁, ..., x_m] memenuhi Σ deg(f_i) < m dan memiliki satu solusi (misal nol), maka terdapat minimal satu solusi tak nol lain (p | N) (Lidl &amp; Niederreiter, 2008, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah derajat seluruh persamaan dan bandingkan dengan banyak variabel. 2. Periksa solusi trivial (0, ..., 0). 3. Simpulkan jumlah solusi kelipatan p sehingga ada ≥ p solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x² + y² + z² = 0 di F_p: derajat = 2 < 3 variabel, dan (0,0,0) adalah solusi, sehingga pasti ada solusi tak trivial di setiap F_p! Latihan: gunakan Chevalley–Warning untuk menunjukkan ax² + by² + c = 0 punya solusi di F_p (tambah variabel z: homogenkan jadi ax²+by²+cz²=0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar intuitif; bukti lengkap dan aplikasi jumlah eksponensial di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup teori akar polinomial menuju tabel Bab 11 (Lidl &amp; Niederreiter, 2008, Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat harus adanya satu solusi awal sebelum menyimpulkan solusi tak nol.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan akar persatuan (roots of unity) di F_q</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan polinomial x^m − 1 memiliki m akar berbeda di F_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan polinomial x^m − 1 memiliki m akar berbeda di F_q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keterbagian m | (q − 1)</li>
    <li>Syarat gcd(m, p) = 1 agar akar berbeda (bebas kuadrat)</li>
    <li>Orde ekstensi terkecil memuat akar ke-m = ord_m(q)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gcd(m, q) = 1, lapangan ekstensi terkecil atas F_q yang memuat akar primitif ke-m adalah F_{q^k} dengan k = ord_m(q) (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan gcd(m, p) = 1. 2. Hitung k terkecil sehingga q^k ≡ 1 (mod m). 3. Maka x^m − 1 terpecah penuh di F_{q^k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 7 atas F₂: 2¹=2, 2²=4, 2³=8≡1 (mod 7), jadi k = 3 dan akar ke-7 hidup di F₈! Untuk m = 5 atas F₂: ord₅(2) = 4, sehingga hidup di F₁₆. Latihan: tentukan lapangan terkecil atas F₂ yang memuat akar primitif ke-9.</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial siklotomik atas F_q dibahas di referensi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani kembali ke konsep orde modulo (Rumpun 03) (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari akar berbeda dari x⁴ − 1 di F₂[x] padahal (x−1)⁴ hanya punya satu akar berulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel polinom dan keteruraian</h2></summary>
<p><strong>Catatan:</strong> Menyediakan tabel referensi lengkap untuk polinomial monik tak teruraikan dan primitif atas F₂, F₃, dan F₅ derajat kecil.</p>
  <details>
  <summary><h3>A. Tabel polinomial monik tak teruraikan di F₂[x] (derajat 1–4)</h3></summary>
  <p><strong>Catatan:</strong> Mencantumkan seluruh polinomial tak teruraikan di F₂[x] untuk derajat 1–4 beserta status primitif dan orde akarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencantumkan seluruh polinomial tak teruraikan di F₂[x] untuk derajat 1–4 beserta status primitif dan orde akarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat 1: x, x+1</li>
    <li>Derajat 2: x²+x+1 (primitif, orde 3)</li>
    <li>Derajat 3: x³+x+1, x³+x²+1 (keduanya primitif, orde 7); Derajat 4: 3 buah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh jumlah entri tepat cocok dengan rumus I₂(n): 2, 1, 2, 3 (Lidl &amp; Niederreiter, 2008, Tabel C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek suku konstan ≠ 0 (kecuali x). 2. Cek jumlah suku ganjil (agar f(1) ≠ 0). 3. Catat orde akar untuk membedakan primitif vs non-primitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Derajat 4 di F₂[x]: x⁴ + x + 1 (primitif, orde 15), x⁴ + x³ + 1 (primitif, orde 15), x⁴ + x³ + x² + x + 1 (tak teruraikan, orde 5). Latihan: verifikasi bahwa ketiga polinomial tersebut semuanya tidak habis dibagi x² + x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Derajat ≥ 5 merujuk ke tabel lengkap Lidl &amp; Niederreiter (2008).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama untuk Bab 8, 14, 15, dan 18 (Lidl &amp; Niederreiter, 2008, Tabel C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyertakan x⁴ + x² + 1 dalam tabel derajat 4 padahal sama dengan (x² + x + 1)².</p>
  </details>
  <details>
  <summary><h3>B. Tabel polinomial monik tak teruraikan di F₃[x] (derajat 2–3)</h3></summary>
  <p><strong>Catatan:</strong> Mendaftar 3 polinomial kuadrat dan 8 polinomial kubik tak teruraikan atas F₃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendaftar 3 polinomial kuadrat dan 8 polinomial kubik tak teruraikan atas F₃.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat: x²+1 (orde 4), x²+x+2 (primitif, orde 8), x²+2x+2 (primitif, orde 8)</li>
    <li>Kubik: I₃(3) = 8 buah</li>
    <li>Cara membedakan primitif (orde 26) dari orde 13 di derajat 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Atas F₃, I₃(2) = 3 dan I₃(3) = 8; banyak polinomial primitif berderajat 2 adalah φ(8)/2 = 2 (Lidl &amp; Niederreiter, 2008, Tabel C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi di 0, 1, 2 (pastikan semua ≠ 0). 2. Kelompokkan berdasarkan orde akar. 3. Tandai yang primitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk F₉, lebih nyaman memakai x² + x + 2 bila ingin x sebagai elemen primitif (berorde 8), atau x² + 1 bila ingin notasi bilangan kompleks F₃[i]. Latihan: verifikasi bahwa x³ + 2x + 1 tidak punya akar di F₃ sehingga tak teruraikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk derajat kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan latihan F₉ dan F₂₇ (Lidl &amp; Niederreiter, 2008, Tabel C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira x² + 1 di F₃[x] adalah polinomial primitif.</p>
  </details>
  <details>
  <summary><h3>C. Tabel polinomial kuadrat tak teruraikan atas F₅ (ringkasan)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh penting untuk F₂₅ dengan rumus I₅(2) = 10 buah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan contoh penting untuk F₂₅ dengan rumus I₅(2) = 10 buah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk x² − r dengan r non-residu kuadrat mod 5 ({2, 3})</li>
    <li>Contoh primitif: x² + x + 2 (orde 24)</li>
    <li>Verifikasi banyak primitif φ(24)/2 = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap polinomial x² − r dengan r ∈ {2, 3} tak teruraikan di F₅[x], namun tidak bersifat primitif karena ord(√r) ≤ 8 < 24 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan non-residu kuadrat di F₅ ({2, 3}). 2. Untuk bentuk lengkap x² + bx + c, cek diskriminan Δ = b² − 4c ∈ {2, 3}. 3. Hitung orde akar untuk uji primitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji x² − 2: (√2)² = 2, (√2)⁴ = 4 = −1, sehingga (√2)⁸ = 1 (orde 8, bukan 24). Uji x² + x + 2: Δ = 1 − 8 = −7 ≡ 3 (non-residu, tak teruraikan!). Latihan: cek diskriminan dari x² + 2x + 3 di F₅[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar lengkap 10 buah cukup dipilih contoh utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data untuk soal F₂₅ (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa Δ = b² − 4c harus berupa non-residu kuadrat (2 atau 3), bukan sekadar bukan nol.</p>
  </details>
  <details>
  <summary><h3>D. Tabel pangkat lengkap untuk F₈ = F₂[x]/(x³ + x + 1)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum konversi antara representasi eksponen α^k, polinomial, dan vektor biner 3-bit di F₈.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum konversi antara representasi eksponen α^k, polinomial, dan vektor biner 3-bit di F₈.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>0 → 000, α⁰ → 001, α¹ → 010, α² → 100</li>
    <li>α³ → 011, α⁴ → 110, α⁵ → 111, α⁶ → 101</li>
    <li>Penggunaan praktis untuk penjumlahan XOR</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi vektor biner (c₂c₁c₀) memetakan penjumlahan F₈ menjadi operasi XOR bitwise (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan vektor biner untuk menjumlahkan (XOR). 2. Gunakan eksponen α^k untuk mengalikan atau membagi. 3. Konversi bolak-balik melalui tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung (111) + (101) = (010) = α¹; hitung (111) × (101) = α⁵ · α⁶ = α¹¹ ≡ α⁴ = (110). Latihan: hitung (α³ + α⁶) / α² di F₈ menggunakan tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan tabel Zech logarithm penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat pengerjaan Bab 15 dan Bab 18 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan eksponen (XOR-ing eksponen) alih-alih vektor polinomialnya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan jumlah polinomial monik primitif untuk n = 1..4</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan I_q(n) versus cacah polinomial primitif P_q(n) = φ(q^n − 1)/n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan I_q(n) versus cacah polinomial primitif P_q(n) = φ(q^n − 1)/n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk q = 2, n = 2, 3, 5, 7 (Mersenne/prima): hampir semua tak teruraikan adalah primitif</li>
    <li>Untuk q = 2, n = 4: I₂(4) = 3 vs P₂(4) = φ(15)/4 = 2</li>
    <li>Untuk q = 3, n = 2: I₃(2) = 3 vs P₃(2) = φ(8)/2 = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_q(n) = φ(qⁿ − 1) / n ≤ I_q(n), dengan kesamaan hanya bila qⁿ − 1 merupakan bilangan prima Mersenne/khusus (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung qⁿ − 1. 2. Hitung fungsi Euler φ(qⁿ − 1). 3. Bagi dengan n untuk memperoleh banyak polinomial primitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk q = 2, n = 6: q⁶ − 1 = 63 = 9·7, φ(63) = 36, sehingga P₂(6) = 36/6 = 6 (jauh lebih sedikit dibanding I₂(6) = 9). Latihan: hitung P₂(5) dan P₃(3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berupa rumus pencacahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab referensi menuju Bab 12 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis P_q(n) = φ(qⁿ)/n alih-alih φ(qⁿ − 1)/n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum aritmetika polinomial</h2></summary>
<p><strong>Catatan:</strong> Menganalisis lima kekeliruan tersering dalam aritmetika polinomial atas lapangan hingga, termasuk kesalahan karakteristik, modulus, dan faktorisasi.</p>
  <details>
  <summary><h3>A. Menggunakan F_p untuk F_{p^n} (mengira F₄ = Z/4Z)</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi salah kaprah paling fatal: menganggap F₄ sama dengan aritmetika modulo 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkoreksi salah kaprah paling fatal: menganggap F₄ sama dengan aritmetika modulo 4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di Z/4Z: 2 × 2 = 0 (pembagi nol, bukan lapangan!)</li>
    <li>Di F₄: karakteristik adalah 2 (1 + 1 = 0), bukan 4</li>
    <li>Aturan sama berlaku untuk F₈ ≠ Z/8Z dan F₉ ≠ Z/9Z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z/pⁿZ (n ≥ 2) bukan lapangan karena p adalah pembagi nol; F_{p^n} dibangun dari F_p[x]/(f(x)) (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika ukuran q = pⁿ dengan n ≥ 2, JANGAN pernah mereduksi mod q. 2. Selalu bangun kuosien polinomial berderajat n atas F_p. 3. Pastikan semua penjumlahan memakai mod p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan: "di F₄, 2 + 3 = 1 dan 2⁻¹ tidak ada". Benar: F₄ = {0, 1, α, α+1} dengan 1+1 = 0 dan α⁻¹ = α+1. Latihan: tunjukkan pembagi nol pada Z/9Z dan bandingkan dengan sifat semua elemen tak nol F₉.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep cincin Galois GR(p^k, r) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan definisi Bab 6 dan 8 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 2 ∈ F₄ atau melakukan operasi modulo 8 di dalam F₈.</p>
  </details>
  <details>
  <summary><h3>B. Lupa mereduksi koefisien ke F_p pada langkah antara</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan kesalahan menunda reduksi modulo p hingga akhir yang memicu tanda negatif atau salah hasil bagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperingatkan kesalahan menunda reduksi modulo p hingga akhir yang memicu tanda negatif atau salah hasil bagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terutama fatal saat pembagian panjang di F₃[x] dan F₅[x]</li>
    <li>Mengubah pengurangan −a menjadi +(p − a)</li>
    <li>Di F₂[x]: penjumlahan dan pengurangan identik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap langkah operasi dalam F_p[x] wajib mempertahankan seluruh koefisien dalam representasi baku {0, 1, ..., p−1} (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat kebiasaan langsung mereduksi setiap angka mod p begitu ditulis. 2. Ganti −1 dengan p−1. 3. Di F₂, hapus setiap pasangan suku yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₃[x], x³ − (x³ + 2x²) = −2x² ≡ x² (bukan 2x²!). Latihan: perbaiki kesalahan pembagian (x³ + 1)/(x + 2) di F₃[x] bila ada tanda negatif yang terlewat.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketelitian perhitungan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari bug paling umum pada Bab 13–14 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 1 − 2 = −1 dan salah memilih pengali berikutnya pada pembagian panjang di F₃[x].</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan tak teruraikan hanya dari ketiadaan akar (deg ≥ 4)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan ulang bahwa uji akar saja hanya cukup untuk derajat 2 dan 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan ulang bahwa uji akar saja hanya cukup untuk derajat 2 dan 3.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan F₂[x]: x⁴ + x² + 1 = (x² + x + 1)²</li>
    <li>Contoh tandingan F₂[x]: x⁵ + x⁴ + 1 = (x² + x + 1)(x³ + x + 1)</li>
    <li>Perlunya uji pembagian oleh polinomial tak teruraikan derajat ≤ ⌊n/2⌋</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji f(a) ≠ 0 ∀a ∈ F_q hanya cukup bagi polinomial berderajat 2 atau 3 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batas derajat pembagi ⌊deg(f)/2⌋. 2. Untuk derajat 4 atau 5, uji pembagian oleh seluruh kuadrat tak teruraikan. 3. Baru simpulkan tak teruraikan bila tak ada yang membagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₂[x], f(x) = x⁴ + x² + 1 memenuhi f(0)=1, f(1)=1 (tanpa akar), namun habis dibagi x² + x + 1! Latihan: berikan contoh tandingan derajat 4 di F₃[x] (petunjuk: (x² + 1)²).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada Bab 4 subbab B–C.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan besar saat mencari modulus lapangan baru di Bab 15 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menguji ketakteruraian derajat 4 begitu selesai mengecek f(0) dan f(1).</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan polinomial dengan fungsi pada lapangan hingga</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa f(x) = x^q dan g(x) = x mendefinisikan fungsi identik F_q → F_q, tetapi merupakan dua polinomial berbeda di F_q[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa f(x) = x^q dan g(x) = x mendefinisikan fungsi identik F_q → F_q, tetapi merupakan dua polinomial berbeda di F_q[x].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akibat teorema Fermat: a^p = a untuk semua a ∈ F_p</li>
    <li>Dua polinomial sama ⇔ setiap koefisien sama</li>
    <li>Penting dalam membedakan x^p − x dari polinomial nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta F_q[x] → {fungsi F_q → F_q} tidak injektif karena kernelnya adalah ideal (x^q − x) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan membuktikan kesamaan polinomial dengan memasukkan semua titik F_q. 2. Bandingkan derajat dan koefisien secara langsung. 3. Gunakan sifat x^q − x hanya bila memang mereduksi mod (x^q − x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₃[x], x³ + 2x selalu bernilai 0 untuk x = 0, 1, 2, tetapi x³ + 2x bukanlah polinomial nol (derajatnya 3!). Latihan: cari polinomial tak nol berderajat 5 di F₅[x] yang bernilai 0 di seluruh F₅.</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial permutasi hanya disinggung sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan pemahaman dasar Bab 5 subbab E (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan x⁵ − x = 0 di F₅[x] karena nilainya nol untuk semua x ∈ {0, 1, 2, 3, 4}.</p>
  </details>
  <details>
  <summary><h3>E. Mereduksi eksponen elemen primitif dengan modulus yang salah</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi kekeliruan mereduksi eksponen α^k modulo q alih-alih modulo q − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkoreksi kekeliruan mereduksi eksponen α^k modulo q alih-alih modulo q − 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde grup perkalian |F_q×| = q − 1</li>
    <li>Contoh di F₈: α⁷ = 1 (bukan α⁸ = 1)</li>
    <li>Contoh di F₁₆: α¹⁵ = 1 (bukan α¹⁶ = 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap α ∈ F_q×, berlaku α^{q−1} = 1, sehingga α^k = α^{k mod (q−1)} (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran grup perkalian q − 1. 2. Bagi eksponen k dengan q − 1 dan ambil sisanya r. 3. Hitung α^r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₈ (q=8, q−1=7): α¹⁰ = α³ = α + 1 (jika salah pakai mod 8 akan mendapat α²!). Latihan: sederhanakan α³² dan α⁻⁵ di F₁₆ (q−1 = 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk elemen tak nol α ≠ 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi hitung pada Bab 8, 15, dan 18 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan α^{q} = 1 padahal α^q = α.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan pembagian polinom</h2></summary>
<p><strong>Catatan:</strong> Paket latihan bertahap untuk pembagian panjang, FPB Euclid, identitas Bézout, dan pencarian invers modulo polinomial di F₂, F₃, dan F₅.</p>
  <details>
  <summary><h3>A. Latihan pembagian panjang berulang di F₂[x] dan F₃[x]</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian pembagian q(x) dan sisa r(x) dengan verifikasi kembali f = qg + r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih ketelitian pembagian q(x) dan sisa r(x) dengan verifikasi kembali f = qg + r.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi derajat pembilang 4–6</li>
    <li>Pembagi derajat 2–3</li>
    <li>Wajib cek deg(r) < deg(g)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban valid bila f(x) = q(x)g(x) + r(x) di F_p[x] dan deg(r) < deg(g) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis suku dengan koefisien 0 secara rapi agar posisi sejajar. 2. Lakukan pembagian suku demi suku. 3. Kalikan kembali qg + r untuk memastikan sama dengan f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₂[x], bagi x⁵ + x² + 1 dengan x² + 1 → q = x³ + x + 1, r = x (cek: (x³+x+1)(x²+1)+x = x⁵+x³+x³+x+x²+1+x = x⁵+x²+1!). Latihan: bagi (a) x⁵ + x + 1 oleh x³ + x + 1 di F₂[x], (b) x⁴ + 2x² + 1 oleh x² + x + 2 di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa menggunakan variabel kedua.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 1 subbab B (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyisakan kolom untuk suku 0x^k saat membagi polinomial jarang.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menghitung FPB polinomial monik</h3></summary>
  <p><strong>Catatan:</strong> Mencari gcd(f, g) memakai algoritma Euclid dan menormalisasi hasil akhirnya menjadi monik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari gcd(f, g) memakai algoritma Euclid dan menormalisasi hasil akhirnya menjadi monik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan koprima (gcd = 1)</li>
    <li>Pasangan berfaktor persekutuan linear/kuadrat</li>
    <li>Normalisasi monik di F₃ dan F₅</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan hasil akhir selalu memiliki koefisien tertinggi 1 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi f dengan g. 2. Ulangi hingga sisa 0. 3. Kalikan sisa tak nol terakhir dengan invers koefisien tertingginya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₅[x], gcd(x³ + 1, x² − 1): x³+1 = x(x²−1) + (x+1); lalu x²−1 = (x−1)(x+1) + 0 → gcd = x + 1. Latihan: hitung gcd (a) x⁴ + x² + 1 dan x³ + 1 di F₂[x], (b) x³ + 2x² + x + 2 dan x² + 1 di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2 subbab B (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan gcd memiliki koefisien tertinggi 2 atau 3 di F₅[x].</p>
  </details>
  <details>
  <summary><h3>C. Latihan Euclid diperluas untuk mencari invers modulo</h3></summary>
  <p><strong>Catatan:</strong> Menentukan u(x) = g(x)⁻¹ mod m(x) dan memverifikasi bahwa u·g ≡ 1 (mod m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan u(x) = g(x)⁻¹ mod m(x) dan memverifikasi bahwa u·g ≡ 1 (mod m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invers di F₈ = F₂[x]/(x³ + x + 1)</li>
    <li>Invers di F₁₆ = F₂[x]/(x⁴ + x + 1)</li>
    <li>Invers di F₉ = F₃[x]/(x² + x + 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah menemukan u, selalu lakukan pengecekan langsung u·g mod m = 1 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan Euclid pada m dan g. 2. Substitusi mundur hingga 1 = vm + ug. 3. Reduksi u mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₂[x]/(x⁴ + x + 1), invers (x³ + 1): x⁴+x+1 = x(x³+1) + 1 → 1 = 1·(x⁴+x+1) + x(x³+1), sehingga inversnya adalah x! Latihan: cari invers dari (a) x² + x di F₂[x]/(x⁴ + x + 1), (b) x + 1 di F₃[x]/(x² + x + 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus elemen koprima terhadap modulus.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 15 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat substitusi mundur di F₃[x] dan F₅[x].</p>
  </details>
  <details>
  <summary><h3>D. Latihan menyelesaikan kongruensi polinomial dengan CRT</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan CRT pada dua atau tiga modulus saling prima di F_p[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan CRT pada dua atau tiga modulus saling prima di F_p[x].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Campuran modulus linear dan kuadrat</li>
    <li>Verifikasi substitusi kembali ke setiap kongruensi</li>
    <li>Pemeriksaan derajat < deg(M)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi akhir unik dalam rentang derajat < deg(m₁···m_k) (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua modulus saling prima. 2. Gunakan metode substitusi atau bobot M_iN_i. 3. Uji sisa di masing-masing modulus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₂[x], f ≡ x + 1 (mod x² + x + 1) dan f ≡ 0 (mod x): tulis f = x·t; maka xt ≡ x + 1 (mod x²+x+1). Karena x⁻¹ = x+1, diperoleh t = (x+1)² = x²+1 ≡ x (mod x²+x+1), sehingga f = x·x = x² (cek: x² mod x = 0 dan x² mod (x²+x+1) = x + 1). Latihan: selesaikan f ≡ 2 (mod x + 1) dan f ≡ x (mod x² + 1) di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 9 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan hasil akhir sudah berderajat kurang dari jumlah derajat modulus.</p>
  </details>
  <details>
  <summary><h3>E. Latihan interpolasi Lagrange atas F₅ dan F₇</h3></summary>
  <p><strong>Catatan:</strong> Menentukan polinomial unik berderajat < k yang melewati titik-titik data di lapangan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan polinomial unik berderajat < k yang melewati titik-titik data di lapangan prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>3 titik di F₅</li>
    <li>3 titik di F₇</li>
    <li>Pengecekan evaluasi seluruh titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f(x) = Σ y_i Π_{j≠i} (x − x_j)(x_i − x_j)⁻¹ di F_p[x] (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tiap basis L_i(x). 2. Jumlahkan y_i·L_i(x) dengan reduksi mod p. 3. Verifikasi f(x_i) = y_i untuk semua i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₇, titik (0, 3), (1, 0), (2, 1): L₀ = (x−1)(x−2)/2 = 4(x²+4x+2); L₂ = x(x−1)/2 = 4(x²+6x). Maka f = 3L₀ + L₂ = 5(x²+4x+2) + 4(x²+6x) = 2x² + 2x + 3 (cek: f(0)=3, f(1)=7≡0, f(2)=15≡1!). Latihan: cari polinomial kuadrat melalui (0, 1), (2, 3), (4, 0) di F₅.</p>
  <h4>Batas Cakupan</h4>
  <p>Maksimal 4 titik untuk perhitungan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 9 subbab B (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung penyebut sebagai bilangan pecahan rasional biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan faktorisasi polinom</h2></summary>
<p><strong>Catatan:</strong> Latihan menguji ketakteruraian, memfaktorkan polinomial di F₂[x], F₃[x], dan F₅[x], serta mengenali polinomial primitif.</p>
  <details>
  <summary><h3>A. Latihan menguji ketakteruraian derajat 2 dan 3</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah setiap polinomial yang diberikan tak teruraikan dengan memeriksa akarnya di F_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah setiap polinomial yang diberikan tak teruraikan dengan memeriksa akarnya di F_p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket soal di F₂, F₃, dan F₅</li>
    <li>Pemfaktoran langsung bila akar ditemukan</li>
    <li>Penulisan alasan lengkap bila tanpa akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deg(f) ∈ {2, 3}, ketiadaan akar di F_q tepat membuktikan ketakteruraian (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi f(a) untuk seluruh a ∈ F_p. 2. Bila f(a) = 0, bagi dengan (x − a). 3. Bila tak ada akar, simpulkan tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₃[x], f(x) = x³ + 2x² + 1: f(0)=1, f(1)=1, f(2)=8+8+1=17≡2 (semua ≠ 0) → tak teruraikan! Latihan: uji ketakteruraian (a) x³ + x + 2 di F₅[x], (b) x² + 3x + 4 di F₅[x], (c) x³ + x² + x + 1 di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup derajat ≥ 4 pada subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4 subbab B (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan x³ + x + 2 teruraikan tanpa menemukan satu pun akarnya.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menguji ketakteruraian derajat 4 di F₂[x] dan F₃[x]</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembagian oleh semua kuadrat tak teruraikan untuk memastikan ketakteruraian kuartik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pembagian oleh semua kuadrat tak teruraikan untuk memastikan ketakteruraian kuartik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di F₂[x]: uji faktor linear dan x² + x + 1</li>
    <li>Di F₃[x]: uji faktor linear dan 3 kuadrat tak teruraikan</li>
    <li>Penemuan faktorisasi (2 + 2) yang tersembunyi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuartik f tanpa akar tak teruraikan ⇔ tidak habis dibagi satu pun kuadrat monik tak teruraikan (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi akar di F_p. 2. Bagi dengan tiap kuadrat tak teruraikan dari tabel Bab 11. 3. Jika satu sisa 0, tulis faktorisasinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₂[x], f(x) = x⁴ + x³ + x² + 1: f(1)=0 (ada akar!). Cek f(x) = x⁴ + x² + 1: tanpa akar tetapi dibagi x² + x + 1 menghasilkan sisa 0. Latihan: uji apakah x⁴ + x + 2 di F₃[x] tak teruraikan (cek akar 0,1,2 lalu bagi oleh x²+1, x²+x+2, x²+2x+2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai algoritma Berlekamp.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ketelitian Bab 4 subbab C dan Bab 12 subbab C (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa f bisa terpecah menjadi dua kuadrat sama seperti (x² + 1)² di F₃[x].</p>
  </details>
  <details>
  <summary><h3>C. Latihan faktorisasi lengkap polinomial derajat 4–6</h3></summary>
  <p><strong>Catatan:</strong> Memfaktorkan polinomial gabungan menjadi produk faktor monik tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memfaktorkan polinomial gabungan menjadi produk faktor monik tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan pemisahan faktor bebas kuadrat dulu</li>
    <li>Pengujian akar berulang</li>
    <li>Perkalian balik untuk verifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap polinomial non-konstan atas F_p punya tepat satu faktorisasi monik tak teruraikan (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Keluarkan konstanta tertinggi. 2. Hitung gcd(f, f') untuk memeriksa faktor berulang. 3. Cari faktor linear lalu kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₂[x], faktorkan x⁶ + x⁵ + x⁴ + x² + x + 1: f(1)=0 memberi (x+1)(x⁵+x³+x²+1); pembagian ulang oleh (x+1) memberi (x⁴+x³+x+1) = (x+1)(x³+1) = (x+1)²(x²+x+1). Jadi faktorisasi lengkapnya adalah (x+1)⁴(x²+x+1) (cek: (x⁴+1)(x²+x+1) = x⁶+x⁵+x⁴+x²+x+1). Latihan: faktorkan lengkap (a) x⁵ + x⁴ + x³ + x² + x + 1 di F₂[x], (b) x⁴ − 1 di F₅[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga derajat 6 untuk pengerjaan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 5 (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti ketika masih terdapat faktor x³ + 1 yang sebenarnya masih terpecah menjadi (x+1)(x²+x+1).</p>
  </details>
  <details>
  <summary><h3>D. Latihan membedakan tak teruraikan dan primitif</h3></summary>
  <p><strong>Catatan:</strong> Menentukan orde akar α dari polinomial tak teruraikan f(x) untuk menguji sifat primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan orde akar α dari polinomial tak teruraikan f(x) untuk menguji sifat primitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian pembagi sejati dari q^n − 1</li>
    <li>Contoh di F₈, F₉, dan F₁₆</li>
    <li>Menemukan minimal satu polinomial primitif per ukuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f(x) monik tak teruraikan derajat n bersifat primitif ⇔ x^d ≢ 1 (mod f) untuk semua pembagi sejati d | (qⁿ − 1) (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung N = qⁿ − 1 dan faktor prima p_i | N. 2. Uji x^{N/p_i} mod f. 3. Jika tidak ada yang ≡ 1, f terbukti primitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di F₃[x], uji f = x² + x + 2 (N = 8, satu-satunya pembagi maksimal = 4): x² = 2x + 1, x⁴ = (2x+1)² = 4x²+4x+1 ≡ x²+x+1 = (2x+1)+x+1 = 2 ≠ 1! Jadi x² + x + 2 primitif! Latihan: uji apakah x² + 2x + 2 primitif di F₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk N besar diperlukan komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4 subbab E (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya x² dan x³ tanpa memakai semua pembagi maksimal N/p_i.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menghitung cacah I_q(n) dan P_q(n)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung I_q(n) dengan inversi Möbius dan membandingkannya dengan banyak polinomial primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung I_q(n) dengan inversi Möbius dan membandingkannya dengan banyak polinomial primitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung I₂(7), I₂(8), I₃(4)</li>
    <li>Menghitung P₂(7), P₂(8), P₃(4)</li>
    <li>Verifikasi bahwa P_q(n) ≤ I_q(n)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_q(n) = (1/n) Σ_{d|n} μ(n/d) q^d dan P_q(n) = φ(qⁿ − 1)/n (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan semua pembagi d | n untuk I_q(n). 2. Faktorkan qⁿ − 1 untuk φ(qⁿ − 1). 3. Bandingkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: I₂(7) = (128 − 2)/7 = 18; karena 127 prima, P₂(7) = 126/7 = 18 (semua 18 polinomial derajat 7 di F₂[x] adalah primitif!). Latihan: hitung I₂(8) dan P₂(8) lalu jelaskan selisihnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan tabel untuk n > 8.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4.D dan Bab 11.E (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi suku d = 4 saat menghitung I₂(8) = (2⁸ − 2⁴)/8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita membangun lapangan kecil</h2></summary>
<p><strong>Catatan:</strong> Menerapkan konstruksi lapangan hingga pada skenario praktis kecil: aritmetika chip biner 2–3 bit, penjadwalan turnamen/desain blok, dan kode pengecekan galat sederhana.</p>
  <details>
  <summary><h3>A. Perancang register geser (LFSR) 3-bit dengan periode maksimal 7</h3></summary>
  <p><strong>Catatan:</strong> Memilih polinomial umpan balik primitif di F₂[x] agar register 3-bit mengunjungi semua 7 keadaan tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih polinomial umpan balik primitif di F₂[x] agar register 3-bit mengunjungi semua 7 keadaan tak nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan state register (s₂, s₁, s₀) dengan perkalian oleh α di F₈</li>
    <li>Pemilihan x³ + x + 1 (periode 7)</li>
    <li>Verifikasi urutan 7 state unik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LFSR n-bit menghasilkan periode maksimal 2ⁿ − 1 jika dan hanya jika polinomial koneksinya bersifat primitif di F₂[x] (Lidl &amp; Niederreiter, 2008, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih polinomial primitif derajat 3 dari Bab 11. 2. Tulis aturan geser s_{k+3} = s_{k+1} ⊕ s_k. 3. Mulai dari (0, 0, 1) dan catat hingga berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan jendela state (s_k, s_{k+1}, s_{k+2}) dan aturan s_{k+3} = s_{k+1} ⊕ s_k, urutannya: (001) → (010) → (101) → (011) → (111) → (110) → (100) → kembali (001) (tepat 7 keadaan unik). Latihan: susun urutan 7 keadaan untuk polinomial primitif x³ + x² + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kriptanalisis LFSR (Berlekamp–Massey) berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi nyata langsung F₈ (Bab 8.B) (Lidl &amp; Niederreiter, 2008, Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai LFSR dari state (000) sehingga terjebak di state nol selamanya.</p>
  </details>
  <details>
  <summary><h3>B. Membangun tabel perkalian aritmetika 2-bit (F₄) untuk protokol kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengemas F₄ sebagai operasi logika XOR dan AND sederhana pada pasangan bit 00, 01, 10, 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengemas F₄ sebagai operasi logika XOR dan AND sederhana pada pasangan bit 00, 01, 10, 11.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan 0→00, 1→01, α→10, α+1→11</li>
    <li>Tabel tambah = XOR 2-bit</li>
    <li>Tabel kali &amp; invers dengan modulus x² + x + 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap protokol yang membutuhkan pembagian aman pada 4 simbol harus memakai F₄, bukan Z₄ (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan modulus x² + x + 1. 2. Isi tabel 4×4 tambah (XOR) dan kali. 3. Pastikan setiap baris tak nol memuat angka 1 tepat sekali (invers).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel kali F₄: (10)×(11) = (01) dan (10)×(10) = (11). Semua elemen tak nol punya invers. Latihan: buat mini-protokol penjumlahan dan pembagian dua simbol 2-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk 2-bit (konsep serupa dipakai pada 8-bit F₂₅₆).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 8.A (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penjumlahan biner dengan carry sehingga melanggar karakteristik 2.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan kode deteksi galat sederhana (CRC) atas F₂[x]</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pesan biner sebagai polinomial M(x) ∈ F₂[x] dan menghitung sisa bagi terhadap generator G(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan pesan biner sebagai polinomial M(x) ∈ F₂[x] dan menghitung sisa bagi terhadap generator G(x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Geser pesan dengan x^r (menambah r bit nol)</li>
    <li>Hitung checksum R(x) = x^r M(x) mod G(x)</li>
    <li>Transmisi frame T(x) = x^r M(x) + R(x) habis dibagi G(x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frame T(x) bebas galat terdeteksi jika T(x) ≡ 0 (mod G(x)) di F₂[x] (Lidl &amp; Niederreiter, 2008, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah bit pesan ke polinomial F₂[x]. 2. Kalikan x^r lalu bagi dengan G(x). 3. Tempelkan sisa R(x) di ekor pesan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesan 1101 (x³+x²+1) dengan generator G = x³ + x + 1 (r=3): x⁶+x⁵+x³ mod (x³+x+1). Cek: sisa R(x) = 1 → bit CRC 001, frame terkirim 1101001. Latihan: hitung CRC-3 dari pesan 1011 dengan generator x³ + x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan standar CRC-32 industri secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kegunaan langsung pembagian polinomial F₂[x] (Lidl &amp; Niederreiter, 2008, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan penjumlahan biner biasa alih-alih XOR saat menempelkan R(x).</p>
  </details>
  <details>
  <summary><h3>D. Membangun persegi Latin ortogonal dari F₄ atau F₅</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan elemen F_q untuk membangun persegi Latin yang saling ortogonal (aplikasi desain eksperimen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan elemen F_q untuk membangun persegi Latin yang saling ortogonal (aplikasi desain eksperimen).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus L_a(i, j) = a·i + j di F_q untuk a ∈ F_q×</li>
    <li>Bukti setiap pasangan L_a, L_b (a ≠ b) ortogonal</li>
    <li>Kegunaan ukuran q = pⁿ (menghasilkan tepat q − 1 persegi saling ortogonal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap lapangan hingga F_q, terdapat tepat q − 1 persegi Latin berordo q yang saling ortogonal (MOLS) (Lidl &amp; Niederreiter, 2008, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan indeks baris dan kolom dengan elemen F_q. 2. Untuk setiap a ≠ 0, isi sel (i, j) dengan a·i + j di F_q. 3. Periksa semua pasangan (L_a, L_b) muncul tepat sekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk q = 4 (F₄), kita memperoleh 3 persegi Latin 4×4 yang saling ortogonal menggunakan a ∈ {1, α, α+1} — sesuatu yang MUSTAHIL dilakukan dengan Z₄! Latihan: tuliskan kedua persegi Latin ortogonal 3×3 dari F₃ (a = 1 dan a = 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Euler (ketiadaan 2 MOLS orde 6) dicatat sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat luar biasa eksistensi F₄ atas Z₄ (Lidl &amp; Niederreiter, 2008, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai rumus yang sama di Z₄ (gagal karena 2·i + j tidak membentuk persegi Latin).</p>
  </details>
  <details>
  <summary><h3>E. Menentukan lapangan terkecil yang mendukung kebutuhan ukuran data</h3></summary>
  <p><strong>Catatan:</strong> Memilih ukuran F_{p^n} minimal untuk kebutuhan sistem tertentu (minimal N simbol unik dengan pembagian aman).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih ukuran F_{p^n} minimal untuk kebutuhan sistem tertentu (minimal N simbol unik dengan pembagian aman).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah: butuh minimal N = 6, 10, 12, atau 20 simbol</li>
    <li>Solusi: pilih p^n ≥ N terkecil</li>
    <li>Pilihan biner (2^n ≥ N) untuk efisiensi perangkat keras</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena tidak ada lapangan berorde 6, 10, atau 12, aplikasi wajib memilih lapangan berorde pⁿ ≥ N (misal F₇ atau F₈ untuk N = 6) (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah simbol N. 2. Jika butuh sistem biner, cari 2ⁿ ≥ N. 3. Jika hanya butuh ukuran terkecil umum, cari pⁿ ≥ N terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 12 warna dengan pembagian lapangan: ukuran terkecil adalah F₁₃ (prima) atau F₁₆ (biner 4-bit). Latihan: tentukan lapangan terkecil (umum &amp; biner) untuk N = 22 dan N = 30 simbol.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek latensi perangkat keras di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 16 tentang taksiran ukuran lapangan (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Z₁₂ atau Z₁₀ sebagai lapangan karena nilainya pas dengan kebutuhan jumlah simbol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir banyak elemen lapangan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kepadatan dan distribusi ukuran lapangan hingga, banyaknya polinomial tak teruraikan, serta peluang menemukan polinomial primitif secara acak.</p>
  <details>
  <summary><h3>A. Kepadatan ukuran p^n di antara bilangan bulat hingga M</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa banyak ukuran lapangan hingga valid (prima + pangkat prima) yang berada di rentang [2, M].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung berapa banyak ukuran lapangan hingga valid (prima + pangkat prima) yang berada di rentang [2, M].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontribusi prima: ≈ M / ln(M)</li>
    <li>Kontribusi pangkat prima sejati (n ≥ 2): O(√M / ln M)</li>
    <li>Mayoritas mutlak lapangan hingga berukuran prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk M besar, cacah ukuran lapangan hingga q ≤ M didominasi oleh bilangan prima: π(M) + O(√M) (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung semua prima ≤ M. 2. Tambahkan kuadrat prima (4, 9, 25, ...), kubus prima (8, 27, ...), dst. 3. Bandingkan dengan M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk M = 30: prima = 10 buah (2,3,5,7,11,13,17,19,23,29); pangkat prima sejati = 6 buah (4,8,9,16,25,27). Total = 16 dari 29 bilangan! Latihan: hitung banyak ukuran lapangan hingga valid antara 31 dan 64.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji pembuktian Teorema Bilangan Prima.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 6 subbab B (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 1 atau bilangan komposit dengan ≥ 2 faktor prima berbeda (seperti 6, 12, 18) sebagai ukuran lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Asimtotik I_q(n) ≈ q^n / n</h3></summary>
  <p><strong>Catatan:</strong> Menaksir seberapa sering sebuah polinomial monik acak berderajat n atas F_q bersifat tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir seberapa sering sebuah polinomial monik acak berderajat n atas F_q bersifat tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku dominan rumus Möbius: q^n / n</li>
    <li>Galat relatif O(q^{-n/2})</li>
    <li>Peluang memilih acak polinomial monik tak teruraikan ≈ 1/n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n tetap dan q besar (atau n besar), I_q(n) = (1/n)qⁿ + O(q^{n/2}/n), sehingga peluang tak teruraikan ≈ 1/n (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil total polinomial monik derajat n (qⁿ buah). 2. Bagi dengan n untuk menaksir I_q(n). 3. Artinya rata-rata diperlukan sekitar n kali percobaan acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk q = 2, n = 10: total monik = 1024; taksiran 1024/10 ≈ 102; nilai eksak I₂(10) = (1024 − 32 − 4 + 2)/10 = 99! Latihan: taksir I₂(12) dan bandingkan dengan nilai eksaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan optimasi menyingkirkan polinomial dengan suku konstan 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan efisiensi pembangkitan lapangan besar secara acak (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peluang tak teruraikan menurun secara eksponensial seperti 1/2^n.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir peluang polinomial primitif dari φ(q^n − 1)/(n·q^n)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kepadatan polinomial primitif terhadap semua polinomial tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kepadatan polinomial primitif terhadap semua polinomial tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio primitif terhadap tak teruraikan ≈ φ(q^n − 1) / (q^n − 1)</li>
    <li>Selalu > 1 / (c·ln ln q^n)</li>
    <li>Perbandingan saat q^n − 1 prima vs sangat komposit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio polinomial primitif di antara polinomial tak teruraikan berderajat n mendekati φ(qⁿ − 1)/(qⁿ − 1) (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio φ(N)/N dengan N = qⁿ − 1. 2. Kalikan dengan 1/n untuk peluang dari semua monik acak. 3. Amati faktor prima kecil (2, 3, 5) yang menurunkan rasio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk F_{2^8} (N = 255 = 3·5·17): φ(255) = 128, I₂(8) = 30, P₂(8) = 16; tepat lebih dari setengah (16/30 ≈ 53%) polinomial tak teruraikan derajat 8 adalah primitif! Latihan: hitung rasio P₂(n)/I₂(n) untuk n = 5 dan n = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bawah analitik fungsi Euler tidak dibuktikan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 11 subbab E (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira polinomial primitif amat langka dan sulit ditemukan secara acak.</p>
  </details>
  <details>
  <summary><h3>D. Taksiran ukuran pasangan representasi pada perkalian F_{q^n}</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan memori bit dan jumlah perkalian dasar saat menyimpan elemen F_{p^n}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan memori bit dan jumlah perkalian dasar saat menyimpan elemen F_{p^n}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memori satu elemen = ⌈n · log₂(p)⌉ bit</li>
    <li>Perkalian naif: O(n²) operasi di F_p</li>
    <li>Perbandingan F_{2^8} (8 bit) vs F_{257} (9 bit)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap elemen F_{p^n} memerlukan tepat n simbol F_p, atau ≈ n·log₂(p) bit penyimpanan (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran representasi satu elemen dalam bit. 2. Hitung ukuran tabel kali penuh: q² elemen (tidak praktis bila q > 2¹⁰). 3. Bandingkan dengan tabel log/antilog: 2q elemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk F₂₅₆ (2⁸): tabel kali penuh butuh 65.536 byte, sedangkan tabel log+antilog hanya butuh 512 byte! Untuk F_{2^{16}}: tabel kali penuh butuh 8 GB, sementara tabel log hanya 256 KB. Latihan: hitung ukuran tabel log/antilog untuk F_{2^{12}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi hardware bit-slicing berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi alasan praktis penggunaan eksponen di Bab 8 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan ukuran tabel kali dengan 1 byte tanpa menghitung lebar bit yang dibutuhkan.</p>
  </details>
  <details>
  <summary><h3>E. Taksiran jumlah sublapangan dan rantai ekstensi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan banyak pembagi τ(n) untuk menentukan kekayaan struktur sublapangan F_{p^n}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan banyak pembagi τ(n) untuk menentukan kekayaan struktur sublapangan F_{p^n}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak sublapangan F_{p^n} tepat sama dengan τ(n)</li>
    <li>Kasus n prima: hanya ada F_p dan F_{p^n} (tanpa sublapangan antara)</li>
    <li>Kasus n sangat komposit (misal n = 12): memiliki 6 sublapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya sublapangan dari F_{p^n} tepat sama dengan fungsi cacah pembagi τ(n) (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan n menjadi p₁^{a₁}···p_r^{a_r}. 2. Hitung τ(n) = Π(a_i + 1). 3. Nilai inilah jumlah persis sublapangan F_{p^n}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>F_{2^8} (n = 8 = 2³) punya τ(8) = 4 sublapangan (F₂, F₄, F₁₆, F₂₅₆). F_{2^{11}} (n = 11 prima) hanya punya τ(11) = 2 sublapangan! Latihan: hitung banyak sublapangan dari F_{3^{12}} dan F_{2^{30}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup Galois Gal(F_{p^n}/F_p) ≅ Z/nZ secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian kuantitatif sebelum Bab 17 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis banyak sublapangan F_{p^n} sebagai τ(p^n) alih-alih τ(n).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Polinomial dan bilangan bulat</h2></summary>
<p><strong>Catatan:</strong> Membandingkan Z[x] dengan F_p[x] dan menunjukkan bagaimana mereduksi polinomial bulat modulo prima p membantu membuktikan ketakteruraian di Q[x].</p>
  <details>
  <summary><h3>A. Lema Gauss dan perbedaan Z[x] versus Q[x]</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep polinomial primitif di Z[x] (gcd koefisien = 1) dan kesetaraan ketakteruraian di Z[x] dan Q[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep polinomial primitif di Z[x] (gcd koefisien = 1) dan kesetaraan ketakteruraian di Z[x] dan Q[x].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konten cont(f) = gcd semua koefisien</li>
    <li>Lema Gauss: produk dua polinomial primitif tetap primitif</li>
    <li>Konsekuensi: f primitif teruraikan di Q[x] ⇔ teruraikan di Z[x]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial primitif f ∈ Z[x] tak teruraikan di Q[x] jika dan hanya jika tak teruraikan di Z[x] (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan f ∈ Z[x] dengan gcd koefisien 1. 2. Gunakan Lema Gauss untuk membatasi pencarian faktor pada koefisien bulat saja. 3. Manfaatkan reduksi mod p pada subbab B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x² + 3x + 5 di Q[x], cukup periksa kemungkinan faktor (x ± 1)(x ± 5) di Z[x]; karena tidak cocok, f tak teruraikan di Q[x]. Latihan: uji apakah 2x² + 5x + 2 primitif dan faktorkan di Z[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada polinomial satu variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani kembali aljabar bilangan bulat dengan F_p[x] (Lidl &amp; Niederreiter, 2008, Bab 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menamakan polinomial primitif di Z[x] sama artinya dengan polinomial primitif di F_q[x] (istilah sama, makna berbeda!).</p>
  </details>
  <details>
  <summary><h3>B. Uji ketakteruraian reduksi modulo prima p</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika f ∈ Z[x] monik dan f mod p tak teruraikan di F_p[x], maka f pasti tak teruraikan di Q[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika f ∈ Z[x] monik dan f mod p tak teruraikan di F_p[x], maka f pasti tak teruraikan di Q[x].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: p tidak membagi koefisien tertinggi f</li>
    <li>Prinsip kontraposisi: faktorisasi di Z[x] turun menjadi faktorisasi di F_p[x]</li>
    <li>Peringatan: kebalikannya GAGAL (x⁴ + 1 teruraikan di semua F_p!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f ∈ Z[x] monik dan f̄ ∈ F_p[x] tak teruraikan atas F_p, maka f tak teruraikan atas Q (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih prima p kecil yang tidak membagi koefisien tertinggi. 2. Reduksi koefisien f mod p. 3. Uji ketakteruraian f̄ di F_p[x] (Bab 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji f(x) = x³ + 5x + 3 di Q[x] dengan mod 2: menjadi x³ + x + 1, yang tak teruraikan di F₂[x]! Jadi f seketika terbukti tak teruraikan di Q[x]. Latihan: buktikan x⁴ + 3x + 1 tak teruraikan di Q[x] memakai reduksi mod 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji pengangkatan Hensel (Hensel lifting).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan daya pakai terbesar F_p[x] dalam aljabar biasa (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan f teruraikan di Q[x] hanya karena f mod p teruraikan untuk satu prima p.</p>
  </details>
  <details>
  <summary><h3>C. Pengecualian terkenal: x⁴ + 1 teruraikan di setiap F_p</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa x⁴ + 1 tak teruraikan di Q[x] namun teruraikan di setiap lapangan hingga F_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa x⁴ + 1 tak teruraikan di Q[x] namun teruraikan di setiap lapangan hingga F_p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada p = 2: x⁴ + 1 = (x + 1)⁴</li>
    <li>Pada p ganjil: salah satu dari −1, 2, atau −2 adalah kuadrat mod p</li>
    <li>Tiga identitas pemfaktoran kuadratik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan prima p, polinomial x⁴ + 1 selalu dapat difaktorkan menjadi faktor berderajat ≤ 2 di F_p[x] (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika −1 = a² mod p: x⁴ + 1 = (x² − a)(x² + a). 2. Jika 2 = b² mod p: x⁴ + 1 = (x² − bx + 1)(x² + bx + 1). 3. Jika −2 = c² mod p: x⁴ + 1 = (x² − cx − 1)(x² + cx − 1). 4. Salah satu dari (−1, 2, −2) pasti kuadrat mod p karena (−1)(2) = −2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F₃: −2 ≡ 1 = 1² → x⁴ + 1 = (x² − x − 1)(x² + x − 1) = (x² + 2x + 2)(x² + x + 2)! Di F₅: −1 ≡ 4 = 2² → (x² − 2)(x² + 2) = (x² + 3)(x² + 2). Latihan: faktorkan x⁴ + 1 di F₇[x] (gunakan 2 ≡ 3² mod 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan sifat perkalian simbol Legendre dari Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan klasik atas batas uji reduksi mod p (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menguji prima p lebih besar sambil berharap x⁴ + 1 akan tak teruraikan di suatu F_p.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Eisenstein sebagai pelengkap uji mod p</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kriteria Eisenstein dan membandingkannya dengan kondisi mod p (f̄ = a_n x^n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan kriteria Eisenstein dan membandingkannya dengan kondisi mod p (f̄ = a_n x^n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat: p ∤ a_n, p | a_i (i < n), p² ∤ a_0</li>
    <li>Contoh polinomial siklotomik Φ_p(x) = (x^p − 1)/(x − 1) lewat geseran x ↦ x + 1</li>
    <li>Kapan memakai Eisenstein vs uji tak teruraikan mod p</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat prima p yang memenuhi ketiga syarat Eisenstein pada f ∈ Z[x], maka f tak teruraikan di Q[x] (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari prima p yang membagi semua koefisien kecuali yang tertinggi. 2. Pastikan p² tidak membagi konstanta. 3. Bila gagal, coba substitusi x ← x + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan x⁴ + 1 tak teruraikan di Q[x]: substitusi x = y + 1 memberi y⁴ + 4y³ + 6y² + 4y + 2, memenuhi Eisenstein dengan p = 2! Latihan: gunakan Eisenstein untuk membuktikan x⁵ + 12x² − 6x + 18 tak teruraikan di Q[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan fokus utama buku (sekadar pembanding).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab B–C (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa syarat p² ∤ a₀ sehingga salah menyimpulkan x² + 4 tak teruraikan (padahal tetap tak teruraikan di Q tapi gagal syarat Eisenstein).</p>
  </details>
  <details>
  <summary><h3>E. Kaitan F_p[x] dengan teori bilangan aljabar (Teorema Kummer–Dedekind)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara intuitif bagaimana pemfaktoran polinomial minimal f(x) mod p mencerminkan penguraian bilangan prima p di O_{Q(√d)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara intuitif bagaimana pemfaktoran polinomial minimal f(x) mod p mencerminkan penguraian bilangan prima p di O_{Q(√d)}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Z[√d], f(x) = x² − d</li>
    <li>Split: x² − d terpecah menjadi dua linear mod p</li>
    <li>Inert: x² − d tak teruraikan mod p; Ramified: x² − d = (x − a)² mod p</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola faktorisasi polinomial minimal mod p langsung menentukan apakah prima rasional p terurai, bercabang, atau inert dalam gelanggang bilangan bulat kuadrat (Stewart &amp; Tall, 2025, Bab 21).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil polinomial x² − d (atau x² − x − (d−1)/4 saat d ≡ 1 mod 4). 2. Faktorkan di F_p[x]. 3. Cocokkan derajat dan multiplisitasnya dengan Buku 31.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z[√2], f(x) = x² − 2: di F₇, x² − 2 = (x − 3)(x + 3) (7 split!); di F₅, tak teruraikan (5 inert!); di F₂, x² (2 ramified!). Cocok tepat dengan Bab 18.D Buku 31! Latihan: uji p = 3, 5, 7 pada f(x) = x² + 1 untuk Z[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar konseptual; bukti umum untuk ekstensi derajat tinggi di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 31 dan Buku 32 secara langsung (Stewart &amp; Tall, 2025, Bab 21).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan x² − d alih-alih polinomial minimal ω ketika d ≡ 1 (mod 4) dan p = 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus faktorisasi polinom modulo dua</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus terpadu pada F₂[x]: menguasai teknik faktorisasi cepat, identifikasi seluruh polinomial tak teruraikan hingga derajat 5, pembuktian kelengkapan, dan sintesis akhir menuju Buku 33.</p>
  <details>
  <summary><h3>A. Ciri cepat keterbagian di F₂[x]: x, (x+1), dan (x²+x+1)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tiga aturan saring instan untuk membuang polinomial yang dapat teruraikan di F₂[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tiga aturan saring instan untuk membuang polinomial yang dapat teruraikan di F₂[x].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>f(0) = 0 ⇔ suku konstan 0 ⇔ x | f</li>
    <li>f(1) = 0 ⇔ banyak suku genap ⇔ (x + 1) | f</li>
    <li>Sifat (x² + x + 1) | f ⇔ jumlah koefisien berdasarkan indeks mod 3 bernilai sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di F₂[x], f habis dibagi x² + x + 1 jika dan hanya jika sisa pembagian f oleh x³ − 1 bernilai 0 atau x² + x + 1 (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buang polinomial bersuku konstan 0. 2. Buang polinomial berjumlah suku genap. 3. Untuk derajat ≥ 4, reduksi eksponen mod 3 (ganti x³ → 1) untuk mengecek keterbagian oleh x² + x + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji f(x) = x⁶ + x⁴ + x³ + x + 1: suku konstan 1, banyak suku 5 (ganjil). Reduksi eksponen mod 3: x⁶→1, x⁴→x, x³→1, x→x, 1→1, jumlah = 1+x+1+x+1 = 1 ≠ 0 dan ≠ x²+x+1 → tidak habis dibagi x² + x + 1! Latihan: gunakan aturan mod 3 ini pada x⁷ + x⁴ + x² + x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus karakteristik 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1, 4, dan 14 pada objek F₂[x] (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua polinomial dengan banyak suku ganjil pasti tak teruraikan.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi lengkap seluruh polinomial derajat 1–4 di F₂[x]</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta lengkap bagaimana setiap polinomial berderajat ≤ 4 di F₂[x] terurai menjadi faktor tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan peta lengkap bagaimana setiap polinomial berderajat ≤ 4 di F₂[x] terurai menjadi faktor tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>2 buah derajat 1, 4 buah derajat 2, 8 buah derajat 3, 16 buah derajat 4</li>
    <li>Verifikasi bahwa tepat 2, 1, 2, 3 buah masing-masing tak teruraikan</li>
    <li>Pengelompokan sisa polinomial ke dalam pola derajat (1+1, 1+2, 2+2, 1+3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di F₂[x], dari 16 polinomial derajat 4: 8 habis dibagi x, 4 bersuku genap (habis dibagi x+1), 1 berupa (x²+x+1)², dan tepat 3 sisanya tak teruraikan (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh polinomial tanpa akar (suku konstan 1, suku ganjil: hanya 4 buah). 2. Kurangi x⁴ + x² + 1 = (x² + x + 1)². 3. Tersisa tepat 3 polinomial tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga polinomial derajat 4 tak teruraikan di F₂[x] adalah x⁴ + x + 1, x⁴ + x³ + 1, dan x⁴ + x³ + x² + x + 1. Latihan: faktorkan seluruh 4 polinomial derajat 3 yang punya suku konstan 1 dan banyak suku genap (misal x³ + 1, x³ + x² + x + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi visual ringkas untuk derajat ≤ 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus verifikasi Bab 11 subbab A (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan trinomial vs pentanomial (jumlah suku 3 dan 5 keduanya ganjil).</p>
  </details>
  <details>
  <summary><h3>C. Mencari seluruh 6 polinomial derajat 5 tak teruraikan di F₂[x]</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur eliminasi tuntas untuk mengidentifikasi tepat I₂(5) = 6 polinomial kuintik tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur eliminasi tuntas untuk mengidentifikasi tepat I₂(5) = 6 polinomial kuintik tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari 32 polinomial derajat 5, hanya 8 yang bersuku konstan 1 dan banyak suku ganjil</li>
    <li>Faktorisasi (2 + 3): hanya ada 2 produk mungkin: (x²+x+1)(x³+x+1) dan (x²+x+1)(x³+x²+1)</li>
    <li>8 − 2 = tepat 6 polinomial tak teruraikan!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 2⁵ − 2 = 30 dan 30/5 = 6, maka seluruh 6 polinomial derajat 5 tak teruraikan juga bersifat primitif (orde 31 prima!) (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih 8 polinomial kuintik bersuku konstan 1 dan banyak suku ganjil. 2. Hitung dua hasil kali (x²+x+1)(x³+x+1) = x⁵+x⁴+1 dan (x²+x+1)(x³+x²+1) = x⁵+x+1. 3. Hapus keduanya dari daftar 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Enam polinomial primitif derajat 5 yang tersisa adalah: x⁵+x²+1, x⁵+x³+1, x⁵+x⁴+x²+x+1, x⁵+x⁴+x³+x+1, x⁵+x⁴+x³+x²+1, dan x⁵+x³+x²+x+1! Latihan: verifikasi dengan aturan mod 3 bahwa x⁵ + x² + 1 tidak habis dibagi x² + x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Derajat 6 hanya ditunjukkan lewat rumus I₂(6) = 9.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak latihan eliminasi di F₂[x] (Lidl &amp; Niederreiter, 2008, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan salah satu pentanomial sehingga hanya menemukan 5 buah.</p>
  </details>
  <details>
  <summary><h3>D. Faktorisasi x^n − 1 di F₂[x] untuk n = 3, 5, 7, 9, 15</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan faktorisasi x^n − 1 (penting untuk kode siklik) dengan polinomial tak teruraikan di atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan faktorisasi x^n − 1 (penting untuk kode siklik) dengan polinomial tak teruraikan di atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x³ + 1 = (x+1)(x²+x+1)</li>
    <li>x⁷ + 1 = (x+1)(x³+x+1)(x³+x²+1)</li>
    <li>x¹⁵ + 1 = (x+1)(x²+x+1)(x⁴+x+1)(x⁴+x³+1)(x⁴+x³+x²+x+1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di F₂[x], faktorisasi x^n − 1 untuk n ganjil tidak memiliki faktor berulang (bebas kuadrat) karena gcd(x^n − 1, nx^{n−1}) = 1 (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa n ganjil agar bebas kuadrat. 2. Untuk n = 2^k − 1, kalikan semua polinomial tak teruraikan berderajat d | k. 3. Periksa total derajat = n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x¹⁵ + 1: cek total derajat 1 + 2 + 4 + 4 + 4 = 15! Setiap pembagi g(x) | (x¹⁵ + 1) menghasilkan kode siklik sepanjang 15 bit (termasuk kode BCH/Hamming). Latihan: faktorkan x⁹ + 1 di F₂[x] (petunjuk: ada 1 derajat 1, 1 derajat 2, dan 1 derajat 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori pengkodean siklik penuh dirujuk ke bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 5.C dan Bab 10.E dalam satu kajian akhir (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus bebas kuadrat pada n genap (misal x⁴ + 1 = (x+1)⁴ memiliki multiplisitas 4).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis dan transisi menuju Buku 33 (Geometri Bilangan)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kompetensi polinomial dan lapangan hingga serta membuka pintu ke topik kisi dan Teorema Minkowski di Buku 33.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kompetensi polinomial dan lapangan hingga serta membuka pintu ke topik kisi dan Teorema Minkowski di Buku 33.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekapitulasi paralel Z ↔ F[x] ↔ O_{Q(√d)}</li>
    <li>Peran struktur diskrit menuju ruang vektor dan kisi</li>
    <li>Daftar pustaka dan kesiapan membaca Buku 33</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapangan kuadrat (Buku 31) dan lapangan hingga (Buku 32) sama-sama merupakan perluasan polinomial kuosien F[x]/(f(x)) (Lidl &amp; Niederreiter, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan mampu membangun F₄, F₈, F₉, F₁₆ tanpa melihat tabel. 2. Pahami perbedaan karakteristik p dan ukuran q. 3. Lanjut ke Geometri Bilangan di Buku 33.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan modal Z, F[x], dan O_{Q(√d)}, Buku 33 akan memetakan elemen bulat aljabar ke titik kisi di Rⁿ untuk membuktikan eksistensi elemen bernorma kecil melalui volume cembung! Latihan: gambarkan posisi elemen {0, 1, α, α+1} di bidang abstrak sebagai perbandingan dengan kisi Z².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang materi teknis Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Blueprint Buku 32 sekaligus jembatan menuju Buku 33 (Lidl &amp; Niederreiter, 2008; Stewart &amp; Tall, 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konsep jarak Euclidean berlaku langsung di atas F_q (di atas F_q dipakai bobot Hamming, bukan jarak Euclidean).</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Lidl, R., &amp; Niederreiter, H. (2008). <em>Finite Fields</em> (2nd ed.). Cambridge University Press. ISBN 978-0-521-06567-2. URL: https://www.cambridge.org/gb/universitypress/subjects/mathematics/algebra/finite-fields-2nd-edition</li>
  <li>Stewart, I., &amp; Tall, D. (2025). <em>Algebraic Number Theory and Fermat's Last Theorem</em> (5th ed.). Chapman &amp; Hall / Routledge. ISBN 978-1-032-61093-1. URL: https://www.routledge.com/Algebraic-Number-Theory-and-Fermats-Last-Theorem/Stewart-Tall/p/book/9781032610931</li>
</ol>
