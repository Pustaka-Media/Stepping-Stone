<h1>Tripel Pythagoras dan Persamaan Kuadrat Ternari</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Buku 21 mengupas tuntas tripel Pythagoras primitif dan umum, rumus parametrik Euclid, pohon ternari Berggren–Barning–Hall, masalah invers sisi tertentu, asimtotik pencacahan Lehmer (1900), titik rasional lingkaran satuan, persamaan kuadrat ternari diagonal ax² + by² + cz² = 0 beserta Teorema Legendre, serta pendekatan bilangan bulat Gauss ℤ[i]. Persamaan Diophantine linear dibahas di Buku 20, teorema jumlah dua/tiga/empat kuadrat di Buku 22, dan metode turun-tak-hingga Fermat di Buku 23.</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Tripel Pythagoras dan Klasifikasi Paritas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan Diophantine kuadratik a² + b² = c², perbedaan tripel primitif dan non-primitif, serta kendala paritas dan kongruensi modulo 3, 4, dan 5.</p>

  <details>
  <summary><h3>A. Definisi tripel Pythagoras atas bilangan bulat positif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.A ialah definisi tripel pythagoras atas bilangan bulat positif dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan himpunan solusi bulat positif (a, b, c) dari persamaan a² + b² = c² serta konvensi penulisan urutan sisi siku-siku dan hipotenusa.</p>
  <h4>Poin bahasan</h4><p>Definisi tripel Pythagoras, sifat simetri (a, b, c) ↔ (b, a, c), dan skala kelipatan (ka, kb, kc).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k ∈ ℤ+, jika a² + b² = c² maka (ka)² + (kb)² = (kc)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa (3, 4, 5), (6, 8, 10), dan (9, 12, 15) memenuhi a² + b² = c².</p>
  <h4>Contoh &amp; latihan</h4><p>3²+4²=25=5²; 6²+8²=100=10²; 9²+12²=225=15². Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Persamaan a² + b² = c² di sini dibatasi pada bilangan bulat positif, bukan bilangan real umum.</p>
  <h4>Keterkaitan</h4><p>Membuka rumpun 05 setelah persamaan Diophantine linear di Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (3, 4, 5) dan (4, 3, 5) sebagai dua segitiga berbeda secara geometris.</p>
  </details>

  <details>
  <summary><h3>B. Tripel primitif dan syarat saling koprima berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.B ialah tripel primitif dan syarat saling koprima berpasangan dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa gcd(a, b, c) = 1 pada tripel Pythagoras ekuivalen dengan gcd(a, b) = gcd(a, c) = gcd(b, c) = 1.</p>
  <h4>Poin bahasan</h4><p>Jika suatu prima p membagi dua anggota tripel, maka p membagi kuadrat anggota ketiga sehingga membagi anggota ketiga pula.</p>
  <h4>Definisi &amp; notasi</h4><p>d = gcd(a, b) ⇒ d² | c² ⇒ d | c; akibatnya (a/d, b/d, c/d) selalu berupa tripel primitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi (15, 20, 25) dan (21, 72, 75) menjadi tripel primitif masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>gcd(15,20,25)=5 → (3,4,5); gcd(21,72,75)=3 → (7,24,25) dengan 7²+24²=49+576=625=25². Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teorema faktorisasi unik yang telah dibahas pada rumpun sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan syarat primitivitas untuk penurunan rumus Euclid di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira gcd(a, b, c) = 1 masih memungkinkan gcd(a, b) = 2.</p>
  </details>

  <details>
  <summary><h3>C. Analisis paritas modulo 4 pada tripel primitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.C ialah analisis paritas modulo 4 pada tripel primitif dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa dalam setiap tripel primitif, tepat satu kaki bernilai genap, satu kaki ganjil, dan hipotenusa selalu ganjil.</p>
  <h4>Poin bahasan</h4><p>Kuadrat bilangan bulat modulo 4 hanya bernilai 0 atau 1, sehingga dua bilangan ganjil memberi a² + b² ≡ 2 (mod 4) yang mustahil berupa kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>x² ≡ 0 (mod 4) bila x genap; x² ≡ 1 (mod 4) bila x ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan (9, 12, 15) tidak primitif dari paritas lalu tunjukkan mengapa tidak ada tripel primitif dengan c genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika c genap dan a, b ganjil, a²+b² ≡ 1+1 = 2 (mod 4), sedangkan c² ≡ 0 (mod 4); kontradiksi. Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau residu modulo 4 tanpa membahas teori residu kuadratik umum.</p>
  <h4>Keterkaitan</h4><p>Menentukan konvensi baku a ganjil, b genap, dan c ganjil di seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kedua kaki a dan b dapat sama-sama ganjil pada tripel primitif.</p>
  </details>

  <details>
  <summary><h3>D. Sifat keterbagian oleh 3, 4, 5, dan hasil kali abc mod 60</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.D ialah sifat keterbagian oleh 3, 4, 5, dan hasil kali abc mod 60 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa dalam setiap tripel Pythagoras (a, b, c), minimal satu anggota habis dibagi 3, minimal satu habis dibagi 4, dan minimal satu habis dibagi 5.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi kuadrat mod 3 ∈ {0, 1}, mod 8 ∈ {0, 1, 4}, dan mod 5 ∈ {0, 1, 4}.</p>
  <h4>Definisi &amp; notasi</h4><p>Akibat gabungan: 60 | abc untuk setiap tripel Pythagoras primitif maupun non-primitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keterbagian abc oleh 60 pada tripel primitif (5, 12, 13) dan (8, 15, 17).</p>
  <h4>Contoh &amp; latihan</h4><p>5·12·13=780 (mod 60=0); 8·15·17=2040 (mod 60=0). Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke sifat keterbagian umum hasil kali polinomial tinggi.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menyaring kandidat tripel pada latihan Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira 5 harus membagi salah satu kaki saja dan lupa kemungkinan 5 | c seperti pada (3, 4, 5).</p>
  </details>

  <details>
  <summary><h3>E. Sisa modulo 4 hipotenusa primitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.E ialah sisa modulo 4 hipotenusa primitif dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa hipotenusa c dari setiap tripel Pythagoras primitif selalu memenuhi c ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Karena a ganjil dan b genap, a² ≡ 1 (mod 4) dan b² ≡ 0 (mod 4) sehingga c² ≡ 1 (mod 4); akibat lanjut pada faktor prima c.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebih jauh lagi, setiap pembagi prima p dari c pada tripel primitif memenuhi p ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji nilai c mod 4 untuk lima tripel primitif pertama: c ∈ {5, 13, 17, 25, 29}.</p>
  <h4>Contoh &amp; latihan</h4><p>5≡1, 13≡1, 17≡1, 25≡1, 29≡1 (mod 4); tidak ada tripel primitif berhipotenusa 9, 15, atau 21. Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum tentang bilangan yang dapat ditulis sebagai jumlah dua kuadrat diserahkan ke Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjembatani klasifikasi tripel dengan bilangan bulat Gauss di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua bilangan c ≡ 1 (mod 4) pasti menjadi hipotenusa tripel primitif (contoh tandingan: c = 9).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Penurunan dan Bukti Lengkap Rumus Parametrik Euclid</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus parametrik (a, b, c) = (m² - n², 2mn, m² + n²) secara deduktif menggunakan faktorisasi (c - a)(c + a) = b² dan syarat perlu-cukup primitivitas.</p>

  <details>
  <summary><h3>A. Faktorisasi aljabar (c - a)(c + a) = b² dan gcd kedua faktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.A ialah faktorisasi aljabar (c - a)(c + a) = b² dan gcd kedua faktor dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gcd((c - a)/2, (c + a)/2) pada tripel primitif dengan a ganjil, b genap, dan c ganjil.</p>
  <h4>Poin bahasan</h4><p>Misal d | (c - a)/2 dan d | (c + a)/2, maka d | c dan d | a sehingga d = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>((c - a)/2) · ((c + a)/2) = (b/2)² dengan kedua faktor saling koprima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan faktorisasi pada (7, 24, 25) dan (15, 8, 17).</p>
  <h4>Contoh &amp; latihan</h4><p>(25-7)/2=9=3², (25+7)/2=16=4², b/2=12=3·4; (17-15)/2=1=1², (17+15)/2=16=4², b/2=4=1·4. Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian sifat dasar FPB dari Buku 1.</p>
  <h4>Keterkaitan</h4><p>Fondasi langsung bagi teorema parametrisasi penuh Euclid pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi (c - a) dan (c + a) dengan 2 sehingga masih ada faktor bersama gcd = 2.</p>
  </details>

  <details>
  <summary><h3>B. Teorema klasifikasi penuh tripel Pythagoras primitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.B ialah teorema klasifikasi penuh tripel pythagoras primitif dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan korespondensi satu-satu antara tripel primitif (a, b, c) dengan a ganjil, b genap dan pasangan (m, n) dengan m &gt; n &gt; 0, gcd(m, n) = 1, m ≢ n (mod 2).</p>
  <h4>Poin bahasan</h4><p>Arah perlu memakai lemma hasil kali dua bilangan koprima berupa kuadrat sempurna; arah cukup memverifikasi sifat aljabar dan primitivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>a = m² - n², b = 2mn, c = m² + n².</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstruksi seluruh tripel primitif untuk m ≤ 4 dengan memenuhi syarat paritas dan koprima.</p>
  <h4>Contoh &amp; latihan</h4><p>(2,1)→(3, 4, 5), (3,2)→(5, 12, 13), (4,1)→(15, 8, 17), (4,3)→(7, 24, 25). Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus parametrik non-primitif sebelum subbab 2.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kerja utama untuk seluruh Bab 3 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengambil m = 3, n = 1 (keduanya ganjil) sehingga menghasilkan tripel non-primitif (8, 6, 10).</p>
  </details>

  <details>
  <summary><h3>C. Parametrisasi seluruh tripel Pythagoras (primitif dan non-primitif)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.C ialah parametrisasi seluruh tripel pythagoras (primitif dan non-primitif) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan rumus lengkap (a, b, c) = (k(m² - n²), 2kmn, k(m² + n²)) untuk semua k ∈ ℤ+ serta membuktikan tidak ada solusi yang terlewat.</p>
  <h4>Poin bahasan</h4><p>Faktor skala k = gcd(a, b, c) memisahkan setiap tripel ke kelas ekuivalensi tripel primitif tunggalnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap tripel (a, b, c) terwakili unik hingga pertukaran kaki (a, b) oleh tripel (k, m, n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan representasi unik (k, m, n) bagi (18, 24, 30) dan (20, 48, 52).</p>
  <h4>Contoh &amp; latihan</h4><p>(18,24,30): k=6, (3,4,5)→(m,n)=(2,1); (20,48,52): k=4, (5,12,13)→(m,n)=(3,2). Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke persamaan Fermat x^n + y^n = z^n untuk n ≥ 3 (ranah Buku 23).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.B dengan mencakup seluruh himpunan solusi bulat positif.</p>
  <h4>Kesalahan umum</h4><p>Mengira (9, 12, 15) tidak dapat dihasilkan dari rumus k(m² - n², 2mn, m² + n²).</p>
  </details>

  <details>
  <summary><h3>D. Ketunggalan pasangan parameter (m, n) untuk tripel primitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.D ialah ketunggalan pasangan parameter (m, n) untuk tripel primitif dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika (m₁, n₁) dan (m₂, n₂) menghasilkan tripel primitif identik dengan kaki ganjil sama, maka m₁ = m₂ dan n₁ = n₂.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan c + a = 2m² dan pengurangan c - a = 2n² menentukan m dan n secara tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>m = √((c + a)/2) dan n = √((c - a)/2) untuk m, n &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pulihkan (m, n) dari tripel primitif (33, 56, 65) dan (63, 16, 65).</p>
  <h4>Contoh &amp; latihan</h4><p>(33,56,65)→m=√49=7, n=√16=4; (63,16,65)→m=√64=8, n=√1=1. Rujukan: Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk tripel primitif dengan a ganjil dan b genap.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa hipotenusa c = 65 muncul tepat dua kali secara primitif.</p>
  <h4>Kesalahan umum</h4><p>Menukar peran a dan b saat menghitung √((c + a)/2) sehingga menghasilkan bilangan tak bulat.</p>
  </details>

  <details>
  <summary><h3>E. Metode kuno Plato, Pythagoras, dan Brahmagupta sebagai kasus khusus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.E ialah metode kuno plato, pythagoras, dan brahmagupta sebagai kasus khusus dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana keluarga tripel klasik 1-parameter merupakan spesialisasi dari rumus Euclid (m, n).</p>
  <h4>Poin bahasan</h4><p>Keluarga Pythagoras: m = n + 1; keluarga Plato: n = 1; identitas komposisi Brahmagupta untuk dua jumlah kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>n = 1 memberi (m² - 1, 2m, m² + 1) untuk m genap; m = n + 1 memberi (2n + 1, 2n² + 2n, 2n² + 2n + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung anggota pertama keluarga Pythagoras (n = 1, 2, 3) dan keluarga Plato (m = 2, 4, 6).</p>
  <h4>Contoh &amp; latihan</h4><p>Pythagoras: (3,4,5), (5,12,13), (7,24,25); Plato: (3,4,5), (15,8,17), (35,12,37). Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Kajian historiografi penuh Babilonia (Plimpton 322) hanya disinggung singkat di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kontinuitas historis dari pola khusus ke klasifikasi umum Euclid.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan m ganjil pada rumus Plato (m² - 1, 2m, m² + 1) sehingga tripel menjadi non-primitif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pohon Ternari Berggren–Barning–Hall</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji struktur pohon ternari tak hingga yang membangkitkan setiap tripel Pythagoras primitif tepat satu kali dari akar (3, 4, 5) melalui tiga transformasi matriks unimodular.</p>

  <details>
  <summary><h3>A. Tiga matriks transformasi Berggren A, B, dan C</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.A ialah tiga matriks transformasi berggren a, b, dan c dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan matriks 3×3 Berggren (1934) yang kemudian ditemukan ulang secara independen oleh Barning (1963) dan Hall (1970).</p>
  <h4>Poin bahasan</h4><p>A = [[1,-2,2],[2,-1,2],[2,-2,3]], B = [[1,2,2],[2,1,2],[2,2,3]], C = [[-1,2,2],[-2,1,2],[-2,2,3]].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor kolom v = (a, b, c)^T dipetakan ke Av, Bv, dan Cv dengan determinan det(A) = det(C) = +1 dan det(B) = -1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiga anak generasi pertama dari akar v₀ = (3, 4, 5)^T.</p>
  <h4>Contoh &amp; latihan</h4><p>A·v₀=(5, 12, 13), B·v₀=(21, 20, 29), C·v₀=(15, 8, 17). Rujukan: Berggren (1934). Pytagoreiska trianglar. Tidskrift för elementär matematik, fysik och kemi, 17, 129–139. Lihat pula Burton (2010).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pohon Price (2008) secara rinci selain penyebutan singkat.</p>
  <h4>Keterkaitan</h4><p>Menawarkan alternatif pembangkitan bebas pencarian (m, n) dibanding Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan tanda minus pada entri (1,2) dan (2,1) matriks A atau C.</p>
  </details>

  <details>
  <summary><h3>B. Pelestarian sifat Pythagoras oleh matriks ortogonal Lorentz O(2,1;ℤ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.B ialah pelestarian sifat pythagoras oleh matriks ortogonal lorentz o(2,1;ℤ) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa ketiga matriks A, B, C mempertahankan bentuk kuadrat Q(a, b, c) = a² + b² - c².</p>
  <h4>Poin bahasan</h4><p>Syarat M^T J M = J dengan J = diag(1, 1, -1) menjamin (d, e, f) memenuhi d² + e² = f².</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk M = A: (a-2b+2c)² + (2a-b+2c)² - (2a-2b+3c)² = a² + b² - c².</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi secara numerik pelestarian Q untuk hasil B·(5, 12, 13)^T.</p>
  <h4>Contoh &amp; latihan</h4><p>B·(5,12,13)=(55, 48, 73); 55²+48²=5329, 73²=5329. Rujukan: Barning (1963). Over pythagorese en bijna-pythagorese driehoeken en een generatieproces met behulp van unimodulaire matrices. Math. Centrum Amsterdam. Lihat pula Rosen (2011).</p>
  <h4>Batas Cakupan</h4><p>Struktur teori grup Lie O(2,1) secara penuh tidak dibahas di buku elementer ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tripel Pythagoras dengan geometri hiperbolik diskret.</p>
  <h4>Kesalahan umum</h4><p>Mengira matriks Berggren bersifat ortogonal Euclidean (M^T M = I), padahal ortogonal terhadap J.</p>
  </details>

  <details>
  <summary><h3>C. Pelestarian primitivitas dan ketunggalan jalur menuju akar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.C ialah pelestarian primitivitas dan ketunggalan jalur menuju akar dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa invers A⁻¹, B⁻¹, C⁻¹ memetakan setiap tripel primitif non-akar ke tepat satu induk berhipotenusa lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Pengurangan hipotenusa: untuk c &gt; 5, tepat satu dari A⁻¹v, B⁻¹v, C⁻¹v memiliki ketiga koordinat positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Induk v' memiliki c' = -2a - 2b + 3c &lt; c karena a + b &gt; c (ketaksamaan segitiga).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri jalur mundur dari (21, 20, 29) dan (8, 15, 17) kembali ke akar (3, 4, 5).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (21,20,29): c'=3(29)-2(21)-2(20)=5→induk (3,4,5) lewat cabang B; pada (8,15,17): induk (3,4,5) lewat cabang C. Rujukan: Berggren (1934). Pytagoreiska trianglar. Tidskrift för elementär matematik, fysik och kemi, 17, 129–139. Lihat pula Burton (2010).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma rekursif paralel untuk pembangkitan jutaan simpul.</p>
  <h4>Keterkaitan</h4><p>Membuktikan setiap tripel primitif muncul tepat sekali di pohon Berggren.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan dua cabang berbeda pernah bertemu kembali membentuk siklus pada pohon.</p>
  </details>

  <details>
  <summary><h3>D. Tafsiran cabang pada ruang parameter Euclid (m, n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.D ialah tafsiran cabang pada ruang parameter euclid (m, n) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan matriks 3×3 Berggren dengan tiga matriks 2×2 pada vektor parameter (m, n)^T.</p>
  <h4>Poin bahasan</h4><p>M₁ = [[2,-1],[1,0]], M₂ = [[2,1],[1,0]], M₃ = [[1,2],[0,1]] pada pasangan koprima m &gt; n &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi M_i mempertahankan gcd(m, n) = 1 dan paritas berlawanan (atau keduanya ganjil pada konvensi setengah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan M₁, M₂, M₃ pada vektor (m, n) = (2, 1) lalu konversi ke tripel.</p>
  <h4>Contoh &amp; latihan</h4><p>M₁(2,1)=(3,2)→(5,12,13); M₂(2,1)=(5,2)→(21,20,29); M₃(2,1)=(4,1)→(15,8,17). Rujukan: Barning (1963). Over pythagorese en bijna-pythagorese driehoeken en een generatieproces met behulp van unimodulaire matrices. Math. Centrum Amsterdam. Lihat pula Rosen (2011).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi pecahan lanjut dari rasio n/m (ranah Rumpun 06).</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang parametrik Bab 2 dengan struktur pohon Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi (m, n) berlawanan paritas dengan konvensi (m, n) keduanya ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Keluarga deret Pell dari iterasi cabang tengah B</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.E ialah keluarga deret pell dari iterasi cabang tengah b dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tripel hampir sama kaki (|a - b| = 1) yang dihasilkan oleh penerapan berulang matriks tengah B.</p>
  <h4>Poin bahasan</h4><p>Setiap kali B diterapkan pada (a, b, c) dengan |a - b| = 1, selisih |a' - b'| = |a - b| = 1 tetap terjaga.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi rekurensi hipotenusa sepanjang cabang B: c_{k+2} = 6c_{k+1} - c_k dengan c₀ = 5, c₁ = 29.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung 3 tripel hampir sama kaki pertama dengan menerapkan B berulang pada (3, 4, 5).</p>
  <h4>Contoh &amp; latihan</h4><p>v₀=(3,4,5), v₁=(21, 20, 29), v₂=(119, 120, 169). Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Teori umum persamaan Pell x² - 2y² = ±1 dibahas lebih lanjut di Buku 24–28.</p>
  <h4>Keterkaitan</h4><p>Memberi jembatan awal dari tripel Pythagoras ke aproksimasi √2.</p>
  <h4>Kesalahan umum</h4><p>Mengira cabang A atau C juga mempertahankan |a - b| = 1 (faktanya cabang A mempertahankan c - b = 1).</p>
  </details>

  <details>
  <summary><h3>F. Pembangkitan terurut berdasarkan batas hipotenusa H</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.F ialah pembangkitan terurut berdasarkan batas hipotenusa h dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang algoritma DFS/BFS pada pohon Berggren untuk mencacah seluruh tripel primitif dengan c ≤ H tanpa duplikasi.</p>
  <h4>Poin bahasan</h4><p>Karena setiap anak memenuhi c' &gt; c (sifat monotonik ketat), pemangkasan cabang saat c' &gt; H bersifat eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas waktu dan ruang sebanding dengan jumlah tripel primitif N_p(H) ≈ H / (2π).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan seluruh tripel primitif dengan c ≤ 30 melalui pemangkasan pohon Berggren.</p>
  <h4>Contoh &amp; latihan</h4><p>Akar (3,4,5); anak A=(5,12,13), anak B=(21,20,29), anak C=(15,8,17); cucu A dari (5,12,13) adalah (7,24,25). Total 5 tripel. Rujukan: Crandall &amp; Pomerance (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Optimasi cache dan paralelisasi CUDA tidak termasuk dalam cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data empiris untuk kajian asimtotik pencacahan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan penelusuran di tingkat kedalaman tetap alih-alih syarat c' &gt; H sehingga ada tripel kecil terlewat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Membangun dan Memeriksa Tripel Pythagoras dari Parameter</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan prosedur operasional konstruksi tripel dari pasangan (m, n), verifikasi integritas tiga lapis, dan analisis sensitivitas terhadap pilihan parameter.</p>

  <details>
  <summary><h3>A. Alur sistematis membangkitkan tripel primitif terindeks m</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.A ialah alur sistematis membangkitkan tripel primitif terindeks m dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel kerja berdasarkan nilai m = 2, 3, 4, ... dengan menyaring n ∈ [1, m-1] yang koprima dan berlawanan paritas.</p>
  <h4>Poin bahasan</h4><p>Jika m genap maka n boleh ganjil (asal gcd(m, n) = 1); jika m ganjil maka n wajib genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya n valid untuk m tetap sama dengan φ(m) bila m genap, dan φ(m)/2 bila m ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan seluruh tripel primitif untuk m = 5 dan m = 6.</p>
  <h4>Contoh &amp; latihan</h4><p>m=5 (n=2,4): (21, 20, 29), (9, 40, 41); m=6 (n=1,5): (35, 12, 37), (11, 60, 61). Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan fungsi totient Euler φ(m) dianggap telah dikuasai dari Rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Mempercepat pembuatan tabel acuan yang dipakai pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pasangan (m, n) = (6, 3) yang gagal syarat koprima.</p>
  </details>

  <details>
  <summary><h3>B. Verifikasi tiga lapis: identitas, paritas, dan FPB</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.B ialah verifikasi tiga lapis: identitas, paritas, dan fpb dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan daftar periksa validasi cepat sebelum menerima suatu pasangan (a, b, c) sebagai tripel Pythagoras primitif.</p>
  <h4>Poin bahasan</h4><p>Lapis 1: a² + b² = c²; Lapis 2: a ganjil, b genap, c ≡ 1 (mod 4); Lapis 3: gcd(a, b) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan salah satu lapis langsung menggugurkan status tripel primitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kandidat (12, 35, 37), (10, 24, 26), dan (11, 60, 61) dengan verifikasi tiga lapis.</p>
  <h4>Contoh &amp; latihan</h4><p>12²+35²=1369=37² (primitif); (10,24,26) gagal lapis 2&amp;3 (gcd=2); 11²+60²=3721=61² (primitif). Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Validasi memakai uji sisa modulo 60 berfungsi sebagai filter tambahan, bukan syarat cukup.</p>
  <h4>Keterkaitan</h4><p>Menekan kesalahan aritmetika manusia dalam latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek a² + b² = c² tanpa memeriksa gcd(a, b) = 1 sehingga tripel non-primitif lolos.</p>
  </details>

  <details>
  <summary><h3>C. Mengontrol rentang ukuran kaki dan hipotenusa melalui m dan n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.C ialah mengontrol rentang ukuran kaki dan hipotenusa melalui m dan n dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan monotonik antara parameter (m, n) dan ketiga sisi segitiga (a, b, c) untuk merancang tripel dengan spesifikasi tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk m tetap, kenaikan n memperbesar b = 2mn dan c = m² + n² sekaligus memperkecil a = m² - n².</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kaki b/a = 2(n/m) / (1 - (n/m)²); sudut lancip θ memenuhi tan(θ/2) = n/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan segitiga (m, n) = (6, 1) dan (6, 5) untuk melihat perubahan proporsi kaki.</p>
  <h4>Contoh &amp; latihan</h4><p>(6,1)→(35, 12, 37) (sangat runcing); (6,5)→(11, 60, 61) (hampir sama kaki). Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Kajian sudut irasional dan teorema Niven di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain parameter dengan soal cerita Bab 15 dan tafsiran geometris Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar n selalu memperbesar kedua kaki a dan b secara bersamaan.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan parameter (m, n) dari tripel non-primitif yang diberikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.D ialah menentukan parameter (m, n) dari tripel non-primitif yang diberikan dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur mundur untuk menemukan tiga serangkai unik (k, m, n) dari sembarang tripel Pythagoras (a, b, c).</p>
  <h4>Poin bahasan</h4><p>Langkah: hitung k = gcd(a, b, c), bagi ketiga sisi dengan k, urutkan agar a' ganjil dan b' genap, lalu hitung m = √((c'+a')/2) dan n = √((c'-a')/2).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi silang: pastikan 2mn = b' dan k(m² + n²) = c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan (k, m, n) untuk tripel (48, 55, 73) dan (40, 96, 104).</p>
  <h4>Contoh &amp; latihan</h4><p>(48,55,73): k=1, a'=55, b'=48, c'=73→m=√64=8, n=√9=3; (40,96,104): k=8, (5,12,13)→m=3, n=2. Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya bekerja untuk bilangan bulat positif yang sah sebagai tripel Pythagoras.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebalikan operasional langsung dari subbab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menukar 48 dan 55 sehingga (73 + 48)/2 bukan kuadrat sempurna.</p>
  </details>

  <details>
  <summary><h3>E. Skrip validasi Python untuk membangkitkan tripel primitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.E ialah skrip validasi python untuk membangkitkan tripel primitif dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi pembangkit teruji dengan assert otomatis guna mencegah pasangan parameter tidak valid.</p>
  <h4>Poin bahasan</h4><p>Penggunaan math.gcd(m, n) == 1 dan (m - n) % 2 == 1 dalam kalang bersarang.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian assert: a*a + b*b == c*c and math.gcd(a, b) == 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan pseudokode dan hitung output fungsi untuk batas m ≤ 7 dengan c ≤ 50.</p>
  <h4>Contoh &amp; latihan</h4><p>Output unik untuk c ≤ 50: (3,4,5), (5,12,13), (15,8,17), (7,24,25), (21,20,29), (35,12,37), (9,40,41). Rujukan: Crandall &amp; Pomerance (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas optimasi memori tingkat lanjut atau C-extension.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi mandiri seluruh tabel dan perhitungan pada bab-bab lanjut.</p>
  <h4>Kesalahan umum</h4><p>Menulis kondisi m % 2 != n % 2 tanpa memeriksa math.gcd(m, n) == 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Tripel Pythagoras dengan Sisi Tertentu dan Faktorisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah invers: mencari seluruh tripel Pythagoras (primitif maupun umum) yang memiliki satu kaki atau hipotenusa tertentu s.</p>

  <details>
  <summary><h3>A. Mencari seluruh tripel primitif dengan kaki ganjil a tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.A ialah mencari seluruh tripel primitif dengan kaki ganjil a tertentu dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan faktorisasi a = m² - n² = (m - n)(m + n) untuk menentukan semua pasangan (m, n) yang memenuhi syarat.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap pasangan faktor d₁ &lt; d₂ dengan d₁d₂ = a dan gcd(d₁, d₂) = 1, diperoleh m = (d₂+d₁)/2 dan n = (d₂-d₁)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya tripel primitif berkaki ganjil a tepat sama dengan 2^{ω(a)-1}, dengan ω(a) banyaknya faktor prima berbeda dari a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan seluruh tripel primitif dengan kaki ganjil a = 15 dan a = 105.</p>
  <h4>Contoh &amp; latihan</h4><p>a=15=3·5 (ω=2→2 tripel): (15,8,17) dan (15,112,113). a=105=3·5·7 (ω=3→4 tripel). Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solusi pecahan atau bilangan real.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan teorema faktorisasi unik pada masalah invers tripel.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan faktorisasi non-koprima seperti 15 = 3·5 vs 45 = 3·15 sehingga menghasilkan tripel non-primitif.</p>
  </details>

  <details>
  <summary><h3>B. Mencari seluruh tripel primitif dengan kaki genap b tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.B ialah mencari seluruh tripel primitif dengan kaki genap b tertentu dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan persamaan b/2 = mn untuk menemukan semua tripel primitif berkaki genap b (syarat perlu: 4 | b).</p>
  <h4>Poin bahasan</h4><p>Faktorisasi b/2 = m·n dengan m &gt; n &gt; 0, gcd(m, n) = 1, dan m ≢ n (mod 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika b = 2^r · p₁^{e₁} ··· p_k^{e_k} dengan r ≥ 2, banyak tripel primitifnya tepat 2^{ω(b)-1} (dihitung dengan r≥2 menyumbang satu prima berbeda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan seluruh tripel primitif dengan kaki genap b = 24 dan b = 40.</p>
  <h4>Contoh &amp; latihan</h4><p>b=24→mn=12 (m,n)∈{(12,1),(4,3)}→(143,24,145) dan (7,24,25). b=40→mn=20→{(20,1),(5,4)}→(399,40,401) dan (9,40,41). Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Bila b ≡ 2 (mod 4), tidak ada tripel primitif berkaki b.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kasus b = 12 pada (5, 12, 13) dan (35, 12, 37).</p>
  <h4>Kesalahan umum</h4><p>Mencoba membentuk tripel primitif dengan kaki genap b = 10 atau b = 18.</p>
  </details>

  <details>
  <summary><h3>C. Mencari seluruh tripel primitif dengan hipotenusa c tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.C ialah mencari seluruh tripel primitif dengan hipotenusa c tertentu dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa c harus hanya memiliki pembagi prima p ≡ 1 (mod 4) serta rumus jumlah tripel primitifnya.</p>
  <h4>Poin bahasan</h4><p>Jika c = p₁^{e₁} ··· p_r^{e_r} dengan seluruh p_i ≡ 1 (mod 4), banyak tripel primitif berhipotenusa c tepat 2^{r-1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguraian c = m² + n² menggunakan faktorisasi bilangan bulat Gauss yang dirinci di Bab 17.</p>
  <h4>Rumus &amp; prosedur</h4><p>Temukan kedua tripel primitif berhipotenusa c = 65 = 5·13.</p>
  <h4>Contoh &amp; latihan</h4><p>r=2→2¹=2 tripel: (m,n)=(8,1)→(63,16,65) dan (m,n)=(7,4)→(33,56,65). Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh teorema jumlah dua kuadrat Fermat berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keunikan parameter di Bab 2.D dan bilangan Gauss di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira hipotenusa c = 25 = 5² memiliki dua tripel primitif (faktanya r = 1 → hanya 1 tripel primitif: (7, 24, 25)).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung total tripel umum dengan satu sisi s diketahui</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.D ialah menghitung total tripel umum dengan satu sisi s diketahui dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan kontribusi tripel primitif dari setiap pembagi d | s dengan faktor skala k = s/d.</p>
  <h4>Poin bahasan</h4><p>Jika s sebagai kaki, total tripel umum (termasuk non-primitif) diperoleh dari penjumlahan seluruh pembagi d ≥ 3 dari s.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika s sebagai hipotenusa, banyak representasi terkait jumlah faktor prima p ≡ 1 (mod 4) beserta eksponennya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh tripel (primitif maupun non-primitif) yang memiliki kaki s = 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari primitif: (5,12,13), (35,12,37); dari 3·(3,4,5): (9,12,15); dari 4·(3,4,5): (16,12,20). Total 4 tripel. Rujukan: Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengurai rumus tertutup fungsi pembagi r₂(c²) (ranah Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menutup masalah invers penuh baik untuk kasus primitif maupun non-primitif.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kasus s menjadi kaki genap di satu tripel dan kaki ganjil (atau kelipatannya) di tripel lain.</p>
  </details>

  <details>
  <summary><h3>E. Selisih dan jumlah sisi tetap: kasus |a - b| = 1 dan c - b = 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.E ialah selisih dan jumlah sisi tetap: kasus |a - b| = 1 dan c - b = 1 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan subkeluarga tripel dengan batasan linear antar dua sisi segitiga siku-siku.</p>
  <h4>Poin bahasan</h4><p>Untuk c - b = 1, (m - n)² = 1 ⇒ m = n + 1; untuk c - a = 2, n = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk |a - b| = 1, persamaan (m² - n²) - 2mn = ±1 tereduksi ke (m - n)² - 2n² = ±1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari tiga solusi pertama untuk c - a = 2 dan tiga solusi pertama untuk |a - b| = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>c-a=2 (n=1): (3,4,5), (15,8,17), (35,12,37); |a-b|=1: (3,4,5), (21,20,29), (119,120,169). Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian umum persamaan Pell x² - dy² = ±1 diserahkan pada Rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat pohon Berggren Bab 3.E dengan syarat sisi spesifik.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan |a - b| = 1 tidak mungkin terjadi pada tripel besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pencacahan dan Asimtotik Banyaknya Tripel Primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis pertumbuhan jumlah tripel primitif N_p(H) dengan hipotenusa c ≤ H, teorema Lehmer (1900), serta perbandingannya dengan pertumbuhan tripel umum.</p>

  <details>
  <summary><h3>A. Definisi fungsi pencacahan N_p(H) dan perhitungan eksak awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.A ialah definisi fungsi pencacahan n_p(h) dan perhitungan eksak awal dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan N_p(H) = #{(a, b, c) primitif : a &lt; b &lt; c ≤ H} dan menghitung nilainya untuk beberapa ambang H.</p>
  <h4>Poin bahasan</h4><p>Dihitung lewat pasangan (m, n) koprima berlawanan paritas dengan m² + n² ≤ H.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel awal: H = 50, 100, 200, 500, 1000 dibandingkan terhadap H / (2π).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai eksak N_p(H) dengan taksiran H/(2π) untuk H = 50, 100, dan 200.</p>
  <h4>Contoh &amp; latihan</h4><p>H=50: 7 (50/2π≈7,96); H=100: 16 (≈15,92); H=200: 32 (≈31,83). Rujukan: Lehmer (1900). Asymptotic evaluation of certain totient sums. American Journal of Mathematics, 22(4), 293–335.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan fluktuasi galat urutan O(√H log H) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan numerik langsung untuk taksiran cepat Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira N_p(H) tumbuh sebanding dengan H² karena terdapat dua parameter bebas (m, n).</p>
  </details>

  <details>
  <summary><h3>B. Heuristik luas seperempat lingkaran dan densitas koprima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.B ialah heuristik luas seperempat lingkaran dan densitas koprima dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara intuitif asal konstanta 1/(2π) pada asimtotik N_p(H) ~ H/(2π).</p>
  <h4>Poin bahasan</h4><p>Luas daerah {(m, n) : m &gt; n &gt; 0, m² + n² ≤ H} adalah (πH)/8; peluang dua bilangan acak koprima adalah 6/π².</p>
  <h4>Definisi &amp; notasi</h4><p>Sekitar 2/3 pasangan koprima memiliki paritas berlawanan sehingga (πH/8) · (6/π²) · (2/3) = H / (2π).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung hasil penyederhanaan pecahan (π/8)·(6/π²)·(2/3) dan evaluasi nilainya untuk H = 1000.</p>
  <h4>Contoh &amp; latihan</h4><p>(π/8)(6/π²)(2/3) = 1/(2π) ≈ 0,159155; H=1000 → eksak=158, taksiran≈159,15. Rujukan: Lehmer (1900). Asymptotic evaluation of certain totient sums. American Journal of Mathematics, 22(4), 293–335.</p>
  <h4>Batas Cakupan</h4><p>Argumen heuristik ini bukan bukti ketat; bukti formal memerlukan penjumlahan Möbius (Lehmer 1900).</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi geometris dengan teorema analitik di subbab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2/3 untuk syarat paritas berlawanan sehingga mendapat taksiran keliru 3H/(4π).</p>
  </details>

  <details>
  <summary><h3>C. Teorema Lehmer (1900) dan kerangka bukti fungsi Möbius</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.C ialah teorema lehmer (1900) dan kerangka bukti fungsi möbius dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan teorema D. N. Lehmer (1900): lim_{H→∞} N_p(H)/H = 1/(2π), serta peran inversi Möbius.</p>
  <h4>Poin bahasan</h4><p>Inversi Möbius menyaring pasangan (m, n) dengan gcd(m, n) = 1 dari himpunan seluruh pasangan paritas berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>N_p(H) = ∑_{d ganjil} μ(d) · T(H/d²), dengan T(x) pencacah pasangan berlawanan paritas berjarak ≤ √x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan mengapa hanya indeks d ganjil yang muncul pada inversi Möbius untuk N_p(H).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika m ≢ n (mod 2), maka salah satu ganjil sehingga gcd(m, n) pasti ganjil; tidak pernah habis dibagi 2. Rujukan: Lehmer (1900). Asymptotic evaluation of certain totient sums. American Journal of Mathematics, 22(4), 293–335.</p>
  <h4>Batas Cakupan</h4><p>Bukti batas galat penuh inversi Möbius berada pada mata kuliah teori bilangan analitik.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi taksiran H/(2π) yang sering muncul pada buku teks elementer.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan inversi Möbius pada semua d ∈ ℤ+ termasuk d genap sehingga rumus menyimpang.</p>
  </details>

  <details>
  <summary><h3>D. Asimtotik pencacahan berdasarkan perimeter P ≤ X</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.D ialah asimtotik pencacahan berdasarkan perimeter p ≤ x dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pencacahan tripel primitif berdasarkan perimeter a + b + c = 2m(m + n) ≤ X terhadap berdasarkan hipotenusa.</p>
  <h4>Poin bahasan</h4><p>Batas perimeter menghasilkan daerah hiperbolik m(m + n) ≤ X/2 dalam bidang (m, n).</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil klasik Lehmer (1900): banyak tripel primitif dengan keliling ≤ X memenuhi asimtotik (ln 2 / π²) · X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan koefisien 1/(2π) ≈ 0,1592 untuk hipotenusa terhadap ln 2 / π² ≈ 0,0702 untuk keliling.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = 1000, taksiran keliling memberi ~70 tripel primitif, kurang dari setengah taksiran hipotenusa (~159). Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Detail integral daerah {(m, n) : 0 &lt; n &lt; m, m(m+n) ≤ X/2} diringkas tanpa analisis galat orde kedua.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sensitivitas konstanta asimtotik terhadap ukuran batas yang dipilih.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus H/(2π) saat soal membatasi keliling segitiga a + b + c ≤ X.</p>
  </details>

  <details>
  <summary><h3>E. Pertumbuhan tripel non-primitif dan perbandingan dengan N_p(H)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.E ialah pertumbuhan tripel non-primitif dan perbandingan dengan n_p(h) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan laju pertumbuhan total tripel Pythagoras N(H) = ∑_{k=1}^{H} N_p(H/k) terhadap N_p(H).</p>
  <h4>Poin bahasan</h4><p>Substitusi N_p(H/k) ≈ H/(2πk) memunculkan jumlah harmonik ∑ 1/k ≈ ln H.</p>
  <h4>Definisi &amp; notasi</h4><p>N(H) ~ (1/(2π)) · H ln H, sehingga fraksi tripel primitif N_p(H)/N(H) ~ 1/ln H → 0 saat H → ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perbandingan N_p(1000) / N(1000) menggunakan rumus aproksimasi.</p>
  <h4>Contoh &amp; latihan</h4><p>1 / ln(1000) ≈ 1 / 6,908 ≈ 0,145 (sekitar 14,5% tripel Pythagoras dengan c ≤ 1000 bersifat primitif). Rujukan: Crandall &amp; Pomerance (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Konstanta aditif O(H) pada ekspansi H ln H tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Memberi gambaran menyeluruh mengapa tripel primitif semakin jarang secara proporsional pada batas besar.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebagian besar tripel Pythagoras bersifat primitif pada rentang H sangat besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Tafsiran Geometris, Lingkaran Satuan, dan Titik Rasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menafsirkan setiap tripel Pythagoras sebagai titik rasional pada lingkaran satuan x² + y² = 1 dan menghubungkannya dengan proyeksi stereografis dari titik (-1, 0).</p>

  <details>
  <summary><h3>A. Bijeksi tripel primitif dengan titik rasional kuadran I</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.A ialah bijeksi tripel primitif dengan titik rasional kuadran i dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi a² + b² = c² dengan c² untuk memperoleh titik rasional (x, y) = (a/c, b/c) pada lingkaran x² + y² = 1.</p>
  <h4>Poin bahasan</h4><p>Setiap titik rasional (p/r, q/r) dalam bentuk paling sederhana di kuadran I berkorespondensi tunggal dengan tripel primitif (p, q, r).</p>
  <h4>Definisi &amp; notasi</h4><p>(a/c)² + (b/c)² = 1 ⇔ a² + b² = c².</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan (5, 12, 13) dan (8, 15, 17) ke titik pada lingkaran satuan dan verifikasi norma Euclidean-nya.</p>
  <h4>Contoh &amp; latihan</h4><p>(5/13, 12/13): (25+144)/169=1; (8/17, 15/17): (64+225)/289=1. Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas geometri aljabar umum kurva eliptik (genus 1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode proyeksi garis yang juga berlaku bagi konik ternari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyederhanakan pecahan (6/10, 8/10) sebelum memetakan ke tripel primitif.</p>
  </details>

  <details>
  <summary><h3>B. Proyeksi stereografis dari titik (-1, 0) dengan gradien rasional t</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.B ialah proyeksi stereografis dari titik (-1, 0) dengan gradien rasional t dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan parametrisasi rasional lingkaran satuan menggunakan perpotongan garis y = t(x + 1) untuk t ∈ ℚ.</p>
  <h4>Poin bahasan</h4><p>Substitusi ke x² + y² = 1 menghasilkan persamaan kuadrat dengan salah satu akar diketahui x = -1.</p>
  <h4>Definisi &amp; notasi</h4><p>x = (1 - t²)/(1 + t²), y = 2t/(1 + t²); mensubstitusi t = n/m langsung mengembalikan rumus Euclid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji nilai t = 1/2 dan t = 2/3 untuk menghasilkan titik rasional dan tripel Pythagorasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>t=1/2 → (3/5, 4/5) → (3,4,5); t=2/3 → (5/13, 12/13) → (5,12,13). Rujukan: Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Nilai t = 0 memberi (1, 0) dan t → ∞ mendekati (-1, 0) (solusi trivial).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa semua solusi rasional terparametrisasi penuh tanpa metode turun tak hingga.</p>
  <h4>Kesalahan umum</h4><p>Memakai gradien t irasional seperti √2 sehingga hasil titik bukan bilangan rasional.</p>
  </details>

  <details>
  <summary><h3>C. Kepadatan titik rasional pada lingkaran satuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.C ialah kepadatan titik rasional pada lingkaran satuan dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa titik rasional (dan karenanya rasio sisi tripel Pythagoras primitif) padat di sepanjang lingkaran x² + y² = 1.</p>
  <h4>Poin bahasan</h4><p>Karena ℚ padat di ℝ dan pemetaan t ↦ ((1-t²)/(1+t²), 2t/(1+t²)) kontinu dan surjektif ke S¹ \ {(-1,0)}.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang sudut θ ∈ (0, π/2) dan ε &gt; 0, terdapat tripel primitif dengan |atan(b/a) - θ| &lt; ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari tripel primitif dengan sudut lancip paling dekat ke 45° menggunakan parameter t = n/m ≈ √2 - 1 ≈ 0,4142.</p>
  <h4>Contoh &amp; latihan</h4><p>n/m=2/5=0,4 → (21, 20, 29) (atan(20/21)≈43,6°); n/m=5/12≈0,4167 → (119, 120, 169) (atan(120/119)≈45,2°). Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Kajian laju aproksimasi Diophantine sudut θ berada di Rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara geometris mengapa tripel hampir sama kaki berlimpah.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya ada berhingga sudut rasional yang dicapai oleh segitiga siku-siku bulat.</p>
  </details>

  <details>
  <summary><h3>D. Lingkaran dalam (inradius) r dan segitiga Heron</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.D ialah lingkaran dalam (inradius) r dan segitiga heron dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jari-jari lingkaran dalam segitiga Pythagoras bulat selalu berupa bilangan bulat r = n(m - n).</p>
  <h4>Poin bahasan</h4><p>Rumus r = (a + b - c)/2 = (m² - n² + 2mn - m² - n²)/2 = n(m - n) ∈ ℤ+.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas L = ab/2 = mn(m² - n²) dan setengah keliling s = m(m + n), sehingga r = L/s = n(m - n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung inradius r dan luas L untuk (3, 4, 5), (5, 12, 13), dan (8, 15, 17).</p>
  <h4>Contoh &amp; latihan</h4><p>(3,4,5): r=1, L=6; (5,12,13): r=2, L=30; (8,15,17): r=3, L=60. Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Segitiga Heron umum (tumpul/lancip) hanya disinggung sebagai perluasan singkat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri bidang dengan sifat keterbagian luas oleh 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira jari-jari lingkaran luar R = c/2 juga selalu bulat (padahal c ganjil pada tripel primitif).</p>
  </details>

  <details>
  <summary><h3>E. Masalah bilangan kongruen (pengantar singkat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.E ialah masalah bilangan kongruen (pengantar singkat) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan definisi bilangan bulat positif n yang menjadi luas suatu segitiga siku-siku bersisi rasional.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik n = 5 (sisi 3/2, 20/3, 41/6) dan n = 6 (sisi 3, 4, 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Luas L = ab/2 dari tripel primitif selalu terbagi oleh 6; jika L = k²n maka n adalah bilangan kongruen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa segitiga rasional (3/2, 20/3, 41/6) siku-siku dan memiliki luas 5.</p>
  <h4>Contoh &amp; latihan</h4><p>(3/2)²+(20/3)² = 9/4 + 400/9 = 1681/36 = (41/6)²; L = (1/2)(3/2)(20/3) = 5. Rujukan: Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Hubungan dengan kurva eliptik y² = x³ - n²x dan konjektur Birch–Swinnerton-Dyer di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan arah penelitian modern dari studi luas tripel Pythagoras.</p>
  <h4>Kesalahan umum</h4><p>Mengira n = 1 atau n = 2 dapat menjadi luas segitiga siku-siku rasional (dibantah turun tak hingga di Buku 23).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Persamaan Kuadrat Ternari dan Teorema Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas studi dari x² + y² = z² ke persamaan kuadrat ternari homogen umum ax² + by² + cz² = 0, bentuk normal bebas kuadrat, dan syarat perlu-cukup klasik Legendre.</p>

  <details>
  <summary><h3>A. Reduksi persamaan ax² + by² + cz² = 0 ke bentuk bebas kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.A ialah reduksi persamaan ax² + by² + cz² = 0 ke bentuk bebas kuadrat dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan transformasi penskalaan proyeksi yang menghilangkan faktor kuadrat dan FPB berpasangan dari koefisien (a, b, c).</p>
  <h4>Poin bahasan</h4><p>Jika d² | a ganti x ← x/d; jika d | a dan d | b ganti z ← dz lalu bagi persamaan dengan d.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk normal bebas kuadrat: a, b, c ∈ ℤ \ {0}, bebas kuadrat, dan saling koprima berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi 4x² + 18y² - 27z² = 0 ke bentuk normal bebas kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi x←x/2: x²+18y²-27z²=0; bagi y←y/3: x²+2y²-27z²=0; bagi z←z/3: x²+2y²-3z²=0 (bebas kuadrat, koprima). Rujukan: Aitken (2006). Legendre's Theorem via Lagrange's Descent. California State University San Marcos Lecture Notes.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau persamaan diagonal tanpa suku silang xy, xz, yz.</p>
  <h4>Keterkaitan</h4><p>Langkah persiapan wajib sebelum menerapkan teorema Legendre pada subbab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat gcd(a, b, c) = 1 saja sudah cukup tanpa memastikan koprima berpasangan.</p>
  </details>

  <details>
  <summary><h3>B. Syarat perlu: tanda koefisien dan residu kuadratik lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.B ialah syarat perlu: tanda koefisien dan residu kuadratik lokal dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika ax² + by² + cz² = 0 (bentuk normal) memiliki solusi tak trivial di ℤ³, maka tanda tidak seragam serta -bc, -ac, -ab berupa kuadrat modulo |a|, |b|, |c|.</p>
  <h4>Poin bahasan</h4><p>Jika x, y, z koprima dan p | a, maka by² ≡ -cz² (mod p) dengan p ∤ y, z sehingga (-bc/p) = +1.</p>
  <h4>Definisi &amp; notasi</h4><p>(-bc/p) = 1 ∀ p | a; (-ac/p) = 1 ∀ p | b; (-ab/p) = 1 ∀ p | c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan persamaan 3x² + 5y² - 7z² = 0 tidak memiliki solusi bulat tak trivial.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek mod 3: -bc = 35 ≡ 2 (mod 3), padahal (2/3) = -1; jadi tidak ada solusi bulat tak trivial. Rujukan: Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian syarat cukup membutuhkan turun Lagrange atau prinsip Hasse–Minkowski.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari simbol Legendre (Buku 17) ke persamaan Diophantine kuadratik.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif di depan hasil kali bc saat menghitung (-bc / |a|).</p>
  </details>

  <details>
  <summary><h3>C. Pernyataan Teorema Legendre untuk persamaan ternari</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.C ialah pernyataan teorema legendre untuk persamaan ternari dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat perlu dan cukup Legendre (1785): pada bentuk normal bebas kuadrat, kondisi lokal di ℝ, |a|, |b|, dan |c| menjamin solusi global di ℤ³.</p>
  <h4>Poin bahasan</h4><p>Tidak ada hambatan tambahan di p = 2 apabila ketiga syarat modulo ganjil dan syarat tanda telah dipenuhi (akibat hukum resiprositas Hilbert).</p>
  <h4>Definisi &amp; notasi</h4><p>Terdapat (x, y, z) ∈ ℤ³ \ {(0,0,0)} dengan ax² + by² + cz² = 0 ⇔ tanda a,b,c berbeda dan -bc, -ac, -ab residu kuadratik mod |a|, |b|, |c|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keberadaan solusi untuk x² + 2y² - 3z² = 0 dan x² + 5y² - 6z² = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>x²+2y²-3z²=0: mod 2 (ok), mod 3 (-2≡1 mod 3 ok), solusi (1,1,1). x²+5y²-6z²=0: mod 5 (6≡1 ok), mod 3 (-5≡1 ok), solusi (1,1,1). Rujukan: Liu &amp; McOsker (2022). A new proof of Legendre's theorem on the Diophantine equation ax² + by² + cz² = 0. arXiv:1912.11750.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim teorema ini berlaku untuk persamaan derajat ≥ 3 (gagal pada contoh Selmer 3x³ + 4y³ + 5z³ = 0).</p>
  <h4>Keterkaitan</h4><p>Merupakan puncak teoretis pertama dari topik persamaan kuadrat ternari Buku 21.</p>
  <h4>Kesalahan umum</h4><p>Menghitung (-bc/|a|) memakai simbol Jacobi saja tanpa memeriksa faktor prima pembagi |a| satu per satu.</p>
  </details>

  <details>
  <summary><h3>D. Alur pembuktian turun Lagrange untuk z² = ax² + by²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.D ialah alur pembuktian turun lagrange untuk z² = ax² + by² dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ide konstruktif penurunan besar maksimum max(|a|, |b|) hingga tercapai |a| = 1 atau |b| = 1.</p>
  <h4>Poin bahasan</h4><p>Bila -ab adalah kuadrat mod c (misal k² ≡ a mod |b|), substitusi membentuk b' = (k² - a)/|b| yang berukuran lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Brahmagupta-Lagrange mengonversi solusi z² = ax² + b'y² kembali menjadi solusi z² = ax² + by².</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan satu langkah penurunan pada z² = 2x² + 7y² (cek: 7 = 2·3 + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Cari k mod 7 dengan k² ≡ 2 (mod 7): k = 3. Maka k² - 2 = 7 = 7·1 → b' = 1, sehingga solusi z² = 2x² + y² mudah: (1, 1, 0). Rujukan: Aitken (2006). Legendre's Theorem via Lagrange's Descent. California State University San Marcos Lecture Notes.</p>
  <h4>Batas Cakupan</h4><p>Bukti terperinci seluruh kasus batas |a|, |b| ≥ 2 dirujuk ke catatan Aitken (2006) dan Liu–McOsker (2022).</p>
  <h4>Keterkaitan</h4><p>Berbeda dari metode turun-tak-hingga negatif Fermat di Buku 23, di sini penurunan menghasilkan solusi nyata.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih residu k di luar rentang [-|b|/2, |b|/2] sehingga |b'| gagal mengecil.</p>
  </details>

  <details>
  <summary><h3>E. Persamaan khusus x² + 2y² = z² dan x² + 3y² = z²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.E ialah persamaan khusus x² + 2y² = z² dan x² + 3y² = z² dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan solusi parametrik bulat untuk keluarga ternari dengan koefisien kecil melalui proyeksi stereografis.</p>
  <h4>Poin bahasan</h4><p>Dari solusi dasar (1, 0, 1), garis y = t(x - 1) atau x = 1 + tu pada x² + dy² = z² menghasilkan parameterisasi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk x² + 2y² = z²: bentuk primitif diberi (|m² - 2n²|, 2mn, m² + 2n²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan dua solusi primitif pertama x² + 2y² = z² untuk (m, n) = (1, 1) dan (3, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>(1,1)→(1,2,3): 1+2·4=9=3²; (3,1)→(7,6,11): 49+72=121=11². Rujukan: Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggeneralisasi ke teori komposisi bentuk kuadrat biner Gauss.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kasus klasik x² + y² = z² (d = 1) dengan keluarga ternari ringan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kemungkinan penyederhanaan gcd saat m dan d memiliki faktor persekutuan.</p>
  </details>

  <details>
  <summary><h3>F. Prinsip lokal–global Hasse–Minkowski (tinjauan konseptual)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.F ialah prinsip lokal–global hasse–minkowski (tinjauan konseptual) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan Teorema Legendre sebagai kasus dimensi-3 dari prinsip lokal–global Hasse–Minkowski pada bentuk kuadrat.</p>
  <h4>Poin bahasan</h4><p>Sebuah bentuk kuadrat memiliki solusi rasional tak trivial bila dan hanya bila memiliki solusi di ℝ dan di setiap lapangan p-adik ℚ_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat lokal di bilangan prima ganjil p | abc dan p = ∞ direpresentasikan melalui simbol Hilbert (a, b)_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan simbol Hilbert (-ab, -ac)_3 pada x² + 2y² - 3z² = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p=3, a=-3, b=1, c=2: (-ab, -ac)_3 = (3, 6)_3 → karena (-2/3)=(1/3)=1, solusi lokal ada di ℚ_3. Rujukan: Liu &amp; McOsker (2022). A new proof of Legendre's theorem on the Diophantine equation ax² + by² + cz² = 0. arXiv:1912.11750.</p>
  <h4>Batas Cakupan</h4><p>Topologi lapangan p-adik ℚ_p dibahas secara konseptual tanpa teori ukuran Haar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 21 dengan teori bilangan aljabar lanjut di Rumpun 07.</p>
  <h4>Kesalahan umum</h4><p>Mengira prinsip Hasse berlaku universal bagi semua persamaan Diophantine kubik atau kuartik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Penyelesaian Ternari melalui Faktorisasi di Cincin Bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan faktorisasi aljabar biasa dan cincin bulat kuadratik kecil untuk menyelesaikan persamaan ternari tertentu seperti x² + y² = 2z² dan x² + 2y² = z².</p>

  <details>
  <summary><h3>A. Substitusi linier untuk menyelesaikan x² + y² = 2z²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.A ialah substitusi linier untuk menyelesaikan x² + y² = 2z² dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah x² + y² = 2z² menjadi u² + v² = z² melalui transformasi ortogonal sederhana.</p>
  <h4>Poin bahasan</h4><p>Karena x² + y² genap, x dan y memiliki paritas sama sehingga u = (x + y)/2 dan v = (x - y)/2 keduanya bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>u² + v² = ((x+y)/2)² + ((x-y)/2)² = (x² + y²)/2 = z².</p>
  <h4>Rumus &amp; prosedur</h4><p>Temukan dua solusi primitif x² + y² = 2z² dari tripel (3, 4, 5) dan (5, 12, 13).</p>
  <h4>Contoh &amp; latihan</h4><p>(u,v)=(3,4)→x=7, y=1, z=5 (49+1=50=2·25); (u,v)=(5,12)→x=17, y=7, z=13 (289+49=338=2·169). Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Hanya bekerja ketika x dan y dapat disubstitusi menghasilkan koefisien simetris 1.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana teknik reduksi mengubah masalah baru menjadi tripel Pythagoras standar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap x = 7, y = 1, z = 5 menghasilkan solusi tak valid karena tanda minus di v = (x - y)/2.</p>
  </details>

  <details>
  <summary><h3>B. Faktorisasi langsung (z - x)(z + x) = dy²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.B ialah faktorisasi langsung (z - x)(z + x) = dy² dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggeneralisasi metode faktorisasi Bab 2.A untuk menyelesaikan x² + dy² = z² dengan d bebas kuadrat positif.</p>
  <h4>Poin bahasan</h4><p>Faktor g = gcd(z - x, z + x) terbatas oleh pembagi 2x atau 2z, sehingga pasangan koprima (z - x)/g dan (z + x)/g membagi d dengan rasio kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus d = 3: (z - x)(z + x) = 3y² menghasilkan dua cabang parameter: (3m² - n², 2mn, 3m² + n²) dan turunannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan dua solusi primitif x² + 3y² = z² dari cabang z - x = 3n², z + x = m².</p>
  <h4>Contoh &amp; latihan</h4><p>m=5, n=1 memberi z=14, x=11, y=5 (11²+3·5²=121+75=196=14²); m=1, n=1 memberi x=1, y=1, z=2 (1²+3·1²=4=2²). Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Untuk d yang bukan bilangan Heegner/UFD, metode ini hanya mencakup solusi dari faktorisasi bilangan bulat biasa.</p>
  <h4>Keterkaitan</h4><p>Memperluas faktorisasi Bab 2.A ke bentuk ternari diagonal.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperiksa paritas z - x dan z + x agar x dan z keduanya bilangan bulat.</p>
  </details>

  <details>
  <summary><h3>C. Faktorisasi pada cincin ℤ[√-2] untuk persamaan x² + 2y² = z³</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.C ialah faktorisasi pada cincin ℤ[√-2] untuk persamaan x² + 2y² = z³ dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan contoh singkat kekuatan faktorisasi unik di ℤ[√-2] pada persamaan kuadrat-kubik ringan.</p>
  <h4>Poin bahasan</h4><p>Persamaan (x + y√-2)(x - y√-2) = z³ memanfaatkan sifat bahwa unit ℤ[√-2] hanya ±1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika gcd(x, 2y) = 1, kedua faktor saling koprima sehingga x + y√-2 = (a + b√-2)³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi (a + b√-2)³ untuk (a, b) = (1, 1) guna memperoleh satu solusi x² + 2y² = z³.</p>
  <h4>Contoh &amp; latihan</h4><p>(1+√-2)³ = (1-6) + (3-2)√-2 = -5 + √-2 → x=5, y=1, z=3 (25 + 2 = 27 = 3³). Rujukan: Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Fokus utama tetap pada persamaan ternari kuadratik; contoh kubik ini hanya selingan perbandingan metode.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi faktorisasi di cincin bulat imajiner untuk Bab 17 (bilangan bulat Gauss).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan himpunan unit ℤ[√-2] ({±1}) dengan unit ℤ[i] ({±1, ±i}).</p>
  </details>

  <details>
  <summary><h3>D. Metode substitusi rasional dari satu solusi awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.D ialah metode substitusi rasional dari satu solusi awal dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan satu solusi diketahui (x₀, y₀, z₀) dari ax² + by² = cz² untuk membangkitkan tak hingga solusi bulat.</p>
  <h4>Poin bahasan</h4><p>Proyeksi dari titik rasional (x₀/z₀, y₀/z₀) pada elips/hiperbola ax² + by² = c memakai garis bergradien rasional t.</p>
  <h4>Definisi &amp; notasi</h4><p>Menghasilkan keluarga parametrik derajat-2 dalam (u, v) dengan gcd(u, v) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari (1, 1, 1) pada x² + 2y² = 3z², hitung solusi baru dengan garis u = 1 + t, v = 1 + 2t.</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi (1+t)²+2(1+2t)²=3 ⇒ 9t²+10t=0 ⇒ t=-10/9 → (x,y,z)=(-1,-11,9) atau (1,11,9): 1+242=243=3·81. Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan gradien t yang menghasilkan pembagian nol hanya mengembalikan titik awal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri proyeksi Bab 7.B dengan teorema eksistensi Legendre Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Mengambil t = 0 yang hanya mengulang solusi awal (1, 1, 1).</p>
  </details>

  <details>
  <summary><h3>E. Menyaring kegagalan metode faktorisasi akibat faktor persekutuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.E ialah menyaring kegagalan metode faktorisasi akibat faktor persekutuan dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan asumsi gcd(A, B) = 1 dalam A·B = k·y² gagal sehingga perlu memisahkan faktor d = gcd(A, B).</p>
  <h4>Poin bahasan</h4><p>Untuk x² + y² = z², g = gcd(z - x, z + x) = 2 saat z, x ganjil; untuk x² + 5y² = z², faktor d bisa bernilai 1, 2, 5, atau 10.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu daftarkan semua kemungkinan pembagi d dari 2·coeff(x)·coeff(z) sebelum menyimpulkan faktorisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa gcd(z - x, z + x) pada solusi (x, y, z) = (2, 1, 3) untuk x² + 5y² = z².</p>
  <h4>Contoh &amp; latihan</h4><p>z-x=1, z+x=5 → gcd(1,5)=1; pada solusi (4, 1, 5) untuk x²+9y²=z² → z-x=1, z+x=9. Rujukan: Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma faktorisasi kuadratik besar (QS/GNFS).</p>
  <h4>Keterkaitan</h4><p>Mencegah hilangnya keluarga solusi akibat terlalu dini mengasumsikan koprima.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gcd(z - x, z + x) = 1 selalu berlaku bagi semua persamaan x² + dy² = z².</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel Acuan Tripel Primitif Kecil dan Konteks Plimpton 322</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan tabel acuan terurut tripel primitif dengan hipotenusa c ≤ 100 beserta catatan historis tablet Babilonia Plimpton 322 sebagai bukti tertua penggunaan parameterisasi tripel.</p>

  <details>
  <summary><h3>A. Daftar lengkap 16 tripel primitif dengan hipotenusa c ≤ 100</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.A ialah daftar lengkap 16 tripel primitif dengan hipotenusa c ≤ 100 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel acuan terverifikasi seluruh tripel primitif berhipotenusa ≤ 100 lengkap dengan pasangan pembangkit (m, n).</p>
  <h4>Poin bahasan</h4><p>Urutan berdasarkan nilai hipotenusa c dari 5 sampai 97.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua tripel memenuhi gcd(a, b) = 1, a ganjil, b genap, dan c ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi jumlah tripel primitif dengan c ≤ 100 serta empat anggota terbesarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Total c ≤ 100: 16 tripel; empat terakhir: (65,72,97), (39,80,89), (13,84,85), (36,77,85) — semua memenuhi a²+b²=c². Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tabel penuh c &gt; 100 dihasilkan secara otomatis memakai fungsi Python di Bab 4.E.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi latihan Bab 13–15 dan verifikasi taksiran Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan tripel non-primitif seperti (6, 8, 10) atau (18, 24, 30) ke dalam hitungan 16 tripel primitif.</p>
  </details>

  <details>
  <summary><h3>B. Analisis pasangan tripel primitif dengan hipotenusa kembar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.B ialah analisis pasangan tripel primitif dengan hipotenusa kembar dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi nilai c ≤ 100 yang dimiliki oleh dua tripel primitif berbeda dan mengaitkannya dengan faktorisasi prima c.</p>
  <h4>Poin bahasan</h4><p>Nilai c terkecil dengan dua tripel primitif ialah c = 65 = 5·13; nilai kedua ialah c = 85 = 5·17.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk c = p₁p₂ (p_i ≡ 1 mod 4 berbeda), banyak tripel primitif tepat 2^{2-1} = 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua tripel primitif untuk c = 65 dan kedua tripel primitif untuk c = 85.</p>
  <h4>Contoh &amp; latihan</h4><p>c=65: (63,16,65) &amp; (33,56,65); c=85: (77,36,85) &amp; (13,84,85). Cek: 77²+36²=5929+1296=7225=85², 13²+84²=169+7056=7225. Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Kasus 3 faktor prima berbeda seperti c = 5·13·17 = 1105 (4 tripel) hanya disebut sebagai contoh lanjut.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman rumus 2^{r-1} pada Bab 5.C secara numerik nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira c = 25 = 5² juga menghasilkan dua tripel primitif berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Prasasti Babilonia Plimpton 322 dan representasi seksagesimal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.C ialah prasasti babilonia plimpton 322 dan representasi seksagesimal dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan tablet tanah liat Plimpton 322 (~1800 SM) yang memuat 15 baris tripel Pythagoras besar dalam basis 60.</p>
  <h4>Poin bahasan</h4><p>Baris pertama tablet memuat tripel (119, 120, 169) yang dibangun dari pasangan seksagesimal teratur (m, n) = (12, 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pasangan (m, n) hanya menggunakan faktor prima 2, 3, dan 5 (bilangan reguler basis 60).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi baris 1 Plimpton 322 dari (m, n) = (12, 5) menggunakan rumus Euclid.</p>
  <h4>Contoh &amp; latihan</h4><p>(12,5) → (119, 120, 169); selisih kedua kaki 120 - 119 = 1. Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Diskusi arkeologi-linguistik teks paku Babilonia berada di luar lingkup matematika ini.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks sejarah nyata bagi tabel tripel modern di subbab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira bangsa Babilonia memakai rumus desimal modern untuk menulis entri Plimpton 322.</p>
  </details>

  <details>
  <summary><h3>D. Pengurutan tabel berdasarkan luas L = ab/2 dan perimeter P</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.D ialah pengurutan tabel berdasarkan luas l = ab/2 dan perimeter p dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan alternatif pengindeksan tabel tripel berdasarkan luas segitiga bulat dan keliling segitiga.</p>
  <h4>Poin bahasan</h4><p>Pada tripel primitif, L = mn(m² - n²) selalu habis dibagi 6 dan P = 2m(m + n) selalu genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua tripel primitif berbeda dapat memiliki keliling sama; pasangan terkecil ialah (195, 748, 773) dan (364, 627, 725) yang keduanya berkeliling P = 1716.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan luas dan keliling untuk (3, 4, 5), (5, 12, 13), (8, 15, 17), dan (7, 24, 25).</p>
  <h4>Contoh &amp; latihan</h4><p>(3,4,5): L=6, P=12; (5,12,13): L=30, P=30; (8,15,17): L=60, P=40; (7,24,25): L=84, P=56. Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Masalah mencari tripel primitif berluas sama dikaitkan dengan kurva eliptik di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyokong soal optimasi luas dan keliling pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan berdasarkan hipotenusa selalu identik dengan urutan berdasarkan keliling P.</p>
  </details>

  <details>
  <summary><h3>E. Pola digit satuan (mod 10) dan mod 12 pada tripel primitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.E ialah pola digit satuan (mod 10) dan mod 12 pada tripel primitif dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekap distribusi sisa modulo 10 dan 12 dari ketiga sisi pada tabel tripel primitif kecil.</p>
  <h4>Poin bahasan</h4><p>Hipotenusa c selalu ganjil dan ≡ 1 (mod 4), sehingga digit satuannya hanya dapat bernilai 1, 3, 5, 7, atau 9.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tripel primitif, salah satu dari a atau b pasti habis dibagi 3 dan tepat kaki genap b habis dibagi 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek pembagi 4 dan 3 pada tiga tripel: (11, 60, 61), (13, 84, 85), dan (35, 12, 37).</p>
  <h4>Contoh &amp; latihan</h4><p>(11,60,61): 12|60; (13,84,85): 12|84; (35,12,37): 12|12. Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Kajian distribusi Dirichlet prima ≡ 1 (mod 4) untuk c prima tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji cepat Bab 1.D untuk verifikasi entri tabel.</p>
  <h4>Kesalahan umum</h4><p>Mengira 3 dan 4 selalu membagi sisi yang sama (contoh tandingan: (5, 12, 13) benar, tetapi (8, 15, 17) membagi sisi berbeda).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Katalog Kesalahan Umum Tripel Pythagoras dan Ternari</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendiagnosis lima kekeliruan paling sering muncul saat membangun, menyaring, dan menganalisis tripel Pythagoras serta persamaan kuadrat ternari.</p>

  <details>
  <summary><h3>A. Menggunakan parameter (m, n) berparitas sama atau tidak koprima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.A ialah menggunakan parameter (m, n) berparitas sama atau tidak koprima dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak langsung pelanggaran gcd(m, n) = 1 atau m ≢ n (mod 2) pada hasil rumus Euclid.</p>
  <h4>Poin bahasan</h4><p>Jika keduanya ganjil, seluruh a, b, c menjadi genap (gcd ≥ 2); jika gcd(m, n) = d &gt; 1, seluruh a, b, c terbagi d².</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Euclid tetap menghasilkan tripel Pythagoras yang sah, tetapi bukan tripel primitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil (m, n) = (5, 3) dan (m, n) = (4, 2) terhadap tripel primitif induknya.</p>
  <h4>Contoh &amp; latihan</h4><p>(5,3)→(16,30,34)=2·(8,15,17); (4,2)→(12,16,20)=4·(3,4,5). Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak melarang penggunaan non-primitif bila memang diminta secara eksplisit.</p>
  <h4>Keterkaitan</h4><p>Memperkuat syarat ketat pada Bab 2.B dan Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (16, 30, 34) primitif karena berasal dari pasangan prima berbeda (5, 3).</p>
  </details>

  <details>
  <summary><h3>B. Salah menganggap syarat perlu c ≡ 1 (mod 4) sebagai syarat cukup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.B ialah salah menganggap syarat perlu c ≡ 1 (mod 4) sebagai syarat cukup dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan contoh tandingan eksplisit bahwa bilangan c ≡ 1 (mod 4) dapat gagal menjadi hipotenusa tripel primitif.</p>
  <h4>Poin bahasan</h4><p>Setiap bilangan yang memuat faktor prima q ≡ 3 (mod 4) tidak dapat menjadi hipotenusa primitif meskipun c ≡ 1 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh terkecil: c = 9 = 3² ≡ 1 (mod 4) dan c = 21 = 3·7 ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan tidak ada tripel primitif berhipotenusa 9 maupun 21 melalui daftar kuadrat ≤ 21.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c=9: c²=81, kuadrat kurang dari 81 hanya {1,4,9,16,25,36,49,64}; tak ada pasangan berjumlah 81. Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Teorema karakterisasi penuh prima q ≡ 3 (mod 4) dibuktikan mendalam di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan logika konvers pada Bab 1.E dan Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua bilangan 4k + 1 pasti menjadi hipotenusa suatu tripel primitif.</p>
  </details>

  <details>
  <summary><h3>C. Melupakan faktor skala k saat mencari semua tripel dengan sisi s</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.C ialah melupakan faktor skala k saat mencari semua tripel dengan sisi s dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengilustrasikan mengapa metode faktorisasi m, n saja sering melewatkan tripel non-primitif yang mengandung sisi s.</p>
  <h4>Poin bahasan</h4><p>Tripel (a, b, c) dapat diperoleh sebagai k·(a', b', c') dengan s = k·a', s = k·b', atau s = k·c'.</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib mengulang pencarian untuk seluruh pembagi d | s dengan d ≥ 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan tripel berhipotenusa c = 15 yang terlewat bila hanya mencari tripel primitif.</p>
  <h4>Contoh &amp; latihan</h4><p>15 memiliki faktor 3≡3 (mod 4) sehingga 0 tripel primitif; namun 3·(3,4,5)=(9,12,15) adalah tripel valid! Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan bulat positif; solusi negatif tidak dihitung dalam konteks segitiga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur invers Bab 5.D agar tidak kehilangan jawaban.</p>
  <h4>Kesalahan umum</h4><p>Menjawab nol tripel Pythagoras untuk hipotenusa c = 15.</p>
  </details>

  <details>
  <summary><h3>D. Menghilangkan tanda minus pada uji Legendre (-bc mod |a|)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.D ialah menghilangkan tanda minus pada uji legendre (-bc mod |a|) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan betapa seringnya tanda minus pada -bc, -ac, dan -ab terlupa saat menguji persamaan ax² + by² + cz² = 0.</p>
  <h4>Poin bahasan</h4><p>Pada by² + cz² ≡ 0 (mod p), diperoleh (y/z)² ≡ -c/b ≡ -bc/b² (mod p), bukan +bc.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda negatif selalu wajib hadir kecuali persamaan sudah ditulis dalam bentuk z² = ax² + by².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan uji keliru (+bc) vs uji benar (-bc) pada 3x² + 5y² - 7z² = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3x²+5y²-7z²=0 (a=3, b=5, c=-7): -bc = +35 ≡ 2 (mod 3), (2/3)=-1 → mustahil; uji salah memakai bc=-35≡1 akan tertipu. Rujukan: Aitken (2006). Legendre's Theorem via Lagrange's Descent. California State University San Marcos Lecture Notes.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau bentuk diagonal bebas kuadrat seperti di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi penerapan Teorema Legendre Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis syarat (bc/p) = 1 ketika persamaan berada dalam bentuk ax² + by² + cz² = 0.</p>
  </details>

  <details>
  <summary><h3>E. Mengasumsikan persamaan kuadrat ternari lokal pasti mudah diselesaikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.E ialah mengasumsikan persamaan kuadrat ternari lokal pasti mudah diselesaikan dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa mengetahui solusi ada dari Teorema Legendre tidak otomatis menghasilkan solusi kecil.</p>
  <h4>Poin bahasan</h4><p>Untuk koefisien besar a, b, c, solusi minimal (x, y, z) bisa berukuran besar menurut batas Holzer.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Holzer: jika ax² + by² + cz² = 0 memiliki solusi bulat tak trivial, terdapat solusi dengan |x| ≤ √|bc|, |y| ≤ √|ac|, |z| ≤ √|ab|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas atas Holzer untuk solusi minimal x² + 2y² - 3z² = 0 dan bandingkan dengan (1, 1, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>|x|≤√6≈2,45, |y|≤√3≈1,73, |z|≤√2≈1,41; solusi (1,1,1) memenuhi semua batas dengan ketat. Rujukan: Liu &amp; McOsker (2022). A new proof of Legendre's theorem on the Diophantine equation ax² + by² + cz² = 0. arXiv:1912.11750.</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap teorema Holzer oleh Mordell (1969) tidak diuraikan di sini.</p>
  <h4>Keterkaitan</h4><p>Memberi peringatan ukuran komputasional saat membangun solusi ternari.</p>
  <h4>Kesalahan umum</h4><p>Mencari solusi hanya untuk |x|, |y|, |z| ≤ 10 pada persamaan berkoefisien ratusan lalu menyimpulkan tak ada solusi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur Membangun dan Mengklasifikasi Tripel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan bertingkat untuk menguasai pembangkitan parameter, pohon Berggren, verifikasi tiga lapis, dan pemulihan parameter (k, m, n).</p>

  <details>
  <summary><h3>A. Latihan tingkat dasar: bangkitkan tripel dari pasangan (m, n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.A ialah latihan tingkat dasar: bangkitkan tripel dari pasangan (m, n) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kelancaran menghitung (m² - n², 2mn, m² + n²) dan menguji apakah hasilnya primitif.</p>
  <h4>Poin bahasan</h4><p>Soal mencakup campuran pasangan valid dan pasangan jebakan (paritas sama atau tidak koprima).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pasangan diuji dulu gcd(m, n) dan paritasnya sebelum dikuadratkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan pasangan (m, n) = (7, 2), (7, 4), dan (9, 3).</p>
  <h4>Contoh &amp; latihan</h4><p>(7,2)→(45, 28, 53); (7,4)→(33, 56, 65); (9,3) gagal gcd=3 → menghasilkan 9·(8,6,10)=(72,54,90) non-primitif. Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan solusi dengan parameter negatif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2.B dan Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerima keluaran (72, 54, 90) sebagai primitif tanpa mengecek gcd(9, 3).</p>
  </details>

  <details>
  <summary><h3>B. Latihan pemulihan parameter (k, m, n) dari tripel acak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.B ialah latihan pemulihan parameter (k, m, n) dari tripel acak dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih keterampilan mencari representasi unik setiap tripel baik primitif maupun non-primitif.</p>
  <h4>Poin bahasan</h4><p>Gunakan langkah gcd terlebih dahulu, lalu urutkan agar kaki pertama ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>k = gcd(a, b, c), m = √((c'+a')/2), n = √((c'-a')/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pulihkan (k, m, n) untuk (39, 80, 89), (28, 96, 100), dan (119, 120, 169).</p>
  <h4>Contoh &amp; latihan</h4><p>(39,80,89)→k=1, m=8, n=5; (28,96,100)→k=4, (7,24,25), m=4, n=3; (119,120,169)→k=1, m=12, n=5. Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Hanya bekerja pada tripel yang valid.</p>
  <h4>Keterkaitan</h4><p>Menguatkan penguasaan rumus invers Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan k = 4 pada (28, 96, 100) sehingga √((100+28)/2) tidak memberi pasangan primitif.</p>
  </details>

  <details>
  <summary><h3>C. Latihan penelusuran jalur pohon Berggren ke atas dan ke bawah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.C ialah latihan penelusuran jalur pohon berggren ke atas dan ke bawah dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perkalian matriks A, B, C serta perhitungan mundur menuju akar (3, 4, 5).</p>
  <h4>Poin bahasan</h4><p>Gunakan matriks 3×3 Berggren dari Bab 3.A.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap anak memiliki hipotenusa lebih besar dari induknya; hanya satu dari A⁻¹, B⁻¹, C⁻¹ memberi tiga koordinat positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung anak cabang C dari (5, 12, 13).</p>
  <h4>Contoh &amp; latihan</h4><p>C·(5,12,13)=(45, 28, 53) (cek 45²+28²=2025+784=2809=53²). Rujukan: Berggren (1934). Pytagoreiska trianglar. Tidskrift för elementär matematik, fysik och kemi, 17, 129–139. Lihat pula Burton (2010).</p>
  <h4>Batas Cakupan</h4><p>Tidak meminta penulisan pohon kedalaman &gt; 3 secara manual.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan operasional langsung bagi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda elemen baris 1 dan 2 saat menerapkan matriks C.</p>
  </details>

  <details>
  <summary><h3>D. Latihan pengelompokan tripel berdasarkan kaki dan hipotenusa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.D ialah latihan pengelompokan tripel berdasarkan kaki dan hipotenusa dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pencarian seluruh tripel primitif yang memenuhi batasan satu sisi.</p>
  <h4>Poin bahasan</h4><p>Kombinasikan faktorisasi a = d₁d₂, b/2 = mn, dan syarat prima c ≡ 1 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung jumlah jawaban dulu memakai 2^{r-1} agar tidak ada solusi yang terlewat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari seluruh tripel primitif dengan kaki ganjil a = 35 dan hipotenusa c = 145 = 5·29.</p>
  <h4>Contoh &amp; latihan</h4><p>a=35=5·7 (2 tripel): (35,12,37) dan (35,612,613). c=145 (2 tripel): (17,144,145) dan (143,24,145). Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada solusi primitif saja.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan penuh Bab 5.A dan Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menemukan satu tripel untuk a = 35 karena lupa faktorisasi trivial 35 = 1·35.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penarikan kesimpulan dari uji kongruensi modulo 60</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.E ialah latihan penarikan kesimpulan dari uji kongruensi modulo 60 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih deteksi cepat tripel mustahil tanpa perlu menghitung kuadrat penuh bilangan besar.</p>
  <h4>Poin bahasan</h4><p>Periksa apakah 60 | abc, paritas (ganjil, genap, ganjil), dan c ≡ 1 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan satu uji langsung menggugurkan kandidat tripel primitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi kandidat palsu dari daftar: (11, 22, 25), (17, 144, 145), dan (23, 24, 33).</p>
  <h4>Contoh &amp; latihan</h4><p>(11,22,25) gagal 3|abc; (23,24,33) gagal 5|abc; (17,144,145) lolos semua uji (17²+144²=289+20736=21025=145²). Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Uji lolos tidak membuktikan keabsahan mutlak tanpa memeriksa a² + b² = c².</p>
  <h4>Keterkaitan</h4><p>Menyaring soal pilihan ganda atau komputasi cepat Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menerima (11, 16, 19) hanya karena paritas (ganjil, genap, ganjil) sudah benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Mencari Sisi dan Menyelesaikan Ternari Ringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memuat latihan invers mencari sisi yang hilang, menguji keberadaan solusi persamaan kuadrat ternari dengan Teorema Legendre, dan membangun parametrisasi sederhana.</p>

  <details>
  <summary><h3>A. Mencari sisi hilang dengan faktorisasi selisih kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.A ialah mencari sisi hilang dengan faktorisasi selisih kuadrat dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai identitas c² - a² = (c - a)(c + a) untuk mencari kaki kedua atau hipotenusa secara efisien.</p>
  <h4>Poin bahasan</h4><p>Menghindari perhitungan kuadrat besar bila dua sisi berdekatan.</p>
  <h4>Definisi &amp; notasi</h4><p>b = √((c - a)(c + a)) untuk c dan a diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kaki b untuk (a, c) = (21, 29) dan (a, c) = (99, 101).</p>
  <h4>Contoh &amp; latihan</h4><p>(29-21)(29+21)=8·50=400→b=20; (101-99)(101+99)=2·200=400→b=20. Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan jawaban bulat jika pasangan (a, c) memang bagian tripel Pythagoras.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik faktorisasi Bab 2.A dalam perhitungan tangan cepat.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 101² - 99² secara panjang dan rawan salah aritmetika.</p>
  </details>

  <details>
  <summary><h3>B. Mencari seluruh segitiga siku-siku bulat dengan sisi terkecil 9</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.B ialah mencari seluruh segitiga siku-siku bulat dengan sisi terkecil 9 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembangkitan seluruh tripel (primitif maupun non-primitif) dengan satu sisi terkecil diketahui.</p>
  <h4>Poin bahasan</h4><p>Uji semua kemungkinan 9 sebagai kaki ganjil primitif maupun sebagai kelipatan 3·3.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktorisasi d₁d₂ = 9 memberi (9, 1) dan kelipatan k=3 memberi 3·(3,4,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan seluruh tripel Pythagoras yang memuat sisi 9.</p>
  <h4>Contoh &amp; latihan</h4><p>Primitif: (9,40,41) dari 9=1·9; non-primitif: (9,12,15) dari 3·(3,4,5). Cek: 9²+40²=1681=41², 9²+12²=225=15². Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Batas hanya untuk tripel dengan sisi positif.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan penuh Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan (9, 12, 15) karena hanya mencari faktorisasi koprima dari 9.</p>
  </details>

  <details>
  <summary><h3>C. Latihan uji eksistensi Legendre pada persamaan ternari</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.C ialah latihan uji eksistensi legendre pada persamaan ternari dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih prosedur normalisasi bebas kuadrat lalu pengujian syarat tanda dan residu kuadratik lokal.</p>
  <h4>Poin bahasan</h4><p>Gunakan format ax² + by² + cz² = 0 dengan a, b, c saling koprima berpasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek: (1) tanda tidak seragam, (2) (-bc/|a|), (-ac/|b|), (-ab/|c|) bernilai +1 pada setiap prima pembagi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah x² + 3y² - 5z² = 0 dan x² + 2y² - 5z² = 0 memiliki solusi bulat tak trivial.</p>
  <h4>Contoh &amp; latihan</h4><p>x²+3y²-5z²=0: mod 3 → 5≡2 (gagal, (2/3)=-1). x²+2y²-5z²=0: mod 5 → -2≡3 (gagal, (3/5)=-1). Rujukan: Aitken (2006). Legendre's Theorem via Lagrange's Descent. California State University San Marcos Lecture Notes.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keputusan eksistensi dan bukti penolakan, bukan optimasi pencarian solusi besar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan penerapan Teorema Legendre Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba brute force x, y, z hingga 20 pada x² + 3y² - 5z² = 0 alih-alih uji mod 3.</p>
  </details>

  <details>
  <summary><h3>D. Latihan menemukan satu solusi awal untuk persamaan ternari yang lolos uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.D ialah latihan menemukan satu solusi awal untuk persamaan ternari yang lolos uji dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pencarian solusi kecil di dalam batas Holzer setelah Teorema Legendre mengonfirmasi eksistensi.</p>
  <h4>Poin bahasan</h4><p>Uji kandidat |z| ≤ √|ab| secara berurutan dimulai dari z = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika cz² + by² = -ax², substitusi z kecil dan cek apakah (-ax² - by²) habis dibagi c atau berupa kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Temukan satu solusi bulat tak trivial untuk x² + 3y² = 7z² dan 2x² + 3y² = 5z².</p>
  <h4>Contoh &amp; latihan</h4><p>x²+3y²=7z²: coba z=1 → x=2, y=1 (4+3=7); 2x²+3y²=5z²: coba z=1 → x=1, y=1 (2+3=5). Rujukan: Liu &amp; McOsker (2022). A new proof of Legendre's theorem on the Diophantine equation ax² + by² + cz² = 0. arXiv:1912.11750.</p>
  <h4>Batas Cakupan</h4><p>Bila koefisien besar, gunakan algoritma turun Lagrange (Bab 8.D).</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori eksistensi Legendre dengan konstruksi eksplisit solusi.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa tanda negatif solusi yang pada persamaan kuadrat juga tetap sah.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penurunan satu langkah Lagrange pada bentuk z² = ax² + by²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.E ialah latihan penurunan satu langkah lagrange pada bentuk z² = ax² + by² dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih konstruksi reduksi parameter b' = (k² - a)/b untuk memperkecil persamaan ternari.</p>
  <h4>Poin bahasan</h4><p>Pilih k residu mutlak terkecil dengan k² ≡ a (mod |b|).</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan hasil |b'| &lt; |b| serta keluarkan faktor kuadrat jika b' tidak bebas kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi z² = 3x² + 13y² satu langkah menggunakan k dengan k² ≡ 3 (mod 13).</p>
  <h4>Contoh &amp; latihan</h4><p>k=4 (4²=16≡3 mod 13) → 16-3=13=13·1 → b'=1, sehingga tereduksi langsung ke z²=3x²+y² yang memiliki solusi jelas (x, y, z) = (1, 1, 2). Rujukan: Aitken (2006). Legendre's Theorem via Lagrange's Descent. California State University San Marcos Lecture Notes.</p>
  <h4>Batas Cakupan</h4><p>Cakupan latihan dibatasi pada satu atau dua langkah penurunan tanpa kasus rumit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan algoritma turun Bab 8.D secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua persamaan dengan k² ≡ a (mod b) langsung memenuhi syarat di mod a tanpa mengeceknya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal Cerita Geometri, Konstruksi, dan Aplikasi Terapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan tripel Pythagoras dan persamaan ternari pada konteks nyata: tangga bersandar pada dinding, pemetaan sudut siku-siku lapangan, kisi piksel, dan pengkodean geometris.</p>

  <details>
  <summary><h3>A. Masalah ukuran tangga, dinding, dan jarak kaki tangga bulat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.A ialah masalah ukuran tangga, dinding, dan jarak kaki tangga bulat dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan posisi tangga sepanjang c, tinggi dinding a, dan jarak kaki b sebagai tripel Pythagoras.</p>
  <h4>Poin bahasan</h4><p>Pergeseran kaki tangga mengubah (a, b) namun menjaga panjang tangga c tetap konstan — terkait langsung dengan hipotenusa kembar.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan c = 65 atau c = 85 (atau kelipatannya seperti c = 25) untuk membangun dua posisi tangga bulat berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tangga 25 meter bersandar pada dinding. Hitung dua konfigurasi posisi bulat berbeda untuk tinggi dan jarak kaki.</p>
  <h4>Contoh &amp; latihan</h4><p>c=25: primitif (7,24,25) dan non-primitif 5·(3,4,5)=(15,20,25). Kaki tangga bergeser dari 7 m ke 15 m sementara tinggi turun dari 24 m ke 20 m. Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Ketebalan tangga dan sudut aman gesekan permukaan diabaikan dalam model matematis murni.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep hipotenusa kembar Bab 5.C dan Bab 10.B ke masalah fisik sederhana.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencari satu solusi karena lupa memperhitungkan kelipatan tripel (3, 4, 5).</p>
  </details>

  <details>
  <summary><h3>B. Pembuatan sudut siku-siku di lapangan dengan tali bersimpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.B ialah pembuatan sudut siku-siku di lapangan dengan tali bersimpul dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan metode tradisional pembentangan tali 12 simpul (3–4–5) dan alternatif lain berskala besar untuk lahan luas.</p>
  <h4>Poin bahasan</h4><p>Untuk toleransi lahan lebih besar, digunakan kelipatan seperti (9, 12, 15) atau tripel primitif (8, 15, 17).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang tali total sama dengan keliling P = a + b + c = 2m(m + n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang tali total untuk membuat sudut siku-siku menggunakan (5, 12, 13) dan (8, 15, 17).</p>
  <h4>Contoh &amp; latihan</h4><p>P(5,12,13) = 30 m; P(8,15,17) = 40 m. Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Faktor mulur tali elastis tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat keliling tripel Bab 10.D pada konteks survei lapangan dasar.</p>
  <h4>Kesalahan umum</h4><p>Membagi tali menjadi 12 ruas tapi salah menempatkan hipotenusa di antara dua sisi pendek.</p>
  </details>

  <details>
  <summary><h3>C. Rotasi rasional pada kisi piksel dan grafik komputer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.C ialah rotasi rasional pada kisi piksel dan grafik komputer dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pasangan (a/c, b/c) dari tripel Pythagoras untuk membangun matriks rotasi ortogonal 2D tanpa trigonometri floating-point.</p>
  <h4>Poin bahasan</h4><p>Matriks R = (1/c) [[a, -b], [b, a]] memiliki det(R) = (a² + b²)/c² = 1 dan menjaga jarak Euclidean.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sudut mendekati 36,87° gunakan (4/5, 3/5); untuk ~22,62° gunakan (12/13, 5/13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar titik kisi (10, 0) menggunakan matriks rotasi berbasis tripel (3, 4, 5).</p>
  <h4>Contoh &amp; latihan</h4><p>R·(10,0)^T = (1/5)(30, 40)^T = (6, 8)^T (titik bulat eksak, jarak tetap 10). Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rotasi kuaternion 3D (yang terkait dengan jumlah empat kuadrat Buku 22).</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan aplikasi titik rasional lingkaran satuan Bab 7.A di bidang komputasi grafis.</p>
  <h4>Kesalahan umum</h4><p>Memakai pasangan (a, b) yang bukan tripel Pythagoras sehingga rotasi mendistorsi skala gambar.</p>
  </details>

  <details>
  <summary><h3>D. Desain kuda-kuda atap dan balok penopang simetris</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.D ialah desain kuda-kuda atap dan balok penopang simetris dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan segitiga sama kaki yang terbentuk dari dua segitiga siku-siku Pythagoras yang disatukan pada tingginya.</p>
  <h4>Poin bahasan</h4><p>Tinggi atap a, setengah bentang b, dan panjang kasau miring c membentuk tripel (a, b, c) dengan bentang penuh 2b.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas penampang atap sama dengan L = a · b dan keliling total sama dengan 2b + 2c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang kuda-kuda simetris dengan tinggi 8 m dan bentang penuh 30 m; hitung panjang kasau dan luas penampang.</p>
  <h4>Contoh &amp; latihan</h4><p>Setengah bentang b=15 m, tinggi a=8 m → c=√(64+225)=17 m; luas penampang = 8·15 = 120 m². Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Analisis beban struktur, angin, dan standar teknik sipil berada pada Bidang 10 (Teknik Sipil).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan pengenalan cepat tripel (8, 15, 17) pada masalah geometri ruang sederhana.</p>
  <h4>Kesalahan umum</h4><p>Mengambil bentang penuh 30 m alih-alih setengah bentang 15 m saat menghitung panjang kasau.</p>
  </details>

  <details>
  <summary><h3>E. Jarak kisi bulat pada masalah pengawasan drone dan pemetaan radar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.E ialah jarak kisi bulat pada masalah pengawasan drone dan pemetaan radar dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi titik kisi (x, y) di sekitar stasiun pusat (0, 0) yang berjarak bulat tepat R.</p>
  <h4>Poin bahasan</h4><p>Titik-titik kisi yang memenuhi x² + y² = R² muncul dari delapan simetri setiap tripel Pythagoras berhipotenusa R.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk R = 25, terdapat solusi sumbu (±25, 0), (0, ±25), 8 titik dari (15, 20, 25), dan 8 titik dari (7, 24, 25) = 20 titik kisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total titik kisi bulat (x, y) ∈ ℤ² yang berjarak tepat R = 13 dari titik asal (0, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>4 titik sumbu (±13, 0), (0, ±13) ditambah 8 simetri dari (±5, ±12) dan (±12, ±5) = 12 titik kisi. Rujukan: Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas rumus fungsi jumlah titik kisi r₂(n) secara umum (ranah Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pencacahan solusi sumbu dan kuadran dengan himpunan tripel Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan 4 titik pada sumbu koordinat (±R, 0) dan (0, ±R).</p>
  </details>

  <details>
  <summary><h3>F. Perhitungan diagonal ruang balok Euler (pengantar brick)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.F ialah perhitungan diagonal ruang balok euler (pengantar brick) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan konsep balok Euler (a, b, c) di mana ketiga diagonal bidang merupakan bilangan bulat serentak.</p>
  <h4>Poin bahasan</h4><p>Syarat: a² + b² = d₁², a² + c² = d₂², dan b² + c² = d₃² membentuk sistem tiga tripel Pythagoras terkait.</p>
  <h4>Definisi &amp; notasi</h4><p>Balok Euler terkecil ditemukan oleh Halcke (1719): (a, b, c) = (44, 117, 240).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ketiga diagonal bidang balok Halcke (44, 117, 240) sebagai bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>√(44²+117²)=125 (cek 15625==125²); √(44²+240²)=244 (cek 59536==244²); √(117²+240²)=267 (cek 71289==267²). Rujukan: Crandall &amp; Pomerance (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Masalah balok sempurna (diagonal ruang juga bulat) masih merupakan masalah terbuka terkenal.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perluasan menantang dari satu tripel Pythagoras ke sistem tripel simultan.</p>
  <h4>Kesalahan umum</h4><p>Mengira balok Halcke juga memiliki diagonal ruang bulat (faktanya √(44²+117²+240²) tidak bulat).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir Banyaknya Tripel sampai Batas Tertentu</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penerapan praktis rumus asimtotik N_p(H) ≈ H/(2π) dan N(H) ≈ H ln H / (2π), membandingkan galat relatif pada berbagai rentang batas, serta menghindari ekstrapolasi keliru.</p>

  <details>
  <summary><h3>A. Perbandingan nilai eksak N_p(H) dengan aproksimasi H/(2π)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.A ialah perbandingan nilai eksak n_p(h) dengan aproksimasi h/(2π) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat absolut dan galat relatif antara jumlah tripel primitif eksak dengan rumus Lehmer pada batas H = 100 hingga H = 1000.</p>
  <h4>Poin bahasan</h4><p>Galat relatif = |N_p(H) - H/(2π)| / N_p(H).</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran cepat mental: 1/(2π) ≈ 0,159 ≈ 1/6,28 (sekitar 16% dari nilai H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai eksak dan galat relatif untuk H = 500 dan H = 1000.</p>
  <h4>Contoh &amp; latihan</h4><p>H=500: eksak=80, taksiran=79.58; H=1000: eksak=158, taksiran=159.15. Rujukan: Lehmer (1900). Asymptotic evaluation of certain totient sums. American Journal of Mathematics, 22(4), 293–335.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim galat relatif selalu turun monotonik pada setiap kenaikan kecil H.</p>
  <h4>Keterkaitan</h4><p>Menyambung teori Lehmer (1900) Bab 6.C ke keterampilan estimasi numerik praktis.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembulatan kasar π ≈ 3 (H/6) yang menghasilkan deviasi hampir 5% untuk H besar.</p>
  </details>

  <details>
  <summary><h3>B. Menaksir jumlah tripel primitif pada selang [H₁, H₂]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.B ialah menaksir jumlah tripel primitif pada selang [h₁, h₂] dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih N_p(H₂) - N_p(H₁) ≈ (H₂ - H₁) / (2π) untuk memperkirakan kerapatan tripel di rentang besar.</p>
  <h4>Poin bahasan</h4><p>Sifat kepadatan asimtotik konstan ~0,159 tripel primitif per satuan panjang hipotenusa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap jendela lebar 1.000 unit (misal [10.000, 11.000]), terdapat sekitar 159 tripel primitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir banyak tripel primitif yang memiliki hipotenusa antara 501 dan 1000.</p>
  <h4>Contoh &amp; latihan</h4><p>Taksiran=(1000-500)/(2π)≈79,58; eksak=N_p(1000)-N_p(500)=78. Rujukan: Lehmer (1900). Asymptotic evaluation of certain totient sums. American Journal of Mathematics, 22(4), 293–335.</p>
  <h4>Batas Cakupan</h4><p>Untuk selang pendek (misal lebar 10), fluktuasi diskret sangat dominan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sifat sebaran linear yang berbeda drastis dari distribusi bilangan prima (1/ln H).</p>
  <h4>Kesalahan umum</h4><p>Mengira tripel primitif semakin jarang per seribu unit saat H makin besar.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir total tripel umum N(H) melalui jumlah harmonik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.C ialah menaksir total tripel umum n(h) melalui jumlah harmonik dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan N(H) = ∑_{k=1}^{⌊H/5⌋} N_p(H/k) untuk memperkirakan banyak seluruh tripel Pythagoras dengan c ≤ H.</p>
  <h4>Poin bahasan</h4><p>Untuk H = 100, taksiran analitik memberi N(100) ≈ (100/(2π)) · ln(100) ≈ 73, sedangkan hitungan manual eksak mencakup faktor k ≤ 20.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi non-primitif mendekati 1 - 1/ln H ketika H membesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung taksiran cepat N(500) dan N(1000) dengan rumus H ln H / (2π).</p>
  <h4>Contoh &amp; latihan</h4><p>N(500)≈494.5; N(1000)≈1099.4. Rujukan: Crandall &amp; Pomerance (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi orde pertama mengabaikan konstanta Euler-Mascheroni γ ≈ 0,5772.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6.E dengan perhitungan numerik langsung.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan N_p(H) secara langsung dengan asumsi separuh tripel bersifat primitif.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir jumlah tripel primitif berdasarkan keliling P ≤ X</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.D ialah menaksir jumlah tripel primitif berdasarkan keliling p ≤ x dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai konstanta Lehmer keliling (ln 2 / π²) ≈ 0,07023 untuk menaksir tripel primitif berkeliling ≤ X.</p>
  <h4>Poin bahasan</h4><p>Setiap nilai keliling genap X menghasilkan sekitar 0,0702 · X tripel primitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio jumlah tripel berbasis keliling X terhadap berbasis hipotenusa X mendekati 2 ln 2 / π ≈ 0,4413.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir banyak tripel primitif dengan keliling P ≤ 500 dan P ≤ 1000.</p>
  <h4>Contoh &amp; latihan</h4><p>P≤500: ≈35.1; P≤1000: ≈70.2. Rujukan: Lehmer (1900). Asymptotic evaluation of certain totient sums. American Journal of Mathematics, 22(4), 293–335.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas galat orde kedua √X.</p>
  <h4>Keterkaitan</h4><p>Membandingkan secara kuantitatif dua konvensi batas yang dipakai di literatur.</p>
  <h4>Kesalahan umum</h4><p>Memakai 1/(2π) saat soal membatasi perimeter a + b + c ≤ X.</p>
  </details>

  <details>
  <summary><h3>E. Kapan estimasi asimtotik gagal diandalkan pada batas kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.E ialah kapan estimasi asimtotik gagal diandalkan pada batas kecil dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kasus H kecil (&lt; 50) di mana efek batas diskret dan kelangkaan parameter menyebabkan selisih besar terhadap H/(2π).</p>
  <h4>Poin bahasan</h4><p>Pada H = 10, eksak N_p(10) = 1 sedangkan 10/(2π) ≈ 1,59 (galat relatif hampir 60%).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk H ≤ 100, sebaiknya gunakan tabel eksak Bab 10.A daripada rumus asimtotik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung galat relatif taksiran H/(2π) pada H = 15, 30, dan 100.</p>
  <h4>Contoh &amp; latihan</h4><p>H=15: eksak=2 vs 2.39; H=30: eksak=5 vs 4.77; H=100: eksak=16 vs 15.92. Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Batas keandalan bergantung pada toleransi galat aplikasi (misal &lt; 5% tercapai sekitar H ≥ 200).</p>
  <h4>Keterkaitan</h4><p>Menjaga kedisiplinan penggunaan rumus aproksimasi di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Menolak hasil tabel eksak N_p(20) = 2 karena tidak sama dengan pembulatan 20/(2π) ≈ 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Tripel Pythagoras dan Bilangan Bulat Gauss ℤ[i]</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninjau kembali rumus Euclid dari sudut pandang cincin bilangan bulat Gauss ℤ[i] = {m + ni : m, n ∈ ℤ}, memperlihatkan mengapa faktorisasi unik langsung melahirkan parametrisasi tripel.</p>

  <details>
  <summary><h3>A. Norma pada ℤ[i] dan interpretasi a² + b² = c² sebagai (a + bi)(a - bi) = c²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.A ialah norma pada ℤ[i] dan interpretasi a² + b² = c² sebagai (a + bi)(a - bi) = c² dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan persamaan Pythagoras dengan fungsi norma multiplikatif N(m + ni) = m² + n² pada bidang kompleks diskret.</p>
  <h4>Poin bahasan</h4><p>Unit di ℤ[i] adalah {1, -1, i, -i}; dua bilangan bulat Gauss saling asosiasi jika berbeda faktor unit.</p>
  <h4>Definisi &amp; notasi</h4><p>N(αβ) = N(α)N(β) sehingga N((m + ni)²) = (m² + n²)² = (m² - n²)² + (2mn)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kuadrat (3 + 2i)² dan cocokkan bagian real, imajiner, dan modulusnya dengan tripel Pythagoras.</p>
  <h4>Contoh &amp; latihan</h4><p>(3+2i)² = (9-4) + 12i = 5 + 12i; N(5+12i) = 25+144 = 169 = 13² → tripel (5, 12, 13). Rujukan: Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Sifat pembuktian algoritma Euclid pada ℤ[i] hanya disinggung sebagai prasyarat.</p>
  <h4>Keterkaitan</h4><p>Memberi bukti aljabar paling ringkas dan elegan bagi rumus Euclid di Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bagian real dan imajiner kuadrat (m + ni)² tidak pernah bernilai negatif (padahal bila m &lt; n, m² - n² &lt; 0).</p>
  </details>

  <details>
  <summary><h3>B. Faktorisasi koprima (a + bi) dan (a - bi) di ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.B ialah faktorisasi koprima (a + bi) dan (a - bi) di ℤ[i] dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika gcd(a, b) = 1 dan a ≢ b (mod 2), maka a + bi dan a - bi saling koprima dalam ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Bila suatu prima Gauss π membagi keduanya, maka π | 2a dan π | 2b ⇒ π | 2; padahal a² + b² ganjil sehingga (1 + i) ∤ (a + bi).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena hasil kali dua elemen koprima di UFD ℤ[i] berupa kuadrat c², masing-masing sama dengan unit dikali kuadrat: a + bi = u(m + ni)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa faktor bersama (1 + i) pada (3 + 4i) dan (3 - 4i) melalui norma.</p>
  <h4>Contoh &amp; latihan</h4><p>N(1+i)=2, sedangkan N(3+4i)=25 ganjil → 2 ∤ 25 sehingga (1+i) tidak membagi 3+4i maupun 3-4i. Rujukan: Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Keanggotaan ℤ[i] sebagai domain ideal utama (PID/UFD) diterima sebagai teorema standar.</p>
  <h4>Keterkaitan</h4><p>Memperluas faktorisasi bilangan bulat biasa di Bab 2.A ke cincin bulat imajiner.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa prima Gauss π = 1 + i (di atas prima rasional 2) saat membuktikan koprima.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi prima Gauss dan alasan hipotenusa hanya memuat p ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.C ialah klasifikasi prima gauss dan alasan hipotenusa hanya memuat p ≡ 1 (mod 4) dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemisahan prima rasional menjadi tiga kelas di ℤ[i]: bercabang (p = 2), terurai (p ≡ 1 mod 4), dan inert (p ≡ 3 mod 4).</p>
  <h4>Poin bahasan</h4><p>Prima p ≡ 3 (mod 4) tetap prima di ℤ[i]; jika p | c dan p | (a + bi)(a - bi), maka p | a dan p | b sehingga gagal primitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Prima p ≡ 1 (mod 4) terurai menjadi pasangan konjugat p = π · π̄ = (u + vi)(u - vi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan hipotenusa c = 65 = 5·13 menjadi faktor prima Gauss untuk menghasilkan kedua tripel primitifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>5=(2+i)(2-i), 13=(3+2i)(3-2i); kombinasi (2+i)(3+2i)=4+7i→(4+7i)²=-33+56i→(33,56,65), dan (2+i)(3-2i)=8-i→(8-i)²=63-16i→(63,16,65). Rujukan: Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap kriteria keteruraian prima di ℤ[i] dirujuk ke Buku 22 dan Rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal-usul rumus 2^{r-1} di Bab 5.C secara struktural.</p>
  <h4>Kesalahan umum</h4><p>Mengira prima 2 = -i(1+i)² juga dapat muncul sebagai faktor hipotenusa tripel primitif.</p>
  </details>

  <details>
  <summary><h3>D. Komposisi Brahmagupta–Fibonacci dalam bahasa perkalian bilangan Gauss</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.D ialah komposisi brahmagupta–fibonacci dalam bahasa perkalian bilangan gauss dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana identitas (a² + b²)(c² + d²) = (ac - bd)² + (ad + bc)² = (ac + bd)² + (ad - bc)² hanyalah sifat multiplikatif norma.</p>
  <h4>Poin bahasan</h4><p>Memungkinkan penggabungan dua tripel Pythagoras menjadi tripel baru dengan hipotenusa hasil kali c₁c₂.</p>
  <h4>Definisi &amp; notasi</h4><p>(a₁ + b₁i)(a₂ + b₂i) menghasilkan hipotenusa c₁c₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan (3, 4, 5) dan (5, 12, 13) memakai dua pilihan konjugat untuk memperoleh dua tripel berhipotenusa 65.</p>
  <h4>Contoh &amp; latihan</h4><p>(3+4i)(5+12i) = -33 + 56i → (33,56,65); (3+4i)(5-12i) = 63 - 16i → (63,16,65). Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggeneralisasi ke norma kuaternion Hurwitz atau oktonion.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung operasi aljabar sederhana dengan generasi hipotenusa komposit.</p>
  <h4>Kesalahan umum</h4><p>Memilih pasangan hasil kali yang tidak menjaga urutan positif sehingga lupa mengambil nilai mutlak.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan dari ℤ[i] menuju Buku 22 dan Buku 23</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.E ialah jembatan dari ℤ[i] menuju buku 22 dan buku 23 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan materi yang sengaja dihentikan di Buku 21 dan diteruskan pada buku tetangga dalam rumpun 05.</p>
  <h4>Poin bahasan</h4><p>Buku 22 fokus pada keterwakilan bilangan bulat n sebagai jumlah 2, 3, dan 4 kuadrat; Buku 23 fokus pada metode turun-tak-hingga Fermat untuk x⁴ + y⁴ = z².</p>
  <h4>Definisi &amp; notasi</h4><p>Alur rumpun 05: Linear (Buku 20) → Tripel &amp; Ternari (Buku 21) → Jumlah Kuadrat (Buku 22) → Turun Tak Hingga &amp; Fermat (Buku 23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan satu kalimat pembeda antara pertanyaan utama Buku 21 dan Buku 22.</p>
  <h4>Contoh &amp; latihan</h4><p>Buku 21 mencari solusi segitiga a²+b²=c² dan ax²+by²+cz²=0, sedangkan Buku 22 menjawab bilangan n mana yang dapat ditulis sebagai jumlah dua, tiga, atau empat kuadrat. Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Buku 21 tidak menyertakan bukti teorema tiga kuadrat Legendre maupun empat kuadrat Lagrange.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan antar-buku tetap bersih tanpa tumpang tindih.</p>
  <h4>Kesalahan umum</h4><p>Menambah bab bukti lengkap teorema Lagrange ke dalam Buku 21.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Konstruksi Algoritmik dan Uji Regresi Persamaan Ternari</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pola implementasi komputasional untuk membangkitkan tripel Pythagoras, memverifikasi kelengkapan pohon Berggren, serta mengotomasi uji lokal Teorema Legendre.</p>

  <details>
  <summary><h3>A. Implementasi fungsi pembangkit tripel Euclid tanpa duplikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.A ialah implementasi fungsi pembangkit tripel euclid tanpa duplikasi dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur data set kanonik (min(a, b), max(a, b), c) untuk memastikan tidak ada tripel tercetak ganda.</p>
  <h4>Poin bahasan</h4><p>Iterasi m dari 2 hingga ⌊√H⌋ dan n dengan paritas berlawanan serta gcd(m, n) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas O(H) untuk membangkitkan seluruh tripel primitif berhipotenusa ≤ H.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jumlah elemen unik set kanonik untuk H = 200 dan H = 500.</p>
  <h4>Contoh &amp; latihan</h4><p>H=200 menghasilkan 32 tripel unik; H=500 menghasilkan 80 tripel unik. Rujukan: Crandall &amp; Pomerance (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas penyimpanan basis data terdistribusi untuk H &gt; 10^9.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan skrip validasi awal dari Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai pasangan tak diurutkan (a, b, c) sehingga menganggap (3, 4, 5) dan (4, 3, 5) berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Uji silang pembangkitan Euclid terhadap pohon Berggren</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.B ialah uji silang pembangkitan euclid terhadap pohon berggren dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan himpunan tripel primitif berhipotenusa ≤ H dari metode Euclid persis sama dengan hasil DFS pohon Berggren.</p>
  <h4>Poin bahasan</h4><p>Dua metode yang secara konseptual berbeda diuji kesetaraannya (differential testing).</p>
  <h4>Definisi &amp; notasi</h4><p>assert set_euclid(H) == set_berggren(H) untuk ambang H = 100, 500, dan 1000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi jumlah daun dalam pemangkasan Berggren pada batas H = 50.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada H=50, kedua metode mengembalikan himpunan identik berukuran 7 tripel. Rujukan: Berggren (1934). Pytagoreiska trianglar. Tidskrift för elementär matematik, fysik och kemi, 17, 129–139. Lihat pula Burton (2010).</p>
  <h4>Batas Cakupan</h4><p>Pengujian empiris ini melengkapi, bukan menggantikan, bukti formal Bab 3.C.</p>
  <h4>Keterkaitan</h4><p>Menguatkan validitas implementasi Bab 3.F.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya jumlah elemen (len) tanpa membandingkan isi himpunannya.</p>
  </details>

  <details>
  <summary><h3>C. Pembuat filter normalisasi otomatis untuk ax² + by² + cz² = 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.C ialah pembuat filter normalisasi otomatis untuk ax² + by² + cz² = 0 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun algoritma Python untuk mengeluarkan faktor kuadrat dan FPB berpasangan dari koefisien (a, b, c).</p>
  <h4>Poin bahasan</h4><p>Fungsi remove_square_factors(k) dan perulangan pembagian d = gcd(a, b) hingga seluruh pasangan koprima.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian keluaran: a, b, c bebas kuadrat dan gcd(a,b) = gcd(a,c) = gcd(b,c) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keluaran algoritma normalisasi pada masukan (4, 18, -27) dan (12, 20, -15).</p>
  <h4>Contoh &amp; latihan</h4><p>(4,18,-27) → (1,2,-3); (12,20,-15) → bagi gcd(12,20)=4 (z←2z₁): (3,5,-15) → bagi gcd(3,15)=3 (y←3y₁): (1,15,-5) → bagi gcd(15,5)=5 (x←5x₁): (5,3,-1), sebab 12(5x₁)²+20(3y₁)²-15(2z₁)² = 60(5x₁²+3y₁²-z₁²). Rujukan: Aitken (2006). Legendre's Theorem via Lagrange's Descent. California State University San Marcos Lecture Notes.</p>
  <h4>Batas Cakupan</h4><p>Fokus hanya pada bentuk diagonal tanpa suku silang xy, xz, yz.</p>
  <h4>Keterkaitan</h4><p>Mengotomatisasi langkah persiapan Teorema Legendre Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan faktor gcd(a, b) tanpa mengalikan koefisien ketiga c dengan faktor d tersebut.</p>
  </details>

  <details>
  <summary><h3>D. Otomasi uji residu lokal Legendre modulo pembagi prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.D ialah otomasi uji residu lokal legendre modulo pembagi prima dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonstruksi fungsi uji legendre_local_ok(a, b, c) yang memeriksa syarat tanda serta syarat simbol Legendre pada seluruh prima pembagi |a|, |b|, |c|.</p>
  <h4>Poin bahasan</h4><p>Gunakan pow(val, (p-1)//2, p) untuk setiap prima ganjil p | abc.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengembalikan True hanya bila tanda tidak seragam dan seluruh residu kuadratik lokal bernilai +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan fungsi uji secara manual pada (1, 2, -3) dan (3, 5, -7).</p>
  <h4>Contoh &amp; latihan</h4><p>(1,2,-3) → tanda ok, p=3: (-2)^1 mod 3 = 1 → True; (3,5,-7) → p=3: (35)^1 mod 3 = 2 ≡ -1 → False. Rujukan: Liu &amp; McOsker (2022). A new proof of Legendre's theorem on the Diophantine equation ax² + by² + cz² = 0. arXiv:1912.11750.</p>
  <h4>Batas Cakupan</h4><p>Penanganan prima p = 2 dijamin otomatis oleh hukum Hilbert jika seluruh prima ganjil lolos.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan Teorema Legendre Bab 8.C ke kode yang dapat dijalankan.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil sisa mod p pada basis sebelum menghitung pow(val, (p-1)//2, p) untuk angka negatif.</p>
  </details>

  <details>
  <summary><h3>E. Pengujian regresi sifat kongruensi dan inradius</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.E ialah pengujian regresi sifat kongruensi dan inradius dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang satu suite assertion ringkas yang memeriksa seluruh sifat wajib pada 100 tripel primitif pertama.</p>
  <h4>Poin bahasan</h4><p>Assertion meliputi: a²+b²=c², gcd(a,b)=1, 60|abc, c≡1 (mod 4), dan inradius r=(a+b-c)/2 bilangan bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua 5 assertion wajib lulus tanpa satu pun pengecualian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelima assertion untuk tripel (20, 21, 29) dan (12, 35, 37).</p>
  <h4>Contoh &amp; latihan</h4><p>(20,21,29): 400+441=841, gcd=1, 60|12180, 29≡1 mod 4, r=6; (12,35,37): 144+1225=1369, gcd=1, 60|15540, 37≡1 mod 4, r=5. Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian deduktif di Bab 1–2.</p>
  <h4>Keterkaitan</h4><p>Menyediakan standar QA akhir sebelum bab penutup studi kasus.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa tripel (3, 4, 5) yang terlalu kecil untuk menangkap bug paritas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu Daftar Tripel Primitif Kecil</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh alat Buku 21 — rumus Euclid, pohon Berggren, faktorisasi ℤ[i], asimtotik Lehmer, dan Teorema Legendre — dalam satu kajian kasus terpadu.</p>

  <details>
  <summary><h3>A. Kajian kasus 1: Rekonstruksi penuh tripel dengan c ≤ 50 dari tiga metode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.A ialah kajian kasus 1: rekonstruksi penuh tripel dengan c ≤ 50 dari tiga metode dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan daftar tripel primitif c ≤ 50 yang dihasilkan lewat tabel (m, n), pohon Berggren, dan faktorisasi prima Gauss.</p>
  <h4>Poin bahasan</h4><p>Ketiga metode wajib menghasilkan himpunan identik tepat 7 tripel primitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan: {(3,4,5), (5,12,13), (8,15,17), (7,24,25), (20,21,29), (12,35,37), (9,40,41)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan setiap anggota himpunan dengan pasangan (m, n) pembangkit dan jalurnya dari akar Berggren.</p>
  <h4>Contoh &amp; latihan</h4><p>Total c ≤ 50 = 7 tripel; semua memenuhi gcd(a,b)=1, 60|abc, dan c ≡ 1 (mod 4). Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian masing-masing metode.</p>
  <h4>Keterkaitan</h4><p>Validasi silang antara Bab 2, Bab 3, dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung (9, 40, 41) dua kali atau melewatkan (7, 24, 25) karena c = 25 bukan prima.</p>
  </details>

  <details>
  <summary><h3>B. Kajian kasus 2: Analisis lengkap hipotenusa komposit c = 1105 = 5·13·17</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.B ialah kajian kasus 2: analisis lengkap hipotenusa komposit c = 1105 = 5·13·17 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus 2^{r-1} untuk r = 3 sehingga terdapat tepat 4 tripel primitif berbeda berhipotenusa 1105.</p>
  <h4>Poin bahasan</h4><p>Uraian prima Gauss: 5 = (2+i)(2-i), 13 = (3+2i)(3-2i), 17 = (4+i)(4-i).</p>
  <h4>Definisi &amp; notasi</h4><p>Empat pilihan tanda konjugat independen untuk faktor 13 dan 17 (menjaga tanda faktor 5 tetap) menghasilkan 4 pasangan (m, n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung keempat tripel primitif untuk c = 1105 menggunakan komposisi bilangan Gauss.</p>
  <h4>Contoh &amp; latihan</h4><p>Keempat tripel primitif berhipotenusa 1105 ialah (47, 1104, 1105), (264, 1073, 1105), (576, 943, 1105), (744, 817, 1105) (masing-masing memenuhi a²+b²=1.221.025=1105²). Rujukan: Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendaftar tripel non-primitif berhipotenusa 1105 (seperti 5·13·(8,15,17)).</p>
  <h4>Keterkaitan</h4><p>Puncak integrasi Bab 5.C dan Bab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanda konjugat seluruh tiga faktor sekaligus sehingga hanya mendapat pasangan cermin yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Kajian kasus 3: Audit komparatif lima persamaan kuadrat ternari</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.C ialah kajian kasus 3: audit komparatif lima persamaan kuadrat ternari dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji lima persamaan kuadrat ternari diagonal menggunakan protokol baku: normalisasi bebas kuadrat → uji tanda → uji Legendre lokal → batas Holzer.</p>
  <h4>Poin bahasan</h4><p>Mencakup kasus bersolusi, gagal syarat tanda, dan gagal syarat residu modulo p.</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol 4 langkah baku yang dapat langsung diterapkan ulang pada soal riset atau kompetisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kelima persamaan: x²+y²+z²=0; x²+2y²-3z²=0; 3x²+5y²-7z²=0; x²+5y²-6z²=0; x²+3y²-5z²=0.</p>
  <h4>Contoh &amp; latihan</h4><p>x²+y²+z²=0 (gagal tanda); x²+2y²-3z²=0 (lolos, (1,1,1)); 3x²+5y²-7z²=0 (gagal mod 3); x²+5y²-6z²=0 (lolos, (1,1,1)); x²+3y²-5z²=0 (gagal mod 3). Rujukan: Liu &amp; McOsker (2022). A new proof of Legendre's theorem on the Diophantine equation ax² + by² + cz² = 0. arXiv:1912.11750.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ternari tak-diagonal (memuat suku xy, xz, yz) tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Integrasi penuh Bab 8 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari solusi numerik tanpa menjalankan uji tanda atau uji residu lokal.</p>
  </details>

  <details>
  <summary><h3>D. Kajian kasus 4: Evaluasi akurasi asimtotik Lehmer pada H = 100, 500, 1000, 2000</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.D ialah kajian kasus 4: evaluasi akurasi asimtotik lehmer pada h = 100, 500, 1000, 2000 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi perkembangan galat relatif aproksimasi H/(2π) ketika batas H diperluas hingga 2000.</p>
  <h4>Poin bahasan</h4><p>Hitung nilai eksak dengan program Python pada Bab 4.E dan bandingkan dengan H/(2π).</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa juga perbandingan terhadap N_p(H) untuk keliling X = 2000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan tabel nilai eksak dan aproksimasi untuk keempat nilai H.</p>
  <h4>Contoh &amp; latihan</h4><p>H=100: 16 vs 15.9; H=500: 80 vs 79.6; H=1000: 158 vs 159.2; H=2000: 319 vs 318.3. Rujukan: Lehmer (1900). Asymptotic evaluation of certain totient sums. American Journal of Mathematics, 22(4), 293–335.</p>
  <h4>Batas Cakupan</h4><p>Galat mutlak tidak selalu monotonik, namun galat relatif umumnya menyempit ke 0.</p>
  <h4>Keterkaitan</h4><p>Verifikasi empiris Bab 6 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira H/(2π) adalah batas atas atau batas bawah ketat untuk seluruh H.</p>
  </details>

  <details>
  <summary><h3>E. Kajian kasus 5: Daftar periksa kualitas akhir &amp; transisi ke Buku 22</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.E ialah kajian kasus 5: daftar periksa kualitas akhir &amp; transisi ke buku 22 dalam kerangka tripel Pythagoras dan persamaan kuadrat ternari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum standar verifikasi mandiri sebelum naskah Buku 21 diproduksi serta memetakan konsep kunci yang diteruskan ke Buku 22.</p>
  <h4>Poin bahasan</h4><p>Seluruh perhitungan tripel, matriks Berggren, solusi ternari, dan taksiran N_p(H) wajib melewati uji assertion otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan transisi: hasil tentang p ≡ 1 (mod 4) dan faktorisasi ℤ[i] di Buku 21 menjadi pintu masuk langsung teorema dua kuadrat Fermat di Buku 22.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi satu contoh jembatan: 5 = 2² + 1² (Buku 22) menghasilkan tripel (3, 4, 5) melalui kuadrat (2 + i)² (Buku 21).</p>
  <h4>Contoh &amp; latihan</h4><p>(2+i)² = 3 + 4i → (3, 4, 5) dengan N(2+i) = 5 dan N(3+4i) = 25 = 5². Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Buku 21 berhenti tepat di gerbang teorema keterwakilan jumlah dua, tiga, dan empat kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 21 secara utuh tanpa mengulang isi Buku 22 maupun Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bukti lengkap teorema empat kuadrat Lagrange ke bab penutup Buku 21.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</li>
  <li>Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</li>
  <li>Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</li>
  <li>Ireland &amp; Rosen (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</li>
  <li>Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</li>
  <li>Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</li>
  <li>Crandall &amp; Pomerance (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</li>
  <li>Berggren (1934). Pytagoreiska trianglar. Tidskrift för elementär matematik, fysik och kemi, 17, 129–139. Lihat pula Burton (2010).</li>
  <li>Barning (1963). Over pythagorese en bijna-pythagorese driehoeken en een generatieproces met behulp van unimodulaire matrices. Math. Centrum Amsterdam. Lihat pula Rosen (2011).</li>
  <li>Lehmer (1900). Asymptotic evaluation of certain totient sums. American Journal of Mathematics, 22(4), 293–335.</li>
  <li>Liu &amp; McOsker (2022). A new proof of Legendre's theorem on the Diophantine equation ax² + by² + cz² = 0. arXiv:1912.11750.</li>
  <li>Aitken (2006). Legendre's Theorem via Lagrange's Descent. California State University San Marcos Lecture Notes.</li>
</ul>
