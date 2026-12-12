<h1>Perluasan Medan: Konstruksi, Kedalaman, dan Normalitas</h1>
<h2>Daftar Bab Buku 20</h2>
<details>
<summary><h2>Bab 1: Medan dasar dan pembenaman</h2></summary>
<p><strong>Catatan:</strong> Batas: konstruksi perluasan medan, kedalaman aljabar, penutup aljabar, dan normalitas. Korespondensi Galois serta keterpecahan dibahas di Buku 21; medan hingga khusus di Buku 22. Dimulai dari medan yang dibenamkan sebagai submedan, bukan sekadar gelanggang yang lebih besar.</p>
<details>
<summary><h3>A. Pembenaman otomatis bersifat injektif</h3></summary>
<p><strong>Catatan:</strong> Inti: 1 ≠ 0 di medan target membuat kernel homomorfisme unital ideal sejati {0}; fondasi peta perluasan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap homomorfisme gelanggang unital dari medan F ke gelanggang tak-nol R injektif.</p>
<h4>Poin bahasan</h4>
<p>• Kernel homomorfisme medan unital adalah {0}; • ideal F hanya {0} dan F; • gunakan φ(1_F) = 1_R ≠ 0_R.</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan F ialah gelanggang komutatif bersatuan 1_F ≠ 0_F dengan balikan perkalian bagi setiap elemen tak-nol; R ialah gelanggang komutatif bersatuan 1_R ≠ 0_R (khususnya medan target E). Homomorfisme unital φ: F → R memenuhi φ(1_F) = 1_R, dan disebut pembenaman jika φ injektif; ker(φ) = {a ∈ F : φ(a) = 0_R}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Verifikasi ker(φ) ideal F. (2) Ideal F hanya {0} dan F: jika a ∈ ker(φ), a ≠ 0, maka 1_F = a⋅a⁻¹ ∈ ker(φ). (3) Karena φ unital dan 1_R ≠ 0_R, φ(1_F) = 1_R ≠ 0_R sehingga 1_F ∉ ker(φ). (4) Jadi ker(φ) ≠ F, memaksa ker(φ) = {0} dan φ otomatis injektif (pembenaman ke R maupun ke medan E).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Inklusi ι: ℚ → ℝ, ι(p/q) = p/q, memenuhi ι(1) = 1 ≠ 0; maka ker(ι) = {0} dan ι injektif. Peta nol ζ: ℚ → ℝ bukan unital karena ζ(1) = 0 ≠ 1. Latihan: Buktikan tak ada homomorfisme unital 𝔽₃ → 𝔽₅.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas sifat injektif pembenaman antar-medan atau dari medan ke gelanggang tak-nol; korespondensi Galois dan grup automorfisme dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan sifat ideal medan dari Buku 19 Bab 18E; hasilnya dipakai langsung di Bab 1B dan Bab 9. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira homomorfisme non-unital otomatis injektif, padahal peta nol menjaga penjumlahan dan perkalian; mencampuradukkan gelanggang nol {0} dengan medan atau lupa syarat 1_R ≠ 0_R.</p>
</details>
<details>
<summary><h3>B. Identitas yang terbagi pada submedan</h3></summary>
<p><strong>Catatan:</strong> Inti: homomorfisme unital menjaga satuan, sehingga karakteristik medan asal dan target sama; inti konsistensi aritmetika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan identitas submedan dan membuktikan karakteristik kekal di bawah pembenaman.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan identitas F dalam E; • membuktikan φ(1_F) = 1_E memaksa n⋅1_F = 0 ⇔ n⋅1_E = 0; • menyimpulkan char(F) = char(E).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika F ⊆ E adalah submedan-perluasan (E/F), maka 0_F = 0_E dan 1_F = 1_E. char(F) ialah bilangan bulat positif terkecil p dengan p⋅1_F = 0_F, atau 0 jika n⋅1_F ≠ 0_F semua n ≥ 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena F subgelanggang unital E tanpa pembagi nol, 1_F⋅1_F = 1_F memberi 1_F(1_F − 1_E) = 0_E; karena 1_F ≠ 0_E, diperoleh 1_F = 1_E. (2) Untuk n ∈ ℤ⁺, n⋅1_F = φ(n⋅1_F) = n⋅φ(1_F) = n⋅1_E. (3) Maka n⋅1_F = 0_F ⇔ n⋅1_E = 0_E, sehingga char(F) = char(E).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Submedan ℚ ⊆ ℝ berbagi 0 dan 1, jadi char(ℚ) = char(ℝ) = 0. 𝔽₂ tak dapat dibenamkan ke ℚ atau 𝔽₃ karena 2⋅1 = 0 di 𝔽₂, tetapi 2⋅1 = 2 ≠ 0 di keduanya. Latihan: Periksa apakah 𝔽₄ dapat menjadi submedan 𝔽₈ dengan membandingkan karakteristik dan orde.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi analisis pada kekekalan 0, 1, dan karakteristik saat satu medan masuk ke medan lain; klasifikasi lengkap medan hingga 𝔽_(pⁿ) dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A; hasilnya menjadi prasyarat Bab 1C dan Bab 12. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap subhimpunan yang adalah medan dengan satuan e ≠ 1_E sebagai submedan E (misalnya proyeksi pada hasil kali langsung R₁ × R₂); mengabaikan ketidakcocokan karakteristik saat membangun pembenaman.</p>
</details>
<details>
<summary><h3>C. Karakteristik dan medan prima</h3></summary>
<p><strong>Catatan:</strong> Inti: peta kanonik ℤ → F berkernel 0 atau pℤ (p prima), menghasilkan medan prima tunggal di F; fondasi struktur dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan karakteristik medan sebagai 0 atau prima p dan mengidentifikasi medan primanya.</p>
<h4>Poin bahasan</h4>
<p>• Analisis kernel χ: ℤ → F, χ(n) = n⋅1_F; • buktikan char(F) = 0 atau prima p; • medan prima ialah ℚ untuk char 0 dan 𝔽_p untuk char p.</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan prima dari F ialah submedan terkecil di dalam F, yakni irisan seluruh submedan F. Peta kanonik χ: ℤ → F didefinisikan χ(n) = n⋅1_F. Prototipenya ℚ dan 𝔽_p = ℤ/pℤ untuk p prima.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena F tanpa pembagi nol, im(χ) ≅ ℤ/ker(χ) adalah daerah integral. (2) ker(χ) = mℤ untuk m ≥ 0. (3) Jika m = 0, maka ℤ ↪ F dan medan pecahannya Frac(ℤ) ≅ ℚ; jadi char(F) = 0. (4) Jika m &gt; 0, daerah integral ℤ/mℤ memaksa m = p prima; im(χ) ≅ 𝔽_p dan char(F) = p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: char(𝔽₅(t)) = 5 dan medan primanya 𝔽₅, meski kardinalitasnya tak hingga. char(ℚ(√2)) = 0 dan medan primanya ℚ. Latihan: Tentukan karakteristik dan medan prima ℂ, 𝔽₂₇, dan 𝔽₃(x, y).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada penentuan medan prima di dalam sebarang medan; teori automorfisme Frobenius pada medan hingga dibahas di Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1B; dipakai di Bab 12C–D dan Bab 14B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan char(F) = 0 dengan F = ℚ, atau char(F) = p dengan F berhingga; karakteristik tak pernah komposit.</p>
</details>
<details>
<summary><h3>D. Medan yang dibangkitkan oleh himpunan</h3></summary>
<p><strong>Catatan:</strong> Inti: F(S) adalah irisan submedan yang memuat F ∪ S sekaligus himpunan hasil bagi polinomial atas F dalam elemen S; alat konstruksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeskripsikan F(S) melalui irisan dan ekspresi rasional, serta membedakannya dari F[S].</p>
<h4>Poin bahasan</h4>
<p>• F(S) adalah irisan submedan yang memuat F ∪ S; • F(S) = Frac(F[S]) = {f(s₁,…,s_k)/g(s₁,…,s_k) : g(s₁,…,s_k) ≠ 0}; • bandingkan gelanggang F[S] dan medan F(S).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan E/F dan S ⊆ E, F[S] ialah subgelanggang terkecil yang memuat F ∪ S, sedangkan F(S) submedan terkecilnya. Jika S = {α₁, …, α_n}, notasinya F[α₁, …, α_n] dan F(α₁, …, α_n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Irisan submedan E yang memuat F ∪ S tetap submedan dan adalah yang terkecil. (2) Ambil H = {f(s₁,…,s_k)/g(s₁,…,s_k) ∈ E : f, g ∈ F[X₁,…,X_k], s_i ∈ S, g(s₁,…,s_k) ≠ 0}. (3) H tertutup atas penjumlahan, pengurangan, perkalian, dan balikan elemen tak-nol, serta memuat F ∪ S. (4) Setiap submedan yang memuat F ∪ S memuat H, jadi F(S) = H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk S = {√2} di ℝ, (1 + √2)/(3 − √2) = (1 + √2)(3 + √2)/7 = (5 + 4√2)/7, sehingga ℚ(√2) = ℚ[√2] = {a + b√2 : a, b ∈ ℚ}. Untuk S = {π}, 1/π ∉ ℚ[π], jadi ℚ[π] ⊊ ℚ(π). Latihan: Nyatakan (2 + ∛2)⁻¹ sebagai a + b∛2 + c∛4 di ℚ(∛2).</p>
<h4>Batas Cakupan</h4>
<p>Menelaah konstruksi F(S) dalam perluasan E yang ada; kasus umum pembangkitan abstrak melalui kuosien polinomial dibahas di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A–C; dipakai di Bab 3, Bab 5, dan Bab 8. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §29.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap F[α] = F(α) tanpa memeriksa apakah α aljabar; lupa bahwa F(S) dapat berdimensi tak hingga atas F jika S memuat elemen transenden atau tak hingga.</p>
</details>
<details>
<summary><h3>E. Pembenaman bukan kesamaan himpunan</h3></summary>
<p><strong>Catatan:</strong> Inti: pembenaman φ: F ↪ E isomorfik atas citranya φ(F) ⊆ E, bukan inklusi himpunan literal; mencegah kerancuan tipe objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan inklusi F ⊆ E dari pembenaman φ: F ↪ E dan memperlakukan φ(F) sebagai salinan isomorfik F.</p>
<h4>Poin bahasan</h4>
<p>• Bedakan F ⊆ E dan φ: F ↪ E; • transportasikan struktur agar E menjadi perluasan atas F melalui φ; • pahami representasi kelas koset di F[x]/(p(x)).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan (E, φ), dengan φ: F ↪ E, adalah perluasan medan atas F secara abstrak. Karena φ(F) ⊆ E isomorfik dengan F, perkalian skalar c⋅v pada E didefinisikan sebagai φ(c)⋅v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Dalam E = F[x]/(p(x)), elemen berupa kelas f(x) + (p(x)), bukan elemen F secara literal. (2) Pembenaman kanonik ι: F → E diberikan oleh ι(c) = c + (p(x)). (3) Buktikan ι injektif (Bab 1A). (4) Identifikasi c ∈ F dengan ι(c) ∈ E setelah memeriksa kesesuaian operasi; tetap bedakan peta jika ada beberapa pembenaman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℂ = ℝ[x]/(x² + 1) berisi koset a + bx + (x² + 1); bilangan real 5 berpadanan dengan 5 + (x² + 1) melalui ι. Dua pembenaman σ₁, σ₂: ℚ(√2) ↪ ℝ, yaitu σ₁(a + b√2) = a + b√2 dan σ₂(a + b√2) = a − b√2, punya citra sama tetapi berbeda sebagai peta. Latihan: Tentukan semua pembenaman ℚ(∛2) ↪ ℂ dan mana yang citranya masuk ℝ.</p>
<h4>Batas Cakupan</h4>
<p>Menekankan ketepatan tipe dan perbedaan antara salinan isomorfik dan kesamaan himpunan; perluasan pembenaman secara sistematis dibahas di Bab 9 dan Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A–D; mendasari Bab 5A dan Bab 9. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.6; S. Lang, Algebra Ed. 3 (2002), Bab V §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pembenaman hanya satu (mengabaikan konjugat); menulis F = F[x]/(p(x)) sebagai kesamaan himpunan, bukan F ↪ F[x]/(p(x)).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Dimensi perluasan</h2></summary>
<p><strong>Catatan:</strong> Memperlakukan setiap perluasan medan sebagai ruang vektor atas medan dasarnya untuk mengukur kedalaman aljabar melalui derajat perluasan.</p>
<details>
<summary><h3>A. Basis perluasan sebagai ruang vektor</h3></summary>
<p><strong>Catatan:</strong> Inti: penjumlahan E dan perkalian skalar F memenuhi aksioma ruang vektor; jembatan aljabar linear dan teori medan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memandang E/F sebagai ruang vektor atas F dan mendefinisikan [E : F] = dim_F(E).</p>
<h4>Poin bahasan</h4>
<p>• Verifikasi aksioma ruang vektor E atas F; • definisikan [E : F] = dim_F(E); • bedakan perluasan berhingga ([E : F] &lt; ∞) dan tak hingga ([E : F] = ∞).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan E/F, E ialah ruang vektor atas F dengan penjumlahan di E dan perkalian skalar (c, v) ↦ c⋅v. Derajatnya [E : F] = dimensi E atas F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa delapan aksioma memakai sifat distributif, asosiatif, dan 1_F = 1_E. (2) Cari B ⊆ E yang bebas linear dan merentang E atas F. (3) Kardinalitas B ialah [E : F].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: B = {1, i} basis ℂ/ℝ karena setiap z = a + bi dan a + bi = 0 ⇒ a = b = 0; jadi [ℂ : ℝ] = 2. Karena ℚ terhitung dan ℝ tak-terhitung, [ℝ : ℚ] = ∞. Latihan: Buktikan {1, √2} basis ℚ(√2)/ℚ dan hitung derajatnya.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada struktur ruang vektor F-linear pada E/F; rumus perkalian derajat dalam menara medan [L : F] = [L : E][E : F] dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1B; mendasari Bab 2B–E dan Bab 7. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap [E : F] = |E|, bukan dimensi E atas F (misalnya [𝔽₄ : 𝔽₂] = 2, bukan 4); lupa skalar berasal dari F, bukan E.</p>
</details>
<details>
<summary><h3>B. Karakterisasi perluasan berderajat satu</h3></summary>
<p><strong>Catatan:</strong> Inti: [E : F] = 1 berarti setiap v ∈ E berbentuk c⋅1_E = c ∈ F; uji kesamaan medan dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan [E : F] = 1 jika dan hanya jika E = F.</p>
<h4>Poin bahasan</h4>
<p>• E = F memberi basis {1}; • [E : F] = 1 memberi v = c⋅1; • terapkan kriteria untuk memutus rantai perluasan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Perluasan E/F trivial jika E = F. Himpunan {1_E} bebas linear atas F karena c⋅1_E = 0 ⇒ c = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika E = F, setiap v = v⋅1_F; maka {1_F} basis dan [E : F] = 1. (2) Jika [E : F] = 1, {1_E}, yang bebas linear, menjadi basis. (3) Maka setiap v = c⋅1_E = c ∈ F; jadi E ⊆ F dan E = F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk F = ℚ(√2), E = ℚ(√2, √8), berlaku √8 = 2√2 ∈ F. Jadi [E : F] = 1 dan E = F. Latihan: Buktikan E = F jika [E : F] = 1 dengan basis {u}, u ≠ 0.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi diskusi pada kondisi ekuivalen perluasan berderajat satu; kasus derajat prima dibahas saat sifat menara dan submedan antara tersedia di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2A; dipakai di Bab 7C dan Bab 16. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Mengira basis satu unsur u ≠ 1 menghalangi E = F; karena 1 = c⋅u dan c ≠ 0, u = c⁻¹ ∈ F. Jangan abaikan [E : F] = 1 sebagai bukti kesamaan submedan.</p>
</details>
<details>
<summary><h3>C. Basis sebagai sistem koordinat tunggal</h3></summary>
<p><strong>Catatan:</strong> Inti: ketunggalan koordinat basis mengubah persamaan polinomial dan aritmetika E menjadi sistem koordinat di Fⁿ; teknik komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan setiap elemen perluasan berderajat n secara tunggal sebagai vektor koordinat di Fⁿ pada basis terpilih.</p>
<h4>Poin bahasan</h4>
<p>• Buktikan ketunggalan c₀, c₁, …, c_(n−1) ∈ F; • bentuk isomorfisme ruang vektor E ≅ Fⁿ; • ubah persamaan E menjadi sistem linear atas F.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis B = {e₁, …, e_n}, peta koordinat [⋅]_B: E → Fⁿ mengirim v = ∑_{i=1}^n c_i e_i ke (c₁, …, c_n)ᵀ. Ini isomorfisme ruang vektor, bukan gelanggang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Misalkan v = ∑ c_i e_i = ∑ d_i e_i. (2) Pengurangan memberi ∑ (c_i − d_i)e_i = 0. (3) Kebebasan linear B memaksa c_i = d_i semua i. (4) Untuk menguji persamaan α, samakan koefisien tiap elemen basis menjadi sistem linear atas F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℚ(∛2), basis {1, ∛2, ∛4}. Untuk α = 1 + ∛2, tulis α(a + b∛2 + c∛4) = 1. Ekspansi memberi (a + 2c) + (a + b)∛2 + (b + c)∛4 = 1. Maka a + 2c = 1, a + b = 0, b + c = 0, sehingga c = 1/3, b = −1/3, a = 1/3; jadi (1 + ∛2)⁻¹ = (1 − ∛2 + ∛4)/3. Latihan: Dengan basis {1, √2, √3, √6} di ℚ(√2, √3), buktikan (√2 + √3)⁴ adalah kombinasi linear {1, √6}.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada penyamaan koefisien dan inversi via sistem linear atas F; algoritma perkalian dan reduksi modular di kuosien F[x]/(p(x)) dibahas sistematis di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2A; mendasari Bab 4D, Bab 6A–C, dan Bab 8C. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.3; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan koefisien tanpa memastikan himpunan bebas linear (misalnya {1, √2, √8}); menganggap Fⁿ sebagai gelanggang yang mempertahankan perkalian E.</p>
</details>
<details>
<summary><h3>D. Batas ukuran himpunan bebas linear</h3></summary>
<p><strong>Catatan:</strong> Himpunan dengan n + 1 elemen di ruang berdimensi n bergantung linear atas F; dimensi menghasilkan polinomial pemusnah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan batas himpunan bebas linear untuk membuktikan 1, α, α², …, αⁿ bergantung linear dalam perluasan berderajat n.</p>
<h4>Poin bahasan</h4>
<p>• Teorema pertukaran Steinitz: |S| &gt; [E : F] ⇒ S bergantung linear; • menerapkannya pada {1, α, …, αⁿ}; • memperoleh ∑_{i=0}^n c_i αⁱ = 0 dengan koefisien tidak semuanya nol</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika [E : F] = n &lt; ∞ dan S ⊆ E memuat lebih dari n elemen, terdapat elemen berbeda v₁, …, v_k ∈ S dan c₁, …, c_k ∈ F, tidak semuanya nol, sehingga ∑ c_i v_i = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Misalkan [E : F] = n. (2) Ambil α ∈ E dan daftar 1, α, α², …, αⁿ. (3) Karena panjangnya n + 1 &gt; n, daftar bergantung linear; pangkat sama pun memberi relasi tak-trivial αⁱ − αʲ = 0. (4) Maka ∑_{i=0}^n c_i αⁱ = 0 untuk c_i ∈ F yang tidak semuanya nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: [ℚ(√2) : ℚ] = 2 dan α = 3 + 5√2. Karena {1, α, α²} memuat 3 &gt; 2 elemen, himpunan itu bergantung linear. α² = 59 + 30√2 = 6α + 41, sehingga α² − 6α − 41 = 0. Latihan: Buktikan setiap α ∈ ℚ(∛5) memenuhi polinomial tak-nol berderajat paling tinggi 3 atas ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan batas dimensi ruang vektor dengan relasi polinomial; elemen aljabar dan bukti bahwa perluasan berhingga bersifat aljabar dibahas di Bab 3C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2A–C; diterapkan di Bab 3C dan Bab 4E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pangkat sama menggagalkan ketergantungan linear, padahal αⁱ − αʲ = 0 adalah relasi tak-trivial; lupa memeriksa bahwa dimensi atas F berhingga.</p>
</details>
<details>
<summary><h3>E. Derajat perluasan bukan ukuran himpunan pembangkit</h3></summary>
<p><strong>Catatan:</strong> Jumlah pembangkit S dalam F(S) berbeda dari derajat [F(S) : F]; bedakan jumlah generator dan dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan jumlah pembangkit S dari derajat [F(S) : F] melalui contoh perluasan sederhana berderajat tinggi dan perluasan dengan banyak pembangkit berderajat kecil.</p>
<h4>Poin bahasan</h4>
<p>• membandingkan |S| dengan [F(S) : F]; • contoh |S| = 1 dengan derajat n besar atau ∞; • contoh |S| besar tetapi derajat kecil akibat ketergantungan pembangkit</p>
<h4>Definisi &amp; notasi</h4>
<p>S adalah pembangkit medan jika E = F(S). Derajat [E : F] ialah dimensi E sebagai ruang vektor atas F, bukan kardinalitas |S|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Untuk S = {α}, |S| = 1, tetapi F(α) dapat berderajat n ≥ 1 jika α akar polinomial taktereduksi berderajat n, atau berderajat ∞ jika α transenden. (2) Untuk S = {√2, √8, 1 + √2, 3 − 2√2}, semua pembangkit di ℚ(√2), sehingga [ℚ(S) : ℚ] = 2 &lt; |S|. (3) Hitung [E : F] menggunakan basis, bukan daftar pembangkit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: S₁ = {∜2} punya |S₁| = 1, tetapi [ℚ(∜2) : ℚ] = 4 dengan basis {1, ∜2, √2, (∜2)³}. Untuk S₂ = {√2, √3, √6}, |S₂| = 3 dan [ℚ(S₂) : ℚ] = 4; √6 = √2⋅√3. S₃ = {√2, √8, √18} juga berukuran 3, tetapi [ℚ(S₃) : ℚ] = 2. Latihan: Hitung [ℚ(√2, √3, √6, √12) : ℚ] dan tentukan basisnya.</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan perbedaan ukuran himpunan pembangkit medan dan dimensi ruang vektor; teknik menghasilkan satu elemen primitif untuk perluasan banyak pembangkit dibahas di Bab 8D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1D dan Bab 2A; diterapkan di Bab 5D dan Bab 8. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.3; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §31.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [F(α₁, …, α_k) : F] selalu k atau 2^k; menganggap F(α) hanya berderajat 1 atau 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Elemen aljabar dan transenden</h2></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan elemen perluasan berdasarkan keberadaan polinomial pemusnah atas medan dasar serta mengaitkannya dengan dimensi hingga.</p>
<details>
<summary><h3>A. Saksi polinomial bagi elemen aljabar</h3></summary>
<p><strong>Catatan:</strong> Adanya f ∈ F[x] tak-nol dengan f(α) = 0, melalui peta evaluasi ev_α, mendefinisikan sifat aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan elemen aljabar dan transenden atas F melalui kernel peta evaluasi ev_α: F[x] → E.</p>
<h4>Poin bahasan</h4>
<p>• ev_α(f) = f(α); • α aljabar atas F jika ker(ev_α) ≠ {0}; • α transenden jika ker(ev_α) = {0}</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan E/F dan α ∈ E, ev_α: F[x] → E memetakan f(x) = ∑ a_i xⁱ ke f(α) = ∑ a_i αⁱ. α aljabar atas F jika ada f ∈ F[x] tak-nol dengan f(α) = 0; α transenden jika ker(ev_α) = {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Verifikasi ev_α homomorfisme gelanggang unital. (2) Untuk membuktikan α aljabar, cari saksi polinomial tak-nol f(x) ∈ F[x] dengan f(α) = 0. (3) Untuk membuktikan α transenden, tunjukkan f(α) = 0 memaksa semua koefisien f nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: α = √(1 + √2) aljabar atas ℚ, sebab α² = 1 + √2 ⇒ (α² − 1)² = 2 ⇒ α⁴ − 2α² − 1 = 0. Saksi polinomialnya x⁴ − 2x² − 1. π dan e transenden atas ℚ (teorema Lindemann–Weierstrass), tetapi π aljabar atas ℚ(π), dengan saksi x − π. Latihan: Temukan saksi polinomial tak-nol atas ℚ untuk √2 + ∛2 (atau buktikan eksistensinya) dan cos(2π/5).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada definisi aljabar dan transenden serta saksi polinomial; polinomial pemusnah berderajat terkecil dibahas di Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1D; mendasari Bab 3B–E dan Bab 4. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut elemen 'aljabar' tanpa medan dasar (π transenden atas ℚ, tetapi aljabar atas ℝ); lupa syarat f ≠ 0.</p>
</details>
<details>
<summary><h3>B. Ketakbebasan vs kebebasan pangkat elemen transenden</h3></summary>
<p><strong>Catatan:</strong> ker(ev_α) = {0} membuat ev_α injektif, sehingga F[α] ≅ F[x] dan F(α) ≅ F(x); ini membedakan kasus transenden dari kasus aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa α transenden atas F membuat {1, α, α², …} bebas linear atas F dan F(α) isomorfik dengan medan fungsi rasional F(x).</p>
<h4>Poin bahasan</h4>
<p>• {αⁿ : n ≥ 0} bebas linear jika α transenden; • menyimpulkan F[α] ≅ F[x] dengan teorema isomorfisme pertama; • memperoleh F(α) ≅ F(x) pada medan pecahan</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan fungsi rasional F(x) = {p(x)/q(x) : p, q ∈ F[x], q ≠ 0} adalah medan pecahan F[x]. Jika α transenden atas F, tak ada relasi polinomial tak-trivial antar-pangkatnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika ∑_{i=0}^n c_i αⁱ = 0 dengan c_i ∈ F, maka f(x) = ∑ c_i xⁱ di ker(ev_α) = {0}, sehingga semua c_i = 0. Jadi {1, α, α², …} bebas linear. (2) Karena im(ev_α) = F[α] dan kernel nol, ev_α memberi isomorfisme F[x] ≅ F[α]. (3) Isomorfisme terangkat ke medan pecahan F(x) ≅ F(α), sehingga [F(α) : F] = ∞.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: π transenden atas ℚ, maka {1, π, π², π³, …} bebas linear, sehingga 3π² − 5π + 7 ≠ 0 dan ℚ(π) ≅ ℚ(x). Bahkan 1/π bukan polinomial dalam π berkoefisien rasional. Latihan: Buktikan bahwa α² + 1 transenden atas F jika α transenden atas F.</p>
<h4>Batas Cakupan</h4>
<p>Membahas elemen transenden tunggal; derajat transendensi dan basis transendensi banyak variabel di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3A; dipakai di Bab 5E untuk membedakan perluasan sederhana aljabar dan transenden. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [E : F] = ∞ berarti semua elemen E transenden; misalnya ℚ̄ atas ℚ berderajat ∞, tetapi semua elemennya aljabar.</p>
</details>
<details>
<summary><h3>C. Perluasan berhingga selalu bersifat aljabar</h3></summary>
<p><strong>Catatan:</strong> Jika [E : F] = n &lt; ∞, maka {1, α, …, αⁿ} bergantung linear dan menghasilkan polinomial pemusnah tak-nol bagi setiap α ∈ E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap perluasan berhingga E/F aljabar dan memberi contoh bahwa konversinya tidak berlaku.</p>
<h4>Poin bahasan</h4>
<p>• perluasan aljabar berarti setiap α ∈ E aljabar atas F; • [E : F] &lt; ∞ ⇒ E/F aljabar melalui Bab 2D; • contoh perluasan aljabar berderajat tak hingga</p>
<h4>Definisi &amp; notasi</h4>
<p>E/F aljabar jika setiap α ∈ E aljabar atas F. Jika ada α ∈ E transenden atas F, perluasan itu disebut transenden.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Misalkan [E : F] = n &lt; ∞ dan α ∈ E. (2) Menurut Bab 2D, {1, α, α², …, αⁿ} bergantung linear atas F. (3) Maka ∑_{i=0}^n c_i αⁱ = 0 untuk c_i ∈ F yang tidak semuanya nol. (4) f(x) = ∑ c_i xⁱ ∈ F[x] tak-nol memenuhi f(α) = 0; jadi α aljabar atas F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: [ℚ(√2, √3) : ℚ] = 4, maka perluasan ini aljabar dan α = √2 + √3 aljabar tanpa perlu menebak polinomialnya; polinomialnya x⁴ − 10x² + 1. Sebaliknya E = ℚ(√2, √3, √5, √7, …) aljabar atas ℚ tetapi [E : ℚ] = ∞. Latihan: Buktikan jika E/F berhingga dan α ∈ E tak-nol, maka α⁻¹ polinomial dalam α atas F.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan implikasi berhingga ⇒ aljabar dan menolak konversinya; ketertutupan penjumlahan dan perkalian elemen aljabar dibahas setelah hukum menara di Bab 7D–E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2D dan Bab 3A; mendasari Bab 5D dan Bab 7. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Mengira 'E/F aljabar' ekuivalen dengan '[E : F] &lt; ∞'; mengira α aljabar harus dibuktikan dengan mencari polinomial eksplisit, bukan cukup menunjukkan [F(α) : F] &lt; ∞.</p>
</details>
<details>
<summary><h3>D. Sifat aljabar relatif atas medan dasar</h3></summary>
<p><strong>Catatan:</strong> Perubahan medan dasar dari F ke K (F ⊆ K ⊆ E) dapat mengubah elemen transenden menjadi aljabar; sifat ini bergantung pada medan dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis ketergantungan status aljabar atau transenden elemen pada medan dasar dalam rantai F ⊆ K ⊆ E.</p>
<h4>Poin bahasan</h4>
<p>• α aljabar atas F juga aljabar atas K ⊇ F; • konversinya gagal: α dapat transenden atas F tetapi aljabar atas K; • memindahkan saksi melalui F[x] ⊆ K[x]</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam F ⊆ K ⊆ E, jika f(x) ∈ F[x] tak-nol memenuhi f(α) = 0, maka f(x) ∈ K[x] juga, sehingga α aljabar atas K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika f(x) ∈ F[x] \ {0} memusnahkan α, f(x) juga di K[x] \ {0} dan memusnahkannya. (2) Untuk menunjukkan arah sebaliknya gagal, ambil α transenden atas F, misalnya π atas ℚ, dan K = F(α). Maka x − α ∈ K[x] menunjukkan α aljabar berderajat 1 atas K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: π transenden atas ℚ, tetapi dalam ℚ ⊆ ℚ(π²) ⊆ ℚ(π), π aljabar atas ℚ(π²), dengan saksi x² − π² ∈ ℚ(π²)[x]. Demikian pula e aljabar atas ℚ(e + 1), dengan saksi x − (e + 1) + 1. Latihan: Dalam ℚ ⊆ ℚ(π³) ⊆ ℚ(π), tentukan derajat dan saksi polinomial π atas ℚ(π³).</p>
<h4>Batas Cakupan</h4>
<p>Menekankan ketergantungan sifat aljabar pada medan dasar; ketransitifan ketika K/F aljabar dibuktikan di Bab 7D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3A–B; mendasari Bab 7D dan Bab 16D. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §1; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §31.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut α 'bilangan transenden' tanpa medan dasar; menganggap α aljabar atas K ⊇ F otomatis aljabar atas F tanpa syarat K/F aljabar.</p>
</details>
<details>
<summary><h3>E. Gabungan dan operasi pada himpunan elemen aljabar</h3></summary>
<p><strong>Catatan:</strong> Jumlah, selisih, hasil kali, dan hasil bagi dua elemen aljabar tetap aljabar karena keduanya termuat dalam perluasan berhingga F(α, β).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan ketertutupan α ± β, αβ, dan α/β atas sifat aljabar atas F melalui derajat perluasan.</p>
<h4>Poin bahasan</h4>
<p>• ketertutupan elemen aljabar atas +, −, ×, ÷; • α ± β, αβ, α/β ∈ F(α, β); • reduksi ke pembuktian [F(α, β) : F] &lt; ∞</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan elemen E yang aljabar atas F disebut penutupan aljabar relatif F di E, ditulis Ā_E(F) atau Alg_E(F).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil α, β ∈ E aljabar atas F. (2) α + β, α − β, αβ, dan α/β untuk β ≠ 0 di F(α, β). (3) Jika [F(α, β) : F] &lt; ∞, menurut Bab 3C semua elemennya aljabar atas F; hukum menara yang membuktikannya dibahas di Bab 7. (4) Maka elemen aljabar membentuk submedan E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: α = √2 dan β = √3 aljabar atas ℚ, sebab masing-masing akar x² − 2 dan x² − 3. Karena [ℚ(√2, √3) : ℚ] ≤ 4, maka √2 + √3, √2 − √3, √6, dan √2/√3 aljabar atas ℚ tanpa eliminasi langsung. Latihan: Buktikan jika α aljabar atas F dan c ∈ F, maka cα dan α + c aljabar atas F dengan derajat yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Menyusun bukti ketertutupan medan elemen aljabar melalui dimensi; bukti formal [F(α, β) : F] &lt; ∞ dituntaskan di Bab 7C–E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3C; dituntaskan di Bab 7E dan dipakai di Bab 16D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Mengira polinomial pemusnah α + β diperoleh dengan menjumlahkan polinomial minimal α dan β; menganggap hasil bagi dengan penyebut tak-nol memerlukan syarat tambahan.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Polinomial minimal</h2></summary>
<p><strong>Catatan:</strong> Membangun dan memverifikasi pembangkit monik taktereduksi bagi ideal pemusnah elemen aljabar atas medan dasar.</p>
<details>
<summary><h3>A. Pembangkit kernel peta evaluasi</h3></summary>
<p><strong>Catatan:</strong> Karena F[x] daerah ideal utama (PID), ideal tak-nol ker(ev_α) dibangun satu polinomial; ini mendasari eksistensi polinomial minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ker(ev_α) punya pembangkit di F[x] menggunakan sifat daerah ideal utama.</p>
<h4>Poin bahasan</h4>
<p>• menggunakan sifat PID F[x]; • menunjukkan ker(ev_α) = (m(x)) untuk m(x) ∈ F[x] \ {0}; • menetapkan m_α,F(x) sebagai pembangkit monik</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk α ∈ E aljabar atas F, ker(ev_α) = {f ∈ F[x] : f(α) = 0} adalah ideal tak-nol di F[x]. Pembangkit monik tunggal m(x) disebut polinomial minimal α atas F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena α aljabar atas F, ker(ev_α) ≠ {0}. (2) Pilih m(x) tak-nol dalam kernel dengan derajat minimal. (3) Bagi dengan koefisien utama agar monik; kernel tetap memuatnya. (4) Untuk f ∈ ker(ev_α), tulis f = qm + r dengan deg(r) &lt; deg(m), atau r = 0. Karena r(α) = f(α) − q(α)m(α) = 0, minimalitas derajat memaksa r = 0. Jadi ker(ev_α) = (m(x)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk α = i√3 ∈ ℂ atas ℚ, x² + 3 memusnahkan α dan monik. Tidak ada polinomial tak-nol berderajat 1 di ℚ[x] yang memusnahkannya, sebab i√3 ∉ ℚ. Jadi ker(ev_{i√3}) = (x² + 3) di ℚ[x]. Atas ℝ polinomialnya tetap x² + 3, sedangkan atas ℚ(i√3) polinomial minimalnya x − i√3. Latihan: Tentukan pembangkit ker(ev_α) di ℚ[x] untuk α = 1 + √5.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan eksistensi pembangkit kernel dengan algoritma pembagian di F[x]; ketaktereduksian dan ketunggalan dibahas di subbab B–D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3A dan algoritma pembagian F[x] dari Buku 19; mendasari Bab 4B–F. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membagi dengan koefisien utama sehingga pembangkit tidak monik; mengira polinomial minimal tidak bergantung pada medan dasar F.</p>
</details>
<details>
<summary><h3>B. Ketaktereduksian polinomial minimal</h3></summary>
<p><strong>Catatan:</strong> Inti: F[α] ⊆ E adalah daerah integral, sehingga ker(ev_α) prima dan pembangkitnya m(x) taktereduksi; kriteria inti berperan penting.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa polinomial minimal m(x) dari elemen aljabar α taktereduksi di F[x].</p>
<h4>Poin bahasan</h4>
<p>• Memakai im(ev_α) = F[α] ⊆ E tanpa pembagi nol; • menyimpulkan ker(ev_α) = (m(x)) prima; • membuktikan m(x) taktereduksi atas F.</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial m(x) ∈ F[x] berderajat ≥ 1 taktereduksi atas F jika m(x) = g(x)h(x) memaksa g atau h unit, yaitu polinomial konstan tak-nol di F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) deg(m) ≥ 1 karena m(α) = 0 dan m ≠ 0. (2) Andaikan m = gh dengan deg(g), deg(h) ≥ 1. (3) Evaluasi memberi 0 = g(α)h(α) di medan E. (4) Karena E tak punya pembagi nol, salah satu faktor bernilai nol, bertentangan dengan minimalitas derajat m. Jadi m taktereduksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk α = √2 + √3, α⁴ − 10α² + 1 = 0. Polinomial m(x) = x⁴ − 10x² + 1 minimal atas ℚ jika taktereduksi. Akar rasional ±1 gagal. Faktorisasi kuadratik (x² + ax ± 1)(x² − ax ± 1) menghasilkan a² = 12 atau 8, bukan kuadrat di ℚ; jadi m taktereduksi. Sebaliknya x⁴ − 5x² + 6 memusnahkan √2, tetapi bukan minimal karena sama dengan (x² − 2)(x² − 3). Latihan: Selidiki ketaktereduksian x³ − 2 atas ℚ dan ℝ.</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan sifat taktereduksi sebagai syarat perlu bagi polinomial minimal; kecukupan bila disertai monik dibahas di Bab 4C–D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4A; mendasari Bab 4C–F dan Bab 5B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap f ∈ F[x] dengan f(α) = 0 otomatis minimal tanpa memeriksa ketaktereduksiannya; menguji ketaktereduksian di medan yang salah, misalnya ℝ alih-alih ℚ.</p>
</details>
<details>
<summary><h3>C. Kriteria keterbagian semua persamaan pemusnah</h3></summary>
<p><strong>Catatan:</strong> Inti: ker(ev_α) = (m(x)) berarti f(α) = 0 setara dengan m(x) ∣ f(x) di F[x]; alat ini mengubah soal akar menjadi keterbagian polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan kriteria m(x) ∣ f(x) untuk menguji f(α) = 0 dan mencari sisa pembagian f oleh m.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan f(α) = 0 ⇔ m(x) ∣ f(x); • memakai f(x) = q(x)m(x) + r(x) untuk menghitung f(α) = r(α); • mengenali bahwa setiap f ∈ ker(ev_α) habis dibagi m(x).</p>
<h4>Definisi &amp; notasi</h4>
<p>m(x) ∣ f(x) di F[x] berarti f(x) = q(x)m(x) untuk q(x) ∈ F[x]. Jika m membangkitkan ker(ev_α), maka ker(ev_α) = {q⋅m : q ∈ F[x]}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika m ∣ f, maka f = qm dan f(α) = q(α)m(α) = 0. (2) Jika f(α) = 0, maka f ∈ ker(ev_α) = (m), sehingga m ∣ f. (3) Bagi f berderajat tinggi: f(x) = q(x)m(x) + r(x), deg(r) &lt; deg(m), lalu hitung r(α).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika α³ − α − 1 = 0 dan f(α) = α⁵ + 2α³ − α + 4, pembagian di ℚ[x] memberi x⁵ + 2x³ − x + 4 = (x² + 3)(x³ − x − 1) + (x² + 2x + 7). Jadi f(α) = α² + 2α + 7. Latihan: Untuk m(x) = x² − 3x + 1 polinomial minimal α atas ℚ, tentukan sisa x⁴ − 5x² + 2 dan nilainya dalam basis {1, α}.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan himpunan nol polinomial dengan ideal utama (m(x)); keunikan polinomial minimal monik dibuktikan di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4A–B; dipakai di Bab 6B dan Bab 9B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §31.</p>
<h4>Kesalahan umum</h4>
<p>Mengira f(α) = 0 berarti f(x) membagi m(x), padahal m(x) membagi f(x); keliru membagi polinomial saat koefisien di medan hingga 𝔽_p.</p>
</details>
<details>
<summary><h3>D. Keunikan polinomial minimal monik</h3></summary>
<p><strong>Catatan:</strong> Inti: dua pembangkit monik yang saling membagi di F[x] identik. Polinomial monik taktereduksi yang memusnahkan α otomatis minimal; ini karakterisasi praktis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan keunikan polinomial minimal monik dan memakai uji cukup: f monik, taktereduksi, serta f(α) = 0 ⇒ f = m_α,F.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan pembangkit monik ker(ev_α) tunggal; • membuktikan karakterisasi f monik taktereduksi dengan f(α) = 0 ⇒ f = m_α,F; • memakai Eisenstein atau reduksi mod p.</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial f(x) = xⁿ + a_{n−1}xⁿ⁻¹ + … + a₀ monik jika koefisien utamanya 1_F. Notasinya m_{α,F}(x) atau min_F(α).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika m₁ dan m₂ monik membangkitkan ker(ev_α), maka keduanya saling membagi: m₁ = c⋅m₂ untuk unit c ∈ F*. Koefisien utama memberi c = 1, jadi m₁ = m₂. (2) Jika f ∈ F[x] monik, taktereduksi, dan f(α) = 0, maka m ∣ f. Karena deg(m) ≥ 1, f taktereduksi memaksa m asosiat f; keduanya monik, sehingga f = m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk α = ∛5 atas ℚ, f(x) = x³ − 5 monik, memusnahkan α, dan taktereduksi menurut Eisenstein p = 5 (5 ∤ 1, 5 ∣ 0, 5 ∣ −5, 25 ∤ −5). Maka m_{∛5,ℚ}(x) = x³ − 5. Latihan: Gunakan Eisenstein setelah substitusi x ↦ x + 1 untuk membuktikan Φ₅(x) = x⁴ + x³ + x² + x + 1 minimal bagi ζ₅ = e^{2πi/5} atas ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Menyediakan kriteria praktis tersingkat untuk menentukan polinomial minimal; kaitan derajatnya dengan [F(α) : F] dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4A–C; dipakai di Bab 5C–D dan Bab 8. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan f = m_{α,F} tanpa memeriksa ketaktereduksian, misalnya x⁴ − 1 memusnahkan i tetapi tereduksi; lupa menjadikan polinomial monik.</p>
</details>
<details>
<summary><h3>E. Derajat polinomial minimal versus medan dasar</h3></summary>
<p><strong>Catatan:</strong> Inti: jika F ⊆ K, m_{α,K}(x) membagi m_{α,F}(x) dalam K[x], sehingga derajatnya tidak lebih besar; ukuran ini menunjukkan ketergantungan pada medan dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan polinomial minimal α atas F ⊆ K dan membuktikan m_{α,K} ∣ m_{α,F} di K[x].</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan m_{α,K}(x) ∣ m_{α,F}(x) di K[x]; • menyimpulkan deg(m_{α,K}) ≤ deg(m_{α,F}); • menganalisis kapan derajat tetap atau turun.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk F ⊆ K ⊆ E dan α aljabar atas F, ker_F(ev_α) ⊆ ker_K(ev_α) sebagai subhimpunan K[x]; indeks menandai gelanggang polinomial asal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena F ⊆ K, m_{α,F}(x) ∈ K[x] dan memusnahkan α. (2) Menurut kriteria Bab 4C atas K, m_{α,K} membagi setiap polinomial di K[x] yang memusnahkan α. (3) Jadi m_{α,K} ∣ m_{α,F} di K[x], sehingga 1 ≤ deg(m_{α,K}) ≤ deg(m_{α,F}).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk α = ∜2, atas ℚ polinomial minimalnya x⁴ − 2 berderajat 4 (Eisenstein p = 2). Atas K₁ = ℚ(√2), x⁴ − 2 = (x² − √2)(x² + √2), sehingga m_{α,K₁} = x² − √2 berderajat 2. Atas K₂ = ℚ(∜2), minimalnya x − ∜2 berderajat 1; atas K₃ = ℚ(√3), tetap x⁴ − 2 berderajat 4. Latihan: Tentukan polinomial minimal ω = e^{2πi/3} atas ℚ, ℝ, dan ℚ(i√3).</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan perilaku polinomial minimal saat medan dasar diperluas; rumus eksak pembagian derajat melalui menara dirumuskan di Bab 7C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3D dan Bab 4C–D; mendasari Bab 7C dan Bab 8A–B. Rujukan: Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap polinomial minimal α tidak berubah saat medan dasar diganti; lupa bahwa faktorisasi berlangsung di K[x], bukan F[x].</p>
</details>
<details>
<summary><h3>F. Sertifikat polinomial minimal yang sah</h3></summary>
<p><strong>Catatan:</strong> Inti: sertifikat m_{α,F} harus membuktikan empat hal: koefisien di F, monik, memusnahkan α, dan taktereduksi di F[x]; daftar periksa ini memvalidasi hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dan mengaudit bukti lengkap polinomial minimal α atas F tanpa melewatkan syarat.</p>
<h4>Poin bahasan</h4>
<p>• Memeriksa f ∈ F[x], monik, f(α) = 0, dan taktereduksi; • memakai uji akar rasional, Eisenstein, reduksi mod p, atau faktorisasi kuadratik; • mengaudit klaim yang cacat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sertifikat minimal bagi (α, F) membuktikan: (S1) koefisien f ∈ F; (S2) f monik; (S3) f(α) = 0; (S4) f taktereduksi dalam F[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa (S1)–(S2) dari koefisien. (2) Buktikan (S3) dengan substitusi atau eliminasi aljabar. (3) Uji (S4) dengan metode efisien: untuk derajat 2–3, tunjukkan tak berakar di F; untuk derajat 4, uji akar dan faktor kuadratik; atau gunakan Eisenstein/reduksi mod prima p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk α = √2 + √5 atas ℚ, α² = 7 + 2√10, sehingga (α² − 7)² = 40 dan f(x) = x⁴ − 14x² + 9 memusnahkan α. Koefisiennya rasional dan f monik. Akar rasional ±1, ±3, ±9 gagal: f(±1) = −4, f(±3) = −36, f(±9) = 5436. Jika f = (x² + ax + b)(x² − ax + c), maka koefisien memberi b + c − a² = −14, a(c − b) = 0, bc = 9. Untuk a = 0, diskriminan persamaan b,c adalah 160, bukan kuadrat rasional. Untuk a ≠ 0, b = c = ±3 dan a² ∈ {20, 8}, bukan kuadrat rasional. Jadi f taktereduksi dan adalah m_{α,ℚ}. Latihan: Susun sertifikat sah untuk α = √(2 + √3) atas ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Menutup pembahasan polinomial minimal dengan protokol verifikasi mandiri; konstruksi perluasan abstrak dari polinomial taktereduksi p(x) dibahas di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4A–E; menjadi standar validasi untuk Bab 5D, Bab 6, dan Bab 8. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.4; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan polinomial berderajat ≥ 4 taktereduksi hanya karena tak berakar di F: x⁴ + 4 = (x² − 2x + 2)(x² + 2x + 2) tak berakar real maupun rasional tetapi tereduksi di ℚ[x]; lupa membuktikan f(α) = 0 secara eksak.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Perluasan sederhana aljabar</h2></summary>
<p><strong>Catatan:</strong> Mengonstruksi perluasan dengan satu pembangkit baik secara kuosien abstrak maupun submedan konkret, serta membedakan kasus aljabar dan transenden.</p>
<details>
<summary><h3>A. Model kuosien bagi perluasan sederhana</h3></summary>
<p><strong>Catatan:</strong> Inti: F[x]/(p(x)) menciptakan akar abstrak θ = x + (p(x)) tanpa memerlukan medan besar seperti ℝ atau ℂ; model ini menjadi mesin pencipta akar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi perluasan sederhana F[x]/(p(x)) dan mengenali kelas x̄ sebagai akar p(x).</p>
<h4>Poin bahasan</h4>
<p>• Mengonstruksi F[x]/(p(x)) dari p(x) ∈ F[x] taktereduksi; • membuktikan pembenaman kanonik F ↪ F[x]/(p(x)); • memverifikasi p(θ) = 0 untuk θ = x + (p(x)).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk p(x) ∈ F[x] berderajat n ≥ 1, K = F[x]/(p(x)) beranggotakan koset f(x) + (p(x)). Tuliskan x̄ atau θ = x + (p(x)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Bentuk K = F[x]/(p(x)). (2) Definisikan ι: F → K, ι(c) = c + (p(x)). Karena deg(p) ≥ 1, ker(ι) = F ∩ (p(x)) = {0}, jadi ι pembenaman. (3) p(θ) = p(x) + (p(x)) = 0_K. (4) Maka K = F(θ) memuat akar p(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di 𝔽₂, p(x) = x² + x + 1 taktereduksi karena p(0) = p(1) = 1. Kuosien K = 𝔽₂[x]/(x² + x + 1) adalah medan berunsur 4: {0, 1, θ, θ + 1}, dengan θ² = θ + 1 karena −1 = 1 di 𝔽₂. Latihan: Konstruksi 𝔽₃[x]/(x² + 1), daftar 9 elemennya, dan nyatakan aturan perkalian θ².</p>
<h4>Batas Cakupan</h4>
<p>Menekankan konstruksi gelanggang kuosien dan eksistensi akar kanonik; syarat perlu dan cukup agar kuosien ini menjadi medan dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1E dan Bab 4B; mendasari Bab 5B–D, Bab 6, dan Bab 10A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira perlu medan lebih besar seperti ℂ untuk mencari akar p(x); lupa bahwa x̄ adalah kelas residu modulo p(x), bukan variabel bebas.</p>
</details>
<details>
<summary><h3>B. Kesamaan struktur gelanggang dan medan kuosien</h3></summary>
<p><strong>Catatan:</strong> Inti: di F[x], p taktereduksi ⇔ (p) maksimal ⇔ F[x]/(p) medan; ini menjembatani gelanggang dan medan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan F[x]/(p(x)) medan ⇔ p taktereduksi di F[x], serta F[α] = F(α) untuk α aljabar.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan p taktereduksi ⇔ (p) maksimal ⇔ F[x]/(p) medan; • menerapkan ker(ev_α) = (m_{α,F}) guna mendapat F[α] ≅ F[x]/(m_{α,F}); • membuktikan F[α] = F(α) bagi α aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>R/I medan ⇔ I maksimal di gelanggang komutatif unital R. Di PID F[x], ideal tak-nol (p(x)) maksimal ⇔ p(x) taktereduksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika p taktereduksi dan (p) ⊆ I ⊆ F[x], tulis I = (d), d ∣ p. Maka d unit atau asosiat p, sehingga I = F[x] atau (p); jadi (p) maksimal dan F[x]/(p) medan. (2) Untuk α aljabar dengan polinomial minimal m, teorema isomorfisme pertama memberi F[x]/(m) ≅ im(ev_α) = F[α]. (3) Karena m taktereduksi, F[α] medan; F ∪ {α} ⊆ F[α] ⊆ F(α), jadi F[α] = F(α).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk α = ∛2, m(x) = x³ − 2 taktereduksi atas ℚ, sehingga ℚ[∛2] ≅ ℚ[x]/(x³ − 2) adalah medan. Maka 1/(1 − ∛2 + ∛4) dapat ditulis sebagai a + b∛2 + c∛4. Latihan: Jelaskan mengapa ℚ[x]/(x² − 4) bukan medan dan tentukan pembagi nol tak-nolnya.</p>
<h4>Batas Cakupan</h4>
<p>Menyelesaikan identifikasi F[α] = F(α) untuk elemen aljabar dan sifat medan bagi F[x]/(p(x)); kasus F[α] ≠ F(α) bila α transenden dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4B dan Bab 5A; mendasari Bab 5C–D dan Bab 6. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap F[α] = F(α) berlaku juga untuk α transenden; mengira ideal prima tak-nol selalu maksimal, padahal di F[x, y] hal itu tidak berlaku.</p>
</details>
<details>
<summary><h3>C. Basis pangkat untuk perluasan sederhana</h3></summary>
<p><strong>Catatan:</strong> Inti: pembagian modulo m(x) berderajat n mereduksi polinomial dalam α menjadi kombinasi tunggal {1, α, …, αⁿ⁻¹}; ini mengkanonisasi representasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan {1, α, α², …, αⁿ⁻¹} basis F(α) atas F jika deg(m_{α,F}) = n.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan rentang melalui sisa pembagian oleh m(x); • membuktikan kebebasan linear melalui minimalitas derajat m(x); • memperoleh representasi tunggal di F(α).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika α aljabar atas F dan n = deg(m_{α,F}) ≥ 1, B = {1, α, α², …, αⁿ⁻¹} disebut basis pangkat (power basis) F(α)/F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Rentang: setiap elemen F(α) = F[α] berbentuk f(α). Bagi f(x) = q(x)m(x) + r(x), dengan r = 0 atau deg(r) &lt; n; maka f(α) = r(α) ∈ Span_F(1, α, …, αⁿ⁻¹). (2) Kebebasan: jika ∑_{i=0}^{n−1} c_i αⁱ = 0, maka g(x) = ∑_{i=0}^{n−1} c_i xⁱ ∈ ker(ev_α) = (m). Karena deg(g) &lt; deg(m) = n, g = 0 dan semua c_i = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk α = √2, m_{α,ℚ}(x) = x² − 2, jadi basis pangkatnya {1, √2}. Untuk ζ₅ = e^{2πi/5}, polinomial minimalnya x⁴ + x³ + x² + x + 1, sehingga basisnya {1, ζ₅, ζ₅², ζ₅³} dan ζ₅⁴ = −1 − ζ₅ − ζ₅² − ζ₅³. Latihan: Nyatakan α⁴ dan α⁵ dalam basis {1, α, α²} jika α akar x³ − 2x + 2 = 0 atas ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Membentuk basis pangkat eksplisit untuk satu pembangkit aljabar; basis produk untuk dua atau lebih pembangkit dibahas di Bab 7A–B dan Bab 8C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4A, Bab 4C, dan Bab 5B; dipakai di Bab 5D dan Bab 6. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengikutsertakan αⁿ dalam basis, padahal dapat direduksi menjadi pangkat lebih rendah; memakai derajat polinomial sembarang yang memusnahkan α, bukan derajat polinomial minimalnya.</p>
</details>
<details>
<summary><h3>D. Derajat perluasan sederhana aljabar</h3></summary>
<p><strong>Catatan:</strong> Inti: basis pangkat {1, α, …, αⁿ⁻¹} memberi [F(α) : F] = deg(m_{α,F}); menghubungkan dimensi dengan derajat polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung [F(α) : F] dari derajat polinomial minimal m_{α,F}(x).</p>
<h4>Poin bahasan</h4>
<p>• Menurunkan [F(α) : F] = deg(m_{α,F}) dari basis pangkat; • menghitung |F(α)| = |F|ⁿ jika F hingga; • menguji β ∈ F(α) lewat perbandingan derajat</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika α aljabar atas F dan polinomial minimal m_{α,F} berderajat n, maka [F(α) : F] = n. Jika |F| = q hingga, |F(α)| = qⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tentukan dan verifikasi m_{α,F}(x) (Bab 4F). (2) Hitung n = deg(m_{α,F}). (3) Basis pangkat punya n elemen, sehingga [F(α) : F] = n. (4) Jika F berorde q, tiap koefisien dalam ∑_{i=0}^{n−1} c_i αⁱ punya q pilihan, jadi |F(α)| = qⁿ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: p(x) = x³ + x + 1 ∈ 𝔽₂[x] taktereduksi karena p(0) = p(1) = 1. Jika θ akarnya, [𝔽₂(θ) : 𝔽₂] = 3 dan |𝔽₂(θ)| = 2³ = 8. Untuk α = ∛7 ∈ ℝ, m_{α,ℚ}(x) = x³ − 7 (Eisenstein p = 7), jadi [ℚ(∛7) : ℚ] = 3. Latihan: Hitung [ℚ(cos(2π/7)) : ℚ] dengan mencari polinomial minimal 2 cos(2π/7) = ζ₇ + ζ₇⁻¹.</p>
<h4>Batas Cakupan</h4>
<p>Menghitung derajat untuk satu pembangkit aljabar; perluasan berulang atau banyak pembangkit ditangani oleh hukum menara di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4F dan Bab 5C; mendasari Bab 7C dan Bab 8. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung [F(α) : F] dari polinomial tereduksi yang memusnahkan α (misalnya mengira [ℚ(i) : ℚ] = 4 karena i⁴ − 1 = 0); mengira |F(α)| = n⋅|F|, padahal untuk medan hingga nilainya |F|ⁿ.</p>
</details>
<details>
<summary><h3>E. Kasus perluasan sederhana transenden</h3></summary>
<p><strong>Catatan:</strong> Inti: jika α transenden atas F, F[α] ⊊ F(α) dan [F(α) : F] = ∞; kontras dengan kasus aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan perilaku F(α) saat α transenden dan aljabar atas F.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan F[α] = F(α) (aljabar) dengan F[α] ⊊ F(α) (transenden); • membandingkan [F(α) : F] = deg(m) &lt; ∞ dengan [F(α) : F] = ∞; • menyatakan elemen F(α) sebagai p(α)/q(α), q ≠ 0</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika α transenden atas F, F[α] adalah daerah integral isomorfik dengan F[x], sedangkan F(α), medan pecahannya, isomorfik dengan F(x). Untuk polinomial berderajat ≥ 1, α tidak punya invers di F[α].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji apakah α aljabar atau transenden atas F. (2) Jika transenden, jangan mencari polinomial minimal atau basis pangkat berhingga. (3) Tulis elemen F(α) sebagai p(α)/q(α), dengan gcd(p, q) = 1 di F[x] dan q ≠ 0. (4) [F(α) : F] = ∞; jika F tak hingga, {1/(α − c) : c ∈ F} bebas linear atas F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk F = ℚ dan α = π, 1/π dan 1/(π² + 1) di ℚ(π), tetapi bukan polinomial dalam π. Jika 1/π = p(π), maka π⋅p(π) − 1 = 0 memusnahkan π dengan polinomial tak-nol berkoefisien rasional, suatu kontradiksi. Latihan: Buktikan {1/(α − k) : k = 1, 2, …, n} bebas linear atas F jika α transenden atas F dan char(F) = 0.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan dikotomi perluasan sederhana (aljabar vs transenden); sisa Buku 20 berfokus penuh pada perluasan aljabar dan turunannya.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3B dan Bab 5B–D; menjadi pembanding batas bagi Bab 7–19. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengubah 1/(1 + π) menjadi polinomial dalam π seperti 1/(1 + √2); mengira setiap submedan M antara F dan F(x) memenuhi [F(x) : M] = ∞, padahal [F(x) : F(x²)] = 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Aritmetika pada kuosien taktereduksi</h2></summary>
<p><strong>Catatan:</strong> Mengoperasikan aritmetika penjumlahan, perkalian, reduksi modular, pencarian invers Bézout, dan peta ke akar konkret pada medan kuosien.</p>
<details>
<summary><h3>A. Penjumlahan berbasis koordinat kanonik</h3></summary>
<p><strong>Catatan:</strong> Inti: deg(r₁ + r₂) ≤ max(deg r₁, deg r₂) &lt; deg(p), sehingga penjumlahan dan pengurangan di F[x]/(p(x)) cukup dilakukan antar-koefisien; efisien tanpa reduksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjumlahkan dan mengurangkan elemen F[x]/(p(x)) langsung pada bentuk kanonik berderajat &lt; n.</p>
<h4>Poin bahasan</h4>
<p>• Menulis bentuk kanonik r(x̄) = ∑_{i=0}^{n−1} a_i x̄ⁱ; • menjumlahkan dan mengurangkan koefisien bersesuaian; • memastikan derajat hasil kurang dari deg(p)</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam K = F[x]/(p(x)), deg(p) = n, setiap kelas punya wakil kanonik tunggal r(x), dengan r = 0 atau deg(r) &lt; n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis a(x̄) = ∑_{i=0}^{n−1} a_i x̄ⁱ dan b(x̄) = ∑_{i=0}^{n−1} b_i x̄ⁱ. (2) Operasikan koefisien di medan F: (a ± b)(x̄) = ∑_{i=0}^{n−1} (a_i ± b_i) x̄ⁱ. (3) Tidak perlu mereduksi modulo p(x), sebab derajat paling tinggi n − 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di 𝔽₃[x]/(x³ + 2x + 1), ambil u = 2x̄² + x̄ + 2 dan v = x̄² + 2x̄ + 2. Maka u + v = (2+1)x̄² + (1+2)x̄ + (2+2) = 1, sedangkan u − v = x̄² + 2x̄. Latihan: Di ℚ[x]/(x³ − 2), hitung (3x̄² − ½x̄ + 1) − (x̄² + ⁵⁄₂x̄ − 4).</p>
<h4>Batas Cakupan</h4>
<p>Menangani operasi aditif di kuosien F[x]/(p(x)); operasi multiplikatif dan reduksi sisa dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2C dan Bab 5C; mendasari Bab 6B–C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mereduksi a_i ± b_i dalam medan dasar F saat F = 𝔽_p; keliru mereduksi modulo p(x) padahal derajat sudah kurang dari deg(p).</p>
</details>
<details>
<summary><h3>B. Perkalian polinomial dan reduksi modulo p(x)</h3></summary>
<p><strong>Catatan:</strong> Inti: hasil kali dua wakil kanonik dapat berderajat hingga 2n − 2, sehingga harus direduksi modulo p(x), atau memakai relasi x̄ⁿ = −∑ a_i x̄ⁱ; ini memberi aritmetika penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengalikan elemen F[x]/(p(x)) dan mereduksi hasilnya ke bentuk kanonik berderajat kurang dari n.</p>
<h4>Poin bahasan</h4>
<p>• Mengalikan a(x)b(x) di F[x]; • mereduksi hasil modulo p(x) hingga sisanya berderajat &lt; n; • memakai substitusi pangkat tertinggi x̄ⁿ</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam K = F[x]/(p(x)), [a(x)]⋅[b(x)] = [r(x)], dengan r(x) sisa pembagian a(x)b(x) oleh p(x). Jika p(x) = xⁿ + c_{n−1}xⁿ⁻¹ + … + c₀, maka x̄ⁿ = −c_{n−1}x̄ⁿ⁻¹ − … − c₀.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung h(x) = a(x)b(x) di F[x]. (2) Jika deg(h) &lt; n, hasil sudah kanonik. (3) Jika deg(h) ≥ n, bagi h(x) = q(x)p(x) + r(x), dengan deg(r) &lt; n, atau substitusikan berulang relasi x̄ⁿ = −c_{n−1}x̄ⁿ⁻¹ − … − c₀. (4) Hasil kanoniknya r(x̄).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℚ[x]/(x³ − 2), x̄³ = 2. Maka (x̄² + x̄ + 1)(2x̄ − 1) = 2x̄³ + x̄² + x̄ − 1 = x̄² + x̄ + 3. Contoh lain: Di 𝔽₂[x]/(x³ + x + 1), x̄³ = x̄ + 1, sehingga (x̄² + 1)(x̄ + 1) = x̄³ + x̄² + x̄ + 1 = x̄². Latihan: Di 𝔽₃[x]/(x² + x + 2), hitung (2x̄ + 1)(x̄ + 2).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada operasi perkalian dan reduksi modulo polinomial taktereduksi; pencarian balikan perkalian dibahas di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4C dan Bab 6A; dipakai di Bab 6C dan Bab 6E. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.6; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan suku berderajat ≥ n tanpa reduksi; salah tanda saat substitusi x̄ⁿ, padahal x̄ⁿ + c_{n−1}x̄ⁿ⁻¹ + … + c₀ = 0 memberi x̄ⁿ = −c_{n−1}x̄ⁿ⁻¹ − … − c₀.</p>
</details>
<details>
<summary><h3>C. Invers perkalian melalui algoritma Euclid diperluas</h3></summary>
<p><strong>Catatan:</strong> Inti: jika p(x) taktereduksi dan 0 &lt; deg(a) &lt; deg(p), gcd(a(x), p(x)) = 1. Identitas Bézout u(x)a(x) + v(x)p(x) = 1 memberi [a]⁻¹ = [u]; algoritma inversi universal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dan memverifikasi invers elemen tak-nol di F[x]/(p(x)) dengan algoritma Euclid diperluas dan identitas Bézout.</p>
<h4>Poin bahasan</h4>
<p>• Memastikan gcd(a(x), p(x)) = 1 karena p taktereduksi dan p ∤ a; • mencari u(x), v(x) dengan u⋅a + v⋅p = 1; • mereduksi u modulo p(x) dan memeriksa a(x̄)u(x̄) = 1</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika a(x), p(x) ∈ F[x] tak-nol dan gcd(a, p) = 1, algoritma Euclid diperluas memberi u(x), v(x) ∈ F[x] dengan u(x)a(x) + v(x)p(x) = 1. Dalam K = F[x]/(p(x)), [u(x)]⋅[a(x)] = [1].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan a(x) ≠ 0 dan deg(a) &lt; deg(p). (2) Jalankan algoritma Euclid pada p(x) dan a(x) hingga diperoleh sisa konstanta tak-nol c ∈ F*. (3) Substitusi balik: c = ũ(x)a(x) + ṽ(x)p(x). (4) Kalikan dengan c⁻¹ ∈ F; u(x) = c⁻¹ũ(x) memenuhi u(x)a(x) ≡ 1 (mod p(x)). (5) Verifikasi hasil kali modulo p(x) sama dengan 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Cari invers a(x̄) = x̄² + 1 di ℚ[x]/(x³ − 2). Euclid: (1) x³ − 2 = x(x² + 1) + (−x − 2). (2) x² + 1 = (−x + 2)(−x − 2) + 5. Substitusi balik memberi 5 = (1 − x² + 2x)(x² + 1) − (−x + 2)(x³ − 2). Jadi u(x) = (−x² + 2x + 1)/5. Verifikasi: (x² + 1)(−x² + 2x + 1)/5 = (−x⁴ + 2x³ + 2x + 1)/5 ≡ (−2x + 4 + 2x + 1)/5 = 1 (mod x³ − 2). Latihan: Hitung invers x̄ + 1 di 𝔽₃[x]/(x³ + 2x + 1).</p>
<h4>Batas Cakupan</h4>
<p>Menyediakan algoritma standar pencarian invers di kuosien medan; alternatif sistem linear di Bab 2C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5B dan Bab 6B; mendasari aritmetika medan hingga pada Buku 22. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.6.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti saat sisa menjadi konstanta c ≠ 1 tanpa membagi hasil Bézout dengan c; salah menghitung pecahan di ℚ atau tanda negatif di 𝔽_p saat substitusi balik.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan kegagalan medan saat polinomial tereduksi</h3></summary>
<p><strong>Catatan:</strong> Inti: jika p(x) = g(x)h(x) punya faktor non-unit, [g(x)] dan [h(x)] menjadi pembagi nol tak-nol di F[x]/(p(x)); diagnosis kegagalan konstruksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeteksi kegagalan F[x]/(p(x)) menjadi medan saat p(x) tereduksi dan membangun pembagi nolnya.</p>
<h4>Poin bahasan</h4>
<p>• Menemukan p(x) = g(x)h(x) dengan 1 ≤ deg(g), deg(h) &lt; deg(p); • membuktikan [g(x)], [h(x)] ≠ 0 tetapi [g(x)][h(x)] = 0; • menjelaskan bahwa pembagi nol tidak punya invers perkalian</p>
<h4>Definisi &amp; notasi</h4>
<p>Elemen u ≠ 0 di gelanggang komutatif R adalah pembagi nol jika ada v ≠ 0 dengan u⋅v = 0. Maka u tidak punya invers: jika u⁻¹ ada, v = u⁻¹(uv) = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji ketereduksian p(x) di F[x]. (2) Jika p(x) = g(x)h(x), dengan deg(g), deg(h) ≥ 1, maka keduanya berderajat &lt; deg(p) dan tidak termasuk (p(x)). (3) Jadi [g] ≠ 0, [h] ≠ 0, tetapi [g][h] = [p] = 0. (4) Karena punya pembagi nol, F[x]/(p) bukan daerah integral maupun medan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di R = 𝔽₂[x]/(x³ + 1), p(1) = 1 + 1 = 0, sehingga x³ + 1 = (x + 1)(x² + x + 1). Kedua kelas faktor tak-nol, tetapi hasil kalinya [x³ + 1] = 0. Maka x̄ + 1 bukan unit dan R bukan medan. Latihan: Temukan dua pembagi nol tak-nol di ℚ[x]/(x⁴ − 4).</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan akibat kegagalan syarat ketaktereduksian pada konstruksi Bab 5A–B; pemfaktoran menjadi hasil kali langsung medan via Teorema Sisa Cina dibahas pada aljabar gelanggang Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4B, Bab 5B, dan Bab 6C; menjadi uji kewaspadaan bagi Bab 10A. Rujukan: Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 20; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira F[x]/(p(x)) medan hanya karena p(x) tidak punya akar di F; misalnya (x² + 1)² atau (x² + 1)(x² + 2) di ℚ[x] tak punya akar rasional tetapi tereduksi. Kesalahan lain: menjalankan algoritma Euclid pada pembagi nol.</p>
</details>
<details>
<summary><h3>E. Peta isomorfik dari kuosien ke akar konkret</h3></summary>
<p><strong>Catatan:</strong> Inti: jika α ∈ E adalah akar polinomial taktereduksi p(x) ∈ F[x], peta [f(x)] ↦ f(α) memberi isomorfisme F[x]/(p(x)) ≅ F(α); menghubungkan model abstrak dan konkret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun dan memverifikasi isomorfisme eksplisit antara F[x]/(p(x)) dan submedan konkret F(α) ⊆ E.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan ψ([f(x)]) = f(α); • membuktikan ψ terdefinisi baik karena ker(ev_α) = (p(x)); • memahami bahwa akar α₁, α₂ dapat memberi isomorfisme berbeda</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika p(x) ∈ F[x] monik taktereduksi dan p(α) = 0 untuk α ∈ E, maka p(x) = m_{α,F}(x). Peta ψ: F[x]/(p(x)) → F(α), dengan ψ(f(x) + (p(x))) = f(α), adalah F-isomorfisme medan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Terdefinisi baik: jika f₁ − f₂ ∈ (p), maka f₁(α) − f₂(α) = q(α)p(α) = 0. (2) ψ mengawetkan +, ×, dan elemen F. (3) Injektif: ψ([f]) = 0 berarti p = m_{α,F} membagi f, jadi [f] = 0. (4) Surjektif karena citranya F[α] = F(α) (Bab 5B).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk p(x) = x³ − 2 ∈ ℚ[x], akarnya di ℂ adalah α₁ = ∛2, α₂ = ∛2⋅ω, α₃ = ∛2⋅ω², dengan ω = e^{2πi/3}. Peta ψ₁([a + bx + cx²]) = a + b∛2 + c∛4 memberi ℚ[x]/(x³ − 2) ≅ ℚ(∛2) ⊆ ℝ; ψ₂ memberi ℚ(∛2⋅ω) ⊈ ℝ. Ketiganya isomorfik sebagai perluasan ℚ, meski di subhimpunan ℂ berbeda. Latihan: Tuliskan isomorfisme dari ℚ[x]/(x² − 2x − 1) ke ℚ(1 + √2), lalu tentukan citra [x³].</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan satu konstruksi kuosien dengan berbagai akar konkret di medan target; generalisasi penuh untuk perluasan peta antar-medan F ≅ F' dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1E, Bab 4D, dan Bab 5B; menjadi batu loncatan langsung ke Bab 9B–C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §29.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ℚ(∛2) dan ℚ(∛2⋅ω) adalah himpunan sama di ℂ hanya karena isomorfik; memakai ψ tanpa lebih dahulu membuktikan peta terdefinisi baik.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Menara dan ketransitifan aljabar</h2></summary>
<p><strong>Catatan:</strong> Membuktikan hukum perkalian derajat pada menara medan serta menggunakannya untuk menetapkan ketransitifan dan ketertutupan medan elemen aljabar.</p>
<details>
<summary><h3>A. Sifat merentang dari basis produk</h3></summary>
<p><strong>Catatan:</strong> Inti: basis {u_i} untuk E/F dan {v_j} untuk L/E menghasilkan himpunan {u_i v_j} yang merentang L atas F melalui substitusi dua tahap; separuh pertama hukum menara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa {u_i v_j} merentang L atas F jika {u_i} merentang E/F dan {v_j} merentang L/E.</p>
<h4>Poin bahasan</h4>
<p>• Menulis w ∈ L sebagai ∑_j b_j v_j, b_j ∈ E; • menguraikan b_j = ∑_i a_{ij}u_i, a_{ij} ∈ F; • menyimpulkan w ∈ Span_F({u_i v_j}) dengan sifat distributif</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk menara medan F ⊆ E ⊆ L, misalkan {u_i}_{i∈I} membangkitkan E atas F dan {v_j}_{j∈J} membangkitkan L atas E. Himpunan produknya {u_i v_j : i ∈ I, j ∈ J} ⊆ L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil w ∈ L. (2) Tulis w = ∑_j b_j v_j dengan sejumlah hingga koefisien b_j ∈ E. (3) Uraikan tiap b_j = ∑_i a_{ij}u_i, dengan a_{ij} ∈ F. (4) Maka w = ∑_j (∑_i a_{ij}u_i)v_j = ∑_{i,j} a_{ij}(u_i v_j), sehingga produk tersebut merentang L atas F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ℚ ⊆ ℚ(√2) ⊆ ℚ(√2, √3), basis tahapannya {1, √2} dan {1, √3}; himpunan produk {1, √2, √3, √6}. Elemen w = (3 + 2√2) + (1 − √2)√3 = 3(1) + 2(√2) + 1(√3) − 1(√6). Latihan: Susun himpunan produk yang merentang ℚ(√2, ∛5) atas ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Membahas separuh bagian pembuktian hukum menara (sifat merentang); pembuktian kebebasan linear himpunan produk dan potensi bentrokan indeks dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2A dan Bab 2C; diselesaikan oleh Bab 7B–C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua u_i v_j berbeda tanpa memeriksa kesamaan antar-produk (dibuktikan lewat kebebasan linear di subbab B); lupa bahwa penjumlahan harus berhingga meski I atau J tak hingga.</p>
</details>
<details>
<summary><h3>B. Kebebasan linear dari basis produk</h3></summary>
<p><strong>Catatan:</strong> Inti: kelompokkan koefisien menurut v_j. Kebebasan {v_j} atas E memaksa ∑_i a_{ij}u_i = 0, lalu kebebasan {u_i} atas F memaksa a_{ij} = 0; bagian penutup bukti hukum menara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan {u_i v_j} bebas linear atas F dan semua produknya berbeda berpasangan.</p>
<h4>Poin bahasan</h4>
<p>• Ubah ∑_{i,j} a_{ij}u_i v_j = 0 menjadi ∑_j(∑_i a_{ij}u_i)v_j = 0; • gunakan kebebasan {v_j} atas E guna mendapat ∑_i a_{ij}u_i = 0; • gunakan kebebasan {u_i} atas F guna mendapat a_{ij} = 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam F ⊆ E ⊆ L, {u_i}_{i∈I} bebas linear atas F di E dan {v_j}_{j∈J} bebas linear atas E di L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Andaikan ∑_{i,j} a_{ij}(u_i v_j) = 0, dengan a_{ij} ∈ F dan hanya berhingga banyak tak-nol. (2) Kelompokkan menjadi ∑_j(∑_i a_{ij}u_i)v_j = 0. (3) Tiap b_j = ∑_i a_{ij}u_i di E; kebebasan {v_j} atas E memberi b_j = 0. (4) Kebebasan {u_i} atas F lalu memberi semua a_{ij} = 0. (5) Jadi u_i v_j ≠ u_{i'}v_{j'} jika (i,j) ≠ (i',j').</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℚ(√2, ∛2), gunakan basis {1, √2} atas ℚ dan {1, ∛2, ∛4} atas ℚ(√2). Jika a₁ + a₂√2 + (a₃ + a₄√2)∛2 + (a₅ + a₆√2)∛4 = 0, kebebasan basis kedua memaksa tiap koefisien dalam ℚ(√2) nol; kebebasan {1, √2} kemudian memberi semua a_k = 0. Latihan: Buktikan bahwa u_i v_j = u_{i'}v_{j'} untuk indeks berbeda melanggar kebebasan linear dengan koefisien 1 dan −1.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan bagian kedua bukti bahwa {u_i v_j} adalah basis L/F (termasuk kasus derajat tak hingga); konsekuensi perkalian derajat dan keterbagian dibahas di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7A; langsung menghasilkan Bab 7C dan dipakai di Bab 8C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Keliru memakai kebebasan {v_j} atas F, bukan E (misalnya {1, √2} bebas atas ℚ tetapi bukan basis atas ℚ(√2)); menganggap [L : E] = deg(m_{β,F}) tanpa memeriksa ketaktereduksian m_{β,F} di E[x].</p>
</details>
<details>
<summary><h3>C. Hukum menara dan kendala keterbagian derajat</h3></summary>
<p><strong>Catatan:</strong> Inti: [L : F] = [L : E][E : F] untuk derajat berhingga maupun tak hingga; derajat setiap submedan antara membagi [L : F]. Alat hitung utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dan menerapkan hukum menara untuk menghitung derajat perluasan bertingkat serta meniadakan submedan antara tertentu.</p>
<h4>Poin bahasan</h4>
<p>• Menurunkan [L : F] = [L : E][E : F] dari basis produk; • memakai [E : F] ∣ [L : F] untuk menyaring submedan; • jika [L : F] prima, menyimpulkan tak ada submedan sejati antara F dan L.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk F ⊆ E ⊆ L, hukum menara menyatakan [L : F] = [L : E]⋅[E : F]. Jika [L : F] = ∞, setidaknya salah satu faktor bernilai ∞.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Dari Bab 7A–B, |B_L/F| = |B_L/E|⋅|B_E/F|. (2) Untuk menghitung [L : F], gunakan rantai F = K₀ ⊆ K₁ ⊆ … ⊆ K_r = L dengan K_i = K_{i−1}(α_i), lalu kalikan deg(m_{α_i,K_{i−1}}). (3) Untuk menguji derajat atau keanggotaan E ⊆ L, gunakan keterbagian [E : F] ∣ [L : F].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Apakah ∛2 ∈ ℚ(√2, √3, √5)? Derajat medan itu atas ℚ paling banyak 2⋅2⋅2 = 8 (tepat 8). Jika ∛2 di dalamnya, [ℚ(∛2) : ℚ] = 3 harus membagi 8, kontradiksi. Jadi ∛2 tidak di dalamnya. Karena [ℚ(∛2) : ℚ] = 3 prima, tak ada submedan sejati di antara ℚ dan ℚ(∛2). Latihan: Jika [E : F] = 4 dan [K : F] = 6 dalam medan bersama L, buktikan [EK : F] kelipatan 12, antara 12 dan 24.</p>
<h4>Batas Cakupan</h4>
<p>Menerapkan hukum menara pada perhitungan derajat dan penyaringan submedan; implikasi aljabaritas perluasan bertingkat dibahas di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2B, Bab 5D, dan Bab 7A–B; mendasari Bab 8, Bab 10D, dan konstruksi geometris. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap pembagi d dari [L : F] pasti menjadi [E : F] bagi suatu submedan E (tidak selalu, misalnya perluasan non-Galois atau grup A₄ berorde 12 tanpa subgrup orde 6); mengalikan derajat tanpa memastikan ketaktereduksian pada tiap langkah.</p>
</details>
<details>
<summary><h3>D. Ketransitifan sifat perluasan aljabar</h3></summary>
<p><strong>Catatan:</strong> Inti: jika α aljabar atas E dan E/F aljabar, koefisien m_{α,E} membentuk perluasan berhingga K₀/F; akibatnya [K₀(α) : F] &lt; ∞. Ini menjamin ketransitifan aljabaritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa L/E aljabar dan E/F aljabar memaksa L/F aljabar.</p>
<h4>Poin bahasan</h4>
<p>• Ambil koefisien c₀, …, c_{n−1} dari polinomial minimal α atas E; • bentuk F(c₀, …, c_{n−1}) yang berhingga atas F dengan hukum menara; • simpulkan [F(c₀, …, c_{n−1}, α) : F] &lt; ∞.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam F ⊆ E ⊆ L, jika L/E dan E/F aljabar, maka L/F aljabar, meskipun [L : F] tak harus berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil α ∈ L. Karena L/E aljabar, ada f(x) = xⁿ + c_{n−1}xⁿ⁻¹ + … + c₀ ∈ E[x] dengan f(α) = 0. (2) Tiap c_i aljabar atas F; dengan induksi dan hukum menara, K = F(c₀, …, c_{n−1}) memenuhi [K : F] &lt; ∞. (3) Karena α akar f ∈ K[x], [K(α) : K] ≤ n. (4) Hukum menara memberi [K(α) : F] = [K(α) : K][K : F] &lt; ∞, sehingga α aljabar atas F (Bab 3C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: α = √(1 + ∛2), E = ℚ(∛2). Karena [E : ℚ] = 3 dan α akar x² − (1 + ∛2) ∈ E[x], diperoleh [ℚ(α) : ℚ] ≤ [E(α) : ℚ] = 2⋅3 = 6. Jadi α aljabar atas ℚ tanpa lebih dahulu menghitung x⁶ − 3x⁴ + 3x² − 3 = 0. Latihan: Buktikan E(α₁, …, α_k)/F aljabar jika E/F aljabar dan tiap α_i aljabar atas E.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan bukti ketransitifan perluasan aljabar meski pada perluasan berderajat tak hingga; ketertutupan himpunan elemen aljabar diturunkan di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3C–D dan Bab 7C; mendasari Bab 7E, Bab 15, dan Bab 16D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; S. Lang, Algebra Ed. 3 (2002), Bab V §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ketransitifan cukup dibuktikan dengan mengalikan [L : E][E : F] seolah keduanya berhingga; lupa bahwa K hanya perlu memuat berhingga banyak koefisien polinomial pemusnah α.</p>
</details>
<details>
<summary><h3>E. Ketertutupan submedan elemen aljabar</h3></summary>
<p><strong>Catatan:</strong> Inti: jika α, β ∈ E aljabar atas F, hukum menara memberi [F(α, β) : F] = [F(α)(β) : F(α)][F(α) : F] &lt; ∞. Maka operasi medan menghasilkan elemen aljabar dan menuntaskan struktur Ā_E(F).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa elemen aljabar atas F di dalam perluasan E membentuk submedan.</p>
<h4>Poin bahasan</h4>
<p>• Buktikan [F(α, β) : F] &lt; ∞ untuk α, β aljabar atas F; • simpulkan α ± β, αβ, α/β ∈ F(α, β) aljabar atas F; • kenali Ā_E(F) sebagai submedan maksimal E yang aljabar atas F.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ā_E(F) = {α ∈ E : α aljabar atas F} disebut penutupan aljabar relatif F dalam E. Jika S ⊆ E terdiri atas elemen aljabar atas F, F(S)/F aljabar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil α, β ∈ Ā_E(F). (2) [F(α) : F] &lt; ∞. (3) β aljabar atas F(α) (Bab 3D), sehingga [F(α, β) : F(α)] ≤ deg(m_{β,F}) &lt; ∞. (4) Hukum menara memberi [F(α, β) : F] &lt; ∞, maka F(α, β)/F aljabar. (5) Karena F(α, β) medan, α ± β, αβ, dan α/β (β ≠ 0) di Ā_E(F).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: α = √2 + ∛3, dengan [ℚ(√2, ∛3) : ℚ] ≤ 2⋅3 = 6 (tepat 6). Maka α, √2⋅∛3, dan 1/(√2 + ∛3) aljabar atas ℚ dengan derajat membagi 6. Latihan: Buktikan ℚ̄, himpunan bilangan aljabar atas ℚ di ℂ, adalah submedan terhitung sehingga ℂ memuat bilangan transenden.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan arsitektur Bab 3E tentang submedan elemen aljabar; sifat bahwa penutupan relatif ini tertutup aljabar di dalam medan tertutup aljabar dibahas di Bab 16D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3E, Bab 7C, dan Bab 7D; dipakai di Bab 16D–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [F(α, β) : F] selalu hasil kali [F(α) : F] dan [F(β) : F] (hanya ≤, misalnya ℚ(√2, √8) berderajat 2 &lt; 2⋅2); lupa kasus α = 0 saat membuktikan αβ transenden.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Dua pembangkit kuadratik</h2></summary>
<p><strong>Catatan:</strong> Menganalisis ketergantungan dan kemerdekaan dua akar kuadrat, basis bikwadratik, konstruksi pembangkit tunggal, dan teknik batas bawah derajat.</p>
<details>
<summary><h3>A. Pembangkit kuadratik yang saling bergantung</h3></summary>
<p><strong>Catatan:</strong> Inti: √b ∈ ℚ(√a) tepat ketika ab kuadrat rasional (b = c²a), sehingga derajat turun dari 4 menjadi 2; alat mendeteksi redundansi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji kapan √a dan √b membangkitkan perluasan berderajat 2, bukan 4, serta menyatakan kriterianya.</p>
<h4>Poin bahasan</h4>
<p>• Selesaikan √b = p + q√a, p, q ∈ ℚ; • buktikan √b ∈ ℚ(√a) ⇔ ab ∈ (ℚ*)² untuk a, b ≠ 0 bebas kuadrat; • sederhanakan ℚ(√a, √b) menjadi ℚ(√a) jika ab kuadrat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk a, b ∈ ℚ* bukan kuadrat, ℚ(√a, √b) berderajat 2 atau 4 atas ℚ, bergantung pada √b ∈ ℚ(√a).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Andaikan √b = p + q√a, p, q ∈ ℚ. (2) Kuadratkan: b = p² + q²a + 2pq√a. (3) Karena √a ∉ ℚ, 2pq = 0, jadi p = 0 atau q = 0. (4) Jika q = 0, b = p², bertentangan dengan b bukan kuadrat; jika p = 0, b = q²a, maka ab = (qa)². (5) Sebaliknya b = q²a memberi √b = ±q√a ∈ ℚ(√a), sehingga derajat perluasan gabungan 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: 6⋅24 = 144 = 12², sehingga √24 = 2√6 dan [ℚ(√6, √24) : ℚ] = 2. Sebaliknya 2⋅(−2) = −4 bukan kuadrat di ℚ; maka √−2 ∉ ℚ(√2) dan [ℚ(√2, √−2) : ℚ] = 4 (medan ini sama dengan ℚ(√2, i)). Latihan: Tentukan [ℚ(√12, √27, √75) : ℚ].</p>
<h4>Batas Cakupan</h4>
<p>Menangani kasus dua akar kuadrat yang bergantung sehingga derajat perluasannya 2; kasus independen berderajat 4 dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2B–C dan Bab 7C; mendasari Bab 8B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ℚ(√2, √3) memuat √6 sehingga derajat turun; atau menganggap a ≠ b bebas kuadrat menjamin derajat 4, padahal 24 tidak bebas kuadrat dan ℚ(√6, √24) berderajat 2. Periksa pula tanda saat menguji ab ∈ ℚ², khususnya a = 2, b = −2.</p>
</details>
<details>
<summary><h3>B. Pembangkit kuadratik yang independen</h3></summary>
<p><strong>Catatan:</strong> Inti: jika a, b, ab bukan kuadrat di ℚ, x² − b tetap taktereduksi atas ℚ(√a). Maka [ℚ(√a, √b) : ℚ] = 4; kriteria kemerdekaan linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan [ℚ(√a, √b) : ℚ] = 4 tepat ketika a, b, dan ab bukan kuadrat di ℚ.</p>
<h4>Poin bahasan</h4>
<p>• Pastikan x² − b tak berakar di ℚ(√a) jika a, b, ab ∉ ℚ²; • hitung derajat sebagai 2⋅2 = 4; • generalisasikan ke medan F dengan char(F) ≠ 2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Perluasan ℚ(√a, √b)/ℚ disebut bikwadratik jika berderajat 4. Untuk char(F) ≠ 2, syaratnya kelas a, b, ab tak-trivial dalam F*/(F*)².</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) a ∉ ℚ² memberi [ℚ(√a) : ℚ] = 2. (2) Dari Bab 8A, b, ab ∉ ℚ² memberi √b ∉ ℚ(√a). (3) Jadi x² − b tak berakar dan taktereduksi di ℚ(√a)[x], sehingga [ℚ(√a, √b) : ℚ(√a)] = 2. (4) Hukum menara memberi [ℚ(√a, √b) : ℚ] = 2⋅2 = 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ℚ(√2, √3), 2, 3, dan 6 bukan kuadrat di ℚ. Jadi √3 ∉ ℚ(√2), polinomial minimalnya x² − 3, dan [ℚ(√2, √3) : ℚ] = 4. Untuk ℚ(√2, √3, √5), uji √5 = x + y√2 + z√3 + w√6; pengkuadratan menunjukkan paling banyak satu suku tak-nol, sedangkan 5, 10, 15, 30 bukan kuadrat, sehingga derajatnya 8. Latihan: Hitung [ℚ(√2, √3, √6) : ℚ] dan [ℚ(√2, √3, √12) : ℚ].</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan kriteria aljabar tepat bagi derajat 4 pada dua pembangkit kuadratik; konstruksi basis eksplisitnya dibahas di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7C dan Bab 8A; mendasari Bab 8C–E dan contoh klasik teori Galois di Buku 21. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa ab ∉ ℚ² (misalnya a = 2, b = 8); menganggap ketaktereduksian x² − b atas ℚ otomatis berlaku atas ℚ(√a).</p>
</details>
<details>
<summary><h3>C. Basis dan koordinat perluasan bikwadratik</h3></summary>
<p><strong>Catatan:</strong> Inti: basis produk untuk ℚ ⊆ ℚ(√a) ⊆ ℚ(√a, √b) menghasilkan basis {1, √a, √b, √(ab)}; alat hitung eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membentuk basis bikwadratik {1, √a, √b, √(ab)} serta menghitung invers dan perkalian dengan koordinat.</p>
<h4>Poin bahasan</h4>
<p>• Bentuk basis produk {1, √a, √b, √(ab)}; • uji kebebasan linearnya atas ℚ; • ubah pembagian dan persamaan ke bentuk koordinat tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk K = ℚ(√a, √b) berderajat 4, basis B = {1, √a, √b, √(ab)}. Setiap z ∈ K tunggal ditulis z = c₀ + c₁√a + c₂√b + c₃√(ab), c_i ∈ ℚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan [K : ℚ] = 4 (Bab 8B). (2) Kalikan basis {1, √a} dan {1, √b} guna mendapat B. (3) Untuk z⁻¹, kalikan dengan konjugat √b ↦ −√b agar penyebut di ℚ(√a), lalu konjugat √a ↦ −√a agar penyebut rasional.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di K = ℚ(√2, √3), hitung (1 + √2 + √3)⁻¹. Dengan konjugat √3: (1 + √2 − √3)/((1 + √2)² − 3) = (1 + √2 − √3)/(2√2). Kalikan √2: (√2 + 2 − √6)/4 = ½ + ¼√2 − ¼√6. Perkalian kembali memberi 1. Latihan: Hitung invers √2 + √3 + √6 dalam basis {1, √2, √3, √6}.</p>
<h4>Batas Cakupan</h4>
<p>Menyediakan komputasi koordinat konkret pada perluasan bikwadratik; penyederhanaan dua pembangkit menjadi satu pembangkit dibahas di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2C, Bab 7A–B, dan Bab 8B; mendasari Bab 8D–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan √(ab) dan mengira {1, √a, √b} merentang K; lupa rasionalisasi dua tahap saat mencari invers.</p>
</details>
<details>
<summary><h3>D. Pembangkit tunggal eksplisit untuk perluasan bikwadratik</h3></summary>
<p><strong>Catatan:</strong> Inti: γ = √a + √b membangkitkan ℚ(√a, √b), sebab pangkatnya menghasilkan kedua akar secara rasional; bukti konstruktif elemen primitif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ℚ(√a, √b) = ℚ(√a + √b) dan menentukan polinomial minimal γ = √a + √b.</p>
<h4>Poin bahasan</h4>
<p>• Gunakan γ² dan γ⁻¹ untuk mengisolasi √a dan √b; • simpulkan ℚ(γ) = ℚ(√a, √b), berderajat 4; • tentukan polinomial minimal γ.</p>
<h4>Definisi &amp; notasi</h4>
<p>γ ∈ K disebut elemen primitif bila K = F(γ). Untuk K = ℚ(√a, √b) berderajat 4, dengan a, b, ab ∉ ℚ², kandidatnya γ = √a + √b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) ℚ(γ) ⊆ ℚ(√a, √b). (2) Jika a ≠ b, γ⁻¹ = (√a − √b)/(a − b) ∈ ℚ(γ). (3) Maka √a = ½(γ + (a − b)γ⁻¹) dan √b = ½(γ − (a − b)γ⁻¹) di ℚ(γ). (4) Jadi kedua medan sama. (5) Dari γ² = a + b + 2√(ab), diperoleh (γ² − (a + b))² = 4ab, sehingga polinomial minimalnya x⁴ − 2(a + b)x² + (a − b)².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk K = ℚ(√2, √3), γ = √2 + √3 dan γ⁻¹ = √3 − √2. Maka √3 = ½(γ + γ⁻¹), √2 = ½(γ − γ⁻¹). Karena γ² = 5 + 2√6, diperoleh γ⁴ − 10γ² + 1 = 0. Derajat [ℚ(γ) : ℚ] = 4, jadi polinomial itu taktereduksi dan minimal. Latihan: Buktikan ℚ(√2, i) = ℚ(√2 + i) dan tentukan polinomial minimal √2 + i atas ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan eksistensi pembangkit tunggal untuk kasus bikwadratik secara konstruktif; Teorema Elemen Primitif umum untuk perluasan terpisahkan berhingga dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4D, Bab 5D, dan Bab 8B–C; dipakai di Bab 8E dan Bab 19B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ℚ(√a, √b) = ℚ(√a⋅√b), padahal √(ab) hanya berderajat 2 atas ℚ; lupa memastikan a ≠ b sebelum membagi dengan a − b (jika a = b, perluasan bukan berderajat 4).</p>
</details>
<details>
<summary><h3>E. Saksi batas bawah derajat lewat pembangkit tunggal</h3></summary>
<p><strong>Catatan:</strong> Inti: [ℚ(√a, √b) : ℚ] = 4 dan ℚ(√a + √b) = ℚ(√a, √b) memberi deg(m_{√a + √b, ℚ}) ≥ 4, sekaligus membuktikan ketaktereduksian kuartik tanpa faktorisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan derajat perluasan sebagai batas bawah derajat polinomial minimal untuk membuktikan ketaktereduksian.</p>
<h4>Poin bahasan</h4>
<p>• [F(γ) : F] = deg(m_{γ,F}); • F(γ) ⊇ E memberi deg(m_{γ,F}) ≥ [E : F]; • membuktikan ketaktereduksian kuartik melalui derajat perluasan</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika f(x) ∈ F[x] monik berderajat n memusnahkan γ ∈ E dan [F(γ) : F] ≥ n, maka [F(γ) : F] = n dan f(x) = m_{γ,F}(x), sehingga f taktereduksi di F[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tentukan f(x) monik berderajat n dengan f(γ) = 0. (2) Tunjukkan F(γ) memuat E dengan [E : F] ≥ n. (3) Karena n = deg(f) ≥ deg(m_{γ,F}) = [F(γ) : F] ≥ [E : F] ≥ n, semua pertidaksamaan menjadi kesamaan. (4) Maka deg(m_{γ,F}) = n dan f taktereduksi atas F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Buktikan x⁴ − 18x² + 25 taktereduksi atas ℚ. Untuk γ = √2 + √7, γ² = 9 + 2√14 sehingga (γ² − 9)² = 56 dan γ⁴ − 18γ² + 25 = 0. Karena ℚ(γ) = ℚ(√2, √7) serta 2, 7, 14 bukan kuadrat rasional, [ℚ(γ) : ℚ] = 4. Jadi polinomial tersebut taktereduksi. Latihan: Buktikan x⁴ − 2x² + 9 taktereduksi atas ℚ dengan γ = √2 + i.</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan teknik pembuktian ketaktereduksian berbasis teori medan; aplikasi lanjut pada polinomial siklotomik dan konstruksi poligon reguler dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4D, Bab 5D, dan Bab 8D; dipakai di Bab 19B. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.4; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti setelah menemukan f(γ) = 0 tanpa membuktikan ℚ(γ) = ℚ(√a, √b); misalnya γ = √2 + √8 = 3√2 hanya berderajat 2. Kesalahan lain: lupa f harus monik untuk menyamakan f = m_{γ,F}.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Memperluas pembenaman satu akar</h2></summary>
<p><strong>Catatan:</strong> Mengangkat isomorfisme medan dasar ke polinomial, memperluas pembenaman satu akar baru, menghitung banyak perluasannya, dan mengenali batas target.</p>
<details>
<summary><h3>A. Transportasi koefisien polinomial antar-medan isomorfik</h3></summary>
<p><strong>Catatan:</strong> Inti: isomorfisme σ: F → F' terangkat unik menjadi isomorfisme gelanggang σ̃: F[x] → F'[x] yang mengawetkan ketaktereduksian dan keterbagian; persiapan transportasi akar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengangkat isomorfisme medan σ: F → F' menjadi σ̃: F[x] → F'[x] dan membuktikan kekekalan ketaktereduksian.</p>
<h4>Poin bahasan</h4>
<p>• σ̃(∑ a_i xⁱ) = ∑ σ(a_i) xⁱ; • membuktikan σ̃ isomorfisme gelanggang; • p(x) taktereduksi di F[x] ⇔ (σp)(x) taktereduksi di F'[x]</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk isomorfisme medan σ: F ≅ F', peta terangkat σ: F[x] → F'[x] mengirim f(x) = ∑_{i=0}^n a_i xⁱ ke (σf)(x) = ∑_{i=0}^n σ(a_i) xⁱ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Verifikasi σ(f + g) = σf + σg dan σ(fg) = (σf)(σg). (2) Buktikan σ bijektif dengan balikan σ⁻¹. (3) Isomorfisme mengawetkan unit dan faktorisasi, sehingga p taktereduksi ⇔ σp taktereduksi; derajatnya tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Konjugasi σ(a + b√2) = a − b√2 mengirim f(x) = x² − (1 + √2) menjadi (σf)(x) = x² − (1 − √2). Keduanya taktereduksi atas ℚ(√2); di ℝ, akar f real, sedangkan akar σf adalah ±i√(√2 − 1). Latihan: Untuk σ(z) = z̄ pada ℂ, tentukan σ(f) bagi f(x) = (1 + i)x² − 3ix + 2 dan buktikan z₀ akar f ⇔ z̄₀ akar σf.</p>
<h4>Batas Cakupan</h4>
<p>Mempersiapkan pengangkutan polinomial minimal melalui isomorfisme medan dasar; penerapan pada perluasan pembenaman ke akar p(x) dilakukan di subbab B–C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1E; mendasari Bab 9B–E dan Bab 11. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §49.</p>
<h4>Kesalahan umum</h4>
<p>Mengira σ mengubah variabel x, bukan koefisiennya; x tetap tak-tertentu. Kesalahan lain: lupa bahwa jika σ identitas pada F, maka σf = f.</p>
</details>
<details>
<summary><h3>B. Peta kelas residu ke akar tertransportasi</h3></summary>
<p><strong>Catatan:</strong> Inti: di bawah σ: F ≅ F', kelas [x] di F[x]/(p) dipetakan ke akar β dari (σp)(x), menghasilkan F[x]/(p) ≅ F'[x]/(σp) ≅ F'(β).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun isomorfisme F(α) → F'(β) yang memperluas σ bila α akar p taktereduksi atas F dan β akar (σp) di E'.</p>
<h4>Poin bahasan</h4>
<p>• mengomposisikan F(α) ≅ F[x]/(p) dengan σ̄: F[x]/(p) → F'[x]/(σp); • mengirim [x] ke β; • memastikan c ↦ σ(c) dan α ↦ β</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Perluasan Isomorfisme Satu Akar: Jika σ: F ≅ F', p taktereduksi, α akar p di E/F, dan β akar (σp) di E'/F', ada tepat satu isomorfisme τ: F(α) ≅ F'(β) dengan τ|_F = σ dan τ(α) = β.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Bab 6E memberi ψ₁: F(α) → F[x]/(p), dengan c ↦ [c] dan α ↦ [x]. (2) σ mengirim ideal (p) ke (σp), sehingga terangkat menjadi σ̄: F[x]/(p) → F'[x]/(σp). (3) Karena β akar (σp), Bab 6E memberi ψ₂: F'[x]/(σp) → F'(β), dengan [x] ↦ β. (4) τ = ψ₂ ∘ σ̄ ∘ ψ₁ memenuhi τ|_F = σ dan τ(α) = β.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil σ(a + b√2) = a − b√2 dan p(x) = x² − √2. Untuk α = ∜2, (σp)(x) = x² + √2 punya akar β = i∜2. Isomorfisme τ: ℚ(∜2) → ℚ(√2, i∜2) mengirim a + b√2 + c∜2 + d(∜2)³ ke (a − b√2) + c(i∜2) + d(i∜2)³. Latihan: Tentukan semua perluasan τ: ℚ(√2, √3) → ℂ dari pembenaman yang mengirim √2 ↦ −√2.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan eksistensi perluasan isomorfisme untuk satu akar baru melalui kuosien; perluasan pembenaman ke medan target umum E' tanpa harus surjektif ke E' dirumuskan di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 6E dan Bab 9A; mendasari Bab 9C–D dan Bab 11A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §49.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim α ke β tanpa memeriksa (σp)(β) = 0; mengira τ(α) harus α, padahal contoh mengharuskan α = ∜2 dikirim ke akar x² + √2.</p>
</details>
<details>
<summary><h3>C. Memperluas pembenaman ke medan target</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk pembenaman ι: F ↪ E', pandang ι(F) ⊆ E'. Setiap akar β ∈ E' dari (ιp)(x) memungkinkan ι diperluas menjadi pembenaman F(α) ↪ E'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung perluasan pembenaman ι: F ↪ E' ke F(α) ↪ E' dari banyaknya akar berbeda (ιp)(x) di E'.</p>
<h4>Poin bahasan</h4>
<p>• memandang ι sebagai isomorfisme F ≅ ι(F) ⊆ E'; • menerapkan Bab 9B guna mendapat τ: F(α) ≅ ι(F)(β) ⊆ E'; • menghitung perluasan melalui akar berbeda (ιp) di E'</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pembenaman ι: F ↪ E' dan α aljabar atas F dengan p = m_{α,F}, perluasan τ: F(α) ↪ E' dengan τ|_F = ι berkorespondensi bijektif dengan akar β ∈ E' dari (ιp)(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika τ memperluas ι, maka 0 = τ(p(α)) = (ιp)(τ(α)); jadi τ(α) adalah akar di E'. (2) Sebaliknya setiap akar β memberi τ melalui Bab 9B, dengan τ(α) = β. (3) τ ditentukan unik oleh ι dan β karena setiap elemen F(α) polinomial dalam α atas F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk inklusi ℚ ↪ ℂ, x³ − 2 punya tiga akar berbeda, ∛2, ∛2⋅ω, ∛2⋅ω², sehingga ada 3 pembenaman ℚ(∛2) ↪ ℂ. Ke ℝ, hanya ada 1. Latihan: Hitung banyaknya pembenaman ℚ(√2, √3) ↪ ℝ yang mengawetkan ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Menggeneralisasi perluasan peta dari isomorfisme ke pembenaman ke medan lebih besar; pembuktian ketunggalan bila target akar ditentukan dijelaskan di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1E dan Bab 9B; mendasari Bab 9D–E, Bab 11A, dan Bab 13D. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jumlah pembenaman selalu [F(α) : F], tanpa memeriksa apakah E' memuat semua akar atau apakah akar (ιp) berbeda; hal ini gagal pada perluasan tak-terpisahkan di Bab 13D.</p>
</details>
<details>
<summary><h3>D. Ketunggalan perluasan bila citra akar ditetapkan</h3></summary>
<p><strong>Catatan:</strong> Inti: setiap elemen F(α) berbentuk ∑_{i=0}^{n−1} c_i αⁱ; menetapkan τ|_F = ι dan τ(α) = β menentukan τ di seluruh F(α).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dua pembenaman τ₁, τ₂: F(α) ↪ E' yang berimpit pada F dan α identik di seluruh F(α).</p>
<h4>Poin bahasan</h4>
<p>• menulis u = f(α), f ∈ F[x]; • menghitung τ₁(f(α)) = (ιf)(β) = τ₂(f(α)); • menyimpulkan kesamaan dari pembangkit F ∪ {α}</p>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip Ketunggalan pada Pembangkit: dua homomorfisme medan τ₁, τ₂: K → E' yang berimpit pada F dan himpunan pembangkit S, dengan K = F(S), berimpit di seluruh K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Misalkan τ₁|_F = τ₂|_F = ι dan τ₁(α) = τ₂(α) = β. (2) Tulis u ∈ F(α) sebagai ∑_{i=0}^{n−1} c_i αⁱ. (3) Maka τ₁(u) = ∑ ι(c_i)βⁱ = τ₂(u). (4) Umumnya, {x ∈ K : τ₁(x) = τ₂(x)} adalah submedan yang memuat F ∪ S, jadi sama dengan K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika τ: ℚ(√2) → ℂ mengirim √2 ke −√2, τ mengawetkan ℚ. Maka citra (3 + 5√2)/(7 − √2) terkunci menjadi (3 − 5√2)/(7 + √2). Latihan: Buktikan ekualizer {x ∈ E : τ₁(x) = τ₂(x)} submedan E untuk homomorfisme medan τ₁, τ₂: E → E'.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan klaim ketunggalan pada Teorema Perluasan Pembenaman; kasus gagalnya eksistensi bila medan target belum memuat akar dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1D, Bab 5B, dan Bab 9C; dipakai di Bab 11A–B dan Buku 21. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §49.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ada banyak pembenaman yang mengirim α ke β sama; lupa τ|_ℚ otomatis identitas pada medan prima, tetapi tidak mesti pada perluasan seperti ℚ(√2).</p>
</details>
<details>
<summary><h3>E. Kegagalan perluasan saat medan target tidak cukup besar</h3></summary>
<p><strong>Catatan:</strong> Inti: jika (ιp)(x) tak punya akar di E', tak ada pilihan β sehingga ι tak dapat diperluas ke F(α) → E'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosis kegagalan perluasan ι: F ↪ E' ke F(α) ↪ E' karena (ιp)(x) tidak punya akar di E'.</p>
<h4>Poin bahasan</h4>
<p>• memeriksa akar (ιp)(x) di E'; • membuktikan ketiadaan akar menghalangi perluasan; • memperbesar E' ke medan pemecah atau penutup aljabar</p>
<h4>Definisi &amp; notasi</h4>
<p>Pembenaman ι: F ↪ E' dapat diperluas ke F(α) ↪ E' jika dan hanya jika (ιp)(x) punya akar β ∈ E', dengan p = m_{α,F}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tentukan p(x) = m_{α,F}(x). (2) Petakan koefisiennya lewat ι guna mendapat (ιp)(x) ∈ E'[x]. (3) Uji akarnya di E'. (4) Jika tak ada, simpulkan tak ada perluasan, sebab τ(α) harus akar (ιp).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ℚ ↪ ℝ dan ℚ(i)/ℚ, x² + 1 tak punya akar di ℝ, sehingga tak ada pembenaman ℚ(i) ↪ ℝ. Contoh lain: ι: ℚ(√2) ↪ ℝ mengirim √2 ↦ −√2. Untuk α = ∜2 dan p(x) = x² − √2, (ιp)(x) = x² + √2 tak punya akar di ℝ; jadi ι tak dapat diperluas ke ℚ(∜2) ↪ ℝ, meskipun ℚ(∜2) ⊆ ℝ. Latihan: Dapatkah pembenaman ℚ(√2) ↪ ℚ(√2, i) yang mengirim √2 ↦ −√2 diperluas ke ℚ(∜2) ↪ ℚ(√2, i)?</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan syarat eksistensi akar di target E'; cara membangun medan target minimal yang memuat seluruh akar polinomial dibahas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9B–C; memotivasi Bab 10 (Medan Pemecah) dan Bab 15–16 (Penutup Aljabar). Rujukan: J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §49; S. Lang, Algebra Ed. 3 (2002), Bab V §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan F(α) ⊆ ℝ menjamin setiap σ: F ↪ ℝ dapat diperluas, padahal contoh ∜2 membantahnya; lupa memetakan koefisien p lewat ι sebelum mencari akar di E'.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Keberadaan medan pemecah</h2></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa setiap polinomial atas medan dasar punya medan pemecah berderajat hingga ≤ n! melalui penyisipan akar induktif dan minimalitas.</p>
<details>
<summary><h3>A. Menyematkan akar pertama lewat faktor taktereduksi</h3></summary>
<p><strong>Catatan:</strong> Inti: faktor taktereduksi q(x) berderajat ≥ 2 dari f(x) ∈ F[x] menghasilkan perluasan F₁ = F[x]/(q(x)) yang memuat akar baru; langkah dasar induksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mereduksi pencarian akar f(x) ∈ F[x] menjadi konstruksi perluasan sederhana F₁/F berderajat ≤ deg(f).</p>
<h4>Poin bahasan</h4>
<p>• memilih faktor taktereduksi q(x) dari f(x); • membangun F₁ = F[x]/(q(x)) jika deg(q) ≥ 2, atau F₁ = F jika deg(q) = 1; • α₁ = x + (q(x)) memenuhi (x − α₁) ∣ f(x) di F₁[x]</p>
<h4>Definisi &amp; notasi</h4>
<p>f(x) ∈ F[x] berderajat n ≥ 1 terpecah sempurna atas E ⊇ F jika f(x) = c(x − α₁)⋯(x − α_n) di E[x], dengan c ∈ F* dan α_i ∈ E, tak harus berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika semua faktor taktereduksi f berderajat 1, f terpecah di F. (2) Jika ada faktor q berderajat d ≥ 2, bentuk F₁ = F[x]/(q). (3) α₁ = x + (q) memenuhi q(α₁) = 0, sehingga f(α₁) = 0 dan [F₁ : F] = d ≤ deg(f).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x³ − 2 ∈ ℚ[x] taktereduksi, sehingga F₁ = ℚ[x]/(x³ − 2) ≅ ℚ(α₁) berderajat 3; di F₁[x], polinomial punya akar α₁. Untuk f(x) = (x² + 1)(x² − 2), memilih q(x) = x² + 1 memberi F₁ = ℚ(i), berderajat 2. Latihan: Tentukan [F₁ : 𝔽₂] jika f(x) = (x² + x + 1)(x³ + x + 1) dan dipilih faktor kuadratik.</p>
<h4>Batas Cakupan</h4>
<p>Membangun langkah awal penyisipan satu akar polinomial; penurunan derajat sisa polinomial untuk iterasi berikutnya dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5A–B dan Bab 6D; mendasari Bab 10B–D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua akar harus diperoleh dalam satu langkah kuosien; jika f tereduksi, pilih satu faktor taktereduksi q, bukan F[x]/(f), yang bukan medan.</p>
</details>
<details>
<summary><h3>B. Penurunan derajat sisa polinomial dalam induksi</h3></summary>
<p><strong>Catatan:</strong> Inti: mengeluarkan faktor linear (x − α₁) menurunkan derajat sisa menjadi n − 1, sehingga induksi berhenti paling banyak dalam n langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dengan induksi pada n = deg(f) adanya perluasan K/F tempat f terpecah sempurna.</p>
<h4>Poin bahasan</h4>
<p>• menulis f(x) = (x − α₁)g(x) di F₁[x], dengan deg(g) = n − 1; • menerapkan induksi pada g ∈ F₁[x]; • menyimpulkan f terpecah di K[x]</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika α₁ ∈ F₁ akar f, teorema faktor memberi f(x) = (x − α₁)g(x), dengan g ∈ F₁[x] berderajat n − 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Basis n = 1: f(x) = ax + b terpecah di F. (2) Anggap hasil berlaku untuk derajat n − 1. (3) Untuk deg(f) = n ≥ 2, ambil F₁/F yang memuat akar α₁ (Bab 10A), sehingga f = (x − α₁)g dan deg(g) = n − 1. (4) Induksi memberi K/F₁ tempat g = c∏_{i=2}^n (x − α_i). (5) Maka f = c∏_{i=1}^n (x − α_i) di K[x].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk f(x) = x³ − 2 ∈ ℚ[x], α₁ = ∛2 ∈ F₁ = ℚ(∛2). Pembagian memberi x³ − 2 = (x − α₁)(x² + α₁x + α₁²). Sisa g punya diskriminan −3α₁² &lt; 0 di ℝ, sehingga taktereduksi di F₁[x]. Bentuk K = F₁[x]/(g), berderajat 2 atas F₁; di K, g terpecah menjadi (x − α₂)(x − α₃). Latihan: Bagi f(x) = x³ + x + 1 dengan (x − θ) di 𝔽₂(θ)[x], dengan θ³ + θ + 1 = 0, lalu periksa apakah sisa kuadratik terfaktor.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan eksistensi perluasan tempat f terpecah sempurna lewat induksi derajat; pemangkasan menjadi medan terkecil (medan pemecah) dibahas di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10A; mendasari Bab 10C–E dan Bab 11A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap g selalu taktereduksi; misalnya untuk x³ + x + 1 di 𝔽₂(θ), semua akar θ, θ², θ² + θ sudah di F₁ sehingga g langsung terpecah. Kesalahan lain: lupa mengganti medan dasar menjadi F₁ saat menerapkan induksi.</p>
</details>
<details>
<summary><h3>C. Minimalitas medan pemecah</h3></summary>
<p><strong>Catatan:</strong> Inti: jika f terpecah di K, E = F(α₁, …, α_n) adalah submedan minimal yang memecah f; definisi kanonik medan pemecah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan medan pemecah melalui dua syarat ekuivalen dan membedakannya dari perluasan lain yang memecah f.</p>
<h4>Poin bahasan</h4>
<p>• f terpecah sempurna di E[x]; • E = F(α₁, …, α_n); • tak ada submedan sejati M dengan F ⊆ M ⊊ E yang memecah f.</p>
<h4>Definisi &amp; notasi</h4>
<p>E/F disebut medan pemecah f(x) ∈ F[x] jika f(x) = c∏_{i=1}^n (x − α_i) di E[x] dan E = F(α₁, …, α_n). E minimal di antara perluasan yang memecah f.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Cari K/F tempat f terpecah. (2) Ambil semua akarnya α₁, …, α_n. (3) Bentuk E = F(α₁, …, α_n) ⊆ K. (4) f terpecah di E; jika F ⊆ M ⊆ E juga memecah f, semua α_i ∈ M, sehingga E ⊆ M dan M = E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℂ memecah x² + 1 ∈ ℚ[x], tetapi bukan medan pemecahnya atas ℚ karena medan pemecahnya ℚ(i), berderajat 2. Atas ℝ, medan pemecahnya ℝ(i) = ℂ. Latihan: Tentukan medan pemecah (x² − 2)(x² − 3) atas ℚ, ℚ(√2), dan ℝ.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan definisi minimal medan pemecah; batas atas derajatnya [E : F] ≤ n! dibuktikan di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1D dan Bab 10B; mendasari Bab 10D–E dan Bab 11. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §50.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap perluasan apa pun yang memuat semua akar, seperti ℂ atas ℚ, sebagai medan pemecah; lupa memasukkan semua akar di luar F(α₁), misalnya menganggap ℚ(∛2) memecah x³ − 2 atas ℚ.</p>
</details>
<details>
<summary><h3>D. Batas atas derajat medan pemecah hingga n!</h3></summary>
<p><strong>Catatan:</strong> Inti: faktor taktereduksi pada langkah ke-k berderajat ≤ n − k + 1; hukum menara memberi [E : F] ≤ n! dan menjamin keberhinggaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap medan pemecah E bagi f(x) ∈ F[x], deg(f) = n ≥ 1, berderajat hingga dengan [E : F] ≤ n!.</p>
<h4>Poin bahasan</h4>
<p>• [F_k : F_{k−1}] ≤ n − k + 1; • hukum menara memberi [E : F] ≤ n(n − 1)⋯1 = n!; • batas dapat lebih kecil, misalnya jika f terfaktor atau siklik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk medan pemecah E dari f berderajat n ≥ 1, [E : F] ≤ n!. Jika f taktereduksi, n ∣ [E : F] dan [E : F] ∣ n!, meski strukturnya dapat memberi derajat lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Induksi pada n; untuk n = 1, [E : F] = 1. (2) Ambil akar α₁; [F(α₁) : F] ≤ n. (3) Sisa g(x) = f(x)/(x − α₁) berderajat n − 1. (4) E menjadi medan pemecah g atas F(α₁), berderajat ≤ (n − 1)! menurut induksi. (5) Hukum menara memberi [E : F] ≤ (n − 1)!⋅n = n!.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk x⁴ − 2 ∈ ℚ[x], n! = 24. Setelah menambah ∜2, sisa akar memerlukan i; [E : ℚ(∜2)] = 2, sehingga [E : ℚ] = 8 &lt; 24. Sebaliknya medan pemecah x³ − 2 berderajat 6 = 3!. Latihan: Hitung derajat medan pemecah x⁴ − 1 dan x⁴ + 1 atas ℚ, lalu bandingkan dengan 4! = 24.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan keberhinggaan dan batas faktorial derajat medan pemecah; contoh perhitungan kubik berderajat 6 dan 3 dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7C dan Bab 10B–C; dipakai di Bab 10E dan Bab 17B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [E : F] selalu n! untuk polinomial taktereduksi berderajat n; mengabaikan relasi antar-akar, seperti −α, iα, atau ζ_n^k, yang dapat menurunkan derajat.</p>
</details>
<details>
<summary><h3>E. Contoh lengkap medan pemecah kubik</h3></summary>
<p><strong>Catatan:</strong> Inti: kubik taktereduksi atas ℚ dapat punya medan pemecah berderajat 6 (x³ − 2) atau 3 (x³ − 3x − 1, diskriminan kuadrat); studi kasus pembanding.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung medan pemecah dan derajatnya untuk kubik taktereduksi dengan derajat 6 (S₃) maupun 3 (A₃).</p>
<h4>Poin bahasan</h4>
<p>• ℚ(∛2, ω) memecah x³ − 2 dan berderajat 6; • x³ − 3x − 1 punya medan pemecah berderajat 3; • diskriminan membedakan kedua kasus.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kubik monik f(x) = x³ + px + q atas medan F dengan char(F) ≠ 2, 3, diskriminan Δ = −4p³ − 27q². Akar-akarnya memenuhi √Δ = (α₁ − α₂)(α₁ − α₃)(α₂ − α₃) ∈ E.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji ketaktereduksian dan tambahkan akar α₁, sehingga [F(α₁) : F] = 3. (2) Bagi f dengan (x − α₁), menghasilkan kuadratik g. (3) Periksa apakah Δ ∈ F². (4) Jika Δ ∉ F², [E : F] = 6; jika Δ ∈ F², akar lain di F(α₁) dan [E : F] = 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: (1) Untuk x³ − 2, Δ = −108 = −3⋅6² dan √Δ = 6i√3 ∉ ℚ(∛2) ⊆ ℝ. Medan pemecahnya ℚ(∛2, i√3) = ℚ(∛2, ω), berderajat 6. (2) x³ − 3x − 1 taktereduksi karena f(±1) ≠ 0; Δ = 81 = 9². Akar lainnya 2 − α₁² dan α₁² − α₁ − 2 di ℚ(α₁), jadi [E : ℚ] = 3. Latihan: Tentukan derajat medan pemecah x³ − x − 1 atas ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Menyelesaikan konstruksi konkret medan pemecah kubik atas ℚ; teori umum diskriminan dan grup Galois S₃ vs A₃ dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7C dan Bab 10C–D; menjadi jangkar contoh untuk Bab 17C dan Buku 21. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap kubik taktereduksi atas ℚ berderajat pemecah 6; x³ − 3x − 1 menjadi contoh tandingan. Mengira Δ &gt; 0 cukup guna mendapat derajat 3, padahal syaratnya Δ ∈ F²; misalnya diskriminan x³ − x − 1 adalah −23, sedangkan x³ − 4x − 1 adalah 229, bukan kuadrat.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Keunikan medan pemecah</h2></summary>
<p><strong>Catatan:</strong> Membuktikan ketunggalan medan pemecah hingga isomorfisme, surjektivitas peta akhir, serta perilaku akar berulang dan ketidakkanonikan isomorfisme.</p>
<details>
<summary><h3>A. Induksi pada akar tersisa untuk memperluas isomorfisme</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk σ: F ≅ F', pilih akar α₁ dari faktor taktereduksi p ∣ f dan petakan ke akar β₁ dari σp di E'; langkah induksi ini membuktikan keunikan medan pemecah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperluas σ: F ≅ F' menjadi isomorfisme E ≅ E' antara medan pemecah, dengan induksi pada [E : F] atau jumlah akar di luar medan dasar.</p>
<h4>Poin bahasan</h4>
<p>• pilih faktor taktereduksi p ∣ f dengan deg(p) ≥ 2; • perluas σ menjadi τ₁: F(α₁) ≅ F'(β₁) menurut Bab 9B; • terapkan induksi karena [E : F(α₁)] &lt; [E : F].</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Keunikan Medan Pemecah (Versi Relatif): jika σ: F ≅ F', E memecah f ∈ F[x] dan E' memecah σf ∈ F'[x], ada φ: E ≅ E' dengan φ|_F = σ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Induksi pada n = [E : F]; jika n = 1, gunakan φ = σ. (2) Jika n &gt; 1, pilih faktor taktereduksi p ∣ f berderajat ≥ 2 dan akar α₁ ∈ E. (3) Karena E' memecah σf, pilih akar β₁ dari σp di E'. (4) Perluas σ menjadi τ₁: F(α₁) ≅ F'(β₁) menurut Bab 9B. (5) E memecah f atas F(α₁), sedangkan E' memecah σf atas F'(β₁); induksi memberi φ: E ≅ E' yang memperluas τ₁, maka juga σ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk x³ − 2 atas ℚ, mulai dengan σ = id_ℚ. Kirim ∛2 ∈ E₁ ke akar β₁ ∈ E₂, sehingga ℚ(∛2) ≅ ℚ(β₁); lanjutkan dengan akar-akar sisa guna mendapat φ: E₁ ≅ E₂. Latihan: Buktikan bahwa dua medan pemecah f(x) ∈ F[x] selalu F-isomorfik.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan eksistensi perpanjangan isomorfisme antar-medan pemecah; verifikasi mengapa peta akhir wajib surjektif ke E' dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9B, Bab 10C, dan Bab 10D; disempurnakan oleh Bab 11B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §50.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperbarui medan dasar menjadi F(α₁) dan F'(β₁); lupa memastikan E tetap medan pemecah f atas F(α₁).</p>
</details>
<details>
<summary><h3>B. Surjektivitas peta akhir ke medan pemecah kedua</h3></summary>
<p><strong>Catatan:</strong> Inti: pembenaman φ: E ↪ E' mengirim akar f ke seluruh akar σf; minimalitas E' memaksa φ(E) = E' dan menutup bukti isomorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan pembenaman φ: E ↪ E' yang memperluas σ: F ≅ F' ke medan pemecah σf bersifat surjektif.</p>
<h4>Poin bahasan</h4>
<p>• φ mengirim f(x) = c∏(x − α_i) ke σf(x) = σ(c)∏(x − φ(α_i)); • semua akar σf di φ(E); • E' = F'(akar-akar σf) memaksa φ(E) = E'.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pembenaman φ: E ↪ E' yang memperluas σ: F ≅ F', φ(E) adalah submedan E' yang memuat F' = σ(F) dan citra semua elemen E.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis f(x) = c∏_{i=1}^n (x − α_i) di E[x]. (2) Terapkan φ: (φf)(x) = σ(c)∏_{i=1}^n (x − φ(α_i)) ∈ φ(E)[x]. (3) Karena φ|_F = σ, φf = σf. (4) Jadi semua akar σf di φ(E). (5) E' dibangkitkan oleh akar σf atas F' = φ(F), sehingga E' ⊆ φ(E) ⊆ E' dan φ surjektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: E₁ = ℚ(√2, √3) memecah (x² − 2)(x² − 3). Pembenaman φ: E₁ ↪ E₂ atas ℚ mengirim ±√2 dan ±√3 ke akar-akar yang bersesuaian; citranya memuat keempat akar, jadi φ(E₁) = E₂. Latihan: Buktikan pembenaman φ: E → E atas F surjektif jika [E : F] &lt; ∞, dengan argumen ruang vektor.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan bukti surjektivitas pada keunikan medan pemecah; penyesuaian saat polinomial punya akar berulang dibahas di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9A, Bab 10C, dan Bab 11A; dipakai di Bab 11C–D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pembenaman antara medan isomorfik selalu surjektif; pada derajat tak hingga, F(x) ↪ F(x), x ↦ x², injektif tetapi tidak surjektif. Lupa bahwa koefisien f di F sehingga φf = σf.</p>
</details>
<details>
<summary><h3>C. Dampak akar berulang pada penghitungan isomorfisme</h3></summary>
<p><strong>Catatan:</strong> Inti: jumlah perluasan σ: F ≅ F' ditentukan akar berbeda, bukan multiplisitas; akar berulang mengurangi jumlah pembenaman dan menghubungkan pembahasan ke keterpisahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bahwa keunikan medan pemecah tetap berlaku saat f berakar berulang, tetapi jumlah isomorfismenya dapat lebih kecil dari [E : F].</p>
<h4>Poin bahasan</h4>
<p>• akar berulang tidak mengganggu bukti Bab 11A–B; • jumlah perluasan φ ditentukan akar berbeda; • bandingkan (x² − 2)² atas ℚ dan polinomial tak-terpisahkan dalam char p.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multiplisitas α dalam f adalah m terbesar sehingga (x − α)^m ∣ f di E[x]. Pilihan pemetaan akar dihitung dari akar berbeda, bukan multiplisitasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Untuk membuktikan satu isomorfisme E ≅ E', pilih faktor taktereduksi berderajat ≥ 2 tanpa memedulikan multiplisitas, atau gunakan bagian bebas kuadrat. (2) Untuk menghitung isomorfisme, hitung akar berbeda m_{α,F} di E' yang dapat menjadi citra α.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: (1) f = (x² − 2)² atas ℚ punya medan pemecah ℚ(√2), berderajat 2, dengan dua automorfisme: √2 ↦ ±√2. (2) Untuk xᵖ − t ∈ 𝔽_p(t)[x], E = 𝔽_p(t^{1/p}) dan f(x) = (x − t^{1/p})ᵖ. Hanya ada satu akar berbeda dan satu automorfisme, identitas, meski [E : F] = p. Latihan: Tentukan medan pemecah dan jumlah ℚ-automorfisme (x³ − 2)²(x² − 2)³.</p>
<h4>Batas Cakupan</h4>
<p>Memisahkan keunikan struktur (isomorfik) dari jumlah isomorfisme; teori lengkap akar berulang dan turunan formal dibahas di Bab 12–13.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9C dan Bab 11A–B; menjembatani Bab 12 dan Bab 13D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira akar berulang menggagalkan keunikan medan pemecah; menganggap jumlah F-isomorfisme E ≅ E' selalu sama dengan [E : F] semua medan dan polinomial.</p>
</details>
<details>
<summary><h3>D. Ketidakkanonikan isomorfisme antar-medan pemecah</h3></summary>
<p><strong>Catatan:</strong> Inti: medan pemecah unik hingga isomorfisme, bukan melalui satu isomorfisme kanonik; pilihan akar pertama dapat beragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa dua medan pemecah umumnya punya lebih dari satu isomorfisme sehingga pilihannya tidak kanonik.</p>
<h4>Poin bahasan</h4>
<p>• bedakan “tunggal hingga isomorfisme” dari “tunggal secara kanonik”; • hitung F-isomorfisme antarsalinan medan pemecah; • kaitkan dengan Aut_F(E).</p>
<h4>Definisi &amp; notasi</h4>
<p>Unik hingga F-isomorfisme berarti ada setidaknya satu φ: E₁ ≅ E₂. Isomorfisme kanonik hanya punya satu pilihan alami, tanpa bergantung pada pemilihan akar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Bangun φ₁, φ₂: E₁ → E₂ dengan α₁ dikirim ke akar berbeda β₁ ≠ β₂ dari p. (2) Maka φ₂⁻¹ ∘ φ₁ adalah F-automorfisme tak-trivial E₁. (3) Jadi pemetaan kanonik tunggal tidak ada, kecuali, misalnya, [E : F] = 1 atau hanya ada satu automorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℝ[x]/(x² + 1) dan ℂ sebagai medan pemecah x² + 1 atas ℝ punya dua ℝ-isomorfisme: [x] ↦ i atau [x] ↦ −i. Untuk x³ − 2 atas ℚ ada 6 isomorfisme. Latihan: Temukan seluruh 4 isomorfisme ℚ(√2, √3) ke dirinya yang mengawetkan ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Meluruskan arti 'keunikan' medan pemecah agar tidak disalahpahami sebagai ketunggalan peta; studi grup automorfisme Aut_F(E) dibahas penuh di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1E, Bab 9C, dan Bab 11A–C; mengantar ke Bab 16C dan Buku 21. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.6; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap medan pemecah unik berarti hanya ada satu isomorfisme; menulis x̄ = +i secara mutlak tanpa menetapkan konvensi.</p>
</details>
<details>
<summary><h3>E. Transportasi polinomial tereduksi lewat isomorfisme</h3></summary>
<p><strong>Catatan:</strong> Inti: jika f = p₁^{e₁}⋯p_k^{e_k}, σ mengirimnya menjadi σf = (σp₁)^{e₁}⋯(σp_k)^{e_k}; teorema keunikan juga berlaku untuk polinomial tereduksi dan keluarga berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan teorema keunikan medan pemecah pada polinomial tereduksi dan keluarga berhingga polinomial melalui transportasi faktorisasi oleh σ.</p>
<h4>Poin bahasan</h4>
<p>• angkut faktorisasi f = p₁⋯p_r menjadi σf = (σp₁)⋯(σp_r); • medan pemecah f sama dengan medan pemecah faktor-faktornya; • perluas ke keluarga {f₁, …, f_m}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan pemecah keluarga berhingga S = {f₁, …, f_m} ⊆ F[x] adalah medan pemecah F_prod(x) = ∏_{j=1}^m f_j(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ganti f tereduksi dengan hasil kali faktor taktereduksi berbeda f_red = p₁⋯p_r; akar-akarnya tetap sama. (2) Isomorfisme σ: F ≅ F' mengirim setiap p_i ke σp_i yang taktereduksi. (3) Terapkan induksi Bab 11A pada faktor berderajat ≥ 2 sampai semuanya linear. (4) Untuk keluarga, kalikan semua f_j dan gunakan hasil yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Medan pemecah bersama {x² − 2, x² − 3, x² − 6} atas ℚ sama dengan medan pemecah hasil kalinya, dan juga dengan medan pemecah (x² − 2)(x² − 3), yaitu ℚ(√2, √3). Jika σ: ℚ(√2) → ℚ(√2) mengirim √2 ↦ −√2, medan pemecah (x² − √2)(x² − 3) dipetakan isomorfik ke medan pemecah (x² + √2)(x² − 3). Latihan: Buktikan medan pemecah keluarga {f₁, …, f_m} sama dengan kompositum E₁E₂⋯E_m di suatu penutup aljabar.</p>
<h4>Batas Cakupan</h4>
<p>Menutup pembahasan medan pemecah hingga dengan mencakup polinomial tereduksi dan himpunan berhingga polinomial; kasus tak hingga menuju penutup aljabar di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 11A–C; dipakai di Bab 17D dan Bab 18C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira teorema keunikan hanya berlaku untuk polinomial taktereduksi; mengulang faktor yang terpecah atau tidak membuang multiplisitas saat menghitung efisiensi.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Keterpisahan dan turunan formal</h2></summary>
<p><strong>Catatan:</strong> Menggunakan turunan formal dan algoritma Euclid untuk menguji akar berulang, membuktikan keterpisahan di karakteristik 0, dan memformulasikan keterpisahan relatif.</p>
<details>
<summary><h3>A. Kriteria akar berulang melalui turunan formal</h3></summary>
<p><strong>Catatan:</strong> Aturan Leibniz pada f(x) = (x − α)²h(x) memberi f(α) = f'(α) = 0 secara aljabar, tanpa limit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan turunan formal f'(x) atas medan F dan membuktikan α akar berulang jika dan hanya jika f(α) = f'(α) = 0.</p>
<h4>Poin bahasan</h4>
<p>• Definisi D(∑ a_i xⁱ) = ∑_{i≥1} i⋅a_i x^{i−1} di F[x]; • linearitas dan aturan hasil kali (fg)' = f'g + fg'; • α akar berulang f ⇔ f(α) = f'(α) = 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = ∑_{i=0}^n a_i xⁱ ∈ F[x], f'(x) = ∑_{i=1}^n (i⋅a_i)x^{i−1}; i⋅a_i berarti penjumlahan a_i sebanyak i kali di F. α di medan pemecah E adalah akar berulang jika (x − α)² ∣ f(x) di E[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena α akar, tulis f(x) = (x − α)q(x) di E[x]. (2) Turunkan: f'(x) = q(x) + (x − α)q'(x). (3) Evaluasi di α: f'(α) = q(α). (4) Jadi f'(α) = 0 ⇔ q(α) = 0 ⇔ (x − α) ∣ q(x) ⇔ (x − α)² ∣ f(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di 𝔽₂, f(x) = x⁴ + x² + 1 = (x² + x + 1)² dan f'(x) = 4x³ + 2x = 0 karena 4 ≡ 2 ≡ 0 mod 2. Maka setiap akar f di 𝔽₄ berulang dengan multiplisitas 2. Sebaliknya g(x) = x³ + x + 1 punya g'(x) = x² + 1 = (x + 1)², tetapi g(1) = 1 ≠ 0; jadi g tak punya akar berulang. Latihan: Buktikan (fg)' = f'g + fg' untuk monom cx^m dan dx^n, lalu perluas dengan linearitas.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan alat aljabar turunan formal untuk mendeteksi akar berulang pada karakteristik apa pun; cara mengujinya tanpa mencari akar dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1C dan Bab 10C; mendasari Bab 12B–E dan Bab 13. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; S. Lang, Algebra Ed. 3 (2002), Bab V §4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan limit kalkulus, yang tak ada di medan berhingga atau p-adik; lupa mereduksi i⋅a_i modulo karakteristik p.</p>
</details>
<details>
<summary><h3>B. Uji akar berulang dengan FPB turunan</h3></summary>
<p><strong>Catatan:</strong> α akar bersama f dan f' di E jika dan hanya jika deg(gcd(f, f')) ≥ 1 di F[x]. Algoritma Euclid mendeteksinya tanpa mencari akar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji akar berulang f(x) ∈ F[x] dengan menghitung gcd(f, f') langsung di F[x].</p>
<h4>Poin bahasan</h4>
<p>• gcd(f, f') tetap saat medan diperluas; • f punya akar berulang di E ⇔ deg(gcd(f, f')) ≥ 1; • menghitung FPB dengan algoritma Euclid.</p>
<h4>Definisi &amp; notasi</h4>
<p>f(x) ∈ F[x] terpisahkan jika semua akar di medan pemecah E berbeda, atau ekuivalen dengan gcd(f, f') = 1 di F[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung f'(x) di F[x]. (2) Jalankan algoritma Euclid di F[x]; gcd tidak berubah di E[x], sehingga gcd_{F[x]}(f, f') = gcd_{E[x]}(f, f'). (3) Jika gcd = 1, f tak punya akar berulang. (4) Jika d = gcd(f, f') berderajat ≥ 1, setiap akar d di E adalah akar berulang f.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk f(x) = x⁴ + 4x² + 4 = (x² + 2)² ∈ ℚ[x], f'(x) = 4x(x² + 2). Pembagian: x⁴ + 4x² + 4 = x(x³ + 2x) + (2x² + 4), lalu x³ + 2x = (½x)(2x² + 4) + 0. Maka gcd(f, f') = x² + 2, berderajat 2; akar f berulang (±i√2). Latihan: Gunakan Euclid pada f(x) = x⁵ − x − 1 ∈ 𝔽₅[x] dan f' untuk menguji keterpisahannya.</p>
<h4>Batas Cakupan</h4>
<p>Memberikan prosedur algoritmik di F[x] untuk mendeteksi akar berulang; konsekuensi khusus untuk polinomial taktereduksi di char 0 dan char p dibahas di subbab C–D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 6C dan Bab 12A; dipakai di Bab 12C–D dan Bab 13A–C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §51.</p>
<h4>Kesalahan umum</h4>
<p>Mengira gcd(f, f') berubah saat dihitung di E; lupa bahwa untuk f taktereduksi, gcd(f, f') = 1 jika f' ≠ 0, dan = f jika f' = 0.</p>
</details>
<details>
<summary><h3>C. Polinomial taktereduksi berkarakteristik nol selalu terpisahkan</h3></summary>
<p><strong>Catatan:</strong> Jika p(x) taktereduksi berderajat n ≥ 1 dan char(F) = 0, maka p' ≠ 0 dan deg(p') = n − 1 &lt; n, sehingga gcd(p, p') = 1. Ini menjamin keterpisahan di ℚ, ℝ, dan ℂ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap polinomial taktereduksi atas medan berkarakteristik 0 terpisahkan.</p>
<h4>Poin bahasan</h4>
<p>• p taktereduksi ⇒ gcd(p, p') hanya 1 atau p; • p' ≠ 0 karena n⋅a_n ≠ 0; • deg(p') &lt; deg(p), sehingga gcd(p, p') = 1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan F berkarakteristik nol (memuat ℚ) memenuhi n⋅1_F ≠ 0 tiap bilangan bulat n ≥ 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil p(x) ∈ F[x] taktereduksi berderajat n ≥ 1 dengan koefisien utama a_n ≠ 0. (2) Suku tertinggi p' ialah n⋅a_n x^{n−1}; karena char(F) = 0, p' ≠ 0 dan deg(p') = n − 1 &lt; deg(p). (3) Pembagi p hanya unit atau asosiat p. (4) Karena p ∤ p', gcd(p, p') = 1; semua akar p di medan pemecah berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: p(x) = x⁵ − 4x + 2 ∈ ℚ[x] taktereduksi menurut Eisenstein untuk 2. Tanpa menghitung akarnya di ℂ, p'(x) = 5x⁴ − 4 ≠ 0 dan deg(p') = 4 &lt; 5, sehingga gcd(p, p') = 1 dan kelima akar berbeda. Latihan: Jelaskan mengapa polinomial tereduksi (x² − 2)² di ℚ[x] tetap bisa berakar berulang.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan keterpisahan otomatis untuk polinomial taktereduksi di karakteristik 0; mekanisme kegagalan pada karakteristik p dibahas di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1C, Bab 4B, dan Bab 12B; kontras dengan Bab 12D dan Bab 14B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua polinomial di ℚ[x], termasuk yang tereduksi, bebas akar berulang; menghilangkan syarat “taktereduksi” dan “char(F) = 0”.</p>
</details>
<details>
<summary><h3>D. Turunan formal nol pada karakteristik p</h3></summary>
<p><strong>Catatan:</strong> Di char(F) = p, polinomial taktereduksi tak-terpisahkan jika dan hanya jika f'(x) = 0; semua suku tak-nolnya berpangkat kelipatan p, sehingga f(x) = g(xᵖ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa pada karakteristik p &gt; 0, polinomial taktereduksi f(x) tak-terpisahkan jika dan hanya jika f(x) = g(xᵖ) untuk suatu g ∈ F[x].</p>
<h4>Poin bahasan</h4>
<p>• f taktereduksi tak-terpisahkan ⇔ f' = 0; • f' = 0 ⇔ p ∣ i bila a_i ≠ 0; • menulis f(x) = ∑ b_k x^{kp} = g(xᵖ) dan membuktikan arah sebaliknya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Di medan berkarakteristik p &gt; 0, f(x) = ∑ a_i xⁱ memenuhi f'(x) = 0 jika dan hanya jika a_i = 0 untuk indeks i yang tidak habis dibagi p; yakni f(x) ∈ F[xᵖ].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika f taktereduksi, gcd(f, f') = f ⇔ f ∣ f' ⇔ f' = 0, sebab deg(f') &lt; deg(f). (2) Koefisien x^{i−1} pada f' ialah (i mod p)⋅a_i. (3) Jika a_i ≠ 0, p ∣ i, jadi i = kp. (4) Maka f(x) = ∑_{k=0}^m a_{kp}(xᵖ)^k = g(xᵖ), dengan g(y) = ∑ a_{kp}y^k ∈ F[y]. (5) Sebaliknya f(x) = g(xᵖ) dengan deg(g) ≥ 1 memberi f'(x) = p⋅x^{p−1}g'(xᵖ) = 0, sehingga akarnya berulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di F = 𝔽₃(t), f(x) = x⁶ + tx³ + 2t² punya f'(x) = 6x⁵ + 3tx² = 0. Tulis f(x) = g(x³) dengan g(y) = y² + ty + 2t²; diskriminan g adalah Δ = t² − 8t² ≡ 2t² (mod 3), dan karena 2 bukan kuadrat di 𝔽₃, g taktereduksi di 𝔽₃(t)[y]. Latihan: Buktikan bahwa jika f(x) = g(xᵖ) di 𝔽_p[x], maka f tereduksi karena Frobenius surjektif: tulis a_{kp} = c_kᵖ sehingga g(xᵖ) = (∑ c_k x^k)ᵖ.</p>
<h4>Batas Cakupan</h4>
<p>Mengungkapkan bentuk eksak polinomial tak-terpisahkan pada karakteristik p; konstruksi eksplisit perluasan tak-terpisahkan atas 𝔽_p(t) dibahas penuh di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1C dan Bab 12B–C; mendasari Bab 13 dan Bab 14B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; S. Lang, Algebra Ed. 3 (2002), Bab V §6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira f' = 0 mustahil untuk polinomial non-konstan; menganggap xᵖ − a di 𝔽_p[x] taktereduksi dan tak-terpisahkan, padahal aᵖ = a sehingga xᵖ − a = (x − a)ᵖ tereduksi.</p>
</details>
<details>
<summary><h3>E. Keterpisahan relatif pada menara perluasan</h3></summary>
<p><strong>Catatan:</strong> Jika α terpisahkan atas F dan F ⊆ K ⊆ E, maka m_{α,K} ∣ m_{α,F}, sehingga m_{α,K} terpisahkan. Arah sebaliknya gagal bila K/F tak-terpisahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan perluasan aljabar terpisahkan E/F dan membuktikan sifat terpisahkan bertahan saat medan dasar diperbesar ke medan antara K.</p>
<h4>Poin bahasan</h4>
<p>• Elemen terpisahkan jika m_{α,F} terpisahkan; definisi perluasan terpisahkan; • α terpisahkan atas F ⇒ atas K bila F ⊆ K ⊆ E; • contoh α terpisahkan atas K tetapi tidak atas F.</p>
<h4>Definisi &amp; notasi</h4>
<p>Elemen aljabar α ∈ E terpisahkan atas F jika polinomial minimal m_{α,F}(x) ∈ F[x] tidak punya akar berulang. E/F terpisahkan jika setiap α ∈ E terpisahkan atas F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Misalkan F ⊆ K ⊆ E dan α terpisahkan atas F. (2) m_{α,K}(x) ∣ m_{α,F}(x) di K[x]. (3) Karena semua akar m_{α,F} berbeda, faktornya m_{α,K} juga tak punya akar berulang. (4) Jadi α terpisahkan atas K. (5) Sebaliknya untuk K = F(t^{1/p}) atas F = 𝔽_p(t), α = t^{1/p} terpisahkan atas K (polinomial minimal x − t^{1/p}), tetapi tak-terpisahkan atas F (xᵖ − t).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam F = 𝔽₂(t) ⊆ K = 𝔽₂(√t) ⊆ E = 𝔽₂(∜t), α = √t punya polinomial minimal x² − t = (x − √t)² atas F, sehingga tak-terpisahkan. Atas K, polinomial minimalnya x − √t dan terpisahkan. β = √t + u, dengan u akar x² + x + 1 ∈ 𝔽₂[x], tetap tak-terpisahkan atas F karena β² = t + u², meski x² + x + 1 terpisahkan. Latihan: Buktikan bahwa L/E dan E/F terpisahkan memaksa L/F terpisahkan; ini melengkapi hukum penghitungan pembenaman.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan konsep keterpisahan relatif pada menara; contoh konkret kegagalan keterpisahan dan konsekuensinya pada jumlah pembenaman dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4E dan Bab 12C–D; mendasari Bab 13E, Bab 14A, dan teori Galois di Buku 21. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §51.</p>
<h4>Kesalahan umum</h4>
<p>Mengira α yang tak-terpisahkan atas F tetap tak-terpisahkan atas setiap K ⊇ F; lupa bahwa perluasan terpisahkan mensyaratkan setiap elemen E terpisahkan atas F, bukan sekadar pembangkitnya.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Perluasan tak-terpisahkan konkret</h2></summary>
<p><strong>Catatan:</strong> Mengonstruksi dan menganalisis prototipe perluasan tak-terpisahkan 𝔽_p(t^{1/p})/𝔽_p(t), keruntuhan akar berulang, kegagalan jumlah pembenaman, dan menara berderajat p^n.</p>
<details>
<summary><h3>A. Parameter t yang bukan pangkat ke-p di 𝔽_p(t)</h3></summary>
<p><strong>Catatan:</strong> Di medan fungsi rasional F = 𝔽_p(t), perbandingan derajat pembilang dan penyebut menunjukkan tak ada r(t) ∈ F dengan r(t)ᵖ = t; ini menyediakan koefisien tak-sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan t ∈ 𝔽_p(t) tak punya akar pangkat ke-p di medan itu, sehingga 𝔽_p(t) konkret tak-sempurna.</p>
<h4>Poin bahasan</h4>
<p>• Tulis r(t) = u(t)/v(t), u, v ∈ 𝔽_p[t] tak-nol; • gunakan u(t)ᵖ = t⋅v(t)ᵖ; • bandingkan derajat: p⋅deg(u) = 1 + p⋅deg(v), kontradiksi modulo p.</p>
<h4>Definisi &amp; notasi</h4>
<p>F = 𝔽_p(t) terdiri atas pecahan u(t)/v(t), dengan u, v ∈ 𝔽_p[t] dan v ≠ 0. Peta Frobenius Φ: F → F diberikan oleh Φ(x) = xᵖ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Andaikan (u(t)/v(t))ᵖ = t. (2) Kalikan silang: u(t)ᵖ = t⋅v(t)ᵖ. (3) Karena u, v ≠ 0, derajat kedua sisi ialah p⋅deg_t(u) dan 1 + p⋅deg_t(v). (4) Modulo p diperoleh 0 ≡ 1, mustahil untuk p ≥ 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di 𝔽₂(t), andaikan (u/v)² = t, misalnya u = t + 1 dan v = t. Maka u² = t² + 1 berderajat 2, sedangkan tv² = t³ berderajat 3; persamaan mustahil. Jadi t bukan kuadrat di 𝔽₂(t). Latihan: Buktikan t + 1 dan t³ + t juga bukan pangkat ke-p di 𝔽_p(t).</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan ketidakadaan akar pangkat ke-p bagi t di 𝔽_p(t); pembuktian ketaktereduksian xᵖ − t atas 𝔽_p(t) dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1C dan Bab 3B; mendasari Bab 13B–E dan Bab 14B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; S. Lang, Algebra Ed. 3 (2002), Bab V §6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa 𝔽_p(t) medan fungsi rasional tak-hingga, bukan medan hingga 𝔽_p; mencoba memakai faktor prima bilangan bulat, bukan derajat polinomial dalam t.</p>
</details>
<details>
<summary><h3>B. Ketaktereduksian polinomial xᵖ − t atas 𝔽_p(t)</h3></summary>
<p><strong>Catatan:</strong> Untuk α = t^{1/p}, xᵖ − t = (x − α)ᵖ. Faktor monik berderajat k, 1 ≤ k &lt; p, akan memberi α^k ∈ F; identitas Bézout lalu memaksa α ∈ F, bertentangan dengan subbab A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan xᵖ − t taktereduksi di 𝔽_p(t)[x] melalui argumen faktor di medan pemecah atau kriteria Eisenstein.</p>
<h4>Poin bahasan</h4>
<p>• xᵖ − t = (x − α)ᵖ di medan pemecah E; • faktor monik berderajat 1 ≤ k &lt; p memaksa α^k ∈ F; • gcd(k, p) = 1 dan αᵖ = t ∈ F memberi kontradiksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk F = 𝔽_p(t) dan α akar xᵖ − t di E, berlaku (x − α)ᵖ = xᵖ − αᵖ = xᵖ − t karena C(p, j) habis dibagi p untuk 0 &lt; j &lt; p.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Metode faktor dan Bézout: (1) Andaikan xᵖ − t = gh di F[x], dengan g monik berderajat 1 ≤ k &lt; p. (2) Di E[x], g(x) = (x − α)^k. (3) Suku konstannya (−α)^k ∈ F, jadi α^k ∈ F. (4) Karena gcd(k, p) = 1, ada u, v ∈ ℤ dengan uk + vp = 1. (5) Maka α = (α^k)^u(αᵖ)^v ∈ F, sebab αᵖ = t ∈ F*, bertentangan dengan subbab 13A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk p = 3, F = 𝔽₃(t), faktor berderajat k = 2 akan memberi g(x) = (x − α)² = x² − 2αx + α² ∈ F[x]. Maka α² ∈ F dan koefisien −2α = α juga di F. Alternatifnya, Eisenstein di 𝔽_p[t][x]: t prima, t ∤ 1, t ∣ (−t), dan t² ∤ (−t); Lemma Gauss memberi ketaktereduksian di 𝔽_p(t)[x]. Latihan: Buktikan dengan kedua metode bahwa xᵖ − (t² + t) taktereduksi di 𝔽_p(t)[x].</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan ketaktereduksian xᵖ − t sebagai prototipe polinomial taktereduksi yang tak-terpisahkan; analisis akarnya dibahas di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4B, Bab 12D, dan Bab 13A; mendasari Bab 13C–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §52.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan xᵖ − t taktereduksi hanya karena tak punya akar di 𝔽_p(t), tanpa argumen faktor atau Eisenstein untuk p ≥ 5; lupa syarat char(F) = p pada (x − α)ᵖ = xᵖ − αᵖ.</p>
</details>
<details>
<summary><h3>C. Satu akar berbeda dengan multiplisitas penuh</h3></summary>
<p><strong>Catatan:</strong> Di E = 𝔽_p(t)(α), αᵖ = t, polinomial minimal berderajat p terurai menjadi (x − α)ᵖ: hanya ada satu akar berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa E = 𝔽_p(t^{1/p}) adalah medan pemecah xᵖ − t berderajat p atas 𝔽_p(t), meski semua akarnya sama dengan α.</p>
<h4>Poin bahasan</h4>
<p>• [𝔽_p(t^{1/p}) : 𝔽_p(t)] = p; • xᵖ − t = (x − t^{1/p})ᵖ; • bandingkan satu akar berbeda dengan derajat p.</p>
<h4>Definisi &amp; notasi</h4>
<p>Elemen α aljabar atas F berkarakteristik p murni tak-terpisahkan jika polinomial minimalnya berbentuk x^{p^e} − a; di medan pemecah, polinomial ini hanya punya satu akar berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Dari Bab 13B, xᵖ − t taktereduksi di F[x], jadi [F(α) : F] = p. (2) Di F(α)[x], teorema binomial dan p ∣ C(p, j) untuk 1 ≤ j ≤ p − 1 memberi (x − α)ᵖ = xᵖ − αᵖ = xᵖ − t. (3) Jadi E = F(α) medan pemecahnya, dengan satu akar berbeda bermultiplisitas p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk p = 5, F = 𝔽₅(t), α = t^{1/5}, derajat [F(α) : F] = 5 dengan basis {1, α, α², α³, α⁴}. Namun x⁵ − t = (x − α)⁵ di F(α)[x], sehingga himpunan akarnya hanya {α}, bukan lima akar berbeda. Latihan: Buktikan bahwa jika α, β ∈ E memenuhi αᵖ = βᵖ = t, maka α = β.</p>
<h4>Batas Cakupan</h4>
<p>Mendemonstrasikan keruntuhan seluruh akar polinomial taktereduksi menjadi satu akar berulang; dampaknya atas penghitungan pembenaman dibahas di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5D dan Bab 13B; mendasari Bab 13D–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; S. Lang, Algebra Ed. 3 (2002), Bab V §6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira xᵖ − t punya p akar berbeda seperti xᵖ − 2 di ℂ; lupa bahwa di karakteristik p, satu-satunya akar ke-p dari 1 ialah 1, sebab (x − 1)ᵖ = xᵖ − 1.</p>
</details>
<details>
<summary><h3>D. Jumlah pembenaman gagal mencapai derajat perluasan</h3></summary>
<p><strong>Catatan:</strong> Setiap F-pembenaman τ: F(t^{1/p}) ↪ E' mengirim t^{1/p} ke akar xᵖ − t di E', yang hanya satu. Jadi |Hom_F(E, E')| = 1 &lt; p = [E : F], berbeda dari kasus terpisahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa perluasan tak-terpisahkan E/F = 𝔽_p(t^{1/p})/𝔽_p(t) punya satu F-pembenaman ke medan tertutup aljabar, sedangkan [E : F] = p.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung |Hom_F(E, F̄)| sebagai banyaknya akar berbeda xᵖ − t; • menunjukkan hanya ada satu F-pembenaman dan Aut_F(E) = {id}; • membandingkan [E : F]_s = 1 dengan [E : F] = p.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan berhingga E/F dan penutup aljabar F̄, derajat keterpisahan [E : F]_s = |Hom_F(E, F̄)|, yaitu banyaknya F-pembenaman E ↪ F̄.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil F-pembenaman τ: E ↪ F̄, dengan E = F(α) dan αᵖ = t. (2) Karena τ|_F = id_F, τ(α)ᵖ = τ(t) = t. (3) Dalam karakteristik p, (τ(α) − α)ᵖ = 0, sehingga τ(α) = α. (4) Jadi hanya ada satu pembenaman: [E : F]_s = 1 &lt; p = [E : F].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk E = 𝔽₃(t^{1/3}) atas F = 𝔽₃(t), [E : F] = 3 tetapi |Aut_F(E)| = |Hom_F(E, F̄)| = 1. Sebaliknya E_sep = ℚ(∛2) atas ℚ punya [E_sep : ℚ] = |Hom_ℚ(E_sep, ℂ)| = 3. Latihan: Hitung [E : F]_s dan [E : F] untuk E = 𝔽₂(t^{1/2}, u), dengan u² + u + 1 = 0, atas F = 𝔽₂(t).</p>
<h4>Batas Cakupan</h4>
<p>Memperlihatkan kegagalan kesamaan jumlah pembenaman = derajat pada perluasan tak-terpisahkan; generalisasi ke menara perluasan tak-terpisahkan dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9C–D dan Bab 13C; memotivasi syarat terpisahkan pada teori Galois di Buku 21. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §6; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §52.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap [E : F] = p menjamin p pembenaman berbeda; menyamakan derajat perluasan dengan orde grup automorfisme tanpa syarat normal dan terpisahkan.</p>
</details>
<details>
<summary><h3>E. Menara perluasan tak-terpisahkan bertingkat</h3></summary>
<p><strong>Catatan:</strong> Rantai F = 𝔽_p(t) ⊆ F(t^{1/p}) ⊆ F(t^{1/p²}) ⊆ … menghasilkan perluasan tak-terpisahkan berderajat p^n dan perluasan aljabar tak-terpisahkan berderajat ∞.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi menara murni tak-terpisahkan berderajat p^n dan mengidentifikasi submedan terpisahkan maksimal dalam perluasan berhingga.</p>
<h4>Poin bahasan</h4>
<p>• Mengonstruksi F(t^{1/p^k}) dengan [F(t^{1/p^k}) : F] = p^k; • menunjukkan [E : F]_s = 1 pada menara murni tak-terpisahkan; • memfaktorkan F ⊆ E_s ⊆ E menjadi perluasan terpisahkan lalu murni tak-terpisahkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan aljabar E/F berkarakteristik p, E_s = {α ∈ E : α terpisahkan atas F} adalah submedan, dengan E_s/F terpisahkan dan E/E_s murni tak-terpisahkan. Definisikan [E : F]_i = [E : E_s].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Induksi pada n: t^{1/p^{n−1}} tidak punya akar ke-p di F(t^{1/p^{n−1}}) ≅ 𝔽_p(u), dengan u = t^{1/p^{n−1}}. (2) Maka xᵖ − u taktereduksi berderajat p di tiap tahap, sehingga [F(t^{1/p^n}) : F] = p^n. (3) Untuk F ⊆ E_s ⊆ E, [E : F] = [E : E_s][E_s : F] = [E : F]_i ⋅ [E : F]_s.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk F = 𝔽₂(t), E = 𝔽₂(t^{1/4}, ω), ω² + ω + 1 = 0, E_s = F(ω), [E_s : F] = [E : F]_s = 2 dan [E : E_s] = [E : F]_i = 4. Jadi [E : F] = 8. Latihan: Buktikan 𝔽_p(t^{1/p}) isomorfik dengan 𝔽_p(t) sebagai medan abstrak, meskipun 𝔽_p(t) ⊊ 𝔽_p(t^{1/p}) berderajat p.</p>
<h4>Batas Cakupan</h4>
<p>Menutup studi perluasan tak-terpisahkan konkret melalui menara bertingkat; syarat pada medan dasar F agar fenomena ini mustahil terjadi (medan sempurna) dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7C, Bab 12E, dan Bab 13B–D; mengantar ke Bab 14. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; S. Lang, Algebra Ed. 3 (2002), Bab V §6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [E : F]_i dapat berupa bilangan bulat sembarang, padahal selalu p^e; bingung karena 𝔽_p(t^{1/p}) ≅ 𝔽_p(t) sebagai medan abstrak, tetapi berderajat p atas 𝔽_p(t).</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Medan sempurna</h2></summary>
<p><strong>Catatan:</strong> Mengkarakterisasi medan sempurna pada karakteristik 0 dan p lewat surjektivitas Frobenius, membuktikan kesempurnaan medan hingga, serta membedakannya dari tertutup aljabar.</p>
<details>
<summary><h3>A. Definisi medan sempurna lewat keterpisahan seluruh perluasan aljabar</h3></summary>
<p><strong>Catatan:</strong> Medan F sempurna jika setiap polinomial taktereduksi di F[x] terpisahkan, atau setara, tidak punya perluasan aljabar tak-terpisahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan medan sempurna (perfect field) dan membuktikan setiap medan berkarakteristik 0 sempurna.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan kesempurnaan melalui keterpisahan semua perluasan aljabar; • mengaitkannya dengan polinomial taktereduksi di F[x]; • membuktikan char(F) = 0 ⇒ F sempurna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan F sempurna jika setiap polinomial taktereduksi p(x) ∈ F[x] terpisahkan, ekuivalen dengan setiap perluasan aljabar E/F terpisahkan. Jika tidak, F tak-sempurna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Cukup buktikan gcd(p, p') = 1 tiap p(x) taktereduksi di F[x]. (2) Jika char(F) = 0, p'(x) ≠ 0 menurut Bab 12C, sehingga gcd(p, p') = 1; maka ℚ, ℝ, ℂ dan setiap perluasan ℚ sempurna. (3) Untuk menunjukkan F tak-sempurna, temukan p(x) taktereduksi dengan p'(x) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℚ, ℝ, ℂ, dan ℚ(π) sempurna karena berkarakteristik 0. Sebaliknya 𝔽_p(t) tak-sempurna: xᵖ − t taktereduksi tetapi tak-terpisahkan (Bab 13B). Latihan: Buktikan setiap perluasan aljabar dari medan sempurna juga sempurna.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan definisi umum medan sempurna dan kasus karakteristik 0; karakterisasi tepat medan sempurna pada karakteristik p dibahas di subbab B–C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 12C dan Bab 12E; mendasari Bab 14B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; S. Lang, Algebra Ed. 3 (2002), Bab V §4.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan medan sempurna dengan medan tertutup aljabar (ℚ sempurna tetapi tidak tertutup aljabar); mengira medan transenden seperti ℚ(π) tak-sempurna.</p>
</details>
<details>
<summary><h3>B. Kriteria surjektivitas Frobenius pada karakteristik p</h3></summary>
<p><strong>Catatan:</strong> Dalam karakteristik p, Frobenius Φ(a) = aᵖ injektif. Jika surjektif (F = Fᵖ), setiap koefisien polinomial berturunan nol punya akar ke-p, sehingga polinomial itu adalah pangkat ke-p dan F sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa surjektivitas Frobenius Φ: F → F menjadikan medan berkarakteristik p sempurna.</p>
<h4>Poin bahasan</h4>
<p>• Memverifikasi Φ(a) = aᵖ injektif; • menulis setiap koefisien a_k = b_kᵖ saat Φ surjektif; • memfaktorkan g(xᵖ) = (∑ b_k x^k)ᵖ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada medan F berkarakteristik p &gt; 0, Φ: F → F didefinisikan Φ(a) = aᵖ. Peta ini injektif karena aᵖ = 0 hanya jika a = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Misalkan F = Fᵖ dan f(x) taktereduksi tak-terpisahkan. (2) Menurut Bab 12D, f(x) = g(xᵖ) = ∑_{k=0}^m a_k x^{kp}, m ≥ 1. (3) Pilih b_k ∈ F dengan b_kᵖ = a_k. (4) Identitas (u + v)ᵖ = uᵖ + vᵖ memberi f(x) = (∑_{k=0}^m b_k x^k)ᵖ, sehingga f tereduksi, kontradiksi. (5) Jadi F sempurna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada 𝔽_p^{perf} = ⋃_{n≥0} 𝔽_p(t^{1/p^n}), setiap elemen di F_n = 𝔽_p(t^{1/p^n}) punya akar ke-p di F_{n+1}. Frobenius surjektif; misalnya xᵖ − t = (x − t^{1/p})ᵖ, dan medan gabungan sempurna. Latihan: Faktorkan x³ + 2x⁶ + x⁹ sebagai pangkat ke-3 polinomial di 𝔽₃[x].</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan kecukupan syarat Frobenius surjektif bagi kesempurnaan di karakteristik p; arah konversi (sempurna ⇒ Frobenius surjektif) dibuktikan di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 12D; dilengkapi konversinya di Bab 14C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §51.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa (∑ b_k x^k)ᵖ = ∑ b_kᵖx^{kp} hanya berlaku dalam karakteristik p; mengira Frobenius otomatis surjektif di setiap medan berkarakteristik p.</p>
</details>
<details>
<summary><h3>C. Konversi kriteria Frobenius: jika tak surjektif maka tak sempurna</h3></summary>
<p><strong>Catatan:</strong> Jika ada a ∈ F \ Fᵖ, xᵖ − a taktereduksi tetapi tak-terpisahkan; ini membuktikan Frobenius tak surjektif berarti F tak-sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa medan sempurna berkarakteristik p punya Frobenius Φ: F → F yang surjektif.</p>
<h4>Poin bahasan</h4>
<p>• Ambil a ∈ F \ Fᵖ; • buktikan xᵖ − a taktereduksi dengan argumen (x − α)^k dan gcd(k, p) = 1; • simpulkan F tak-sempurna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Karakterisasi: medan F berkarakteristik p &gt; 0 sempurna jika dan hanya jika Frobenius Φ: F → F, x ↦ xᵖ, surjektif (F = Fᵖ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Andaikan Φ tidak surjektif dan pilih a ∈ F \ Fᵖ. (2) Untuk akar α dari xᵖ − a di medan pemecah E/F, xᵖ − a = (x − α)ᵖ. (3) Jika ada faktor monik g berderajat 1 ≤ k &lt; p, maka g(x) = (x − α)^k dan α^k ∈ F. (4) Karena gcd(k, p) = 1, pilih u, v dengan uk + vp = 1; maka α = (α^k)^u a^v ∈ F, kontradiksi dengan a ∉ Fᵖ. (5) Jadi xᵖ − a taktereduksi dan berturunan nol; F tak-sempurna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada F = 𝔽₂((t)), kuadrat ∑ c_n tⁿ hanya memuat pangkat genap, sehingga t ∉ F². Maka Frobenius tidak surjektif dan x² − t taktereduksi tak-terpisahkan; F tak-sempurna. Latihan: Buktikan F^{p^{−∞}} = {α ∈ F̄ : ∃n ≥ 0, α^{p^n} ∈ F} adalah medan sempurna terkecil yang memuat F.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan ekuivalensi penuh F sempurna ⇔ F = Fᵖ untuk karakteristik p; penerapannya pada medan hingga dibahas di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 13B dan Bab 14B; mendasari Bab 14D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; S. Lang, Algebra Ed. 3 (2002), Bab V §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira a ∉ Fᵖ langsung membuktikan xᵖ − a taktereduksi untuk p ≥ 5 tanpa argumen Bézout; lupa bahwa a = 0 punya akar ke-p, yaitu 0.</p>
</details>
<details>
<summary><h3>D. Setiap medan hingga adalah medan sempurna</h3></summary>
<p><strong>Catatan:</strong> Pada medan hingga F, Frobenius injektif dan karena itu surjektif menurut prinsip rumah merpati; maka F sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap medan hingga sempurna, sehingga polinomial taktereduksi atas 𝔽_q punya akar-akar berbeda.</p>
<h4>Poin bahasan</h4>
<p>• Frobenius injektif di karakteristik p; • fungsi injektif dari himpunan hingga ke dirinya sendiri bijektif; • surjektivitas Frobenius berarti medan sempurna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk medan hingga F berkarakteristik p, |F| = pⁿ &lt; ∞. Frobenius Φ: F → F, x ↦ xᵖ, injektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena F hingga, char(F) = p prima. (2) Φ(a) = aᵖ adalah homomorfisme medan injektif. (3) Injektivitas pada himpunan hingga menjamin Φ surjektif. (4) Maka F sempurna menurut kriteria Bab 14B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada 𝔽₄ = 𝔽₂(θ), θ² + θ + 1 = 0, Frobenius x ↦ x² mengirim 0 ↦ 0, 1 ↦ 1, θ ↦ θ + 1, dan θ + 1 ↦ θ. Peta ini bijektif; setiap polinomial taktereduksi atas 𝔽₄ maupun 𝔽_{pⁿ} terpisahkan. Latihan: Cari akar pangkat ke-3 setiap elemen di 𝔽₉ = 𝔽₃[x]/(x² + 1) melalui invers Frobenius.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan kesempurnaan seluruh medan hingga sebagai aplikasi elegan prinsip rumah merpati; struktur detail, eksistensi, dan polinomial taktereduksi 𝔽_{pⁿ} dibahas penuh di Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A, Bab 14B, dan sifat dasar medan hingga; menjadi fondasi bagi Buku 22. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 22.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba membuktikan medan hingga sempurna dengan char = 0; lupa bahwa “injektif ⇒ surjektif” hanya berlaku untuk himpunan hingga, bukan 𝔽_p(t).</p>
</details>
<details>
<summary><h3>E. Medan sempurna bukan berarti tertutup aljabar</h3></summary>
<p><strong>Catatan:</strong> Kesempurnaan berarti polinomial taktereduksi tidak punya akar berulang, bukan bahwa setiap polinomial punya akar di F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan medan sempurna (F = Fᵖ atau char 0) dari medan tertutup aljabar (tanpa perluasan aljabar sejati).</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan definisinya; • membuktikan tertutup aljabar ⇒ sempurna tetapi bukan sebaliknya; • memberi contoh medan sempurna yang tidak tertutup aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan K tertutup aljabar jika setiap polinomial non-konstan f ∈ K[x] punya akar di K, sehingga terpecah linear. Tertutup aljabar ⇒ sempurna, tetapi sempurna ⇏ tertutup aljabar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika K tertutup aljabar dan char(K) = p, setiap xᵖ − a punya akar b ∈ K, sehingga a = bᵖ dan Frobenius surjektif. Jika char(K) = 0, K otomatis sempurna. (2) ℚ, ℝ, dan 𝔽_p sempurna tetapi tidak tertutup aljabar: masing-masing tidak memuat akar x² − 2, x² + 1, atau x² + x + 1 (untuk 𝔽₂).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: 𝔽₇ sempurna karena hingga, tetapi x² + 1 tidak punya akar di 𝔽₇: kuadratnya {0, 1, 2, 4}, sedangkan −1 ≡ 6. ℝ juga sempurna, tetapi punya perluasan aljabar sejati ℂ = ℝ(i). Latihan: Buat tabel empat kombinasi Sempurna/Tak-sempurna dan Tertutup Aljabar/Tidak; jelaskan mengapa kombinasi tak-sempurna dan tertutup aljabar mustahil.</p>
<h4>Batas Cakupan</h4>
<p>Memisahkan konsep medan sempurna dari penutup aljabar; konstruksi eksistensi penutup aljabar medan F dibahas di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 14A–D; mengantar langsung ke Bab 15A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.10.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka surjektivitas Frobenius di 𝔽_p menjamin semua persamaan polinomial punya solusi di 𝔽_p; mengira 𝔽̄_p, penutup aljabar 𝔽_p, berhingga.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Keberadaan penutup aljabar</h2></summary>
<p><strong>Catatan:</strong> Membuktikan eksistensi penutup aljabar bagi medan melalui konstruksi ideal maksimal Artin, verifikasi aljabaritas satu tahap, dan iterasi menara naik.</p>
<details>
<summary><h3>A. Definisi penutup aljabar dengan dua syarat kunci</h3></summary>
<p><strong>Catatan:</strong> Penutup aljabar F̄ harus memenuhi dua syarat: F̄/F aljabar dan F̄ tertutup aljabar. ℂ tertutup aljabar tetapi bukan perluasan aljabar dari ℚ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan medan tertutup aljabar dan penutup aljabar F̄, serta membuktikan ekuivalensi sifat-sifat medan tertutup aljabar.</p>
<h4>Poin bahasan</h4>
<p>• Empat karakterisasi medan tertutup aljabar: setiap polinomial punya akar atau terpecah linear, polinomial taktereduksi berderajat 1, atau tidak punya perluasan aljabar sejati; • dua syarat penutup aljabar; • ℂ bukan penutup aljabar ℚ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan K tertutup aljabar jika setiap f(x) ∈ K[x] berderajat ≥ 1 punya akar di K. Perluasan F̄/F adalah penutup aljabar jika F̄ tertutup aljabar dan F̄/F aljabar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika setiap polinomial berderajat ≥ 1 punya akar α ∈ K, pembagian dengan (x − α) dan induksi menunjukkan polinomial terpecah linear. (2) Maka polinomial taktereduksi di K[x] berderajat 1. (3) Jika E/K aljabar, polinomial minimal setiap α ∈ E berderajat 1, sehingga E = K. (4) Periksa kedua syarat penutup aljabar: tertutup aljabar dan perluasan aljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℂ tertutup aljabar menurut Teorema Dasar Aljabar, tetapi bukan penutup aljabar ℚ karena π dan e transenden atas ℚ. Sebaliknya ℚ̄ = {z ∈ ℂ : z aljabar atas ℚ} adalah penutup aljabar ℚ; ℂ penutup aljabar ℝ karena [ℂ : ℝ] = 2 dan ℂ tertutup aljabar. Latihan: Buktikan jika K tertutup aljabar dan F ⊆ K, maka K_F = {α ∈ K : α aljabar atas F} adalah penutup aljabar F.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan definisi dan ekuivalensi dasar penutup aljabar; konstruksi keberadaan penutup aljabar medan F (metode Artin) dibahas di subbab B–E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3C dan Bab 14E; mendasari Bab 15B–E dan Bab 16. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §2.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut ℂ sebagai penutup aljabar ℚ (ℂ/ℚ tidak aljabar); menguji hanya polinomial berkoefisien di F, bukan juga yang berkoefisien di F̄.</p>
</details>
<details>
<summary><h3>B. Konstruksi ideal pemaksa akar serentak pada gelanggang tak hingga variabel</h3></summary>
<p><strong>Catatan:</strong> Dalam bukti Artin, tiap polinomial f ∈ F[x] berderajat ≥ 1, diperkenalkan variabel X_f pada R = F[{X_f}]. Ideal I yang dibangun oleh semua f(X_f) adalah ideal sejati (1 ∉ I); ini langkah kunci eksistensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merekonstruksi argumen berhingga Artin bahwa I = ⟨f(X_f) : f ∈ F[x], deg(f) ≥ 1⟩ di F[{X_f}] tidak memuat 1.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan R = F[{X_f}]; • membentuk I = (f(X_f) : f ∈ F[x], deg(f) ≥ 1); • mereduksi dugaan 1 ∈ I menjadi kombinasi berhingga dan menggunakan medan pemecah E bagi f₁⋯f_m.</p>
<h4>Definisi &amp; notasi</h4>
<p>R = F[{X_f}_{f∈S}], dengan S semua polinomial monik non-konstan di F[x], terdiri atas polinomial dalam berhingga banyak variabel. Ideal I dibangun oleh {f(X_f) : f ∈ S}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Andaikan 1 ∈ I. Maka ada g₁, …, g_m ∈ R dan f₁, …, f_m ∈ S sehingga 1 = ∑_{i=1}^m g_i f_i(X_{f_i}); setiap g_i melibatkan berhingga banyak variabel. (2) Pilih medan pemecah bersama E/F bagi f₁, …, f_m (Bab 11E), dengan akar α_i bagi f_i. (3) Evaluasikan X_{f_i} ↦ α_i untuk 1 ≤ i ≤ m dan variabel lain yang muncul pada pengali g_i ↦ 0. (4) Sisi kiri menjadi 1_E, sedangkan sisi kanan ∑ g_i(…)⋅f_i(α_i) = 0_E. Kontradiksi 1 = 0 di E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil f₁(x) = x² − 2 dan f₂(x) = x³ − 2 atas ℚ. Jika g₁(X₁, X₂)(X₁² − 2) + g₂(X₁, X₂)(X₂³ − 2) = 1 di ℚ[X₁, X₂], evaluasi pada (√2, ∛2) ∈ ℚ(√2, ∛2) memberi 0 = 1. Argumen berhingga ini berlaku untuk seluruh S. Latihan: Mengapa variabel X_{f_j} dengan j &gt; m yang muncul pada pengali tidak menjadi masalah?</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan I ideal sejati di R; subbab C memakai Lemma Zorn guna mendapat ideal maksimal M ⊇ I.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10B dan Bab 11E; mendasari Bab 15C–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira evaluasi harus melibatkan semua variabel X_f sekaligus, padahal kombinasi ideal hanya memuat berhingga banyak suku; lupa bahwa dugaan 1 ∈ I cukup diuji pada berhingga banyak f₁, …, f_m.</p>
</details>
<details>
<summary><h3>C. Kuosien dari ideal maksimal dan akar serentak polinomial F[x]</h3></summary>
<p><strong>Catatan:</strong> Karena R unital dan I ≠ R, Lemma Zorn memberi ideal maksimal M ⊇ I. Medan E₁ = R/M memuat F dan akar bagi setiap f ∈ F[x]; inilah langkah tunggal Artin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan Lemma Zorn untuk memperluas I menjadi ideal maksimal M ⊂ R, lalu membuktikan E₁ = R/M memuat akar setiap polinomial non-konstan di F[x].</p>
<h4>Poin bahasan</h4>
<p>• Menerapkan Teorema Krull/Lemma Zorn pada I ≠ R; • memverifikasi bahwa E₁ = R/M medan dan F ↪ R → R/M pembenam; • menunjukkan x̄_f = X_f + M adalah akar f bagi tiap f ∈ F[x].</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Krull (akibat Lemma Zorn): setiap ideal sejati I dalam gelanggang komutatif unital R termuat dalam ideal maksimal M ⊊ R, sehingga R/M adalah medan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena 1 ∉ I (Bab 15B), I ideal sejati. (2) Pada himpunan ideal sejati R yang memuat I, setiap rantai punya batas atas berupa gabungannya, yang tetap tidak memuat 1. Lemma Zorn memberi ideal maksimal M ⊇ I. (3) Bentuk E₁ = R/M dan pembenaman ι: F ↪ E₁ (injektif, Bab 1A). (4) Untuk tiap f ∈ S, f(X_f + M) = f(X_f) + M = 0_E₁ karena f(X_f) ∈ I ⊆ M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika F = ℚ, konstruksi E₁ = R/M memberi akar serentak bagi semua polinomial di ℚ[x], termasuk x² + 1, x³ − 2, dan x⁵ − 4x + 2. E₁ belum tentu tertutup aljabar bagi polinomial berkoefisien baru dari E₁; hal ini dibahas di subbab E. Latihan: Buktikan bahwa gabungan rantai ideal sejati di R tetap ideal sejati.</p>
<h4>Batas Cakupan</h4>
<p>Menghasilkan medan E₁ yang memberi setidaknya satu akar bagi tiap f ∈ F[x]; sifat aljabar E₁/F dan pemangkasan ke bagian aljabar dibahas di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A dan Bab 15B; mendasari Bab 15D–E. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira R/M otomatis tertutup aljabar setelah satu konstruksi. Pada konstruksi Artin, R/M belum tentu bebas dari elemen transenden kecuali generatornya terbukti aljabar atau dilakukan pemangkasan.</p>
</details>
<details>
<summary><h3>D. Menjamin sifat aljabar satu tahap atas medan dasar</h3></summary>
<p><strong>Catatan:</strong> Setiap generator E₁ = F({x̄_f}) adalah akar polinomial tak-nol f ∈ F[x], sehingga aljabar atas F. Karena itu E₁/F aljabar; langkah ini menjamin syarat kedua penutup aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa perluasan E₁/F dari Bab 15C sepenuhnya aljabar.</p>
<h4>Poin bahasan</h4>
<p>• Tiap x̄_f = X_f + M aljabar atas F karena adalah akar f; • setiap elemen E₁ berupa polinomial dalam berhingga banyak x̄_{f_i}; • ketertutupan medan elemen aljabar (Bab 7E) memberi E₁/F aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam E₁ = R/M, medan E₁ dibangkitkan atas F oleh {x̄_f : f ∈ S}, sebab setiap elemen R adalah polinomial berhingga atas F dalam variabel X_f.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil u ∈ E₁. (2) Wakil u di R berbentuk P(X_{f₁}, …, X_{f_k}) untuk k berhingga. (3) Maka u = P(x̄_{f₁}, …, x̄_{f_k}) ∈ F(x̄_{f₁}, …, x̄_{f_k}). (4) Tiap x̄_{f_i} memenuhi f_i(x̄_{f_i}) = 0, dengan f_i ∈ F[x] tak-nol, sehingga aljabar atas F. (5) Hukum menara (Bab 7E) memberi [F(x̄_{f₁}, …, x̄_{f_k}) : F] &lt; ∞; jadi u aljabar atas F (Bab 3C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan u = (x̄_{x²−2} ⋅ x̄_{x³−2} + 5)/(x̄_{x²+1} − 3) di E₁/ℚ. Ketiga generator aljabar itu berderajat 2, 3, dan 2; medan yang dibangkitkannya berderajat ≤ 12 atas ℚ, sehingga u aljabar atas ℚ. Latihan: Buktikan bahwa jika K = F(S) dan setiap s ∈ S aljabar atas F, maka K/F aljabar.</p>
<h4>Batas Cakupan</h4>
<p>Menjamin E₁/F aljabar; iterasi E₀ ⊆ E₁ ⊆ E₂ ⊆ … guna mendapat medan tertutup aljabar dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7E dan Bab 15C; mendasari Bab 15E. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira elemen transenden dapat muncul setelah membagi dengan M, padahal generator R/M semuanya aljabar; menyamakan E₁/F aljabar dengan E₁ tertutup aljabar.</p>
</details>
<details>
<summary><h3>E. Iterasi menara dan gabungan hingga menjadi penutup aljabar</h3></summary>
<p><strong>Catatan:</strong> Iterasi F = E₀ ⊆ E₁ ⊆ E₂ ⊆ …, dengan E_{n+1} = (E_n)₁, menghasilkan F̄ = ⋃_{n≥0} E_n. Setiap g ∈ F̄[x] berkoefisien di suatu E_N, sehingga berakar di E_{N+1} ⊆ F̄; ini menuntaskan eksistensi penutup aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa F̄ = ⋃_{n=0}^∞ E_n, gabungan rantai naik, atau alternatif argumen batas kardinalitas Zorn, menghasilkan penutup aljabar bagi setiap medan F.</p>
<h4>Poin bahasan</h4>
<p>• Membangun E₀ = F ⊆ E₁ ⊆ …, dengan E_{n+1}/E_n aljabar dan memuat akar semua polinomial E_n[x]; • membuktikan F̄ medan dan aljabar atas F; • menggunakan berhingga banyak koefisien g ∈ F̄[x] untuk menempatkan g di E_N[x], lalu mengambil akarnya di E_{N+1}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk rantai naik E₀ ⊆ E₁ ⊆ …, gabungan F̄ = ⋃_{n=0}^∞ E_n adalah medan: setiap α, β ∈ F̄ bersama-sama di E_max(m,n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil E₀ = F dan bangun E_{n+1} sebagai perluasan aljabar E_n yang memuat akar semua polinomial E_n[x] (Bab 15C–D). (2) Bentuk F̄ = ⋃_{n≥0} E_n; ini medan. (3) Untuk α ∈ F̄, ada n dengan α ∈ E_n. Ketransitifan aljabar (Bab 7D) memberi E_n/F aljabar, jadi α aljabar atas F. (4) Ambil g(x) = ∑_{j=0}^d c_j xʲ ∈ F̄[x], d ≥ 1. Karena koefisiennya berhingga banyak, semuanya di suatu E_N. Maka g ∈ E_N[x] dan punya akar α ∈ E_{N+1} ⊆ F̄.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu langkah Bab 15C–D dapat cukup jika setiap polinomial F[x] terpecah di E₁ dan E₁/F aljabar (teorema Gilmer–Artin). Namun rantai ⋃ E_n langsung menunjukkan setiap g ∈ E_N[x] berakar di E_{N+1}. Latihan: Buktikan bahwa jika E/F aljabar dan setiap polinomial F[x] terpecah sempurna di E, maka E tertutup aljabar. Petunjuk: untuk akar α ∈ E dari g ∈ E[x], tunjukkan α aljabar atas F, lalu gunakan pemfaktoran m_{α,F} di E.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan eksistensi penutup aljabar bagi setiap F; keunikan penutup aljabar hingga isomorfisme dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7D dan Bab 15A–D; menjadi dasar bagi Bab 16A–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa ketransitifan aljabar (Bab 7D) saat menyimpulkan E_n/F aljabar; mengira F̄ tertutup aljabar hanya karena tiap elemennya punya akar, bukan membuktikan setiap g ∈ F̄[x] berakar di F̄.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Keunikan penutup aljabar dan penutupan relatif</h2></summary>
<p><strong>Catatan:</strong> Membuktikan keunikan penutup aljabar hingga isomorfisme via Lemma Zorn, membedakan penutupan relatif dari mutlak, dan membuktikan ℚ̄ ⊊ ℂ.</p>
<details>
<summary><h3>A. Memperluas pembenaman maksimal lewat Lemma Zorn</h3></summary>
<p><strong>Catatan:</strong> Pasangan (K, φ), dengan F ⊆ K ⊆ F̄₁ dan φ: K ↪ F̄₂ memperluas σ: F ≅ F', membentuk poset induktif. Elemen maksimal (K₀, φ₀) dari Lemma Zorn memaksa K₀ = F̄₁ karena F̄₂ tertutup aljabar; ini inti bukti keunikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan Lemma Zorn untuk memperluas σ: F ↪ F̄₂ menjadi pembenaman penuh φ: F̄₁ ↪ F̄₂ dari penutup aljabar F̄₁.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan poset pasangan (K, φ) pada submedan F ⊆ K ⊆ F̄₁; • membuktikan setiap rantai punya batas atas dan memperoleh (K₀, φ₀) maksimal; • menunjukkan K₀ = F̄₁ dengan memperluas peta melalui satu akar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan σ: F ≅ F' isomorfisme medan, F̄₁ penutup aljabar F, dan F̄₂ penutup aljabar F'. Poset P berisi (K, φ), F ⊆ K ⊆ F̄₁ dan φ: K ↪ F̄₂ memperluas σ. Urutannya: (K₁, φ₁) ≤ (K₂, φ₂) ⇔ K₁ ⊆ K₂ dan φ₂|_{K₁} = φ₁.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) P tak-kosong karena (F, σ) ∈ P. (2) Untuk rantai {(K_i, φ_i)}, ambil K* = ⋃ K_i dan φ*(x) = φ_i(x); kompatibilitas membuatnya terdefinisi baik dan menjadi batas atas. (3) Lemma Zorn memberi (K₀, φ₀) maksimal. (4) Andaikan K₀ ≠ F̄₁ dan pilih α ∈ F̄₁ \ K₀. Karena α aljabar atas F, α aljabar atas K₀; misalkan polinomial minimalnya p(x) ∈ K₀[x]. (5) Polinomial (φ₀p)(x) punya akar β ∈ F̄₂ karena F̄₂ tertutup aljabar. (6) Bab 9B memperluas φ₀ menjadi φ̃: K₀(α) ↪ F̄₂, bertentangan dengan maksimalitas. Jadi K₀ = F̄₁.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil F = ℚ, F̄₁ = ℚ̄ ⊆ ℂ, dan F̄₂ penutup aljabar abstrak hasil konstruksi Artin atas ℚ. Lemma Zorn memperluas ℚ ↪ F̄₂ menjadi φ: ℚ̄ ↪ F̄₂, dengan √2 dan ∛2 dikirim ke akar x² − 2 dan x³ − 2 secara konsisten di seluruh menara. Latihan: Verifikasi bahwa φ* pada gabungan rantai adalah homomorfisme medan injektif.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan eksistensi pembenaman penuh φ: F̄₁ ↪ F̄₂; surjektivitas φ dibuktikan di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9B–C dan Bab 15A; diselesaikan oleh Bab 16B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memverifikasi bahwa gabungan rantai adalah medan dan peta gabungan terdefinisi baik sebelum memakai Lemma Zorn; mengira α ∈ F̄₁ \ K₀ harus berderajat hingga atas F̄₁.</p>
</details>
<details>
<summary><h3>B. Surjektivitas pembenaman ke penutup aljabar kedua</h3></summary>
<p><strong>Catatan:</strong> Citra φ(F̄₁) ⊆ F̄₂ tertutup aljabar karena isomorfik dengan F̄₁. Setiap β ∈ F̄₂ aljabar atas F' = φ(F) ⊆ φ(F̄₁), sehingga polinomial minimalnya berderajat 1 dan β ∈ φ(F̄₁). Ini menuntaskan keunikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa pembenaman φ: F̄₁ ↪ F̄₂ antara penutup aljabar selalu surjektif, sehingga menjadi isomorfisme.</p>
<h4>Poin bahasan</h4>
<p>• Citra φ(F̄₁) tertutup aljabar; • setiap β ∈ F̄₂ aljabar atas φ(F̄₁); • m_{β, φ(F̄₁)} berderajat 1, sehingga φ(F̄₁) = F̄₂.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Keunikan Penutup Aljabar: jika σ: F ≅ F', F̄₁ penutup aljabar F, dan F̄₂ penutup aljabar F', maka σ dapat diperluas menjadi isomorfisme φ: F̄₁ ≅ F̄₂. Jadi dua penutup aljabar F selalu F-isomorfik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Dari Bab 16A, ada pembenaman φ: F̄₁ ↪ F̄₂ yang memperluas σ: F ≅ F'. (2) Karena F̄₁ tertutup aljabar, begitu pula φ(F̄₁). (3) Untuk β ∈ F̄₂, sifat F̄₂/F' aljabar dan F' = φ(F) ⊆ φ(F̄₁) memberi β aljabar atas φ(F̄₁) (Bab 3D). (4) Karena φ(F̄₁) tertutup aljabar, polinomial minimal β di medan itu berderajat 1 (Bab 15A), sehingga β ∈ φ(F̄₁). (5) Maka φ(F̄₁) = F̄₂ dan φ isomorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil F = ℝ, F̄₁ = ℂ, dan F̄₂ = ℝ[x]/(x² + 1). Setiap pembenaman ℝ-linear φ: ℂ ↪ F̄₂ mengirim i ke akar x² + 1; citranya berdimensi 2 atas ℝ, sehingga sama dengan F̄₂. Untuk F = ℚ, argumen dimensi tak berlaku, tetapi ketertutupan aljabar φ(ℚ̄) tetap memberi surjektivitas. Latihan: Berikan pembenaman tak-surjektif antara dua medan aljabar atas ℚ yang isomorfik (petunjuk: perluasan aljabar tak-hingga yang tidak tertutup aljabar).</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan bukti keunikan penutup aljabar hingga isomorfisme; ketidakkanonikan pilihan isomorfisme dibahas di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3D, Bab 15A, dan Bab 16A; mendasari Bab 16C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §2.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba membuktikan surjektivitas dengan menyamakan dimensi [F̄₁ : F] = [F̄₂ : F], padahal dimensinya dapat tak hingga; lupa bahwa F̄₂ aljabar atas F' (tanpa syarat itu, φ(ℚ̄) ↪ ℂ tak harus surjektif).</p>
</details>
<details>
<summary><h3>C. Ketidakkanonikan isomorfisme penutup aljabar dan grup Galois mutlak</h3></summary>
<p><strong>Catatan:</strong> Pilihan akar berbeda pada langkah perluasan dapat menghasilkan banyak isomorfisme F̄₁ ≅ F̄₂. Jadi isomorfisme penutup aljabar tidak kanonik; hal ini menghubungkan pembahasan dengan grup Galois mutlak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan ketidakkanonikan isomorfisme antara penutup aljabar F̄₁ dan F̄₂ serta hubungannya dengan Gal(F̄/F).</p>
<h4>Poin bahasan</h4>
<p>• Pilihan akar berbeda memberi F-isomorfisme berbeda; • φ₂⁻¹ ∘ φ₁ menghasilkan F-automorfisme F̄; • membedakan “suatu penutup aljabar F̄” dari penutup aljabar kanonik tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk medan sempurna F (atau bagian terpisahkan F^{sep} ⊆ F̄), Aut_F(F̄) tak-hingga bila [F̄ : F] = ∞. Jika F sempurna, Gal(F̄/F) = Aut_F(F̄) disebut grup Galois mutlak F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Pilih dua pembenaman berbeda pada elemen aljabar tak-terfaktor berderajat ≥ 2, misalnya √2 ↦ √2 dan √2 ↦ −√2 di atas ℚ. (2) Perluas masing-masing dengan Lemma Zorn (Bab 16A–B) menjadi φ₁, φ₂: F̄₁ ≅ F̄₂. (3) Karena citra √2 berbeda, φ₁ ≠ φ₂ dan φ₂⁻¹ ∘ φ₁ ∈ Aut_F(F̄₁) tak-trivial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Konjugasi kompleks z ↦ z̄ membatasi menjadi ℚ-automorfisme orde 2 pada ℚ̄: jika f(z) = 0 untuk f ∈ ℚ[x], maka f(z̄) = 0. Namun Gal(ℚ̄/ℚ) punya 2^{ℵ₀} automorfisme. Latihan: Buktikan bahwa jika α, β ∈ F̄ punya polinomial minimal sama atas F, terdapat σ ∈ Aut_F(F̄) dengan σ(α) = β.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan ketidakkanonikan penutup aljabar dengan medan pemecah (Bab 11D); topologi Krull pada Gal(F̄/F) di luar cakupan Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 11D dan Bab 16B; sejajar dengan Buku 21. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dua penutup aljabar yang isomorfik punya satu peta kanonik; menyangka Gal(ℚ̄/ℚ) hanya berisi identitas dan konjugasi kompleks.</p>
</details>
<details>
<summary><h3>D. Penutupan aljabar relatif di dalam perluasan besar adalah medan</h3></summary>
<p><strong>Catatan:</strong> K_F = {α ∈ E : α aljabar atas F} membentuk submedan dalam setiap perluasan E/F (Bab 7E). Jika E tertutup aljabar, K_F menjadi penutup aljabar F; konstruksi ini praktis, misalnya di dalam ℂ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa penutupan aljabar relatif K_F dalam E/F adalah submedan dan, jika E tertutup aljabar, menjadi penutup aljabar F.</p>
<h4>Poin bahasan</h4>
<p>• Memverifikasi K_F = Ā_E(F) adalah submedan E; • menunjukkan setiap elemen E yang aljabar atas K_F sudah di K_F; • menyimpulkan K_F penutup aljabar F bila E tertutup aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penutupan aljabar relatif F dalam E ialah K_F = Ā_E(F) = {α ∈ E : α aljabar atas F}. Tertutup aljabar relatif berarti tak ada elemen E \ K_F yang aljabar atas K_F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Menurut Bab 7E, K_F submedan E dan K_F/F aljabar. (2) Jika β ∈ E aljabar atas K_F, ketransitifan aljabar (Bab 7D) memberi β aljabar atas F, sehingga β ∈ K_F. (3) Jika E tertutup aljabar, setiap f ∈ K_F[x] berderajat ≥ 1 punya akar β ∈ E. Langkah (2) memberi β ∈ K_F; jadi K_F tertutup aljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam E = ℝ, penutupan relatif ℚ ialah ℚ̄ ∩ ℝ, medan bilangan aljabar real. Medan ini tertutup aljabar relatif di ℝ, tetapi tidak tertutup aljabar mutlak karena x² + 1 ∈ (ℚ̄ ∩ ℝ)[x] tidak berakar di ℝ. Dalam E = ℂ, penutupan relatif ℚ̄ adalah penutup aljabar sejati bagi ℚ. Latihan: Buktikan bahwa penutupan relatif ℚ di ℂ terhitung.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan penutupan relatif di medan E dengan penutup aljabar mutlak saat E = ℂ atau medan tertutup aljabar; perbedaan ℚ̄ dan ℂ dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7D–E dan Bab 15A; mendasari Bab 16E dan Bab 19E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Mengira penutupan relatif F dalam setiap E otomatis tertutup aljabar mutlak, terbantahkan oleh ℚ̄ ∩ ℝ di ℝ; mengira penutupan relatif hanya himpunan, bukan medan.</p>
</details>
<details>
<summary><h3>E. Mengapa penutup aljabar ℚ bukanlah ℂ</h3></summary>
<p><strong>Catatan:</strong> ℚ̄ terhitung karena ℚ[x] terhitung dan setiap polinomial punya berhingga akar. Sebaliknya ℝ dan ℂ tak-terhitung menurut argumen Cantor; jadi ℚ̄ ⊊ ℂ dan [ℂ : ℚ̄] = ∞. Subbab ini mengoreksi miskonsepsi klasik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa penutup aljabar ℚ̄ adalah submedan sejati yang terhitung di ℂ dan [ℂ : ℚ̄] = ∞.</p>
<h4>Poin bahasan</h4>
<p>• ℚ[x] terhitung (ℵ₀); • semua akar polinomial tak-nol di ℚ[x] membentuk gabungan terhitung himpunan berhingga, sehingga terhitung; • karena |ℂ| = 2^{ℵ₀}, maka ℚ̄ ⊊ ℂ dan ada bilangan transenden.</p>
<h4>Definisi &amp; notasi</h4>
<p>|ℚ| = ℵ₀, sedangkan |ℝ| = |ℂ| = 𝔠 = 2^{ℵ₀}. Gabungan terhitung himpunan berhingga tetap terhitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Untuk tiap n ≥ 1, polinomial berderajat n di ℚ[x] berkorespondensi dengan ℚ* × ℚⁿ, yang terhitung. (2) Maka ℚ[x] \ {0} = ⋃_{n≥1} {deg = n} terhitung. (3) Tiap polinomial berderajat n punya paling banyak n akar di ℂ; jadi ℚ̄ = ⋃_{f≠0} Akar(f) terhitung. (4) Karena |ℂ| = 2^{ℵ₀} &gt; ℵ₀, ℂ \ ℚ̄ tak-terhitung dan memuat bilangan transenden. Jika [ℂ : ℚ̄] = d berhingga, |ℂ| = |ℚ̄|^d = ℵ₀, kontradiksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℚ̄ memuat √2, i, ∛5, cos(2π/17), dan semua solusi persamaan aljabar, tetapi π, e, e^π, dan 2^{√2} di ℂ \ ℚ̄. Jadi 'hampir semua' bilangan kompleks transenden. Latihan: Buktikan bahwa jika F medan berhingga atau terhitung, penutup aljabarnya F̄ juga terhitung.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan perbedaan fundamental antara penutup aljabar ℚ̄ dan medan tertutup aljabar besar ℂ; beralih ke sifat normalitas relatif di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 15A dan Bab 16D; dipakai di Bab 19E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ℂ adalah penutup aljabar ℚ karena setiap polinomial di ℚ[x] terpecah di ℂ, padahal ℂ/ℚ juga harus aljabar; mengira bilangan transenden langka, padahal jumlahnya tak-terhitung.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Normalitas relatif</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan perluasan normal, membuktikan kesetaraannya dengan medan pemecah pada kasus berhingga, menguji melalui pembangkit, dan membedah kegagalan ketransitifan.</p>
<details>
<summary><h3>A. Definisi normalitas melalui polinomial taktereduksi</h3></summary>
<p><strong>Catatan:</strong> Perluasan aljabar E/F normal jika setiap polinomial taktereduksi p(x) ∈ F[x] yang punya akar di E terpecah menjadi faktor linear di E[x].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan perluasan normal E/F dan membuktikan ekuivalensinya dengan invariansi atas pembenaman ke penutup aljabar F̄.</p>
<h4>Poin bahasan</h4>
<p>• E/F aljabar dan setiap p taktereduksi di F[x] yang berakar di E terpecah di E[x]; • E/F normal ⇔ setiap σ ∈ Hom_F(E, F̄) memenuhi σ(E) = E; • setiap perluasan berderajat 2 normal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Perluasan aljabar E/F normal jika setiap polinomial taktereduksi p(x) ∈ F[x] yang punya akar di E terpecah sempurna menjadi faktor linear di E[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Untuk α ∈ E, polinomial minimal m_{α,F}(x) berakar α di E; normalitas menuntut semua konjugatnya di E. (2) Setiap σ: E ↪ F̄ atas F mengirim α ke konjugatnya, sehingga σ(E) ⊆ E jika semua konjugat setiap α di E. (3) Jika [E : F] = 2 dan p(x) = x² + bx + c berakar α ∈ E, akar lainnya −b − α ∈ E; jadi E/F normal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: E = ℚ(√2)/ℚ normal. Jika a + b√2 (b ≠ 0) akar polinomial minimalnya, polinomial itu (x − a)² − 2b² dan akar lainnya a − b√2 ∈ E. Sebaliknya ℚ(∛2)/ℚ tidak normal: x³ − 2 taktereduksi, tetapi akar ∛2⋅ω tidak di E ⊆ ℝ. Latihan: Buktikan bahwa E/F normal dan F ⊆ K ⊆ E memaksa E/K normal.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan definisi normalitas relatif dan kriteria pembenaman; keterkaitan dua arah dengan medan pemecah untuk perluasan berhingga dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9C dan Bab 16B; mendasari Bab 17B–E dan teori Galois di Buku 21. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §3; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan normalitas dengan keterpisahan: perluasan murni tak-terpisahkan F(t^{1/p})/F normal karena xᵖ − t = (x − t^{1/p})ᵖ terpecah, tetapi tidak terpisahkan; lupa memeriksa K/F saat menyatakan sifat normal pada menara.</p>
</details>
<details>
<summary><h3>B. Perluasan berhingga normal setara dengan medan pemecah</h3></summary>
<p><strong>Catatan:</strong> Jika E/F normal dan berhingga, tulis E = F(α₁, …, α_k). Tiap polinomial minimal pembangkit terpecah di E, sehingga E medan pemecah hasil kalinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa perluasan berhingga E/F normal jika dan hanya jika E medan pemecah suatu f(x) ∈ F[x].</p>
<h4>Poin bahasan</h4>
<p>• Jika E/F normal, E = F(α₁, …, α_k) menjadi medan pemecah f(x) = ∏ m_{α_i,F}; • jika E medan pemecah f dan p taktereduksi punya akar α ∈ E, perluas isomorfisme F(α) ≅ F(β) ke medan pemecah; • perluasan normal tak-hingga adalah medan pemecah keluarga polinomial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk E/F berhingga, E/F normal jika dan hanya jika E adalah medan pemecah polinomial f(x) ∈ F[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Arah (⇒): tulis E = F(α₁, …, α_k), lalu f(x) = ∏_{i=1}^k m_{α_i,F}(x). Normalitas memastikan tiap m_{α_i,F} terpecah di E[x]; karena akar-akar tersebut bersama α_i membangkitkan E, E adalah medan pemecah f. (2) Arah (⇐): misalkan E medan pemecah f ∈ F[x], dan p taktereduksi punya akar α ∈ E. Untuk akar sembarang β ∈ F̄ dari p, ada isomorfisme τ: F(α) ≅ F(β) atas F. Perluas ke pembenaman φ: F̄ → F̄ yang memetakan E ke dirinya karena φ(f) = f. Maka β = φ(α) ∈ E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: E = ℚ(√2, √3, i) adalah medan pemecah f(x) = (x² − 2)(x² − 3)(x² + 1), dan [E : ℚ] = 8 &lt; ∞. Jadi E/ℚ normal: setiap polinomial taktereduksi di ℚ[x] yang berakar di E terpecah di sana. Latihan: Gunakan teorema ini untuk membuktikan ℚ(ζ_n)/ℚ normal.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan definisi abstrak normalitas dengan objek konkret medan pemecah; contoh negatif klasik kubik real dibahas di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10C, Bab 11A, dan Bab 17A; dipakai di Bab 17C–E dan Bab 18A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira arah (⇐) cukup memeriksa polinomial pembangkit f, bukan semua p taktereduksi di F[x]; melupakan syarat [E : F] &lt; ∞ untuk memakai satu polinomial tunggal, sebab kasus tak-hingga memerlukan keluarga polinomial.</p>
</details>
<details>
<summary><h3>C. Contoh kontra kubik real yang tidak normal</h3></summary>
<p><strong>Catatan:</strong> E = ℚ(∛2) ⊆ ℝ memuat akar real ∛2 dari x³ − 2 ∈ ℚ[x], tetapi tidak memuat akar kompleks ∛2⋅ω dan ∛2⋅ω². Ini contoh kontra klasik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa ℚ(∛2)/ℚ tidak normal dan menjelaskan kegagalan polinomial taktereduksi terpecah di dalamnya.</p>
<h4>Poin bahasan</h4>
<p>• x³ − 2 taktereduksi di ℚ[x] dan berakar ∛2 ∈ ℚ(∛2); • dua akar lainnya punya bagian imajiner tak-nol sehingga tidak di ℝ ⊇ ℚ(∛2); • ada pembenaman σ: ℚ(∛2) ↪ ℂ dengan citra berbeda dari ℚ(∛2).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika E ⊆ ℝ dan f ∈ ℚ[x] taktereduksi punya akar real serta akar tak-real di ℂ, medan ℚ(α_real) tidak normal atas ℚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) x³ − 2 taktereduksi atas ℚ menurut Eisenstein p = 2. (2) α₁ = ∛2 ∈ E = ℚ(∛2) ⊆ ℝ. (3) x³ − 2 = (x − ∛2)(x − ∛2⋅ω)(x − ∛2⋅ω²), dengan ω = (−1 + i√3)/2. (4) Im(∛2⋅ω) = ∛2⋅√3/2 ≠ 0, sehingga dua akar kompleks tidak di E. (5) Jadi x³ − 2 tidak terpecah di E[x], dan E/ℚ tidak normal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℚ(∜2)/ℚ juga tidak normal: x⁴ − 2 punya akar ±∜2 di dalam medan itu, tetapi ±i∜2 tidak real. Sebaliknya untuk f(x) = x³ − 3x − 1 (Bab 10E), semua akar di ℚ(α), sehingga ℚ(α)/ℚ normal. Latihan: Selidiki apakah ℚ(⁵√3)/ℚ normal.</p>
<h4>Batas Cakupan</h4>
<p>Memberikan intuisi geometris-kompleks mengapa submedan real sering gagal normal; pengaitan normalitas dengan sekumpulan pembangkit berhingga dibahas di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10E, Bab 17A, dan Bab 17B; menjadi kontras utama di Bab 17E dan Bab 18A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap perluasan berderajat prima normal karena tidak punya submedan antara; mengira kubik dengan tiga akar real otomatis normal, padahal sifat tersebut tidak cukup untuk menjamin normalitas.</p>
</details>
<details>
<summary><h3>D. Menguji normalitas perluasan berhingga dari pembangkitnya</h3></summary>
<p><strong>Catatan:</strong> Jika E = F(α₁, …, α_k), cukup memastikan polinomial minimal tiap pembangkit terpecah di E[x] untuk menjamin E/F normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dan menerapkan kriteria bahwa E = F(α₁, …, α_k) normal atas F jika tiap m_{α_i,F}(x) terpecah linear di E[x].</p>
<h4>Poin bahasan</h4>
<p>• Jika semua akar tiap m_{α_i,F} di E, E menjadi medan pemecah hasil kalinya; • gunakan Bab 17B tanpa menguji semua elemen E; • terapkan pada pembangkit majemuk seperti √(1 + √2).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk E = F(α₁, …, α_k), cukup memeriksa apakah E memuat semua konjugat pembangkit, bukan setiap elemen E \ F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis E = F(α₁, …, α_k). (2) Tentukan m_i(x) = m_{α_i,F}(x). (3) Uji apakah semua akar tiap m_i di E. (4) Jika ya, E adalah medan pemecah f(x) = ∏_{i=1}^k m_i(x), sehingga normal atas F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil α = √(1 + √2) dan E = ℚ(α). Polinomial minimalnya x⁴ − 2x² − 1; akar-akarnya ±√(1 + √2) dan ±i√(√2 − 1). Karena E ⊆ ℝ, akar imajiner tak ada di E, sehingga E/ℚ tidak normal. Sebaliknya E' = ℚ(α, i√(√2 − 1)) = ℚ(α, i) memuat keempat akar dan normal atas ℚ. Latihan: Buktikan ℚ(√(2 + √2))/ℚ normal berderajat 4 dengan memeriksa apakah √(2 − √2) = √2 / √(2 + √2) di dalamnya.</p>
<h4>Batas Cakupan</h4>
<p>Menyediakan uji praktis normalitas melalui himpunan pembangkit saja; kegagalan sifat ketransitifan pada menara normal dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 17B; dipakai di Bab 18A dan Bab 19C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira E = F(α, β) normal jika F(α)/F dan E/F(α) normal; syaratnya m_{β,F} harus terpecah di E, bukan sekadar m_{β,F(α)}.</p>
</details>
<details>
<summary><h3>E. Normalitas tidak bersifat transitif pada menara medan</h3></summary>
<p><strong>Catatan:</strong> ℚ ⊆ ℚ(√2) ⊆ ℚ(∜2) punya dua langkah berderajat 2 yang normal, tetapi ℚ(∜2)/ℚ berderajat 4 tidak normal karena x⁴ − 2 punya akar ±i∜2 di luar ℝ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dengan contoh bahwa L/E normal dan E/F normal tidak menjamin L/F normal.</p>
<h4>Poin bahasan</h4>
<p>• [ℚ(√2) : ℚ] = 2, sehingga ℚ(√2)/ℚ normal; • [ℚ(∜2) : ℚ(√2)] = 2, sehingga langkah kedua normal; • ℚ(∜2)/ℚ tidak normal karena x⁴ − 2 punya akar ±i∜2 yang tidak di ℚ(∜2).</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam F ⊆ E ⊆ L: (1) L/F normal memaksa L/E normal; L/F normal tidak menjamin E/F normal, misalnya ℚ(∛2) dalam medan pemecah ℚ(∛2, ω); (3) E/F dan L/E normal tidak menjamin L/F normal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) ℚ ⊆ ℚ(√2) ⊆ ℚ(∜2) ⊆ ℝ. (2) [ℚ(√2) : ℚ] = 2, sehingga langkah pertama normal. (3) Karena ∜2 ∉ ℚ(√2), x² − √2 tidak berakar di ℚ(√2), dan [ℚ(∜2) : ℚ(√2)] = 2; langkah kedua juga normal. (4) Polinomial minimal ∜2 atas ℚ ialah x⁴ − 2, yang punya akar ±i∜2 di luar ℝ, sehingga ℚ(∜2)/ℚ tidak normal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pembenaman σ: ℚ(√2) → ℚ(√2) dengan σ(√2) = −√2 mengubah x² − √2 menjadi x² + √2, yang akarnya ±i∜2 tidak di ℚ(∜2). Jadi agar L/F normal, L harus memuat bukan hanya akar polinomial minimal atas E, tetapi juga akar yang diperoleh dengan memindahkan koefisien melalui σ ∈ Aut_F(E). Latihan: Berikan menara lain F ⊆ E ⊆ L dengan [E : F] = [L : E] = 2, tetapi L/F tidak normal, dengan medan dasar ℚ(√3) atau √(1 + √2).</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan sifat dasar normalitas relatif beserta jebakan menaranya; bagaimana memperbaiki perluasan tak-normal menjadi penutupan normal terkecil dibahas di Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 17A dan Bab 17D; memotivasi Bab 18A–B dan korespondensi subgrup normal di Buku 21. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap menara perluasan normal selalu menghasilkan perluasan total normal; menyamakan E/F normal dengan L/E normal.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Penutupan normal dan kompositum</h2></summary>
<p><strong>Catatan:</strong> Mengonstruksi penutupan normal terkecil, membuktikan minimalitasnya, serta menganalisis operasi kompositum dua medan beserta batas derajat dan kekekalan normalitasnya.</p>
<details>
<summary><h3>A. Konstruksi penutupan normal di dalam penutup aljabar</h3></summary>
<p><strong>Catatan:</strong> Untuk E/F berhingga, penutupan normal N dapat dibangun sebagai medan pemecah ∏ m_{α_i,F} atau kompositum semua citra σ(E), dengan σ: E ↪ F̄.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi penutupan normal N dari E/F di dalam F̄ melalui polinomial minimal atau konjugat σ(E).</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan penutupan normal N di F̄; • membangun N = ∏_{σ∈Hom_F(E, F̄)} σ(E), yaitu kompositum seluruh citra pembenaman; • untuk E = F(α₁, …, α_k) berhingga, membangun N sebagai medan pemecah ∏ m_{α_i,F}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penutupan normal E/F di dalam F̄ adalah perluasan normal terkecil yang memuat E.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Metode polinomial, jika [E : F] &lt; ∞: tulis E = F(α₁, …, α_k), hitung m_i(x) = m_{α_i,F}(x), lalu ambil medan pemecah f(x) = ∏_{i=1}^k m_i(x) di F̄. (2) Metode pembenaman: ambil N = F(⋃_{σ∈Hom_F(E, F̄)} σ(E)). (3) Setiap τ ∈ Aut_F(F̄) mempermutasikan Hom_F(E, F̄), sehingga τ(N) = N dan N/F normal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk E = ℚ(∛2), m_{α,ℚ}(x) = x³ − 2 dan N = ℚ(∛2, ∛2⋅ω, ∛2⋅ω²) = ℚ(∛2, ω), berderajat 6. Untuk E = ℚ(∜2), N = ℚ(∜2, i), medan pemecah x⁴ − 2, berderajat 8. Latihan: Tentukan penutupan normal dan derajatnya atas ℚ untuk E = ℚ(√(1 + √2)).</p>
<h4>Batas Cakupan</h4>
<p>Membangun penutupan normal secara eksplisit; bukti minimalitas dan sifat universal penutupan normal dirumuskan di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 17B dan Bab 17D; mendasari Bab 18B dan Bab 18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira penutupan normal cukup menambah satu akar kompleks tanpa memeriksa semua konjugat; misalnya, √2 sudah di ℚ(∜2). Jangan samakan penutupan normal N—berderajat hingga bila E/F berhingga—dengan penutup aljabar F̄.</p>
</details>
<details>
<summary><h3>B. Minimalitas dan keunikan penutupan normal</h3></summary>
<p><strong>Catatan:</strong> Setiap perluasan normal M ⊆ F̄ yang memuat E harus memuat semua akar m_{α,F} untuk α ∈ E, sehingga M ⊇ N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan minimalitas penutupan normal N dari E/F serta bahwa [N : F] &lt; ∞ jika E/F berhingga.</p>
<h4>Poin bahasan</h4>
<p>• M/F normal dan E ⊆ M ⊆ F̄ memaksa N ⊆ M; • N adalah irisan semua submedan normal F̄ yang memuat E; • jika [E : F] &lt; ∞, maka [N : F] ≤ [E : F]! &lt; ∞.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penutupan normal N memenuhi E ⊆ N, N/F normal, dan tiap L ⊆ F̄ yang normal atas F serta memuat E berlaku N ⊆ L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil L ⊆ F̄ normal atas F yang memuat E. (2) Untuk tiap α ∈ E, m_{α,F}(x) berakar di L; normalitas membuatnya terpecah di L[x]. (3) Semua konjugat α di L, sehingga σ(E) ⊆ L untuk tiap σ ∈ Hom_F(E, F̄). (4) Maka N = F(⋃ σ(E)) ⊆ L. (5) Jika [E : F] &lt; ∞, tulis E = F(α₁, …, α_k) dengan k berhingga; maka N adalah medan pemecah f(x) = ∏_{i=1}^k m_{α_i,F}(x) yang berderajat hingga menurut Bab 10D (khususnya [N : F] ≤ n! bila E = F(α) sederhana berderajat n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk E = ℚ(∛2), [E : ℚ] = 3 dan N = ℚ(∛2, ω) berderajat 6 = 3!. Setiap medan normal L/ℚ yang memuat ∛2 harus memuat semua akar x³ − 2, sehingga N ⊆ L. Latihan: Buktikan bahwa dua penutupan normal N₁ dan N₂ dari E/F unik hingga E-isomorfisme, yakni isomorfisme yang mengawetkan setiap elemen E.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan karakterisasi minimal penutupan normal; operasi penggabungan dua submedan (kompositum) yang digunakan di baliknya dibahas umum di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10D, Bab 11A, dan Bab 18A; dipakai di Bab 18E dan Bab 19E. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §3; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira penutupan normal selalu terpisahkan atau Galois; jika E/F tak-terpisahkan, N dapat tetap tak-terpisahkan. Jangan lupakan [N : F] &lt; ∞ bila E/F berhingga.</p>
</details>
<details>
<summary><h3>C. Kompositum dua medan di dalam medan induk bersama</h3></summary>
<p><strong>Catatan:</strong> Gabungan E₁ ∪ E₂ umumnya bukan medan; kompositum E₁E₂ adalah submedan terkecil di L yang memuatnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan kompositum E₁E₂ dua submedan dalam medan induk L dan mendeskripsikan elemennya.</p>
<h4>Poin bahasan</h4>
<p>• Menjelaskan mengapa E₁ ∪ E₂ bukan medan; • mendefinisikan E₁E₂ = E₁(E₂) = E₂(E₁) sebagai submedan terkecil L yang memuat E₁ ∪ E₂; • menyatakan elemen E₁E₂ sebagai ∑ a_i b_i bila aljabar atas F, atau hasil bagi dua jumlah tersebut secara umum.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk submedan E₁, E₂ ⊆ L, E₁E₂ adalah irisan semua submedan L yang memuat E₁ ∪ E₂. Jika keduanya perluasan F, E₁E₂ = E₁(E₂) = E₂(E₁).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika E₁ ⊈ E₂ dan E₂ ⊈ E₁, ambil u ∈ E₁ \ E₂ dan v ∈ E₂ \ E₁; u + v ∉ E₁ ∪ E₂. (2) Bentuk E₁[E₂] = {∑_{i=1}^r a_i b_i : a_i ∈ E₁, b_i ∈ E₂}. (3) Jika salah satu perluasan E₁/F atau E₂/F aljabar, misalnya [E₂ : F] &lt; ∞, maka E₁E₂/E₁ aljabar dan E₁[E₂] sudah medan, sehingga E₁E₂ = {∑ a_i b_i}. (4) Umumnya E₁E₂ = Frac(E₁[E₂]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam L = ℝ, ambil E₁ = ℚ(√2), E₂ = ℚ(√3). Gabungannya tidak memuat √2 + √3 maupun √6, sedangkan E₁E₂ = ℚ(√2, √3) = {a + b√2 + c√3 + d√6 : a, b, c, d ∈ ℚ}. Medan induk wajib ditetapkan: dua medan abstrak tanpa pembenaman bersama tidak menentukan kompositum tunggal; di ℂ, dua salinan ℚ(∛2) dan ℚ(∛2⋅ω) menghasilkan derajat 6, sedangkan ℚ(∛2) dengan dirinya sendiri berderajat 3. Latihan: Buktikan u + v ∉ E₁ ∪ E₂ jika u ∈ E₁ \ E₂ dan v ∈ E₂ \ E₁.</p>
<h4>Batas Cakupan</h4>
<p>Mendefinisikan operasi kompositum secara presisi beserta pentingnya medan induk bersama L; batas derajat [E₁E₂ : F] diturunkan di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1D dan Bab 5B; mendasari Bab 18D–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; S. Lang, Algebra Ed. 3 (2002), Bab V §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira E₁E₂ = {ab : a ∈ E₁, b ∈ E₂} atau E₁ ∪ E₂; mengambil kompositum tanpa menetapkan pembenaman keduanya ke medan induk L.</p>
</details>
<details>
<summary><h3>D. Batas atas dan keterbagian derajat kompositum</h3></summary>
<p><strong>Catatan:</strong> Basis E₂/F merentang E₁E₂ atas E₁, sehingga [E₁E₂ : E₁] ≤ [E₂ : F] dan [E₁E₂ : F] ≤ [E₁ : F][E₂ : F].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan [E₁E₂ : F] ≤ [E₁ : F][E₂ : F] dan syarat kesamaan, misalnya gcd([E₁ : F], [E₂ : F]) = 1.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan [E₁E₂ : E₁] ≤ [E₂ : F] dengan basis E₂/F; • menerapkan hukum menara; • membuktikan kesamaan derajat bila kedua derajat koprima.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan berhingga E₁/F dan E₂/F dalam L, [E₁E₂ : F] ≤ [E₁ : F][E₂ : F], serta lcm([E₁ : F], [E₂ : F]) ∣ [E₁E₂ : F].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Misalkan {v₁, …, v_m} basis E₂/F, m = [E₂ : F]. Karena setiap elemen E₂ adalah kombinasi F-linear v_j, E₁[E₂] direntang atas E₁ oleh v₁, …, v_m. (2) Maka [E₁E₂ : E₁] ≤ [E₂ : F]. (3) Hukum menara memberi [E₁E₂ : F] = [E₁E₂ : E₁][E₁ : F] ≤ [E₁ : F][E₂ : F]. (4) Kedua derajat [E_i : F] membagi [E₁E₂ : F], sehingga lcm-nya juga membagi derajat itu. (5) Jika gcd kedua derajat 1, lcm sama dengan hasil kalinya, maka [E₁E₂ : F] = [E₁ : F][E₂ : F].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: E₁ = ℚ(∛2) berderajat 3 dan E₂ = ℚ(√2) berderajat 2. Karena gcd(3, 2) = 1, [E₁E₂ : ℚ] = 3⋅2 = 6 tanpa menguji ketaktereduksian x³ − 2 atas E₂. Sebaliknya ℚ(∛2) dan ℚ(∛2⋅ω) berderajat 3, tetapi kompositumnya ℚ(∛2, ω) berderajat 6 &lt; 9, meskipun irisan keduanya ℚ. Jadi E₁ ∩ E₂ = F tidak cukup bila perluasan tidak normal. Latihan: Hitung [ℚ(√2, ⁵√3) : ℚ] menggunakan kriteria koprima.</p>
<h4>Batas Cakupan</h4>
<p>Memberikan batas atas dan syarat koprima bagi derajat kompositum; pewarisan sifat normalitas oleh kompositum dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7C dan Bab 18C; mendasari Bab 18E dan Bab 19B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; S. Lang, Algebra Ed. 3 (2002), Bab V §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap E₁ ∩ E₂ = F selalu menjamin [E₁E₂ : F] = [E₁ : F][E₂ : F]. Contohnya ℚ(∛2) ∩ ℚ(∛2⋅ω) = ℚ, tetapi derajat kompositumnya 6, bukan 9; syarat irisan cukup jika minimal salah satu perluasan normal/Galois. Jangan lupa lcm selalu membagi derajat kompositum.</p>
</details>
<details>
<summary><h3>E. Kompositum dari dua perluasan normal tetap normal</h3></summary>
<p><strong>Catatan:</strong> Jika E₁/F dan E₂/F normal di F̄, setiap σ ∈ Aut_F(F̄) mengawetkan keduanya, sehingga σ(E₁E₂) = E₁E₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kompositum E₁E₂ dan irisan E₁ ∩ E₂ dari dua perluasan normal atas F tetap normal.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan σ(E_i) = E_i tiap σ ∈ Aut_F(F̄); • membuktikan σ(E₁E₂) = σ(E₁)σ(E₂) = E₁E₂; • membuktikan irisan normal dengan cara serupa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan aljabar E₁, E₂ ⊆ F̄ atas F, jika keduanya normal, maka E₁E₂/F dan (E₁ ∩ E₂)/F normal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti pembenaman: (1) Ambil σ ∈ Aut_F(F̄), atau pembenaman E₁E₂ ↪ F̄ yang diperluas ke F̄ lewat Bab 16A. (2) Normalitas memberi σ(E₁) = E₁ dan σ(E₂) = E₂. (3) Maka σ(E₁E₂) = σ(E₁)σ(E₂) = E₁E₂ dan σ(E₁ ∩ E₂) = σ(E₁) ∩ σ(E₂) = E₁ ∩ E₂. (4) Berdasarkan Bab 17A, kompositum dan irisan normal atas F. Alternatif: jika E₁ dan E₂ medan pemecah f₁ dan f₂, E₁E₂ adalah medan pemecah f₁f₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: E₁ = ℚ(√2, √3) adalah medan pemecah (x² − 2)(x² − 3); E₂ = ℚ(∛2, ω) medan pemecah x³ − 2. Jadi E₁E₂ = ℚ(√2, √3, ∛2, ω) normal atas ℚ, medan pemecah hasil kali kedua polinomial, dan derajatnya membagi 4⋅6 = 24. Karena irisan keduanya ℚ dan keduanya Galois, derajat kompositum tepat 24. Latihan: Buktikan bahwa jika E₁ dan E₂ medan pemecah f₁ dan f₂ atas F, E₁E₂ adalah medan pemecah f₁f₂.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan struktur aljabar operasi normalitas (ditutup di bawah kompositum dan irisan); seluruh alat Buku 20 disintesis dalam lima dossier terapan di Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 17A–B dan Bab 18C–D; menjadi jembatan ke kisi submedan Galois pada Buku 21. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab V §3; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Menguji semua polinomial taktereduksi p ∈ F[x] satu per satu alih-alih memakai medan pemecah f₁f₂ atau automorfisme σ ∈ Aut_F(F̄); lupa bahwa kompositum dua perluasan tidak normal, misalnya ℚ(∛2) dan ℚ(∛2⋅ω), bisa kebetulan normal.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Sintesis konstruksi perluasan</h2></summary>
<p><strong>Catatan:</strong> Menyusun dossier lengkap untuk perluasan kuadratik, bikwadratik, uji normalitas, perluasan tak-terpisahkan, dan audit istilah penutupan menuju Teori Galois di Buku 21.</p>
<details>
<summary><h3>A. Dossier lengkap perluasan kuadratik</h3></summary>
<p><strong>Catatan:</strong> Dossier perluasan kuadratik F(√d)/F merangkum polinomial minimal, model kuosien, basis, invers, pembenaman, keterpisahan, dan normalitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dossier konstruksi dan analisis F(√d)/F, termasuk kasus berkarakteristik 2.</p>
<h4>Poin bahasan</h4>
<p>• Menetapkan polinomial minimal m_{α,F}(x) dan model F[x]/(m); • menghitung derajat 2, basis {1, α}, dan invers; • menentukan jumlah pembenaman, keterpisahan, dan normalitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dossier Konstruksi Perluasan memuat 6 komponen: (1) polinomial minimal dan uji ketaktereduksian, (2) model kuosien, (3) derajat dan basis, (4) invers, (5) pembenaman ke F̄, (6) keterpisahan dan normalitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Template kuadratik: (1) Jika char(F) ≠ 2 dan d ∈ F \ F², p(x) = x² − d taktereduksi dan terpisahkan karena p'(x) = 2x ≠ 0. (2) F[x]/(x² − d) ≅ F(√d), berderajat 2 dengan basis {1, √d}. (3) (a + b√d)⁻¹ = (a − b√d)/(a² − b²d); penyebut tak-nol karena d ∉ F². (4) Ada tepat 2 F-pembenaman, √d ↦ ±√d; medan ini medan pemecah x² − d dan normal. (5) Jika char(F) = 2, bedakan kasus terpisahkan x² + x + c dan tak-terpisahkan x² − t.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh dossier ℚ(√7)/ℚ: (1) m(x) = x² − 7 taktereduksi menurut Eisenstein p = 7. (2) ℚ[x]/(x² − 7) ≅ ℚ(√7), berderajat 2 dengan basis {1, √7}. (3) (3 + 2√7)⁻¹ = (3 − 2√7)/(9 − 28) = (−3 + 2√7)/19. (4) m'(x) = 2x dan gcd(m, m') = 1; ada 2 pembenaman ke ℂ, √7 ↦ ±√7. (5) x² − 7 terpecah di ℚ(√7), yang normal dan adalah penutupan normalnya. Latihan: Susun dossier 6 komponen untuk 𝔽₂[x]/(x² + x + 1) atas 𝔽₂.</p>
<h4>Batas Cakupan</h4>
<p>Mengintegrasikan seluruh alur kerja Buku 20 pada kasus berderajat 2; kasus berderajat 4 dua pembangkit disintesis di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 4, Bab 5, Bab 6, Bab 12, dan Bab 17A; menjadi contoh pembuka bagi Buku 21. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.1; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 21.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan kasus char(F) = 2 saat menganalisis x² − d; lupa memastikan penyebut a² − b²d ≠ 0, yang bergantung pada d ∉ F².</p>
</details>
<details>
<summary><h3>B. Dossier lengkap perluasan bikwadratik</h3></summary>
<p><strong>Catatan:</strong> Dossier bikwadratik merangkum uji a, b, ab ∉ F², basis produk berderajat 4, pembangkit γ = √a + √b, kompositum, dan normalitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dossier ℚ(√a, √b)/ℚ yang mengaitkan basis, pembangkit tunggal, derajat, kompositum, dan normalitas.</p>
<h4>Poin bahasan</h4>
<p>• Memeriksa a, b, ab ∉ ℚ² dan memperoleh basis {1, √a, √b, √(ab)}; • membangun γ = √a + √b dan polinomial minimal kuartik; • membuktikan K normal sebagai medan pemecah (x² − a)(x² − b).</p>
<h4>Definisi &amp; notasi</h4>
<p>Perluasan bikwadratik K = ℚ(√a, √b) adalah kompositum perluasan kuadratik independen E₁ = ℚ(√a) dan E₂ = ℚ(√b) atas ℚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa a, b, ab ∉ ℚ² (Bab 8B), sehingga E₁ ∩ E₂ = ℚ dan [K : ℚ] = 4. (2) Basis produknya {1, √a, √b, √(ab)} (Bab 8C). (3) Ambil γ = √a + √b (Bab 8D); K = ℚ(γ), dengan polinomial minimal f(x) = x⁴ − 2(a + b)x² + (a − b)², taktereduksi karena derajatnya 4 (Bab 8E). (4) Di char 0, f terpisahkan dan ada 4 pembenaman K ↪ ℂ, dengan √a ↦ ±√a dan √b ↦ ±√b. (5) K adalah medan pemecah (x² − a)(x² − b), jadi normal atas ℚ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh dossier ℚ(√3, √5)/ℚ: 3, 5, 15 bukan kuadrat di ℚ, jadi [K : ℚ] = 4 dengan basis {1, √3, √5, √15}. Untuk γ = √3 + √5, γ⁻¹ = (√5 − √3)/2; maka √3, √5 ∈ ℚ(γ), K = ℚ(γ), dan m_{γ,ℚ}(x) = x⁴ − 16x² + 4 taktereduksi. Ada 4 pembenaman ke ℝ dan K normal atas ℚ. Tiga submedan berderajat 2 ialah ℚ(√3), ℚ(√5), ℚ(√15). Latihan: Susun dossier lengkap 6 komponen untuk ℚ(√2, i)/ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Menyatukan teknik dua pembangkit kuadratik, elemen primitif, kompositum, dan normalitas dalam satu dossier koheren; kisi subgrup V₄ dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 7, Bab 8, Bab 17B, dan Bab 18C–E; menjadi studi kasus klasik di Buku 21. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.2; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ℚ(√a, √b) tidak normal karena berderajat 4, padahal akar ±√a dan ±√b di K; menyangka γ = √(ab) juga pembangkit tunggal.</p>
</details>
<details>
<summary><h3>C. Dossier uji normalitas dan penutupan normal</h3></summary>
<p><strong>Catatan:</strong> Diagnosis ketaknormalan melalui akar taktereduksi yang hilang atau pembenaman yang keluar dari E, lalu membangun penutupan normal N berderajat minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan audit normalitas perluasan aljabar berhingga E/F dan membangun penutupan normal N serta membandingkan derajatnya.</p>
<h4>Poin bahasan</h4>
<p>• Menguji semua konjugat pembangkit E atas F; • menunjukkan ketaknormalan dengan konjugat di luar E; • mengonstruksi N dan menghitung [N : F] serta [N : E].</p>
<h4>Definisi &amp; notasi</h4>
<p>Audit normalitas perluasan berhingga E/F menetapkan Normal ([N : E] = 1) atau Tak-Normal ([N : E] &gt; 1), disertai konstruksi N dan perbandingan [E : F] dengan [N : F].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis E = F(α₁, …, α_k) dan polinomial minimal m_i = m_{α_i,F}. (2) Cari semua akar m_i di F̄. (3) Jika semua akar di E, E normal dan N = E. (4) Jika ada β ∉ E, β menjadi saksi ketaknormalan; setara dengan pembenaman σ: E ↪ F̄ yang membawa α_i ke β. (5) Bentuk N = E(semua akar m_i yang belum ada), lalu hitung [N : F] = [N : E][E : F].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh E = ℚ(⁴√3): m(x) = x⁴ − 3 taktereduksi menurut Eisenstein p = 3, sehingga [E : ℚ] = 4. Akarnya ±⁴√3 dan ±i⁴√3; karena E ⊆ ℝ, i⁴√3 ∉ E dan E/ℚ tidak normal. Penutupan normal N = ℚ(⁴√3, i), dengan [N : E] = 2 dan [N : ℚ] = 8. Latihan: Audit normalitas dan bangun penutupan normal atas ℚ untuk E = ℚ(∛5) serta E = ℚ(√(2 + √2)).</p>
<h4>Batas Cakupan</h4>
<p>Menstandarkan prosedur pengujian normalitas dan konstruksi penutupan normal; analisis grup simetri pada penutupan normal (seperti D₄ untuk ℚ(∜3, i)) dilanjutkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 10, Bab 17A–E, dan Bab 18A–B; mengantar ke teori Galois Buku 21. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; S. Lang, Algebra Ed. 3 (2002), Bab V §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [N : E] selalu [E : F] − 1; lupa memastikan N memuat semua akar seluruh m_i, bukan sekadar satu akar tambahan.</p>
</details>
<details>
<summary><h3>D. Dossier perluasan tak-terpisahkan</h3></summary>
<p><strong>Catatan:</strong> Dossier atas 𝔽_p(t) merangkum Frobenius yang tidak surjektif, ketaktereduksian xᵖ − t, akar berulang, dan [E : F]_s = 1 &lt; p = [E : F].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dossier perluasan tak-terpisahkan yang membandingkan akar, turunan formal, derajat keterpisahan, dan normalitas.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan koefisien bukan pangkat ke-p di F; • membuktikan ketaktereduksian f(x) = g(xᵖ) dan f'(x) = 0; • menghitung [E : F], [E : F]_s, [E : F]_i, dan normalitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan tak-terpisahkan atas medan berkarakteristik p, [E : F] = [E : F]_s ⋅ [E : F]_i, dengan [E : F]_s = |Hom_F(E, F̄)| dan [E : F]_i = p^e, e ≥ 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan char(F) = p dan Frobenius tidak surjektif pada koefisien penentu, misalnya t ∉ Fᵖ. (2) Verifikasi f taktereduksi dan f'(x) = 0. (3) Faktorkan f menjadi pangkat ke-p^e di medan pemecah. (4) Hitung [E : F]_s &lt; [E : F] dan [E : F]_i = [E : F]/[E : F]_s. (5) Catat normalitas: perluasan murni tak-terpisahkan selalu normal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh E = 𝔽₃(t^{1/3}, u) atas F = 𝔽₃(t), dengan u² + 1 = 0. Di 𝔽₃, −1 = 2 bukan kuadrat, jadi x² + 1 taktereduksi dan terpisahkan, sehingga E_s = F(u) berderajat 2. Atas E_s, t bukan pangkat tiga; x³ − t taktereduksi dan murni tak-terpisahkan. Maka [E : F] = 6, [E : F]_s = 2, dan [E : F]_i = 3. E adalah medan pemecah (x² + 1)(x³ − t), jadi normal meskipun tidak terpisahkan. Latihan: Susun dossier untuk F = 𝔽₂(t) dan E = 𝔽₂(t^{1/2}, t^{1/4}).</p>
<h4>Batas Cakupan</h4>
<p>Merangkum seluruh sifat patologis namun konsisten dari perluasan tak-terpisahkan di karakteristik p; mengakhiri pembahasan tak-terpisahkan sebelum audit istilah penutup di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 12, Bab 13, Bab 14, dan Bab 17B; melengkapi prasyarat teori Galois umum. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; S. Lang, Algebra Ed. 3 (2002), Bab V §6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira perluasan tak-terpisahkan otomatis tidak normal; x³ − t terpecah menjadi (x − t^{1/3})³ di 𝔽₃(t^{1/3}). Jangan pula mengira perluasan campuran tidak punya bagian terpisahkan nontrivial E_s.</p>
</details>
<details>
<summary><h3>E. Audit istilah penutupan dan transisi ke Buku 21</h3></summary>
<p><strong>Catatan:</strong> Bedakan F(S), penutupan normal N, penutupan aljabar relatif Ā_E(F), dan penutup aljabar mutlak F̄ melalui sifat universal dan minimalitasnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan medan yang dibangkitkan, penutupan normal, penutupan aljabar relatif, dan penutup aljabar mutlak sebagai bekal Teori Galois.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan F(S), N(E/F), Ā_E(F), dan F̄; • menjelaskan minimalitas atau universalitasnya; • menunjukkan penutupan relatif di ℝ, yaitu ℚ̄ ∩ ℝ, bukan penutup aljabar mutlak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Empat objek: (1) F(S), submedan terkecil yang memuat F ∪ S; (2) N(E/F), perluasan normal terkecil atas F di F̄ yang memuat E; (3) Ā_E(F), submedan terbesar E yang aljabar atas F; (4) F̄, perluasan aljabar atas F yang tertutup aljabar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit konsep: (1) Tentukan apakah ingin menutup atas operasi medan (F(S)), semua konjugat akar atas F (N(E/F)), semua elemen aljabar di E (Ā_E(F)), atau semua polinomial di F̄[x] (F̄). (2) Untuk pembangkit berhingga, F(α) dan N(F(α)/F) berhingga (derajat penutupan normal ≤ deg(m)!), sedangkan Ā_ℂ(ℚ) = ℚ̄ dan F̄ tak hingga, kecuali F sudah tertutup aljabar. (3) Perluasan berhingga yang normal dan terpisahkan, seperti N(E/F) di char 0 atau atas medan hingga, disebut perluasan Galois.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh audit untuk F = ℚ dan α = ∛2 ∈ ℝ ⊆ ℂ: (1) ℚ(∛2) berderajat 3 dan tidak normal. (2) Penutupan normal N = ℚ(∛2, ω) berderajat 6, normal dan terpisahkan. (3) Penutupan relatif di ℝ ialah ℚ̄ ∩ ℝ, tak hingga dan aljabar atas ℚ, tetapi tidak memuat i sehingga x² + 1 tidak berakar di dalamnya. (4) Penutup aljabar mutlak ℚ̄ tak hingga dan tertutup aljabar, tetapi ℚ̄ ⊊ ℂ. Latihan: Ulangi audit untuk F = 𝔽₂(t) dan α = t^{1/2}.</p>
<h4>Batas Cakupan</h4>
<p>Menutup seluruh rangkaian Buku 20 tentang konstruksi perluasan medan, kedalaman derajat, keterpisahan, normalitas, dan penutup aljabar; studi grup Galois Gal(E/F), korespondensi Galois, dan keterpecahan polinomial dimulai pada Buku 21 Bab 1A.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis Bab 1D, Bab 15E, Bab 16D–E, Bab 17, dan Bab 18A–B; hasilnya dipakai langsung pada Buku 21 Bab 1A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 21 §21.1.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan penutupan normal untuk satu perluasan atas F dengan penutup aljabar untuk seluruh polinomial; mengira penutupan aljabar relatif di ℝ adalah penutup aljabar mutlak bagi ℚ.</p>
</details>
</details>
