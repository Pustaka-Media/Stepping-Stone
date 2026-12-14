<h1>Teori Galois: Korespondensi Medan, Grup Automorfisme, dan Keterselesaian Persamaan</h1>
<h2>Daftar Bab Buku 21</h2>
<details>
<summary><h2>Bab 1: Automorfisme yang menjaga medan dasar</h2></summary>
<p><strong>Catatan:</strong> Batas: mendefinisikan grup automorfisme atas medan dasar F, aksi permutasinya pada akar polinomial, dan ketergantungan pada generator. Faktorisasi polinomial dasar merujuk ke Buku 05; teori bilangan aljabar lanjut diserahkan ke cabang Teori Bilangan. Nilai pada generator membatasi calon automorfisme, tetapi eksistensi peta baru tetap wajib dibuktikan.</p>
<details>
<summary><h3>A. Grup automorfisme atas medan dasar</h3></summary>
<p><strong>Catatan:</strong> himpunan F-automorfisme medan E membentuk subgrup dari grup simetri bijeksi E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan himpunan seluruh automorfisme medan E yang menambatkan medan dasar F membentuk grup terhadap komposisi fungsi.</p>
<h4>Poin bahasan</h4><p>• Verifikasi aksioma grup: identitas id_E, ketertutupan komposisi σ ∘ τ, dan eksistensi invers σ⁻¹; • syarat F-linieritas σ(c) = c ∀ c ∈ F; • perbedaan grup automorfisme medan dengan grup bijeksi himpunan biasa.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk ekstensi medan E/F, grup Galois relatif (grup F-automorfisme) didefinisikan sebagai Aut(E/F) = {σ : E → E | σ isomorfisme medan dan σ(c) = c ∀ c ∈ F}, dengan operasi komposisi (σ ∘ τ)(x) = σ(τ(x)).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Periksa id_E(x) = x menjaga penjumlahan, perkalian, dan elemen F. (2) Ambil σ, τ ∈ Aut(E/F); untuk a, b ∈ E dan c ∈ F, hitung (σ ∘ τ)(a + b) = σ(τ(a) + τ(b)) = (σ ∘ τ)(a) + (σ ∘ τ)(b), demikian pula perkalian, dan (σ ∘ τ)(c) = σ(c) = c. (3) Karena σ bijektif dan menjaga operasi medan, invers himpunan σ⁻¹ juga homomorfisme medan dengan σ⁻¹(c) = σ⁻¹(σ(c)) = c.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada perluasan ℂ/ℝ, konjugasi kompleks σ(a + bi) = a − bi memenuhi σ((a + bi)(c + di)) = (ac − bd) − (ad + bc)i = σ(a + bi)σ(c + di) dan σ(r) = r untuk r ∈ ℝ; selain id_ℂ dan σ tak ada ℝ-automorfisme lain karena σ(i)² = −1 memaksa σ(i) ∈ {i, −i}, sehingga |Aut(ℂ/ℝ)| = 2. Latihan: Tunjukkan bahwa untuk ℚ(√5)/ℚ, pemetaan τ(p + q√5) = p − q√5 (p, q ∈ ℚ) berorde 2 dan bersama id membentuk Aut(ℚ(√5)/ℚ) ≅ ℤ/2ℤ.</p>
<h4>Batas Cakupan</h4><p>Khusus struktur grup Aut(E/F) umum.</p>
<h4>Keterkaitan</h4><p>Melanjutkan sifat pembenaman medan dari Buku 20 Bab 1A–1E dan Bab 9C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; Judson, Abstract Algebra (2024), Bab 23 §23.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua bijeksi E → E yang menambatkan F masuk ke Aut(E/F), padahal peta harus pula menjaga penjumlahan dan perkalian.</p>
</details>
<details>
<summary><h3>B. Akar polinomial dipermutasi oleh automorfisme</h3></summary>
<p><strong>Catatan:</strong> setiap F-automorfisme memetakan akar f(x) ∈ F[x] ke akar f(x) lain di E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan setiap σ ∈ Aut(E/F) mengawetkan himpunan akar polinomial berkoefisien di F dan menginduksi permutasi pada akar di E.</p>
<h4>Poin bahasan</h4><p>• Sifat σ(f(α)) = f(σ(α)) untuk f(x) ∈ F[x]; • bukti injektivitas pada himpunan hingga akar memberi bijeksi; • batasan bahwa akar tetap harus berada di E.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan f(x) = ∑_{k=0}^n c_k x^k ∈ F[x] dan α ∈ E dengan f(α) = 0. Untuk σ ∈ Aut(E/F), berlaku σ(f(α)) = ∑_{k=0}^n σ(c_k) σ(α)^k = f(σ(α)). Himpunan akar di E ditulis Z_E(f) = {α ∈ E : f(α) = 0}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Terapkan σ pada persamaan ∑ c_k α^k = 0. (2) Gunakan aditivitas dan multiplikativitas σ: σ(∑ c_k α^k) = ∑ σ(c_k) σ(α)^k. (3) Karena c_k ∈ F dan σ menambatkan F, substitusi σ(c_k) = c_k sehingga f(σ(α)) = σ(0) = 0. (4) Karena σ injektif dan Z_E(f) berhingga (|Z_E(f)| ≤ deg(f)), pembatasan σ|_{Z_E(f)} adalah permutasi pada Z_E(f).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x⁴ − 5x² + 6 = (x² − 2)(x² − 3) ∈ ℚ[x] di E = ℚ(√2, √3), akarnya adalah {√2, −√2, √3, −√3}. Automorfisme σ yang memetakan √2 ↦ −√2 dan √3 ↦ √3 mengirim √2 ke akar lain (−√2), bukan ke √3 karena polinomial minimal √2 adalah x² − 2 ≠ x² − 3. Latihan: Tentukan orbit akar f(x) = x³ − 2 di E = ℚ(∛2) saja (tanpa ω) dan jelaskan mengapa |Aut(ℚ(∛2)/ℚ)| = 1.</p>
<h4>Batas Cakupan</h4><p>Belum membahas ketertransitifan aksi grup pada akar maupun penyematan Aut(E/F) ke grup simetri S_n penuh (dibahas di Bab 12A).</p>
<h4>Keterkaitan</h4><p>Memakai Bab 1A sebagai definisi Aut(E/F). Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §48.</p>
<h4>Kesalahan umum</h4><p>Mengira σ ∈ Aut(E/F) bisa menukar akar dua polinomial minimal yang berbeda derajat atau berbeda koefisien di F.</p>
</details>
<details>
<summary><h3>C. Peta ditentukan penuh oleh generator</h3></summary>
<p><strong>Catatan:</strong> nilai σ pada himpunan pembangkit S menentukan σ tunggal pada F(S).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan dua F-automorfisme pada perluasan F(α₁, …, α_m)/F identik jika dan hanya jika keduanya bernilai sama pada seluruh generator α₁, …, α_m.</p>
<h4>Poin bahasan</h4><p>• Representasi elemen F(α₁, …, α_m) sebagai ekspresi rasional atas F; • keunikan perluasan peta menurut generator; • batas atas |Aut(F(α)/F)| ≤ jumlah akar polinomial minimal di E.</p>
<h4>Definisi &amp; notasi</h4><p>Jika E = F(S) dengan S = {α₁, …, α_m}, himpunan pembatas H = {σ ∈ Aut(E/F)} diperiksa melalui peta pembatasan res_S : Aut(E/F) → E^S, σ ↦ (σ(α₁), …, σ(α_m)).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Ambil σ, τ ∈ Aut(E/F) dengan σ(α_j) = τ(α_j) ∀ j = 1, …, m. (2) Tunjukkan himpunan K = {x ∈ E : σ(x) = τ(x)} ialah submedan E yang memuat F dan S. (3) Karena E = F(S) adalah submedan terkecil yang memuat F dan S, maka K = E sehingga σ = τ. (4) Alhasil res_S injektif dan |Aut(F(α)/F)| ≤ |Z_E(m_{α,F})| ≤ [F(α):F].</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(√2, i) berderajat 4 atas ℚ, setiap σ ∈ Aut(E/ℚ) ditentukan oleh pasangan (σ(√2), σ(i)). Karena σ(√2) ∈ {√2, −√2} dan σ(i) ∈ {i, −i}, paling banyak ada 2 × 2 = 4 automorfisme, dan tiap memang terdefinisi baik sehingga |Aut(ℚ(√2, i)/ℚ)| = 4. Latihan: Tunjukkan bahwa untuk E = ℚ(√2 + √3), cukup mengetahui nilai σ(√2 + √3) untuk menentukan σ(√2) dan σ(√3) tunggal.</p>
<h4>Batas Cakupan</h4><p>Hanya membuktikan ketunggalan (injektivitas peta ke himpunan nilai generator), belum menjamin setiap pilihan akar memberi automorfisme yang sah.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 1B tentang permutasi akar. Sumber: Artin, Algebra Ed. 2 (2011), Bab 16 §16.4; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §48.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap pilihan akar m_{α,F} di E otomatis mendefinisikan automorfisme tanpa memeriksa apakah E memuat seluruh konjugat atau bersifat normal.</p>
</details>
<details>
<summary><h3>D. Kubik real berakar tunggal punya satu automorfisme</h3></summary>
<p><strong>Catatan:</strong> E = ℚ(∛2) ⊂ ℝ hanya memuat satu akar real x³ − 2 sehingga Aut(ℚ(∛2)/ℚ) trivial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung eksplisit bahwa perluasan berderajat 3 seperti ℚ(∛2)/ℚ dapat punya grup automorfisme berorde 1 karena kekurangan akar konjugat di E.</p>
<h4>Poin bahasan</h4><p>• Faktorisasi x³ − 2 di ℂ versus di ℝ; • pengecekan batas atas akar di ℚ(∛2) ⊂ ℝ; • kontras antara [E:F] = 3 dan |Aut(E/F)| = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk polinomial tak-tereduksi p(x) = x³ − 2 ∈ ℚ[x], akarnya di ℂ adalah ∛2, ω∛2, dan ω²∛2 dengan ω = (−1 + i√3)/2. Medan E = ℚ(∛2) ialah submedan ℝ.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Tentukan semua akar x³ − 2 di ℂ: hanya ∛2 yang bernilai real, sementara ω∛2 dan ω²∛2 punya bagian imajiner ±(∛2 √3)/2 ≠ 0. (2) Karena E = ℚ(∛2) ⊆ ℝ, himpunan akar di E hanyalah Z_E(x³ − 2) = {∛2}. (3) Setiap σ ∈ Aut(E/ℚ) harus memetakan ∛2 ke anggota Z_E(x³ − 2), sehingga σ(∛2) = ∛2. (4) Berdasarkan Bab 1C, σ = id_E, jadi |Aut(ℚ(∛2)/ℚ)| = 1  kurang dari  3 = [ℚ(∛2):ℚ].</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika a + b∛2 + c∛4 ∈ ℚ(∛2) dengan a, b, c ∈ ℚ, maka σ(a + b∛2 + c∛4) = a + bσ(∛2) + cσ(∛2)² = a + b∛2 + c∛4 karena σ(∛2) = ∛2 satu-satunya akar real x³ − 2 = 0. Latihan: Buktikan bahwa Aut(ℚ(∜2)/ℚ) hanya berorde 2 (bukan 4), dan tentukan kedua automorfismenya eksplisit.</p>
<h4>Batas Cakupan</h4><p>Hanya mengilustrasikan kegagalan normalitas pada contoh konkret.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 1C untuk menentukan σ dari generator ∛2. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; Judson, Abstract Algebra (2024), Bab 23 §23.1.</p>
<h4>Kesalahan umum</h4><p>Menyamakan derajat perluasan [E:F] dengan orde grup automorfisme |Aut(E/F)| secara membabi buta tanpa memeriksa apakah E memuat semua akar.</p>
</details>
<details>
<summary><h3>E. Medan tetap dan perbedaan invariansi dengan penambatan</h3></summary>
<p><strong>Catatan:</strong> F-automorfisme menambatkan setiap titik di F, bukan sekadar memetakan himpunan F ke dirinya sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan syarat penambatan titik demi titik (σ(c) = c) dari invariansi himpunan (σ(K) = K) serta mendefinisikan medan tetap E^H.</p>
<h4>Poin bahasan</h4><p>• Definisi medan tetap E^H untuk H ≤ Aut(E); • perbedaan σ|_K = id_K versus σ(K) = K; • contoh submedan invarian yang bukan medan tetap.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk subgrup H ≤ Aut(E), medan tetap didefinisikan sebagai E^H = {x ∈ E : σ(x) = x ∀ σ ∈ H}. Submedan K ⊆ E disebut invarian terhadap H jika σ(K) = K ∀ σ ∈ H, sementara K tertambat oleh H jika K ⊆ E^H.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Periksa E^H tertutup terhadap +, −, ×, dan pembagian tak-nol karena setiap σ ∈ H homomorfisme medan. (2) Bandingkan dua kondisi pada contoh K ⊆ E: apakah σ(k) = k ∀ k ∈ K (termasuk K ⊆ E^H), ataukah σ hanya memetakan K ke K utuh (σ(K) = K, normalitas). (3) Verifikasi hubungan inklusi: K ⊆ E^H selalu mengimplikasikan σ(K) = K, tetapi kebalikannya tidak berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(∛2, ω) dan σ ∈ Aut(E/ℚ) yang mengirim ∛2 ↦ ω∛2 dan ω ↦ ω², submedan K = ℚ(ω) memenuhi σ(K) = K karena σ(ω) = ω² ∈ K, sehingga K invarian di bawah ⟨σ⟩; namun σ(ω) ≠ ω, sehingga K tidak tertambat oleh ⟨σ⟩ (K ⊄ E^{⟨σ⟩} = ℚ(ω²∛2)). Latihan: Pada E = ℚ(√2, √3) dengan τ(√2) = −√2, τ(√3) = √3, tentukan E^{⟨τ⟩} dan tunjukkan bahwa ℚ(√2) invarian terhadap τ tetapi tidak tertambat.</p>
<h4>Batas Cakupan</h4><p>Belum membuktikan derajat [E : E^H] = |H| (Teorema Artin dibuktikan lengkap di Bab 5) maupun korespondensi penuh Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dengan konsep medan tetap yang menghubungkan menuju Bab 5 dan Bab 7. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4><p>Mengacaukan submedan yang invarian (σ(K) = K, terkait subgrup normal di Bab 9) dengan submedan tetap (σ(k) = k ∀ k ∈ K).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Menghitung pembenaman dapat dipisahkan</h2></summary>
<p><strong>Catatan:</strong> Batas: menghitung banyaknya perluasan pembenaman medan atas menara berhingga serta membedakan kasus dapat dipisahkan, tak-terpisahkan, dan normal. Prasyarat polinomial dapat dipisahkan merujuk ke Buku 20 Bab 13–15; korespondensi Galois penuh ditunda ke Bab 6–7.</p>
<details>
<summary><h3>A. Kasus perluasan sederhana sebagai langkah dasar</h3></summary>
<p><strong>Catatan:</strong> jumlah pembenaman F(α) → K yang memperluas σ: F → F' sama dengan jumlah akar berbeda σ(m_α) di K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tepat banyaknya pembenaman F(α) → K yang memperluas homomorfisme medan dasar σ : F → F' ⊆ K.</p>
<h4>Poin bahasan</h4><p>• Biyeksi antara perluasan σ̃ : F(α) → K dan akar σ(m_{α,F})(x) di K; • sifat terdefinisi baik melalui hasil bagi F[x]/(m_{α,F}); • batas ≤ [F(α):F].</p>
<h4>Definisi &amp; notasi</h4><p>Diberikan σ : F → F' ⊆ K dan α aljabar atas F dengan polinomial minimal m(x) = m_{α,F}(x) ∈ F[x]. Notasikan σ(m)(x) ∈ F'[x] sebagai polinomial hasil penerapan σ pada koefisien m(x). Himpunan perluasan pembenaman ditulis Ext(σ; F(α), K) = {σ̃ : F(α) → K | σ̃|_F = σ}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Gunakan isomorfisme F[x]/(m(x)) ≅ F(α) yang mengirim x + (m) ↦ α. (2) Setiap homomorfisme perluasan σ̃ : F(α) → K ditentukan tunggal oleh β = σ̃(α) ∈ K yang memenuhi σ(m)(β) = 0. (3) Sebaliknya setiap akar β ∈ K dari σ(m)(x) memunculkan homomorfisme F[x] → K dengan kernel (m(x)) karena m(x) tak-tereduksi, sehingga turun ke pembenaman tunggal σ̃ : F(α) → K.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil F = ℚ, α = √2 (m(x) = x² − 2), K = ℂ, dan σ = id_ℚ. Karena x² − 2 punya tepat 2 akar berbeda di ℂ yaitu √2 dan −√2, maka |Ext(id_ℚ; ℚ(√2), ℂ)| = 2. Jika K = ℚ(∛2) ⊂ ℝ, x² − 2 tak punya akar di K sehingga jumlah pembenamannya 0. Latihan: Hitung |Ext(id_ℚ; ℚ(∛2), ℂ)| dan tuliskan citra ∛2 untuk ketiga pembenaman tersebut.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk satu langkah perluasan sederhana F(α)/F.</p>
<h4>Keterkaitan</h4><p>Melanjutkan perluasan sederhana dan pembenaman dari Buku 20 Bab 5A–5D dan Bab 9C. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §49; Artin, Algebra Ed. 2 (2011), Bab 16 §16.4.</p>
<h4>Kesalahan umum</h4><p>Mengira akar berulang di K dihitung dua kali; faktanya yang dihitung adalah banyaknya akar berbeda di K.</p>
</details>
<details>
<summary><h3>B. Teorema perluasan pembenaman ke penutup aljabar</h3></summary>
<p><strong>Catatan:</strong> setiap pembenaman σ : F → K̄ ke medan tertutup aljabar selalu dapat diperluas ke F(α) dan E/F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan eksistensi perluasan pembenaman σ : F → K̄ ke ekstensi berhingga E/F ketika K̄ tertutup aljabar.</p>
<h4>Poin bahasan</h4><p>• Pembenaman ke medan tertutup aljabar K̄; • eksistensi minimal satu akar di K̄; • kesamaan ukuran saat perluasan dapat dipisahkan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika K̄ tertutup aljabar dan σ : F → K̄ suatu pembenaman, setiap polinomial tak-konstan di σ(F)[x] terpecah linear di K̄, sehingga Z_{K̄}(σ(m)) tak-kosong. Untuk ekstensi berhingga E/F, ukuran |Ext(σ; E, K̄)| disebut derajat keterpisahan [E : F]_s.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Untuk E = F(α), σ(m)(x) berderajat d = [F(α):F] ≥ 1 sehingga pasti punya minimal 1 akar di K̄. (2) Jika m(x) dapat dipisahkan atas F, maka σ(m)(x) juga dapat dipisahkan atas σ(F) sehingga punya tepat d akar berbeda di K̄. (3) Jadi kasus dapat dipisahkan, setiap σ : F → K̄ punya tepat [F(α):F] perluasan ke F(α) → K̄.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk F = ℚ, E = ℚ(⁴√2), dan K̄ = ℚ̄ ⊂ ℂ, m(x) = x⁴ − 2 tak-tereduksi (kriteria Eisenstein p = 2) dan dapat dipisahkan karena char(ℚ) = 0; maka terdapat tepat 4 pembenaman ℚ(⁴√2) → ℂ, yaitu ⁴√2 ↦ ⁴√2, i⁴√2, −⁴√2, −i⁴√2. Latihan: Tentukan berapa banyak pembenaman 𝔽₂(t) → 𝔽₂(t)̄ yang memperluas id_{𝔽₂(t)} untuk akar polinomial x² − t.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perluasan tak-berhingga yang memerlukan Lema Zorn penuh.</p>
<h4>Keterkaitan</h4><p>Memakai hasil satu langkah Bab 2A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.4–13.5 &amp; Bab 14 §14.1; Lang, Algebra Ed. 3 (2002), Bab V §4 &amp; Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa ketertutupan aljabar target K̄ hanya menjamin minimal satu akar, sementara kesamaan jumlah = derajat tetap menuntut keterpisahan.</p>
</details>
<details>
<summary><h3>C. Perhitungan pembenaman sepanjang menara medan</h3></summary>
<p><strong>Catatan:</strong> derajat keterpisahan bersifat multiplikatif pada menara F ⊆ K ⊆ E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan sifat multiplikatif banyaknya pembenaman sepanjang menara F ⊆ K ⊆ E untuk perluasan dapat dipisahkan berhingga.</p>
<h4>Poin bahasan</h4><p>• Aturan perkalian [E : F]_s = [E : K]_s [K : F]_s; • bukti bahwa jumlah perluasan dari setiap σ_K sama karena K̄ tertutup aljabar; • kesimpulan [E : F]_s = [E : F] untuk perluasan dapat dipisahkan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk menara berhingga F ⊆ K ⊆ E dan pembenaman dasar σ : F → K̄, setiap perluasan σ̃ : E → K̄ membatasi ke suatu σ_K = σ̃|_K ∈ Ext(σ; K, K̄), sehingga Ext(σ; E, K̄) terpartisi oleh serat-serat Ext(σ_K; E, K̄).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Hitung r = |Ext(σ; K, K̄)| = [K : F]_s. (2) Untuk tiap σ_K, karena σ_K(K) ⊆ K̄ isomorfik ke K, jumlah perluasan σ_K ke E → K̄ selalu sama, yaitu [E : K]_s. (3) Jumlahkan seluruh serat: [E : F]_s = ∑_{σ_K} [E : K]_s = [E : K]_s ⋅ [K : F]_s. (4) Jika setiap langkah dapat dipisahkan, induksi memberi [E : F]_s = [E : F].</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada menara ℚ ⊂ ℚ(√2) ⊂ ℚ(√2, ∛3), langkah pertama memberi 2 pembenaman (√2 ↦ ±√2), dan dari tiap cabang, x³ − 3 tetap tak-tereduksi atas ℚ(√2) sehingga memberi 3 pembenaman (∛3 ↦ ∛3, ω∛3, ω²∛3). Total pembenaman ℚ(√2, ∛3) → ℂ adalah 2 × 3 = 6 = [ℚ(√2, ∛3):ℚ]. Latihan: Hitung jumlah pembenaman ℚ(√2, √3, √5) → ℂ memakai dekomposisi menara 3 tingkat.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk menara berhingga.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi Bab 2B ke banyak tingkat. Sumber: Artin, Algebra Ed. 2 (2011), Bab 16 §16.4; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §49 &amp; §51.</p>
<h4>Kesalahan umum</h4><p>Mengalikan derajat polinomial tanpa memeriksa apakah polinomial pada tingkat atas masih tak-tereduksi atas medan tengah K.</p>
</details>
<details>
<summary><h3>D. Batas runtuh tanpa sifat dapat dipisahkan</h3></summary>
<p><strong>Catatan:</strong> pada karakteristik p positif, akar kembar menurunkan jumlah pembenaman di bawah derajat perluasan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan mengapa [E : F]_s kurang dari [E : F] dapat terjadi pada medan berkarakteristik prima p positif akibat akar berulang.</p>
<h4>Poin bahasan</h4><p>• Polinomial tak-terpisahkan m(x) = x^p − t atas 𝔽_p(t); • turunan formal m'(x) = 0; • bukti hanya ada 1 pembenaman walau derajatnya p.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan F = 𝔽_p(t) medan fungsi rasional atas 𝔽_p (char(F) = p positif) dan E = F(t^{1/p}) = F[x]/(x^p − t). Turunan formal f'(x) = p x^{p−1} ≡ 0 di F[x].</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Pastikan x^p − t tak-tereduksi di 𝔽_p[t][x] memakai kriteria Eisenstein untuk prima t ∈ 𝔽_p[t], sehingga [E : F] = p. (2) Faktorkan x^p − t di E[x]: karena char(E) = p, (x − t^{1/p})^p = x^p − t. (3) Jadi x^p − t hanya punya 1 akar berbeda di K̄, yaitu t^{1/p} bermultiplisitas p. (4) Alhasil [E : F]_s = 1  kurang dari  p = [E : F].</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 3 dan F = 𝔽₃(t), perluasan E = 𝔽₃(t^{1/3}) berderajat [E : F] = 3. Setiap F-pembenaman σ : E → F̄ harus memenuhi σ(t^{1/3})³ = σ(t) = t, sehingga (σ(t^{1/3}) − t^{1/3})³ = 0 yang memaksa σ(t^{1/3}) = t^{1/3}; jumlah pembenaman hanya 1 ≠ 3. Latihan: Periksa hal yang sama untuk F = 𝔽₂(u, v) dan E = F(u^{1/2}, v^{1/2}), lalu hitung [E : F] = 4 dan [E : F]_s = 1.</p>
<h4>Batas Cakupan</h4><p>Hanya memperlihatkan kegagalan hitung pembenaman pada kasus tak-terpisahkan.</p>
<h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap Bab 2C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 13 §13.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §52.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap ekstensi berhingga atas medan apa pun pasti punya [E : F]_s = [E : F], padahal itu hanya dijamin di char 0 atau medan sempurna (seperti medan hingga).</p>
</details>
<details>
<summary><h3>E. Perbedaan pembenaman ke penutup aljabar dengan automorfisme ke diri sendiri</h3></summary>
<p><strong>Catatan:</strong> jumlah pembenaman E → K̄ sama dengan |Aut(E/F)| tepat ketika seluruh citra pembenaman jatuh kembali ke E (normal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kapan pembenaman σ : E → K̄ menjadi automorfisme E → E, yakni tepat saat E normal atas F.</p>
<h4>Poin bahasan</h4><p>• Pembenaman E → K̄ versus automorfisme E → E; • kriteria σ(E) = E ∀ σ ∈ Ext(id_F; E, K̄); • kesetaraan [E:F] = |Aut(E/F)| pada kasus normal dan dapat dipisahkan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk F ⊆ E ⊆ K̄, setiap σ ∈ Aut(E/F) dapat dipandang sebagai anggota Ext(id_F; E, K̄) dengan citra σ(E) = E. Jadi selalu berlaku |Aut(E/F)| ≤ |Ext(id_F; E, K̄)| = [E : F]_s ≤ [E : F].</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan himpunan Ext(id_F; E, K̄) dengan Aut(E/F). (2) Suatu σ ∈ Ext(id_F; E, K̄) tergolong Aut(E/F) jika dan hanya jika σ(E) ⊆ E (otomatis σ(E) = E karena [σ(E):F] = [E:F] berhingga). (3) Jika E adalah medan pemecah suatu himpunan polinomial atas F, setiap pembenaman memetakan akar ke akar lain yang juga berada di E, sehingga σ(E) = E ∀ σ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk E = ℚ(∛2) ⊂ ℂ, terdapat 3 pembenaman E → ℂ yaitu ∛2 ↦ ∛2, ω∛2, ω²∛2, namun dua pembenaman terakhir punya citra ℚ(ω∛2) ≠ E dan ℚ(ω²∛2) ≠ E, sehingga hanya 1 pembenaman yang menjadi automorfisme: |Aut(E/ℚ)| = 1  kurang dari  3 = [E:ℚ]_s. Latihan: Tunjukkan bahwa untuk E = ℚ(∛2, ω), keenam pembenaman E → ℂ memenuhi σ(E) = E sehingga |Aut(E/ℚ)| = 6.</p>
<h4>Batas Cakupan</h4><p>Belum membuktikan kesetaraan penuh empat karakterisasi Galois (dibahas sistematis di Bab 6).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dengan menjembatani teori pembenaman ke definisi automorfisme Bab 1 dan ekstensi Galois Bab 6. Sumber: Artin, Algebra Ed. 2 (2011), Bab 16 §16.4 &amp; §16.6; Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Menyamakan himpunan pembenaman E → ℂ dengan grup automorfisme Aut(E/F) pada perluasan yang tak-normal seperti ℚ(∛2)/ℚ.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Pembangkit tunggal perluasan dapat dipisahkan</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan Teorema Elemen Primitif untuk perluasan dapat dipisahkan berhingga beserta kasus khusus medan hingga. Kasus tak-terpisahkan yang membutuhkan tak-berhingga generator ditunjukkan batasnya pada contoh karakteristik p; struktur penuh medan hingga diserahkan ke Buku 22.</p>
<details>
<summary><h3>A. Menghindari skalar buruk pada kombinasi linear</h3></summary>
<p><strong>Catatan:</strong> untuk α, β dapat dipisahkan atas F tak-hingga, ada c ∈ F sehingga γ = α + cβ memisahkan semua pasangan pembenaman berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan syarat aljabar pemilihan skalar c ∈ F agar α + cβ menghindari tabrakan nilai di bawah pembenaman berbeda.</p>
<h4>Poin bahasan</h4><p>• Definisi skalar buruk c = (σ_i(α) − σ_j(α)) / (σ_j(β) − σ_i(β)); • jumlah maksimal skalar buruk berhingga; • syarat medan F tak-hingga.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan E = F(α, β) dapat dipisahkan berhingga atas F tak-hingga dengan n = [E : F] dan σ₁, …, σ_n : E → K̄ seluruh F-pembenaman berbeda. Elemen γ = α + cβ memisahkan seluruh σ_k bila σ_i(γ) ≠ σ_j(γ) ∀ i ≠ j.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Tuliskan persamaan tabrakan untuk i ≠ j: σ_i(α) + c σ_i(β) = σ_j(α) + c σ_j(β). (2) Jika σ_i(β) = σ_j(β), maka karena σ_i ≠ σ_j pada F(α, β), pasti σ_i(α) ≠ σ_j(α) sehingga tak ada c yang membuat tabrakan. (3) Jika σ_i(β) ≠ σ_j(β), terdapat tepat satu nilai c_{ij} = (σ_i(α) − σ_j(α)) / (σ_j(β) − σ_i(β)) yang buruk. (4) Jumlah pasangan (i, j) berhingga (≤ n(n−1)/2), sementara |F| = ∞, sehingga pasti ada c ∈ F di luar seluruh himpunan skalar buruk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk F = ℚ, α = √2, β = √3, keempat pembenaman mengirim (√2, √3) ke (±√2, ±√3). Nilai buruk c hanyalah c = (√2 − (−√2))/(√3 − √3) (tak ada), c = (√2 − √2)/(−√3 − √3) = 0, dan c = ±2√2 / (±2√3) = ±√(2/3) ∉ ℚ. Jadi setiap c ∈ ℚ \ {0} bekerja; pilih c = 1 memberi γ = √2 + √3. Latihan: Tentukan semua c ∈ ℚ yang gagal untuk α = √2 dan β = 1 + √2, lalu pilih c yang berhasil.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku bila |F| = ∞.</p>
<h4>Keterkaitan</h4><p>Memakai jumlah pembenaman tepat dari Bab 2C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.4; Artin, Algebra Ed. 2 (2011), Bab 15 §15.8.</p>
<h4>Kesalahan umum</h4><p>Mengira c = 1 selalu bekerja.</p>
</details>
<details>
<summary><h3>B. Pemisahan pembenaman oleh elemen primitif</h3></summary>
<p><strong>Catatan:</strong> jika σ_i(γ) semua berbeda, maka F(γ) punya minimal n pembenaman ke K̄ sehingga F(γ) = E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan γ = α + cβ yang menghindari semua skalar buruk memaksa F(γ) = F(α, β).</p>
<h4>Poin bahasan</h4><p>• Inklusi F(γ) ⊆ E; • perhitungan [F(γ):F]_s ≥ n = [E:F]; • kesamaan derajat memaksa F(γ) = E.</p>
<h4>Definisi &amp; notasi</h4><p>Diberikan γ ∈ E = F(α, β) sehingga n pembenaman σ₁, …, σ_n ∈ Ext(id_F; E, K̄) memberikan n nilai berbeda σ₁(γ), …, σ_n(γ) di K̄. Maka polinomial minimal m_{γ,F}(x) punya sekurang-kurangnya n akar berbeda di K̄.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Karena σ_k|_F = id_F dan m_{γ,F}(γ) = 0, setiap σ_k(γ) adalah akar m_{γ,F}(x) di K̄. (2) Karena seluruh σ₁(γ), …, σ_n(γ) saling berbeda, deg(m_{γ,F}) ≥ n. (3) Oleh karena [F(γ) : F] = deg(m_{γ,F}) ≥ n = [E : F] dan F(γ) ⊆ E, berlaku [E : F(γ)] = [E : F] / [F(γ) : F] ≤ 1. (4) Jadi [E : F(γ)] = 1 dan F(γ) = E.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk γ = √2 + √3 ∈ ℚ(√2, √3), keempat pembenaman memberi ±√2 ± √3 yang semuanya berbeda (≈ ±3,146 dan ±0,318). Maka [ℚ(√2 + √3):ℚ] ≥ 4 = [ℚ(√2, √3):ℚ], sehingga ℚ(√2 + √3) = ℚ(√2, √3). Latihan: Verifikasi aljabar eksplisit bahwa √2 dan √3 dapat ditulis sebagai polinomial dalam γ = √2 + √3, dimulai dari γ⁻¹ = √3 − √2.</p>
<h4>Batas Cakupan</h4><p>Pembuktian ini memakai jumlah pembenaman.</p>
<h4>Keterkaitan</h4><p>Langsung melanjutkan pemilihan c dari Bab 3A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.4; Judson, Abstract Algebra (2024), Bab 23 §23.2.</p>
<h4>Kesalahan umum</h4><p>Mengira cukup memperlihatkan γ ∉ F.</p>
</details>
<details>
<summary><h3>C. Derajat generator dan metode polinomial minimal</h3></summary>
<p><strong>Catatan:</strong> pembuktian alternatif lewat FPB(m_β(x), m_α(γ − cx)) memperlihatkan β ∈ F(γ) secara konstruktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung derajat elemen primitif dan merekonstruksi α serta β eksplisit sebagai ekspresi rasional dari γ = α + cβ.</p>
<h4>Poin bahasan</h4><p>• Definisi polinomial g(x) = m_{α,F}(γ − cx) ∈ F(γ)[x]; • sifat akar tunggal persekutuan β antara g(x) dan m_{β,F}(x); • ekstraksi β lewat FPB di F(γ)[x].</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan γ = α + cβ dan h(x) = m_{β,F}(x) ∈ F[x], g(x) = m_{α,F}(γ − cx) ∈ F(γ)[x]. Keduanya punya β sebagai akar bersama karena h(β) = 0 dan g(β) = m_{α,F}(α) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Pilih c ∈ F sehingga ∀ akar β_j ≠ β dari h(x) di K̄ dan setiap akar α_i dari m_{α,F}(x), γ − c β_j ≠ α_i (c ≠ (α_i − α)/(β − β_j)). (2) Maka β adalah satu-satunya akar bersama g(x) dan h(x) di K̄. (3) Karena m_{β,F}(x) dapat dipisahkan, FPB(g(x), h(x)) di F(γ)[x] berderajat 1, yakni (x − β). (4) Karena koefisien FPB berada di F(γ), diperoleh β ∈ F(γ) dan α = γ − cβ ∈ F(γ).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk γ = √2 + √3, h(x) = x² − 3 dan g(x) = (γ − x)² − 2 = x² − 2γx + (γ² − 2). Kurangkan h(x) dari g(x): g(x) − h(x) = −2γx + (γ² + 1) = 0 memberi akar tunggal x = (γ² + 1)/(2γ) = √3 ∈ ℚ(γ), lalu α = γ − √3 = √2. Cek numerik: ((√2+√3)²+1)/(2(√2+√3)) = (6+2√6)/(2(√2+√3)) = √3(√3+√2)/(√2+√3) = √3. Latihan: Gunakan metode FPB yang sama untuk menyatakan √2 dan ∛3 dalam γ = √2 + ∛3 (cukup tuliskan g(x) dan langkah eliminasi x³).</p>
<h4>Batas Cakupan</h4><p>Memerlukan m_{β,F}(x) dapat dipisahkan agar akar β tidak berulang pada FPB.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 3B dengan konstruksi aljabar eksplisit tanpa bergantung penuh pada ukuran pembenaman. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.4; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §51.</p>
<h4>Kesalahan umum</h4><p>Melupakan syarat separabilitas m_β(x); jika β akar ganda h(x), maka FPB bisa berderajat ≥ 2 seperti (x − β)².</p>
</details>
<details>
<summary><h3>D. Induksi untuk banyak generator dan kriteria jumlah submedan</h3></summary>
<p><strong>Catatan:</strong> setiap ekstensi berhingga dapat dipisahkan F(α₁, …, α_m) tereduksi menjadi F(γ) lewat induksi m − 1 langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan Teorema Elemen Primitif untuk sebarang banyaknya pembangkit berhingga serta menghubungkannya dengan kriteria finitas submedan.</p>
<h4>Poin bahasan</h4><p>• Induksi dari 2 generator ke m generator; • ekuivalensi: E/F sederhana ↔ banyaknya submedan tengah F dan E berhingga; • kegagalan pada perluasan tak-terpisahkan 𝔽_p(u^{1/p}, v^{1/p}).</p>
<h4>Definisi &amp; notasi</h4><p>Teorema Elemen Primitif (Steinitz): ekstensi berhingga E/F bersifat sederhana (E = F(γ)) jika dan hanya jika hanya terdapat berhingga banyaknya submedan K dengan F ⊆ K ⊆ E. Khususnya, setiap ekstensi berhingga dapat dipisahkan bersifat sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Basis m = 2 dibuktikan di Bab 3B–3C. (2) Langkah induksi: asumsikan F(α₁, …, α_{m−1}) = F(θ) untuk suatu θ; karena θ dan α_m dapat dipisahkan atas F, terapkan kasus 2 generator pada F(θ, α_m) = F(γ). (3) Untuk arah kiri-ke-kanan ekuivalensi submedan: jika E = F(γ), setiap submedan K berkorelasi dengan pembagi monik m_{γ,F}(x) di K[x] yang jumlahnya berhingga.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(√2, √3, √5) berderajat 8, gabungkan √2 dan √3 menjadi θ = √2 + √3, lalu gabungkan dengan √5 menjadi γ = √2 + √3 + √5 (8 konjugat ±√2 ± √3 ± √5 semuanya berbeda). Sebaliknya pada F = 𝔽_p(u, v) dan E = F(u^{1/p}, v^{1/p}) berderajat p² yang tak-terpisahkan, terdapat tak-hingga submedan F(u^{1/p} + c v^{1/p}) untuk c ∈ F sehingga E tidak sederhana. Latihan: Tunjukkan bahwa untuk sebarang f(t) ∈ 𝔽₂(u, v), kuadrat elemen u^{1/2} + f v^{1/2} selalu berada di F sehingga tak ada elemen berderajat 4 di E.</p>
<h4>Batas Cakupan</h4><p>Khusus perluasan berhingga.</p>
<h4>Keterkaitan</h4><p>Menuntaskan bentuk umum dari Bab 3A–3C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.4; Lang, Algebra Ed. 3 (2002), Bab V §4.</p>
<h4>Kesalahan umum</h4><p>Mengira semua ekstensi berhingga pasti sederhana.</p>
</details>
<details>
<summary><h3>E. Kasus medan dasar hingga</h3></summary>
<p><strong>Catatan:</strong> bukti dengan skalar buruk gagal bila |F| berhingga, tetapi grup perkalian E^× selalu siklik sehingga generator tunggal tetap ada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan setiap ekstensi berhingga atas medan hingga 𝔽_q bersifat sederhana memakai struktur siklik grup unit E^×.</p>
<h4>Poin bahasan</h4><p>• Mengapa argumen skalar buruk Bab 3A tidak langsung berlaku untuk |F| berhingga; • teorema grup unit berhingga dari medan selalu siklik; • E = 𝔽_q(ζ) untuk pembangkit ζ dari E^×.</p>
<h4>Definisi &amp; notasi</h4><p>Jika F = 𝔽_q dan [E : F] = n berhingga, maka |E| = q^n dan grup multiplikatif E^× = E \ {0} ialah subgrup berhingga dari grup multiplikatif medan berorde q^n − 1.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Di grup abelian berhingga E^×, ∀ pembagi d | (q^n − 1), persamaan x^d − 1 = 0 di medan E punya paling banyak d akar. (2) Menurut klasifikasi grup abelian berhingga, kondisi jumlah elemen berorde membagi d ≤ d memaksa E^× siklik: E^× = ⟨ζ⟩. (3) Karena setiap elemen tak-nol di E ialah pangkat ζ, maka E = F(ζ) sederhana.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk E = 𝔽₉ = 𝔽₃[x]/(x² + 1) atas F = 𝔽₃, |E^×| = 8. Elemen i (akar x² + 1) hanya berorde 4 karena i² = −1, i⁴ = 1, sehingga E^× ≠ ⟨i⟩; namun ζ = 1 + i memenuhi ζ² = 2i, ζ⁴ = 4i² = −1 ≠ 1, jadi ζ berorde 8 dan membangkitkan E^× serta 𝔽₉ = 𝔽₃(1 + i). Latihan: Verifikasi bahwa pada 𝔽₄ = 𝔽₂[x]/(x² + x + 1), akar α memenuhi α³ = 1 sehingga 𝔽₄^× siklik berorde 3 dan 𝔽₄ = 𝔽₂(α).</p>
<h4>Batas Cakupan</h4><p>Hanya membuktikan eksistensi elemen primitif pada medan hingga.</p>
<h4>Keterkaitan</h4><p>Menutup celah kasus |F| berhingga dari Bab 3A–3D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3–14.4; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §33 &amp; §51.</p>
<h4>Kesalahan umum</h4><p>Menganggap argumen skalar tak-hingga Bab 3A langsung berlaku pada 𝔽_q, atau mengira sembarang akar polinomial tak-tereduksi otomatis membangkitkan grup unit E^×.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Independensi linear karakter Dedekind</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan Teorema Dedekind tentang kebebasan linear homomorfisme multiplikatif (karakter) dari grup ke medan dan menarik batas atas |Aut(E/F)| ≤ [E:F]. Penggunaan utama pada Bab 5B; ekstensi ke karakter grup atas ℂ berhingga dibahas di teori representasi.</p>
<details>
<summary><h3>A. Karakter multiplikatif dan relasi ketergantungan linear</h3></summary>
<p><strong>Catatan:</strong> karakter adalah homomorfisme G → E^×, dan pembuktian Dedekind dimulai dengan mengandaikan relasi ketergantungan minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan karakter grup ke medan serta menyusun bentuk relasi ketergantungan linear terpendek sebagai langkah awal kontradiksi Dedekind.</p>
<h4>Poin bahasan</h4><p>• Definisi karakter χ : G → E^×; • ruang vektor fungsi E^G; • pemilihan relasi non-trivial berpanjang minimal m.</p>
<h4>Definisi &amp; notasi</h4><p>Diberikan grup (atau monoid) G dan medan E. Peta χ : G → E^× disebut karakter jika χ(ab) = χ(a)χ(b) ∀ a, b ∈ G (dan χ(1) = 1). Himpunan karakter berbeda χ₁, …, χ_n bebas linear atas E bila ∑_{i=1}^n c_i χ_i(g) = 0 ∀ g ∈ G memaksa c₁ = … = c_n = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Amati bahwa setiap F-pembenaman σ : K → E membentuk karakter saat dibatasi ke grup multiplikatif K^× → E^×. (2) Andaikan ada himpunan karakter saling berbeda yang bergantung linear atas E. (3) Pilih relasi non-trivial dengan jumlah suku tak-nol paling sedikit, yaitu ∑_{i=1}^m c_i χ_i(g) = 0 ∀ g ∈ G dengan c_i ≠ 0 dan m minimal. (4) Pastikan m ≥ 2 karena c₁ χ₁(1) = c₁ = 0 mustahil jika c₁ ≠ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada K = ℚ(√2) dengan E = ℚ(√2), dua automorfisme σ₁(a + b√2) = a + b√2 dan σ₂(a + b√2) = a − b√2 adalah karakter berbeda pada K^×. Jika c₁ σ₁(x) + c₂ σ₂(x) = 0 ∀ x ∈ K^×, evaluasi di x = 1 memberi c₁ + c₂ = 0 dan di x = √2 memberi (c₁ − c₂)√2 = 0, memaksa c₁ = c₂ = 0. Latihan: Tunjukkan bahwa fungsi konjugasi dan identitas pada ℂ^× bebas linear atas ℂ dengan menguji nilai di z = 1 dan z = i.</p>
<h4>Batas Cakupan</h4><p>Belum melakukan eliminasi suku (dibahas di Bab 4B–4C).</p>
<h4>Keterkaitan</h4><p>Memakai grup automorfisme Bab 1A sebagai motivasi karakter. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab VI §4.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa karakter harus bernilai tak-nol (χ : G → E^×), sehingga peta nol tak termasuk karakter.</p>
</details>
<details>
<summary><h3>B. Memisahkan dua karakter dengan elemen pengganggu</h3></summary>
<p><strong>Catatan:</strong> karena χ₁ ≠ χ_m, terdapat h ∈ G dengan χ₁(h) ≠ χ_m(h) untuk menggeser argumen relasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonstruksi persamaan kedua melalui substitusi g ↦ hg dan menskalakan dengan χ_m(h) untuk mengeliminasi suku ke-m.</p>
<h4>Poin bahasan</h4><p>• Pemilihan h ∈ G dengan χ₁(h) ≠ χ_m(h); • evaluasi relasi pada hg: ∑ c_i χ_i(h) χ_i(g) = 0; • penyusunan selisih berkoefisien nol pada suku terakhir.</p>
<h4>Definisi &amp; notasi</h4><p>Dari relasi minimal ∑_{i=1}^m c_i χ_i(g) = 0 (m ≥ 2, semua c_i ≠ 0), karena χ₁ dan χ_m berbeda sebagai fungsi pada G, terdapat minimal satu h ∈ G sehingga χ₁(h) ≠ χ_m(h).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Ganti variabel g dengan hg pada relasi asal: ∑_{i=1}^m c_i χ_i(hg) = 0 ∀ g ∈ G. (2) Gunakan sifat karakter χ_i(hg) = χ_i(h)χ_i(g), sehingga ∑_{i=1}^m (c_i χ_i(h)) χ_i(g) = 0. (3) Kalikan relasi asal dengan χ_m(h): ∑_{i=1}^m (c_i χ_m(h)) χ_i(g) = 0. (4) Kurangkan persamaan (2) dengan (3) untuk menghilangkan suku ke-m.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji trik penggeseran pada ℚ(√2)^× dengan σ₁ = id, σ₂(√2) = −√2. Dari c₁ σ₁(g) + c₂ σ₂(g) = 0, pilih pengganggu h = √2 di mana σ₁(h) = √2 ≠ −√2 = σ₂(h). Substitusi g ↦ √2 g memberi c₁√2 σ₁(g) − c₂√2 σ₂(g) = 0; kurangkan √2 kali persamaan awal memberi −2√2 c₂ σ₂(g) = 0 sehingga c₂ = 0. Latihan: Terapkan prosedur identik untuk tiga karakter pada ℚ(∛2) → ℂ dengan memilih h = ∛2.</p>
<h4>Batas Cakupan</h4><p>Baru mengeliminasi suku ke-m.</p>
<h4>Keterkaitan</h4><p>Mengikuti definisi relasi minimal Bab 4A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4><p>Memilih h dengan χ_i(h) = χ_m(h) ∀ i; jika itu terjadi, h tidak memisahkan kedua karakter tersebut.</p>
</details>
<details>
<summary><h3>C. Mengurangi panjang pendukung untuk mencapai kontradiksi</h3></summary>
<p><strong>Catatan:</strong> pengurangan memberi relasi lebih pendek dengan suku pertama tetap tak-nol, menyangkal minimalitas m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan pembuktian Lema Dedekind dengan memperlihatkan relasi hasil pengurangan punya paling banyak m − 1 suku namun tidak identik nol.</p>
<h4>Poin bahasan</h4><p>• Bentuk relasi sisa ∑_{i=1}^{m−1} c_i (χ_i(h) − χ_m(h)) χ_i(g) = 0; • bukti koefisien suku pertama c₁(χ₁(h) − χ_m(h)) ≠ 0; • kontradiksi terhadap minimalitas m.</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan selisih dari Bab 4B berbentuk ∑_{i=1}^{m−1} d_i χ_i(g) = 0 ∀ g ∈ G, di mana d_i = c_i (χ_i(h) − χ_m(h)) ∈ E.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Periksa suku ke-m sudah hilang karena d_m = c_m(χ_m(h) − χ_m(h)) = 0. (2) Periksa suku pertama: karena c₁ ≠ 0 dan χ₁(h) ≠ χ_m(h), maka d₁ = c₁(χ₁(h) − χ_m(h)) ≠ 0. (3) Jadi kita memperoleh relasi ketergantungan linear non-trivial yang hanya melibatkan paling banyak m − 1 karakter. (4) Kontradiksi dengan pemilihan m sebagai panjang minimal, sehingga setiap himpunan karakter berbeda pasti bebas linear atas E.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan pada ℚ(ζ₃)^× di mana ζ₃ = e^{2πi/3}, σ₁ = id dan σ₂(ζ₃) = ζ₃². Dari c₁ σ₁ + c₂ σ₂ = 0, pilih h = ζ₃. Maka d₁ = c₁(ζ₃ − ζ₃²) = c₁(i√3) ≠ 0 jika c₁ ≠ 0, memberi relasi panjang 1: d₁ σ₁(g) = 0, yang pada g = 1 memaksa d₁ = 0 sehingga c₁ = 0. Latihan: Buktikan bahwa tiga automorfisme berbeda pada ℚ(cos(2π/7)) bebas linear atas ℚ(cos(2π/7)).</p>
<h4>Batas Cakupan</h4><p>Hanya membuktikan independensi linear atas medan target E.</p>
<h4>Keterkaitan</h4><p>Menuntaskan bukti Lema Dedekind dari Bab 4A–4B. Sumber: Lang, Algebra Ed. 3 (2002), Bab VI §4; Judson, Abstract Algebra (2024), Bab 23 §23.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap koefisien d_i ∀ i ≠ m harus tak-nol.</p>
</details>
<details>
<summary><h3>D. Batas atas jumlah pembenaman dari independensi Dedekind</h3></summary>
<p><strong>Catatan:</strong> jika ada m melebihi n = [K:F] pembenaman K → E, sistem n persamaan linear berpeubah m punya solusi non-trivial, menyangkal Dedekind.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan ketaksamaan |Hom_F(K, E)| ≤ [K : F] dan alhasil |Aut(E/F)| ≤ [E : F] langsung dari Lema Dedekind.</p>
<h4>Poin bahasan</h4><p>• Basis {ω₁, …, ω_n} dari K atas F; • sistem homogen ∑_{i=1}^m c_i σ_i(ω_j) = 0; • perluasan dari basis ke seluruh K secara F-linear.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan [K : F] = n dengan F-basis {ω₁, …, ω_n} dan σ₁, …, σ_m : K → E ialah F-pembenaman berbeda. Pertimbangkan matriks M berukuran n × m dengan entri M_{j,i} = σ_i(ω_j) ∈ E.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Andaikan m melebihi n. Sistem linear homogen ∑_{i=1}^m σ_i(ω_j) X_i = 0 (j = 1, …, n) punya n persamaan dan m melebihi n peubah di E, sehingga punya solusi tak-nol (c₁, …, c_m) ∈ E^m. (2) Untuk sembarang x ∈ K, tulis x = ∑_{j=1}^n a_j ω_j (a_j ∈ F); maka ∑_i c_i σ_i(x) = ∑_j a_j (∑_i c_i σ_i(ω_j)) = 0. (3) Ini berarti ∑_{i=1}^m c_i σ_i|_{K^×} = 0, menyangkal kebebasan linear Dedekind (Bab 4C). (4) Maka m ≤ n = [K : F].</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk K = ℚ(√2, √3) dengan basis {1, √2, √3, √6} (n = 4) dan E = ℂ, matriks 4 × 4 dari 4 pembenaman (±√2, ±√3) adalah matriks Hadamard berdeterminan ±16 ≠ 0, sehingga tak mungkin ada 5 pembenaman berbeda. Latihan: Susun matriks 3 × 3 dari 3 pembenaman ℚ(∛2) → ℂ pada basis {1, ∛2, ∛4} dan hitung determinannya dan tunjukkan determinannya bernilai ±6(ω − ω²) = ±6i√3 ≠ 0.</p>
<h4>Batas Cakupan</h4><p>Hanya memberi batas atas m ≤ [K : F] tanpa memanfaatkan keterpisahan atau normalitas.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4C dan menghubungkan teknis langsung ke sistem n × (n+1) pada Bab 5B. Sumber: Artin, Algebra Ed. 2 (2011), Bab 16 §16.5; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memakai sifat a_j ∈ F sehingga σ_i(a_j) = a_j saat menarik a_j ke luar tanda penjumlahan.</p>
</details>
<details>
<summary><h3>E. Batas penggunaan teorema Dedekind</h3></summary>
<p><strong>Catatan:</strong> Lema Dedekind bersifat aljabar murni tanpa syarat karakteristik maupun finitas grup, tetapi tidak menjamin eksistensi pembenaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi syarat berlaku dan keterbatasan Lema Dedekind agar tidak disalahgunakan untuk menyimpulkan eksistensi automorfisme.</p>
<h4>Poin bahasan</h4><p>• Berlaku di semua karakteristik (termasuk char p positif); • berlaku untuk grup atau monoid tak-hingga; • tak dapat membuktikan kesamaan |Aut(E/F)| = [E:F].</p>
<h4>Definisi &amp; notasi</h4><p>Ketaksamaan dari Dedekind berbunyi |Aut(E/F)| ≤ [E : F] dan tetap sah meskipun E/F tak-terpisahkan atau tak-normal, bahkan ketika |Aut(E/F)| = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Cek syarat Lema Dedekind: hanya butuh χ_i : G → E^× saling berbeda dan kodomain E adalah medan. (2) Bandingkan: Dedekind memberi batas atas |Aut(E/F)| ≤ [E : F], sementara untuk batas sebaliknya [E : E^G] ≤ |G| kita memerlukan Teorema Artin (Bab 5). (3) Jangan gunakan Dedekind untuk menyimpulkan |Aut(E/F)| = [E : F] tanpa verifikasi normal + dapat dipisahkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk F = 𝔽₂(t) dan E = 𝔽₂(t^{1/2}), Dedekind menjamin |Aut(E/F)| ≤ 2, namun nilai aktualnya hanya |Aut(E/F)| = 1 karena x² − t hanya punya 1 akar di E. Pada ℚ(∛2)/ℚ, Dedekind memberi |Aut| ≤ 3, padahal nilai aktualnya 1. Latihan: Berikan contoh perluasan berderajat 4 atas ℚ dengan |Aut(E/ℚ)| = 1, 2, dan 4 untuk mengilustrasikan ruang di bawah batas Dedekind.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum masuk ke arah berlawanan (dari grup berhingga G menuju medan tetap E^G) pada Bab 5.</p>
<h4>Keterkaitan</h4><p>Menyimpulkan peran Bab 4A–4D dan membedakannya dari Teorema Artin di Bab 5. Sumber: Lang, Algebra Ed. 3 (2002), Bab VI §1 &amp; §4; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4><p>Mengira Lema Dedekind gagal pada karakteristik p positif.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Teorema Artin untuk grup automorfisme berhingga</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan Teorema Artin ([E : E^G] = |G|) untuk subgrup berhingga G ≤ Aut(E) beserta sifat normalitas dan keterpisahan E/E^G. Bukti tidak bergantung pada medan dasar F sebelumnya; perluasan menjadi kriteria Galois penuh dibahas pada Bab 6.</p>
<details>
<summary><h3>A. Elemen tetap membentuk submedan</h3></summary>
<p><strong>Catatan:</strong> himpunan E^G tertutup terhadap operasi aritmetika medan dan selalu memuat medan prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan formal bahwa untuk sembarang subgrup G ≤ Aut(E), himpunan tetap E^G adalah submedan E.</p>
<h4>Poin bahasan</h4><p>• Kriteria submedan: 0, 1 ∈ E^G, ketertutupan − dan ·, invers tak-nol; • keberadaan elemen tak-trivial via norma dan jejak; • ketergantungan pada aksi grup.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk G ≤ Aut(E), E^G = {x ∈ E : σ(x) = x ∀ σ ∈ G}. ∀ x ∈ E, jejak grup Tr_G(x) = ∑_{σ ∈ G} σ(x) dan norma grup N_G(x) = ∏_{σ ∈ G} σ(x) (jika |G|  kurang dari  ∞) otomatis berada di E^G.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Pastikan 0, 1 ∈ E^G karena σ(0) = 0 dan σ(1) = 1. (2) Jika x, y ∈ E^G dan σ ∈ G, hitung σ(x − y) = σ(x) − σ(y) = x − y dan σ(x y⁻¹) = σ(x) σ(y)⁻¹ = x y⁻¹ (y ≠ 0). (3) Untuk G berhingga, periksa τ(Tr_G(x)) = ∑_{σ ∈ G} (τ∘σ)(x) = Tr_G(x) karena perkalian kiri oleh τ mempermutasikan G.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(i) dan G = {id, σ} dengan σ(a + bi) = a − bi, untuk x = 3 + 4i diperoleh Tr_G(x) = (3 + 4i) + (3 − 4i) = 6 ∈ E^G = ℚ dan N_G(x) = (3 + 4i)(3 − 4i) = 25 ∈ ℚ. Latihan: Tunjukkan bahwa untuk E = ℚ(√2, √3) dan G = {id, σ} dengan σ(√2) = −√2, σ(√3) = −√3, elemen √6 ∈ E^G sehingga E^G = ℚ(√6).</p>
<h4>Batas Cakupan</h4><p>Sifat submedan E^G berlaku untuk G berhingga maupun tak-berhingga, sementara Tr_G dan N_G di sini khusus G berhingga.</p>
<h4>Keterkaitan</h4><p>Mengulang dan memperdalam konsep E^H dari Bab 1E sebagai fondasi langsung untuk pembuktian [E : E^G] ≤ |G| pada Bab 5B–5C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4><p>Mengira E^G hanya subgelanggang tanpa memeriksa ketertutupan terhadap invers perkalian x⁻¹.</p>
</details>
<details>
<summary><h3>B. Sistem homogen n kali (n + 1) atas elemen tetap</h3></summary>
<p><strong>Catatan:</strong> mengandaikan [E : E^G] melebihi n = |G| memberi n + 1 elemen bebas atas E^G, yang memunculkan solusi homogen tak-nol berukuran n × (n+1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun sistem persamaan linear berukuran n × (n + 1) untuk membuktikan [E : E^G] ≤ |G| dengan memilih solusi berpanjang minimal.</p>
<h4>Poin bahasan</h4><p>• Daftar elemen G = {σ₁ = id, σ₂, …, σ_n}; • sistem ∑_{j=1}^{n+1} σ_i(α_j) x_j = 0; • pemilihan solusi tak-nol dengan jumlah komponen tak-nol minimal r.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan G = {σ₁, …, σ_n} dengan σ₁ = id_E dan |G| = n. Andaikan [E : E^G] melebihi n, sehingga terdapat n + 1 elemen α₁, …, α_{n+1} ∈ E yang bebas linear atas E^G.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Bentuk sistem homogen ∑_{j=1}^{n+1} σ_i(α_j) x_j = 0 untuk i = 1, …, n dalam variabel x_j ∈ E. (2) Karena jumlah persamaan n kurang dari n + 1 jumlah variabel, terdapat solusi tak-nol di E^{n+1}. (3) Di antara semua solusi tak-nol, pilih solusi (c₁, …, c_{n+1}) dengan banyaknya entri tak-nol (sebut r) paling sedikit. (4) Susun ulang indeks sehingga c₁, …, c_r ≠ 0 dan c_{r+1} = … = c_{n+1} = 0; bagi seluruh vektor dengan c₁ sehingga c₁ = 1 ∈ E^G.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 2 (G = {id, σ} pada ℂ/ℝ), sistem untuk 3 elemen α₁, α₂, α₃ berukuran 2 × 3: α₁x₁ + α₂x₂ + α₃x₃ = 0 dan σ(α₁)x₁ + σ(α₂)x₂ + σ(α₃)x₃ = 0. Jika α₁ = 1, α₂ = i, α₃ = 2 + i, maka solusi tak-nol minimal ditemukan dengan r = 3 atau 2 (misal x₁ = −2, x₂ = −1, x₃ = 1 ∈ ℝ, menandakan 1, i, 2+i bergantung linear atas ℝ). Latihan: Tuliskan sistem 2 × 3 untuk G = {id, τ} pada ℚ(√2) dengan τ(√2) = −√2 dan α₁ = 1, α₂ = √2, α₃ = 3 − √2, lalu cari solusi minimalnya.</p>
<h4>Batas Cakupan</h4><p>Baru menata sistem dan normalisasi c₁ = 1.</p>
<h4>Keterkaitan</h4><p>Memakai E^G dari Bab 5A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Mengira koefisien solusi (c₁, …, c_r) otomatis berada di E^G sejak awal.</p>
</details>
<details>
<summary><h3>C. Membuktikan seluruh koefisien solusi berada di medan tetap</h3></summary>
<p><strong>Catatan:</strong> menerapkan τ ∈ G ke sistem dan mengurangkan dari solusi minimal memaksa τ(c_j) − c_j = 0 ∀ j.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan solusi minimal ter-normalisasi (1, c₂, …, c_r, 0, …, 0) memenuhi c_j ∈ E^G sehingga menyangkal kebebasan linear α_j atas E^G.</p>
<h4>Poin bahasan</h4><p>• Penerapan τ ∈ G pada ∑_{j=1}^r σ_i(α_j) c_j = 0; • permutasi baris sistem oleh τ ∘ σ_i; • pengurangan solusi memberi kontradiksi jika c_k ∉ E^G.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan solusi minimal (1, c₂, …, c_r, 0, …, 0) yang memenuhi ∑_{j=1}^r σ_i(α_j) c_j = 0 ∀ σ_i ∈ G, terapkan sembarang τ ∈ G.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) ∀ τ ∈ G dan setiap i, ∑_{j=1}^r (τ ∘ σ_i)(α_j) τ(c_j) = 0. (2) Karena perkalian kiri oleh τ mempermutasikan G, (1, τ(c₂), …, τ(c_r), 0, …, 0) juga ialah solusi sistem. (3) Kurangkan kedua solusi: (0, τ(c₂) − c₂, …, τ(c_r) − c_r, 0, …, 0) adalah solusi dengan entri pertama nol (berarti paling banyak r − 1 entri tak-nol). (4) Karena r minimal, solusi selisih wajib vektor nol, jadi τ(c_j) = c_j ∀ τ ∈ G ∀ j, artinya c_j ∈ E^G. Pada baris i = 1 (σ₁ = id), ∑_{j=1}^r c_j α_j = 0 melawan kebebasan linear α_j atas E^G.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada latihan Bab 5B dengan α₁ = 1, α₂ = √2, α₃ = 3 − √2 atas ℚ(√2), solusi dengan c₁ = 1 adalah (1, −1/3, −1/3) setelah dibagi −3: cek 1 − (1/3)√2 − (1/3)(3 − √2) = 0 dan τ(−1/3) = −1/3 ∈ ℚ. Jika ada solusi lain (1, c₂, c₃) dengan c₂ ∈ ℚ(√2) \ ℚ, maka selisih (0, τ(c₂) − c₂, τ(c₃) − c₃) menjadi solusi baru yang hanya punya ≤ 2 suku tak-nol. Latihan: Jelaskan mengapa baris σ₁ = id wajib muncul dalam sistem agar ∑ c_j α_j = 0 terbentuk.</p>
<h4>Batas Cakupan</h4><p>Hanya membuktikan batas [E : E^G] ≤ |G|.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan kontradiksi dari Bab 5B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi dengan c₁ untuk membuat c₁ = 1 dulu; tanpa c₁ = 1, entri pertama selisih τ(c₁) − c₁ belum tentu nol.</p>
</details>
<details>
<summary><h3>D. Ketaksamaan derajat dua arah menyimpulkan kesamaan</h3></summary>
<p><strong>Catatan:</strong> penggabungan [E : E^G] ≤ |G| (Artin) dan |G| ≤ |Aut(E/E^G)| ≤ [E : E^G] (Dedekind) memaksa keduanya sama persis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan Teorema Artin: [E : E^G] = |G| dan G = Aut(E/E^G) ∀ subgrup berhingga G ≤ Aut(E).</p>
<h4>Poin bahasan</h4><p>• Arah Artin: [E : E^G] ≤ |G|; • arah inklusi + Dedekind: |G| ≤ |Aut(E/E^G)| ≤ [E : E^G]; • penutupan ketaksamaan memberi [E : E^G] = |G| dan G = Aut(E/E^G).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk subgrup berhingga G ≤ Aut(E), jelas setiap σ ∈ G menambatkan E^G menurut definisi E^G, sehingga G ≤ Aut(E/E^G).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 5C diperoleh [E : E^G] ≤ |G|. (2) Karena G ⊆ Aut(E/E^G), maka |G| ≤ |Aut(E/E^G)|. (3) Dari Teorema Dedekind (Bab 4D) atas medan dasar F = E^G, berlaku |Aut(E/E^G)| ≤ [E : E^G]. (4) Rantai ketaksamaan |G| ≤ |Aut(E/E^G)| ≤ [E : E^G] ≤ |G| memaksa seluruh tanda menjadi sama: [E : E^G] = |G| dan Aut(E/E^G) = G.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(ζ₅) (berderajat 4 atas ℚ) dan subgrup G = ⟨σ⟩ dengan σ(ζ₅) = ζ₅⁴ = ζ₅⁻¹ berorde 2, Teorema Artin langsung menjamin [ℚ(ζ₅) : E^G] = 2 dan Aut(ℚ(ζ₅)/E^G) = G, tanpa perlu mencari E^G lebih dulu; secara konkret E^G = ℚ(ζ₅ + ζ₅⁻¹) = ℚ(√5). Latihan: Untuk E = ℚ(∛2, ω) dan subgrup G = ⟨τ⟩ dengan τ(∛2) = ∛2, τ(ω) = ω², hitung [E : E^G] dan identifikasi medan tetap E^G.</p>
<h4>Batas Cakupan</h4><p>Berlaku khusus untuk G berhingga.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 4D dan Bab 5C menjadi Teorema Artin penuh. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Mengira G bisa menjadi subgrup sejati dari Aut(E/E^G).</p>
</details>
<details>
<summary><h3>E. Grup penuh medan tetap dan contoh konstruksi bawah-ke-atas</h3></summary>
<p><strong>Catatan:</strong> dalam alur Galois, kita bisa membangun perluasan dari atas (E dan grup G) dulu lalu menemukan medan dasarnya E^G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kesamaan G = Aut(E/E^G) untuk menyimpulkan bahwa tak ada dua subgrup berhingga berbeda dari Aut(E) yang punya medan tetap sama.</p>
<h4>Poin bahasan</h4><p>• Injektivitas peta H ↦ E^H untuk subgrup berhingga H ≤ Aut(E); • konstruksi medan tetap polinomial simetri elementer atas E = F(x₁, …, x_n); • penentuan grup Galois dari atas ke bawah.</p>
<h4>Definisi &amp; notasi</h4><p>Jika H₁, H₂ ≤ Aut(E) keduanya berhingga dan E^{H₁} = E^{H₂}, maka menurut Bab 5D, H₁ = Aut(E/E^{H₁}) = Aut(E/E^{H₂}) = H₂.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan E dan pilih subgrup berhingga G ≤ Aut(E). (2) Gunakan hasil Bab 5D: Aut(E/E^G) = G. (3) Untuk membuktikan dua subgrup berhingga H₁, H₂ berbeda memberi medan tetap berbeda, cukup bandingkan E^{H₁} = E^{H₂} ⇒ H₁ = H₂. (4) Terapkan pada medan fungsi rasional F(t₁, …, t_n) dengan aksi permutasi S_n pada indeks.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil E = ℚ(t) dengan aksi G ≅ S₃ berorde 6 yang dibangkitkan oleh σ(t) = 1 − t dan τ(t) = 1/t. Menurut Bab 5D, Aut(ℚ(t)/E^G) = G dan [ℚ(t) : E^G] = 6. Medan tetapnya dibangkitkan oleh j-invarian rasional u = (t² − t + 1)³ / (t²(t − 1)²), sehingga E^G = ℚ(u). Latihan: Untuk E = ℝ(t) dan G = {id, σ} dengan σ(t) = −t, tentukan E^G dan verifikasi [ℝ(t) : E^G] = 2.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk subgrup berhingga Aut(E).</p>
<h4>Keterkaitan</h4><p>Mempersiapkan korespondensi bijektif pada Bab 7. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2 &amp; §14.6; Artin, Algebra Ed. 2 (2011), Bab 16 §16.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap grup Galois atas ℚ(u) tak bisa dikonstruksi dari medan fungsi rasional ℚ(t).</p>
</details>
<details>
<summary><h3>F. Normalitas dan keterpisahan otomatis dari orbit elemen</h3></summary>
<p><strong>Catatan:</strong> ∀ α ∈ E, polinomial berakar orbit G⋅α berkoefisien di E^G dan tak-berakar ganda, sehingga E/E^G selalu normal dan dapat dipisahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan perluasan E/E^G untuk grup berhingga G ≤ Aut(E) otomatis bersifat normal dan dapat dipisahkan.</p>
<h4>Poin bahasan</h4><p>• Orbit G⋅α = {α₁, …, α_k} beranggotakan elemen berbeda; • konstruksi polinomial f_α(x) = ∏_{i=1}^k (x − α_i) ∈ E^G[x]; • f_α(x) tak-tereduksi, dapat dipisahkan, dan terpecah di E.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk sembarang α ∈ E dan grup berhingga G ≤ Aut(E), misalkan {α₁, …, α_k} adalah himpunan elemen berbeda dalam orbit G⋅α = {σ(α) : σ ∈ G} dengan α₁ = α. Definisikan f_α(x) = ∏_{i=1}^k (x − α_i) ∈ E[x].</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Setiap τ ∈ G mempermutasikan himpunan {α₁, …, α_k}, sehingga τ(f_α(x)) = ∏_{i=1}^k (x − τ(α_i)) = f_α(x); jadi seluruh koefisien f_α(x) berada di E^G. (2) Karena α_i saling berbeda, f_α(x) tak berakar ganda sehingga dapat dipisahkan. (3) Semua faktor linear (x − α_i) berada di E[x], sehingga f_α(x) terpecah penuh di E (normalitas). (4) Setiap pembagi monik tak-konstan g(x) ∈ E^G[x] dari f_α(x) dengan g(α) = 0 wajib punya semua σ(α) sebagai akar, memaksa g = f_α (polinomial minimal).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(√2, √3) dengan G = ⟨σ⟩ berorde 2 di mana σ(√2) = −√2 dan σ(√3) = −√3, orbit α = √2 + √3 adalah {√2 + √3, −(√2 + √3)}. Maka f_α(x) = (x − (√2 + √3))(x + (√2 + √3)) = x² − (5 + 2√6) ∈ ℚ(√6)[x] = E^G[x], yang tak-tereduksi, berakar berbeda, dan terpecah penuh di E. Latihan: Ambil E = ℚ(ζ₃, ∛2) dan G = S₃; tuliskan f_α(x) untuk α = ∛2 dan α = ζ₃ + ∛2 secara prinsip (sebutkan derajatnya atas ℚ).</p>
<h4>Batas Cakupan</h4><p>Membuktikan sifat normal dan dapat dipisahkan hanya bagi E/E^G.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dan menjadi pilar utama pembuktian kesetaraan empat definisi ekstensi Galois di Bab 6A–6D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Mengalikan (x − σ(α)) atas seluruh σ ∈ G tanpa membuang duplikat.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Ekstensi Galois berhingga</h2></summary>
<p><strong>Catatan:</strong> Batas: merangkum empat karakterisasi ekuivalen ekstensi Galois berhingga: (1) normal + dapat dipisahkan, (2) |Aut(E/F)| = [E:F], (3) E^{Aut(E/F)} = F, dan (4) medan pemecah polinomial dapat dipisahkan. Perluasan Galois tak-berhingga dan topologi Krull berada di luar cakupan buku ini.</p>
<details>
<summary><h3>A. Definisi melalui dua syarat normal dan dapat dipisahkan</h3></summary>
<p><strong>Catatan:</strong> ekstensi berhingga E/F disebut Galois bila setiap polinomial minimal di F[x] yang punya satu akar di E langsung terpecah linear berakar berbeda di E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan ekstensi Galois berhingga melalui gabungan sifat normal dan dapat dipisahkan serta mengujinya pada berbagai contoh perluasan.</p>
<h4>Poin bahasan</h4><p>• Syarat normal: setiap polinomial tak-tereduksi F[x] berakar di E terpecah penuh di E; • syarat dapat dipisahkan: tak berakar ganda; • notasi Gal(E/F) untuk Aut(E/F) saat E/F Galois.</p>
<h4>Definisi &amp; notasi</h4><p>Perluasan berhingga E/F disebut ekstensi Galois jika E/F normal dan dapat dipisahkan atas F. Di sini, grup automorfisme Aut(E/F) dinamakan grup Galois E atas F dan ditulis Gal(E/F).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Periksa keterpisahan: ∀ α ∈ E, polinomial minimal m_{α,F}(x) tak punya akar ganda (selalu terpenuhi bila char(F) = 0 atau F berhingga). (2) Periksa normalitas: setiap m_{α,F}(x) terpecah menjadi faktor linear di E[x]. (3) Jika kedua syarat dipenuhi, nyatakan E/F Galois dan tuliskan Gal(E/F) = Aut(E/F).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: ℚ(√2, √3)/ℚ adalah Galois karena char(ℚ) = 0 (dapat dipisahkan) dan ialah medan pemecah (x² − 2)(x² − 3) (normal). Sebaliknya ℚ(∛2)/ℚ dapat dipisahkan tetapi tak-normal (akar ω∛2 ∉ ℚ(∛2)), dan 𝔽₂(t^{1/2})/𝔽₂(t) normal (x² − t = (x − t^{1/2})²) tetapi tak-terpisahkan, sehingga keduanya bukan Galois. Latihan: Periksa apakah ℚ(i, ⁴√2)/ℚ ialah ekstensi Galois dan buktikan jawabanmu.</p>
<h4>Batas Cakupan</h4><p>Khusus ekstensi berhingga [E : F] berhingga.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 20 Bab 12 dan Bab 17 (normalitas &amp; keterpisahan) menuju definisi resmi ekstensi Galois. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1; Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4><p>Menganggap normal saja (atau dapat dipisahkan saja) sudah cukup untuk menjadi Galois, padahal kedua syarat saling independen.</p>
</details>
<details>
<summary><h3>B. Jumlah automorfisme mencapai batas maksimal derajat</h3></summary>
<p><strong>Catatan:</strong> normal + dapat dipisahkan memaksa seluruh [E : F] pembenaman E → K̄ memetakan E ke dirinya sendiri, sehingga |Aut(E/F)| = [E : F].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan implikasi dari E/F normal dan dapat dipisahkan menuju kesamaan |Aut(E/F)| = [E : F].</p>
<h4>Poin bahasan</h4><p>• [E : F] = |Ext(id_F; E, K̄)| karena dapat dipisahkan (Bab 2C); • σ(E) = E ∀ pembenaman karena normal (Bab 2E); • kesimpulan |Aut(E/F)| = [E : F].</p>
<h4>Definisi &amp; notasi</h4><p>Jika E/F berhingga, normal, dan dapat dipisahkan, pilih medan tertutup aljabar K̄ yang memuat E. Setiap σ ∈ Ext(id_F; E, K̄) ialah F-pembenaman E → K̄.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Karena E/F dapat dipisahkan dan berhingga, Bab 2C memberi |Ext(id_F; E, K̄)| = [E : F]. (2) Ambil sembarang α ∈ E dan σ ∈ Ext(id_F; E, K̄); karena σ(α) juga akar m_{α,F}(x) dan E normal atas F, semua akar m_{α,F} berada di E, sehingga σ(α) ∈ E. (3) Maka σ(E) ⊆ E, dan karena [σ(E):F] = [E:F] berhingga, σ(E) = E sehingga σ ∈ Aut(E/F). (4) Alhasil |Aut(E/F)| = [E : F].</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk E = ℚ(√2, i) atas F = ℚ, [E : ℚ] = 4, normal (medan pemecah (x² − 2)(x² + 1)), dan dapat dipisahkan. Semua 4 pembenaman ke ℂ mengirim √2 ↦ ±√2 ∈ E dan i ↦ ±i ∈ E, jadi |Gal(E/ℚ)| = 4 = [E : ℚ]. Latihan: Untuk E = ℚ(ζ₈), verifikasi bahwa [E : ℚ] = φ(8) = 4 dan keempat pembenaman ζ₈ ↦ ζ₈^k (k = 1, 3, 5, 7) berada di Aut(E/ℚ).</p>
<h4>Batas Cakupan</h4><p>Membuktikan satu arah implikasi (normal + dapat dipisahkan ⇒ |Aut(E/F)| = [E:F]).</p>
<h4>Keterkaitan</h4><p>Memakai Bab 2C, Bab 2E, dan Bab 6A. Sumber: Artin, Algebra Ed. 2 (2011), Bab 16 §16.6; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4><p>Mengira |Aut(E/F)| bisa lebih kecil dari [E:F] pada medan pemecah atas medan berkarakteristik 0.</p>
</details>
<details>
<summary><h3>C. Medan tetap grup automorfisme tepat sama dengan medan dasar</h3></summary>
<p><strong>Catatan:</strong> jika |Aut(E/F)| = [E : F], Teorema Artin memaksa [E : E^{Aut(E/F)}] = [E : F], sehingga E^{Aut(E/F)} = F.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan implikasi |Aut(E/F)| = [E : F] ⇒ E^{Aut(E/F)} = F dengan memanfaatkan Teorema Artin.</p>
<h4>Poin bahasan</h4><p>• Inklusi F ⊆ E^G untuk G = Aut(E/F); • penerapan Teorema Artin [E : E^G] = |G|; • derajat [E^G : F] = 1 memaksa E^G = F.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan G = Aut(E/F) dan |G| = [E : F] berhingga. Karena setiap σ ∈ G menambatkan F, berlaku menara F ⊆ E^G ⊆ E.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Terapkan hukum menara derajat: [E : F] = [E : E^G] ⋅ [E^G : F]. (2) Menurut Teorema Artin (Bab 5D) untuk grup berhingga G ≤ Aut(E), diperoleh [E : E^G] = |G|. (3) Substitusi |G| = [E : F] memberi [E : F] = [E : F] ⋅ [E^G : F], sehingga [E^G : F] = 1. (4) Jadi E^{Aut(E/F)} = F.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk E = ℚ(√2, √3) dan G = Gal(E/ℚ) berorde 4, elemen umum x = a + b√2 + c√3 + d√6 ∈ E^G harus invariant di bawah σ(√2) = −√2 (memaksa b = d = 0) dan τ(√3) = −√3 (memaksa c = 0), tersisa x = a ∈ ℚ sehingga E^G = ℚ. Latihan: Tunjukkan langsung bahwa pada E = ℚ(ζ₃, ∛2), elemen yang tetap di bawah seluruh 6 automorfisme S₃ hanyalah anggota ℚ.</p>
<h4>Batas Cakupan</h4><p>Memerlukan kondisi awal |Aut(E/F)| = [E : F].</p>
<h4>Keterkaitan</h4><p>Memakai Teorema Artin Bab 5D dan hasil Bab 6B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Mengira F ⊆ E^{Aut(E/F)} selalu berarti sama dengan F.</p>
</details>
<details>
<summary><h3>D. Konvers dari medan tetap menuju normalitas dan keterpisahan</h3></summary>
<p><strong>Catatan:</strong> jika E^{Aut(E/F)} = F dan [E : F] berhingga, maka Bab 5F menjamin E/F normal dan dapat dipisahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup lingkaran ekuivalensi dengan membuktikan E^{Aut(E/F)} = F (untuk [E:F] berhingga) mengimplikasikan E/F normal dan dapat dipisahkan.</p>
<h4>Poin bahasan</h4><p>• Keterbatasan |Aut(E/F)| ≤ [E:F] berhingga dari Dedekind; • substitusi F = E^G ke Teorema Artin dan Bab 5F; • kesimpulan E/F Galois.</p>
<h4>Definisi &amp; notasi</h4><p>Diketahui [E : F] berhingga dan E^G = F dengan G = Aut(E/F). Dari Dedekind (Bab 4D), |G| ≤ [E : F] berhingga, sehingga G adalah subgrup berhingga dari Aut(E).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Karena G berhingga, terapkan Bab 5F pada E/E^G: perluasan E/E^G bersifat normal dan dapat dipisahkan. (2) Substitusikan asumsi E^G = F ke hasil tersebut. (3) Langsung diperoleh E/F normal dan dapat dipisahkan (yaitu Galois), serta |G| = [E : F] menurut Bab 5D.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui G = {id, σ, σ²} ≤ Aut(𝔽₈/𝔽₂) dengan σ(x) = x² adalah automorfisme Frobenius dan 𝔽₈^{⟨σ⟩} = {x ∈ 𝔽₈ : x² = x} = 𝔽₂. Tanpa mengecek polinomial minimal secara terpisah, Bab 6D langsung menjamin 𝔽₈/𝔽₂ normal, dapat dipisahkan, dan Galois dengan |Gal(𝔽₈/𝔽₂)| = 3. Latihan: Terapkan Bab 6D pada E = ℂ, F = ℝ, dan G = {id, konjugasi} dengan memeriksa ℂ^G = ℝ.</p>
<h4>Batas Cakupan</h4><p>Syarat [E : F] berhingga sangat penting.</p>
<h4>Keterkaitan</h4><p>Melengkapi rantai Bab 6A → 6B → 6C → 6D sehingga seluruh karakterisasi berhingga ekuivalen. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.6.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa G = Aut(E/F) berhingga (dijamin oleh Dedekind hanya karena [E : F] berhingga) sebelum memakai Bab 5F.</p>
</details>
<details>
<summary><h3>E. Kesetaraan dengan medan pemecah polinomial dapat dipisahkan</h3></summary>
<p><strong>Catatan:</strong> ekstensi berhingga E/F adalah Galois jika dan hanya jika E ialah medan pemecah suatu polinomial dapat dipisahkan f(x) ∈ F[x].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan ekuivalensi antara ekstensi Galois berhingga E/F dengan medan pemecah suatu polinomial dapat dipisahkan atas F.</p>
<h4>Poin bahasan</h4><p>• Arah (⇒): ambil elemen primitif γ (atau generator) dan susun m_{γ,F}(x) atau hasil kali polinomial minimal; • arah (⇐): medan pemecah f(x) otomatis normal (Buku 20) dan jika f(x) dapat dipisahkan, setiap elemen di E dapat dipisahkan; • catatan: faktor f(x) tak perlu tak-tereduksi.</p>
<h4>Definisi &amp; notasi</h4><p>Suatu perluasan E/F adalah medan pemecah f(x) ∈ F[x] jika f(x) terpecah linear di E[x] dan E dibangkitkan atas F oleh semua akar f(x). Polinomial f(x) dikatakan dapat dipisahkan jika faktor tak-tereduksinya tak berakar ganda (terutama jika FPB(f, f') = 1).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Arah (⇒): jika E/F Galois berhingga, menurut Bab 3D–3E terdapat elemen primitif γ sehingga E = F(γ). Karena E normal atas F, m_{γ,F}(x) terpecah penuh di E, dan E memuat akar γ sehingga E = medan pemecah m_{γ,F}(x) yang dapat dipisahkan. (2) Arah (⇐): jika E medan pemecah polinomial dapat dipisahkan f(x), maka E normal atas F (Buku 20) dan dibangkitkan oleh akar dapat dipisahkan, sehingga setiap elemen E dapat dipisahkan atas F; jadi E/F Galois.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: E = ℚ(√2, √3) adalah medan pemecah f(x) = (x² − 2)(x² − 3) ∈ ℚ[x] yang tereduksi tetapi tak punya akar ganda (FPB(f, f') = 1), sehingga E/ℚ Galois; sementara elemen primitif γ = √2 + √3 punya polinomial minimal m_γ(x) = x⁴ − 10x² + 1 yang juga punya medan pemecah E. Latihan: Tunjukkan bahwa x⁴ + 4 = (x² − 2x + 2)(x² + 2x + 2) punya medan pemecah ℚ(i) berderajat 2 (bukan 4) atas ℚ dan berstatus Galois.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas medan pemecah himpunan tak-berhingga polinomial.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dengan jembatan menuju Teorema Fundamental Teori Galois di Bab 7 dan medan pemecah kubik di Bab 11. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.1–14.2; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §50 &amp; §53.</p>
<h4>Kesalahan umum</h4><p>Mengira polinomial f(x) harus tak-tereduksi agar medan pemecahnya menjadi Galois.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Korespondensi submedan dan subgrup</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan bijeksi pembalik inklusi antara submedan tengah F ⊆ K ⊆ E dan subgrup H ≤ Gal(E/F) pada ekstensi Galois berhingga E/F. Perhitungan derajat serta indeksnya dilanjutkan pada Bab 8; submedan normal dan grup hasil bagi dibahas pada Bab 9.</p>
<details>
<summary><h3>A. Peta dari submedan menuju subgrup</h3></summary>
<p><strong>Catatan:</strong> ∀ submedan tengah F ⊆ K ⊆ E, perluasan E/K otomatis Galois dengan grup Gal(E/K) ≤ Gal(E/F).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan peta Φ(K) = Gal(E/K) dari kisi submedan tengah F dan E ke kisi subgrup Gal(E/F) dan membuktikan sifat Galois E/K.</p>
<h4>Poin bahasan</h4><p>• Definisi Φ(K) = Aut(E/K) ≤ Gal(E/F); • bukti E/K tetap normal dan dapat dipisahkan; • sifat [E : K] = |Φ(K)|.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan E/F Galois berhingga dengan G = Gal(E/F), dan ℱ adalah himpunan submedan tengah F ⊆ K ⊆ E serta 𝒢 adalah himpunan subgrup H ≤ G. Peta Φ : ℱ → 𝒢 didefinisikan oleh Φ(K) = Gal(E/K) = {σ ∈ G : σ(k) = k ∀ k ∈ K}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Verifikasi Φ(K) subgrup G karena F ⊆ K memaksa setiap K-automorfisme juga F-automorfisme. (2) Karena E medan pemecah polinomial dapat dipisahkan f(x) ∈ F[x], f(x) tetap berkoefisien di K[x] dan dapat dipisahkan atas K, sehingga E/K juga medan pemecah f(x) atas K. (3) Menurut Bab 6E, E/K otomatis Galois sehingga |Φ(K)| = [E : K] dan E^{Φ(K)} = K.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(√2, √3) atas F = ℚ dengan G = {id, σ, τ, στ} (σ(√2)=−√2, τ(√3)=−√3), untuk K = ℚ(√2), polinomial f(x) = (x² − 2)(x² − 3) tetap dapat dipisahkan atas K dan terpecah di E; jadi E/K Galois dengan Φ(K) = {id, τ} berorde 2 = [E : K]. Latihan: Untuk E = ℚ(∛2, ω) dan K = ℚ(ω), tuliskan elemen subgrup Φ(K) ≤ S₃ dan verifikasi ordenya 3.</p>
<h4>Batas Cakupan</h4><p>Hanya mendefinisikan peta Φ dan sifat E/K.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 6E untuk sifat medan pemecah atas K. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Judson, Abstract Algebra (2024), Bab 23 §23.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap K/F otomatis normal hanya karena E/K otomatis Galois.</p>
</details>
<details>
<summary><h3>B. Peta dari subgrup menuju submedan tetap</h3></summary>
<p><strong>Catatan:</strong> setiap subgrup H ≤ Gal(E/F) memberi submedan tengah F ⊆ E^H ⊆ E dengan [E : E^H] = |H|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan peta Ψ(H) = E^H dari kisi subgrup G ke kisi submedan tengah F dan E beserta sifat keterbatasannya.</p>
<h4>Poin bahasan</h4><p>• Definisi Ψ(H) = E^H; • bukti F ⊆ E^H ⊆ E; • penerapan Teorema Artin memberi [E : E^H] = |H|.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk G = Gal(E/F) berhingga, peta Ψ : 𝒢 → ℱ didefinisikan oleh Ψ(H) = E^H = {x ∈ E : σ(x) = x ∀ σ ∈ H}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Karena setiap σ ∈ H ⊆ Gal(E/F) menambatkan semua elemen F, berlaku F ⊆ E^H. (2) Jelas E^H ⊆ E dan ialah submedan (Bab 5A), sehingga Ψ(H) ∈ ℱ terdefinisi baik. (3) Karena H berhingga, Teorema Artin (Bab 5D) menjamin [E : Ψ(H)] = |H|.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(ζ₅) atas F = ℚ dengan G ≅ (ℤ/5ℤ)^× = ⟨σ⟩ (σ(ζ₅) = ζ₅²) berorde 4, ambil H = ⟨σ²⟩ = {id, σ²} di mana σ²(ζ₅) = ζ₅⁴ = ζ₅⁻¹. Maka Ψ(H) = E^H memuat ζ₅ + ζ₅⁻¹ = 2 cos(2π/5) = (−1 + √5)/2, sehingga Ψ(H) = ℚ(√5) dengan [E : Ψ(H)] = 2 = |H|. Latihan: Pada E = ℚ(⁴√2, i) berderajat 8 atas ℚ, jika H = ⟨σ⟩ dengan σ(⁴√2) = i⁴√2, σ(i) = i berorde 4, tentukan Ψ(H) dengan memeriksa elemen tetapnya.</p>
<h4>Batas Cakupan</h4><p>Hanya mendefinisikan Ψ dan derajat atasnya.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 5A dan Bab 5D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4><p>Mengira E^H = E^{⟨h⟩} mudah ditebak tanpa mengecek apakah kombinasi hasil kali atau jumlah akar (seperti ζ₅ + ζ₅⁻¹) ikut tetap.</p>
</details>
<details>
<summary><h3>C. Komposisi dari subgrup kembali ke subgrup asal</h3></summary>
<p><strong>Catatan:</strong> Φ(Ψ(H)) = Aut(E/E^H) = H tepat menurut Teorema Artin karena H berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan identitas komposisi (Φ ∘ Ψ)(H) = H ∀ subgrup H ≤ Gal(E/F).</p>
<h4>Poin bahasan</h4><p>• Evaluasi Φ(Ψ(H)) = Gal(E/E^H); • penerapan langsung Teorema Artin (Bab 5D); • bukti inklusi H ⊆ Gal(E/E^H) dan kesamaan orde.</p>
<h4>Definisi &amp; notasi</h4><p>Komposisi Φ ∘ Ψ : 𝒢 → 𝒢 mengirim H ≤ G ke Φ(Ψ(H)) = Gal(E/E^H) = Aut(E/E^H).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Menurut definisi E^H, setiap σ ∈ H menambatkan E^H, sehingga H ⊆ Aut(E/E^H) = Φ(Ψ(H)). (2) Karena H berhingga, Teorema Artin (Bab 5D) menyatakan Aut(E/E^H) = H (dengan orde [E : E^H] = |H|). (3) Jadi (Φ ∘ Ψ)(H) = H ∀ H ≤ G.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(√2, √3), ambil H = {id, στ} di mana στ(√2) = −√2 dan στ(√3) = −√3. Maka Ψ(H) = ℚ(√6). Jika γ ∈ Gal(E/ℚ(√6)), maka γ(√6) = √6 sehingga γ(√2)γ(√3) = √2√3; alhasil tanda γ(√2) dan γ(√3) harus sama, memaksa γ ∈ {id, στ} = H. Latihan: Tunjukkan bahwa untuk H = {id, (1 2)} ≤ S₃ pada E = ℚ(∛2, ω), Ψ(H) = ℚ(∛2) dan Gal(E/ℚ(∛2)) = H.</p>
<h4>Batas Cakupan</h4><p>Bergantung pada finitas H (dijamin karena [E : F] berhingga).</p>
<h4>Keterkaitan</h4><p>Memakai Bab 5D dan definisi Bab 7A–7B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Mengira bukti Φ(Ψ(H)) = H masih memerlukan normalitas H.</p>
</details>
<details>
<summary><h3>D. Komposisi dari submedan kembali ke submedan asal</h3></summary>
<p><strong>Catatan:</strong> Ψ(Φ(K)) = E^{Gal(E/K)} = K karena E/K selalu Galois.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan identitas komposisi (Ψ ∘ Φ)(K) = K ∀ submedan tengah F ⊆ K ⊆ E.</p>
<h4>Poin bahasan</h4><p>• Evaluasi Ψ(Φ(K)) = E^{Gal(E/K)}; • penerapan fakta E/K Galois (Bab 7A) dan karakterisasi Bab 6C; • kesimpulan Φ dan Ψ saling invers.</p>
<h4>Definisi &amp; notasi</h4><p>Komposisi Ψ ∘ Φ : ℱ → ℱ memetakan K ∈ ℱ ke Ψ(Φ(K)) = E^{Gal(E/K)}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Menurut Bab 7A, karena E/F Galois berhingga, perluasan E/K juga ialah ekstensi Galois berhingga dengan grup Gal(E/K) = Φ(K). (2) Menurut karakterisasi ketiga ekstensi Galois (Bab 6C), medan tetap dari grup Galois penuh selalu tepat sama dengan medan dasarnya: E^{Gal(E/K)} = K. (3) Jadi (Ψ ∘ Φ)(K) = K ∀ K ∈ ℱ. (4) Bersama Bab 7C, Φ dan Ψ saling invers sehingga keduanya bijektif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(∛2, ω) atas ℚ, ambil K = ℚ(ω∛2). Maka Φ(K) = {id, τ} di mana τ menukar ∛2 ↔ ω²∛2 dan menjaga ω∛2. Medan tetap E^{Φ(K)} berderajat 6/2 = 3 atas ℚ; karena K ⊆ E^{Φ(K)} dan [K : ℚ] = 3, maka E^{Φ(K)} = K = ℚ(ω∛2). Latihan: Verifikasi Ψ(Φ(K)) = K untuk K = ℚ(√2 + √3) di E = ℚ(√2, √3).</p>
<h4>Batas Cakupan</h4><p>Khusus untuk ekstensi Galois berhingga.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 6C, Bab 7A, dan Bab 7C. Sumber: Artin, Algebra Ed. 2 (2011), Bab 16 §16.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4><p>Mengira Ψ(Φ(K)) = K hanya berlaku jika K normal atas F.</p>
</details>
<details>
<summary><h3>E. Sifat pembalik inklusi pada kisi submedan dan subgrup</h3></summary>
<p><strong>Catatan:</strong> makin besar submedan K₁ ⊆ K₂, makin sedikit automorfisme yang menambatkan semuanya, sehingga Gal(E/K₂) ≤ Gal(E/K₁).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan korespondensi Galois Φ dan Ψ membalik urutan inklusi sehingga membentuk anti-isomorfisme kisi.</p>
<h4>Poin bahasan</h4><p>• K₁ ⊆ K₂ ⇔ Φ(K₂) ≤ Φ(K₁); • H₁ ≤ H₂ ⇔ Ψ(H₂) ⊆ Ψ(H₁); • pemetaan elemen terkecil F ↔ G dan terbesar E ↔ {id}.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk K₁, K₂ ∈ ℱ dan H₁, H₂ ∈ 𝒢, sifat pembalik inklusi (antitonik) menyatakan K₁ ⊆ K₂ ⇔ Φ(K₂) ≤ Φ(K₁) dan H₁ ≤ H₂ ⇔ Ψ(H₂) ⊆ Ψ(H₁).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Jika K₁ ⊆ K₂ dan σ ∈ Φ(K₂) = Gal(E/K₂), maka σ menambatkan K₂, terutama setiap elemen K₁, jadi σ ∈ Φ(K₁). (2) Sebaliknya jika H₁ ≤ H₂ dan x ∈ Ψ(H₂) = E^{H₂}, maka x tetap di bawah semua anggota H₂, terutama anggota H₁, jadi x ∈ Ψ(H₁). (3) Gabungkan dengan bijeksi Bab 7C–7D untuk menyimpulkan ekuivalensi dua arah (anti-isomorfisme kisi).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dalam diagram kisi ℚ(√2, √3)/ℚ, ℚ ⊂ ℚ(√2) ⊂ ℚ(√2, √3) berpasangan terbalik dengan G = V₄  lebih dari  {id, τ}  lebih dari  {id}; medan dasar ℚ berpasangan dengan seluruh grup G, sementara medan puncak E berpasangan dengan subgrup trivial {id}. Latihan: Gambarlah korespondensi pembalikan inklusi untuk rantai submedan ℚ ⊂ ℚ(i) ⊂ ℚ(i, ⁴√2) dan ℚ ⊂ ℚ(√2) ⊂ ℚ(⁴√2) ⊂ ℚ(i, ⁴√2) terhadap subgrup D₄.</p>
<h4>Batas Cakupan</h4><p>Hanya membuktikan pembalikan urutan inklusi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dengan melengkapi Teorema Fundamental Korespondensi Galois bagian kisi. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Judson, Abstract Algebra (2024), Bab 23 §23.2.</p>
<h4>Kesalahan umum</h4><p>Menggambar diagram kisi dengan arah inklusi yang sama antara submedan dan subgrup.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Derajat perluasan dan indeks subgrup</h2></summary>
<p><strong>Catatan:</strong> Batas: menerjemahkan derajat perluasan [E:K] dan [K:F] menjadi orde dan indeks subgrup [G:H], serta menerjemahkan gabungan medan (compositum) dan irisan medan ke irisan dan subgrup pembangkit di Gal(E/F). Pembahasan khusus subgrup normal dan grup hasil bagi dilakukan di Bab 9.</p>
<details>
<summary><h3>A. Derajat atas submedan tengah sama dengan orde subgrup</h3></summary>
<p><strong>Catatan:</strong> [E : K] = |Gal(E/K)| ∀ submedan tengah F ⊆ K ⊆ E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan secara kuantitatif derajat ekstensi atas [E : K] dengan orde subgrup penambat H = Φ(K).</p>
<h4>Poin bahasan</h4><p>• Identitas [E : K] = |H| dan [E : E^H] = |H|; • penggunaan menara derajat; • penghitungan cepat derajat tanpa mencari basis eksplisit.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan K ↔ H = Gal(E/K) dan K = E^H pada ekstensi Galois berhingga E/F, ukuran blok atas memenuhi [E : K] = |H|.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Ambil submedan K dengan F ⊆ K ⊆ E. (2) Karena E/K Galois (Bab 7A), maka [E : K] = |Gal(E/K)| = |H|. (3) Sebaliknya jika diketahui H ≤ G dengan orde |H|, langsung diperoleh [E : E^H] = |H| tanpa perlu membentuk basis E atas E^H.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(ζ₇) atas F = ℚ, G = Gal(E/ℚ) ≅ ℤ/6ℤ punya subgrup tunggal H berorde 3 (yaitu ⟨σ²⟩ dengan σ(ζ₇) = ζ₇³). Maka tanpa mencari ekspresi eksplisit E^H, kita tahu [ℚ(ζ₇) : E^H] = |H| = 3 dan [E^H : ℚ] = 6/3 = 2 (yaitu ℚ(√−7)). Latihan: Pada E = ℚ(∛2, ω) dengan G = S₃, hitung [E : E^H] untuk subgrup H berorde 2 dan subgrup H berorde 3.</p>
<h4>Batas Cakupan</h4><p>Khusus ruas atas [E : K]; ruas bawah [K : F] = [G : H] dibahas pada Bab 8B.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 7A–7B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4><p>Tertukar antara orde subgrup |H| (yang sama dengan derajat bagian atas [E : K]) dengan indeks [G : H] (yang sama dengan derajat bagian bawah [K : F]).</p>
</details>
<details>
<summary><h3>B. Derajat submedan tengah atas dasar sama dengan indeks subgrup</h3></summary>
<p><strong>Catatan:</strong> [K : F] = [G : H] diperoleh dari pembagian [E : F] = [E : K][K : F] dengan |G| = |H|[G : H].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan kesamaan [K : F] = [Gal(E/F) : Gal(E/K)] dan menggunakannya untuk menghitung derajat submedan antara.</p>
<h4>Poin bahasan</h4><p>• Hukum menara derajat [E : F] = [E : K][K : F]; • Teorema Lagrange |G| = |H|[G : H]; • kesimpulan [K : F] = [G : H].</p>
<h4>Definisi &amp; notasi</h4><p>Untuk K ↔ H ≤ G pada E/F Galois berhingga, berlaku |G| = [E : F] dan |H| = [E : K]. Indeks subgrup H dalam G ditulis [G : H] = |G| / |H|.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Tuliskan hukum menara derajat: [E : F] = [E : K] ⋅ [K : F]. (2) Tuliskan Teorema Lagrange: |G| = |H| ⋅ [G : H]. (3) Substitusikan [E : F] = |G| dan [E : K] = |H| dari Bab 8A. (4) Bagi kedua ruas dengan |H| ≠ 0 untuk mendapatkan [K : F] = [G : H].</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(i, ⁴√2) atas ℚ dengan G ≅ D₄ berorde 8, terdapat 5 subgrup berorde 2, yang menurut rumus ini tiap memberi 5 submedan berderajat [8 : 2] = 4 atas ℚ (di antaranya ℚ(⁴√2) dan ℚ(i⁴√2)), serta 3 subgrup berorde 4 yang memberi 3 submedan kuadratik (ℚ(i), ℚ(√2), ℚ(i√2)). Latihan: Untuk G = A₄ (berorde 12), karena A₄ tak punya subgrup berorde 6, buktikan bahwa tak ada submedan berderajat 2 di ekstensi Galois ber-grup A₄.</p>
<h4>Batas Cakupan</h4><p>Hanya menyatakan kesamaan indeks [K : F] = [G : H] sebagai bilangan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 8A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4><p>Memakai ketiadaan subgrup berorde d untuk menyangkal eksistensi submedan berderajat d (yang benar adalah cek ketiadaan subgrup berindeks d).</p>
</details>
<details>
<summary><h3>C. Dua ekstrem korespondensi: medan dasar dan medan puncak</h3></summary>
<p><strong>Catatan:</strong> pengecekan titik batas K = F ↔ H = G dan K = E ↔ H = {id} menjadi uji kewajaran cepat di setiap perhitungan kisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi sifat dua ekstrem kisi korespondensi Galois serta perannya dalam mendeteksi kesalahan hitung orde atau derajat.</p>
<h4>Poin bahasan</h4><p>• Ekstrem bawah K = F ↔ H = G: [F:F] = [G:G] = 1 dan [E:F] = |G|; • ekstrem atas K = E ↔ H = {id}: [E:E] = |{id}| = 1 dan [E:F] = [G:{id}]; • uji konsistensi jumlah subgrup dan submedan.</p>
<h4>Definisi &amp; notasi</h4><p>Dua pasangan batas dalam korespondensi (ℱ, 𝒢) adalah (F, G) di satu ujung dan (E, {id_E}) di ujung yang lain.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Substitusi K = F ke rumus Bab 8A–8B: |Gal(E/F)| = [E : F] dan [F : F] = [G : G] = 1. (2) Substitusi K = E: |Gal(E/E)| = [E : E] = 1 dan [E : F] = [G : {id}] = |G|. (3) Gunakan kedua ujung ini untuk mengaudit diagram kisi: jumlah submedan maksimal atas F harus sama dengan jumlah subgrup minimal (berorde prima) atau subgrup maksimal di G sesuai arahnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu ekstensi Galois E/ℚ berderajat 6 punya G ≅ S₃, di ujung bawah ℚ ↔ S₃ ([ℚ:ℚ] = 1) dan di ujung atas E ↔ {id} ([E:E] = 1). S₃ punya 1 subgrup berorde 3 (A₃) dan 3 subgrup berorde 2; maka harus ada tepat 1 submedan kuadratik dan 3 submedan kubik antara ℚ dan E. Latihan: Lakukan uji ekstrem dan pencocokan jumlah submedan untuk E/ℚ dengan G ≅ ℤ/2ℤ × ℤ/2ℤ.</p>
<h4>Batas Cakupan</h4><p>Berfungsi sebagai pemeriksaan konsistensi kisi.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 8A–8B pada batas kisi. Sumber: Judson, Abstract Algebra (2024), Bab 23 §23.2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa kecocokan total jumlah submedan per derajat dengan jumlah subgrup per indeks saat menggambar kisi Galois.</p>
</details>
<details>
<summary><h3>D. Gabungan dua medan berpasangan dengan irisan dua subgrup</h3></summary>
<p><strong>Catatan:</strong> kompositum K₁K₂ adalah medan terkecil yang memuat K₁ dan K₂, sehingga penambatnya harus menambatkan keduanya: Gal(E/K₁K₂) = H₁ ∩ H₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan dalam kisi korespondensi Galois, kompositum medan K₁K₂ berpasangan dengan irisan subgrup Gal(E/K₁) ∩ Gal(E/K₂).</p>
<h4>Poin bahasan</h4><p>• Definisi kompositum K₁K₂ di E; • bukti Φ(K₁K₂) = Φ(K₁) ∩ Φ(K₂); • akibat derajat [K₁K₂ : F] = [G : H₁ ∩ H₂].</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan K₁, K₂ ∈ ℱ berpasangan dengan H₁ = Φ(K₁) dan H₂ = Φ(K₂). Kompositum K₁K₂ adalah submedan terkecil di E yang memuat K₁ ∪ K₂.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Ambil σ ∈ Gal(E/K₁K₂): karena K₁, K₂ ⊆ K₁K₂, σ menambatkan K₁ dan K₂, jadi σ ∈ H₁ ∩ H₂. (2) Sebaliknya jika σ ∈ H₁ ∩ H₂, himpunan tetap E^{⟨σ⟩} adalah submedan E yang memuat K₁ dan K₂, sehingga memuat kompositum K₁K₂; artinya σ ∈ Gal(E/K₁K₂). (3) Maka Φ(K₁K₂) = H₁ ∩ H₂.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(√2, √3) dengan K₁ = ℚ(√2) (H₁ = {id, τ}) dan K₂ = ℚ(√3) (H₂ = {id, σ}), irisan H₁ ∩ H₂ = {id}, sehingga K₁K₂ = ℚ(√2, √3) ↔ {id} dan [K₁K₂ : ℚ] = [V₄ : {id}] = 4. Latihan: Pada E = ℚ(∛2, ω), ambil K₁ = ℚ(∛2) dan K₂ = ℚ(ω∛2); hitung H₁ ∩ H₂ dan simpulkan bahwa K₁K₂ = E.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan K₁ dan K₂ berada di medan induk Galois bersama E.</p>
<h4>Keterkaitan</h4><p>Memakai anti-isomorfisme kisi Bab 7E. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2 &amp; §14.4; Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Mengira K₁K₂ hanya berupa jumlah himpunan K₁ + K₂; harus berupa submedan yang tertutup perkalian elemen K₁ dengan K₂.</p>
</details>
<details>
<summary><h3>E. Irisan dua medan berpasangan dengan subgrup pembangkit</h3></summary>
<p><strong>Catatan:</strong> irisan K₁ ∩ K₂ adalah medan terbesar di K₁ dan K₂, sehingga penambatnya dihasilkan oleh gabungan subgrup: ⟨H₁, H₂⟩.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan irisan submedan K₁ ∩ K₂ berpasangan dengan subgrup yang dibangkitkan oleh H₁ ∪ H₂, yaitu ⟨H₁, H₂⟩.</p>
<h4>Poin bahasan</h4><p>• Definisi subgrup pembangkit ⟨H₁, H₂⟩; • bukti Ψ(⟨H₁, H₂⟩) = K₁ ∩ K₂; • syarat keterpisahan linear: K₁ ∩ K₂ = F ⇔ ⟨H₁, H₂⟩ = G.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk H₁ = Φ(K₁) dan H₂ = Φ(K₂) di G = Gal(E/F), subgrup terkecil G yang memuat H₁ ∪ H₂ ditulis ⟨H₁, H₂⟩.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Ambil x ∈ E^{⟨H₁, H₂⟩}: maka x tetap di bawah semua σ ∈ H₁ (jadi x ∈ E^{H₁} = K₁) dan semua τ ∈ H₂ (jadi x ∈ E^{H₂} = K₂), sehingga x ∈ K₁ ∩ K₂. (2) Sebaliknya jika x ∈ K₁ ∩ K₂, maka H₁ dan H₂ menambatkan x; karena himpunan penambat x membentuk subgrup G, seluruh ⟨H₁, H₂⟩ menambatkan x, jadi x ∈ E^{⟨H₁, H₂⟩}. (3) Kesimpulan: Ψ(⟨H₁, H₂⟩) = K₁ ∩ K₂.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(∛2, ω), ambil K₁ = ℚ(∛2) dengan H₁ = ⟨(2 3)⟩ dan K₂ = ℚ(ω∛2) dengan H₂ = ⟨(1 3)⟩ di S₃. Subgrup pembangkit ⟨(2 3), (1 3)⟩ = S₃, sehingga K₁ ∩ K₂ = E^{S₃} = ℚ. Karena H₁ ∩ H₂ = {id}, [K₁K₂ : ℚ] = [E : ℚ] = 6 meski [K₁ : ℚ][K₂ : ℚ] = 9 ≠ 6. Latihan: Tunjukkan pada E = ℚ(i, ⁴√2) bahwa ℚ(⁴√2) ∩ ℚ(i⁴√2) = ℚ(√2) dengan menghitung subgrup pembangkit dua subgrup berorde 2 di D₄.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 8.</p>
<h4>Keterkaitan</h4><p>Melengkapi dualitas kisi dari Bab 8D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2 &amp; §14.4; Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4><p>Menulis H₁ ∪ H₂ (gabungan himpunan biasa, yang umumnya bukan subgrup) sebagai pasangan K₁ ∩ K₂ alih-alih ⟨H₁, H₂⟩.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Submedan normal dan grup hasil bagi</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan korespondensi antara submedan normal K/F dan subgrup normal H ⊴ Gal(E/F), beserta isomorfisme Gal(K/F) ≅ Gal(E/F) / Gal(E/K). Aplikasi langsung pada bikuadratik dan kubik dimulai pada Bab 10–11.</p>
<details>
<summary><h3>A. Subgrup konjugat sebagai penambat medan bayangan</h3></summary>
<p><strong>Catatan:</strong> bayangan submedan σ(K) oleh σ ∈ G berpasangan dengan subgrup konjugat σ H σ⁻¹.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan rumus Φ(σ(K)) = σ Φ(K) σ⁻¹ dan Ψ(σ H σ⁻¹) = σ(Ψ(H)) pada korespondensi Galois.</p>
<h4>Poin bahasan</h4><p>• Aksi σ ∈ G pada submedan K ↦ σ(K); • verifikasi Gal(E/σ(K)) = σ Gal(E/K) σ⁻¹; • penentuan submedan konjugat.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk σ ∈ G = Gal(E/F), submedan K ∈ ℱ, dan H = Gal(E/K), bayangan medan adalah σ(K) = {σ(k) : k ∈ K} dan subgrup konjugat adalah σ H σ⁻¹ = {σ h σ⁻¹ : h ∈ H}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Ambil τ ∈ Gal(E/σ(K)); ∀ k ∈ K berlaku τ(σ(k)) = σ(k). (2) Terapkan σ⁻¹ pada kedua ruas: (σ⁻¹ τ σ)(k) = k ∀ k ∈ K. (3) Artinya σ⁻¹ τ σ ∈ Gal(E/K) = H, yang ekuivalen dengan τ ∈ σ H σ⁻¹. (4) Setiap langkah bersifat dua arah, sehingga Gal(E/σ(K)) = σ H σ⁻¹.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(∛2, ω) dengan G = S₃, submedan K₁ = ℚ(∛2) ditambatkan oleh H₁ = ⟨(2 3)⟩. Jika σ = (1 2 3) mengirim ∛2 ↦ ω∛2, maka σ(K₁) = ℚ(ω∛2) ditambatkan oleh σ H₁ σ⁻¹ = (1 2 3)⟨(2 3)⟩(1 3 2) = ⟨(1 3)⟩. Latihan: Untuk K = ℚ(⁴√2) di E = ℚ(i, ⁴√2) dengan σ(⁴√2) = i⁴√2 dan σ(i) = i, tentukan σ(K) dan hitung konjugat Gal(E/σ(K)).</p>
<h4>Batas Cakupan</h4><p>Khusus untuk konjugasi subgrup di G; kesamaan dengan normalitas K/F dibuktikan pada Bab 9B.</p>
<h4>Keterkaitan</h4><p>Memakai bijeksi Bab 7. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4><p>Tertukar urutan konjugasi antara σ H σ⁻¹ dan σ⁻¹ H σ saat menerapkan aksi σ pada K.</p>
</details>
<details>
<summary><h3>B. Kesetaraan normalitas submedan dan normalitas subgrup</h3></summary>
<p><strong>Catatan:</strong> K/F normal (Galois) ⇔ σ(K) = K ∀ σ ∈ G ⇔ σ H σ⁻¹ = H ∀ σ ∈ G (yakni H ⊴ G).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan K/F ialah ekstensi normal (sekaligus Galois) jika dan hanya jika subgrup pasangannya H = Gal(E/K) normal di G.</p>
<h4>Poin bahasan</h4><p>• Bukti K/F normal ⇔ σ(K) = K ∀ σ ∈ Gal(E/F); • substitusi hasil Bab 9A: σ(K) = K ⇔ σ H σ⁻¹ = H; • akibat K/F otomatis Galois bila K/F normal.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan E/F Galois berhingga dan H = Gal(E/K), subgrup H disebut normal di G (ditulis H ⊴ G) jika σ H σ⁻¹ = H ∀ σ ∈ G.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Jika K/F normal, ∀ k ∈ K, polinomial minimal m_{k,F}(x) terpecah penuh di K; karena σ(k) juga akar m_{k,F}, maka σ(k) ∈ K ∀ σ ∈ G, jadi σ(K) = K. (2) Sebaliknya jika σ(K) = K ∀ σ ∈ G, ambil sebarang k ∈ K; seluruh akar m_{k,F}(x) di E berbentuk σ(k) ∈ K (sebab E/F normal dan G bertindak transitif pada akar m_{k,F}), sehingga m_{k,F}(x) terpecah di K dan K/F normal. (3) Menurut Bab 9A dan bijeksi Φ, σ(K) = K ∀ σ ∈ G ⇔ σ H σ⁻¹ = H ∀ σ ∈ G ⇔ H ⊴ G.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(∛2, ω) (G = S₃), submedan K = ℚ(ω) berpasangan dengan H = A₃ = ⟨(1 2 3)⟩ ⊴ S₃, dan memang ℚ(ω)/ℚ normal (medan pemecah x² + x + 1). Sebaliknya K₁ = ℚ(∛2) berpasangan dengan ⟨(2 3)⟩ yang tak-normal di S₃, sejalan dengan ℚ(∛2)/ℚ tak-normal. Latihan: Pada E = ℚ(i, ⁴√2) (G ≅ D₄), identifikasi semua subgrup normal D₄ dan tentukan submedan normalnya atas ℚ.</p>
<h4>Batas Cakupan</h4><p>Di sini K otomatis dapat dipisahkan atas F karena K ⊆ E dan E/F dapat dipisahkan.</p>
<h4>Keterkaitan</h4><p>Langsung memakai Bab 9A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4><p>Mengira H ⊴ G hanya berpasangan dengan K/F normal tanpa menyadari submedan dari perluasan dapat dipisahkan juga otomatis dapat dipisahkan (jadi K/F langsung Galois).</p>
</details>
<details>
<summary><h3>C. Pembatasan automorfisme dari E ke submedan normal K</h3></summary>
<p><strong>Catatan:</strong> syarat σ(K) = K memastikan pemetaan pembatasan ρ(σ) = σ|_K masuk ke Aut(K/F) dengan kernel tepat H = Gal(E/K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan homomorfisme pembatasan ρ : Gal(E/F) → Gal(K/F) ketika K/F normal dan menentukan kernelnya.</p>
<h4>Poin bahasan</h4><p>• Mengapa σ(K) = K wajib dipenuhi agar ρ terdefinisi baik; • bukti ρ homomorfisme grup; • perhitungan ker(ρ) = Gal(E/K) = H.</p>
<h4>Definisi &amp; notasi</h4><p>Ketika K/F normal (H = Gal(E/K) ⊴ G), ∀ σ ∈ G berlaku σ(K) = K, sehingga fungsi pembatasan ρ : G → Gal(K/F), ρ(σ) = σ|_K terdefinisi baik.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Pastikan ∀ σ ∈ G, σ|_K : K → K bijektif, menjaga operasi medan, dan menambatkan F, jadi σ|_K ∈ Gal(K/F). (2) Periksa homomorfisme: ρ(σ ∘ τ) = (σ ∘ τ)|_K = σ|_K ∘ τ|_K = ρ(σ) ∘ ρ(τ). (3) Hitung kernel: σ ∈ ker(ρ) ⇔ σ|_K = id_K ⇔ σ(k) = k ∀ k ∈ K ⇔ σ ∈ Gal(E/K) = H.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(∛2, ω) dan K = ℚ(ω), setiap σ ∈ S₃ mengirim ω ke ω atau ω², jadi selalu berada di K. Peta ρ : S₃ → Gal(ℚ(ω)/ℚ) mengirim ketiga permutasi genap di A₃ ke id_K dan ketiga transposisi ke konjugasi ω ↦ ω², sehingga ker(ρ) = A₃. Latihan: Untuk E = ℚ(i, ⁴√2) dan submedan normal K = ℚ(i, √2), tuliskan aksi pembatasan ρ dari generator rotasi r(⁴√2) = i⁴√2 dan refleksi s(i) = −i pada K.</p>
<h4>Batas Cakupan</h4><p>Baru membuktikan ρ terdefinisi baik dan ker(ρ) = H; surjektivitas ρ ditunjukkan pada Bab 9D.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan sifat σ(K) = K dari Bab 9B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Lang, Algebra Ed. 3 (2002), Bab VI §1.</p>
<h4>Kesalahan umum</h4><p>Mencoba mendefinisikan ρ : G → Aut(K/F) pada K yang tak-normal (misal ℚ(∛2)).</p>
</details>
<details>
<summary><h3>D. Surjektivitas peta pembatasan</h3></summary>
<p><strong>Catatan:</strong> setiap automorfisme pada K dapat diperluas ke E karena E medan pemecah atas K dan orde citra sama dengan |Gal(K/F)|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan homomorfisme pembatasan ρ : Gal(E/F) → Gal(K/F) selalu surjektif untuk submedan normal K/F.</p>
<h4>Poin bahasan</h4><p>• Metode perluasan pembenaman (Bab 2B); • metode pencacahan orde: |im(ρ)| = |G| / |ker(ρ)| = [G : H] = [K : F] = |Gal(K/F)|; • kedua metode saling menguatkan.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan ρ : G → Gal(K/F) dan ker(ρ) = H = Gal(E/K), berlaku |im(ρ)| = |G| / |H| = [G : H].</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Metode hitung orde: dari Bab 8B diketahui [G : H] = [K : F]. (2) Karena K/F Galois (Bab 9B), |Gal(K/F)| = [K : F]. (3) Jadi |im(ρ)| = |Gal(K/F)|  kurang dari  ∞ dengan im(ρ) ⊆ Gal(K/F), memaksa im(ρ) = Gal(K/F) (ρ surjektif). (4) Metode alternatif: setiap τ ∈ Gal(K/F) dapat diperluas ke pembenaman E → Ē karena E normal atas F (jadi σ(E) = E), memberi σ ∈ G dengan σ|_K = τ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(i, √2, √3) (berderajat 8, Gal(E/ℚ) ≅ (ℤ/2ℤ)³) dan K = ℚ(√2, √3), |G| = 8, |H| = |Gal(E/ℚ(√2, √3))| = 2, sehingga |im(ρ)| = 8/2 = 4 = |Gal(K/ℚ)|; seluruh 4 automorfisme pada ℚ(√2, √3) terangkat menjadi 2 automorfisme tiap di E. Latihan: Buktikan bahwa setiap automorfisme τ ∈ Gal(ℚ(√2)/ℚ) dapat diperluas ke tepat 4 automorfisme di Gal(ℚ(i, ⁴√2)/ℚ).</p>
<h4>Batas Cakupan</h4><p>Menjamin setiap automorfisme submedan normal dapat diangkat ke E, namun pengangkatan tersebut tidak tunggal (ada |H| buah pengangkatan).</p>
<h4>Keterkaitan</h4><p>Menuntaskan sifat ρ dari Bab 9C. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §53; Judson, Abstract Algebra (2024), Bab 23 §23.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap surjektivitas berarti ada penampang (splitting) subgrup sehingga G ≅ H ⋊ Gal(K/F).</p>
</details>
<details>
<summary><h3>E. Isomorfisme grup Galois submedan normal dengan grup hasil bagi</h3></summary>
<p><strong>Catatan:</strong> Teorema Isomorfisme Pertama pada ρ memberi Gal(K/F) ≅ Gal(E/F) / Gal(E/K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyimpulkan bagian ketiga Teorema Fundamental Teori Galois berupa isomorfisme grup hasil bagi Gal(K/F) ≅ G / H.</p>
<h4>Poin bahasan</h4><p>• Penerapan Teorema Isomorfisme Pertama grup pada ρ; • contoh hasil bagi tak-terbelah seperti Q₈/ℤ/2ℤ ≅ V₄ dan ℤ/4ℤ / ℤ/2ℤ ≅ ℤ/2ℤ; • pemanfaatan grup hasil bagi untuk menganalisis menara Galois.</p>
<h4>Definisi &amp; notasi</h4><p>Jika E/F Galois berhingga dengan G = Gal(E/F) dan K submedan normal atas F dengan H = Gal(E/K) ⊴ G, maka homomorfisme surjektif ρ : G → Gal(K/F) berkernel H menginduksi isomorfisme Gal(K/F) ≅ G / H.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan hasil Bab 9C–9D: ρ homomorfisme surjektif dengan ker(ρ) = H. (2) Terapkan Teorema Isomorfisme Pertama untuk grup: G / ker(ρ) ≅ im(ρ). (3) Substitusi ker(ρ) = H = Gal(E/K) dan im(ρ) = Gal(K/F) memberi Gal(K/F) ≅ Gal(E/F) / Gal(E/K).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(∛2, ω) dengan G ≅ S₃ dan K = ℚ(ω) (H = A₃ ⊴ S₃), diperoleh Gal(ℚ(ω)/ℚ) ≅ S₃ / A₃ ≅ ℤ/2ℤ. Contoh non-terbelah: pada ekstensi Galois ber-grup G = ℤ/4ℤ atas ℚ (misal E = ℚ(ζ₅)), submedan kuadratik tunggal K = ℚ(√5) berpasangan dengan H = 2ℤ/4ℤ ⊴ ℤ/4ℤ sehingga Gal(ℚ(√5)/ℚ) ≅ (ℤ/4ℤ)/(2ℤ/4ℤ) ≅ ℤ/2ℤ, meski G ≠ H × (G/H). Latihan: Untuk G = Q₈ (grup kuaternion berorde 8), tunjukkan bahwa pusat Z(Q₈) = {±1} normal dan Q₈ / Z(Q₈) ≅ V₄ ialah grup Galois dari submedan bikuadratik normal di perluasan Q₈.</p>
<h4>Batas Cakupan</h4><p>Menutup fondasi Teorema Fundamental Teori Galois (Bab 7–9).</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 9C dan Bab 9D menjadi bagian penutup Teorema Fundamental. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4><p>Menganggap H = Gal(E/K) menjadi grup Galois dari K/F.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Dossier lengkap perluasan bikuadratik</h2></summary>
<p><strong>Catatan:</strong> Batas: membedah secara lengkap contoh prototipe bikuadratik E = ℚ(√p, √q) (p, q prima berbeda atau bukan kuadrat sempurna relatif), mulai dari empat pembenaman tanda, struktur grup V₄, seluruh submedan tetapnya, hingga verifikasi diagram kisi penuh. Kasus kubik S₃ ditangani di Bab 11.</p>
<details>
<summary><h3>A. Empat perubahan tanda pada dua akar kuadrat independen</h3></summary>
<p><strong>Catatan:</strong> jika [ℚ(√p, √q) : ℚ] = 4 (√q ∉ ℚ(√p)), empat kombinasi tanda (±√p, ±√q) seluruhnya sah menjadi automorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonstruksi keempat automorfisme pada perluasan bikuadratik ℚ(√p, √q)/ℚ eksplisit dan membuktikan eksistensinya.</p>
<h4>Poin bahasan</h4><p>• Syarat [ℚ(√p, √q) : ℚ] = 4: p, q, pq bukan kuadrat di ℚ; • daftar empat peta σ_{ε₁, ε₂}(√p) = ε₁√p, σ_{ε₁, ε₂}(√q) = ε₂√q; • aksi eksplisit pada basis {1, √p, √q, √pq}.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan p, q ∈ ℚ \ {0} dengan p, q, pq ∉ ℚ². Medan E = ℚ(√p, √q) adalah medan pemecah f(x) = (x² − p)(x² − q) atas ℚ berderajat 4, dengan basis {1, √p, √q, √pq}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Pastikan √q ∉ ℚ(√p): andaikan √q = a + b√p, kuadratkan memberi q = a² + b²p + 2ab√p; karena √p ∉ ℚ, maka ab = 0. Jika b = 0, q = a² ∈ ℚ² (mustahil); jika a = 0, q = b²p ⇒ pq = (bp)² ∈ ℚ² (mustahil). (2) Jadi [E : ℚ] = [E : ℚ(√p)][ℚ(√p) : ℚ] = 2 ⋅ 2 = 4. (3) Karena E medan pemecah polinomial dapat dipisahkan f(x), |Gal(E/ℚ)| = 4. (4) Keempat pembenaman yang memetakan (√p, √q) ↦ (±√p, ±√q) semuanya ialah automorfisme sah atas E.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil p = 2, q = 3, sehingga E = ℚ(√2, √3). Untuk x = a + b√2 + c√3 + d√6, keempat automorfisme bertindak sebagai: id(x) = x, σ(x) = a − b√2 + c√3 − d√6, τ(x) = a + b√2 − c√3 − d√6, dan (στ)(x) = a − b√2 − c√3 + d√6. Latihan: Buktikan bahwa untuk p = 2 dan q = 8, [ℚ(√2, √8) : ℚ] = 2 (bukan 4) karena pq = 16 ∈ ℚ², dan jelaskan mengapa hanya ada 2 automorfisme.</p>
<h4>Batas Cakupan</h4><p>Khusus perluasan bikuadratik tipe ℚ(√p, √q).</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6E dan Bab 2C pada kasus konkret berderajat 4. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Judson, Abstract Algebra (2024), Bab 23 §23.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa apakah pq ∈ ℚ²; jika pq ∈ ℚ², perluasan hanya berderajat 2 dan bukan bikuadratik berderajat 4.</p>
</details>
<details>
<summary><h3>B. Identifikasi grup Galois dengan grup empat Klein V₄</h3></summary>
<p><strong>Catatan:</strong> setiap elemen tak-identitas σ, τ, στ berorde 2 dan saling komutatif, sehingga Gal(ℚ(√p, √q)/ℚ) ≅ V₄ ≅ ℤ/2ℤ × ℤ/2ℤ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan tabel perkalian grup Gal(ℚ(√p, √q)/ℚ) dan membuktikan isomorfismenya dengan grup empat Klein V₄.</p>
<h4>Poin bahasan</h4><p>• Penghitungan orde σ² = τ² = (στ)² = id; • bukti komutativitas στ = τσ; • pemetaan eksplisit ke ℤ/2ℤ × ℤ/2ℤ.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam G = {id, σ, τ, στ}, generator σ membalik tanda √p dan menambatkan √q, sementara τ menambatkan √p dan membalik tanda √q.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Hitung σ² pada generator: σ²(√p) = σ(−√p) = √p dan σ²(√q) = √q, jadi σ² = id; demikian pula τ² = id. (2) Cek komutativitas pada generator: (στ)(√p) = −√p = (τσ)(√p) dan (στ)(√q) = −√q = (τσ)(√q), jadi στ = τσ. (3) Karena grup berorde 4 abelian dengan semua elemen tak-identitas berorde 2, definisikan φ : G → ℤ/2ℤ × ℤ/2ℤ oleh σ ↦ (1, 0) dan τ ↦ (0, 1).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada ℚ(√2, √3), (στ)(√6) = (στ)(√2)(στ)(√3) = (−√2)(−√3) = +√6, dan ((στ)∘(στ))(√2) = (στ)(−√2) = √2, sehingga στ memang berorde 2; tak ada elemen berorde 4, maka G ≠ ℤ/4ℤ dan G ≅ V₄. Latihan: Tunjukkan bahwa setiap subgrup V₄ otomatis normal di V₄ dan daftarkan seluruh 5 subgrupnya.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk perluasan bikuadratik V₄.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konstruksi Bab 10A. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §54; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua grup berorde 4 isomorfik.</p>
</details>
<details>
<summary><h3>C. Medan tetap satu pembalik tanda: submedan kuadratik murni</h3></summary>
<p><strong>Catatan:</strong> subgrup ⟨σ⟩ dan ⟨τ⟩ berorde 2 menambatkan tepat satu akar pembangkit awal, memberi ℚ(√q) dan ℚ(√p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung medan tetap dari dua subgrup berorde 2 pertama yaitu ⟨σ⟩ dan ⟨τ⟩ pada koordinat basis {1, √p, √q, √pq}.</p>
<h4>Poin bahasan</h4><p>• Penentuan E^{⟨σ⟩} dengan persamaan σ(x) = x; • penentuan E^{⟨τ⟩} dengan persamaan τ(x) = x; • verifikasi derajat [E^H : ℚ] = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk x = a + b√p + c√q + d√pq ∈ E (a, b, c, d ∈ ℚ), syarat x ∈ E^H diperiksa dengan menyamakan koefisien pada basis {1, √p, √q, √pq}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Selesaikan σ(x) = x: a − b√p + c√q − d√pq = a + b√p + c√q + d√pq ⇒ −2b√p − 2d√pq = 0 ⇒ b = d = 0 (karena basis bebas linear). (2) Tersisa x = a + c√q, jadi E^{⟨σ⟩} = ℚ(√q). (3) Dengan langkah simetris pada τ(x) = x diperoleh −2c√q − 2d√pq = 0 ⇒ c = d = 0, sehingga E^{⟨τ⟩} = ℚ(√p).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(√2, √5), σ membalik √2 dan menjaga √5; elemen x = 3 − 4√2 + 7√5 + √10 berubah menjadi σ(x) = 3 + 4√2 + 7√5 − √10 ≠ x, sementara 3 + 7√5 tetap sama, membuktikan E^{⟨σ⟩} = ℚ(√5). Latihan: Tunjukkan bahwa untuk E = ℚ(i, √2), submedan tetap dari konjugasi kompleks σ(i) = −i, σ(√2) = √2 adalah ℚ(√2) = E ∩ ℝ.</p>
<h4>Batas Cakupan</h4><p>Baru mencari 2 dari 3 submedan kuadratik antara.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 7B dan Bab 8A–8B pada grup V₄ dari Bab 10B. Sumber: Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §54; Judson, Abstract Algebra (2024), Bab 23 §23.2.</p>
<h4>Kesalahan umum</h4><p>Tertukar antara penambat σ (yang membalik √p sehingga menambatkan √q) dengan ℚ(√p).</p>
</details>
<details>
<summary><h3>D. Medan tetap komposisi dua tanda: submedan hasil kali</h3></summary>
<p><strong>Catatan:</strong> στ membalik √p dan √q sekaligus, sehingga tanda hasil kalinya (√pq) justru bertahan dan memberi submedan ketiga ℚ(√pq).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan medan tetap dari subgrup diagonal ⟨στ⟩ dan membuktikan tak ada submedan kuadratik keempat di E.</p>
<h4>Poin bahasan</h4><p>• Persamaan (στ)(x) = x pada basis {1, √p, √q, √pq}; • hasil E^{⟨στ⟩} = ℚ(√pq); • jaminan korespondensi Galois bahwa tepat ada 3 submedan kuadratik.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup berorde 2 ketiga di V₄ adalah ⟨στ⟩ = {id, στ}, dengan aksi (στ)(√p) = −√p, (στ)(√q) = −√q, dan (στ)(√pq) = (−√p)(−√q) = +√pq.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Selesaikan (στ)(x) = x: a − b√p − c√q + d√pq = a + b√p + c√q + d√pq. (2) Penyamaan koefisien memberi −2b = 0 dan −2c = 0, sehingga b = c = 0. (3) Tersisa x = a + d√pq, maka E^{⟨στ⟩} = ℚ(√pq). (4) Karena V₄ hanya punya 3 subgrup berorde 2, menurut Bab 7C–7D mustahil ada submedan berderajat 2 selain ℚ(√p), ℚ(√q), dan ℚ(√pq).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(√2, √3), submedan kuadratik ketiga adalah ℚ(√6) dengan (στ)(5 − 3√6) = 5 − 3√6. Apakah ℚ(√2 + √3) submedan baru? Kuadrat (√2 + √3)² = 5 + 2√6 memberi √6 ∈ ℚ(√2 + √3), padahal √2 + √3 tidak berada di ℚ(√6) karena [ℚ(√2 + √3):ℚ] = 4. Latihan: Tentukan tiga submedan kuadratik di E = ℚ(i, √3) dan pastikan semuanya berbeda.</p>
<h4>Batas Cakupan</h4><p>Khusus submedan diagonal pada V₄.</p>
<h4>Keterkaitan</h4><p>Melengkapi daftar submedan dari Bab 10C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.7.</p>
<h4>Kesalahan umum</h4><p>Mengira ℚ(√p + √q) ialah submedan kuadratik keempat atau terpisah.</p>
</details>
<details>
<summary><h3>E. Kisi lengkap dan audit keunikan seluruh submedan</h3></summary>
<p><strong>Catatan:</strong> diagram kisi V₄ punya 5 subgrup dan 5 submedan yang semuanya normal, terverifikasi melalui indeks, irisan, dan gabungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun diagram kisi lengkap ℚ(√p, √q)/ℚ dan mengaudit seluruh hubungan inklusi, normalitas, dan grup hasil bagi.</p>
<h4>Poin bahasan</h4><p>• 5 simpul submedan: ℚ, ℚ(√p), ℚ(√q), ℚ(√pq), E; • semua 5 subgrup V₄ normal ⇒ semua submedan normal atas ℚ; • verifikasi kompositum, irisan, dan elemen primitif E = ℚ(√p + √q).</p>
<h4>Definisi &amp; notasi</h4><p>Kisi subgrup G = V₄ terdiri dari 1 subgrup berorde 4 (V₄), 3 subgrup berorde 2 (⟨σ⟩, ⟨τ⟩, ⟨στ⟩), dan 1 subgrup berorde 1 ({id}).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Pasangkan ke 5 submedan: V₄ ↔ ℚ, ⟨σ⟩ ↔ ℚ(√q), ⟨τ⟩ ↔ ℚ(√p), ⟨στ⟩ ↔ ℚ(√pq), {id} ↔ E. (2) Cek aturan irisan/gabungan: pasangan mana pun dari tiga submedan kuadratik beririsan di ℚ (karena ⟨σ⟩, ⟨τ⟩ berlainan membangkitkan V₄) dan bergabung membentuk E (irisan subgrup berlainan = {id}). (3) Cek normalitas: V₄ abelian sehingga setiap subgrupnya normal, yang cocok dengan fakta bahwa setiap submedan kuadratik normal atas ℚ dengan grup hasil bagi ℤ/2ℤ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dossier lengkap ℚ(√2, √3)/ℚ: 5 submedan, elemen primitif γ = √2 + √3 berpolinomial minimal x⁴ − 10x² + 1, Gal(ℚ(√6)/ℚ) ≅ V₄ / ⟨στ⟩ ≅ ℤ/2ℤ, dan setiap √2, √3, √6 memberi submedan berderajat 2 yang saling beririsan di ℚ. Latihan: Susun dossier kisi lengkap 5 simpul serupa untuk medan pemecah x⁴ + 1 atas ℚ, yaitu ℚ(ζ₈) = ℚ(i, √2).</p>
<h4>Batas Cakupan</h4><p>Menutup dossier bikuadratik.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8–9 ke dossier lengkap Bab 10A–10D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2 &amp; §14.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §54.</p>
<h4>Kesalahan umum</h4><p>Menganggap ℚ(√p, √q) bisa punya submedan berderajat 3 atau tak-normal.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Medan pemecah kubik dan grup S₃</h2></summary>
<p><strong>Catatan:</strong> Batas: membedah kasus prototipe non-abelian pertama, yakni medan pemecah f(x) = x³ − 2 atas ℚ yang ber-grup Galois S₃. Analisis umum polinomial kubik melalui diskriminan dan formula Cardano dibahas pada Bab 19B.</p>
<details>
<summary><h3>A. Derajat enam pada medan pemecah x³ − 2</h3></summary>
<p><strong>Catatan:</strong> [ℚ(∛2, ω) : ℚ] = [ℚ(∛2, ω) : ℚ(∛2)][ℚ(∛2) : ℚ] = 2 ⋅ 3 = 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung derajat medan pemecah x³ − 2 atas ℚ dan memverifikasi bahwa x² + x + 1 tetap tak-tereduksi atas ℚ(∛2).</p>
<h4>Poin bahasan</h4><p>• Faktorisasi x³ − 2 = (x − ∛2)(x − ω∛2)(x − ω²∛2); • penentuan medan pemecah E = ℚ(∛2, ω); • pembuktian [E : ℚ] = 6.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk f(x) = x³ − 2 ∈ ℚ[x], akar di ℂ adalah ∛2, ω∛2, ω²∛2 dengan ω = e^{2πi/3} = (−1 + i√3)/2 yang memenuhi Φ₃(ω) = ω² + ω + 1 = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Pastikan E = ℚ(∛2, ω) adalah medan pemecah: E memuat ∛2 dan ω∛2, dan sebaliknya dari akar ∛2 dan ω∛2 diperoleh ω = (ω∛2)/∛2 ∈ E. (2) Karena x³ − 2 tak-tereduksi atas ℚ (Eisenstein p = 2), [ℚ(∛2) : ℚ] = 3. (3) Karena ℚ(∛2) ⊂ ℝ sementara ω ∉ ℝ, polinomial x² + x + 1 tak berakar di ℚ(∛2), sehingga [E : ℚ(∛2)] = 2. (4) Hukum menara memberi [E : ℚ] = 2 ⋅ 3 = 6.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Basis ℚ-vektor untuk E = ℚ(∛2, ω) terdiri dari 6 elemen {1, ∛2, ∛4, ω, ω∛2, ω∛4}. Alternatif menara melalui ℚ(ω): [ℚ(ω):ℚ] = 2 dan x³ − 2 tetap tak-tereduksi atas ℚ(ω) karena tak punya akar di ℚ(ω) (jika (a + bω)³ = 2 dengan a, b ∈ ℚ, bandingkan argumen atau norma N(a + bω) = a² − ab + b² memaksa N³ = 4 yang tak punya solusi rasional). Latihan: Tunjukkan bahwa untuk x³ − 3 ∈ ℚ[x], medan pemecahnya ℚ(∛3, ω) juga berderajat 6.</p>
<h4>Batas Cakupan</h4><p>Khusus contoh x³ − 2; kubik umum x³ + px + q dianalisis dengan diskriminan di Bab 19B.</p>
<h4>Keterkaitan</h4><p>Memakai hukum menara derajat dan medan pemecah Bab 6E. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.8.</p>
<h4>Kesalahan umum</h4><p>Mengira medan pemecah polinomial kubik selalu berderajat 6.</p>
</details>
<details>
<summary><h3>B. Dua generator automorfisme pada medan pemecah kubik</h3></summary>
<p><strong>Catatan:</strong> automorfisme r (rotasi akar: ∛2 ↦ ω∛2, ω ↦ ω) berorde 3 dan s (konjugasi: ∛2 ↦ ∛2, ω ↦ ω²) berorde 2 membangkitkan seluruh Gal(E/ℚ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonstruksi dua generator automorfisme r dan s di Gal(ℚ(∛2, ω)/ℚ) eksplisit dan memverifikasi keabsahan keduanya.</p>
<h4>Poin bahasan</h4><p>• Konstruksi r : ℚ(ω)(∛2) → ℚ(ω)(∛2) dengan r(∛2) = ω∛2, r(ω) = ω; • konstruksi s (konjugasi kompleks terbatas pada E); • verifikasi orde |⟨r⟩| = 3 dan |⟨s⟩| = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Karena E = ℚ(∛2, ω) Galois berderajat 6 (Bab 11A), |Gal(E/ℚ)| = 6. Definisikan r, s ∈ Gal(E/ℚ) melalui citra pada {∛2, ω}: r(∛2) = ω∛2, r(ω) = ω dan s(∛2) = ∛2, s(ω) = ω².</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Sahnya r: atas medan dasar K = ℚ(ω), polinomial minimal ∛2 adalah x³ − 2 yang punya akar ω∛2 di E, sehingga Bab 2A menjamin adanya K-automorfisme r dengan r(∛2) = ω∛2 dan r(ω) = ω. (2) Sahnya s: konjugasi kompleks pada ℂ menambatkan ℝ (terutama ∛2 dan ℚ) serta memetakan ω ↦ ω̄ = ω² ∈ E, sehingga pembatasan ke E adalah ℚ-automorfisme. (3) Hitung orde: r³(∛2) = ω³∛2 = ∛2 ⇒ ord(r) = 3; s²(ω) = (ω²)² = ω ⇒ ord(s) = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada akar berlabel α₁ = ∛2, α₂ = ω∛2, α₃ = ω²∛2, r menggeser α₁ ↦ α₂ ↦ α₃ ↦ α₁ (siklus (1 2 3)), sementara s menukar α₂ = ω∛2 ↔ ω²∛2 = α₃ dan menambatkan α₁ (transposisi (2 3)). Latihan: Hitung r²(∛4 + ω∛2) dan s(∛4 + ω∛2) pada basis 6 dimensi.</p>
<h4>Batas Cakupan</h4><p>Belum membuktikan relasi non-komutatif sr = r²s (dibahas lengkap pada Bab 11C).</p>
<h4>Keterkaitan</h4><p>Melanjutkan perhitungan derajat Bab 11A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §54.</p>
<h4>Kesalahan umum</h4><p>Menganggap peta ∛2 ↦ ω∛2 dan ω ↦ ω² otomatis satu-satunya pembangkit tanpa memeriksa bahwa kedua peta tersebut benar-benar menjaga relasi polinomial minimal.</p>
</details>
<details>
<summary><h3>C. Verifikasi relasi grup simetri S₃</h3></summary>
<p><strong>Catatan:</strong> mengevaluasi komposisi sr dan r²s pada {∛2, ω} membuktikan sr = r²s ≠ rs, sehingga Gal(E/ℚ) ≅ S₃.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan relasi presentation ⟨r, s | r³ = s² = id, sr = r²s⟩ untuk mengidentifikasi Gal(ℚ(∛2, ω)/ℚ) dengan S₃.</p>
<h4>Poin bahasan</h4><p>• Evaluasi (sr)(∛2), (sr)(ω) versus (r²s)(∛2), (r²s)(ω); • daftar lengkap 6 elemen {id, r, r², s, sr, sr²}; • tabel aksi permutasi pada 3 akar.</p>
<h4>Definisi &amp; notasi</h4><p>Dua automorfisme r, s ∈ Gal(E/ℚ) memenuhi r³ = id, s² = id. Keadaan sr(x) = r²s(x) diperiksa cukup pada generator ∛2 dan ω (Bab 1C).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Hitung (sr)(∛2) = s(ω∛2) = s(ω)s(∛2) = ω²∛2, dan (sr)(ω) = s(ω) = ω². (2) Hitung (r²s)(∛2) = r²(∛2) = r(ω∛2) = ω²∛2, dan (r²s)(ω) = r²(s(ω)) = r²(ω²) = ω² = (sr)(ω). (3) Bandingkan dengan (rs)(∛2) = r(∛2) = ω∛2 ≠ ω²∛2 = (sr)(∛2). (4) Karena |⟨r, s⟩| = 6 dan tak-abelian, ⟨r, s⟩ = Gal(E/ℚ) ≅ S₃.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Daftarkan keenam elemen beserta permutasi akarnya (α₁ = ∛2, α₂ = ω∛2, α₃ = ω²∛2): id, r = (1 2 3), r² = (1 3 2), s = (2 3), sr = (1 3), sr² = (1 2). Periksa sr(α₁) = ω²∛2 = α₃ dan sr(α₃) = s(α₁) = α₁, tepat siklus (1 3). Latihan: Verifikasi aljabar pada generator bahwa (sr²)² = id dan tentukan akar mana yang ditambatkan oleh sr².</p>
<h4>Batas Cakupan</h4><p>Khusus isomorfisme grup S₃ pada ℚ(∛2, ω).</p>
<h4>Keterkaitan</h4><p>Menuntaskan identifikasi grup dari Bab 11B. Sumber: Judson, Abstract Algebra (2024), Bab 23 §23.2; Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung (r²s)(ω) = r²(ω) = ω akibat lupa bahwa s memetakan ω ke ω², bukan ke ω.</p>
</details>
<details>
<summary><h3>D. Medan tetap subgrup normal berorde tiga</h3></summary>
<p><strong>Catatan:</strong> subgrup normal tunggal A₃ = ⟨r⟩ berorde 3 menambatkan ℚ(ω) berderajat [S₃ : A₃] = 2 atas ℚ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan medan tetap dari subgrup normal ⟨r⟩ ≤ S₃ dan mengonfirmasi sifat normalnya atas ℚ.</p>
<h4>Poin bahasan</h4><p>• Penghitungan E^{⟨r⟩} memakai koordinat basis 6 dimensi; • verifikasi r(ω) = ω memaksa ℚ(ω) ⊆ E^{⟨r⟩}; • kesamaan derajat [E^{⟨r⟩} : ℚ] = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup normal tunggal berorde 3 di S₃ adalah A₃ = ⟨r⟩ = {id, r, r²}. Menurut Bab 8B, [E^{⟨r⟩} : ℚ] = [S₃ : A₃] = 6/3 = 2.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Amati bahwa r(ω) = ω, sehingga seluruh submedan ℚ(ω) termuat di E^{⟨r⟩}. (2) Hitung [ℚ(ω) : ℚ] = 2 (polinomial minimal x² + x + 1). (3) Karena ℚ(ω) ⊆ E^{⟨r⟩} dan keduanya berderajat 2 atas ℚ, maka E^{⟨r⟩} = ℚ(ω). (4) Karena A₃ ⊴ S₃, Bab 9B–9E menjamin ℚ(ω)/ℚ normal dengan Gal(ℚ(ω)/ℚ) ≅ S₃ / A₃ ≅ ℤ/2ℤ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika ditulis dalam basis x = c₀ + c₁∛2 + c₂∛4 + d₀ω + d₁ω∛2 + d₂ω∛4, syarat r(x) = x menuntut c₁ + d₁ω = (c₁ + d₁ω)ω yang memaksa c₁ = d₁ = 0 (karena ω ≠ 1), demikian juga c₂ = d₂ = 0, menyisakan c₀ + d₀ω ∈ ℚ(ω). Latihan: Hitung pula ekspresi diskriminan δ = (α₁ − α₂)(α₁ − α₃)(α₂ − α₃) = 6i√3 dalam ℚ(ω) beserta diskriminan Δ = δ² = −108 ∈ ℚ dan verifikasi bahwa setiap permutasi genap menambatkan δ.</p>
<h4>Batas Cakupan</h4><p>Khusus subgrup berorde 3 (yang memberi submedan kuadratik normal).</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 9B–9E pada S₃ hasil Bab 11C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.7–16.8.</p>
<h4>Kesalahan umum</h4><p>Mengira A₃ berpasangan dengan submedan berderajat 3.</p>
</details>
<details>
<summary><h3>E. Medan tetap tiga transposisi sebagai submedan kubik tak-normal</h3></summary>
<p><strong>Catatan:</strong> tiga subgrup berorde 2 (⟨s⟩, ⟨sr⟩, ⟨sr²⟩) menambatkan tiga submedan konjugat berderajat 3 yang tak-normal atas ℚ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan ketiga submedan kubik tetap dari subgrup transposisi S₃ dan menyusun diagram kisi lengkap 6 simpul.</p>
<h4>Poin bahasan</h4><p>• Pasangan ⟨s⟩ ↔ ℚ(∛2), ⟨sr⟩ ↔ ℚ(ω²∛2), ⟨sr²⟩ ↔ ℚ(ω∛2); • verifikasi konjugasi subgrup ↔ submedan konjugat; • bukti ketidaknormalan atas ℚ dan kisi lengkap 6 simpul.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga subgrup berorde 2 di S₃ adalah H₁ = ⟨s⟩ = {id, s}, H₂ = ⟨sr²⟩ = {id, sr²}, dan H₃ = ⟨sr⟩ = {id, sr}, dengan indeks [S₃ : H_i] = 3.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Untuk H₁ = ⟨s⟩: s(∛2) = ∛2 ⇒ ℚ(∛2) ⊆ E^{H₁}; karena [ℚ(∛2):ℚ] = 3 = [S₃ : H₁], maka E^{H₁} = ℚ(∛2). (2) Untuk H₂ = ⟨sr⟩: (sr)(ω∛2) = s(ω²∛2) = ω∛2, sehingga E^{⟨sr⟩} = ℚ(ω∛2); dan untuk H₃ = ⟨sr²⟩: (sr²)(ω²∛2) = s(ω∛2) = ω²∛2, sehingga E^{⟨sr²⟩} = ℚ(ω²∛2). (3) Ketiganya tak-normal karena H₁, H₂, H₃ saling konjugat dan tidak sama di S₃.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ringkasan kisi S₃ atas ℚ: {id} ↔ E (derajat 6), A₃ ↔ ℚ(ω) (derajat 2, normal), ⟨s⟩ ↔ ℚ(∛2), ⟨sr⟩ ↔ ℚ(ω∛2), ⟨sr²⟩ ↔ ℚ(ω²∛2) (tiap derajat 3, tak-normal), dan S₃ ↔ ℚ (derajat 1). Latihan: Verifikasi langsung (sr²)(ω²∛2) = ω²∛2 dan tunjukkan ℚ(∛2) ∩ ℚ(ω∛2) = ℚ.</p>
<h4>Batas Cakupan</h4><p>Menutup dossier S₃; analisis grup Galois polinomial derajat sembarang n dimulai pada Bab 12.</p>
<h4>Keterkaitan</h4><p>Melengkapi kisi Bab 11D dan mengilustrasikan Bab 9A–9B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §54.</p>
<h4>Kesalahan umum</h4><p>Salah memasangkan ⟨sr⟩ dengan ℚ(ω²∛2) tanpa menguji aksi eksplisitnya pada akar α₂ = ω∛2 dan α₃ = ω²∛2.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Grup Galois dari aksi pada akar polinomial</h2></summary>
<p><strong>Catatan:</strong> Batas: mengkaji grup Galois polinomial dapat dipisahkan f(x) ∈ F[x] berderajat n melalui penyematan Gal(E/F) ↪ S_n, transitivitas ketika f tak-tereduksi, keberadaan siklus panjang p, dan batasan informasi parsial yang belum cukup mengidentifikasi grup tunggal.</p>
<details>
<summary><h3>A. Penyematan grup Galois ke grup simetri S_n</h3></summary>
<p><strong>Catatan:</strong> pembatasan aksi Gal(E/F) ke himpunan n akar berbeda dari polinomial dapat dipisahkan f(x) memberi homomorfisme injektif Gal(E/F) ↪ S_n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan penyematan Gal(E/F) ↪ S_n untuk medan pemecah E dari polinomial dapat dipisahkan berderajat n.</p>
<h4>Poin bahasan</h4><p>• Definisi grup Galois polinomial Gal(f) = Gal(E/F); • bukti injektivitas peta pembatasan ke himpunan n akar {α₁, …, α_n}; • konsekuensi |Gal(f)| membagi n!.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan f(x) ∈ F[x] polinomial dapat dipisahkan berderajat n dengan himpunan akar R = {α₁, …, α_n} di medan pemecah E = F(α₁, …, α_n). Peta φ : Gal(E/F) → S_R ≅ S_n didefinisikan oleh φ(σ)(α_i) = σ(α_i).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Menurut Bab 1B, setiap σ ∈ Gal(E/F) mempermutasikan R, sehingga φ(σ) ∈ S_R terdefinisi baik dan φ(σ ∘ τ) = φ(σ) ∘ φ(τ). (2) Cek kernel: jika φ(σ) = id_R, maka σ(α_i) = α_i ∀ i = 1, …, n. (3) Karena E = F(α₁, …, α_n) dibangkitkan oleh R atas F, Bab 1C memaksa σ = id_E, jadi ker(φ) = {id} dan φ injektif. (4) Menurut Teorema Lagrange, |Gal(E/F)| = [E : F] membagi n!.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x⁴ − 2 ∈ ℚ[x] (n = 4), medan pemecahnya E = ℚ(i, ⁴√2) berderajat 8. Penyematan ke S₄ memberi subgrup berorde 8 di S₄ (yang menurut teori Sylow pasti isomorfik dengan D₄), bukan seluruh S₄ berorde 24. Latihan: Untuk f(x) = (x² − 2)(x² − 3) berderajat 4, jelaskan mengapa citra Gal(f) ≤ S₄ berupa subgrup berorde 4 isomorfik V₄ yang tidak transitif pada ke-4 akar.</p>
<h4>Batas Cakupan</h4><p>Hanya mengonstruksi penyematan injektif ke S_n.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi aksi Bab 1B–1C ke derajat n. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Artin, Algebra Ed. 2 (2011), Bab 16 §16.8.</p>
<h4>Kesalahan umum</h4><p>Mengira Gal(f) tergantung pada urutan penomoran akar; penggantian urutan hanya mengonjugasikan subgrup citranya di S_n.</p>
</details>
<details>
<summary><h3>B. Polinomial tak-tereduksi memberi aksi transitif</h3></summary>
<p><strong>Catatan:</strong> f(x) tak-tereduksi atas F jika dan hanya jika Gal(E/F) bertindak transitif pada himpunan akarnya di E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan ekuivalensi antara ketaktereduksian polinomial dapat dipisahkan f(x) ∈ F[x] dengan ketransitifan aksi Gal(E/F) pada akarnya.</p>
<h4>Poin bahasan</h4><p>• Bukti arah (⇒): F(α_i) ≅ F(α_j) diperluas menjadi automorfisme E → E; • bukti arah (⇐): orbit akar tidak menembus batas faktor tak-tereduksi; • akibat n | |Gal(f)| bila f tak-tereduksi.</p>
<h4>Definisi &amp; notasi</h4><p>Aksi grup G pada himpunan akar R = {α₁, …, α_n} disebut transitif bila ∀ i, j ∈ {1, …, n}, terdapat σ ∈ G sehingga σ(α_i) = α_j.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Arah (⇒): jika f tak-tereduksi atas F, maka f polinomial minimal bagi setiap α_i dan α_j; sehingga ada F-isomorfisme τ : F(α_i) → F(α_j) dengan τ(α_i) = α_j, yang menurut Bab 2B dapat diperluas ke automorfisme σ ∈ Gal(E/F). (2) Arah (⇐): jika G bertindak transitif pada R, misalkan g(x) ∈ F[x] faktor tak-tereduksi dari f dengan akar α₁; ∀ j ada σ ∈ G dengan σ(α₁) = α_j, sehingga g(α_j) = σ(g(α₁)) = 0; maka g memuat semua akar f sehingga deg(g) = n dan f tak-tereduksi. (3) Dari orbit-stabilizer, n = |R| membagi |Gal(f)|.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial f(x) = x⁴ + 1 ∈ ℚ[x] tak-tereduksi (substitusi x + 1 memberi Eisenstein p = 2) dengan akar ζ₈, ζ₈³, ζ₈⁵, ζ₈⁷. Grup Gal(ℚ(ζ₈)/ℚ) ≅ V₄ bertindak transitif dan reguler pada ke-4 akar: (1 2)(3 4), (1 3)(2 4), (1 4)(2 3), dan id. Sebaliknya (x² − 2)(x² − 3) tereduksi sehingga ℚ(√2) tidak pernah dipetakan ke ±√3 (2 orbit berukuran 2). Latihan: Buktikan bahwa jika f ∈ ℚ[x] tak-tereduksi berderajat prima p, maka p | |Gal(f)|.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk f(x) dapat dipisahkan.</p>
<h4>Keterkaitan</h4><p>Menajamkan hasil penyematan Bab 12A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Judson, Abstract Algebra (2024), Bab 23 §23.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap aksi transitif pada 4 akar memaksa Gal(f) memuat siklus-4.</p>
</details>
<details>
<summary><h3>C. Derajat prima memunculkan siklus panjang p</h3></summary>
<p><strong>Catatan:</strong> jika p prima dan f(x) ∈ F[x] tak-tereduksi berderajat p, maka p | |Gal(f)| sehingga Teorema Cauchy menjamin adanya p-siklus di Gal(f).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan keberadaan siklus berpanjang prima p di grup Galois polinomial tak-tereduksi berderajat prima p.</p>
<h4>Poin bahasan</h4><p>• Penggunaan p | |Gal(f)| dari Bab 12B; • penerapan Teorema Cauchy untuk memperoleh elemen σ berorde p; • bukti bahwa elemen berorde p di S_p wajib berupa satu p-siklus.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan p prima dan f(x) ∈ F[x] dapat dipisahkan dan tak-tereduksi dengan deg(f) = p. Maka Gal(f) ↪ S_p.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 12B, ketaktereduksian memberi p | |Gal(f)|. (2) Menurut Teorema Cauchy untuk grup berhingga, karena p prima membagi |Gal(f)|, terdapat σ ∈ Gal(f) dengan ord(σ) = p. (3) Dalam S_p, orde permutasi adalah KPK dari panjang siklus-siklus lepasnya; karena ord(σ) = p prima dan panjang setiap siklus ≤ p, σ harus terdiri atas tepat satu siklus berpanjang p (tak mungkin produk dua siklus kecil).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 5 dan f(x) = x⁵ − 4x + 2 ∈ ℚ[x] (tak-tereduksi menurut Eisenstein p = 2), 5 | |Gal(f)|, sehingga pasti ada σ ∈ Gal(f) yang bertindak sebagai siklus-5 seperti (1 2 3 4 5) pada kelima akarnya, tanpa perlu menghitung rumus akar. Latihan: Untuk p = 3, daftarkan semua subgrup transitif di S₃ dan tunjukkan setiap subgrup transitif S₃ pasti mengandung 3-siklus (jadi Gal(f) hanya mungkin A₃ atau S₃).</p>
<h4>Batas Cakupan</h4><p>Khusus untuk derajat prima p.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 12B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Menggeneralisasi argumen Teorema Cauchy ke derajat komposit seperti n = 4 (yang salah karena 4 | 4 tidak memaksa ada elemen berorde 4).</p>
</details>
<details>
<summary><h3>D. Konjugasi kompleks pada polinomial real sebagai transposisi</h3></summary>
<p><strong>Catatan:</strong> jika f(x) ∈ ℝ[x] punya tepat 2 akar non-real dan sisanya real, konjugasi kompleks pada E ⊂ ℂ bertindak tepat sebagai satu transposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan pembatasan konjugasi kompleks pada medan pemecah f(x) ∈ ℚ[x] sebagai permutasi berorde 2 di S_n.</p>
<h4>Poin bahasan</h4><p>• Aksi konjugasi kompleks z ↦ z̄ menambatkan seluruh akar real; • pasangan akar konjugat (z, z̄) membentuk transposisi (i j); • kasus tepat 2 akar kompleks memberi transposisi tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk f(x) ∈ ℚ[x] ⊂ ℝ[x] dengan medan pemecah E ⊂ ℂ, konjugasi kompleks τ(z) = z̄ memetakan akar f ke akar f dan E ke E, sehingga τ|_E ∈ Gal(E/ℚ).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan akar f(x) di ℂ menjadi r akar real α₁, …, α_r dan s pasang akar kompleks konjugat (β_k, β̄_k) dengan n = r + 2s. (2) Karena τ menambatkan ℝ, τ(α_i) = α_i ∀ akar real. (3) ∀ pasangan konjugat tak-real, τ menukar β_k ↔ β̄_k, membentuk s transposisi lepas. (4) Jika s = 1 (tepat 2 akar kompleks, yaitu n − 2 akar real), τ|_E bertindak sebagai tepat satu transposisi di S_n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial f(x) = x³ − 2 ∈ ℚ[x] punya 1 akar real (∛2) dan 2 akar kompleks (ω∛2, ω²∛2). Pembatasan konjugasi kompleks τ|_E menambatkan ∛2 dan menukar ω∛2 ↔ ω²∛2, memberi transposisi (2 3) ∈ S₃. Latihan: Tentukan dekomposisi siklus konjugasi kompleks untuk f(x) = x⁴ − 2 ∈ ℚ[x] (yang punya 2 akar real ±⁴√2 dan 2 akar imajiner ±i⁴√2).</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk submedan ℂ atas submedan ℝ (seperti ℚ).</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 12C sebagai sumber transposisi. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Artin, Algebra Ed. 2 (2011), Bab 16 §16.12.</p>
<h4>Kesalahan umum</h4><p>Menganggap polinomial berakar kompleks selalu memberi satu transposisi saja.</p>
</details>
<details>
<summary><h3>E. Batas informasi parsial sebelum menyimpulkan struktur grup</h3></summary>
<p><strong>Catatan:</strong> mengetahui derajat n, ketaktereduksian, atau jumlah akar real saja tidak selalu cukup menentukan kelas isomorfisme Gal(f) tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kasus di mana data awal polinomial masih menyisakan beberapa kandidat grup Galois sehingga perlu uji tambahan (diskriminan atau resolven).</p>
<h4>Poin bahasan</h4><p>• Kasus kubik tak-tereduksi: A₃ versus S₃ dipisahkan oleh diskriminan Δ; • kasus kuartik tak-tereduksi: 5 subgrup transitif S₄ (C₄, V₄, D₄, A₄, S₄); • contoh kuartik dengan 2 akar real dan 2 tak-real (D₄ vs S₄).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk polinomial tak-tereduksi berderajat 4, himpunan subgrup transitif S₄ hingga konjugasi terdiri dari 5 kandidat: ℤ/4ℤ, V₄, D₄ (berorde 8), A₄ (berorde 12), dan S₄ (berorde 24).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah diskriminan Δ = ∏_{i ≠ j} (α_i − α_j)² kuadrat di F: Gal(f) ⊆ A_n ⇔ √Δ ∈ F. (2) Periksa jumlah akar real: jika berderajat 4 dengan 2 akar real dan 2 kompleks, konjugasi kompleks berupa satu transposisi, sehingga A₄ dan V₄ tersingkir (semua permutasinya genap, tak memuat transposisi), demikian pula ℤ/4ℤ (elemen berorde 2-nya ialah kuadrat 4-siklus yang berupa produk dua transposisi lepas, juga genap); tersisa D₄ atau S₄. (3) Untuk memisahkan D₄ dan S₄ pada kuartik, uji ketereduksian kubik resolven.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dua kuartik x⁴ − 2 dan x⁴ − x − 1 keduanya tak-tereduksi atas ℚ dan sama-sama punya tepat 2 akar real dan 2 akar kompleks (sehingga konjugasi memberi satu transposisi). Namun untuk x⁴ − 2, Gal = D₄ (berorde 8, kubik resolven tereduksi), sementara x⁴ − x − 1 punya Gal = S₄ (berorde 24, kubik resolven tak-tereduksi). Latihan: Jelaskan mengapa f(x) = x³ − 3x + 1 (Δ = 81 = 9²) dan g(x) = x³ − 2 (Δ = −108) keduanya kubik tak-tereduksi atas ℚ namun grup Galoisnya berbeda.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 12 dengan batas kehati-hatian.</p>
<h4>Keterkaitan</h4><p>Menahan penyimpulan terburu-buru dari Bab 12A–12D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Artin, Algebra Ed. 2 (2011), Bab 16 §16.8–16.9.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan Gal(f) = S₄ hanya dari fakta f tak-tereduksi berderajat 4 dan punya 2 akar real tanpa memeriksa kubik resolven.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Grup terselesaikan sebagai bekal kriteria radikal</h2></summary>
<p><strong>Catatan:</strong> Batas: membangun teori grup terselesaikan (solvable groups) berhingga yang perlu dalam kriteria keterselesaian oleh radikal: sifat tertutup pada subgrup, hasil bagi, ekstensi, pemurnian ke faktor prima siklik, dan ketidakselesaian A₅ serta S₅. Teori deret komposisi umum berada pada buku Teori Grup (Buku 13–14).</p>
<details>
<summary><h3>A. Ketertutupan sifat terselesaikan pada subgrup</h3></summary>
<p><strong>Catatan:</strong> jika G punya deret normal berfaktor abelian, mengiriskan deret itu dengan subgrup H ≤ G memberi deret subnormal berfaktor abelian untuk H.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan setiap subgrup H dari grup terselesaikan G juga ialah grup terselesaikan.</p>
<h4>Poin bahasan</h4><p>• Definisi deret terselesaikan 1 = G₀ ⊴ G₁ ⊴ … ⊴ G_k = G dengan G_{i+1}/G_i abelian; • konstruksi H_i = H ∩ G_i; • penyematan H_{i+1}/H_i ↪ G_{i+1}/G_i.</p>
<h4>Definisi &amp; notasi</h4><p>Grup G disebut terselesaikan jika terdapat deret subnormal 1 = G₀ ⊴ G₁ ⊴ … ⊴ G_k = G sehingga setiap faktor hasil bagi G_{i+1}/G_i bersifat abelian.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Untuk H ≤ G, bentuk deret H_i = H ∩ G_i sehingga 1 = H₀ ≤ H₁ ≤ … ≤ H_k = H. (2) Periksa normalitas: karena G_i ⊴ G_{i+1} dan H_{i+1} ≤ G_{i+1}, maka H_i = H_{i+1} ∩ G_i ⊴ H_{i+1}. (3) Terapkan Teorema Isomorfisme Kedua: H_{i+1} / (H_{i+1} ∩ G_i) ≅ (H_{i+1} G_i) / G_i ≤ G_{i+1} / G_i. (4) Karena subgrup dari grup abelian selalu abelian, setiap H_{i+1}/H_i abelian, jadi H terselesaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada S₄ yang terselesaikan via 1 ⊴ V₄ ⊴ A₄ ⊴ S₄ (faktor V₄, ℤ/3ℤ, ℤ/2ℤ), ambil subgrup H = D₄ berorde 8. Irisannya memberi 1 ⊴ H ∩ V₄ (= V₄) ⊴ H ∩ A₄ (= C₂ atau V₄) ⊴ D₄ dengan seluruh faktor berorde ≤ 2 sehingga abelian. Latihan: Tunjukkan bahwa untuk grup kuaternion Q₈ ≤ G yang terselesaikan (atau langsung pada Q₈), setiap subgrup Q₈ terselesaikan.</p>
<h4>Batas Cakupan</h4><p>Khusus penurunan ke subgrup; penurunan ke grup hasil bagi dan ekstensi dibahas di Bab 13B–13C.</p>
<h4>Keterkaitan</h4><p>Memulai bekal teori grup untuk Bab 15–17. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7 &amp; Bab 3 §3.4; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Mengira deret G_i harus semuanya normal di G penuh.</p>
</details>
<details>
<summary><h3>B. Ketertutupan sifat terselesaikan pada citra homomorfik dan hasil bagi</h3></summary>
<p><strong>Catatan:</strong> memproyeksikan deret terselesaikan G melalui homomorfisme surjektif φ : G → Ḡ menjaga normalitas dan keabelianan faktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan setiap grup hasil bagi G/N (dan setiap citra homomorfik) dari grup terselesaikan G bersifat terselesaikan.</p>
<h4>Poin bahasan</h4><p>• Proyeksi Ḡ_i = π(G_i) = (G_i N)/N untuk N ⊴ G; • bukti Ḡ_i ⊴ Ḡ_{i+1}; • surjektivitas G_{i+1}/G_i ↠ Ḡ_{i+1}/Ḡ_i menjamin faktor abelian.</p>
<h4>Definisi &amp; notasi</h4><p>Diberikan grup terselesaikan G dengan deret 1 = G₀ ⊴ … ⊴ G_k = G dan homomorfisme surjektif π : G → G/N (dengan N ⊴ G).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Definisikan Ḡ_i = π(G_i) ≤ G/N sehingga 1 = Ḡ₀ ≤ Ḡ₁ ≤ … ≤ Ḡ_k = G/N. (2) Karena π surjektif dan G_i ⊴ G_{i+1}, citra menjaga normalitas: Ḡ_i ⊴ Ḡ_{i+1}. (3) Definisikan ψ : G_{i+1} → Ḡ_{i+1}/Ḡ_i dengan komposisi G_{i+1} → Ḡ_{i+1} ↠ Ḡ_{i+1}/Ḡ_i; karena G_i ⊆ ker(ψ), ψ turun menjadi epimorfisme G_{i+1}/G_i ↠ Ḡ_{i+1}/Ḡ_i. (4) Citra homomorfik dari grup abelian adalah abelian, sehingga G/N terselesaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: S₄ terselesaikan dan punya subgrup normal V₄; proyeksi melalui S₄ → S₄/V₄ ≅ S₃ mengubah deret 1 ⊴ V₄ ⊴ A₄ ⊴ S₄ menjadi 1 ⊴ A₃ ⊴ S₃ dengan faktor ℤ/3ℤ dan ℤ/2ℤ, memverifikasi S₃ terselesaikan. Latihan: Jika S₅ terbukti tak-terselesaikan (Bab 13E), gunakan Bab 13B untuk membuktikan tak ada subgrup normal N ⊴ S₆ sehingga S₆/N ≅ S₅ atau lebih sederhana: buktikan grup yang memproyeksi surjektif ke S₅ mustahil terselesaikan.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk G berhingga maupun tak-berhingga, tetapi dalam aplikasi Galois buku ini seluruh grup berhingga.</p>
<h4>Keterkaitan</h4><p>Berpasangan dengan Bab 13A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Lang, Algebra Ed. 3 (2002), Bab I §8 &amp; Bab VI §7.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa hasil bagi abelian juga ialah sifat yang diwariskan oleh epimorfisme grup, sehingga tak perlu memverifikasi ukuran faktor satu per satu.</p>
</details>
<details>
<summary><h3>C. Ekstensi oleh grup terselesaikan tetap terselesaikan</h3></summary>
<p><strong>Catatan:</strong> jika N ⊴ G dan kedua pihak N serta G/N terselesaikan, penyambungan kedua deret memberi deret terselesaikan untuk G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan sifat ekstensi: jika N ⊴ G dengan N dan G/N keduanya terselesaikan, maka G terselesaikan.</p>
<h4>Poin bahasan</h4><p>• Angkat deret di G/N kembali ke G lewat Teorema Korespondensi ke-4; • sambung dengan deret N di bagian bawah; • aplikasi induksi pada menara ekstensi.</p>
<h4>Definisi &amp; notasi</h4><p>Diketahui N ⊴ G dengan deret terselesaikan 1 = N₀ ⊴ … ⊴ N_r = N serta deret terselesaikan 1 = Q₀ ⊴ … ⊴ Q_s = G/N.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Gunakan peta proyeksi π : G → G/N dan Teorema Korespondensi untuk mengangkat setiap Q_j menjadi H_j = π⁻¹(Q_j) dengan N = H₀ ⊴ H₁ ⊴ … ⊴ H_s = G. (2) Menurut Teorema Isomorfisme Ketiga, H_{j+1}/H_j ≅ Q_{j+1}/Q_j yang abelian. (3) Rangkaikan kedua deret: 1 = N₀ ⊴ … ⊴ N_r = N = H₀ ⊴ H₁ ⊴ … ⊴ H_s = G. (4) Semua faktor dalam deret gabungan abelian, sehingga G terselesaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Grup S₄ punya N = V₄ (abelian, jadi terselesaikan) dan S₄/V₄ ≅ S₃ (punya A₃ ⊴ S₃ berfaktor ℤ/3ℤ dan ℤ/2ℤ, jadi terselesaikan). Penyambungan memberi deret 1 ⊴ V₄ ⊴ A₄ ⊴ S₄, membuktikan S₄ terselesaikan. Latihan: Buktikan bahwa setiap p-grup berhingga G (berorde p^k) bersifat terselesaikan dengan induksi pada k memakai fakta pusat Z(G) ≠ 1.</p>
<h4>Batas Cakupan</h4><p>Hanya membuktikan sifat ekstensi grup.</p>
<h4>Keterkaitan</h4><p>Melengkapi sifat tertutup terselesaikan bersama Bab 13A–13B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Lang, Algebra Ed. 3 (2002), Bab I §8.</p>
<h4>Kesalahan umum</h4><p>Mencoba mengklaim G terselesaikan hanya dari N terselesaikan saja tanpa memeriksa bahwa hasil bagi G/N juga terselesaikan.</p>
</details>
<details>
<summary><h3>D. Pemurnian deret menjadi faktor siklik berorde prima</h3></summary>
<p><strong>Catatan:</strong> untuk grup berhingga, setiap faktor abelian G_{i+1}/G_i dapat dipecah lebih lanjut menjadi deret faktor siklik berorde prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan grup berhingga G terselesaikan jika dan hanya jika G punya deret subnormal dengan seluruh faktor siklik berorde prima.</p>
<h4>Poin bahasan</h4><p>• Pemecahan grup abelian berhingga menjadi rantai berorde prima; • pengangkatan subgrup dari faktor G_{i+1}/G_i ke antara G_i dan G_{i+1}; • peran sentral faktor prima pada Teorema Resolven Bab 16–17.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk grup berhingga G, pernyataan (1) G terselesaikan (faktor abelian) ekuivalen dengan (2) terdapat 1 = H₀ ⊴ H₁ ⊴ … ⊴ H_m = G sehingga setiap H_{j+1}/H_j ≅ ℤ/p_jℤ dengan p_j bilangan prima.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Arah (2) ⇒ (1) jelas karena setiap ℤ/p_jℤ abelian. (2) Arah (1) ⇒ (2): ambil satu langkah abelian A = G_{i+1}/G_i. Jika |A| ≥ 2, pilih pembagi prima p | |A|; menurut Teorema Cauchy, A punya elemen a berorde p sehingga ⟨a⟩ ⊴ A berorde p. (3) Ulangi pada hasil bagi A/⟨a⟩ hingga habis (induksi pada |A|) untuk mendapat rantai 1 = A₀ ⊴ A₁ ⊴ … ⊴ A_t = A berfaktor ℤ/p_jℤ. (4) Angkat setiap A_s kembali ke antara G_i dan G_{i+1}.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada V₄ = ℤ/2ℤ × ℤ/2ℤ berorde 4, faktor abelian V₄ dalam deret S₄ (1 ⊴ V₄ ⊴ A₄ ⊴ S₄) dipecah memakai ⟨(1 2)(3 4)⟩ ⊴ V₄ menjadi deret berfaktor prima: 1 ⊴ ⟨(1 2)(3 4)⟩ ⊴ V₄ ⊴ A₄ ⊴ S₄ dengan faktor berurutan ℤ/2ℤ, ℤ/2ℤ, ℤ/3ℤ, ℤ/2ℤ. Latihan: Susun deret subnormal berfaktor prima untuk grup siklik ℤ/12ℤ dan untuk grup dihedral D₄.</p>
<h4>Batas Cakupan</h4><p>Syarat G berhingga wajib ada.</p>
<h4>Keterkaitan</h4><p>Mengubah definisi umum Bab 13A–13C menjadi bentuk faktor prima yang perlu tepat untuk Bab 16 dan Bab 17B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.12.</p>
<h4>Kesalahan umum</h4><p>Mengira faktor prima harus bernilai sama atau urutannya unik (padahal hanya himpunan multi-faktornya yang unik menurut Jordan-Hölder).</p>
</details>
<details>
<summary><h3>E. Kontras grup S₄ terselesaikan dengan ketidakselesaian A₅ dan S₅</h3></summary>
<p><strong>Catatan:</strong> untuk n ≥ 5, A_n sederhana tak-abelian sehingga tak-terselesaikan, dan karena A₅ ≤ S₅, S₅ juga tak-terselesaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan A₅ dan S₅ tak-terselesaikan (kontras dengan S₄), sebagai penghalang aljabar di balik ketiadaan rumus radikal kuintik.</p>
<h4>Poin bahasan</h4><p>• Kesederhanaan A₅ (berorde 60, kelas konjugasi berukuran 1, 12, 12, 15, 20); • bukti tak ada subgrup normal sejati di A₅; • implikasi ke S₅ dan S_n (n ≥ 5) melalui Bab 13A.</p>
<h4>Definisi &amp; notasi</h4><p>Grup alternating A₅ berorde 5!/2 = 60 punya kelas konjugasi berukuran 1 (identitas), 15 (produk dua transposisi), 20 (3-siklus), 12 (5-siklus tipe I), dan 12 (5-siklus tipe II).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Untuk membuktikan A₅ sederhana: setiap subgrup normal N ⊴ A₅ ialah gabungan beberapa kelas konjugasi (memuat 1) dengan |N| membagi 60. (2) Cek penjumlahan 1 + subset dari {12, 12, 15, 20}: satu-satunya jumlah yang membagi 60 hanyalah 1 dan 60. (3) Jadi A₅ sederhana; karena A₅ tak-abelian, satu-satunya deret subnormalnya adalah 1 ⊴ A₅ dengan faktor A₅ tak-abelian, sehingga A₅ tak-terselesaikan. (4) Karena A₅ ≤ S_n ∀ n ≥ 5, kontrapositif Bab 13A memaksa S_n (n ≥ 5) tak-terselesaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan |A₄| = 12 (punya subgrup normal V₄ berukuran 1 + 3 = 4 yang membagi 12, sehingga A₄ terselesaikan) dengan |A₅| = 60 (kombinasi 1 + 15 = 16 ∤ 60, 1 + 20 = 21 ∤ 60, 1 + 12 = 13 ∤ 60, 1 + 12 + 15 = 28 ∤ 60). Latihan: Verifikasi semua 16 kombinasi jumlah kelas konjugasi {1} ∪ S (S ⊆ {12, 12, 15, 20}) untuk memastikan hanya 1 dan 60 yang membagi 60.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 13A (subgrup grup terselesaikan wajib terselesaikan). Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 4 §4.6 &amp; Bab 14 §14.7; Judson, Abstract Algebra (2024), Bab 23 §23.3.</p>
<h4>Kesalahan umum</h4><p>Mengira A₅ tak-terselesaikan hanya karena A₅ tak-abelian.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Menara radikal dan akar satuan</h2></summary>
<p><strong>Catatan:</strong> Batas: mendefinisikan ekstensi radikal sederhana, menara radikal berhingga, peran akar satuan ke-n (ekstensi siklotomik), serta ketidaksamaan antara ekstensi radikal dan perluasan normal. Analisis hanya untuk medan berkarakteristik 0 (atau char(F) ∤ n); kasus char(F) | n (ekstensi Artin-Schreier) di luar cakupan buku ini.</p>
<details>
<summary><h3>A. Definisi ekstensi radikal dan menara radikal</h3></summary>
<p><strong>Catatan:</strong> elemen α berada dalam ekstensi radikal atas F bila ada rantai F = K₀ ⊂ K₁ ⊂ … ⊂ K_m dengan setiap K_{i+1} = K_i(α_i) dan α_i^{n_i} ∈ K_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan ekstensi radikal sederhana, menara radikal, dan arti tepat dari persamaan polinomial yang dapat diselesaikan oleh radikal.</p>
<h4>Poin bahasan</h4><p>• Definisi ekstensi radikal sederhana K_{i+1} = K_i(α_i) dengan α_i^{n_i} ∈ K_i; • definisi menara radikal dan perluasan radikal; • arti f(x) ∈ F[x] terselesaikan oleh radikal (medan pemecah E ⊆ L untuk suatu L radikal atas F).</p>
<h4>Definisi &amp; notasi</h4><p>Perluasan L/F disebut ekstensi radikal jika terdapat menara medan F = K₀ ⊆ K₁ ⊆ … ⊆ K_m = L sehingga ∀ i, K_{i+1} = K_i(α_i) dengan α_i^{n_i} ∈ K_i untuk suatu bilangan n_i ≥ 1. Polinomial f(x) ∈ F[x] disebut terselesaikan oleh radikal jika medan pemecahnya E termuat di suatu ekstensi radikal L/F.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Periksa bahwa tiap langkah cukup berbentuk penambahan akar ke-n_i suatu elemen di medan sebelumnya (bukan akar pangkat bertingkat sekaligus tanpa tahap antara). (2) Pastikan syarat bagi polinomial f(x): tak harus medan pemecah E sendiri berbentuk menara radikal, cukup E ⊆ L untuk suatu menara radikal L/F. (3) Reduksi pangkat n_i: tanpa mengurangi keumuman, setiap n_i boleh diambil prima karena α^{pq} ∈ K dapat dipecah menjadi dua tahap β = α^q (β^p ∈ K) dan α (α^q = β ∈ K(β)).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Solusi x³ − 3x − 1 = 0 memakai rumus Cardano melibatkan √(−3) dan ∛((1 + i√3)/2); keduanya masuk dalam menara ℚ ⊂ ℚ(i√3) ⊂ ℚ(i√3, α) dengan (i√3)² = −3 ∈ ℚ dan α³ = (1 + i√3)/2 ∈ ℚ(i√3), walau √(−3) ∉ ℚ(cos(2π/9)) = E! Jadi E ⊂ L radikal meski E sendiri bukan menara radikal murni atas ℝ (casus irreducibilis). Latihan: Susun menara radikal eksplisit dari ℚ yang memuat x = √(2 + ∛(5 − √3)).</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan char(F) = 0; penempatan akar satuan ke dalam menara dibahas pada Bab 14B–14C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori grup Bab 13 dengan bahasa perluasan medan. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Menuntut medan pemecah E itu sendiri sama persis dengan menara radikal L.</p>
</details>
<details>
<summary><h3>B. Akar satuan ke-n sebagai langkah radikal dengan grup Galois abelian</h3></summary>
<p><strong>Catatan:</strong> penambahan ζ_n memenuhi ζ_n^n = 1 ∈ F, sehingga otomatis radikal dan sekaligus membentuk ekstensi Galois ber-grup abelian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan perluasan siklotomik F(ζ_n)/F sekaligus bersifat radikal dan ekstensi Galois dengan grup Galois subgrup dari (ℤ/nℤ)^× (sehingga abelian).</p>
<h4>Poin bahasan</h4><p>• Definisi ζ_n akar primitif ke-n dari 1; • status radikal (ζ_n^n = 1 ∈ F); • penyematan Gal(F(ζ_n)/F) ↪ (ℤ/nℤ)^× yang selalu abelian.</p>
<h4>Definisi &amp; notasi</h4><p>Elemen ζ_n ∈ F̄ adalah akar satuan primitif ke-n jika ζ_n^n = 1 dan ζ_n^d ≠ 1 ∀ 1 ≤ d ≤ n − 1. Perluasan F(ζ_n)/F ialah medan pemecah x^n − 1 atas F.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Sifat radikal: karena ζ_n^n = 1 ∈ F, langkah F ⊆ F(ζ_n) adalah ekstensi radikal sederhana. (2) Sifat Galois (saat char(F) ∤ n): turunan (x^n − 1)' = n x^{n−1} hanya berakar 0, jadi FPB(x^n − 1, n x^{n−1}) = 1; maka F(ζ_n) medan pemecah polinomial dapat dipisahkan, jadi Galois. (3) Setiap σ ∈ Gal(F(ζ_n)/F) memetakan ζ_n ↦ ζ_n^{a(σ)} untuk suatu a(σ) ∈ (ℤ/nℤ)^×; peta σ ↦ a(σ) mod n adalah homomorfisme injektif ke grup abelian (ℤ/nℤ)^×.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk F = ℚ dan n = 8, x⁸ − 1 terpecah di ℚ(ζ₈) berderajat φ(8) = 4, dengan grup Galois berbenam isomorfik ke (ℤ/8ℤ)^× = {1, 3, 5, 7} ≅ V₄ (abelian). Untuk F = ℚ(√2) dan n = 8, karena √2 = ζ₈ + ζ₈⁻¹ ∈ ℚ(ζ₈), maka [ℚ(ζ₈) : ℚ(√2)] = 2 dan grup Galoisnya hanyalah subgrup berorde 2 dari (ℤ/8ℤ)^×. Latihan: Buktikan bahwa untuk F = ℚ(i) dan n = 4, F(ζ₄) = F, dan tentukan citra Gal(ℚ(ζ₅)/ℚ) di (ℤ/5ℤ)^×.</p>
<h4>Batas Cakupan</h4><p>Memerlukan char(F) ∤ n agar x^n − 1 dapat dipisahkan (selalu terpenuhi di char(F) = 0).</p>
<h4>Keterkaitan</h4><p>Memakai penyematan automorfisme pada generator Bab 1C dan abelianitas. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.5; Artin, Algebra Ed. 2 (2011), Bab 16 §16.10.</p>
<h4>Kesalahan umum</h4><p>Mengira Gal(F(ζ_n)/F) selalu isomorfik penuh ke (ℤ/nℤ)^×.</p>
</details>
<details>
<summary><h3>C. Langkah radikal x^n − a ketika akar satuan sudah tersedia</h3></summary>
<p><strong>Catatan:</strong> jika ζ_n ∈ K dan α^n = a ∈ K, semua akar x^n − a adalah ζ_n^k α ∈ K(α), sehingga K(α)/K langsung Galois dengan grup siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan jika K sudah memuat ζ_n, maka K(α)/K (dengan α^n = a ∈ K) otomatis ialah ekstensi Galois dengan grup Galois siklik berorde membagi n.</p>
<h4>Poin bahasan</h4><p>• Faktorisasi x^n − a = ∏_{k=0}^{n−1} (x − ζ_n^k α) di K(α); • peta σ ↦ σ(α)/α ∈ ⟨ζ_n⟩; • bukti injektivitas dan sifat siklik Gal(K(α)/K).</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan K memuat akar satuan primitif ke-n ζ_n (dengan char(K) ∤ n) dan α ∈ K̄ memenuhi α^n = a ∈ K \ {0}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Verifikasi normalitas dan keterpisahan: seluruh n akar x^n − a adalah α, ζ_n α, …, ζ_n^{n−1} α (berbeda semua karena char(K) ∤ n), dan semuanya berada di K(α) karena ζ_n ∈ K; maka K(α) medan pemecah polinomial dapat dipisahkan x^n − a, sehingga K(α)/K Galois. (2) ∀ σ ∈ Gal(K(α)/K), (σ(α)/α)^n = σ(α^n)/α^n = a/a = 1, sehingga σ(α) = ζ_n^{c(σ)} α. (3) Definisikan χ : Gal(K(α)/K) → ⟨ζ_n⟩ oleh χ(σ) = σ(α)/α; cek χ(σ ∘ τ) = σ(τ(α))/α = σ(ζ_n^{c(τ)} α)/α = ζ_n^{c(τ)} (σ(α)/α) = χ(τ)χ(σ) (karena ζ_n ∈ K, σ(ζ_n) = ζ_n!). (4) χ injektif (Bab 1C), sehingga Gal(K(α)/K) isomorfik ke subgrup dari grup siklik ⟨ζ_n⟩, jadi siklik berorde d | n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk K = ℚ(ω) dan α = ∛2 (α³ = 2 ∈ K), karena ω = ζ₃ ∈ K, perluasan K(∛2) adalah medan pemecah x³ − 2 atas K dengan Gal(K(∛2)/K) = ⟨r⟩ ≅ ℤ/3ℤ (siklik berorde 3 | 3). Untuk K = ℚ(i) dan α = √(1 + i), χ memetakan Gal ke subgrup ⟨i⟩ berorde 4 atau 2. Latihan: Jika K = ℚ(i) dan α = ⁴√(−4) = 1 + i, hitung orde Gal(K(α)/K) dan buktikan tetap membagi 4.</p>
<h4>Batas Cakupan</h4><p>Memerlukan ζ_n ∈ K! Tanpa ζ_n ∈ K, langkah (3) σ(ζ_n) = ζ_n gagal dan perluasan bisa tak-normal.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan inti teori Kummer dan digunakan langsung pada Bab 15C dan Bab 16A–16E. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.11.</p>
<h4>Kesalahan umum</h4><p>Menganggap K(α)/K otomatis Galois siklik tanpa memastikan ζ_n sudah berada di medan dasar K.</p>
</details>
<details>
<summary><h3>D. Perluasan radikal belum tentu normal jika akar satuan absen</h3></summary>
<p><strong>Catatan:</strong> langkah radikal sederhana seperti ℚ(∛2)/ℚ tak-normal karena ℚ tidak memuat ω = ζ₃.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan mengapa sebuah menara radikal belum tentu normal dan bagaimana memperbaikinya menjadi penutup normal radikal.</p>
<h4>Poin bahasan</h4><p>• Contoh ℚ(∛2)/ℚ dan ℚ(∜2)/ℚ yang radikal namun tak-normal; • kegagalan rumus χ(στ) = χ(σ)χ(τ) tanpa ζ_n ∈ K; • peran penutup normal (Galois closure).</p>
<h4>Definisi &amp; notasi</h4><p>Meskipun α^n = a ∈ F, perluasan F(α)/F tak wajib normal atas F jika polinomial x^n − a punya akar di luar F(α), terutama bila F tidak memuat ζ_n.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Uji F = ℚ, α = ∛2: ℚ(∛2) adalah ekstensi radikal sederhana ((∛2)³ = 2 ∈ ℚ), tetapi ℚ(∛2) ⊂ ℝ tidak memuat ω∛2 sehingga tak-normal atas ℚ. (2) Uji F = ℚ, α = ⁴√2: ℚ(⁴√2) tak-normal karena i⁴√2 ∉ ℝ. (3) Catat mekanisme perbaikan: gabungkan dengan akar satuan ζ_n di awal menara dan tambahkan semua konjugat radikal σ(α) di tahap berikutnya (dibahas di Bab 15A–15B).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk α = √(1 + √2) atas ℚ, menara ℚ ⊂ ℚ(√2) ⊂ ℚ(√(1 + √2)) bersifat radikal, namun ℚ(√(1 + √2)) ⊂ ℝ tak-normal karena akar konjugatnya √(1 − √2) bernilai imajiner murni sehingga tidak berada di medan tersebut. Latihan: Tunjukkan bahwa untuk α = √(2 + √2), semua konjugatnya bernilai real tetapi periksalah apakah √(2 − √2) berada di ℚ(√(2 + √2)).</p>
<h4>Batas Cakupan</h4><p>Hanya mendiagnosis masalah ketaknormalan menara radikal.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas Bab 14C sekaligus memotivasi langkah prasyarat di Bab 15A–15B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Lang, Algebra Ed. 3 (2002), Bab VI §7.</p>
<h4>Kesalahan umum</h4><p>Mengira setiap ekstensi radikal otomatis Galois atau setiap langkah menara radikal otomatis memberi grup Galois siklik.</p>
</details>
<details>
<summary><h3>E. Akar radikal berganda dan konjugat dalam penutupan radikal</h3></summary>
<p><strong>Catatan:</strong> jika E ⊆ L dengan L radikal atas F, penutup normal L̃ dari L tetap ialah ekstensi radikal atas F karena konjugat elemen radikal juga radikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan jika β^n ∈ K dan σ suatu pembenaman, maka (σ(β))^n = σ(β^n) ∈ σ(K), sehingga gabungan konjugat menara radikal tetap radikal.</p>
<h4>Poin bahasan</h4><p>• Sifat radikal di bawah pembenaman: σ(K(β)) = σ(K)(σ(β)); • kompositum dua ekstensi radikal tetap radikal; • jembatan menuju penutup Galois radikal L̃ di Bab 15.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan L/F ekstensi radikal dengan menara F = K₀ ⊂ K₁ ⊂ … ⊂ K_m = L (K_{i+1} = K_i(α_i), α_i^{n_i} ∈ K_i), dan σ : L → F̄ suatu F-pembenaman.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) ∀ tahap i, terapkan σ: σ(K_{i+1}) = σ(K_i)(σ(α_i)) dengan (σ(α_i))^{n_i} = σ(α_i^{n_i}) ∈ σ(K_i), jadi σ(L)/F juga menara radikal. (2) Jika L₁/F dan L₂/F keduanya radikal dengan menara masing-masing, tempelkan menara L₂ di atas L₁ sehingga kompositum L₁L₂ tetap radikal atas F: L₁ ⊂ L₁(β₁) ⊂ … ⊂ L₁L₂. (3) Induksi atas himpunan berhingga pembenaman σ₁, …, σ_k : L → F̄ menyimpulkan kompositum L̃ = ∏_j σ_j(L) adalah ekstensi Galois sekaligus radikal atas F.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk L = ℚ(∛2), tiga pembenamannya ke ℂ mengirim L ke ℚ(∛2), ℚ(ω∛2), dan ℚ(ω²∛2). Kompositumnya L̃ = ℚ(∛2, ω∛2, ω²∛2) = ℚ(∛2, ω) dapat dibangun oleh menara radikal ℚ ⊂ ℚ(∛2) ⊂ ℚ(∛2, ω∛2) yang sekaligus Galois atas ℚ. Latihan: Susun menara radikal eksplisit untuk penutup normal dari L = ℚ(√(1 + √2)) di ℂ.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 14.</p>
<h4>Keterkaitan</h4><p>Menyiapkan bahan untuk konstruksi penutup radikal normal pada Bab 15A–15B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Menganggap penutup normal L̃ dari menara radikal tidak lagi berbentuk menara radikal.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Arah perlu kriteria keterselesaian radikal</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan arah perlu Teorema Galois: jika polinomial f(x) ∈ F[x] (char(F) = 0) terselesaikan oleh radikal, maka grup Galoisnya Gal(E/F) haruslah grup terselesaikan. Arah sebaliknya (cukup) dibuktikan di Bab 16–17.</p>
<details>
<summary><h3>A. Memasang akar satuan bersama di dasar menara</h3></summary>
<p><strong>Catatan:</strong> menyisipkan ζ_N (dengan N = KPK(n₁, …, n_m)) di awal menara menjamin seluruh langkah radikal berikutnya berlangsung di atas medan yang sudah punya akar satuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonstruksi perluasan awal F' = F(ζ_N) yang memuat semua akar satuan yang perlu sepanjang menara radikal L/F.</p>
<h4>Poin bahasan</h4><p>• Definisi N = KPK(n₁, …, n_m) dari semua pangkat radikal menara; • perluasan siklotomik pertama F ⊆ F(ζ_N); • sifat Galois abelian Gal(F(ζ_N)/F).</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan E ⊆ L dengan L radikal atas F melalui menara F = K₀ ⊂ K₁ ⊂ … ⊂ K_m = L di mana α_i^{n_i} ∈ K_i. Tetapkan N = KPK(n₁, …, n_m).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Tambahkan akar satuan primitif ke-N, ζ_N, tepat di langkah pertama: K'₀ = F(ζ_N). (2) Menurut Bab 14B, F(ζ_N)/F adalah ekstensi Galois dengan grup Gal(F(ζ_N)/F) abelian (subgrup (ℤ/Nℤ)^×). (3) Karena setiap n_i | N, maka ζ_{n_i} = ζ_N^{N/n_i} ∈ F(ζ_N) ⊆ K'_i untuk seluruh tahap berikutnya. (4) Setiap tahap lanjutan K'_i = F(ζ_N, α₁, …, α_i) tetap memenuhi α_i^{n_i} ∈ K'_{i−1}.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menara ℚ ⊂ ℚ(√2) ⊂ ℚ(√2, ∛(1 + √2)), pangkat radikalnya adalah n₁ = 2 dan n₂ = 3, sehingga N = KPK(2, 3) = 6 dan ζ₆ = (1 + i√3)/2 (sebenarnya ζ₃ sudah cukup untuk memuat ±1 dan ω). Langkah pertama ℚ ⊂ ℚ(ω) bersifat Galois dengan grup ℤ/2ℤ (abelian). Latihan: Tentukan N dan derajat [ℚ(ζ_N) : ℚ] untuk menara berlangkah pangkat 2, 3, dan 4.</p>
<h4>Batas Cakupan</h4><p>Memerlukan char(F) = 0 (atau char(F) ∤ N) agar x^N − 1 dapat dipisahkan dan ζ_N primitif berorde N.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 14B dan Bab 14E. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Lang, Algebra Ed. 3 (2002), Bab VI §7.</p>
<h4>Kesalahan umum</h4><p>Memasang ζ_{n_i} secara terpisah di tengah menara sehingga F(ζ_N)/F tidak lagi berada rapi di satu blok abelian awal.</p>
</details>
<details>
<summary><h3>B. Menyertakan seluruh konjugat radikan agar setiap tahap tetap normal</h3></summary>
<p><strong>Catatan:</strong> mengganti α_i dengan seluruh himpunan konjugatnya {σ(α_i)} di bawah pembenaman menjaga bentuk radikal dan membuat menara total L̃/F Galois.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodifikasi menara F(ζ_N) = K'₀ ⊂ … ⊂ K'_m menjadi menara L̃/F yang tetap radikal namun sekarang juga bersifat normal (Galois) atas F.</p>
<h4>Poin bahasan</h4><p>• Penggunaan penutup normal L̃ dari Bab 14E; • pelacakan tiap konjugat σ(α_i) dengan (σ(α_i))^{n_i} ∈ medan sebelumnya; • struktur menara F ⊆ F(ζ_N) = M₀ ⊆ M₁ ⊆ … ⊆ M_r = L̃.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan L̃ adalah penutup normal dari L(ζ_N) atas F, misalkan Σ = Gal(L̃/F) (atau himpunan F-pembenaman L(ζ_N) → F̄).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Mulai dari M₀ = F(ζ_N) yang sudah Galois atas F. (2) Secara berurutan ∀ α_i dalam menara asal dan setiap σ ∈ Σ, tambahkan σ(α_i) satu demi satu. (3) Karena sebelumnya α_i^{n_i} ∈ K_{i−1}, maka (σ(α_i))^{n_i} = σ(α_i^{n_i}) sudah berada di medan yang memuat citra-citra K_{i−1}. (4) Medan puncak yang diperoleh memuat semua konjugat pembangkit L dan ζ_N sehingga sama dengan penutup Galois L̃, sekaligus punya menara radikal M₀ ⊆ M₁ ⊆ … ⊆ M_r = L̃ di mana ζ_N ∈ M₀.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk L = ℚ(√(1 + √2)), N = 2 (ζ₂ = −1 ∈ ℚ). Penambahan α₁ = √2 sudah normal. Untuk α₂ = √(1 + √2), konjugatnya di bawah σ(√2) = −√2 adalah β = √(1 − √2). Menambahkan α₂ lalu β memberi menara ℚ ⊂ ℚ(√2) ⊂ ℚ(√2, α₂) ⊂ ℚ(√2, α₂, β) = L̃ yang radikal sekaligus Galois atas ℚ (berderajat 8, D₄). Latihan: Terapkan konstruksi serupa pada L = ℚ(∛(1 + √2)) dan hitung berapa banyak konjugat yang perlu ditambahkan.</p>
<h4>Batas Cakupan</h4><p>Menjamin L̃/F Galois.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 14E dan Bab 15A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Judson, Abstract Algebra (2024), Bab 23 §23.3.</p>
<h4>Kesalahan umum</h4><p>Mengira setiap langkah individual M_j/F wajib normal atas F.</p>
</details>
<details>
<summary><h3>C. Setiap langkah radikal memberi grup Galois siklik</h3></summary>
<p><strong>Catatan:</strong> karena ζ_N ∈ M₀ ⊆ M_{j−1} dan γ_j^{n_j} ∈ M_{j−1}, Bab 14C menjamin M_j / M_{j−1} ekstensi Galois siklik (abelian).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan dalam menara radikal ter-normalisasi M₀ ⊆ M₁ ⊆ … ⊆ M_r = L̃, setiap perluasan bersebelahan M_j/M_{j−1} bersifat Galois dengan grup siklik.</p>
<h4>Poin bahasan</h4><p>• Kondisi ζ_{n_j} ∈ M₀ ⊆ M_{j−1}; • penerapan langsung Bab 14C pada M_j = M_{j−1}(γ_j); • terjemahan ke subgrup Gal(L̃/M_j) ⊴ Gal(L̃/M_{j−1}) dengan hasil bagi siklik.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam menara F ⊆ M₀ = F(ζ_N) ⊆ M₁ ⊆ … ⊆ M_r = L̃, tulis G_j = Gal(L̃/M_j) ≤ G = Gal(L̃/F), sehingga {id} = G_r ≤ G_{r−1} ≤ … ≤ G₀ ≤ G.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Untuk j = 0: M₀ = F(ζ_N) normal atas F, sehingga G₀ ⊴ G dan menurut Bab 9E, G/G₀ ≅ Gal(F(ζ_N)/F) yang abelian (Bab 14B). (2) ∀ j ≥ 1: M_j = M_{j−1}(γ_j) dengan γ_j^{n_j} ∈ M_{j−1} dan ζ_{n_j} ∈ M₀ ⊆ M_{j−1}. (3) Menurut Bab 14C, M_j / M_{j−1} ekstensi Galois siklik (jadi normal dan abelian). (4) Terapkan Bab 9B dan Bab 9E pada ekstensi induk L̃ / M_{j−1}: G_j ⊴ G_{j−1} dan G_{j−1} / G_j ≅ Gal(M_j / M_{j−1}) siklik (terutama abelian).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada menara ℚ ⊂ ℚ(√2) ⊂ ℚ(√2, α₂) ⊂ L̃ = ℚ(√2, α₂, β) (berderajat 8 dengan Gal(L̃/ℚ) ≅ D₄), rantai subgrupnya adalah {id} = G₃ ⊴ G₂ ⊴ G₁ ⊴ G₀ = D₄ dengan setiap G_{j−1}/G_j ≅ ℤ/2ℤ (siklik berorde 2). Latihan: Tuliskan rantai G_j dan hasil baginya untuk menara ℚ ⊂ ℚ(ω) ⊂ ℚ(ω, ∛2).</p>
<h4>Batas Cakupan</h4><p>Hanya memberi deret subnormal di G = Gal(L̃/F).</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 9E, Bab 14B–14C, dan Bab 15B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.12.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa G_j normal di G_{j−1} (cukup untuk deret subnormal), walaupun G_j belum tentu normal di G = Gal(L̃/F).</p>
</details>
<details>
<summary><h3>D. Induksi keterselesaian sepanjang menara Galois puncak</h3></summary>
<p><strong>Catatan:</strong> rantai {id} = G_r ⊴ G_{r−1} ⊴ … ⊴ G₀ ⊴ G dengan seluruh faktor abelian langsung berarti Gal(L̃/F) adalah grup terselesaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan dengan induksi (memakai sifat ekstensi Bab 13C) bahwa grup Galois penutup radikal puncak Gal(L̃/F) bersifat terselesaikan.</p>
<h4>Poin bahasan</h4><p>• Pengamatan langsung bahwa {id} = G_r ⊴ … ⊴ G₀ ⊴ G adalah deret terselesaikan; • verifikasi seluruh faktor G_{j−1}/G_j dan G/G₀ abelian; • kesimpulan Gal(L̃/F) terselesaikan.</p>
<h4>Definisi &amp; notasi</h4><p>Dari Bab 15C diperoleh deret subnormal di G = Gal(L̃/F): {id} = G_r ⊴ G_{r−1} ⊴ … ⊴ G₁ ⊴ G₀ ⊴ G.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Basis induksi: G_r = {id} terselesaikan, atau G_{r−1}/G_r abelian sehingga G_{r−1} terselesaikan. (2) Langkah induksi (atau langsung menurut definisi deret terselesaikan Bab 13A): ∀ j, G_j ⊴ G_{j−1} dan G_{j−1}/G_j abelian; dengan Bab 13C, jika G_j terselesaikan maka G_{j−1} terselesaikan. (3) Terakhir, G₀ ⊴ G dengan G₀ terselesaikan dan G/G₀ ≅ Gal(F(ζ_N)/F) abelian, memaksa G = Gal(L̃/F) terselesaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada menara ℚ ⊂ ℚ(ω) ⊂ ℚ(ω, ∛2), deret {id} ⊴ ⟨r⟩ ⊴ S₃ punya faktor G₁/{id} ≅ ℤ/3ℤ dan G/G₁ ≅ ℤ/2ℤ; secara induktif ⟨r⟩ terselesaikan lalu S₃ terselesaikan. Latihan: Tunjukkan bahwa bila sebuah menara radikal atas ℚ berhenti di L̃ berderajat 24 atas ℚ, panjang deret prima paling banyak 4 (karena 24 = 2³ ⋅ 3).</p>
<h4>Batas Cakupan</h4><p>Membuktikan keterselesaian bagi Gal(L̃/F) (grup dari ekstensi radikal puncak), bukan langsung Gal(E/F) di mana E bisa lebih kecil dari L̃.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 13C dan Bab 15C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Berhenti pada Gal(L̃/F) dan lupa bahwa f(x) punya medan pemecah E yang mungkin ialah submedan sejati dari L̃.</p>
</details>
<details>
<summary><h3>E. Turun dari penutup radikal puncak ke medan pemecah polinomial</h3></summary>
<p><strong>Catatan:</strong> karena F ⊆ E ⊆ L̃ dan E/F normal, Gal(E/F) ≅ Gal(L̃/F) / Gal(L̃/E).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan bukti arah perlu Teorema Galois dengan menurunkan sifat terselesaikan dari Gal(L̃/F) ke Gal(E/F).</p>
<h4>Poin bahasan</h4><p>• Inklusi F ⊆ E ⊆ L ⊆ L̃; • normalitas E/F memberi Gal(E/F) ≅ Gal(L̃/F) / Gal(L̃/E) (Bab 9E); • penerapan Bab 13B menyimpulkan Gal(E/F) terselesaikan.</p>
<h4>Definisi &amp; notasi</h4><p>Diketahui E adalah medan pemecah f(x) ∈ F[x], dan E ⊆ L ⊆ L̃ dengan L̃/F adalah ekstensi Galois radikal dan Gal(L̃/F) terselesaikan (Bab 15D).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Karena E adalah medan pemecah f(x) atas F, maka E/F ialah ekstensi normal (Galois, karena char(F) = 0). (2) Menurut Bab 9B dan Bab 9E yang diterapkan pada F ⊆ E ⊆ L̃, subgrup Gal(L̃/E) normal di Gal(L̃/F) dan Gal(E/F) ≅ Gal(L̃/F) / Gal(L̃/E). (3) Karena Gal(L̃/F) terselesaikan (Bab 15D) dan hasil bagi grup terselesaikan tetap terselesaikan (Bab 13B), maka Gal(E/F) wajib terselesaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial kubik x³ − 3x − 1 punya medan pemecah real E berderajat 3 atas ℚ, sementara ekstensi radikal L̃ yang dihasilkan rumus Cardano memuat i√3 sehingga [L̃ : ℚ] = 6 dengan Gal(L̃/ℚ) ≅ S₃ (terselesaikan). Maka Gal(E/ℚ) ≅ S₃ / ℤ/2ℤ ≅ ℤ/3ℤ juga terselesaikan. Latihan: Jelaskan secara kontrapositif mengapa jika Gal(f) memuat S₅ atau A₅, maka f(x) mustahil terselesaikan oleh radikal.</p>
<h4>Batas Cakupan</h4><p>Menuntaskan arah perlu (terselesaikan oleh radikal ⇒ Gal(E/F) terselesaikan).</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 9E, Bab 13B, dan Bab 15D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Judson, Abstract Algebra (2024), Bab 23 §23.3.</p>
<h4>Kesalahan umum</h4><p>Mengira Gal(E/F) adalah subgrup dari Gal(L̃/F).</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Ekstensi siklik berorde prima dan resolven Lagrange</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan Teorema Kummer / Hilbert 90 versi sederhana untuk ekstensi Galois siklik berorde prima p ketika medan dasar K memuat ζ_p: setiap ekstensi tersebut berbentuk K(a^{1/p}) memakai resolven Lagrange. Kasus umum char(K) = p (Artin-Schreier) tidak dibahas.</p>
<details>
<summary><h3>A. Resolven Lagrange sebagai operator linear atas medan</h3></summary>
<p><strong>Catatan:</strong> untuk pembangkit σ dari Gal(M/K) ≅ ℤ/pℤ dan α ∈ M, resolven Lagrange (α, ζ_p^k) = ∑_{i=0}^{p−1} ζ_p^{ik} σ^i(α) mendiagonalkan aksi σ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan resolven Lagrange dan membuktikan identitas transformasinya di bawah aksi automorfisme pembangkit σ.</p>
<h4>Poin bahasan</h4><p>• Definisi (α, ζ) = α + ζ σ(α) + ζ² σ²(α) + … + ζ^{p−1} σ^{p−1}(α); • keberadaan α ∈ M dengan (α, ζ) ≠ 0 lewat Teorema Dedekind; • peran ζ ∈ K.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan M/K ekstensi Galois siklik berderajat prima p dengan Gal(M/K) = ⟨σ⟩ (ord(σ) = p) dan ζ = ζ_p ∈ K (char(K) ≠ p). Untuk α ∈ M dan akar satuan ζ, resolven Lagrange didefinisikan sebagai (α, ζ) = ∑_{i=0}^{p−1} ζ^i σ^i(α) ∈ M.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Periksa bahwa (α, ζ) ialah kombinasi K-linear dari 1, σ, …, σ^{p−1} yang dievaluasi di α. (2) Uji keberadaan α dengan (α, ζ) ≠ 0: andaikan (α, ζ) = 0 ∀ α ∈ M; artinya ∑_{i=0}^{p−1} ζ^i σ^i(α) = 0 ∀ α ∈ M. (3) Karena 1, σ, …, σ^{p−1} adalah p automorfisme berbeda pada M dan ζ^i ≠ 0, hal ini melawan independensi linear karakter Dedekind (Bab 4C). (4) Jadi pasti ada α ∈ M sehingga θ = (α, ζ) ≠ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 2, ζ₂ = −1, dan M = K(α) dengan Gal(M/K) = {id, σ}, resolvennya adalah θ = (α, −1) = α − σ(α). Jika M = ℚ(√5) dan α = (1 + √5)/2, maka σ(α) = (1 − √5)/2 dan θ = √5 ≠ 0. Untuk p = 3, ζ = ω, θ = α + ω σ(α) + ω² σ²(α). Latihan: Pilih α = ω + ∛2 di M = ℚ(ω)(∛2) dengan σ(∛2) = ω∛2, lalu hitung (α, ω) dan (α, ω²) eksplisit.</p>
<h4>Batas Cakupan</h4><p>Hanya mengonstruksi resolven dan membuktikan ketidaknolannya via Dedekind.</p>
<h4>Keterkaitan</h4><p>Memakai Lema Dedekind dari Bab 4C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Lang, Algebra Ed. 3 (2002), Bab VI §6.</p>
<h4>Kesalahan umum</h4><p>Mencoba memilih α sembarang lalu langsung mengasumsikan (α, ζ) ≠ 0 tanpa memakai Lema Dedekind (misalnya jika α ∈ K, (α, ζ) = α ∑ ζ^i = 0!).</p>
</details>
<details>
<summary><h3>B. Resolven tak-nol sebagai vektor eigen dari automorfisme σ</h3></summary>
<p><strong>Catatan:</strong> menerapkan σ pada θ = (α, ζ) menggeser indeks penjumlahan dan mengalikan θ dengan ζ⁻¹.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan persamaan nilai eigen σ(θ) = ζ⁻¹ θ (atau σ(θ) = ζ θ sesuai konvensi tanda eksponen) untuk resolven Lagrange θ = (α, ζ).</p>
<h4>Poin bahasan</h4><p>• Penerapan σ pada ∑_{i=0}^{p−1} ζ^i σ^i(α); • penggunaan σ(ζ) = ζ (karena ζ ∈ K) dan σ^p = id; • faktorisasi keluar ζ⁻¹.</p>
<h4>Definisi &amp; notasi</h4><p>Diberikan θ = (α, ζ) = ∑_{i=0}^{p−1} ζ^i σ^i(α) dengan ζ ∈ K dan σ^p = id_M.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Terapkan σ suku demi suku: σ(θ) = ∑_{i=0}^{p−1} σ(ζ^i) σ^{i+1}(α). (2) Karena ζ ∈ K dan σ menambatkan K, σ(ζ^i) = ζ^i, sehingga σ(θ) = ∑_{i=0}^{p−1} ζ^i σ^{i+1}(α). (3) Ganti indeks j = i + 1 (perhatikan untuk i = p − 1, σ^p(α) = α = σ⁰(α) dan ζ^{p−1} = ζ⁻¹): σ(θ) = ∑_{j=0}^{p−1} ζ^{j−1} σ^j(α) = ζ⁻¹ ∑_{j=0}^{p−1} ζ^j σ^j(α) = ζ⁻¹ θ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 3, θ = α + ω σ(α) + ω² σ²(α). Terapkan σ: σ(θ) = σ(α) + ω σ²(α) + ω² α = ω² (ω σ(α) + ω² σ²(α) + α) = ω² θ = ω⁻¹ θ. Untuk p = 2, σ(α − σ(α)) = σ(α) − α = (−1)(α − σ(α)). Latihan: Verifikasi dengan perhitungan langsung bahwa jika didefinisikan θ' = ∑_{i=0}^{p−1} ζ^{−i} σ^i(α), maka σ(θ') = ζ θ'.</p>
<h4>Batas Cakupan</h4><p>Bergantung mutlak pada ζ ∈ K; bila ζ ∉ K, σ(ζ^i) ≠ ζ^i dan sifat vektor eigen runtuh.</p>
<h4>Keterkaitan</h4><p>Langsung melanjutkan Bab 16A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.11.</p>
<h4>Kesalahan umum</h4><p>Salah menjabarkan σ(ζ^i) atau lupa bahwa σ^p(α) = α saat menggeser indeks penjumlahan siklik.</p>
</details>
<details>
<summary><h3>C. Pangkat ke-p dari resolven berada di medan dasar</h3></summary>
<p><strong>Catatan:</strong> σ(θ^p) = (σ(θ))^p = (ζ⁻¹ θ)^p = ζ^{−p} θ^p = θ^p, sehingga θ^p tetap di bawah ⟨σ⟩ dan berada di K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan θ^p ∈ K ∀ resolven Lagrange θ = (α, ζ) ≠ 0.</p>
<h4>Poin bahasan</h4><p>• Perhitungan σ(θ^p) = θ^p; • penarikan kesimpulan θ^p ∈ M^{⟨σ⟩} = K lewat sifat Galois M/K; • memastikan a = θ^p ≠ 0.</p>
<h4>Definisi &amp; notasi</h4><p>Dari Bab 16B kita punya θ ≠ 0 dan σ(θ) = ζ⁻¹ θ dengan ζ^p = 1 dan M^{⟨σ⟩} = K.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Hitung aksi pembangkit σ pada θ^p: σ(θ^p) = (σ(θ))^p = (ζ⁻¹ θ)^p = ζ^{−p} θ^p. (2) Karena ζ^p = 1, maka ζ^{−p} = (ζ^p)⁻¹ = 1, sehingga σ(θ^p) = θ^p. (3) Karena ⟨σ⟩ = Gal(M/K), θ^p ditambatkan oleh seluruh Gal(M/K), jadi θ^p ∈ M^{Gal(M/K)} = K (Bab 6C). (4) Karena θ ≠ 0 dan M medan, a = θ^p ∈ K \ {0}.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada M = ℚ(ζ₃, α) dengan α³ = 2 dan σ(α) = ω²α, resolven Lagrange θ = (α, ω) = α + ω(ω²α) + ω²(ωα) = 3α memenuhi θ³ = 27α³ = 54 ∈ ℚ(ζ₃) = K. Pada ekstensi kuadratik p = 2, θ = α − σ(α) dan σ(θ) = −θ memberi σ(θ²) = (−θ)² = θ², yakni diskriminan kuadratik θ² ∈ K. Latihan: Jika M/K siklik berderajat 3 dengan σ(β) = −1/(1 + β) (seperti pada polinomial x³ − 3x + 1 di ℚ(ω)), tunjukkan bagaimana (β, ω)³ berada di ℚ(ω).</p>
<h4>Batas Cakupan</h4><p>Menunjukkan θ^p ∈ K.</p>
<h4>Keterkaitan</h4><p>Memakai Bab 6C dan Bab 16B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Lang, Algebra Ed. 3 (2002), Bab VI §6.</p>
<h4>Kesalahan umum</h4><p>Menganggap θ^p ∈ K sudah langsung membuktikan M = K(θ) tanpa memverifikasi θ ∉ K (bisa saja pangkat lebih kecil tak ada karena p prima, namun wajib dibuktikan).</p>
</details>
<details>
<summary><h3>D. Resolven sebagai generator radikal penuh M = K(θ)</h3></summary>
<p><strong>Catatan:</strong> σ^k(θ) = ζ^{−k} θ memberi p nilai berbeda untuk k = 0, …, p − 1, sehingga derajat [K(θ) : K] ≥ p = [M : K] memaksa M = K(θ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan resolven θ ≠ 0 mustahil tertambat oleh σ^k (1 ≤ k ≤ p − 1), sehingga M = K(θ) adalah ekstensi radikal sederhana.</p>
<h4>Poin bahasan</h4><p>• Aksi σ^k(θ) = ζ^{−k} θ ≠ θ untuk 1 ≤ k ≤ p − 1; • satu-satunya penambat θ di Gal(M/K) adalah {id}; • kesimpulan M = K(θ) dengan θ^p = a ∈ K.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan θ ≠ 0 dan θ^p = a ∈ K (Bab 16C), submedan tengah K ⊆ K(θ) ⊆ M berpasangan dengan subgrup Gal(M/K(θ)) ≤ Gal(M/K) = ⟨σ⟩.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Karena [M : K] = p prima, Gal(M/K) hanya punya dua subgrup: {id} dan ⟨σ⟩ penuh. (2) Cek apakah θ ∈ K = M^{⟨σ⟩}: dari Bab 16B, σ(θ) = ζ⁻¹ θ. Karena ζ akar primitif ke-p dari 1 (p ≥ 2), ζ⁻¹ ≠ 1, dan karena θ ≠ 0, maka σ(θ) ≠ θ, sehingga θ ∉ K. (3) Artinya Gal(M/K(θ)) ≠ ⟨σ⟩, memaksa Gal(M/K(θ)) = {id} dan K(θ) = M. (4) Jadi M = K(a^{1/p}) adalah ekstensi radikal sederhana.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk ekstensi kubik siklik berderajat 3 atas K = ℚ(ω), θ = (α, ω) ≠ 0 memenuhi σ(θ) = ω²θ ≠ θ, sehingga θ ∉ K. Karena [M : K] = 3 prima, tak ada submedan tengah; otomatis M = K(θ) dengan θ³ = a ∈ ℚ(ω). Latihan: Untuk kasus kuadratik p = 2 (char(K) ≠ 2), tunjukkan bahwa metode resolven ini menurunkan kembali rumus melengkapkan kuadrat M = K(√Δ).</p>
<h4>Batas Cakupan</h4><p>Khusus untuk derajat prima p dengan ζ_p ∈ K.</p>
<h4>Keterkaitan</h4><p>Menuntaskan Teorema Kummer berderajat prima dari Bab 16A–16C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.11.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan syarat p prima pada langkah penyingkiran subgrup antara.</p>
</details>
<details>
<summary><h3>E. Peran mutlak syarat akar satuan pada medan dasar</h3></summary>
<p><strong>Catatan:</strong> tanpa ζ_p ∈ K, sebuah ekstensi siklik berorde prima p (seperti kubik siklik atas ℚ) belum tentu berbentuk K(a^{1/p}).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan alasan prasyarat ζ_p ∈ K wajib ada dalam Teorema Kummer dan bagaimana perubahan dasar K ↦ K(ζ_p) mengatasinya.</p>
<h4>Poin bahasan</h4><p>• Contoh kontra: kubik siklik ℚ(cos(2π/7))/ℚ tidak berbentuk ℚ(∛a); • efek pemaksaan ζ_p ∈ K melalui kompositum M(ζ_p)/K(ζ_p); • persiapan menuju Bab 17A.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk p ≥ 3 prima dan K = ℚ (ζ_p ∉ ℚ), ekstensi siklik berderajat p atas ℚ tidak berbentuk ℚ(a^{1/p}) karena x^p − a tak dapat terpecah penuh di submedan ℝ.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Uji kasus E = ℚ(2 cos(2π/7)) yang ialah submedan real dari ℚ(ζ₇) dengan Gal(E/ℚ) ≅ ℤ/3ℤ. (2) Jika E = ℚ(∛a) untuk suatu a ∈ ℚ, maka x³ − a punya semua 3 akarnya di E ⊂ ℝ, mustahil untuk a ≠ 0 karena ω∛a ∉ ℝ. (3) Solusi: perbesar dulu ke K' = ℚ(ζ₃) dan M' = E(ζ₃); sekarang M'/K' tetap siklik berderajat 3 dan ζ₃ ∈ K', sehingga Bab 16D berlaku pada M'/K'.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada E = ℚ(2 cos(2π/7)) (polinomial minimal x³ + x² − 2x − 1), E tidak berbentuk ℚ(∛a); namun setelah menambahkan ω = ζ₃, E(ω) = ℚ(ω)(θ) di mana θ = (2 cos(2π/7), ω) memenuhi θ³ ∈ ℚ(ω) (sehingga E termuat dalam menara radikal ℚ ⊂ ℚ(ω) ⊂ E(ω)). Latihan: Jelaskan mengapa pada p = 2, kondisi ζ₂ = −1 ∈ K selalu otomatis terpenuhi di setiap medan berkarakteristik ≠ 2.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 16.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas Bab 16A–16D dan menjadi motivasi tepat bagi langkah pertama arah cukup di Bab 17A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.5 &amp; §14.7; Lang, Algebra Ed. 3 (2002), Bab VI §6–7.</p>
<h4>Kesalahan umum</h4><p>Mengira setiap ekstensi siklik berderajat p atas ℚ langsung berbentuk ℚ(a^{1/p}).</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Arah cukup kriteria keterselesaian radikal</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan arah cukup Teorema Galois (untuk char(F) = 0): jika Gal(E/F) terselesaikan, maka E termuat di suatu ekstensi radikal L/F. Digabung dengan Bab 15E, memberi kriteria biimplikasi penuh (jika dan hanya jika).</p>
<details>
<summary><h3>A. Perubahan dasar dengan menyisipkan akar satuan</h3></summary>
<p><strong>Catatan:</strong> mengganti E/F menjadi E(ζ_n)/F(ζ_n) dengan n = [E : F] memastikan seluruh faktor prima membagi n sudah punya akar satuannya di dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan perluasan E(ζ_n)/F(ζ_n) tetap Galois dan grup Galoisnya isomorfik ke subgrup dari Gal(E/F) yang terselesaikan.</p>
<h4>Poin bahasan</h4><p>• Pemilihan n = [E : F] = |Gal(E/F)|; • langkah radikal awal F ⊆ F(ζ_n); • penyematan Gal(E(ζ_n)/F(ζ_n)) ↪ Gal(E/F) melalui pembatasan ke E.</p>
<h4>Definisi &amp; notasi</h4><p>Diketahui E/F Galois berderajat n dengan G = Gal(E/F) grup terselesaikan. Definisikan K = F(ζ_n) dan M = E(ζ_n) (kompositum E dan F(ζ_n)).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Langkah F ⊆ K = F(ζ_n) adalah ekstensi radikal (Bab 14B). (2) Karena E medan pemecah f(x) ∈ F[x] yang dapat dipisahkan, M = E(ζ_n) adalah medan pemecah f(x) atas K, sehingga M/K Galois. (3) Definisikan peta pembatasan ρ : Gal(M/K) → Gal(E/F), ρ(σ) = σ|_E. (4) Jika σ|_E = id_E, karena σ juga menambatkan K = F(ζ_n) dan M = E(ζ_n) dibangkitkan oleh E dan K, maka σ = id_M; jadi ρ injektif dan Gal(M/K) ≅ im(ρ) ≤ G. (5) Menurut Bab 13A, Gal(M/K) tetap terselesaikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk polinomial kubik siklik f(x) = x³ + x² − 2x − 1 atas ℚ, n = [E : ℚ] = 3. Tambahkan ζ₃ = ω: langkah ℚ ⊂ ℚ(ω) radikal, dan Gal(E(ω)/ℚ(ω)) ↪ Gal(E/ℚ) ≅ ℤ/3ℤ; karena E ⊂ ℝ dan ω ∉ ℝ, E ∩ ℚ(ω) = ℚ sehingga peta ρ bahkan surjektif (isomorfik ke ℤ/3ℤ). Latihan: Buktikan bahwa jika E = ℚ(ω) dan n = 2, maka Gal(E(ζ₂)/ℚ(ζ₂)) tetap isomorfik ke subgrup Gal(E/ℚ).</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan char(F) = 0 (atau char(F) ∤ n).</p>
<h4>Keterkaitan</h4><p>Memakai Bab 13A, Bab 14B, dan Bab 16E. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.12.</p>
<h4>Kesalahan umum</h4><p>Mengira Gal(E(ζ_n)/F(ζ_n)) selalu sama persis dengan Gal(E/F).</p>
</details>
<details>
<summary><h3>B. Deret subnormal berfaktor prima siklik pada grup hasil perubahan dasar</h3></summary>
<p><strong>Catatan:</strong> setiap faktor prima p_i yang muncul dalam deret Gal(M/K) membagi |Gal(M/K)| | n, sehingga ζ_{p_i} = ζ_n^{n/p_i} sudah tersedia di K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun deret subnormal berfaktor siklik prima untuk Gal(M/K) dan memverifikasi ketersediaan akar satuan ∀ faktor prima tersebut.</p>
<h4>Poin bahasan</h4><p>• Penerapan Bab 13D pada grup terselesaikan berhingga Gal(M/K); • pembagian p_i | |Gal(M/K)| | n; • verifikasi ζ_{p_i} ∈ F(ζ_n) = K.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan H = Gal(M/K). Dari Bab 17A, H ≤ Gal(E/F) berorde m | n dan H terselesaikan.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Menurut Bab 13D, karena H berhingga dan terselesaikan, terdapat deret subnormal H = H₀ ⊳ H₁ ⊳ … ⊳ H_r = {id} sehingga ∀ i = 1, …, r, H_{i−1}/H_i ≅ ℤ/p_iℤ dengan p_i bilangan prima. (2) Menurut Teorema Lagrange, |H| = ∏_{i=1}^r p_i membagi n, sehingga setiap p_i | n. (3) Oleh karena ζ_n ∈ K dan p_i | n, elemen ζ_{p_i} = ζ_n^{n/p_i} pasti berada di K.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika [E : F] = 12 (misalnya grup A₄ berorde 12), n = 12 dan K = F(ζ₁₂). Deret subnormal H = A₄ ⊳ V₄ ⊳ C₂ ⊳ {id} punya faktor prima berurutan p₁ = 3, p₂ = 2, p₃ = 2; semuanya membagi 12, dan memang ζ₃ = ζ₁₂⁴ ∈ K serta ζ₂ = −1 ∈ K. Latihan: Jika Gal(M/K) ≅ D₄ berorde 8 membagi n = 24, tuliskan deret subnormal faktor primanya dan nyatakan pangkat ζ₂₄ yang memberi setiap ζ_{p_i}.</p>
<h4>Batas Cakupan</h4><p>Khusus untuk grup berhingga Gal(M/K).</p>
<h4>Keterkaitan</h4><p>Memakai Bab 13D dan Bab 17A. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Judson, Abstract Algebra (2024), Bab 23 §23.3.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa memilih n = |Gal(E/F)| (bukan n = |Gal(M/K)|) tetap sah dan bahkan lebih aman karena |Gal(M/K)| membagi |Gal(E/F)|.</p>
</details>
<details>
<summary><h3>C. Menara submedan tetap dari deret subnormal</h3></summary>
<p><strong>Catatan:</strong> membalik deret H₀ ⊳ H₁ ⊳ … ⊳ H_r = {id} lewat korespondensi Galois memberi menara K = L₀ ⊂ L₁ ⊂ … ⊂ L_r = M dengan setiap L_i/L_{i−1} Galois siklik berderajat p_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah deret subnormal Gal(M/K) menjadi menara medan dengan setiap langkah berderajat prima dan bersifat Galois siklik.</p>
<h4>Poin bahasan</h4><p>• Pembalikan inklusi L_i = M^{H_i}; • penerapan Bab 9B &amp; Bab 9E pada ekstensi induk M/L_{i−1}; • kesimpulan L_i/L_{i−1} Galois dengan grup ≅ ℤ/p_iℤ.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk deret subnormal Gal(M/K) = H₀ ⊳ H₁ ⊳ … ⊳ H_r = {id} dengan H_{i−1}/H_i ≅ ℤ/p_iℤ, tetapkan L_i = M^{H_i} ∀ i = 0, …, r.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Berdasarkan Bab 7E (pembalik inklusi), K = M^{H₀} = L₀ ⊂ L₁ ⊂ … ⊂ L_r = M^{{id}} = M. (2) Pandang setiap langkah L_{i−1} ⊂ L_i ⊆ M: menurut Bab 7A, M/L_{i−1} ekstensi Galois dengan grup Gal(M/L_{i−1}) = H_{i−1}, dan L_i berpasangan dengan subgrup H_i = Gal(M/L_i). (3) Karena H_i ⊴ H_{i−1}, Bab 9B–9E menjamin L_i/L_{i−1} ialah ekstensi Galois dengan grup Gal(L_i/L_{i−1}) ≅ H_{i−1}/H_i ≅ ℤ/p_iℤ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada menara M = ℚ(i, ⁴√2, ζ₈) = ℚ(ζ₈, ⁴√2) atas K = ℚ(ζ₈) berderajat 2 (atau contoh D₄ atas ℚ dengan H₀ = D₄ ⊳ V₄ ⊳ ⟨r²⟩ ⊳ {id}), submedan tetapnya membentuk K = L₀ ⊂ L₁ ⊂ L₂ ⊂ L₃ = M di mana tiap L_i/L_{i−1} berderajat 2 dan normal atas L_{i−1} (walau L₂/K tak-normal atas K!). Latihan: Untuk G = S₃ atas K = ℚ dengan H₀ = S₃ ⊳ A₃ ⊳ {id}, verifikasi menara ℚ ⊂ ℚ(ω) ⊂ ℚ(ω, ∛2) dan cek grup Galois tiap tingkat.</p>
<h4>Batas Cakupan</h4><p>Baru membuktikan tiap langkah L_i/L_{i−1} Galois siklik berderajat p_i.</p>
<h4>Keterkaitan</h4><p>Menerapkan Teorema Fundamental Bab 7–9 pada deret Bab 17B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Mengira L_i harus normal atas K (medan dasar).</p>
</details>
<details>
<summary><h3>D. Menerapkan resolven Lagrange pada setiap tingkat menara</h3></summary>
<p><strong>Catatan:</strong> di setiap langkah L_{i−1} ⊂ L_i, karena ζ_{p_i} ∈ K ⊆ L_{i−1} dan Gal(L_i/L_{i−1}) ≅ ℤ/p_iℤ, Teorema Kummer (Bab 16D) memberi L_i = L_{i−1}(θ_i) dengan θ_i^{p_i} ∈ L_{i−1}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah setiap langkah L_{i−1} ⊂ L_i menjadi ekstensi radikal sederhana dengan menerapkan resolven Lagrange dari Bab 16.</p>
<h4>Poin bahasan</h4><p>• Pengecekan dua syarat Bab 16D pada tingkat i: Gal(L_i/L_{i−1}) siklik prima p_i dan ζ_{p_i} ∈ L_{i−1}; • konstruksi θ_i sehingga L_i = L_{i−1}(θ_i) dan θ_i^{p_i} ∈ L_{i−1}; • penggabungan F ⊆ F(ζ_n) = L₀ ⊂ … ⊂ L_r = M ⊇ E.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam menara F ⊆ K = L₀ ⊂ L₁ ⊂ … ⊂ L_r = M = E(ζ_n), setiap perluasan L_i/L_{i−1} adalah Galois siklik berderajat prima p_i (Bab 17C) dan ζ_{p_i} ∈ K ⊆ L_{i−1} (Bab 17B).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) ∀ i = 1, …, r, terapkan Bab 16A–16D pada perluasan L_i/L_{i−1}: pilih θ_i = (α_i, ζ_{p_i}) ≠ 0 sehingga L_i = L_{i−1}(θ_i) dan θ_i^{p_i} ∈ L_{i−1}. (2) Gabungkan dengan langkah awal F ⊆ F(ζ_n) = L₀ yang juga radikal (ζ_n^n = 1 ∈ F). (3) Maka menara F ⊆ L₀ ⊂ L₁ ⊂ … ⊂ L_r = E(ζ_n) adalah menara radikal penuh atas F. (4) Karena E ⊆ E(ζ_n) = M, medan pemecah f(x) termuat dalam ekstensi radikal M/F, sehingga f(x) terselesaikan oleh radikal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x⁴ + x³ + x² + x + 1 (Φ₅(x)), Gal(E/ℚ) ≅ ℤ/4ℤ terselesaikan: 1 ⊴ 2ℤ/4ℤ ⊴ ℤ/4ℤ memberi ℚ ⊂ ℚ(√5) ⊂ ℚ(ζ₅). Pada langkah pertama √5 = ζ₅ + ζ₅⁻¹ − ζ₅² − ζ₅⁻² memenuhi (√5)² = 5 ∈ ℚ; di langkah 2 ζ₂ = −1 ∈ ℚ(√5), dan resolven θ = ζ₅ − σ²(ζ₅) = ζ₅ − ζ₅⁴ memenuhi θ² = (−5 − √5)/2 ∈ ℚ(√5), sehingga ζ₅ = (√5 − 1 + 2θ)/4 radikal! Latihan: Tuliskan θ₁ dan θ₂ pada menara radikal untuk f(x) = x³ − 3x + 1 ∈ ℚ[x] memakai ζ₃ = ω.</p>
<h4>Batas Cakupan</h4><p>Hanya membuktikan eksistensi representasi radikal (bukan menemukan bentuk rumus aljabar terpendek bagi akarnya).</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 16D dan Bab 17C untuk menuntaskan arah cukup. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Lang, Algebra Ed. 3 (2002), Bab VI §7.</p>
<h4>Kesalahan umum</h4><p>Melupakan langkah pertama F ⊆ F(ζ_n) sebagai bagian dari menara radikal.</p>
</details>
<details>
<summary><h3>E. Kriteria penuh jika dan hanya jika untuk keterselesaian radikal</h3></summary>
<p><strong>Catatan:</strong> pada karakteristik 0, f(x) ∈ F[x] terselesaikan oleh radikal jika dan hanya jika Gal(E/F) adalah grup terselesaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan dan mengaudit Teorema Utama Galois tentang keterselesaian persamaan polinomial melalui radikal.</p>
<h4>Poin bahasan</h4><p>• Pernyataan biimplikasi penuh (Bab 15E + Bab 17D); • syarat karakteristik 0 (atau char(F) ∤ |Gal(E/F)|); • aplikasi langsung untuk uji keterselesaian tanpa mencari rumus akar.</p>
<h4>Definisi &amp; notasi</h4><p>Teorema Galois (Kriteria Keterselesaian): Misalkan F medan berkarakteristik 0 dan f(x) ∈ F[x] polinomial tak-konstan dengan medan pemecah E. Maka f(x) terselesaikan oleh radikal atas F jika dan hanya jika Gal(E/F) ialah grup terselesaikan.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Arah (⇒): jika E ⊆ L radikal atas F, Bab 15A–15E membuktikan Gal(E/F) ialah hasil bagi dari grup terselesaikan Gal(L̃/F), sehingga Gal(E/F) terselesaikan. (2) Arah (⇐): jika Gal(E/F) terselesaikan, Bab 17A–17D mengonstruksi menara radikal F ⊆ F(ζ_n) ⊂ … ⊂ E(ζ_n) yang memuat E. (3) Untuk polinomial berderajat ≤ 4, karena S_n (n ≤ 4) selalu terselesaikan (dan subgrupnya juga terselesaikan), setiap persamaan derajat ≤ 4 terselesaikan oleh radikal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial x⁴ + 3x + 1 tak perlu dicari akarnya untuk tahu bisa diselesaikan oleh radikal, karena Gal(f) ≤ S₄ dan S₄ terselesaikan (Bab 13C); sebaliknya setiap polinomial ber-grup S₅ atau A₅ pasti gagal diselesaikan oleh radikal. Latihan: Jika f(x) = g(x)h(x) dengan g berderajat 3 dan h berderajat 4 atas ℚ, buktikan f(x) tetap terselesaikan oleh radikal dengan memeriksa Gal(f) ≤ S₃ × S₄.</p>
<h4>Batas Cakupan</h4><p>Menutup pembuktian Teorema Galois.</p>
<h4>Keterkaitan</h4><p>Menyatukan Bab 15E dan Bab 17D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Menerapkan kriteria ini pada medan berkarakteristik prima p ketika p | |Gal(E/F)| tanpa memperhitungkan ekstensi Artin-Schreier x^p − x − a.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Persamaan kuintik dengan obstruksi S₅</h2></summary>
<p><strong>Catatan:</strong> Batas: membuktikan eksistensi polinomial kuintik eksplisit atas ℚ yang tak-terselesaikan oleh radikal dengan memverifikasi Gal(x⁵ − 4x + 2) ≅ S₅. Juga merangkum generalisasi untuk derajat ≥ 5 dan batas penggunaan kriteria analitik kalkulus.</p>
<details>
<summary><h3>A. Uji ketaktereduksian kuintik x⁵ − 4x + 2</h3></summary>
<p><strong>Catatan:</strong> kriteria Eisenstein pada p = 2 langsung membuktikan f(x) = x⁵ − 4x + 2 tak-tereduksi di ℚ[x], sehingga 5 | |Gal(f)|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan ketaktereduksian f(x) = x⁵ − 4x + 2 ∈ ℚ[x] memakai kriteria Eisenstein dan menarik keberadaan siklus-5 di Gal(f).</p>
<h4>Poin bahasan</h4><p>• Pemeriksaan tiga syarat Eisenstein p = 2 pada x⁵ − 4x + 2; • Lema Gauss dari ℤ[x] ke ℚ[x]; • akibat 5 | |Gal(f)| dan adanya 5-siklus (Bab 12C).</p>
<h4>Definisi &amp; notasi</h4><p>Tinjau f(x) = x⁵ − 4x + 2 ∈ ℤ[x] ⊂ ℚ[x]. Koefisien-koefisiennya adalah a₅ = 1, a₄ = a₃ = a₂ = 0, a₁ = −4, a₀ = 2.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Uji kriteria Eisenstein dengan prima p = 2: 2 ∤ a₅ (= 1); 2 | a_i ∀ i ≤ 4 (2 | 0, 2 | −4, 2 | 2); dan 2² = 4 ∤ a₀ (= 2). (2) Jadi f(x) tak-tereduksi di ℤ[x], dan menurut Lema Gauss (Buku 18) juga tak-tereduksi di ℚ[x]. (3) Karena deg(f) = 5 prima dan char(ℚ) = 0, Bab 12C memastikan Gal(f) ≤ S₅ memuat sebuah siklus-5.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial sekeluarga seperti x⁵ − 6x + 3 (Eisenstein p = 3) atau x⁵ − 4x² + 2 (Eisenstein p = 2) juga tak-tereduksi di ℚ[x] dan dijamin memuat 5-siklus di Gal(f). Latihan: Periksa apakah x⁵ − 8x + 4 memenuhi kriteria Eisenstein (p = 2 gagal karena 4 | 4), lalu uji apakah x⁵ − 10x + 5 tak-tereduksi.</p>
<h4>Batas Cakupan</h4><p>Baru membuktikan ketaktereduksian dan keberadaan 5-siklus.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 12C dan Lema Gauss (Buku 18). Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Judson, Abstract Algebra (2024), Bab 23 §23.3.</p>
<h4>Kesalahan umum</h4><p>Langsung menyimpulkan Gal(f) = S₅ hanya karena f tak-tereduksi berderajat 5.</p>
</details>
<details>
<summary><h3>B. Penentuan tepat tiga akar real dan dua akar kompleks</h3></summary>
<p><strong>Catatan:</strong> uji titik ekstrem f'(x) = 5x⁴ − 4 = 0 dan tanda nilai fungsi memperlihatkan f(x) = x⁵ − 4x + 2 memotong sumbu-x tepat 3 kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan dengan Teorema Nilai Antara dan Teorema Rolle bahwa f(x) = x⁵ − 4x + 2 punya tepat 3 akar real dan 2 akar kompleks konjugat.</p>
<h4>Poin bahasan</h4><p>• Pencarian titik kritis f'(x) = 5x⁴ − 4 = 0 → x = ±(4/5)^{1/4}; • evaluasi nilai di x = −2, −1, 0, 1, 2; • Teorema Rolle membatasi paling banyak 3 akar real.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk f(x) = x⁵ − 4x + 2 di ℝ, turunan pertamanya adalah f'(x) = 5x⁴ − 4 yang punya tepat dua akar real: x₁ = −(4/5)^{1/4} ≈ −0,946 dan x₂ = +(4/5)^{1/4} ≈ +0,946.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Hitung nilai fungsi pada titik uji: f(−2) = −32 + 8 + 2 = −22 negatif; f(−1) = −1 + 4 + 2 = +5 positif; f(1) = 1 − 4 + 2 = −1 negatif; f(2) = 32 − 8 + 2 = +26 positif. (2) Menurut Teorema Nilai Antara, f punya minimal 1 akar di (−2, −1), 1 akar di (−1, 1), dan 1 akar di (1, 2) — total ≥ 3 akar real. (3) Andaikan f punya ≥ 4 akar real; menurut Teorema Rolle, f'(x) wajib punya ≥ 3 akar real, kontradiksi dengan f'(x) = 5x⁴ − 4 yang hanya punya 2 akar real. (4) Jadi f punya tepat 3 akar real dan 5 − 3 = 2 akar kompleks konjugat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada interval (−1, 1), f(0) = 2 positif dan f(1) = −1 negatif sehingga akar tengah berada di (0, 1) (sekitar 0,508); nilai puncak lokal di x₁ ≈ −0,946 adalah ≈ 5,03 positif dan lembah lokal di x₂ ≈ +0,946 adalah ≈ −1,03 negatif. Latihan: Gunakan metode turunan + Teorema Rolle yang sama untuk membuktikan g(x) = x⁵ − 6x + 3 juga punya tepat 3 akar real dan 2 akar kompleks.</p>
<h4>Batas Cakupan</h4><p>Khusus memakai kalkulus dasar untuk memisahkan akar real dan kompleks.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 18A; mendasari kemunculan transposisi tunggal pada Bab 18C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Hanya memakai Teorema Nilai Antara (yang membuktikan minimal 3 akar real) tanpa Teorema Rolle pada f'(x) untuk membatasi maksimal 3 akar real.</p>
</details>
<details>
<summary><h3>C. Ekstraksi transposisi tunggal dan siklus-5</h3></summary>
<p><strong>Catatan:</strong> 2 akar kompleks konjugat memberi transposisi τ ∈ Gal(f) (Bab 12D), dan ketaktereduksian berderajat 5 memberi 5-siklus σ ∈ Gal(f) (Bab 12C).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan hasil Bab 18A dan 18B untuk memastikan Gal(x⁵ − 4x + 2) memuat sekaligus satu transposisi dan satu siklus-5.</p>
<h4>Poin bahasan</h4><p>• Konjugasi kompleks pada E ⊂ ℂ menambatkan 3 akar real dan menukar 2 akar kompleks ⇒ transposisi; • 5-siklus dari ketaktereduksian + Teorema Cauchy; • penomoran ulang akar agar τ = (1 2) dan σ = (1 2 3 4 5) (atau pangkatnya).</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan E ⊂ ℂ medan pemecah f(x) = x⁵ − 4x + 2 dengan himpunan 5 akar berbeda R = {α₁, …, α₅}.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Dari Bab 18B, f punya 3 akar real dan 2 akar kompleks konjugat (sebut α₁, α₂); menurut Bab 12D, pembatasan konjugasi kompleks ke E adalah automorfisme τ ∈ Gal(E/ℚ) yang bertindak sebagai transposisi τ = (1 2). (2) Dari Bab 18A, f tak-tereduksi berderajat 5; menurut Bab 12C, terdapat siklus-5 γ ∈ Gal(E/ℚ). (3) Karena setiap pangkat tak-identitas dari 5-siklus γ tetap 5-siklus, pilih σ = γ^k sehingga σ memetakan 1 ↦ 2, lalu beri label ulang indeks 3, 4, 5 sehingga σ = (1 2 3 4 5).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika γ = (1 3 5 2 4) dan τ = (1 2), maka γ³ memenuhi γ³(1) = 2, γ³(2) = 3, γ³(3) = 4, γ³(4) = 5, γ³(5) = 1, sehingga γ³ = (1 2 3 4 5). Selalu ada k ∈ {1, 2, 3, 4} di mana γ^k mengirim 1 ↦ 2. Latihan: Jika τ = (2 5) dan γ = (1 2 3 4 5), tentukan k dan pengindeksan ulang sehingga τ = (1 2) dan σ = (1 2 3 4 5).</p>
<h4>Batas Cakupan</h4><p>Baru memastikan τ dan σ berada di Gal(f).</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 12C–12D dan Bab 18A–18B. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6–14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.12.</p>
<h4>Kesalahan umum</h4><p>Menganggap sembarang 5-siklus + satu transposisi pada S_n (misal di S₆) selalu membangkitkan S_n.</p>
</details>
<details>
<summary><h3>D. Transposisi dan siklus-5 membangkitkan seluruh S₅</h3></summary>
<p><strong>Catatan:</strong> mengonjugasikan τ = (1 2) dengan pangkat σ = (1 2 3 4 5) memberi semua transposisi bersebelahan (k k+1), yang membangkitkan S₅.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan lema kombinatorial grup bahwa ⟨(1 2), (1 2 3 4 5)⟩ = S₅ sehingga Gal(x⁵ − 4x + 2) = S₅.</p>
<h4>Poin bahasan</h4><p>• Rumus konjugasi σ^k (1 2) σ^{−k} = (σ^k(1) σ^k(2)); • perolehan (2 3), (3 4), (4 5); • pembangkitan seluruh transposisi (i j) dan seluruh S₅.</p>
<h4>Definisi &amp; notasi</h4><p>Diketahui τ = (1 2) ∈ H dan σ = (1 2 3 4 5) ∈ H dengan H = Gal(x⁵ − 4x + 2) ≤ S₅.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Gunakan rumus konjugasi siklus di S₅: σ (a b) σ⁻¹ = (σ(a) σ(b)). (2) Hitung berurutan: σ(1 2)σ⁻¹ = (2 3); σ²(1 2)σ⁻² = (3 4); σ³(1 2)σ⁻³ = (4 5). (3) Konjugasikan untuk jarak lebih jauh: (2 3)(1 2)(2 3) = (1 3); (3 4)(1 3)(3 4) = (1 4); (4 5)(1 4)(4 5) = (1 5); dan ∀ i ≠ j, (1 i)(1 j)(1 i) = (i j). (4) Karena setiap permutasi di S₅ adalah hasil kali transposisi, maka H = S₅.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi eksplisit pada σ = (1 2 3 4 5) dan τ = (1 2): (σ τ σ⁻¹)(2) = σ(τ(1)) = σ(2) = 3, (σ τ σ⁻¹)(3) = σ(τ(2)) = σ(1) = 2, sementara untuk x ∈ {1, 4, 5}, σ⁻¹(x) ∈ {5, 3, 4} ditambatkan oleh τ lalu dikembalikan ke x oleh σ; jadi σ τ σ⁻¹ = (2 3). Latihan: Buktikan pernyataan lebih umum bahwa di S_p (p prima), ⟨(a b), p-siklus⟩ selalu sama dengan S_p untuk sebarang transposisi (a b).</p>
<h4>Batas Cakupan</h4><p>Berlaku khusus pada S_p (p prima).</p>
<h4>Keterkaitan</h4><p>Menyelesaikan identifikasi Gal(f) = S₅ dari Bab 18C. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6–14.7; Judson, Abstract Algebra (2024), Bab 23 §23.3.</p>
<h4>Kesalahan umum</h4><p>Menggeneralisasi secara keliru ke derajat komposit (seperti n = 4 atau n = 6): di S₄, transposisi (1 3) dan 4-siklus (1 2 3 4) hanya membangkitkan D₄ (berorde 8), bukan S₄!</p>
</details>
<details>
<summary><h3>E. Kesimpulan ketidakselesaian radikal bagi x⁵ − 4x + 2 dan derajat ≥ 5</h3></summary>
<p><strong>Catatan:</strong> karena Gal(x⁵ − 4x + 2) ≅ S₅ tak-terselesaikan (Bab 13E), Teorema Galois (Bab 17E) memastikan akarnya tak dapat dinyatakan dengan radikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup pembuktian Teorema Abel-Ruffini versi Galois untuk x⁵ − 4x + 2 dan merumuskan cara membangun contoh tak-terselesaikan untuk sembarang n ≥ 5.</p>
<h4>Poin bahasan</h4><p>• Gabungan Gal(x⁵ − 4x + 2) ≅ S₅ (Bab 18D) dan ketidakselesaian S₅ (Bab 13E); • penerapan kontrapositif kriteria radikal (Bab 17E); • perluasan contoh untuk n ≥ 5 (misal x^p − 4x + 2 atau dikali faktor linear).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk f(x) = x⁵ − 4x + 2 ∈ ℚ[x], hasil Bab 18D memberi Gal(E/ℚ) ≅ S₅ dan Bab 13E membuktikan S₅ tak-terselesaikan.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Terapkan arah perlu kriteria radikal (Bab 15E / Bab 17E): andaikan x⁵ − 4x + 2 terselesaikan oleh radikal atas ℚ, maka Gal(E/ℚ) wajib terselesaikan. (2) Namun Gal(E/ℚ) ≅ S₅ memuat A₅ sehingga tak-terselesaikan (kontradiksi). (3) Jadi akar x⁵ − 4x + 2 tak dapat diekspresikan melalui operasi +, −, ×, ÷, dan akar pangkat ke-n dari rasional (meski dapat dihitung aproksimasi numeriknya di ℝ dan ℂ). (4) Untuk n ≥ 6, ambil f(x) = (x⁵ − 4x + 2) ∏_{k=1}^{n−5} (x − k) yang medan pemecahnya tetap E dan grup Galoisnya tetap S₅.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan x⁵ − 4x + 2 = 0 tetap punya 3 akar real (≈ −1,5185; 0,5085; 1,2436) dan 2 akar kompleks, tetapi tidak satu pun dari akarnya berada dalam menara radikal mana pun atas ℚ. Contoh lain: x⁵ − 6x + 3 dan x⁷ − 18x⁵ + 24x³ + 128x + 2 (tak-tereduksi lewat Eisenstein p = 2 dan mempunyai tepat 5 akar real serta 2 akar kompleks konjugat, sehingga Gal ≅ S₇ tak-terselesaikan). Latihan: Rancang sebuah polinomial berderajat 6 atas ℚ yang bukan hasil kali dengan faktor linear (tetap tak-tereduksi) dengan grup Galois S₆ atau A₆, atau tunjukkan f(x) = (x⁵ − 4x + 2)(x − 1) tak terselesaikan.</p>
<h4>Batas Cakupan</h4><p>Menutup pembuktian ketidakselesaian kuintik.</p>
<h4>Keterkaitan</h4><p>Menyatukan Bab 13E, Bab 17E, dan Bab 18A–18D. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §56.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa 'tak-terselesaikan oleh radikal' berarti 'tak punya akar real/kompleks'—padahal kelima akarnya ada di ℂ menurut Teorema Dasar Aljabar, hanya tak bisa ditulis dengan tanda akar hingga.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Contoh persamaan terselesaikan dan batas rumus radikal</h2></summary>
<p><strong>Catatan:</strong> Batas: menelaah persamaan berderajat 2, 3, 4, kuintik khusus yang terselesaikan, serta grup siklotomik ℚ(ζ_n), sekaligus menjelaskan batas praktis rumus radikal (seperti casus irreducibilis pada kubik). Penurunan rumus aljabar rinci Cardano/Ferrari bersifat komputasional dan diringkas ke struktur grup Galoisnya.</p>
<details>
<summary><h3>A. Kasus kuadratik dan resolven berderajat dua</h3></summary>
<p><strong>Catatan:</strong> untuk ax² + bx + c = 0 (char ≠ 2), Gal(f) ≤ S₂ ≅ ℤ/2ℤ dan diskriminan Δ = b² − 4ac langsung memberi akar lewat satu akar kuadrat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis struktur Galois polinomial kuadratik serta penurunan langsung rumus kuadratik melalui pendekatan resolven.</p>
<h4>Poin bahasan</h4><p>• Dua kasus Gal(f): {id} (jika √Δ ∈ F) atau ℤ/2ℤ (jika √Δ ∉ F); • hubungan (α₁ − α₂)² = Δ ∈ F; • syarat char(F) ≠ 2.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk f(x) = x² + px + q ∈ F[x] (char(F) ≠ 2) berakar α₁, α₂ di medan pemecah E, hubungan Vieta memberi α₁ + α₂ = −p dan α₁ α₂ = q, dengan diskriminan Δ = (α₁ − α₂)² = p² − 4q.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Jika f tereduksi di F[x], maka α₁, α₂ ∈ F sehingga E = F dan Gal(E/F) = {id}. (2) Jika f tak-tereduksi di F[x], maka E = F(√Δ) dengan [E : F] = 2 dan Gal(E/F) = {id, σ} ≅ ℤ/2ℤ di mana σ(α₁) = α₂. (3) Resolven σ-negatif adalah θ = α₁ − α₂ memenuhi σ(θ) = −θ dan θ² = Δ ∈ F; gabungkan α₁ + α₂ = −p dan α₁ − α₂ = ±√Δ untuk memperoleh α_{1,2} = (−p ± √Δ)/2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x² − 6x + 7 ∈ ℚ[x], Δ = 36 − 28 = 8 = 2⋅2² ∉ ℚ², sehingga Gal(f) ≅ ℤ/2ℤ dan E = ℚ(√2) dengan akar 3 ± √2. Sebaliknya untuk x² − 5x + 6, Δ = 1 ∈ ℚ² memberi Gal(f) = {id}. Latihan: Jelaskan mengapa pada char(F) = 2 (misal 𝔽₂(t)), rumus (−p ± √Δ)/2 gagal karena pembagian 2 = 0, dan periksa x² + x + 1 atas 𝔽₂.</p>
<h4>Batas Cakupan</h4><p>Khusus polinomial kuadratik pada char(F) ≠ 2; kasus char(F) = 2 memakai teori Artin-Schreier.</p>
<h4>Keterkaitan</h4><p>Menghubungkan metode resolven Bab 16 pada kasus p = 2 paling dasar. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Artin, Algebra Ed. 2 (2011), Bab 16 §16.8.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa char(F) ≠ 2 sebelum membagi dengan 2 dalam rumus kuadratik.</p>
</details>
<details>
<summary><h3>B. Medan pemecah kubik, diskriminan, dan casus irreducibilis</h3></summary>
<p><strong>Catatan:</strong> kubik tak-tereduksi f(x) = x³ + px + q atas ℚ ber-grup A₃ jika Δ = −4p³ − 27q² ∈ ℚ² dan S₃ jika Δ ∉ ℚ².</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengklasifikasikan grup Galois kubik tak-tereduksi lewat diskriminan dan menjelaskan fenomena casus irreducibilis secara Galois.</p>
<h4>Poin bahasan</h4><p>• Diskriminan kubik terdepresi Δ = −4p³ − 27q²; • klasifikasi Gal(f) = A₃ (√Δ ∈ F) vs S₃ (√Δ ∉ F); • bukti mengapa casus irreducibilis (Δ positif, f tak-tereduksi) tak bisa dipecahkan oleh radikal real murni.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk f(x) = x³ + px + q ∈ ℚ[x] tak-tereduksi berakar α₁, α₂, α₃, diskriminannya adalah Δ = ((α₁ − α₂)(α₁ − α₃)(α₂ − α₃))² = −4p³ − 27q².</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Uji tanda dan kuadrat Δ: karena setiap permutasi genap di S₃ menambatkan √Δ sementara permutasi ganjil membalik tanda √Δ, berlaku Gal(f) ≤ A₃ ⇔ √Δ ∈ ℚ. (2) Karena f tak-tereduksi, 3 | |Gal(f)| (Bab 12B); maka Gal(f) = A₃ jika Δ ∈ ℚ², dan Gal(f) = S₃ jika Δ ∉ ℚ². (3) Casus irreducibilis: jika Δ positif, ketiga akar real (E ⊂ ℝ); namun pada sebarang menara radikal real murni L₀ ⊂ … ⊂ L_r ⊂ ℝ, setiap perluasan berderajat prima ganjil yang dibentuk dengan menyisipkan akar real a^{1/p} tidak dapat berupa perluasan Galois siklik (karena akar satuan primitif ζ_p ∉ ℝ), sehingga perluasan Galois siklik berderajat 3 (Δ ∈ ℚ²) tak dapat termuat dalam menara radikal real murni.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x³ − 3x + 1 ∈ ℚ[x] (tak-tereduksi, uji akar rasional ±1 gagal), Δ = −4(−27) − 27(1) = 81 = 9² ∈ ℚ², sehingga Gal(f) ≅ A₃ ≅ ℤ/3ℤ berderajat 3 di ℝ; namun rumus Cardano memberi akar berupa jumlah dua akar kubik kompleks konjugat karena Δ positif. Latihan: Hitung diskriminan dan tentukan Gal(f) untuk f(x) = x³ − 2x + 2 dan g(x) = x³ − 7x + 6.</p>
<h4>Batas Cakupan</h4><p>Tidak menurunkan rumus Cardano baris demi baris, melainkan membedah struktur grup dan batas realitas akarnya.</p>
<h4>Keterkaitan</h4><p>Memperdalam Bab 11 dan Bab 12E untuk kubik umum. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6–14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.8.</p>
<h4>Kesalahan umum</h4><p>Mengira adanya bilangan imajiner i dalam rumus Cardano berarti akar persamaannya pasti kompleks.</p>
</details>
<details>
<summary><h3>C. Kuartik terselesaikan dengan batas atas orde 24 dan kubik resolven</h3></summary>
<p><strong>Catatan:</strong> setiap kuartik terselesaikan karena S₄ terselesaikan melalui V₄ ⊴ A₄ ⊴ S₄, dan grup Galoisnya diidentifikasi lewat kubik resolven.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkaji deret terselesaikan pada kuartik serta penggunaan kubik resolven untuk membedakan 5 kandidat subgrup transitif S₄.</p>
<h4>Poin bahasan</h4><p>• Konstruksi kubik resolven r(x) dengan akar y₁ = α₁α₂ + α₃α₄, y₂ = α₁α₃ + α₂α₄, y₃ = α₁α₄ + α₂α₃; • hubungan Gal(r) ≅ Gal(f) / (Gal(f) ∩ V₄); • pemisahan kasus S₄, A₄, D₄, C₄, V₄.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk kuartik terdepresi x⁴ + px² + qx + r ∈ F[x] berakar α₁, α₂, α₃, α₄, kubik resolven didefinisikan melalui y₁ = α₁α₂ + α₃α₄, y₂ = α₁α₃ + α₂α₄, y₃ = α₁α₄ + α₂α₃ sebagai r(x) = ∏_{i=1}³ (x − y_i) = x³ − px² − 4rx + (4pr − q²).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Periksa aksi S₄ pada {y₁, y₂, y₃}: subgrup yang menambatkan ketiga y_i sekaligus tepat V₄ = {id, (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} ⊴ S₄. (2) Maka medan pemecah K dari kubik resolven r(x) adalah submedan tetap E^{Gal(f) ∩ V₄}, dan Gal(K/F) ≅ Gal(f) / (Gal(f) ∩ V₄) ≤ S₃. (3) Klasifikasi: jika r(x) tak-tereduksi, Gal(f) adalah S₄ (Δ ∉ F²) atau A₄ (Δ ∈ F²); jika r(x) punya 1 akar di F, Gal(f) adalah D₄ atau ℤ/4ℤ; jika r(x) terpecah penuh di F, Gal(f) = V₄.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x⁴ − 2 (p = 0, q = 0, r = −2), kubik resolvennya adalah r(x) = x³ + 8x = x(x² + 8) yang punya tepat 1 akar di ℚ (yaitu x = 0), mengonfirmasi Gal(x⁴ − 2) ≅ D₄ (berorde 8). Sebaliknya untuk f(x) = x⁴ + x + 1 (p = 0, q = 1, r = 1), r(x) = x³ − 4x − 1 tak-tereduksi di ℚ[x] dan berdiskriminan 229 ∉ ℚ², sehingga Gal(f) = S₄. Latihan: Hitung kubik resolven untuk x⁴ − 10x² + 1 (polinomial minimal √2 + √3) dan verifikasi bahwa r(x) terpecah penuh menjadi faktor linear di ℚ[x].</p>
<h4>Batas Cakupan</h4><p>Khusus struktur Galois kuartik dan kubik resolven.</p>
<h4>Keterkaitan</h4><p>Melengkapi pertanyaan terbuka dari Bab 12E untuk derajat 4. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6; Artin, Algebra Ed. 2 (2011), Bab 16 §16.9.</p>
<h4>Kesalahan umum</h4><p>Menganggap seluruh polinomial berderajat 4 punya grup Galois S₄.</p>
</details>
<details>
<summary><h3>D. Kuintik yang terselesaikan oleh radikal</h3></summary>
<p><strong>Catatan:</strong> derajat ≥ 5 tidak otomatis tak-terselesaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi contoh dan kelas polinomial kuintik yang terselesaikan oleh radikal beserta struktur subgrup terselesaikan di S₅.</p>
<h4>Poin bahasan</h4><p>• Daftar subgrup transitif terselesaikan di S₅: C₅ (orde 5), D₅ (orde 10), F₂₀ = AGL(1, 𝔽₅) (orde 20); • contoh nyata x⁵ − 2 (Gal = F₂₀) dan submedan ℚ(ζ₁₁)⁺ (Gal = C₅); • verifikasi deret terselesaikan F₂₀ ⊳ D₅ ⊳ C₅ ⊳ {id}.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup transitif di S₅ terbagi menjadi dua kelompok: yang tak-terselesaikan (A₅ berorde 60, S₅ berorde 120) dan yang terselesaikan (C₅ berorde 5, D₅ berorde 10, dan grup Frobenius F₂₀ = ℤ/5ℤ ⋊ (ℤ/5ℤ)^× berorde 20).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Untuk polinomial f(x) = x⁵ − a (a ∈ ℚ \ ℚ⁵, misal x⁵ − 2): medan pemecahnya adalah E = ℚ(⁵√2, ζ₅) berderajat 5 ⋅ 4 = 20 atas ℚ, dengan deret normal ℚ ⊂ ℚ(ζ₅) ⊂ E. (2) Cek Gal(E/ℚ): Gal(E/ℚ(ζ₅)) ≅ ℤ/5ℤ dan Gal(ℚ(ζ₅)/ℚ) ≅ ℤ/4ℤ, sehingga Gal(E/ℚ) ≅ F₂₀ terselesaikan via {id} ⊴ ℤ/5ℤ ⊴ F₂₀. (3) Secara umum, kriteria Galois menjamin f(x) berderajat 5 terselesaikan oleh radikal jika dan hanya jika Gal(f) ≤ F₂₀ (hingga konjugasi di S₅).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial x⁵ − 2 punya 1 akar real dan 4 akar kompleks sehingga konjugasi kompleks berbentuk produk dua transposisi lepas (2 5)(3 4) (bukan transposisi tunggal!); grup Galoisnya F₂₀ berorde 20 dan akarnya memang ⁵√2 ⋅ ζ₅^k (radikal). Polinomial siklik kuintik x⁵ + x⁴ − 4x³ − 3x² + 3x + 1 (faktor di ℚ(ζ₁₁)) ber-grup C₅ juga terselesaikan. Latihan: Buktikan bahwa f(x) = x⁵ − 15x + 12 (polinomial Weber) atau x⁵ + 15x + 12 punya grup F₂₀ atau cek apakah x⁵ − 5x + 12 terselesaikan (uji faktor modulo prima atau diskriminan kuadrat).</p>
<h4>Batas Cakupan</h4><p>Menunjukkan contoh terselesaikan di derajat 5 tanpa membahas klasifikasi penuh grup Galois berderajat ≥ 6.</p>
<h4>Keterkaitan</h4><p>Menjadi penyeimbang langsung bagi Bab 18 (kuintik S₅). Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6–14.7; Lang, Algebra Ed. 3 (2002), Bab VI §2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan 'persamaan derajat 5 tak bisa diselesaikan dengan rumus radikal' secara mutlak.</p>
</details>
<details>
<summary><h3>E. Grup siklotomik dan keterselesaian akar satuan atas rasional</h3></summary>
<p><strong>Catatan:</strong> Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/nℤ)^× selalu abelian (sehingga terselesaikan), memungkinan ekspresi radikal bagi semua ζ_n dan konstruksi segi-n beraturan Gauss.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkaji struktur grup Galois ekstensi siklotomik ℚ(ζ_n)/ℚ, keterselesaiannya oleh radikal, dan hubungannya dengan konstruksi poligon beraturan.</p>
<h4>Poin bahasan</h4><p>• Isomorfisme Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/nℤ)^× berorde φ(n); • ketaktereduksian polinomial siklotomik Φ_n(x) atas ℚ; • kriteria Gauss: segi-n dapat dikonstruksi jangka-penggaris ⇔ φ(n) = 2^k.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 1, polinomial siklotomik ke-n adalah Φ_n(x) = ∏_{gcd(k,n)=1} (x − ζ_n^k) ∈ ℤ[x] berderajat φ(n), yang tak-tereduksi di ℚ[x].</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Karena Φ_n(x) tak-tereduksi, [ℚ(ζ_n) : ℚ] = φ(n) dan Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/nℤ)^× (abelian, otomatis terselesaikan). (2) Akibat Teorema Galois (Bab 17E), setiap ζ_n dapat dinyatakan dengan radikal atas ℚ (bahkan cos(2π/p) ∀ prima p dapat ditulis dengan radikal!). (3) Konstruksi jangka dan penggaris menuntut derajat [ℚ(ζ_n) : ℚ] = φ(n) berupa pangkat 2, yaitu φ(n) = 2^k, yang menurut faktorisasi φ(n) terjadi tepat bila n = 2^a p₁ ⋯ p_s dengan p_i prima Fermat berbeda (2^{2^m} + 1).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 17 (prima Fermat), φ(17) = 16 = 2⁴ dan Gal(ℚ(ζ₁₇)/ℚ) ≅ ℤ/16ℤ punya menara submedan kuadratik berantai ℚ ⊂ K₁ ⊂ K₂ ⊂ K₃ ⊂ ℚ(cos(2π/17)) berderajat 2, 4, 8, 16; sehingga segi-17 beraturan dapat dikonstruksi dengan jangka dan penggaris (hasil terkenal Gauss 1796). Sebaliknya untuk n = 7, φ(7) = 6 bukan pangkat 2 (segi-7 tak bisa dikonstruksi jangka-penggaris), tetapi tetap terselesaikan oleh radikal (dengan akar kubik). Latihan: Tentukan ukuran menara kuadratik untuk cos(2π/5) dan tuliskan bentuk radikalnya.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 19; bukti lengkap ketaktereduksian Φ_n(x) atas ℚ merujuk ke Buku 20 §13.6.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 14B dan Bab 17E pada ekstensi siklotomik. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §55.</p>
<h4>Kesalahan umum</h4><p>Mengacaukan syarat 'dapat dikonstruksi jangka dan penggaris' (derajat harus 2^k) dengan syarat 'terselesaikan oleh radikal' (grup Galois cukup terselesaikan, derajat boleh memuat prima ganjil).</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Sintesis korespondensi Galois dan kriteria solvabilitas</h2></summary>
<p><strong>Catatan:</strong> Batas: merangkum dua prototipe utama kisi Galois (V₄ dan S₃), menyusun daftar periksa audit normalitas menara dan kriteria radikal, serta memetakan batas generalisasi ke karakteristik p, ekstensi tak-berhingga, dan jembatan menuju Medan Hingga (Buku 22).</p>
<details>
<summary><h3>A. Dossier ringkas V₄ sebagai arketipe ekstensi abelian</h3></summary>
<p><strong>Catatan:</strong> V₄ merangkum kasus seluruh subgrup normal, pembalikan kisi simetris, dan dekomposisi kompositum submedan kuadratik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonsolidasikan perbandingan kisi abelian V₄ versus ℤ/4ℤ sebagai templat verifikasi untuk ekstensi Galois abelian berhingga.</p>
<h4>Poin bahasan</h4><p>• 5 simpul kisi simetris dan seluruh submedan normal; • verifikasi [E:K] = |H|, [K:F] = [G:H], irisan, dan kompositum; • pemanfaatan teorema struktur grup abelian berhingga untuk ekstensi abelian umum.</p>
<h4>Definisi &amp; notasi</h4><p>Pada perluasan abelian G = Gal(E/F) (seperti V₄ ≅ ℤ/2ℤ × ℤ/2ℤ pada ℚ(√p, √q)/ℚ), setiap subgrup H ≤ G normal di G (H ⊴ G) sehingga setiap submedan tengah K/F otomatis Galois dengan Gal(K/F) ≅ G/H.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Cek daftar periksa abelian: verifikasi derajat penuh [E : F] = |G|. (2) Dekomposisi G menjadi hasil kali langsung grup siklik prima (untuk V₄: ℤ/2ℤ × ℤ/2ℤ). (3) Pastikan jumlah submedan per derajat sama persis dengan jumlah subgrup per indeks (untuk V₄: 1 + 3 + 1 = 5). (4) Verifikasi irisan dua submedan kuadratik berbeda = ℚ dan kompositumnya = E.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Perbandingan dua grup berorde 4 atas ℚ: pada ℚ(√2, √3) (G = V₄) terdapat 3 submedan kuadratik berbeda (ℚ(√2), ℚ(√3), ℚ(√6)), sementara pada ℚ(ζ₅) (G = ℤ/4ℤ) hanya terdapat 1 submedan kuadratik (ℚ(√5)); keduanya sama-sama punya seluruh submedan normal atas ℚ. Latihan: Gunakan templat abelian untuk memprediksi jumlah total submedan tengah ℚ dan ℚ(√2, √3, √5) (G ≅ (ℤ/2ℤ)³ berorde 8: ada 7 submedan berderajat 2 dan 7 berderajat 4).</p>
<h4>Batas Cakupan</h4><p>Khusus merangkum kasus abelian berhingga.</p>
<h4>Keterkaitan</h4><p>Menyintesis Bab 7–10. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2 &amp; §14.5; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §54.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap perluasan berderajat p² punya lebih dari satu submedan tengah.</p>
</details>
<details>
<summary><h3>B. Dossier ringkas S₃ sebagai arketipe ekstensi tak-abelian</h3></summary>
<p><strong>Catatan:</strong> S₃ memperlihatkan perbedaan tegas antara submedan normal (ℚ(ω) ↔ A₃) dan tiga submedan tak-normal yang saling konjugat (ℚ(ω^k ∛2)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonsolidasikan perbandingan kisi tak-abelian S₃ versus D₄ sebagai templat kerja untuk menganalisis ekstensi Galois tak-abelian.</p>
<h4>Poin bahasan</h4><p>• Pemisahan subgrup normal A₃ ⊴ S₃ dari 3 subgrup tak-normal berorde 2; • aksi konjugasi grup memetakan 3 submedan kubik satu sama lain; • verifikasi grup hasil bagi S₃/A₃ ≅ Gal(ℚ(ω)/ℚ).</p>
<h4>Definisi &amp; notasi</h4><p>Dalam grup tak-abelian terkecil G = S₃ berorde 6, kisi subgrup punya 6 simpul: {id}, ⟨s⟩, ⟨sr⟩, ⟨sr²⟩ (tiga konjugat tak-normal berorde 2), A₃ (normal berorde 3), dan S₃.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi subgrup normal sejati: hanya A₃ ⊴ S₃, sehingga di antara F dan E hanya ada 1 submedan normal sejati (berderajat [S₃ : A₃] = 2). (2) Identifikasi kelas konjugasi subgrup tak-normal: tiga subgrup berorde 2 saling konjugat, memberi 3 submedan isomorfik tetapi berbeda dan tak-normal atas F. (3) Cek tidak adanya pembatasan ρ : S₃ → Aut(K/F) bagi K tak-normal (memang |Aut(ℚ(∛2)/ℚ)| = 1 ≠ 3).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Setiap polinomial kubik tak-tereduksi dengan Δ ∉ ℚ² atas ℚ (seperti x³ − 2 atau x³ − x − 1) memberi dossier kisi 6 simpul yang identik secara abstrak: satu submedan kuadratik normal ℚ(√Δ) dan tiga submedan kubik konjugat ℚ(α₁), ℚ(α₂), ℚ(α₃). Latihan: Bandingkan jumlah submedan normal dan tak-normal pada kisi D₄ (berorde 8, punya 1 subgrup normal berorde 2 dan 3 subgrup normal berorde 4, serta 4 subgrup tak-normal berorde 2).</p>
<h4>Batas Cakupan</h4><p>Merangkum arketipe S₃ dari Bab 11.</p>
<h4>Keterkaitan</h4><p>Menyintesis Bab 9 dan Bab 11. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2; Artin, Algebra Ed. 2 (2011), Bab 16 §16.7–16.8.</p>
<h4>Kesalahan umum</h4><p>Mencoba mengklaim submedan berderajat 3 dalam perluasan S₃ bisa punya automorfisme non-trivial atas medan dasar.</p>
</details>
<details>
<summary><h3>C. Protokol audit normalitas pada menara medan</h3></summary>
<p><strong>Catatan:</strong> sifat normal tidak transitif (K/F normal dan E/K normal tidak menjamin E/F normal), sehingga normalitas menara wajib diaudit di grup induk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun protokol langkah demi langkah untuk mengaudit normalitas tiap tingkat menara medan dan mendeteksi kegagalan ketransitifan normalitas.</p>
<h4>Poin bahasan</h4><p>• Contoh kontra ketransitifan normalitas: ℚ ⊂ ℚ(√2) ⊂ ℚ(⁴√2); • perbedaan syarat subnormal (H_i ⊴ H_{i−1}) vs normal penuh (H_i ⊴ G); • daftar periksa 4 langkah audit menara.</p>
<h4>Definisi &amp; notasi</h4><p>Diberikan menara F = K₀ ⊂ K₁ ⊂ … ⊂ K_m ⊆ L̃ dengan L̃/F Galois dan G = Gal(L̃/F), H_i = Gal(L̃/K_i).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Cek normalitas lokal K_i/K_{i−1}: periksa apakah H_i ⊴ H_{i−1} (cukup untuk deret subnormal dan penerapan Teorema Isomorfisme lokal Gal(K_i/K_{i−1}) ≅ H_{i−1}/H_i). (2) Cek normalitas global K_i/F: periksa apakah H_i ⊴ G (yaitu σ(K_i) = K_i untuk seluruh σ ∈ G, bukan hanya H_{i−1}). (3) Jika diperlukan normalitas penuh atas F di ujung menara, lakukan penutupan normal L̃ dengan memasukkan semua konjugat (Bab 15B).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada menara ℚ ⊂ ℚ(√2) ⊂ ℚ(⁴√2), setiap tingkat berderajat 2 sehingga ℚ(√2)/ℚ normal dan ℚ(⁴√2)/ℚ(√2) normal! Namun ℚ(⁴√2)/ℚ tak-normal (di E = ℚ(i, ⁴√2) ber-grup D₄, subgrup H₂ = ⟨s⟩ normal di H₁ = ⟨r², s⟩ ≅ V₄, tetapi tak-normal di D₄ penuh). Latihan: Audit menara ℚ ⊂ ℚ(√2) ⊂ ℚ(√(2 + √2)) dan tunjukkan apakah tingkat akhirnya normal atas ℚ (petunjuk: polinomial minimalnya x⁴ − 4x² + 2 berdiskriminan 2048 dan cek akar √(2 − √2) = √2 / √(2 + √2)).</p>
<h4>Batas Cakupan</h4><p>Khusus untuk audit menara medan berhingga; audit kriteria radikal digabung pada Bab 20D.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9B, Bab 14D, dan Bab 15B dalam protokol praktis. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.2 &amp; §14.7; Fraleigh, First Course in Abstract Algebra Ed. 7 (2003), §53.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan bahwa karena perluasan berderajat 2 selalu normal, maka rantai bertingkat perluasan berderajat 2 pasti normal atas medan paling dasar.</p>
</details>
<details>
<summary><h3>D. Protokol audit kriteria keterselesaian oleh radikal</h3></summary>
<p><strong>Catatan:</strong> menguji keterselesaian f(x) ∈ F[x] secara sistematis dimulai dari cek karakteristik, faktorisasi, aksi pada akar, deret grup, hingga penutup radikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alur kerja terpadu untuk memutus apakah suatu polinomial f(x) ∈ F[x] terselesaikan oleh radikal atau punya obstruksi tak-terselesaikan.</p>
<h4>Poin bahasan</h4><p>• Langkah 1: Cek char(F) = 0 (atau char(F) ∤ |G|) dan faktorkan f(x) menjadi komponen tak-tereduksi; • Langkah 2: Periksa derajat atau identifikasi Gal(f) ≤ S_n; • Langkah 3: Uji keterpecahan deret abelian/prima pada Gal(f) vs keberadaan faktor sederhana tak-abelian (A_n, n ≥ 5).</p>
<h4>Definisi &amp; notasi</h4><p>Alur audit keterselesaian untuk f(x) ∈ F[x] berderajat n (char(F) = 0) menguji apakah grup Galois medan pemecah Gal(E/F) termasuk kelas grup terselesaikan.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Faktorkan f = f₁ ⋯ f_t atas F; jika setiap f_k berderajat ≤ 4, langsung simpulkan terselesaikan (karena Gal(f) ≤ ∏ S_{deg(f_k)} terselesaikan). (2) Jika ada faktor f_k berderajat ≥ 5, hitung atau batasi Gal(f_k): uji apakah f_k siklotomik/biner (x^n − a) atau ber-grup Frobenius (terselesaikan), atau uji apakah memuat transposisi dan p-siklus (Bab 18C–18D) atau reduksi modulo prima p (Teorema Dedekind/Frobenius) yang memberi S_n atau A_n. (3) Jika hasil konstruksi membuktikan Gal(E/F) tak-terselesaikan, hentikan pencarian rumus radikal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Audit pada f(x) = (x² + 1)(x⁵ − 6x + 3) atas ℚ: faktor pertama berderajat 2 (terselesaikan), tetapi faktor kedua x⁵ − 6x + 3 tak-tereduksi (Eisenstein p = 3), punya 3 akar real dan 2 kompleks (f'(x) = 5x⁴ − 6 memberi 2 titik kritis, f(−2) = −17, f(−1) = 8, f(1) = −2, f(2) = 23), sehingga Gal(x⁵ − 6x + 3) ≅ S₅ yang muncul sebagai hasil bagi Gal(f); alhasil f tak-terselesaikan oleh radikal. Latihan: Terapkan 3 langkah audit pada g(x) = (x⁴ − 2)(x⁵ − 1) atas ℚ.</p>
<h4>Batas Cakupan</h4><p>Memakai Teorema Frobenius/Dedekind mod p hanya sebagai catatan batas atau pengantar lanjutan.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 12–19 ke dalam satu alur audit operasional. Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.6–14.7; Artin, Algebra Ed. 2 (2011), Bab 16 §16.12.</p>
<h4>Kesalahan umum</h4><p>Menguji hanya satu faktor dari polinomial tereduksi dan menyimpulkan seluruh polinomial terselesaikan padahal faktor lain ber-grup S₅.</p>
</details>
<details>
<summary><h3>E. Pagar generalisasi: karakteristik p, ekstensi tak-berhingga, dan jembatan ke Buku 22</h3></summary>
<p><strong>Catatan:</strong> Teorema Galois berhingga di char(F) = 0 punya batas tegas yang membuka tiga cabang lanjutan: teori Artin-Schreier di char(p), teori Krull untuk ekstensi tak-berhingga, dan struktur medan hingga 𝔽_{p^n}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan batas berlakunya teori Galois klasik buku ini dan menjembatani pembaca menuju kajian Medan Hingga pada Buku 22.</p>
<h4>Poin bahasan</h4><p>• Batas 1 (char(p)): ekstensi siklik berderajat p berbentuk x^p − x − a (Artin-Schreier), bukan x^p − a; • Batas 2 ([E:F] = ∞): korespondensi hanya berlaku untuk subgrup tertutup dalam topologi Krull; • Jembatan Buku 22: medan hingga 𝔽_{p^n}/𝔽_p sebagai ekstensi Galois siklik murni.</p>
<h4>Definisi &amp; notasi</h4><p>Empat pilar buku ini bergantung pada: [E : F] berhingga (untuk Teorema Artin Bab 5 dan bijeksi penuh Bab 7), serta char(F) ∤ n (untuk pemecahan radikal dengan akar satuan ζ_n di Bab 14–17).</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Tandai batas karakteristik p: pada char(F) = p positif, x^p − a tak-terpisahkan (Bab 2D), sehingga ekstensi Galois siklik berderajat p dibangun lewat polinomial Artin-Schreier x^p − x − a = 0. (2) Tandai batas derajat tak-berhingga: untuk E = ℚ̄/ℚ, subgrup padat di Gal(ℚ̄/ℚ) punya medan tetap yang sama dengan penutup topologisnya (Teori Galois Krull). (3) Jembatan ke Buku 22: setiap ekstensi berhingga medan hingga 𝔽_{p^n}/𝔽_p bersifat Galois siklik berorde n yang dibangkitkan oleh automorfisme Frobenius φ(x) = x^p.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Atas 𝔽₃, polinomial f(x) = x³ − x − 1 tak-tereduksi dan berakar α, α + 1, α + 2 di 𝔽₂₇; pemetaan σ(α) = α + 1 membangkitkan Gal(𝔽₂₇/𝔽₃) ≅ ℤ/3ℤ tanpa memerlukan akar satuan ke-3 (yang tak ada di 𝔽₃ karena 3 = 0). Latihan: Verifikasi bahwa pada 𝔽₂, polinomial x² + x + 1 ialah bentuk Artin-Schreier x² − x − 1 = 0 dengan akar α dan α + 1 = α² yang memberi 𝔽₄.</p>
<h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Buku 21.</p>
<h4>Keterkaitan</h4><p>Menyambungkan Bab 2D, Bab 3E, dan Bab 17E ke cakrawala teori aljabar lanjutan serta mengantar langsung ke Buku 22 (Medan Hingga). Sumber: Dummit &amp; Foote, Abstract Algebra Ed. 3 (2004), Bab 14 §14.3 &amp; §14.9; Lang, Algebra Ed. 3 (2002), Bab VI §6 &amp; §14.</p>
<h4>Kesalahan umum</h4><p>Memaksakan teorema Galois berhingga atau Teorema Kummer mentah-mentah ke perluasan tak-berhingga maupun ekstensi berderajat p di karakteristik p.</p>
</details>
</details>
