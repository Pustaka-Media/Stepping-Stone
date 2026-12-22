<h1>Kongruensi Kuadratis dan Bikuadratis</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> persamaan kuadratis modulo, reduksi diskriminan, algoritma akar kuadrat modulo prima (rumus tertutup, Atkin, Tonelli-Shanks, Cipolla), pengangkatan pangkat prima (Lemma Hensel dan Newton p-adik), perakitan modulus komposit melalui CRT, kaitan pemfaktoran sisa, serta kongruensi bikuadratis beserta kasus khususnya. Kriteria Euler dasar menjadi ranah Buku 15, pembuktian hukum resiprositas kuadratik dan simbol Legendre/Jacobi menjadi ranah Buku 17–18, sedangkan bentuk kuadrat sebagai persamaan Diophantine menjadi ranah Buku 21–22.</p>

<details>
<summary><h2>Bab 1: Bentuk Baku Kongruensi Kuadratis dan Diskriminan Modular</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan bentuk umum ax² + bx + c ≡ 0 (mod m), syarat reduksi koefisien utama lewat FPB, serta transformasi melengkapi kuadrat ke bentuk murni y² ≡ d (mod m).</p>

  <details>
  <summary><h3>A. Struktur umum persamaan kuadratis modulo m</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.A ialah struktur umum persamaan kuadratis modulo m dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencirikan kongruensi kuadratis ax² + bx + c ≡ 0 (mod m) untuk sembarang modulus bulat positif m ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi derajat efektif saat gcd(a, m) &gt; 1; reduksi faktor persekutuan d = gcd(a, b, c, m) terhadap m/d; perbedaan himpunan solusi di ℤ/mℤ dibanding akar polinom real.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien a, b, c ∈ ℤ; modulus m ≥ 2; kelas residu x̄ ∈ ℤ/mℤ; derajat efektif deg_m(f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila d = gcd(a, b, c, m), bagi seluruh koefisien dan modulus dengan d. Setiap akar mod m/d terangkat menjadi tepat d akar berbeda mod m melalui x_0 + k(m/d).</p>
  <h4>Contoh &amp; latihan</h4><p>Tinjau 2x² + 5x + 1 ≡ 0 (mod 13): solusi tepat [8, 9]. Bandingkan dengan 6x² + 12x + 18 ≡ 0 (mod 24): d = 6 mereduksi ke x² + 2x + 3 ≡ 0 (mod 4) yang solusi mod 4-nya adalah []. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus akar bikuadratis maupun algoritma ekstraksi akar cepat seperti Tonelli-Shanks.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum melengkapi kuadrat di Bab 1.B dan reduksi pangkat prima di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembagian modulus dengan d saat memfaktorkan konstanta dari semua suku kongruensi.</p>
  </details>

  <details>
  <summary><h3>B. Teknik melengkapi kuadrat pada modulus ganjil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.B ialah teknik melengkapi kuadrat pada modulus ganjil dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah ax² + bx + c ≡ 0 (mod m) dengan gcd(2a, m) = 1 menjadi bentuk kuadrat murni (2ax + b)² ≡ b² - 4ac (mod m).</p>
  <h4>Poin bahasan</h4><p>Invers modular dari 2a saat gcd(2a, m) = 1; kesetaraan bijektif antara himpunan akar x dan akar y = 2ax + b; sifat diskriminan Δ = b² - 4ac modulo m.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ = b² - 4ac; y ≡ 2ax + b (mod m); invers (2a)⁻¹ mod m sehingga x ≡ (y - b)(2a)⁻¹ (mod m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan kongruensi dengan 4a (terbalikkan mod m): 4a²x² + 4abx + 4ac ≡ 0, tulis (2ax + b)² ≡ Δ (mod m), pecahkan y² ≡ Δ (mod m), lalu pulihkan x = (y - b)(2a)⁻¹ mod m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3x² + 4x + 2 ≡ 0 (mod 17): Δ = 16 - 24 = -8 ≡ 9 (mod 17). Akar y² ≡ 9 adalah [3, 14]. Dengan 2a = 6 dan 6⁻¹ ≡ 3 (mod 17), diperoleh x ∈ [13, 14]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup kasus m genap di mana 2 tidak memiliki invers modulo m (dibahas di Bab 1.C).</p>
  <h4>Keterkaitan</h4><p>Menyediakan reduksi langsung menuju pemecahan y² ≡ Δ (mod p) pada Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan kongruensi dengan 4a tanpa memastikan gcd(4a, m) = 1 sehingga akar semu ikut masuk.</p>
  </details>

  <details>
  <summary><h3>C. Penanganan koefisien linear ganjil pada modulus genap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.C ialah penanganan koefisien linear ganjil pada modulus genap dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola kasus m = 2^e m&#x27; ketika pembagian oleh 2 tidak sah sehingga melengkapi kuadrat memerlukan modulus 4m.</p>
  <h4>Poin bahasan</h4><p>Alasan kegagalan invers 2 mod 2^e; peralihan ke (2ax + b)² ≡ Δ (mod 4m); pemisahan kelas akar sejati versus akar palsu akibat pelebaran modulus.</p>
  <h4>Definisi &amp; notasi</h4><p>m genap; modulus bantu 4m; syarat saring kembali ax² + bx + c ≡ 0 (mod m) setelah memperoleh x mod 4m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan seluruh kongruensi dengan 4a (untuk a ganjil), bentuk y² ≡ Δ (mod 4m) dengan paritas y sesuai b mod 2, hitung x = (y - b)/(2a) lalu reduksi dan uji langsung di mod m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² + 3x + 2 ≡ 0 (mod 11) tak perlu pelebaran (akar [9, 10]). Untuk x² + 3x + 2 ≡ 0 (mod 8), faktor (x+1)(x+2)≡0 memberi akar [6, 7]; cek via (2x+3)² ≡ 1 (mod 32) menghasilkan kandidat yang wajib disaring mod 8. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap struktur akar mod 2^k ditunda ke Bab 4.C–4.D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1.B agar reduksi diskriminan berlaku untuk seluruh modulus bulat positif.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat paritas y ≡ b (mod 2) saat memecahkan (2ax + b)² ≡ Δ (mod 4m).</p>
  </details>

  <details>
  <summary><h3>D. Invarian diskriminan di bawah transformasi afin modular</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.D ialah invarian diskriminan di bawah transformasi afin modular dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bagaimana substitusi x ≡ u t + v (mod m) mengubah koefisien dan mempertahankan kelas diskriminan modulo m.</p>
  <h4>Poin bahasan</h4><p>Transformasi linier terbalikkan pada ℤ/mℤ; perkalian Δ oleh u²; invariansi status keterpecahan kuadratis saat gcd(u, m) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>g(t) = f(ut + v); diskriminan Δ_g ≡ u² Δ_f (mod m) dengan u ∈ (ℤ/mℤ)×.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan x = ut + v ke ax² + bx + c, kumpulkan koefisien t², t, dan konstanta, lalu hitung (b&#x27;)² - 4a&#x27;c&#x27; dan verifikasi kongruen u²(b² - 4ac) mod m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(x) = x² + 3x + 2 mod 11 (Δ = 1) dan x = 2t + 1: g(t) = 4t² + 10t + 6, Δ_g = 100 - 96 = 4 ≡ 2²·1 (mod 11). Akar g mod 11 adalah [4, 10], terpetakan oleh 2t+1 ke [9, 10]. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke aksi grup GL_2(ℤ) pada bentuk kuadrat biner (ranah Buku 21–22).</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang untuk menyederhanakan contoh uji dan soal cerita di Bab 13 serta Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai u yang tidak koprima dengan m sehingga pemetaan akar tidak lagi bijektif.</p>
  </details>

  <details>
  <summary><h3>E. Penyaringan awal akar ganda dan akar nol modulo m</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1.E ialah penyaringan awal akar ganda dan akar nol modulo m dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi secara cepat kondisi Δ ≡ 0 (mod p) atau c ≡ 0 (mod m) sebelum menjalankan algoritma ekstraksi akar.</p>
  <h4>Poin bahasan</h4><p>Hubungan Δ ≡ 0 (mod p) dengan akar berulang tunggal modulo prima; dekomposisi x(ax + b) ≡ 0 (mod m) untuk kasus tanpa suku konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar tunggal mod p bila p | Δ dan p ∤ 2a; kasus khusus c ≡ 0 (mod m) mereduksi ke dua kongruensi linear jika gcd(x, ax+b, m)=1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah m | c dan gcd(a, b, m) = 1; hitung Δ mod p untuk tiap faktor prima p | m. Jika Δ ≡ 0 (mod p), langsung tulis x ≡ -b(2a)⁻¹ (mod p) tanpa mencari akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Tinjau x² + 6x + 9 ≡ 0 (mod 13): Δ = 36 - 36 = 0 menghasilkan akar tunggal [10]. Sebaliknya x² + 6x + 9 ≡ 0 (mod 9) memiliki 3 akar ([0, 3, 6]) karena modulus bukan prima. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perilaku pengangkatan akar tunggal mod p ke mod p² (lihat Bab 5.B).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pemeriksaan awal sebelum masuk ke algoritma akar prima di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan hanya ada satu akar mod p^k semata-mata karena Δ ≡ 0 (mod p).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Akar Kuadrat Modulo Prima Berbentuk Khusus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas rumus tertutup akar kuadrat x² ≡ n (mod p) ketika p ≡ 3 (mod 4) dan p ≡ 5 (mod 8) beserta pembuktian langsungnya.</p>

  <details>
  <summary><h3>A. Rumus tertutup untuk prima p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.A ialah rumus tertutup untuk prima p ≡ 3 (mod 4) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan membuktikan rumus eksponensial r ≡ ±n^((p+1)/4) (mod p) bagi residu kuadratik n modulo p ≡ 3 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Eksponen bulat (p+1)/4; sifat Euler n^((p-1)/2) ≡ 1 (mod p) sebagai syarat cukup agar r² ≡ n; pasangan akar berlawanan r dan p - r.</p>
  <h4>Definisi &amp; notasi</h4><p>p prima, p = 4k + 3; r = n^(k+1) mod p; verifikasi r² = n^((p+1)/2) = n · n^((p-1)/2) ≡ n (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji apakah n^((p-1)/2) ≡ 1 (mod p). 2) Jika ya, hitung k = (p+1)/4. 3) Hitung r = n^k mod p dengan pemangkatan cepat biner. 4) Kembalikan pasangan {r, p - r}.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 19, n = 5: k = 5, r = 5^5 mod 19 = 9. Pasangan akar [9, 10] memenuhi 9² = 81 ≡ 5 (mod 19). Untuk p = 11, n = 3: akar [5, 6]. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi prima p ≡ 1 (mod 4) karena (p+1)/4 bukan bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kriteria Euler dari Buku 15 sebagai uji kelayakan awal sebelum menghitung r.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus n^((p+1)/4) tanpa memverifikasi terlebih dahulu bahwa n benar-benar residu kuadratik.</p>
  </details>

  <details>
  <summary><h3>B. Metode Atkin untuk prima p ≡ 5 (mod 8)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.B ialah metode atkin untuk prima p ≡ 5 (mod 8) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan x² ≡ n (mod p) dengan p = 8k + 5 menggunakan satu pemangkatan modular dan konstanta akar dari -1.</p>
  <h4>Poin bahasan</h4><p>Nilai n^((p-1)/4) yang hanya bisa bernilai ±1 mod p; faktor pengoreksi 2^((p-1)/4) ≡ ±√(-1) mod p ketika n^((p-1)/4) ≡ -1.</p>
  <h4>Definisi &amp; notasi</h4><p>p = 8k + 5; d = n^((p-1)/4) mod p. Jika d = 1, r = n^((p+3)/8) mod p; jika d = p - 1, r = 2n · (4n)^((p-5)/8) mod p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung c = (2n)^((p-5)/8) mod p dan i = 2nc² mod p (selalu memenuhi i² ≡ -1 mod p), lalu tetapkan r = nc(i - 1) mod p dan uji r² ≡ n (mod p).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 13 (k=1), n = 10: c = 20^1 mod 13 = 7; i = 20·49 mod 13 = 980 mod 13 = 5; r = 10·7·(5-1) mod 13 = 7. Cek: [6, 7]. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian karakter kuadratik 2 mod p tidak diturunkan penuh di sini (ranah Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan deterministik cepat sebelum algoritma iteratif Tonelli-Shanks di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih cabang tanda ketika n^((p-1)/4) ≡ -1 (mod p).</p>
  </details>

  <details>
  <summary><h3>C. Analisis kompleksitas pemangkatan modular biner</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.C ialah analisis kompleksitas pemangkatan modular biner dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur jumlah perkalian dan pengkuadratan modular pada rumus p ≡ 3 (mod 4) dan metode Atkin p ≡ 5 (mod 8).</p>
  <h4>Poin bahasan</h4><p>Representasi biner eksponen; metode square-and-multiply; biaya asimtotik O(log³ p) operasi bit dengan perkalian sekolah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah pengkuadratan ≤ ⌊log₂ e⌋; jumlah perkalian tambahan = bobot Hamming w_H(e) - 1; ruang memori O(log p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan eksponen ke biner, hitung total langkah S + M, lalu bandingkan dengan pencarian naif O(p) terhadap ukuran modulus p.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 1019 (≡ 3 mod 4), e = (p+1)/4 = 255 = (11111111)_2 membutuhkan 7 pengkuadratan dan 7 perkalian (14 operasi mod p), jauh di bawah 1018 uji langsung. Rujukan: Bach, E., &amp; Shallit, J. (1996). Algorithmic Number Theory, Vol. 1: Efficient Algorithms. MIT Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perkalian Karatsuba, FFT, maupun optimasi Montgomery untuk kriptografi skala besar.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membandingkan efisiensi metode tertutup dengan Tonelli-Shanks dan Cipolla di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap eksponensiasi modular berbiaya O(log p) tanpa menghitung biaya tiap perkalian bilangan O(log² p).</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi akar dengan karakter kuadratik di prima p ≡ 1 (mod 8)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.D ialah verifikasi akar dengan karakter kuadratik di prima p ≡ 1 (mod 8) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa prima p = 8k + 1 tidak memiliki rumus satu-pemangkatan universal yang sederhana dan membutuhkan pemecahan subgrup 2-Sylow.</p>
  <h4>Poin bahasan</h4><p>Struktur siklik (ℤ/pℤ)× berorde 2^S · Q dengan S ≥ 3; akar satuan primitif ke-2^S; hambatan memisahkan komponen orde 2^j.</p>
  <h4>Definisi &amp; notasi</h4><p>p - 1 = Q · 2^S, Q ganjil, S ≥ 3; elemen n^Q berada pada subgrup unik berorde membagi 2^(S-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan faktor 2 keluar dari p - 1, tentukan S = v₂(p - 1), dan periksa apakah n^Q ≡ 1 (mod p). Jika ya, langsung pakai r = n^((Q+1)/2) mod p; jika tidak, teruskan ke Tonelli-Shanks.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 17 (S=4, Q=1): n = 4 memberi 4^1 = 4 ≠ 1 sehingga tidak langsung selesai dengan n^((Q+1)/2). Akar sejatinya [2, 15]. Untuk p = 41 (S=3, Q=5), n = 5 memberi 5^5 mod 41 = 9. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Belum menguraikan langkah iteratif Tonelli-Shanks penuh (dibahas di Bab 3.A–3.C).</p>
  <h4>Keterkaitan</h4><p>Menmotivasi perancangan algoritma umum pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan r = n^((Q+1)/2) selalu benar untuk prima p ≡ 1 (mod 8) padahal hanya berlaku bila n^Q ≡ 1 (mod p).</p>
  </details>

  <details>
  <summary><h3>E. Pemanfaatan nilai p-1 dalam membangun pasangan solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2.E ialah pemanfaatan nilai p-1 dalam membangun pasangan solusi dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan simetri r dan p - r untuk menormalisasi keluaran akar kuadrat ke representasi terkecil [0, (p-1)/2].</p>
  <h4>Poin bahasan</h4><p>Involutif x ↦ -x mod p; perwakilan residu terkecil mutlak; pembagian dua kelas solusi kecuali n = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan akar {r, p - r} selalu memiliki tepat satu anggota di {1, ..., (p-1)/2} saat n ≢ 0 (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh r ∈ {1, ..., p-1}, ganti dengan min(r, p - r) untuk bentuk kanonis; nyatakan akar lainnya sebagai p - r.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 29, n = 4: akar adalah [2, 27], wakil kanonis = 2. Pada p = 17, n = 2: akar [6, 11], wakil kanonis = 6. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Pada modulus komposit jumlah akar dapat melampaui 2 (lihat Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penulisan jawaban pada seluruh latihan di Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya satu akar positif tanpa pasangan negatif modulo p pada soal himpunan solusi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Algoritma Tonelli-Shanks, Cipolla, dan Ekstraksi Akar Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan secara rinci algoritma Tonelli-Shanks (1891/1973) dan Cipolla (1903) untuk mengekstrak akar kuadrat modulo sembarang prima ganjil p, lengkap dengan invarian loop dan contoh iterasi.</p>

  <details>
  <summary><h3>A. Dekomposisi 2-adik dan inisialisasi Tonelli-Shanks</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.A ialah dekomposisi 2-adik dan inisialisasi tonelli-shanks dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan parameter Q, S, nonresidu kuadratik z, serta variabel loop M, c, t, dan R untuk prima ganjil p.</p>
  <h4>Poin bahasan</h4><p>Valuasi 2-adik S = v₂(p - 1); bilangan ganjil Q = (p-1)/2^S; peran nonresidu kuadratik z sebagai generator subgrup 2-Sylow lewat c = z^Q.</p>
  <h4>Definisi &amp; notasi</h4><p>p - 1 = Q · 2^S; z dengan z^((p-1)/2) ≡ -1 (mod p); M ← S, c ← z^Q, t ← n^Q, R ← n^((Q+1)/2) (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan faktor 2 dari p - 1, cari z terkecil yang memenuhi z^((p-1)/2) ≡ p - 1 (mod p), hitung c, t, R, lalu verifikasi invarian awal R² ≡ n · t (mod p).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 41, n = 5: Q = 5, S = 3, z = 3. Inisialisasi: c = 3^5 mod 41 = 38, t = 5^5 mod 41 = 9, R = 5^3 mod 41 = 2. Cek invarian: R² = 4 dan n·t = 45 ≡ 4 (mod 41). Rujukan: Shanks, D. (1973). Five number-theoretic algorithms. Proceedings of the Second Manitoba Conference on Numerical Mathematics, 51–70.</p>
  <h4>Batas Cakupan</h4><p>Metode pencarian z secara deterministik di bawah GRH hanya disinggung sebagai catatan kompleksitas.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2.D dengan loop iteratif utama pada Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil z = 2 pada prima p ≡ ±1 (mod 8) tanpa mengecek apakah 2 benar-benar nonresidu.</p>
  </details>

  <details>
  <summary><h3>B. Invarian loop dan bukti terminasi Tonelli-Shanks</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.B ialah invarian loop dan bukti terminasi tonelli-shanks dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa M berkurang secara ketat pada setiap iterasi loop Tonelli-Shanks dan keluaran R memenuhi R² ≡ n (mod p).</p>
  <h4>Poin bahasan</h4><p>Tiga invarian inti: c^(2^(M-1)) ≡ -1, t^(2^(M-1)) ≡ 1, dan R² ≡ t·n (mod p); orde multipel terkecil i dengan t^(2^i) ≡ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Cari i terkecil (0 &lt; i &lt; M) dengan t^(2^i) ≡ 1; b ← c^(2^(M-i-1)); perbarui M ← i, c ← b², t ← t·b², R ← R·b (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa t = 1; jika belum, hitung kuadrat berulang t^(2^i) sampai mencapai 1, terapkan pembaruan b, c, t, R, lalu ulangi hingga t = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Lanjutan p = 41, n = 5: jejak lengkap = p-1=5*2^3, z=3, awal M=3, c=38, t=9, R=2; i=2, b=38, c=9, t=40, R=35; i=1, b=9, c=40, t=1, R=28. Hasil akhir R = 28, cek R² mod 41 = 5. Rujukan: Tonelli, A. (1891). Bemerkung über die Auflösung quadratischer Congruenzen. Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, 344–346. Lihat pula Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Varian optimasi tabel Tonelli asli (1891) dan pra-komputasi Sutherland diringkas tanpa implementasi perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menjadi algoritma utama ekstraksi akar prima untuk mengangkat solusi di Bab 5 dan CRT di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menulis b = c^(2^(M-i)) alih-alih c^(2^(M-i-1)) sehingga orde t tidak turun.</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi ekstensi kuadratik pada algoritma Cipolla</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.C ialah konstruksi ekstensi kuadratik pada algoritma cipolla dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun gelanggang kuadratik F_p[√w] dengan w = a² - n nonresidu sebagai ruang komputasi algoritma Cipolla (1903).</p>
  <h4>Poin bahasan</h4><p>Elemen x + y√w ∈ F_(p²); aturan perkalian dan konjugasi Frobenius (a + √w)^p ≡ a - √w (mod p).</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih a ∈ F_p sehingga w = a² - n nonresidu kuadratik modulo p; ω = √w memenuhi ω² = w dan ω^p = -ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji w = (a² - n) dengan kriteria Euler hingga w^((p-1)/2) ≡ -1 (mod p), definisikan perkalian (u_0 + u_1 ω)(v_0 + v_1 ω) = (u_0 v_0 + u_1 v_1 w) + (u_0 v_1 + u_1 v_0) ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 13, n = 10: pilih a = 2 maka w = 4 - 10 = -6 ≡ 7 (mod 13). Uji 7^6 mod 13 = 12 (nonresidu), sehingga ω² = 7 mendefinisikan F_(13²). Rujukan: Cipolla, M. (1903). Un metodo per la risoluzione della congruenza di secondo grado. Rendiconto dell&#x27;Accademia delle Scienze Fisiche e Matematiche, Napoli, 9, 154–163.</p>
  <h4>Batas Cakupan</h4><p>Tidak memformalkan teori umum lapangan hingga F_(p^k) (ranah Buku 31–32).</p>
  <h4>Keterkaitan</h4><p>Menyediakan alternatif eksponensiasi tunggal terhadap iterasi Tonelli-Shanks di Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mereduksi bagian imajiner dan memeriksa apakah w benar-benar nonresidu sebelum eksponensiasi.</p>
  </details>

  <details>
  <summary><h3>D. Pemangkatan Frobenius dan pembuktian algoritma Cipolla</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.D ialah pemangkatan frobenius dan pembuktian algoritma cipolla dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa komponen riil dari (a + √(a² - n))^((p+1)/2) di F_(p²) adalah akar kuadrat n modulo p.</p>
  <h4>Poin bahasan</h4><p>Identitas (a + ω)^(p+1) = (a + ω)^p (a + ω) = (a - ω)(a + ω) = a² - w = n; jaminan komponen ω selalu bernilai nol.</p>
  <h4>Definisi &amp; notasi</h4><p>r = Re((a + ω)^((p+1)/2)) ∈ F_p; r² ≡ (a + ω)^(p+1) ≡ n (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan eksponensiasi biner pasangan (a, 1) berpangkat (p+1)/2 menggunakan aturan perkalian F_p[ω]; verifikasi komponen kedua bernilai 0 lalu cek r² ≡ n (mod p).</p>
  <h4>Contoh &amp; latihan</h4><p>Lanjutan p = 13, n = 10, a = 2, w = 7: hitung (2 + ω)^7 di F_(13²). Keluaran pasangan = (6, 0), sehingga r = 6 dan 13 - 6 = 7 (6² = 36 ≡ 10 mod 13). Rujukan: Cipolla, M. (1903). Un metodo per la risoluzione della congruenza di secondo grado. Rendiconto dell&#x27;Accademia delle Scienze Fisiche e Matematiche, Napoli, 9, 154–163.</p>
  <h4>Batas Cakupan</h4><p>Varian akar kubik atau pangkat lebih tinggi atas F_(p^k) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Langsung dibandingkan biayanya dengan Tonelli-Shanks pada Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung (a + ω)^((p-1)/2) bukannya (p+1)/2 sehingga lupa faktor (a + ω).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan kinerja Tonelli-Shanks versus Cipolla</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.E ialah perbandingan kinerja tonelli-shanks versus cipolla dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jumlah perkalian modular rata-rata dan kasus terburuk antara Tonelli-Shanks dan Cipolla bergantung pada S = v₂(p - 1).</p>
  <h4>Poin bahasan</h4><p>Sensitivitas Tonelli-Shanks terhadap S² dibanding biaya stabil Cipolla ≈ 6 log₂ p perkalian F_p; biaya pra-pencarian nonresidu.</p>
  <h4>Definisi &amp; notasi</h4><p>Tonelli-Shanks: O(log p + S²) operasi F_p rata-rata; Cipolla: O(log p) operasi F_p dengan konstanta lebih besar karena aritmetika pasangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai S = v₂(p - 1) dari modulus prima. Jika S kecil (mis. S ≤ 10), pilih Tonelli-Shanks; jika S besar (mis. S ≈ log p / 2), pilih Cipolla.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada prima NIST P-224 (p = 2^224 - 2^96 + 1), S = 96 sehingga S² = 9.216 membuat Tonelli-Shanks standar jauh lebih lambat dibanding Cipolla yang hanya membutuhkan sekitar 1.344 perkalian F_p. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup benchmark perangkat keras SIMD atau implementasi constant-time kriptografi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemilihan algoritma saat menghitung contoh skala menengah di Bab 13 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan satu algoritma selalu lebih cepat untuk semua bentuk prima tanpa melihat valuasi 2-adik S.</p>
  </details>

  <details>
  <summary><h3>F. Uji deterministik dan validasi otomatis akar prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3.F ialah uji deterministik dan validasi otomatis akar prima dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol pemeriksaan mandiri hasil akar modular agar bebas dari kesalahan aritmetika manusia maupun program.</p>
  <h4>Poin bahasan</h4><p>Uji residu ganda r² ≡ n (mod p), uji rentang 0 ≤ r &lt; p, uji simetri (p - r)² ≡ n (mod p), dan uji kasus degenerasi n ≡ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Validitas penuh ⇔ (r ∈ [0, p-1]) ∧ ((r² - n) mod p = 0) ∧ (jika n ≢ 0 maka r₁ + r₂ = p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah ekstraksi akar r, hitung r² - n, pastikan habis dibagi p, hitung pasangan p - r, dan kembalikan kasus kosong secara eksplisit jika n^((p-1)/2) ≡ -1 (mod p).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 17, n = 13: r = 8 memberi 8² - 13 = 51 = 3·17 (lulus), pasangan 17 - 8 = 9 memberi 81 - 13 = 68 = 4·17 (lulus). Bandingkan [8, 9]. Rujukan: Bach, E., &amp; Shallit, J. (1996). Algorithmic Number Theory, Vol. 1: Efficient Algorithms. MIT Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas verifikasi sertifikat keprimaan Pocklington atau ECPP.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sebagai gerbang kualitas sebelum melangkah ke pangkat prima Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan kasus khusus n ≡ 0 (mod p) sehingga program mengembalikan dua akar 0 dan p.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Banyak Solusi dan Kongruensi Kuadratis Modulo Pangkat Prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan aturan pasti mengenai keterpecahan dan cacah solusi x² ≡ a (mod p^k) untuk prima ganjil p maupun p = 2.</p>

  <details>
  <summary><h3>A. Keterpecahan x² ≡ a (mod p^k) untuk prima ganjil dan gcd(a, p) = 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.A ialah keterpecahan x² ≡ a (mod p^k) untuk prima ganjil dan gcd(a, p) = 1 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika p ganjil dan p ∤ a, maka x² ≡ a (mod p^k) selalu memiliki tepat 2 solusi bila x² ≡ a (mod p) terpecahkan, dan 0 bila tidak.</p>
  <h4>Poin bahasan</h4><p>Konservasi jumlah akar saat modulus naik dari p ke p^k; sifat tidak berubahnya turunan f&#x27;(r) = 2r ≢ 0 (mod p).</p>
  <h4>Definisi &amp; notasi</h4><p>gcd(a, p) = 1, p ganjil: N(p^k) = N(p) ∈ {0, 2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup uji keterpecahan pada mod p menggunakan kriteria Euler. Jika terpecahkan dengan akar ±r_1, maka mod p^k juga memiliki tepat 2 akar yang kongruen ±r_1 mod p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada a = 4, p = 5: x² ≡ 4 (mod 5) punya 2 akar; x² ≡ 4 (mod 25) = [2, 23]; x² ≡ 4 (mod 125) = [2, 123]. Semuanya tepat 2 akar. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup kasus p | a (lihat Bab 4.B) maupun p = 2 (lihat Bab 4.C–4.D).</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema eksistensi bagi prosedur pengangkatan konstruktif Hensel pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah akar berlipat menjadi 2^k saat modulus dinaikkan dari p ke p^k.</p>
  </details>

  <details>
  <summary><h3>B. Kasus p membagi a pada x² ≡ a (mod p^k)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.B ialah kasus p membagi a pada x² ≡ a (mod p^k) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan kongruensi kuadratis pangkat prima ganjil ketika v_p(a) ≥ 1 dengan membedakan kasus v_p(a) ≥ k, genap, dan ganjil.</p>
  <h4>Poin bahasan</h4><p>Valuasi p-adik s = v_p(a); penulisan a = p^s b dengan p ∤ b; pembagian akar oleh p^(s/2) dan pengulangan kelas mod p^(k - s/2).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika s ≥ k: x ≡ 0 (mod p^⌈k/2⌉), banyak solusi = p^⌊k/2⌋. Jika s &lt; k dan s ganjil: 0 solusi. Jika s &lt; k genap: N = 2·p^(s/2) bila x² ≡ b (mod p) terpecahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung s = v_p(a). Apabila s ≥ k, tulis semua kelipatan p^⌈k/2⌉. Apabila s &lt; k ganjil, nyatakan tak bersolusi. Apabila s &lt; k genap, pecahkan y² ≡ a/p^s (mod p^(k-s)) lalu kalikan y dengan p^(s/2) dan tambah kelipatan p^(k - s/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Tinjau x² ≡ 0 (mod 25): s = 2 ≥ 2, solusi adalah kelipatan 5 yakni [0, 5, 10, 15, 20] (5 solusi). Untuk x² ≡ 18 (mod 27): s = 2 genap, b = 2 mod 3 nonresidu sehingga 0 solusi ([]). Untuk x² ≡ 9 (mod 27): s = 2, b = 1, solusi = [3, 6, 12, 15, 21, 24] (6 solusi). Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Kasus p = 2 dengan v_2(a) ≥ 1 dianalisis terpisah di Bab 4.D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi seluruh kasus p ganjil sebelum berpindah ke basis biner p = 2.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyatakan 0 solusi ketika p | a padahal masih mungkin memiliki banyak akar kelipatan p.</p>
  </details>

  <details>
  <summary><h3>C. Keterpecahan x² ≡ a (mod 2^k) untuk bilangan ganjil a</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.C ialah keterpecahan x² ≡ a (mod 2^k) untuk bilangan ganjil a dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan syarat perlu dan cukup a ≡ 1 (mod 8) bagi k ≥ 3 agar x² ≡ a (mod 2^k) memiliki solusi, serta menghitung cacahnya.</p>
  <h4>Poin bahasan</h4><p>Pola kuadrat ganjil: (2m + 1)² = 4m(m+1) + 1 ≡ 1 (mod 8); perubahan cacah solusi dari k = 1 (1), k = 2 (2), hingga k ≥ 3 (4).</p>
  <h4>Definisi &amp; notasi</h4><p>a ganjil: k=1 → 1 akar; k=2 → 2 akar jika a ≡ 1 (mod 4); k ≥ 3 → 4 akar jika a ≡ 1 (mod 8), 0 selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk a ganjil dan k ≥ 3, periksa a mod 8. Bila ≠ 1, hentikan (0 solusi). Bila = 1, cari satu akar r mod 2^k lalu tulis 4 akar lengkap: r, 2^k - r, 2^(k-1) - r, dan 2^(k-1) + r mod 2^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 17, k = 5 (mod 32): 17 ≡ 1 (mod 8) sehingga ada tepat 4 solusi, yaitu [7, 9, 23, 25]. Untuk a = 9, k = 4 (mod 16): solusi = [3, 5, 11, 13]. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konstruksi langkah demi langkah pengangkatan akar mod 2^k (dibahas di Bab 5.C).</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak untuk merakit solusi CRT pada modulus kelipatan 8 di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat a ≡ 1 (mod 4) untuk modulus 2^k dengan k ≥ 3 sehingga salah menganggap x² ≡ 5 (mod 8) bersolusi.</p>
  </details>

  <details>
  <summary><h3>D. Kasus bilangan genap a pada x² ≡ a (mod 2^k)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.D ialah kasus bilangan genap a pada x² ≡ a (mod 2^k) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan aturan keterpecahan dan jumlah akar x² ≡ a (mod 2^k) saat s = v_2(a) ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Reduksi a = 2^s b (b ganjil); pembagian kasus s ≥ k, s ganjil &lt; k, serta s genap &lt; k dengan subkasus k - s = 1, 2, dan ≥ 3.</p>
  <h4>Definisi &amp; notasi</h4><p>s ≥ k: 2^⌊k/2⌋ solusi. s &lt; k ganjil: 0 solusi. s &lt; k genap: N = 2^(s/2) · N_odd(b, 2^(k-s)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluarkan pangkat tertinggi 2^s dari a. Jika s &lt; k genap, pecahkan y² ≡ b (mod 2^(k-s)) memakai aturan Bab 4.C, lalu petakan x = 2^(s/2) y + j·2^(k - s/2) untuk 0 ≤ j &lt; 2^(s/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x² ≡ 4 (mod 32): s = 2, k - s = 3, b = 1 ≡ 1 (mod 8) → N = 2^1 · 4 = 8 solusi: [2, 6, 10, 14, 18, 22, 26, 30]. Untuk x² ≡ 12 (mod 32): s = 2, b = 3 ≢ 1 (mod 8) → 0 solusi ([]). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke persamaan polinomial derajat ≥ 3 modulo 2^k.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan tabel cacah akar di Bab 11 dan rumus perkalian CRT di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan subkasus k - s = 2 (hanya butuh b ≡ 1 mod 4) dari k - s ≥ 3 (butuh b ≡ 1 mod 8).</p>
  </details>

  <details>
  <summary><h3>E. Struktur grup kuadrat dan akar satuan modulo pangkat prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4.E ialah struktur grup kuadrat dan akar satuan modulo pangkat prima dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan banyaknya solusi x² ≡ a (mod p^k) dengan kernel homomorfisme kuadrat φ(x) = x² pada grup (ℤ/p^k ℤ)×.</p>
  <h4>Poin bahasan</h4><p>Homomorfisme φ: G → G, x ↦ x²; ker(φ) = {x : x² ≡ 1}; isomorfisme (ℤ/2^k ℤ)× ≅ C_2 × C_(2^(k-2)) untuk k ≥ 3.</p>
  <h4>Definisi &amp; notasi</h4><p>|ker(φ)| = 2 untuk p ganjil; |ker(φ)| = 1 (k=1), 2 (k=2), 4 (k ≥ 3) untuk p = 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan indeks subgrup kuadrat [G : G²] = |ker(φ)| untuk mengetahui proporsi unit yang merupakan residu kuadratik modulo p^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada G = (ℤ/16ℤ)× (orde 8), ker(φ) = [1, 7, 9, 15] berorde 4 sehingga hanya 8/4 = 2 residu kuadratik unit yakni {1, 9}. Pada (ℤ/25ℤ)× (orde 20), ada tepat 10 residu kuadratik unit. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak membangun teori karakter Dirichlet ataupun grup Galois siklotomik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara konseptual mengapa akar satuan muncul berpasangan atau berempat saat menguraikan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (ℤ/2^k ℤ)× siklik untuk k ≥ 3 seperti halnya (ℤ/p^k ℤ)× pada prima ganjil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pengangkatan Solusi dengan Lemma Hensel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengoperasionalkan Lemma Hensel untuk mengangkat akar kongruensi kuadratis dari mod p^j ke mod p^(j+1) secara linear maupun kuadratik (Newton p-adik).</p>

  <details>
  <summary><h3>A. Penurunan Lemma Hensel untuk polinomial kuadratis f(x)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.A ialah penurunan lemma hensel untuk polinomial kuadratis f(x) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus ekspansi Taylor f(r + t p^j) ≡ f(r) + t p^j f&#x27;(r) (mod p^(j+1)) dan syarat tunggalkan nilai t.</p>
  <h4>Poin bahasan</h4><p>Turunan formal f&#x27;(x) = 2ax + b; pembagian kongruensi oleh p^j karena p^j | f(r); invers modular f&#x27;(r)⁻¹ mod p.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f(r) ≡ 0 (mod p^j) dan p ∤ f&#x27;(r), ada unik t ∈ {0,...,p-1} sehingga t ≡ -(f(r)/p^j) · (f&#x27;(r))⁻¹ (mod p) dan r&#x27; = r + t p^j memenuhi f(r&#x27;) ≡ 0 (mod p^(j+1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung f(r) dan bagi tepat dengan p^j. 2) Hitung f&#x27;(r) mod p dan cari inversnya. 3) Hitung t = -(f(r)/p^j) · f&#x27;(r)⁻¹ mod p. 4) Tetapkan r&#x27; = r + t p^j.</p>
  <h4>Contoh &amp; latihan</h4><p>Angkat akar r_1 = 3 dari x² - 2 ≡ 0 (mod 7) ke mod 49: f(3)=7, f(3)/7=1, f&#x27;(3)=6, 6⁻¹≡6 (mod 7), t ≡ -1·6 ≡ 1 (mod 7) → r_2 = 3 + 7 = 10. Cek: 10² = 100 ≡ 2 (mod 49); himpunan akar [10, 39]. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan versi Hensel multivariat maupun kekonvergenan ruang ultrametrik ℤ_p penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin hitung utama bagi latihan pangkat prima pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan f&#x27;(r) mod p^j yang salah atau lupa tanda negatif pada rumus t.</p>
  </details>

  <details>
  <summary><h3>B. Kasus singular p membagi f&#x27;(r) saat pengangkatan Hensel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.B ialah kasus singular p membagi f&#x27;(r) saat pengangkatan hensel dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan dua cabang ketika f(r) ≡ 0 (mod p^j) sekaligus p | f&#x27;(r): tidak terangkat sama sekali atau terangkat menjadi p solusi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan divisibilitas f(r) oleh p^(j+1); sifat bebas t pada f(r + t p^j) ≡ f(r) (mod p^(j+1)).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p^(j+1) ∤ f(r): 0 pengangkatan. Jika p^(j+1) | f(r): seluruh p kandidat r + t p^j (t = 0,...,p-1) menjadi solusi mod p^(j+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa f(r) mod p^(j+1). Jika sisa tak nol, hentikan cabang r. Jika nol, gandakan cabang menjadi p nilai baru r + t p^j dan lanjutkan ke pangkat berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f(x) = x² + 3x + 2 mod 9 (f&#x27;(x)=2x+3): mod 3 akarnya {1, 2}. Untuk r=1, f&#x27;(1)=5 (nonsingular) terangkat unik. Pada f(x) = x² - 2x + 1 = (x-1)² mod 9: r=1 memberi f&#x27;(1)=0 dan f(1)=0≡0 (mod 9), sehingga terangkat menjadi 3 akar [1, 4, 7]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Analisis umum cabang singuler berulang tingkat tinggi pada sembarang polinomial berderajat besar tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus diskriminan habis dibagi p yang mulai disinggung di Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pencarian secara keliru saat p | f&#x27;(r) tanpa memeriksa apakah p^(j+1) juga membagi f(r).</p>
  </details>

  <details>
  <summary><h3>C. Pengangkatan akar kuadrat modulo 2^k dari k = 3</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.C ialah pengangkatan akar kuadrat modulo 2^k dari k = 3 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan adaptasi khusus Lemma Hensel pada basis p = 2 ketika f&#x27;(r) = 2r selalu genap.</p>
  <h4>Poin bahasan</h4><p>Pembagian ekstra oleh faktor 2; hubungan f(r + t·2^(k-1)) ≡ f(r) + 2^k t r (mod 2^(k+1)) untuk r ganjil dan k ≥ 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan r² ≡ a (mod 2^k) dengan k ≥ 3 dan a ganjil: jika 2^(k+1) | (r² - a), ambil r&#x27; = r; selainnya ambil r&#x27; = r + 2^(k-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari r_3 = 1 mod 8 untuk a ≡ 1 (mod 8). Pada tiap kenaikan k → k+1, uji apakah (r_k² - a) habis dibagi 2^(k+1); jika tidak, tambahkan 2^(k-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x² ≡ 17 (mod 32): r_3 = 1 (1-17=-16, habis dibagi 16 → r_4 = 1). Uji mod 32: 1-17 = -16 tidak habis dibagi 32 → r_5 = 1 + 8 = 9. Keempat akar mod 32 adalah [7, 9, 23, 25]. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk a ganjil; untuk a genap faktorkan 2^s lebih dulu sesuai Bab 4.D.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4.C dengan algoritma pembangkitan solusi konkret untuk modulus kelipatan 2^k.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menginverskan f&#x27;(r) = 2r mod 2 padahal 2 tidak terbalikkan modulo 2.</p>
  </details>

  <details>
  <summary><h3>D. Iterasi Newton p-adik untuk lonjakan eksponen kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.D ialah iterasi newton p-adik untuk lonjakan eksponen kuadratik dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggandakan ketelitian p-adik dari mod p^k langsung ke mod p^(2k) menggunakan satu langkah iterasi Newton.</p>
  <h4>Poin bahasan</h4><p>Laju konvergensi kuadratik; bentuk iterasi r&#x27; ≡ (r + a · r⁻¹)/2 (mod p^(2k)) untuk p ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika r² ≡ a (mod p^k) dengan gcd(2r, p) = 1, maka r&#x27; = r - (r² - a)(2r)⁻¹ (mod p^(2k)) memenuhi (r&#x27;)² ≡ a (mod p^(2k)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung invers modular dari 2r modulo p^k (cukup mod p^k karena faktor r² - a sudah kelipatan p^k), substitusi ke rumus Newton, lalu reduksi mod p^(2k).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x² ≡ 2 (mod 7^4 = 2401) dari r = 10 mod 49: (100 - 2) = 98, 2r = 20 ≡ 20 (mod 49), 20⁻¹ mod 49 = 27. r&#x27; = (10 - 98·27) mod 2401 = 2166. Cek: 2. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penerapan bilangan p-adik untuk kurva eliptik atau algoritma Schoof.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan efisiensi pengangkatan dibandingkan langkah linear Bab 5.A untuk eksponen k besar.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan 2 secara langsung sebagai pembagian bulat sebelum memastikan hasil penjumlahan berparitas genap.</p>
  </details>

  <details>
  <summary><h3>E. Jejak pengangkatan bertingkat dan tabel kontrol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5.E ialah jejak pengangkatan bertingkat dan tabel kontrol dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format tabel verifikasi berurutan r_1, r_2, ..., r_k yang mencatat residu f(r_j)/p^j, invers f&#x27;(r_j)⁻¹, dan nilai t_j.</p>
  <h4>Poin bahasan</h4><p>Audit langkah demi langkah; deteksi dini kesalahan tanda; pengecekan konsistensi r_(j+1) ≡ r_j (mod p^j).</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom tabel: (j, r_j, f(r_j), f(r_j)/p^j, f&#x27;(r_j) mod p, t_j, r_(j+1) mod p^(j+1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi satu baris per kenaikan pangkat prima; setiap selesai baris, langsung uji (r_(j+1))² ≡ a (mod p^(j+1)) sebelum berlanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 2 (mod 343 = 7³): j=1 memberi r_1=3 → r_2=10 (mod 49); j=2 memberi (100-2)/49 = 2, f&#x27;(10)=20≡6 (mod 7), inv=6, t≡-2·6≡2 (mod 7) → r_3 = 10 + 98 = 108. Cek akar: [108, 235]. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan bukti formal konvergensi Newton p-adik.</p>
  <h4>Keterkaitan</h4><p>Menjadi templat kerja standar pada Bab 14 (Latihan pangkat prima).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai invers f&#x27;(r_1)⁻¹ yang lupa dihitung ulang jika cabang singuler mengubah r_j.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kongruensi Kuadratis Modulo Bilangan Komposit via CRT</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan solusi pangkat prima menggunakan Teorema Sisa Tiongkok (CRT) untuk memperoleh seluruh akar ax² + bx + c ≡ 0 (mod m).</p>

  <details>
  <summary><h3>A. Dekomposisi faktor prima modulus komposit m</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.A ialah dekomposisi faktor prima modulus komposit m dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah kongruensi ax² + bx + c ≡ 0 (mod m) menjadi sistem kongruensi saling koprima berdasarkan faktorisasi prima m = ∏ p_i^(e_i).</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi solusi sistem CRT dengan solusi mod m; perkalian kardinalitas himpunan akar N(m) = ∏ N(p_i^(e_i)).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika m = p_1^(e_1) ··· p_r^(e_r), maka f(x) ≡ 0 (mod m) ⇔ f(x) ≡ 0 (mod p_i^(e_i)) untuk semua i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan m ke pangkat prima, selesaikan tiap submasalah secara independen, lalu kalikan seluruh cacah akar untuk mengetahui berapa kombinasi CRT yang harus dibentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 1 (mod 105 = 3·5·7): tiap faktor punya 2 akar sehingga N(105) = 2·2·2 = 8 akar lengkap: [1, 29, 34, 41, 64, 71, 76, 104]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemfaktoran integer skala besar seperti GNFS (ranah Buku 04–05).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan hasil Bab 2–5 dengan teorema sisa dari rumpun sebelumnya (Buku 08–09).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan cacah solusi antar faktor prima alih-alih mengalikannya.</p>
  </details>

  <details>
  <summary><h3>B. Perakitan seluruh kombinasi solusi menggunakan CRT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.B ialah perakitan seluruh kombinasi solusi menggunakan crt dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung setiap akar unik mod m dari seluruh tupel (r_1, r_2, ..., r_r) hasil submasalah pangkat prima.</p>
  <h4>Poin bahasan</h4><p>Koefisien idempoten e_i = M_i · (M_i⁻¹ mod m_i) dengan M_i = m / m_i; rumus kombinasi linear x ≡ ∑ r_i e_i (mod m).</p>
  <h4>Definisi &amp; notasi</h4><p>x ≡ ∑_(i=1)^r r_i M_i y_i (mod m), di mana y_i ≡ M_i⁻¹ (mod m_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung vektor idempoten {e_i} sekali saja. Untuk setiap kombinasi tanda (±r_1, ±r_2, ...), evaluasi jumlah berbobot mod m dan urutkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 4 (mod 35 = 5·7): mod 5 → {2, 3}; mod 7 → {2, 5}. Idempoten: e_5 = 21, e_7 = 15. Empat kombinasi menghasilkan [2, 12, 23, 33]. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid bila seluruh m_i berpasangan koprima.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada kajian kasus Bab 18 dan aplikasi Rabin di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ulang invers modular untuk setiap kombinasi tanda alih-alih memanfaatkan idempoten CRT.</p>
  </details>

  <details>
  <summary><h3>C. Efek kegagalan satu faktor prima terhadap seluruh sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.C ialah efek kegagalan satu faktor prima terhadap seluruh sistem dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi secara dini kapan suatu kongruensi kuadratis komposit tidak memiliki solusi tanpa menyelesaikan faktor lainnya.</p>
  <h4>Poin bahasan</h4><p>Sifat perkalian N(m) = 0 jika terdapat minimal satu i dengan N(p_i^(e_i)) = 0; urutan uji dari faktor prima terkecil ke terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>∃ i : N(p_i^(e_i)) = 0 ⇒ N(m) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keterpecahan dimulai dari faktor 2^e lalu prima terkecil. Segera setelah satu faktor tidak memiliki akar, hentikan perhitungan seluruh faktor lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 5 (mod 77 = 7·11): mod 7 punya 0 solusi karena 5^3 mod 7 = 6 ≠ 1, sehingga langsung N(77) = 0 ([]) tanpa perlu menguji mod 11. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup heuristik probabilistik pencarian faktor prima.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerja sia-sia sebelum melakukan pengangkatan Hensel di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Tetap menghitung solusi mod p besar padahal faktor 2³ sudah menggagalkan syarat a ≡ 1 (mod 8).</p>
  </details>

  <details>
  <summary><h3>D. Simetri negatif akar komposit untuk memangkas separuh pekerjaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.D ialah simetri negatif akar komposit untuk memangkas separuh pekerjaan dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pasangan (r, m - r) untuk menurunkan setengah biaya rekonstruksi CRT pada kasus m = p₁ p₂ atau lebih.</p>
  <h4>Poin bahasan</h4><p>Sifat jika r adalah akar x² ≡ a (mod m), maka m - r juga akar; pengelompokan kombinasi berlawanan tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk m = p₁ p₂ dengan N(p₁)=N(p₂)=2, cukup hitung CRT untuk (+r₁, +r₂) → x₁ dan (+r₁, -r₂) → x₂; dua akar lainnya adalah m - x₁ dan m - x₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan tanda positif pada faktor pertama r₁, kombinasikan seluruh pilihan tanda pada faktor sisanya, lalu lengkapi setiap hasil x dengan m - x.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 16 (mod 77 = 7·11): mod 7 → {±3}, mod 11 → {±4}. Tetapkan 3 mod 7: pasangan (3, 4) → 59, pasangan (3, 7) → 73. Lengkapi negatifnya: 18 dan 4. Himpunan lengkap: [4, 18, 59, 73]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Untuk kasus a ≡ 0 (mod p_i) perhatikan bahwa r_i dan -r_i bisa sama sehingga duplikat harus dihapus.</p>
  <h4>Keterkaitan</h4><p>Mempercepat perhitungan manual pada soal latihan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghapus nilai x yang sebenarnya unik saat membentuk himpunan pasangan untuk modulus dengan 2^e.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung jumlah akar untuk modulus campuran genap dan ganjil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6.E ialah menghitung jumlah akar untuk modulus campuran genap dan ganjil dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan aturan N(2^e) dari Bab 4.C–4.D dengan faktor prima ganjil untuk menghitung total akar pada modulus seperti 24, 40, dan 120.</p>
  <h4>Poin bahasan</h4><p>Perkalian independen antara faktor biner dan ganjil; ledakan jumlah akar saat e ≥ 3 dan banyak prima ganjil berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk m = 2^e ∏ p_i^(e_i) dengan gcd(a, m) = 1: N(m) = N(2^e) · 2^r jika seluruh syarat keterpecahan terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan faktor 2^e, cek N(2^e) ∈ {0, 1, 2, 4}, lalu kalikan dengan 2^r dari faktor prima ganjil yang terpecahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 1 (mod 24 = 8·3): N(8)=4, N(3)=2 → N(24) = 8 akar ([1, 5, 7, 11, 13, 17, 19, 23]). Pada x² ≡ 1 (mod 40 = 8·5): N(40) = 8 akar ([1, 9, 11, 19, 21, 29, 31, 39]). Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke persamaan kubik atau kongruensi multivariat.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan langsung pembuatan tabel kasus Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan x² ≡ 1 (mod 2^e p) hanya memiliki 4 akar untuk e ≥ 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pemfaktoran Sisa dan Kaitan Kongruensi Kuadratis dengan Faktorisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana dua pasang akar tak trivial x² ≡ y² (mod m) menghasilkan faktor sejati dari bilangan komposit m, menjadi prinsip dasar metode Fermat, Dixon, dan Rabin.</p>

  <details>
  <summary><h3>A. Prinsip dasar gcd(x - y, m) untuk menemukan faktor sejati</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.A ialah prinsip dasar gcd(x - y, m) untuk menemukan faktor sejati dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika x² ≡ y² (mod m) dan x ≢ ±y (mod m), maka gcd(x - y, m) selalu merupakan faktor sejati dari m.</p>
  <h4>Poin bahasan</h4><p>Keterbagian m | (x - y)(x + y) tanpa membagi salah satu faktor secara penuh; kegunaan selisih kuadrat dalam faktorisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>1 &lt; gcd(x - y, m) &lt; m ketika x² ≡ y² (mod m) dan x ≢ ±y (mod m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan dua akar berbeda x, y dari kuadrat yang sama mod m, uji apakah x + y ≡ 0 atau x - y ≡ 0 (mod m). Jika tidak, jalankan algoritma Euklides pada (x - y, m).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 1 (mod 15), akar adalah [1, 4, 11, 14]. Pasangan tak trivial (1, 4): gcd(4 - 1, 15) = 3 dan gcd(4 + 1, 15) = 5. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi sieve kuadratik penuh maupun GNFS.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 tentang 4 akar mod pq dengan topik keamanan kriptosistem Rabin.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap pasangan akar berbeda dari x² ≡ a (mod m) pasti memfaktorkan m (pasangan x, m-x bersifat trivial).</p>
  </details>

  <details>
  <summary><h3>B. Metode pemfaktoran selisih kuadrat Fermat sebagai kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.B ialah metode pemfaktoran selisih kuadrat fermat sebagai kongruensi dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan ulang algoritma Fermat m = a² - b² sebagai pencarian nilai a ≥ ⌈√m⌉ sehingga a² - m adalah kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><p>Keunggulan ketika dua faktor p, q berdekatan; batasan pencarian dan filter residu kuadratik modulo kecil untuk mempercepat uji.</p>
  <h4>Definisi &amp; notasi</h4><p>m = pq = ((p+q)/2)² - ((p-q)/2)² = a² - b²; p = a - b, q = a + b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai a = ⌈√m⌉, hitung t = a² - m, periksa apakah t kuadrat sempurna; jika tidak, naikkan a satu per satu (dengan saringan mod 20 atau mod 16).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 5959: ⌈√5959⌉ = 78. a=78: 6084-5959=125 (bukan). a=79: 6241-5959=282. a=80: 6400-5959=441=21². Maka 5959 = (80-21)(80+21) = 59 × 101 (5959). Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak efektif bila p dan q memiliki perbandingan rasio yang sangat jauh.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh langsung penggabungan pemecahan kuadratis dengan saringan residu.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ⌊√m⌋ bukannya ⌈√m⌉ sehingga menghasilkan nilai a² - m negatif.</p>
  </details>

  <details>
  <summary><h3>C. Ekuivalensi ekstraksi akar kuadrat dan faktorisasi bilangan semiprima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.C ialah ekuivalensi ekstraksi akar kuadrat dan faktorisasi bilangan semiprima dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara algoritmik mengapa kemampuan mengekstrak akar kuadrat mod n = pq secara acak langsung berujung pada faktorisasi n.</p>
  <h4>Poin bahasan</h4><p>Peluang tepat 1/2 bahwa akar acak r tidak kongruen ±x (mod n); reduksi polinomial dari akar kuadrat ke faktorisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk y = x² mod n acak: P(gcd(r - x, n) ∈ {p, q}) = 1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih x acak di (ℤ/nℤ)×, hitung y = x² mod n, berikan y ke mesin akar kuadrat untuk mendapat r, lalu hitung gcd(r - x, n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 77, pilih x = 4 → y = 16. Mesin akar mengembalikan salah satu dari [4, 18, 59, 73]. Jika r = 18: gcd(18-4, 77) = 7 (faktor sejati); jika r = 59: gcd(59-4, 77) = 11 (faktor sejati). Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup serangan chosen-ciphertext maupun padding skema tanda tangan Rabin modern.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori murni kongruensi kuadratis dengan dasar keamanan kriptografi kunci publik.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan satu pemanggilan oracle selalu cukup tanpa menjelaskan sifat peluang 1/2 per percobaan independen.</p>
  </details>

  <details>
  <summary><h3>D. Pemfaktoran polinom kuadratis modulo komposit melalui pemisahan akar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.D ialah pemfaktoran polinom kuadratis modulo komposit melalui pemisahan akar dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pemisahan faktor (x - r₁)(x - r₂) ≡ 0 (mod m) untuk memecah persamaan kuadratis umum yang tidak murni.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara banyaknya akar kuadratis dan banyaknya faktorisasi linier berbeda di ℤ/mℤ[x]; kegagalan sifat daerah integral.</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) = x² + bx + c ≡ 0 (mod pq) dapat memiliki 4 akar akibat empat pasangan pemfaktoran linier berbeda di ℤ/pqℤ[x].</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan f mod p dan mod q masing-masing menjadi dua faktor linier, lalu gabungkan kedua pasangan faktor dengan CRT untuk mendapatkan dua dekomposisi berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f(x) = x² - 2x - 3 mod 15: mod 3 → {0, 2}; mod 5 → {3, 4}. Keempat akar mod 15 adalah [3, 8, 9, 14] (sesuai (x-3)(x-14) dan (x-8)(x-9) mod 15). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan cincin polinomial atas cincin komposit umum berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep selisih kuadrat Bab 7.A ke polinom kuadratis non-murni.</p>
  <h4>Kesalahan umum</h4><p>Mengira teorema batas jumlah akar Lagrange berlaku untuk modulus komposit.</p>
  </details>

  <details>
  <summary><h3>E. Filter residu modulo kecil untuk mempercepat uji kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7.E ialah filter residu modulo kecil untuk mempercepat uji kuadrat sempurna dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel saringan cepat modulo 8, 9, 16, dan 25 guna menyingkirkan kandidat bukan kuadrat tanpa operasi akar riil.</p>
  <h4>Poin bahasan</h4><p>Kepastian bahwa kuadrat sempurna bulat harus masuk himpunan residu kuadratik pada setiap modulus m; pengurangan kandidat secara multiplikatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu kuadrat: mod 16 ∈ {0, 1, 4, 9}; mod 9 ∈ {0, 1, 4, 7}; mod 25 ∈ {0, 1, 4, 6, 9, 11, 14, 16, 19, 21, 24}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung t mod 16 dan t mod 9; jika salah satu tidak berada dalam himpunan residu, langsung tolak t sebagai bukan kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji t = 282 pada pemfaktoran 5959: 282 mod 16 = 10 ∉ {0, 1, 4, 9}, sehingga langsung gugur tanpa perlu mengambil √282. Rujukan: Bach, E., &amp; Shallit, J. (1996). Algorithmic Number Theory, Vol. 1: Efficient Algorithms. MIT Press.</p>
  <h4>Batas Cakupan</h4><p>Lolos saringan modulo kecil hanya syarat perlu, bukan syarat cukup.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kecepatan kerja algoritma Fermat Bab 7.B dan latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira t yang lolos saringan mod 16 dan mod 9 otomatis merupakan kuadrat sempurna.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pengantar Kongruensi Bikuadratis x⁴ ≡ a (mod m)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan pangkat empat murni x⁴ ≡ a (mod p), mereduksinya menjadi dua tahap kuadratis berurutan, dan menurunkan kriteria eksistensi serta cacah solusi.</p>

  <details>
  <summary><h3>A. Reduksi berjenjang kongruensi bikuadratis ke dua tahap kuadratis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.A ialah reduksi berjenjang kongruensi bikuadratis ke dua tahap kuadratis dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah x⁴ ≡ a (mod p) menjadi sistem dua tingkat y² ≡ a (mod p) dan x² ≡ y (mod p).</p>
  <h4>Poin bahasan</h4><p>Substitusi y = x²; syarat agar solusi y juga menjadi residu kuadratik modulo p; pohon pencabangan akar 1 → 2 → 4.</p>
  <h4>Definisi &amp; notasi</h4><p>x⁴ ≡ a (mod p) ⇔ ∃ y : (y² ≡ a (mod p)) ∧ (x² ≡ y (mod p)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pecahkan y² ≡ a (mod p) untuk mendapat {y₁, -y₁}. 2) Untuk tiap y_i, uji dan pecahkan x² ≡ y_i (mod p). 3) Gabungkan seluruh x yang valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x⁴ ≡ 4 (mod 17): tahap 1 memberi y² ≡ 4 → y ∈ {2, 15}. Tahap 2: x² ≡ 2 → [6, 11]; x² ≡ 15 → [7, 10]. Gabungan akar bikuadratis = [6, 7, 10, 11]. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persamaan kuartik umum dengan suku x³, x², dan x (melainkan bentuk murni/bikuadratis).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami dari algoritma akar kuadrat Bab 2–3 menuju pangkat empat.</p>
  <h4>Kesalahan umum</h4><p>Berhenti setelah menemukan y² ≡ a tanpa memeriksa kembali apakah kedua nilai y tersebut juga residu kuadratik.</p>
  </details>

  <details>
  <summary><h3>B. Kriteria Euler tergeneralisasi untuk residu bikuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.B ialah kriteria euler tergeneralisasi untuk residu bikuadratik dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa untuk p ≡ 1 (mod 4) dan p ∤ a, x⁴ ≡ a (mod p) bersolusi tepat bila a^((p-1)/4) ≡ 1 (mod p).</p>
  <h4>Poin bahasan</h4><p>Grup siklik (ℤ/pℤ)×; faktorisasi p - 1 yang terbagi 4; indeks subgrup pangkat empat sama dengan gcd(4, p-1) = 4.</p>
  <h4>Definisi &amp; notasi</h4><p>p ≡ 1 (mod 4), p ∤ a: x⁴ ≡ a (mod p) punya 4 solusi ⇔ a^((p-1)/4) ≡ 1 (mod p); jika tidak, 0 solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung e = (p - 1)/4 lalu evaluasi a^e mod p. Jika bernilai 1, dijamin tepat 4 solusi berbeda modulo p; bila bernilai selain 1 (yaitu -1 atau ±i mod p), nyatakan 0 solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17, e = 4: untuk a = 13, 13^4 mod 17 = 1 sehingga ada 4 akar [3, 5, 12, 14]. Untuk a = 2, 2^4 mod 17 = 16 ≠ 1 sehingga 0 akar ([]). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini hanya berlaku untuk p ≡ 1 (mod 4); untuk p ≡ 3 (mod 4) gunakan Bab 8.C.</p>
  <h4>Keterkaitan</h4><p>Merupakan perluasan langsung uji keterpecahan akar kuadrat sebelum membahas hukum resiprositas kuartik di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menguji a^((p-1)/2) ≡ 1 (mod p) lalu menyimpulkan x⁴ ≡ a pasti bersolusi (padahal itu hanya syarat perlu).</p>
  </details>

  <details>
  <summary><h3>C. Kongruensi bikuadratis modulo prima p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.C ialah kongruensi bikuadratis modulo prima p ≡ 3 (mod 4) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bila p ≡ 3 (mod 4), maka sifat residu kuadratik dan residu bikuadratik sepenuhnya ekuivalen.</p>
  <h4>Poin bahasan</h4><p>gcd(4, p - 1) = 2 saat p ≡ 3 (mod 4); alasan mengapa -y pasti nonresidu kuadratik jika y residu kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>p ≡ 3 (mod 4), p ∤ a: N_4(a, p) = N_2(a, p) ∈ {0, 2}. Jika a^((p-1)/2) ≡ 1 (mod p), maka satu akar kuadrat y memenuhi y^((p-1)/2) ≡ 1 dan -y tidak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji residu kuadratik a mod p. Jika lolos, hitung satu nilai y = a^((p+1)/4) mod p; ganti tanda ke -y bila perlu agar y^((p-1)/2) ≡ 1, lalu hitung x = ±y^((p+1)/4) mod p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 11, a = 4: y² ≡ 4 memberi {2, 9}. Uji residu: 2^5 mod 11 = 10 (nonresidu), 9^5 mod 11 = 1 (residu). Maka x² ≡ 9 memberi [3, 8]. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Belum mengulas pengangkatan bikuadratis ke pangkat prima p^k (dibahas di Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perbedaan mencolok antara prima 4k+1 (4 akar) dan 4k+3 (2 akar).</p>
  <h4>Kesalahan umum</h4><p>Mencari 4 solusi pada prima p ≡ 3 (mod 4) padahal maksimal hanya mungkin 2 solusi.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk bikuadratis ax⁴ + bx² + c ≡ 0 (mod p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.D ialah bentuk bikuadratis ax⁴ + bx² + c ≡ 0 (mod p) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan bikuadratis lengkap melalui substitusi y = x² dan penggabungan akar kuadrat dari kedua nilai y yang sah.</p>
  <h4>Poin bahasan</h4><p>Diskriminan Δ = b² - 4ac untuk persamaan kuadratis terhadap y; potensi total solusi 0, 2, 4, atau hingga 8 untuk p yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi y = x² → ay² + by + c ≡ 0 (mod p); total akar x = jumlah solusi x² ≡ y_1 dan x² ≡ y_2 (hapus duplikat bila y_1 ≡ y_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan kuadratis dalam y terlebih dahulu. Untuk setiap akar y_i yang diperoleh, uji keterpecahan x² ≡ y_i (mod p) lalu gabungkan himpunan solusi x.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x⁴ - 5x² + 4 ≡ 0 (mod 17): (y-1)(y-4)≡0 memberi y ∈ {1, 4}. x² ≡ 1 → {1, 16}; x² ≡ 4 → {2, 15}. Total 4 akar; cek x⁴-5x²+4 mod 17: [1, 2, 15, 16]. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Kasus p = 2 atau modulus komposit diselesaikan lewat CRT setelah analisis pangkat prima.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung metode Bab 1.B pada derajat empat.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggabungkan solusi unik ketika salah satu nilai y bernilai 0 (menghasilkan akar tunggal x = 0).</p>
  </details>

  <details>
  <summary><h3>E. Akar satuan orde empat modulo prima p ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.E ialah akar satuan orde empat modulo prima p ≡ 1 (mod 4) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keempat akar x⁴ ≡ 1 (mod p) menggunakan satu elemen i dengan i² ≡ -1 (mod p).</p>
  <h4>Poin bahasan</h4><p>Subgrup siklik {1, -1, i, -i} dalam (ℤ/pℤ)×; cara cepat memperoleh i = g^((p-1)/4) mod p atau dari residu nonkuadratik z^((p-1)/4).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika z nonresidu kuadratik mod p (p ≡ 1 mod 4), maka i ≡ z^((p-1)/4) (mod p) memenuhi i² ≡ -1 (mod p) dan x⁴ ≡ 1 memiliki akar {1, i, -1, -i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Temukan nonresidu kuadratik z terkecil, hitung i = z^((p-1)/4) mod p, lalu verifikasi i² + 1 ≡ 0 (mod p).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 13: z = 2 (nonresidu), i = 2^3 mod 13 = 8. Akar x⁴ ≡ 1 (mod 13) adalah [1, 5, 8, 12]. Untuk p = 29: akar = [1, 12, 17, 28]. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi bilangan bulat Gaussian ℤ[i] secara penuh dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan dasar bagi pengenalan karakter kuartik dan kasus khusus Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengambil z = 2 tanpa menguji apakah 2 benar-benar nonresidu pada p = 17 (2 residu mod 17!).</p>
  </details>

  <details>
  <summary><h3>F. Distribusi cacah solusi bikuadratis pada himpunan residu penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8.F ialah distribusi cacah solusi bikuadratis pada himpunan residu penuh dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan proporsi nilai a ∈ {1, ..., p-1} yang menghasilkan 0, 2, atau 4 solusi bagi x⁴ ≡ a (mod p).</p>
  <h4>Poin bahasan</h4><p>Perhitungan eksak (p-1)/4 residu kuartik pada p ≡ 1 (mod 4) dan (p-1)/2 pada p ≡ 3 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>∑_(a=1)^(p-1) N_4(a, p) = p - 1 untuk setiap prima ganjil p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun peta frekuensi pangkat empat untuk prima kecil, verifikasi jumlah total kemunculan seluruh akar tepat sama dengan p - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17: ada 4 nilai a yang punya 4 akar (total 16), dan 12 nilai a yang punya 0 akar. Cek jumlah: 4 nilai bersolusi. Rujukan: Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</p>
  <h4>Batas Cakupan</h4><p>Distribusi pada modulus komposit dibahas ringkas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan gambaran statistik yang akan diperdalam di Bab 10 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira setengah elemen (ℤ/pℤ)× adalah residu bikuadratik pada prima p ≡ 1 (mod 4), padahal hanya seperempatnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bikuadratis Modulo Prima Khusus, Bilangan Bulat Gaussian, dan Pangkat Prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kasus bikuadratis pada prima p ≡ 1 (mod 8) vs 5 (mod 8), kriteria bikuadratis 2 modulo p (Gauss), serta pengangkatan bikuadratis ke pangkat prima p^k.</p>

  <details>
  <summary><h3>A. Rumus tertutup x⁴ ≡ a (mod p) pada prima p ≡ 5 (mod 8)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.A ialah rumus tertutup x⁴ ≡ a (mod p) pada prima p ≡ 5 (mod 8) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan kongruensi bikuadratis tanpa iterasi untuk prima p = 8k + 5 dengan memanfaatkan akar satuan orde 4.</p>
  <h4>Poin bahasan</h4><p>Fakta bahwa (p-1)/4 ganjil ketika p ≡ 5 (mod 8); rumus eksponensial satu tahap atau perkalian oleh akar dari -1.</p>
  <h4>Definisi &amp; notasi</h4><p>p = 8k + 5, a^((p-1)/4) ≡ 1 (mod p): tentukan r = a^((p+3)/8) mod p; salah satu dari r atau r·i memenuhi r⁴ ≡ a (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi a^((p-1)/4) ≡ 1 (mod p). Hitung r = a^((p+3)/8) mod p dan uji r⁴ mod p; jika bernilai -a mod p, kalikan r dengan i = 2^((p-1)/4) mod p.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 13, a = 1: r = 1. Untuk p = 29 (k=3), a = 16: 16^7 mod 29 = 1. Akar x⁴ ≡ 16 (mod 29) adalah [2, 5, 24, 27]. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi prima p ≡ 1 (mod 8) yang membutuhkan ekstraksi akar dua tahap atau ekstensi.</p>
  <h4>Keterkaitan</h4><p>Meneruskan metode tertutup Bab 2.B ke derajat empat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai (p+3)/8 pada prima p ≡ 1 (mod 8) di mana nilai tersebut bukan bilangan bulat.</p>
  </details>

  <details>
  <summary><h3>B. Karakter bikuadratik 2 modulo prima p ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.B ialah karakter bikuadratik 2 modulo prima p ≡ 1 (mod 4) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan dan menerapkan kriteria Gauss: 2 adalah residu bikuadratik mod p = x² + y² (p ≡ 1 mod 4, x ganjil, y genap) tepat bila 8 | y.</p>
  <h4>Poin bahasan</h4><p>Representasi tunggal p = x² + y² (Fermat); keterkaitan y mod 8 dengan p = 1 + 8k dan residu pangkat empat dari 2.</p>
  <h4>Definisi &amp; notasi</h4><p>p ≡ 1 (mod 4) ditulis p = x² + 4b²: 2 residu bikuadratik mod p ⇔ b genap (y ≡ 0 mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis p = x² + y² dengan x ganjil dan y genap; periksa apakah y habis dibagi 8. Cocokkan dengan uji langsung 2^((p-1)/4) mod p.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 17 = 1² + 4²: y = 4 tidak habis dibagi 8 → 2 bukan residu kuartik ([]). Untuk p = 73 = 3² + 8²: y = 8 habis dibagi 8 → 2^18 mod 73 = 1 (residu kuartik!). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap menggunakan bilangan bulat Gaussian ℤ[i] diringkas sebagai rujukan menuju Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh klasik hubungan antara kongruensi bikuadratis dan bentuk kuadrat x² + y².</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi x dan y dalam uji habis bagi 8 pada dekomposisi p = x² + y².</p>
  </details>

  <details>
  <summary><h3>C. Pengangkatan akar bikuadratis ke mod p^k (p ganjil)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.C ialah pengangkatan akar bikuadratis ke mod p^k (p ganjil) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Lemma Hensel dengan turunan f&#x27;(r) = 4r³ untuk mengangkat solusi x⁴ ≡ a (mod p) ke mod p^k.</p>
  <h4>Poin bahasan</h4><p>Keadaan nonsingular saat p ganjil dan p ∤ a karena f&#x27;(r) = 4r³ ≢ 0 (mod p); kekekalan jumlah akar N_4(a, p^k) = N_4(a, p).</p>
  <h4>Definisi &amp; notasi</h4><p>r&#x27; = r + t p^j dengan t ≡ -((r⁴ - a)/p^j) · (4r³)⁻¹ (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari akar r_1 mod p (Bab 8). Di tiap langkah, hitung f(r_j)/p^j, invers dari 4r_j³ mod p, lalu perbarui r_(j+1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x⁴ ≡ 1 (mod 25): dari r_1 = 2 mod 5, (16-1)/5 = 3, f&#x27;(2)=32≡2 (mod 5), inv=3, t≡-3·3≡1 (mod 5) → r_2 = 7. Cek seluruh akar mod 25: [1, 7, 18, 24]. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Kasus p | a memerlukan analisis valuasi v_p(a) mod 4 yang hanya diringkas sebagai batas.</p>
  <h4>Keterkaitan</h4><p>Memperluas teknik Hensel Bab 5.A dari kuadratis ke bikuadratis.</p>
  <h4>Kesalahan umum</h4><p>Menulis turunan sebagai 2r alih-alih 4r³ saat menerapkan rumus pengangkatan Hensel.</p>
  </details>

  <details>
  <summary><h3>D. Struktur solusi bikuadratis modulo 2^k</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.D ialah struktur solusi bikuadratis modulo 2^k dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan syarat perlu dan cukup a ≡ 1 (mod 16) bagi k ≥ 4 agar x⁴ ≡ a (mod 2^k) bersolusi untuk a ganjil.</p>
  <h4>Poin bahasan</h4><p>Fakta (2m+1)⁴ ≡ 1 (mod 16); cacah akar 1 (k=1), 2 (k=2), 4 (k=3), 8 (k ≥ 4).</p>
  <h4>Definisi &amp; notasi</h4><p>a ganjil, k ≥ 4: x⁴ ≡ a (mod 2^k) punya tepat 8 solusi ⇔ a ≡ 1 (mod 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk k ≥ 4 dan a ganjil, uji a mod 16. Apabila ≠ 1, langsung hentikan (0 solusi). Apabila = 1, cari satu akar lalu bangkitkan ke-8 akar dari subgrup ker(x ↦ x⁴) mod 2^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mod 16, akar x⁴ ≡ 1 adalah [1, 3, 5, 7, 9, 11, 13, 15] (8 akar). Pada mod 32, akar x⁴ ≡ 1 adalah [1, 7, 9, 15, 17, 23, 25, 31] (8 akar). Untuk a = 9 mod 16: [] (0 akar). Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemfaktoran umum a genap pada modulus 2^k dengan k sangat besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus biner untuk perhitungan bikuadratis komposit.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat a ≡ 1 (mod 8) dari kasus kuadratis pada kongruensi bikuadratis mod 16.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar resiprositas kuartik pada ℤ[i] secara konseptual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9.E ialah pengantar resiprositas kuartik pada ℤ[i] secara konseptual dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan notasi simbol residu kuartik (α/π)₄ atas prima Gaussian tanpa membuktikan teorema resiprositas kuartik penuh.</p>
  <h4>Poin bahasan</h4><p>Prima Gaussian primer π ≡ 1 (mod 2 + 2i); nilai simbol dalam {1, -1, i, -i}; analogi terhadap kriteria Euler.</p>
  <h4>Definisi &amp; notasi</h4><p>(α/π)₄ ≡ α^((N(π)-1)/4) (mod π) untuk π prima Gaussian yang tidak membagi α.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah p ≡ 1 (mod 4) terpecah sebagai p = π π̄, hitung norma N(π) = p, lalu periksa kongruensi pangkat (p-1)/4 di gelanggang ℤ[i].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 17, π = 1 + 4i memiliki norma N(π) = 17 dan π ≡ 1 (mod 4) sehingga primer; kriteria kuartik menentukan apakah α termasuk 4 kelas residu di ℤ[i]/(π). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian hukum resiprositas kuartik Gauss berada di ranah teori bilangan aljabar lanjut (Buku 30).</p>
  <h4>Keterkaitan</h4><p>Memberi peta konteks mengapa judul bab menyebut resiprokusi tanpa melanggar batas Buku 17–18.</p>
  <h4>Kesalahan umum</h4><p>Mengira simbol kuartik hanya bernilai ±1 seperti pada kasus kuadratik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Perbandingan Kuadratis versus Bikuadratis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengontraskan perilaku solusi, kriteria keterpecahan, biaya komputasi, serta pengangkatan Hensel antara persamaan derajat 2 dan derajat 4.</p>

  <details>
  <summary><h3>A. Perbandingan syarat keterpecahan pada p ≡ 1 (mod 4) dan p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.A ialah perbandingan syarat keterpecahan pada p ≡ 1 (mod 4) dan p ≡ 3 (mod 4) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan matriks kontras eksistensi akar antara x² ≡ a (mod p) dan x⁴ ≡ a (mod p) berdasarkan kelas residu p mod 4.</p>
  <h4>Poin bahasan</h4><p>Eksponen uji (p-1)/2 vs (p-1)/4; peluang keterpecahan 1/2 vs 1/4 untuk p ≡ 1 (mod 4) serta sama-sama 1/2 untuk p ≡ 3 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Residu bikuadratik ⊆ residu kuadratik untuk semua modulus m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila suatu a gagal uji kuadratis, langsung simpulkan gagal bikuadratis tanpa menguji ulang. Sebaliknya, lolos uji kuadratis belum menjamin lolos bikuadratis saat p ≡ 1 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17, a = 2 adalah residu kuadratik ([6, 11]), tetapi bukan residu bikuadratik ([]). Pada p = 19, a = 5 residu kuadratik sekaligus bikuadratik ([3, 16]). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tidak diperluas ke pangkat n sembarang x^n ≡ a (mod p).</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca menghindari kesalahan konversi langsung kriteria dari Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan residu kuadratik otomatis memiliki akar pangkat empat pada p ≡ 1 (mod 4).</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan cacah solusi maksimum pada modulus pangkat prima dan komposit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.B ialah perbandingan cacah solusi maksimum pada modulus pangkat prima dan komposit dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengontraskan pertumbuhan jumlah akar N_2(a, m) dan N_4(a, m) ketika modulus m memiliki banyak faktor prima.</p>
  <h4>Poin bahasan</h4><p>Faktor pengali 2^r vs 4^r pada prima 4k+1; kontribusi faktor biner 4 vs 8 pada e ≥ 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk m = ∏ p_i dengan p_i ≡ 1 (mod 4): N_2 ≤ 2^r sedangkan N_4 ≤ 4^r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas atas akar untuk beberapa modulus komposit seperti 65 = 5·13, 85 = 5·17, dan 1105 = 5·13·17.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada m = 65 = 5·13: x² ≡ 1 (mod 65) punya 4 akar, sedangkan x⁴ ≡ 1 (mod 65) punya 16 akar. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi gcd(a, m) = 1; kasus faktor persekutuan dilihat terpisah di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis ledakan kombinasi CRT di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan N_4 dengan 2 alih-alih 4 untuk setiap prima baru berbentuk 4k + 1.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan kerumitan algoritma akar kuadratis versus bikuadratis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.C ialah perbandingan kerumitan algoritma akar kuadratis versus bikuadratis dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur rasio operasi modular antara ekstraksi akar kuadrat satu tahap dan ekstraksi bikuadratis dua tahap atau rumus tertutup.</p>
  <h4>Poin bahasan</h4><p>Dua panggilan Tonelli-Shanks berurutan pada tahap bikuadratis; kasus gagal di cabang pertama yang masih bisa berhasil di cabang kedua (-y).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya bikuadratis ≤ 3 × biaya satu panggilan Tonelli-Shanks (1 untuk y, paling banyak 2 untuk ±y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keterpecahan awal a^((p-1)/4) mod p lebih dulu; bila gagal langsung hemat seluruh biaya ekstraksi akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 41 (≡ 1 mod 8), uji a^10 mod 41 cukup 5 operasi modular (4 pengkuadratan dan 1 perkalian) untuk menyaring 75% input gagal sebelum menjalankan dua tahap Tonelli-Shanks. Rujukan: Bach, E., &amp; Shallit, J. (1996). Algorithmic Number Theory, Vol. 1: Efficient Algorithms. MIT Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma Adleman-Manders-Miller umum untuk akar pangkat r.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis kompleksitas Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrak akar kuadrat y terlebih dahulu sebelum menyaring kegagalan dengan uji pangkat (p-1)/4.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan pengangkatan Hensel derajat 2 dan derajat 4</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.D ialah perbandingan pengangkatan hensel derajat 2 dan derajat 4 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengontraskan turunan f&#x27;(r), kondisi singularitas, serta langkah Newton pada pengangkatan x² - a dan x⁴ - a.</p>
  <h4>Poin bahasan</h4><p>Turunan 2r vs 4r³; kemunculan faktor 4 yang tetap mengisyaratkan kehati-hatian khusus pada basis p = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadratis: inv(2r) mod p; Bikuadratis: inv(4r³) mod p (valid untuk p ganjil, p ∤ a).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formula selisih kuadratik Newton p-adik untuk derajat 2, dan substitusi f&#x27;(r) = 4r³ mod p pada langkah linear atau kuadratik derajat 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 5, r = 2: pada derajat 2, 2r = 4 ≡ 4 (inv = 4); pada derajat 4, 4r³ = 32 ≡ 2 (inv = 3). Salah memakai inv = 4 akan merusak residu mod 25. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan analisis konvergensi Banach p-adik formal.</p>
  <h4>Keterkaitan</h4><p>Memperkuat akurasi siswa saat berpindah dari Bab 5 ke Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai invers 2r pada pengangkatan derajat empat.</p>
  </details>

  <details>
  <summary><h3>E. Kapan memilih reduksi dua tahap dibanding rumus langsung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10.E ialah kapan memilih reduksi dua tahap dibanding rumus langsung dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pohon keputusan pemilihan metode penyelesaian kongruensi kuadratis dan bikuadratis berdasarkan bentuk modulus.</p>
  <h4>Poin bahasan</h4><p>Kriteria p mod 8, eksistensi faktorisasi m, serta sifat bikuadratis murni vs lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan: m komposit → CRT; m = p^k → akar mod p + Hensel; p ≡ 3 mod 4 → pangkat (p+1)/4; p ≡ 5 mod 8 → Atkin; p ≡ 1 mod 8 → Tonelli-Shanks / Cipolla.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan modulus input mengikuti urutan cabang pohon keputusan sebelum memulai hitungan numerik pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menyelesaikan x⁴ ≡ 16 (mod 29): m prima, p ≡ 5 (mod 8) → gunakan rumus tertutup pangkat (p+3)/8 tanpa perlu dua putaran Tonelli-Shanks. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Pohon ini berorientasi perhitungan analitis dan skrip komputer skala menengah.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh strategi Bab 2–9 menjadi panduan praktis satu halaman.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai algoritma iteratif Tonelli-Shanks untuk prima kecil berbentuk 4k + 3 yang sebenarnya cukup satu eksponensiasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel Kasus dan Referensi Cepat Kongruensi Kuadratis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan matriks diagnostik cepat berbagai kelas modulus serta verifikasi nilai-nilai residu kuadratik dan bikuadratis pada prima kecil.</p>

  <details>
  <summary><h3>A. Tabel klasifikasi eksistensi solusi modulo pangkat prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.A ialah tabel klasifikasi eksistensi solusi modulo pangkat prima dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum syarat perlu dan cukup beserta nilai N(p^k) untuk p ganjil maupun p = 2.</p>
  <h4>Poin bahasan</h4><p>Format matriks 4 kondisi: (p, v_p(a), syarat residu, rumus cacah solusi).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel mencakup p ganjil (s=0, s&lt;k ganjil, s&lt;k genap, s≥k) dan p=2 (a ganjil k=1,2,≥3; a genap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel untuk langsung menentukan cacah solusi dari 5 soal uji campuran tanpa melakukan daftar nilai x.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi tabel pada a = 6, m = 25: p=5, s=0, 6≡1 (mod 5) → tepat 2 solusi ([9, 16]). Pada a = 11, m = 25: 11≡1 (mod 5) → [6, 19]. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk bentuk murni x² ≡ a (mod p^k).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat saat menyelesaikan latihan Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Salah membaca baris a ganjil untuk kasus bilangan genap seperti x² ≡ 4 (mod 16).</p>
  </details>

  <details>
  <summary><h3>B. Peta solusi x² ≡ a (mod p) untuk prima kecil p = 5 hingga 23</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.B ialah peta solusi x² ≡ a (mod p) untuk prima kecil p = 5 hingga 23 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel verifikasi akar kanonis min(r, p - r) bagi prima ganjil pertama agar mudah dicek silang.</p>
  <h4>Poin bahasan</h4><p>Daftar residu kuadratik nonnol beserta akar terkecilnya untuk p ∈ {5, 7, 11, 13, 17, 19, 23}.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris memuat p, kelas p mod 8, jumlah (p-1)/2 residu, dan pasangan (a, r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun baris tabel untuk p = 19 dengan menghitung k² mod 19 bagi k = 1, ..., 9.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 19: residu kuadratik nonnol adalah [1, 4, 5, 6, 7, 9, 11, 16, 17]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tabel hanya untuk prima kecil sebagai alat verifikasi hitung tangan, bukan pengganti algoritma.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk pemeriksaan kilat pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan akar pasangan p - r ketika diminta himpunan solusi lengkap.</p>
  </details>

  <details>
  <summary><h3>C. Peta solusi x⁴ ≡ a (mod p) untuk prima 5, 13, 17, dan 29</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.C ialah peta solusi x⁴ ≡ a (mod p) untuk prima 5, 13, 17, dan 29 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel lengkap residu bikuadratik beserta keempat akarnya pada empat prima 4k + 1 pertama.</p>
  <h4>Poin bahasan</h4><p>Daftar elemen subgroup (ℤ/pℤ)×^4 dan pemetaan akar untuk verifikasi cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris memuat p, generator akar satuan i, himpunan residu kuartik, serta akar terkecilnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k⁴ mod p untuk k = 1, ..., (p-1)/2 dan kelompokkan nilai k berdasarkan hasil residu yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 17: residu kuartik nonnol = [1, 4, 13, 16]; untuk a=13 akarnya [3, 5, 12, 14]. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prima &gt; 29 pada tabel cetak statis.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat cek cepat saat mengerjakan soal Bab 8–9 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya k = 1, ..., (p-1)/4 sehingga melewatkan pasangan akar lain.</p>
  </details>

  <details>
  <summary><h3>D. Tabel idempoten CRT untuk modulus komposit populer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.D ialah tabel idempoten crt untuk modulus komposit populer dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan bobot e_i CRT yang siap pakai bagi modulus komposit 15, 21, 35, 55, 77, dan 105.</p>
  <h4>Poin bahasan</h4><p>Vektor bobot e_i ≡ 1 (mod m_i) dan e_i ≡ 0 (mod m/m_i) dengan jumlah ∑ e_i ≡ 1 (mod m).</p>
  <h4>Definisi &amp; notasi</h4><p>m = m₁ m₂ → e₁ = m₂(m₂⁻¹ mod m₁), e₂ = m₁(m₁⁻¹ mod m₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi e₁ + e₂ ≡ 1 (mod m) sebelum dipakai untuk merakit akar kuadratis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 21 = 3·7: e_3 = 7·(7⁻¹ mod 3) = 7, e_7 = 3·(3⁻¹ mod 7) = 15 (7+15=22≡1 mod 21). Akar x² ≡ 4 (mod 21): [2, 5, 16, 19]. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk modulus bebas kuadrat yang terdaftar.</p>
  <h4>Keterkaitan</h4><p>Mempercepat pengerjaan soal rekonstruksi CRT di Bab 6 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menukar pasangan e_i dengan r_i sehingga hasil modulo faktor prima menjadi terbalik.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa diagnostik sebelum menyimpulkan himpunan solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11.E ialah daftar periksa diagnostik sebelum menyimpulkan himpunan solusi dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan 7 butir cek akhir wajib untuk memastikan keluaran akar kuadratis/bikuadratis bebas galat.</p>
  <h4>Poin bahasan</h4><p>Cek rentang, cek reduksi d = gcd, cek jumlah akar, cek uji substitusi, cek simetri, cek duplikat, dan cek batas domain.</p>
  <h4>Definisi &amp; notasi</h4><p>Format biner lulus/gagal pada ketujuh kriteria validasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan ketujuh butir periksa pada satu solusi x² ≡ 4 (mod 25) dan satu solusi x⁴ ≡ 1 (mod 16).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat m = 16 pada x⁴ ≡ 1, butir cek jumlah memastikan keluar tepat 8 nilai ganjil (bukan 2 atau 4). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan bukti teoritis teorema eksistensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kualitas sebelum masuk ke katalog kesalahan umum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa satu akar pertama dan menganggap akar-akar hasil CRT lainnya otomatis benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Katalog Kesalahan Umum Kongruensi Kuadratis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit miskonsepsi yang paling sering muncul saat menyelesaikan kongruensi kuadratis dan bikuadratis beserta contoh tandingan numeriknya.</p>

  <details>
  <summary><h3>A. Kekeliruan menerapkan rumus akar kuadrat real pada modulus komposit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.A ialah kekeliruan menerapkan rumus akar kuadrat real pada modulus komposit dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa penerapan langsung rumus ABC tanpa invers modular menghasilkan akar yang hilang atau salah.</p>
  <h4>Poin bahasan</h4><p>Ketidaksahihan pembagian oleh 2a ketika gcd(2a, m) &gt; 1; kehilangan akar tambahan mod m komposit.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh kegagalan: x² - 1 ≡ 0 (mod 8) memberi 4 akar, bukan hanya ±1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan dua kesalahan sekaligus: membagi oleh 2 pada modulus genap dan mengasumsikan maksimal 2 akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 1 (mod 8), rumus ±1 melewatkan 3 dan 5; solusi lengkap adalah [1, 3, 5, 7]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Hanya menganalisis kekeliruan penyelesaian, bukan membuktikan ulang aturan Bab 4.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan saat transisi dari aljabar sekolah ke teori bilangan.</p>
  <h4>Kesalahan umum</h4><p>Membagi kedua ruas kongruensi dengan faktor persekutuan tanpa ikut membagi modulusnya.</p>
  </details>

  <details>
  <summary><h3>B. Kesalahan asumsi bahwa residu kuadratik mod p otomatis terangkat ke semua modulus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.B ialah kesalahan asumsi bahwa residu kuadratik mod p otomatis terangkat ke semua modulus dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantah anggapan salah bahwa x² ≡ a (mod p) bersolusi menjamin x² ≡ a (mod 2^k) atau mod p^k dengan p | a juga bersolusi.</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan p = 2 (x² ≡ 5 mod 4 bersolusi, mod 8 tidak) serta kasus s = v_p(a) ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>5 ≡ 1 (mod 4) tetapi 5 ≢ 1 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung seluruh nilai x ganjil modulo 8 untuk membuktikan x² ≡ 5 (mod 8) kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² ≡ 5 (mod 4): akar [1, 3]. Pada x² ≡ 5 (mod 8): akar []. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian ulang teorema pengangkatan Hensel.</p>
  <h4>Keterkaitan</h4><p>Menegaskan pentingnya Bab 4.B dan Bab 4.C dalam pemeriksaan prasyarat.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan syarat dari mod 4 ke mod 8 untuk basis biner.</p>
  </details>

  <details>
  <summary><h3>C. Salah menerapkan kriteria Euler untuk residu bikuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.C ialah salah menerapkan kriteria euler untuk residu bikuadratik dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi kekeliruan umum menyamakan uji a^((p-1)/2) ≡ 1 dengan keterpecahan x⁴ ≡ a (mod p) untuk p ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan eksplisit a = 2 mod 17; diagram inklusi residu kuartik di dalam residu kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>p ≡ 1 (mod 4): a^((p-1)/2) ≡ 1 hanya menjamin a^((p-1)/4) ∈ {1, -1}, bukan harus 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai pangkat (p-1)/2 dan (p-1)/4 untuk seluruh elemen nonnol mod 13 dan mod 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 17, a = 2: 2^8 mod 17 = 1 (lolos kuadratik), tetapi 2^4 mod 17 = 16 (gagal bikuadratis). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Untuk p ≡ 3 (mod 4), kedua kriteria justru ekuivalen (lihat Bab 8.C).</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi penggunaan kriteria Euler pada Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap bilangan yang punya akar kuadrat mod 13 juga punya akar pangkat empat mod 13.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan tanda dan penyebut pada langkah pengangkatan Hensel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.D ialah kesalahan tanda dan penyebut pada langkah pengangkatan hensel dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan paling sering pada t ≡ -(f(r)/p^j)·f&#x27;(r)⁻¹ (mod p), termasuk lupa tanda negatif dan salah invers.</p>
  <h4>Poin bahasan</h4><p>Efek kesalahan tanda yang merusak keterbagian oleh p^(j+1); verifikasi cepat p^(j+1) | f(r&#x27;).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan tipikal: memakai +f(r)/p^j alih-alih -f(r)/p^j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji contoh yang sengaja salah tanda pada x² - 2 ≡ 0 (mod 49) dan bandingkan sisa f(r&#x27;) mod 49 terhadap nilai yang benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r_1 = 3, f(3)=7, f&#x27;(3)=6 (inv=6): tanda benar memberi t=1 → r_2=10 (100≡2 mod 49). Tanda salah memberi t=6 → r_2=45 (45²=2025≡16≠2 mod 49). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis galat numerik titik mengambang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi protokol tabel kontrol di Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan bilangan bulat negatif t tanpa mereduksi ke rentang {0, ..., p-1}.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan mencampuradukkan faktor bukan koprima saat CRT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12.E ialah kesalahan mencampuradukkan faktor bukan koprima saat crt dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kegagalan CRT bila pengguna memecah modulus 12 menjadi 4 dan 6 bukannya 4 dan 3.</p>
  <h4>Poin bahasan</h4><p>Syarat gcd(m_i, m_j) = 1; munculnya solusi inkonsisten ketika ada faktor persekutuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: x² ≡ 1 (mod 12) harus dipecah menjadi mod 4 dan mod 3, bukan mod 4 dan mod 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah pasangan dari pemecahan salah (mod 4, mod 6) dengan himpunan solusi benar mod 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Solusi sejati x² ≡ 1 (mod 12) adalah [1, 5, 7, 11] (4 akar). Memecah ke (4, 6) tanpa syarat konsistensi menghasilkan 4 kandidat ganda yang membingungkan. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas Generalised CRT untuk modulus tidak koprima.</p>
  <h4>Keterkaitan</h4><p>Menegakkan disiplin Bab 6.A sebelum perakitan kombinasi akar.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perkalian faktor sembarang seperti 18 = 3 × 6 untuk dekomposisi kuadratis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Bertingkat Kongruensi Kuadratis Modulo Prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan terstruktur mulai dari rumus p ≡ 3 (mod 4), Atkin p ≡ 5 (mod 8), hingga Tonelli-Shanks dan Cipolla pada p ≡ 1 (mod 8).</p>

  <details>
  <summary><h3>A. Paket latihan rumus tertutup p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.A ialah paket latihan rumus tertutup p ≡ 3 (mod 4) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan kongruensi x² ≡ a (mod p) pada prima 4k + 3 dengan pemangkatan modular cepat.</p>
  <h4>Poin bahasan</h4><p>Skala latihan dari prima dua digit (19, 23, 31) ke tiga digit (103, 107) beserta verifikasi Euler.</p>
  <h4>Definisi &amp; notasi</h4><p>r = a^((p+1)/4) mod p; himpunan solusi {min(r, p-r), max(r, p-r)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keterpecahan lalu hitung kedua akar dari: (1) x² ≡ 7 (mod 23), (2) x² ≡ 2 (mod 31), (3) x² ≡ 5 (mod 43).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: mod 23 → []; mod 31 → [8, 23]; mod 43 → []. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat soal modulus p ≡ 1 (mod 4) atau komposit.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan langsung Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah pengecekan residu sehingga mengeluarkan angka palsu saat soal sebenarnya tak bersolusi.</p>
  </details>

  <details>
  <summary><h3>B. Paket latihan metode Atkin p ≡ 5 (mod 8)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.B ialah paket latihan metode atkin p ≡ 5 (mod 8) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penggunaan dua cabang metode Atkin pada prima p = 8k + 5.</p>
  <h4>Poin bahasan</h4><p>Latihan pemisahan cabang a^((p-1)/4) ≡ 1 dan a^((p-1)/4) ≡ -1 mod p.</p>
  <h4>Definisi &amp; notasi</h4><p>Cabang 1: a^((p+3)/8); cabang 2: a^((p+3)/8) · 2^((p-1)/4) mod p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan: (1) x² ≡ 3 (mod 13), (2) x² ≡ 7 (mod 29), (3) x² ≡ 5 (mod 37).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: mod 13 → [4, 9]; mod 29 → [6, 23]; mod 37 → []. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ulang metode Atkin tidak diminta di bab latihan ini.</p>
  <h4>Keterkaitan</h4><p>Menguji kelancaran Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan dengan faktor √(-1) ketika hasil kuadrat ternyata sama dengan -a mod p.</p>
  </details>

  <details>
  <summary><h3>C. Paket latihan iterasi Tonelli-Shanks p ≡ 1 (mod 8)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.C ialah paket latihan iterasi tonelli-shanks p ≡ 1 (mod 8) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pelacakan variabel (M, c, t, R, i, b) secara manual sampai t = 1.</p>
  <h4>Poin bahasan</h4><p>Kasus dengan valuasi 2-adik S = 3, 4, dan 5 untuk memastikan penguasaan pengurangan M.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola tabel jejak: (iterasi, i, b, M&#x27;, c&#x27;, t&#x27;, R&#x27;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan dengan jejak tabel lengkap: (1) x² ≡ 2 (mod 17), (2) x² ≡ 5 (mod 41), (3) x² ≡ 2 (mod 73).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: mod 17 → [6, 11]; mod 41 → [13, 28]; mod 73 → [32, 41]. Rujukan: Shanks, D. (1973). Five number-theoretic algorithms. Proceedings of the Second Manitoba Conference on Numerical Mathematics, 51–70.</p>
  <h4>Batas Cakupan</h4><p>Prima besar di atas 1000 sebaiknya diselesaikan dengan bantuan program.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 3.A–3.B.</p>
  <h4>Kesalahan umum</h4><p>Salah mengidentifikasi indeks i terkecil yang memenuhi t^(2^i) ≡ 1 (mod p).</p>
  </details>

  <details>
  <summary><h3>D. Paket latihan algoritma Cipolla di F_(p²)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.D ialah paket latihan algoritma cipolla di f_(p²) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pemilihan parameter a, uji nonresidu w = a² - n, dan pemangkatan biner pasangan.</p>
  <h4>Poin bahasan</h4><p>Representasi (u, v) dengan ω² = w; verifikasi komponen imajiner bernilai 0 di akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>r = Re((a + ω)^((p+1)/2)) mod p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan memakai Cipolla: (1) x² ≡ 10 (mod 13), (2) x² ≡ 13 (mod 17), (3) x² ≡ 6 (mod 19).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: mod 13 → [6, 7]; mod 17 → [8, 9]; mod 19 → [5, 14]. Rujukan: Cipolla, M. (1903). Un metodo per la risoluzione della congruenza di secondo grado. Rendiconto dell&#x27;Accademia delle Scienze Fisiche e Matematiche, Napoli, 9, 154–163.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut implementasi pustaka big-integer.</p>
  <h4>Keterkaitan</h4><p>Menguji keterampilan Bab 3.C–3.D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan suku ω² dengan 1 alih-alih w = a² - n saat perkalian pasangan.</p>
  </details>

  <details>
  <summary><h3>E. Paket latihan bentuk umum ax² + bx + c ≡ 0 (mod p)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13.E ialah paket latihan bentuk umum ax² + bx + c ≡ 0 (mod p) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan reduksi melengkapi kuadrat dengan ekstraksi akar prima untuk persamaan lengkap.</p>
  <h4>Poin bahasan</h4><p>Identifikasi diskriminan Δ, pemecahan y² ≡ Δ, dan pemulihan x = (y - b)(2a)⁻¹ mod p.</p>
  <h4>Definisi &amp; notasi</h4><p>ax² + bx + c ≡ 0 (mod p) → (2ax + b)² ≡ b² - 4ac (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan: (1) 2x² + 5x + 1 ≡ 0 (mod 13), (2) 3x² + 4x + 2 ≡ 0 (mod 17), (3) x² + 3x + 2 ≡ 0 (mod 11).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: (1) [8, 9]; (2) [13, 14]; (3) [9, 10]. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Persamaan non-prima dibahas di Bab 14 dan Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1.B dengan Bab 2–3 dalam satu paket latihan utuh.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tahap mengembalikan y menjadi x melalui invers dari 2a.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Pengangkatan Pangkat Prima dan Modulus 2^k</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penerapan Lemma Hensel linear, iterasi Newton p-adik, kasus singular p | f&#x27;(r), serta kasus khusus 2^k dan p | a.</p>

  <details>
  <summary><h3>A. Latihan pengangkatan linear Hensel pada pangkat ganjil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.A ialah latihan pengangkatan linear hensel pada pangkat ganjil dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengangkatan bertahap dari mod p ke mod p² dan mod p³ dengan kontrol sisa.</p>
  <h4>Poin bahasan</h4><p>Penggunaan tabel kontrol Bab 5.E; verifikasi langsung setiap pangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>t ≡ -(f(r)/p^j) · (f&#x27;(r))⁻¹ (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan seluruh akar dari: (1) x² ≡ 4 (mod 25), (2) x² ≡ 11 (mod 25), (3) x² ≡ 2 (mod 49).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: (1) [2, 23]; (2) [6, 19]; (3) [10, 39]. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus eksponen ≥ 5 pada pengerjaan manual.</p>
  <h4>Keterkaitan</h4><p>Menguji keterampilan Bab 5.A dan Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sisa pembagian f(r) mod p bukannya hasil bagi bulat f(r)/p^j.</p>
  </details>

  <details>
  <summary><h3>B. Latihan pengangkatan akar pada modulus 2^k</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.B ialah latihan pengangkatan akar pada modulus 2^k dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih konstruksi keempat akar x² ≡ a (mod 2^k) mulai dari k = 3 hingga k = 5.</p>
  <h4>Poin bahasan</h4><p>Uji syarat a ≡ 1 (mod 8); penambahan 2^(k-1) saat sisa mod 2^(k+1) tak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat akar: r, 2^k - r, 2^(k-1) - r, 2^(k-1) + r mod 2^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan: (1) x² ≡ 9 (mod 16), (2) x² ≡ 17 (mod 32), (3) x² ≡ 25 (mod 32).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: (1) [3, 5, 11, 13]; (2) [7, 9, 23, 25]; (3) [5, 11, 21, 27]. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Untuk a genap gunakan teknik Bab 4.D lebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 4.C dan Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis hanya pasangan ±r dan melewatkan dua akar 2^(k-1) ± r.</p>
  </details>

  <details>
  <summary><h3>C. Latihan kasus singular dan p membagi a</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.C ialah latihan kasus singular dan p membagi a dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pemisahan kasus s = v_p(a) genap, ganjil, dan s ≥ k pada modulus p² serta p³.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi a = p^s b; pembentukan kelas kelipatan p^(k - s/2).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila s &lt; k genap: N = 2·p^(s/2) bila b residu kuadratik mod p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan seluruh solusi: (1) x² ≡ 9 (mod 27), (2) x² ≡ 18 (mod 27), (3) x² ≡ 4 (mod 32).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: (1) [3, 6, 12, 15, 21, 24]; (2) []; (3) [2, 6, 10, 14, 18, 22, 26, 30]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persamaan kubik singular.</p>
  <h4>Keterkaitan</h4><p>Menguji ketelitian Bab 4.B dan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai modulus lama p^k bukannya p^(k-s) saat menyelesaikan y² ≡ b.</p>
  </details>

  <details>
  <summary><h3>D. Latihan iterasi Newton p-adik untuk mod p⁴</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.D ialah latihan iterasi newton p-adik untuk mod p⁴ dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih satu lompatan kuadratik dari mod p² langsung ke mod p⁴.</p>
  <h4>Poin bahasan</h4><p>Penggunaan invers 2r mod p²; verifikasi residu di mod p⁴.</p>
  <h4>Definisi &amp; notasi</h4><p>r&#x27; ≡ r - (r² - a)(2r)⁻¹ (mod p⁴).</p>
  <h4>Rumus &amp; prosedur</h4><p>Angkat akar x² ≡ 4 (mod 25) langsung ke mod 625 dan x² ≡ 2 (mod 49) langsung ke mod 2401.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: mod 625 → [2, 623]; mod 2401 → [235, 2166]. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada eksponen genap p^(2k) agar manfaat lonjakan kuadratik maksimal.</p>
  <h4>Keterkaitan</h4><p>Menguji kecepatan Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung invers 2r hanya mod p sehingga galat muncul di digit p² dan p³.</p>
  </details>

  <details>
  <summary><h3>E. Latihan pengangkatan kongruensi bikuadratis mod p²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14.E ialah latihan pengangkatan kongruensi bikuadratis mod p² dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengangkatan x⁴ ≡ a (mod p) ke mod p² memakai turunan f&#x27;(r) = 4r³.</p>
  <h4>Poin bahasan</h4><p>Identifikasi akar bikuadratis awal mod p; penerapan rumus Hensel kuartik.</p>
  <h4>Definisi &amp; notasi</h4><p>t ≡ -((r⁴ - a)/p) · (4r³)⁻¹ (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan x⁴ ≡ 1 (mod 25) dan x⁴ ≡ 1 (mod 169) dari akar mod 5 dan mod 13.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci jawaban terverifikasi: mod 25 → [1, 7, 18, 24]; mod 169 → [1, 70, 99, 168]. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup kasus p = 2 untuk bikuadratis di pangkat ≥ 5.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 4 pada turunan 4r³ sehingga t salah modulo 5 atau 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita dan Penerapan Kuadrat Sempurna Modular</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah kontekstual—kalender siklik, uji kuadrat besar, kriptosistem Rabin, dan penempatan simetri diskret—ke dalam kongruensi kuadratis.</p>

  <details>
  <summary><h3>A. Verifikasi kuadrat sempurna pada bilangan bulat berukuran besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.A ialah verifikasi kuadrat sempurna pada bilangan bulat berukuran besar dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan saringan residu kuadratik mod 16, 9, dan 25 dalam soal cerita pembuktian suatu ekspresi bukan kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><p>Transformasi sifat digit akhir basis 10 (mod 100) dan jumlah digit (mod 9) ke himpunan residu kuadratik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadrat sempurna mod 10 ∈ {0, 1, 4, 5, 6, 9}; mod 4 ∈ {0, 1}; mod 8 ∈ {0, 1, 4}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan bahwa tidak ada bilangan kuadrat sempurna yang semua digitnya adalah 7, atau yang berbentuk 4k + 3, maupun berakhir dengan 23.</p>
  <h4>Contoh &amp; latihan</h4><p>Semua bilangan berbentuk 100k + 23 kongruen 3 mod 4, padahal residu kuadratik mod 4 hanya {0, 1}, sehingga mustahil berupa kuadrat sempurna. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan ketidakmungkinan, bukan menemukan akar bilangan riil besar.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan saringan Bab 7.E dalam masalah penalaran olimpiade dasar.</p>
  <h4>Kesalahan umum</h4><p>Mengira lolos uji digit terakhir sudah cukup menjamin bilangan merupakan kuadrat sempurna.</p>
  </details>

  <details>
  <summary><h3>B. Enkripsi dan dekripsi dasar kriptosistem Rabin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.B ialah enkripsi dan dekripsi dasar kriptosistem rabin dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan proses dekripsi c = m² mod (pq) menjadi masalah ekstraksi akar kuadrat komposit dengan 4 kandidat pesan.</p>
  <h4>Poin bahasan</h4><p>Pemilihan prima Blum p, q ≡ 3 (mod 4) untuk mempermudah dekripsi dengan rumus Bab 2.A; perakitan CRT untuk 4 kandidat pesan.</p>
  <h4>Definisi &amp; notasi</h4><p>c ≡ m² (mod n=pq); m_p = c^((p+1)/4) mod p; m_q = c^((q+1)/4) mod q; gabungkan (±m_p, ±m_q) via CRT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan n = 7·11 = 77 dan ciphertext c = 16, hitung keempat kandidat plaintext m yang mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan p = 7, q = 11: m_p = ±4 mod 7, m_q = ±4 mod 11. Keempat kandidat plaintext adalah [4, 18, 59, 73]. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol padding OAEP/SAEP atau manajemen kunci produksi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2.A dan Bab 6.B dalam aplikasi kriptografi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dekripsi Rabin menghasilkan satu angka unik tanpa redundansi penanda pesan.</p>
  </details>

  <details>
  <summary><h3>C. Masalah aritmetika jam dan pengulangan pola kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.C ialah masalah aritmetika jam dan pengulangan pola kuadratik dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan posisi jarum jam atau indeks siklus periodik yang mengikuti lintasan kuadrat t² + bt + c mod M.</p>
  <h4>Poin bahasan</h4><p>Pemetaan parameter waktu diskret t ∈ {0, ..., M-1}; penentuan kapan dua siklus bertemu kembali pada indeks tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>t² + bt + c ≡ target (mod M) → selesaikan dengan melengkapi kuadrat atau CRT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebuah lampu sinyal berkedip pada waktu t² + 3t + 2 mod 11; tentukan seluruh nilai t ∈ {0,...,10} ketika sinyal berada di indeks 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Akar dari t² + 3t + 2 ≡ 0 (mod 11) adalah [9, 10]. Verifikasi: 9²+27+2 = 110 (habis dibagi 11), 10²+30+2 = 132 (habis dibagi 11). Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan sistem dinamik kontinu.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks aplikasi sederhana bagi bentuk kuadratis Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan solusi t &gt; M yang ekuivalen modulo siklus.</p>
  </details>

  <details>
  <summary><h3>D. Pemindaian solusi pada kisi diskret modulo prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.D ialah pemindaian solusi pada kisi diskret modulo prima dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koordinat pasangan (x, y) pada lingkaran modular x² + y² ≡ r² (mod p) untuk analisis pola diskret.</p>
  <h4>Poin bahasan</h4><p>Untuk tiap x tetap, penentuan banyak y dari uji residu kuadratik r² - x² mod p.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah titik (x, y) pada x² + y² ≡ 1 (mod p) adalah p - (-1)^((p-1)/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan semua pasangan y untuk x = 2 pada x² + y² ≡ 8 (mod 17), yakni y² ≡ 4 (mod 17).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = 2: y² ≡ 8 - 4 = 4 (mod 17) memberi y ∈ [2, 15], yakni titik (2, 2) dan (2, 15). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi umum kurva eliptik dan titik rasionalnya berada di Buku 35–36.</p>
  <h4>Keterkaitan</h4><p>Memperluas pemikiran kuadratis satu peubah ke irisan konik modular sederhana.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung solusi tunggal y = 0 saat x² ≡ r² (mod p).</p>
  </details>

  <details>
  <summary><h3>E. Pemilihan tanda kuadratis pada pemfaktoran berbasis relasi kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15.E ialah pemilihan tanda kuadratis pada pemfaktoran berbasis relasi kongruensi dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan soal cerita pencarian dua bilangan bulat yang memenuhi x² ≡ y² (mod m) menjadi faktorisasi m.</p>
  <h4>Poin bahasan</h4><p>Identifikasi pasangan relasi kongruensi yang dapat dikalikan agar hasil kalinya berupa kuadrat sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>x₁² ≡ r₁, x₂² ≡ r₂ dengan r₁r₂ = s² ⇒ (x₁x₂)² ≡ s² (mod m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan m = 77 serta dua relasi 9² ≡ 4 (mod 77) dan 10² ≡ 23 (mod 77), cek pasangan sederhana (4, 18) untuk 4² ≡ 18² ≡ 16 (mod 77).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung gcd(18 - 4, 77) = 7 dan gcd(18 + 4, 77) = 11 langsung memisahkan 77 = 7 × 11. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fase aljabar linear GF(2) dalam metode Dixon penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7.A dengan latihan terapan.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai x₁ dan x₂ alih-alih mengalikannya ketika menggabungkan dua relasi kongruensi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir dan Menghitung Eksak Banyak Solusi Modular</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik menghitung jumlah solusi N_2(a, m) dan N_4(a, m) secara eksak menggunakan sifat multiplikatif serta menaksir rata-ratanya atas semua residu.</p>

  <details>
  <summary><h3>A. Fungsi multiplikatif N_2(a, m) terhadap modulus m</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.A ialah fungsi multiplikatif n_2(a, m) terhadap modulus m dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa untuk a tetap, fungsi m ↦ N_2(a, m) bersifat multiplikatif terhadap pasangan modulus koprima.</p>
  <h4>Poin bahasan</h4><p>Pemisahan CRT untuk membuktikan N_2(a, m₁m₂) = N_2(a, m₁) · N_2(a, m₂) bila gcd(m₁, m₂) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>N_2(a, ∏ p_i^(e_i)) = ∏ N_2(a, p_i^(e_i)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung N_2(1, 360) tanpa mendaftar akar dengan memfaktorkan 360 = 2³ · 3² · 5.</p>
  <h4>Contoh &amp; latihan</h4><p>N_2(1, 8)=4, N_2(1, 9)=2, N_2(1, 5)=2 sehingga N_2(1, 360) = 4 × 2 × 2 = 16 solusi. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup jumlah solusi sistem persamaan kuadratis multivariat.</p>
  <h4>Keterkaitan</h4><p>Menformalkan sifat perkalian yang dipakai pada Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sifat multiplikatif penuh saat dua faktor tidak koprima (mis. N_2(1, 4)·N_2(1, 2) ≠ N_2(1, 8)).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung eksak N_4(a, m) pada modulus komposit bebas kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.B ialah menghitung eksak n_4(a, m) pada modulus komposit bebas kuadrat dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sifat multiplikatif pada jumlah akar bikuadratis m = ∏ p_i dengan membedakan prima 4k+1 dan 4k+3.</p>
  <h4>Poin bahasan</h4><p>Kontribusi faktor 4 untuk p ≡ 1 (mod 4) dan 2 untuk p ≡ 3 (mod 4) bila residu kuartik terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>N_4(1, ∏ p_i) = ∏ gcd(4, p_i - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung N_4(1, 65), N_4(1, 105), dan N_4(1, 221) secara analitis lalu cocokkan dengan rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek eksak: N_4(1, 65=5·13) = 4·4 = 16; N_4(1, 105=3·5·7) = 2·4·2 = 16; N_4(1, 221=13·17) = 4·4 = 16. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Untuk prima pembagi a, gunakan dekomposisi valuasi p-adik.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 16.A dari derajat 2 ke derajat 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap N_4(1, p) selalu bernilai 4 tanpa memeriksa residu p mod 4.</p>
  </details>

  <details>
  <summary><h3>C. Taksiran rata-rata cacah solusi kuadratis atas semua residu a</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.C ialah taksiran rata-rata cacah solusi kuadratis atas semua residu a dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa rata-rata N_2(a, m) atas seluruh a ∈ {0, ..., m-1} selalu tepat sama dengan 1.</p>
  <h4>Poin bahasan</h4><p>Argumen perhitungan ganda: setiap x ∈ ℤ/mℤ menentukan tepat satu nilai a = x² mod m.</p>
  <h4>Definisi &amp; notasi</h4><p>(1/m) ∑_(a=0)^(m-1) N_2(a, m) = 1 untuk setiap m ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi identitas rata-rata tersebut untuk m = 8 dan m = 12 dengan menjumlahkan cacah akar tiap kelas a.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 8: N_2(a,8) bernilai 2 (a=0), 4 (a=1), 2 (a=4), dan 0 selainnya; jumlah total = 8 = m. Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Rata-rata 1 tidak berarti sebagian besar nilai a memiliki solusi.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi probabilistik terhadap kepadatan residu kuadratik mod m.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dari rata-rata 1 bahwa peluang acak x² ≡ a (mod m) bersolusi adalah 1.</p>
  </details>

  <details>
  <summary><h3>D. Peluang keterpecahan acak x² ≡ a (mod m) untuk m memiliki r faktor prima ganjil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.D ialah peluang keterpecahan acak x² ≡ a (mod m) untuk m memiliki r faktor prima ganjil dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi elemen unit a ∈ (ℤ/mℤ)× yang dapat dipecahkan sebagai kuadrat sempurna modulo m.</p>
  <h4>Poin bahasan</h4><p>Indeks subgrup kuadrat [(ℤ/mℤ)× : ((ℤ/mℤ)×)²] = N_2(1, m); proporsi unit bersolusi = 1 / N_2(1, m).</p>
  <h4>Definisi &amp; notasi</h4><p>P(a ∈ (ℤ/mℤ)× residu kuadratik) = 1 / N_2(1, m) = 1 / (N_2(1, 2^e) · 2^r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fraksi unit bersolusi untuk m = 15, m = 24, dan m = 105.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada m = 105 (3 prima ganjil): hanya 1/8 = 12,5% unit yang punya akar kuadrat. Pada m = 24: hanya 1/8 = 12,5% unit yang bersolusi. Rujukan: Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada distribusi seragam di atas grup unit (ℤ/mℤ)×.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa saringan residu multi-modulus (Bab 7.E) begitu efektif membuang kandidat bukan kuadrat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai m sebagai pembagi alih-alih fungsi Euler φ(m) saat menghitung fraksi unit.</p>
  </details>

  <details>
  <summary><h3>E. Batas atas jumlah akar persamaan kuadratis umum modulo m</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16.E ialah batas atas jumlah akar persamaan kuadratis umum modulo m dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana faktor d = gcd(a, m) dan akar ganda membatasi nilai maksimum cacah solusi ax² + bx + c ≡ 0 (mod m).</p>
  <h4>Poin bahasan</h4><p>Kombinasi kasus gcd(a, b, c, m) &gt; 1 dengan kasus singularitas p | Δ; batas maksimum yang jauh melampaui derajat polinom.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ax² ≡ 0 (mod p^(2k)) dengan p ∤ a: cacah solusi mencapai p^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah akar x² ≡ 0 (mod 100) dengan x² ≡ 1 (mod 100) untuk melihat dominasi akar singular.</p>
  <h4>Contoh &amp; latihan</h4><p>x² ≡ 0 (mod 100) memiliki 10 solusi (semua kelipatan 10), sedangkan x² ≡ 1 (mod 100) hanya memiliki 4 solusi. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup batas akar polinomial umum derajat tinggi (teorema Lagrange hanya berlaku di modulus prima).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dengan kontras tajam antara akar unit dan akar pembagi nol.</p>
  <h4>Kesalahan umum</h4><p>Mengutip batas maksimal 2 akar untuk sembarang persamaan kuadratis modulo komposit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Struktur Sisa, Subgrup Residu, dan Pola Simetri Kuadratis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji struktur aljabar himpunan residu kuadratik dan bikuadratik di dalam (ℤ/mℤ)×, termasuk simetri palindromik, hasil kali residu, dan hukum jumlah akar.</p>

  <details>
  <summary><h3>A. Simetri palindromik daftar residu kuadratik modulo prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.A ialah simetri palindromik daftar residu kuadratik modulo prima dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan pola k² ≡ (p - k)² (mod p) yang membagi separuh rentang pencarian residu serta simetri tambahan saat p ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Pasangan x dan p - x menghasilkan kuadrat sama; ketika p ≡ 1 (mod 4), a dan p - a sama-sama residu atau sama-sama nonresidu.</p>
  <h4>Definisi &amp; notasi</h4><p>p ≡ 1 (mod 4): a ∈ QR_p ⇔ (p - a) ∈ QR_p. p ≡ 3 (mod 4): tepat satu dari {a, p - a} berada di QR_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daftar residu kuadratik p = 13 (simetris) dan p = 11 (antisimetris).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 13, QR = [1, 3, 4, 9, 10, 12] (1+12=13, 3+10=13, 4+9=13). Pada p = 11, QR = [1, 3, 4, 5, 9] (tidak satu pun berjumlah 11). Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal simbol Legendre (-1/p) disisakan untuk Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara visual alasan struktural di balik tabel Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira daftar residu kuadratik selalu simetris terhadap p/2 untuk semua prima ganjil.</p>
  </details>

  <details>
  <summary><h3>B. Hukum perkalian kelas residu kuadratik dan nonresidu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.B ialah hukum perkalian kelas residu kuadratik dan nonresidu dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa produk dua residu atau dua nonresidu adalah residu, sementara produk residu dan nonresidu adalah nonresidu.</p>
  <h4>Poin bahasan</h4><p>Grup kuosien (ℤ/pℤ)× / QR_p ≅ C_2; tabel perkalian dua kelas koset.</p>
  <h4>Definisi &amp; notasi</h4><p>R × R = R, NR × NR = R, R × NR = NR modulo prima ganjil p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji terlebih dahulu status kuadratik dua faktor dengan kriteria Euler, lalu verifikasi hasil perkaliannya modulo p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17: 3^8 mod 17 = 16 (NR) dan 5^8 mod 17 = 16 (NR). Hasil kalinya 15 memberi 15^8 mod 17 = 1 (R; akar [7, 10]). Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku sebagai tabel 2 kelas pada modulus komposit dengan N_2(1, m) &gt; 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar struktur pencarian nonresidu z pada algoritma Tonelli-Shanks Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penjumlahan dua nonresidu pasti menghasilkan residu (aturan ini hanya untuk perkalian).</p>
  </details>

  <details>
  <summary><h3>C. Jumlah dan hasil kali seluruh akar kuadratis serta bikuadratis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.C ialah jumlah dan hasil kali seluruh akar kuadratis serta bikuadratis dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan identitas ∑ r ≡ 0 (mod p) dan ∏ r ≡ ±a (mod p) pada kongruensi murni.</p>
  <h4>Poin bahasan</h4><p>Teorema Vieta modular untuk x² - a ≡ 0 dan x⁴ - a ≡ 0 atas lapangan F_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p &gt; 2 dan 4 akar bikuadratis {r, -r, ir, -ir}: jumlah = 0 mod p, hasil kali = -r⁴ ≡ -a (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji identitas jumlah dan hasil kali akar pada x⁴ ≡ 13 (mod 17).</p>
  <h4>Contoh &amp; latihan</h4><p>Akar x⁴ ≡ 13 (mod 17) adalah [3, 5, 12, 14]. Jumlah = 34 ≡ 0 (mod 17). Hasil kali = 2520 mod 17 = 4 ≡ -13 (mod 17). Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Pada modulus komposit, identitas jumlah 0 tetap berlaku bagi pasangan akar simetris namun teorema faktorisasi unik Vieta tidak otomatis berlaku.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik pemeriksaan cepat kebenaran himpunan akar pada latihan Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis hasil kali keempat akar x⁴ ≡ a (mod p) sama dengan +a alih-alih -a.</p>
  </details>

  <details>
  <summary><h3>D. Generator grup unit dan indeks residu bikuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.D ialah generator grup unit dan indeks residu bikuadratik dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan himpunan residu kuartik modulo p dengan pangkat kelipatan 4 dari akar primitif g.</p>
  <h4>Poin bahasan</h4><p>Representasi x ≡ g^k (mod p); syarat x residu kuadratik (2 | k) dan x residu bikuadratik (4 | k).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p ≡ 1 (mod 4) dengan akar primitif g: a ≡ g^k (mod p) adalah residu kuartik ⇔ 4 | k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan akar primitif g = 3 mod 17 untuk membangkitkan keempat residu kuartik nonnol {3⁰, 3⁴, 3⁸, 3¹²} mod 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 17 dengan g = 3: {3^(4j) mod 17} = [1, 4, 13, 16], identik dengan hasil tabel Bab 11.C. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Teori eksistensi akar primitif dibahas di rumpun sebelumnya (Buku 10–14).</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang logaritma diskret dengan pemecahan kongruensi derajat 2 dan 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai g yang bukan akar primitif (mis. g = 2 mod 17 yang berorde 8) sehingga subgrup tidak lengkap.</p>
  </details>

  <details>
  <summary><h3>E. Jumlah semua residu kuadratik modulo prima ganjil p &gt; 3</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.E ialah jumlah semua residu kuadratik modulo prima ganjil p &gt; 3 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan identitas klasik ∑_(r ∈ QR_p) r ≡ 0 (mod p) untuk setiap prima p ≥ 5.</p>
  <h4>Poin bahasan</h4><p>Argumen penggeseran r ↦ c·r dengan c residu kuadratik berbeda dari 1 sehingga (c - 1)S ≡ 0 (mod p).</p>
  <h4>Definisi &amp; notasi</h4><p>∑_(r ∈ QR_p) r ≡ 0 (mod p) untuk semua prima p ≥ 5 (pengecualian p = 3: QR_3 = {1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah elemen QR_p secara eksak untuk p = 7, 11, dan 13 lalu periksa keterbagiannya oleh p.</p>
  <h4>Contoh &amp; latihan</h4><p>p=7: QR={1,2,4}, jumlah=7≡0. p=11: QR={1,3,4,5,9}, jumlah=22≡0. p=13: QR={1,3,4,9,10,12}, jumlah=39≡0. Rujukan: Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Jumlah sebagai bilangan bulat biasa (bukan mod p) melibatkan nomor kelas h(-p) dan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menyediakan identitas cek cepat bagi tabel residu kuadratik.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pernyataan jumlah mod p pada p = 3 di mana tidak ada residu kuadratik selain 1.</p>
  </details>

  <details>
  <summary><h3>F. Keteraturan residu bikuadratik berurutan pada pangkat dua</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17.F ialah keteraturan residu bikuadratik berurutan pada pangkat dua dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan hubungan bersarang antara himpunan residu kuartik mod 2^k saat k meningkat.</p>
  <h4>Poin bahasan</h4><p>Fakta setiap residu kuartik mod 2^(k+1) otomatis residu kuartik mod 2^k; kelas tunggal 1 + 16j untuk unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k ≥ 4: unit residu kuartik mod 2^k adalah tepat {a ∈ (ℤ/2^k ℤ)× : a ≡ 1 (mod 16)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah elemen 1 + 16j di bawah 64 dan bandingkan dengan himpunan {x⁴ mod 64 : x ganjil}.</p>
  <h4>Contoh &amp; latihan</h4><p>Di bawah 64, nilai {x⁴ mod 64 : x ganjil} = [1, 17, 33, 49], tepat {1, 17, 33, 49}. Rujukan: Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup struktur p-adik topologis atas ℤ_2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan penguatan sifat pangkat dua Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua bilangan 1 mod 8 memiliki akar pangkat empat mod 64.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu Penyelesaian Kongruensi Kuadratis Komposit</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan lima studi kasus ujung-ke-ujung yang memadukan reduksi bentuk umum, ekstraksi akar prima, pengangkatan Hensel, CRT, dan verifikasi bikuadratis.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Menyelesaikan kongruensi kuadratis mod p₁p₂ dengan p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.A ialah studi kasus 1: menyelesaikan kongruensi kuadratis mod p₁p₂ dengan p ≡ 3 (mod 4) dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuntaskan x² ≡ 16 (mod 77) dari dekomposisi prima hingga verifikasi keempat akar.</p>
  <h4>Poin bahasan</h4><p>Integrasi rumus tertutup Bab 2.A, bobot idempoten CRT Bab 6.B, dan simetri Bab 6.D.</p>
  <h4>Definisi &amp; notasi</h4><p>m = 7 × 11 = 77; e_7 = 56, e_11 = 22 (atau langsung hitung pasangan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung akar mod 7 dan mod 11 dengan rumus p^((p+1)/4), rakit 4 kombinasi via CRT, lalu verifikasi kuadrat keempat hasil mod 77.</p>
  <h4>Contoh &amp; latihan</h4><p>Akar mod 7: [3, 4]; mod 11: [4, 7]. Gabungan lengkap mod 77 = [4, 18, 59, 73]. Rujukan: Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus m semiprima dengan kedua faktor 4k+3.</p>
  <h4>Keterkaitan</h4><p>Menjadi model alur kerja dasar sebelum kasus dengan faktor 4k+1.</p>
  <h4>Kesalahan umum</h4><p>Melupakan verifikasi bahwa 77 | (x² - 16) untuk kedua pasangan di tengah.</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Kongruensi kuadratis mod 2³ · 5² = 200</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.B ialah studi kasus 2: kongruensi kuadratis mod 2³ · 5² = 200 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan kasus biner e = 3, pengangkatan Hensel ganjil ke 5², dan perakitan CRT untuk 8 akar.</p>
  <h4>Poin bahasan</h4><p>Syarat a ≡ 1 (mod 8), pengangkatan Hensel mod 25, dan idempoten mod 200.</p>
  <h4>Definisi &amp; notasi</h4><p>m = 8 × 25 = 200; N(200) = 4 × 2 = 8 akar bila a ≡ 1 (mod 8) dan a residu mod 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan x² ≡ 49 (mod 200) dari mod 8 dan mod 25 lalu gabungkan ke mod 200.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek: 49 ≡ 1 (mod 8) → [1, 3, 5, 7]; mod 25 → [7, 18]. Gabungan lengkap mod 200 = [7, 43, 57, 93, 107, 143, 157, 193]. Rujukan: Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus a genap mod 200.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4.C, Bab 5.A, dan Bab 6.E dalam satu alur.</p>
  <h4>Kesalahan umum</h4><p>Salah menganggap hanya ada 4 solusi karena hanya ada 2 faktor prima berbeda (2 dan 5).</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Persamaan umum non-murni mod komposit 105</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.C ialah studi kasus 3: persamaan umum non-murni mod komposit 105 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan 2x² + 5x + 1 ≡ 0 (mod 105 = 3 · 5 · 7) dari melengkapi kuadrat hingga 8 akar CRT.</p>
  <h4>Poin bahasan</h4><p>Cek gcd(2a, m) = gcd(4, 105) = 1; pemecahan tiap prima; perakitan 3-faktor CRT.</p>
  <h4>Definisi &amp; notasi</h4><p>m = 3 × 5 × 7; diskriminan Δ = 25 - 8 = 17.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecahkan 2x² + 5x + 1 ≡ 0 secara terpisah mod 3, mod 5, dan mod 7, lalu gabungkan seluruh kombinasi valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Mod 3: []; mod 5: []; mod 7: []. Akar mod 105 = []. Rujukan: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Jika salah satu faktor gagal, langsung berhenti sesuai prinsip Bab 6.C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan utuh Bab 1.B dan Bab 6 secara bersama.</p>
  <h4>Kesalahan umum</h4><p>Melengkapi kuadrat berbeda untuk setiap prima padahal diskriminan Δ = 17 sama untuk ketiganya.</p>
  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Kongruensi bikuadratis mod komposit 65 = 5 · 13</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.D ialah studi kasus 4: kongruensi bikuadratis mod komposit 65 = 5 · 13 dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan x⁴ ≡ 1 (mod 65) secara lengkap untuk memperoleh ke-16 akar bikuadratis.</p>
  <h4>Poin bahasan</h4><p>Integrasi akar satuan orde 4 mod 5 dan mod 13 dengan perkalian 4 × 4 = 16 kombinasi CRT.</p>
  <h4>Definisi &amp; notasi</h4><p>e_5 = 26, e_13 = 40 (26 + 40 = 66 ≡ 1 mod 65).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil {1, 2, 3, 4} mod 5 dan {1, 5, 8, 12} mod 13, hitung 16 pasangan CRT menggunakan simetri ±.</p>
  <h4>Contoh &amp; latihan</h4><p>Ke-16 akar x⁴ ≡ 1 (mod 65) adalah [1, 8, 12, 14, 18, 21, 27, 31, 34, 38, 44, 47, 51, 53, 57, 64]. Rujukan: Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke algoritma pencarian akar bikuadratis komposit untuk pangkat &gt; 1 di kedua faktor.</p>
  <h4>Keterkaitan</h4><p>Memamerkan puncak integrasi Bab 8, Bab 11.C, dan Bab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di 4 akar (±1 dan satu akar satuan) tanpa membentuk seluruh kombinasi silang CRT.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus 5: Audit mandiri dan pipeline komputasi otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18.E ialah studi kasus 5: audit mandiri dan pipeline komputasi otomatis dalam kerangka kongruensi kuadratis dan bikuadratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang alur verifikasi skrip Python untuk menyelesaikan, menghitung ulang, dan menguji sembarang kongruensi kuadratis atau bikuadratis.</p>
  <h4>Poin bahasan</h4><p>Pemisahan fungsi: uji kelayakan, ekstraksi akar prima (Tonelli-Shanks/Atkin), Hensel lifting, CRT, dan assertion uji balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Assertion wajib: assert all((a*x*x + b*x + c) % m == 0 for x in roots) serta verifikasi kardinalitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pseudokode pipa kerja lengkap dan jalankan uji regresi terhadap minimal lima modulus campuran (15, 25, 32, 77, 105).</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa otomatis memverifikasi seluruh contoh pada Buku 16—termasuk 28 pada mod 41, 6 pada Cipolla mod 13, 108 pada mod 343, dan 16 akar bikuadratis mod 65. Rujukan: Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi pemfaktoran untuk modulus kriptografi 2048-bit.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup praktis Buku 16 sekaligus penghubung ke Buku 17 (Simbol Legendre).</p>
  <h4>Kesalahan umum</h4><p>Menguji kebenaran kode hanya pada satu prima kecil berbentuk 4k + 3 sehingga bug pada cabang Tonelli-Shanks dan 2^k tersembunyi.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</li>
  <li>Ireland, K., &amp; Rosen, M. (1990). A Classical Introduction to Modern Number Theory (edisi ke-2). Springer-Verlag.</li>
  <li>Burton, D. M. (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</li>
  <li>Rosen, K. H. (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</li>
  <li>Crandall, R., &amp; Pomerance, C. (2005). Prime Numbers: A Computational Perspective (edisi ke-2). Springer.</li>
  <li>Cohen, H. (1993). A Course in Computational Algebraic Number Theory. Springer.</li>
  <li>Bach, E., &amp; Shallit, J. (1996). Algorithmic Number Theory, Vol. 1: Efficient Algorithms. MIT Press.</li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</li>
  <li>Tonelli, A. (1891). Bemerkung über die Auflösung quadratischer Congruenzen. Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen, 344–346.</li>
  <li>Shanks, D. (1973). Five number-theoretic algorithms. Proceedings of the Second Manitoba Conference on Numerical Mathematics, 51–70.</li>
  <li>Cipolla, M. (1903). Un metodo per la risoluzione della congruenza di secondo grado. Rendiconto dell&#x27;Accademia delle Scienze Fisiche e Matematiche, Napoli, 9, 154–163.</li>
  <li>Gauss, C. F. (1801). Disquisitiones Arithmeticae. Fleischer (terjemahan Clarke, Springer, 1986).</li>
</ul>
