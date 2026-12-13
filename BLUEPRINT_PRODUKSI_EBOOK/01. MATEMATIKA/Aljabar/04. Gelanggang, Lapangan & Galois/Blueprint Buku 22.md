<h1>Lapangan Hingga: Struktur Orde Terhingga dan Polinomial Primitif</h1>
<h2>Daftar Bab Buku 22</h2>
<details>
<summary><h2>Bab 1: Medan prima dan karakteristik</h2></summary>
  <p><strong>Catatan:</strong> Setiap lapangan hingga memiliki karakteristik bilangan prima p yang memaksa hadirnya salinan medan prima F_p sebagai dasar ruang vektor.</p>
  <details>
  <summary><h3>A. Karakteristik positif</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan kanonik dari bilangan bulat ke lapangan hingga pasti memiliki inti tak-nol berbentuk pℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap lapangan hingga K memiliki karakteristik positif berupa bilangan prima p.</p>
  <h4>Poin bahasan</h4><p>• Prinsip rumah merpati pada kelipatan berulang elemen satuan; • kernel homomorfisme gelanggang χ : ℤ → K; • sifat domain integral memaksa pembangkit inti adalah bilangan prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk lapangan hingga K dengan satuan 1_K, definisikan homomorfisme gelanggang χ : ℤ → K melalui χ(n) = n ⋅ 1_K. Bilangan bulat positif terkecil p dengan χ(p) = 0_K disebut karakteristik char(K).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena |K| berhingga, himpunan {1⋅1_K, 2⋅1_K, …} tak mungkin seluruhnya berbeda, sehingga terdapat m lebih dari k ≥ 1 dengan (m − k)⋅1_K = 0_K. (2) Maka ker(χ) = nℤ untuk suatu n ≥ 1. (3) Jika n = ab dengan 1 kurang dari a, b kurang dari n, maka χ(a)χ(b) = χ(n) = 0_K di dalam lapangan K, memaksa χ(a) = 0_K atau χ(b) = 0_K, kontradiksi dengan minimalitas n. Jadi n = p prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lapangan berorde 4, elemen 1 + 1 = 0 sehingga char(𝔽₄) = 2 (bukan 4, karena 2 ⋅ 2 = 4 dan 2 ⋅ 1 = 0). Latihan: Buktikan bahwa pada sebarang lapangan berorde 9, penjumlahan 1 + 1 + 1 harus bernilai 0 sehingga karakteristiknya 3.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas eksistensi dan keprimaan karakteristik lapangan hingga; kongruensi bilangan bulat dasar dirujuk ke cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pagar generalisasi dari Buku 21 Bab 20E menuju Bab 1B. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira karakteristik lapangan berorde p^n adalah p^n itu sendiri, padahal karakteristik selalu bilangan prima p.</p>
  </details>
  <details>
  <summary><h3>B. Injeksi medan prima</h3></summary>
  <p><strong>Catatan:</strong> Teorema isomorfisme pertama memfaktorkan pemetaan kanonik melalui hasil bagi ℤ/pℤ yang isomorfik ke medan prima F_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana pemetaan kanonik χ : ℤ → K memfaktorkan suatu pembenaman injektif dari medan prima F_p ke dalam K.</p>
  <h4>Poin bahasan</h4><p>• Penerapan Teorema Isomorfisme Pertama untuk gelanggang; • keprimaan p menjamin ℤ/pℤ adalah lapangan; • citra Im(χ) sebagai submedan terkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan prima F_p (atau 𝔽_p) didefinisikan sebagai gelanggang hasil bagi ℤ/pℤ untuk bilangan prima p. Citra Im(χ) = {0_K, 1_K, …, (p−1)_K} merupakan submedan dari K.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 1A, ker(χ) = pℤ. (2) Berdasarkan Teorema Isomorfisme Pertama, peta terinduksi χ̄ : ℤ/pℤ → Im(χ) ⊆ K adalah isomorfisme gelanggang. (3) Karena p prima, ℤ/pℤ merupakan lapangan, sehingga Im(χ) adalah submedan dari K yang isomorfik dengan 𝔽_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam K = 𝔽₉ = 𝔽₃[i] (i² = −1 ≡ 2 mod 3), himpunan {0, 1, 2} membentuk submedan prima yang isomorfik dengan ℤ/3ℤ. Latihan: Tunjukkan bahwa setiap submedan L ⊆ K wajib memuat 1_K sehingga otomatis memuat seluruh Im(χ) ≅ 𝔽_p.</p>
  <h4>Batas Cakupan</h4><p>Khusus penyematan medan prima ke lapangan berkarakteristik p; lapangan berkarakteristik nol (memuat ℚ) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memakai hasil Bab 1A untuk mendasari perhitungan ukuran medan prima pada Bab 1C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Menganggap submedan prima 𝔽_p bergantung pada pilihan konstruksi K, padahal seluruh salinannya isomorfik secara tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Ukuran medan prima</h3></summary>
  <p><strong>Catatan:</strong> Setiap kelipatan 0, 1, …, p−1 dari elemen satuan bernilai berbeda sehingga submedan prima berorde tepat p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa submedan prima Im(χ) di dalam lapangan hingga K memiliki tepat p elemen berbeda.</p>
  <h4>Poin bahasan</h4><p>• Sifat injektif χ̄ pada kelas sisa modulo p; • keterkaitan dengan minimalitas p sebagai karakteristik; • penentuan orde lapangan prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan F_p = {k ⋅ 1_K | 0 ≤ k ≤ p − 1} memiliki kardinalitas |F_p| = p bila char(K) = p.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Andaikan a ⋅ 1_K = b ⋅ 1_K untuk 0 ≤ b ≤ a ≤ p − 1. (2) Maka (a − b) ⋅ 1_K = 0_K dengan 0 ≤ a − b ≤ p − 1. (3) Karena p adalah bilangan bulat positif terkecil yang memetakan 1_K ke 0_K, haruslah a − b = 0 sehingga a = b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lapangan berkarakteristik 5, elemen 0, 1, 2⋅1, 3⋅1, 4⋅1 semuanya berbeda dan 5⋅1 = 0, sedangkan invers perkalian 2⋅1 adalah 3⋅1 karena 6⋅1 = 1. Latihan: Tentukan invers perkalian setiap elemen tak-nol di dalam submedan prima 𝔽₇.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada ukuran dan operasi dasar submedan prima F_p.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 1B dan menyiapkan kontras terhadap gelanggang ℤ/p^nℤ di Bab 1D. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis 1 + 1 = 0 pada karakteristik 3, atau lupa mereduksi koefisien ke rentang {0, …, p − 1}.</p>
  </details>
  <details>
  <summary><h3>D. ℤ/pⁿℤ bukan model lapangan umum</h3></summary>
  <p><strong>Catatan:</strong> Untuk n ≥ 2, gelanggang kelas sisa ℤ/p^nℤ memiliki pembagi nol sehingga gagal menjadi lapangan berorde p^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa gelanggang ℤ/pⁿℤ (n ≥ 2) tidak dapat dijadikan model lapangan hingga berorde pⁿ.</p>
  <h4>Poin bahasan</h4><p>• Identifikasi pembagi nol p ⋅ p^{n−1} ≡ 0 (mod pⁿ); • ketiadaan invers perkalian bagi kelipatan p; • perlunya konstruksi hasil bagi gelanggang polinomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima dan n ≥ 2, elemen p̄ ∈ ℤ/pⁿℤ memenuhi p̄ ≠ 0̄ dan p̄^{n−1} ≠ 0̄, namun p̄ ⋅ p̄^{n−1} = 0̄.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa bahwa p̄ ∈ ℤ/pⁿℤ tak nol karena p kurang dari pⁿ. (2) Karena p̄ ⋅ p̄^{n−1} = pⁿ ≡ 0 (mod pⁿ), elemen p̄ adalah pembagi nol. (3) Dalam lapangan, tidak ada elemen tak-nol yang boleh menjadi pembagi nol (sebab andaikan p̄⁻¹ ada, p̄^{n−1} = p̄⁻¹(p̄ⁿ) = 0̄, kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam ℤ/4ℤ, kelas 2 memenuhi 2 ⋅ 2 = 4 ≡ 0 (mod 4) sehingga 2 tidak punya invers; sebaliknya dalam lapangan berorde 4 (𝔽₄), elemen tak-nol α memenuhi α(α + 1) = 1. Latihan: Temukan seluruh pembagi nol di ℤ/9ℤ dan buktikan mengapa ℤ/9ℤ bukan 𝔽₉.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyangkal ℤ/pⁿℤ sebagai lapangan untuk n ≥ 2; konstruksi lapangan sebenarnya dibahas mulai Bab 4 dan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mempertegas batas struktur Bab 1C dan memotivasi pendekatan ruang vektor di Bab 2. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 𝔽₄ adalah ℤ/4ℤ dan 𝔽₈ adalah ℤ/8ℤ—kesalahan konseptual paling sering pada pemula.</p>
  </details>
  <details>
  <summary><h3>E. Karakteristik dan syarat pembenaman</h3></summary>
  <p><strong>Catatan:</strong> Pembenaman antardua lapangan hingga mensyaratkan keduanya berbagi karakteristik prima yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa keberadaan homomorfisme lapangan σ : K → L menuntut char(K) = char(L).</p>
  <h4>Poin bahasan</h4><p>• Pemetaan elemen satuan σ(1_K) = 1_L; • pelestarian kelipatan bulat σ(n⋅1_K) = n⋅1_L; • akibat kemustahilan pembenaman antar-karakteristik berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika σ : K → L adalah homomorfisme lapangan hingga, maka σ injektif, σ(1_K) = 1_L, dan char(K) = char(L).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Misalkan p = char(K). Maka p⋅1_L = p⋅σ(1_K) = σ(p⋅1_K) = σ(0_K) = 0_L. (2) Oleh karena itu char(L) membagi p. (3) Karena p prima dan char(L) lebih dari 1, wajiblah char(L) = p = char(K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tidak ada homomorfisme medan dari 𝔽₄ (char 2) ke 𝔽₉ (char 3) maupun ke 𝔽₂₇ (char 3), karena 2⋅1 = 0 di 𝔽₄ sedangkan 2⋅1 ≠ 0 di 𝔽₉. Latihan: Tunjukkan bahwa 𝔽₄ tidak dapat dibenamkan ke dalam 𝔽₈ meski 4 kurang dari 8, dan jelaskan alasannya lewat dimensi (Bab 2).</p>
  <h4>Batas Cakupan</h4><p>Khusus syarat karakteristik untuk pembenaman; syarat keterbagian derajat dibahas di Bab 16–17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar ke struktur ruang vektor pada Bab 2A. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 1 §1.4; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran lebih kecil (|K| ≤ |L|) sudah cukup untuk membenamkan K ke dalam L.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Orde p pangkat dimensi</h2></summary>
  <p><strong>Catatan:</strong> Setiap lapangan hingga merupakan ruang vektor berdimensi hingga n atas medan primanya F_p, sehingga kardinalitasnya wajib berbentuk p^n.</p>
  <details>
  <summary><h3>A. Basis hingga atas medan prima</h3></summary>
  <p><strong>Catatan:</strong> Himpunan hingga K pasti direntang oleh suatu basis berhingga atas submedan prima F_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa lapangan hingga K merupakan ruang vektor berdimensi hingga atas medan prima F_p.</p>
  <h4>Poin bahasan</h4><p>• Aksi perkalian skalar F_p × K → K; • fakta K berhingga menjamin adanya himpunan perentang hingga; • ekstraksi basis berhingga {v₁, …, v_n}.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika F_p ⊆ K adalah medan prima, maka K adalah F_p-ruang vektor dengan dimensi n = [K : F_p] berhingga (n ≥ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Verifikasi seluruh aksioma ruang vektor bagi K atas F_p langsung dari sifat distributif dan asosiatif lapangan K. (2) Karena K sendiri berhingga, K merentang dirinya sebagai ruang vektor sehingga memiliki basis berhingga {v₁, …, v_n} dengan n = dim_{F_p}(K) ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapangan 𝔽₈ = 𝔽₂(α) dengan α³ + α + 1 = 0 memiliki basis {1, α, α²} atas 𝔽₂ sehingga dim_{𝔽₂}(𝔽₈) = 3. Latihan: Verifikasi bahwa {1, α + 1, α² + α} juga merupakan basis untuk 𝔽₈ atas 𝔽₂.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan konsep basis ruang vektor tanpa membahas dualitas atau produk tensor.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1B–1C ke penghitungan koordinat pada Bab 2B. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penjumlahan dua elemen lapangan adalah penjumlahan vektor, sedangkan perkalian skalar memakai F_p.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung kombinasi linear koordinat</h3></summary>
  <p><strong>Catatan:</strong> Setiap vektor koordinat sepanjang n posisi dengan p pilihan skalar memberi tepat p^n elemen berbeda secara tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa ruang vektor berdimensi n atas F_p memiliki tepat p^n elemen berbeda.</p>
  <h4>Poin bahasan</h4><p>• Ketunggalan representasi ∑ c_i v_i; • pencacahan pilihan koefisien c_i ∈ F_p; • korespondensi bijektif dengan (F_p)^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan basis {v₁, …, v_n} dari K atas F_p, peta φ : (F_p)^n → K, (c₁, …, c_n) ↦ ∑_{i=1}^n c_i v_i adalah bijeksi, sehingga |K| = p^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Surjektivitas φ berasal dari sifat merentang basis. (2) Injektivitas φ berasal dari kebebasan linear: ∑ c_i v_i = ∑ d_i v_i ⇒ ∑ (c_i − d_i) v_i = 0 ⇒ c_i = d_i ∀ i. (3) Karena tiap koordinat c_i memiliki p pilihan di F_p, banyaknya tupel adalah p ⋅ p ⋅ … ⋅ p = p^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk F_p = 𝔽₃ dan basis {1, i} pada 𝔽₉, terdapat 3² = 9 kombinasi a + bi dengan a, b ∈ {0, 1, 2}. Latihan: Berapa banyak elemen berkoordinat terakhir tak-nol pada suatu lapangan berdimensi 4 atas 𝔽₂?</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pencacahan himpunan melalui koordinat linear; struktur perkalian belum dihitung.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2A dan mendasari hukum menara kardinalitas di Bab 2C. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kombinasi linear berbeda dapat menghasilkan elemen sama di dalam basis.</p>
  </details>
  <details>
  <summary><h3>C. Kardinalitas pada menara perluasan</h3></summary>
  <p><strong>Catatan:</strong> Jika F ⊆ E adalah dua lapangan hingga dengan |F| = q dan [E : F] = m, maka |E| = q^m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas rumus kardinalitas dari medan prima ke sembarang perluasan hingga E/F dari lapangan hingga.</p>
  <h4>Poin bahasan</h4><p>• F sebagai ruang dasar dan E sebagai F-ruang vektor berdimensi m; • penghitungan |E| = |F|^m; • konsistensi dengan multiplikativitas derajat [E : F_p] = [E : F][F : F_p].</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan F berorde q = p^d dan E/F berdimensi m = [E : F]. Maka |E| = q^m = p^{dm}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih F-basis {w₁, …, w_m} untuk E. (2) Setiap elemen E ditulis tunggal sebagai ∑_{j=1}^m c_j w_j dengan c_j ∈ F. (3) Karena ada q pilihan untuk setiap c_j, maka |E| = q^m = (p^d)^m = p^{dm}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena [𝔽₁₆ : 𝔽₄] = 2 dan |𝔽₄| = 4, maka |𝔽₁₆| = 4² = 16; sekaligus [𝔽₆₄ : 𝔽₄] = 3 karena 64 = 4³. Latihan: Jika F ⊆ E dengan |F| = 9 dan |E| = 729, tentukan dimensi [E : F].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kardinalitas menara; syarat eksistensi submedan dibahas lengkap di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi Bab 2B dan menjadi prasyarat bagi sifat eksponen multiplikatif di Bab 2D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dimensi pada menara atau menulis |E| = m ⋅ |F| alih-alih |F|^m.</p>
  </details>
  <details>
  <summary><h3>D. Eksponen grup multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Orde grup multiplikatif K^× adalah q − 1, sehingga setiap elemen tak-nol memenuhi x^{q−1} = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan identitas pangkat x^q = x untuk semua elemen x ∈ K pada lapangan berorde q = p^n.</p>
  <h4>Poin bahasan</h4><p>• Grup multiplikatif K^× berorde q − 1; • penerapan Teorema Lagrange pada K^×; • perluasan ke x = 0 menghasilkan x^q = x.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk K lapangan berorde q = p^n, himpunan elemen tak-nol K^× = K \ {0} adalah grup terhadap perkalian berorde |K^×| = q − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena K lapangan, setiap x ∈ K^× punya invers dan tertutup terhadap perkalian. (2) Menurut Teorema Lagrange pada grup hingga K^×, orde tiap x ∈ K^× membagi q − 1, sehingga x^{q−1} = 1. (3) Kalikan kedua ruas dengan x memberi x^q = x bagi seluruh x ∈ K^×, dan untuk x = 0 jelas 0^q = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₈ (q = 8), setiap elemen tak-nol memenuhi x⁷ = 1 dan setiap elemen memenuhi x⁸ = x; misalnya untuk α³ = α + 1, α⁷ = α(α⁶) = α(α² + 1) = α³ + α = 1. Latihan: Verifikasi langsung bahwa (1 + i)⁸ = 1 di 𝔽₉.</p>
  <h4>Batas Cakupan</h4><p>Belum membuktikan bahwa K^× siklik (dibuktikan di Bab 11); hanya memakai Teorema Lagrange.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2B–2C dengan eksistensi akar polinomial pada Bab 4 dan Bab 5. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4><p>Menulis x^q = 1 untuk seluruh elemen K, padahal x = 0 memenuhi 0^q = 0 dan x^{q−1} = 1 hanya berlaku untuk x ≠ 0.</p>
  </details>
  <details>
  <summary><h3>E. Ukuran yang mustahil bagi lapangan hingga</h3></summary>
  <p><strong>Catatan:</strong> Bilangan bulat positif N bukan pangkat prima (memuat ≥ 2 faktor prima berbeda) tidak pernah menjadi orde lapangan hingga mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dan membuktikan bilangan-bilangan yang mustahil menjadi kardinalitas suatu lapangan hingga.</p>
  <h4>Poin bahasan</h4><p>• Teorema dasar aritmetika untuk faktorisasi prima N; • kontradiksi dengan kesimpulan |K| = p^n; • daftar ukuran mustahil kecil (6, 10, 12, 14, 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu bilangan bulat positif N ≥ 2 dapat menjadi orde lapangan hingga hanya jika N = p^n untuk suatu prima p dan n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Andaikan ada lapangan hingga K dengan |K| = N. (2) Menurut Bab 1A, p = char(K) adalah prima tunggal. (3) Menurut Bab 2B, |K| = p^n untuk n = [K : F_p] ≥ 1. (4) Jika N memiliki dua faktor prima berbeda, tidak ada pasangan (p, n) yang memenuhi N = p^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tidak ada lapangan berorde 6, 10, 12, 14, 15, 18, 20, 21, 22, 24, 26, 28, maupun 30; gelanggang ℤ/6ℤ ≅ ℤ/2ℤ × ℤ/3ℤ memiliki pembagi nol (2 ⋅ 3 = 0). Latihan: Tentukan semua bilangan antara 1 sampai 35 yang bisa menjadi orde suatu lapangan hingga.</p>
  <h4>Batas Cakupan</h4><p>Syarat perlu |K| = p^n sudah terbukti; arah cukup (bahwa setiap p^n benar-benar ada) dibuktikan di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menyiapkan konstruksi lapangan berorde p^n di Bab 3–4. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira perkalian langsung dua lapangan 𝔽₂ × 𝔽₃ menghasilkan lapangan berorde 6, padahal hasil kali langsung dua gelanggang tak-nol selalu punya pembagi nol.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Frobenius dan binomial karakteristik p</h2></summary>
  <p><strong>Catatan:</strong> Koefisien binomial tengah habis dibagi prima p sehingga peta pangkat ke-p menjadi automorfisme lapangan berkarakteristik p.</p>
  <details>
  <summary><h3>A. Koefisien binomial tengah habis dibagi p</h3></summary>
  <p><strong>Catatan:</strong> Untuk prima p dan 1 ≤ k ≤ p − 1, pembilang p! memuat faktor p yang tidak dicoret oleh k!(p−k)!.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan p | C(p, k) untuk setiap 1 ≤ k ≤ p − 1 dan prima p.</p>
  <h4>Poin bahasan</h4><p>• Rumus faktorial koefisien binomial C(p, k) = p! / (k!(p−k)!); • sifat keprimaan p membagi hasil kali faktor penyebut; • perluasan pada pangkat p^r.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien binomial C(p, k) = p! / (k!(p−k)!) adalah bilangan bulat untuk 0 ≤ k ≤ p.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis p! = C(p, k) ⋅ k! ⋅ (p − k)!. (2) Jelas p membagi ruas kiri. (3) Karena 1 ≤ k ≤ p − 1, seluruh faktor di k! dan (p − k)! bernilai kurang dari p sehingga saling prima dengan p. (4) Karena p prima, p wajib membagi C(p, k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 5, C(5, 1) = 5, C(5, 2) = 10, C(5, 3) = 10, C(5, 4) = 5 semuanya kelipatan 5, sehingga di karakteristik 5 seluruhnya menjadi 0. Latihan: Periksa langsung bahwa untuk p = 3, seluruh suku tengah pada ekspansi (a + b)³ dan (a + b)⁹ habis dibagi 3.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada keterbagian koefisien binomial oleh p; teorema Lucas lengkap tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung bagi homomorfisme Frobenius di Bab 3B. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat C(n, k) ≡ 0 (mod n) berlaku untuk n bukan prima (misalnya C(4, 2) = 6 ≡ 2 ≠ 0 mod 4).</p>
  </details>
  <details>
  <summary><h3>B. Homomorfisme Frobenius</h3></summary>
  <p><strong>Catatan:</strong> Peta Φ(x) = x^p menghormati penjumlahan dan perkalian pada setiap gelanggang komutatif berkarakteristik p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa peta Frobenius Φ(x) = x^p adalah homomorfisme gelanggang sekaligus F_p-homomorfisme medan.</p>
  <h4>Poin bahasan</h4><p>• Verifikasi Φ(x + y) = Φ(x) + Φ(y) memakai Bab 3A; • sifat komutatif memberi Φ(xy) = Φ(x)Φ(y); • penambatan elemen F_p lewat Teorema Kecil Fermat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada lapangan K berkarakteristik p, peta Frobenius Φ : K → K didefinisikan oleh Φ(x) = x^p.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Menurut Teorema Binomial, (x + y)^p = x^p + ∑_{k=1}^{p−1} C(p, k) x^{p−k} y^k + y^p; karena p | C(p, k) dan char(K) = p, seluruh suku tengah lenyap sehingga (x + y)^p = x^p + y^p. (2) Perkalian: (xy)^p = x^p y^p karena K komutatif. (3) Satuan: 1^p = 1, dan untuk c ∈ F_p berlaku c^p = c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₄ (char 2), untuk x = α dan y = α + 1, (x + y)² = 1² = 1, sedangkan x² + y² = α² + (α + 1)² = (α + 1) + α = 1. Latihan: Hitung (a + bi)³ dalam 𝔽₉ = 𝔽₃[i] dan bandingkan dengan a³ + (bi)³.</p>
  <h4>Batas Cakupan</h4><p>Khusus definisi dan verifikasi sifat homomorfisme; ke-bijektifan dibuktikan di Bab 3C–3D.</p>
  <h4>Keterkaitan</h4><p>Memakai Bab 3A dan mendasari pembuktian injektivitas di Bab 3C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Lang, Algebra Ed. 3 (2002), Bab V §5.</p>
  <h4>Kesalahan umum</h4><p>Memakai identitas (x + y)^p = x^p + y^p pada lapangan berkarakteristik nol seperti ℚ atau ℝ.</p>
  </details>
  <details>
  <summary><h3>C. Injektivitas homomorfisme Frobenius</h3></summary>
  <p><strong>Catatan:</strong> Setiap homomorfisme antara dua medan otomatis injektif karena medan tidak memiliki ideal sejati tak-nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa peta Frobenius Φ : K → K bersifat injektif (satu-satu).</p>
  <h4>Poin bahasan</h4><p>• Kernel ker(Φ) adalah ideal di medan K; • solusi persamaan x^p = 0 hanya x = 0; • bukti alternatif memakai ketiadaan pembagi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel peta Frobenius adalah ker(Φ) = {x ∈ K | x^p = 0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil x ∈ ker(Φ), berarti x^p = 0. (2) Karena K adalah lapangan (tak punya pembagi nol), x^p = 0 memaksa x = 0. (3) Maka ker(Φ) = {0}, yang membuktikan Φ injektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di lapangan tak-hingga berkarakteristik 2, yaitu K = 𝔽₂(t), peta Φ(f(t)) = f(t²) tetap injektif (bila f(t²) = 0 maka f = 0). Latihan: Buktikan injektivitas Φ juga dengan memeriksa jika a^p = b^p maka (a − b)^p = 0 sehingga a = b.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sebarang lapangan berkarakteristik p (hingga maupun tak-hingga).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3B dan membuka perbedaan hingga vs tak-hingga di Bab 3D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Menganggap injektivitas Φ sudah otomatis menjamin Φ surjektif untuk semua medan berkarakteristik p.</p>
  </details>
  <details>
  <summary><h3>D. Surjektivitas pada himpunan berhingga</h3></summary>
  <p><strong>Catatan:</strong> Fungsi injektif dari himpunan berhingga ke dirinya sendiri wajib surjektif, menjadikan Φ automorfisme pada lapangan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa peta Frobenius Φ : K → K surjektif ketika K berhingga dan membedakannya dari medan tak-hingga 𝔽_p(t).</p>
  <h4>Poin bahasan</h4><p>• Prinsip rumah merpati untuk pemetaan injektif K → K pada himpunan hingga; • keberadaan akar pangkat ke-p tunggal ∀ y ∈ K; • contoh kontra medan tak-berhingga 𝔽_p(t).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika K berhingga berkarakteristik p, Φ : K → K injektif dan |K| berhingga memaksa Im(Φ) = K, sehingga Φ ∈ Aut(K/𝔽_p).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 3C, Φ injektif sehingga |Im(Φ)| = |K|. (2) Karena Im(Φ) ⊆ K dan |K| berhingga, tidak ada elemen K yang dapat terlewat: Im(Φ) = K. (3) Jadi setiap y ∈ K punya tepat satu akar ke-p, yakni y^{q/p} karena (y^{q/p})^p = y^q = y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₈ (q = 8, p = 2), akar kuadrat dari α adalah α^{8/2} = α⁴ = α² + α, karena (α² + α)² = α⁴ + α² = (α² + α) + α² = α. Sebaliknya di 𝔽₂(t), t ∉ Im(Φ) = 𝔽₂(t²). Latihan: Hitung akar kuadrat dari seluruh elemen tak-nol di 𝔽₄ dan akar kubik dari 1 + i di 𝔽₉.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan kesempurnaan lapangan hingga; struktur grup Galois siklik lengkap dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2D dan Bab 3C; mendasari iterasi Frobenius di Bab 3E. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap medan berkarakteristik p adalah medan sempurna; medan fungsi rasional 𝔽_p(t) tidak sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Iterasi Frobenius dan pangkat prima</h3></summary>
  <p><strong>Catatan:</strong> Mengulang peta Frobenius k kali menghasilkan automorfisme Φ^k(x) = x^{p^k} yang tetap menambatkan F_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bentuk eksplisit iterasi Frobenius Φ^k(x) dan menunjukkan perilaku identitas pada Φ^n untuk |K| = p^n.</p>
  <h4>Poin bahasan</h4><p>• Komposisi iterasi Φ^k(x) = x^{p^k}; • sifat (x + y)^{p^k} = x^{p^k} + y^{p^k}; • Φ^n = id_K saat |K| = p^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k ≥ 1, iterasi ke-k dari Φ adalah Φ^k(x) = x^{p^k}, dan Φ^0 = id_K.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Induksi pada k: Φ^{k+1}(x) = Φ(Φ^k(x)) = (x^{p^k})^p = x^{p^{k+1}}. (2) Karena Φ adalah F_p-automorfisme, komposisi Φ^k juga F_p-automorfisme. (3) Jika |K| = q = p^n, maka menurut Bab 2D berlaku Φ^n(x) = x^{p^n} = x ∀ x ∈ K, sehingga Φ^n = id_K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₈ (p = 2, n = 3), untuk α³ = α + 1: Φ(α) = α²; Φ²(α) = α⁴ = α² + α; Φ³(α) = (α² + α)² = α⁴ + α² = α, sehingga Φ³ = id. Latihan: Tunjukkan bahwa pada 𝔽₁₆, pemetaan x ↦ x⁴ adalah automorfisme kuadrat dari Frobenius dan carilah medan tetapnya.</p>
  <h4>Batas Cakupan</h4><p>Belum membuktikan bahwa Φ berorde tepat n (tanpa ada k kurang dari n dengan Φ^k = id); dibuktikan di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan memperlengkapi alat untuk membuktikan eksistensi lapangan p^n di Bab 4. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Menulis Φ^k(x) = x^{kp} alih-alih x^{p^k}.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Eksistensi semua pangkat prima</h2></summary>
  <p><strong>Catatan:</strong> Untuk setiap bilangan prima p dan n ≥ 1, himpunan akar polinomial X^{p^n} − X di medan pemecahnya membentuk lapangan berorde tepat p^n.</p>
  <details>
  <summary><h3>A. Pemisahan akar dengan turunan formal</h3></summary>
  <p><strong>Catatan:</strong> Turunan formal dari X^{p^n} − X atas F_p bernilai −1 yang tak punya akar bersama dengan polinomial asalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa polinomial f(X) = X^{p^n} − X ∈ 𝔽_p[X] dapat dipisahkan sehingga memiliki tepat p^n akar berbeda di medan pemecahnya.</p>
  <h4>Poin bahasan</h4><p>• Penghitungan turunan formal f'(X) = p^n X^{p^n − 1} − 1; • reduksi koefisien p^n ≡ 0 (mod p) menghasilkan f'(X) = −1; • kesimpulan fpb(f, f') = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan q = p^n dan f(X) = X^q − X ∈ 𝔽_p[X]. Turunan formalnya adalah f'(X) = q X^{q−1} − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Di dalam 𝔽_p[X], karena p | q = p^n, maka q ⋅ 1 = 0 sehingga f'(X) = −1. (2) Karena f'(X) = −1 adalah polinomial konstan tak-nol, fpb(f(X), f'(X)) = 1. (3) Oleh karena itu f(X) tidak memiliki akar berulang di medan pemecahnya E, sehingga himpunan akar S = {α ∈ E | α^q = α} berjumlah tepat |S| = q = p^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 2, n = 2, f(X) = X⁴ − X ∈ 𝔽₂[X] memiliki turunan f'(X) = 4X³ − 1 = 1 (dalam 𝔽₂), sehingga X⁴ − X = X(X + 1)(X² + X + 1) punya tepat 4 akar berbeda di 𝔽₄. Latihan: Buktikan hal yang sama untuk X⁹ − X ∈ 𝔽₃[X] dan faktorkan ke polinomial tak-tereduksi atas 𝔽₃.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan |S| = p^n berbeda; bukti bahwa S adalah submedan ada di Bab 4B–4C.</p>
  <h4>Keterkaitan</h4><p>Memakai konsep turunan formal dari Buku 20 Bab 12 dan mengawali bukti eksistensi di Bab 4B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap turunan X^q − X adalah qX^{q−1} − 1 ≠ −1 karena lupa mereduksi koefisien q = p^n modulo p.</p>
  </details>
  <details>
  <summary><h3>B. Ketertutupan penjumlahan dan pengurangan</h3></summary>
  <p><strong>Catatan:</strong> Karena Frobenius iterasi ke-n merupakan homomorfisme medan, himpunan titik tetapnya otomatis tertutup terhadap tambah dan kurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa himpunan akar S = {α ∈ E | α^q = α} memuat 0, 1, dan tertutup terhadap penjumlahan serta lawan aditif.</p>
  <h4>Poin bahasan</h4><p>• Verifikasi 0^q = 0 dan 1^q = 1; • penggunaan identitas (α + β)^{p^n} = α^{p^n} + β^{p^n} (Bab 3E); • ketertutupan lawan aditif (−α)^q = −(α^q).</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam medan pemecah E dari X^q − X atas 𝔽_p, S = {α ∈ E | Φ^n(α) = α} adalah himpunan titik tetap iterasi Frobenius Φ^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jelas 0^q = 0 dan 1^q = 1, sehingga 0, 1 ∈ S. (2) Ambil α, β ∈ S (yakni α^q = α dan β^q = β). Menurut Bab 3E, (α + β)^q = α^q + β^q = α + β, maka α + β ∈ S. (3) Untuk pengurangan, (−α)^q = (−1)^q α^q; jika p ganjil (−1)^{p^n} = −1, jika p = 2 maka −1 = 1 di E, sehingga (−α)^q = −α dan α − β ∈ S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada p = 3, q = 9, jika α⁹ = α dan β⁹ = β di E, maka (α − β)⁹ = α⁹ + (−1)⁹ β⁹ = α − β sehingga α − β juga akar X⁹ − X. Latihan: Buktikan S tertutup terhadap penjumlahan langsung dengan induksi pada (α + β)^{p^k} = α^{p^k} + β^{p^k} tanpa mengasumsikan hasil Bab 3E.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada struktur grup aditif (S, +).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3E dan Bab 4A menuju ketertutupan perkalian di Bab 4C. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kasus p = 2 untuk (−1)^{p^n} = −1 saat membuktikan ketertutupan lawan aditif.</p>
  </details>
  <details>
  <summary><h3>C. Ketertutupan perkalian dan invers</h3></summary>
  <p><strong>Catatan:</strong> Sifat multiplikatif pangkat ke-q memastikan produk dan kebalikan dua akar X^q − X tetap menjadi akar X^q − X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa himpunan akar S tertutup terhadap perkalian dan invers perkalian sehingga S membentuk submedan berorde q = p^n.</p>
  <h4>Poin bahasan</h4><p>• Identitas (αβ)^q = α^q β^q; • identitas (α⁻¹)^q = (α^q)⁻¹ untuk α ≠ 0; • kesimpulan |S| = p^n adalah lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk α, β ∈ S dengan β ≠ 0, berlaku (αβ)^q = αβ dan (β⁻¹)^q = β⁻¹ di dalam medan E.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena E komutatif, (αβ)^q = α^q β^q = αβ, sehingga αβ ∈ S. (2) Jika α ∈ S \ {0}, maka (α⁻¹)^q = (α^q)⁻¹ = α⁻¹, sehingga α⁻¹ ∈ S. (3) Digabung dengan Bab 4B, S adalah submedan dari E. (4) Dari Bab 4A, |S| = p^n, membuktikan eksistensi lapangan berorde p^n ∀ prima p dan n ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 2, n = 3 (q = 8), himpunan akar X⁸ − X membentuk submedan S berorde 8; jika α⁸ = α ≠ 0 maka (α⁻¹)⁸ = (α⁸)⁻¹ = α⁻¹ sehingga α⁻¹ = α⁶ tetap di S. Latihan: Tunjukkan bahwa himpunan S juga tertutup terhadap pembagian oleh elemen tak-nol di S.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan eksistensi lapangan berorde p^n; minimalitas E = S dibahas di Bab 4D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4B dan mendasari identifikasi E = S pada Bab 4D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap S langsung sama dengan E tanpa memeriksa apakah E dibangkitkan oleh akar-akar X^q − X.</p>
  </details>
  <details>
  <summary><h3>D. Minimalitas medan pemecah</h3></summary>
  <p><strong>Catatan:</strong> Karena seluruh akar X^q − X sudah termuat di S dan S adalah submedan yang memuat F_p, medan pemecah E tepat sama dengan S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa medan pemecah E dari X^{p^n} − X atas 𝔽_p tepat berimpit dengan submedan S (tidak lebih besar).</p>
  <h4>Poin bahasan</h4><p>• Definisi medan pemecah sebagai medan terkecil yang memuat F_p dan seluruh akar; • fakta S memuat F_p dan seluruh akar ⇒ E ⊆ S; • kesimpulan E = S dan |E| = p^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan pemecah E dari f(X) = X^{p^n} − X atas 𝔽_p adalah 𝔽_p(α₁, …, α_{p^n}) tempat f terpecah linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Menurut definisi, S ⊆ E karena E memuat seluruh akar f. (2) Di sisi lain, S adalah submedan dari E (Bab 4B–4C) yang memuat seluruh akar f dan memuat 𝔽_p (karena c^{p^n} = c ∀ c ∈ 𝔽_p). (3) Karena E medan terkecil yang memuat 𝔽_p dan seluruh akar f, wajiblah E ⊆ S. Jadi E = S dan |E| = p^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Medan pemecah X⁴ − X atas 𝔽₂ tidak lebih besar dari S = {0, 1, α, α + 1}, melainkan tepat S berorde 4; tidak mungkin punya derajat 8. Latihan: Tunjukkan bahwa jika L adalah sebarang medan pemecah f(X) = X^q − X atas 𝔽_p, maka [L : 𝔽_p] = n.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan eksistensi abstrak 𝔽_{p^n}; keunikan hingga isomorfisme dibuktikan di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup pembuktian eksistensi dan menjadi fondasi langsung bagi Bab 5A–5B. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan pemecah X^q − X bisa berorde lebih besar daripada q seperti pada polinomial umum berderajat q.</p>
  </details>
  <details>
  <summary><h3>E. Batas pilihan representasi konkret</h3></summary>
  <p><strong>Catatan:</strong> Bukti eksistensi via medan pemecah menjamin keberadaan 𝔽_{p^n}, namun belum memberi polinomial tak-tereduksi berderajat n secara algoritmis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari keterbatasan bukti medan pemecah yang bersifat eksistensial sehingga tetap memerlukan polinomial tak-tereduksi untuk komputasi nyata.</p>
  <h4>Poin bahasan</h4><p>• Perbedaan eksistensi teoretis (X^q − X) vs konstruksi komputasional (𝔽_p[x]/(f)); • biaya mencari polinomial tak-tereduksi berderajat n; • pengantar ke model kuosien Bab 6.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti Bab 4A–4D adalah bukti eksistensi non-konstruktif atas medan pemecah X^{p^n} − X, sedangkan model komputasional membutuhkan f(x) ∈ 𝔽_p[x] tak-tereduksi berderajat n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Memecah X^{p^n} − X langsung berderajat p^n tidak praktis bila n besar (misal p = 2, n = 10 memberi derajat 1024). (2) Untuk menghitung di 𝔽_{p^n}, kita cukup menemukan satu polinomial tak-tereduksi f(x) berderajat n lalu memakai hasil bagi 𝔽_p[x]/(f(x)). (3) Eksistensi f(x) semacam itu akan dijamin oleh struktur siklik 𝔽_{p^n}^× di Bab 11–12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 𝔽₁₆ (2⁴ = 16), kita tidak memfaktorkan X¹⁶ − X berderajat 16 secara mentah, melainkan cukup memakai modulus kuartik tak-tereduksi x⁴ + x + 1. Latihan: Jelaskan mengapa bukti medan pemecah belum langsung memberi tahu apakah 𝔽₁₆ memiliki polinomial primitif berderajat 4.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan batas praktis konstruksi; teknik uji ketaktereduksian dan faktorisasi X^{q^n} − X dibahas di Bab 9 dan Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka jembatan ke keunikan (Bab 5) serta representasi kuosien (Bab 6). Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1 &amp; §2.5; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira membuktikan eksistensi 𝔽_{p^n} otomatis memberi tahu polinomial mana yang tak-tereduksi berderajat n.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Keunikan hingga isomorfisme</h2></summary>
  <p><strong>Catatan:</strong> Dua lapangan hingga berorde sama p^n selalu merupakan medan pemecah X^{p^n} − X atas F_p, sehingga keduanya pasti isomorfik.</p>
  <details>
  <summary><h3>A. Semua elemen menjadi akar X^q − X</h3></summary>
  <p><strong>Catatan:</strong> Setiap elemen pada sebarang lapangan hingga berorde q = p^n memenuhi persamaan X^q − X = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan identitas grup multiplikatif (Bab 2D) dengan pemfaktoran polinomial X^q − X atas lapangan K sembarang berorde q.</p>
  <h4>Poin bahasan</h4><p>• Setiap α ∈ K adalah akar X^q − X; • teorema faktor memaksa (X − α) membagi X^q − X; • keterpecahan penuh X^q − X = ∏_{α ∈ K} (X − α) di K[X].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang lapangan K berorde q = p^n, setiap elemen α ∈ K memenuhi α^q − α = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Menurut Bab 2D, α^q = α ∀ α ∈ K. (2) Maka (X − α) | (X^q − X) di dalam K[X] untuk setiap α ∈ K. (3) Karena ke-q elemen K berbeda dan berjumlah tepat sama dengan derajat X^q − X, maka X^q − X = ∏_{α ∈ K} (X − α) di K[X].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas K = 𝔽₄ = {0, 1, α, α+1}, hasil kali X(X−1)(X−α)(X−α−1) = X(X+1)(X²+X+1) = X⁴ + X = X⁴ − X di 𝔽₂[X]. Latihan: Verifikasi langsung bahwa ∏_{c ∈ 𝔽₅} (X − c) = X⁵ − X di 𝔽₅[X].</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan X^q − X terpecah linear di K[X]; statusnya sebagai medan pemecah dibuktikan di Bab 5B.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2D dengan langkah keunikan di Bab 5B. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan elemen 0 ke dalam hasil kali faktor linear sehingga hanya mendapat polinomial berderajat q − 1.</p>
  </details>
  <details>
  <summary><h3>B. Sebarang model adalah medan pemecah</h3></summary>
  <p><strong>Catatan:</strong> Karena seluruh akar X^q − X tepat membentuk himpunan K, maka K merupakan medan pemecah X^q − X atas F_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap lapangan hingga K berorde q = p^n adalah medan pemecah polinomial X^q − X atas medan primanya F_p.</p>
  <h4>Poin bahasan</h4><p>• Pemecahan penuh X^q − X di K[X] (Bab 5A); • pembangkitan oleh akar: F_p(seluruh akar) = F_p(K) = K; • kesimpulan K medan pemecah.</p>
  <h4>Definisi &amp; notasi</h4><p>K disebut medan pemecah bagi f(X) ∈ F_p[X] jika f terpecah linear di K[X] dan K = F_p(akar-akar f).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 5A, X^q − X = ∏_{α ∈ K} (X − α) terpecah menjadi faktor linear di K[X]. (2) Submedan terkecil di K yang memuat F_p dan seluruh akar X^q − X adalah F_p(K) = K sendiri. (3) Maka K adalah medan pemecah X^q − X atas F_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baik model K₁ = 𝔽₂[x]/(x³ + x + 1) maupun model K₂ = 𝔽₂[y]/(y³ + y² + 1) sama-sama merupakan medan pemecah X⁸ − X atas 𝔽₂. Latihan: Tunjukkan bahwa 𝔽₃[x]/(x² + 1) dan 𝔽₃[y]/(y² + y + 2) keduanya medan pemecah X⁹ − X atas 𝔽₃.</p>
  <h4>Batas Cakupan</h4><p>Khusus identifikasi status medan pemecah tanpa membuktikan isomorfismenya secara langsung (di Bab 5C).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5A dan mendasari Teorema Keunikan Medan Pemecah di Bab 5C. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua konstruksi polinomial tak-tereduksi berbeda berderajat n menghasilkan dua lapangan berorde p^n yang tidak sama.</p>
  </details>
  <details>
  <summary><h3>C. Isomorfisme antar dua model berorde sama</h3></summary>
  <p><strong>Catatan:</strong> Berdasarkan keunikan medan pemecah (Buku 20 Bab 11), dua lapangan hingga berorde sama pasti isomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap dua lapangan hingga K₁ dan K₂ dengan |K₁| = |K₂| = p^n saling isomorfik.</p>
  <h4>Poin bahasan</h4><p>• Kesamaan medan prima F_p ⊆ K₁ dan F_p' ⊆ K₂ lewat Bab 1B; • penerapan Keunikan Medan Pemecah pada X^{p^n} − X; • kesimpulan notasi tunggal 𝔽_{p^n}.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika |K₁| = |K₂| = p^n, terdapat isomorfisme medan φ : K₁ → K₂ yang memperluas isomorfisme medan prima F_p ≅ F_p'.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kedua medan K₁ dan K₂ berkarakteristik p sehingga memuat salinan F_p yang isomorfik (Bab 1B). (2) Menurut Bab 5B, K₁ dan K₂ sama-sama medan pemecah X^{p^n} − X atas F_p. (3) Menurut Teorema Keunikan Medan Pemecah (Buku 20 Bab 11), terdapat isomorfisme medan φ : K₁ ≃ K₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 𝔽₃[x]/(x² + 1) (akar i) isomorfik ke 𝔽₃[y]/(y² + y + 2) (akar β) melalui φ(i) = β + 2, karena (β + 2)² + 1 = β² + 4β + 5 ≡ (−β − 2) + β + 2 = 0 (mod 3). Latihan: Verifikasi isomorfisme φ : 𝔽₂[x]/(x³+x+1) → 𝔽₂[y]/(y³+y²+1) yang mengirim α ↦ β + 1.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan eksistensi isomorfisme; ketidakkanonikan (pilihan automorfisme) dibahas di Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 20 Bab 11 dengan Bab 5B dan menjustifikasi notasi 𝔽_q. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Menyangka isomorfisme antara dua model lapangan hingga berorde p^n bersifat tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakkanonikan dan automorfisme</h3></summary>
  <p><strong>Catatan:</strong> Isomorfisme φ : K₁ → K₂ tidak tunggal apabila n ≥ 2 karena dapat dikomposisikan dengan automorfisme Frobenius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa isomorfisme antara dua model 𝔽_{p^n} berjumlah tepat n (tidak tunggal untuk n ≥ 2).</p>
  <h4>Poin bahasan</h4><p>• Pilihan pemetaan generator ke salah satu dari n akar konjugat; • komposisi φ dengan Φ^k ∈ Aut(K₂/𝔽_p); • implikasi saat melakukan identifikasi model.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika φ : K₁ → K₂ isomorfisme, maka Φ^k ∘ φ (untuk k = 0, 1, …, n − 1) juga merupakan isomorfisme yang berbeda bila n ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Misalkan K₁ = 𝔽_p(α) dengan polinomial minimal m(x) berderajat n. (2) Karena K₂ isomorfik ke K₁ dan Galois atas 𝔽_p, m(x) punya tepat n akar berbeda di K₂. (3) Setiap akar memberi isomorfisme berbeda φ_k : K₁ → K₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk φ : 𝔽₂[x]/(x²+x+1) → 𝔽₂[y]/(y²+y+1), terdapat 2 isomorfisme: φ₁(α) = β dan φ₂(α) = β + 1 = β². Latihan: Tuliskan ketiga isomorfisme berbeda antara 𝔽₂[x]/(x³+x+1) dan 𝔽₂[y]/(y³+y²+1).</p>
  <h4>Batas Cakupan</h4><p>Menekankan ketidakkanonikan isomorfisme; struktur grup Aut(𝔽_{p^n}/𝔽_p) dibuktikan lengkap di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5C dan mengantar ke konvensi penulisan 𝔽_q di Bab 5E. Sumber: Lang, Algebra Ed. 3 (2002), Bab V §5; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ada satu isomorfisme 'alami' di antara dua model polinomial berbeda tanpa memilih akar rujukan.</p>
  </details>
  <details>
  <summary><h3>E. Konvensi notasi GF(q) dan F_q</h3></summary>
  <p><strong>Catatan:</strong> Karena seluruh lapangan berorde q = p^n isomorfik, literatur menotasikan kelas isomorfismenya secara tunggal sebagai F_q atau GF(q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penggunaan notasi standar 𝔽_q dan GF(q) beserta syarat penyematan representasi konkret saat berhitung.</p>
  <h4>Poin bahasan</h4><p>• Asal istilah Galois Field GF(q); • pemakaian 𝔽_q untuk teori abstrak vs 𝔽_p[x]/(f) untuk komputasi; • kewaspadaan terhadap ketergantungan basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi 𝔽_q atau GF(q) (untuk q = p^n) merujuk pada lapangan hingga unik hingga isomorfisme yang memiliki tepat q elemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saat membuktikan sifat abstrak (orde, submedan, jumlah solusi), cukup tulis 𝔽_q. (2) Saat melakukan perhitungan aritmetika eksplisit (perkalian, invers, logaritma diskret), wajib tetapkan polinomial modulus f(x) tak-tereduksi berderajat n sehingga 𝔽_q ≅ 𝔽_p[x]/(f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pernyataan '𝔽₈ memiliki 6 elemen primitif' bersifat invarian (tidak bergantung model), sedangkan pernyataan 'α = x + (f) memenuhi α³ = α + 1' bergantung pada pilihan f(x) = x³ + x + 1. Latihan: Bedakan mana di antara pernyataan berikut yang bergantung model pada 𝔽₁₆: (a) |𝔽₁₆^×| = 15, (b) α⁴ + α = 1.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 dengan konvensi notasi yang dipakai hingga Bab 21.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori keunikan abstrak (Bab 5) menuju model kuosien konkret (Bab 6). Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan koordinat dari dua polinomial modulus berbeda seolah-olah representasi vektornya sama.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Hasil bagi tak-tereduksi dan koordinat</h2></summary>
  <p><strong>Catatan:</strong> Gelanggang hasil bagi 𝔽_p[x]/(f) untuk f tak-tereduksi berderajat n memberikan model komputasi nyata bagi 𝔽_{p^n} melalui sisa pembagian polinomial.</p>
  <details>
  <summary><h3>A. Basis sisa pembagian polinomial</h3></summary>
  <p><strong>Catatan:</strong> Setiap kelas sisa di 𝔽_p[x]/(f) terwakili tunggal oleh polinomial berderajat kurang dari n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kelas sisa {1, α, …, α^{n−1}} (dengan α = x + (f)) membentuk 𝔽_p-basis bagi 𝔽_p[x]/(f).</p>
  <h4>Poin bahasan</h4><p>• Algoritma pembagian di 𝔽_p[x]; • ketunggalan polinomial sisa r(x) berderajat ≤ n − 1; • korespondensi dengan basis pangkat {1, α, …, α^{n−1}}.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan f(x) ∈ 𝔽_p[x] tak-tereduksi berderajat n dan α = x̄ = x + (f), setiap elemen 𝔽_p[x]/(f) ditulis tunggal sebagai ∑_{i=0}^{n−1} c_i α^i dengan c_i ∈ 𝔽_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk sembarang g(x) ∈ 𝔽_p[x], bagi g(x) dengan f(x): g(x) = q(x)f(x) + r(x) dengan r(x) = 0 atau deg(r) ≤ n − 1. (2) Maka ḡ = r̄ = ∑_{i=0}^{n−1} c_i α^i. (3) Jika ∑ c_i α^i = 0, maka f(x) | ∑ c_i x^i; karena deg(∑ c_i x^i) kurang dari deg(f), wajiblah seluruh c_i = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₂[x]/(x³ + x + 1) (n = 3), polinomial x⁴ + x² + 1 dibagi x³ + x + 1 bersisa x² + x + (x² + 1)? Hitung: x⁴ + x² + 1 = x(x³ + x + 1) + (x + 1), sehingga kelas sisanya adalah α + 1 dengan vektor koordinat (1, 1, 0). Latihan: Tentukan vektor koordinat kelas sisa x⁵ + x² di 𝔽₂[x]/(x³ + x + 1).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas basis dan representasi kanonik; operasi aritmetika dibahas di Bab 6B–6D.</p>
  <h4>Keterkaitan</h4><p>Menerapkan model kuosien dari Buku 20 Bab 5 ke lapangan hingga. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 1 §1.3 &amp; Bab 2 §2.5.</p>
  <h4>Kesalahan umum</h4><p>Menulis polinomial berderajat ≥ n tanpa mereduksinya memakai relasi f(α) = 0.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan dan pengurangan koordinat</h3></summary>
  <p><strong>Catatan:</strong> Operasi tambah dan kurang di 𝔽_p[x]/(f) dilakukan komponen demi komponen modulo p tanpa memicu reduksi polinomial f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penjumlahan dan pengurangan elemen 𝔽_{p^n} dalam representasi koordinat vektor atas 𝔽_p.</p>
  <h4>Poin bahasan</h4><p>• Penjumlahan polinomial sisa tidak menaikkan derajat; • reduksi koefisien modulo p; • keterpadanan dengan penjumlahan vektor di (𝔽_p)^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk u = ∑_{i=0}^{n−1} a_i α^i dan v = ∑_{i=0}^{n−1} b_i α^i, u ± v = ∑_{i=0}^{n−1} ((a_i ± b_i) mod p) α^i.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlahkan atau kurangkan koefisien yang bersesuaian pada pangkat α^i yang sama. (2) Reduksi setiap koefisien hasil ke {0, …, p − 1} modulo p. (3) Karena derajat maksimum tetap ≤ n − 1, tidak perlu pembagian oleh f(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₃[x]/(x² + 1), (2 + i) + (2 + 2i) = (2+2 mod 3) + (1+2 mod 3)i = 1 + 0i = 1, dan (1 + i) − (2 + 2i) = 2 + 2i. Di karakteristik 2 (𝔽₄, 𝔽₈, 𝔽₁₆), penjumlahan dan pengurangan identik (operasi XOR bit). Latihan: Hitung (2α² + α + 1) − (α² + 2α + 2) di 𝔽₃[x]/(x³ + 2x + 1).</p>
  <h4>Batas Cakupan</h4><p>Khusus operasi aditif; perkalian dibahas di Bab 6C.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6A dan kontras dengan operasi perkalian di Bab 6C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5.</p>
  <h4>Kesalahan umum</h4><p>Melakukan 'carry' (pinjaman/simpanan) antar-koordinat seperti penjumlahan bilangan bulat biasa.</p>
  </details>
  <details>
  <summary><h3>C. Perkalian polinomial dan reduksi modulo f</h3></summary>
  <p><strong>Catatan:</strong> Hasil kali dua polinomial berderajat kurang dari n dapat mencapai derajat 2n − 2 sehingga wajib direduksi modulo f(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hasil kali dua elemen 𝔽_{p^n} dengan mengalikan polinomial lalu mengambil sisa pembagian terhadap modulus f(x).</p>
  <h4>Poin bahasan</h4><p>• Perkalian polinomial biasa di 𝔽_p[x] dengan koefisien modulo p; • aturan substitusi f(α) = 0 atau pembagian bersusun oleh f(x); • reduksi bertahap dari pangkat tertinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk u(α), v(α) ∈ 𝔽_p[x]/(f), hasil kalinya adalah r(α) dengan r(x) = (u(x)v(x)) mod f(x), yakni deg(r) kurang dari n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kalikan u(x) dan v(x) sebagai polinomial di 𝔽_p[x], reduksi tiap koefisien modulo p. (2) Jika deg(u⋅v) ≥ n, bagi u(x)v(x) dengan f(x) (atau substitusikan α^n dengan suku berderajat lebih rendah dari f(α) = 0 secara berulang) hingga diperoleh sisa berderajat ≤ n − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₂[x]/(x³ + x + 1) (α³ = α + 1), hitung (α² + α)(α² + 1) = α⁴ + α³ + α² + α. Substitusi α⁴ = α² + α dan α³ = α + 1 memberi (α² + α) + (α + 1) + α² + α = α + 1. Latihan: Hitung hasil kali (2α + 1)(α + 2) di 𝔽₃[x]/(x² + x + 2).</p>
  <h4>Batas Cakupan</h4><p>Khusus perkalian berbasis polinomial; tabel logaritma Zech dibahas sebagai catatan efisiensi di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6A–6B dan mendasari pencarian invers di Bab 6D. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan koordinat demi koordinat (u_i v_i) secara langsung seperti penjumlahan vektor.</p>
  </details>
  <details>
  <summary><h3>D. Invers perkalian lewat algoritma Bézout</h3></summary>
  <p><strong>Catatan:</strong> Karena f tak-tereduksi dan deg(u) kurang dari deg(f), fpb(u, f) = 1 sehingga algoritma Euclid diperluas menghasilkan invers u⁻¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung invers perkalian elemen tak-nol u(α) ∈ 𝔽_p[x]/(f) menggunakan algoritma Euclid diperluas pada polinomial.</p>
  <h4>Poin bahasan</h4><p>• Keprimaan f menjamin fpb(u(x), f(x)) = 1; • pencarian pasangan a(x), b(x) ∈ 𝔽_p[x] sehingga a(x)u(x) + b(x)f(x) = 1; • verifikasi a(α)⋅u(α) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Bézout di 𝔽_p[x]: untuk 0 ≠ u(x) dengan deg(u) kurang dari deg(f) dan f tak-tereduksi, ∃ a(x), b(x) ∈ 𝔽_p[x] dengan a(x)u(x) + b(x)f(x) = 1, sehingga u(α)⁻¹ = a(α).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan pembagian berulang f(x) terhadap u(x) di 𝔽_p[x] sampai sisa konstan tak-nol c ∈ 𝔽_p^×. (2) Lakukan substitusi balik untuk menulis c = A(x)u(x) + B(x)f(x). (3) Kalikan dengan c⁻¹ ∈ 𝔽_p untuk mendapat a(x) = c⁻¹ A(x); reduksi a(x) mod f(x) memberi u(α)⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cari invers u(α) = α² + 1 di 𝔽₂[x]/(x³ + x + 1). Bagi x³ + x + 1 oleh x² + 1: hasil bagi x, sisa 1! Jadi (x³ + x + 1) = x(x² + 1) + 1 ⇒ x(x² + 1) ≡ 1 (mod x³ + x + 1), sehingga (α² + 1)⁻¹ = α. Cek: α(α² + 1) = α³ + α = (α + 1) + α = 1. Latihan: Gunakan Euclid diperluas untuk mencari (α + 1)⁻¹ di 𝔽₃[x]/(x² + x + 2).</p>
  <h4>Batas Cakupan</h4><p>Khusus invers berbasis Bézout; metode pangkat (u^{q−2}) dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi operasi lapangan pada Bab 6C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 1 §1.3 &amp; Bab 2 §2.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil Bézout dengan konstanta sisa c ∈ 𝔽_p^× ketika p ≥ 3.</p>
  </details>
  <details>
  <summary><h3>E. Polinomial tereduksi menghasilkan gelanggang bukan medan</h3></summary>
  <p><strong>Catatan:</strong> Jika modulus f(x) tereduksi menjadi g(x)h(x), maka kelas ḡ dan h̄ adalah pembagi nol tak-nol di 𝔽_p[x]/(f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa 𝔽_p[x]/(f) gagal menjadi lapangan apabila f(x) dapat difaktorkan menjadi dua faktor berderajat ≥ 1.</p>
  <h4>Poin bahasan</h4><p>• Faktorisasi f(x) = g(x)h(x) dengan deg(g), deg(h) ≥ 1; • ḡ ≠ 0 dan h̄ ≠ 0 namun ḡ ⋅ h̄ = 0; • akibat pada kegagalan invers.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f(x) = g(x)h(x) di 𝔽_p[x] dengan 1 ≤ deg(g), deg(h) kurang dari deg(f), maka 𝔽_p[x]/(f) memiliki pembagi nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena deg(g) kurang dari deg(f) dan deg(h) kurang dari deg(f), f tidak membagi g maupun h, sehingga ḡ ≠ 0̄ dan h̄ ≠ 0̄ di 𝔽_p[x]/(f). (2) Namun ḡ ⋅ h̄ = (gh) mod f = f̄ = 0̄. (3) Jadi 𝔽_p[x]/(f) bukan domain integral, apalagi lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₂[x]/(x² + 1), karena x² + 1 = (x + 1)², elemen x̄ + 1 ≠ 0 memenuhi (x̄ + 1)² = 0 sehingga tak punya invers; jadi 𝔽₂[x]/(x² + 1) bukan 𝔽₄. Latihan: Temukan pembagi nol di dalam 𝔽₃[x]/(x² + 2).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan syarat mutlak ketaktereduksian modulus; klasifikasi gelanggang hasil bagi umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mengkontraskan Bab 6A–6D dengan kasus gagal; paralel dengan Bab 1D. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Memakai polinomial tereduksi sembarang berderajat n (seperti x^n − 1) untuk membangun 𝔽_{p^n}.</p>
  </details>
  <details>
  <summary><h3>F. Representasi angka bukan operasi bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Pengkodean elemen 𝔽_{2^n} sebagai bilangan bulat biner 0..2^n−1 hanyalah label vektor; perkalian polinomial tanpa carry berbeda total dari perkalian integer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan representasi biner/integer sebagai label koordinat dari aritmetika polinomial lapangan hingga yang bebas carry.</p>
  <h4>Poin bahasan</h4><p>• Pemetaan label ∑ c_i 2^i ↔ ∑ c_i α^i; • perbedaan tambah (XOR) vs tambah integer (carry); • perbedaan kali bebas-carry mod f(x) vs kali mod 2^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p = 2, elemen ∑_{i=0}^{n−1} c_i α^i sering dikodekan sebagai integer N = ∑_{i=0}^{n−1} c_i 2^i, namun operasinya tetap polinomial modulo (2, f(x)).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Penjumlahan dua label di 𝔽_{2^n} adalah XOR bitwise (a ⊕ b), bukan a + b. (2) Perkalian dua label di 𝔽_{2^n} adalah perkalian bebas-carry (carry-less multiplication) lalu reduksi XOR oleh bit modulus f(x), bukan (a × b) mod 2^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₄ = 𝔽₂[x]/(x² + x + 1), label α adalah 2 (biner 10) dan α + 1 adalah 3 (biner 11). Penjumlahan di 𝔽₄: 10 ⊕ 11 = 01 (nilai 1), bukan 2 + 3 = 5. Perkalian: α ⋅ (α + 1) = 1 (label 1), bukan 2 × 3 = 6. Latihan: Hitung label biner hasil (α² + 1) + (α² + α) dan (α² + 1) ⋅ α di 𝔽₈ = 𝔽₂[x]/(x³ + x + 1).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 dengan peringatan representasi komputasional tanpa masuk ke arsitektur perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan menjadi dasar penulisan ringkas tabel pada Bab 7–8. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung aritmetika 𝔽_{2^n} dengan penjumlahan dan perkalian bilangan bulat biasa.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Aritmetika lengkap F4</h2></summary>
  <p><strong>Catatan:</strong> Membangun tabel tambah, tabel kali, invers, dan peta Frobenius secara penuh pada lapangan terkecil bukan-prima 𝔽₄.</p>
  <details>
  <summary><h3>A. Ketaktereduksian modulus x² + x + 1</h3></summary>
  <p><strong>Catatan:</strong> Satu-satunya polinomial kuadratik tanpa akar di 𝔽₂ adalah x² + x + 1 sehingga tepat menghasilkan 𝔽₄.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa f(x) = x² + x + 1 adalah satu-satunya polinomial kuadratik tak-tereduksi atas 𝔽₂.</p>
  <h4>Poin bahasan</h4><p>• Daftar 4 polinomial monik kuadratik di 𝔽₂[x]; • uji akar x = 0 dan x = 1; • kesimpulan f(x) = x² + x + 1 tak-tereduksi tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Atas 𝔽₂, polinomial berderajat 2 atau 3 tak-tereduksi jika dan hanya jika tidak mempunyai akar di 𝔽₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Keempat polinomial monik berderajat 2 di 𝔽₂[x] adalah x², x² + 1, x² + x, x² + x + 1. (2) Uji akar: f(0) = 0 pada x² dan x² + x; f(1) = 1 + 1 = 0 pada x² + 1; sedangkan f(x) = x² + x + 1 memberi f(0) = 1 ≠ 0 dan f(1) = 1 + 1 + 1 = 1 ≠ 0. (3) Jadi x² + x + 1 satu-satunya kuadratik tak-tereduksi atas 𝔽₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena x² + 1 = (x + 1)² memiliki akar x = 1 di 𝔽₂, ia tereduksi; hanya x² + x + 1 yang bebas akar di 𝔽₂ sehingga 𝔽₄ ≅ 𝔽₂[x]/(x² + x + 1). Latihan: Sebutkan keempat elemen 𝔽₄ dalam basis {1, α} dengan α² = α + 1.</p>
  <h4>Batas Cakupan</h4><p>Khusus derajat 2 atas 𝔽₂; uji derajat lebih tinggi dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6A pada kasus n = 2, p = 2 menuju tabel tambah di Bab 7B. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Menganggap x² + 1 tak-tereduksi di 𝔽₂[x] karena terbiasa dengan x² + 1 tak-tereduksi di ℝ[x].</p>
  </details>
  <details>
  <summary><h3>B. Tabel penjumlahan lengkap F4</h3></summary>
  <p><strong>Catatan:</strong> Grup aditif (𝔽₄, +) isomorfik terhadap grup Klein V₄ ≅ ℤ/2ℤ × ℤ/2ℤ karena setiap elemen berorde aditif 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel Cayley penjumlahan 4 × 4 untuk 𝔽₄ dan memverifikasi struktur grup aditifnya.</p>
  <h4>Poin bahasan</h4><p>• Daftar elemen {0, 1, α, α + 1}; • reduksi koefisien modulo 2 (x + x = 0); • struktur (𝔽₄, +) ≅ ℤ/2ℤ × ℤ/2ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan basis {1, α}, keempat elemen 𝔽₄ adalah 0, 1, α, dan β = α + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung setiap pasangan dengan aturan 1 + 1 = 0 dan α + α = 0. (2) Diperoleh: 1 + α = α + 1, 1 + (α + 1) = α, dan α + (α + 1) = 1. (3) Setiap elemen tak-nol merupakan lawannya sendiri (x + x = 0), sehingga grup aditif (𝔽₄, +) ≅ V₄ (bukan siklik ℤ/4ℤ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baris α pada tabel tambah 𝔽₄ adalah [α, α + 1, 0, 1] dan baris α + 1 adalah [α + 1, α, 1, 0]. Verifikasi: (α + 1) + α = 2α + 1 = 1. Latihan: Tunjukkan bahwa {0, α} merupakan subgrup aditif berorde 2 dari (𝔽₄, +), namun bukan submedan dari 𝔽₄.</p>
  <h4>Batas Cakupan</h4><p>Khusus operasi penjumlahan pada 𝔽₄.</p>
  <h4>Keterkaitan</h4><p>Menggunakan Bab 6B pada kasus 𝔽₄ dan menyiapkan tabel perkalian di Bab 7C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Mengira grup aditif (𝔽₄, +) isomorfik dengan ℤ/4ℤ.</p>
  </details>
  <details>
  <summary><h3>C. Tabel perkalian elemen tak-nol F4</h3></summary>
  <p><strong>Catatan:</strong> Grup multiplikatif 𝔽₄^× berorde 3 bersifat siklik dan dibangkitkan oleh α maupun α + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perkalian penuh 𝔽₄^× = {1, α, α + 1} memakai relasi reduksi α² = α + 1.</p>
  <h4>Poin bahasan</h4><p>• Reduksi α² = α + 1; • penghitungan α(α + 1) = α² + α = 1 dan (α + 1)² = α² + 1 = α; • struktur 𝔽₄^× ≅ ℤ/3ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam 𝔽₄ = 𝔽₂[α]/(α² + α + 1), relasi dasar perkalian adalah α² = α + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) α ⋅ 1 = α dan (α + 1) ⋅ 1 = α + 1. (2) α ⋅ α = α² = α + 1. (3) α ⋅ (α + 1) = α² + α = (α + 1) + α = 1. (4) (α + 1)² = α² + 2α + 1 = (α + 1) + 0 + 1 = α. (5) Karena α³ = α ⋅ α² = α(α + 1) = 1, maka 𝔽₄^× = ⟨α⟩ ≅ ℤ/3ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabel kali 𝔽₄^× atas baris [1, α, α + 1]: baris 1 memberi [1, α, α + 1]; baris α memberi [α, α + 1, 1]; baris α + 1 memberi [α + 1, 1, α]. Latihan: Cek sifat distributif α ⋅ (1 + (α + 1)) = α ⋅ 1 + α ⋅ (α + 1) langsung dari tabel Bab 7B dan 7C.</p>
  <h4>Batas Cakupan</h4><p>Khusus operasi perkalian 𝔽₄^×.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7B dan mendasari penentuan invers di Bab 7D. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa α² = −α − 1 = α + 1 di karakteristik 2, sehingga keliru menulis α² = −α − 1 tanpa mereduksi tanda.</p>
  </details>
  <details>
  <summary><h3>D. Invers perkalian eksplisit pada F4</h3></summary>
  <p><strong>Catatan:</strong> Di 𝔽₄^× yang berorde 3, invers setiap elemen non-identitas adalah kuadratnya sendiri: α⁻¹ = α + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan invers perkalian setiap elemen tak-nol di 𝔽₄ baik melalui tabel maupun melalui pangkat x^{q−2}.</p>
  <h4>Poin bahasan</h4><p>• Pembacaan invers dari tabel Bab 7C; • rumus umum x⁻¹ = x^{4−2} = x²; • verifikasi via Bézout.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x ∈ 𝔽₄^×, x³ = 1 sehingga x⁻¹ = x².</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) 1⁻¹ = 1. (2) α⁻¹ = α² = α + 1, cek: α(α + 1) = 1. (3) (α + 1)⁻¹ = (α + 1)² = α. (4) Bandingkan dengan Bézout pada x² + x + 1 = x(x + 1) + 1 ⇒ x(x + 1) ≡ 1 (mod x² + x + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan persamaan (α + 1) ⋅ z = α di 𝔽₄: kalikan kedua ruas dengan (α + 1)⁻¹ = α untuk memperoleh z = α ⋅ α = α + 1. Verifikasi: (α + 1)(α + 1) = α. Latihan: Selesaikan sistem linear 2 × 2 di 𝔽₄: αx + y = 1 dan x + (α + 1)y = α.</p>
  <h4>Batas Cakupan</h4><p>Khusus invers di 𝔽₄.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6D dan Bab 7C, serta menyiapkan analisis Frobenius di Bab 7E. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Mengira α⁻¹ = −α = α di 𝔽₄ (mengacaukan invers aditif dengan invers multiplikatif).</p>
  </details>
  <details>
  <summary><h3>E. Aksi Frobenius dan konjugat pada F4</h3></summary>
  <p><strong>Catatan:</strong> Peta Frobenius Φ(x) = x² menambatkan 0 dan 1 serta mempertukarkan kedua akar x² + x + 1 yakni α ↔ α + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung aksi peta Frobenius Φ(x) = x² pada seluruh 4 elemen 𝔽₄ dan memverifikasi himpunan titik tetapnya.</p>
  <h4>Poin bahasan</h4><p>• Evaluasi Φ(0), Φ(1), Φ(α), Φ(α + 1); • permutasi dua akar polinomial minimal x² + x + 1; • verifikasi Φ² = id dan medan tetap 𝔽₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Automorfisme Frobenius pada 𝔽₄/𝔽₂ adalah Φ(x) = x².</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Φ(0) = 0, Φ(1) = 1. (2) Φ(α) = α² = α + 1. (3) Φ(α + 1) = (α + 1)² = α. (4) Jadi Φ bertindak sebagai transposisi (α  α + 1), berorde 2, dan himpunan titik tetapnya tepat {0, 1} = 𝔽₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jumlah dua konjugat α + Φ(α) = α + (α + 1) = 1 ∈ 𝔽₂ (jejak), dan hasil kalinya α ⋅ Φ(α) = α(α + 1) = 1 ∈ 𝔽₂ (norma), tepat koefisien x² + x + 1 = (x − α)(x − α²). Latihan: Verifikasi bahwa Φ(α ⋅ (α + 1)) = Φ(α) ⋅ Φ(α + 1) dan Φ(α + (α + 1)) = Φ(α) + Φ(α + 1).</p>
  <h4>Batas Cakupan</h4><p>Menutup dossier lengkap 𝔽₄ sebagai acuan konkret bagi lapangan berorde lebih besar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar ke konstruksi 𝔽₈ dan 𝔽₉ pada Bab 8. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira ada elemen ketiga selain 0 dan 1 di 𝔽₄ yang tetap di bawah peta kuadrat x ↦ x².</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Model F8 dan F9</h2></summary>
  <p><strong>Catatan:</strong> Konstruksi eksplisit lapangan berorde 8 dan 9 memperlihatkan perbedaan generator medan biasa dengan elemen primitif multiplikatif.</p>
  <details>
  <summary><h3>A. Modulus kubik tak-tereduksi untuk F8</h3></summary>
  <p><strong>Catatan:</strong> Dari delapan polinomial monik kubik atas 𝔽₂, tepat dua yang bebas akar di 𝔽₂ sehingga tak-tereduksi: x³ + x + 1 dan x³ + x² + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi seluruh polinomial kubik tak-tereduksi atas 𝔽₂ dan memilih modulus x³ + x + 1 untuk memodelkan 𝔽₈.</p>
  <h4>Poin bahasan</h4><p>• Uji akar 0 dan 1 pada polinomial derajat 3 atas 𝔽₂; • mengapa ketiadaan akar cukup untuk derajat 3; • penulisan 8 elemen 𝔽₈ dalam basis {1, α, α²}.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial kubik atas 𝔽_p tak-tereduksi ⇔ tidak memiliki akar di 𝔽_p (karena faktor derajat 3 pasti memuat faktor berderajat 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Polinomial monik berderajat 3 di 𝔽₂[x] harus berkonstanta 1 agar x = 0 bukan akar, menyisakan 4 kandidat: x³+1, x³+x+1, x³+x²+1, x³+x²+x+1. (2) Evaluasi x = 1: x³+1 → 0 dan x³+x²+x+1 → 0, sedangkan x³+x+1 → 1 dan x³+x²+1 → 1. (3) Jadi tepat ada 2 kubik tak-tereduksi atas 𝔽₂; pilih f(x) = x³ + x + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 𝔽₈ = 𝔽₂[x]/(x³ + x + 1), kedelapan elemennya adalah 0, 1, α, α + 1, α², α² + 1, α² + α, dan α² + α + 1 dengan relasi reduksi α³ = α + 1. Latihan: Faktorkan x³ + x² + x + 1 dan x³ + 1 di dalam 𝔽₂[x].</p>
  <h4>Batas Cakupan</h4><p>Khusus pemilihan modulus 𝔽₈; tabel pangkat dibahas di Bab 8B.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7A ke derajat 3 dan menyiapkan perhitungan pangkat 𝔽₈^× di Bab 8B. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa syarat 'tanpa akar' cukup hanya untuk derajat 2 dan 3, tidak untuk derajat ≥ 4.</p>
  </details>
  <details>
  <summary><h3>B. Generator multiplikatif dan tabel pangkat F8</h3></summary>
  <p><strong>Catatan:</strong> Karena |𝔽₈^×| = 7 adalah bilangan prima, setiap elemen tak-nol selain 1 otomatis berorde 7 dan membangkitkan seluruh 𝔽₈^×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel pangkat α^1 hingga α^7 di 𝔽₈ = 𝔽₂[x]/(x³ + x + 1) dan memanfaatkannya untuk perkalian serta invers cepat.</p>
  <h4>Poin bahasan</h4><p>• Penghitungan berurutan α^k menggunakan α³ = α + 1; • konfirmasi α⁷ = 1; • perkalian dan invers instan lewat penjumlahan eksponen modulo 7.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk α akar x³ + x + 1, peta eksponensial k ↦ α^k adalah isomorfisme grup (ℤ/7ℤ, +) ≃ (𝔽₈^×, ⋅).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) α¹ = α; α² = α²; α³ = α + 1; α⁴ = α² + α. (2) α⁵ = α³ + α² = α² + α + 1. (3) α⁶ = α³ + α² + α = (α + 1) + α² + α = α² + 1. (4) α⁷ = α³ + α = (α + 1) + α = 1. (5) Setiap perkalian berubah menjadi penjumlahan indeks mod 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menghitung (α² + α)(α² + α + 1) di 𝔽₈, baca tabel: α⁴ ⋅ α⁵ = α⁹ = α²! Invers (α² + 1)⁻¹ = (α⁶)⁻¹ = α¹ = α. Latihan: Susun tabel pangkat serupa untuk model 𝔽₈' = 𝔽₂[y]/(y³ + y² + 1) dan hitung (β² + β)⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Khusus komputasi pangkat 𝔽₈^×.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8A dan membandingkannya dengan kasus 𝔽₉ (orde 8 bukan prima) di Bab 8C–8D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1 &amp; §2.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat 'semua elemen selain 0 dan 1 adalah generator multiplikatif' berlaku pada 𝔽₉ atau 𝔽₁₆.</p>
  </details>
  <details>
  <summary><h3>C. Modulus kuadratik untuk F9</h3></summary>
  <p><strong>Catatan:</strong> Atas 𝔽₃, polinomial x² + 1 tidak mempunyai akar sehingga membangun 𝔽₉ ≅ 𝔽₃[i] secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tiga polinomial kuadratik monik tak-tereduksi atas 𝔽₃ dan membangun model 𝔽₉ = 𝔽₃[x]/(x² + 1).</p>
  <h4>Poin bahasan</h4><p>• Pengujian seluruh kuadrat di 𝔽₃: 0² = 0, 1² = 1, 2² = 1 (jadi −1 = 2 bukan kuadrat); • daftar 3 polinomial kuadratik tak-tereduksi atas 𝔽₃; • aritmetika 𝔽₃[i] dengan i² = 2 ≡ −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam 𝔽₃ = {0, 1, 2}, himpunan kuadrat adalah {0, 1}; karena 2 = −1 bukan kuadrat, x² + 1 tak-tereduksi atas 𝔽₃.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji x² + 1 di x = 0, 1, 2: hasilnya 1, 2, 2 (semuanya ≠ 0 mod 3). (2) Dua polinomial monik kuadratik tak-tereduksi lainnya adalah x² + x + 2 dan x² + 2x + 2 (masing-masing memberi nilai ≠ 0 di 0, 1, 2). (3) Dengan i = x + (x² + 1), setiap elemen 𝔽₉ berbentuk a + bi (a, b ∈ 𝔽₃) dengan i² = −1 = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 𝔽₉ = 𝔽₃[i], (1 + 2i)(2 + i) = 2 + 5i + 2i² = 2 + 2i − 2 = 2i (mod 3). Invers (1 + i)⁻¹: kalikan dengan konjugat (1 − i)/(1² + 1²) = (1 + 2i)/2 = 2(1 + 2i) = 2 + i. Latihan: Verifikasi bahwa (1 + i)(2 + i) = 1 di 𝔽₃[i].</p>
  <h4>Batas Cakupan</h4><p>Khusus konstruksi modulus kuadratik 𝔽₉; analisis orde elemennya dibahas di Bab 8D–8E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6 pada p = 3, n = 2 dan menyiapkan kontras di Bab 8D. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira x² + 2 tak-tereduksi atas 𝔽₃, padahal x² + 2 ≡ x² − 1 = (x − 1)(x + 1) (mod 3).</p>
  </details>
  <details>
  <summary><h3>D. Generator medan belum tentu primitif</h3></summary>
  <p><strong>Catatan:</strong> Elemen i pada 𝔽₉ = 𝔽₃[i] membangkitkan seluruh medan secara aditif-aljabar, tetapi hanya berorde multiplikatif 4 (bukan 8).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengertian generator medan (𝔽_p(α) = 𝔽_{p^n}) dari elemen primitif multiplikatif (⟨α⟩ = 𝔽_{p^n}^×) melalui contoh i ∈ 𝔽₉.</p>
  <h4>Poin bahasan</h4><p>• Fakta 𝔽₃(i) = 𝔽₉ (berderajat 2); • perhitungan orde multiplikatif i: i¹ = i, i² = 2, i³ = 2i, i⁴ = 1; • kegagalan i membangkitkan 𝔽₉^× yang berorde 8.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen α ∈ 𝔽_q disebut generator medan jika 𝔽_p(α) = 𝔽_q, sedangkan α disebut elemen primitif jika ord(α) = q − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pada 𝔽₉ = 𝔽₃[i], jelas 𝔽₃(i) = 𝔽₉ sehingga i adalah generator medan. (2) Namun pangkat perkalian i hanya menghasilkan subgrup berorde 4: {1, i, 2, 2i} ⊂ 𝔽₉^×. (3) Elemen 1 + i atau 2 + i tidak pernah muncul sebagai pangkat i, sehingga i bukan elemen primitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial minimal i atas 𝔽₃ adalah x² + 1 yang bukan polinomial primitif karena akarnya berorde 4 alih-alih 8; hal yang sama terjadi pada x⁴ + x³ + x² + x + 1 di 𝔽₁₆ yang akarnya berorde 5 alih-alih 15. Latihan: Tentukan orde multiplikatif 2 ∈ 𝔽₉^× dan 2i ∈ 𝔽₉^×.</p>
  <h4>Batas Cakupan</h4><p>Mengungkap perbedaan konseptual krusial; kriteria umum elemen primitif dibahas di Bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 8C dan mengantar ke konstruksi elemen primitif 𝔽₉ di Bab 8E. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap akar polinomial tak-tereduksi berderajat n otomatis berorde q − 1.</p>
  </details>
  <details>
  <summary><h3>E. Membangun elemen primitif dari kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Mengombinasikan elemen berorde 4 (i) dan berorde 2 (2) tidak cukup jika tidak diuji; kombinasi 1 + i di 𝔽₉ ternyata berorde penuh 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan elemen primitif berorde 8 di 𝔽₉ = 𝔽₃[i] dan memverifikasi polinomial minimal primitifnya.</p>
  <h4>Poin bahasan</h4><p>• Penghitungan pangkat γ = 1 + i di 𝔽₉; • verifikasi γ⁴ = 2 ≠ 1 dan γ⁸ = 1; • penentuan polinomial minimal γ atas 𝔽₃.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk membuktikan ord(γ) = 8 di 𝔽₉^×, cukup menunjukkan γ⁸ = 1 dan γ⁴ ≠ 1 (karena satu-satunya pembagi maksimal sejati dari 8 adalah 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji γ = 1 + i: γ¹ = 1 + i; γ² = 1 + 2i + i² = 2i. (2) γ⁴ = (2i)² = 4i² = −1 = 2 ≠ 1. (3) γ⁸ = 2² = 4 = 1. (4) Jadi ord(1 + i) = 8, sehingga ⟨1 + i⟩ = 𝔽₉^×. (5) Hitung polinomial minimalnya: (x − (1 + i))(x − (1 − i)) = (x − 1)² + 1 = x² − 2x + 2 = x² + x + 2 ∈ 𝔽₃[x].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keempat elemen primitif 𝔽₉ = 𝔽₃[i] adalah 1 + i, 1 + 2i, 2 + i, dan 2 + 2i (pangkat ganjil dari 1 + i), yang berpasangan menjadi akar dua polinomial primitif x² + x + 2 dan x² + 2x + 2. Latihan: Hitung seluruh pangkat (1 + i)^k untuk k = 1, …, 8 dan cocokkan dengan tabel invers di 𝔽₉.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 dengan contoh konkret sebelum menguji ketaktereduksian secara umum di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8D dan menjadi prasyarat uji orde penuh di Bab 12. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1 &amp; Bab 3 §3.1; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira ord(a ⋅ b) selalu sama dengan kpk(ord(a), ord(b)) bila salah satu faktor bukan berorde saling prima, atau lupa menguji γ⁴ ≠ 1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Pengujian ketaktereduksian lapangan hingga</h2></summary>
  <p><strong>Catatan:</strong> Menguji ketaktereduksian polinomial berderajat n ≥ 4 atas 𝔽_q tidak cukup hanya mengecek akar; wajib menguji faktor berderajat hingga ⌊n/2⌋ atau memakai kriteria fpb(f, x^{q^k} − x).</p>
  <details>
  <summary><h3>A. Uji faktor linear hanya cukup hingga derajat tiga</h3></summary>
  <p><strong>Catatan:</strong> Polinomial berderajat 2 atau 3 yang tereduksi pasti memuat minimal satu faktor linear sehingga punya akar di 𝔽_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kesetaraan antara ketaktereduksian dan ketiadaan akar di 𝔽_q khusus untuk polinomial berderajat 2 dan 3.</p>
  <h4>Poin bahasan</h4><p>• Pemisahan derajat faktor d₁ + d₂ = n dengan d₁ ≤ d₂; • kasus n = 2 (1+1) dan n = 3 (1+2); • pengujian seluruh elemen 𝔽_q.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f(x) ∈ 𝔽_q[x] dengan deg(f) ∈ {2, 3}, f tak-tereduksi atas 𝔽_q ⇔ f(c) ≠ 0 untuk setiap c ∈ 𝔽_q.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika f punya akar c ∈ 𝔽_q, maka (x − c) | f(x) sehingga f tereduksi. (2) Sebaliknya jika f = gh dengan 1 ≤ deg(g) ≤ deg(h), maka deg(g) ≤ ⌊n/2⌋ = 1 untuk n = 2, 3. (3) Jadi deg(g) = 1 dan akarnya berada di 𝔽_q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas 𝔽₅, f(x) = x³ + x + 1 memenuhi f(0)=1, f(1)=3, f(2)=11≡1, f(3)=31≡1, f(4)=69≡4 (tak pernah 0 mod 5), sehingga f tak-tereduksi atas 𝔽₅. Latihan: Tentukan apakah x³ + 2x + 1 tak-tereduksi atas 𝔽₃ dan atas 𝔽₅.</p>
  <h4>Batas Cakupan</h4><p>Khusus derajat 2 dan 3; batas kegagalan metode ini pada derajat ≥ 4 dibahas di Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi uji Bab 7A dan Bab 8A ke medan dasar 𝔽_q umum. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §23 &amp; §33.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan uji 'tanpa akar berarti tak-tereduksi' untuk polinomial berderajat 4 atau lebih.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa kuartik memerlukan uji faktor kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Polinomial berderajat 4 dapat terpecah menjadi hasil kali dua kuadratik tak-tereduksi sehingga tidak punya akar sama sekali di 𝔽_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan contoh kontra polinomial kuartik tanpa akar di 𝔽_q yang tetap tereduksi, dan merumuskan uji faktor hingga derajat ⌊n/2⌋.</p>
  <h4>Poin bahasan</h4><p>• Pemecahan 4 = 2 + 2 menjadi dua kuadratik tak-tereduksi; • contoh (x² + x + 1)² = x⁴ + x² + 1 di 𝔽₂[x]; • daftar faktor tak-tereduksi berderajat ≤ ⌊n/2⌋.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial f(x) ∈ 𝔽_q[x] berderajat n ≥ 4 tereduksi jika dan hanya jika f terbagi oleh suatu polinomial tak-tereduksi berderajat d dengan 1 ≤ d ≤ ⌊n/2⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa bahwa f tidak punya akar di 𝔽_q (menyingkirkan faktor d = 1). (2) Untuk n = 4, periksa apakah f habis dibagi oleh salah satu polinomial kuadratik tak-tereduksi atas 𝔽_q (untuk q = 2, hanya x² + x + 1). (3) Jika tidak terbagi oleh satu pun, f pasti tak-tereduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas 𝔽₂, f(x) = x⁴ + x² + 1 memenuhi f(0) = 1 dan f(1) = 1 (tak punya akar di 𝔽₂), namun x⁴ + x² + 1 = (x² + x + 1)² tereduksi! Sebaliknya x⁴ + x + 1 tidak habis dibagi x² + x + 1 (sisa 1) dan tanpa akar, sehingga tak-tereduksi. Latihan: Periksa apakah x⁴ + x² + x + 1 tak-tereduksi atas 𝔽₂.</p>
  <h4>Batas Cakupan</h4><p>Praktis untuk derajat kecil (n ≤ 6 atas 𝔽₂, 𝔽₃); untuk n atau q besar dibutuhkan kriteria fpb pada Bab 9C.</p>
  <h4>Keterkaitan</h4><p>Menjawab celah Bab 9A dan memotivasi uji Rabin berbasis fpb di Bab 9C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 4 §4.1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan x⁴ + x² + 1 tak-tereduksi atas 𝔽₂ hanya karena f(0) = 1 dan f(1) = 1.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria fpb terhadap X^{q^k} minus X</h3></summary>
  <p><strong>Catatan:</strong> Karena X^{q^k} − X adalah hasil kali semua polinomial tak-tereduksi berderajat membagi k, uji fpb(f, X^{q^k} − X) mendeteksi seluruh faktor berderajat ≤ k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kriteria Rabin untuk ketaktereduksian polinomial berderajat n atas 𝔽_q menggunakan fpb(f(x), x^{q^k} − x).</p>
  <h4>Poin bahasan</h4><p>• Sifat X^{q^k} − X memuat tepat seluruh faktor tak-tereduksi berderajat d | k (dikutip/dibuktikan penuh di Bab 20); • pengujian k = 1, …, ⌊n/2⌋; • efisiensi dengan reduksi pangkat modular.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial f(x) ∈ 𝔽_q[x] berderajat n ≥ 2 tak-tereduksi ⇔ fpb(f(x), x^{q^k} − x) = 1 untuk semua 1 ≤ k ≤ ⌊n/2⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika f tereduksi, f punya faktor tak-tereduksi g berderajat d ≤ ⌊n/2⌋. (2) Setiap akar g berada di 𝔽_{q^d} sehingga memenuhi x^{q^d} = x, artinya g | (x^{q^d} − x) dan fpb(f, x^{q^d} − x) ≠ 1. (3) Sebaliknya jika seluruh fpb bernilai 1 untuk 1 ≤ k ≤ ⌊n/2⌋, f tak punya faktor berderajat ≤ ⌊n/2⌋ sehingga tak-tereduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji f(x) = x⁴ + x + 1 atas 𝔽₂ (n = 4, ⌊n/2⌋ = 2): hitung x² mod f = x², sehingga fpb(f, x² − x) = 1; hitung x⁴ mod f = x + 1, maka x⁴ − x ≡ 1 (mod f) sehingga fpb(f, x⁴ − x) = fpb(f, 1) = 1. Jadi f tak-tereduksi! Latihan: Gunakan metode ini untuk menguji f(x) = x⁴ + x³ + x² + x + 1 atas 𝔽₂.</p>
  <h4>Batas Cakupan</h4><p>Memakai fakta bahwa g tak-tereduksi berderajat d membagi x^{q^d} − x (pembuktian tuntas pada Bab 20A–20B).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi Bab 9B ke algoritma uji umum yang dipercepat di Bab 9D. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.2 &amp; Bab 4 §4.1; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung x^{q^k} − x sebagai polinomial penuh sebelum membagi oleh f(x), yang langsung meledakkan memori bila q^k besar.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung pangkat modular x^{q^k} mod f</h3></summary>
  <p><strong>Catatan:</strong> Pangkat x^{q^k} mod f dihitung secara berulang dengan komposisi/pemangkatan berulang (repeated squaring) tanpa pernah membentuk polinomial berderajat q^k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan algoritma pemangkatan modular polinomial untuk menghitung x^{q^k} mod f(x) secara efisien.</p>
  <h4>Poin bahasan</h4><p>• Pemangkatan berulang (binary exponentiation) modulo f(x); • iterasi x^{q^{k+1}} = (x^{q^k})^q mod f(x); • reduksi fpb akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisikan r₀(x) = x dan secara rekursif r_k(x) = (r_{k−1}(x))^q mod f(x) berderajat kurang dari n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pada langkah k, hitung (r_{k−1}(x))^q mod f(x) menggunakan pemangkatan biner dalam O(log q) perkalian polinomial mod f. (2) Hitung fpb(f(x), r_k(x) − x) dengan algoritma Euclid. (3) Untuk uji Rabin yang lebih ringkas, cukup memeriksa fpb(f, x^{q^{n/p_i}} − x) = 1 bagi pembagi prima p_i | n dan memastikan f | (x^{q^n} − x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas 𝔽₃ (q = 3), uji f(x) = x³ + 2x + 1 (n = 3, cukup cek k = 1): r₁(x) = x³ mod f = x + 2. Hitung fpb(x³ + 2x + 1, (x + 2) − x) = fpb(x³ + 2x + 1, 2) = 1 ⇒ tak-tereduksi! Latihan: Hitung r₁(x) = x² mod f dan r₂(x) = x⁴ mod f untuk f(x) = x⁵ + x² + 1 atas 𝔽₂.</p>
  <h4>Batas Cakupan</h4><p>Khusus aspek algoritmis uji ketaktereduksian polinomial; faktorisasi Berlekamp/Cantor-Zassenhaus penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9C secara komputasional dan membedakannya dari uji probabilistik di Bab 9E. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 4 §4.1–4.2; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan reduksi modulo f(x) di setiap langkah pemangkatan berulang.</p>
  </details>
  <details>
  <summary><h3>E. Sertifikat deterministik versus uji probabilistik</h3></summary>
  <p><strong>Catatan:</strong> Kriteria fpb memberikan bukti deterministik mutlak (sertifikat), sedangkan pengambilan polinomial acak hanya mengandalkan peluang kerapatan ~1/n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kepastian uji Rabin deterministik dengan strategi acak-lalu-uji untuk menemukan polinomial tak-tereduksi berderajat n.</p>
  <h4>Poin bahasan</h4><p>• Kepadatan polinomial tak-tereduksi monik berderajat n mendekati q^n / n; • peran uji deterministik sebagai sertifikat akhir; • larangan mengklaim tak-tereduksi tanpa sertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya polinomial monik tak-tereduksi berderajat n atas 𝔽_q adalah I_q(n) = (1/n) ∑_{d|n} μ(n/d) q^d ≈ q^n / n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bila memilih polinomial monik acak berderajat n atas 𝔽_q, peluang mendapat yang tak-tereduksi kira-kira 1/n (misal 1/10 untuk derajat 10). (2) Namun uji acak wajib diikuti sertifikat deterministik Bab 9C–9D agar status ketaktereduksiannya terjamin 100% (bukan tebakan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 4 atas 𝔽₂, ada 2⁴ = 16 polinomial monik berderajat 4, dan tepat I₂(4) = (16 − 4)/4 = 3 di antaranya tak-tereduksi (peluang 3/16 ≈ 18,75%). Latihan: Hitung perkiraan jumlah polinomial tak-tereduksi berderajat 5 atas 𝔽₂ memakai rumus I₂(5) = (2⁵ − 2)/5.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9; penurunan rumus I_q(n) secara penuh dibuktikan pada Bab 20C–20D.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan menyiapkan analisis polinomial minimal melalui orbit Frobenius pada Bab 10. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.2 &amp; Bab 4 §4.1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebuah polinomial pasti tak-tereduksi hanya karena tidak habis dibagi 2 atau 3 faktor kecil tanpa menyelesaikan uji hingga ⌊n/2⌋.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Orbit Frobenius dan polinomial minimal</h2></summary>
  <p><strong>Catatan:</strong> Polinomial minimal elemen α ∈ 𝔽_{q^n} atas 𝔽_q dibentuk langsung dari hasil kali faktor linear atas orbit Frobenius {α, α^q, …, α^{q^{d−1}}}.</p>
  <details>
  <summary><h3>A. Orbit Frobenius berhingga</h3></summary>
  <p><strong>Catatan:</strong> Karena |𝔽_{q^n}| berhingga dan Φ_q^n = id, orbit elemen α di bawah pemangkatan ke-q berulang membentuk siklus sepanjang d | n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan orbit Frobenius relatif atas 𝔽_q dan membuktikan panjang orbitnya d selalu membagi n.</p>
  <h4>Poin bahasan</h4><p>• Aksi iterasi Φ_q(x) = x^q pada α ∈ 𝔽_{q^n}; • eksistensi bilangan bulat positif terkecil d dengan α^{q^d} = α; • bukti d membagi n melalui algoritma pembagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk α ∈ 𝔽_{q^n}, orbit q-Frobenius atas 𝔽_q adalah Orb_q(α) = {α, α^q, α^{q²}, …, α^{q^{d−1}}} dengan d ≥ 1 terkecil sehingga α^{q^d} = α.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena α ∈ 𝔽_{q^n}, pasti berlaku α^{q^n} = α sehingga himpunan {k ≥ 1 | α^{q^k} = α} tak-kosong; pilih d terkecilnya. (2) Ke-d elemen α, α^q, …, α^{q^{d−1}} semuanya berbeda (jika α^{q^i} = α^{q^j} dengan 0 ≤ j kurang dari i kurang dari d, aplikasikan Φ_q^{n−j} atau kurangi pangkat untuk mendapat kontradiksi minimalitas d). (3) Bagi n = kd + r (0 ≤ r kurang dari d): α = α^{q^n} = ((α^{q^{kd}}))^{q^r} = α^{q^r}, memaksa r = 0 sehingga d | n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₁₆ (q = 2, n = 4) dengan α⁴ = α + 1: orbit α adalah {α, α², α⁴ = α+1, α⁸ = α²+1} sepanjang d = 4; sedangkan untuk β = α⁵ (berorde 3, memenuhi β² + β + 1 = 0), orbitnya {α⁵, α¹⁰} hanya sepanjang d = 2 | 4! Latihan: Tentukan panjang orbit Frobenius elemen α³ di 𝔽₁₆ atas 𝔽₂ dan atas 𝔽₄.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas sifat kombinatorik panjang orbit d | n; polinomial dari orbit disusun di Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3E ke level perluasan 𝔽_{q^n}/𝔽_q dan membuka Bab 10B. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap panjang orbit Frobenius setiap elemen di 𝔽_{q^n} selalu tepat n.</p>
  </details>
  <details>
  <summary><h3>B. Polinomial pembentuk orbit</h3></summary>
  <p><strong>Catatan:</strong> Hasil kali faktor linear atas orbit Frobenius m_α(x) = ∏_{i=0}^{d−1} (x − α^{q^i}) adalah polinomial berderajat d bebas akar ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk polinomial orbit m_α(x) dari elemen-elemen konjugat α^{q^i} dan memeriksa sifat keterpisahannya.</p>
  <h4>Poin bahasan</h4><p>• Definisi produk atas orbit Orb_q(α); • keterpisahan (seluruh d akar berbeda); • invariansi himpunan akar di bawah peta x ↦ x^q.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisikan polinomial orbit m_α(x) = ∏_{i=0}^{d−1} (x − α^{q^i}) ∈ 𝔽_{q^n}[x], berderajat d = |Orb_q(α)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena seluruh α^{q^i} (0 ≤ i ≤ d − 1) berbeda (Bab 10A), m_α(x) memiliki tepat d akar berbeda dan tak berakar ganda. (2) Menerapkan Φ_q pada setiap koefisien m_α(x) memermutasikan faktor-faktornya secara siklik: Φ_q(m_α)(x) = ∏_{i=0}^{d−1} (x − α^{q^{i+1}}) = m_α(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk β = α⁵ ∈ 𝔽₁₆ (orbit {α⁵, α¹⁰}), m_β(x) = (x − α⁵)(x − α¹⁰) = x² + (α⁵ + α¹⁰)x + α¹⁵. Di 𝔽₂[x]/(x⁴+x+1): α⁵ = α²+α dan α¹⁰ = α²+α+1, sehingga α⁵ + α¹⁰ = 1 dan α¹⁵ = 1 ⇒ m_β(x) = x² + x + 1. Latihan: Susun m_γ(x) untuk γ = α³ ∈ 𝔽₁₆ dari orbit {α³, α⁶, α¹², α⁹}.</p>
  <h4>Batas Cakupan</h4><p>Belum membuktikan koefisiennya benar-benar di 𝔽_q (dibuktikan pada Bab 10C).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 10A dan menyiapkan bukti keanggotaan koefisien di Bab 10C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Mengulang akar yang sama dengan menulis hasil kali hingga pangkat q^{n−1} alih-alih q^{d−1} saat d kurang dari n (yang menghasilkan (m_α(x))^{n/d}, bukan polinomial minimal berderajat d).</p>
  </details>
  <details>
  <summary><h3>C. Koefisien polinomial orbit berada di medan dasar</h3></summary>
  <p><strong>Catatan:</strong> Karena peta Frobenius Φ_q menambatkan m_α(x), setiap koefisien m_α(x) tetap di bawah x ↦ x^q sehingga wajib terletak di 𝔽_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa seluruh koefisien polinomial orbit m_α(x) berada di medan dasar 𝔽_q.</p>
  <h4>Poin bahasan</h4><p>• Aksi Φ_q pada koefisien polinomial; • karakterisasi 𝔽_q = {c ∈ 𝔽_{q^n} | c^q = c}; • kesimpulan m_α(x) ∈ 𝔽_q[x].</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis m_α(x) = ∑_{k=0}^d c_k x^k dengan c_k ∈ 𝔽_{q^n}. Syarat Φ_q(m_α) = m_α berarti c_k^q = c_k ∀ k.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 10B, ∏_{i=0}^{d−1} (x − α^{q^{i+1}}) = ∏_{i=0}^{d−1} (x − α^{q^i}) sehingga ∑ c_k^q x^k = ∑ c_k x^k. (2) Bandingkan koefisien tiap x^k: c_k^q = c_k ∀ k. (3) Karena solusi x^q − x = 0 di 𝔽_{q^n} tepat berjumlah q elemen yakni seluruh 𝔽_q (Bab 5A), wajiblah c_k ∈ 𝔽_q ∀ k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada γ = α³ ∈ 𝔽₁₆ (α⁴ = α + 1), orbitnya {α³, α⁶, α¹², α⁹}. Jumlah akarnya α³ + α⁶ + α¹² + α⁹ = (α³) + (α³+α²) + (α³+α²+α+1) + (α³+α) = 4α³ + 2α² + 2α + 1 = 1 ∈ 𝔽₂! Seluruh koefisien lain juga otomatis tereduksi ke {0, 1}. Latihan: Verifikasi bahwa koefisien x² dan x pada m_γ(x) bernilai 1 dan 1 sehingga m_γ(x) = x⁴ + x³ + x² + x + 1.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan m_α(x) ∈ 𝔽_q[x]; bukti bahwa m_α adalah polinomial minimal (tak-tereduksi) dibahas di Bab 10D.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 5A dan Bab 10B menuju identifikasi polinomial minimal di Bab 10D. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa satu-satunya solusi c^q = c di 𝔽_{q^n} hanyalah elemen 𝔽_q.</p>
  </details>
  <details>
  <summary><h3>D. Kesamaan polinomial minimal dengan polinomial orbit</h3></summary>
  <p><strong>Catatan:</strong> Setiap polinomial di 𝔽_q[x] yang berakar di α wajib pula berakar di seluruh konjugat α^{q^i}, sehingga m_α(x) tepat polinomial minimal α atas 𝔽_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa polinomial orbit m_α(x) tak-tereduksi atas 𝔽_q dan tepat sama dengan polinomial minimal m_{α, 𝔽_q}(x).</p>
  <h4>Poin bahasan</h4><p>• Bukti jika g(α) = 0 (g ∈ 𝔽_q[x]) maka g(α^{q^i}) = 0; • keterbagian m_α(x) | g(x); • ketaktereduksian dan ketunggalan polinomial minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk α ∈ 𝔽_{q^n}, polinomial minimal m_{α, 𝔽_q}(x) adalah polinomial monik berderajat terkecil di 𝔽_q[x] yang berakar di α.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil sebarang g(x) = ∑ b_k x^k ∈ 𝔽_q[x] dengan g(α) = 0. Karena b_k^q = b_k, maka g(α^q) = ∑ b_k^q (α^q)^k = (g(α))^q = 0, dan berulang untuk seluruh α^{q^i}. (2) Karena akar-akar m_α(x) semuanya berbeda dan juga akar g(x), maka m_α(x) | g(x). (3) Dengan memilih g = m_{α, 𝔽_q}, diperoleh m_α | g dan deg(g) ≤ deg(m_α), memaksa m_α = g.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk α ∈ 𝔽₈ (α³ + α + 1 = 0), orbit α² + α = α⁴ adalah {α⁴, α⁸=α, α²}, sehingga polinomial minimal α² + α sama persis dengan polinomial minimal α, yakni x³ + x + 1! Latihan: Tentukan polinomial minimal dari α³ di 𝔽₈ = 𝔽₂[x]/(x³ + x + 1).</p>
  <h4>Batas Cakupan</h4><p>Khusus polinomial minimal elemen lapangan hingga; hubungan umum konjugat Galois sesuai dengan Buku 21 Bab 1.</p>
  <h4>Keterkaitan</h4><p>Menutup pembuktian polinomial minimal via orbit dan mendasari kriteria generator medan di Bab 10E. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Lang, Algebra Ed. 3 (2002), Bab V §5.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua elemen berbeda di orbit yang sama memiliki polinomial minimal berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Generator medan jika dan hanya jika orbit penuh</h3></summary>
  <p><strong>Catatan:</strong> Derajat [𝔽_q(α) : 𝔽_q] tepat sama dengan panjang orbit Frobenius d, sehingga 𝔽_q(α) = 𝔽_{q^n} ⇔ d = n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa elemen α ∈ 𝔽_{q^n} membangkitkan seluruh 𝔽_{q^n} atas 𝔽_q jika dan hanya jika panjang orbit q-Frobeniusnya tepat n.</p>
  <h4>Poin bahasan</h4><p>• Kesamaan [𝔽_q(α) : 𝔽_q] = deg(m_α) = |Orb_q(α)| = d; • syarat 𝔽_q(α) = 𝔽_{q^n} ⇔ d = n; • pemisahan kasus elemen di submedan sejati (d kurang dari n).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk α ∈ 𝔽_{q^n}, berlaku [𝔽_q(α) : 𝔽_q] = d = |Orb_q(α)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Menurut Buku 20 Bab 5D, [𝔽_q(α) : 𝔽_q] = deg(m_{α, 𝔽_q}). (2) Dari Bab 10D, deg(m_{α, 𝔽_q}) = |Orb_q(α)| = d. (3) Karena 𝔽_q(α) ⊆ 𝔽_{q^n} dan [𝔽_{q^n} : 𝔽_q] = n, maka 𝔽_q(α) = 𝔽_{q^n} ⇔ d = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₁₆ atas 𝔽₂, elemen α⁵ memiliki orbit panjang 2 sehingga 𝔽₂(α⁵) = 𝔽₄ ≠ 𝔽₁₆; sebaliknya α³ memiliki orbit panjang 4 sehingga 𝔽₂(α³) = 𝔽₁₆ (meskipun α³ bukan elemen primitif karena ord(α³) = 5 ≠ 15!). Latihan: Tentukan semua elemen di 𝔽₉ = 𝔽₃[i] yang orbit 3-Frobeniusnya berpanjang 1 versus berpanjang 2.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 dengan karakterisasi generator medan; syarat lebih ketat untuk elemen primitif dimulai di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 10A–10D dan menajamkan pemisahan dengan elemen primitif di Bab 11–12. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap α dengan orbit panjang penuh d = n pasti memiliki orde multiplikatif q^n − 1 (contoh kontra α³ di 𝔽₁₆ berorbit 4 namun berorde 5).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Grup multiplikatif hingga siklik</h2></summary>
  <p><strong>Catatan:</strong> Setiap subgrup berhingga dari grup multiplikatif suatu lapangan selalu siklik karena keterbatasan jumlah akar polinomial.</p>
  <details>
  <summary><h3>A. Eksponen dari komponen</h3></summary>
  <p><strong>Catatan:</strong> Pada grup abelian berhingga, elemen berorde saling koprima menghasilkan elemen dengan orde hasil kali keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika a dan b dalam grup abelian memiliki orde berhingga m dan n, maka terdapat elemen berorde kpk(m, n) sehingga eksponen grup dicapai oleh suatu elemen.</p>
  <h4>Poin bahasan</h4><p>• Orde hasil kali dua elemen berorde koprima; • faktorisasi prima orde komponen; • konstruksi elemen berorde sama dengan eksponen grup abelian berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen exp(G) dari grup berhingga G adalah bilangan bulat positif terkecil e sehingga g^e = 1 untuk setiap g ∈ G. Pada grup abelian berhingga, exp(G) sama dengan kpk seluruh orde elemennya.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika ord(a) = m dan ord(b) = n dengan fpb(m, n) = 1, maka ord(ab) = mn karena (ab)^k = 1 memaksa a^k = b^(−k) ∈ ⟨a⟩ ∩ ⟨b⟩ = {1}. (2) Untuk sembarang dua elemen, pisahkan faktor prima kpk(m, n) pada masing-masing pangkat sehingga diperoleh dua elemen berorde koprima yang hasil kalinya berorde kpk(m, n). (3) Induksi atas semua elemen G menghasilkan x ∈ G berorde exp(G).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam grup multiplikatif 𝔽₇^× berorde 6, kelas 2 berorde 3 dan kelas 6 = −1 berorde 2; karena fpb(3, 2) = 1, hasil kalinya 2 ⋅ 6 ≡ 5 (mod 7) tepat berorde 6. Latihan: Jika G = C₆ × C₄, tentukan eksponen G dan tunjukkan satu elemen yang mencapai orde tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk grup abelian berhingga; grup tak-abelian dapat memiliki eksponen yang tidak dicapai oleh satu elemen pun (misalnya S₃).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori grup dasar dari Buku 11 dengan pembatasan jumlah akar di Bab 11B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 9 §9.5; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ab selalu berorde kpk(ord(a), ord(b)) tanpa syarat koprima; misalnya dalam 𝔽₇^×, 2 berorde 3 dan 4 berorde 3, tetapi 2 ⋅ 4 ≡ 1 berorde 1.</p>
  </details>
  <details>
  <summary><h3>B. Batas jumlah akar</h3></summary>
  <p><strong>Catatan:</strong> Polinomial berderajat d di atas suatu lapangan tidak pernah memiliki lebih dari d akar berbeda di lapangan tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas atas jumlah akar polinomial X^e − 1 di dalam lapangan F sebagai kendali utama atas orde elemen grup multiplikatif.</p>
  <h4>Poin bahasan</h4><p>• Teorema faktor untuk polinomial atas lapangan; • induksi pada derajat polinomial; • aplikasi langsung pada persamaan X^e − 1 = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika F suatu lapangan dan f(X) ∈ F[X] tak-nol berderajat d ≥ 0, maka banyaknya akar f(X) di F paling banyak d.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika d = 0, f(X) konstan tak-nol sehingga akarnya 0 buah. (2) Jika d ≥ 1 dan f memiliki akar α ∈ F, algoritma pembagian memberi f(X) = (X − α)q(X) dengan deg(q) = d − 1. (3) Karena F domain integral, setiap akar lain β ≠ α wajib menjadi akar q(X); menurut hipotesis induksi q memiliki paling banyak d − 1 akar, sehingga f memiliki paling banyak d akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas 𝔽₁₁, polinomial X⁵ − 1 memiliki paling banyak 5 akar (tepatnya {1, 3, 4, 5, 9}). Sebaliknya, di gelanggang ℤ/8ℤ yang bukan lapangan, X² − 1 = 0 memiliki 4 akar: 1, 3, 5, dan 7. Latihan: Tentukan mengapa bukti induksi di atas gagal pada ℤ/8ℤ.</p>
  <h4>Batas Cakupan</h4><p>Membatasi jumlah akar di dalam lapangan F sendiri, bukan di dalam gelanggang non-domain atau aljabar kuaternion.</p>
  <h4>Keterkaitan</h4><p>Memakai sifat domain integral gelanggang polinomial dari Buku 17 menuju pembuktian kesamaan orde di Bab 11C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 1 §1.3; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan batas derajat akar pada gelanggang berpembagi nol seperti ℤ/nℤ untuk n komposit.</p>
  </details>
  <details>
  <summary><h3>C. Kesamaan orde</h3></summary>
  <p><strong>Catatan:</strong> Pembatasan jumlah akar memaksa eksponen subgrup multiplikatif berhingga sama persis dengan kardinalitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema fundamental bahwa setiap subgrup berhingga G ⊆ F^× adalah grup siklik.</p>
  <h4>Poin bahasan</h4><p>• Ketidaksamaan exp(G) ≤ |G| dari Teorema Lagrange; • ketidaksamaan |G| ≤ exp(G) dari batas akar X^e − 1; • penyimpulan kesiklisitasan G.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan F sembarang lapangan dan G ≤ F^× adalah subgrup berhingga dari grup multiplikatif F^× dengan orde m = |G| dan eksponen e = exp(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 11A, karena G abelian berhingga, terdapat x ∈ G dengan ord(x) = e. (2) Orde elemen membagi orde grup sehingga e | m, yang berarti e ≤ m. (3) Sebaliknya, setiap g ∈ G memenuhi g^e = 1 sehingga seluruh m elemen G adalah akar polinomial X^e − 1 ∈ F[X]. (4) Dari Bab 11B, X^e − 1 memiliki paling banyak e akar, sehingga m ≤ e. (5) Jadi e = m dan G = ⟨x⟩ siklik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk lapangan hingga 𝔽_q, subgrup G = 𝔽_q^× berorde q − 1 pasti siklik; misalnya 𝔽₉^× siklik berorde 8, bukan C₂ × C₄ ataupun C₂³. Latihan: Buktikan bahwa setiap subgrup hingga dari ℂ* juga siklik dengan argumen yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sebarang lapangan F (berhingga maupun tak-hingga) asalkan subgrup G ≤ F^× berhingga.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan hasil Bab 11A dan 11B untuk melahirkan elemen primitif multiplikatif di Bab 11D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 9 §9.5 Teorema 9; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Mengira bukti kesiklisitasan grup multiplikatif membutuhkan konstruksi eksplisit pembangkitnya terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Elemen primitif multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Pembangkit grup siklik 𝔽_q^× disebut elemen primitif dan memiliki orde multiplikatif tepat q − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan elemen primitif lapangan hingga 𝔽_q dan membedakan makna istilah primitif dalam konteks lapangan versus teori Galois.</p>
  <h4>Poin bahasan</h4><p>• Definisi pembangkit grup siklik 𝔽_q^×; • ekuivalensi ord(α) = q − 1 dan ⟨α⟩ = 𝔽_q^×; • kehati-hatian membedakan elemen primitif lapangan hingga dengan pembangkit perluasan medan.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen α ∈ 𝔽_q^× disebut elemen primitif dari 𝔽_q jika α membangkitkan seluruh grup siklik 𝔽_q^×, yakni ⟨α⟩ = 𝔽_q^× atau ord(α) = q − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setiap elemen tak-nol β ∈ 𝔽_q^× dapat ditulis secara tunggal sebagai β = α^k untuk suatu 0 ≤ k ≤ q − 2 apabila α elemen primitif. (2) Sifat ini memungkinkan logaritma diskret berbasis α terhadap seluruh elemen tak-nol. (3) Karena 𝔽_q^× siklik berorde q − 1, pembangkit α selalu ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 𝔽₅^×, elemen 2 memiliki pangkat 2¹ = 2, 2² = 4, 2³ = 3, 2⁴ = 1 sehingga ord(2) = 4 = 5 − 1; maka 2 adalah elemen primitif 𝔽₅. Sebaliknya, 4 berorde 2 sehingga bukan elemen primitif. Latihan: Tunjukkan bahwa kelas x dalam 𝔽₂[x]/(x³ + x + 1) adalah elemen primitif 𝔽₈.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dan eksistensi pembangkit multiplikatif; algoritma pencarian efisien diuji pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 11C dan mempersiapkan strategi pengujian orde penuh di Bab 12A. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan elemen primitif (pembangkit grup multiplikatif 𝔽_q^×) dengan elemen pembangkit medan F_p(α) = 𝔽_q yang belum tentu berorde q − 1.</p>
  </details>
  <details>
  <summary><h3>E. Kasus singleton</h3></summary>
  <p><strong>Catatan:</strong> Pada lapangan prima terkecil 𝔽₂, grup multiplikatifnya hanya berisi satu elemen yaitu identitas itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus batas 𝔽₂^× yang berorde 1 sebagai grup trivial sehingga konvensi pembangkit dan eksponen tetap konsisten.</p>
  <h4>Poin bahasan</h4><p>• Struktur grup multiplikatif 𝔽₂^× = {1}; • orde elemen satuan sebagai pembangkit tunggal; • konsistensi fungsi totien Euler φ(1) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk q = 2, lapangan 𝔽₂ = {0, 1} memiliki grup multiplikatif 𝔽₂^× = {1} berorde 2 − 1 = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Satu-satunya elemen di 𝔽₂^× adalah 1 yang memenuhi 1¹ = 1, sehingga ord(1) = 1 = q − 1. (2) Dengan demikian ⟨1⟩ = 𝔽₂^× dan 1 merupakan satu-satunya elemen primitif di 𝔽₂. (3) Jumlah elemen primitif φ(1) = 1 tetap cocok dengan rumus umum φ(q − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₂, polinomial linear X − 1 = X + 1 berakar 1 dan menjadi polinomial primitif berderajat 1 atas 𝔽₂. Latihan: Periksa apakah q = 2 memenuhi teorema eksistensi grup siklik pada Bab 11C.</p>
  <h4>Batas Cakupan</h4><p>Khusus kasus degenerasi q = 2 sebelum membahas lapangan dengan q ≥ 3 pada bab-bab pencarian pembangkit.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan memverifikasi kasus batas sebelum melangkah ke pengujian orde pada Bab 12. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 1 tidak pernah boleh disebut elemen primitif, padahal khusus di 𝔽₂ elemen 1 membangkitkan seluruh 𝔽₂^×.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Mencari dan menguji elemen primitif</h2></summary>
  <p><strong>Catatan:</strong> Menguji apakah suatu elemen berorde q − 1 cukup dilakukan dengan memeriksa pangkat bagi setiap pembagi prima dari q − 1.</p>
  <details>
  <summary><h3>A. Kriteria orde penuh</h3></summary>
  <p><strong>Catatan:</strong> Suatu elemen tak-nol memiliki orde q − 1 jika dan hanya jika pangkatnya bagi setiap pembagi prima p_i dari q − 1 bukan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kriteria efisien untuk menguji keprimitifan α ∈ 𝔽_q^× tanpa menghitung seluruh q − 1 buah pangkatnya.</p>
  <h4>Poin bahasan</h4><p>• Faktorisasi prima n = q − 1 = ∏ p_i^{e_i}; • sifat ord(α) membagi q − 1; • uji cukup pada pangkat (q − 1)/p_i ≠ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan n = q − 1 memiliki pembagi prima berbeda p₁, p₂, …, p_r. Elemen α ∈ 𝔽_q^× berorde n jika dan hanya jika α^(n / p_i) ≠ 1 untuk setiap i = 1, …, r.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika ord(α) = n, maka tidak ada bilangan positif k kurang dari n dengan α^k = 1, khususnya α^(n/p_i) ≠ 1. (2) Sebaliknya, misalkan ord(α) = d. Karena d | n, andaikan d kurang dari n; maka n/d ≥ 2 memiliki suatu pembagi prima p_i, sehingga d membagi n/p_i. Akibatnya α^(n/p_i) = (α^d)^((n/p_i)/d) = 1, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menguji α di 𝔽₁₆^× (n = 15 = 3 ⋅ 5), cukup memeriksa α⁵ ≠ 1 dan α³ ≠ 1. Jika keduanya bukan 1, otomatis ord(α) = 15. Latihan: Tuliskan daftar pangkat yang perlu diuji untuk menentukan apakah suatu elemen di 𝔽₃₁^× (n = 30) bersifat primitif.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kriteria pengujian bila faktorisasi prima q − 1 diketahui; algoritma pemfaktoran bilangan bulat besar tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar prosedur perhitungan cepat pada Bab 12B dan penentuan polinomial primitif di Bab 13. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya α^(p_i) ≠ 1 bukannya α^((q−1)/p_i) ≠ 1; misalnya di 𝔽₁₃^×, α = 5 memenuhi 5² = 12 ≠ 1 dan 5³ = 8 ≠ 1, tetapi 5⁴ = 1 sehingga ord(5) = 4 bukan 12.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung pangkat</h3></summary>
  <p><strong>Catatan:</strong> Pemangkatan biner berulang menghitung α^k dalam O(log k) perkalian dan reduksi modulo polinomial pembentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan algoritma pemangkatan kuadrat berulang bersama kriteria orde penuh untuk menemukan elemen primitif secara konkret.</p>
  <h4>Poin bahasan</h4><p>• Metode square-and-multiply dalam representasi biner eksponen; • pemilihan calon elemen sederhana seperti X atau X + 1; • verifikasi orde di lapangan hingga kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menghitung α^k di 𝔽_q = 𝔽_p[X]/(f(X)), tulis k = ∑ b_j 2^j dalam biner lalu kalikan kuadrat berulang α^(2^j) mod f(X) hanya untuk bit b_j = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih calon α ∈ 𝔽_q^× yang tidak terletak di submedan sejati. (2) Faktorkan q − 1 menjadi prima-prima p_i. (3) Untuk setiap p_i, hitung α^((q−1)/p_i) dengan pemangkatan kuadrat berulang. (4) Jika seluruh hasilnya ≠ 1, α terjamin primitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₁₆ = 𝔽₂[x]/(x⁴ + x + 1), n = 15 = 3 ⋅ 5 memiliki dua pembagi prima sehingga cukup menguji α³ ≠ 1 dan α⁵ ≠ 1. Untuk calon α = x + 1: hitung kuadrat berulang α² = x² + 1, α³ = α² ⋅ α = x³ + x² + x + 1 ≠ 1, α⁴ = (α²)² = x⁴ + 1 = x, dan α⁵ = α⁴ ⋅ α = x(x + 1) = x² + x ≠ 1. Karena keduanya bukan 1, α = x + 1 adalah elemen primitif 𝔽₁₆. Latihan: Uji apakah β = x² + x + 1 bersifat primitif di 𝔽₁₆ dengan metode yang sama.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada komputasi aljabar tangan atau skala kecil untuk pemahaman mekanisme lapangan hingga.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan kriteria Bab 12A sebelum menghitung banyaknya elemen primitif di Bab 12C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus orde elemen di grup aditif bukannya grup multiplikatif, atau lupa mereduksi hasil perkalian modulo f(X) pada setiap langkah.</p>
  </details>
  <details>
  <summary><h3>C. Jumlah pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Banyaknya elemen primitif di 𝔽_q tepat sama dengan nilai fungsi totien Euler φ(q − 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara tepat jumlah elemen primitif dalam grup siklik berorde q − 1 beserta peluang menemukannya secara acak.</p>
  <h4>Poin bahasan</h4><p>• Korespondensi pembangkit ⟨α⟩ dengan eksponen k yang koprima terhadap q − 1; • rumus fungsi totien Euler φ(n); • contoh hitungan untuk 𝔽₄, 𝔽₈, 𝔽₉, dan 𝔽₁₆.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika α pembangkit grup siklik berorde n = q − 1, maka α^k membangkitkan grup tersebut jika dan hanya jika fpb(k, n) = 1. Banyaknya elemen primitif di 𝔽_q adalah φ(q − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena ord(α^k) = n / fpb(k, n), maka ord(α^k) = n setara dengan fpb(k, n) = 1. (2) Banyaknya bilangan bulat 1 ≤ k ≤ n yang koprima terhadap n menurut definisi adalah φ(n). (3) Jika n = ∏ p_i^{e_i}, maka φ(n) = n ∏ (1 − 1/p_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jumlah elemen primitif pada 𝔽₄ adalah φ(3) = 2; pada 𝔽₈ adalah φ(7) = 6; pada 𝔽₉ adalah φ(8) = 4; pada 𝔽₁₆ adalah φ(15) = φ(3)φ(5) = 2 ⋅ 4 = 8. Latihan: Hitung banyaknya elemen primitif di 𝔽₂₇ dan 𝔽₃₂.</p>
  <h4>Batas Cakupan</h4><p>Menghitung pembangkit dalam 𝔽_q^×; penghitungan polinomial primitif (membagi dengan derajat n) dibahas pada Bab 13C.</p>
  <h4>Keterkaitan</h4><p>Memakai struktur siklik Bab 11C untuk mendasari hitungan polinomial primitif pada Bab 13C. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 9 §9.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah elemen primitif di 𝔽_q adalah φ(q) bukannya φ(q − 1).</p>
  </details>
  <details>
  <summary><h3>D. Primitif memberi pembangkit medan</h3></summary>
  <p><strong>Catatan:</strong> Setiap elemen primitif multiplikatif sekaligus membangkitkan seluruh lapangan hingga sebagai perluasan sederhana atas medan primanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika α ∈ 𝔽_q^× adalah elemen primitif, maka 𝔽_p(α) = 𝔽_q sehingga derajat polinomial minimalnya tepat n.</p>
  <h4>Poin bahasan</h4><p>• Inklusi 𝔽_p(α) ⊆ 𝔽_q; • setiap elemen tak-nol merupakan pangkat α sehingga termuat di 𝔽_p(α); • derajat polinomial minimal elemen primitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 𝔽_q dengan q = p^n dan α elemen primitif (ord(α) = q − 1), perluasan medan sederhana 𝔽_p(α) sama dengan seluruh 𝔽_q, dan deg(irr(α, 𝔽_p)) = n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setiap elemen di 𝔽_q adalah 0 atau α^k untuk suatu 0 ≤ k ≤ q − 2. (2) Karena α ∈ 𝔽_p(α) dan 𝔽_p(α) tertutup terhadap perkalian serta memuat 0, seluruh 𝔽_q termuat dalam 𝔽_p(α). (3) Sebaliknya α ∈ 𝔽_q memaksa 𝔽_p(α) ⊆ 𝔽_q, jadi 𝔽_p(α) = 𝔽_q. (4) Akibatnya [𝔽_p(α) : 𝔽_p] = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 𝔽₉, karena 1 + i berorde 8, maka 𝔽₃(1 + i) = 𝔽₉ dan polinomial minimalnya X² + X + 2 berderajat 2. Latihan: Tunjukkan bahwa setiap elemen primitif di 𝔽_q atas 𝔽_{p^d} juga memenuhi 𝔽_{p^d}(α) = 𝔽_q.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan keprimitifan multiplikatif dengan pembangkitan perluasan medan; sebaliknya diuji pada Bab 12E.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting menuju Bab 13 tentang polinomial primitif. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pembangkit grup multiplikatif dengan sekadar elemen yang tidak berada di submedan sejati.</p>
  </details>
  <details>
  <summary><h3>E. Kebalikan pernyataan gagal</h3></summary>
  <p><strong>Catatan:</strong> Elemen yang membangkitkan seluruh lapangan secara aljabar belum tentu membangkitkan grup multiplikatifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan melalui contoh tandingan bahwa 𝔽_p(β) = 𝔽_q tidak menjamin β adalah elemen primitif multiplikatif.</p>
  <h4>Poin bahasan</h4><p>• Perbedaan pembangkit medan 𝔽_p(β) = 𝔽_q dengan pembangkit grup ⟨β⟩ = 𝔽_q^×; • contoh eksplisit pada 𝔽₉ dan 𝔽₁₆; • batas maksimum orde di submedan sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu elemen β ∈ 𝔽_q disebut pembangkit medan atas 𝔽_p bila 𝔽_p(β) = 𝔽_q, yang ekuivalen dengan β tidak berada di submedan sejati mana pun dari 𝔽_q.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil q = p^n dengan submedan sejati terbesar memiliki orde ≤ p^(n/r) untuk pembagi prima terkecil r | n. (2) Banyaknya elemen pembangkit medan bisa jauh lebih besar daripada φ(q − 1). (3) Jika β ∉ submedan sejati tetapi ord(β) membagi (q − 1) secara sejati tanpa membagi p^d − 1 (d | n, d kurang dari n), maka 𝔽_p(β) = 𝔽_q namun β bukan elemen primitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₁₆, akar α dari polinomial tak-tereduksi X⁴ + X³ + X² + X + 1 atas 𝔽₂ membangkitkan seluruh 𝔽₁₆ (𝔽₂(α) = 𝔽₁₆), tetapi α⁵ = 1 sehingga ord(α) = 5 kurang dari 15 (bukan elemen primitif). Demikian pula di 𝔽₆₄ = 𝔽₂[x]/(x⁶ + x + 1), elemen β = x³ berorde 21 (bukan 63) dan γ = x⁷ = x² + x berorde 9 (tidak membagi 3 maupun 7, sehingga β, γ ∉ 𝔽₄, 𝔽₈) sama-sama membangkitkan 𝔽₆₄ atas 𝔽₂ tanpa bersifat primitif. Latihan: Cari satu elemen di 𝔽₁₆^× berorde 3 dan jelaskan mengapa ia bukan pembangkit medan 𝔽₁₆.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan ketidakekuivalenan dua konsep pembangkit; klasifikasi penuh submedan dibahas pada Bab 16–17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 agar tidak keliru menganggap setiap akar polinomial tak-tereduksi berderajat n pasti berorde q − 1. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap polinomial tak-tereduksi berderajat n atas 𝔽_p otomatis merupakan polinomial primitif.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Polinomial primitif</h2></summary>
  <p><strong>Catatan:</strong> Polinomial primitif adalah polinomial minimal dari elemen primitif lapangan hingga, sehingga seluruh akarnya membangkitkan grup multiplikatif.</p>
  <details>
  <summary><h3>A. Orde semua konjugat</h3></summary>
  <p><strong>Catatan:</strong> Seluruh akar dari polinomial tak-tereduksi atas lapangan hingga memiliki orde multiplikatif yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pemetaan Frobenius mempertahankan orde multiplikatif sehingga seluruh konjugat akar polinomial tak-tereduksi memiliki orde yang sama.</p>
  <h4>Poin bahasan</h4><p>• Invariansi orde di bawah automorfisme lapangan; • konjugat Frobenius α, α^q, α^{q²}, …; • definisi orde polinomial tak-tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f(X) ∈ 𝔽_q[X] tak-tereduksi berderajat n dan α ∈ 𝔽_{q^n} suatu akarnya, maka seluruh akarnya adalah α, α^q, …, α^{q^{n−1}}. Orde bersama dari akar-akar ini disebut orde polinomial f(X).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena pemetaan Frobenius σ(x) = x^q adalah automorfisme 𝔽_{q^n}, maka untuk setiap k ≥ 1, α^k = 1 jika dan hanya jika (σ(α))^k = σ(α^k) = 1. (2) Jadi ord(α^q) = ord(α). (3) Dengan induksi, setiap konjugat α^{q^j} memiliki orde multiplikatif yang sama dengan α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial tak-tereduksi f(X) = X² + X + 2 ∈ 𝔽₃[X] memiliki akar α = 1 + i dan konjugatnya α³ = 1 − i = 1 + 2i di 𝔽₉; keduanya memiliki orde multiplikatif 8. Latihan: Tunjukkan bahwa akar X² + 1 di 𝔽₉ yaitu i dan 2i keduanya berorde 4.</p>
  <h4>Batas Cakupan</h4><p>Dikhususkan untuk polinomial tak-tereduksi atas 𝔽_q; orde polinomial tereduksi melibatkan kpk orde faktor-faktornya.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sifat orbit Frobenius dari Bab 10 menuju eksistensi polinomial primitif di Bab 13B. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1; Lang, Algebra Ed. 3 (2002), Bab V §5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap akar-akar berbeda dari satu polinomial tak-tereduksi bisa memiliki orde multiplikatif yang berlainan.</p>
  </details>
  <details>
  <summary><h3>B. Keberadaan polinomial primitif</h3></summary>
  <p><strong>Catatan:</strong> Untuk setiap prime power q dan derajat n ≥ 1, selalu terdapat sedikitnya satu polinomial primitif berderajat n atas 𝔽_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan polinomial primitif dan membuktikan keberadaannya untuk setiap pasangan (q, n).</p>
  <h4>Poin bahasan</h4><p>• Definisi polinomial primitif sebagai polinomial minimal elemen primitif; • sifat tak-tereduksi monik berderajat n; • bukti eksistensi dari pembangkit 𝔽_{q^n}^×.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial monik f(X) ∈ 𝔽_q[X] berderajat n ≥ 1 disebut polinomial primitif atas 𝔽_q jika f(X) merupakan polinomial minimal atas 𝔽_q dari suatu elemen primitif α ∈ 𝔽_{q^n}^× (yakni ord(α) = q^n − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Menurut Bab 11C, grup multiplikatif 𝔽_{q^n}^× siklik berorde q^n − 1 sehingga memiliki pembangkit α. (2) Karena 𝔽_q(α) = 𝔽_{q^n} (Bab 12D), polinomial minimal f(X) = irr(α, 𝔽_q) berderajat [𝔽_{q^n} : 𝔽_q] = n, monik, dan tak-tereduksi. (3) Jadi f(X) adalah polinomial primitif berderajat n atas 𝔽_q.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas 𝔽₂, untuk n = 2 terdapat X² + X + 1 (akar berorde 3); untuk n = 3 terdapat X³ + X + 1 (akar berorde 7); atas 𝔽₃ untuk n = 2 terdapat X² + X + 2 (akar berorde 8). Latihan: Buktikan bahwa jika f(X) primitif berderajat n ≥ 2 atas 𝔽_q, maka suku konstantanya f(0) tidak pernah 0.</p>
  <h4>Batas Cakupan</h4><p>Definisi di sini adalah definisi lapangan hingga (berakar primitif multiplikatif), bukan definisi polinomial ber-FPB koefisien 1 pada ℤ[X] (Lema Gauss).</p>
  <h4>Keterkaitan</h4><p>Memakai hasil Bab 12D dan 13A sebagai dasar penghitungan jumlahnya di Bab 13C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1 Teorema 3.16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pengertian polinomial primitif di teori lapangan hingga dengan polinomial primitif di gelanggang ℤ[X] (yang FPB koefisiennya 1).</p>
  </details>
  <details>
  <summary><h3>C. Hitungan polinomial primitif</h3></summary>
  <p><strong>Catatan:</strong> Banyaknya polinomial primitif monik berderajat n atas 𝔽_q adalah tepat φ(q^n − 1) / n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah tepat polinomial primitif berderajat n atas 𝔽_q menggunakan partisi elemen primitif ke dalam kelas konjugat.</p>
  <h4>Poin bahasan</h4><p>• Jumlah total elemen primitif φ(q^n − 1); • ukuran setiap orbit konjugat adalah n; • pembagian langsung φ(q^n − 1) / n.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya polinomial primitif monik berderajat n dalam 𝔽_q[X] diberikan oleh rumus N_prim(q, n) = φ(q^n − 1) / n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setiap elemen primitif α ∈ 𝔽_{q^n}^× memiliki tepat satu polinomial minimal f(X) atas 𝔽_q yang berderajat n dan bersifat primitif. (2) Sebaliknya, setiap polinomial primitif berderajat n atas 𝔽_q memiliki n akar berbeda di 𝔽_{q^n}, dan menurut Bab 13A seluruh n akar tersebut merupakan elemen primitif. (3) Karena tidak ada dua polinomial minimal berbeda yang berbagi akar, himpunan φ(q^n − 1) elemen primitif terpartisi menjadi kelompok-kelompok berukuran n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 𝔽₂[X] berderajat n = 4, N_prim(2, 4) = φ(15) / 4 = 8 / 4 = 2, yaitu X⁴ + X + 1 dan X⁴ + X³ + 1. Untuk 𝔽₃[X] berderajat n = 2, N_prim(3, 2) = φ(8) / 2 = 4 / 2 = 2, yaitu X² + X + 2 dan X² + 2X + 2. Latihan: Hitung N_prim(2, 5) dan N_prim(2, 6).</p>
  <h4>Batas Cakupan</h4><p>Menghitung polinomial primitif monik; rumus jumlah semua polinomial tak-tereduksi dibahas pada Bab 20.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hitungan pembangkit Bab 12C dan menjadi acuan pencarian dua model F₁₆ di Bab 14. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi φ(q^n − 1) dengan n sehingga menghitung elemen primitif, bukan polinomial primitif.</p>
  </details>
  <details>
  <summary><h3>D. Polinomial timbal balik</h3></summary>
  <p><strong>Catatan:</strong> Polinomial timbal balik dari suatu polinomial primitif membalik urutan koefisiennya dan juga bersifat primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika f(X) polinomial primitif berderajat n atas 𝔽_q, maka bentuk timbal balik yang dinormalkan monik f*(X) = f(0)⁻¹ X^n f(1/X) juga primitif.</p>
  <h4>Poin bahasan</h4><p>• Definisi polinomial timbal balik (reciprocal polynomial); • korespondensi akar α dengan α⁻¹; • kesamaan orde ord(α⁻¹) = ord(α) serta normalisasi monik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f(X) = ∑_{k=0}^n c_k X^k ∈ 𝔽_q[X] dengan c_0 ≠ 0 dan c_n = 1, polinomial timbal balik moniknya adalah f*(X) = c_0⁻¹ X^n f(1/X) = ∑_{k=0}^n (c_{n−k}/c_0) X^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika α akar f(X) di 𝔽_{q^n}^×, maka α ≠ 0 dan f*(α⁻¹) = c_0⁻¹ α^(−n) f(α) = 0, sehingga α⁻¹ akar f*(X). (2) Dalam setiap grup, ord(α⁻¹) = ord(α) = q^n − 1. (3) Karena deg(f*) = n dan α⁻¹ ∈ 𝔽_{q^n}^× berorde penuh, f*(X) juga tak-tereduksi dan primitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₂[X], polinomial timbal balik dari X⁴ + X + 1 adalah X⁴(X^(−4) + X^(−1) + 1) = X⁴ + X³ + 1, keduanya primitif. Di 𝔽₃[X], polinomial timbal balik monik dari X² + X + 2 adalah 2⁻¹(2X² + X + 1) = X² + 2X + 2 (karena 2⁻¹ ≡ 2 mod 3). Latihan: Tentukan polinomial timbal balik dari X³ + X + 1 ∈ 𝔽₂[X] dan periksa keprimitifannya.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk f(0) ≠ 0; kasus polinomial swa-timbal-balik (self-reciprocal) seperti X² + X + 1 menghasilkan polinomial yang sama.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci langsung untuk menghubungkan kedua model F₁₆ pada Bab 14E. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan dengan f(0)⁻¹ pada lapangan dengan q ≥ 3 sehingga hasil pembalikan koefisien tidak lagi monik.</p>
  </details>
  <details>
  <summary><h3>E. Urutan pemeriksaan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keprimitifan suatu polinomial mengikuti tahapan berurutan: tak-tereduksi dahulu, lalu memeriksa orde akarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan alur kerja sistematis untuk menguji apakah suatu polinomial monik berderajat n atas 𝔽_q bersifat primitif.</p>
  <h4>Poin bahasan</h4><p>• Langkah 1: syarat perlu f(0) ≠ 0; • Langkah 2: uji tak-tereduksi di 𝔽_q[X]; • Langkah 3: uji orde X dalam hasil bagi 𝔽_q[X]/(f(X)).</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan f(X) ∈ 𝔽_q[X] monik berderajat n ≥ 2 dan faktorisasi prima q^n − 1 = ∏ p_i^{e_i}, kelas sisa x = X + (f(X)) menjadi penguji langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa f(0) ≠ 0 (bila f(0) = 0 dan n ≥ 2, f tereduksi oleh X). (2) Pastikan f(X) tak-tereduksi atas 𝔽_q (misalnya uji pembagian oleh polinomial tak-tereduksi berderajat ≤ n/2 atau kriteria Rabin). (3) Dalam 𝔽_q[X]/(f(X)), periksa x^((q^n − 1)/p_i) ≠ 1 untuk semua pembagi prima p_i | (q^n − 1). (4) Alternatif: uji langsung bahwa f(X) membagi X^{q^n − 1} − 1 tetapi tidak membagi X^m − 1 untuk setiap m = (q^n − 1)/p_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji f(X) = X⁴ + X³ + X² + X + 1 ∈ 𝔽₂[X]: (1) f(0) = 1 ≠ 0; (2) tidak punya akar di 𝔽₂ dan tak terbagi oleh X² + X + 1 sehingga tak-tereduksi; (3) karena (X − 1)f(X) = X⁵ − 1, langsung tampak x⁵ ≡ 1 mod f(X). Jadi f(X) tak-tereduksi tetapi bukan primitif (ordenya 5, bukan 15). Latihan: Terapkan prosedur 3 langkah pada X³ + X² + 1 ∈ 𝔽₂[X].</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada validasi aljabar polinomial berderajat kecil hingga menengah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan langsung dipraktikkan pada Bab 14 untuk dua model F₁₆. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1–3.2.</p>
  <h4>Kesalahan umum</h4><p>Menguji x^{q^n − 1} ≡ 1 mod f(X) saja dan langsung menyimpulkan f primitif; syarat x^m ≢ 1 untuk pembagi sejati dan ketaktereduksian tetap wajib.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Dua modulus kuartik F16</h2></summary>
  <p><strong>Catatan:</strong> Dua polinomial primitif kuartik atas 𝔽₂ melahirkan dua representasi polinomial 𝔽₁₆ yang tampak berbeda namun terhubung oleh isomorfisme eksplisit.</p>
  <details>
  <summary><h3>A. Ketaktereduksian f</h3></summary>
  <p><strong>Catatan:</strong> Polinomial f(X) = X⁴ + X + 1 tidak memiliki faktor linear maupun kuadratik di 𝔽₂[X] sehingga tak-tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketaktereduksian f(X) = X⁴ + X + 1 ∈ 𝔽₂[X] secara tuntas dengan uji akar dan pembagian polinomial tak-tereduksi kuadratik.</p>
  <h4>Poin bahasan</h4><p>• Evaluasi f(0) dan f(1) di 𝔽₂; • satu-satunya polinomial tak-tereduksi derajat 2 di 𝔽₂[X] adalah X² + X + 1; • pembagian panjang polinomial untuk membuktikan sisa tak-nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Ditetapkan f(X) = X⁴ + X + 1 ∈ 𝔽₂[X] sebagai calon modulus pertama untuk membangun lapangan berorde 2⁴ = 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji akar: f(0) = 1 ≠ 0 dan f(1) = 1 + 1 + 1 = 1 ≠ 0, jadi f tidak punya faktor linear. (2) Jika f tereduksi, faktorisasinya harus berupa hasil kali dua polinomial tak-tereduksi berderajat 2. (3) Satu-satunya polinomial tak-tereduksi derajat 2 di 𝔽₂[X] adalah X² + X + 1, namun (X² + X + 1)² = X⁴ + X² + 1 ≠ f(X). Jadi f tak-tereduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembagian langsung memberi X⁴ + X + 1 = (X² + X + 1)(X² + X) + 1 dengan sisa 1 ≠ 0. Latihan: Tentukan faktorisasi X⁴ + X² + 1 di 𝔽₂[X] dan bandingkan dengan f(X).</p>
  <h4>Batas Cakupan</h4><p>Khusus ketaktereduksian f(X) = X⁴ + X + 1 di 𝔽₂[X]; penentuan orde akarnya dibahas di Bab 14B.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode pengujian Bab 9 dan Bab 13E secara langsung pada kasus n = 4. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa tidak adanya akar f(0) ≠ 0, f(1) ≠ 0 lalu menyimpulkan derajat 4 pasti tak-tereduksi; padahal polinomial seperti X⁴ + X² + 1 tidak punya akar namun tereduksi menjadi (X² + X + 1)².</p>
  </details>
  <details>
  <summary><h3>B. Orde akar f</h3></summary>
  <p><strong>Catatan:</strong> Elemen pembangkit x di dalam hasil bagi 𝔽₂[X]/(X⁴ + X + 1) menghasilkan seluruh 15 elemen tak-nol sebelum kembali ke 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung orde elemen x = X + (f(X)) dalam K₁ = 𝔽₂[X]/(X⁴ + X + 1) serta memverifikasi bahwa f(X) adalah polinomial primitif.</p>
  <h4>Poin bahasan</h4><p>• Reduksi berulang x⁴ = x + 1 di K₁; • pangkat x³ dan x⁵ menurut kriteria orde penuh (15 = 3 ⋅ 5); • tabel pangkat x⁰ hingga x¹⁴.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam model K₁ = 𝔽₂[X]/(X⁴ + X + 1), setiap elemen ditulis sebagai a₃x³ + a₂x² + a₁x + a₀ dengan relasi x⁴ = x + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari relasi x⁴ = x + 1, hitung x³ = x³ ≠ 1 dan x⁵ = x(x + 1) = x² + x ≠ 1. (2) Karena pembagi sejati maksimal dari 15 adalah 3 dan 5, kriteria Bab 12A menjamin ord(x) = 15. (3) Pangkat lengkapnya: x⁰ = 1, x¹ = x, x² = x², x³ = x³, x⁴ = x + 1, x⁵ = x² + x, x⁶ = x³ + x², x⁷ = x³ + x + 1, x⁸ = x² + 1, x⁹ = x³ + x, x¹⁰ = x² + x + 1, x¹¹ = x³ + x² + x, x¹² = x³ + x² + x + 1, x¹³ = x³ + x² + 1, x¹⁴ = x³ + 1, x¹⁵ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penjumlahan x⁵ + x¹⁰ = (x² + x) + (x² + x + 1) = 1, serta x³ ⋅ x¹² = x¹⁵ = 1 membuktikan penggunaan tabel logaritma Zech/eksponen untuk aritmetika K₁. Latihan: Hitung invers dari x² + x + 1 di K₁ dengan memanfaatkan tabel pangkat di atas.</p>
  <h4>Batas Cakupan</h4><p>Khusus model K₁ dengan f(X) = X⁴ + X + 1; model kedua menggunakan g(Y) = Y⁴ + Y³ + 1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 14A dan menjadi pasangan pembanding langsung untuk Bab 14C–14E. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena x⁴ = x + 1, maka x⁸ = x² + 1 dan langsung menduga x¹⁵ ≠ 1 tanpa menghitung atau menguji x³ dan x⁵.</p>
  </details>
  <details>
  <summary><h3>C. Ketaktereduksian g</h3></summary>
  <p><strong>Catatan:</strong> Polinomial g(Y) = Y⁴ + Y³ + 1 adalah polinomial timbal balik dari f dan sama-sama tak-tereduksi di 𝔽₂[Y].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketaktereduksian g(Y) = Y⁴ + Y³ + 1 ∈ 𝔽₂[Y] melalui pembagian maupun hubungan timbal balik terhadap f.</p>
  <h4>Poin bahasan</h4><p>• Evaluasi g(0) dan g(1) di 𝔽₂; • uji keterbagian oleh Y² + Y + 1; • pengenalan bahwa g adalah f*.</p>
  <h4>Definisi &amp; notasi</h4><p>Ditetapkan g(Y) = Y⁴ + Y³ + 1 ∈ 𝔽₂[Y] sebagai modulus kedua pembentuk model K₂ = 𝔽₂[Y]/(Y⁴ + Y³ + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji akar: g(0) = 1 ≠ 0 dan g(1) = 1 + 1 + 1 = 1 ≠ 0, jadi tidak ada faktor linear. (2) Pembagian oleh satu-satunya kuadratik tak-tereduksi memberi Y⁴ + Y³ + 1 = (Y² + Y + 1)(Y² + 1) + Y dengan sisa Y ≠ 0. (3) Atau melalui Bab 13D, g(Y) = Y⁴ f(1/Y) sehingga ketaktereduksian f langsung menjamin ketaktereduksian g.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari identitas Y⁴ + Y³ + 1 = (Y² + Y + 1)(Y² + 1) + Y, sisa Y ≠ 0 menutup kemungkinan faktorisasi kuadratik atas 𝔽₂. Latihan: Periksa semua 16 polinomial berderajat 4 di 𝔽₂[X] dengan suku konstan 1 dan simpulkan mana saja yang tereduksi oleh X² + X + 1.</p>
  <h4>Batas Cakupan</h4><p>Khusus ketaktereduksian g(Y) = Y⁴ + Y³ + 1 di 𝔽₂[Y].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembandingan model kuartik dari Bab 14A–14B menuju verifikasi orde akar g pada Bab 14D. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan letak suku tengah dari X menjadi Y³ mengubah ketaktereduksian atau derajat polinomial secara sembarang.</p>
  </details>
  <details>
  <summary><h3>D. Orde akar g</h3></summary>
  <p><strong>Catatan:</strong> Elemen y di dalam 𝔽₂[Y]/(Y⁴ + Y³ + 1) juga berorde 15 dan menjadi elemen primitif bagi model kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orde elemen y = Y + (g(Y)) dalam K₂ = 𝔽₂[Y]/(Y⁴ + Y³ + 1) serta memverifikasi daftar pangkatnya hingga y¹⁵ = 1.</p>
  <h4>Poin bahasan</h4><p>• Relasi reduksi y⁴ = y³ + 1 di K₂; • verifikasi y³ ≠ 1 dan y⁵ ≠ 1; • perbedaan representasi koefisien antara K₁ dan K₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam model K₂ = 𝔽₂[Y]/(Y⁴ + Y³ + 1), aturan reduksi dasar adalah y⁴ = y³ + 1 dengan basis {1, y, y², y³}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) y³ = y³ ≠ 1. (2) Hitung y⁴ = y³ + 1, lalu y⁵ = y(y³ + 1) = y⁴ + y = y³ + y + 1 ≠ 1. (3) Dengan kriteria orde penuh (pembagi prima 15 adalah 3 dan 5), terbukti ord(y) = 15 sehingga g(Y) juga primitif. (4) Tabel pangkat lanjutan: y⁶ = y³ + y² + y + 1, y⁷ = y² + y + 1, y⁸ = y³ + y² + y, y⁹ = y² + 1, y¹⁰ = y³ + y, y¹¹ = y³ + y² + 1, y¹² = y + 1, y¹³ = y² + y, y¹⁴ = y³ + y², y¹⁵ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perhatikan bahwa di K₂ nilai y⁴ = y³ + 1 melibatkan suku berderajat 3, berbeda dengan x⁴ = x + 1 di K₁; namun y¹² = y + 1 tetap menunjukkan adanya elemen berorde 5 yaitu (y³)⁵ = y¹⁵ = 1. Latihan: Tentukan hasil perkalian (y² + y)(y³ + 1) di K₂ baik secara polinomial maupun dengan tabel pangkat.</p>
  <h4>Batas Cakupan</h4><p>Khusus model K₂; pemetaan isomorfik eksplisit K₁ ≅ K₂ disusun di Bab 14E.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahan konkret untuk membangun isomorfisme eksplisit pada Bab 14E. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2 &amp; Bab 3 §3.1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung y⁵ = y ⋅ y⁴ secara salah karena lupa mereduksi ulang y⁴ yang muncul dari perkalian y ⋅ y³.</p>
  </details>
  <details>
  <summary><h3>E. Isomorfisme dua model</h3></summary>
  <p><strong>Catatan:</strong> Kedua model kuartik K₁ dan K₂ isomorfik secara eksplisit melalui pemetaan pembangkit x ↦ y⁻¹ = y³ + y².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun isomorfisme lapangan eksplisit φ : K₁ → K₂ dan memeriksa kelestarian penjumlahan, perkalian, serta tabel submedan 𝔽₄ di dalamnya.</p>
  <h4>Poin bahasan</h4><p>• Pencarian akar f(X) = X⁴ + X + 1 di dalam K₂; • verifikasi φ(x) = y⁻¹ = y³ + y²; • pemetaan empat elemen submedan 𝔽₄ pada kedua model.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan K₁ = 𝔽₂[x]/(x⁴ + x + 1) dan K₂ = 𝔽₂[y]/(y⁴ + y³ + 1), suatu pemetaan linear φ : K₁ → K₂ atas 𝔽₂ menjadi isomorfisme lapangan jika dan hanya jika φ(x) merupakan akar dari f(X) di K₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Di K₂, dari y⁴ + y³ = 1 diperoleh y(y³ + y²) = 1, sehingga y⁻¹ = y³ + y² (= y¹⁴). (2) Evaluasi f(y⁻¹) = (y⁻¹)⁴ + y⁻¹ + 1 = y⁻⁴(1 + y³ + y⁴) = 0 di K₂, atau secara langsung: (y³ + y²)⁴ = (y¹⁴)⁴ = y⁵⁶ = y¹¹ = y³ + y² + 1, sehingga (y³ + y²)⁴ + (y³ + y²) + 1 = 0. (3) Maka φ(a₀ + a₁x + a₂x² + a₃x³) = a₀ + a₁(y³ + y²) + a₂(y³ + y²)² + a₃(y³ + y²)³ adalah isomorfisme lapangan K₁ ≅ K₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Submedan 𝔽₄ = {0, 1, x⁵, x¹⁰} di K₁ dipetakan oleh φ ke {0, 1, (y¹⁴)⁵, (y¹⁴)¹⁰} = {0, 1, y¹⁰, y⁵} = {0, 1, y³ + y, y³ + y + 1} di K₂, tepat menjadi himpunan akar Y² + Y + 1 di K₂. Latihan: Tentukan peta φ(x²) dan φ(x³) dalam basis {1, y, y², y³} secara eksplisit.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan kesetaraan dua representasi F₁₆ menggunakan polinomial primitif; tiga pilihan lain φ(x) berupa konjugat Frobenius dari y⁻¹.</p>
  <h4>Keterkaitan</h4><p>Menutup contoh konkret Bab 14 sekaligus mengantarkan teori automorfisme umum lapangan hingga pada Bab 15. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira peta identitas basis x ↦ y merupakan isomorfisme; padahal y bukan akar dari X⁴ + X + 1 di K₂ karena y⁴ + y + 1 = y³ + y ≠ 0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Automorfisme lapangan hingga</h2></summary>
  <p><strong>Catatan:</strong> Setiap perluasan lapangan hingga bersifat Galois dengan grup automorfisme siklik yang dibangkitkan oleh pemetaan Frobenius.</p>
  <details>
  <summary><h3>A. Galois atas medan prima</h3></summary>
  <p><strong>Catatan:</strong> Lapangan hingga 𝔽_{p^n} merupakan medan pemecah dari polinomial separabel X^{p^n} − X atas 𝔽_p sehingga perluasannya pasti Galois.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa perluasan 𝔽_{p^n}/𝔽_p bersifat normal dan separabel, yakni merupakan perluasan Galois berderajat n.</p>
  <h4>Poin bahasan</h4><p>• 𝔽_{p^n} sebagai medan pemecah X^{p^n} − X; • uji turunan formal untuk separabilitas; • penyimpulan sifat Galois dan orde grup Galois |Gal(𝔽_{p^n}/𝔽_p)| = n.</p>
  <h4>Definisi &amp; notasi</h4><p>Perluasan lapangan hingga 𝔽_{p^n}/𝔽_p adalah perluasan Galois apabila normal dan separabel, sehingga orde grup automorfismenya memenuhi |Aut(𝔽_{p^n}/𝔽_p)| = [𝔽_{p^n} : 𝔽_p] = n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setiap elemen α ∈ 𝔽_{p^n} memenuhi α^{p^n} − α = 0, sedangkan X^{p^n} − X berderajat p^n sehingga seluruh akarnya berada dan terpecah sempurna di 𝔽_{p^n} (normal). (2) Turunan formal d/dX(X^{p^n} − X) = p^n X^{p^n − 1} − 1 = −1 karena char = p, tidak pernah nol, sehingga X^{p^n} − X tak punya akar berulang (separabel). (3) Karena normal dan separabel, 𝔽_{p^n}/𝔽_p adalah perluasan Galois dengan |Gal(𝔽_{p^n}/𝔽_p)| = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perluasan 𝔽₈/𝔽₂ merupakan medan pemecah dari X⁸ − X = X(X + 1)(X³ + X + 1)(X³ + X² + 1) dan memiliki grup Galois berorde 3. Latihan: Tunjukkan bahwa setiap perluasan antara 𝔽_{q^n}/𝔽_q juga bersifat Galois berderajat n.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada teori Galois lapangan hingga; kasus umum teori Galois atas medan tak-hingga tetap di Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat Galois dari Buku 21 dengan orde pemetaan Frobenius pada Bab 15B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Lang, Algebra Ed. 3 (2002), Bab V §5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lapangan berkarakteristik p bisa gagal separabel pada perluasan berhingga; kenyataannya setiap lapangan hingga adalah lapangan sempurna.</p>
  </details>
  <details>
  <summary><h3>B. Orde Frobenius tepat n</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan Frobenius σ(x) = x^p memiliki orde tepat n sebagai anggota grup automorfisme Aut(𝔽_{p^n}/𝔽_p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa automorfisme Frobenius σ : 𝔽_{p^n} → 𝔽_{p^n} memenuhi σ^n = id dan tidak ada pangkat positif k kurang dari n dengan σ^k = id.</p>
  <h4>Poin bahasan</h4><p>• Identitas σ^n(x) = x^{p^n} = x untuk semua x ∈ 𝔽_{p^n}; • batas atas jumlah akar X^{p^k} − X untuk 1 ≤ k kurang dari n; • penentuan ord(σ) = n.</p>
  <h4>Definisi &amp; notasi</h4><p>Automorfisme Frobenius dasar didefinisikan oleh σ(x) = x^p pada 𝔽_{p^n}. Komposisi k-kali memenuhi σ^k(x) = x^{p^k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setiap x ∈ 𝔽_{p^n} memenuhi x^{p^n} = x, sehingga σ^n = id dan ord(σ) | n. (2) Andaikan σ^k = id untuk suatu 1 ≤ k ≤ n − 1. (3) Maka semua p^n elemen 𝔽_{p^n} menjadi akar polinomial X^{p^k} − X. (4) Dari Bab 11B, polinomial ini maksimal memiliki p^k akar, padahal p^k kurang dari p^n; kontradiksi. (5) Jadi ord(σ) = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₁₆ (p = 2, n = 4), σ(x) = x² memenuhi σ²(x) = x⁴, σ³(x) = x⁸, dan σ⁴(x) = x¹⁶ = x, sehingga ord(σ) = 4. Pada elemen primitif x di 𝔽₂[X]/(X⁴ + X + 1), orbitnya adalah {x, x², x⁴, x⁸} berjumlah 4. Latihan: Tunjukkan dengan contoh di 𝔽₉ bahwa σ(1 + i) = 1 + 2i ≠ 1 + i, sedangkan σ²(1 + i) = 1 + i.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penentuan orde σ atas 𝔽_p; perumuman ke basis 𝔽_q disajikan pada Bab 15D.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 15A dan batas akar Bab 11B untuk membuktikan teorema klasifikasi automorfisme di Bab 15C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira ord(σ) adalah p (karakteristik lapangan) bukannya n (derajat perluasan atas 𝔽_p).</p>
  </details>
  <details>
  <summary><h3>C. Semua automorfisme</h3></summary>
  <p><strong>Catatan:</strong> Grup Galois Gal(𝔽_{p^n}/𝔽_p) adalah grup siklik berorde n yang seluruh anggotanya berupa pangkat-pangkat Frobenius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap automorfisme lapangan hingga 𝔽_{p^n} merupakan suatu pangkat pemetaan Frobenius σ^k (0 ≤ k ≤ n − 1).</p>
  <h4>Poin bahasan</h4><p>• Perbandingan orde subgrup siklik ⟨σ⟩ dengan |Gal(𝔽_{p^n}/𝔽_p)|; • setiap automorfisme gelanggang 𝔽_{p^n} otomatis mengikat 𝔽_p; • daftar lengkap automorfisme.</p>
  <h4>Definisi &amp; notasi</h4><p>Grup automorfisme lapangan 𝔽_{p^n} adalah Aut(𝔽_{p^n}) = Gal(𝔽_{p^n}/𝔽_p) = ⟨σ⟩ = {id, σ, σ², …, σ^{n−1}} ≅ ℤ/nℤ.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setiap automorfisme φ : 𝔽_{p^n} → 𝔽_{p^n} harus memetakan 1 ke 1 sehingga mengikat seluruh kelipatan 1, yaitu submedan prima 𝔽_p; jadi Aut(𝔽_{p^n}) = Gal(𝔽_{p^n}/𝔽_p). (2) Dari Bab 15A, |Gal(𝔽_{p^n}/𝔽_p)| = n. (3) Dari Bab 15B, subgrup siklik ⟨σ⟩ ⊆ Gal(𝔽_{p^n}/𝔽_p) juga berorde n. (4) Kesamaan kardinalitas berhingga memaksa ⟨σ⟩ = Gal(𝔽_{p^n}/𝔽_p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu-satunya automorfisme tak-trivial dari 𝔽₄ adalah konjugasi σ(α) = α² yang menukar α dan α + 1. Untuk 𝔽₈ hanya ada 3 automorfisme: x ↦ x, x ↦ x², dan x ↦ x⁴. Latihan: Tentukan seluruh 4 automorfisme dari 𝔽₁₆ beserta aksinya pada elemen primitif x.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi automorfisme lapangan atas medan prima; automorfisme relatif atas 𝔽_q dibahas pada Bab 15D.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan hasil Bab 15A–15B sebelum memperluas ke medan dasar sembarang 𝔽_q pada Bab 15D. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3.</p>
  <h4>Kesalahan umum</h4><p>Mencari automorfisme tambahan di luar pangkat Frobenius dengan membayangkan teori Galois non-abelian seperti pada perluasan ℚ.</p>
  </details>
  <details>
  <summary><h3>D. Dasar Fq</h3></summary>
  <p><strong>Catatan:</strong> Jika medan dasar diganti dari 𝔽_p menjadi 𝔽_q dengan q = p^d, grup Galois perluasan 𝔽_{q^m}/𝔽_q tetap siklik berorde m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperumum teorema grup automorfisme untuk perluasan relatif 𝔽_{q^m}/𝔽_q dengan pembangkit Frobenius relatif σ_q(x) = x^q.</p>
  <h4>Poin bahasan</h4><p>• Definisi Frobenius relatif σ_q(x) = x^q; • hubungan σ_q = σ^d dengan 𝔽_q = Fix(σ^d); • orde σ_q tepat m dan isomorfisme Gal(𝔽_{q^m}/𝔽_q) ≅ ℤ/mℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk q = p^d dan perluasan 𝔽_{q^m}/𝔽_q berderajat m, pemetaan Frobenius relatif atas 𝔽_q adalah σ_q : 𝔽_{q^m} → 𝔽_{q^m} dengan σ_q(x) = x^q.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pada 𝔽_{q^m} = 𝔽_{p^{dm}}, grup Gal(𝔽_{q^m}/𝔽_p) = ⟨σ⟩ siklik berorde dm. (2) Elemen x berada di 𝔽_q jika dan hanya jika x^q = x, yaitu σ^d(x) = x. (3) Oleh korespondensi Galois (atau perhitungan orde langsung), subgrup yang mengikat 𝔽_q adalah ⟨σ^d⟩ = ⟨σ_q⟩ yang berorde dm/d = m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perluasan 𝔽₁₆/𝔽₄ berderajat m = 2 atas q = 4. Grup Gal(𝔽₁₆/𝔽₄) dibangkitkan oleh σ₄(x) = x⁴ = σ²(x) yang berorde 2, terdiri dari {id, x ↦ x⁴}. Latihan: Tentukan pembangkit dan orde grup Gal(𝔽₆₄/𝔽₄) serta Gal(𝔽₆₄/𝔽₈).</p>
  <h4>Batas Cakupan</h4><p>Menangani perluasan relatif antar lapangan hingga; peta tetap (fixed field) akan didalami pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 15C dan menjadi bahan utama korespondensi submedan pada Bab 16–17. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.2; Lang, Algebra Ed. 3 (2002), Bab V §5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan x ↦ x^p untuk memetakan perluasan atas 𝔽_q tanpa memperhatikan bahwa x^p belum tentu mengikat elemen di 𝔽_q.</p>
  </details>
  <details>
  <summary><h3>E. Separabilitas hingga</h3></summary>
  <p><strong>Catatan:</strong> Seluruh perluasan lapangan hingga bersifat separabel karena setiap lapangan hingga adalah lapangan sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat kesempurnaan lapangan hingga sehingga tidak pernah muncul polinomial tak-tereduksi yang tak-separabel.</p>
  <h4>Poin bahasan</h4><p>• Definisi lapangan sempurna pada karakteristik p; • surjektivitas pemetaan Frobenius pada lapangan hingga; • pembuktian bahwa setiap polinomial tak-tereduksi di 𝔽_q[X] hanya punya akar tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu lapangan F berkarakteristik p disebut lapangan sempurna (perfect field) apabila pemetaan Frobenius x ↦ x^p bersifat surjektif (F^p = F). Setiap lapangan hingga bersifat sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pemetaan Frobenius σ : 𝔽_q → 𝔽_q adalah homomorfisme lapangan, sehingga selalu injektif (kernelnya {0}). (2) Karena 𝔽_q himpunan berhingga, pemetaan injektif dari 𝔽_q ke dirinya sendiri pasti bijektif (surjektif). (3) Oleh karena itu setiap elemen memiliki akar ke-p di 𝔽_q. (4) Andaikan suatu f ∈ 𝔽_q[X] tak-tereduksi memiliki f'(X) = 0, maka f(X) = g(X^p) = (h(X))^p dengan koefisien diambil akar ke-p-nya; kontradiksi dengan ketaktereduksian f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas lapangan tak-hingga 𝔽_p(T) (tidak sempurna), polinomial X^p − T tak-tereduksi namun tak-separabel. Kejadian seperti ini mustahil terjadi pada 𝔽_q[X]. Latihan: Buktikan bahwa untuk setiap a ∈ 𝔽_{2^n}, akar kuadrat tunggal dari a adalah a^{2^{n−1}}.</p>
  <h4>Batas Cakupan</h4><p>Membatasi analisis kesempurnaan pada lapangan hingga; contoh tandingan 𝔽_p(T) hanya sebagai kontras.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi jaminan struktur bersih bagi klasifikasi submedan di Bab 16. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5 &amp; Bab 14 §14.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap akar kuadrat atau akar ke-p di lapangan berhingga tidak ada, padahal di 𝔽_q operasi pangkat p justru selalu dapat dibalik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Submedan melalui akar tetap</h2></summary>
  <p><strong>Catatan:</strong> Setiap submedan dari 𝔽_{p^n} ditentukan secara tunggal oleh syarat pembagi d | n dan bertepatan dengan himpunan akar X^{p^d} − X.</p>
  <details>
  <summary><h3>A. Derajat membagi</h3></summary>
  <p><strong>Catatan:</strong> Jika 𝔽_{p^d} merupakan submedan dari 𝔽_{p^n}, maka derajat d wajib membagi n secara habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan syarat perlu d | n agar suatu lapangan berorde p^d dapat termuat di dalam lapangan berorde p^n.</p>
  <h4>Poin bahasan</h4><p>• Rumus menara derajat perluasan [𝔽_{p^n} : 𝔽_p] = [𝔽_{p^n} : 𝔽_{p^d}][𝔽_{p^d} : 𝔽_p]; • interpretasi 𝔽_{p^n} sebagai ruang vektor atas 𝔽_{p^d}; • penolakan penyematan untuk d ∤ n.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan L ⊆ 𝔽_{p^n} suatu submedan. Karena L memuat medan prima 𝔽_p, maka |L| = p^d dengan d = [L : 𝔽_p].</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sebagai ruang vektor atas L, 𝔽_{p^n} berdimensi m = [𝔽_{p^n} : L], sehingga |𝔽_{p^n}| = |L|^m = (p^d)^m = p^{dm}. (2) Sebaliknya |𝔽_{p^n}| = p^n. (3) Karena p ≥ 2, penyamaan p^{dm} = p^n memaksa n = dm, sehingga d | n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapangan 𝔽₄ (p = 2, d = 2) tidak dapat termuat di dalam 𝔽₈ (p = 2, n = 3) karena 2 ∤ 3, namun termuat di 𝔽₁₆ (n = 4) karena 2 | 4. Lapangan 𝔽₉ tidak mungkin berada di 𝔽₁₆ karena karakteristiknya berbeda (3 ≠ 2). Latihan: Tentukan semua kemungkinan orde submedan di dalam 𝔽_{2^{12}}.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan syarat perlu d | n; bukti syarat cukup (eksistensi submedan) dilanjutkan pada Bab 16B–16C.</p>
  <h4>Keterkaitan</h4><p>Memakai dimensi ruang vektor dari Bab 2 untuk membuka konstruksi submedan pada Bab 16B–16D. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1 Teorema 2.6; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena 4 kurang dari 8, maka 𝔽₄ harus termuat di dalam 𝔽₈.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian polinomial</h3></summary>
  <p><strong>Catatan:</strong> Pembagian habis bilangan bulat d | n menyiratkan (p^d − 1) | (p^n − 1), yang memaksa X^{p^d} − X membagi habis X^{p^n} − X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan identitas aljabar bahwa d | n mengakibatkan X^{p^d} − X membagi X^{p^n} − X di dalam 𝔽_p[X].</p>
  <h4>Poin bahasan</h4><p>• Identitas faktorisasi t^m − 1 = (t − 1)(t^{m−1} + … + 1); • substitusi t = p^d untuk pembagian eksponen; • substitusi polinomial T = X^{p^d − 1} untuk pembagian X^{p^n − 1} − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang bilangan bulat p ≥ 2 dan d, n ≥ 1, berlaku d | n ⇔ (p^d − 1) | (p^n − 1) ⇔ (X^{p^d} − X) | (X^{p^n} − X) dalam 𝔽_p[X].</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Misalkan n = dm. Karena t − 1 membagi t^m − 1 untuk t = p^d, diperoleh (p^d − 1) | (p^{dm} − 1) = (p^n − 1). (2) Tulis p^n − 1 = k(p^d − 1). Dengan identitas aljabar yang sama untuk T = X^{p^d − 1}, maka (X^{p^d − 1} − 1) membagi (X^{k(p^d − 1)} − 1) = (X^{p^n − 1} − 1). (3) Kalikan kedua ruas dengan X untuk memperoleh (X^{p^d} − X) | (X^{p^n} − X).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 2, d = 2, n = 4: 2² − 1 = 3 membagi 2⁴ − 1 = 15. Di 𝔽₂[X], X⁴ − X = X(X³ − 1) membagi X¹⁶ − X = X(X¹⁵ − 1) karena X¹⁵ − 1 = (X³ − 1)(X¹² + X⁹ + X⁶ + X³ + 1). Latihan: Buktikan implikasi sebaliknya: jika (p^d − 1) | (p^n − 1), maka d | n menggunakan algoritma pembagian n = qd + r.</p>
  <h4>Batas Cakupan</h4><p>Identitas murni polinomial dan eksponen yang menjadi mesin pembuktian eksistensi akar pada Bab 16C.</p>
  <h4>Keterkaitan</h4><p>Mengubah syarat keterbagian pangkat dari Bab 16A menjadi keterbagian polinomial untuk Bab 16C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33.</p>
  <h4>Kesalahan umum</h4><p>Mengira X^{p^d} − X membagi X^{p^n} − X hanya karena p^d ≤ p^n tanpa memeriksa keterbagian d | n.</p>
  </details>
  <details>
  <summary><h3>C. Ketertutupan submedan akar</h3></summary>
  <p><strong>Catatan:</strong> Himpunan semua akar dari X^{p^d} − X di dalam 𝔽_{p^n} tertutup terhadap operasi lapangan dan membentuk submedan berorde tepat p^d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan eksistensi submedan berorde p^d untuk setiap pembagi d | n dengan menunjukkan himpunan titik tetap σ^d membentuk submedan.</p>
  <h4>Poin bahasan</h4><p>• Himpunan L_d = {x ∈ 𝔽_{p^n} | x^{p^d} = x} sebagai Fix(σ^d); • sifat homomorfisme x ↦ x^{p^d} menjaga penjumlahan, perkalian, dan invers; • kardinalitas |L_d| = p^d dari pembagian polinomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk d | n, definisikan L_d = {α ∈ 𝔽_{p^n} | α^{p^d} − α = 0} = Fix(σ^d).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jelas 0, 1 ∈ L_d. Jika a, b ∈ L_d, sifat Frobenius pangkat d memberi (a − b)^{p^d} = a^{p^d} − b^{p^d} = a − b dan (ab)^{p^d} = a^{p^d}b^{p^d} = ab; serta untuk a ≠ 0, (a⁻¹)^{p^d} = (a^{p^d})⁻¹ = a⁻¹. Jadi L_d adalah submedan dari 𝔽_{p^n}. (2) Dari Bab 16B, X^{p^d} − X membagi X^{p^n} − X yang terpecah atas faktor linear berbeda di 𝔽_{p^n}; maka X^{p^d} − X memiliki tepat p^d akar berbeda di 𝔽_{p^n}, sehingga |L_d| = p^d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₆₄ (p = 2, n = 6), pembagi 6 adalah 1, 2, 3, 6. Himpunan akar X⁴ − X memberi submedan 𝔽₄ berorde 4, dan himpunan akar X⁸ − X memberi submedan 𝔽₈ berorde 8. Latihan: Tunjukkan secara langsung bahwa jika α ∈ L_d maka −α ∈ L_d khususnya untuk p = 2 maupun p ganjil.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan eksistensi submedan berorde p^d; ketunggalannya diselesaikan pada Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Menggunakan Bab 16B dan menyiapkan pembuktian keunikan submedan pada Bab 16D. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan akar suatu polinomial sembarang di lapangan hingga selalu membentuk submedan; sifat ini khusus karena x ↦ x^{p^d} adalah automorfisme.</p>
  </details>
  <details>
  <summary><h3>D. Keunikan submedan</h3></summary>
  <p><strong>Catatan:</strong> Di dalam 𝔽_{p^n}, hanya terdapat tepat satu submedan untuk setiap pembagi d | n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan keunikan submedan berorde p^d di dalam 𝔽_{p^n} dan merangkum Teorema Klasifikasi Submedan Lapangan Hingga.</p>
  <h4>Poin bahasan</h4><p>• Setiap submedan K berorde p^d wajib memenuhi x^{p^d} = x; • inklusi K ⊆ L_d dan kesamaan ukuran |K| = |L_d| = p^d; • korespondensi 1-1 antara submedan 𝔽_{p^n} dan pembagi positif n.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap submedan K ⊆ 𝔽_{p^n} berorde p^d harus bertepatan dengan L_d = {α ∈ 𝔽_{p^n} | α^{p^d} = α}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Misalkan K sembarang submedan dari 𝔽_{p^n} dengan |K| = p^d. (2) Menurut Bab 2 dan 11C, setiap elemen tak-nol di K^× berorde membagi p^d − 1 sehingga memenuhi α^{p^d − 1} = 1, dan bersama 0 diperoleh α^{p^d} = α untuk semua α ∈ K. (3) Ini berarti K ⊆ L_d. (4) Karena |K| = p^d = |L_d| berhingga, haruslah K = L_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 𝔽₁₆, pembagi dari 4 hanya {1, 2, 4}, sehingga 𝔽₁₆ memiliki tepat 3 submedan: 𝔽₂, satu salinan tunggal 𝔽₄, dan 𝔽₁₆ sendiri. Tidak ada dua submedan berorde 4 yang berbeda di dalam 𝔽₁₆. Latihan: Berapa banyak submedan berbeda yang dimiliki oleh 𝔽_{2^{12}}?</p>
  <h4>Batas Cakupan</h4><p>Khusus ketunggalan submedan di dalam satu 𝔽_{p^n} tetap; struktur kekisi lengkapnya dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan Teorema Submedan Lapangan Hingga untuk mendasari kekisi keterbagian pada Bab 17. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bisa terdapat beberapa salinan berbeda dari 𝔽₄ di dalam 𝔽₁₆ sebagaimana suatu grup siklik bisa punya beberapa subgrup, padahal pada submedan pun pembagi d hanya memberi satu submedan.</p>
  </details>
  <details>
  <summary><h3>E. Contoh tetap empat</h3></summary>
  <p><strong>Catatan:</strong> Pada model 𝔽₁₆ = 𝔽₂[x]/(x⁴ + x + 1), empat akar dari X⁴ + X adalah tepat {0, 1, x⁵, x¹⁰} yang membentuk submedan 𝔽₄.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan memverifikasi secara eksplisit seluruh elemen submedan 𝔽₄ di dalam model kuartik 𝔽₁₆ beserta tabel operasinya.</p>
  <h4>Poin bahasan</h4><p>• Pencarian solusi α⁴ = α menggunakan tabel pangkat x⁰ hingga x¹⁴; • pengecekan 15 | 3k menghasilkan k ∈ {0, 5, 10}; • penjumlahan x⁵ + x¹⁰ = 1 dan perkalian x⁵ ⋅ x¹⁰ = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam 𝔽₁₆ = 𝔽₂[x]/(x⁴ + x + 1), submedan L₂ = {α ∈ 𝔽₁₆ | α⁴ = α} merupakan salinan tunggal 𝔽₄ di dalam 𝔽₁₆.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk α = 0 jelas 0⁴ = 0. (2) Untuk α = x^k (0 ≤ k ≤ 14), syarat (x^k)⁴ = x^k setara dengan x^{3k} = 1, yaitu 15 | 3k atau 5 | k. (3) Nilai k yang memenuhi adalah k = 0 (x⁰ = 1), k = 5 (x⁵ = x² + x), dan k = 10 (x¹⁰ = x² + x + 1). (4) Terlihat bahwa x⁵ + x¹⁰ = (x² + x) + (x² + x + 1) = 1 dan (x⁵)² = x¹⁰, sehingga x⁵ memenuhi X² + X + 1 = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Himpunan {0, 1, x² + x, x² + x + 1} tertutup terhadap penjumlahan dan perkalian di 𝔽₁₆, serta isomorfik dengan 𝔽₄ = 𝔽₂[u]/(u² + u + 1) melalui u ↦ x² + x. Latihan: Tentukan empat elemen submedan 𝔽₄ di dalam model kedua 𝔽₂[y]/(y⁴ + y³ + 1) menggunakan syarat 5 | k.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi komputasi konkret untuk kasus p = 2, d = 2, n = 4.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan teorema Bab 16A–16D pada model F₁₆ Bab 14 sebelum membangun kekisi umum pada Bab 17. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1–2.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira submedan 𝔽₄ di dalam 𝔽₂[x]/(x⁴ + x + 1) berupa polinomial berderajat ≤ 1 seperti {0, 1, x, x + 1}; himpunan {0, 1, x, x + 1} tidak tertutup terhadap perkalian karena x² ∉ {0, 1, x, x + 1}.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Kekisi submedan hingga</h2></summary>
  <p><strong>Catatan:</strong> Himpunan semua submedan dari 𝔽_{p^n} membentuk kekisi yang isomorfik sempurna dengan kekisi pembagi bilangan bulat n.</p>
  <details>
  <summary><h3>A. Inklusi dan keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Submedan 𝔽_{p^a} termuat di dalam 𝔽_{p^b} jika dan hanya jika derajat a membagi b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ekuivalensi penuh antara inklusi dua submedan 𝔽_{p^a} ⊆ 𝔽_{p^b} di dalam 𝔽_{p^n} dan relasi keterbagian a | b.</p>
  <h4>Poin bahasan</h4><p>• Ekuivalensi 𝔽_{p^a} ⊆ 𝔽_{p^b} ⇔ a | b; • pemetaan urutan (order isomorphism) dari kekisi pembagi D(n) ke kekisi submedan Sub(𝔽_{p^n}); • diagram Hasse untuk n = 6 dan n = 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua pembagi a, b dari n, berlaku L_a ⊆ L_b dalam 𝔽_{p^n} jika dan hanya jika a | b, di mana L_d ≅ 𝔽_{p^d} adalah submedan tunggal berorde p^d.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika L_a ⊆ L_b, penerapan Bab 16A pada perluasan L_b/L_a memaksa a | b. (2) Sebaliknya, jika a | b, menurut Bab 16C terdapat submedan berorde p^a di dalam L_b; oleh keunikan submedan di 𝔽_{p^n} (Bab 16D), submedan tersebut wajib sama dengan L_a, sehingga L_a ⊆ L_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽_{2^{12}}, diagram kekisi submedannya identik dengan diagram pembagi 12: 𝔽₂ di dasar; cabang 𝔽₄ dan 𝔽₈; lalu 𝔽₁₆ (memuat 𝔽₄) dan 𝔽₆₄ (memuat 𝔽₄ dan 𝔽₈); hingga 𝔽_{2^{12}} di puncak. Latihan: Gambarlah diagram kekisi submedan dari 𝔽_{3^{18}} dan tentukan mana yang memuat 𝔽_{3^6}.</p>
  <h4>Batas Cakupan</h4><p>Khusus relasi urutan parsial inklusi antar submedan; operasi irisan dan gabungan medan dibahas pada Bab 17B–17C.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi hasil Bab 16 ke struktur kekisi yang dipakai untuk irisan (FPB) dan kompositum (KPK) pada Bab 17B–17C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena p^a kurang dari p^b maka L_a ⊆ L_b, misalnya mengira 𝔽₈ ⊆ 𝔽₁₆ hanya karena 8 kurang dari 16.</p>
  </details>
  <details>
  <summary><h3>B. Irisan submedan</h3></summary>
  <p><strong>Catatan:</strong> Irisan dua submedan berderajat a dan b adalah submedan tunggal berderajat fpb(a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan rumus L_a ∩ L_b = L_{fpb(a, b)} untuk setiap dua submedan di dalam 𝔽_{p^n}.</p>
  <h4>Poin bahasan</h4><p>• Irisan dua submedan adalah submedan; • sifat universal batas bawah terbesar dalam kekisi inklusi-keterbagian; • bukti aljabar langsung melalui fpb(p^a − 1, p^b − 1) = p^{fpb(a,b)} − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang dua pembagi a, b dari n, irisan kedua submedannya memenuhi 𝔽_{p^a} ∩ 𝔽_{p^b} = 𝔽_{p^{fpb(a, b)}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Irisan L_a ∩ L_b merupakan submedan dari 𝔽_{p^n}, sehingga berorde p^d untuk suatu d | n. (2) Karena L_d ⊆ L_a dan L_d ⊆ L_b, Bab 17A memberi d | a dan d | b, jadi d | fpb(a, b). (3) Sebaliknya, g = fpb(a, b) membagi a dan b, sehingga L_g ⊆ L_a ∩ L_b = L_d, memaksa g | d. Jadi d = fpb(a, b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam 𝔽_{2^{12}}, irisan 𝔽_{16} ∩ 𝔽_{64} = 𝔽_{2^4} ∩ 𝔽_{2^6} adalah 𝔽_{2^{fpb(4,6)}} = 𝔽_{2^2} = 𝔽₄. Sementara itu 𝔽₄ ∩ 𝔽₈ = 𝔽₂ karena fpb(2, 3) = 1. Latihan: Tentukan irisan dari 𝔽_{5^{12}} ∩ 𝔽_{5^{18}} di dalam 𝔽_{5^{36}}.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada submedan dalam satu lapangan induk 𝔽_{p^n} yang sama.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 17A dan berpasangan simetris dengan operasi kompositum di Bab 17C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung derajat irisan dengan mengambil min(a, b) bukannya fpb(a, b); misalnya mengira 𝔽₁₆ ∩ 𝔽₆₄ = 𝔽₁₆.</p>
  </details>
  <details>
  <summary><h3>C. Kompositum submedan</h3></summary>
  <p><strong>Catatan:</strong> Submedan terkecil yang memuat gabungan 𝔽_{p^a} dan 𝔽_{p^b} memiliki derajat kpk(a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kompositum dua submedan 𝔽_{p^a} ⋅ 𝔽_{p^b} di dalam 𝔽_{p^n} sama dengan L_{kpk(a, b)}.</p>
  <h4>Poin bahasan</h4><p>• Definisi kompositum dua medan dalam 𝔽_{p^n}; • sifat universal batas atas terkecil dalam kekisi pembagi; • peringatan bahwa gabungan himpunan L_a ∪ L_b bukan lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompositum L_a L_b adalah submedan terkecil dari 𝔽_{p^n} yang memuat L_a ∪ L_b. Untuk pembagi a, b | n, berlaku 𝔽_{p^a} ⋅ 𝔽_{p^b} = 𝔽_{p^{kpk(a, b)}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kompositum L_a L_b adalah suatu submedan L_m dari 𝔽_{p^n}. (2) Karena L_a ⊆ L_m dan L_b ⊆ L_m, Bab 17A memaksa a | m dan b | m, sehingga kpk(a, b) | m. (3) Sebaliknya, jika c = kpk(a, b), maka a | c dan b | c memberi L_a ⊆ L_c dan L_b ⊆ L_c, sehingga L_c memuat L_a ∪ L_b dan memaksa L_m ⊆ L_c, yakni m | c. Jadi m = kpk(a, b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam 𝔽_{2^6} = 𝔽₆₄, kompositum dari 𝔽₄ (derajat 2) dan 𝔽₈ (derajat 3) memiliki derajat kpk(2, 3) = 6, yakni seluruh 𝔽₆₄. Di dalam 𝔽_{2^{12}}, kompositum 𝔽₁₆ (derajat 4) dan 𝔽₆₄ (derajat 6) adalah 𝔽_{2^{kpk(4,6)}} = 𝔽_{2^{12}}. Latihan: Buktikan bahwa gabungan himpunan 𝔽₄ ∪ 𝔽₈ hanya memiliki 4 + 8 − 2 = 10 elemen, jauh dari 64.</p>
  <h4>Batas Cakupan</h4><p>Khusus kompositum di dalam suatu lapangan induk berhingga 𝔽_{p^n} yang telah ditetapkan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi operasi kekisi bersama Bab 17B dan dihubungkan dengan korespondensi Galois di Bab 17D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Lang, Algebra Ed. 3 (2002), Bab V §5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gabungan himpunan 𝔽_{p^a} ∪ 𝔽_{p^b} sudah merupakan submedan atau mengira derajat kompositum selalu a ⋅ b.</p>
  </details>
  <details>
  <summary><h3>D. Subgrup tetap pangkat</h3></summary>
  <p><strong>Catatan:</strong> Korespondensi Galois membalik urutan kekisi: submedan berderajat d adalah medan tetap dari subgrup siklik ⟨σ^d⟩ berorde n/d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kekisi submedan 𝔽_{p^n} dengan kekisi subgrup Gal(𝔽_{p^n}/𝔽_p) = ⟨σ⟩ ≅ ℤ/nℤ melalui Teorema Fundamental Teori Galois.</p>
  <h4>Poin bahasan</h4><p>• Peta balik-urutan d | n ↔ subgrup ⟨σ^d⟩ ≤ ⟨σ⟩; • kesamaan ukuran [𝔽_{p^n} : L_d] = n/d = |⟨σ^d⟩|; • korespondensi operasi fpb dan kpk antar kedua kekisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam grup siklik G = ⟨σ⟩ berorde n, untuk setiap d | n terdapat tepat satu subgrup berorde n/d, yaitu H_d = ⟨σ^d⟩ = {id, σ^d, σ^{2d}, …, σ^{n−d}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 16C, L_d = Fix(⟨σ^d⟩) karena σ^d(x) = x^{p^d}. (2) Sebaliknya, menurut Teorema Fundamental Teori Galois, setiap subgrup H ≤ G berbentuk ⟨σ^d⟩ untuk suatu pembagi tunggal d | n, dan Gal(𝔽_{p^n}/L_d) = H_d memiliki orde n/d = [𝔽_{p^n} : L_d]. (3) Inklusi L_a ⊆ L_b berkorespondensi dengan inklusi terbalik ⟨σ^b⟩ ⊆ ⟨σ^a⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₆₄ (n = 6, G = ⟨σ⟩ ≅ C₆): subgrup ⟨σ²⟩ berorde 3 mengikat submedan 𝔽₄ (derajat 2), sedangkan subgrup ⟨σ³⟩ berorde 2 mengikat submedan 𝔽₈ (derajat 3). Latihan: Tentukan subgrup dari Gal(𝔽_{2^{12}}/𝔽₂) yang mengikat submedan 𝔽₁₆.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan korespondensi Galois khusus untuk grup siklik ℤ/nℤ pada lapangan hingga.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan hasil Bab 15 dan 16 dalam kerangka korespondensi Galois dari Buku 21. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara orde subgrup |⟨σ^d⟩| = n/d dengan derajat submedan [L_d : 𝔽_p] = d.</p>
  </details>
  <details>
  <summary><h3>E. Jangan menjumlah derajat</h3></summary>
  <p><strong>Catatan:</strong> Derajat kompositum dua submedan bukanlah penjumlahan d₁ + d₂ dan bukan selalu hasil kali d₁d₂, melainkan kpk(d₁, d₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan peringatan aritmetika derajat kompositum dan ukuran medan gabungan untuk mencegah kesalahan umum pada kekisi submedan.</p>
  <h4>Poin bahasan</h4><p>• Kesalahan umum menjumlah d₁ + d₂; • kesalahan menganggap d₁d₂ selalu benar meski fpb(d₁, d₂) lebih dari 1; • pengingat beda derajat ekstensi versus kardinalitas p^d.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kompositum 𝔽_{p^a} ⋅ 𝔽_{p^b} = 𝔽_{p^c}, relasi yang benar pada derajatnya adalah c = kpk(a, b) = ab / fpb(a, b), bukan a + b dan bukan selalu ab.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pada perluasan medan, derajat bersifat multiplikatif sepanjang menara perluasan dan hanya sama dengan hasil kali jika fpb(a, b) = 1 (saling bebas linear). (2) Jika fpb(a, b) = g lebih dari 1, kedua submedan berbagi submedan irisan 𝔽_{p^g} berderajat g, sehingga derajat kompositum tereduksi menjadi ab/g = kpk(a, b). (3) Jumlah elemennya adalah p^{kpk(a, b)}, bukan p^a + p^b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kompositum 𝔽₁₆ (derajat 4) dan 𝔽₆₄ (derajat 6) atas 𝔽₂ memiliki derajat kpk(4, 6) = 12 (bukan 4 + 6 = 10 dan bukan 4 ⋅ 6 = 24), sehingga hasilnya 𝔽_{4096}. Latihan: Jelaskan mengapa penjumlahan derajat 4 + 6 = 10 melanggar syarat inklusi Bab 17A karena 4 ∤ 10.</p>
  <h4>Batas Cakupan</h4><p>Catatan penjaga batas aritmetika sebelum memasuki operator trace dan norm pada Bab 18–19.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan pencegahan kesalahan aljabar yang sering muncul saat membaca diagram kekisi. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan derajat perluasan seperti dimensi ruang vektor hasil jumlah langsung, padahal dimensi menara medan bersifat multiplikatif saat saling bebas.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Trace sebagai jumlah konjugat</h2></summary>
  <p><strong>Catatan:</strong> Pemetaan trace memetakan setiap elemen dari perluasan lapangan hingga 𝔽_{q^n} secara linear dan surjektif ke medan dasarnya 𝔽_q.</p>
  <details>
  <summary><h3>A. Nilai trace di medan dasar</h3></summary>
  <p><strong>Catatan:</strong> Jumlah seluruh konjugat Frobenius suatu elemen selalu invarian terhadap automorfisme σ_q sehingga pasti jatuh ke dalam medan dasar 𝔽_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan pemetaan trace relatif Tr_{𝔽_{q^n}/𝔽_q} dan membuktikan bahwa nilainya selalu berada di 𝔽_q.</p>
  <h4>Poin bahasan</h4><p>• Definisi Tr(α) = ∑_{i=0}^{n−1} α^{q^i}; • invariansi Tr(α)^q = Tr(α) lewat pergeseran siklik suku-suku; • nilai khusus Tr(c) = nc untuk c ∈ 𝔽_q.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk α ∈ 𝔽_{q^n}, trace dari 𝔽_{q^n} atas 𝔽_q didefinisikan sebagai Tr_{𝔽_{q^n}/𝔽_q}(α) = α + α^q + α^{q²} + … + α^{q^{n−1}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terapkan Frobenius relatif σ_q pada Tr(α): (Tr(α))^q = ∑_{i=0}^{n−1} (α^{q^i})^q = ∑_{i=0}^{n−1} α^{q^{i+1}}. (2) Karena α^{q^n} = α, suku ke-n kembali menjadi α^{q⁰} = α. (3) Jadi Tr(α)^q = Tr(α), yang berarti Tr(α) ∈ Fix(σ_q) = 𝔽_q. (4) Untuk c ∈ 𝔽_q, c^{q^i} = c sehingga Tr(c) = n ⋅ c (mod p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 𝔽₈/𝔽₂ (q = 2, n = 3), Tr(α) = α + α² + α⁴. Jika α = 1 ∈ 𝔽₂, maka Tr(1) = 1 + 1 + 1 = 3 ≡ 1 ∈ 𝔽₂. Jika α ∈ 𝔽₁₆/𝔽₂ (n = 4), Tr(1) = 4 ≡ 0 ∈ 𝔽₂. Latihan: Tentukan rumus Tr_{𝔽_{q^n}/𝔽_q}(α) dan buktikan bahwa nilai trace sejalan dengan koefisien X^{n−1} pada polinomial karakteristik α.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada definisi dan keanggotaan hasil di 𝔽_q; sifat transitivitas menara trace dirujuk ke Bab 18B–18D.</p>
  <h4>Keterkaitan</h4><p>Menggunakan sifat Frobenius dari Bab 15 untuk membangun operator linear 𝔽_q-bernilai di Bab 18B. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3 Definisi 2.22; Lang, Algebra Ed. 3 (2002), Bab VI §5.</p>
  <h4>Kesalahan umum</h4><p>Mengira Tr(c) = c untuk semua c ∈ 𝔽_q; padahal Tr(c) = n ⋅ c yang bisa bernilai 0 apabila char(𝔽_q) membagi n.</p>
  </details>
  <details>
  <summary><h3>B. Linearitas trace</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan trace bersifat 𝔽_q-linear karena pemetaan pangkat ke-q menghormati penjumlahan dan skalar di 𝔽_q tetap di bawah pangkat q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat linearitas trace atas 𝔽_q serta sifat invarian di bawah pergeseran Frobenius dan transitivitas menara.</p>
  <h4>Poin bahasan</h4><p>• Aditivitas Tr(α + β) = Tr(α) + Tr(β); • homogenitas Tr(cα) = c Tr(α) untuk c ∈ 𝔽_q; • identitas Tr(α^q) = Tr(α) dan komposisi menara.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan Tr : 𝔽_{q^n} → 𝔽_q merupakan transformasi linear dari ruang vektor 𝔽_{q^n} berdimensi n di atas 𝔽_q ke ruang vektor 1-dimensi 𝔽_q.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena (α + β)^{q^i} = α^{q^i} + β^{q^i} (Bab 3), penjumlahan atas i = 0, …, n − 1 langsung memberi Tr(α + β) = Tr(α) + Tr(β). (2) Untuk c ∈ 𝔽_q, karena c^{q^i} = c, diperoleh (cα)^{q^i} = c α^{q^i}, sehingga Tr(cα) = c Tr(α). (3) Pergeseran indeks i memberi Tr(α^q) = Tr(α).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₉ = 𝔽₃[i]/(i² + 1) atas 𝔽₃, Tr(a + bi) = a Tr(1) + b Tr(i) = a(1 + 1) + b(i + i³) = 2a + b(i − i) = 2a (mod 3). Latihan: Verifikasi sifat transitivitas Tr_{E/F}(α) = Tr_{K/F}(Tr_{E/K}(α)) untuk menara F ⊆ K ⊆ E.</p>
  <h4>Batas Cakupan</h4><p>Membahas linearitas atas 𝔽_q; penggunaan linearitas ini untuk membuktikan ketidaknolan dan surjektivitas pada Bab 18C–18D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 18A dan mempersiapkan bukti bahwa trace tidak pernah menjadi pemetaan nol pada Bab 18C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3 Teorema 2.23.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan homogenitas Tr(βα) = β Tr(α) untuk β ∈ 𝔽_{q^n} yang berada di luar medan dasar 𝔽_q.</p>
  </details>
  <details>
  <summary><h3>C. Trace bukan pemetaan nol</h3></summary>
  <p><strong>Catatan:</strong> Polinomial berderajat q^{n−1} dari rumus trace memiliki paling banyak q^{n−1} akar sehingga tidak mungkin bernilai nol pada seluruh q^n elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa Tr_{𝔽_{q^n}/𝔽_q} tidak pernah menjadi pemetaan nol identik meskipun char(𝔽_q) membagi n.</p>
  <h4>Poin bahasan</h4><p>• Bentuk polinomial T(X) = X + X^q + … + X^{q^{n−1}}; • derajat T(X) adalah q^{n−1} kurang dari q^n; • penerapan batas akar Bab 11B.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan Tr : 𝔽_{q^n} → 𝔽_q adalah fungsional linear tak-nol; selalu terdapat γ ∈ 𝔽_{q^n} dengan Tr(γ) ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pandang trace sebagai evaluasi polinomial T(X) = X^{q^{n−1}} + … + X^q + X ∈ 𝔽_q[X]. (2) Polinomial T(X) tak-nol dan berderajat tepat q^{n−1}. (3) Menurut Bab 11B, T(X) memiliki paling banyak q^{n−1} akar di dalam 𝔽_{q^n}. (4) Karena |𝔽_{q^n}| = q^n lebih dari q^{n−1}, pasti terdapat elemen γ ∈ 𝔽_{q^n} sehingga T(γ) = Tr(γ) ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 𝔽₄/𝔽₂ (q = 2, n = 2), char = 2 membagi n = 2 sehingga Tr(0) = 0 dan Tr(1) = 1 + 1 = 0; namun polinomial X² + X berderajat 2 kurang dari 4, dan untuk akar u dari X² + X + 1 diperoleh Tr(u) = u² + u = 1 ≠ 0. Latihan: Temukan satu elemen γ ∈ 𝔽₁₆ dengan Tr_{𝔽₁₆/𝔽₂}(γ) = 1.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan eksistensi elemen ber-trace tak-nol untuk menjamin surjektivitas pada Bab 18D.</p>
  <h4>Keterkaitan</h4><p>Menggunakan batas akar Bab 11B guna menuntaskan sifat surjektivitas pada Bab 18D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan Tr ≡ 0 hanya karena Tr(1) = n ⋅ 1 = 0 saat karakteristik p membagi derajat n.</p>
  </details>
  <details>
  <summary><h3>D. Surjektivitas dan kernel</h3></summary>
  <p><strong>Catatan:</strong> Sebagai pemetaan linear tak-nol menuju ruang 1-dimensi 𝔽_q, trace bersifat surjektif dan setiap nilai di 𝔽_q dicapai tepat q^{n−1} kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan surjektivitas trace, menentukan dimensi serta ukuran kernelnya, dan menjelaskan teorema Hilbert 90 versi aditif.</p>
  <h4>Poin bahasan</h4><p>• Citra ruang vektor 1-dimensi oleh linearitas + elemen tak-nol; • teorema peringkat-nullitas dim ker(Tr) = n − 1; • ukuran setiap serat |Tr⁻¹(c)| = q^{n−1} dan bentuk α = β^q − β.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pemetaan linear Tr : 𝔽_{q^n} → 𝔽_q, citranya Im(Tr) = 𝔽_q dan kernelnya ker(Tr) = {α ∈ 𝔽_{q^n} | Tr(α) = 0} adalah subruang 𝔽_q berdimensi n − 1 dengan kardinalitas q^{n−1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil γ dengan Tr(γ) = a ≠ 0 (Bab 18C). Untuk sebarang c ∈ 𝔽_q, linearitas memberi Tr((c/a)γ) = (c/a)Tr(γ) = c, jadi Tr surjektif. (2) Menurut teorema peringkat-nullitas, dim_{𝔽_q}(ker(Tr)) = n − 1, sehingga |ker(Tr)| = q^{n−1} dan setiap serat Tr⁻¹(c) adalah koset dari ker(Tr) berukuran q^{n−1}. (3) Peta L(β) = β^q − β berkernel 𝔽_q (ukuran q) sehingga citranya berorde q^n / q = q^{n−1}; karena Tr(β^q − β) = 0, diperoleh ker(Tr) = {β^q − β | β ∈ 𝔽_{q^n}}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₈/𝔽₂ (q = 2, n = 3), terdapat tepat 2² = 4 elemen dengan Tr = 0 dan 4 elemen dengan Tr = 1. Dalam 𝔽₂[x]/(x³ + x + 1), elemen 0, x, x², x² + x ber-trace 0, sedangkan 1, x + 1, x² + 1, x² + x + 1 ber-trace 1. Latihan: Gunakan fakta ker(Tr) = Im(β ↦ β² − β) untuk memfaktorkan X² + X + α di 𝔽_{2^n}[X] berdasarkan nilai Tr(α).</p>
  <h4>Batas Cakupan</h4><p>Mencakup struktur aljabar kernel dan Hilbert 90 aditif; aplikasi pada kriptografi dan kode siklik tetap di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat pemetaan trace sebelum membandingkannya dengan pemetaan multiplikatif norm di Bab 19. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3 Teorema 2.25; Lang, Algebra Ed. 3 (2002), Bab VI §6.</p>
  <h4>Kesalahan umum</h4><p>Mengira kernel trace hanyalah {0} atau mengira Hilbert 90 aditif berlaku dengan α = β^q + β pada karakteristik ganjil (padahal tandanya harus kurang: β^q − β).</p>
  </details>
  <details>
  <summary><h3>E. Contoh F9</h3></summary>
  <p><strong>Catatan:</strong> Pada 𝔽₉ = 𝔽₃[i]/(i² + 1) atas 𝔽₃, trace setiap elemen a + bi bernilai sederhana 2a mod 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tabel lengkap trace untuk seluruh 9 elemen di 𝔽₉ atas 𝔽₃ serta memverifikasi sifat linearitas dan pembagian seratnya.</p>
  <h4>Poin bahasan</h4><p>• Rumus eksplisit Tr(a + bi) = (a + bi) + (a + bi)³ mod 3; • perhitungan i³ = −i = 2i di 𝔽₉; • verifikasi 3 elemen per serat untuk nilai 0, 1, dan 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam model 𝔽₉ = 𝔽₃[i]/(i² + 1) atas 𝔽₃, pemetaan trace adalah Tr_{𝔽₉/𝔽₃}(x) = x + x³.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk x = a + bi (a, b ∈ 𝔽₃), hitung (a + bi)³ = a³ + b³i³ = a + b(−i) = a − bi karena a³ = a, b³ = b, dan i² = −1 memaksa i³ = −i. (2) Maka Tr(a + bi) = (a + bi) + (a − bi) = 2a ≡ −a (mod 3). (3) Serat Tr = 0 adalah {0, i, 2i} (3 elemen); serat Tr = 1 adalah {2, 2 + i, 2 + 2i} (3 elemen); serat Tr = 2 adalah {1, 1 + i, 1 + 2i} (3 elemen).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nilai Tr(1 + i) = 2 ⋅ 1 = 2, cocok dengan negatif dari koefisien X pada polinomial minimalnya X² + X + 2 (yaitu −1 ≡ 2 mod 3). Latihan: Hitung tabel trace serupa untuk 𝔽₄ = 𝔽₂[u]/(u² + u + 1) atas 𝔽₂ dan cek hubungannya dengan polinomial minimal.</p>
  <h4>Batas Cakupan</h4><p>Contoh konkret penuh berukuran 9 elemen untuk menguji pemahaman teori Bab 18A–18D.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan menjadi pasangan pembanding bagi perhitungan norm pada 𝔽₉ di Bab 19. Sumber: Judson, Abstract Algebra (2024), Bab 22 §22.1; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memangkatkan i menjadi i³ = −i saat menghitung (a + bi)³, sehingga keliru menduga Tr(a + bi) bergantung pada b.</p>
  </details>
</details>
<details>
<summary><h2>Bab 19: Norm sebagai hasil kali konjugat</h2></summary>
  <p><strong>Catatan:</strong> Pemetaan norm mengalikan seluruh konjugat Frobenius suatu elemen, membentuk homomorfisme grup multiplikatif yang surjektif dari 𝔽_{q^n}^× ke 𝔽_q^×.</p>
  <details>
  <summary><h3>A. Nilai norm di medan dasar</h3></summary>
  <p><strong>Catatan:</strong> Hasil kali semua konjugat Frobenius menyederhanakan pangkat menjadi (q^n − 1)/(q − 1) yang nilainya selalu jatuh ke 𝔽_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan pemetaan norm relatif N_{𝔽_{q^n}/𝔽_q}, menyederhanakan rumusnya sebagai deret geometri eksponen, dan membuktikan nilainya selalu di 𝔽_q.</p>
  <h4>Poin bahasan</h4><p>• Definisi N(α) = ∏_{i=0}^{n−1} α^{q^i} = α^{(q^n − 1)/(q − 1)}; • invariansi N(α)^q = N(α); • nilai N(0) = 0 dan N(c) = c^n untuk c ∈ 𝔽_q.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk α ∈ 𝔽_{q^n}, norm dari 𝔽_{q^n} atas 𝔽_q didefinisikan sebagai N_{𝔽_{q^n}/𝔽_q}(α) = α ⋅ α^q ⋅ α^{q²} ⋯ α^{q^{n−1}} = α^{(q^n − 1)/(q − 1)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Karena 1 + q + … + q^{n−1} = (q^n − 1)/(q − 1), definisi produk langsung identik dengan pangkat tunggal tersebut. (2) Terapkan Frobenius relatif: N(α)^q = (α^{(q^n − 1)/(q − 1)})^q = α^{q + q² + … + q^n} = N(α) karena α^{q^n} = α. (3) Jadi N(α) ∈ Fix(σ_q) = 𝔽_q. (4) Untuk c ∈ 𝔽_q, N(c) = c^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 𝔽₉/𝔽₃ (q = 3, n = 2), (3² − 1)/(3 − 1) = 4 sehingga N(x) = x⁴. Pada 𝔽₉ = 𝔽₃[i]/(i² + 1), N(a + bi) = (a + bi)(a − bi) = a² + b² ∈ 𝔽₃. Khususnya N(1 + i) = 1² + 1² = 2 ∈ 𝔽₃, cocok dengan suku konstan polinomial minimalnya X² + X + 2. Latihan: Tuliskan pangkat eksponen norm untuk 𝔽₁₆/𝔽₂ dan 𝔽₁₆/𝔽₄.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada definisi dan nilai di 𝔽_q; sifat homomorfisme multiplikatif dibahas di Bab 19B.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pola konjugat Frobenius dari Bab 18 menuju sifat multiplikatif pada Bab 19B. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3 Definisi 2.27; Lang, Algebra Ed. 3 (2002), Bab VI §5.</p>
  <h4>Kesalahan umum</h4><p>Mengira N(c) = c untuk semua c ∈ 𝔽_q; padahal N(c) = c^n (misalnya di 𝔽₉/𝔽₃, N(2) = 2² = 4 ≡ 1 mod 3).</p>
  </details>
  <details>
  <summary><h3>B. Sifat multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan norm mempertahankan perkalian dan memetakan elemen tak-nol ke 𝔽_q^× sebagai homomorfisme grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat multiplikatif N(αβ) = N(α)N(β), sifat N(α) = 0 ⇔ α = 0, serta invariansi terhadap konjugat Frobenius.</p>
  <h4>Poin bahasan</h4><p>• Homomorfisme N(αβ) = N(α)N(β); • N(α) = 0 jika dan hanya jika α = 0; • N(α^q) = N(α) dan transitivitas menara norm.</p>
  <h4>Definisi &amp; notasi</h4><p>Restriksi norm pada grup multiplikatif N : 𝔽_{q^n}^× → 𝔽_q^× adalah homomorfisme grup yang memenuhi N(αβ) = N(α)N(β) dan N(α⁻¹) = N(α)⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari eksponen tunggal M = (q^n − 1)/(q − 1), jelas (αβ)^M = α^M β^M = N(α)N(β). (2) Karena 𝔽_{q^n} adalah lapangan, produk α^{q^i} bernilai 0 jika dan hanya jika salah satu faktor α^{q^i} = 0, yang berarti α = 0. (3) Pergeseran faktor oleh pangkat q memberi N(α^q) = N(α).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₉ = 𝔽₃[i]/(i² + 1), N(1 + i) = 2 dan N(2 + i) = 2² + 1² = 2. Hasil kali (1 + i)(2 + i) = 1 + 3i = 1, dan N(1) = 1 ≡ 2 ⋅ 2 (mod 3), membuktikan sifat multiplikatif. Latihan: Buktikan sifat transitivitas N_{E/F}(α) = N_{K/F}(N_{E/K}(α)) untuk menara F ⊆ K ⊆ E.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan struktur homomorfisme; penentuan citra penuh (surjektivitas) dan kernel dikaji pada Bab 19C.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi Bab 19A untuk menyiapkan analisis kernel dan surjektivitas pada Bab 19C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3 Teorema 2.28.</p>
  <h4>Kesalahan umum</h4><p>Mengira norm bersifat aditif (N(α + β) = N(α) + N(β)), padahal di 𝔽₉ = 𝔽₃[i] tampak N(1 + 1) = N(2) = 2² ≡ 1 (mod 3), sedangkan N(1) + N(1) = 1 + 1 = 2 ≠ 1.</p>
  </details>
  <details>
  <summary><h3>C. Norm surjektif atas elemen tak-nol</h3></summary>
  <p><strong>Catatan:</strong> Orde elemen primitif turun tepat sebesar faktor pembagi sehingga norm memetakan 𝔽_{q^n}^× secara surjektif ke 𝔽_q^× dengan kernel berukuran (q^n − 1)/(q − 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan surjektivitas N : 𝔽_{q^n}^× → 𝔽_q^×, menentukan kardinalitas kernelnya, dan menunjukkan hubungannya dengan elemen primitif.</p>
  <h4>Poin bahasan</h4><p>• Peta pembangkit α dari 𝔽_{q^n}^× memiliki orde q − 1 di 𝔽_q^×; • ukuran kernel |ker(N)| = (q^n − 1)/(q − 1); • syarat N(α) menjadi elemen primitif 𝔽_q^×.</p>
  <h4>Definisi &amp; notasi</h4><p>Homomorfisme grup N : 𝔽_{q^n}^× → 𝔽_q^× bersifat surjektif, dan untuk setiap c ∈ 𝔽_q^× terdapat tepat (q^n − 1)/(q − 1) buah elemen α ∈ 𝔽_{q^n}^× dengan N(α) = c.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil elemen primitif α ∈ 𝔽_{q^n}^× (ord(α) = q^n − 1). (2) Maka N(α) = α^{(q^n − 1)/(q − 1)} memiliki orde (q^n − 1) / fpb(q^n − 1, (q^n − 1)/(q − 1)) = q − 1. (3) Jadi N(α) adalah pembangkit seluruh 𝔽_q^×, yang membuktikan bahwa N surjektif pada 𝔽_q^×. (4) Dengan Teorema Isomorfisme Pertama untuk grup, |ker(N)| = |𝔽_{q^n}^×| / |𝔽_q^×| = (q^n − 1)/(q − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₉^×/𝔽₃^×, norm N(x) = x⁴ memetakan pembangkit 1 + i (orde 8) ke (1 + i)⁴ = 2 (orde 2, pembangkit 𝔽₃^×). Terdapat 8/2 = 4 elemen ber-norm 1 (yaitu {1, 2, i, 2i}) dan 4 elemen ber-norm 2 (yaitu {1 + i, 1 + 2i, 2 + i, 2 + 2i}). Latihan: Hitung ukuran setiap serat norm pada 𝔽₁₆^×/𝔽₄^×.</p>
  <h4>Batas Cakupan</h4><p>Menentukan surjektivitas dan ukuran serat pada grup multiplikatif berhingga; bentuk elemen kernel dibahas pada Bab 19D.</p>
  <h4>Keterkaitan</h4><p>Menggunakan eksistensi elemen primitif Bab 11D dan mendasari relasi invers Hilbert 90 multiplikatif di Bab 19D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap elemen yang norm-nya primitif di 𝔽_q^× pasti merupakan elemen primitif di 𝔽_{q^n}^× (kebalikan ini gagal bila fpb tidak memenuhi).</p>
  </details>
  <details>
  <summary><h3>D. Relasi invers</h3></summary>
  <p><strong>Catatan:</strong> Setiap elemen dengan norm sama dengan 1 dapat ditulis sebagai hasil bagi konjugat Frobenius β^{q−1} = β^q / β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan versi multiplikatif Teorema Hilbert 90 pada lapangan hingga untuk mengkarakterisasi kernel pemetaan norm.</p>
  <h4>Poin bahasan</h4><p>• Pemetaan φ(β) = β^q / β = β^{q−1} pada 𝔽_{q^n}^×; • penentuan ker(φ) = 𝔽_q^× berukuran q − 1; • pembuktian ker(N) = Im(φ).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada grup multiplikatif 𝔽_{q^n}^×, elemen α memenuhi N_{𝔽_{q^n}/𝔽_q}(α) = 1 jika dan hanya jika terdapat β ∈ 𝔽_{q^n}^× sehingga α = β^{q−1} = β^q ⋅ β⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Definisikan homomorfisme φ : 𝔽_{q^n}^× → 𝔽_{q^n}^× oleh φ(β) = β^q / β = β^{q−1}. (2) Jelas φ(β) = 1 ⇔ β^q = β ⇔ β ∈ 𝔽_q^×, sehingga |ker(φ)| = q − 1 dan |Im(φ)| = (q^n − 1)/(q − 1). (3) Karena N(β^q / β) = N(β)^q / N(β) = 1, maka Im(φ) ⊆ ker(N). (4) Kesamaan kardinalitas dari Bab 19C memaksa ker(N) = Im(φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di 𝔽₉^×/𝔽₃^×, elemen ber-norm 1 adalah {1, 2, i, 2i}. Dengan β = 1 + i, diperoleh φ(1 + i) = (1 + i)² = 2i (ber-norm 1); dengan β = i, φ(i) = i² = 2; dengan β = 1 + 2i, φ(1 + 2i) = i. Latihan: Tunjukkan semua elemen ber-norm 1 di 𝔽₁₆^×/𝔽₄^× sebagai pangkat kubik β³ = β⁴ / β.</p>
  <h4>Batas Cakupan</h4><p>Khusus karakterisasi ker(N) melalui Hilbert 90 multiplikatif di lapangan hingga.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan versi aditif pada Bab 18D dan menjadi dasar perbandingan struktural di Bab 19E. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3 Teorema 2.25; Lang, Algebra Ed. 3 (2002), Bab VI §6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap β pada representasi α = β^{q−1} bersifat tunggal; nyatanya ada q − 1 pilihan β (yaitu kelipatan skalar cβ dengan c ∈ 𝔽_q^×).</p>
  </details>
  <details>
  <summary><h3>E. Trace versus norm</h3></summary>
  <p><strong>Catatan:</strong> Trace adalah homomorfisme grup aditif berstruktur linear, sedangkan norm adalah homomorfisme grup multiplikatif berstruktur eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara sistematis peran, rumus, ukuran serat, polinomial minimal, dan Hilbert 90 antara trace dan norm.</p>
  <h4>Poin bahasan</h4><p>• Perbandingan jumlah konjugat versus hasil kali konjugat; • peran sebagai koefisien X^{n−1} dan suku konstan pada polinomial karakteristik; • keseragaman serat aditif versus multiplikatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk perluasan 𝔽_{q^n}/𝔽_q, tabel perbandingan mendasar memetakan struktur aditif (Tr : 𝔽_{q^n} → 𝔽_q) melawan struktur multiplikatif (N : 𝔽_{q^n}^× → 𝔽_q^×).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Operasi dan rumus: Tr(α) = ∑ α^{q^i} (homomorfisme aditif 𝔽_q-linear), N(α) = ∏ α^{q^i} (homomorfisme multiplikatif). (2) Ukuran serat: |Tr⁻¹(c)| = q^{n−1} untuk semua c ∈ 𝔽_q; |N⁻¹(c)| = (q^n − 1)/(q − 1) untuk c ∈ 𝔽_q^×, dan |N⁻¹(0)| = 1. (3) Polinomial karakteristik α: f_char(X) = X^n − Tr(α)X^{n−1} + … + (−1)^n N(α). (4) Teorema Hilbert 90: ker(Tr) = {β^q − β} vs ker(N) = {β^q / β}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 𝔽₉/𝔽₃, α = 1 + i memiliki Tr(α) = 2 dan N(α) = 2, tepat mengisi koefisien polinomial minimalnya X² − Tr(α)X + N(α) = X² − 2X + 2 = X² + X + 2 mod 3. Latihan: Tentukan polinomial minimal dari α ∈ 𝔽₈/𝔽₂ jika diketahui Tr(α) = 1 dan α tidak di 𝔽₂ (gunakan N(α) = 1).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan komparatif kedua fungsional dasar lapangan hingga sebelum masuk ke faktorisasi penuh X^{q^n} − X.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19 dengan menyatukan konsep Bab 18 dan 19 menuju struktur faktorisasi Bab 20. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2 §2.3.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda (−1)^n di depan N(α) pada suku konstan polinomial karakteristik, terutama saat derajat n ganjil pada karakteristik ganjil.</p>
  </details>
</details>
<details>
<summary><h2>Bab 20: Faktor X pangkat qⁿ minus X</h2></summary>
  <p><strong>Catatan:</strong> Polinomial X^{q^n} − X terfaktor tepat menjadi hasil kali semua polinomial tak-tereduksi monik atas 𝔽_q yang derajatnya membagi n.</p>
  <details>
  <summary><h3>A. Derajat akar dan pembagi</h3></summary>
  <p><strong>Catatan:</strong> Polinomial tak-tereduksi monik f(X) ∈ 𝔽_q[X] berderajat d membagi habis X^{q^n} − X jika dan hanya jika d membagi n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kriteria keterbagian polinomial tak-tereduksi f(X) terhadap X^{q^n} − X menggunakan derajat perluasan medan akarnya.</p>
  <h4>Poin bahasan</h4><p>• Medan perpanjangan 𝔽_q(α) ≅ 𝔽_{q^d} untuk akar α dari f; • syarat α^{q^n} = α ⇔ 𝔽_{q^d} ⊆ 𝔽_{p^{rn}} = 𝔽_{q^n}; • aplikasi Bab 17A tentang d | n.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan f(X) ∈ 𝔽_q[X] suatu polinomial tak-tereduksi monik berderajat d ≥ 1. Maka f(X) | (X^{q^n} − X) jika dan hanya jika d | n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Misalkan α suatu akar f(X) di medan pemecahnya; maka [𝔽_q(α) : 𝔽_q] = d sehingga 𝔽_q(α) ≅ 𝔽_{q^d}. (2) Karena f tak-tereduksi dan f = irr(α, 𝔽_q), berlaku f(X) | (X^{q^n} − X) jika dan hanya jika α adalah akar X^{q^n} − X, yakni α^{q^n} = α. (3) Ini ekuivalen dengan α ∈ 𝔽_{q^n}, yang artinya 𝔽_q(α) ⊆ 𝔽_{q^n}. (4) Dari Bab 17A (dengan dasar q), 𝔽_{q^d} ⊆ 𝔽_{q^n} jika dan hanya jika d | n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas 𝔽₂, semua faktor tak-tereduksi dari X¹⁶ − X (q = 2, n = 4) harus berderajat pembagi 4, yaitu 1, 2, atau 4; polinomial berderajat 3 seperti X³ + X + 1 tidak akan pernah membagi X¹⁶ − X. Latihan: Buktikan bahwa X² + X + 1 tidak membagi X⁸ − X di 𝔽₂[X].</p>
  <h4>Batas Cakupan</h4><p>Menentukan polinomial tak-tereduksi mana saja yang muncul sebagai faktor; pembuktian ketunggalan faktor disajikan pada Bab 20B.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kekisi submedan Bab 17A dan sifat medan minimal Bab 10 untuk membangun faktorisasi pada Bab 20B. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.2 Lema 3.20; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya polinomial berderajat sama dengan n yang membagi X^{q^n} − X, sehingga melupakan faktor-faktor berderajat pembagi sejati dari n.</p>
  </details>
  <details>
  <summary><h3>B. Produk tanpa pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Karena turunan formalnya −1, X^{q^n} − X tidak memiliki faktor kuadrat dan tepat sama dengan produk semua faktor tak-tereduksi monik berderajat d | n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema faktorisasi lengkap X^{q^n} − X = ∏_{d | n} ∏_{deg(f)=d} f(X) di dalam 𝔽_q[X].</p>
  <h4>Poin bahasan</h4><p>• Uji akar berulang melalui turunan formal d/dX(X^{q^n} − X) = −1; • sifat relatif prima pasangan polinomial tak-tereduksi monik berbeda; • identitas hasil kali seluruh pembagi d | n.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam 𝔽_q[X], polinomial X^{q^n} − X berfaktor menjadi hasil kali semua polinomial tak-tereduksi monik f(X) ∈ 𝔽_q[X] yang derajatnya membagi n, masing-masing tepat berpangkat 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Turunan formal (X^{q^n} − X)' = −1 tidak memiliki akar bersama dengan X^{q^n} − X, sehingga X^{q^n} − X bebas kuadrat (square-free). (2) Setiap polinomial tak-tereduksi monik f yang membagi X^{q^n} − X memiliki d | n (Bab 20A) dan muncul dengan multiplisitas tepat 1. (3) Sebaliknya, setiap f dengan d | n membagi X^{q^n} − X; karena polinomial-polinomial tak-tereduksi monik berbeda saling koprima, hasil kali semuanya membagi X^{q^n} − X. (4) Setiap faktor tak-tereduksi dari X^{q^n} − X termuat dalam produk itu dan keduanya monik, sehingga keduanya sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk q = 2, n = 4: X¹⁶ − X = X(X + 1) ⋅ (X² + X + 1) ⋅ (X⁴ + X + 1)(X⁴ + X³ + 1)(X⁴ + X³ + X² + X + 1). Jumlah derajat ruas kanan adalah 2(1) + 1(2) + 3(4) = 16. Latihan: Tuliskan faktorisasi lengkap dari X⁹ − X atas 𝔽₃ menjadi polinomial tak-tereduksi monik berderajat 1 dan 2.</p>
  <h4>Batas Cakupan</h4><p>Mendasari penentuan jumlah polinomial tak-tereduksi monik berderajat n pada Bab 20C–20D.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan Bab 20A menjadi rumus penghitungan derajat dan jumlah polinomial di Bab 20C. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.2 Teorema 3.20; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan polinomial non-monik atas 𝔽_q (untuk q ≥ 3) atau mengira faktor linear bisa muncul berpangkat lebih dari 1.</p>
  </details>
  <details>
  <summary><h3>C. Identitas hitung derajat</h3></summary>
  <p><strong>Catatan:</strong> Penyamaan derajat pada faktorisasi X^{q^n} − X menghasilkan identitas fundamental q^n = ∑_{d | n} d ⋅ I_q(d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan identitas Gauss untuk banyaknya polinomial tak-tereduksi monik berderajat d atas 𝔽_q dan membuktikan eksistensinya untuk setiap d ≥ 1.</p>
  <h4>Poin bahasan</h4><p>• Definisi I_q(d) sebagai jumlah polinomial tak-tereduksi monik berderajat d di 𝔽_q[X]; • penyamaan derajat kedua ruas Bab 20B; • pembuktian I_q(n) ≥ 1 untuk semua q dan n.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasikan I_q(d) sebagai banyaknya polinomial tak-tereduksi monik berderajat d dalam 𝔽_q[X]. Untuk setiap n ≥ 1 berlaku identitas ∑_{d | n} d ⋅ I_q(d) = q^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Membandingkan derajat ruas kiri dan kanan pada Bab 20B langsung memberi q^n = ∑_{d | n} d ⋅ I_q(d). (2) Pisahkan suku d = n: n ⋅ I_q(n) = q^n − ∑_{d | n, d kurang dari n} d ⋅ I_q(d). (3) Karena ∑_{d | n, d kurang dari n} d ⋅ I_q(d) ≤ ∑_{k=1}^{n−1} q^k = (q^n − q)/(q − 1) kurang dari q^n, selalu berlaku n ⋅ I_q(n) ≥ 1, sehingga I_q(n) ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk q = 2, n = 4: 1⋅I₂(1) + 2⋅I₂(2) + 4⋅I₂(4) = 16. Karena I₂(1) = 2 dan I₂(2) = 1, diperoleh 2 + 2 + 4⋅I₂(4) = 16, maka I₂(4) = 12/4 = 3. Latihan: Hitung I₃(2) dan I₃(3) menggunakan identitas hitung derajat di atas.</p>
  <h4>Batas Cakupan</h4><p>Identitas penjumlahan pembagi sebelum pembalikan Möbius disajikan secara eksplisit pada Bab 20D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan faktorisasi Bab 20B dengan rumus tertutup inversi Möbius di Bab 20D. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.2 Teorema 3.25; Artin, Algebra Ed. 2 (2011), Bab 15 §15.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan I_q(d) dengan derajat d saat menghitung total derajat di ruas kanan.</p>
  </details>
  <details>
  <summary><h3>D. Rekursi tak-tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Melalui inversi Möbius atau pengurangan berulang atas pembagi sejati, nilai tepat I_q(n) dapat dihitung untuk sebarang derajat n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan rumus inversi Möbius untuk menghitung I_q(n) secara langsung serta mempraktikkan perhitungannya untuk n = 1 hingga 6.</p>
  <h4>Poin bahasan</h4><p>• Definisi fungsi Möbius μ(k); • rumus tertutup I_q(n) = (1/n) ∑_{d | n} μ(n/d) q^d; • contoh hitungan eksplisit I₂(6) dan I₃(4).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya polinomial tak-tereduksi monik berderajat n atas 𝔽_q diberikan oleh rumus inversi Möbius I_q(n) = (1/n) ∑_{d | n} μ(n/d) q^d, dengan μ(1) = 1, μ(k) = (−1)^r untuk hasil kali r prima berbeda, dan μ(k) = 0 bila k habis dibagi kuadrat prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terapkan inversi Möbius pada identitas f(n) = ∑_{d | n} g(d) dengan f(n) = q^n dan g(d) = d ⋅ I_q(d). (2) Diperoleh n ⋅ I_q(n) = ∑_{d | n} μ(n/d) q^d. (3) Bagi kedua ruas dengan n untuk memperoleh nilai I_q(n). (4) Untuk derajat kecil, cukup hitung secara rekursif: I_q(n) = (q^n − ∑_{d | n, d kurang dari n} d ⋅ I_q(d)) / n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung I₂(6) dengan μ: pembagi 6 adalah 1, 2, 3, 6. Maka 6 ⋅ I₂(6) = μ(1)2⁶ + μ(2)2³ + μ(3)2² + μ(6)2¹ = 64 − 8 − 4 + 2 = 54, sehingga I₂(6) = 9. Untuk I₃(4): 4 ⋅ I₃(4) = 3⁴ − 3² = 81 − 9 = 72, maka I₃(4) = 18. Latihan: Hitung I₂(5) dan I₂(8) menggunakan rumus Möbius.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada enumerasi I_q(n) dengan inversi Möbius; sifat dasar fungsi Möbius di teori bilangan dianggap telah dikenal.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan komputasi dari Bab 20C sebelum membandingkan I_q(n) dengan N_prim(q, n) pada Bab 20E. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.2 Teorema 3.25.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada fungsi Möbius μ(6) = +1 (dianggap −1) atau memasukkan suku q^k untuk k bukan pembagi n.</p>
  </details>
  <details>
  <summary><h3>E. Primitif himpunan bagian tak-tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Setiap polinomial primitif pasti tak-tereduksi, tetapi himpunan polinomial tak-tereduksi juga memuat polinomial berorde lebih kecil dari q^n − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara kuantitatif himpunan polinomial primitif terhadap himpunan semua polinomial tak-tereduksi monik berderajat n atas 𝔽_q.</p>
  <h4>Poin bahasan</h4><p>• Inklusi ketat N_prim(q, n) ≤ I_q(n); • kasus kesamaan hanya saat q^n − 1 prima atau kondisi khusus tertentu; • pemisahan orde dalam derajat yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap q dan n ≥ 1, berlaku hubungan himpunan {Polinomial Primitif berderajat n atas 𝔽_q} ⊆ {Polinomial Tak-tereduksi Monik berderajat n atas 𝔽_q}, dengan N_prim(q, n) = φ(q^n − 1)/n ≤ I_q(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setiap polinomial primitif berderajat n adalah polinomial minimal suatu elemen α ∈ 𝔽_{q^n}^× sehingga otomatis monik dan tak-tereduksi berderajat n. (2) Sebaliknya, akar f ∈ I_q(n) berorde membagi q^n − 1 (tidak membagi q^d − 1 untuk d kurang dari n). (3) Jika q^n − 1 memiliki pembagi sejati d_ord yang tidak membagi q^d − 1, muncul polinomial tak-tereduksi non-primitif berderajat n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Atas 𝔽₂ berderajat 4, I₂(4) = 3 sedangkan N_prim(2, 4) = 2: dua polinomial primitif (X⁴ + X + 1, X⁴ + X³ + 1) berorde 15, dan satu polinomial tak-tereduksi non-primitif (X⁴ + X³ + X² + X + 1) berorde 5. Atas 𝔽₂ berderajat 3, I₂(3) = (8 − 2)/3 = 2 dan N_prim(2, 3) = φ(7)/3 = 2 sehingga untuk n = 3 semua polinomial tak-tereduksi kebetulan primitif karena 7 prima. Latihan: Bandingkan I₂(6) = 9 dengan N_prim(2, 6).</p>
  <h4>Batas Cakupan</h4><p>Penjelasan hubungan inklusi dan contoh pemisah; tabel lengkap kasus kecil dirangkum di Bab 21.</p>
  <h4>Keterkaitan</h4><p>Menutup teori utama Bab 20 dan mengintegrasikan rumus Bab 13C serta Bab 20D menuju dossier akhir di Bab 21. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 3 §3.1–3.2.</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi kasus n = 3 atas 𝔽₂ (yang semuanya primitif karena 2³ − 1 = 7 prima) ke n = 4 atau n = 6.</p>
  </details>
</details>
<details>
<summary><h2>Bab 21: Dossier akhir lapangan hingga</h2></summary>
  <p><strong>Catatan:</strong> Rangkuman referensi siap pakai untuk model kanonik 𝔽₄, 𝔽₉, 𝔽₁₆, kekisi submedan, dan batas cakupan menuju cabang berikutnya.</p>
  <details>
  <summary><h3>A. Dossier F4</h3></summary>
  <p><strong>Catatan:</strong> Rekapitulasi lengkap model 𝔽₄ = 𝔽₂[u]/(u² + u + 1), tabel operasi 4 × 4, orde elemen, dan automorfisme Frobeniusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan dossier ringkas dan terverifikasi penuh untuk lapangan hingga terkecil non-prima 𝔽₄.</p>
  <h4>Poin bahasan</h4><p>• Modulus tunggal primitif u² + u + 1; • tabel penjumlahan dan perkalian lengkap {0, 1, u, u + 1}; • 2 elemen primitif, submedan 𝔽₂, trace, dan norm.</p>
  <h4>Definisi &amp; notasi</h4><p>Model kanonik: 𝔽₄ = 𝔽₂[u]/(u² + u + 1) dengan char = 2, |𝔽₄| = 4, |𝔽₄^×| = 3, dan u² = u + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Elemen: {0, 1, u, u² = u + 1}. (2) Orde multiplikatif: ord(1) = 1, ord(u) = 3, ord(u + 1) = 3. (3) Invers aditif: setiap elemen adalah lawannya sendiri (−x = x). (4) Invers multiplikatif: 1⁻¹ = 1, u⁻¹ = u + 1, (u + 1)⁻¹ = u. (5) Frobenius σ(x) = x²: menukar u ↔ u + 1 dan mengikat {0, 1}. (6) Trace &amp; Norm atas 𝔽₂: Tr(0) = Tr(1) = 0, Tr(u) = Tr(u + 1) = 1; N(0) = 0, N(1) = N(u) = N(u + 1) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cek identitas (u + 1)² = u² + 1 = (u + 1) + 1 = u dan N(u) = u ⋅ u² = u³ = 1. Latihan: Gunakan dossier ini untuk menentukan akar-akar persamaan kuadrat X² + uX + (u + 1) = 0 di 𝔽₄ dan periksa nilai trace serta norm setiap akarnya.</p>
  <h4>Batas Cakupan</h4><p>Referensi cepat terpadu untuk 𝔽₄; bebas dari detail konstruksi dasar yang sudah dibuktikan di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyusun ulang hasil Bab 7, 13, 15, 18, dan 19 ke dalam satu lembar kerja untuk 𝔽₄. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Keliru menghitung u + u = 2u ≠ 0 pada karakteristik 2 atau menganggap 𝔽₄ memiliki submedan sejati selain 𝔽₂.</p>
  </details>
  <details>
  <summary><h3>B. Dossier F9</h3></summary>
  <p><strong>Catatan:</strong> Rekapitulasi lengkap model 𝔽₉ = 𝔽₃[i]/(i² + 1), pangkat elemen primitif 1 + i, konjugasi, trace, dan normnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan dossier lengkap untuk lapangan hingga berkarakteristik ganjil 𝔽₉ atas 𝔽₃ beserta pangkat pembangkit multiplikatifnya.</p>
  <h4>Poin bahasan</h4><p>• Modulus i² + 1 (non-primitif, orde 4) versus modulus primitif X² + X + 2; • tabel pangkat α = 1 + i berorde 8; • Frobenius σ(x) = x³ dan tabel trace-norm.</p>
  <h4>Definisi &amp; notasi</h4><p>Model standar: 𝔽₉ = 𝔽₃[i]/(i² + 1) dengan char = 3, |𝔽₉| = 9, |𝔽₉^×| = 8, dan i² = 2 ≡ −1 (mod 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Elemen primitif α = 1 + i berorde 8 dengan pangkat: α⁰ = 1, α¹ = 1 + i, α² = 2i, α³ = 1 + 2i, α⁴ = 2, α⁵ = 2 + 2i, α⁶ = i, α⁷ = 2 + i, α⁸ = 1. (2) Elemen primitif lain: 1 + 2i, 2 + i, 2 + 2i (total φ(8) = 4). (3) Polinomial primitif atas 𝔽₃: X² + X + 2 (akar 1 + i, 1 + 2i) dan X² + 2X + 2 (akar 2 + i, 2 + 2i). (4) Frobenius σ(a + bi) = a + 2bi. (5) Trace &amp; Norm: Tr(a + bi) = 2a mod 3; N(a + bi) = a² + b² mod 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghitung (1 + 2i)⁻¹ di 𝔽₉ dapat langsung memakai tabel pangkat α³ ⋅ α⁵ = α⁸ = 1, sehingga (1 + 2i)⁻¹ = 2 + 2i. Atau memakai norm: (1 − 2i)/N(1 + 2i) = (1 + i)/2 = 2(1 + i) = 2 + 2i. Latihan: Verifikasi polinomial minimal dari 2 + i dengan menghitung Tr(2 + i) dan N(2 + i).</p>
  <h4>Batas Cakupan</h4><p>Referensi siap pakai untuk 𝔽₉; perbedaan antara modulus i² + 1 dan modulus primitif ditegaskan jelas.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 8, 12, 13, 18, dan 19 khusus untuk 𝔽₉ sebagai contoh standar karakteristik ganjil. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap i adalah elemen primitif di 𝔽₉ hanya karena i membangkitkan 𝔽₃(i) = 𝔽₉, padahal ord(i) = 4 bukan 8.</p>
  </details>
  <details>
  <summary><h3>C. Dossier F16</h3></summary>
  <p><strong>Catatan:</strong> Rekapitulasi dua model primitif 𝔽₁₆, klasifikasi ke-15 elemen tak-nol menurut ordinya, dan isomorfisme kanoniknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan dossier operasional 𝔽₁₆ yang memuat polinomial kuartik tak-tereduksi, distribusi orde elemen, dan pemetaan antar model.</p>
  <h4>Poin bahasan</h4><p>• Tiga polinomial tak-tereduksi derajat 4 atas 𝔽₂: dua primitif (orde 15) dan satu non-primitif (orde 5); • distribusi orde pada 𝔽₁₆^× (orde 1, 3, 5, 15); • isomorfisme eksplisit x ↦ y³ + y².</p>
  <h4>Definisi &amp; notasi</h4><p>Dua model primitif: K₁ = 𝔽₂[x]/(x⁴ + x + 1) dan K₂ = 𝔽₂[y]/(y⁴ + y³ + 1), keduanya berkarakteristik 2 dan berorde 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Faktorisasi 𝔽₁₆^× berorde 15: 1 elemen berorde 1 ({1}); φ(3) = 2 elemen berorde 3 ({x⁵, x¹⁰}); φ(5) = 4 elemen berorde 5 ({x³, x⁶, x⁹, x¹²}); φ(15) = 8 elemen berorde 15 ({x, x², x⁴, x⁷, x⁸, x¹¹, x¹³, x¹⁴}). (2) Ketiga polinomial tak-tereduksi monik derajat 4 di 𝔽₂[X]: X⁴ + X + 1 (primitif), X⁴ + X³ + 1 (primitif), dan X⁴ + X³ + X² + X + 1 (orde 5). (3) Submedan 𝔽₄ di K₁ adalah {0, 1, x⁵, x¹⁰}. (4) Isomorfisme K₁ → K₂ diberikan oleh x ↦ y⁻¹ = y³ + y².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Akar dari X⁴ + X³ + X² + X + 1 di K₁ tepat terdiri dari 4 elemen berorde 5 yaitu {x³, x⁶, x⁹, x¹²}. Latihan: Gunakan distribusi orde di atas untuk menentukan elemen mana di K₁ yang menjadi akar X⁴ + X³ + 1 (jawab: invers-invers dari {x, x², x⁴, x⁸}, yaitu {x¹⁴, x¹³, x¹¹, x⁷}).</p>
  <h4>Batas Cakupan</h4><p>Referensi lengkap untuk 𝔽₁₆; tabel pangkat lengkap 15 elemen telah dirinci pada Bab 14B dan 14D.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 14, 16E, dan 20E untuk kasus 𝔽₁₆. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2–3; Judson, Abstract Algebra (2024), Bab 22 §22.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua elemen 𝔽₁₆^× berorde 15 atau menyangka X⁴ + X³ + X² + X + 1 tereduksi karena memiliki 5 suku.</p>
  </details>
  <details>
  <summary><h3>D. Dossier submedan</h3></summary>
  <p><strong>Catatan:</strong> Peta ringkas seluruh aturan kekisi submedan, eksistensi, keunikan, irisan, kompositum, dan grup automorfisme 𝔽_{p^n}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan cepat struktur kekisi submedan dan parameter numerik bagi sebarang lapangan hingga 𝔽_{p^n}.</p>
  <h4>Poin bahasan</h4><p>• Daftar syarat keanggotaan 𝔽_{p^d} ⊆ 𝔽_{p^n} ⇔ d | n; • rumus I_q(n) dan N_prim(q, n); • tabel ukuran kekisi untuk n = 4, 6, 8, 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 𝔽_{p^n}, kekisi submedan Sub(𝔽_{p^n}) isomorfik dengan kekisi pembagi positif D(n) melalui d ↦ L_d = {α ∈ 𝔽_{p^n} | α^{p^d} = α}.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jumlah submedan: τ(n) (banyaknya pembagi positif n). (2) Operasi kekisi: L_a ∩ L_b = L_{fpb(a, b)} dan L_a L_b = L_{kpk(a, b)}. (3) Grup Galois: Gal(𝔽_{p^n}/𝔽_{p^d}) = ⟨σ^d⟩ siklik berorde n/d. (4) Hitungan polinomial atas 𝔽_q: I_q(n) = (1/n) ∑_{d | n} μ(n/d) q^d dan N_prim(q, n) = φ(q^n − 1)/n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 6, τ(6) = 4 submedan (d ∈ {1, 2, 3, 6}); untuk n = 12, τ(12) = 6 submedan (d ∈ {1, 2, 3, 4, 6, 12}). Submedan maksimal sejati dalam 𝔽_{p^n} adalah L_{n/r} untuk setiap pembagi prima r | n. Latihan: Tentukan banyaknya elemen di 𝔽_{2^6} yang tidak berada di submedan sejati mana pun (prinsip inklusi-eksklusi: 64 − 4 − 8 + 2 = 54 = 6 ⋅ I₂(6)).</p>
  <h4>Batas Cakupan</h4><p>Rangkuman struktural kekisi untuk rujukan cepat sebelum melihat batas penggunaan di Bab 21E.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 15, 16, 17, dan 20 menjadi satu daftar rumus terpadu. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 2–3; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira prinsip inklusi-eksklusi mencari pembangkit medan langsung menjumlahkan 4 + 8 = 12 tanpa mengurangi elemen irisan 𝔽₄ ∩ 𝔽₈ = 𝔽₂.</p>
  </details>
  <details>
  <summary><h3>E. Pagar penggunaan</h3></summary>
  <p><strong>Catatan:</strong> Buku 22 berfokus pada struktur murni dan polinomial primitif lapangan hingga, sedangkan aplikasi kriptografi, kode, serta modul berada di buku terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas cakupan Buku 22 dan menandai transisi estafet dari Rumpun 04 (Gelanggang, Lapangan &amp; Galois) menuju Rumpun 05 (Modul, Komutatif &amp; Geometri Aljabar).</p>
  <h4>Poin bahasan</h4><p>• Pemisahan teori lapangan hingga murni versus teori kode dan kriptografi (Buku 34–37); • pemisahan kongruensi elementer milik Teori Bilangan; • pengantar menuju struktur modul atas gelanggang pada Buku 23.</p>
  <h4>Definisi &amp; notasi</h4><p>Pagar penggunaan Buku 22 membatasi seluruh pembahasan pada struktur internal lapangan hingga 𝔽_{p^n}, eksistensi/keunikan, grup multiplikatif siklik, polinomial primitif, automorfisme Frobenius, submedan, trace, norm, dan faktorisasi X^{q^n} − X.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Teorema dasar kongruensi modulo prima atau komposit (seperti Teorema Sisa Cina untuk bilangan bulat dan akar primitif mod p^k) dirujuk ke cabang Teori Bilangan. (2) Implementasi algoritma kurva eliptik, pertukaran kunci Diffie-Hellman, AES S-box di 𝔽_{2^8}, serta kode BCH/Reed-Solomon dirujuk ke buku-buku terapan terkait (Buku 34–37). (3) Perluasan teori gelanggang menuju ruang vektor atas gelanggang umum (modul) dimulai pada Rumpun 05 (Buku 23).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meski 𝔽_{2^8} dibangun seperti Bab 6 dan Bab 14 melalui X⁸ + X⁴ + X³ + X + 1 (atau polinomial primitifnya), perancangan S-box AES dan ketahanannya terhadap serangan diferensial bukan bagian Buku 22 melainkan Buku terapan kriptografi. Latihan: Identifikasi konsep mana dari Buku 22 (keunikan 𝔽_q, invers di 𝔽_{2^8}, atau pembangkit grup siklik) yang menjadi prasyarat bagi Buku 23 dan buku terapan.</p>
  <h4>Batas Cakupan</h4><p>Menetapkan batas akhir Rumpun 04 agar estafet menuju Rumpun 05 (Buku 23: Modul, Komutatif &amp; Geometri Aljabar) berjalan mulus tanpa tumpang tindih materi.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 22 dan sekaligus menutup Rumpun 04 (Buku 17–22) menuju Buku 23 pada Rumpun 05. Sumber: Lidl &amp; Niederreiter, Introduction to Finite Fields (1994), Bab 1–4; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 10 &amp; 14.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan topik aljabar murni lapangan hingga dengan rincian protokol kriptografi atau algoritma pengkodean koreksi galat.</p>
  </details>
</details>
