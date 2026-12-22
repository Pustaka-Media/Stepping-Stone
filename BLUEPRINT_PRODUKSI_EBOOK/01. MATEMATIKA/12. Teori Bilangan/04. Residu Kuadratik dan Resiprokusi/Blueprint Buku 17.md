<h1>Simbol Legendre dan Hukum Kuadrat Tambahan</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> simbol Legendre atas prima ganjil, karakter kuadratik sebagai homomorfisme grup, sifat multiplikatif penuh, hukum kuadrat tambahan pertama (-1/p), Lemma Gauss dan rumus Eisenstein, hukum kuadrat tambahan kedua (2/p) serta (-2/p), pola pembilang kecil {-3, 3, 5}, tabel nilai, pembuktian olimpiade, dan terapan. Kriteria Euler dasar menjadi ranah Buku 15, algoritma ekstraksi akar kuadrat menjadi ranah Buku 16, simbol Jacobi atas modulus komposit menjadi ranah Buku 18, dan bukti penuh hukum resiprositas kuadratik menjadi ranah Buku 19.</p>

<details>
<summary><h2>Bab 1: Definisi dan Makna Simbol Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan notasi (a/p) Legendre (1798) bagi prima ganjil p, tiga nilai keluarannya {1, -1, 0}, dan perbedaannya dengan kriteria Euler di Buku 15.</p>

  <details>
  <summary><h3>A. Konstruksi notasi (a/p) untuk prima ganjil p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.A ialah konstruksi notasi (a/p) untuk prima ganjil p dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan simbol Legendre (a/p) sebagai fungsi penanda keterpecahan x² ≡ a (mod p).</p>
  <h4>Poin bahasan</h4><p>Pembatasan penyebut pada prima ganjil p ≥ 3; tiga kasus nilai 1 (residu), -1 (nonresidu), dan 0 (p | a); penulisan sejajar dengan tanda pecahan tanpa makna bagi.</p>
  <h4>Definisi &amp; notasi</h4><p>(a/p) = 1 jika p ∤ a dan a ∈ QR_p; -1 jika p ∤ a dan a ∉ QR_p; 0 jika p | a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa terlebih dahulu apakah p | a; jika ya tulis 0. Bila tidak, periksa apakah ada x ∈ {1,...,(p-1)/2} dengan x² ≡ a (mod p).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 11: (3/11) = 1, (2/11) = -1, (22/11) = 0. Pada p = 13: (4/13) = 1, (5/13) = -1. Rujukan: Legendre, A.-M. (1798). Essai sur la théorie des nombres. Duprat, Paris. Lihat pula Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas penyebut ke bilangan komposit (ranah simbol Jacobi di Buku 18) maupun p = 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa notasi tunggal seluruh sisa Buku 17 serta Buku 18–19.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan (a/p) sebagai bilangan rasional a dibagi p atau menyederhanakan (6/9) seperti pecahan biasa.</p>
  </details>

  <details>
  <summary><h3>B. Periodisitas pembilang modulo prima p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.B ialah periodisitas pembilang modulo prima p dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika a ≡ b (mod p), maka (a/p) = (b/p) sehingga setiap pembilang selalu dapat direduksi ke residu terkecil.</p>
  <h4>Poin bahasan</h4><p>Invariansi kongruensi x² ≡ a ≡ b (mod p); pemilihan wakil residu positif [0, p-1] maupun residu terkecil mutlak [-(p-1)/2, (p-1)/2].</p>
  <h4>Definisi &amp; notasi</h4><p>a ≡ b (mod p) ⇒ (a/p) = (b/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum mengevaluasi (a/p), ganti a dengan a mod p atau wakil bertanda terkecil agar angka pangkat tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi (100/13): 100 ≡ 9 = 3² (mod 13), sehingga (100/13) = (9/13) = 1. Evaluasi (50/7): 50 ≡ 1 (mod 7) → 1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat periodisitas penyebut (ranah hukum resiprositas di Buku 19).</p>
  <h4>Keterkaitan</h4><p>Dipakai terus-menerus dalam penyederhanaan ekspresi pada Bab 3 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi penyebut p modulo a (tindakan tak sah dalam simbol Legendre).</p>
  </details>

  <details>
  <summary><h3>C. Nilai simbol Legendre pada bilangan kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.C ialah nilai simbol legendre pada bilangan kuadrat sempurna dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan (k²/p) = 1 untuk setiap k tidak habis dibagi p dan (k²/p) = 0 bila p | k.</p>
  <h4>Poin bahasan</h4><p>Eksistensi langsung solusi x = k pada x² ≡ k² (mod p); penyederhanaan faktor kuadrat keluar dari simbol Legendre.</p>
  <h4>Definisi &amp; notasi</h4><p>(a b² / p) = (a / p) apabila p ∤ b; jika p | b maka hasilnya 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluarkan seluruh faktor kuadrat sempurna yang koprima dengan p dari pembilang sebelum menghitung simbol sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 19: (18/19) = (2·3²/19) = (2/19) = -1. Pada p = 17: (27/17) = (3·3²/17) = (3/17) = -1. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh mencoret faktor b² bila b adalah kelipatan p.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan faktorisasi prima pembilang pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis (45/5) = (5·3²/5) = (5/5) = 0 memang kebetulan benar, tetapi keliru menulis (25·2/5) = (2/5) = -1.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan fungsional simbol Legendre dengan kriteria Euler</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.D ialah hubungan fungsional simbol legendre dengan kriteria euler dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan ulang kriteria Euler sebagai identitas (a/p) ≡ a^((p-1)/2) (mod p) tanpa mengulang pembuktian penuh Buku 15.</p>
  <h4>Poin bahasan</h4><p>Keselarasan ketiga nilai {-1, 0, 1} modulo p ≥ 3; keunikan wakil di {-1, 0, 1} karena 1 ≢ -1 (mod p).</p>
  <h4>Definisi &amp; notasi</h4><p>(a/p) ≡ a^((p-1)/2) (mod p) untuk setiap a ∈ ℤ dan prima ganjil p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a^((p-1)/2) mod p; jika keluar p - 1 terjemahkan sebagai -1, jika 1 tulis 1, jika 0 tulis 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17: 7^8 mod 17 = 16 sehingga (7/17) = -1. Pada p = 23: 2^11 mod 23 = 1 sehingga (2/23) = 1. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kriteria Euler berbasis teorema Fermat tetap menjadi porsi Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pembuktian sifat multiplikatif Bab 3 dan hukum -1 Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil (a/p) = p - 1 (mis. 16 mod 17) alih-alih nilai integer -1.</p>
  </details>

  <details>
  <summary><h3>E. Peran historis Legendre (1798) versus Gauss (1801)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.E ialah peran historis legendre (1798) versus gauss (1801) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan evolusi simbol Legendre dari Essai sur la théorie des nombres hingga kerangka karakter kuadratik modern Gauss.</p>
  <h4>Poin bahasan</h4><p>Kelebihan notasi kompak Legendre untuk perhitungan sifat multiplikatif; keterbatasan definisi hanya untuk p prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis waktu: Euler (kriteria pangkat) → Legendre 1798 (notasi (a/p)) → Gauss 1801 (bukti lengkap hukum tambahan dan resiprositas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi dua klaim utama Legendre yang kemudian disempurnakan Gauss melalui definisi simbol Jacobi (1837).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1798, Legendre sudah menuliskan (a/p)(b/p) = (ab/p) dan kedua hukum tambahan untuk -1 serta 2. Latihan: cocokkan definisi pangkat (a^((p-1)/2) mod p) dari Legendre (1798) dengan nilai simbol (a/11) untuk a ∈ {1, 2, 3, 5}. Rujukan: Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</p>
  <h4>Batas Cakupan</h4><p>Biografi sejarah lengkap tidak dibahas; hanya konteks konseptual notasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi klasik dengan perluasan simbol Jacobi di Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira hukum tambahan untuk -1 dan 2 hanya berlaku pada prima besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Karakter Kuadratik Modulo Prima sebagai Homomorfisme Grup</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandang fungsi χ_p(a) = (a/p) sebagai homomorfisme grup multiplikatif dari (ℤ/pℤ)× ke {-1, 1} dan mengeksplorasi sifat jumlah serta kernelnya.</p>

  <details>
  <summary><h3>A. Homomorfisme karakter kuadratik χ_p pada (ℤ/pℤ)×</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.A ialah homomorfisme karakter kuadratik χ_p pada (ℤ/pℤ)× dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pemetaan χ_p: (ℤ/pℤ)× → {±1}, a ↦ (a/p) adalah homomorfisme grup surjektif.</p>
  <h4>Poin bahasan</h4><p>Domain (ℤ/pℤ)×, kodomain {1, -1}, sifat surjektif karena eksistensi nonresidu kuadratik untuk p ≥ 3.</p>
  <h4>Definisi &amp; notasi</h4><p>χ_p(ab) = χ_p(a)χ_p(b), χ_p(1) = 1, χ_p(a⁻¹) = χ_p(a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dengan peta akar primitif g: χ_p(g^k) = (-1)^k untuk setiap integer k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 13 dengan akar primitif g = 2: χ_13(2) = -1, χ_13(4) = 1, χ_13(8) = -1. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas karakter Dirichlet umum berorde &gt; 2.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara struktural sifat multiplikatif yang dipakai di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap χ_p adalah homomorfisme penjumlahan (a + b / p) = (a/p) + (b/p).</p>
  </details>

  <details>
  <summary><h3>B. Sifat invers dan pangkat integer pada simbol Legendre</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.B ialah sifat invers dan pangkat integer pada simbol legendre dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan aturan (a⁻¹/p) = (a/p) dan (a^n/p) = (a/p)^n untuk setiap bilangan bulat n ≥ 0.</p>
  <h4>Poin bahasan</h4><p>Kasus n genap selalu memberi 1 (selama p ∤ a) dan kasus n ganjil mempertahankan nilai (a/p).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p ∤ a: (a^n / p) = (a/p)^n; (a⁻¹ / p) = (a/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi eksponen n modulo 2 sebelum mengevaluasi (a^n / p).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 19: (3^7 / 19) = (3/19)^1 = -1; (3^8 / 19) = 1. Rujukan: Apostol, T. M. (1976). Introduction to Analytic Number Theory. Springer-Verlag. Lihat pula Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika n negatif dan p | a karena invers tidak terdefinisi.</p>
  <h4>Keterkaitan</h4><p>Mempermudah manipulasi simbolik dalam soal bukti olimpiade Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi eksponen mod p - 1 tanpa perlu menyadari bahwa cukup mereduksinya mod 2.</p>
  </details>

  <details>
  <summary><h3>C. Jumlah nol karakter kuadratik atas sistem residu lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.C ialah jumlah nol karakter kuadratik atas sistem residu lengkap dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan identitas ortogonalitas ∑_(a=1)^(p-1) (a/p) = 0 untuk setiap prima ganjil p.</p>
  <h4>Poin bahasan</h4><p>Bukti melalui penggeseran b = g·a dengan g nonresidu kuadratik sehingga S = -S ⇒ S = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>∑_(a=0)^(p-1) (a/p) = ∑_(a=1)^(p-1) (a/p) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah nilai (a/p) untuk seluruh a = 1,...,p-1 pada p = 7 dan p = 11.</p>
  <h4>Contoh &amp; latihan</h4><p>p=7: [1, 1, -1, 1, -1, -1], jumlah = 0. p=11: jumlah = 0. Rujukan: Apostol, T. M. (1976). Introduction to Analytic Number Theory. Springer-Verlag. Lihat pula Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Jumlah parsial dari 1 sampai (p-1)/2 tidak selalu nol (terkait bilangan kelas h(-p)).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung cacah titik pada konik modular di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan ∑_(a=1)^((p-1)/2) (a/p) juga selalu sama dengan nol.</p>
  </details>

  <details>
  <summary><h3>D. Jumlah karakter hasil kali linier ∑ (a(a+1)/p) = -1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.D ialah jumlah karakter hasil kali linier ∑ (a(a+1)/p) = -1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan identitas Jacobsthal dasar ∑_(a=0)^(p-1) (a(a+c)/p) = -1 bagi p ∤ c.</p>
  <h4>Poin bahasan</h4><p>Substitusi b ≡ a⁻¹ (mod p) mengubah a(a+c) menjadi a²(1 + c b) sehingga jumlah bergeser ke ∑_(b≠0) (1+cb/p).</p>
  <h4>Definisi &amp; notasi</h4><p>∑_(a=0)^(p-1) (a(a+c)/p) = -1 untuk setiap c ≢ 0 (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi secara langsung untuk p = 7, c = 1 guna memverifikasi hasil -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 7, c = 1: nilai (a(a+1)/7) = [0, 1, -1, -1, -1, 1, 0], jumlah = -1. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Jumlah karakter polinomial kubik (kurva eliptik) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat hitung untuk menghitung pasangan residu kuadratik berurutan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat c ≢ 0 (mod p); saat c ≡ 0 jumlahnya adalah p - 1 bukan -1.</p>
  </details>

  <details>
  <summary><h3>E. Orde dan pemisahan karakter kuadratik dengan simbol pada akar primitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.E ialah orde dan pemisahan karakter kuadratik dengan simbol pada akar primitif dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung cacah nilai (a/p) = 1 dan -1 serta kaitannya dengan paritas indeks logaritma diskret.</p>
  <h4>Poin bahasan</h4><p>Bijeksi antara bilangan genap/ganjil di {0,...,p-2} dengan residu/nonresidu kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>ind_g(a) genap ⇔ (a/p) = 1; ind_g(a) ganjil ⇔ (a/p) = -1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan paritas indeks g = 3 pada mod 17 untuk a = 9 dan a = 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17, g = 3: 3^2 = 9 → (9/17) = 1; 3^3 = 10 → (10/17) = -1. Rujukan: Jones, G. A., &amp; Jones, J. M. (1998). Elementary Number Theory. Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Komputasi logaritma diskret itu sendiri tidak dipakai sebagai algoritma praktis simbol Legendre.</p>
  <h4>Keterkaitan</h4><p>Menguatkan koneksi konseptual ke rumpun fungsi aritmetik (Buku 10–14).</p>
  <h4>Kesalahan umum</h4><p>Memakai basis g yang bukan akar primitif sehingga paritas eksponen menyesatkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat Multiplikatif Penuh Simbol Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengoperasionalkan aturan (ab/p) = (a/p)(b/p) untuk mereduksi sembarang bilangan bulat menjadi faktor-faktor prima kecil.</p>

  <details>
  <summary><h3>A. Bukti sifat multiplikatif penuh lewat kriteria Euler</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.A ialah bukti sifat multiplikatif penuh lewat kriteria euler dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan (ab/p) = (a/p)(b/p) untuk seluruh a, b ∈ ℤ (termasuk saat p | ab).</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan (ab)^((p-1)/2) = a^((p-1)/2) b^((p-1)/2) mod p; pemeriksaan kasus khusus p | a atau p | b.</p>
  <h4>Definisi &amp; notasi</h4><p>(a₁ a₂ ··· a_k / p) = ∏_(i=1)^k (a_i / p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tangani kasus nol lebih dulu; untuk a, b tak nol, terapkan identitas Euler dan simpulkan kesetaraan nilai di {-1, 1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17: (6/17) = (2/17)(3/17) = 1 × -1 = -1. Cek langsung: 6^8 mod 17 = 16. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus untuk perkalian pembilang, bukan penyebut (penyebut dibahas di Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung dekomposisi prima pada seluruh perhitungan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sifat multiplikatif pada penjumlahan seperti (5/17) = (2/17) + (3/17).</p>
  </details>

  <details>
  <summary><h3>B. Faktorisasi pembilang menjadi (-1), 2, dan prima ganjil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.B ialah faktorisasi pembilang menjadi (-1), 2, dan prima ganjil dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun algoritma reduksi standar untuk memecah sembarang simbol (a/p) menjadi hasil kali faktor dasar.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tanda (-1)^ε, pangkat dua 2^r (diambil r mod 2), dan pangkat prima ganjil q_i^(e_i mod 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a = (-1)^ε · 2^r · ∏ q_i^(e_i), maka (a/p) = (-1/p)^ε · (2/p)^(r mod 2) · ∏ (q_i/p)^(e_i mod 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan |a|, buang seluruh eksponen genap, lalu simpan hanya tanda negatif dan faktor-faktor prima ber-eksponen ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (-72/19): -72 = (-1)·2³·3² → (-1/19)(2/19) = (-1)(-1) = 1. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Pada prima q_i besar, pemecahan lanjut membutuhkan hukum resiprositas kuadratik (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan langsung mengapa hukum tambahan untuk -1 dan 2 sangat penting di Bab 4–7.</p>
  <h4>Kesalahan umum</h4><p>Mengubah eksponen genap menjadi faktor 1 padahal faktor prima itu membagi p (seharusnya bernilai 0).</p>
  </details>

  <details>
  <summary><h3>C. Strategi memilih wakil positif versus negatif terkecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.C ialah strategi memilih wakil positif versus negatif terkecil dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana pergeseran a → a - p dapat memunculkan faktor 2 atau kuadrat sempurna untuk mempermudah hitungan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan residu negatif seperti -1, -2, -4, atau -9 agar tidak perlu memfaktorkan bilangan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>(a/p) = ((a - p)/p) = (-1/p)((p - a)/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji baik a maupun a - p untuk mencari yang memiliki faktor prima terkecil atau paling banyak faktor kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi (21/23): 21 ≡ -2 (mod 23) → (-1/23)(2/23) = (-1)(1) = -1. Bandingkan dengan memfaktorkan 21 = 3·7. Rujukan: Silverman, J. H. (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Hanya menukar bentuk pembilang, tidak mengubah penyebut prima p.</p>
  <h4>Keterkaitan</h4><p>Memangkas jumlah langkah pada latihan evaluasi manual Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor (-1/p) saat mengubah 21 menjadi 23 - 21 = 2.</p>
  </details>

  <details>
  <summary><h3>D. Dekomposisi untuk bilangan berbentuk a² ± b² dan identitas aljabar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.D ialah dekomposisi untuk bilangan berbentuk a² ± b² dan identitas aljabar dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan simbol Legendre ekspresi terfaktorisasi seperti (n² - 1 / p) atau (n³ - 1 / p).</p>
  <h4>Poin bahasan</h4><p>Pemisahan faktor aljabar sebelum substitusi numerik guna memperkecil operasi hitung.</p>
  <h4>Definisi &amp; notasi</h4><p>(a² - b² / p) = ((a - b)/p) ((a + b)/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan selisih kuadrat atau bentuk kuadratik, kemudian buang setiap faktor kuadrat sempurna yang koprima dengan p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 19, hitung (35/19): 35 = 6² - 1 = 5·7 → (5/19)(7/19) = (1)(1) = 1. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Identitas tidak berlaku untuk faktorisasi yang hanya valid atas bilangan kompleks.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan teknik manipulasi soal pembuktian di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan (n² + 1 / p) menjadi (n/p)(1/p) secara keliru.</p>
  </details>

  <details>
  <summary><h3>E. Pembentukan tabel cepat dari basis prima kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.E ialah pembentukan tabel cepat dari basis prima kecil dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana mengetahui (-1/p), (2/p), dan (3/p) sudah menentukan simbol bagi sebagian besar pembilang kecil.</p>
  <h4>Poin bahasan</h4><p>Himpunan bilangan 3-halus dan 5-halus sebagai pembentuk nilai (a/p) untuk a ≤ 20.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari {-1, 2, 3}, dapat dihitung simbol untuk 4, 6, 8, 9, 12, 16, 18, dan komplemennya mod p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan (-1/17)=1, (2/17)=1, (3/17)=-1, langsung simpulkan nilai (6/17), (8/17), (12/17), dan (15/17).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17: (6/17)=-1, (8/17)=1, (12/17)=-1, (15/17)=1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi prima q ≥ 5 seperti (5/p) dan (7/p) pada umumnya memerlukan Lemma Gauss atau Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat multiplikatif dengan bab khusus -1, 2, dan 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat multiplikatif dapat menentukan nilai prima baru q tanpa hukum tambahan atau resiprositas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Hukum Kuadrat Tambahan Pertama: Nilai (-1/p)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara lengkap karakter kuadratik -1 modulo prima ganjil, pembuktian melalui kriteria Euler dan teorema Wilson, serta akibatnya terhadap faktorisasi prima p | (n² + 1).</p>

  <details>
  <summary><h3>A. Pernyataan dan pembuktian (-1/p) = (-1)^((p-1)/2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.A ialah pernyataan dan pembuktian (-1/p) = (-1)^((p-1)/2) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa -1 adalah residu kuadratik mod p tepat bila p ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Subsitusi langsung a = -1 pada kriteria Euler; evaluasi paritas (p-1)/2 untuk p = 4k + 1 versus p = 4k + 3.</p>
  <h4>Definisi &amp; notasi</h4><p>(-1/p) = 1 jika p ≡ 1 (mod 4); -1 jika p ≡ 3 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua digit biner terakhir p (yakni p mod 4). Jika 1, tulis +1; jika 3, tulis -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (-1/13) = 1 (13≡1 mod 4); (-1/19) = -1 (19≡3 mod 4); (-1/101) = 1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk p = 2 (di mana -1 ≡ 1 = 1² mod 2).</p>
  <h4>Keterkaitan</h4><p>Menjadi hukum tambahan pertama yang terus dipakai di seluruh Buku 17–19.</p>
  <h4>Kesalahan umum</h4><p>Menukar kelas sisa menjadi mod 8 padahal (-1/p) hanya bergantung pada p mod 4.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian alternatif (-1/p) menggunakan teorema Wilson</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.B ialah pembuktian alternatif (-1/p) menggunakan teorema wilson dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan keberadaan solusi x² ≡ -1 (mod p) untuk p ≡ 1 (mod 4) secara konstruktif lewat (((p-1)/2)!)² ≡ -1 (mod p).</p>
  <h4>Poin bahasan</h4><p>Pasangkan faktor (p - k) ≡ -k (mod p) pada (p - 1)! ≡ -1 (mod p) sehingga muncul (-1)^((p-1)/2) (((p-1)/2)!)².</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p ≡ 1 (mod 4), x ≡ ±((p-1)/2)! (mod p) adalah dua akar eksplisit dari x² ≡ -1 (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ((p-1)/2)! mod p untuk p = 5, 13, dan 17 lalu verifikasi kuadratnya sama dengan -1 mod p.</p>
  <h4>Contoh &amp; latihan</h4><p>p=5: 2!=2, 2²=4≡-1. p=13: 6!=720≡5 (mod 13), 5²=25≡-1 (mod 13). p=17: 8!=40320≡13≡-4 (mod 17), (-4)²=16≡-1 (mod 17). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Rumus faktorial tidak efisien untuk komputasi prima besar.</p>
  <h4>Keterkaitan</h4><p>Memberikan solusi eksplisit x² ≡ -1 (mod p) yang melengkapi metode Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan x = ((p-1)/2)! pada prima p ≡ 3 (mod 4) (kuadratnya justru +1 mod p).</p>
  </details>

  <details>
  <summary><h3>C. Simetri pasangan residu a dan p - a melalui (-1/p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.C ialah simetri pasangan residu a dan p - a melalui (-1/p) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa (-a/p) = (a/p) bila p ≡ 1 (mod 4) dan (-a/p) = -(a/p) bila p ≡ 3 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Perkalian (-1/p)(a/p); pemetaan residu ke komplemen aditif p - a.</p>
  <h4>Definisi &amp; notasi</h4><p>((p-a)/p) = (-1)^((p-1)/2) (a/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat ini untuk langsung menebak separuh tabel simbol Legendre dari separuh pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>p=13: (3/13)=1 dan (10/13)=1 (sama). p=11: (3/11)=1 dan (8/11)=-1 (berlawanan). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila a ≡ 0 (mod p) kecuali dicatat kedua nilai sama-sama 0.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara analitis pola simetri palindromik yang diperkenalkan di Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan tanda berlawanan pada p ≡ 1 (mod 4) saat menukar a dengan p - a.</p>
  </details>

  <details>
  <summary><h3>D. Pembagi prima dari bilangan berbentuk n² + 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.D ialah pembagi prima dari bilangan berbentuk n² + 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap pembagi prima ganjil p dari n² + 1 pasti memenuhi p ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Kontradiksi: p | (n² + 1) ⇒ n² ≡ -1 (mod p) ⇒ (-1/p) = 1 ⇒ p ≡ 1 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>∀ n ∈ ℤ, p prima ganjil : p | (n² + 1) ⇒ p ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji teorema ini untuk memfaktorkan 101, 257, dan 1² + 1 = 2 (kecuali faktor 2).</p>
  <h4>Contoh &amp; latihan</h4><p>10² + 1 = 101 (prima ≡ 1 mod 4). 14² + 1 = 197 (prima ≡ 1 mod 4). 18² + 1 = 325 = 5² · 13 (semua faktor ganjil ≡ 1 mod 4). Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyatakan semua prima 4k+1 membagi n²+1 untuk satu n tertentu saja, namun menjamin eksistensi suatu n.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bukti tak berhingganya prima 4k + 1 pada Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kemungkinan p = 2 ketika n ganjil (mis. 3² + 1 = 10 = 2 · 5).</p>
  </details>

  <details>
  <summary><h3>E. Bukti tak berhingganya bilangan prima berbentuk 4k + 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.E ialah bukti tak berhingganya bilangan prima berbentuk 4k + 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara Euklidean bahwa terdapat tak berhingga banyaknya prima p ≡ 1 (mod 4) dengan konstruksi N = (2 p₁···p_r)² + 1.</p>
  <h4>Poin bahasan</h4><p>Mengapa N selalu ganjil, tidak habis dibagi p_i mana pun, dan setiap faktor primanya wajib berbentuk 4k + 1.</p>
  <h4>Definisi &amp; notasi</h4><p>N = 4(p₁ ··· p_r)² + 1 ⇒ semua p | N memenuhi p ≡ 1 (mod 4) dan p ∉ {p₁,...,p_r}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun contoh berantai mulai dari himpunan {5}: N = 4·25 + 1 = 101 (prima baru ≡ 1 mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari {5}: 4·5² + 1 = 101. Dari {5, 13}: 4·65² + 1 = 16901, yang semua faktor primanya kongruen 1 mod 4. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema Dirichlet umum untuk sembarang barisan aritmetika ak + b.</p>
  <h4>Keterkaitan</h4><p>Aplikasi puncak hukum tambahan pertama (-1/p).</p>
  <h4>Kesalahan umum</h4><p>Menulis konstruksi N = p₁···p_r + 1 seperti bukti Euklides biasa (yang gagal menjamin faktor 4k+1).</p>
  </details>

  <details>
  <summary><h3>F. Kaitan (-1/p) dengan jumlah dua kuadrat Fermat (ringkasan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.F ialah kaitan (-1/p) dengan jumlah dua kuadrat fermat (ringkasan) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana (-1/p) = 1 merupakan syarat perlu agar prima ganjil p dapat ditulis sebagai x² + y².</p>
  <h4>Poin bahasan</h4><p>Jika p = x² + y² maka (x y⁻¹)² ≡ -1 (mod p), sehingga p wajib 1 mod 4.</p>
  <h4>Definisi &amp; notasi</h4><p>p prima ganjil berbentuk x² + y² ⇔ p ≡ 1 (mod 4) ⇔ (-1/p) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dengan cepat bahwa 7, 11, 19, dan 23 mustahil menjadi jumlah dua kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>p = 17 = 1² + 4² memberi (4/17)² ≡ -1 (mod 17). p = 23 ≡ 3 (mod 4) tidak dapat ditulis sebagai x² + y². Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kecukupan (teorema Thue/descent Fermat) dibahas penuh di rumpun Diophantine (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori residu kuadratik dengan geometri dan bentuk kuadrat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat (-1/p) = 1 saja sudah menjamin bilangan komposit m adalah jumlah dua kuadrat (mis. m = 21 gagal).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Lemma Gauss untuk Menghitung Simbol Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan Lemma Gauss (1801) sebagai jembatan utama yang mengubah evaluasi (a/p) menjadi perhitungan cacah residu negatif minimal μ.</p>

  <details>
  <summary><h3>A. Pernyataan dan konstruksi himpunan setengah residu S</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.A ialah pernyataan dan konstruksi himpunan setengah residu s dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan himpunan kelipatan S = {a, 2a, ..., ((p-1)/2)a} mod p untuk p ∤ a.</p>
  <h4>Poin bahasan</h4><p>Pembentukan wakil residu minimal mutlak dalam rentang [-(p-1)/2, (p-1)/2]; sifat bahwa tak ada dua elemen S yang bernilai sama atau berlawanan.</p>
  <h4>Definisi &amp; notasi</h4><p>p prima ganjil, p ∤ a, m = (p-1)/2: reduksi tiap k·a ke r_k ∈ [-m, m] dan hitung μ = #{k ∈ {1,...,m} : r_k &lt; 0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar kelipatan k·a untuk k = 1,...,m; reduksi masing-masing mod p; tandai yang jatuh di (p/2, p) lalu hitung cacahnya μ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada a = 3, p = 13 (m=6): S mod 13 = [3, 6, 9, 12, 2, 5]; elemen &gt; 6 adalah [9, 12] → μ = 2. Rujukan: Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</p>
  <h4>Batas Cakupan</h4><p>Tidak efisien untuk prima besar, melainkan alat bukti teoritis hukum tambahan dan resiprositas.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin pembuktian utama bagi hukum (2/p) di Bab 6 dan formula Eisenstein di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai p/2 sebagai pembagian riil salah atau memasukkan k = 0 ke dalam himpunan S.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian lengkap Lemma Gauss (a/p) = (-1)^μ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.B ialah pembuktian lengkap lemma gauss (a/p) = (-1)^μ dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa himpunan nilai mutlak {|r₁|, ..., |r_m|} adalah permutasi tepat dari {1, 2, ..., m}.</p>
  <h4>Poin bahasan</h4><p>Perkalian seluruh elemen S menghasilkan m! · a^m ≡ (-1)^μ · m! (mod p); pencoretan m! karena gcd(m!, p) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>(a/p) ≡ a^((p-1)/2) ≡ (-1)^μ (mod p) ⇒ (a/p) = (-1)^μ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang hasil kali (1·a)(2·a)···(m·a) dua cara dan cocokkan tanda negatif yang terkumpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 5, p = 19 (m=9): μ = 4 sehingga (-1)^μ = 1, cocok dengan (5/19) = 1. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup generalisasi Lemma Gauss untuk simbol Jacobi (Zolotarev/Schering).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5.A dengan penurunan (2/p) dan (3/p).</p>
  <h4>Kesalahan umum</h4><p>Gagal membuktikan bahwa tidak mungkin ada pasangan r_i + r_j ≡ 0 (mod p).</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi Lemma Gauss pada evaluasi manual prima kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.C ialah aplikasi lemma gauss pada evaluasi manual prima kecil dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penentuan (a/p) untuk beberapa pasangan (a, p) secara langsung lewat μ.</p>
  <h4>Poin bahasan</h4><p>Cara cepat tanpa mengalikan pangkat besar a^((p-1)/2) mod p; pemisahan interval (p/2, p).</p>
  <h4>Definisi &amp; notasi</h4><p>μ = #{k ∈ [1, (p-1)/2] : (k·a mod p) &gt; p/2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung (2/11), (3/13), dan (5/19) memakai Lemma Gauss, lalu cocokkan dengan kriteria Euler.</p>
  <h4>Contoh &amp; latihan</h4><p>(2/11): μ=3 → -1. (3/13): μ=2 → 1. (5/19): μ=4 → 1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Untuk prima p &gt; 50, metode hukum tambahan dan resiprositas jauh lebih cepat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi visual pembagian interval sebelum menghitung (2/p) di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung batas k ≤ (p-1)/2 menjadi k ≤ p-1 sehingga nilai μ terhitung ganda.</p>
  </details>

  <details>
  <summary><h3>D. Interpretasi geometris titik kisi di bawah garis y = (a/p)x</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.D ialah interpretasi geometris titik kisi di bawah garis y = (a/p)x dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah hitungan μ dalam Lemma Gauss menjadi cacah titik kisi bulat pada segitiga siku-siku (versi Eisenstein).</p>
  <h4>Poin bahasan</h4><p>Hubungan paritas ∑ ⌊ka/p⌋ dengan μ ketika a ganjil; penghapusan ketergantungan tanda melalui mod 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a ganjil dan p prima ganjil: μ ≡ ∑_(k=1)^((p-1)/2) ⌊ka/p⌋ (mod 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rumus Eisenstein pada a = 3, p = 11 dan a = 5, p = 13.</p>
  <h4>Contoh &amp; latihan</h4><p>a=3, p=11: ∑⌊3k/11⌋ = 2 → (-1)^S = 1 = (3/11). a=5, p=13: ∑⌊5k/13⌋ = 5 → -1 = (5/13). Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Syarat a ganjil bersifat mutlak pada rumus ∑⌊ka/p⌋ mod 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan utama menuju bukti geometris hukum resiprositas kuadratik di Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus Eisenstein ∑⌊ka/p⌋ mod 2 pada a = 2 (genap) sehingga tanda menjadi keliru.</p>
  </details>

  <details>
  <summary><h3>E. Batas efisiensi Lemma Gauss dibanding eksponensiasi biner</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.E ialah batas efisiensi lemma gauss dibanding eksponensiasi biner dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kompleksitas O(p) langkah Lemma Gauss dengan O(log³ p) kriteria Euler.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fungsi pedagogis/pembuktian versus fungsi algoritmik dalam teori bilangan komputasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Lemma Gauss: Θ(p) langkah; Kriteria Euler: O(log³ p) operasi bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah langkah hitung untuk prima 1009 antara keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 1009, Lemma Gauss memeriksa 504 kelipatan, sementara pemangkatan cepat 504 butuh hanya 9 pengkuadratan. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma cepat Jacobi O(log² p) (ranah Buku 18).</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca memilih alat yang tepat sesuai tujuan (bukti vs komputasi).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengimplementasikan Lemma Gauss dalam skrip kriptografi untuk prima besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Hukum Kuadrat Tambahan Kedua: Nilai (2/p)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan hukum (2/p) = (-1)^((p²-1)/8) menggunakan Lemma Gauss, menganalisis pola modulo 8, dan mengeksplorasi akibatnya pada bilangan Mersenne serta prima 8k ± 1.</p>

  <details>
  <summary><h3>A. Penurunan (2/p) = (-1)^((p²-1)/8) lewat Lemma Gauss</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.A ialah penurunan (2/p) = (-1)^((p²-1)/8) lewat lemma gauss dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan rumus (2/p) dengan menghitung banyaknya k ∈ {1,...,(p-1)/2} sehingga 2k &gt; p/2.</p>
  <h4>Poin bahasan</h4><p>Pertidaksamaan k &gt; p/4; hitungan tepat μ = (p-1)/2 - ⌊p/4⌋; verifikasi paritas untuk empat kelas p mod 8.</p>
  <h4>Definisi &amp; notasi</h4><p>(2/p) = 1 jika p ≡ ±1 (mod 8); -1 jika p ≡ ±3 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ⌊p/4⌋ untuk p = 8k+1, 8k+3, 8k+5, 8k+7 dan tunjukkan paritas μ tepat sama dengan (p²-1)/8 mod 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 4 kelas: p=17 (1 mod 8) → 1; p=11 (3 mod 8) → -1; p=13 (5 mod 8) → -1; p=23 (7 mod 8) → 1. Rujukan: Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk p = 2 karena (2/2) = 0.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama hukum pertama (-1/p) pada reduksi faktor 2 Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira (2/p) hanya bergantung pada p mod 4 (terkecoh oleh p = 5 dan p = 17).</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian alternatif (2/p) menggunakan identitas akar satuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.B ialah pembuktian alternatif (2/p) menggunakan identitas akar satuan dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan karakter kuadratik 2 melalui τ = ζ_8 + ζ_8⁻¹ yang memenuhi τ² = 2 dalam perluasan siklotomik.</p>
  <h4>Poin bahasan</h4><p>Sifat konjugasi Frobenius τ^p = ζ_8^p + ζ_8^(-p) yang bernilai +τ saat p ≡ ±1 (mod 8) dan -τ saat p ≡ ±3 (mod 8).</p>
  <h4>Definisi &amp; notasi</h4><p>τ² = 2, τ^p ≡ (2/p) τ (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kasus p ≡ 3 (mod 8): ζ_8³ + ζ_8⁻³ = -ζ_8⁻¹ - ζ_8 = -τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 11 ≡ 3 (mod 8), τ¹¹ = -τ ⇒ 2⁵ τ ≡ -τ ⇒ 2⁵ ≡ -1 (mod 11). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal ring bilangan bulat aljabar ℤ[ζ_8] dipelajari penuh di Buku 29–30.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keindahan koneksi antara simbol Legendre dan teori Galois siklotomik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ζ_4 bukannya ζ_8 sehingga gagal menghasilkan akar kuadrat dari 2.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi simbol (-2/p) dari perkalian dua hukum tambahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.C ialah evaluasi simbol (-2/p) dari perkalian dua hukum tambahan dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan aturan (-2/p) = 1 ⇔ p ≡ 1, 3 (mod 8) secara langsung dari (-1/p)(2/p).</p>
  <h4>Poin bahasan</h4><p>Daftar empat kelas p mod 8: (1,1)→1, (-1,-1)→1, (1,-1)→-1, (-1,1)→-1.</p>
  <h4>Definisi &amp; notasi</h4><p>(-2/p) = 1 jika p ≡ 1, 3 (mod 8); -1 jika p ≡ 5, 7 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek langsung kelas residu mod 8 pada prima 11, 13, 17, 19, dan 23.</p>
  <h4>Contoh &amp; latihan</h4><p>p=11 (3 mod 8): (-2/11)=1. p=13 (5 mod 8): (-2/13)=-1. p=17 (1 mod 8): (-2/17)=1. p=19 (3 mod 8): (-2/19)=1. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kaitan (-2/p) dengan bentuk x² + 2y² berada di Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat karakterisasi faktor prima dari bilangan berbentuk n² + 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan aturan (-2/p) dengan (2/p) tanpa mengalikan tanda (-1/p).</p>
  </details>

  <details>
  <summary><h3>D. Faktor prima bilangan Mersenne M_q = 2^q - 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.D ialah faktor prima bilangan mersenne m_q = 2^q - 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap pembagi prima p dari bilangan Mersenne M_q (q prima ganjil) wajib memenuhi p ≡ ±1 (mod 8).</p>
  <h4>Poin bahasan</h4><p>Fakta 2^(q+1) = (2^((q+1)/2))² ≡ 2 (mod p) ⇒ (2/p) = 1 ⇒ p ≡ ±1 (mod 8).</p>
  <h4>Definisi &amp; notasi</h4><p>p | (2^q - 1), q prima ganjil ⇒ p ≡ 1 atau 7 (mod 8) sekaligus p ≡ 1 (mod 2q).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring faktor prima potensial M_11 = 2047 dengan kedua syarat kongruensi.</p>
  <h4>Contoh &amp; latihan</h4><p>M_11 = 2047 = 23 × 89. Cek: 23 ≡ 7 (mod 8) dan 23 ≡ 1 (mod 22); 89 ≡ 1 (mod 8) dan 89 ≡ 1 (mod 22). Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyaring kandidat pembagi prima, tidak membuktikan keprimaan M_q.</p>
  <h4>Keterkaitan</h4><p>Aplikasi komputasional klasik dari hukum tambahan kedua.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji pembagi p ≡ 3 atau 5 (mod 8) untuk bilangan Mersenne ber-eksponen ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Pembuktian tak berhingganya prima berbentuk 8k - 1 dan 8k + 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.E ialah pembuktian tak berhingganya prima berbentuk 8k - 1 dan 8k + 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan konstruksi berbasis n² - 2 dan n² + 2 untuk membuktikan eksistensi tak hingga prima pada kelas mod 8.</p>
  <h4>Poin bahasan</h4><p>Konstruksi N = 2(p₁···p_r)² - 1 untuk kelas ±1 mod 8 dan N = (2p₁···p_r)² + 2 untuk kelas 1, 3 mod 8.</p>
  <h4>Definisi &amp; notasi</h4><p>p | (2a² - 1) ⇒ (2/p) = 1 ⇒ p ≡ ±1 (mod 8); p | (a² - 2) ⇒ p ≡ ±1 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dengan himpunan awal {7} untuk menghasilkan prima baru ≡ ±1 (mod 8).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan {7}: 2·7² - 1 = 97 (prima ≡ 1 mod 8). Dengan {3}: 2·3² - 1 = 17 (prima ≡ 1 mod 8). Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kasus 8k + 5 dengan cara tunggal tanpa (-1/p) dan (2/p) sekaligus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti tak berhingganya prima 4k+1 pada Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai p | (2a² - 1) lalu menyimpulkan p harus 8k - 1 (padahal bisa 8k + 1 seperti 17 atau 97).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Karakter Kuadratik Pembilang Kecil Tetap: 3, -3, dan 5</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pola residu untuk a = 3, -3, dan 5 berdasarkan Lemma Gauss / Eisenstein sebagai transisi menuju hukum resiprositas penuh di Buku 19.</p>

  <details>
  <summary><h3>A. Evaluasi (3/p) menggunakan rumus Eisenstein</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.A ialah evaluasi (3/p) menggunakan rumus eisenstein dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan pola (3/p) = 1 ⇔ p ≡ ±1 (mod 12) langsung dari paritas ∑_(k=1)^((p-1)/2) ⌊3k/p⌋.</p>
  <h4>Poin bahasan</h4><p>Pemisahan interval [1, p/3) dan [p/3, p/2] karena 3k/p &lt; 2 untuk k ≤ (p-1)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>(3/p) = 1 jika p ≡ 1, 11 (mod 12); -1 jika p ≡ 5, 7 (mod 12) (untuk p ≥ 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelas p mod 12 pada prima 5, 7, 11, 13, 17, 19, dan 23.</p>
  <h4>Contoh &amp; latihan</h4><p>p=11 (11 mod 12): (3/11)=1. p=13 (1 mod 12): (3/13)=1. p=17 (5 mod 12): (3/17)=-1. p=19 (7 mod 12): (3/19)=-1. Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Penurunan ini tidak mengklaim hukum resiprositas umum untuk sembarang dua prima ganjil.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana hukum umum di Buku 19 nanti akan merangkum hasil ini dalam satu baris.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan mod 12 pada p = 3 di mana (3/3) = 0.</p>
  </details>

  <details>
  <summary><h3>B. Evaluasi (-3/p) dan kaitannya dengan prima berbentuk 3k + 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.B ialah evaluasi (-3/p) dan kaitannya dengan prima berbentuk 3k + 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan (-3/p) = 1 ⇔ p ≡ 1 (mod 3) untuk setiap prima p ≥ 5 melalui hasil kali (-1/p)(3/p).</p>
  <h4>Poin bahasan</h4><p>Penggabungan empat kelas p mod 12 dengan p mod 4 menghasilkan reduksi bersih ke p mod 3.</p>
  <h4>Definisi &amp; notasi</h4><p>(-3/p) = 1 jika p ≡ 1 (mod 3); -1 jika p ≡ 2 (mod 3) (untuk p ≥ 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan nilai (-3/p) untuk p = 7, 11, 13, 17, dan 19 cukup dengan melihat p mod 3.</p>
  <h4>Contoh &amp; latihan</h4><p>p=7 (1 mod 3): (-3/7)=1. p=11 (2 mod 3): (-3/11)=-1. p=13 (1 mod 3): (-3/13)=1. p=19 (1 mod 3): (-3/19)=1. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Kaitan dengan bentuk kuadrat x² + xy + y² berada di ranah Buku 21.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembuktian tak berhingganya prima 3k + 1.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji (-3/p) memakai mod 4 seperti (-1/p).</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi (5/p) dan pola mod 5</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.C ialah evaluasi (5/p) dan pola mod 5 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan (5/p) = 1 ⇔ p ≡ ±1 (mod 5) dan memverifikasinya pada prima kecil.</p>
  <h4>Poin bahasan</h4><p>Sifat khusus p ≡ 1 (mod 4) yang membuat tanda (-1)^(((p-1)/2)((5-1)/2)) selalu positif.</p>
  <h4>Definisi &amp; notasi</h4><p>(5/p) = 1 jika p ≡ 1, 4 (mod 5); -1 jika p ≡ 2, 3 (mod 5) (untuk p ≠ 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan digit satuan p (p mod 5) untuk menentukan status kuadratik 5 modulo prima.</p>
  <h4>Contoh &amp; latihan</h4><p>p=11 (1 mod 5): (5/11)=1. p=13 (3 mod 5): (5/13)=-1. p=19 (4 mod 5): (5/19)=1. p=23 (3 mod 5): (5/23)=-1. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Catatan: pembuktian melalui resiprositas kuadratik dibahas di Buku 19; di sini memakai Eisenstein/uji langsung.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan Fibonacci dan rasio emas modulo prima di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecualian p = 5 di mana (5/5) = 0.</p>
  </details>

  <details>
  <summary><h3>D. Pembuktian karakter kuadratik -3 terhadap bilangan berbentuk n² + n + 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.D ialah pembuktian karakter kuadratik -3 terhadap bilangan berbentuk n² + n + 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap pembagi prima p ≠ 3 dari n² + n + 1 pasti memenuhi p ≡ 1 (mod 3).</p>
  <h4>Poin bahasan</h4><p>Perkalian dengan 4 memberi (2n + 1)² ≡ -3 (mod p) sehingga (-3/p) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>p | (n² + n + 1), p ≠ 3 ⇒ p ≡ 1 (mod 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dengan memfaktorkan n² + n + 1 untuk n = 1 hingga 5.</p>
  <h4>Contoh &amp; latihan</h4><p>n=4: 21 = 3·7 (7≡1 mod 3). n=5: 31 (≡1 mod 3). n=6: 43 (≡1 mod 3). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pembagi prima selain 3.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 7.B untuk menyaring faktorisasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira 3 tidak mungkin membagi n² + n + 1 (pada n = 1, 1+1+1 = 3).</p>
  </details>

  <details>
  <summary><h3>E. Pembatasan karakter kuadratik a terhadap periodisitas 4|a|</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.E ialah pembatasan karakter kuadratik a terhadap periodisitas 4|a| dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati pola umum bahwa (-1/p) periodik mod 4, (2/p) periodik mod 8, (3/p) periodik mod 12, dan (5/p) periodik mod 20 (bahkan 5).</p>
  <h4>Poin bahasan</h4><p>Perumusan hipotesis awal bahwa p ↦ (a/p) selalu periodik terhadap p mod 4|a|.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode teramati: a=-1 → 4; a=2 → 8; a=3 → 12; a=-3 → 3; a=5 → 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan periode untuk a = -1, 2, -2, 3, -3, dan 5 dalam satu tabel ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = -3 (≡ 1 mod 4), periode cukup 3 bukan 12; untuk a = 5 (≡ 1 mod 4), periode cukup 5 bukan 20. Rujukan: Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum bahwa periode membagi 4|a| dicapai melalui Hukum Resiprositas Kuadratik di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi penggoda intelektual yang rapi menuju Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bilangan bulat positif a memiliki periode tepat a tanpa faktor 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Sifat Periodisitas dan Kelas Sisa Prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun cara mengelompokkan bilangan prima p berdasarkan nilai (a/p) ke dalam kelas residu aritmetika.</p>

  <details>
  <summary><h3>A. Pengelompokan prima untuk residu 1, -1, 2, dan -2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.A ialah pengelompokan prima untuk residu 1, -1, 2, dan -2 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan syarat mod 4 dan mod 8 untuk memetakan semua prima ganjil ke salah satu dari 4 baris nilai ((-1/p), (2/p)).</p>
  <h4>Poin bahasan</h4><p>Tabel 4 baris: 8k+1 → (1,1); 8k+3 → (-1,-1); 8k+5 → (1,-1); 8k+7 → (-1,1).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap prima ganjil terpetakan unik pada 4 kombinasi tanda ((-1/p), (2/p)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan prima 17, 19, 29, 31, 41, dan 43 ke dalam keempat kelas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>17(1):(1,1), 19(3):(-1,-1), 29(5):(1,-1), 31(7):(-1,1). Cek: (-1/29)=1, (2/29)=-1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup informasi nilai (3/p) pada tabel 4 baris ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar gabungan mod 24 di Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan prima 8k + 5 pada kelompok (2/p) = 1.</p>
  </details>

  <details>
  <summary><h3>B. Pengelompokan gabungan modulo 24 untuk {-1, 2, 3}</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.B ialah pengelompokan gabungan modulo 24 untuk {-1, 2, 3} dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan syarat mod 8 dan mod 12 menjadi delapan kelas prima koprima dengan 24.</p>
  <h4>Poin bahasan</h4><p>Kedelapan kelas: 1, 5, 7, 11, 13, 17, 19, 23 (mod 24).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mod 24, nilai (-1/p), (2/p), dan (3/p) sepenuhnya tetap di tiap kelas sisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan triple tanda ((-1/p), (2/p), (3/p)) untuk kelas 7 mod 24 dan 13 mod 24.</p>
  <h4>Contoh &amp; latihan</h4><p>p=7 (7 mod 24): (-1, 1, -1). p=13 (13 mod 24): (1, -1, 1). Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memisahkan kelas sisa prima p mod 5 atau p mod 7.</p>
  <h4>Keterkaitan</h4><p>Menghemat perhitungan berulang saat menyelesaikan paket latihan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan mod 96 alih-alih lcm(8, 12) = 24.</p>
  </details>

  <details>
  <summary><h3>C. Keterbatasan metode daftar residu bila a bertambah besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.C ialah keterbatasan metode daftar residu bila a bertambah besar dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa menyusun tabel mod 4|a| menjadi tidak praktis ketika a adalah bilangan tiga digit.</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan linier ukuran tabel 4|a| dibandingkan algoritma pembalikan resiprositas O(log² p).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a = 101, tabel mod 404 memuat φ(404) = 200 kelas prima berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah kelas prima φ(4|a|) untuk a = 7, 11, 17, dan 101.</p>
  <h4>Contoh &amp; latihan</h4><p>a=7: φ(28)=12 kelas. a=11: φ(44)=20 kelas. a=17: φ(68)=32 kelas. a=101: φ(404)=200 kelas. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan algoritma evaluasi Jacobi O(log² n) (ranah Buku 18).</p>
  <h4>Keterkaitan</h4><p>Memotivasi peralihan dari hukum tambahan ke resiprositas kuadratik (Buku 19).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua angka di bawah 4|a| merupakan kelas prima yang valid (lupa syarat gcd = 1).</p>
  </details>

  <details>
  <summary><h3>D. Menemukan prima terkecil dengan kombinasi tanda tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.D ialah menemukan prima terkecil dengan kombinasi tanda tertentu dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah mencari prima p sehingga (-1/p) = s₁, (2/p) = s₂, dan (3/p) = s₃.</p>
  <h4>Poin bahasan</h4><p>Pencarian kandidat pertama pada kelas sisa mod 24 yang sesuai dengan kombinasi tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Cari p terkecil dalam {p ≡ r (mod 24) : p prima}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan prima terkecil dengan (-1/p) = 1, (2/p) = -1, dan (3/p) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi (1, -1, 1) berarti p ≡ 1 (mod 4), p ≡ ±3 (mod 8) → 5 mod 8; dan p ≡ ±1 (mod 12) → 13 mod 24. Prima terkecil = 13: (1, -1, 1). Rujukan: Silverman, J. H. (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin rumus tertutup untuk prima terkecil pada kombinasi panjang.</p>
  <h4>Keterkaitan</h4><p>Melatih kemampuan balik dari nilai simbol ke kelas modulus prima.</p>
  <h4>Kesalahan umum</h4><p>Mengambil bilangan komposit pertama pada kelas mod 24 tanpa uji keprimaan.</p>
  </details>

  <details>
  <summary><h3>E. Kaitan tanda simbol dengan kepadatan asimtotik Dirichlet (ringkasan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.E ialah kaitan tanda simbol dengan kepadatan asimtotik dirichlet (ringkasan) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara intuitif bahwa masing-masing kelas koprima modulo 24 memuat kira-kira 1/8 dari seluruh bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Asumsi kepadatan seragam 1/φ(m) dari teorema Dirichlet; alasan proporsi prima dengan (2/p)=1 mendekati 50%.</p>
  <h4>Definisi &amp; notasi</h4><p>δ({p : (2/p) = 1}) = 2/4 = 1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proporsi prima ganjil di bawah 100 yang memiliki (2/p) = 1 dan bandingkan dengan 50%.</p>
  <h4>Contoh &amp; latihan</h4><p>Di antara prima ganjil &lt; 100 (24 prima), cek berapa yang ≡ ±1 (mod 8): 7, 17, 23, 31, 41, 47, 71, 73, 79, 89, 97 (11 dari 24 ≈ 45,8%). Rujukan: Apostol, T. M. (1976). Introduction to Analytic Number Theory. Springer-Verlag. Lihat pula Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian analitik teorema Dirichlet memerlukan fungsi L(s, χ) yang tidak dibahas di buku ini. Lihat Apostol (1976).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat lokal simbol Legendre dengan distribusi prima global.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketimpangan kecil di bawah 100 (11 vs 13) menyangkal kepadatan 50%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Perbandingan Metode Evaluasi Simbol Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengontraskan kriteria Euler, definisi langsung kuadrat, Lemma Gauss, hukum tambahan, dan rumus Eisenstein dari sisi efisiensi serta kejelasan bukti.</p>

  <details>
  <summary><h3>A. Matriks komparasi 4 metode evaluasi (a/p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.A ialah matriks komparasi 4 metode evaluasi (a/p) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan syarat domain, biaya komputasi, dan tujuan utama dari 4 metode dasar.</p>
  <h4>Poin bahasan</h4><p>Kriteria Euler (umum, cepat), Lemma Gauss (teoritis), Eisenstein (geometris untuk a ganjil), Hukum tambahan (instan untuk -1, 2, -2).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas: hukum tambahan O(log p); Euler O(log³ p); Gauss &amp; Eisenstein O(p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode optimal untuk 4 kasus: (2/1009), (7/13), (3/1999), dan bukti umum (-1/p).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (2/1009): 1009 ≡ 1 (mod 8) → langsung 1 dalam satu langkah tanpa pemangkatan. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Belum menyertakan perbandingan terhadap algoritma Jacobi (Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan pengambilan keputusan sebelum mengerjakan bab latihan.</p>
  <h4>Kesalahan umum</h4><p>Memakai Lemma Gauss pada prima empat digit untuk perhitungan manual.</p>
  </details>

  <details>
  <summary><h3>B. Verifikasi silang hasil antar metode pada kasus yang sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.B ialah verifikasi silang hasil antar metode pada kasus yang sama dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun kebiasaan memeriksa (a/p) dengan dua metode berbeda guna menekan risiko salah tanda.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan ganda pada (5/19) dan (3/17) memakai Euler sekaligus Lemma Gauss/Eisenstein.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi: Euler = Gauss = Eisenstein = Hukum tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi (2/23) memakai kriteria Euler (2¹¹ mod 23) dan hukum tambahan (23 mod 8).</p>
  <h4>Contoh &amp; latihan</h4><p>2¹¹ mod 23 = 1 (≡ +1); 23 mod 8 = 7 (≡ -1 mod 8) → +1. Kedua metode sepakat. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian deduktif bahwa kedua rumus selalu setara.</p>
  <h4>Keterkaitan</h4><p>Menjadi protokol kontrol kualitas utama pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek ulang dengan langkah hitung yang sama persis tanpa metode independen.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan kapan sifat multiplikatif harus didahulukan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.C ialah menentukan kapan sifat multiplikatif harus didahulukan dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan penghematan drastis saat memfaktorkan pembilang terlebih dulu dibandingkan langsung memangkatkan.</p>
  <h4>Poin bahasan</h4><p>Contoh (-72/101): membuang faktor kuadrat 36 langsung mereduksi ke (-2/101).</p>
  <h4>Definisi &amp; notasi</h4><p>(-72/101) = (36/101)(-2/101) = (-2/101).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hitung (-2/101) via kelas 101 mod 8 dengan menghitung (-72)^50 mod 101.</p>
  <h4>Contoh &amp; latihan</h4><p>101 mod 8 = 5 sehingga (-2/101) = -1 dalam satu detik. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak efektif bila pembilang sendiri sudah prima besar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3 dan Bab 6 ke dalam kebiasaan komputasi harian.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan pemangkatan biner pada pembilang kelipatan kuadrat besar.</p>
  </details>

  <details>
  <summary><h3>D. Identifikasi batas aplikasi tiap hukum tambahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.D ialah identifikasi batas aplikasi tiap hukum tambahan dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist syarat batas untuk (-1/p), (2/p), (3/p), dan (5/p).</p>
  <h4>Poin bahasan</h4><p>Pengecualian prima kecil p = 2, p = 3, dan p = 5; keharusan penyebut berupa prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat domain: p prima ≥ 3 (untuk -1, 2); p ≥ 5 (untuk 3, -3); p ≠ 5 (untuk 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji 5 ekspresi jebakan termasuk (2/2), (3/3), (5/5), dan (2/9).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (2/9), penyebut bukan prima sehingga simbol tidak boleh dibaca sebagai simbol Legendre (melainkan Jacobi). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Simbol dengan penyebut komposit diteruskan ke Buku 18.</p>
  <h4>Keterkaitan</h4><p>Mencegah pelanggaran domain definisi sebelum berpindah ke Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus (-1)^((p²-1)/8) pada (2/9) dan menyimpulkan salah bahwa x² ≡ 2 (mod 9) bersolusi.</p>
  </details>

  <details>
  <summary><h3>E. Rangkuman perbedaan simbol Legendre dengan sifat keterpecahan komposit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.E ialah rangkuman perbedaan simbol legendre dengan sifat keterpecahan komposit dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan satu contoh tandingan tajam bahwa (a/m) perkalian tidak sama dengan keterpecahan x² ≡ a (mod m).</p>
  <h4>Poin bahasan</h4><p>Contoh klasik m = 15, a = 2: (2/3) = -1, (2/5) = -1, hasil kali = +1 tetapi x² ≡ 2 (mod 15) tidak bersolusi.</p>
  <h4>Definisi &amp; notasi</h4><p>(2/3)(2/5) = (-1)(-1) = +1 tetapi N_2(2, 15) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek langsung seluruh x ∈ {0,...,14} untuk memastikan tidak ada yang memenuhi x² ≡ 2 (mod 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Cek mod 15: [x² mod 15] = [0, 1, 4, 6, 9, 10] (tidak memuat 2). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan simbol Jacobi penuh menjadi bagian Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Buku 17 menuju Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan (a/p)(a/q) = 1 menjamin x² ≡ a (mod pq) memiliki solusi.</p>
  </details>

  <details>
  <summary><h3>F. Diagram alur evaluasi cepat (a/p) satu halaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.F ialah diagram alur evaluasi cepat (a/p) satu halaman dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang prosedur standar 6 langkah dari input (a, p) hingga keluaran {-1, 0, 1}.</p>
  <h4>Poin bahasan</h4><p>Urutan: validasi prima → cek p | a → reduksi mod p → faktorkan kuadrat/tanda/2 → evaluasi sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola pipeline linier enam langkah deterministik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri keenam langkah pada (-144/23) dan (50/31).</p>
  <h4>Contoh &amp; latihan</h4><p>(-144/23) = (-1/23) = -1. (50/31) = (2·25/31) = (2/31) = 1. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Langkah untuk prima sisa ≥ 5 yang masih besar memanggil kriteria Euler (atau Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menutup bab metodologi sebelum tabel referensi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah validasi apakah p benar-benar prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel Nilai Simbol Legendre untuk Prima Kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan tabel acuan terverifikasi untuk nilai (a/p) pada prima ganjil p = 3 hingga 29 serta daftar nilai hukum tambahan.</p>

  <details>
  <summary><h3>A. Matriks (a/p) untuk a = 1..10 dan p = 3..23</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.A ialah matriks (a/p) untuk a = 1..10 dan p = 3..23 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan peta tanda cepat bagi sepuluh pembilang pertama pada delapan prima ganjil pertama.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan tanda +1 dan -1 beserta nol saat a adalah kelipatan p.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eksak dihitung langsung oleh fungsi leg(a, p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks untuk memverifikasi nilai (6/19), (7/17), dan (10/23).</p>
  <h4>Contoh &amp; latihan</h4><p>p=19, a=1..10: [1, -1, -1, 1, 1, 1, 1, -1, 1, -1]. p=23, a=1..10: [1, 1, 1, 1, -1, 1, -1, 1, 1, -1]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tabel terbatas pada prima ≤ 23 sebagai acuan belajar.</p>
  <h4>Keterkaitan</h4><p>Alat verifikasi cepat bagi soal latihan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membaca baris dan kolom terbalik sehingga tertukar antara (7/19) dan (19/7).</p>
  </details>

  <details>
  <summary><h3>B. Tabel nilai (-1/p), (2/p), (-2/p), dan (3/p) hingga p = 97</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.B ialah tabel nilai (-1/p), (2/p), (-2/p), dan (3/p) hingga p = 97 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum keempat hukum tambahan dalam satu tabel berurutan untuk prima ganjil pertama.</p>
  <h4>Poin bahasan</h4><p>Pencantuman p mod 8 dan p mod 12 pada setiap baris prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar 10 prima contoh untuk pengecekan cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa empat baris pertama di atas 50: 53, 59, 61, 67.</p>
  <h4>Contoh &amp; latihan</h4><p>53: (1,-1,-1,-1); 59: (-1,-1,1,1); 61: (1,-1,-1,1); 67: (-1,-1,1,-1). Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prima &gt; 97 pada potongan contoh.</p>
  <h4>Keterkaitan</h4><p>Rujukan kilat selama pengerjaan Bab 12–14.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai (3/p) dari kolom (2/p) tanpa memperhatikan periodisitas 12.</p>
  </details>

  <details>
  <summary><h3>C. Tabel cacah μ Lemma Gauss pada kasus p = 11 dan p = 13</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.C ialah tabel cacah μ lemma gauss pada kasus p = 11 dan p = 13 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pasangan nilai μ dan (-1)^μ untuk seluruh a = 1..p-1 pada dua prima kecil.</p>
  <h4>Poin bahasan</h4><p>Pola perubahan μ ketika a melintasi p/2 dan sifat simetri μ(a) + μ(p - a).</p>
  <h4>Definisi &amp; notasi</h4><p>μ(a) = #{k ∈ {1,...,(p-1)/2} : ka mod p &gt; p/2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi hubungan antara μ(a) dan (a/p) untuk a = 2, 3, 5 pada p = 11.</p>
  <h4>Contoh &amp; latihan</h4><p>p=11: μ(2)=3, μ(3)=2, μ(5)=2. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tabel manual hanya untuk memahami mekanisme Lemma Gauss.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemahaman Bab 5.A–5.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira μ(a) selalu bernilai kurang dari p/4.</p>
  </details>

  <details>
  <summary><h3>D. Tabel nilai (5/p) dan (-3/p) untuk prima p = 7 hingga 47</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.D ialah tabel nilai (5/p) dan (-3/p) untuk prima p = 7 hingga 47 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan acuan verifikasi bagi sifat periodik mod 5 dan mod 3 dari Bab 7.</p>
  <h4>Poin bahasan</h4><p>Kolom pembanding p mod 5 dan p mod 3 di samping nilai simbol.</p>
  <h4>Definisi &amp; notasi</h4><p>(-3/p) bergantung p mod 3; (5/p) bergantung p mod 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek silang p = 19, 29, 31, dan 41.</p>
  <h4>Contoh &amp; latihan</h4><p>19: (-3)=1,(5)=1; 29: (-3)=-1,(5)=1; 31: (-3)=1,(5)=1; 41: (-3)=-1,(5)=1. Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup p = 3 untuk (-3/p) dan p = 5 untuk (5/p) selain nilai 0.</p>
  <h4>Keterkaitan</h4><p>Mendukung Bab 7.B dan Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis (-3/p) = -1 pada prima p = 13 (≡ 1 mod 3).</p>
  </details>

  <details>
  <summary><h3>E. Format daftar cek 6 butir validasi ekspresi Legendre</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.E ialah format daftar cek 6 butir validasi ekspresi legendre dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pemeriksaan struktural setiap kali pembaca menyelesaikan perhitungan simbol Legendre.</p>
  <h4>Poin bahasan</h4><p>Cek penyebut prima ganjil, cek nol, cek reduksi mod p, cek faktor kuadrat, cek tanda -1, cek nilai akhir ∈ {-1, 0, 1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist biner lulus/gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pada ekspresi (-50/23) dan (-75/5).</p>
  <h4>Contoh &amp; latihan</h4><p>(-50/23) = (-2/23) = -1. (-75/5) = 0 karena 5 | 75. Rujukan: Silverman, J. H. (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji kebenaran bukti teoretis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca masuk ke katalog kesalahan umum Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengevaluasi tanda tanpa mengecek apakah pembilang habis dibagi penyebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Katalog Kesalahan Umum Simbol Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan notasi, sifat aljabar, domain, dan penerapan hukum tambahan yang paling sering terjadi.</p>

  <details>
  <summary><h3>A. Kesalahan memperlakukan simbol Legendre sebagai pecahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.A ialah kesalahan memperlakukan simbol legendre sebagai pecahan dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi tindakan mencoret faktor antara pembilang dan penyebut seperti (6/9) = (2/3).</p>
  <h4>Poin bahasan</h4><p>Contoh mengapa pencoretan tidak sah dan makna nol ketika pembilang dan penyebut punya FPB &gt; 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p | a maka (a/p) = 0; tidak pernah menyederhanakan penyebut p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bahwa (15/5) = 0, bukan (3/1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 5, x² ≡ 15 ≡ 0 (mod 5) memiliki akar 0, sehingga definisi resmi menetapkan (15/5) = 0. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyederhanaan pecahan rasional biasa.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin notasi Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoret faktor p saat menyederhanakan ekspresi (p·a / p).</p>
  </details>

  <details>
  <summary><h3>B. Kesalahan menganggap sifat aditif berlaku pada simbol Legendre</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.B ialah kesalahan menganggap sifat aditif berlaku pada simbol legendre dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantah klaim salah ((a + b)/p) = (a/p) + (b/p) dengan contoh tandingan sederhana.</p>
  <h4>Poin bahasan</h4><p>Fakta kodomain hanya {-1, 0, 1} sehingga penjumlahan +1 + 1 = 2 sudah melanggar rentang.</p>
  <h4>Definisi &amp; notasi</h4><p>Counterexample: (1/7) + (1/7) = 2 ≠ (2/7) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung pasangan (1, 1) dan (2, 1) pada modulo 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 7: (1/7)=1, (2/7)=1, (3/7)=-1, namun (1/7)+(2/7)=0≠(3/7). Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya menunjukkan kegagalan aditivitas.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman sifat multiplikatif murni Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Memecah (a + p/p) menjadi (a/p) + (p/p) — kebetulan benar hanya karena (p/p) = 0!</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan menukar syarat mod 4 dan mod 8 pada (-1/p) dan (2/p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.C ialah kesalahan menukar syarat mod 4 dan mod 8 pada (-1/p) dan (2/p) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kekeliruan klasik memakai aturan p ≡ ±1 (mod 4) untuk (2/p) atau mod 8 yang salah untuk (-2/p).</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan p = 5 (≡ 1 mod 4 tetapi (2/5) = -1) dan p = 11 (≡ 3 mod 4 tetapi (-2/11) = 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Cek silang: (-1/5)=1, (2/5)=-1; (-1/11)=-1, (-2/11)=1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga nilai pada p = 5, 7, 11, dan 13.</p>
  <h4>Contoh &amp; latihan</h4><p>p=5: (-1)=1, (2)=-1. p=7: (-1)=-1, (2)=1. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup hukum umum prima ganjil q ≥ 5.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan formula p mod 4 = 1 ⇒ (2/p) = 1.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan membalik simbol (a/p) = (p/a) tanpa syarat tanda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.D ialah kesalahan membalik simbol (a/p) = (p/a) tanpa syarat tanda dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperingatkan pembaca bahwa pembalikan sembarang prima melanggar hukum resiprositas kuadratik bila keduanya 3 mod 4.</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan (3/7) = -1 sedangkan (7/3) = (1/3) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Counterexample: (3/7) ≠ (7/3) karena 3 ≡ 7 ≡ 3 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi langsung kedua sisi menggunakan kriteria Euler.</p>
  <h4>Contoh &amp; latihan</h4><p>(3/7) = 3³ mod 7 = 6 (yakni -1), sedangkan (7/3) = (1/3) = 1. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap kapan tanda berbalik dibahas penuh di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Mencegah pemakaian prematur hukum resiprositas sebelum dipelajari.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan (p/q) = (q/p) untuk semua pasangan prima ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan menafsirkan hasil (a/p) = -1 sebagai nilai 0 atau tak terdefinisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.E ialah kesalahan menafsirkan hasil (a/p) = -1 sebagai nilai 0 atau tak terdefinisi dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan tegas antara 0 (habis dibagi p) dan -1 (nonresidu kuadratik).</p>
  <h4>Poin bahasan</h4><p>Kaitan dengan jumlah solusi: 0 → 1 akar (x=0), +1 → 2 akar, -1 → 0 akar.</p>
  <h4>Definisi &amp; notasi</h4><p>N_2(a, p) = 1 + (a/p) untuk setiap prima ganjil p dan a ∈ ℤ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rumus 1 + (a/p) pada p = 7 untuk a = 0, 1, dan 3.</p>
  <h4>Contoh &amp; latihan</h4><p>a=0: 1+0=1 akar. a=1: 1+1=2 akar. a=3: 1+(-1)=0 akar. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Rumus N_2(a, m) = 1 + (a/m) tidak berlaku untuk modulus komposit.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum masuk ke paket latihan komprehensif.</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai (a/p) = 0 ketika persamaan x² ≡ a (mod p) tidak memiliki solusi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Evaluasi Multiplikatif dan Hukum Tambahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian soal terukur yang menguji kombinasi reduksi modulo, faktorisasi pembilang, dan hukum tambahan.</p>

  <details>
  <summary><h3>A. Latihan reduksi dasar pembilang besar mod prima kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.A ialah latihan reduksi dasar pembilang besar mod prima kecil dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pergeseran a mod p dan pembuangan faktor kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><p>Enam soal berurutan dengan modulus 11, 13, 17, 19, dan 23.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah wajib: reduksi → faktorkan → keluarkan kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: (1) (100/13), (2) (75/17), (3) (128/19), (4) (98/23).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci terverifikasi: (1) 1; (2) -1; (3) -1; (4) 1. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat evaluasi prima q ≥ 5 yang belum dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 1–3.</p>
  <h4>Kesalahan umum</h4><p>Melakukan eksponensiasi besar sebelum mereduksi pembilang mod p.</p>
  </details>

  <details>
  <summary><h3>B. Latihan kombinasi hukum tambahan -1 dan 2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.B ialah latihan kombinasi hukum tambahan -1 dan 2 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan cepat (-1/p), (2/p), dan (-2/p) untuk prima 3 digit.</p>
  <h4>Poin bahasan</h4><p>Penggunaan residu mod 4 dan mod 8 tanpa kalkulator.</p>
  <h4>Definisi &amp; notasi</h4><p>p mod 4 dan p mod 8 menentukan seluruh keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung (-1/p), (2/p), (-2/p) untuk p = 101, 103, 107, dan 109.</p>
  <h4>Contoh &amp; latihan</h4><p>101: (1,-1,-1); 103: (-1,1,-1); 107: (-1,-1,1); 109: (1,-1,-1). Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Pastikan input sudah terverifikasi prima.</p>
  <h4>Keterkaitan</h4><p>Menguji kecepatan Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung sisa pembagian 8 (mis. 107 mod 8 = 3, bukan 5).</p>
  </details>

  <details>
  <summary><h3>C. Latihan pemisahan tanda dan faktor prima {-1, 2, 3, 5}</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.C ialah latihan pemisahan tanda dan faktor prima {-1, 2, 3, 5} dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih dekomposisi produk penuh bilangan bertanda negatif.</p>
  <h4>Poin bahasan</h4><p>Penerapan serentak Bab 3.B, Bab 4, Bab 6, dan Bab 7.</p>
  <h4>Definisi &amp; notasi</h4><p>(a/p) = (-1/p)^ε (2/p)^r (3/p)^s (5/p)^t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: (1) (-24/19), (2) (-120/23), (3) (-90/29), (4) (72/31).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci terverifikasi: (1) -1; (2) 1; (3) -1; (4) 1. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bilangan dengan faktor prima besar &gt; 5 di contoh.</p>
  <h4>Keterkaitan</h4><p>Menguji integrasi hampir seluruh materi Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Salah mengalikan tiga buah tanda -1 menjadi +1.</p>
  </details>

  <details>
  <summary><h3>D. Latihan identifikasi jumlah solusi x² ≡ a (mod p) via Legendre</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.D ialah latihan identifikasi jumlah solusi x² ≡ a (mod p) via legendre dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan evaluasi (a/p) ke banyaknya akar kongruensi kuadratis.</p>
  <h4>Poin bahasan</h4><p>Rumus N_2(a, p) = 1 + (a/p) dan identifikasi kasus 0, 1, atau 2 akar.</p>
  <h4>Definisi &amp; notasi</h4><p>N_2(a, p) ∈ {0, 1, 2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan cacah akar tanpa mencari nilainya: x² ≡ -2 (mod 41), x² ≡ 3 (mod 43), x² ≡ 43 (mod 43).</p>
  <h4>Contoh &amp; latihan</h4><p>N(-2,41)=2; N(3,43)=0; N(43,43)=1. Rujukan: Silverman, J. H. (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Tidak meminta ekstraksi akar numeriknya (ranah Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menyambung simbol Legendre kembali ke tujuan awal kongruensi kuadratis.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan 1 pada hasil simbol Legendre.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penelusuran kelas sisa prima dari nilai simbol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.E ialah latihan penelusuran kelas sisa prima dari nilai simbol dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih soal terbalik: diberikan syarat tanda simbol, tentukan kelas p mod 8, 12, atau 24.</p>
  <h4>Poin bahasan</h4><p>Irisan sistem kongruensi sisa terhadap 4, 8, 3, dan 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Tentukan semua p mod 24 yang memenuhi syarat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kelas p mod 24 sehingga (2/p) = -1 dan (-3/p) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Syarat: p ≡ 3, 5 (mod 8) dan p ≡ 1 (mod 3). Gabungan CRT mod 24 memberi p ≡ 13 atau 19 (mod 24). Rujukan: Jones, G. A., &amp; Jones, J. M. (1998). Elementary Number Theory. Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan kepadatan prima berada di ranah analitik.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat koprima terhadap 24 saat menuliskan daftar sisa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Lemma Gauss dan Rumus Eisenstein</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penguasaan mekanisme pembuktian Lemma Gauss dan perhitungan titik kisi Eisenstein secara langsung.</p>

  <details>
  <summary><h3>A. Menghitung μ secara langsung untuk prima kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.A ialah menghitung μ secara langsung untuk prima kecil dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pendaftaran S = {a, 2a, ..., ((p-1)/2)a} mod p dan perhitungan μ.</p>
  <h4>Poin bahasan</h4><p>Pembatasan elemen pada interval (p/2, p).</p>
  <h4>Definisi &amp; notasi</h4><p>(a/p) = (-1)^μ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung μ dan (a/p) untuk: (1) (3/11), (2) (2/13), (3) (5/17).</p>
  <h4>Contoh &amp; latihan</h4><p>(3/11): μ=2→1; (2/13): μ=3→-1; (5/17): μ=3→-1. Rujukan: Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada prima ≤ 23 agar hitung tangan tetap terkendali.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.A–5.B.</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan nilai k = (p+1)/2 ke dalam daftar S.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung jumlah lantai Eisenstein untuk pembilang ganjil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.B ialah menghitung jumlah lantai eisenstein untuk pembilang ganjil dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih evaluasi S = ∑_(k=1)^((p-1)/2) ⌊ka/p⌋ mod 2.</p>
  <h4>Poin bahasan</h4><p>Syarat mutlak a ganjil; pembuktian paritas tanpa menghitung residu negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>(a/p) = (-1)^S untuk a ganjil, p prima ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung S dan (a/p) untuk: (1) (3/13), (2) (5/19), (3) (7/11).</p>
  <h4>Contoh &amp; latihan</h4><p>(3/13): S=2→1; (5/19): S=8→1; (7/11): S=7→-1. Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila a genap.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembulatan terdekat alih-alih fungsi lantai ⌊·⌋.</p>
  </details>

  <details>
  <summary><h3>C. Menurunkan aturan (6/p) dari Lemma Gauss secara langsung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.C ialah menurunkan aturan (6/p) dari lemma gauss secara langsung dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pembagian interval kelipatan 6k untuk memperoleh pola (6/p) mod 24.</p>
  <h4>Poin bahasan</h4><p>Integrasi perbandingan hasil dengan produk (2/p)(3/p).</p>
  <h4>Definisi &amp; notasi</h4><p>(6/p) = 1 ⇔ p ≡ ±1, ±5 (mod 24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kelas residu untuk p = 19, 23, 29, dan 31.</p>
  <h4>Contoh &amp; latihan</h4><p>19: 1; 23: 1; 29: 1; 31: -1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Lebih mudah dibuktikan via multiplikatifitas; latihan ini khusus melatih kelancaran interval.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dengan Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Salah membagi batas interval 6k melewati 2p dan 3p.</p>
  </details>

  <details>
  <summary><h3>D. Membuktikan ulang kasus (-1/p) via Lemma Gauss</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.D ialah membuktikan ulang kasus (-1/p) via lemma gauss dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa untuk a = -1, seluruh elemen S = {-1, -2, ..., -(p-1)/2} adalah negatif sehingga μ = (p-1)/2.</p>
  <h4>Poin bahasan</h4><p>Bukti paling singkat satu baris dari hukum tambahan pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>μ(-1, p) = (p-1)/2 ⇒ (-1/p) = (-1)^((p-1)/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang daftar S untuk a = -1, p = 11 dan pastikan tepat 5 elemen negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 11, a = -1: μ = 5, sehingga (-1/11) = -1. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi p prima ganjil.</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mereduksi -k mod p ke interval negatif minimal [-m, m].</p>
  </details>

  <details>
  <summary><h3>E. Audit kebenaran solusi siswa pada perhitungan Lemma Gauss</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.E ialah audit kebenaran solusi siswa pada perhitungan lemma gauss dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kesalahan letak elemen yang terhitung dua kali atau terlewat dalam tabel S.</p>
  <h4>Poin bahasan</h4><p>Pengecekan bahwa himpunan {|r_k|} wajib tepat sama dengan {1,...,(p-1)/2}.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek wajib: sorted(|r_k|) == list(range(1, (p-1)//2 + 1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit daftar S siswa untuk (3/11) yang menulis {3, 6, 9, 1, 4} (reduksi ke minimal: {3, -5, -2, 1, 4}).</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan nilai mutlak = {1, 2, 3, 4, 5}, tepat 2 elemen negatif → μ = 2 → (3/11) = 1. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan bukti formal permutasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik pemeriksaan mandiri cepat di ujian.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa duplikat pada daftar |r_k| sehingga salah hitung indeks.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Teknik Pembuktian Olimpiade Berbasis Simbol Legendre</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun teknik pembuktian klasik teori bilangan olimpiade yang bergantung pada (-1/p), (2/p), (-3/p), dan sifat multiplikatif.</p>

  <details>
  <summary><h3>A. Metode penyaringan pembagi prima dari polinomial kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.A ialah metode penyaringan pembagi prima dari polinomial kuadratik dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fakta bahwa p | (a x² + b) ⇒ (-ab/p) = 1 atau 0 untuk membatasi bentuk prima p.</p>
  <h4>Poin bahasan</h4><p>Transformasi ke (ax)² ≡ -ab (mod p); analisis kelas p mod 4, 8, atau 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p | (x² + k) dan p ∤ x, maka (-k/p) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan bahwa tidak ada bilangan bulat x sehingga 7 | (x² + 1), sementara 11 | (x² + 2) memiliki solusi karena (-2/11) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek: (-1/7)=-1 (gagal); (-2/11)=1 (ada: 3²+2=11!). Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup polinomial berderajat ≥ 3.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 4.D dan Bab 7.D menjadi metode umum.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kemungkinan p | k yang membuat (-k/p) = 0.</p>
  </details>

  <details>
  <summary><h3>B. Membuktikan tak berhingganya prima pada barisan 4k + 1 dan 3k + 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.B ialah membuktikan tak berhingganya prima pada barisan 4k + 1 dan 3k + 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengabstraksikan pola bukti Euklides termodifikasi untuk kelas residu prima berbasis polinomial siklotomik.</p>
  <h4>Poin bahasan</h4><p>Pembangunan N = f(M) yang setiap faktor primanya memaksa (-k/p) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Template: f(x) = x² + 1 (4k+1); f(x) = x² + x + 1 (3k+1); f(x) = 2x² - 1 (8k±1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan mengapa faktor prima dari (2·3·5)² + (2·3·5) + 1 = 931 wajib kongruen 1 mod 3.</p>
  <h4>Contoh &amp; latihan</h4><p>931 = 7² × 19; baik 7 maupun 19 sama-sama kongruen 1 mod 3. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak mampu menjangkau kelas residu seperti 8k + 5 dengan satu polinomial kuadratik tanpa pemisahan tambahan.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan Bab 4.E, Bab 6.E, dan Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan polinomial f(x) yang tidak memiliki suku konstan +1 sehingga faktor lama p_i tetap membagi N.</p>
  </details>

  <details>
  <summary><h3>C. Bukti ketakterpecahan persamaan Diophantine dengan modulus prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.C ialah bukti ketakterpecahan persamaan diophantine dengan modulus prima dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kontradiksi residu kuadratik mod p untuk membuktikan persamaan seperti y² = x³ + 7 tidak punya solusi bulat.</p>
  <h4>Poin bahasan</h4><p>Manipulasi y² + 1 = (x + 2)(x² - 2x + 4) dan pencarian faktor prima p ≡ 3 (mod 4) pada sisi kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p | (y² + 1) untuk p ≡ 3 (mod 4), maka kontradiksi karena (-1/p) = -1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan langkah penentu pada y² = x³ + 7: jika x genap → mod 4 memberi y² ≡ 3; jika x ganjil → x+2 ≡ 3 (mod 4) sehingga ada faktor prima 4k+3 membagi y²+1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x ganjil: jika x = 4k+1 maka x+2 ≡ 3 (mod 4) (atau x²-2x+4 = 16k²+3 ≡ 3 (mod 4)); jika x = 4k+3 maka x+2 ≡ 1 (mod 4), tetapi x²-2x+4 = (x-1)²+3 ≡ 3 (mod 4) sehingga tetap memiliki pembagi prima p ≡ 3 (mod 4) yang membagi y²+1. Rujukan: Silverman, J. H. (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Kasus kurva Mordell umum memerlukan teori bilangan aljabar lanjut.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan simbol Legendre pada persamaan Diophantine (Buku 20–23).</p>
  <h4>Kesalahan umum</h4><p>Mengambil mod 4 lalu lupa mengecek kedua paritas x genap dan x ganjil.</p>
  </details>

  <details>
  <summary><h3>D. Argumen jumlah pasangan residu berurutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.D ialah argumen jumlah pasangan residu berurutan dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas atau nilai eksak banyaknya pasangan (a, a+1) yang sama-sama residu kuadratik mod p.</p>
  <h4>Poin bahasan</h4><p>Indikator 1/4 (1 + (a/p))(1 + ((a+1)/p)) untuk a ≠ 0, p-1; penggunaan identitas Jacobsthal Bab 2.D.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah pasangan (R, R) = (p - 4 - (-1/p))/4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah pasangan residu kuadratik berurutan pada p = 11 dan p = 13.</p>
  <h4>Contoh &amp; latihan</h4><p>p=11: (11-4-(-1))/4 = 2. Cek: [(3, 4), (4, 5)]. p=13: (13-4-1)/4 = 2. Rujukan: Apostol, T. M. (1976). Introduction to Analytic Number Theory. Springer-Verlag. Lihat pula Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke tripel residu kuadratik berurutan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan identitas karakter Bab 2.C–2.D ke soal kombinatorika.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan kasus ujung a = 0 dan a = p - 1 dari penjumlahan indikator.</p>
  </details>

  <details>
  <summary><h3>E. Pemanfaatan sifat multiplikatif pada teka-teki produk nonresidu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.E ialah pemanfaatan sifat multiplikatif pada teka-teki produk nonresidu dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah bukti bahwa setiap residu atau nonresidu dapat dinyatakan sebagai hasil kali elemen tertentu.</p>
  <h4>Poin bahasan</h4><p>Operasi grup kuosien C_2 dan eksistensi minimal satu nonresidu kuadratik g.</p>
  <h4>Definisi &amp; notasi</h4><p>∀ b ∈ (ℤ/pℤ)×, ∃ r₁, r₂ ∈ QR_p atau NR_p dengan b = r₁ r₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan bahwa setiap bilangan nonnol mod p adalah jumlah atau hasil kali dua elemen nonresidu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 13, 2 dan 5 keduanya NR, sehingga 10 = 2·5 memberi (10/13) = 1 (R). Rujukan: Jones, G. A., &amp; Jones, J. M. (1998). Elementary Number Theory. Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada modulus prima ganjil p ≥ 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.A dengan problem solving kreatif.</p>
  <h4>Kesalahan umum</h4><p>Mengira produk tiga buah nonresidu menghasilkan residu (seharusnya nonresidu).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi Simbol Legendre di Luar Teori Bilangan Murni</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninjau penerapan konkret simbol Legendre pada matriks Paley, kode koreksi galat, barisan Fibonacci modulo prima, dan konstruksi graf.</p>

  <details>
  <summary><h3>A. Matriks Hadamard tipe Paley berbasis simbol Legendre</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.A ialah matriks hadamard tipe paley berbasis simbol legendre dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana nilai (a - b / p) membentuk blok matriks ortogonal berukuran p + 1 saat p ≡ 3 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Sifat antisimetri (-(a-b)/p) = -((a-b)/p) saat p ≡ 3 (mod 4); verifikasi hasil kali dalam baris bernilai nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_(i,j) = ((i - j)/p); untuk p ≡ 3 (mod 4), Q^T = -Q dan Q Q^T = p I - J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun matriks Q berukuran 7 × 7 dari leg(i - j, 7) dan cek bahwa hasil kali dalam dua baris berbeda bernilai -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris 0 dari Q_7: [0, -1, -1, 1, -1, 1, 1]. Cek jumlah kuadrat = 6 = p - 1. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi Paley tipe II untuk p ≡ 1 (mod 4) berukuran 2(p+1) hanya disinggung sebagai perluasan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat simetri (-1/p) = -1 dari Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan prima p ≡ 1 (mod 4) untuk konstruksi tipe I yang membutuhkan sifat antisimetri.</p>
  </details>

  <details>
  <summary><h3>B. Periodisitas barisan Fibonacci modulo prima dan (5/p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.B ialah periodisitas barisan fibonacci modulo prima dan (5/p) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan rumus Binet F_n = (α^n - β^n)/√5 dengan apakah √5 berada di F_p atau F_(p²).</p>
  <h4>Poin bahasan</h4><p>Jika (5/p) = 1 maka periode Pisano π(p) membagi p - 1; jika (5/p) = -1 maka π(p) membagi 2(p + 1).</p>
  <h4>Definisi &amp; notasi</h4><p>p ≠ 2, 5: (5/p) = 1 ⇒ π(p) | (p - 1); (5/p) = -1 ⇒ π(p) | 2(p + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji teorema pada p = 11 ((5/11)=1) dan p = 7 ((5/7)=-1).</p>
  <h4>Contoh &amp; latihan</h4><p>(5/11)=1 → 11 | F_10 (F_10=55); (5/7)=-1 → 7 | F_8 (F_8=21). Rujukan: Silverman, J. H. (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian eksak orde π(p) di dalam pembagi p-1 atau 2(p+1) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung hukum (5/p) dari Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira periode Pisano selalu tepat sama dengan p - 1 atau 2(p + 1), padahal bisa berupa pembagi sejati.</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi graf Paley pada prima p ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.C ialah konstruksi graf paley pada prima p ≡ 1 (mod 4) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun graf tak berarah pada simpul ℤ/pℤ di mana dua simpul terhubung tepat bila (u - v / p) = 1.</p>
  <h4>Poin bahasan</h4><p>Syarat p ≡ 1 (mod 4) agar relasi ketetanggaan simetris; sifat reguler berderajat (p-1)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>u ~ v ⇔ (u - v / p) = 1 untuk p ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun daftar tetangga simpul 0 pada graf Paley P_13.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P_13, tetangga simpul 0 adalah [1, 3, 4, 9, 10, 12] (berderajat 6). Rujukan: Jones, G. A., &amp; Jones, J. M. (1998). Elementary Number Theory. Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Teori graf ekstremal dan bilangan Ramsey di atas graf Paley di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan matriks Paley Bab 15.A (p ≡ 3 mod 4).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendefinisikan graf Paley tak berarah pada p = 7 atau p = 11.</p>
  </details>

  <details>
  <summary><h3>D. Uji residu kuadratik pada pembangkitan kunci kriptografi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.D ialah uji residu kuadratik pada pembangkitan kunci kriptografi dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran evaluasi (a/p) dalam memilih nonresidu atau memverifikasi titik kurva eliptik y² = x³ + ax + b (mod p).</p>
  <h4>Poin bahasan</h4><p>Untuk tiap x ∈ F_p, titik (x, y) eksis tepat bila (x³ + ax + b / p) ∈ {0, 1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang acak satu nilai x menghasilkan titik valid pada kurva eliptik ≈ 1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah x = 2 menghasilkan titik valid pada kurva y² ≡ x³ + 2x + 3 (mod 17).</p>
  <h4>Contoh &amp; latihan</h4><p>RHS = 8 + 4 + 3 = 15. Cek (15/17) = 1 sehingga ada tepat 2 nilai y. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol ECDH maupun ECDSA secara operasional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simbol Legendre dengan topik ekstraksi akar Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung nilai simbol 0 sebagai 2 titik berbeda alih-alih 1 titik (x, 0).</p>
  </details>

  <details>
  <summary><h3>E. Kaitan kode residu kuadratik biner dengan (2/p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.E ialah kaitan kode residu kuadratik biner dengan (2/p) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan peran pemisahan himpunan QR_p dan NR_p dalam membangun polinomial pembangkit kode koreksi galat siklik.</p>
  <h4>Poin bahasan</h4><p>Syarat p ≡ ±1 (mod 8) agar (2/p) = 1 sehingga faktorisasi x^p - 1 atas F_2 terpecah rapi menjadi dua faktor simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode Golay biner terkait langsung dengan p = 23 ≡ 7 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa 23 ≡ -1 (mod 8) memberi (2/23) = 1 dan hitung elemen QR_23.</p>
  <h4>Contoh &amp; latihan</h4><p>(2/23) = 1; QR_23 = [1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18]. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Jarak minimum dan algoritma dekoding kode Golay berada di ranah teori koding.</p>
  <h4>Keterkaitan</h4><p>Menyambung hukum tambahan kedua Bab 6 ke ilmu komputer dan telekomunikasi.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membentuk kode residu kuadratik biner pada prima p ≡ 3 atau 5 (mod 8).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Hukum Tambahan pada Bilangan Prima Khusus dan Fermat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan hukum tambahan (-1/p), (2/p), dan (-2/p) pada bilangan Fermat, prima Sophie Germain, dan prima aman.</p>

  <details>
  <summary><h3>A. Evaluasi (2/F_n) dan pembagi prima bilangan Fermat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.A ialah evaluasi (2/f_n) dan pembagi prima bilangan fermat dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan sifat kongruensi F_n = 2^(2^n) + 1 ≡ 1 (mod 8) untuk n ≥ 2 sehingga (-1/F_n) dan (2/F_n) bernilai 1 bila F_n prima.</p>
  <h4>Poin bahasan</h4><p>Sifat Pepin (3^((F_n-1)/2) ≡ -1 mod F_n) untuk uji keprimaan Fermat secara ringkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 2: F_n ≡ 1 (mod 8) ⇒ jika F_n prima maka (-1/F_n) = 1 dan (2/F_n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa residu F_2 = 17, F_3 = 257, dan F_4 = 65537 modulo 8.</p>
  <h4>Contoh &amp; latihan</h4><p>F_2=17: (-1)=1, (2)=1. F_3=257: (-1)=1, (2)=1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap uji Pepin melibatkan (3/F_n) dari Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hukum tambahan dengan sejarah teori bilangan klasik.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sifat F_n ≡ 1 (mod 8) pada F_0 = 3 atau F_1 = 5.</p>
  </details>

  <details>
  <summary><h3>B. Sifat kuadratik prima Sophie Germain q dan prima aman p = 2q + 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.B ialah sifat kuadratik prima sophie germain q dan prima aman p = 2q + 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan antara q mod 4 dengan nilai (-1/p), (2/p), dan akar primitif pada prima aman p = 2q + 1.</p>
  <h4>Poin bahasan</h4><p>Ketika q ≡ 1 (mod 4) → p ≡ 3 (mod 8) sehingga (2/p) = -1; ketika q ≡ 3 (mod 4) → p ≡ 7 (mod 8) sehingga (2/p) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>p = 2q + 1 (q, p prima): q ≡ 1 (mod 4) ⇒ (2/p) = -1 ⇒ 2 adalah akar primitif mod p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pada pasangan (q, p) = (5, 11), (11, 23), dan (23, 47).</p>
  <h4>Contoh &amp; latihan</h4><p>(5,11): (2/11)=-1; (11,23): (2/23)=1; (23,47): (2/47)=1. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi prima aman p = 2q + 1 dengan q prima.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hukum tambahan kedua dengan sifat akar primitif.</p>
  <h4>Kesalahan umum</h4><p>Mengira 2 selalu akar primitif pada semua prima aman tanpa memeriksa q mod 4.</p>
  </details>

  <details>
  <summary><h3>C. Sifat residu pada bilangan berbentuk 2^n ± 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.C ialah sifat residu pada bilangan berbentuk 2^n ± 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meringkas keterpecahan (2/p) bagi pembagi prima dari 2^n - 1 (n ganjil) dan 2^n + 1 (n ganjil).</p>
  <h4>Poin bahasan</h4><p>Pada 2^n + 1 dengan n ganjil, 2^(n+1) ≡ -2 (mod p) ⇒ (-2/p) = 1 ⇒ p ≡ 1, 3 (mod 8).</p>
  <h4>Definisi &amp; notasi</h4><p>n ganjil: p | (2^n - 1) ⇒ p ≡ ±1 (mod 8); p | (2^n + 1) ⇒ p ≡ 1, 3 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pada 2^5 + 1 = 33 = 3 · 11 dan 2^7 + 1 = 129 = 3 · 43.</p>
  <h4>Contoh &amp; latihan</h4><p>33 = 3·11 (3≡3, 11≡3 mod 8). 129 = 3·43 (3≡3, 43≡3 mod 8). Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Untuk n genap, 2^n adalah kuadrat sempurna sehingga (-1/p) yang berperan.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 6.D ke keluarga bilangan Cunningham.</p>
  <h4>Kesalahan umum</h4><p>Menukar syarat p ≡ ±1 dengan p ≡ 1, 3 (mod 8) antara kasus -1 dan +1.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan nilai (2/p) pada pembuktian faktorisasi Fermat F_5</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.D ialah penggunaan nilai (2/p) pada pembuktian faktorisasi fermat f_5 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana pembagi prima F_5 = 2³² + 1 dibatasi pada bentuk 64k + 1 (dan 128k + 1) dengan bantuan (2/p) = 1.</p>
  <h4>Poin bahasan</h4><p>Orde 2 mod p membagi 64 sekaligus tak membagi 32, sehingga orde tepat 64 dan p ≡ 1 (mod 64), lalu fakta 2 residu kuadratik menaikkan ke p ≡ 1 (mod 128).</p>
  <h4>Definisi &amp; notasi</h4><p>p | F_n (n ≥ 2) ⇒ p ≡ 1 (mod 2^(n+2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pembagi pertama F_5 yaitu 641 terhadap modulus 128.</p>
  <h4>Contoh &amp; latihan</h4><p>641 = 5 × 128 + 1 ≡ 1 (mod 128), sesuai hukum Euler yang diperkuat oleh (2/p) = 1. Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan langkah aritmetika pembagian penuh F_5 / 641.</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu penerapan paling terkenal dari hukum tambahan kedua.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada batas p ≡ 1 (mod 2^(n+1)) dan melewatkan penguatan faktor 2 dari (2/p) = 1.</p>
  </details>

  <details>
  <summary><h3>E. Kaitan prima 4k + 3 dengan pangkat dua dalam pengujian akar kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.E ialah kaitan prima 4k + 3 dengan pangkat dua dalam pengujian akar kuadrat dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan (-1/p) = -1 dengan alasan rumus r = a^((p+1)/4) mod p pada Buku 16 otomatis memilih akar residu.</p>
  <h4>Poin bahasan</h4><p>Jika r² ≡ a maka (-r)² ≡ a; karena (-1/p) = -1, tepat satu dari {r, -r} merupakan residu kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>p ≡ 3 (mod 4) ⇒ untuk setiap a ∈ QR_p, tepat satu akar x² ≡ a (mod p) juga berada di QR_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pada p = 11, a = 4: akar adalah {2, 9}; cek (2/11) dan (9/11).</p>
  <h4>Contoh &amp; latihan</h4><p>(2/11) = -1, (9/11) = 1 (tepat satu bernilai +1). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Sifat ini gagal pada prima p ≡ 1 (mod 4) di mana kedua akar ±r memiliki simbol Legendre sama.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara konseptual fenomena bikuadratis Buku 16 Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira pada p = 13 hanya satu dari {r, -r} yang merupakan residu kuadratik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Transisi dari Simbol Legendre ke Karakter Kuadratik Komposit</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum alasan teoretis dan praktis perlunya memperluas simbol Legendre ke penyebut ganjil komposit (simbol Jacobi di Buku 18).</p>

  <details>
  <summary><h3>A. Mengapa evaluasi prima besar lewat pemfaktoran gagal tanpa Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.A ialah mengapa evaluasi prima besar lewat pemfaktoran gagal tanpa jacobi dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana pembalikan resiprositas pada bilangan a komposit atau besar menuntut simbol untuk penyebut ganjil tak prima.</p>
  <h4>Poin bahasan</h4><p>Contoh beban memfaktorkan seluruh bilangan antara saat menjalankan rangkaian reduksi rekursif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuan simbol Jacobi: perluasan multiplikatif di penyebut (a/mn) = (a/m)(a/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung secara konseptual beban jika setiap langkah reduksi mod 10⁹ harus memfaktorkan pembilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan simbol Jacobi (Buku 18), seluruh proses reduksi menghindari pemfaktoran integer sama sekali. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Definisi dan pembuktian sifat simbol Jacobi disajikan penuh di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca langsung masuk ke Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira simbol Jacobi dapat dipakai sebagai pengganti penuh untuk menguji x² ≡ a (mod m).</p>
  </details>

  <details>
  <summary><h3>B. Daftar sifat Legendre yang bertahan versus hilang di modulus komposit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.B ialah daftar sifat legendre yang bertahan versus hilang di modulus komposit dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan sifat mana saja dari Buku 17 yang tetap berlaku pada penyebut ganjil komposit dan mana yang berubah makna.</p>
  <h4>Poin bahasan</h4><p>Tetap: multiplikatif, periodisitas mod m, rumus -1 dan 2. Hilang: ekuivalensi = 1 dengan residu kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tetap: (ab/m) = (a/m)(b/m); Hilang: (a/m) = 1 ⇒ ∃ x : x² ≡ a (mod m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dengan contoh m = 15, a = 2 dari Bab 9.E.</p>
  <h4>Contoh &amp; latihan</h4><p>(2/3)(2/5) = (-1)(-1) = 1, namun tidak ada x dengan x² ≡ 2 (mod 15). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian untuk nilai -1: (a/m) = -1 tetap menjamin x² ≡ a (mod m) tidak punya solusi.</p>
  <h4>Keterkaitan</h4><p>Menghindari miskonsepsi saat membuka Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan bahwa semua sifat simbol Legendre berpindah 100% tanpa perubahan.</p>
  </details>

  <details>
  <summary><h3>C. Pola tanda karakter real χ_d(n) untuk d = -4, 8, dan -8</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.C ialah pola tanda karakter real χ_d(n) untuk d = -4, 8, dan -8 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan sudut pandang terbalik: memandang penyebut p sebagai variabel masukan dan pembilang tetap sebagai indeks karakter.</p>
  <h4>Poin bahasan</h4><p>Penulisan χ_(-4)(p) = (-1/p), χ_8(p) = (2/p), χ_(-8)(p) = (-2/p).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan dari p prima ganjil ke nilai ±1 sesuai hukum tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan tiga nilai karakter untuk prima 3, 5, 7, 11, dan 13.</p>
  <h4>Contoh &amp; latihan</h4><p>χ_8 pada [3,5,7,11,13] = [-1, -1, 1, -1, -1]. Rujukan: Apostol, T. M. (1976). Introduction to Analytic Number Theory. Springer-Verlag. Lihat pula Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Teori karakter primitif Dirichlet dan konduktor berada di teori bilangan analitik lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 17 menuju fungsi L dan karakter komposit.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konduktor χ_8 (mod 8) dengan mod 4.</p>
  </details>

  <details>
  <summary><h3>D. Peta kaitan seluruh simbol kuadratik: Legendre, Jacobi, dan Kronecker</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.D ialah peta kaitan seluruh simbol kuadratik: legendre, jacobi, dan kronecker dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hierarki inklusi ketiga simbol dari domain paling sempit (prima ganjil) hingga seluruh bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Legendre (p prima ganjil) ⊂ Jacobi (n ganjil positif) ⊂ Kronecker (n ∈ ℤ).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perluasan setuju penuh dengan simbol sebelumnya pada irisan domainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi simbol terkecil yang valid untuk mengevaluasi (2/7), (2/15), dan (2/12).</p>
  <h4>Contoh &amp; latihan</h4><p>(2/7): Legendre; (2/15): Jacobi; (2/12): Kronecker (melibatkan faktor p = 2). Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Simbol Kronecker hanya disinggung sebagai peta besar tanpa definisi operasional.</p>
  <h4>Keterkaitan</h4><p>Memberi pembaca peta struktur utuh rumpun 04. Residu Kuadratik dan Resiprokusi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan definisi Legendre pada (2/15) atau (2/12).</p>
  </details>

  <details>
  <summary><h3>E. Sintesis hukum tambahan dalam bentuk eksponen polinomial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.E ialah sintesis hukum tambahan dalam bentuk eksponen polinomial dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum (-1/p) = (-1)^((p-1)/2) dan (2/p) = (-1)^((p²-1)/8) beserta uji paritas eksponennya.</p>
  <h4>Poin bahasan</h4><p>Bentuk eksponensial yang kompak untuk pembuktian aljabar berantai.</p>
  <h4>Definisi &amp; notasi</h4><p>(-1/p) = (-1)^((p-1)/2); (2/p) = (-1)^((p²-1)/8); (-2/p) = (-1)^((p-1)/2 + (p²-1)/8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan eksponen untuk prima p = 8k + 3: (p-1)/2 = 4k+1 (ganjil), (p²-1)/8 = 8k²+6k+1 (ganjil).</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah kedua eksponen ganjil = genap, sehingga (-2/p) = +1 untuk setiap p ≡ 3 (mod 8). Rujukan: Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</p>
  <h4>Batas Cakupan</h4><p>Bentuk ini dipakai langsung pada manipulasi hukum resiprositas Buku 18–19.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bekal aljabar bersih untuk penutup Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Salah menjabarkan (8k+3)² - 1 sehingga koefisien 6k hilang.</p>
  </details>

  <details>
  <summary><h3>F. Rancangan uji regresi simbol Legendre terotomasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.F ialah rancangan uji regresi simbol legendre terotomasi dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun skenario uji Python yang membandingkan kriteria Euler, Lemma Gauss, Eisenstein, dan hukum tambahan untuk semua prima 3 ≤ p ≤ 100.</p>
  <h4>Poin bahasan</h4><p>Assertion kesetaraan penuh di antara keempat implementasi independen.</p>
  <h4>Definisi &amp; notasi</h4><p>assert leg_euler(a, p) == leg_gauss(a, p) untuk semua 1 ≤ a &lt; p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji regresi untuk (-1/p), (2/p), (3/p), dan (5/p) atas seluruh prima ganjil di bawah 100.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh 24 prima ganjil 3 ≤ p ≤ 97 menghasilkan kecocokan 100% antara empat metode independen. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut optimasi kecepatan asimtotik untuk prima kriptografi.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 17 dengan verifikasi komputasional yang terukur.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya nilai a = 1 atau a = 4 sehingga bug tanda pada nonresidu tidak terdeteksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Evaluasi Simbol Legendre dan Pembuktian</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh alat Buku 17—multiplikatifitas, hukum tambahan -1 dan 2, Lemma Gauss, serta Eisenstein—ke dalam lima kajian kasus lengkap.</p>

  <details>
  <summary><h3>A. Kajian kasus 1: Evaluasi penuh (-144/101) dan (-216/103)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.A ialah kajian kasus 1: evaluasi penuh (-144/101) dan (-216/103) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuntaskan dua evaluasi multi-faktor tanpa pemangkatan besar.</p>
  <h4>Poin bahasan</h4><p>Pengeluaran kuadrat 144 = 12² dan 36 = 6² diikuti hukum tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>(-144/101) = (-1/101); (-216/103) = (-6/103) = (-1/103)(2/103)(3/103).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah demi langkah dari pembilang awal hingga hasil akhir beserta cek Euler.</p>
  <h4>Contoh &amp; latihan</h4><p>(-144/101) = 1. (-216/103) = -1·1·-1 = 1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus pembilang 3-halus.</p>
  <h4>Keterkaitan</h4><p>Model pengerjaan ideal bagi seluruh soal Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada (-1/103) yang bernilai -1.</p>
  </details>

  <details>
  <summary><h3>B. Kajian kasus 2: Membuktikan tak ada pembagi prima p ≡ 3 (mod 4) pada x² + 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.B ialah kajian kasus 2: membuktikan tak ada pembagi prima p ≡ 3 (mod 4) pada x² + 1 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan bukti deduktif formal lengkap memakai kriteria Euler dan hukum pertama.</p>
  <h4>Poin bahasan</h4><p>Struktur bukti kontradiksi 5 baris yang rapi dan ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>p | (x² + 1), p ganjil ⇒ x² ≡ -1 (mod p) ⇒ (-1/p) = 1 ⇒ p ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lengkapi dengan verifikasi angka pada x = 1..6.</p>
  <h4>Contoh &amp; latihan</h4><p>1²+1=2, 2²+1=5, 3²+1=10=2·5, 4²+1=17, 5²+1=26=2·13, 6²+1=37. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke persamaan x⁴ + 1.</p>
  <h4>Keterkaitan</h4><p>Contoh penulisan bukti rigor untuk Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyatakan pengecualian untuk faktor prima genap p = 2.</p>
  </details>

  <details>
  <summary><h3>C. Kajian kasus 3: Verifikasi Lemma Gauss versus Eisenstein pada (7/19)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.C ialah kajian kasus 3: verifikasi lemma gauss versus eisenstein pada (7/19) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai (7/19) melalui tiga jalur independen: Euler, Lemma Gauss, dan Eisenstein.</p>
  <h4>Poin bahasan</h4><p>Kontras jumlah langkah dan kejelasan tabel residu.</p>
  <h4>Definisi &amp; notasi</h4><p>Euler: 7^9 mod 19; Gauss: μ(7, 19); Eisenstein: ∑⌊7k/19⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga keluaran secara berdampingan dalam satu tabel ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Euler: 7^9 mod 19 = 1 → 1. Gauss: μ=4 → 1. Eisenstein: S=12 → 1. Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Ketiga jalur hanya dipakai pada prima kecil untuk demonstrasi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsistensi total seluruh teorema Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Salah reduksi residu minimal untuk 7·5 = 35 ≡ -3 (mod 19).</p>
  </details>

  <details>
  <summary><h3>D. Kajian kasus 4: Penyaringan faktor prima bilangan Mersenne M_13 dan M_23</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.D ialah kajian kasus 4: penyaringan faktor prima bilangan mersenne m_13 dan m_23 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan syarat p ≡ ±1 (mod 8) dan p ≡ 1 (mod 2q) untuk menguji sifat keprimaan M_13 dan memfaktorkan M_23.</p>
  <h4>Poin bahasan</h4><p>Reduksi kandidat pembagi prima secara drastis dari hukum tambahan kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>M_13 = 2¹³ - 1 = 8.191 (prima); M_23 = 2²³ - 1 = 8.388.607 = 47 × 178.481.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk M_13, saring kandidat prima p = 26k + 1 dengan p ≡ ±1 (mod 8) hingga √8.191 ≈ 90,5 (yakni p = 79). Untuk M_23, cek pembagi prima pertama p = 2·23 + 1 = 47.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M_13 = 8.191, k = 1 memberi 27 (komposit), k = 2 memberi 53 ≡ 5 (mod 8) sehingga gugur, dan k = 3 memberi 79 ≡ 7 (mod 8) dengan 8191 mod 79 = 54 ≠ 0, jadi M_13 prima. Pada M_23, 47 ≡ 7 (mod 8) sehingga (2/47) = 1, dan 8388607 mod 47 = 0. Latihan: uji kandidat pembagi prima pertama untuk M_11 = 2.047. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma Lucas-Lehmer penuh.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 6.D dengan komputasi faktorial sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menguji 2·23 + 1 tanpa memastikan kandidat itu memenuhi p ≡ ±1 (mod 8).</p>
  </details>

  <details>
  <summary><h3>E. Kajian kasus 5: Jembatan langsung ke studi kasus Buku 18 dan Buku 19</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.E ialah kajian kasus 5: jembatan langsung ke studi kasus buku 18 dan buku 19 dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana seluruh fondasi Buku 17 menjadi prasyarat operasional ketika menghitung simbol Jacobi (a/n) dan hukum resiprositas kuadratik.</p>
  <h4>Poin bahasan</h4><p>Rangkuman peta konsep lintas buku dalam rumpun 04.</p>
  <h4>Definisi &amp; notasi</h4><p>Legendre (Buku 17) → Jacobi (Buku 18) → Bukti Resiprositas (Buku 19).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun satu soal pratinjau (29/97) yang diselesaikan lewat dekomposisi tanpa pembalikan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kriteria Euler: 29^48 mod 97 = 96 sehingga (29/97) = -1. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian hukum resiprositas kuadratik disimpan penuh untuk Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 17 secara utuh dan rapi.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung membuktikan (p/q)(q/p) di dalam Buku 17 sehingga tumpang tindih dengan Buku 19.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Simbol Legendre pada Sistem Kongruensi dan Polinomial Kuadratik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan simbol Legendre untuk menguji keterpecahan polinomial kuadratik umum ax² + bx + c ≡ 0 (mod p) melalui diskriminan Δ.</p>

  <details>
  <summary><h3>A. Kriteria diskriminan (Δ/p) untuk ax² + bx + c ≡ 0 (mod p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19.A ialah kriteria diskriminan (δ/p) untuk ax² + bx + c ≡ 0 (mod p) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan jumlah solusi kongruensi kuadratis umum modulo prima ganjil p (p ∤ a) tepat sama dengan 1 + (Δ/p).</p>
  <h4>Poin bahasan</h4><p>Pengaitan langsung hasil melengkapi kuadrat Buku 16 dengan notasi kompak simbol Legendre.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ = b² - 4ac; N_2 = 1 + (Δ/p) untuk p prima ganjil dan p ∤ a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Δ mod p, evaluasi (Δ/p), lalu simpulkan 2 akar (+1), 1 akar ganda (0), atau 0 akar (-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 2x² + 5x + 1 ≡ 0 (mod 13): Δ = 25 - 8 = 17 ≡ 4 (mod 13), (4/13) = 1 → tepat 2 akar. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila p = 2 atau p | a.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 17 kembali ke bentuk umum Buku 16 Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai diskriminan sebelum dikalikan 4a secara salah pada modulus genap.</p>
  </details>

  <details>
  <summary><h3>B. Jumlah titik pada kurva kuadratik y² ≡ ax² + bx + c (mod p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19.B ialah jumlah titik pada kurva kuadratik y² ≡ ax² + bx + c (mod p) dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung cacah pasangan (x, y) ∈ F_p² memakai identitas ∑_(x=0)^(p-1) (1 + (f(x)/p)).</p>
  <h4>Poin bahasan</h4><p>Reduksi jumlah titik menjadi p + ∑_(x=0)^(p-1) (f(x)/p); evaluasi untuk f(x) = x² + c.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah titik y² ≡ x² + c (mod p) (c ≢ 0) adalah p - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas Jacobsthal untuk menghitung titik pada y² ≡ x² + 1 (mod 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 7: jumlah (x²+1/7) = -1, sehingga total titik = 6. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Kasus kurva eliptik (derajat 3) tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 2.D ke geometri aljabar dasar atas F_p.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan suku p saat menjumlahkan 1 + (f(x)/p).</p>
  </details>

  <details>
  <summary><h3>C. Pengujian keterpecahan kuadratik atas polinomial modulo beberapa prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19.C ialah pengujian keterpecahan kuadratik atas polinomial modulo beberapa prima dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring apakah suatu polinomial kuadratik memiliki akar di masing-masing prima kecil dari satu daftar.</p>
  <h4>Poin bahasan</h4><p>Evaluasi serentak (Δ/p) untuk p = 3, 5, 7, 11, dan 13.</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) = x² - 2 bersolusi mod p ⇔ p ≡ ±1 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji x² - 2 mod 5, 7, 11, 13, 17, dan 23.</p>
  <h4>Contoh &amp; latihan</h4><p>Δ = 8 → (8/p) = (2/p): untuk [5,7,11,13,17,23] bernilai [-1, 1, -1, -1, 1, 1]. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Sifat global pemisahan polinomial (teorema Chebotarev) berada jauh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hukum tambahan untuk mempelajari faktorisasi polinomial mod p.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktorisasi (x² - 2) tidak tereduksi atas ℚ berarti tak pernah tereduksi mod p.</p>
  </details>

  <details>
  <summary><h3>D. Sifat diskriminan di bawah transformasi linier pembilang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19.D ialah sifat diskriminan di bawah transformasi linier pembilang dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa perubahan variabel x = u t + v (p ∤ u) mempertahankan nilai (Δ/p).</p>
  <h4>Poin bahasan</h4><p>Akibat Δ_g ≡ u² Δ_f (mod p) dan (u²/p) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>(Δ_g / p) = (u² Δ_f / p) = (Δ_f / p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pada f(x) = x² + 3x + 2 dan x = 2t + 1 mod 11.</p>
  <h4>Contoh &amp; latihan</h4><p>Δ_f = 1, Δ_g = 4; (1/11) = 1 = (4/11) = 1. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi non-linier.</p>
  <h4>Keterkaitan</h4><p>Menguatkan invariansi Bab 1.D Buku 16 menggunakan notasi Legendre.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan transformasi dengan u ≡ 0 (mod p) yang melenyapkan suku kuadrat.</p>
  </details>

  <details>
  <summary><h3>E. Menentukan parameter k sehingga f(x) = x² + k punya akar mod p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19.E ialah menentukan parameter k sehingga f(x) = x² + k punya akar mod p dalam kerangka simbol Legendre dan hukum kuadrat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencirikan nilai k yang menghasilkan solusi pada prima tertentu dengan aturan (-k/p) = 1.</p>
  <h4>Poin bahasan</h4><p>Kaitan langsung k ∈ -QR_p; perbedaan perilaku ketika p ≡ 1 (mod 4) vs p ≡ 3 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>x² + k ≡ 0 (mod p) bersolusi ⇔ (-k/p) ∈ {0, 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar semua k ∈ {1,...,6} sehingga x² + k ≡ 0 (mod 7) bersolusi.</p>
  <h4>Contoh &amp; latihan</h4><p>k valid mod 7: [3, 5, 6]. Rujukan: Silverman, J. H. (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu prima tetap p.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri bab tambahan ini dengan kaitan kembali ke residu kuadratik dasar.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif sehingga menguji (k/p) alih-alih (-k/p).</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</li>
  <li>Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</li>
  <li>Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</li>
  <li>Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</li>
  <li>Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</li>
  <li>Legendre, A.-M. (1798). Essai sur la théorie des nombres. Duprat, Paris.</li>
  <li>Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</li>
  <li>Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</li>
  <li>Apostol, T. M. (1976). Introduction to Analytic Number Theory. Springer-Verlag.</li>
  <li>Silverman, J. H. (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</li>
  <li>Jones, G. A., &amp; Jones, J. M. (1998). Elementary Number Theory. Springer-Verlag.</li>
</ul>
