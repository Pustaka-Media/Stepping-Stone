<h1>Teori Galois: Kaitan Medan, Grup, dan Keterpecahan Persamaan</h1>
<h2>Daftar Bab Buku 21</h2>
<details>
<summary><h2>Bab 1: Automorfisme yang menjaga medan dasar</h2></summary>
<p><strong>Catatan:</strong> Batas: korespondensi Galois, medan tetap, dan penerapannya pada solvabilitas persamaan. Konstruksi dasar medan dibahas di Buku 20; struktur khusus medan hingga di Buku 22. Nilai pada pembangkit mengunci automorfisme, namun eksistensi peta baru tetap harus dibuktikan.</p>
<details>
<summary><h3>A. Grup automorfisme atas medan dasar</h3></summary>
<p><strong>Catatan:</strong> Inti: komposisi fungsi bijektif yang mengawetkan F titik demi titik membentuk subgrup dari grup simetri E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa himpunan Aut_F(E) semua F-automorfisme pada E membentuk grup terhadap komposisi fungsi.</p>
<h4>Poin bahasan</h4>
<p>• Memeriksa identitas id_E, ketertutupan komposisi σ ∘ τ, dan balikan σ⁻¹; • Memverifikasi setiap elemen menjaga F titik demi titik; • Membedakan Aut_F(E) dari grup seluruh bijeksi E</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan medan E/F, automorfisme E adalah isomorfisme medan σ: E → E. Grup Aut_F(E) = {σ ∈ Aut(E) : σ(c) = c ∀c ∈ F}, dengan operasi komposisi (σ ∘ τ)(x) = σ(τ(x)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Identitas id_E(x) = x adalah homomorfisme bijektif dan id_E(c) = c ∀c ∈ F. (2) Jika σ, τ ∈ Aut_F(E), maka (σ ∘ τ)(c) = σ(τ(c)) = σ(c) = c dan σ ∘ τ bijektif serta homomorfisme. (3) Jika σ ∈ Aut_F(E), maka σ⁻¹ homomorfisme bijektif dan σ⁻¹(c) = σ⁻¹(σ(c)) = c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ℂ/ℝ, konjugasi kompleks σ(a + bi) = a − bi memenuhi σ(x) = x ∀x ∈ ℝ, σ(z + w) = σ(z) + σ(w), σ(zw) = σ(z)σ(w), dan σ ∘ σ = id_ℂ. Jadi Aut_ℝ(ℂ) memuat {id_ℂ, σ} (berorde 2). Latihan: Buktikan bahwa untuk setiap perluasan E/ℚ, setiap automorfisme σ ∈ Aut(E) otomatis menjaga ℚ titik demi titik, sehingga Aut_ℚ(E) = Aut(E).</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas struktur grup Aut_F(E) sebagai subgrup Aut(E); pembatasan ke perluasan berhingga Galois dibahas pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Buku 20 Bab 19E; hasilnya dipakai di Bab 1B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Aut_F(E) mencakup semua bijeksi himpunan E yang menjaga F (lupa syarat homomorfisme penjumlahan dan perkalian); keliru urutan komposisi saat grup tak-abelian.</p>
</details>
<details>
<summary><h3>B. Permutasi akar polinomial oleh automorfisme</h3></summary>
<p><strong>Catatan:</strong> Inti: karena σ menjaga koefisien di F, persamaan f(α) = 0 diangkut menjadi f(σ(α)) = 0, sehingga σ mempermutasikan himpunan akar f di E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa setiap σ ∈ Aut_F(E) memetakan akar polinomial f(x) ∈ F[x] ke akar lain dari f(x) di dalam E.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan σ|_F = id_F untuk mempertahankan koefisien f; • Membuktikan f(α) = 0 ⇒ f(σ(α)) = 0; • Menyimpulkan pembatasan σ ke himpunan akar Akar_E(f) bersifat bijektif</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = ∑_{i=0}^n a_i xⁱ ∈ F[x] dan α ∈ E, Akar_E(f) = {β ∈ E : f(β) = 0}. Peta σ ∈ Aut_F(E) bekerja pada himpunan akar ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis 0 = σ(0) = σ(∑_{i=0}^n a_i αⁱ). (2) Gunakan sifat homomorfisme σ: 0 = ∑ σ(a_i) σ(α)ⁱ. (3) Karena a_i ∈ F dan σ|_F = id_F, σ(a_i) = a_i, sehingga ∑ a_i σ(α)ⁱ = f(σ(α)) = 0. (4) Karena σ injektif dan Akar_E(f) berhingga, σ|Akar_E(f) adalah permutasi pada himpunan berhingga tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk f(x) = x⁴ − 5x² + 6 = (x² − 2)(x² − 3) ∈ ℚ[x] di E = ℚ(√2, √3), setiap σ ∈ Aut_ℚ(E) wajib memetakan √2 ke ±√2 (akar x² − 2, bukan ke ±√3!) dan √3 ke ±√3 karena polinomial minimal masing-masing terjaga. Latihan: Jika α ∈ E akar polinomial taktereduksi p(x) ∈ F[x] dan σ ∈ Aut_F(E), buktikan σ(α) tetap akar p(x) meskipun f(x) di atas tereduksi.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi aksi σ pada himpunan akar f di dalam E; pembenaman grup Aut_F(E) ke grup simetri S_n dibahas sistematis pada Bab 12A.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A; mendasari Bab 1C–D dan Bab 12A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §48.</p>
<h4>Kesalahan umum</h4>
<p>Mengira σ dapat menukar akar polinomial taktereduksi p₁ dengan akar p₂ ≠ p₁ yang berderajat sama; lupa bahwa jika f tak punya semua akarnya di E, permutasi hanya terjadi di Akar_E(f).</p>
</details>
<details>
<summary><h3>C. Automorfisme terkunci oleh citra pembangkit</h3></summary>
<p><strong>Catatan:</strong> Inti: karena E = F(S), dua automorfisme yang sepakat pada S harus sepakat di seluruh E, meski pilihan citra pada S tidak otomatis selalu sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa setiap σ ∈ Aut_F(E) ditentukan secara tunggal oleh citra himpunan pembangkit S dari E = F(S), serta menghitung batas atas |Aut_F(E)|.</p>
<h4>Poin bahasan</h4>
<p>• Menunjukkan himpunan titik temu {x ∈ E : σ₁(x) = σ₂(x)} adalah submedan memuat F ∪ S; • Menyimpulkan σ₁|_S = σ₂|_S ⇒ σ₁ = σ₂; • Membatasi |Aut_F(F(α))| ≤ jumlah akar m_{α,F} di F(α)</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika E = F(α₁, …, α_k), himpunan {α₁, …, α_k} adalah pembangkit atas F. Untuk σ₁, σ₂ ∈ Aut_F(E), ekualizernya adalah Eq(σ₁, σ₂) = {x ∈ E : σ₁(x) = σ₂(x)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Verifikasi Eq(σ₁, σ₂) adalah submedan E yang memuat F. (2) Jika σ₁(α_i) = σ₂(α_i) untuk semua i, maka S ⊆ Eq(σ₁, σ₂), sehingga F(S) = E ⊆ Eq(σ₁, σ₂) ⇒ σ₁ = σ₂. (3) Untuk kasus sederhana E = F(α), nilai σ(α) harus salah satu akar m_{α,F}(x) di E, sehingga |Aut_F(F(α))| ≤ |Akar_E(m_{α,F})| ≤ deg(m_{α,F}).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(∜2), pembangkitnya α = ∜2 dengan m_{α,ℚ}(x) = x⁴ − 2. Akar x⁴ − 2 di ℂ adalah ±∜2, ±i∜2, tetapi hanya +∜2 dan −∜2 yang berada di E ⊆ ℝ. Maka |Aut_ℚ(ℚ(∜2))| ≤ 2; memang hanya ada id dan σ(∜2) = −∜2 (orde 2, bukan 4). Latihan: Buktikan bahwa untuk E = ℚ(√2, √3), |Aut_ℚ(E)| ≤ 4 hanya dari aksi pada dua pembangkit √2 dan √3.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan ketunggalan dan batas atas jumlah automorfisme lewat pembangkit; bukti eksistensi pemetaan baru antar-akar dibahas pada Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1B dan Buku 20 Bab 9D; mendasari Bab 1D dan Bab 2A. Rujukan: J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §48; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 32.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap permutasi akar-akar m_{α_i,F} otomatis mendefinisikan automorfisme sah tanpa mengecek relasi aljabar antar-pembangkit (misal pada ℚ(√2, √3, √6), citra √6 terkunci oleh citra √2⋅√3).</p>
</details>
<details>
<summary><h3>D. Kubik real hanya punya satu automorfisme</h3></summary>
<p><strong>Catatan:</strong> Inti: E = ℚ(∛2) ⊆ ℝ hanya memuat satu akar real dari x³ − 2, memaksa σ(∛2) = ∛2 dan Aut_ℚ(ℚ(∛2)) = {id}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan secara lengkap bahwa |Aut_ℚ(ℚ(∛2))| = 1 meskipun [ℚ(∛2) : ℚ] = 3, dan membandingkannya dengan medan pemecah kubik.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan seluruh akar x³ − 2 di ℂ: ∛2, ∛2⋅ω, ∛2⋅ω²; • Membuktikan hanya ∛2 yang berada di ℝ ⊇ ℚ(∛2); • Menyimpulkan Aut_ℚ(ℚ(∛2)) = {id} sehingga 1 &lt; 3 = [ℚ(∛2) : ℚ]</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan E = ℚ(∛2) ⊆ ℝ, polinomial minimal pembangkitnya adalah m_{∛2,ℚ}(x) = x³ − 2, sedangkan akar primitif kubik satuan adalah ω = (−1 + i√3)/2 ∉ ℝ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Misalkan σ ∈ Aut_ℚ(ℚ(∛2)). (2) Berdasarkan Bab 1B, σ(∛2) harus menjadi akar x³ − 2 di dalam ℚ(∛2). (3) Karena ℚ(∛2) ⊆ ℝ dan akar lain ∛2⋅ω, ∛2⋅ω² memiliki bagian imajiner ±∛2⋅√3/2 ≠ 0, keduanya ∉ ℚ(∛2). (4) Maka σ(∛2) = ∛2; berdasarkan Bab 1C, σ = id.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk u = 1 + 2∛2 − 5∛4 ∈ ℚ(∛2), satu-satunya citra yang mungkin di bawah automorfisme ℚ(∛2) adalah dirinya sendiri. Sebaliknya, pada medan pemecahnya L = ℚ(∛2, ω), ketiga akar ada di L sehingga |Aut_ℚ(L)| = 6 = [L : ℚ]. Latihan: Tentukan |Aut_ℚ(ℚ(⁵√3))| dan jelaskan mengapa kondisi E ⊆ ℝ berderajat ganjil sering memaksa grup automorfismenya trivial.</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan contoh kontra klasik kegagalan |Aut_F(E)| = [E : F] akibat ketidaknormalan; syarat kesamaan |Aut_F(E)| = [E : F] dirumuskan pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1B–C dan Buku 20 Bab 17C; memotivasi Bab 2E dan Bab 6. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [E : F] = 3 selalu menghasilkan grup automorfisme berorde 3 (padahal berlaku hanya bila E/F normal dan terpisahkan); menganggap √(-3) bisa dibentuk di dalam ℚ(∛2).</p>
</details>
<details>
<summary><h3>E. Invariansi himpunan versus penahanan titik demi titik</h3></summary>
<p><strong>Catatan:</strong> Inti: σ(K) = K (submedan K stabil/invarian sebagai himpunan) jauh lebih lemah daripada σ|_K = id_K (menjaga K titik demi titik); kelak hanya yang kedua mendefinisikan Gal(E/K), sedangkan yang pertama memberi subgrup normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan kondisi σ(K) = K (invariansi himpunan) dari σ|_K = id_K (penahanan titik demi titik) untuk submedan antara F ⊆ K ⊆ E.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan σ(K) = K (invarian) vs σ(x) = x ∀x ∈ K (fixed pointwise); • Memberi contoh σ(K) = K dengan σ|_K ≠ id_K; • Menghubungkan kedua kondisi dengan subgrup normal dan korespondensi Galois</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk submedan K ⊆ E dan σ ∈ Aut(E): (i) σ menahan K titik demi titik (fixes K pointwise) bila σ(k) = k ∀k ∈ K; (ii) σ menginvariankan K (stabilizes K) bila σ(K) = K sebagai himpunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji penahanan titik demi titik: hitung σ(α) untuk pembangkit K; wajib σ(α) = α. (2) Uji invariansi himpunan: untuk tiap pembangkit α ∈ K, periksa apakah σ(α) ∈ K (dan untuk inversnya σ⁻¹(α) ∈ K, otomatis bila [K : F] &lt; ∞). (3) Jelas penahanan titik demi titik ⇒ invariansi himpunan, tetapi tidak sebaliknya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(√2, √3) dengan K = ℚ(√2), tinjau τ ∈ Aut_ℚ(E) yang mengirim √2 ↦ −√2 dan √3 ↦ √3. Jelas τ(a + b√2) = a − b√2 ∈ K, sehingga τ(K) = K (K invarian!). Namun τ(√2) = −√2 ≠ √2, sehingga τ ∉ Aut_K(E). Sebaliknya, σ(√2) = √2, σ(√3) = −√3 berada di Aut_K(E). Latihan: Di E = ℚ(∛2, ω) dan K = ℚ(∛2), cari τ ∈ Aut_ℚ(E) yang TIDAK menginvariankan K (yakni τ(K) ≠ K).</p>
<h4>Batas Cakupan</h4>
<p>Memperjelas pembedaan konseptual dua aksi pada submedan; perannya dalam teorema submedan normal dan grup kuosien dibahas penuh pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A–C; menjadi kunci pemahaman Bab 7A–B dan Bab 9B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; S. Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira σ(K) = K berarti σ ∈ Aut_K(E) (terbalik: syarat Aut_K(E) adalah σ(k) = k ∀k ∈ K, sedangkan σ(K) = K ∀σ ∈ G justru menandai K/F normal!).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Menghitung pembenaman terpisahkan</h2></summary>
<p><strong>Catatan:</strong> Menghitung jumlah pembenaman perluasan ke penutup aljabar melalui menara keterpisahan serta menunjukkan kapan seluruh pembenaman tersebut menjadi automorfisme E.</p>
<details>
<summary><h3>A. Penghitungan pembenaman untuk perluasan sederhana</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk perluasan sederhana E = F(α) dengan m_{α,F} terpisahkan berderajat n, banyaknya F-pembenaman E ↪ F̄ tepat sama dengan n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung |Hom_F(F(α), F̄)| secara eksak dan membuktikan kesamaannya dengan [F(α) : F] ketika α terpisahkan atas F.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan teorema perluasan satu akar dari F ke F(α) ↪ F̄; • Menghitung jumlah akar berbeda m_{α,F}(x) di dalam F̄; • Menyimpulkan |Hom_F(F(α), F̄)| = deg(m_{α,F}) = [F(α) : F] jika terpisahkan</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan F(α)/F dan penutup aljabar F̄, Hom_F(F(α), F̄) adalah himpunan semua pembenaman σ: F(α) ↪ F̄ dengan σ|_F = id_F. Derajat keterpisahan [F(α) : F]_s = |Hom_F(F(α), F̄)|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Berdasarkan Buku 20 Bab 9C, setiap pembenaman σ: F(α) ↪ F̄ berkorespondensi bijektif dengan pilihan akar β ∈ F̄ dari m_{α,F}(x). (2) Karena F̄ tertutup aljabar, m_{α,F} terpecah linear di F̄[x]. (3) Jika α terpisahkan atas F, semua n = deg(m_{α,F}) akarnya di F̄ berbeda, sehingga |Hom_F(F(α), F̄)| = n = [F(α) : F].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk F = ℚ dan α = ∛5, m_{α,ℚ}(x) = x³ − 5 terpisahkan (char 0), berderajat 3, dengan 3 akar berbeda di ℂ: ∛5, ∛5⋅ω, ∛5⋅ω². Jadi ada tepat 3 pembenaman ℚ(∛5) ↪ ℂ, sesuai dengan [ℚ(∛5) : ℚ] = 3. Latihan: Hitung |Hom_{𝔽₂}(𝔽₂(θ), 𝔽̄₂)| untuk θ akar x³ + x + 1 ∈ 𝔽₂[x].</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembenaman ke penutup aljabar F̄ untuk satu pembangkit; perpanjangan berantai untuk banyak pembangkit dibahas pada subbab B–C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Buku 20 Bab 9C–D dan Bab 12E; mendasari Bab 2B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan |Hom_F(F(α), F̄)| dengan |Aut_F(F(α))| (salah bila F(α)/F tidak normal, contohnya |Hom_ℚ(ℚ(∛5), ℂ)| = 3 tetapi |Aut_ℚ(ℚ(∛5))| = 1!).</p>
</details>
<details>
<summary><h3>B. Memperluas pembenaman dari medan antara</h3></summary>
<p><strong>Catatan:</strong> Inti: setiap pembenaman σ: K ↪ F̄ memperpanjang dirinya menjadi [E : K] buah pembenaman K(α) ↪ F̄ jika α terpisahkan atas K, karena σ mengangkat m_{α,K} ke polinomial terpisahkan (σm_{α,K}).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa setiap pembenaman σ: K ↪ F̄ memiliki tepat [K(α) : K] perluasan ke K(α) ↪ F̄ apabila α terpisahkan atas K.</p>
<h4>Poin bahasan</h4>
<p>• Mengangkut m_{α,K}(x) melalui σ menjadi (σm_{α,K})(x) di σ(K)[x]; • Membuktikan (σm_{α,K}) juga terpisahkan dan berderajat sama; • Menghitung banyaknya akar (σm_{α,K}) di F̄ sama dengan [K(α) : K]</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan K ⊆ K(α) ⊆ F̄ dan pembenaman σ: K ↪ F̄, polinomial tertransportasi (σp)(x) diperoleh dengan menerapkan σ pada koefisien p(x) = m_{α,K}(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena σ: K ≅ σ(K) isomorfisme medan, ia terangkat menjadi isomorfisme K[x] ≅ σ(K)[x] yang mengawetkan ketaktereduksian, derajat, dan gcd(p, p') = 1 (keterpisahan!). (2) Jadi (σp)(x) taktereduksi dan terpisahkan di σ(K)[x] berderajat n = [K(α) : K]. (3) Di dalam F̄, (σp) memiliki tepat n akar berbeda. (4) Masing-masing memberi satu perluasan tunggal τ: K(α) ↪ F̄ dengan τ|_K = σ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil K = ℚ(√2), α = ∜2 dengan p(x) = x² − √2 ∈ K[x], dan σ: K ↪ ℂ mengirim √2 ↦ −√2. Polinomial tertransportasinya (σp)(x) = x² + √2 tetap terpisahkan berderajat 2 di σ(K)[x], dengan 2 akar berbeda ±i∜2 di ℂ. Jadi σ tepat bercabang menjadi 2 pembenaman K(∜2) ↪ ℂ: ∜2 ↦ +i∜2 dan ∜2 ↦ −i∜2. Latihan: Berapa cabang perluasan σ: ℚ(i) ↪ ℂ (dengan σ(i) = −i) ke ℚ(i, ∛2) ↪ ℂ?</p>
<h4>Batas Cakupan</h4>
<p>Menangani satu langkah perluasan pembenaman atas sebarang σ: K ↪ F̄; penjumlahan beranting sepanjang menara berhingga dilakukan pada subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2A dan Buku 20 Bab 9A–B; mendasari Bab 2C–E. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.4; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §49.</p>
<h4>Kesalahan umum</h4>
<p>Mengira cabang perluasan σ hanya bisa mengambil akar p(x) alih-alih akar (σp)(x); lupa mengecek bahwa σ mengawetkan sifat gcd(p, p') = 1.</p>
</details>
<details>
<summary><h3>C. Penghitungan pembenaman sepanjang menara</h3></summary>
<p><strong>Catatan:</strong> Inti: sifat multiplikatif [L : F]_s = [L : E]_s [E : F]_s muncul karena setiap pembenaman E ↪ F̄ bercabang secara seragam sebanyak [L : E]_s kali ke L ↪ F̄.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan rumus multiplikatif derajat keterpisahan [L : F]_s = [L : E]_s [E : F]_s dan menyimpulkan |Hom_F(E, F̄)| = [E : F] untuk perluasan berhingga terpisahkan.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan setiap σ ∈ Hom_F(E, F̄) diperluas oleh tepat [L : E]_s pembenaman L ↪ F̄; • Menyimpulkan [L : F]_s = [L : E]_s [E : F]_s untuk menara berhingga F ⊆ E ⊆ L; • Membuktikan E/F berhingga dan terpisahkan ⇒ |Hom_F(E, F̄)| = [E : F]</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan berhingga E/F, derajat keterpisahan [E : F]_s = |Hom_F(E, F̄)|. Dalam menara F ⊆ E ⊆ L, himpunan Hom_F(L, F̄) dipartisi menurut pembatasan τ|_E ∈ Hom_F(E, F̄).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Pilih σ ∈ Hom_F(E, F̄) dan perluas ke τ̃ ∈ Aut_F(F̄) (Buku 20 Bab 16A). (2) Setiap perluasan τ: L ↪ F̄ dari σ berkorespondensi 1-1 lewat τ ↦ τ̃⁻¹ ∘ τ dengan elemen Hom_E(L, F̄), sehingga jumlah seratnya konstan = [L : E]_s, tidak bergantung pada σ! (3) Akibatnya [L : F]_s = [L : E]_s [E : F]_s. (4) Dengan induksi panjang menara pembangkit aljabar terpisahkan F ⊆ F(α₁) ⊆ … ⊆ E, jika E/F terpisahkan maka tiap langkah bernilai sama dengan derajatnya, menghasilkan [E : F]_s = [E : F].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk menara ℚ ⊆ ℚ(√2) ⊆ ℚ(√2, ∛3): |Hom_ℚ(ℚ(√2), ℂ)| = 2, dan tiap pembenaman itu bercabang menjadi 3 pembenaman ke ℚ(√2, ∛3) ↪ ℂ (mengirim ∛3 ke ∛3, ∛3⋅ω, ∛3⋅ω²). Total |Hom_ℚ(ℚ(√2, ∛3), ℂ)| = 2⋅3 = 6 = [ℚ(√2, ∛3) : ℚ]. Latihan: Hitung |Hom_ℚ(ℚ(√2, √3, i), ℂ)| melalui menara bertingkat tiga.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan teorema penghitungan pembenaman untuk perluasan berhingga terpisahkan; batas bila keterpisahan dicabut dibahas pada subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2A–B dan Buku 20 Bab 16A; mendasari Bab 2D–E dan Bab 6B. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab VI §1; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka serat perluasan di atas dua pembenaman σ₁ ≠ σ₂ bisa berbeda ukurannya; lupa mengkonjugasikan lewat τ̃ ∈ Aut_F(F̄) saat membuktikan kesamaan ukuran serat.</p>
</details>
<details>
<summary><h3>D. Batas jumlah pembenaman tanpa keterpisahan</h3></summary>
<p><strong>Catatan:</strong> Inti: secara umum tanpa asumsi keterpisahan, jumlah akar berbeda suatu polinomial taktereduksi paling banyak sama dengan derajatnya, memaksa |Hom_F(E, F̄)| ≤ [E : F] dan selalu membagi [E : F].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa untuk sebarang perluasan berhingga E/F, berlaku [E : F]_s ≤ [E : F] dan kesamaan tercapai jika dan hanya jika E/F terpisahkan.</p>
<h4>Poin bahasan</h4>
<p>• Menunjukkan pada tiap langkah jumlah akar berbeda ≤ deg(m_{α_i, K_{i−1}}); • Menyimpulkan [E : F]_s ≤ [E : F] sepanjang menara; • Menunjukkan kesenjangan ketat [E : F]_s &lt; [E : F] pada kasus tak-terpisahkan</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan berhingga E/F berkarakteristik p, [E : F] = [E : F]_s ⋅ [E : F]_i di mana derajat tak-terpisahkan [E : F]_i = p^e (e ≥ 0) selalu merupakan pangkat p.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Pada tiap langkah K ⊆ K(α), polinomial minimal m_{α,K} berderajat d punya paling banyak d akar berbeda di F̄ (tepat d jika dan hanya jika α terpisahkan atas K). (2) Mengalikan sepanjang menara memberi [E : F]_s ≤ [E : F]. (3) Kesamaan berlaku ⇔ tiap langkah terpisahkan ⇔ E/F terpisahkan (karena ketransitifan keterpisahan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk F = 𝔽₂(t) dan E = 𝔽₂(t^{1/2}, u) dengan u² + u + 1 = 0: E_s = F(u) memberi [E : F]_s = 2 (dua pembenaman: u ↦ u dan u ↦ u + 1), sedangkan x² − t hanya punya 1 akar berbeda t^{1/2} sehingga [E : E_s]_s = 1. Jadi |Hom_F(E, F̄)| = 2 &lt; 4 = [E : F]. Latihan: Buktikan bahwa untuk setiap perluasan berhingga E/F di karakteristik 0, selalu berlaku |Hom_F(E, F̄)| = [E : F].</p>
<h4>Batas Cakupan</h4>
<p>Mengkarakterisasi kapan jumlah pembenaman mencapai [E : F]; kapan pembenaman menjadi automorfisme internal E dibahas pada subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2C dan Buku 20 Bab 13D–E; melengkapi Bab 4D. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab VI §1; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [E : F]_s bisa lebih besar dari [E : F]; lupa bahwa definisi perluasan terpisahkan berlaku untuk seluruh elemen E (bukan hanya satu elemen pembangkit sebelum ketransitifan dibuktikan).</p>
</details>
<details>
<summary><h3>E. Normalitas mengubah pembenaman menjadi automorfisme</h3></summary>
<p><strong>Catatan:</strong> Inti: jika E/F normal, setiap pembenaman σ: E ↪ F̄ memenuhi σ(E) = E, sehingga himpunan Hom_F(E, F̄) berimpit tepat dengan grup automorfisme Aut_F(E).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa untuk perluasan aljabar E/F, E/F normal jika dan hanya jika setiap pembenaman σ ∈ Hom_F(E, F̄) memiliki citra σ(E) = E (sehingga Hom_F(E, F̄) = Aut_F(E)).</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan E/F normal ⇒ σ(E) ⊆ E untuk semua σ ∈ Hom_F(E, F̄); • Membuktikan σ(E) = E (termasuk kasus tak-hingga dengan memakai σ⁻¹ pada α ∈ E); • Menyimpulkan |Aut_F(E)| = [E : F] bila E/F berhingga, normal, dan terpisahkan</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan aljabar E/F di dalam F̄, selalu berlaku Aut_F(E) ⊆ Hom_F(E, F̄) karena setiap automorfisme E adalah pembenaman E ↪ F̄ yang citranya E.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Arah (⇒): Misal E/F normal dan σ ∈ Hom_F(E, F̄). Untuk tiap α ∈ E, σ(α) akar m_{α,F} di F̄; karena E/F normal, m_{α,F} terpecah di E sehingga σ(α) ∈ E, jadi σ(E) ⊆ E. Untuk surjektivitas (juga sah jika [E : F] = ∞): untuk tiap β ∈ E, batasi σ⁻¹ (atau perluas σ ke F̄) atau perhatikan σ mengawetkan himpunan akar berhingga m_{β,F} di E sehingga σ bijektif pada akar-akarnya dan β ∈ σ(E). (2) Arah (⇐): Jika setiap pembenaman ke F̄ berimpit di E, tiap konjugat β dari α ∈ E dicapai oleh suatu σ: F(α) ↪ F̄ (diperluas ke E ↪ F̄), memaksa β = σ(α) ∈ E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bandingkan E₁ = ℚ(∛2) dan E₂ = ℚ(∛2, ω) atas ℚ. Keduanya berhingga dan terpisahkan, sehingga |Hom_ℚ(E₁, ℂ)| = 3 dan |Hom_ℚ(E₂, ℂ)| = 6. Pada E₁ (tak-normal), 2 dari 3 pembenaman keluar dari E₁, menyisakan |Aut_ℚ(E₁)| = 1. Pada E₂ (normal), keenam pembenaman memetakan E₂ ke E₂, sehingga |Aut_ℚ(E₂)| = 6 = [E₂ : ℚ]. Latihan: Buktikan secara langsung bahwa jika E/F berhingga dan σ: E ↪ E pembenaman atas F, maka σ(E) = E dari dimensi ruang vektor.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan teori pembenaman dengan grup automorfisme Aut_F(E); definisi resmi perluasan Galois sebagai perluasan berhingga normal + terpisahkan dibahas di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1D, Bab 2C, dan Buku 20 Bab 17A; mendasari Bab 6A–B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira σ(E) ⊆ E saja sudah cukup tanpa membuktikan σ(E) = E bila [E : F] = ∞ (pada kasus berhingga cukup karena dim_F σ(E) = dim_F E); menyamakan Hom_F(E, F̄) dengan Aut_F(E) tanpa mengecek normalitas.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Pembangkit tunggal terpisahkan</h2></summary>
<p><strong>Catatan:</strong> Membuktikan Teorema Elemen Primitif baik untuk medan dasar tak-hingga melalui pemisahan pembenaman maupun untuk medan dasar berhingga lewat kesiklikan E*.</p>
<details>
<summary><h3>A. Skalar buruk dan kegagalan pembangkit kombinasi linear</h3></summary>
<p><strong>Catatan:</strong> Inti: kombinasi α + cβ gagal membangkitkan F(α, β) tepat ketika ada dua pembenaman berbeda σ₁ ≠ σ₂ dengan σ₁(α + cβ) = σ₂(α + cβ), yakni c = (σ₁(α) − σ₂(α))/(σ₂(β) − σ₁(β)); peran identifikasi skalar terlarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan persamaan eksplisit skalar buruk c ∈ F yang membuat α + cβ gagal menjadi elemen primitif bagi F(α, β).</p>
<h4>Poin bahasan</h4>
<p>• Mengaitkan kegagalan F(α + cβ) = F(α, β) dengan bentrokan dua pembenaman σ₁ ≠ σ₂; • Menyelesaikan σ₁(α + cβ) = σ₂(α + cβ) untuk mencari skalar buruk c; • Menghitung batas atas banyaknya skalar buruk sebagai berhingga</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan berhingga terpisahkan E = F(α, β) berderajat n = [E : F] dengan himpunan pembenaman {σ₁, …, σ_n} = Hom_F(E, F̄), skalar c ∈ F disebut skalar buruk jika terdapat i ≠ j sehingga σ_i(α + cβ) = σ_j(α + cβ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis syarat bentrokan: σ_i(α) + c⋅σ_i(β) = σ_j(α) + c⋅σ_j(β). (2) Jika σ_i(β) = σ_j(β), maka juga harus σ_i(α) = σ_j(α), yang mustahil karena σ_i ≠ σ_j membedakan setidaknya satu dari α atau β (Bab 1C). (3) Jadi untuk tiap pasangan (i, j) dengan σ_i(β) ≠ σ_j(β), ada paling banyak satu nilai terlarang c_{ij} = (σ_i(α) − σ_j(α)) / (σ_j(β) − σ_i(β)). (4) Jumlah seluruh skalar buruk paling banyak n(n − 1)/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ℚ(√2, √3) dengan α = √2, β = √3, keempat pembenamannya mengirim (√2, √3) ke (±√2, ±√3). Skalar buruk c yang menyamakan dua pembenaman hanya memenuhi ±√2 ± c√3 = ±√2 ± c√3, yang hanya memberi c = 0 (menyebabkan α + 0⋅β = √2 berderajat 2 &lt; 4)! Untuk sebarang c ∈ ℚ*, keempat nilai σ_i(√2 + c√3) berbeda semua. Latihan: Tentukan seluruh skalar buruk c ∈ ℚ untuk α = √2 + √3 dan β = √2 − √3.</p>
<h4>Batas Cakupan</h4>
<p>Mengisolasi himpunan berhingga skalar buruk dalam bukti Teorema Elemen Primitif; pembuktian bahwa c di luar himpunan ini membangkitkan F(α, β) dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1C dan Bab 2C; mendasari Bab 3B–D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.4; M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira c = 1 selalu aman sebagai skalar (bisa gagal jika α = √2 + √3 dan β = √2 − √3 sehingga α + β = 2√2 berderajat 2!); lupa membuktikan jumlah skalar buruk berhingga.</p>
</details>
<details>
<summary><h3>B. Pemisahan pembenaman oleh elemen primitif</h3></summary>
<p><strong>Catatan:</strong> Inti: jika c ∈ F bukan skalar buruk, seluruh n pembenaman σ₁, …, σ_n mengambil nilai berbeda di γ = α + cβ, memaksa [F(γ) : F] ≥ [F(γ) : F]_s ≥ n = [F(α, β) : F]; peran kunci Teorema Elemen Primitif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa jika F tak-hingga dan c menghindari skalar buruk, maka γ = α + cβ memisahkan semua n pembenaman sehingga F(γ) = F(α, β).</p>
<h4>Poin bahasan</h4>
<p>• Memilih c ∈ F di luar himpunan berhingga skalar buruk (sah saat |F| = ∞); • Menunjukkan nilai σ₁(γ), …, σ_n(γ) semuanya berbeda di F̄; • Menyimpulkan n buah pembenaman yang berbeda di γ memberi deg(m_{γ,F}) ≥ n</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk γ = α + cβ ∈ E = F(α, β), himpunan nilai konjugat γ di F̄ memuat {σ_i(γ) : 1 ≤ i ≤ n}, di mana n = [E : F] = |Hom_F(E, F̄)|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena |F| = ∞ dan himpunan skalar buruk berhingga, pilih c ∈ F yang bukan skalar buruk. (2) Maka σ_i(γ) ≠ σ_j(γ) untuk semua i ≠ j. (3) Karena tiap σ_i(γ) adalah akar m_{γ,F}(x) di F̄, polinomial minimal m_{γ,F} punya minimal n akar berbeda di F̄. (4) Jadi [F(γ) : F] = deg(m_{γ,F}) ≥ n = [E : F].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(√2, ∛3) ([E : ℚ] = 6), pilih γ = √2 + ∛3 (c = 1). Keenam pembenaman mengirim (√2, ∛3) ke (±√2, ∛3⋅ω^k) untuk k ∈ {0, 1, 2}. Cek bentrokan: √2 + ∛3 = −√2 + ∛3⋅ω ⇒ 2√2 = ∛3(ω − 1), yang mustahil (atau cek langsung bagian imajiner dan norma). Keenam nilai berbeda, memaksa [ℚ(√2 + ∛3) : ℚ] = 6. Latihan: Tunjukkan secara alternatif (metode Artin/Dummit-Foote) tanpa F̄ bagaimana γ = α + cβ membangkitkan F(α, β) dengan mencari gcd(m_α(γ − cx), m_β(x)) = x − β.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan pemisahan pembenaman pada pembangkit tunggal γ = α + cβ untuk F tak-hingga; penyimpulan derajat F(γ) = F(α, β) dituntaskan di subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2C–D dan Bab 3A; mendasari Bab 3C–E. Rujukan: M. Artin, Algebra Ed. 2 (2011), Bab 15 §15.8; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan argumen jumlah skalar buruk pada medan hingga F = 𝔽_q tanpa berhati-hati (pada medan hingga bisa saja seluruh q elemen F adalah skalar buruk bila n(n−1)/2 ≥ q; kasus F hingga ditangani khusus di subbab E).</p>
</details>
<details>
<summary><h3>C. Kesamaan derajat pembangkit tunggal</h3></summary>
<p><strong>Catatan:</strong> Inti: rantai F ⊆ F(γ) ⊆ E dengan [F(γ) : F] ≥ n = [E : F] memaksa [E : F(γ)] = 1, yakni E = F(γ); peran penuntas dua pembangkit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyimpulkan F(γ) = F(α, β) dari ketidaksamaan derajat dan hukum menara, serta menerapkannya untuk dua pembangkit terpisahkan.</p>
<h4>Poin bahasan</h4>
<p>• Menerapkan hukum menara [E : F] = [E : F(γ)][F(γ) : F]; • Menggunakan n ≥ [F(γ) : F] ≥ n untuk memaksa [F(γ) : F] = n; • Menyimpulkan [E : F(γ)] = 1 ⇒ F(γ) = E</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Elemen Primitif (Dua Pembangkit): Jika F medan tak-hingga, E = F(α, β) berhingga, dan α, β terpisahkan atas F (cukup β terpisahkan bila α sebarang), maka terdapat c ∈ F sehingga F(α, β) = F(α + cβ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jelas F(γ) ⊆ E = F(α, β), sehingga [F(γ) : F] ≤ [E : F] = n. (2) Dari Bab 3B, [F(γ) : F] ≥ n, memaksa [F(γ) : F] = n. (3) Hukum menara memberi [E : F(γ)] = [E : F] / [F(γ) : F] = n/n = 1. (4) Berdasarkan Buku 20 Bab 2B, F(γ) = E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ℚ(i, ∛2) berderajat 6 atas ℚ, ambil γ = i + ∛2. Keenam nilai ±i + ∛2⋅ω^k berpasangan berbeda (bagian imajiner untuk ω⁰ adalah ±1; untuk ω, ω² adalah ±1 ± ∛2⋅√3/2 ≠ ±1). Maka [ℚ(i + ∛2) : ℚ] = 6 = [ℚ(i, ∛2) : ℚ], memaksa ℚ(i + ∛2) = ℚ(i, ∛2). Latihan: Buktikan bahwa syarat keterpisahan cukup dikenakan pada salah satu pembangkit (misal β terpisahkan atas F dan α aljabar sebarang atas F) bila memakai bukti gcd(m_α(γ − cx), m_β(x)).</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan Teorema Elemen Primitif untuk 2 pembangkit; generalisasi ke k pembangkit dilakukan pada subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3B dan Buku 20 Bab 7C; mendasari Bab 3D–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.4; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §51.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap bahwa setiap elemen E \ F otomatis menjadi pembangkit tunggal (contoh kontra: √2 + √8 = 3√2 di ℚ(√2, √3) atau √2 di ℚ(√2, √3) hanya berderajat 2 &lt; 4).</p>
</details>
<details>
<summary><h3>D. Induksi untuk banyak pembangkit terpisahkan</h3></summary>
<p><strong>Catatan:</strong> Inti: sebarang perluasan berhingga terpisahkan E/F ditulis F(α₁, …, α_k), lalu jumlah pembangkit direduksi satu demi satu dengan menggabungkan dua pembangkit lewat Bab 3C; peran pembuktian penuh Teorema Elemen Primitif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Teorema Elemen Primitif umum untuk sebarang perluasan berhingga terpisahkan E/F melalui induksi pada banyaknya pembangkit.</p>
<h4>Poin bahasan</h4>
<p>• Menulis E = F(α₁, …, α_k) dari basis ruang vektor berhingga; • Mereduksi F(α₁, …, α_{k−1}, α_k) menjadi F(γ, α₃, …, α_k) dengan k − 1 pembangkit; • Menunjukkan bahwa seluruh α_i tetap terpisahkan atas F</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Elemen Primitif: Setiap perluasan berhingga dan terpisahkan E/F (pada medan dasar F tak-hingga maupun berhingga) adalah perluasan sederhana, yakni terdapat θ ∈ E sehingga E = F(θ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena [E : F] &lt; ∞, E dibangkitkan oleh sejumlah berhingga elemen (misal basisnya), E = F(α₁, …, α_k). (2) Basis k = 1 jelas sederhana. (3) Untuk k ≥ 2, gabungkan dua pembangkit pertama F(α₁, α₂) = F(γ) memakai Bab 3C (untuk F tak-hingga; lihat subbab E untuk F hingga). (4) Maka E = F(γ, α₃, …, α_k) punya k − 1 pembangkit yang semuanya terpisahkan atas F. (5) Induksi pada k menghasilkan E = F(θ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Medan E = ℚ(√2, √3, √5) berderajat 8 atas ℚ. Tahap 1: ℚ(√2, √3) = ℚ(√2 + √3). Tahap 2: gabungkan √2 + √3 dan √5 menjadi θ = √2 + √3 + √5 (cek kedelapan kombinasi ±√2 ± √3 ± √5 berpasangan berbeda, karena selisih dua kombinasi berbeda berbentuk 2ε₁√2 + 2ε₂√3 + 2ε₃√5 (εᵢ ∈ {−1, 0, 1} tak semuanya nol) tidak pernah nol akibat kebebasan linear {√2, √3, √5} atas ℚ). Jadi ℚ(√2, √3, √5) = ℚ(√2 + √3 + √5). Latihan: Buktikan bahwa syarat 'terpisahkan' mutlak diperlukan dengan memberi contoh perluasan berhingga tak-sederhana berderajat p² (misal 𝔽_p(s, t)(s^{1/p}, t^{1/p}) atas 𝔽_p(s, t)).</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan Teorema Elemen Primitif pada medan tak-hingga; kasus medan dasar berhingga dibahas pada subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3C; dipakai pada Bab 5E, Bab 6E, dan Bab 12A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.4; S. Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan kasus perluasan tak-terpisahkan (seperti 𝔽_p(s^{1/p}, t^{1/p})/𝔽_p(s, t) berderajat p² yang setiap elemennya memenuhi xᵖ ∈ F sehingga tak ada elemen berderajat p²!); mengira elemen primitif bersifat tunggal.</p>
</details>
<details>
<summary><h3>E. Kasus medan dasar berhingga lewat grup siklik perkalian</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk F = 𝔽_q berhingga, E juga medan hingga berorde qⁿ, sehingga grup perkaliannya E* siklik dan pembangkit grup siklik θ ∈ E* otomatis membangkitkan E = F(θ); peran pelengkap kasus medan hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Teorema Elemen Primitif ketika medan dasar F berhingga menggunakan kesiklikan grup multiplikatif E*.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan fakta |F| &lt; ∞ dan [E : F] &lt; ∞ memaksa |E| &lt; ∞; • Menerapkan teorema bahwa subgrup berhingga dari grup perkalian medan selalu siklik; • Menunjukkan pembangkit θ dari E* memenuhi E = F(θ)</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk sebarang medan hingga E, grup perkaliannya E* = E \ {0} berorde |E| − 1 adalah grup siklik, sehingga terdapat elemen primitif (dalam arti medan hingga) θ ∈ E* yang memenuhi E* = ⟨θ⟩.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika F berhingga dan [E : F] = n &lt; ∞, maka |E| = |F|ⁿ &lt; ∞. (2) Setiap subgrup berhingga dari grup multiplikatif medan adalah siklik (karena untuk tiap d ∣ m, x^d − 1 punya paling banyak d akar di E, memaksa tepat φ(d) elemen berorde d). (3) Pilih pembangkit θ sehingga E* = ⟨θ⟩. (4) Maka E = {0} ∪ ⟨θ⟩ ⊆ F(θ) ⊆ E, jadi E = F(θ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Medan E = 𝔽₉ = 𝔽₃[x]/(x² + 1) berorde 9, sehingga E* berorde 8 dan siklik. Elemen i = x̄ hanya berorde 4 (i² = −1, i⁴ = 1), tetapi θ = 1 + i memenuhi θ² = 2i, θ⁴ = −1 ≠ 1, sehingga θ berorde 8 = |E*|. Karenanya 𝔽₉ = 𝔽₃(1 + i), bahkan setiap elemen tak-nol 𝔽₉ adalah pangkat θ. Latihan: Cari satu pembangkit grup siklik E* untuk E = 𝔽₂[x]/(x³ + x + 1) berorde 8.</p>
<h4>Batas Cakupan</h4>
<p>Melengkapi bukti Teorema Elemen Primitif untuk medan hingga; kajian mendalam tentang polinomial primitif dan struktur lengkap 𝔽_{pⁿ} dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3D dan sifat grup siklik E* dari Buku 19/20; merujuk ke Buku 22. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §51.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memakai argumen 'hindari skalar buruk berhingga' pada medan hingga (bisa gagal karena |F| &lt; n(n−1)/2); mengira elemen θ pembangkit medan E = F(θ) otomatis pembangkit grup siklik E* (contoh kontra: i membangkitkan 𝔽₉ = 𝔽₃(i) tetapi orde multiplikatif i hanya 4 &lt; 8).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Kebebasan linear automorfisme Dedekind</h2></summary>
<p><strong>Catatan:</strong> Membuktikan Lemma Dedekind tentang kebebasan linear karakter dan menggunakannya untuk menetapkan batas atas jumlah pembenaman dan automorfisme.</p>
<details>
<summary><h3>A. Relasi ketergantungan linear antar-homomorfisme</h3></summary>
<p><strong>Catatan:</strong> Inti: Lemma Dedekind menyatakan himpunan karakter (homomorfisme grup G → E*) yang berbeda berpasangan selalu bebas linear atas E; peran pengikat batas atas orde grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan masalah kebebasan linear Dedekind atas medan E untuk homomorfisme multiplikatif χ_i: G → E* (termasuk pembenaman medan F → E).</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan karakter grup χ: G → E* dan jumlah linear ∑ c_i χ_i = 0; • Menegaskan bahwa relasi ∑ c_i χ_i(x) = 0 harus berlaku untuk SEMUA x ∈ G; • Mengarahkan metode bukti lewat kontradiksi panjang relasi minimal</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan grup (atau monoid) G dan medan E, karakter dari G ke E adalah homomorfisme χ: G → E* (χ(xy) = χ(x)χ(y)). Kumpulan karakter berbeda χ₁, …, χ_m dikatakan bebas linear atas E jika ∑_{i=1}^m c_i χ_i(x) = 0 ∀x ∈ G (dengan c_i ∈ E) memaksa semua c_i = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Perhatikan bahwa setiap pembenaman medan σ: K ↪ E membatasi ke karakter K* → E*. (2) Andaikan ada himpunan karakter berbeda yang bergantung linear atas E. (3) Pilih relasi ketergantungan linear tak-trivial dengan banyaknya suku tak-nol m paling sedikit (minimal support): ∑_{i=1}^m c_i χ_i(x) = 0 ∀x ∈ G dengan semua c_i ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℂ, dua karakter berbeda σ₁(z) = z dan σ₂(z) = z̄ pada ℂ* memenuhi c₁z + c₂z̄ = 0 ∀z ∈ ℂ* hanya jika c₁ = c₂ = 0 (uji z = 1 ⇒ c₁ + c₂ = 0; uji z = i ⇒ c₁i − c₂i = 0 ⇒ c₁ = c₂ = 0). Latihan: Buktikan bahwa untuk m = 1, c₁χ₁(x) = 0 ∀x ∈ G langsung memaksa c₁ = 0 dengan mengevaluasi di x = 1_G.</p>
<h4>Batas Cakupan</h4>
<p>Merumuskan kerangka bukti kebebasan linear Dedekind; langkah memisahkan dua peta dan mengurangi panjang relasi dibahas di subbab B–C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A; mendasari Bab 4B–D dan Bab 5D. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab VI §4; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kebebasan linear berarti ∑ c_i χ_i(x₀) = 0 di satu titik x₀ saja sudah memaksa c_i = 0 (salah: identitas ∑ c_i χ_i = 0 adalah kesamaan FUNGSI untuk semua x ∈ G!); lupa bahwa koefisien c_i berasal dari kodomain E, bukan domain G.</p>
</details>
<details>
<summary><h3>B. Memisahkan dua karakter melalui penggeseran argumen</h3></summary>
<p><strong>Catatan:</strong> Inti: jika χ₁ ≠ χ_m, ada y ∈ G dengan χ₁(y) ≠ χ_m(y); mengganti x menjadi yx lalu mengurangkan χ_m(y)⋅∑ c_i χ_i(x) = 0 mengeleminasi suku ke-m sekaligus menjaga c₁(χ₁(y) − χ_m(y)) ≠ 0; peran trik inti Dedekind.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan langkah kunci pembuktian Dedekind: memilih elemen pemisah y ∈ G untuk dua karakter berbeda dan mengeliminasi satu suku tanpa menihilkan seluruh relasi.</p>
<h4>Poin bahasan</h4>
<p>• Memilih y ∈ G sehingga χ₁(y) ≠ χ_m(y) saat m ≥ 2; • Mengevaluasi relasi di yx: ∑_{i=1}^m c_i χ_i(y) χ_i(x) = 0; • Mengurangkan χ_m(y) kali relasi asli untuk menghapus suku ke-m</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk relasi minimal ∑_{i=1}^m c_i χ_i(x) = 0 (semua c_i ≠ 0) dan y ∈ G tetap, penggeseran argumen oleh y memanfaatkan sifat homomorfisme χ_i(yx) = χ_i(y)χ_i(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Basis m = 1: c₁χ₁(1_G) = c₁⋅1 = 0 ⇒ c₁ = 0, kontradiksi. (2) Jika m ≥ 2, karena χ₁ ≠ χ_m, ada y ∈ G sehingga χ₁(y) ≠ χ_m(y). (3) Untuk semua x ∈ G, berlaku ∑_{i=1}^m c_i χ_i(y) χ_i(x) = 0 dan ∑_{i=1}^m c_i χ_m(y) χ_i(x) = 0. (4) Kurangkan keduanya: ∑_{i=1}^{m−1} c_i (χ_i(y) − χ_m(y)) χ_i(x) = 0 ∀x ∈ G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misal χ₁(x) = x, χ₂(x) = x², χ₃(x) = x³ pada 𝔽₅* = {1, 2, 3, 4} ke 𝔽₅*. Jika c₁x + c₂x² + c₃x³ = 0 ∀x ∈ 𝔽₅*, pilih y = 2 yang memisahkan χ₁(2) = 2 ≠ 3 = χ₃(2). Evaluasi di 2x memberi 2c₁x + 4c₂x² + 3c₃x³ = 0; kurangkan 3(c₁x + c₂x² + c₃x³) = 0 menghasilkan (−c₁)x + c₂x² = 0 berpanjang 2 &lt; 3! Latihan: Lanjutkan eliminasi satu langkah lagi untuk relasi 2 suku pada contoh 𝔽₅* tersebut guna membuktikan c₁ = c₂ = c₃ = 0.</p>
<h4>Batas Cakupan</h4>
<p>Mendemonstrasikan teknik eliminasi satu suku lewat penggeseran argumen; kesimpulan kontradiksi minimalitas dibahas pada subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4A; diselesaikan oleh Bab 4C. Rujukan: S. Lang, Algebra Ed. 3 (2002), Bab VI §4; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Memilih y yang tidak membedakan χ₁ dan χ_m (mengakibatkan koefisien baru c₁(χ₁(y) − χ_m(y)) ikut nol); lupa bahwa sifat χ_i(yx) = χ_i(y)χ_i(x) menuntut χ_i homomorfisme multiplikatif.</p>
</details>
<details>
<summary><h3>C. Mengurangi jumlah suku tak-nol menuju kontradiksi</h3></summary>
<p><strong>Catatan:</strong> Inti: relasi baru ∑_{i=1}^{m−1} c_i(χ_i(y) − χ_m(y))χ_i(x) = 0 memiliki paling banyak m − 1 suku namun koefisien pertamanya tak-nol, melanggar minimalitas m; peran penutup bukti Dedekind.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan bukti Lemma Dedekind dengan memverifikasi bahwa relasi tereduksi tetap tak-trivial namun berpanjang lebih kecil dari m.</p>
<h4>Poin bahasan</h4>
<p>• Memverifikasi koefisien suku pertama c₁(χ₁(y) − χ_m(y)) ≠ 0; • Menyimpulkan panjang relasi baru di antara 1 dan m − 1; • Memperoleh kontradiksi terhadap asumsi m minimal</p>
<h4>Definisi &amp; notasi</h4>
<p>Panjang (support) suatu relasi ∑ c_i χ_i = 0 adalah banyaknya koefisien c_i yang tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Dari Bab 4B, c₁ ≠ 0 dan χ₁(y) ≠ χ_m(y) di medan E, sehingga koefisien baru d₁ = c₁(χ₁(y) − χ_m(y)) ≠ 0. (2) Suku ke-m berkoefisien c_m(χ_m(y) − χ_m(y)) = 0 telah hilang. (3) Jadi ∑_{i=1}^{m−1} d_i χ_i(x) = 0 ∀x ∈ G adalah relasi tak-trivial dengan paling banyak m − 1 suku tak-nol. (4) Ini kontradiksi dengan pemilihan m sebagai panjang minimal; maka tidak ada relasi ketergantungan linear sama sekali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan argumen yang sama untuk pembenaman σ₁, …, σ_m: F → E yang berbeda, mereka bebas linear sebagai fungsi dari F* (maupun F) ke E. Akibatnya jika m = 3 dan σ₁, σ₂, σ₃ berbeda pada ℝ → ℂ, tak mungkin ada a, b, c ∈ ℂ tak semuanya nol dengan aσ₁(x) + bσ₂(x) + cσ₃(x) = 0 ∀x ∈ ℝ. Latihan: Buktikan kebebasan linear atas ℝ bagi fungsi eksponensial e^{λ₁x}, …, e^{λ_m x} (λ_i berbeda) sebagai karakter dari grup aditif (ℝ, +) ke (ℝ*, ×) memakai Lemma Dedekind!</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan bukti Lemma Dedekind tentang kebebasan linear karakter; penerapannya untuk membatasi |Hom_F(E, L)| ≤ [E : F] dibahas di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4B; mendasari Bab 4D dan Bab 5D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; S. Lang, Algebra Ed. 3 (2002), Bab VI §4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa jika koefisien d₂, …, d_{m−1} kebetulan menjadi nol maka relasi menjadi trivial (padahal cukup d₁ ≠ 0 sudah menjamin relasi tak-trivial, bahkan langsung memberi kontradiksi m = 1!).</p>
</details>
<details>
<summary><h3>D. Batas jumlah pembenaman dan automorfisme lewat Dedekind</h3></summary>
<p><strong>Catatan:</strong> Inti: jika [E : F] = n dengan basis {e₁, …, e_n} dan ada m &gt; n pembenaman σ₁, …, σ_m: E ↪ L atas F, sistem linear homogen ∑_{i=1}^m c_i σ_i(e_j) = 0 (n persamaan, m variabel) punya solusi tak-nol di L, yang melanggar Lemma Dedekind; peran pembuktian batas orde.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan ketidaksamaan |Hom_F(E, L)| ≤ [E : F] (dan khususnya |Aut_F(E)| ≤ [E : F]) tanpa perlu mengetahui Teorema Elemen Primitif atau penghitungan menara.</p>
<h4>Poin bahasan</h4>
<p>• Menyusun sistem linear n persamaan (basis e₁, …, e_n) dengan m &gt; n peubah c₁, …, c_m ∈ L; • Menggunakan linearitas atas F untuk mengangkat solusi ke seluruh x ∈ E; • Memperoleh kontradiksi dengan Lemma Dedekind sehingga m ≤ n</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan berhingga E/F dengan [E : F] = n, jika σ₁, …, σ_m ∈ Hom_F(E, L) adalah pembenaman berbeda yang mengawetkan F, mereka bebas linear atas L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Pilih basis {e₁, …, e_n} dari E atas F. (2) Andaikan ada m &gt; n pembenaman berbeda σ₁, …, σ_m: E ↪ L atas F. (3) Tinjau sistem homogen n persamaan dalam m peubah di medan L: ∑_{i=1}^m c_i σ_i(e_j) = 0 untuk j = 1, …, n. (4) Karena m &gt; n, aljabar linear menjamin ada solusi tak-trivial (c₁, …, c_m) ∈ L^m \ {0}. (5) Untuk sembarang x = ∑_{j=1}^n a_j e_j ∈ E (a_j ∈ F), gunakan σ_i(a_j) = a_j: ∑_{i=1}^m c_i σ_i(x) = ∑_{j=1}^n a_j (∑_{i=1}^m c_i σ_i(e_j)) = 0, melanggar Lemma Dedekind!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk E = ℚ(√2, ∛3) berderajat 6 atas ℚ, tanpa menghitung akar polinomial atau menara sekalipun, Lemma Dedekind langsung melarang adanya 7 atau lebih pembenaman E ↪ ℂ atas ℚ (dan melarang |Aut_ℚ(E)| ≥ 7). Latihan: Terapkan bukti sistem n × m di atas secara eksplisit untuk membuktikan |Aut_ℝ(ℂ)| ≤ 2 memakai basis {1, i}.</p>
<h4>Batas Cakupan</h4>
<p>Memberikan bukti independen dan seragam bahwa |Aut_F(E)| ≤ [E : F] untuk sebarang perluasan berhingga; batas penggunaan Dedekind ketika [E : F] = ∞ atau sifat grup dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4C dan aljabar linear; mendasari Bab 5D dan Bab 6B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menggunakan syarat σ_i(a_j) = a_j untuk a_j ∈ F (tanpa F-linearitas, solusi pada basis e_j tidak terangkat ke seluruh x ∈ E!); lupa bahwa sistem homogen hanya punya solusi tak-nol di L (bukan di F!).</p>
</details>
<details>
<summary><h3>E. Batas penggunaan Lemma Dedekind</h3></summary>
<p><strong>Catatan:</strong> Inti: Lemma Dedekind membatasi jumlah pembenaman dari atas (≤ [E : F]), tetapi tidak pernah membuktikan keberadaan automorfisme tak-trivial maupun kesamaan |Aut_F(E)| = [E : F] (untuk itu diperlukan normalitas, keterpisahan, atau Teorema Artin).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi batas jangkauan Lemma Dedekind: membatasi dari atas tetapi tidak membangun peta baru maupun menentukan apakah peta yang ada sudah maksimal.</p>
<h4>Poin bahasan</h4>
<p>• Menunjukkan Dedekind hanya memberi batas atas |Aut_F(E)| ≤ [E : F]; • Memberi contoh di mana |Aut_F(E)| &lt; [E : F] meski Dedekind berlaku; • Menjelaskan perlunya Teorema Artin (Bab 5) untuk batas bawah/kesamaan</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam ketidaksamaan |Aut_F(E)| ≤ [E : F], Lemma Dedekind hanya menjamin sisi pertidaksamaan atas; ia tidak menuntut kesamaan (yang membutuhkan E/F normal dan terpisahkan, atau memulai dari grup G lalu mengambil medan tetap E^G).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa kapan Dedekind berlaku: berlaku pada semua pembenaman antar-medan berderajat hingga (bahkan tanpa keterpisahan atau normalitas). (2) Periksa kapan ia tidak cukup: ia tidak memberi cara mengonstruksi σ ≠ id, tidak membedakan ℚ(∛2)/ℚ (|Aut| = 1 &lt; 3) dari ℚ(∛2, ω)/ℚ (|Aut| = 6 = 6), dan tidak membuktikan [E : E^G] ≤ |G| (yang berbalik arah!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ℚ(∛2)/ℚ, Dedekind hanya memberi |Aut_ℚ(ℚ(∛2))| ≤ 3; nilai tepatnya 1 diperoleh dari analisis akar x³ − 2 di Bab 1D. Demikian pula untuk 𝔽_p(t^{1/p})/𝔽_p(t), Dedekind memberi |Aut| ≤ p padahal nilai tepatnya 1. Latihan: Jelaskan perbedaan arah pertidaksamaan antara Bab 4D (|Aut_F(E)| ≤ [E : F]) dan Teorema Artin di Bab 5 ([E : E^G] = |G|).</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan batas penerapan Lemma Dedekind sebelum berbalik arah ke Teorema Artin pada Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1D dan Bab 4D; menjadi jembatan ke Bab 5A–F. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; S. Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Lemma Dedekind sudah membuktikan |Aut_F(E)| = [E : F]; mencampuradukkan |Aut_F(E)| ≤ [E : F] (batas atas pada grup) dengan [E : E^G] ≤ |G| (batas atas pada derajat yang justru butuh metode Artin).</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Teorema Artin untuk grup hingga</h2></summary>
<p><strong>Catatan:</strong> Membuktikan Teorema Artin bahwa untuk subgrup berhingga G ≤ Aut(E), derajat [E : E^G] = |G|, Aut_{E^G}(E) = G, serta E/E^G otomatis normal dan terpisahkan.</p>
<details>
<summary><h3>A. Himpunan elemen tetap membentuk submedan</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk sebarang subgrup G ≤ Aut(E), himpunan E^G = {x ∈ E : σ(x) = x ∀σ ∈ G} tertutup terhadap +, −, ×, dan balikan karena tiap σ ∈ G adalah automorfisme medan; peran konstruksi medan tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan medan tetap E^G dari subgrup automorfisme G ≤ Aut(E) dan membuktikan bahwa E^G merupakan submedan dari E.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan E^G = {x ∈ E : σ(x) = x ∀σ ∈ G}; • Memverifikasi ketertutupan terhadap 0, 1, +, −, ×, dan x⁻¹; • Menunjukkan sifat dasar pembalikan inklusi G₁ ⊆ G₂ ⇒ E^{G₂} ⊆ E^{G₁}</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk medan E dan himpunan (atau subgrup) automorfisme G ⊆ Aut(E), medan tetap (fixed field) dari G di E adalah E^G = {x ∈ E : σ(x) = x untuk semua σ ∈ G}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jelas 0, 1 ∈ E^G karena σ(0) = 0 dan σ(1) = 1. (2) Jika x, y ∈ E^G, untuk tiap σ ∈ G berlaku σ(x ± y) = σ(x) ± σ(y) = x ± y dan σ(xy) = σ(x)σ(y) = xy. (3) Jika x ∈ E^G \ {0}, σ(x⁻¹) = σ(x)⁻¹ = x⁻¹. Jadi E^G submedan dari E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℂ dengan G = {id, conj} (konjugasi z ↦ z̄), elemen tetap memenuhi a + bi = a − bi ⇔ 2bi = 0 ⇔ b = 0, sehingga ℂ^G = ℝ. Pada E = ℚ(√2, √3) dengan G = {id, σ} di mana σ(√2) = −√2, σ(√3) = √3, elemen a + b√2 + c√3 + d√6 tetap ⇔ b = d = 0, sehingga E^G = ℚ(√3). Latihan: Tentukan medan tetap E^G untuk E = ℚ(i, √2) dan G = ⟨τ⟩ di mana τ(i) = −i, τ(√2) = −√2.</p>
<h4>Batas Cakupan</h4>
<p>Membangun submedan tetap E^G untuk sebarang subgrup G ≤ Aut(E); penentuan derajat [E : E^G] saat |G| &lt; ∞ dibahas pada subbab B–E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A; mendasari Bab 5B–F dan Bab 7A–B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira elemen tetap di E^G harus diuji hanya terhadap satu pembangkit σ saja jika G = ⟨σ, τ⟩ (harus diuji terhadap seluruh pembangkit G!); lupa syarat x ≠ 0 saat mengecek balikan perkalian.</p>
</details>
<details>
<summary><h3>B. Sistem homogen n × (n + 1) dalam bukti Artin</h3></summary>
<p><strong>Catatan:</strong> Inti: jika |G| = n dan andaikan ada n + 1 elemen bebas linear e₁, …, e_{n+1} di E atas E^G, sistem linear ∑_{j=1}^{n+1} σ_i(e_j) x_j = 0 (n persamaan atas E) memiliki solusi tak-nol di E^{n+1}; peran konstruksi kontradiksi Artin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun sistem linear homogen n × (n + 1) dalam bukti Teorema Artin untuk membatasi [E : E^G] ≤ |G|.</p>
<h4>Poin bahasan</h4>
<p>• Mengandaikan [E : E^G] &gt; n = |G| dan memilih n + 1 elemen bebas linear e₁, …, e_{n+1}; • Membentuk matriks A berukuran n × (n + 1) dengan entri A_{ij} = σ_i(e_j); • Memilih solusi tak-nol (x₁, …, x_{n+1}) ∈ E^{n+1} dengan jumlah komponen tak-nol minimal</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan G = {σ₁ = id, σ₂, …, σ_n} ≤ Aut(E) berorde n = |G| dan F = E^G. Sistem Artin adalah ∑_{j=1}^{n+1} σ_i(e_j) x_j = 0 untuk i = 1, …, n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Andaikan [E : F] &gt; n; pilih e₁, …, e_{n+1} ∈ E yang bebas linear atas F. (2) Bentuk sistem homogen n persamaan linear dalam n + 1 peubah x₁, …, x_{n+1} atas medan E: ∑_{j=1}^{n+1} σ_i(e_j) x_j = 0 (1 ≤ i ≤ n). (3) Karena n + 1 &gt; n, ada solusi tak-nol di E^{n+1}. (4) Pilih solusi tak-nol (x₁, …, x_{n+1}) dengan banyaknya komponen tak-nol r paling kecil (susun ulang indeks sehingga x₁, …, x_r ≠ 0 dan x_{r+1} = … = x_{n+1} = 0; kalikan dengan x₁⁻¹ sehingga x₁ = 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 2 (G = {id, σ}), jika ada 3 elemen bebas linear e₁, e₂, e₃ atas E^G, sistemnya berukuran 2 × 3: e₁x₁ + e₂x₂ + e₃x₃ = 0 dan σ(e₁)x₁ + σ(e₂)x₂ + σ(e₃)x₃ = 0. Menormalkan solusi ke x₁ = 1 (dengan r minimal) menyiapkan perbandingan di subbab C. Latihan: Mengapa r = 1 tidak mungkin terjadi pada solusi sistem Artin (periksa baris i = 1 untuk σ₁ = id)?</p>
<h4>Batas Cakupan</h4>
<p>Menyiapkan konstruksi sistem homogen berpanjang minimal r di Teorema Artin; langkah pembuktian bahwa koefisien solusi harus jatuh ke E^G dibahas pada subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5A dan aljabar linear; diselesaikan oleh Bab 5C–D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan sistem Artin (n persamaan di E oleh elemen grup σ_i) dengan sistem Dedekind (n persamaan di L oleh basis e_j); lupa menormalkan x₁ = 1 atau mengambil panjang minimal r.</p>
</details>
<details>
<summary><h3>C. Koefisien solusi minimal ternyata masuk ke medan tetap</h3></summary>
<p><strong>Catatan:</strong> Inti: menerapkan automorfisme τ ∈ G ke persamaan ∑_{j=1}^r σ_i(e_j) x_j = 0 hanya mempermutasikan baris i sehingga (τ(x₁), …, τ(x_r)) juga solusi; selisih dengan solusi awal menghapus komponen pertama (= 1 − 1 = 0), memaksa τ(x_j) = x_j sehingga x_j ∈ E^G; peran klimaks bukti Artin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa pada solusi minimal sistem Artin dengan x₁ = 1, seluruh komponen x_j berada di medan tetap E^G sehingga menghasilkan kontradiksi kebebasan linear.</p>
<h4>Poin bahasan</h4>
<p>• Menerapkan sembarang τ ∈ G pada tiap persamaan sistem; • Menggunakan permutasi grup τ ∘ σ_i ∈ G dan x₁ = 1 ⇒ τ(x₁) = 1; • Mengurangkan dua solusi untuk memaksa τ(x_j) − x_j = 0 ⇒ x_j ∈ E^G</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk solusi minimal (1, x₂, …, x_r, 0, …, 0) dari ∑_{j=1}^r σ_i(e_j) x_j = 0 (∀i = 1, …, n), kita uji aksi τ ∈ G pada vektor solusi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Terapkan τ ∈ G ke persamaan ke-i: ∑_{j=1}^r (τ ∘ σ_i)(e_j) τ(x_j) = 0. (2) Karena G grup dan τ ∈ G, saat i menelusuri 1…n, τ ∘ σ_i juga menelusuri seluruh elemen G. (3) Jadi (1, τ(x₂), …, τ(x_r), 0, …, 0) juga merupakan solusi sistem! (4) Kurangkan solusi asli dari solusi baru: (0, τ(x₂) − x₂, …, τ(x_r) − x_r, 0, …, 0) adalah solusi dengan paling banyak r − 1 komponen tak-nol. (5) Minimalitas r memaksa τ(x_j) − x_j = 0 ∀j, ∀τ ∈ G, sehingga semua x_j ∈ E^G. (6) Persamaan baris σ₁ = id memberi e₁ + x₂e₂ + … + x_r e_r = 0 atas E^G, melanggar kebebasan linear {e_j}!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kasus G = {id, σ} (n = 2) dengan solusi minimal (1, x₂, x₃): menerapkan σ memberi (1, σ(x₂), σ(x₃)) juga solusi; selisihnya (0, σ(x₂) − x₂, σ(x₃) − x₃) memiliki komponen pertama nol sehingga wajib vektor nol! Jadi x₂, x₃ ∈ E^G, memberi e₁ + x₂e₂ + x₃e₃ = 0 atas E^G, kontradiksi. Latihan: Di langkah (1), jelaskan mengapa τ tidak mengubah nilai koefisien 0 pada persamaan homogen.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan bukti ketidaksamaan [E : E^G] ≤ |G|; penggabungannya dengan Lemma Dedekind menjadi Teorema Artin penuh dilakukan di subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5B; langsung menghasilkan Bab 5D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa {τ ∘ σ_i : 1 ≤ i ≤ n} = G menuntut G adalah GRUP (bukan sekadar himpunan automorfisme!); lupa menormalkan x₁ = 1 sehingga tidak bisa menghapus komponen pertama saat mengurangkan.</p>
</details>
<details>
<summary><h3>D. Batas derajat dua arah dan kesamaan Teorema Artin</h3></summary>
<p><strong>Catatan:</strong> Inti: Teorema Artin memberi [E : E^G] ≤ |G| dan Lemma Dedekind memberi |G| ≤ |Aut_{E^G}(E)| ≤ [E : E^G], sehingga kedua pertidaksamaan terjepit menjadi kesamaan eksak [E : E^G] = |G|; peran penjepit dua arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Teorema Artin penuh bahwa untuk setiap subgrup berhingga G ≤ Aut(E), berlaku [E : E^G] = |G|.</p>
<h4>Poin bahasan</h4>
<p>• Menggabungkan [E : E^G] ≤ |G| (Bab 5C) dengan |G| ≤ |Aut_{E^G}(E)| ≤ [E : E^G] (Bab 4D); • Menyimpulkan [E : E^G] = |G| secara serentak; • Menerapkan rumus untuk menghitung derajat perluasan dari orde grup</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Artin: Jika G adalah subgrup berhingga dari grup automorfisme Aut(E) suatu medan E dan F = E^G adalah medan tetapnya, maka [E : F] = |G|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Dari Bab 5B–C, [E : E^G] ≤ |G| (khususnya [E : E^G] berhingga). (2) Karena setiap σ ∈ G menjaga E^G titik demi titik, G ≤ Aut_{E^G}(E). (3) Terapkan batas atas Dedekind (Bab 4D) pada perluasan berhingga E/E^G: |G| ≤ |Aut_{E^G}(E)| ≤ [E : E^G]. (4) Gabungkan keduanya: |G| ≤ [E : E^G] ≤ |G|, memaksa [E : E^G] = |G|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan E = ℂ(x) adalah medan fungsi rasional dan G = ⟨σ, τ⟩ ≤ Aut(E) berorde 4 dengan σ(x) = −x dan τ(x) = 1/x. Tanpa mencari pembangkit E^G terlebih dahulu, Teorema Artin langsung menjamin [ℂ(x) : ℂ(x)^G] = 4! (Nyatanya E^G = ℂ(x² + x⁻²)). Latihan: Untuk E = ℚ(x) dan G = ⟨σ⟩ dengan σ(x) = 1 − x, berapakah orde G dan berapakah [ℚ(x) : ℚ(x)^G]?</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan persamaan derajat perluasan oleh medan tetap [E : E^G] = |G|; implikasi terhadap penuhnya grup Aut_{E^G}(E) dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4D dan Bab 5C; mendasari Bab 5E–F dan Bab 6C–D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka Teorema Artin berlaku bila G adalah subgrup tak-hingga dari Aut(E) (jika |G| = ∞, [E : E^G] juga ∞); mengira E^G harus sudah diketahui secara eksplisit sebelum memakai [E : E^G] = |G|.</p>
</details>
<details>
<summary><h3>E. Grup penuh atas medan tetap adalah G sendiri</h3></summary>
<p><strong>Catatan:</strong> Inti: dari rantai |G| ≤ |Aut_{E^G}(E)| ≤ [E : E^G] = |G|, otomatis diperoleh G = Aut_{E^G}(E) sehingga tak ada automorfisme lain yang ikut menjaga E^G; peran penutup satu sisi korespondensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa untuk subgrup berhingga G ≤ Aut(E), tidak ada automorfisme di luar G yang menahan E^G titik demi titik (Aut_{E^G}(E) = G).</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan G ≤ Aut_{E^G}(E) dan |Aut_{E^G}(E)| ≤ [E : E^G] = |G|; • Menyimpulkan |G| = |Aut_{E^G}(E)| dan keterhinggaan ⇒ G = Aut_{E^G}(E); • Mengidentifikasi sifat ini sebagai separuh dari korespondensi Galois</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subgrup berhingga G ≤ Aut(E), operasi penutupan Galois atas subgrup adalah G ↦ E^G ↦ Aut_{E^G}(E).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tiap elemen G menjaga E^G, sehingga G ⊆ Aut_{E^G}(E). (2) Bab 4D dan Bab 5D memberi |G| ≤ |Aut_{E^G}(E)| ≤ [E : E^G] = |G|. (3) Karena himpunan berhingga dengan kardinalitas sama dan saling termuat harus sama, Aut_{E^G}(E) = G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(√2, √3) dan G = {id, σ} dengan σ(√2) = −√2, σ(√3) = √3, diperoleh E^G = ℚ(√3). Menurut Bab 5E, grup automorfisme penuh Aut_{ℚ(√3)}(E) pastilah tepat sama dengan G (tidak ada automorfisme orde 3 atau lainnya yang menjaga ℚ(√3)). Latihan: Jika H ≤ Aut_F(E) dengan [E : F] &lt; ∞ dan E^H = F, buktikan H = Aut_F(E) (karena H = Aut_{E^H}(E) = Aut_F(E)).</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan G = Aut_{E^G}(E) untuk subgrup berhingga; pembuktian bahwa E/E^G otomatis normal dan terpisahkan (yakni Galois) dilakukan di subbab F.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5D; mendasari Bab 5F dan Bab 7C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; S. Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Aut_{E^G}(E) = G juga berlaku otomatis untuk subgrup tak-hingga G (gagal pada grup hingga topologi Krull di teori Galois tak-hingga, di mana yang diperoleh hanyalah penutupan topologis Ḡ); mengira F = E^G berarti sebarang F bisa dipilih.</p>
</details>
<details>
<summary><h3>F. Normalitas dan keterpisahan dari polinomial orbit</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk tiap α ∈ E, polinomial orbit f_α(x) = ∏_{β∈G⋅α} (x − β) berkoefisien invarian di bawah G sehingga berada di E^G[x], berakar berbeda semua, dan taktereduksi atas E^G—membuktikan E/E^G otomatis normal dan terpisahkan; peran jembatan ke Bab 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa jika G ≤ Aut(E) berhingga, maka perluasan E/E^G otomatis bersifat normal dan terpisahkan dengan membangun polinomial orbit.</p>
<h4>Poin bahasan</h4>
<p>• Membentuk orbit G⋅α = {β₁, …, β_r} (elemen berbeda) dan f_α(x) = ∏_{i=1}^r (x − β_i); • Membuktikan koefisien f_α invarian di bawah G ⇒ f_α ∈ E^G[x]; • Menyimpulkan m_{α, E^G} = f_α terpecah linear dengan akar berbeda di E</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk α ∈ E dan subgrup berhingga G ≤ Aut(E), orbit α adalah O_α = {σ(α) : σ ∈ G} = {β₁, …, β_r} (himpunan nilai berbeda). Polinomial orbitnya adalah f_α(x) = ∏_{i=1}^r (x − β_i).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tiap τ ∈ G mempermutasikan himpunan berbeda O_α, sehingga (τf_α)(x) = ∏(x − τ(β_i)) = f_α(x). (2) Jadi seluruh koefisien f_α invarian terhadap G, yakni f_α(x) ∈ E^G[x]. (3) Karena α ∈ O_α, f_α(α) = 0, sehingga m_{α, E^G}(x) ∣ f_α(x). (4) Karena f_α terpecah menjadi faktor linear berbeda di E[x], m_{α, E^G} juga terpecah linear dengan akar-akar berbeda di E (bahkan G bekerja transitif pada O_α memaksa m_{α, E^G} = f_α). Jadi E/E^G normal dan terpisahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(√2, √3) dengan G = {id, σ} (σ(√2) = −√2, σ(√3) = √3) dan α = √2 + √3, orbit α adalah {√2 + √3, −√2 + √3}. Polinomial orbitnya (x − (√2 + √3))(x − (−√2 + √3)) = x² − 2√3⋅x + 1 ∈ ℚ(√3)[x] = E^G[x], berakar berbeda dan taktereduksi atas ℚ(√3)! Latihan: Hitung polinomial orbit untuk α = 1 + i ∈ ℂ di bawah G = {id, conj} dan verifikasi ia masuk ℝ[x].</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan hasil utama Teorema Artin: E/E^G berhingga, normal, dan terpisahkan; karakterisasi penuh perluasan Galois berhingga dirumuskan di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5A dan Bab 5E; mengantar langsung ke Bab 6A–D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan ∏_{σ∈G} (x − σ(α)) memakai seluruh σ ∈ G (termasuk yang memberi nilai sama!) bukannya orbit elemen berbeda O_α—jika memakai seluruh σ ∈ G, akar bisa berulang dengan pangkat |Stab_G(α)| dan bukan polinomial minimal!</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Perluasan Galois berhingga</h2></summary>
<p><strong>Catatan:</strong> Menetapkan definisi perluasan Galois berhingga serta membuktikan empat karakterisasi ekuivalennya: normal+terpisahkan, |Aut_F(E)| = [E : F], E^{Aut} = F, dan medan pemecah terpisahkan.</p>
<details>
<summary><h3>A. Definisi perluasan Galois dengan dua syarat inti</h3></summary>
<p><strong>Catatan:</strong> Inti: perluasan aljabar E/F disebut Galois apabila bersifat normal sekaligus terpisahkan (untuk kasus berhingga, ditambah [E : F] &lt; ∞); peran definisi pusat buku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan perluasan Galois berhingga melalui sifat normal + terpisahkan serta menjelaskan mengapa salah satu syarat saja tidak cukup.</p>
<h4>Poin bahasan</h4>
<p>• Merumuskan definisi E/F Galois: berhingga, normal, dan terpisahkan; • Menunjukkan contoh perluasan normal tak-terpisahkan (𝔽_p(t^{1/p})/𝔽_p(t)) dan terpisahkan tak-normal (ℚ(∛2)/ℚ); • Menetapkan notasi grup Galois Gal(E/F) = Aut_F(E)</p>
<h4>Definisi &amp; notasi</h4>
<p>Perluasan berhingga E/F disebut perluasan Galois berhingga jika E/F normal dan terpisahkan. Grup automorfismenya ditulis Gal(E/F) = Aut_F(E), disebut grup Galois E atas F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji normalitas: periksa apakah E medan pemecah suatu polinomial atas F (atau setiap konjugat pembangkit ada di E). (2) Uji keterpisahan: periksa apakah char(F) = 0, |F| &lt; ∞, atau gcd(m_{α_i,F}, m'_{α_i,F}) = 1 untuk pembangkitnya. (3) Jika keduanya terpenuhi pada [E : F] &lt; ∞, maka E/F Galois.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ℚ(√2, i)/ℚ berderajat 4, normal (medan pemecah (x² − 2)(x² + 1)), dan terpisahkan (char 0), jadi Galois. Sebaliknya, ℚ(∛2)/ℚ terpisahkan tetapi tak-normal (bukan Galois), sedangkan 𝔽₂(t^{1/2})/𝔽₂(t) normal tetapi tak-terpisahkan (bukan Galois). Latihan: Selidiki apakah ℚ(ζ₅)/ℚ dan 𝔽₃(u) dengan u² + 1 = 0 atas 𝔽₃ merupakan perluasan Galois.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan definisi resmi perluasan Galois berhingga; tiga karakterisasi ekuivalen lainnya dibuktikan pada subbab B–E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1A, Bab 2E, dan Bab 5F; mendasari Bab 6B–E dan Bab 7. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap 'Galois' hanya berarti 'normal' (keliru di karakteristik p yang tak-sempurna); memakai notasi Gal(E/F) untuk perluasan tak-Galois seperti ℚ(∛2)/ℚ (lebih tepat menulis Aut_ℚ(ℚ(∛2))).</p>
</details>
<details>
<summary><h3>B. Jumlah automorfisme mencapai batas maksimal</h3></summary>
<p><strong>Catatan:</strong> Inti: jika E/F normal dan terpisahkan berderajat n, maka Hom_F(E, F̄) = Aut_F(E) (Bab 2E) dan |Hom_F(E, F̄)| = [E : F] (Bab 2C), sehingga |Aut_F(E)| = [E : F]; peran karakterisasi orde grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa perluasan berhingga E/F adalah Galois jika dan hanya jika |Aut_F(E)| = [E : F].</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan (⇒): normal + terpisahkan ⇒ |Aut_F(E)| = |Hom_F(E, F̄)| = [E : F]; • Membuktikan (⇐): |Aut_F(E)| = [E : F] memaksa E^{Aut_F(E)} = F sehingga E/F Galois via Teorema Artin; • Menggunakan |Aut_F(E)| = [E : F] sebagai uji cepat ke-Galois-an</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan berhingga E/F, selalu berlaku |Aut_F(E)| ≤ [E : F]. Kesamaan |Aut_F(E)| = [E : F] terjadi tepat saat E/F Galois.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Arah (⇒): Karena E/F terpisahkan, |Hom_F(E, F̄)| = [E : F] (Bab 2C). Karena E/F normal, Hom_F(E, F̄) = Aut_F(E) (Bab 2E), jadi |Aut_F(E)| = [E : F]. (2) Arah (⇐): Misalkan G = Aut_F(E) dan |G| = [E : F]. Jelas F ⊆ E^G ⊆ E. Teorema Artin (Bab 5D) memberi [E : E^G] = |G| = [E : F], memaksa [E^G : F] = 1 ⇒ E^G = F. Dari Bab 5F, E/E^G = E/F normal dan terpisahkan (Galois).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk E = ℚ(√2, √3) atas ℚ, [E : ℚ] = 4 dan terdapat 4 automorfisme (√2 ↦ ±√2, √3 ↦ ±√3), sehingga |Aut_ℚ(E)| = 4 = [E : ℚ] langsung menyertifikasi E/ℚ Galois. Sebaliknya, pada ℚ(∜2)/ℚ berderajat 4, hanya ada 2 automorfisme (∜2 ↦ ±∜2), jadi 2 &lt; 4 membuktikan bukan Galois. Latihan: Jika E = ℚ(α) berderajat 5 dan |Aut_ℚ(E)| = 5, buktikan semua 5 akar m_{α,ℚ} berada di E.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan syarat dua sifat (normal + terpisahkan) dengan persamaan tunggal |Aut_F(E)| = [E : F]; keterkaitan dengan medan tetap F dibahas pada subbab C–D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2C, Bab 2E, dan Bab 5D–F; mendasari Bab 6C–D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 32.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [E : F] berderajat prima p sudah cukup menjamin |Aut_F(E)| = p (terbantahkan oleh ℚ(∛2)/ℚ berderajat 3 dengan |Aut| = 1).</p>
</details>
<details>
<summary><h3>C. Medan tetap seluruh grup Galois tepat sama dengan medan dasar</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk perluasan Galois berhingga E/F dengan G = Gal(E/F), dari F ⊆ E^G ⊆ E dan [E : E^G] = |G| = [E : F] diperoleh [E^G : F] = 1, yakni E^G = F; peran penjamin bahwa setiap elemen di E \ F tergerak oleh minimal satu σ ∈ G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa jika E/F Galois berhingga, maka medan tetapnya E^{Gal(E/F)} tepat sama dengan F.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan F ⊆ E^{Gal(E/F)} ⊆ E; • Menerapkan [E : E^G] = |G| = [E : F] untuk memperoleh [E^G : F] = 1; • Menyimpulkan kontrapositif: α ∈ E \ F ⇒ ∃σ ∈ Gal(E/F) dengan σ(α) ≠ α</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan berhingga E/F, E^{Aut_F(E)} adalah himpunan elemen E yang dibiarkan tetap oleh seluruh F-automorfisme E. Secara umum F ⊆ E^{Aut_F(E)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jelas F ⊆ E^G karena tiap σ ∈ G = Gal(E/F) menahan F titik demi titik. (2) Karena E/F Galois, Bab 6B memberi |G| = [E : F]. (3) Teorema Artin (Bab 5D) memberi [E : E^G] = |G|. (4) Hukum menara memberi [E^G : F] = [E : F] / [E : E^G] = 1, sehingga E^G = F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(∛2, ω) atas ℚ (Galois berderajat 6), elemen α = ω tidak berada di ℚ; akibatnya pasti ada σ ∈ Gal(E/ℚ) dengan σ(ω) ≠ ω (yaitu konjugasi kompleks σ(ω) = ω²). Sebaliknya, di E' = ℚ(∛2)/ℚ (bukan Galois), α = ∛2 ∈ E' \ ℚ tetap tidak tergerak oleh satu-satunya elemen Aut_ℚ(E') = {id}, sehingga (E')^{Aut} = E' ≠ ℚ! Latihan: Jika E/F Galois dan α ∈ E memenuhi σ(α) = α ∀σ ∈ Gal(E/F), buktikan α ∈ F.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan E^{Gal(E/F)} = F sebagai ciri khas perluasan Galois; arah sebaliknya (jika E^{Aut_F(E)} = F maka E/F Galois) dibuktikan pada subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5D dan Bab 6B; mendasari Bab 6D dan Bab 7D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap bahwa E^{Aut_F(E)} = F berlaku untuk semua perluasan E/F (gagal total pada perluasan tak-normal ℚ(∛2)/ℚ dan tak-terpisahkan 𝔽_p(t^{1/p})/𝔽_p(t)).</p>
</details>
<details>
<summary><h3>D. Konversi medan tetap menyimpulkan sifat Galois</h3></summary>
<p><strong>Catatan:</strong> Inti: jika E/F berhingga dan E^{Aut_F(E)} = F, maka mengambil G = Aut_F(E) di Teorema Artin (Bab 5F) langsung memaksa E/E^G = E/F normal dan terpisahkan (Galois); peran penyelesai ekuivalensi keempat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan konversi: jika [E : F] &lt; ∞ dan E^{Aut_F(E)} = F, maka E/F adalah perluasan Galois.</p>
<h4>Poin bahasan</h4>
<p>• Menetapkan G = Aut_F(E) yang berhingga (|G| ≤ [E : F] oleh Dedekind); • Menggunakan hipotesis E^G = F pada Teorema Artin (Bab 5F); • Menyimpulkan E/F normal dan terpisahkan (Galois)</p>
<h4>Definisi &amp; notasi</h4>
<p>Karakterisasi Ekuivalen Perluasan Galois Berhingga E/F: (1) normal + terpisahkan; (2) |Aut_F(E)| = [E : F]; (3) E^{Aut_F(E)} = F; (4) E adalah medan pemecah suatu polinomial terpisahkan di F[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Diketahui [E : F] &lt; ∞ dan E^{Aut_F(E)} = F. (2) Menurut Lemma Dedekind (Bab 4D), G = Aut_F(E) berhingga dengan |G| ≤ [E : F] &lt; ∞. (3) Terapkan Teorema Artin (Bab 5F) pada subgrup berhingga G ≤ Aut(E): perluasan E/E^G pasti normal dan terpisahkan. (4) Substitusi E^G = F memberi E/F normal dan terpisahkan, yakni Galois.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℂ/ℝ, Aut_ℝ(ℂ) = {id, conj} dan ℂ^{{id, conj}} = ℝ (karena z = z̄ ⇔ z ∈ ℝ). Tanpa menguji normalitas atau keterpisahan secara terpisah, fakta [ℂ : ℝ] = 2 &lt; ∞ dan ℂ^{Aut} = ℝ langsung menyertifikasi ℂ/ℝ Galois. Latihan: Buktikan bahwa jika E/F Galois dan F ⊆ K ⊆ E, maka E/K juga Galois (periksa apakah E^{Aut_K(E)} = K atau lewat normal + terpisahkan).</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan ekuivalensi antara kondisi (1), (2), dan (3); kesetaraan dengan medan pemecah polinomial terpisahkan (4) dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 4D, Bab 5F, dan Bab 6C; mendasari Bab 7A–D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyertakan syarat [E : F] &lt; ∞ (untuk perluasan tak-hingga tanpa topologi, E^{Aut} = F belum cukup memakai Teorema Artin yang menuntut |G| &lt; ∞).</p>
</details>
<details>
<summary><h3>E. Medan pemecah polinomial terpisahkan adalah Galois</h3></summary>
<p><strong>Catatan:</strong> Inti: medan pemecah polinomial terpisahkan f(x) ∈ F[x] bersifat berhingga (≤ n!), normal (Buku 20 Bab 17B), dan dibangkitkan oleh akar-akar terpisahkan (sehingga seluruh perluasan terpisahkan), memaksa E/F Galois; peran jembatan praktis konstruksi Galois.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa E/F Galois berhingga jika dan hanya jika E adalah medan pemecah suatu polinomial terpisahkan f(x) ∈ F[x].</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan E/F Galois berhingga ⇒ E = F(θ) adalah medan pemecah m_{θ,F} yang terpisahkan; • Membuktikan E medan pemecah f terpisahkan ⇒ E/F berhingga, normal, dan terpisahkan; • Menerapkan uji medan pemecah untuk mengenali perluasan Galois dari persamaan f(x) = 0</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial f(x) ∈ F[x] disebut terpisahkan jika seluruh faktor taktereduksinya memiliki akar-akar berbeda (tanpa akar berulang pada faktor taktereduksi; di char 0 cukup buang faktor berulang).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Arah (⇒): Jika E/F Galois berhingga, Teorema Elemen Primitif (Bab 3D) memberi E = F(θ). Karena E/F terpisahkan, m_{θ,F}(x) terpisahkan; karena E/F normal, m_{θ,F} terpecah di E[x], jadi E medan pemecah m_{θ,F}. (2) Arah (⇐): Jika E medan pemecah f terpisahkan, [E : F] ≤ deg(f)! &lt; ∞ dan E/F normal. Karena E dibangkitkan atas F oleh akar-akar f (masing-masing terpisahkan atas F), ketransitifan keterpisahan menjamin seluruh E/F terpisahkan; maka E/F Galois.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Polinomial f(x) = x⁴ − 5 ∈ ℚ[x] berkoefisien di ℚ (char 0), taktereduksi (Eisenstein p = 5), sehingga terpisahkan. Oleh karena itu medan pemecahnya E = ℚ(⁴√5, i) otomatis merupakan perluasan Galois atas ℚ berderajat 8 dengan |Gal(E/ℚ)| = 8. Latihan: Apakah E = ℚ(√2, √3, √5) Galois atas ℚ? Tunjukkan polinomial terpisahkan f ∈ ℚ[x] yang medan pemecahnya tepat E.</p>
<h4>Batas Cakupan</h4>
<p>Menyempurnakan keempat ekuivalensi perluasan Galois berhingga; korespondensi antara submedan E dan subgrup Gal(E/F) dimulai di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 3D, Bab 6A, dan Buku 20 Bab 17B; menjadi dasar Bab 7–12. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira f(x) = (x² − 2)² ∈ ℚ[x] gagal memberi perluasan Galois karena f punya akar berulang (padahal medan pemecahnya sama dengan medan pemecah bagian bebas kuadratnya x² − 2, yang terpisahkan! Yang terlarang hanyalah faktor taktereduksi tak-terpisahkan seperti xᵖ − t).</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Korespondensi submedan dan subgrup</h2></summary>
<p><strong>Catatan:</strong> Membuktikan bijeksi pembalik inklusi antara seluruh submedan antara F ⊆ K ⊆ E dan seluruh subgrup H ≤ Gal(E/F) pada perluasan Galois berhingga.</p>
<details>
<summary><h3>A. Peta dari submedan antara ke subgrup Galois</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk setiap submedan antara F ⊆ K ⊆ E, himpunan Φ(K) = Gal(E/K) = {σ ∈ Gal(E/F) : σ|_K = id_K} membentuk subgrup dari Gal(E/F) dengan E/K tetap Galois; peran separuh pertama korespondensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan peta Φ: {submedan K : F ⊆ K ⊆ E} → {subgrup H ≤ Gal(E/F)} lewat K ↦ Gal(E/K) dan membuktikan sifat E/K selalu Galois.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan Φ(K) = Gal(E/K) ≤ Gal(E/F); • Membuktikan jika E/F Galois dan F ⊆ K ⊆ E, maka E/K otomatis Galois; • Menunjukkan sifat membalik inklusi: K₁ ⊆ K₂ ⇒ Gal(E/K₂) ≤ Gal(E/K₁)</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan E/F perluasan Galois berhingga dengan grup G = Gal(E/F). Submedan antara adalah medan K dengan F ⊆ K ⊆ E. Peta Φ memetakan K ke subgrup penahannya Φ(K) = Gal(E/K) ≤ G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jelas Gal(E/K) = {σ ∈ G : σ(k) = k ∀k ∈ K} ≤ G (karena syarat σ|_F = id_F otomatis dipenuhi oleh σ|_K = id_K). (2) Karena E/F normal, E/K normal (Buku 20 Bab 17A); karena E/F terpisahkan, setiap α ∈ E punya m_{α,K} ∣ m_{α,F} sehingga E/K terpisahkan. Jadi E/K Galois dengan grup Φ(K). (3) Jika K₁ ⊆ K₂, setiap σ yang menahan K₂ pasti menahan K₁, sehingga Φ(K₂) ≤ Φ(K₁).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(√2, √3) atas ℚ, G = {id, σ, τ, στ} di mana σ: √2 ↦ −√2, √3 ↦ √3 dan τ: √2 ↦ √2, √3 ↦ −√3. Untuk K₁ = ℚ(√2), Φ(K₁) = {id, τ}. Untuk K₂ = ℚ(√6), karena στ(√6) = (−√2)(−√3) = √6, diperoleh Φ(K₂) = {id, στ}. Latihan: Pada E yang sama, tentukan Φ(ℚ(√3)), Φ(ℚ), dan Φ(E).</p>
<h4>Batas Cakupan</h4>
<p>Membangun peta Φ dari kisi submedan ke kisi subgrup; peta balik Ψ dari subgrup ke submedan dibahas pada subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1E dan Bab 6A; mendasari Bab 7B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4>
<p>Mengira jika E/F Galois dan F ⊆ K ⊆ E, maka K/F juga otomatis Galois (SALAH! E/K selalu Galois, tetapi K/F baru Galois/normal bila Gal(E/K) subgrup normal di G, dibahas di Bab 9!).</p>
</details>
<details>
<summary><h3>B. Peta dari subgrup ke submedan tetap</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk setiap subgrup H ≤ G = Gal(E/F), medan tetap Ψ(H) = E^H adalah submedan antara F ⊆ E^H ⊆ E yang memenuhi [E : E^H] = |H|; peran separuh kedua korespondensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan peta Ψ: {subgrup H ≤ G} → {submedan K : F ⊆ K ⊆ E} lewat H ↦ E^H dan memverifikasi bahwa citranya berada di antara F dan E.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan Ψ(H) = E^H = {x ∈ E : σ(x) = x ∀σ ∈ H}; • Membuktikan F ⊆ E^H ⊆ E karena H ⊆ Gal(E/F); • Menunjukkan sifat membalik inklusi: H₁ ≤ H₂ ⇒ E^{H₂} ⊆ E^{H₁}</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G = Gal(E/F) dan subgrup H ≤ G, medan tetap Ψ(H) = E^H adalah himpunan elemen E yang diam di bawah seluruh elemen H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena setiap σ ∈ H ⊆ Gal(E/F) menahan seluruh elemen F, jelas F ⊆ E^H. (2) Menurut Bab 5A, E^H submedan dari E, sehingga F ⊆ E^H ⊆ E. (3) Jika H₁ ≤ H₂ ≤ G, syarat x diam di bawah seluruh H₂ lebih ketat daripada di bawah H₁, memaksa E^{H₂} ⊆ E^{H₁}. (4) Menurut Teorema Artin (Bab 5D), [E : E^H] = |H|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(∛2, ω) atas ℚ dengan G ≅ S₃ berorde 6, tinjau subgrup siklik berorde 3, H = ⟨ρ⟩ di mana ρ(∛2) = ∛2⋅ω dan ρ(ω) = ω. Jelas ω ∈ E^H, dan karena [E : E^H] = |H| = 3 serta [E : ℚ(ω)] = 3, langsung diperoleh Ψ(H) = E^H = ℚ(ω) tanpa perlu ekspansi basis 6 dimensi! Latihan: Tentukan Ψ(H') untuk H' = ⟨τ⟩ berorde 2 di mana τ(∛2) = ∛2 dan τ(ω) = ω².</p>
<h4>Batas Cakupan</h4>
<p>Membangun peta Ψ dari kisi subgrup ke kisi submedan; pembuktian bahwa Φ dan Ψ saling invers (bijeksi) dibahas pada subbab C–D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5A, Bab 5D, dan Bab 7A; mendasari Bab 7C–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mencari Ψ(H) dengan menebak tanpa memanfaatkan [E : E^H] = |H| (sebab [E^H : F] = [G : H] langsung memberi target derajat submedan yang dicari!); lupa memeriksa ketidakterbatasan bila G sekadar himpunan bukan subgrup.</p>
</details>
<details>
<summary><h3>C. Komposisi kembali ke subgrup awal (Φ ∘ Ψ = id)</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk setiap subgrup H ≤ G = Gal(E/F), Φ(Ψ(H)) = Gal(E/E^H) tepat sama dengan H menurut Teorema Artin (Bab 5E); peran bukti injektivitas Ψ dan surjektivitas Φ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan identitas Φ(Ψ(H)) = H (yakni Gal(E/E^H) = H) untuk setiap subgrup H ≤ Gal(E/F).</p>
<h4>Poin bahasan</h4>
<p>• Menghitung Φ(Ψ(H)) = Aut_{E^H}(E) = Gal(E/E^H); • Menerapkan Bab 5E pada subgrup berhingga H ≤ Aut(E); • Menyimpulkan Ψ injektif dan Φ surjektif pada korespondensi Galois</p>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi Φ ∘ Ψ memetakan H ≤ G ke Φ(Ψ(H)) = Gal(E/E^H) ≤ G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena G = Gal(E/F) berhingga ([E : F] &lt; ∞), setiap subgrup H ≤ G juga berhingga. (2) Menurut Bab 5E, untuk subgrup berhingga H ≤ Aut(E), berlaku Aut_{E^H}(E) = H. (3) Karena E/E^H Galois, Gal(E/E^H) = Aut_{E^H}(E) = H. (4) Jadi (Φ ∘ Ψ)(H) = H untuk semua H ≤ G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika kita punya subgrup H ≤ S₃ berorde 2 di Gal(ℚ(∛2, ω)/ℚ), maka medan tetapnya E^H = ℚ(∛2) berderajat 3 atas ℚ. Ketika kita kembali mengambil seluruh automorfisme E yang menahan ℚ(∛2) (yaitu Φ(ℚ(∛2))), yang diperoleh tepat kembali H (hanya {id, konjugasi})—tidak pernah muncul automorfisme tambahan. Latihan: Buktikan secara langsung (tanpa Bab 5E) menggunakan [E : E^H] = |H| dan [E : E^H] = |Gal(E/E^H)| bahwa Gal(E/E^H) = H.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan separuh identitas bijeksi korespondensi Galois (Φ ∘ Ψ = id); separuh lainnya (Ψ ∘ Φ = id) dibahas pada subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 5E dan Bab 7A–B; dilengkapi oleh Bab 7D–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; S. Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Φ ∘ Ψ = id berlaku untuk subgrup tak-hingga pada perluasan Galois tak-hingga tanpa syarat ketertutupan topologi Krull.</p>
</details>
<details>
<summary><h3>D. Komposisi kembali ke submedan awal (Ψ ∘ Φ = id)</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk setiap submedan antara F ⊆ K ⊆ E, E/K Galois (Bab 7A), sehingga medan tetap dari Gal(E/K) tepat kembali ke K menurut Bab 6C: Ψ(Φ(K)) = E^{Gal(E/K)} = K; peran penyempurna bijeksi korespondensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan identitas Ψ(Φ(K)) = K (yakni E^{Gal(E/K)} = K) untuk setiap submedan antara F ⊆ K ⊆ E, menyempurnakan bijeksi Teorema Fundamental Teori Galois.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan fakta E/K Galois untuk setiap F ⊆ K ⊆ E (Bab 7A); • Menerapkan Bab 6C untuk menyimpulkan E^{Gal(E/K)} = K; • Menyimpulkan Φ dan Ψ saling invers sehingga keduanya bijeksi</p>
<h4>Definisi &amp; notasi</h4>
<p>Komposisi Ψ ∘ Φ memetakan submedan antara K ke Ψ(Φ(K)) = E^{Gal(E/K)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil sembarang submedan antara F ⊆ K ⊆ E. (2) Menurut Bab 7A, perluasan E/K adalah perluasan Galois berhingga. (3) Terapkan Bab 6C pada perluasan Galois E/K: medan tetap grup Galoisnya adalah medan dasarnya sendiri, yakni E^{Gal(E/K)} = K. (4) Jadi (Ψ ∘ Φ)(K) = K untuk semua K, membuktikan Φ dan Ψ adalah bijeksi yang saling invers.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika kita punya submedan K = ℚ(√2) di dalam E = ℚ(√2, √3), maka Φ(K) = Gal(E/K) = {id, τ} (di mana τ(√3) = −√3). Medan tetap dari {id, τ} tepat kembali ke K = ℚ(√2) (tidak mengecil ke ℚ dan tidak membesar ke E). Sebaliknya, pada perluasan non-Galois E' = ℚ(∛2), diperoleh Ψ(Φ(ℚ)) = (E')^{{id}} = E' ≠ ℚ. Latihan: Berikan contoh submedan K di dalam E' = ℚ(∜2) di mana E'^{Aut_K(E')} ≠ K.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan bijeksi antara himpunan submedan antara dan himpunan subgrup Gal(E/F); sifat pembalikan inklusi dan kisi dibahas pada subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 6C dan Bab 7A–C; mendasari Bab 7E dan Bab 8. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menerapkan identitas E^{Gal(E/K)} = K saat perluasan luarnya E/F bukan Galois (jika E/F tidak normal, bisa saja K = F memberi E^{Aut_F(E)} ≠ F!).</p>
</details>
<details>
<summary><h3>E. Pembalikan inklusi pada kisi submedan dan subgrup</h3></summary>
<p><strong>Catatan:</strong> Inti: bijeksi Φ dan Ψ membalik urutan inklusi (K₁ ⊆ K₂ ⇔ Gal(E/K₂) ≤ Gal(E/K₁)), mengubah masalah mencari seluruh submedan antara menjadi masalah teori grup mencari seluruh subgrup G; peran mesin kisi Galois.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan ekuivalensi pembalikan inklusi K₁ ⊆ K₂ ⇔ Gal(E/K₂) ≤ Gal(E/K₁) dan memetakan diagram kisi submedan dari diagram kisi subgrup.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan K₁ ⊆ K₂ ⇔ Φ(K₂) ≤ Φ(K₁) menggunakan ketetapan monotonik Φ dan Ψ; • Mengidentifikasi puncak dan dasar kisi yang saling bertukar (F ↔ G, E ↔ {id}); • Menyimpulkan jumlah submedan antara F ⊆ K ⊆ E tepat sama dengan jumlah subgrup G</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta Φ: Submedan(E/F) → Subgrup(G) adalah anti-isomorfisme poset (kisi): K₁ ⊆ K₂ jika dan hanya jika Φ(K₂) ≤ Φ(K₁).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Arah (⇒): Sudah ditunjukkan pada Bab 7A: K₁ ⊆ K₂ ⇒ Φ(K₂) ≤ Φ(K₁). (2) Arah (⇐): Jika Φ(K₂) ≤ Φ(K₁), terapkan Ψ yang juga membalik inklusi (Bab 7B): E^{Φ(K₁)} ⊆ E^{Φ(K₂)}. (3) Pakai Bab 7D (E^{Φ(K_i)} = K_i) untuk memperoleh K₁ ⊆ K₂. (4) Puncak E berkorespondensi dengan {id}, dan dasar F berkorespondensi dengan G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Grup S₃ memiliki tepat 6 subgrup: {id} (orde 1), tiga subgrup orde 2, satu subgrup orde 3 (A₃), dan S₃ (orde 6). Karena itu medan pemecah E = ℚ(∛2, ω) dari x³ − 2 atas ℚ PASTI memiliki tepat 6 submedan antara (termasuk ℚ dan E): E (derajat 6), tiga medan kubik ℚ(∛2), ℚ(∛2ω), ℚ(∛2ω²) (derajat 3), satu medan kuadratik ℚ(ω) (derajat 2), dan ℚ (derajat 1)! Latihan: Berapa banyak submedan antara yang dimiliki perluasan Galois berderajat p² bila grup Galoisnya siklik C_{p²} dibandingkan bila isomorfik C_p × C_p?</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan bagian pertama Teorema Fundamental Teori Galois (bijeksi pembalik inklusi); hubungan numerik derajat dan indeks subgrup dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7A–D; mendasari Bab 8 dan Bab 10E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar diagram kisi submedan searah dengan kisi subgrup (sehingga subgrup besar keliru dipasangkan dengan submedan besar); lupa menyertakan F dan E saat menghitung total submedan antara.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Derajat perluasan dan indeks subgrup</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan derajat perluasan [E : K], [K : F], titik ekstrem, kompositum, dan irisan submedan ke dalam orde, indeks, irisan, dan pembangkitan subgrup.</p>
<details>
<summary><h3>A. Derajat perluasan atas submedan antara</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk setiap submedan antara K ↔ H = Gal(E/K), karena E/K Galois, berlaku [E : K] = |Gal(E/K)| = |H|; peran penerjemah orde subgrup ke derajat atas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan dan menggunakan rumus [E : K] = |Gal(E/K)| dan [E : E^H] = |H| dalam korespondensi Galois.</p>
<h4>Poin bahasan</h4>
<p>• Menghubungkan [E : K] dengan |Gal(E/K)| melalui sifat Galois E/K; • Menghubungkan [E : E^H] dengan |H| melalui Teorema Artin; • Menentukan derajat di atas K langsung dari ukuran subgrup H</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan Galois berhingga E/F dengan G = Gal(E/F) dan pasangan korespondensi K ↔ H (di mana H = Gal(E/K) dan K = E^H), derajat atasnya adalah [E : K] = |H|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Dari Bab 7A, E/K perluasan Galois berhingga dengan grup Gal(E/K) = H. (2) Dari Bab 6B, derajat perluasan Galois sama dengan orde grup Galoisnya: [E : K] = |Gal(E/K)| = |H|. (3) Secara ekuivalen, dari Teorema Artin (Bab 5D), [E : E^H] = |H|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(ζ₇) atas ℚ, Gal(E/ℚ) ≅ (ℤ/7ℤ)* ≅ C₆ berorde 6. Untuk subgrup tunggal H berorde 2 (konjugasi kompleks ζ₇ ↦ ζ₇⁻¹), submedan tetapnya K = ℚ(ζ₇ + ζ₇⁻¹) = ℚ(cos(2π/7)) memenuhi [E : K] = |H| = 2. Latihan: Dalam perluasan Galois E/ℚ dengan Gal(E/ℚ) ≅ D₄ (orde 8), jika H subgrup siklik orde 4, berapakah derajat [E : E^H]?</p>
<h4>Batas Cakupan</h4>
<p>Menghitung derajat [E : K] (bagian atas menara F ⊆ K ⊆ E); perhitungan derajat bawah [K : F] sebagai indeks subgrup dibahas pada subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 6B dan Bab 7D; mendasari Bab 8B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 32.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara [E : K] = |H| dan [K : F] = |H| (ingat pembalikan inklusi: subgrup BESAR H berkorespondensi dengan submedan KECIL K, sehingga jarak E ke K sebesar |H|, sedangkan jarak K ke F sebesar indeks [G : H]!).</p>
</details>
<details>
<summary><h3>B. Derajat submedan antara sebagai indeks subgrup</h3></summary>
<p><strong>Catatan:</strong> Inti: dari hukum menara [E : F] = [E : K][K : F] dan |G| = [G : H]|H| serta [E : K] = |H| dan [E : F] = |G|, langsung diperoleh [K : F] = [G : H]; peran penerjemah indeks ke derajat bawah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan rumus [K : F] = [G : H] = |G|/|H| dalam korespondensi Galois serta menggunakannya untuk mencari derajat submedan antara.</p>
<h4>Poin bahasan</h4>
<p>• Menyamakan [E : F] = |G| dan [E : K] = |H| dalam hukum menara; • Menyimpulkan [K : F] = |G|/|H| = [Gal(E/F) : Gal(E/K)]; • Menyaring submedan berderajat d atas F dengan mencari subgrup berindeks d di G</p>
<h4>Definisi &amp; notasi</h4>
<p>Indeks subgrup H dalam grup berhingga G adalah [G : H] = |G| / |H|. Dalam korespondensi K ↔ H, derajat bawahnya adalah [K : F] = [G : H].</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Terapkan hukum menara pada F ⊆ K ⊆ E: [E : F] = [E : K][K : F]. (2) Substitusi [E : F] = |G| (Bab 6B) dan [E : K] = |H| (Bab 8A). (3) Diperoleh |G| = |H|⋅[K : F], sehingga [K : F] = |G|/|H| = [G : H]. (4) Untuk mencari semua submedan berderajat d atas F, cari semua subgrup G berorde |G|/d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(ζ₇) dengan G ≅ C₆, untuk H berorde 2, derajat submedan tetap K = ℚ(cos(2π/7)) atas ℚ adalah [K : ℚ] = [C₆ : C₂] = 6/2 = 3. Sebaliknya, karena C₆ punya tepat satu subgrup berindeks 2 (yaitu subgrup berorde 3), E memuat tepat satu submedan kuadratik atas ℚ (yakni ℚ(√−7)). Latihan: Dalam perluasan Galois E/ℚ bergrup S₄ (orde 24), apakah ada submedan K dengan [K : ℚ] = 2? Bagaimana dengan [K : ℚ] = 3 atau [K : ℚ] = 8?</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan rumus derajat dua tingkat [K : F] = [G : H] dan [E : K] = |H|; kasus ekstrem K = F, K = E dibahas pada subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 8A dan Buku 20 Bab 7C; mendasari Bab 8C–E dan Bab 10. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [K : F] = |H| dan [E : K] = [G : H] (terbalik); mengira adanya pembagi d ∣ |G| selalu menjamin ada submedan berderajat d atas F (salah bila G tidak punya subgrup berindeks d, misal A₄ berorde 12 tak punya subgrup orde 6 sehingga tak ada submedan berderajat 2!).</p>
</details>
<details>
<summary><h3>C. Dua ekstrem korespondensi: dasar dan penuh</h3></summary>
<p><strong>Catatan:</strong> Inti: titik ekstrem kisi memetakan K = F ke H = G (dengan [F : F] = [G : G] = 1, [E : F] = |G|) dan K = E ke H = {id} (dengan [E : F] = [G : {id}] = |G|, [E : E] = 1); peran jangkar konsistensi rumus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi kedua titik ekstrem korespondensi Galois (F ↔ G dan E ↔ {id}) serta menggunakan kontrasnya untuk menguji validitas diagram kisi.</p>
<h4>Poin bahasan</h4>
<p>• Memverifikasi F ↔ Gal(E/F) = G beserta derajatnya; • Memverifikasi E ↔ Gal(E/E) = {id} beserta derajatnya; • Menggunakan ujung ekstrem untuk mengaudit konsistensi penempatan submedan-subgrup</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kisi Submedan(E/F), elemen terkecil adalah F dan terbesar adalah E. Dalam kisi Subgrup(G), elemen terkecil adalah {id} dan terbesar adalah G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji ekstrem bawah medan (K = F): Φ(F) = Gal(E/F) = G, dan Ψ(G) = E^G = F (Bab 6C); rumus derajat memberi [F : F] = [G : G] = 1 dan [E : F] = |G|. (2) Uji ekstrem atas medan (K = E): Φ(E) = Gal(E/E) = {id} (karena hanya id yang menahan semua elemen E), dan Ψ({id}) = E^{{id}} = E; rumus derajat memberi [E : F] = [G : {id}] = |G| dan [E : E] = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada diagram kisi E = ℚ(√2, √3) atas ℚ: di puncak medan duduk E (berderajat 4 atas ℚ) berpadanan dengan {id} (orde 1); di tengah duduk tiga medan kuadratik ℚ(√2), ℚ(√3), ℚ(√6) (derajat 2) berpadanan dengan tiga subgrup orde 2; di dasar medan duduk ℚ (derajat 1) berpadanan dengan V₄ (orde 4). Latihan: Gambarkan struktur korespondensi kedua ekstrem (berserta derajat dan indeks) untuk perluasan siklik berderajat p (p prima) di mana tidak ada submedan antara sejati.</p>
<h4>Batas Cakupan</h4>
<p>Memeriksa batas ekstrem diagram kisi Galois; operasi kisi gabungan (join) dan irisan (meet) dibahas pada subbab D–E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7E dan Bab 8A–B; mendasari Bab 8D–E dan Bab 10E. Rujukan: T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar kisi dengan {id} di puncak dan E di dasar tanpa sadar kedua kisi dibalik orientasinya; lupa bahwa ekstrem E selalu berkorespondensi dengan subgrup trivial {id}.</p>
</details>
<details>
<summary><h3>D. Kompositum medan dan irisan subgrup</h3></summary>
<p><strong>Catatan:</strong> Inti: elemen σ ∈ G menahan kompositum K₁K₂ titik demi titik jika dan hanya jika σ menahan K₁ dan K₂ sekaligus, sehingga Gal(E / K₁K₂) = Gal(E/K₁) ∩ Gal(E/K₂); peran rumus meet-join pertama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan korespondensi antara kompositum dua submedan antara K₁K₂ dengan irisan dua subgrup H₁ ∩ H₂.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan Gal(E / K₁K₂) = Gal(E/K₁) ∩ Gal(E/K₂); • Membuktikan E^{H₁ ∩ H₂} = E^{H₁} E^{H₂} lewat bijeksi korespondensi; • Menghitung derajat kompositum [K₁K₂ : F] = [G : H₁ ∩ H₂]</p>
<h4>Definisi &amp; notasi</h4>
<p>Di dalam E/F, operasi batas atas terkecil (join) dua submedan K₁, K₂ adalah kompositum K₁K₂, sedangkan batas bawah terbesar (meet) dua subgrup H₁, H₂ adalah irisan H₁ ∩ H₂.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil σ ∈ G. σ menahan K₁K₂ titik demi titik ⇔ σ menahan pembangkit K₁ ∪ K₂ ⇔ σ ∈ Gal(E/K₁) dan σ ∈ Gal(E/K₂) ⇔ σ ∈ Gal(E/K₁) ∩ Gal(E/K₂). (2) Jadi Φ(K₁K₂) = Φ(K₁) ∩ Φ(K₂). (3) Substitusi K_i = E^{H_i} (dengan Φ(K_i) = H_i) dan terapkan Ψ di kedua sisi memberi E^{H₁}E^{H₂} = Ψ(H₁ ∩ H₂) = E^{H₁ ∩ H₂}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(∛2, ω) dengan G = S₃, ambil K₁ = ℚ(∛2) (H₁ = ⟨(2 3)⟩ orde 2) dan K₂ = ℚ(∛2ω) (H₂ = ⟨(1 3)⟩ orde 2). Irisan H₁ ∩ H₂ = {id} (orde 1). Menurut rumus di atas, kompositum K₁K₂ harus berkorespondensi dengan {id}, yakni K₁K₂ = E! Memang ℚ(∛2, ∛2ω) = ℚ(∛2, ω) = E. Latihan: Di E = ℚ(∜2, i) dengan G = D₄ (orde 8), jika H₁, H₂ adalah dua subgrup berorde 2 berbeda yang masing-masing menukar pasangan akar berbeda sehingga H₁ ∩ H₂ = {id}, apa kompositum kedua medan tetapnya?</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan kompositum medan dengan irisan subgrup dalam anti-isomorfisme kisi Galois; operasi pasangannya (irisan medan dan subgrup pembangkit) dibahas di subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7E dan Buku 20 Bab 18C; mendasari Bab 8E dan Bab 10E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; S. Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Gal(E / K₁K₂) = ⟨H₁, H₂⟩ (terbalik! Karena Φ membalik urutan, join medan K₁K₂ berubah menjadi meet subgrup H₁ ∩ H₂); lupa bahwa H₁ ∩ H₂ selalu merupakan subgrup (sedangkan H₁ ∪ H₂ umumnya bukan).</p>
</details>
<details>
<summary><h3>E. Irisan medan dan subgrup yang dibangkitkan</h3></summary>
<p><strong>Catatan:</strong> Inti: elemen E diam di bawah pembangkit ⟨H₁, H₂⟩ jika dan hanya jika ia diam di bawah H₁ dan H₂ sekaligus, sehingga E^{⟨H₁, H₂⟩} = E^{H₁} ∩ E^{H₂} dan Gal(E / K₁ ∩ K₂) = ⟨Gal(E/K₁), Gal(E/K₂)⟩; peran rumus meet-join kedua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan korespondensi antara irisan dua submedan K₁ ∩ K₂ dengan subgrup terkecil ⟨H₁, H₂⟩ yang dibangun oleh H₁ ∪ H₂.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan E^{⟨H₁, H₂⟩} = E^{H₁} ∩ E^{H₂}; • Membuktikan Gal(E / K₁ ∩ K₂) = ⟨Gal(E/K₁), Gal(E/K₂)⟩; • Menghitung derajat irisan [K₁ ∩ K₂ : F] = [G : ⟨H₁, H₂⟩]</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua subgrup H₁, H₂ ≤ G, subgrup yang dibangkitkan oleh H₁ ∪ H₂ adalah ⟨H₁, H₂⟩ (irisan seluruh subgrup G yang memuat H₁ dan H₂; berbeda dari H₁H₂ bila tak saling menormalkan!).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil x ∈ E. x ∈ E^{⟨H₁, H₂⟩} ⇔ σ(x) = x ∀σ ∈ H₁ ∪ H₂ (sebab jika tiap pembangkit H₁ ∪ H₂ menahan x, seluruh hasil kali/invers di ⟨H₁, H₂⟩ juga menahan x) ⇔ x ∈ E^{H₁} dan x ∈ E^{H₂} ⇔ x ∈ E^{H₁} ∩ E^{H₂}. (2) Jadi Ψ(⟨H₁, H₂⟩) = Ψ(H₁) ∩ Ψ(H₂). (3) Terapkan Φ pada K_i = Ψ(H_i) untuk memperoleh Gal(E / K₁ ∩ K₂) = ⟨Gal(E/K₁), Gal(E/K₂)⟩.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(∛2, ω) dengan K₁ = ℚ(∛2) (H₁ = ⟨(2 3)⟩) dan K₂ = ℚ(∛2ω) (H₂ = ⟨(1 3)⟩), dua transposisi berbeda (2 3) dan (1 3) membangkitkan seluruh S₃ (orde 6). Maka K₁ ∩ K₂ = E^{S₃} = ℚ (berderajat [S₃ : S₃] = 1 atas ℚ)! Latihan: Jika K₁, K₂ dua submedan antara di E/F dengan [K₁ : F] = 3, [K₂ : F] = 5, tentukan K₁ ∩ K₂ dan [K₁K₂ : F] menggunakan rumus kisi subgrup!</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan anti-isomorfisme penuh kisi Galois (join ↔ meet dan meet ↔ join); pembahasan submedan normal dan grup kuosien dimulai pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 8D; mendasari Bab 9 dan Bab 10E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Menulis Gal(E / K₁ ∩ K₂) = H₁ ∪ H₂ atau H₁H₂ (padahal H₁ ∪ H₂ bukan subgrup dan H₁H₂ hanya subgrup jika salah satu menormalkan yang lain—harus ⟨H₁, H₂⟩!).</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Submedan normal dan grup kuosien</h2></summary>
<p><strong>Catatan:</strong> Membuktikan bagian akhir Teorema Fundamental Teori Galois: korespondensi submedan normal K/F dengan subgrup normal H ◁ G dan isomorfisme Gal(K/F) ≅ G/H.</p>
<details>
<summary><h3>A. Subgrup konjugat dari citra submedan</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk setiap σ ∈ G = Gal(E/F) dan submedan K ↔ H, automorfisme τ menahan citra σ(K) jika dan hanya jika σ⁻¹τσ menahan K, memaksa Gal(E / σ(K)) = σ H σ⁻¹; peran jembatan konjugasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan identitas konjugasi Gal(E / σ(K)) = σ Gal(E/K) σ⁻¹ serta E^{σHσ⁻¹} = σ(E^H) dalam korespondensi Galois.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan τ ∈ Gal(E / σ(K)) ⇔ σ⁻¹τσ ∈ Gal(E/K); • Menyimpulkan hubungan pasangan submedan konjugat σ(K) dengan subgrup konjugat σHσ⁻¹; • Menghubungkan medan isomorfik dalam E dengan subgrup konjugat di G</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subgrup H ≤ G dan σ ∈ G, subgrup konjugatnya adalah σHσ⁻¹ = {σhσ⁻¹ : h ∈ H}. Untuk submedan K ⊆ E, citra konjugatnya adalah σ(K) = {σ(k) : k ∈ K}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil sembarang τ ∈ G. (2) τ ∈ Gal(E / σ(K)) ⇔ τ(σ(k)) = σ(k) ∀k ∈ K. (3) Terapkan σ⁻¹ di kedua sisi: (σ⁻¹τσ)(k) = k ∀k ∈ K ⇔ σ⁻¹τσ ∈ Gal(E/K) = H ⇔ τ ∈ σHσ⁻¹. (4) Jadi Φ(σ(K)) = σHσ⁻¹; menerapkan Ψ memberi E^{σHσ⁻¹} = σ(E^H).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(∛2, ω) dengan G = S₃, submedan K₁ = ℚ(∛2) ditahan oleh H₁ = {id, τ} (τ(∛2) = ∛2, τ(ω) = ω²). Ambil ρ ∈ G dengan ρ(∛2) = ∛2ω, ρ(ω) = ω. Maka ρ(K₁) = ℚ(∛2ω), dan subgrup penahannya adalah konjugat ρH₁ρ⁻¹ = {id, ρτρ⁻¹} (yang menahan ∛2ω dan memetakan ∛2 ke ∛2ω²). Latihan: Buktikan bahwa dua submedan antara K₁, K₂ di E/F adalah F-isomorfik jika dan hanya jika subgrup H₁, H₂ berkonjugat di Gal(E/F).</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan aksi konjugasi di grup G dengan aksi automorfisme pada submedan E; penerapannya pada karakterisasi normalitas K/F dibahas di subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 1E dan Bab 7D; mendasari Bab 9B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara σHσ⁻¹ dan σ⁻¹Hσ untuk Gal(E / σ(K)) (cek cepat: jika τ = σhσ⁻¹, maka τ(σ(k)) = σh(k) = σ(k)!); lupa bahwa sifat ini berlaku untuk sembarang submedan antara K, bukan hanya K normal.</p>
</details>
<details>
<summary><h3>B. Karakterisasi normalitas submedan lewat subgrup normal</h3></summary>
<p><strong>Catatan:</strong> Inti: K/F normal ⇔ σ(K) = K ∀σ ∈ G (Bab 2E), dan lewat bijeksi Bab 7D serta rumus konjugasi Bab 9A, σ(K) = K ⇔ σHσ⁻¹ = H ∀σ ∈ G ⇔ H ◁ G; peran bagian kedua Teorema Fundamental.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa submedan antara K/F adalah perluasan normal (sehingga Galois) atas F jika dan hanya jika subgrup korespondennya H = Gal(E/K) adalah subgrup normal dari G = Gal(E/F).</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan K/F normal ⇔ ∀σ ∈ G, σ(K) = K; • Menerapkan Bab 9A untuk mengubah σ(K) = K menjadi σHσ⁻¹ = H; • Menyimpulkan K/F Galois ⇔ H ◁ G</p>
<h4>Definisi &amp; notasi</h4>
<p>Subgrup H ≤ G disebut subgrup normal, ditulis H ◁ G, jika σHσ⁻¹ = H untuk semua σ ∈ G. Submedan antara K/F otomatis terpisahkan (karena E/F terpisahkan), sehingga K/F Galois ⇔ K/F normal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Jika K/F normal, setiap σ ∈ G membatasi ke pembenaman K ↪ E ⊆ F̄ atas F, sehingga σ(K) = K (Bab 2E). (2) Sebaliknya, jika σ(K) = K ∀σ ∈ G, untuk sembarang α ∈ K dan konjugatnya β ∈ F̄, perluas pembenaman F(α) ≅ F(β) ke τ ∈ G (karena E/F normal, β ∈ E dan τ ∈ Aut_F(E) = G), memberi β = τ(α) ∈ τ(K) = K; maka K/F normal. (3) Lewat bijeksi Φ dan Bab 9A: (∀σ ∈ G, σ(K) = K) ⇔ (∀σ ∈ G, Φ(σ(K)) = Φ(K)) ⇔ (∀σ ∈ G, σHσ⁻¹ = H) ⇔ H ◁ G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(∛2, ω) dengan G = S₃: subgrup H₁ = {id, τ} (orde 2) TIDAK normal di S₃ (konjugatnya berbeda), sehingga medan tetapnya ℚ(∛2) TIDAK normal atas ℚ. Sebaliknya, subgrup A₃ = ⟨ρ⟩ (berorde 3, indeks 2) NORMAL di S₃, sehingga medan tetapnya ℚ(ω) NORMAL (dan Galois) atas ℚ! Latihan: Buktikan bahwa jika [K : F] = 2 di dalam perluasan Galois E/F, maka Gal(E/K) wajib normal di Gal(E/F).</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan ekuivalensi K/F Galois ⇔ H ◁ G; cara membatasi σ ∈ G ke K untuk membangun grup Galois K/F dibahas pada subbab C–E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 2E, Bab 7D, dan Bab 9A; mendasari Bab 9C–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4>
<p>Mengira H ◁ G berkorespondensi dengan E/K normal (E/K SELALU normal bahkan saat H tidak normal!; yang diuji oleh H ◁ G adalah normalitas K/F di bawahnya!).</p>
</details>
<details>
<summary><h3>C. Homomorfisme pembatasan automorfisme ke submedan normal</h3></summary>
<p><strong>Catatan:</strong> Inti: saat K/F normal, σ(K) = K ∀σ ∈ G menjamin pembatasan res(σ) = σ|_K merupakan elemen sah dari Gal(K/F), mendefinisikan homomorfisme grup res: Gal(E/F) → Gal(K/F) dengan ker(res) = Gal(E/K); peran pengait kuosien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan peta pembatasan res: Gal(E/F) → Gal(K/F) ketika K/F Galois dan membuktikan bahwa res adalah homomorfisme grup dengan kernel tepat Gal(E/K).</p>
<h4>Poin bahasan</h4>
<p>• Memverifikasi σ|_K ∈ Gal(K/F) karena σ(K) = K dan σ|_F = id_F; • Membuktikan res(σ ∘ τ) = res(σ) ∘ res(τ); • Menentukan ker(res) = {σ ∈ Gal(E/F) : σ|_K = id_K} = Gal(E/K)</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk submedan normal K/F dalam perluasan Galois E/F, peta pembatasan res: Gal(E/F) → Gal(K/F) didefinisikan oleh res(σ) = σ|_K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Terdefinisi baik: karena K/F normal, σ(K) = K (Bab 9B), sehingga σ|_K: K → K bijektif dan mengawetkan operasi medan serta F; jadi σ|_K ∈ Aut_F(K) = Gal(K/F). (2) Homomorfisme: untuk semua k ∈ K, res(σ ∘ τ)(k) = σ(τ(k)) = (σ|_K ∘ τ|_K)(k). (3) Kernel: σ ∈ ker(res) ⇔ σ|_K = id_K ⇔ σ ∈ Gal(E/K) = H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(√2, √3) atas ℚ dan K = ℚ(√2), karena K/ℚ normal, pembatasan res: Gal(E/ℚ) → Gal(ℚ(√2)/ℚ) mengirim: (√2 ↦ √2, √3 ↦ ±√3) ke id_K, dan (√2 ↦ −√2, √3 ↦ ±√3) ke konjugasi √2 ↦ −√2. Jelas ker(res) = {id, τ} = Gal(E / ℚ(√2)). Latihan: Mengapa peta pembatasan res: Gal(E/ℚ) → Aut_ℚ(K) gagal terdefinisi dengan baik bila E = ℚ(∛2, ω) dan K = ℚ(∛2)?</p>
<h4>Batas Cakupan</h4>
<p>Membangun homomorfisme pembatasan dan menghitung kernelnya; pembuktian bahwa res bersifat surjektif dibahas pada subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9B; diselesaikan oleh Bab 9D–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 32.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mendefinisikan peta pembatasan Gal(E/F) → Gal(K/F) tanpa mengecek K/F normal (bila K/F tidak normal, σ(K) bisa keluar dari K sehingga σ|_K bukan automorfisme K!); lupa bahwa ker(res) adalah Gal(E/K), bukan Gal(K/F).</p>
</details>
<details>
<summary><h3>D. Surjektivitas peta pembatasan lewat perluasan isomorfisme</h3></summary>
<p><strong>Catatan:</strong> Inti: setiap τ ∈ Gal(K/F) memperluas dirinya menjadi σ ∈ Gal(E/F) karena E medan pemecah atas F (Bab 11A Buku 20), atau langsung dari perbandingan orde |im(res)| = |G|/|H| = [K : F] = |Gal(K/F)|; peran penjamin surjektivitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa peta pembatasan res: Gal(E/F) → Gal(K/F) bersifat surjektif baik melalui argumen orde/indeks maupun perluasan medan pemecah.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan |im(res)| = |G / ker(res)| = [G : H] = [K : F]; • Menggunakan K/F Galois ⇒ |Gal(K/F)| = [K : F]; • Menyimpulkan res surjektif (atau lewat perluasan automorfisme medan pemecah)</p>
<h4>Definisi &amp; notasi</h4>
<p>Surjektivitas res: Gal(E/F) → Gal(K/F) berarti setiap F-automorfisme pada submedan normal K dapat diperluas ke paling sedikit satu F-automorfisme pada medan penuh E.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Metode Orde (paling ringkas): menurut Teorema Isomorfisme Pertama untuk grup, |im(res)| = |G| / |ker(res)| = |G| / |Gal(E/K)| = [G : H] = [K : F] (Bab 8B). Karena K/F Galois, |Gal(K/F)| = [K : F] (Bab 6B). Karena im(res) ≤ Gal(K/F) berhingga berorde sama, im(res) = Gal(K/F). (2) Metode Konstruktif: karena E medan pemecah f ∈ F[x] ⊆ K[x], tiap τ ∈ Gal(K/F) memenuhi τ(f) = f, sehingga Buku 20 Bab 11A memperluas τ ke automorfisme σ: E → E.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(∛2, ω) dan submedan normal K = ℚ(ω) berderajat 2 atas ℚ: kita tahu [G : A₃] = 6/3 = 2 = |Gal(ℚ(ω)/ℚ)|. Maka konjugasi τ(ω) = ω² pada K pasti terangkat ke E (diwakili oleh elemen berorde 2 di S₃, misal ∛2 ↦ ∛2, ω ↦ ω² dan dua akar kompleks lain). Latihan: Gunakan argumen medan pemecah untuk memperluas τ: ℚ(√2) → ℚ(√2) (√2 ↦ −√2) menjadi automorfisme pada E = ℚ(∜2, i).</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan surjektivitas peta pembatasan; pernyataan akhir isomorfisme grup kuosien dirumuskan pada subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 6B, Bab 8B, dan Bab 9C; langsung menghasilkan Bab 9E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa perluasan non-normal K/F berarti τ ∈ Aut_F(K) tidak bisa diperluas ke Gal(E/F) (padahal τ selalu terangkat ke N_G(H) ≤ Gal(E/F)); yang tidak mungkin pada kasus non-normal hanyalah membatasi sebarang σ ∈ Gal(E/F) ke Aut_F(K) atau mengharapkan Gal(E/F) → Aut_F(K).</p>
</details>
<details>
<summary><h3>E. Isomorfisme grup kuosien terhadap grup Galois submedan</h3></summary>
<p><strong>Catatan:</strong> Inti: menggabungkan ker(res) = Gal(E/K) dan surjektivitas res lewat Teorema Isomorfisme Pertama menghasilkan Gal(K/F) ≅ Gal(E/F) / Gal(E/K); peran penutup Teorema Fundamental Teori Galois.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan dan menerapkan isomorfisme Gal(K/F) ≅ Gal(E/F) / Gal(E/K) saat K/F merupakan subperluasan normal dalam perluasan Galois berhingga E/F.</p>
<h4>Poin bahasan</h4>
<p>• Menerapkan Teorema Isomorfisme Pertama pada res: Gal(E/F) ↠ Gal(K/F); • Memperoleh Gal(K/F) ≅ G / H dengan H = Gal(E/K) ◁ G; • Menggunakan isomorfisme kuosien untuk menghitung grup Galois submedan normal</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Fundamental Teori Galois (Bagian Kuosien): Jika E/F Galois berhingga dengan grup G = Gal(E/F) dan K/F subperluasan normal (H = Gal(E/K) ◁ G), maka Gal(K/F) ≅ G / H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Dari Bab 9C, res: Gal(E/F) → Gal(K/F) homomorfisme dengan kernel H = Gal(E/K). (2) Dari Bab 9D, res surjektif. (3) Teorema Isomorfisme Pertama grup memberi Gal(E/F) / Gal(E/K) ≅ Gal(K/F).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(∛2, ω)/ℚ dengan G ≅ S₃ dan submedan normal K = ℚ(ω) berkorespondensi dengan H = A₃ ◁ S₃, diperoleh Gal(ℚ(ω)/ℚ) ≅ S₃ / A₃ ≅ C₂. Pada E = ℚ(∜2, i)/ℚ dengan G ≅ D₄ (orde 8) dan K = ℚ(√2, i) ↔ Z(D₄) = {id, r²} ◁ D₄ (orde 2), diperoleh Gal(ℚ(√2, i)/ℚ) ≅ D₄ / Z(D₄) ≅ C₂ × C₂ = V₄! Latihan: Jika E/ℚ berderajat 12 dengan grup D₆ dan K submedan normal berderajat 6 atas ℚ, tentukan grup Gal(K/ℚ).</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan ketiga bagian Teorema Fundamental Teori Galois; penerapan lengkap pada kasus bikwadratik dan kubik dibahas pada Bab 10 dan Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 9C–D; dipakai pada Bab 10–11 dan Bab 15D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Menulis Gal(E/K) ≅ G / Gal(K/F) (terbalik total: Gal(E/K) adalah SUBGRUP NORMAL H, bukan kuosiennya!); lupa syarat H ◁ G sebelum membentuk grup kuosien G/H.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Dossier bikwadratik</h2></summary>
<p><strong>Catatan:</strong> Menyusun dossier lengkap Galois untuk perluasan bikwadratik ℚ(√a, √b)/ℚ: empat pemetaan tanda, struktur V₄, medan tetap tiap subgrup, dan diagram kisi lengkap.</p>
<details>
<summary><h3>A. Empat pemetaan perubahan tanda pada akar kuadrat</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk E = ℚ(√a, √b) berderajat 4 (a, b, ab ∉ ℚ²), masing-masing pembangkit √a, √b bisa dipetakan ke ±√a, ±√b secara independen karena x² − b tetap taktereduksi atas ℚ(√a), memberi 4 automorfisme eksplisit; peran konstruksi grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonstruksi secara eksplisit keempat automorfisme dalam Gal(ℚ(√a, √b)/ℚ) dan memverifikasi aksinya pada basis {1, √a, √b, √(ab)}.</p>
<h4>Poin bahasan</h4>
<p>• Memastikan [ℚ(√a, √b) : ℚ] = 4 dengan basis {1, √a, √b, √(ab)}; • Mengonstruksi σ(√a) = −√a, σ(√b) = √b dan τ(√a) = √a, τ(√b) = −√b; • Menghitung aksi σ, τ, dan στ pada seluruh elemen basis</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perluasan bikwadratik E = ℚ(√a, √b) (a, b, ab ∉ ℚ²), E medan pemecah (x² − a)(x² − b) atas ℚ sehingga Galois berderajat 4. Basisnya atas ℚ adalah {1, √a, √b, √(ab)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Karena [ℚ(√a, √b) : ℚ(√a)] = 2 (x² − b taktereduksi atas ℚ(√a)), dua pembenaman ℚ(√a) ↪ ℚ(√a) (√a ↦ ±√a) masing-masing bercabang menjadi 2 automorfisme (√b ↦ ±√b). (2) Definisikan σ(c₀ + c₁√a + c₂√b + c₃√(ab)) = c₀ − c₁√a + c₂√b − c₃√(ab) dan τ membalik tanda √b serta √(ab). (3) Komposisi στ membalik tanda √a dan √b namun menjaga √(ab) tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di E = ℚ(√2, √3): untuk x = 2 + 5√2 − √3 + 4√6, berlaku σ(x) = 2 − 5√2 − √3 − 4√6, τ(x) = 2 + 5√2 + √3 − 4√6, dan (στ)(x) = 2 − 5√2 + √3 + 4√6. Latihan: Tentukan aksi keempat automorfisme tersebut pada elemen primitif γ = √2 + √3 dan verifikasi keempatnya menjadi akar x⁴ − 10x² + 1.</p>
<h4>Batas Cakupan</h4>
<p>Mengonstruksi empat automorfisme bikwadratik secara konkret; identifikasi struktur grupnya sebagai grup empat Klein V₄ dibahas pada subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 6E dan Buku 20 Bab 8B–C; mendasari Bab 10B–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §54.</p>
<h4>Kesalahan umum</h4>
<p>Mengira √(ab) tetap di bawah σ maupun τ (lupa bahwa √(ab) = √a⋅√b sehingga σ(√(ab)) = σ(√a)σ(√b) = −√(ab)!); menganggap perubahan tanda tetap memberi 4 automorfisme untuk ℚ(√2, √8) (hanya 2!).</p>
</details>
<details>
<summary><h3>B. Identifikasi grup Galois sebagai grup empat Klein V₄</h3></summary>
<p><strong>Catatan:</strong> Inti: setiap elemen tak-identitas σ, τ, στ memenuhi g² = id dan στ = τσ, membuktikan Gal(ℚ(√a, √b)/ℚ) ≅ C₂ × C₂ = V₄ (bukan C₄); peran analisis struktur grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa Gal(ℚ(√a, √b)/ℚ) isomorfik dengan grup empat Klein V₄ = C₂ × C₂ dan mendaftar seluruh 5 subgrupnya.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung orde setiap elemen: σ² = τ² = (στ)² = id; • Memverifikasi sifat abelian στ = τσ pada pembangkit; • Mendaftar semua 5 subgrup V₄: {id}, ⟨σ⟩, ⟨τ⟩, ⟨στ⟩, dan V₄</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup empat Klein V₄ ≅ C₂ × C₂ adalah grup abelian berorde 4 di mana seluruh elemen tak-identitasnya berorde 2. Karena abelian, seluruh subgrup V₄ otomatis normal di V₄.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji σ²(√a) = σ(−√a) = √a dan σ²(√b) = √b ⇒ σ² = id; serupa τ² = id. (2) Cek komutativitas: (στ)(√a) = −√a = (τσ)(√a) dan (στ)(√b) = −√b = (τσ)(√b) ⇒ στ = τσ, sehingga (στ)² = σ²τ² = id. (3) Karena tidak ada elemen berorde 4, G ≅ V₄ (bukan C₄). (4) Subgrup sejati nontrivialnya tepat ada 3, masing-masing berorde 2: H₁ = ⟨σ⟩, H₂ = ⟨τ⟩, H₃ = ⟨στ⟩.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(√2, i) (a = 2, b = −1): σ(√2) = −√2, σ(i) = i; τ(√2) = √2, τ(i) = −i (konjugasi kompleks). Jelas σ² = τ² = (στ)² = id dan στ = τσ, sehingga Gal(ℚ(√2, i)/ℚ) ≅ V₄. Bandingkan dengan ℚ(ζ₅)/ℚ berderajat 4, yang grupnya siklik C₄ (berorde 4 dan punya tepat 1 subgrup berorde 2!). Latihan: Tentukan tabel Cayley lengkap bagi G = {id, σ, τ, στ} untuk ℚ(√3, √5)/ℚ.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan struktur V₄ berikut daftar subgrupnya; penentuan medan tetap untuk masing-masing subgrup dilakukan di subbab C–D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10A; mendasari Bab 10C–E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 32.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap grup berorde 4 adalah siklik C₄ (padahal V₄ dan C₄ dibedakan secara tajam oleh jumlah elemen orde 2 dan jumlah subgrup orde 2); lupa bahwa semua subgrup V₄ otomatis normal.</p>
</details>
<details>
<summary><h3>C. Medan tetap untuk subgrup pembalik satu tanda</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk H₁ = ⟨σ⟩ (yang membalik √a dan menahan √b), persamaan σ(x) = x pada basis {1, √a, √b, √(ab)} menihilkan koefisien √a dan √(ab), menghasilkan E^{H₁} = ℚ(√b) (dan secara simetris E^{⟨τ⟩} = ℚ(√a)); peran komputasi medan tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung secara aljabar medan tetap E^{⟨σ⟩} dan E^{⟨τ⟩} pada perluasan bikwadratik dengan menyamakan koefisien basis.</p>
<h4>Poin bahasan</h4>
<p>• Menyelesaikan σ(c₀ + c₁√a + c₂√b + c₃√(ab)) = c₀ + c₁√a + c₂√b + c₃√(ab); • Menyimpulkan c₁ = c₃ = 0 sehingga E^{⟨σ⟩} = ℚ(√b); • Memverifikasi kesesuaian derajat [ℚ(√b) : ℚ] = [V₄ : ⟨σ⟩] = 2</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subgrup H₁ = {id, σ} berorde 2, elemen tetap x ∈ E^{H₁} adalah elemen E yang memenuhi σ(x) = x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis x = c₀ + c₁√a + c₂√b + c₃√(ab) dengan c_i ∈ ℚ. (2) Hitung σ(x) = c₀ − c₁√a + c₂√b − c₃√(ab). (3) Syarat σ(x) = x memaksa 2c₁√a + 2c₃√(ab) = 0; karena basis bebas linear atas ℚ (dan char ℚ ≠ 2), c₁ = c₃ = 0. (4) Jadi x = c₀ + c₂√b ∈ ℚ(√b), membuktikan E^{⟨σ⟩} = ℚ(√b). Simetrisnya E^{⟨τ⟩} = ℚ(√a).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(√2, i) dengan τ(i) = −i, τ(√2) = √2 (konjugasi kompleks): elemen x = c₀ + c₁√2 + c₂i + c₃i√2 memenuhi τ(x) = x ⇔ c₂ = c₃ = 0 ⇔ x ∈ ℚ(√2) = E ∩ ℝ. Latihan: Tentukan medan tetap E^{⟨σ⟩} untuk E = ℚ(√5, √7) di mana σ(√5) = −√5, σ(√7) = √7.</p>
<h4>Batas Cakupan</h4>
<p>Menghitung medan tetap dari dua subgrup pembalik satu tanda; kasus subgrup diagonal ⟨στ⟩ yang membalik dua tanda dibahas pada subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 7B, Bab 8B, dan Bab 10B; mendasari Bab 10D–E. Rujukan: J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §54; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Keliru memasangkan σ (yang membalik √a dan menahan √b) dengan medan tetap ℚ(√a) (padahal yang tetap di bawah σ adalah √b, sehingga medan tetapnya ℚ(√b)!).</p>
</details>
<details>
<summary><h3>D. Medan tetap untuk subgrup pembalik dua tanda</h3></summary>
<p><strong>Catatan:</strong> Inti: untuk H₃ = ⟨στ⟩ (yang membalik baik √a maupun √b), produk (στ)(√(ab)) = (−√a)(−√b) = +√(ab) tetap diam, sehingga E^{⟨στ⟩} = ℚ(√(ab)); peran penemu submedan kuadratik ketiga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung medan tetap subgrup diagonal ⟨στ⟩ pada perluasan bikwadratik dan membuktikan keberadaannya sebagai submedan kuadratik ketiga.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung (στ)(c₀ + c₁√a + c₂√b + c₃√(ab)) = c₀ − c₁√a − c₂√b + c₃√(ab); • Menyimpulkan c₁ = c₂ = 0 sehingga E^{⟨στ⟩} = ℚ(√(ab)); • Menunjukkan mengapa ketiga submedan kuadratik tersebut berpasangan berbeda</p>
<h4>Definisi &amp; notasi</h4>
<p>Subgrup diagonal H₃ = {id, στ} ≤ V₄ membalik tanda kedua pembangkit √a dan √b sekaligus, namun mengawetkan hasil kalinya √(ab).</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung (στ)(x) = c₀ − c₁√a − c₂√b + c₃√(ab). (2) Syarat (στ)(x) = x memberi 2c₁√a + 2c₂√b = 0 ⇒ c₁ = c₂ = 0. (3) Tersisa x = c₀ + c₃√(ab) ∈ ℚ(√(ab)), sehingga E^{⟨στ⟩} = ℚ(√(ab)). (4) Karena a, b, ab kelas berbeda di ℚ*/(ℚ*)², ketiga submedan ℚ(√a), ℚ(√b), ℚ(√(ab)) berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada E = ℚ(√2, i), komposisi στ memetakan √2 ↦ −√2 dan i ↦ −i, sehingga (στ)(i√2) = (−i)(−√2) = +i√2. Akibatnya medan tetap E^{⟨στ⟩} tepat adalah ℚ(√−2) = ℚ(i√2) (yang bukan ℝ ∩ E maupun ℚ(i)!). Latihan: Untuk E = ℚ(√3, √5), tuliskan ketiga submedan kuadratiknya dan buktikan tidak ada submedan berderajat 2 keempat di E.</p>
<h4>Batas Cakupan</h4>
<p>Melengkapi penentuan seluruh submedan kuadratik pada perluasan bikwadratik; perakitan diagram kisi lengkap dibahas pada subbab E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 10B–C; disintesis pada Bab 10E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 32.</p>
<h4>Kesalahan umum</h4>
<p>Mengira medan tetap dari ⟨στ⟩ haruslah ℚ karena √a dan √b keduanya berubah tanda (lupa memeriksa koordinat ke-4, yaitu √(ab), yang tanda minusnya saling meniadakan!).</p>
</details>
<details>
<summary><h3>E. Diagram kisi lengkap perluasan bikwadratik</h3></summary>
<p><strong>Catatan:</strong> Inti: menggabungkan puncak, tiga submedan kuadratik, dan dasar dengan kisi V₄ memverifikasi semua sifat korespondensi: setiap kompositum dua kuadratik = E, setiap irisan = ℚ, dan ketiganya normal atas ℚ; peran dossier kisi penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun dan memverifikasi diagram kisi lengkap korespondensi Galois untuk perluasan bikwadratik ℚ(√a, √b)/ℚ beserta operasi join, meet, dan normalitasnya.</p>
<h4>Poin bahasan</h4>
<p>• Menggambar kisi submedan ℚ(√a, √b) ↔ kisi subgrup V₄ secara paralel; • Memverifikasi ketiga submedan kuadratik normal atas ℚ (masing-masing punya Gal ≅ V₄/C₂ ≅ C₂); • Memverifikasi hukum join/meet pada ketiga submedan dan subgrup orde 2</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi lengkap perluasan bikwadratik terdiri atas 5 submedan {ℚ, ℚ(√a), ℚ(√b), ℚ(√(ab)), ℚ(√a, √b)} yang berkorespondensi terbalik dengan 5 subgrup {V₄, ⟨τ⟩, ⟨σ⟩, ⟨στ⟩, {id}}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>(1) Susun dua diagram kisi 3-tingkat (tingkat 1, 2, 4 pada medan; orde 4, 2, 1 pada grup). (2) Verifikasi pasangan baris tengah: ℚ(√a) ↔ ⟨τ⟩, ℚ(√b) ↔ ⟨σ⟩, ℚ(√(ab)) ↔ ⟨στ⟩. (3) Verifikasi join dua submedan tengah mana pun menghasilkan E (padanan irisan dua subgrup orde 2 = {id}), dan irisan dua submedan tengah mana pun menghasilkan ℚ (padanan pembangkit dua subgrup orde 2 = V₄). (4) Karena V₄ abelian, tiap subgrup orde 2 normal dan Gal(K_i/ℚ) ≅ V₄/C₂ ≅ C₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kisi ℚ(√2, √3)/ℚ: ℚ(√2)⋅ℚ(√6) = ℚ(√2, √3) ↔ ⟨τ⟩ ∩ ⟨στ⟩ = {id}, sedangkan ℚ(√2) ∩ ℚ(√6) = ℚ ↔ ⟨τ, στ⟩ = V₄. Karena semua submedan antara normal atas ℚ, tidak ada submedan yang bersifat tak-Galois di sini. Latihan: Tunjukkan contoh polinomial kuartik atas ℚ yang medan pemecahnya berderajat 4 dengan kisi HANYA memiliki 3 submedan (bukan 5!), dan jelaskan mengapa grup Galoisnya C₄ alih-alih V₄.</p>
<h4>Batas Cakupan</h4>
<p>Menuntaskan dossier perluasan bikwadratik sebagai model uji kisi abelian; model non-abelian pertama (kubik S₃) dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Bab 8C–E, Bab 9E, dan Bab 10B–D; dirujuk pada Bab 20A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §54.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar ℚ(√a) berpasangan dengan ⟨σ⟩ (tertukar dengan ⟨τ⟩); mengira ada submedan antara lain seperti ℚ(√a + √b) (padahal √a + √b membangkitkan seluruh E berderajat 4!).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Medan pemecah kubik dan S₃</h2></summary>
<p><strong>Catatan:</strong> Batas: analisis medan pemecah kubik taktereduksi f(x) = x³ + px + q di atas Q dengan grup Galois S₃ melalui dua pembangkit, relasi grup simetrik, serta medan tetapnya. Rumus Cardano lengkap dibahas pada Bab 19.</p>
<details>
<summary><h3>A. Derajat enam</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: penempelan akar pertama berderajat 3 dilanjutkan akar kedua berderajat 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan derajat perluasan medan pemecah kubik taktereduksi dengan diskriminan bukan kuadrat.</p>
<h4>Poin bahasan</h4>
<p>• Derajat akar pertama [Q(α₁) : Q] = 3; • Faktorisasi kuadratik sisa atas Q(α₁); • Syarat Δ bukan kuadrat untuk derajat 6</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f(x) ∈ Q[x] kubik taktereduksi berakar α₁, α₂, α₃ di C, dan E = Q(α₁, α₂) medan pemecahnya (sebab α₁ + α₂ + α₃ ∈ Q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bentuk menara Q ⊂ Q(α₁) ⊂ E. 2) Karena f taktereduksi, [Q(α₁) : Q] = 3. 3) Di Q(α₁)[x], f(x) = (x - α₁)g(x) dengan g kuadratik. 4) Jika Δ(f) bukan kuadrat di Q, g taktereduksi atas Q(α₁), sehingga [E : Q] = 3 × 2 = 6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x³ - 2 berakar ∛2, ∛2·ω, ∛2·ω² (ω = e^(2πi/3)). Karena Q(∛2) ⊂ R dan kedua akar lain kompleks, [Q(∛2, ω) : Q] = 6. Latihan: hitung [E : Q] untuk x³ - 3x + 1.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada polinomial kubik terpisahkan taktereduksi atas medan berkarakteristik ≠ 2, 3.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan medan pemecah Bab 6E dan mendasari Bab 11B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pengadjoinan satu akar real ∛2 sudah menghasilkan medan pemecah.</p>
</details>
<details>
<summary><h3>B. Dua pembangkit automorfisme</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: membangun automorfisme orde 3 dan refleksi orde 2 lewat perluasan isomorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi dua pembangkit σ dan τ dalam Gal(E/Q) untuk kubik berderajat 6.</p>
<h4>Poin bahasan</h4>
<p>• Automorfisme σ berorde 3 yang merotasi akar; • Automorfisme τ berorde 2 dari konjugasi kompleks; • Keberadaan peta lewat perluasan isomorfisme</p>
<h4>Definisi &amp; notasi</h4>
<p>Karena E/Q Galois berderajat 6, |Gal(E/Q)| = 6. Peta σ ∈ Gal(E/Q) merotasi α₁ ↦ α₂ ↦ α₃ ↦ α₁, sedangkan τ menukar dua akar sambil menetapkan satu akar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Perluas isomorfisme Q(α₁) ≅ Q(α₂) (α₁ ↦ α₂) ke E untuk memperoleh σ berorde 3. 2) Untuk f berakar satu real α₁ dan sepasang konjugat α₂, α₃, pembatasan konjugasi kompleks z ↦ z̄ memberi τ berorde 2 (τ(α₁) = α₁, τ(α₂) = α₃).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Q(∛2, ω), σ mengirim ∛2 ↦ ∛2·ω dan ω ↦ ω (σ³ = id), sedangkan konjugasi kompleks τ mengirim ∛2 ↦ ∛2 dan ω ↦ ω² (τ² = id). Latihan: hitung (σ ∘ τ)(∛2) dan (σ ∘ τ)(ω).</p>
<h4>Batas Cakupan</h4>
<p>Konjugasi kompleks dipakai bila f punya tepat 1 akar real; kasus 3 akar real tetap punya τ via perluasan aljabar.</p>
<h4>Keterkaitan</h4>
<p>Memakai lema perluasan Bab 2B (dan Buku 20 Bab 11A) dan menghasilkan relasi grup di Bab 11C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan nilai σ pada dua akar secara bebas tanpa mengecek konsistensinya dengan relasi akar.</p>
</details>
<details>
<summary><h3>C. Relasi S₃</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: memverifikasi relasi tak-komutatif τστ⁻¹ = σ⁻¹ yang membuktikan Gal(E/Q) ≅ S₃.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan isomorfisme Gal(E/Q) ≅ S₃ melalui pemeriksaan aksi pembangkit pada pembangkit medan.</p>
<h4>Poin bahasan</h4>
<p>• Orde σ³ = id dan τ² = id; • Relasi konjugasi τστ⁻¹ = σ⁻¹; • Daftar 6 elemen grup sebagai permutasi akar</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup S₃ memiliki presentasi ⟨σ, τ | σ³ = 1, τ² = 1, τστ⁻¹ = σ⁻¹⟩. Karena σ dan τ bertindak setia pada {α₁, α₂, α₃}, peta Gal(E/Q) → S₃ bersifat isomorfik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek aksi τσ dan σ⁻¹τ pada pembangkit E (∛2 dan ω). 2) (τσ)(∛2) = τ(∛2·ω) = ∛2·ω² = σ²(∛2) = (σ⁻¹τ)(∛2). 3) (τσ)(ω) = ω² = (σ⁻¹τ)(ω). 4) Jadi τστ⁻¹ = σ⁻¹ dan |⟨σ, τ⟩| = 6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Keenam elemen Gal(Q(∛2, ω)/Q) adalah id, σ = (1 2 3), σ² = (1 3 2), τ = (2 3), στ = (1 2), σ²τ = (1 3); perhatikan στ ≠ τσ. Latihan: susun tabel perkalian S₃.</p>
<h4>Batas Cakupan</h4>
<p>Khusus kubik berderajat medan pemecah 6; kasus diskriminan kuadrat (A₃ ≅ Z₃) tidak menjadi fokus.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pembangkit Bab 11B dan mendasari medan tetap Bab 11D–11E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 32.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap τσ = στ berlaku seperti pada V₄, padahal S₃ non-abelian.</p>
</details>
<details>
<summary><h3>D. Medan tetap subgrup orde 3</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: subgrup normal A₃ berindeks 2 berpadanan dengan perluasan kuadratik Q(√Δ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan medan tetap dari subgrup siklik A₃ = ⟨σ⟩ ≤ S₃ melalui diskriminan kubik.</p>
<h4>Poin bahasan</h4>
<p>• Subgrup normal A₃ = {id, σ, σ²} berindeks 2; • Derajat medan tetap [E^(A₃) : Q] = 2; • Pembangkit eksplisit √Δ ∈ E^(A₃)</p>
<h4>Definisi &amp; notasi</h4>
<p>Subgrup H = ⟨σ⟩ = A₃ berorde 3 dan normal berindeks 2 di S₃. Menurut Teorema Fundamental, E^H/Q Galois berderajat 2 dengan grup S₃/A₃ ≅ Z₂.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan δ = (α₁ - α₂)(α₁ - α₃)(α₂ - α₃) sehingga Δ = δ². 2) Permutasi genap di A₃ mempertahankan tanda δ, jadi σ(δ) = δ dan δ ∈ E^(A₃). 3) Karena Δ bukan kuadrat di Q, [Q(√Δ) : Q] = 2 dan E^(A₃) = Q(√Δ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk x³ - 2, Δ = -108 sehingga √Δ = 6i√3 dan E^(A₃) = Q(i√3) = Q(ω); memang σ(ω) = ω. Latihan: tentukan medan tetap A₃ untuk x³ + x + 1.</p>
<h4>Batas Cakupan</h4>
<p>Khusus subgrup berorde 3 di S₃; diskriminan derajat n ≥ 4 dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Korespondensi Galois Bab 9–10 dan melengkapi kisi S₃ bersama Bab 11E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira medan tetap A₃ adalah Q(∛2), padahal Q(∛2) berderajat 3 dan tidak normal.</p>
</details>
<details>
<summary><h3>E. Medan tetap transposisi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: tiga subgrup konjugat berorde 2 menghasilkan tiga submedan kubik yang tak-normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan medan tetap ketiga transposisi di S₃ dan mengaitkan konjugasi dengan ketidaknormalan submedan.</p>
<h4>Poin bahasan</h4>
<p>• Tiga subgrup berorde 2: ⟨τ⟩, ⟨στ⟩, ⟨σ²τ⟩; • Indeks 3 di S₃ memberi derajat 3 atas Q; • Ketiga submedan saling konjugat dan tidak normal</p>
<h4>Definisi &amp; notasi</h4>
<p>Subgrup berorde 2 di S₃ adalah H₁ = ⟨τ⟩, H₂ = ⟨στ⟩, dan H₃ = ⟨σ²τ⟩, masing-masing berindeks 3 dan saling konjugat (σH₁σ⁻¹ = H₂).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) τ = (2 3) menetapkan α₁, sehingga Q(α₁) ⊆ E^(⟨τ⟩). 2) Karena [Q(α₁) : Q] = 3 = [S₃ : ⟨τ⟩], E^(⟨τ⟩) = Q(α₁). 3) Demikian pula E^(⟨στ⟩) = Q(α₃) dan E^(⟨σ²τ⟩) = Q(α₂). 4) Karena Hᵢ tak-normal di S₃, Q(αᵢ)/Q tak-normal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Q(∛2, ω), ketiga submedan berderajat 3 adalah Q(∛2), Q(∛2·ω), dan Q(∛2·ω²). Tidak ada yang memuat akar lain dari x³ - 2. Latihan: gambar diagram kisi lengkap Q(∛2, ω).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kisi kubik S₃; kisi kuartik dibahas pada Bab 19C.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan kisi S₃ dari Bab 11D dan menjadi prototipe aksi akar Bab 12. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan submedan tetap transposisi sebagai perluasan Galois.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Grup dari aksi pada akar</h2></summary>
<p><strong>Catatan:</strong> Batas: pembenaman grup Galois polinomial terpisahkan ke Sₙ, aksi transitif, siklus prima, transposisi kompleks, dan keterbatasan data akar. Resolven kubik dan reduksi mod p dibahas ringkas di bab lanjutan.</p>
<details>
<summary><h3>A. Pembenaman ke Sₙ</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap automorfisme memermutasi himpunan akar R secara setia, membenamkan Gal(E/F) ke Sₙ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan keberadaan homomorfisme injektif Gal(E/F) ↪ Sₙ untuk polinomial terpisahkan berderajat n.</p>
<h4>Poin bahasan</h4>
<p>• Aksi permutasi σ(R) = R pada n akar berbeda; • Injektivitas karena R membangkitkan E atas F; • Orde |Gal(E/F)| membagi n!</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f(x) ∈ F[x] terpisahkan berderajat n dengan himpunan akar R = {α₁, ..., αₙ} dan medan pemecah E = F(R). Setiap σ ∈ Gal(E/F) memenuhi f(σ(αᵢ)) = σ(f(αᵢ)) = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan Φ : Gal(E/F) → Sym(R) ≅ Sₙ dengan Φ(σ) = σ|_R. 2) Φ adalah homomorfisme grup. 3) Jika Φ(σ) = id_R, maka σ menetapkan F dan setiap pembangkit αᵢ, sehingga σ = id_E. 4) Jadi Φ injektif dan |Gal(E/F)| | n!.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Polinomial (x² - 2)(x² - 3) ∈ Q[x] berderajat 4 memiliki 4 akar ±√2, ±√3; pembenaman ke S₄ injektif dengan citra V₄ berorde 4 (bukan 24). Latihan: tuliskan 4 permutasi V₄ di S₄.</p>
<h4>Batas Cakupan</h4>
<p>Pembenaman unik hingga konjugasi di Sₙ; kasus tak-terpisahkan dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi aksi kubik Bab 11 dan mendasari transitivitas Bab 12B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pembenaman ke Sₙ selalu surjektif atau melupakan syarat R membangkitkan E.</p>
</details>
<details>
<summary><h3>B. Polinomial taktereduksi memberi aksi transitif</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: ketaktereduksian f(x) atas F ekuivalen dengan aksi transitif Gal(E/F) pada R.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan Gal(E/F) bertindak transitif pada akar-akar f(x) jika dan hanya jika f(x) taktereduksi di F[x].</p>
<h4>Poin bahasan</h4>
<p>• Definisi aksi transitif pada R; • Isomorfisme F(αᵢ) ≅ F(αⱼ) untuk f taktereduksi; • Keterbagian n | |Gal(E/F)|</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi G pada R transitif bila untuk tiap αᵢ, αⱼ ∈ R ada σ ∈ G dengan σ(αᵢ) = αⱼ. Jika f monik taktereduksi terpisahkan, f adalah polinomial minimal bagi tiap αᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) (⇒) Jika f taktereduksi, φ : F(αᵢ) → F(αⱼ) (αᵢ ↦ αⱼ) diperluas menjadi σ ∈ Gal(E/F) via lema perluasan. 2) (⇐) Jika aksi transitif, faktor pembentuk orbit f₀(x) = ∏_{β ∈ Orbit(α₁)} (x - β) invarian di bawah Gal(E/F), sehingga f₀ ∈ F[x] dan f₀ = f.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x⁴ - 2 ∈ Q[x] taktereduksi (Eisenstein p = 2), sehingga 4 akarnya membentuk satu orbit di bawah D₄ (4 | 8). Sebaliknya (x² - 2)(x² - 3) punya 2 orbit. Latihan: buktikan n | |Gal(E/F)| saat f taktereduksi.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk sembarang polinomial terpisahkan di atas medan F.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 12A dan menjadi syarat munculnya siklus prima di Bab 12C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; S. Lang, Algebra Ed. 3 (2002), Bab VI §2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap aksi transitif menjamin Gal(E/F) = Sₙ, padahal V₄ dan Z₄ pun transitif pada 4 akar.</p>
</details>
<details>
<summary><h3>C. Derajat prima memberi siklus prima</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: jika f taktereduksi berderajat prima p, p | |Gal(E/F)| sehingga Teorema Cauchy menjamin adanya p-siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan keberadaan p-siklus dalam Gal(E/F) saat polinomial taktereduksi berderajat prima p.</p>
<h4>Poin bahasan</h4>
<p>• Keterbagian p | |Gal(E/F)| dari aksi transitif; • Teorema Cauchy memberi elemen berorde p; • Elemen berorde p di S_p wajib berupa p-siklus</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f ∈ F[x] taktereduksi berderajat prima p, [F(α₁) : F] = p membagi |Gal(E/F)|. Di dalam S_p, permutasi berorde p pasti berupa satu siklus tunggal berpanjang p.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Dari f taktereduksi berderajat p, diperoleh p | |Gal(E/F)|. 2) Menurut Teorema Cauchy, terdapat σ ∈ Gal(E/F) berorde p. 3) Panjang siklus lepas σ di S_p harus membagi p (1 atau p), jadi σ adalah p-siklus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x⁵ - 4x + 2 ∈ Q[x] taktereduksi berderajat p = 5, maka 5 | |Gal(E/Q)| dan Gal(E/Q) ⊆ S₅ memuat suatu 5-siklus. Latihan: jelaskan mengapa argumen ini gagal untuk derajat komposit n = 4.</p>
<h4>Batas Cakupan</h4>
<p>Khas derajat prima p; tidak otomatis menghasilkan n-siklus pada derajat komposit.</p>
<h4>Keterkaitan</h4>
<p>Memakai transitivitas Bab 12B dan digabung dengan Bab 12D untuk membuktikan Gal = S₅ di Bab 18. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira elemen berorde 4 di S₄ selalu 4-siklus (bisa saja di S₆ elemen berorde 3 adalah produk dua 3-siklus).</p>
</details>
<details>
<summary><h3>D. Konjugasi kompleks sebagai transposisi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: tepat n - 2 akar real dan 2 akar konjugat tak-real menjadikan pembatasan konjugasi kompleks sebuah transposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi pembatasan konjugasi kompleks pada E ⊆ C sebagai 2-siklus di Gal(E/Q).</p>
<h4>Poin bahasan</h4>
<p>• Invariansi n - 2 akar real di bawah z ↦ z̄; • Pertukaran tepat 2 akar kompleks β ↔ β̄; • Keterbangkitan S_p oleh p-siklus dan transposisi</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f ∈ Q[x] ⊂ R[x] berderajat n punya tepat n - 2 akar real dan sepasang akar tak-real β, β̄. Karena koefisien f real, konjugasi kompleks τ(z) = z̄ memetakan E ke E.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) τ|_Q = id dan τ(E) = E, sehingga τ ∈ Gal(E/Q). 2) Setiap akar real αᵢ memenuhi τ(αᵢ) = αᵢ. 3) τ(β) = β̄ dan τ(β̄) = β, sehingga τ adalah transposisi (β β̄). 4) Untuk n = p prima, p-siklus + transposisi membangkitkan S_p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x⁵ - 4x + 2 punya f'(x) = 5x⁴ - 4 dengan 2 ekstremum berlawanan tanda, memberi tepat 3 akar real dan 2 tak-real; maka Gal(E/Q) memuat transposisi dan 5-siklus, jadi S₅. Latihan: cek jumlah akar real x⁵ - 6x + 3.</p>
<h4>Batas Cakupan</h4>
<p>Khusus polinomial berkoefisien real dengan medan pemecah di C.</p>
<h4>Keterkaitan</h4>
<p>Bersama Bab 12C membentuk metode identifikasi S_p untuk Bab 18. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §54.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap konjugasi kompleks berupa transposisi tunggal bila ada 4 akar tak-real (menghasilkan produk dua transposisi).</p>
</details>
<details>
<summary><h3>E. Data akar belum menentukan grup sepenuhnya</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: kesamaan derajat taktereduksi dan jumlah akar real tidak selalu membedakan grup Galois secara tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan keterbatasan data akar dalam membedakan subgrup transitif Sₙ melalui kasus berderajat 4.</p>
<h4>Poin bahasan</h4>
<p>• Lima subgrup transitif S₄: Z₄, V₄, D₄, A₄, S₄; • Contoh dua kuartik dengan 0 akar real namun grup berbeda; • Kebutuhan diskriminan dan resolven kubik</p>
<h4>Definisi &amp; notasi</h4>
<p>Di S₄ ada 5 subgrup transitif hingga konjugasi: Z₄ (4), V₄ (4), D₄ (8), A₄ (12), dan S₄ (24). Profil akar real yang identik dapat menghasilkan grup yang berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) x⁴ + 1 dan x⁴ + x + 1 keduanya taktereduksi di Q[x] dan memiliki 0 akar real (4 tak-real). 2) Namun medan pemecah x⁴ + 1 adalah Q(ζ₈) dengan grup V₄ (orde 4). 3) Sebaliknya x⁴ + x + 1 mempunyai grup S₄ (orde 24). 4) Jadi data akar semata belum memadai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x⁴ - 2 (2 akar real, 2 tak-real) bergrup D₄ (orde 8), sedangkan x⁴ - 4x + 2 (2 akar real, 2 tak-real) bergrup S₄ (orde 24). Latihan: mengapa konjugasi kompleks pada x⁴ + 1 memberi permutasi (1 2)(3 4) di V₄?</p>
<h4>Batas Cakupan</h4>
<p>Peringatan metodologis; identifikasi penuh memakai diskriminan, resolven, atau reduksi mod p.</p>
<h4>Keterkaitan</h4>
<p>Memberi pagar atas Bab 12A–12D sebelum masuk teori grup terpecahkan Bab 13. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan Gal(E/Q) = S₄ hanya dari fakta f kuartik taktereduksi berakar 2 tak-real tanpa cek resolven.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Grup terpecahkan sebagai bekal</h2></summary>
<p><strong>Catatan:</strong> Batas: definisi deret subnormal grup terpecahkan, ketertutupan pada subgrup, kuosien, dan perluasan, penyaringan faktor prima, serta pembuktian S₄ terpecahkan versus S₅ tak-terpecahkan.</p>
<details>
<summary><h3>A. Subgrup dari grup terpecahkan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: memotong deret subnormal G dengan H membentuk deret di H dengan faktor membenam ke faktor asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap subgrup H dari grup terpecahkan G bersifat terpecahkan.</p>
<h4>Poin bahasan</h4>
<p>• Definisi deret subnormal berfaktor abelian; • Irisan Hᵢ = Gᵢ ∩ H dengan Hᵢ ⊴ Hᵢ₊₁; • Pembenaman Hᵢ₊₁/Hᵢ ↪ Gᵢ₊₁/Gᵢ via Teorema Isomorfisme Kedua</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup G terpecahkan jika ada deret {1} = G₀ ⊴ G₁ ⊴ ... ⊴ Gₖ = G dengan tiap Gᵢ₊₁/Gᵢ abelian. Untuk H ≤ G, definisikan Hᵢ = Gᵢ ∩ H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena Gᵢ ⊴ Gᵢ₊₁, maka Hᵢ ⊴ Hᵢ₊₁. 2) Peta alami Hᵢ₊₁ → Gᵢ₊₁/Gᵢ (x ↦ xGᵢ) memiliki kernel Hᵢ₊₁ ∩ Gᵢ = Hᵢ. 3) Maka Hᵢ₊₁/Hᵢ isomorfik terhadap subgrup dari grup abelian Gᵢ₊₁/Gᵢ, sehingga abelian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari deret S₄: {1} ⊴ V₄ ⊴ A₄ ⊴ S₄, subgrup D₄ ≤ S₄ berorde 8 mewarisi irisan dengan faktor berorde 2 atau 4 yang seluruhnya abelian. Latihan: tulis irisan deret untuk A₃ ≤ S₃.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk grup berhingga maupun tak-berhingga; fokus buku pada grup berhingga.</p>
<h4>Keterkaitan</h4>
<p>Fondasi ketertutupan bersama Bab 13B–13C dan langsung dipakai di Bab 15D serta Bab 17A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4>
<p>Mengira subgrup H harus menjadi salah satu anggota deret asli Gᵢ tanpa mengiriskan Hᵢ = Gᵢ ∩ H.</p>
</details>
<details>
<summary><h3>B. Kuosien dari grup terpecahkan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: proyeksi kanonik π : G → G/N membawa deret subnormal G menjadi deret berfaktor abelian di G/N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap grup kuosien G/N dari grup terpecahkan G juga bersifat terpecahkan.</p>
<h4>Poin bahasan</h4>
<p>• Proyeksi Ḡᵢ = GᵢN/N dengan Ḡᵢ ⊴ Ḡᵢ₊₁; • Epimorfisme Gᵢ₊₁/Gᵢ ↠ Ḡᵢ₊₁/Ḡᵢ; • Citra homomorfik grup abelian tetap abelian</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan G punya deret terpecahkan {1} = G₀ ⊴ ... ⊴ Gₖ = G dan N ⊴ G. Proyeksi π : G → G/N mendefinisikan rantai Ḡᵢ = π(Gᵢ) = GᵢN/N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Epimorfisme π menjaga kenormalan, sehingga Ḡᵢ ⊴ Ḡᵢ₊₁. 2) Peta φ : Gᵢ₊₁ → Ḡᵢ₊₁/Ḡᵢ (x ↦ π(x)Ḡᵢ) surjektif dengan Gᵢ ⊆ ker(φ), menginduksi epimorfisme Gᵢ₊₁/Gᵢ ↠ Ḡᵢ₊₁/Ḡᵢ. 3) Karena Gᵢ₊₁/Gᵢ abelian, faktor kuosiennya juga abelian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan N = V₄ ⊴ S₄, kuosien S₄/V₄ ≅ S₃ menerima deret {1} ⊴ A₄/V₄ (≅ Z₃) ⊴ S₄/V₄ (≅ S₃) berfaktor Z₃ dan Z₂. Latihan: tuliskan deret kuosien D₄/Z(D₄).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kuosien subgrup normal; penyaringan ke faktor prima dibahas di Bab 13D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 13A dan dipakai saat menurunkan keterpecahan ke E pada Bab 15E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; S. Lang, Algebra Ed. 3 (2002), Bab VI §7.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memverifikasi Ḡᵢ ⊴ Ḡᵢ₊₁ sebelum membentuk grup faktor Ḡᵢ₊₁/Ḡᵢ.</p>
</details>
<details>
<summary><h3>C. Perluasan grup terpecahkan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: menyambung deret N dengan prapeta deret G/N di bawah π membuktikan G terpecahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan jika N ⊴ G terpecahkan dan G/N terpecahkan, maka G terpecahkan.</p>
<h4>Poin bahasan</h4>
<p>• Teorema Korespondensi Subgrup pada π : G → G/N; • Pengangkatan Hⱼ = π⁻¹(Qⱼ) di atas N; • Teorema Isomorfisme Ketiga Hⱼ₊₁/Hⱼ ≅ Qⱼ₊₁/Qⱼ</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan N ⊴ G punya deret terpecahkan {1} = N₀ ⊴ ... ⊴ Nᵣ = N dan G/N punya deret {1̄} = Q₀ ⊴ ... ⊴ Qₛ = G/N. Definisikan Hⱼ = π⁻¹(Qⱼ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Menurut Teorema Korespondensi, N = H₀ ⊴ H₁ ⊴ ... ⊴ Hₛ = G. 2) Teorema Isomorfisme Ketiga memberi Hⱼ₊₁/Hⱼ ≅ (Hⱼ₊₁/N)/(Hⱼ/N) = Qⱼ₊₁/Qⱼ yang abelian. 3) Penyambungan deret {Nᵢ} dan {Hⱼ} memberi deret berfaktor abelian untuk G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada S₄, N = V₄ abelian (terpecahkan) dan S₄/V₄ ≅ S₃ terpecahkan; prapeta A₃ memberi A₄ sehingga tersambung {1} ⊴ V₄ ⊴ A₄ ⊴ S₄. Latihan: buktikan setiap p-grup berhingga terpecahkan dengan induksi.</p>
<h4>Batas Cakupan</h4>
<p>Jembatan dari sifat N dan G/N ke struktur global G.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi paket sifat Bab 13A–13B dan langsung dipakai pada induksi menara Bab 15D dan Bab 17B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan Hⱼ₊₁/Hⱼ dengan Qⱼ langsung tanpa membagi dengan Qⱼ lewat Teorema Isomorfisme Ketiga.</p>
</details>
<details>
<summary><h3>D. Penyaringan faktor prima</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: setiap faktor abelian berhingga dapat disaring hingga seluruh langkahnya siklik berorde prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan grup berhingga terpecahkan ekuivalen dengan adanya deret subnormal berfaktor siklik berorde prima.</p>
<h4>Poin bahasan</h4>
<p>• Teorema Cauchy pada faktor abelian A = Gᵢ₊₁/Gᵢ; • Pengangkatan subgrup B ≤ A berorde prima p; • Penyaringan induktif hingga seluruh faktor berorde prima</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada grup berhingga, faktor abelian Gᵢ₊₁/Gᵢ yang berorde komposit selalu memiliki subgrup normal berorde prima p, sehingga deretnya dapat diperhalus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika A = Gᵢ₊₁/Gᵢ abelian berorde komposit, pilih prima p | |A|. 2) Menurut Teorema Cauchy, ada B ≤ A berorde p (otomatis normal di A). 3) Prapeta B di bawah Gᵢ₊₁ → A adalah K dengan Gᵢ ⊴ K ⊴ Gᵢ₊₁ dan K/Gᵢ ≅ Z_p. 4) Ulangi hingga tiap faktor berorde prima.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Deret {0} ⊴ Z₆ disaring lewat ⟨2⟩ ≅ Z₃ menjadi {0} ⊴ ⟨2⟩ ⊴ Z₆ berfaktor Z₃ dan Z₂. Latihan: saring deret {0} ⊴ Z₁₂ menjadi faktor berorde 2, 2, 3.</p>
<h4>Batas Cakupan</h4>
<p>Khusus grup berhingga; grup tak-berhingga seperti Z tidak punya deret komposisi berhingga.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan definisi grup terpecahkan dengan menara medan tetap berderajat prima di Bab 17B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 33.</p>
<h4>Kesalahan umum</h4>
<p>Mengira penyaringan mengubah-ubah himpunan faktor prima; Teorema Jordan-Hölder menjamin multihimpunan faktor prima tetap unik.</p>
</details>
<details>
<summary><h3>E. S₄ terpecahkan versus S₅ tak-terpecahkan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: kesederhanaan A₅ (berorde 60, non-abelian) memaksa A₅ dan S₅ gagal menjadi grup terpecahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan keterpecahan S₄ dengan pembuktian ketidakterpecahan A₅ dan S₅.</p>
<h4>Poin bahasan</h4>
<p>• Deret S₄: {1} ⊴ V₄ ⊴ A₄ ⊴ S₄ berfaktor abelian; • Kesederhanaan A₅ berorde 60 yang non-abelian; • A₅ ≤ S₅ memaksa S₅ tak-terpecahkan (Bab 13A)</p>
<h4>Definisi &amp; notasi</h4>
<p>S₄ berorde 24 memiliki deret {1} ⊴ V₄ ⊴ A₄ ⊴ S₄. Sebaliknya, A₅ berorde 60 adalah grup sederhana non-abelian (subgrup normalnya hanya {1} dan A₅).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Faktor S₄ adalah V₄ (orde 4), Z₃, Z₂—semuanya abelian, jadi S₄ terpecahkan. 2) Satu-satunya deret subnormal A₅ tanpa pengulangan adalah {1} ⊴ A₅, dengan faktor A₅ non-abelian; jadi A₅ tak-terpecahkan. 3) Karena A₅ ≤ S₅, kontraposisi Bab 13A memaksa S₅ tak-terpecahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ukuran kelas konjugasi di A₅ adalah 1, 15, 20, 12, 12. Tiada penjumlahan memuat 1 yang membagi 60 selain 1 dan 60, membuktikan A₅ sederhana. Latihan: verifikasi ketiadaan subgrup normal sejati di A₅ dari partisi kelas konjugasi.</p>
<h4>Batas Cakupan</h4>
<p>Batas tegas n ≤ 4 (terpecahkan) versus n ≥ 5 (tidak terpecahkan).</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 13A dan menjadi mesin utama pembuktian kuintik S₅ di Bab 18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4>
<p>Mengira S₅ tak-terpecahkan karena S₅ sederhana; S₅ memiliki subgrup normal A₅, yang sederhana adalah A₅.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Menara radikal dan akar satuan</h2></summary>
<p><strong>Catatan:</strong> Batas: definisi perluasan radikal dan menara radikal, peran akar satuan ζₙ, serta contoh non-normalitas perluasan radikal. Timbal balik dengan grup terpecahkan dibahas di Bab 15–17.</p>
<details>
<summary><h3>A. Definisi menara radikal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: f terpecahkan oleh radikal atas F bila medan pemecahnya E termuat di puncak menara dengan tiap langkah αᵢ^(nᵢ) ∈ Fᵢ₋₁.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan definisi perluasan radikal sederhana, menara radikal, dan keterpecahan polinomial oleh radikal.</p>
<h4>Poin bahasan</h4>
<p>• Perluasan radikal sederhana F(α) dengan αⁿ ∈ F; • Menara F = F₀ ⊆ F₁ ⊆ ... ⊆ Fᵣ dengan Fᵢ = Fᵢ₋₁(αᵢ); • Syarat inklusi E ⊆ Fᵣ bagi medan pemecah f</p>
<h4>Definisi &amp; notasi</h4>
<p>Perluasan K/F disebut radikal sederhana jika K = F(α) dengan αⁿ = a ∈ F (n ≥ 1). Menara radikal atas F adalah rantai F = F₀ ⊆ F₁ ⊆ ... ⊆ Fᵣ dengan tiap langkah radikal sederhana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) f(x) ∈ F[x] terpecahkan oleh radikal atas F jika medan pemecahnya E ⊆ Fᵣ untuk suatu menara radikal. 2) Setiap eksponen nᵢ boleh difaktorkan menjadi langkah-langkah prima. 3) Operasi di Fᵣ mencakup +, -, ×, ÷ serta akar ke-nᵢ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: θ = √(3 + ∛5) termuat di puncak menara Q = F₀ ⊂ Q(∛5) ⊂ F₁(√(3 + ∛5)) dengan n₁ = 3, n₂ = 2. Latihan: bangun menara radikal atas Q untuk x⁴ - 10x² + 1 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada medan berkarakteristik 0 (atau karakteristik tidak membagi nᵢ).</p>
<h4>Keterkaitan</h4>
<p>Menginisiasi bahasa formal kriteria Galois Bab 15–17. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Mensyaratkan E = Fᵣ; definisi cukup E ⊆ Fᵣ karena menara sering diperbesar demi akar satuan.</p>
</details>
<details>
<summary><h3>B. Akar satuan sebagai radikal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: pengadjoinan ζₙ memenuhi ζₙⁿ = 1 ∈ F sehingga merupakan langkah radikal yang sekaligus Galois abelian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan pengadjoinan akar primitif ke-n dari satuan ζₙ menghasilkan perluasan radikal yang Galois dan abelian.</p>
<h4>Poin bahasan</h4>
<p>• Persamaan radikal ζₙⁿ = 1 ∈ F; • F(ζₙ) sebagai medan pemecah xⁿ - 1; • Pembenaman Gal(F(ζₙ)/F) ↪ (Z/nZ)× yang abelian</p>
<h4>Definisi &amp; notasi</h4>
<p>Akar primitif ke-n dari satuan ζₙ memenuhi ζₙⁿ = 1 ∈ F, sehingga F(ζₙ)/F langsung radikal sederhana dan merupakan medan pemecah xⁿ - 1 atas F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika char(F) ∤ n, xⁿ - 1 terpisahkan berakar pangkat-pangkat ζₙ, sehingga F(ζₙ)/F Galois. 2) Tiap σ ∈ Gal(F(ζₙ)/F) mengirim ζₙ ↦ ζₙ^k dengan fpb(k, n) = 1. 3) Peta σ ↦ k mod n membenamkan Gal(F(ζₙ)/F) ke (Z/nZ)× yang abelian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Q(ζ₅)/Q radikal sederhana berderajat 4 dengan grup (Z/5Z)× ≅ Z₄ (abelian). Q(i)/Q radikal dengan i⁴ = 1 dan grup Z₂. Latihan: tentukan Gal(Q(ζ₈)/Q).</p>
<h4>Batas Cakupan</h4>
<p>Diasumsikan karakteristik F tidak membagi n.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 7 dan menjadi sisipan pertama pada bukti arah perlu Bab 15A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.5; S. Lang, Algebra Ed. 3 (2002), Bab VI §3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pengadjoinan ζₙ melanggar aturan menara radikal; ζₙ sendiri adalah radikal dari 1.</p>
</details>
<details>
<summary><h3>C. Radikal saat akar satuan tersedia</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: keberadaan ζₙ ∈ F memaksa F(ⁿ√a)/F menjadi perluasan Galois siklik dengan grup membenam ke Z/nZ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan jika ζₙ ∈ F dan αⁿ = a ∈ F, maka F(α)/F Galois dengan grup siklik membenam ke Z/nZ.</p>
<h4>Poin bahasan</h4>
<p>• Seluruh akar xⁿ - a adalah ζₙ^k α ∈ F(α); • F(α) otomatis merupakan medan pemecah; • Homomorfisme injektif Gal(F(α)/F) ↪ μₙ ≅ Z/nZ</p>
<h4>Definisi &amp; notasi</h4>
<p>Bila ζₙ ∈ F dan αⁿ = a ∈ F, maka seluruh n akar xⁿ - a berbentuk ζₙ^k α yang semuanya termuat di F(α).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) F(α) adalah medan pemecah xⁿ - a atas F, sehingga Galois. 2) Tiap σ ∈ Gal(F(α)/F) memetakan α ↦ ω_σ α dengan ω_σ ∈ μₙ = ⟨ζₙ⟩ ⊆ F. 3) Karena ω_τ ∈ F, (στ)(α) = ω_τ ω_σ α, memberi injeksi Gal(F(α)/F) ↪ μₙ ≅ Z/nZ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan F = Q(ω) (ω = ζ₃), F(∛2)/F Galois berderajat 3 bergrup Z₃ yang dibangkitkan σ(∛2) = ω∛2—berbeda dengan Q(∛2)/Q yang tak-normal. Latihan: cek injektivitas σ ↦ ω_σ bila n = 4 dan i ∈ F.</p>
<h4>Batas Cakupan</h4>
<p>Syarat mutlak: ζₙ harus sudah ada di medan dasar F sebelum mengadjoin ⁿ√a.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14B dan dipakai pada Bab 15C serta Bab 16. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa σ(ω_τ) = ω_τ hanya sah karena ω_τ ∈ F.</p>
</details>
<details>
<summary><h3>D. Perluasan radikal belum tentu normal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: tanpa ζₙ ∈ F, F(ⁿ√a)/F maupun menara radikal dapat gagal memuat akar konjugatnya sehingga tak-normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan contoh tandingan perluasan radikal dan menara radikal yang tidak bersifat normal atas medan dasar.</p>
<h4>Poin bahasan</h4>
<p>• Kegagalan normalitas Q(∛2)/Q; • Menara berderajat 2 beruntun Q ⊂ Q(√2) ⊂ Q(√(1 + √2)) tak-normal; • Perlunya prosedur penutupan normal</p>
<h4>Definisi &amp; notasi</h4>
<p>Perluasan radikal F(α)/F hanya perluasan sederhana, bukan otomatis medan pemecah xⁿ - a bila ζₙ ∉ F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Q(∛2) ⊂ R gagal memuat akar kompleks ∛2·ω dari x³ - 2, jadi tak-normal atas Q. 2) Pada menara Q ⊂ Q(√2) ⊂ Q(√(1 + √2)), tiap langkah berderajat 2 (normal lokal), namun √(1 - √2) ∉ R sehingga puncak menara tak-normal atas Q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Elemen θ = √(1 + √2) memiliki polinomial minimal x⁴ - 2x² - 1 dengan konjugat imajiner ±i√(√2 - 1) di luar Q(θ) ⊂ R. Latihan: uji apakah Q(∛2, ∛3)/Q normal.</p>
<h4>Batas Cakupan</h4>
<p>Membedakan perluasan radikal dari penutup normalnya.</p>
<h4>Keterkaitan</h4>
<p>Memotivasi pengadjoinan konjugat secara induktif di Bab 15B dan audit di Bab 20C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap menara radikal atau setiap menara langkah kuadratik otomatis normal atas Q.</p>
</details>
<details>
<summary><h3>E. Banyak akar radikal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: simbol ⁿ√a menunjuk salah satu dari n akar berbeda di C; pemilihan cabang yang keliru mengacaukan identitas aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan ambiguitas simbol ⁿ√a atas C serta cara teori Galois mengatasinya lewat ekstensi medan dan himpunan konjugat.</p>
<h4>Poin bahasan</h4>
<p>• n nilai berlainan akar xⁿ - a = 0 berbeda faktor ζₙ^k; • Ketergantungan rumus Cardano pada pemilihan cabang konjugat; • Solusi Galois: F(α) untuk salah satu akar atau semua konjugat</p>
<h4>Definisi &amp; notasi</h4>
<p>Di C, xⁿ - a = 0 (a ≠ 0) punya n akar berbeda. Simbol ⁿ√a tanpa cabang utama tidak menunjuk satu bilangan tunggal secara kanonik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pada kasus real positif, ⁿ√a dibakukan positif. 2) Pada bilangan kompleks, pilihan cabang sembarang merusak identitas ⁿ√(ab) = ⁿ√a · ⁿ√b. 3) Teori Galois menghindari ambiguitas dengan bekerja pada F(α) (satu akar αⁿ = a) lalu menutup semua konjugat saat menormalisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada x³ - 15x - 4 = 0, rumus Cardano memberi ∛(2 + 11i) + ∛(2 - 11i); hanya pasangan cabang konjugat (2 + i) + (2 - i) = 4 yang menghasilkan akar real 4. Latihan: hitung jumlah pasangan cabang lainnya.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan aspek notasi sebelum masuk pembuktian formal Bab 15–16.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 14A–14D sebelum penutupan normal Bab 15. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 33.</p>
<h4>Kesalahan umum</h4>
<p>Memakai aturan √(ab) = √a √b pada bilangan negatif atau kompleks hingga muncul kontradiksi 1 = √((-1)(-1)) = i·i = -1.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Arah perlu kriteria radikal</h2></summary>
<p><strong>Catatan:</strong> Batas: pembuktian lengkap arah perlu (⇒) Teorema Galois: jika f terpecahkan oleh radikal atas F, maka Gal(E/F) terpecahkan. Arah cukup (⇐) dibahas di Bab 16–17.</p>
<details>
<summary><h3>A. Menyisipkan akar satuan bersama</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: mengambil m = kpk(n₁, ..., nᵣ) dan mengadjoin ζₘ di dasar menara melengkapi seluruh langkah dengan akar satuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan langkah pembuka arah perlu dengan menyisipkan satu akar satuan primitif ζₘ di dasar menara.</p>
<h4>Poin bahasan</h4>
<p>• Definisi m = kpk(n₁, ..., nᵣ); • Langkah awal abelian F₀' = F(ζₘ); • Ketersediaan ζ_{nᵢ} = ζₘ^(m/nᵢ) di setiap tingkat Fᵢ₋₁'</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan E ⊆ Fᵣ dengan menara F = F₀ ⊆ ... ⊆ Fᵣ di mana Fᵢ = Fᵢ₋₁(αᵢ) dan αᵢ^(nᵢ) = aᵢ ∈ Fᵢ₋₁. Tetapkan m = kpk(n₁, ..., nᵣ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan F₀' = F(ζₘ), yang Galois abelian atas F (Bab 14B). 2) Naikkan menara menjadi Fᵢ' = Fᵢ(ζₘ) = Fᵢ₋₁'(αᵢ). 3) Karena nᵢ | m, maka ζ_{nᵢ} ∈ F₀' ⊆ Fᵢ₋₁', memenuhi syarat Bab 14C di tiap langkah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk menara Q ⊂ Q(√3) ⊂ Q(√3, ∛(1 + √3)) (n₁ = 2, n₂ = 3), ambil m = 6 sehingga F₀' = Q(ζ₆), lalu F₁' = Q(ζ₆, √3), F₂' = F₁'(∛(1 + √3)). Latihan: tentukan m untuk eksponen 2, 4, 3.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada karakteristik 0 (atau char(F) ∤ m).</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Bab 14B–14C sebagai dasar penutupan normal Bab 15B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; S. Lang, Algebra Ed. 3 (2002), Bab VI §7.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan ζ_{nᵢ} hanya di tengah menara; pengadjoinan ζₘ di dasar sekaligus menjaga struktur menara tetap seragam.</p>
</details>
<details>
<summary><h3>B. Menyertakan semua konjugat radikan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: mengadjoin akar-akar x^(nᵢ) - σ(aᵢ) untuk seluruh σ ∈ Gal(Kᵢ₋₁/F) menjamin setiap Kᵢ Galois atas F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi penutup normal menara radikal secara induktif sehingga puncak Kᵣ bersifat Galois atas F.</p>
<h4>Poin bahasan</h4>
<p>• Himpunan konjugat Sᵢ = {σ(aᵢ) | σ ∈ Gal(Kᵢ₋₁/F)}; • Pengadjoinan serentak akar x^(nᵢ) - b untuk semua b ∈ Sᵢ; • Induksi bahwa setiap Kᵢ/F Galois dan Fᵢ' ⊆ Kᵢ</p>
<h4>Definisi &amp; notasi</h4>
<p>Karena Fᵣ'/F belum tentu normal (Bab 14D), bangun rantai baru K₀ = F(ζₘ) ⊆ K₁ ⊆ ... ⊆ Kᵣ secara induktif agar tiap Kᵢ/F Galois.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Asumsikan Kᵢ₋₁/F Galois dan Fᵢ₋₁' ⊆ Kᵢ₋₁. 2) Ambil aᵢ ∈ Fᵢ₋₁' ⊆ Kᵢ₋₁ dan bentuk Sᵢ = {σ(aᵢ) | σ ∈ Gal(Kᵢ₋₁/F)}. 3) Definisikan Kᵢ dengan mengadjoin semua akar x^(nᵢ) - b bagi tiap b ∈ Sᵢ. 4) Karena produk ∏_{b ∈ Sᵢ} (x^(nᵢ) - b) invarian di bawah Gal(Kᵢ₋₁/F), Kᵢ menjadi medan pemecahnya atas F sehingga Kᵢ/F Galois.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Q(ζ₆, √2) dengan a₂ = 1 + √2, S₂ = {1 + √2, 1 - √2}; pengadjoinan akar x³ - (1 + √2) dan x³ - (1 - √2) memberi K₂ yang Galois atas Q. Latihan: cek mengapa E ⊆ Fᵣ' ⊆ Kᵣ.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti dalam hingga langkah karena |Gal(Kᵢ₋₁/F)| berhingga.</p>
<h4>Keterkaitan</h4>
<p>Menjawab kendala Bab 14D dan menyiapkan analisis Gal(Kᵢ/Kᵢ₋₁) pada Bab 15C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengadjoin akar x^(nᵢ) - aᵢ tanpa konjugat σ(aᵢ), sehingga perluasan gagal normal atas F.</p>
</details>
<details>
<summary><h3>C. Kernel abelian per tahap</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: Kᵢ dibangun atas Kᵢ₋₁ (yang memuat ζₘ) dengan mengadjoin ⁿⁱ√b secara beruntun, memaksa Gal(Kᵢ/Kᵢ₋₁) abelian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan grup Galois relatif Gal(Kᵢ/Kᵢ₋₁) bersifat abelian untuk setiap langkah i = 1, ..., r.</p>
<h4>Poin bahasan</h4>
<p>• Kᵢ = Kᵢ₋₁(β₁, ..., β_t) dengan β_j^(nᵢ) ∈ Kᵢ₋₁; • Pembenaman τ ↦ (ω_{τ,1}, ..., ω_{τ,t}) ke (μ_{nᵢ})^t; • Sifat abelian produk langsung grup siklik</p>
<h4>Definisi &amp; notasi</h4>
<p>Di atas Kᵢ₋₁ (memuat ζ_{nᵢ}), Kᵢ diperoleh dengan mengadjoin akar-akar β₁, ..., β_t dengan β_j^(nᵢ) = b_j ∈ Kᵢ₋₁.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Setiap τ ∈ Gal(Kᵢ/Kᵢ₋₁) memetakan β_j ↦ ω_{τ,j} β_j dengan ω_{τ,j} ∈ μ_{nᵢ} ⊆ Kᵢ₋₁. 2) Peta τ ↦ (ω_{τ,1}, ..., ω_{τ,t}) adalah homomorfisme injektif Gal(Kᵢ/Kᵢ₋₁) ↪ (μ_{nᵢ})^t (Bab 14C). 3) Karena (μ_{nᵢ})^t abelian, Gal(Kᵢ/Kᵢ₋₁) pasti abelian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada K₂ = K₁(∛(1 + √2), ∛(1 - √2)) di atas K₁ = Q(ζ₆, √2), Gal(K₂/K₁) membenam ke Z₃ × Z₃ yang abelian. Latihan: verifikasi τ₁τ₂(β_j) = τ₂τ₁(β_j) secara langsung.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada setiap tingkat menara penutup normal K₀ ⊆ ... ⊆ Kᵣ.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14C dan Bab 15B untuk menyusun deret normal Gal(Kᵣ/F) di Bab 15D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba membuktikan Gal(Kᵢ/Kᵢ₋₁) siklik; sifat abelian saja sudah cukup untuk grup terpecahkan.</p>
</details>
<details>
<summary><h3>D. Induksi keterpecahan grup</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: menara normal K₀ ⊆ ... ⊆ Kᵣ membalik menjadi deret normal grup Galois dengan seluruh faktornya abelian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan Gal(Kᵣ/F) adalah grup terpecahkan melalui korespondensi menara Kᵢ/F.</p>
<h4>Poin bahasan</h4>
<p>• Subgrup normal Gᵢ = Gal(Kᵣ/Kᵢ) ⊴ Gal(Kᵣ/F); • Identifikasi kuosien G/G₀ ≅ Gal(K₀/F) dan Gᵢ₋₁/Gᵢ ≅ Gal(Kᵢ/Kᵢ₋₁); • Kesimpulan seluruh faktor deret bersifat abelian</p>
<h4>Definisi &amp; notasi</h4>
<p>Tetapkan G = Gal(Kᵣ/F) dan Gᵢ = Gal(Kᵣ/Kᵢ) untuk i = 0, ..., r. Karena setiap Kᵢ/F Galois, semua Gᵢ normal di G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terbentuk deret normal G ⊵ G₀ ⊵ G₁ ⊵ ... ⊵ Gᵣ = {1}. 2) G/G₀ ≅ Gal(F(ζₘ)/F) abelian (Bab 14B). 3) Tiap Gᵢ₋₁/Gᵢ ≅ Gal(Kᵢ/Kᵢ₋₁) abelian (Bab 15C). 4) Jadi G terpecahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada menara normal kubik, deret G ⊵ G₀ ⊵ G₁ ⊵ {1} punya faktor membenam ke Z₂, Z₂ × Z₂, dan Z₃ × Z₃, semuanya abelian. Latihan: nyatakan langkah ini sebagai induksi pada panjang r.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan keterpecahan untuk Kᵣ; penurunan ke medan pemecah E dilakukan di Bab 15E.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 15C dengan sifat grup terpecahkan Bab 13 dan diselesaikan di Bab 15E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 33.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan bahwa kenormalan Gᵢ di G bergantung pada konstruksi Kᵢ/F agar Galois pada Bab 15B.</p>
</details>
<details>
<summary><h3>E. Turun ke medan pemecah</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: karena E ⊆ Kᵣ dan E/F Galois, Gal(E/F) adalah kuosien Gal(Kᵣ/F)/Gal(Kᵣ/E) sehingga terpecahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan bukti arah perlu dengan menurunkan keterpecahan dari Gal(Kᵣ/F) ke Gal(E/F).</p>
<h4>Poin bahasan</h4>
<p>• Inklusi F ⊆ E ⊆ Kᵣ; • Subgrup normal H = Gal(Kᵣ/E) ⊴ Gal(Kᵣ/F); • Isomorfisme Gal(E/F) ≅ Gal(Kᵣ/F)/H dan sifat kuosien (Bab 13B)</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan pemecah E dari f termuat di Fᵣ ⊆ Kᵣ, dan kedua perluasan E/F serta Kᵣ/F bersifat Galois atas F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Submedan normal E berpadanan dengan H = Gal(Kᵣ/E) ⊴ Gal(Kᵣ/F). 2) Teorema Fundamental memberi Gal(E/F) ≅ Gal(Kᵣ/F)/H. 3) Karena Gal(Kᵣ/F) terpecahkan (Bab 15D), sifat kuosien (Bab 13B) memastikan Gal(E/F) terpecahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kontraposisi langsung: karena Gal(E/Q) ≅ S₅ tidak terpecahkan (Bab 13E), polinomial ber-Galois S₅ mustahil terpecahkan oleh radikal. Latihan: mengapa E ⊆ Kᵣ sudah cukup tanpa perlu E = Kᵣ?</p>
<h4>Batas Cakupan</h4>
<p>Menutup arah perlu Teorema Galois; arah cukup dibahas di Bab 16–17.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 13B dan Bab 15D serta melandasi aplikasi Bab 18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Mengira E ⊆ Kᵣ memberi pembenaman Gal(E/F) ≤ Gal(Kᵣ/F) sebagai subgrup, padahal ia menjadi grup kuosien.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Perluasan siklik berderajat prima dan resolven Lagrange</h2></summary>
<p><strong>Catatan:</strong> Batas: konstruksi resolven Lagrange untuk perluasan siklik berderajat prima p ketika medan dasar memuat ζₚ, serta bukti pangkat ke-p resolven membangkitkan perluasan radikal. Teori Kummer umum dan Artin-Schreier berada di luar cakupan.</p>
<details>
<summary><h3>A. Resolven sebagai operator linear</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: kombinasi linear (α, ζₚ) = ∑ ζₚ^j σ^j(α) membentuk transformasi Fourier diskret atas ⟨σ⟩.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan resolven Lagrange untuk perluasan siklik berderajat prima p dan menafsirkan aksi automorfisme secara linear.</p>
<h4>Poin bahasan</h4>
<p>• Definisi (α, ω) = ∑_{j=0}^{p-1} ω^j σ^j(α); • Aksi σ pada ruang vektor E atas F; • Teorema Kebebasan Linear Dedekind menjamin resolven tak-nol</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan E/F Galois siklik berderajat prima p dengan Gal(E/F) = ⟨σ⟩ dan ζₚ ∈ F. Untuk α ∈ E dan ω = ζₚ^k, resolven Lagrange adalah (α, ω) = ∑_{j=0}^{p-1} ω^j σ^j(α) ∈ E.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Himpunan karakter {id, σ, ..., σ^(p-1)} bebas linear menurut Dedekind. 2) Maka operator ∑ ζₚ^j σ^j ≠ 0 pada E. 3) Oleh sebab itu terdapat α ∈ E sehingga (α, ζₚ) ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk p = 2 (ζ₂ = -1), (α, -1) = α - σ(α); pada Q(√d), (√d, -1) = 2√d ≠ 0. Untuk p = 3, (α, ω) = α + ωσ(α) + ω²σ²(α). Latihan: buktikan (α, 1) = Tr_{E/F}(α) ∈ F.</p>
<h4>Batas Cakupan</h4>
<p>Syarat mutlak: ζₚ ∈ F dan karakteristik F ≠ p.</p>
<h4>Keterkaitan</h4>
<p>Memakai Kebebasan Linear Bab 4A–4C dan menghasilkan vektor eigen di Bab 16B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; S. Lang, Algebra Ed. 3 (2002), Bab VI §6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira sembarang α ∈ E memberi (α, ζₚ) ≠ 0; jika α ∈ F, maka (α, ζₚ) = 0.</p>
</details>
<details>
<summary><h3>B. Vektor eigen pembangkit</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: menerapkan σ pada (α, ζₚ) mengalikannya dengan ζₚ⁻¹, menjadikannya vektor eigen σ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan sifat eigen σ((α, ω)) = ω⁻¹(α, ω) untuk resolven Lagrange.</p>
<h4>Poin bahasan</h4>
<p>• Pergeseran indeks penjumlahan oleh σ; • Relasi σ(ω) = ω karena ω ∈ F; • Nilai eigen ω⁻¹ untuk operator σ</p>
<h4>Definisi &amp; notasi</h4>
<p>Karena ω = ζₚ^k ∈ F dan σ menetapkan F, berlaku σ(ω) = ω sehingga σ bersifat F-linear pada E.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung σ((α, ω)) = ∑_{j=0}^{p-1} ω^j σ^(j+1)(α). 2) Substitusi m = j + 1 (mod p), mengingat σ^p = id dan ω^p = 1. 3) Diperoleh σ((α, ω)) = ω⁻¹ ∑_{m=0}^{p-1} ω^m σ^m(α) = ω⁻¹(α, ω).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada p = 3 (ω = ζ₃), θ = α + ωσ(α) + ω²σ²(α) memenuhi σ(θ) = σ(α) + ωσ²(α) + ω²α = ω⁻¹θ = ω²θ. Latihan: verifikasi σ²(θ) = ωθ dan σ³(θ) = θ.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk seluruh ω ∈ F dengan ω^p = 1.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 16A dan langsung dipakai di Bab 16C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membalik ω menjadi ω⁻¹ saat mengeluarkan faktor skalar dari penjumlahan.</p>
</details>
<details>
<summary><h3>C. Pangkat ke-p berada di medan dasar</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: karena σ(θ) = ω⁻¹θ, maka σ(θ^p) = (ω⁻¹)^p θ^p = θ^p, memaksa θ^p ∈ F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa pangkat ke-p dari resolven θ = (α, ζₚ) selalu berada di medan dasar F.</p>
<h4>Poin bahasan</h4>
<p>• Perhitungan σ(θ^p) = (σ(θ))^p; • Identitas (ω⁻¹)^p = 1; • Invariansi di bawah seluruh ⟨σ⟩ = Gal(E/F)</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan θ = (α, ζₚ) ≠ 0, kita punya σ(θ) = ζₚ⁻¹ θ. Karena σ homomorfisme medan, perpangkatan komutatif dengan σ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung σ(θ^p) = (ζₚ⁻¹ θ)^p = (ζₚ⁻¹)^p θ^p = θ^p. 2) Karena Gal(E/F) = ⟨σ⟩, setiap τ ∈ Gal(E/F) menetapkan θ^p. 3) Medan tetap Gal(E/F) adalah F, sehingga a = θ^p ∈ F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk perluasan kubik siklik E/Q(ω), θ = (α, ω) memenuhi σ(θ) = ω²θ, sehingga θ³ ∈ Q(ω) meskipun θ ∉ Q(ω). Latihan: uji pada x³ - 3x + 1 atas Q(ω).</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjamin θ^p ∈ F; keberadaan θ ∉ F dipastikan di Bab 16D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sifat eigen Bab 16B dengan pembangkitan radikal Bab 16D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; S. Lang, Algebra Ed. 3 (2002), Bab VI §6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira θ sendiri berada di F, padahal hanya θ^p yang masuk ke F.</p>
</details>
<details>
<summary><h3>D. Pembangkit radikal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: karena [E : F] = p prima dan σ(θ) ≠ θ (memaksa θ ∉ F), wajib F(θ) = E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan setiap perluasan siklik berderajat prima p atas medan yang memuat ζₚ berbentuk E = F(ᵖ√a).</p>
<h4>Poin bahasan</h4>
<p>• Bukti θ ∉ F dari σ(θ) = ζₚ⁻¹ θ ≠ θ (θ ≠ 0); • Tidak adanya medan antara sejati pada derajat prima p; • Kesimpulan E = F(θ) dengan θ^p = a ∈ F</p>
<h4>Definisi &amp; notasi</h4>
<p>Pilih α ∈ E agar θ = (α, ζₚ) ≠ 0 (Bab 16A). Karena ζₚ ≠ 1 dan θ ≠ 0, nilai σ(θ) = ζₚ⁻¹ θ ≠ θ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena σ(θ) ≠ θ, maka θ ∉ F. 2) Submedan F(θ) memenuhi F ⊂ F(θ) ⊆ E dengan [F(θ) : F] &gt; 1. 3) Karena [E : F] = p prima, wajib [F(θ) : F] = p sehingga E = F(θ) = F(ᵖ√a).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setiap perluasan siklik berderajat 3 atas Q(ω) berbentuk Q(ω, ∛a) untuk suatu a ∈ Q(ω). Latihan: buktikan mengapa θ ∉ F belum tentu menjamin E = F(θ) jika derajat komposit.</p>
<h4>Batas Cakupan</h4>
<p>Bergantung pada syarat p prima; derajat komposit dipecah dulu ke faktor prima (Bab 17B).</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan teorema struktur siklik prima dan menjadi mesin Bab 17D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa θ ≠ 0 sebelum menyimpulkan σ(θ) ≠ θ.</p>
</details>
<details>
<summary><h3>E. Syarat akar satuan di medan dasar</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: tanpa ζₚ ∈ F, resolven (α, ζₚ) jatuh di luar E sehingga argumen vektor eigen tidak berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa syarat ζₚ ∈ F mutlak pada resolven Lagrange beserta solusinya.</p>
<h4>Poin bahasan</h4>
<p>• Kegagalan (α, ζₚ) masuk ke E saat ζₚ ∉ F; • Contoh kubik real Q(2 cos 2π/7)/Q tanpa ω; • Strategi menaikkan medan ke F(ζₚ) pada Bab 17A</p>
<h4>Definisi &amp; notasi</h4>
<p>Konstruksi θ = ∑ ζₚ^j σ^j(α) menuntut ζₚ ∈ F agar θ ∈ E dan σ(ζₚ) = ζₚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil E = Q(2 cos(2π/7)) yang siklik berderajat 3 atas Q dan termuat di R. 2) Karena ω = ζ₃ ∉ R, maka ω ∉ E. 3) Resolven (α, ω) jatuh di luar E, sehingga E bukan Q(∛a) untuk a ∈ Q mana pun (casus irreducibilis).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Polinomial x³ + x² - 2x - 1 berakar seluruhnya real dengan grup Z₃, namun ekspresi radikalnya wajib melewati Q(ω). Latihan: tunjukkan E(ω) = Q(ω, ∛a) untuk suatu a ∈ Q(ω).</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan fenomena casus irreducibilis lewat teori Galois.</p>
<h4>Keterkaitan</h4>
<p>Memicu strategi pengadjoinan ζₘ di awal bukti arah cukup pada Bab 17A. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 33.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap perluasan siklik berderajat 3 atas Q berbentuk Q(∛a) dengan a ∈ Q.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Arah cukup kriteria radikal</h2></summary>
<p><strong>Catatan:</strong> Batas: pembuktian lengkap arah cukup (⇐) Teorema Galois: jika Gal(E/F) terpecahkan, maka f terpecahkan oleh radikal atas F. Rumus eksplisit derajat ≤ 4 dibahas di Bab 19.</p>
<details>
<summary><h3>A. Perubahan medan dasar dengan akar satuan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: mengganti F ke F' = F(ζₙ) (n = |Gal(E/F)|) adalah langkah radikal yang mewariskan keterpecahan grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan penaikan ke F' = F(ζₙ) dan E' = E(ζₙ) mempertahankan keterpecahan Gal(E'/F').</p>
<h4>Poin bahasan</h4>
<p>• Langkah radikal awal F ⊆ F(ζₙ); • Komposit E' = E(ζₙ) sebagai medan pemecah atas F'; • Pembenaman Gal(E'/F') ↪ Gal(E/F) mewarisi keterpecahan</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan E/F medan pemecah f(x) ∈ F[x] dengan G = Gal(E/F) terpecahkan berorde n. Definisikan F' = F(ζₙ) dan E' = E(ζₙ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) F ⊆ F' adalah langkah radikal (Bab 14B). 2) E'/F' Galois karena medan pemecah f atas F'. 3) Peta pembatasan Gal(E'/F') → Gal(E/F) (σ ↦ σ|_E) injektif. 4) Menurut Bab 13A, G' = Gal(E'/F') sebagai subgrup G tetap terpecahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk kubik bergrup S₃ (orde 6), adjoin ω = ζ₃; grup Gal(E'/Q(ω)) membenam ke S₃ (bahkan menyusut menjadi Z₃ berorde 3). Latihan: buktikan injektivitas σ ↦ σ|_E.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada karakteristik 0 (atau char(F) ∤ n).</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 13A dan Bab 14B sebelum menyaring deret di Bab 17B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; S. Lang, Algebra Ed. 3 (2002), Bab VI §7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira [E' : F'] harus sama dengan [E : F]; pengadjoinan ζₙ sering memperkecil derajat.</p>
</details>
<details>
<summary><h3>B. Deret komposisi siklik prima</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: menyaring deret G' = Gal(E'/F') menghasilkan rantai subnormal berfaktor siklik berorde prima pᵢ | n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan grup terpecahkan G' = Gal(E'/F') menjadi deret subnormal berfaktor siklik prima.</p>
<h4>Poin bahasan</h4>
<p>• Rantai {1} = G'ᵣ ⊴ ... ⊴ G'₁ ⊴ G'₀ = G'; • Faktor G'ᵢ₋₁/G'ᵢ ≅ Z_{pᵢ} dengan pᵢ prima; • Keterbagian pᵢ | n memastikan ζ_{pᵢ} ∈ F'</p>
<h4>Definisi &amp; notasi</h4>
<p>Karena G' = Gal(E'/F') terpecahkan berorde membagi n, hasil penyaringan Bab 13D memberi deret berfaktor prima.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Susun rantai {1} = G'ᵣ ⊴ ... ⊴ G'₀ = G' dengan G'ᵢ₋₁/G'ᵢ ≅ Z_{pᵢ}. 2) Karena |G'| = ∏ pᵢ membagi n, tiap pᵢ | n. 3) Karena ζₙ ∈ F', maka ζ_{pᵢ} = ζₙ^(n/pᵢ) ∈ F' otomatis tersedia.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika G' = S₃, deretnya {1} ⊴ A₃ ⊴ S₃ berfaktor Z₃ dan Z₂; keduanya membagi 6 sehingga ζ₃, ζ₂ ∈ Q(ζ₆). Latihan: tulis deret berorde prima untuk S₄.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konstruksi deret grup; pembalikan ke medan dilakukan di Bab 17C.</p>
<h4>Keterkaitan</h4>
<p>Memakai penyaringan Bab 13D pada G' dari Bab 17A menuju Bab 17C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4>
<p>Mengira tiap G'ᵢ harus normal di G'; cukup G'ᵢ ⊴ G'ᵢ₋₁.</p>
</details>
<details>
<summary><h3>C. Menara medan tetap</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: membalik G'₀ ⊵ G'₁ ⊵ ... ⊵ G'ᵣ memberi menara medan tetap K₀ ⊂ K₁ ⊂ ... ⊂ Kᵣ dengan tiap langkah Galois siklik prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Korespondensi Galois pada deret Bab 17B untuk membangun menara medan antara F' dan E'.</p>
<h4>Poin bahasan</h4>
<p>• Medan tetap Kᵢ = (E')^(G'ᵢ); • Kenormalan G'ᵢ ⊴ G'ᵢ₋₁ menjamin Kᵢ/Kᵢ₋₁ Galois; • Isomorfisme Gal(Kᵢ/Kᵢ₋₁) ≅ G'ᵢ₋₁/G'ᵢ ≅ Z_{pᵢ}</p>
<h4>Definisi &amp; notasi</h4>
<p>Definisikan Kᵢ = (E')^(G'ᵢ). Korespondensi Galois membalik rantai G'₀ ⊵ ... ⊵ G'ᵣ = {1} menjadi menara F' = K₀ ⊂ K₁ ⊂ ... ⊂ Kᵣ = E'.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena G'ᵢ ⊴ G'ᵢ₋₁ dan Gal(E'/Kᵢ₋₁) = G'ᵢ₋₁, Teorema Fundamental menjamin Kᵢ/Kᵢ₋₁ Galois. 2) Grup Galoisnya adalah Gal(Kᵢ/Kᵢ₋₁) ≅ G'ᵢ₋₁/G'ᵢ ≅ Z_{pᵢ}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk G' = S₄ dengan rantai S₄ ⊵ A₄ ⊵ V₄ ⊵ C₂ ⊵ {1}, menara tetap F' = K₀ ⊂ K₁ ⊂ K₂ ⊂ K₃ ⊂ K₄ = E' berderajat langkah berturut-turut 2, 3, 2, 2. Latihan: mengapa K₂ tidak perlu normal atas K₀?</p>
<h4>Batas Cakupan</h4>
<p>Langkah menara bersifat Galois lokal (Kᵢ/Kᵢ₋₁ Galois), sudah cukup untuk resolven.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Korespondensi Galois Bab 9–10 pada Bab 17B menuju resolven di Bab 17D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Khawatir Kᵢ tidak normal atas F'; kenormalan atas Kᵢ₋₁ saja sudah memadai.</p>
</details>
<details>
<summary><h3>D. Penerapan resolven Lagrange</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: karena ζ_{pᵢ} ∈ F' ⊆ Kᵢ₋₁ dan Gal(Kᵢ/Kᵢ₋₁) ≅ Z_{pᵢ}, Bab 16D menjamin Kᵢ = Kᵢ₋₁(ᵖⁱ√aᵢ) radikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah tiap langkah Kᵢ/Kᵢ₋₁ menjadi perluasan radikal sederhana lewat resolven Lagrange.</p>
<h4>Poin bahasan</h4>
<p>• Ketersediaan ζ_{pᵢ} ∈ F' ⊆ Kᵢ₋₁ di tiap tingkat; • Penerapan Bab 16D: Kᵢ = Kᵢ₋₁(θᵢ) dengan θᵢ^(pᵢ) ∈ Kᵢ₋₁; • Menara lengkap F ⊆ K₀ ⊂ K₁ ⊂ ... ⊂ Kᵣ = E' memuat E</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada tiap tingkat i = 1, ..., r, Kᵢ₋₁ memuat F' = F(ζₙ) sehingga memuat ζ_{pᵢ}, sementara Gal(Kᵢ/Kᵢ₋₁) ≅ Z_{pᵢ}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan Bab 16D pada Kᵢ/Kᵢ₋₁: ambil resolven θᵢ ∈ Kᵢ tak-nol untuk pembangkit Gal(Kᵢ/Kᵢ₋₁). 2) Maka θᵢ^(pᵢ) = aᵢ ∈ Kᵢ₋₁ dan Kᵢ = Kᵢ₋₁(θᵢ). 3) Rangkai menara F ⊆ K₀ ⊂ ... ⊂ Kᵣ = E' dengan F ⊆ K₀ radikal. 4) Karena E ⊆ E', f terpecahkan oleh radikal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kubik, K₀ = Q(ω) radikal (ω³ = 1) dan E'/K₀ berderajat 3 memberi E' = Q(ω, ∛a), memuat semua akar kubik. Latihan: tuliskan menara radikal penuh untuk x⁴ - 2 atas Q.</p>
<h4>Batas Cakupan</h4>
<p>Memberi konstruksi radikal eksplisit secara prinsip.</p>
<h4>Keterkaitan</h4>
<p>Mengawinkan menara Bab 17C dengan Bab 16D menuju kesimpulan di Bab 17E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 33.</p>
<h4>Kesalahan umum</h4>
<p>Mengira resolven gagal bila F' ≠ F; pengadjoinan ζₙ di K₀ sah menurut definisi menara radikal.</p>
</details>
<details>
<summary><h3>E. Kriteria jika dan hanya jika keterpecahan oleh radikal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: gabungan Bab 15 (⇒) dan Bab 17A–17D (⇐) menegakkan ekuivalensi penuh Teorema Galois.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan Teorema Utama Galois tentang keterpecahan persamaan oleh radikal beserta implikasinya.</p>
<h4>Poin bahasan</h4>
<p>• Pernyataan lengkap: f terpecahkan radikal ⇔ Gal(E/F) terpecahkan; • Keterpecahan universal untuk semua polinomial derajat ≤ 4; • Implikasi bagi ketiadaan rumus radikal kuintik umum</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Galois (char(F) = 0): Polinomial f(x) ∈ F[x] dengan medan pemecah E terpecahkan oleh radikal atas F jika dan hanya jika Gal(E/F) adalah grup terpecahkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Arah (⇒): Bab 15 membuktikan Gal(E/F) kuosien grup terpecahkan. 2) Arah (⇐): Bab 17A–17D membangun menara radikal lewat ζₙ dan resolven Lagrange. 3) Akibat: semua derajat ≤ 4 terpecahkan karena S₁, S₂, S₃, S₄ terpecahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Semua persamaan kuadrat, kubik, dan kuartik terpecahkan oleh radikal; pada derajat ≥ 5 muncul polinomial bergrup A₅ atau S₅ yang tak-terpecahkan, sementara x¹⁰ - 2 tetap terpecahkan. Latihan: mengapa xⁿ - a = 0 selalu terpecahkan untuk sembarang n?</p>
<h4>Batas Cakupan</h4>
<p>Syarat char(F) = 0 (atau tidak membagi |Gal|).</p>
<h4>Keterkaitan</h4>
<p>Puncak teori Bab 13–17 dan jembatan ke contoh S₅ Bab 18 serta kasus terpecahkan Bab 19. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua persamaan derajat ≥ 5 tidak terpecahkan; yang mustahil hanyalah rumus radikal universal.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kuintik dengan obstruksi S₅</h2></summary>
<p><strong>Catatan:</strong> Batas: bukti lengkap satu contoh kuintik atas Q (f(x) = x⁵ - 4x + 2) bergrup Galois S₅ dan ketidakterpecahannya oleh radikal. Kuintik bergrup A₅ tidak menjadi fokus.</p>
<details>
<summary><h3>A. Ketaktereduksian kuintik</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: Kriteria Eisenstein p = 2 membuktikan f(x) = x⁵ - 4x + 2 taktereduksi di Q[x].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ketaktereduksian polinomial kuintik target di Q[x] dengan Kriteria Eisenstein.</p>
<h4>Poin bahasan</h4>
<p>• Kriteria Eisenstein pada prima p = 2 atau p = 3; • Verifikasi keterbagian koefisien dan p² ∤ a₀; • Konsekuensi 5 | |Gal(E/Q)|</p>
<h4>Definisi &amp; notasi</h4>
<p>Tinjau f(x) = x⁵ - 4x + 2 ∈ Z[x]. Kriteria Eisenstein menjamin ketaktereduksian jika ada prima p sehingga p ∤ a₅, p | aᵢ (i &lt; 5), dan p² ∤ a₀.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih prima p = 2. 2) 2 ∤ 1 (koefisien utama). 3) 2 membagi 0, 0, 0, -4, 2. 4) 2² = 4 ∤ 2. 5) Jadi f(x) taktereduksi di Q[x].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x⁵ - 4x + 2 taktereduksi (Eisenstein p = 2); x⁵ - 6x + 3 juga taktereduksi (Eisenstein p = 3). Latihan: buktikan x⁵ - 10x + 5 taktereduksi atas Q.</p>
<h4>Batas Cakupan</h4>
<p>Langkah 1 dari 4 dalam pembuktian Gal(E/Q) ≅ S₅.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan faktorisasi polinomial dengan aksi transitif Bab 12B menuju analisis akar di Bab 18B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 9 §9.4; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai p = 4 pada koefisien -4; Eisenstein mensyaratkan bilangan prima.</p>
</details>
<details>
<summary><h3>B. Tiga akar real dan dua akar tak-real</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: turunan f'(x) = 5x⁴ - 4 punya dua ekstremum berlawanan tanda, memaksa tepat 3 akar real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan banyaknya akar real dan kompleks tak-real dari x⁵ - 4x + 2 via Teorema Nilai Antara dan Rolle.</p>
<h4>Poin bahasan</h4>
<p>• Titik kritis f'(x) = 5x⁴ - 4 = 0 di ±(4/5)^(1/4); • Uji tanda di -2, -1, 1, 2 (Teorema Nilai Antara); • Teorema Rolle membatasi maksimum 3 akar real</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial real berderajat ganjil 5 memiliki jumlah akar real ganjil (1, 3, atau 5) dan akar tak-real berpasangan konjugat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) f'(x) = 5x⁴ - 4 berakar real tepat 2 buah: ±(4/5)^(1/4). 2) Nilai f(-2) = -22, f(-1) = 5, f(1) = -1, f(2) = 26 memberi minimal 3 akar real. 3) Menurut Teorema Rolle, f punya paling banyak 2 + 1 = 3 akar real. 4) Jadi tepat 3 akar real dan 2 tak-real.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk x⁵ - 6x + 3, f(-2) = -17, f(-1) = 8, f(1) = -2, f(2) = 23 memastikan tepat 3 akar real dan 2 tak-real. Latihan: tunjukkan x⁵ + 5x + 1 hanya punya 1 akar real.</p>
<h4>Batas Cakupan</h4>
<p>Kalkulus hanya dipakai menghitung jumlah akar real, bukan mencari nilai akar.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 18A untuk mengekstrak dua pembangkit permutasi di Bab 18C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 33.</p>
<h4>Kesalahan umum</h4>
<p>Tidak memakai Teorema Rolle untuk membatasi jumlah maksimum akar real.</p>
</details>
<details>
<summary><h3>C. Transposisi dan 5-siklus</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: ketaktereduksian berderajat 5 memberi 5-siklus (Cauchy), dan 2 akar tak-real memberi transposisi (konjugasi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan keberadaan sebuah 5-siklus dan sebuah transposisi di dalam Gal(E/Q) ⊆ S₅.</p>
<h4>Poin bahasan</h4>
<p>• 5-siklus σ dari aksi transitif berderajat prima 5; • Transposisi τ dari konjugasi kompleks pada 2 akar tak-real; • Pembenaman ke S₅</p>
<h4>Definisi &amp; notasi</h4>
<p>Benamkan Gal(E/Q) ke S₅ lewat aksinya pada 5 akar {α₁, α₂, α₃, β, β̄} (Bab 12A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena f taktereduksi berderajat 5, 5 | |Gal(E/Q)|; Teorema Cauchy (Bab 12C) memberi 5-siklus σ ∈ Gal(E/Q). 2) Karena tepat 3 akar real dan 2 tak-real β, β̄, konjugasi kompleks membatasi menjadi transposisi τ = (β β̄) ∈ Gal(E/Q) (Bab 12D).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Labeli 3 akar real sebagai 1, 2, 3 dan 2 akar tak-real sebagai 4, 5; maka konjugasi kompleks adalah τ = (4 5) dan ada σ berorde 5. Latihan: mengapa f taktereduksi di Q[x] tidak mungkin punya akar kembar?</p>
<h4>Batas Cakupan</h4>
<p>Khas derajat prima 5; tidak langsung berlaku untuk derajat komposit.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Bab 12C–12D pada hasil Bab 18A–18B menuju pembangkitan S₅ di Bab 18D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap 5-siklus selalu berurutan (1 2 3 4 5) sebelum menomori akar.</p>
</details>
<details>
<summary><h3>D. Pembangkit menghasilkan S₅</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: mengganti σ dengan pangkat σ^k (karena 5 prima) menata τ = (1 2) dan σ^k = (1 2 3 4 5) untuk membangkitkan S₅.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan sebarang p-siklus dan sebarang transposisi (khususnya untuk p = 5) membangkitkan seluruh S_p.</p>
<h4>Poin bahasan</h4>
<p>• Pemilihan σ^k sehingga σ^k(a) = b untuk τ = (a b); • Pelabelan ulang menjadi (1 2) dan (1 2 ... p); • Konjugasi beruntun menghasilkan semua transposisi berdekatan</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan G ≤ S_p memuat p-siklus σ dan transposisi τ = (a b) dengan p prima.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena p prima, pilih k sehingga σ^k(a) = b; ganti σ dengan σ^k (tetap p-siklus). 2) Labeli ulang elemen sehingga σ = (1 2 ... p) dan τ = (1 2). 3) Konjugasi σ^j (1 2) σ^(-j) = (j+1 j+2) menghasilkan semua transposisi berdekatan, yang membangkitkan S_p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika σ = (1 2 3 4 5) dan τ = (1 3), ambil σ² = (1 3 5 2 4) yang mengirim 1 ↦ 3; setelah label ulang, τ dan σ² membangkitkan seluruh S₅. Latihan: mengapa lema ini gagal untuk n = 4 dengan (1 2 3 4) dan (1 3)?</p>
<h4>Batas Cakupan</h4>
<p>Membutuhkan syarat p prima agar setiap jarak a ke b membangkitkan orbit penuh.</p>
<h4>Keterkaitan</h4>
<p>Menutup bukti Gal(E/Q) ≅ S₅ dan langsung dipakai di Bab 18E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengganti σ dengan σ^k saat τ memetakan elemen tak-berdekatan pada σ.</p>
</details>
<details>
<summary><h3>E. Ketidakterpecahan oleh radikal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: Gal(E/Q) ≅ S₅ (Bab 18D) + S₅ tak-terpecahkan (Bab 13E) + arah perlu (Bab 15E) menyimpulkan f tak-terpecahkan oleh radikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menarik kesimpulan akhir bahwa x⁵ - 4x + 2 = 0 tidak terpecahkan oleh radikal atas Q.</p>
<h4>Poin bahasan</h4>
<p>• Sintesis: Gal ≅ S₅, S₅ tak-terpecahkan, arah perlu Teorema Galois; • Ketidakmungkinan akar masuk di menara radikal mana pun; • Bukti konstruktif Teorema Abel-Ruffini</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Abel-Ruffini konkret menunjukkan eksistensi polinomial kuintik atas Q yang akarnya mustahil diekspresikan dengan radikal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gal(E/Q) ≅ S₅ (Bab 18A–18D). 2) S₅ tidak terpecahkan karena memuat A₅ sederhana non-abelian (Bab 13E). 3) Kontraposisi arah perlu Teorema Galois (Bab 15E) menyimpulkan x⁵ - 4x + 2 tidak terpecahkan oleh radikal atas Q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kelima akar x⁵ - 4x + 2 (termasuk akar real ≈ -1,5185; 0,5085; 1,2436) ada di C, namun mustahil ditulis dengan kombinasi berhingga +, -, ×, ÷, dan ⁿ√ atas Q. Latihan: buktikan x⁵ - 6x + 3 juga tak-terpecahkan oleh radikal.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan ketiadaan ekspresi radikal, bukan ketiadaan akar.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 13E, 15E, dan 18D sebelum meninjau kasus terpecahkan di Bab 19. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Menafsirkan hasil ini sebagai 'x⁵ - 4x + 2 = 0 tidak memiliki penyelesaian', padahal ia punya 5 akar di C.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Contoh terpecahkan dan batas rumus</h2></summary>
<p><strong>Catatan:</strong> Batas: analisis Galois untuk rumus kuadratik, kubik (Cardano), kuartik (resolven kubik Ferrari), contoh kuintik terpecahkan, serta grup akar satuan.</p>
<details>
<summary><h3>A. Kasus kuadratik</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: substitusi y = x + b/2 mereduksi kuadratik menjadi y² = Δ/4 dengan grup maksimal Z₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis struktur Galois polinomial kuadratik lewat menara radikal satu langkah.</p>
<h4>Poin bahasan</h4>
<p>• Reduksi x = y - b/2 pada char(F) ≠ 2; • Diskriminan Δ = b² - 4c menentukan [E : F] ∈ {1, 2}; • Menara satu tahap F ⊆ F(√Δ)</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = x² + bx + c ∈ F[x] (char(F) ≠ 2), diskriminan Δ = b² - 4c ∈ F dan medan pemecahnya E = F(√Δ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Substitusi x = y - b/2 memberi y² = Δ/4. 2) Jika Δ kuadrat di F, Gal = {1}; jika bukan, Gal(E/F) ≅ Z₂ (abelian). 3) Jadi E selalu diperoleh lewat satu langkah radikal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x² - 6x + 11 atas Q memiliki Δ = -8, E = Q(i√2), dan akar 3 ± i√2 dengan Gal ≅ Z₂. Latihan: mengapa metode ini gagal saat char(F) = 2?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada medan berkarakteristik ≠ 2.</p>
<h4>Keterkaitan</h4>
<p>Mengawali spektrum rumus eksplisit sebelum kubik di Bab 19B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira grup Galois kuadratik selalu Z₂ meski Δ merupakan kuadrat di F.</p>
</details>
<details>
<summary><h3>B. Medan pemecah kubik</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: deret S₃ ⊵ A₃ ⊵ {1} memandu rumus Cardano: ekstrak √Δ (indeks 2), lalu ekstrak akar kubik resolven (indeks 3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan struktur radikal di balik rumus Cardano melalui deret komposisi S₃.</p>
<h4>Poin bahasan</h4>
<p>• Kubik tereduksi x³ + px + q dan Δ = -4p³ - 27q²; • Tahap indeks 2: adjoin ω dan √Δ; • Tahap indeks 3: resolven Lagrange θ₁³ + θ₂³ = -27q, θ₁θ₂ = -3p</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = x³ + px + q ∈ Q[x] berakar α₁, α₂, α₃ dengan Gal ≅ S₃, deret normalnya adalah S₃ ⊵ A₃ ⊵ {1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Adjoin ω = ζ₃ dan √Δ ke K₁ = Q(ω, √Δ) (langkah berderajat 2). 2) Resolven θ₁ = α₁ + ωα₂ + ω²α₃ dan θ₂ = α₁ + ω²α₂ + ωα₃ memenuhi θ₁³ + θ₂³ = -27q dan θ₁θ₂ = -3p. 3) Maka θ₁³, θ₂³ adalah akar t² + 27qt - 27p³ = 0 (berdiskriminan -27Δ), memberi α₁ = (θ₁ + θ₂)/3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk x³ - 6x - 6 (p = -6, q = -6), Δ = -108 memberi θ₁³ = 108, θ₂³ = 54, sehingga α₁ = ∛4 + ∛2. Latihan: verifikasi α₁³ - 6α₁ - 6 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Menghubungkan rumus Cardano langsung dengan resolven Lagrange.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Bab 11 dan Bab 16 sebelum kuartik di Bab 19C. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kubik dengan 3 akar real (Δ &gt; 0) bisa dipecahkan tanpa bilangan kompleks di radikalnya (casus irreducibilis).</p>
</details>
<details>
<summary><h3>C. Batas kuartik</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: deret S₄ ⊵ A₄ ⊵ V₄ ⊵ C₂ ⊵ {1} mereduksi kuartik ke resolven kubik (medan tetap V₄) diikuti dua akar kuadrat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keterpecahan kuartik melalui deret normal S₄ dan resolven kubik Ferrari.</p>
<h4>Poin bahasan</h4>
<p>• Kuartik tereduksi x⁴ + px² + qx + r; • Resolven kubik g(t) = t³ - pt² - 4rt + (4pr - q²); • Dua langkah kuadratik di atas medan tetap E^(V₄)</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = x⁴ + px² + qx + r berakar α₁, ..., α₄, invarian di bawah V₄ adalah u₁ = α₁α₂ + α₃α₄, u₂ = α₁α₃ + α₂α₄, u₃ = α₁α₄ + α₂α₃.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Aksi S₄ pada {u₁, u₂, u₃} memiliki kernel V₄, sehingga F(u₁, u₂, u₃) = E^(V₄) adalah medan pemecah resolven kubik g(t) = ∏(t - uᵢ). 2) Pecahkan g(t) lewat Bab 19B. 3) Di atas E^(V₄), Gal(E/E^(V₄)) ≅ V₄ ≅ Z₂ × Z₂ dipecahkan dengan dua akar kuadrat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk x⁴ - 2 (p = q = 0, r = -2), resolvennya g(t) = t³ + 8t = t(t² + 8) berakar 0, ±2i√2 dengan medan pemecah Q(i√2). Latihan: hitung resolven kubik x⁴ + x + 1.</p>
<h4>Batas Cakupan</h4>
<p>Derajat 4 merupakan batas atas eksistensi rumus radikal universal.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 19B dan berbanding lurus dengan batas Bab 18 serta pengecualian Bab 19D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira resolven kubik selalu taktereduksi; jika grup Galois D₄, V₄, atau Z₄, resolvennya tereduksi.</p>
</details>
<details>
<summary><h3>D. Kuintik yang terpecahkan oleh radikal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: subgrup transitif S₅ berupa Z₅ (orde 5), D₅ (orde 10), dan F₂₀ (orde 20) semuanya terpecahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan contoh polinomial kuintik taktereduksi yang dapat dipecahkan oleh radikal.</p>
<h4>Poin bahasan</h4>
<p>• Tiga subgrup transitif terpecahkan di S₅: Z₅, D₅, F₂₀; • Kuintik binomial x⁵ - 2 dengan grup F₂₀ = Z₅ ⋊ Z₄; • Kuintik siklik Z₅ dari submedan Q(ζ₁₁)</p>
<h4>Definisi &amp; notasi</h4>
<p>Kuintik taktereduksi tetap terpecahkan oleh radikal bila grup Galoisnya adalah Z₅ (orde 5), D₅ (orde 10), atau grup Frobenius F₂₀ = Z₅ ⋊ Z₄ (orde 20).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) x⁵ - 2 ∈ Q[x] bermedan pemecah Q(⁵√2, ζ₅) berderajat 20 dan Gal ≅ F₂₀ (mempunyai deret {1} ⊴ Z₅ ⊴ F₂₀ berfaktor abelian). 2) Submedan unik berderajat 5 di dalam Q(ζ₁₁) mempunyai grup Z₅ (abelian).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x⁵ + x⁴ - 4x³ - 3x² + 3x + 1 (polinomial minimal 2 cos(2π/11)) bergrup Z₅, terpecahkan oleh radikal; demikian pula x⁵ - 2. Latihan: tulis deret normal F₂₀ beserta faktor-faktornya.</p>
<h4>Batas Cakupan</h4>
<p>Mengoreksi salah kaprah populer tentang Teorema Abel-Ruffini.</p>
<h4>Keterkaitan</h4>
<p>Menyeimbangkan Bab 18E memakai Teorema Galois Bab 17E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 33.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan bahwa tidak ada persamaan berderajat 5 yang bisa dipecahkan dengan radikal.</p>
</details>
<details>
<summary><h3>E. Grup akar satuan</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: Gal(Q(ζₙ)/Q) ≅ (Z/nZ)× selalu abelian, sehingga seluruh Φₙ(x) terpecahkan oleh radikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaitkan grup Galois siklotomik (Z/nZ)× dengan keterpecahan Φₙ(x) dan menara radikal bertingkat.</p>
<h4>Poin bahasan</h4>
<p>• Isomorfisme Gal(Q(ζₙ)/Q) ≅ (Z/nZ)× yang abelian; • Keterpecahan otomatis semua polinomial siklotomik Φₙ(x); • Menara kuadratik beruntun untuk prima Fermat (contoh ζ₁₇)</p>
<h4>Definisi &amp; notasi</h4>
<p>Medan pemecah polinomial siklotomik Φₙ(x) adalah Q(ζₙ) berderajat φ(n) dengan grup Galois (Z/nZ)×.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena (Z/nZ)× abelian, ia otomatis terpecahkan. 2) Subgrup-subgrupnya memecah φ(n) menjadi menara radikal nontrivial. 3) Bila φ(p) = 2^k (prima Fermat), Q(ζ_p)/Q dibangun hanya dengan akar kuadrat beruntun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 17, Gal(Q(ζ₁₇)/Q) ≅ Z₁₆ menghasilkan menara berderajat 2 sebanyak 4 tahap, membuktikan cos(2π/17) terkonstruksi dengan akar kuadrat bersarang (Gauss). Latihan: tentukan struktur (Z/15Z)×.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada keterpecahan radikal dan rantai submedan siklotomik.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 7 dan Bab 14B dalam kerangka Bab 17E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.5; S. Lang, Algebra Ed. 3 (2002), Bab VI §3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ekspresi ⁿ√1 sudah menjelaskan struktur radikal submedan Q(ζₙ).</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Sintesis korespondensi dan keterpecahan</h2></summary>
<p><strong>Catatan:</strong> Batas: dossier lengkap V₄ dan S₃, audit normalitas menara dan kriteria radikal, serta batas generalisasi ke karakteristik p atau ekstensi tak-berhingga.</p>
<details>
<summary><h3>A. Dossier V₄</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: audit lengkap Q(√5, √7)/Q memetakan 5 subgrup V₄ ke 5 submedan yang seluruhnya normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dossier lengkap korespondensi Galois bagi perluasan bikuadratik Q(√5, √7)/Q.</p>
<h4>Poin bahasan</h4>
<p>• Empat elemen V₄ = {id, σ, τ, στ} pada Q(√5, √7); • Lima subgrup dan lima medan tetap (termasuk Q(√35)); • Kenormalan seluruh submedan karena V₄ abelian</p>
<h4>Definisi &amp; notasi</h4>
<p>E = Q(√5, √7) medan pemecah (x² - 5)(x² - 7) dengan σ(√5 ↦ -√5, √7 ↦ √7) dan τ(√5 ↦ √5, √7 ↦ -√7) membentuk V₄.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Subgrup berorde 2: ⟨σ⟩, ⟨τ⟩, ⟨στ⟩. 2) Medan tetap bersesuaian: Q(√7), Q(√5), dan Q(√35), semuanya berderajat 2 dan normal atas Q dengan kuosien Z₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pembangkit primitif √5 + √7 memenuhi x⁴ - 24x² + 4 = 0; (στ)(√35) = (-√5)(-√7) = √35 memastikan E^(⟨στ⟩) = Q(√35). Latihan: cek aksi στ pada Q(√5 + √7)/Q(√35).</p>
<h4>Batas Cakupan</h4>
<p>Dossier grup abelian orde 4; kasus non-abelian disintesis di Bab 20B.</p>
<h4>Keterkaitan</h4>
<p>Mensintesis Bab 1, 9, 10, dan 12 sebelum Dossier S₃ di Bab 20B. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; M. Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan submedan ketiga Q(√35) saat mendaftar submedan Q(√5, √7).</p>
</details>
<details>
<summary><h3>B. Dossier S₃</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: audit Q(∛5, ω)/Q (medan pemecah x³ - 5) menyoroti satu subgrup normal A₃ dan tiga subgrup non-normal berorde 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dossier lengkap korespondensi Galois untuk medan pemecah kubik Q(∛5, ω)/Q.</p>
<h4>Poin bahasan</h4>
<p>• Enam elemen dan enam subgrup S₃; • Satu submedan kuadratik normal Q(ω) untuk A₃; • Tiga submedan kubik konjugat tak-normal</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk medan pemecah x³ - 5 atas Q, yaitu E = Q(∛5, ω), Gal(E/Q) = ⟨σ, τ⟩ ≅ S₃ dengan σ(∛5) = ∛5·ω, σ(ω) = ω dan τ(∛5) = ∛5, τ(ω) = ω².</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) E^(A₃) = Q(ω) berderajat 2, normal atas Q (Δ = -675). 2) Medan tetap ⟨τ⟩, ⟨σ²τ⟩, ⟨στ⟩ berturut-turut Q(∛5), Q(∛5·ω), Q(∛5·ω²), berderajat 3, saling konjugat, dan tak-normal atas Q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Q(∛5) ∩ Q(ω) = Q dan kompositnya adalah E; rantai S₃ ⊵ A₃ ⊵ {1} memandu pemecahan x³ - 5 = 0. Latihan: tuliskan aksi ke-6 elemen S₃ pada basis {1, ∛5, ∛25, ω, ∛5·ω, ∛25·ω}.</p>
<h4>Batas Cakupan</h4>
<p>Dossier prototipe non-abelian terkecil; melengkapi Bab 20A.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan Bab 11 dan 19B sebelum audit kesalahan di Bab 20C–20D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Gallian, Contemporary Abstract Algebra Ed. 9 (2016), Bab 32.</p>
<h4>Kesalahan umum</h4>
<p>Mengira hanya ada 4 submedan di Q(∛5, ω) karena melupakan subgrup konjugat ⟨στ⟩ dan ⟨σ²τ⟩.</p>
</details>
<details>
<summary><h3>C. Audit normalitas menara</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: sifat normal tidak transitif (Q ⊂ Q(√2) ⊂ Q(⁴√2)); setiap langkah radikal lokal normal belum tentu normal atas F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaudit jebakan ketaktransitifan normalitas dan solusinya via penutupan normal.</p>
<h4>Poin bahasan</h4>
<p>• Contoh tandingan Q ⊂ Q(√2) ⊂ Q(⁴√2); • Perbedaan normalitas lokal Kᵢ/Kᵢ₋₁ vs global Kᵢ/F; • Peran penutupan normal di Bab 15B</p>
<h4>Definisi &amp; notasi</h4>
<p>Meskipun F ⊂ K normal dan K ⊂ L normal, F ⊂ L belum tentu normal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pada Q ⊂ Q(√2) ⊂ Q(⁴√2), kedua langkah berderajat 2 (normal lokal), namun Q(⁴√2) ⊂ R gagal memuat i⁴√2 sehingga tidak normal atas Q. 2) Bab 15B mengatasinya dengan mengadjoin semua konjugat σ(aᵢ) sekaligus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Penutup normal Q(⁴√2)/Q adalah Q(⁴√2, i) berderajat 8 dengan grup D₄ (masih terpecahkan). Latihan: uji kenormalan Q(√(1 + √3))/Q.</p>
<h4>Batas Cakupan</h4>
<p>Audit metodologis pada pembuktian menara radikal.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 14D dan Bab 15B sebelum audit kriteria di Bab 20D. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; J. B. Fraleigh, A First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rantai perluasan berderajat 2 beruntun otomatis normal atas medan dasar Q.</p>
</details>
<details>
<summary><h3>D. Audit kriteria radikal</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: memeriksa tiga syarat sahih Teorema Galois—karakteristik 0, inklusi E ⊆ Fᵣ, dan kasus per polinomial vs rumus umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaudit kesalahpahaman umum dan batas logis penerapan kriteria keterpecahan oleh radikal.</p>
<h4>Poin bahasan</h4>
<p>• Kuintik terpecahkan (F₂₀, D₅, Z₅) vs tak-terpecahkan (S₅, A₅); • Inklusi E ⊆ Fᵣ (bukan harus E = Fᵣ); • Pengecualian karakteristik p (ekstensi Artin-Schreier)</p>
<h4>Definisi &amp; notasi</h4>
<p>Penerapan kriteria radikal menuntut ketelitian pada: (1) sifat terpecahkan grup Galois per polinomial, (2) inklusi E ⊆ Fᵣ, dan (3) karakteristik 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) x⁵ - 2 terpecahkan (Gal ≅ F₂₀), sedangkan x⁵ - 4x + 2 tidak (Gal ≅ S₅). 2) Pada casus irreducibilis kubik, E ⊂ R namun Fᵣ wajib memuat ω ∈ C ∖ R, jadi E ⊊ Fᵣ. 3) Di char(F) = p, x^p - x - a = 0 siklik berderajat p namun bukan radikal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x³ - 3x + 1 (semua akar real, Gal ≅ Z₃) memiliki E ⊂ R, sedangkan ω ∉ R, sehingga menara radikalnya memenuhi E ⊊ Fᵣ = E(ω). Latihan: cek apakah x⁶ - 2 = 0 terpecahkan oleh radikal atas Q.</p>
<h4>Batas Cakupan</h4>
<p>Daftar periksa akhir sebelum menyimpulkan keterpecahan sembarang polinomial.</p>
<h4>Keterkaitan</h4>
<p>Mensintesis Bab 14–19 menuju batas generalisasi Bab 20E. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; T. W. Judson, Abstract Algebra: Theory &amp; Applications (2024), Bab 23.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan polinomial tak-terpecahkan hanya karena taktereduksi berderajat 5 tanpa memeriksa grup Galoisnya.</p>
</details>
<details>
<summary><h3>E. Pagar generalisasi</h3></summary>
<p><strong>Catatan:</strong> Titik penentu: teori Galois klasik bertumpu pada ekstensi terpisahkan berhingga dan char 0; di luar itu perlu topologi Krull atau teori Artin-Schreier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan batas validitas Teorema Fundamental dan Kriteria Radikal serta peta lanjutan teori Galois.</p>
<h4>Poin bahasan</h4>
<p>• Ekstensi tak-berhingga: topologi Krull dan subgrup tertutup; • Karakteristik prima p: ketakterpisahan dan Artin-Schreier; • Lanjutan komputasional: reduksi Dedekind mod p dan Galois Diferensial</p>
<h4>Definisi &amp; notasi</h4>
<p>Korespondensi bijektif klasik mensyaratkan perluasan terpisahkan berhingga; kriteria radikal mensyaratkan char(F) = 0 (atau char ∤ |Gal|).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pada Gal(Q̄/Q) tak-berhingga, korespondensi hanya berlaku bagi subgrup tertutup terhadap topologi Krull. 2) Pada char(F) = p, x^p - t tak-terpisahkan dan siklik berderajat p berbentuk x^p - x - a. 3) Identifikasi grup derajat tinggi memakai reduksi Dedekind mod p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gal(Q̄/Q) memiliki subgrup tak-tertutup berindeks tak-berhingga yang tidak berpadanan satu-satu dengan submedan secara naif; sementara Teori Galois Diferensial membuktikan ∫ e^(-x²) dx bukan fungsi elementer. Latihan: rangkum asumsi utama Teorema Fundamental klasik.</p>
<h4>Batas Cakupan</h4>
<p>Batas akhir buku: peta jalan ke topik lanjutan tanpa bukti teknisnya.</p>
<h4>Keterkaitan</h4>
<p>Menutup keseluruhan Buku 21 dari Bab 1 hingga Bab 20 dan menunjuk ke Aljabar Lanjut serta Teori Bilangan Aljabar. Rujukan: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.8; S. Lang, Algebra Ed. 3 (2002), Bab VI §7.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Teorema Fundamental klasik secara langsung pada perluasan tak-berhingga tanpa topologi Krull.</p>
</details>
</details>
