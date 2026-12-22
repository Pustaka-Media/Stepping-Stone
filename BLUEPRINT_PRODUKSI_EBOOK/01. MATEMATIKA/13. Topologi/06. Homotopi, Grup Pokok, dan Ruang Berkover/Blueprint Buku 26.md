<h1>Ruang Berkover: Klasifikasi dan Tindakan Deck</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> sifat lipatan, sifat angkat pemetaan, tindakan deck, serta klasifikasi ruang berkover termasuk yang universal; homotopi lanjutan menjadi milik Buku 24, dan aksi grup pada ruang secara umum menjadi milik Buku 38.</p>

<details>
<summary><h2>Bab 1: Gagasan Ruang Berkover dan Lingkungan Terlipat Rata</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan definisi dasar peta berkover, lingkungan yang terlipat rata (evenly covered), serta serat diskrit sebagai fondasi seluruh buku. Batas cakupan menjaga homotopi lanjutan tetap di Buku 24 dan aksi grup umum di Buku 38.</p>

  <details>
  <summary><h3>A. Intuisi geometris lipatan dan peta berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan gagasan ruang E yang terlipat merata di atas ruang basis B menggunakan analogi heliks di atas lingkaran. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gambaran heliks t ↦ (cos 2πt, sin 2πt, t) di atas S¹ (Hatcher, 2002)</li>
    <li>Proyeksi vertikal dan pengulangan lokal lembaran</li>
    <li>Peran kerataan lokal tanpa mensyaratkan hasil kali global</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara intuitif, ruang berkover adalah ruang E yang di sekitar setiap titik b ∈ B tampak seperti tumpukan salinan lepas dari lingkungan terbuka U ∋ b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamatan: (1) Pilih titik b ∈ B; (2) Cari lingkungan terbuka U ∋ b; (3) Periksa prapeta p⁻¹(U) apakah terpecah menjadi lembaran terbuka saling lepas; (4) Verifikasi tiap lembaran dipetakan homeomorfik ke U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta p : ℝ → S¹, p(t) = e^{2πit}, memetakan setiap interval terbuka (k − 1/4, k + 1/4) secara homeomorfik ke busur terbuka di sekitar 1 ∈ S¹. Jawaban: prapeta busur tersebut adalah gabungan lepas interval sepanjang ℝ. Latihan: Gambarkan prapeta busur terbuka di sekitar i ∈ S¹ di bawah p(t) = e^{2πit}.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas syarat keterhubungan jalan maupun aksi grup pada serat.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 1 menuju definisi formal lingkungan terlipat rata pada Bab 1.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap peta kontinu surjektif adalah peta berkover tanpa memeriksa struktur lokal lembaran.</p>

  </details>

  <details>
  <summary><h3>B. Definisi formal peta berkover dan lingkungan terlipat rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan definisi standar peta berkover p : E → B beserta syarat homeomorfisme pada setiap lembaran. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat p kontinu dan surjektif (Munkres, 2000)</li>
    <li>Definisi evenly covered neighborhood U ⊂ B</li>
    <li>Pemecahan p⁻¹(U) = ⊔_{α∈I} V_α dengan p|_{V_α} : V_α → U homeomorfisme</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kontinu surjektif p : E → B disebut peta berkover (covering map) bila setiap b ∈ B memiliki lingkungan terbuka U sehingga p⁻¹(U) adalah gabungan saling lepas himpunan terbuka V_α di E dan pembatasan p|_{V_α} : V_α → U merupakan homeomorfisme untuk setiap α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji definisi: (1) Pastikan p kontinu dan surjektif; (2) Ambil b ∈ B sebarang; (3) Tentukan U terbuka ∋ b; (4) Dekomposisi p⁻¹(U) menjadi komponen terbuka saling lepas; (5) Buktikan tiap pembatasan bijektif, kontinu, dan terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p : ℝ → S¹, p(t) = e^{2πit}, dan titik b = −1 ∈ S¹, pilih U = S¹ \ {1}. Maka p⁻¹(U) = ⋃_{k∈ℤ} (k, k + 1), dan pembatasan p pada tiap (k, k + 1) adalah homeomorfisme ke U. Jawaban: U = S¹ \ {1} terlipat rata. Latihan: Verifikasi bahwa U = S¹ \ {−1} juga terlipat rata.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi surjektif dipakai di seluruh buku; beberapa referensi membolehkan titik dengan serat kosong yang tidak digunakan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat baku bagi seluruh sifat keterbukaan dan sifat lokal pada Bab 1.C–E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat bahwa p|_{V_α} harus berupa homeomorfisme (bukan sekadar bijeksi kontinu).</p>

  </details>

  <details>
  <summary><h3>C. Serat diskrit dan kardinalitas lembaran (derajat lipatan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa serat p⁻¹(b) selalu diskrit dan jumlah lembarannya konstan lokal pada ruang basis B. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi subruang diskrit pada serat p⁻¹(b) (Lee, 2011)</li>
    <li>Kekonstanan lokal fungsi b ↦ |p⁻¹(b)|</li>
    <li>Aplikasi: pada ruang basis terhubung B, semua serat berkardinalitas sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta berkover p : E → B, serat di atas b ∈ B adalah p⁻¹(b). Bila B terhubung, kardinalitas |p⁻¹(b)| disebut derajat atau jumlah lembaran (sheet count) kover.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti kekonstanan lokal: (1) Ambil U terlipat rata di sekitar b dengan κ lembaran V_α; (2) Untuk setiap x ∈ U, tiap V_α memuat tepat satu titik dari p⁻¹(x); (3) Oleh karena itu |p⁻¹(x)| = |p⁻¹(b)| untuk semua x ∈ U; (4) Himpunan {x : |p⁻¹(x)| = κ} terbuka dan tertutup di B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta p_n : S¹ → S¹, p_n(z) = zⁿ (n ≥ 1), memiliki serat p_n⁻¹(1) = {e^{2πik/n} : k = 0, …, n − 1} berkardinalitas n di setiap titik S¹. Jawaban: p_n adalah kover berlembar-n (n-sheeted cover). Latihan: Buktikan bahwa p_n⁻¹(1) bertopologi diskrit di dalam S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasikan kover berlembar tak hingga secara kardinalitas himpunan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada perhitungan indeks subgrup [π₁(B) : p_*π₁(E)] di Bab 4.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jumlah lembaran konstan di seluruh B walaupun B tidak terhubung.</p>

  </details>

  <details>
  <summary><h3>D. Homeomorfisme lokal dan peta terbuka dari peta berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peta berkover dari sekadar homeomorfisme lokal melalui contoh tandingan klasik. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap peta berkover adalah homeomorfisme lokal dan peta terbuka (Munkres, 2000)</li>
    <li>Contoh tandingan: p : (0, 3) → S¹, p(t) = e^{2πit}</li>
    <li>Mengapa homeomorfisme lokal belum tentu terlipat rata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta p : E → B disebut homeomorfisme lokal bila setiap e ∈ E memiliki lingkungan terbuka V sehingga p(V) terbuka dan p|_V : V → p(V) homeomorfisme.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda: (1) Untuk peta berkover, syarat U berlaku global untuk seluruh p⁻¹(U); (2) Pada homeomorfisme lokal, cukup ada satu lingkungan V di sekitar tiap titik e ∈ E; (3) Cari titik batas b ∈ B yang prapetanya memiliki komponen 'terpotong'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembatasan p : (0, 3) → S¹, p(t) = e^{2πit}, bersifat kontinu, surjektif, dan homeomorfisme lokal. Namun di sekitar b = 1, prapeta busur kecil U selalu memuat komponen (0, ε) yang tidak mencakup titik 1, sehingga gagal homeomorfik ke U. Jawaban: p bukan peta berkover. Latihan: Jelaskan mengapa eksponensial p : ℝ → ℝ⁺ bukan tandingan (ia homeomorfisme global).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis peta terbuka umum tanpa sifat lipatan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat kekompakan untuk menjamin homeomorfisme lokal menjadi kover (Bab 2.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan homeomorfisme lokal surjektif dengan peta berkover.</p>

  </details>

  <details>
  <summary><h3>E. Contoh kanonik: kover garis atas lingkaran dan eksponensial kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi secara penuh beberapa contoh standar ruang berkover yang akan dipakai berulang di seluruh buku. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kover universal exp : ℝ → S¹ dan exp : ℂ → ℂ \ {0} (Hatcher, 2002)</li>
    <li>Kover p_n : S¹ → S¹ dan kover bola ke ruang projektif Sⁿ → ℝPⁿ</li>
    <li>Kover torus ℝ² → T² = S¹ × S¹</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta q : Sⁿ → ℝPⁿ memetakan setiap titik x ∈ Sⁿ ke kelas antipodal {x, −x}. Peta exp : ℂ → ℂ* memetakan z = x + iy ke e^x(cos y + i sin y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi Sⁿ → ℝPⁿ: (1) Ambil titik [x] ∈ ℝPⁿ; (2) Pilih belahan terbuka H_x = {y ∈ Sⁿ : ⟨x, y⟩ lebih dari 0}; (3) Tetapkan U = q(H_x); (4) Prapeta q⁻¹(U) = H_x ⊔ (−H_x) terpecah menjadi dua komponen terbuka lepas yang masing-masing homeomorfik ke U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada S² → ℝP², setiap titik [x] memiliki tepat 2 prapeta {x, −x}, sehingga ini merupakan kover 2-lembar (double cover). Jawaban: q adalah peta berkover 2-lembar. Latihan: Tuliskan lingkungan terlipat rata bagi titik z₀ = 1 ∈ ℂ* di bawah exp : ℂ → ℂ*.</p>

  <h4>Batas Cakupan</h4>
  <p>Kover kompleks Riemann multi-lembar yang bercabang (branched cover) berada di luar cakupan peta berkover baku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bank contoh utama bagi sifat angkat (Bab 3–5) dan tindakan deck (Bab 9–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peta p : ℂ → ℂ, p(z) = z², adalah peta berkover (gagal di z = 0).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Operasi Konstruksi dan Kriteria Kecukupan Peta Berkover</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun cara membentuk ruang berkover baru melalui hasil kali, pembatasan, dan komposisi, serta menguji kapan homeomorfisme lokal dinaikkan statusnya menjadi peta berkover.</p>

  <details>
  <summary><h3>A. Pembatasan peta berkover pada subruang dan komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bagaimana peta berkover bekerja saat domain atau kodomain dibatasi. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan ke p⁻¹(A) → A untuk sebarang subruang A ⊂ B (Munkres, 2000)</li>
    <li>Pembatasan ke komponen jalan E₀ dari E jika B terhubung jalan lokal</li>
    <li>Bahaya membatasi domain ke subruang sembarang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : E → B peta berkover dan A ⊂ B subruang, maka pembatasan p|_{p⁻¹(A)} : p⁻¹(A) → A selalu menjadi peta berkover dengan lingkungan terlipat rata U ∩ A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Ambil a ∈ A dan U terbuka di B yang terlipat rata; (2) Tetapkan U' = U ∩ A terbuka di A; (3) Prapeta (p|_{p⁻¹(A)})⁻¹(U') = ⊔ (V_α ∩ p⁻¹(A)); (4) Setiap pembatasan tetap homeomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membatasi exp : ℂ → ℂ* ke A = S¹ ⊂ ℂ* menghasilkan p⁻¹(S¹) = iℝ yang homeomorfik ke ℝ dengan peta y ↦ e^{iy}. Jawaban: kover exp : ℝ → S¹ muncul sebagai pembatasan dari exp : ℂ → ℂ*. Latihan: Tentukan hasil pembatasan p₂ : S¹ → S¹ ke busur tertutup bagian atas {e^{iθ} : 0 ≤ θ ≤ π}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembatasan peta ke ruang non-terhubung lokal tanpa asumsi tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pembatasan kover ke lingkaran atau subkompleks pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membatasi p : E → B ke sembarang terbuka V ⊂ E selalu mempertahankan sifat berkover.</p>

  </details>

  <details>
  <summary><h3>B. Hasil kali hingga peta berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa produk Kartesius dari dua peta berkover adalah peta berkover. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta produk p₁ × p₂ : E₁ × E₂ → B₁ × B₂ (Hatcher, 2002)</li>
    <li>Perkalian lingkungan terlipat rata U₁ × U₂</li>
    <li>Derajat produk sama dengan perkalian derajat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p₁ : E₁ → B₁ dan p₂ : E₂ → B₂ keduanya peta berkover, maka p₁ × p₂(e₁, e₂) = (p₁(e₁), p₂(e₂)) adalah peta berkover.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Ambil (b₁, b₂) ∈ B₁ × B₂; (2) Pilih U₁ terlipat rata untuk p₁ dan U₂ untuk p₂; (3) Prapeta (p₁ × p₂)⁻¹(U₁ × U₂) = ⊔_{α,β} (V_α × W_β); (4) Tiap pembatasan p₁|_{V_α} × p₂|_{W_β} adalah homeomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Produk dua kover ℝ → S¹ menghasilkan kover universal ℝ² → S¹ × S¹ = T², dengan (x, y) ↦ (e^{2πix}, e^{2πiy}). Produk p₂ × p₃ : T² → T² memiliki derajat 2 × 3 = 6. Jawaban: derajat kover produk bernilai 6. Latihan: Tentukan serat titik (1, 1) ∈ T² di bawah p₂ × p₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil kali tak hingga ruang berkover belum tentu peta berkover karena lingkungan dasar hanya membatasi hingga banyak koordinat.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada klasifikasi kover torus T² di Bab 12.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan produk tak hingga ∏_{n=1}^∞ (ℝ → S¹) tetap merupakan peta berkover.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria kekompakan dan peta sejati (proper local homeomorphism)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa homeomorfisme lokal surjektif dari ruang kompak ke ruang Hausdorff pasti merupakan peta berkover berderajat hingga. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta sejati (proper map) dan ruang Hausdorff (Lee, 2011)</li>
    <li>Penyempitan lingkungan terbuka untuk memisahkan titik serat hingga</li>
    <li>Aplikasi langsung pada pemetaan holomorfik tak bercabang di permukaan kompak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : E → B homeomorfisme lokal surjektif, E kompak, dan B Hausdorff, maka p adalah peta berkover berlembar hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Untuk b ∈ B, p⁻¹(b) tertutup (karena {b} tertutup di Hausdorff) dan diskrit (homeomorfisme lokal) di ruang kompak E sehingga berhingga {e₁, …, e_n}; (2) Pisahkan tiap e_i dengan lingkungan terbuka lepas V_i tempat p|_{V_i} homeomorfisme; (3) Tetapkan U = (⋂ p(V_i)) \ p(E \ ⋃ V_i); (4) Pastikan U terbuka dan p⁻¹(U) = ⊔ (V_i ∩ p⁻¹(U)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta p : S¹ → S¹, p(z) = z³, adalah homeomorfisme lokal (turunan 3z² ≠ 0 di S¹), surjektif, dengan S¹ kompak dan Hausdorff. Jawaban: tanpa mencari busur eksplisit, kriteria kekompakan langsung menjamin p kover berlembar hingga. Latihan: Tunjukkan bagian mana dari bukti yang gagal untuk p : (0, 3) → S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup teorema Ehresmann untuk submersi sejati pada manifold diferensiabel.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah verifikasi peta berkover pada manifold kompak di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat ruang basis B harus Hausdorff agar {b} tertutup dan p(E \ ⋃ V_i) tertutup.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi peta berkover dan kegagalan umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelaah kapan komposisi dua peta berkover q ∘ p tetap menjadi peta berkover. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus aman: bila q berlembar hingga (Massey, 1991)</li>
    <li>Syarat umum: kestabilan di bawah irisan terlipat rata</li>
    <li>Menunjukkan kover menara (tower of coverings)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan p : X → Y dan q : Y → Z adalah peta berkover. Komposisi r = q ∘ p selalu merupakan homeomorfisme lokal surjektif, dan pasti peta berkover bila serat q berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti kasus q berlembar hingga: (1) Untuk z ∈ Z, pilih W terbuka terlipat rata bagi q sehingga q⁻¹(W) = ⊔_{i=1}^n V_i; (2) Pada tiap V_i, titik y_i = q|_{V_i}⁻¹(z) memiliki lingkungan terlipat rata U_i ⊂ V_i bagi p; (3) Irisan W' = ⋂_{i=1}^n q(U_i) terlipat rata bagi q ∘ p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komposisi ℝ → S¹ (derajat ∞) dengan p₂ : S¹ → S¹ (derajat 2) menghasilkan t ↦ e^{4πit}, yang tetap kover universal ℝ → S¹. Jawaban: bila peta bawah q berlembar hingga, komposisi selalu peta berkover. Latihan: Berikan kondisi derajat untuk komposisi p_m ∘ p_n pada S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tandingan umum ketika q berderajat tak hingga memerlukan ruang topologis khusus (misalnya bouquet lingkaran tak hingga).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan menara ruang berkover dan sifat Galois di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tanpa syarat bahwa komposisi sembarang dua peta berkover selalu peta berkover.</p>

  </details>

  <details>
  <summary><h3>E. Sifat pewarisan topologis antara E dan B</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa sifat topologis mana yang diwariskan dua arah antara ruang berkover E dan basis B. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat lokal: lokal terhubung, lokal kompak, lokal Euclidean (Munkres, 2000)</li>
    <li>Aksioma pemisahan Hausdorff (T₂) diwariskan dari B ke E</li>
    <li>Kegagalan pewarisan kekompakan bila derajat tak hingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena p bersifat homeomorfisme lokal, setiap sifat lokal di B berlaku pula di E. Selain itu, jika B Hausdorff maka E selalu Hausdorff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti E Hausdorff: (1) Ambil e₁ ≠ e₂ di E; (2) Bila p(e₁) ≠ p(e₂), pisahkan p(e₁) dan p(e₂) di B lalu tarik balik dengan p⁻¹; (3) Bila p(e₁) = p(e₂) = b, ambil lingkungan terlipat rata U ∋ b sehingga e₁ dan e₂ berada di lembaran terbuka lepas V₁ dan V₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang proyeksi ℝP² adalah ruang Hausdorff dan kompak, sedangkan kover universalnya S² juga Hausdorff dan kompak (derajat 2). Sebaliknya, S¹ kompak tetapi kover universal ℝ tidak kompak karena derajatnya tak hingga. Jawaban: kekompakan hanya terjamin dari B ke E bila derajat kover berhingga. Latihan: Buktikan bahwa bila E kompak dan B Hausdorff, derajat kover wajib berhingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pewarisan sifat metrisabel penuh tanpa syarat second-countable.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa syarat lokal pada B langsung mengimbas ke E di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jika B kompak maka E otomatis kompak tanpa memeriksa derajat lipatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat Angkat Lintasan dan Homotopi Lintasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan dua teorema fondasi dari teori ruang berkover: sifat angkat lintasan (path lifting) dan sifat angkat homotopi (homotopy lifting) beserta ketunggalannya.</p>

  <details>
  <summary><h3>A. Definisi angkat pemetaan (lift) dan lema ketunggalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan konsep pemetaan angkat dan membuktikan bahwa dua angkat pada ruang terhubung yang cocok di satu titik selalu identik. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi lift f̃ : Y → E dengan p ∘ f̃ = f (Hatcher, 2002)</li>
    <li>Himpunan kesamaan {y : f̃₁(y) = f̃₂(y)} terbuka dan tertutup</li>
    <li>Peran sifat terhubung domain Y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan peta berkover p : E → B dan peta kontinu f : Y → B, peta kontinu f̃ : Y → E disebut angkat (lift) dari f bila p ∘ f̃ = f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti ketunggalan (Lema Unique Lifting): (1) Tetapkan A = {y ∈ Y : f̃₁(y) = f̃₂(y)} dan D = Y \ A; (2) Untuk y ∈ Y, pilih U terlipat rata di sekitar f(y); (3) Bila y ∈ A, f̃₁(y) = f̃₂(y) ∈ V_α sehingga pada lingkungan terbuka f̃₁⁻¹(V_α) ∩ f̃₂⁻¹(V_α), keduanya sama (A terbuka); (4) Bila y ∈ D, keduanya jatuh di lembaran lepas V_α ≠ V_β (D terbuka); (5) Karena Y terhubung dan A ≠ ∅, maka A = Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(t) = e^{2πit} di S¹ dengan p(x) = e^{2πix}, angkat dengan syarat awal f̃(0) = 3 pasti memenuhi f̃(t) = 3 + t untuk semua t ∈ ℝ. Jawaban: syarat awal di satu titik mengunci angkat di seluruh ℝ. Latihan: Berikan contoh dua angkat berbeda dari f jika domain Y tidak terhubung.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan ketunggalan; keberadaan angkat dibahas mulai Bab 3.B.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan berulang di seluruh Bab 3–6 untuk memastikan keunikan hasil angkat.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat 'Y terhubung' saat menggunakan ketunggalan angkat.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Angkat Lintasan (Path Lifting Property)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan dan ketunggalan angkat lintasan γ : [0, 1] → B pada setiap pilihan titik awal e₀ ∈ p⁻¹(γ(0)). (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian bilangan Lebesgue pada penutup terbuka [0, 1] (Munkres, 2000)</li>
    <li>Partisi 0 = t₀ kurang dari t₁ kurang dari … kurang dari tₙ = 1</li>
    <li>Pengangkatan segmen demi segmen secara rekursif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap lintasan kontinu γ : [0, 1] → B dan titik e₀ ∈ E dengan p(e₀) = γ(0), terdapat tepat satu lintasan kontinu γ̃ : [0, 1] → E dengan γ̃(0) = e₀ dan p ∘ γ̃ = γ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi: (1) Tarik balik penutup terbuka terlipat rata di B melalui γ⁻¹ ke [0, 1]; (2) Karena [0, 1] kompak, pilih partisi seragam 0 = t₀ kurang dari … kurang dari tₙ = 1 sehingga tiap γ([t_i, t_{i+1}]) termuat di satu U_i terlipat rata; (3) Angkat secara induktif memakai homeomorfisme lokal p|_{V_i}⁻¹; (4) Gunakan Lemma Tempel untuk menjamin kontinuitas γ̃.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk loop γ(t) = e^{4πit} pada S¹ dan p(x) = e^{2πix} dengan γ̃(0) = 0, partisi [0, 1/4], [1/4, 1/2], [1/2, 3/4], [3/4, 1] memberi γ̃(t) = 2t sehingga titik akhir γ̃(1) = 2 ≠ 0. Jawaban: loop tertutup di basis dapat terangkat menjadi lintasan terbuka. Latihan: Hitung γ̃(1) jika γ(t) = e^{−6πit} dan γ̃(0) = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk domain kompak [0, 1]; generalisasi ke ℝ menyusul lewat penyambungan interval.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi definisi tindakan monodromi di Bab 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira angkat dari sebuah loop di B pasti juga merupakan loop di E.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Angkat Homotopi Lintasan (Homotopy Lifting Property)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa homotopi antar-lintasan pada B terangkat menjadi homotopi antar-angkatnya di E dan mempertahankan titik akhir. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi kotak [0, 1] × [0, 1] memakai bilangan Lebesgue (Hatcher, 2002)</li>
    <li>Pengangkatan kotak kecil (grid) secara berurutan</li>
    <li>Kekonstanan titik akhir H̃(1, s) karena serat diskrit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H : [0, 1] × [0, 1] → B adalah homotopi antara dua lintasan dengan ujung tetap dan e₀ ∈ p⁻¹(H(0, 0)), maka terdapat tepat satu angkat kontinu H̃ : [0, 1] × [0, 1] → E dengan H̃(0, 0) = e₀ dan p ∘ H̃ = H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Partisi [0, 1]² menjadi grid persegi kecil R_{i,j} sehingga H(R_{i,j}) termuat di satu terbuka terlipat rata; (2) Angkat persegi secara berurutan baris demi baris menggunakan fakta bahwa bagian yang sudah terangkat terhubung; (3) Karena H(0, s) = b₀ dan H(1, s) = b₁ konstan, kurva s ↦ H̃(0, s) dan s ↦ H̃(1, s) berada di serat diskrit sehingga konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kover p : ℝ → S¹, dua lintasan γ₀(t) = e^{2πit} dan γ₁(t) = e^{2πit²} homotopik ujung tetap via H(t, s) = e^{2πi((1−s)t + st²)}. Angkatnya H̃(t, s) = (1−s)t + st² mempertahankan ujung H̃(0, s) = 0 dan H̃(1, s) = 1. Jawaban: kedua angkat memiliki titik akhir sama. Latihan: Mengapa kurva kontinu dari [0, 1] ke ruang diskrit selalu konstan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat fibration Serre umum di luar peta berkover.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan bahwa kelas homotopi [γ] ∈ π₁(B, b₀) menentukan titik akhir angkat secara unik.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan alasan mengapa H̃(1, s) tetap konstan selama homotopi (sifat diskrit serat).</p>

  </details>

  <details>
  <summary><h3>D. Invarian bilangan lilitan (winding number) dan π₁(S¹) ≅ ℤ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai sifat angkat lintasan dan homotopi untuk menurunkan bukti klasik bahwa grup pokok lingkaran isomorfik dengan ℤ. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi derajat deg([γ]) = γ̃(1) − γ̃(0) ∈ ℤ (Munkres, 2000)</li>
    <li>Homomorfisme grup ϕ : π₁(S¹, 1) → ℤ</li>
    <li>Bukti injektif dan surjektif memakai kover ℝ → S¹</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk loop γ berbasis di 1 ∈ S¹, angkat unik γ̃ di ℝ dengan γ̃(0) = 0 berakhir di suatu bilangan bulat γ̃(1) ∈ ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti π₁(S¹) ≅ ℤ: (1) Well-defined: dari Homotopy Lifting (Bab 3.C); (2) Surjektif: loop ωₙ(t) = e^{2πint} memiliki angkat ω̃ₙ(t) = nt sehingga ϕ([ωₙ]) = n; (3) Injektif: bila γ̃(1) = 0, homotopi garis lurus H̃(t, s) = (1−s)γ̃(t) di ℝ turun ke S¹ menunjukkan [γ] = [c₁].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop γ(t) = e^{2πi(3t + sin(2πt))} memenuhi γ̃(0) = 0 dan γ̃(1) = 3, sehingga [γ] bersesuaian dengan 3 ∈ ℤ. Jawaban: bilangan lilitan loop tersebut adalah 3. Latihan: Hitung bilangan lilitan dari γ(t) = e^{2πi(t³ − 2t)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi homotopi lanjutan seperti Teorema Fundamental Aljabar dan Brouwer titik tetap tidak diperpanjang di sini (Buku 24).</p>

  <h4>Keterkaitan</h4>
  <p>Bukti langsung pertama dari kekuatan teori ruang berkover terhadap grup pokok.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira loop berbilangan lilitan 0 harus konstan (padahal cukup homotopik ke konstan).</p>

  </details>

  <details>
  <summary><h3>E. Tindakan monodromi kanan pada serat p⁻¹(b₀)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan aksi grup pokok π₁(B, b₀) pada serat diskrit p⁻¹(b₀) melalui titik akhir angkat loop. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi e · [γ] = γ̃_e(1) (Lee, 2011)</li>
    <li>Sifat aksi kanan (e · [γ₁]) · [γ₂] = e · [γ₁ * γ₂]</li>
    <li>Transitivitas aksi bila E terhubung jalan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan e ∈ p⁻¹(b₀) dan [γ] ∈ π₁(B, b₀), definisikan e · [γ] = γ̃_e(1), yaitu titik akhir angkat unik γ̃_e dengan titik awal e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi aksi kanan: (1) Loop konstan memetakan e ke e; (2) Untuk γ₁ * γ₂, angkat mulai di e pertama-tama menempuh γ̃₁ hingga e₁ = e · [γ₁], lalu menempuh angkat γ₂ mulai di e₁ hingga e₁ · [γ₂]; (3) Bila E terhubung jalan, proyeksi jalan dari e₁ ke e₂ menghasilkan loop di B yang memindahkan e₁ ke e₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kover p₃ : S¹ → S¹, z ↦ z³, serat di atas 1 adalah {1, ω, ω²} dengan ω = e^{2πi/3}. Generator [γ](t) = e^{2πit} menggeser 1 ↦ ω ↦ ω² ↦ 1. Jawaban: aksi monodromi berupa permutasi siklik orde 3. Latihan: Tentukan stabilizer dari titik 1 ∈ p₃⁻¹(1).</p>

  <h4>Batas Cakupan</h4>
  <p>Aksi grup topologis abstrak secara umum dibahas khusus pada Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan aljabar menuju teorema injektivitas p_* dan korespondensi Galois di Bab 4 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara aksi kiri dan aksi kanan ketika menyusun perkalian loop γ₁ * γ₂.</p>

  </details>

  <details>
  <summary><h3>F. Angkat homotopi untuk ruang parameter umum Y</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas teorema angkat homotopi dari [0, 1] ke sembarang ruang topologis Y yang menjadi domain homotopi. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema angkat homotopi umum H : Y × [0, 1] → B (Hatcher, 2002)</li>
    <li>Penutup terbuka berbasis produk U_y × [t_i, t_{i+1}] dengan tube lemma</li>
    <li>Ketunggalan angkat H̃ ditentukan oleh angkat awal f̃₀ : Y → E</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : E → B peta berkover, H : Y × [0, 1] → B kontinu, dan f̃₀ : Y → E adalah angkat dari H(·, 0), maka terdapat tepat satu angkat kontinu H̃ : Y × [0, 1] → E dengan H̃(y, 0) = f̃₀(y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Untuk tiap y ∈ Y, gunakan kekompakan [0, 1] (Tube Lemma) guna menemukan lingkungan terbuka N_y ∋ y dan partisi 0 = t₀ kurang dari … kurang dari tₙ = 1 sehingga H(N_y × [t_i, t_{i+1}]) termuat di satu terbuka terlipat rata; (2) Angkat H pada N_y × [0, 1] secara induktif; (3) Rekatkan seluruh N_y memakai Lemma Ketunggalan Angkat (Bab 3.A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Y = S¹ dan H(z, s) = z mengalami deformasi homotopi di B = S¹ × ℝ menjadi (z, s), angkat H̃ pada E = ℝ × ℝ mempertahankan kontinuitas global jika angkat awal di s = 0 ada. Jawaban: tube lemma menyingkirkan keharusan Y kompak. Latihan: Mengapa ketunggalan H̃ pada irisan N_{y₁} ∩ N_{y₂} menjamin perekatannya mulus?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema angkat pada kofibrasi CW umum di luar ruang berkover.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada pembuktian ketunggalan angkat untuk peta umum di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Y harus kompak agar H : Y × [0, 1] → B dapat diangkat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Homomorfisme Induksi p_* dan Stabilizer Titik Basis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan hubungan aljabar antara grup pokok ruang berkover π₁(E, e₀) dan grup pokok ruang basis π₁(B, b₀), termasuk injektivitas p_* dan kelas konjugasi subgrup.</p>

  <details>
  <summary><h3>A. Injektivitas homomorfisme induksi p_* : π₁(E, e₀) → π₁(B, b₀)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap peta berkover menginduksi monomorfisme grup pokok. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi p_*([γ̃]) = [p ∘ γ̃] (Hatcher, 2002)</li>
    <li>Bukti ker(p_*) trivial lewat Homotopy Lifting Property</li>
    <li>Makna geometris: loop yang dapat dikerutkan di B tidak mungkin mengikat lubang di E</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta berkover p : (E, e₀) → (B, b₀), homomorfisme grup p_* : π₁(E, e₀) → π₁(B, b₀) bersifat injektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Ambil [γ̃] ∈ ker(p_*); berarti p ∘ γ̃ homotopik ujung tetap ke loop konstan c_{b₀} via H : [0, 1]² → B; (2) Angkat H menjadi H̃ mulai di γ̃ pada t = 0 (Bab 3.C); (3) Sisi kiri H̃(0, s) dan kanan H̃(1, s) konstan e₀, sedangkan sisi atas H̃(t, 1) berada di serat diskrit p⁻¹(b₀) sehingga konstan e₀; (4) Maka γ̃ homotopik ujung tetap ke c_{e₀}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p₂ : S¹ → S¹, z ↦ z², peta induksi p₂* : ℤ → ℤ adalah perkalian n ↦ 2n yang jelas injektif dengan citra 2ℤ ⊂ ℤ. Jawaban: ker(p₂*) = {0}. Latihan: Jelaskan mengapa peta inklusi S¹ ↪ D² bukan peta berkover (uji lewat p_*).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk π₁; sifat isomorfisme pada grup homotopi tinggi πₙ (n ≥ 2) dibahas di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar utama teorema klasifikasi subgrup di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p_* harus surjektif (padahal hanya surjektif bila E kover 1-lembar atau homeomorfisme).</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi citra p_*(π₁(E, e₀)) sebagai stabilizer monodromi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyamakan subgrup p_*(π₁(E, e₀)) dengan stabilizer titik e₀ pada aksi monodromi serat. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Loop di B terangkat menjadi loop tertutup di e₀ ⇔ [γ] ∈ p_*(π₁(E, e₀)) (Lee, 2011)</li>
    <li>Kesetaraan H = Stab(e₀)</li>
    <li>Contoh pada kover berlembar-n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan p : (E, e₀) → (B, b₀) peta berkover. Maka [γ] ∈ p_*(π₁(E, e₀)) jika dan hanya jika angkat unik γ̃ yang mulai di e₀ berakhir kembali di e₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dua arah: (1) Jika [γ] = p_*([α]) dengan α loop di e₀, maka α sendiri adalah angkat dari p ∘ α yang mulai dan berakhir di e₀; (2) Sebaliknya, jika γ̃ berakhir di e₀, maka γ̃ adalah loop di (E, e₀) dengan p_*([γ̃]) = [γ].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada p₃ : S¹ → S¹, loop ωₙ(t) = e^{2πint} mulai di 1 ∈ p₃⁻¹(1) dan berakhir di e^{2πin/3}. Titik akhir kembali ke 1 tepat ketika 3 | n, sehingga p₃*(π₁(S¹)) = 3ℤ. Jawaban: stabilizer titik 1 adalah 3ℤ. Latihan: Tentukan apakah ω₅(t) = e^{10πit} terangkat menjadi loop tertutup pada kover p₄ : S¹ → S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas stabilizer aksi grup topologis non-diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aksi monodromi (Bab 3.E) dengan teorema indeks (Bab 4.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira loop di B yang terangkat tertutup di satu titik e₀ pasti terangkat tertutup di semua titik serat.</p>

  </details>

  <details>
  <summary><h3>C. Perubahan titik dasar dan kelas konjugasi subgrup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa memindahkan titik dasar e₀ ke e₁ di serat yang sama mengganti subgrup p_*(π₁(E, e₀)) dengan subgrup konjugatnya. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika E terhubung jalan, semua titik e₁ ∈ p⁻¹(b₀) menghasilkan subgrup konjugat (Massey, 1991)</li>
    <li>Bukti memakai jalan α dari e₀ ke e₁ dan loop β = p ∘ α</li>
    <li>Invarian kelas konjugasi untuk kover terhubung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan E terhubung jalan dan e₀, e₁ ∈ p⁻¹(b₀). Jika α adalah jalan di E dari e₀ ke e₁ dan β = p ∘ α ∈ π₁(B, b₀), maka p_*(π₁(E, e₁)) = [β]⁻¹ · p_*(π₁(E, e₀)) · [β].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji konjugasi: (1) Loop γ berbasis di b₀ terangkat menjadi loop tertutup di e₁ ⇔ loop β * γ * β⁻¹ terangkat menjadi loop tertutup di e₀; (2) Oleh karena itu [γ] ∈ p_*(π₁(E, e₁)) ⇔ [β][γ][β]⁻¹ ∈ p_*(π₁(E, e₀)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kover 3-lembar graf bunga S¹ ∨ S¹ (dengan π₁ = ⟨a, b⟩) yang memutar ketiga simpul oleh a dan b menukar simpul 2–3 sambil mengunci simpul 1, stabilizer simpul 1 memuat b sedangkan stabilizer simpul 2 tidak memuat b; keduanya saling konjugat melalui a. Jawaban: titik dasar berbeda dalam serat yang sama selalu menghasilkan subgrup konjugat. Latihan: Mengapa semua subgrup konjugat identik saat π₁(B, b₀) abelian?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk ruang berkover E yang terhubung jalan.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar klasifikasi kover tanpa titik dasar (unbased coverings) pada Bab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan p_*(π₁(E, e₀)) selalu subgrup normal dari π₁(B, b₀).</p>

  </details>

  <details>
  <summary><h3>D. Indeks subgrup sama dengan jumlah lembaran serat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema penghitungan klasik bahwa indeks [π₁(B, b₀) : p_*(π₁(E, e₀))] tepat sama dengan kardinalitas serat p⁻¹(b₀). (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bijeksi himpunan koset kanan p_*(π₁(E, e₀)) \ π₁(B, b₀) → p⁻¹(b₀) (Hatcher, 2002)</li>
    <li>Syarat E terhubung jalan agar peta bijektif (surjektif)</li>
    <li>Aplikasi cepat menghitung derajat kover dari aljabar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : E → B peta berkover dengan E terhubung jalan dan H = p_*(π₁(E, e₀)), maka peta coset H[γ] ↦ e₀ · [γ] adalah bijeksi dari himpunan koset kanan ke serat p⁻¹(b₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Well-defined &amp; Injektif: e₀ · [γ₁] = e₀ · [γ₂] ⇔ e₀ · [γ₁ * γ₂⁻¹] = e₀ ⇔ [γ₁ * γ₂⁻¹] ∈ H ⇔ H[γ₁] = H[γ₂]; (2) Surjektif: ambil e ∈ p⁻¹(b₀); karena E terhubung jalan ada lintasan α dari e₀ ke e, sehingga e₀ · [p ∘ α] = e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p : ℝ → S¹, H = {0} dan π₁(S¹) = ℤ, sehingga indeks [ℤ : {0}] = |ℤ| = ℵ₀ sesuai serat ℝ yang terhitung tak hingga. Untuk pₙ : S¹ → S¹, [ℤ : nℤ] = n sesuai kover berlembar-n. Jawaban: indeks aljabar selalu tepat menyamai jumlah lembaran geometris. Latihan: Jika B memiliki π₁(B) = S₃ dan E kover terhubung dengan H = ⟨(12)⟩, berapa lembar serat E?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila E memiliki beberapa komponen jalan yang berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Alat hitung utama pada klasifikasi kover graf (Bab 12.B) dan permukaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai koset kiri padahal aksi monodromi didefinisikan sebagai aksi kanan (bila grup non-abelian).</p>

  </details>

  <details>
  <summary><h3>E. Kriteria ruang terhubung sederhana (simply connected) atas kover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bila B terhubung sederhana dan terhubung jalan lokal, setiap kover terhubung E dari B bersifat trivial (homeomorfik ke B). (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila π₁(B, b₀) = 1 dan E terhubung jalan, maka [π₁(B) : H] = 1 (Lee, 2011)</li>
    <li>Kover berlembar-1 selalu homeomorfisme</li>
    <li>Contoh: S² tidak memiliki kover terhubung non-trivial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : E → B peta berkover dengan E terhubung jalan dan π₁(B, b₀) trivial, maka p adalah homeomorfisme.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Dari Bab 4.D, |p⁻¹(b₀)| = [π₁(B) : p_*(π₁(E))] = 1; (2) Oleh karena itu p bijektif; (3) Karena setiap peta berkover kontinu dan terbuka (Bab 1.D), bijeksi kontinu terbuka adalah homeomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bola 2-dimensi S² memenuhi π₁(S²) = {1}. Maka setiap ruang berkover terhubung jalan dari S² wajib homeomorfik ke S² sendiri. Jawaban: tidak ada kover 2-lembar terhubung atas S². Latihan: Jelaskan mengapa S² ⊔ S² → S² tidak melanggar teorema ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan asumsi keterhubungan jalan E.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa kover universal bersifat puncak dan unik di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat E terhubung jalan saat menyatakan semua kover atas S² trivial.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kriteria Pengangkatan Umum (Lifting Criterion)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan dan membuktikan teorema kunci kapan sembarang peta kontinu f : Y → B dapat diangkat menjadi f̃ : Y → E di atas peta berkover p : E → B.</p>

  <details>
  <summary><h3>A. Syarat perlu pengangkatan melalui fungtorialitas π₁</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kondisi aljabar perlu f_*(π₁(Y, y₀)) ⊂ p_*(π₁(E, e₀)) agar angkat f̃ ada. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komutativitas diagram p_* ∘ f̃_* = f_* (Hatcher, 2002)</li>
    <li>Inklusi langsung citra subgrup</li>
    <li>Uji cepat ketidakmungkinan angkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat angkat kontinu f̃ : (Y, y₀) → (E, e₀) dari f : (Y, y₀) → (B, b₀), maka wajib berlaku f_*(π₁(Y, y₀)) ⊂ p_*(π₁(E, e₀)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: Dari p ∘ f̃ = f diperoleh p_* ∘ f̃_* = f_*. Maka setiap elemen f_*([γ]) = p_*(f̃_*([γ])) otomatis terletak di dalam p_*(π₁(E, e₀)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertimbangkan identitas id : S¹ → S¹ dan kover p₂ : S¹ → S¹. Di sini id_*(π₁(S¹)) = ℤ tidak termuat di p₂*(π₁(S¹)) = 2ℤ. Jawaban: identitas S¹ tidak dapat diangkat ke kover 2-lembar p₂. Latihan: Dapatkah peta f(z) = z⁶ diangkat melalui p₄ : S¹ → S¹?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menunjukkan syarat perlu; pembuktian kecukupan ada pada Bab 5.B.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk menolak keberadaan angkat dan menguji morfisme kover di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran titik dasar (y₀, e₀) saat memeriksa inklusi subgrup pada grup non-abelian.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Kriteria Pengangkatan (Lifting Criterion)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan syarat perlu sekaligus cukup untuk mengangkat f : (Y, y₀) → (B, b₀) ke (E, e₀). (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis: Y terhubung jalan dan terhubung jalan lokal (Hatcher, 2002; Munkres, 2000)</li>
    <li>Konstruksi f̃(y) melalui angkat lintasan f ∘ γ</li>
    <li>Bukti well-defined memakai inklusi f_*π₁(Y) ⊂ p_*π₁(E) dan kontinuitas memakai keterhubungan jalan lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan p : (E, e₀) → (B, b₀) peta berkover dan Y terhubung jalan serta terhubung jalan lokal. Angkat kontinu f̃ : (Y, y₀) → (E, e₀) dari f ada jika dan hanya jika f_*(π₁(Y, y₀)) ⊂ p_*(π₁(E, e₀)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi bukti: (1) Untuk y ∈ Y, pilih lintasan γ dari y₀ ke y; (2) Angkat f ∘ γ mulai di e₀ dan tetapkan f̃(y) = akhir angkat; (3) Jika γ' lintasan lain dari y₀ ke y, maka f ∘ (γ * γ'⁻¹) ∈ f_*π₁(Y) ⊂ p_*π₁(E) sehingga terangkat tertutup (well-defined); (4) Ambil lingkungan terhubung jalan N ∋ y yang dipetakan f ke U terlipat rata; pada N, angkat mengikuti cabang lokal homeomorfik sehingga f̃ kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta f : S¹ → S¹, f(z) = z⁴, memenuhi f_*(π₁(S¹)) = 4ℤ ⊂ 2ℤ = p₂*(π₁(S¹)). Dengan titik awal f̃(1) = 1, angkatnya ada dan berupa f̃(z) = z². Jawaban: angkat eksis dan unik. Latihan: Tentukan seluruh angkat f(z) = z⁴ melalui p₂ (bergantung pilihan f̃(1) ∈ {1, −1}).</p>

  <h4>Batas Cakupan</h4>
  <p>Keterhubungan jalan lokal mutlak diperlukan agar kontinuitas dapat diverifikasi melalui lingkungan terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema pusat seluruh Bab 6 (morfisme), Bab 7 (keunikan kover universal), dan Bab 8 (klasifikasi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan kriteria pengangkatan pada ruang Y yang gagal terhubung jalan lokal (seperti kurva sinus topolog).</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi: angkat peta dari ruang terhubung sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil akibat langsung bahwa setiap peta dari domain terhubung sederhana dan terhubung jalan lokal selalu dapat diangkat. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila π₁(Y, y₀) = 1, syarat {1} ⊂ p_*(π₁(E, e₀)) selalu terpenuhi (Lee, 2011)</li>
    <li>Kasus khusus: Y = Dⁿ, ℝⁿ, atau Sⁿ (n ≥ 2)</li>
    <li>Contoh: peta S² → ℝP² selalu terangkat ke S²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y terhubung sederhana dan terhubung jalan lokal, maka setiap peta kontinu f : Y → B terangkat ke ruang berkover mana pun p : E → B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: Karena π₁(Y, y₀) trivial, citranya f_*(π₁(Y, y₀)) = {1} selalu merupakan subgrup dari p_*(π₁(E, e₀)). Terapkan langsung Bab 5.B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap peta kontinu f : S² → S¹ terangkat melalui exp : ℝ → S¹ menjadi f̃ : S² → ℝ (karena π₁(S²) = 1). Karena f̃(S²) kompak di ℝ, f selalu homotopik ke peta konstan. Jawaban: setiap peta S² → S¹ bersifat nullhomotopik. Latihan: Buktikan bahwa setiap peta kontinu f : S² → T² juga nullhomotopik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila domainnya S¹ (karena π₁(S¹) = ℤ tidak trivial).</p>

  <h4>Keterkaitan</h4>
  <p>Alat praktis yang sering dipakai dalam analisis kompleks (logaritma kontinu pada domain terhubung sederhana).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira angkat dari Y = S² ke ℝ unik tanpa menentukan nilai f̃(y₀) di satu titik dasar.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan tanpa keterhubungan jalan lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa syarat terhubung jalan lokal pada Y tidak boleh dihapus dari Kriteria Pengangkatan. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: lingkaran Warsawa (Warsaw circle) (Hatcher, 2002)</li>
    <li>Grup pokok π₁(W) trivial tetapi peta non-trivial W → S¹ gagal diangkat</li>
    <li>Peran terbuka terhubung jalan N ∋ y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran Warsawa W diperoleh dengan menutup kurva sinus topolog memakai satu busur dari (0, 0) ke (1, sin 1). W terhubung jalan dan memiliki π₁(W) = {1}, tetapi tidak terhubung jalan lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis: (1) Peta f : W → S¹ yang meruntuhkan bagian bergerigi ke satu titik dan melingkarkan busur penutup mengelilingi S¹ bersifat kontinu; (2) Tidak ada angkat f̃ : W → ℝ karena nilai f̃ meloncat sebesar ±1 saat mendekati segmen vertikal; (3) Syarat π₁(W) = {1} terpenuhi tetapi kontinuitas lokal gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lingkaran Warsawa W memenuhi syarat aljabar f_*(π₁(W)) = {1} ⊂ {0} = exp_*(π₁(ℝ)), tetapi tidak memiliki angkat kontinu ke ℝ untuk peta pemeras busur W → S¹. Jawaban: hipotesis terhubung jalan lokal pada Bab 5.B tidak dapat diabaikan. Latihan: Identifikasi titik pada W tempat syarat keterhubungan jalan lokal gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh homotopi bentuk (shape theory) untuk ruang patologis berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci ketelitian hipotesis Bab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kriteria pengangkatan hanya dengan asumsi 'Y terhubung jalan'.</p>

  </details>

  <details>
  <summary><h3>E. Contoh aplikasi analisis: logaritma kompleks dan cabang kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan Kriteria Pengangkatan ke eksistensi fungsi logaritma kontinu pada domain kompleks Ω ⊂ ℂ*. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kover exp : ℂ → ℂ* dan f : Ω ↪ ℂ* (Massey, 1991)</li>
    <li>Logaritma kontinu ada ⇔ inklusi i_*(π₁(Ω)) = {0}</li>
    <li>Contoh domain terhubung sederhana vs annulus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cabang kontinu logaritma pada domain terhubung jalan Ω ⊂ ℂ* tepat merupakan angkat kontinu f̃ : Ω → ℂ dari inklusi i : Ω ↪ ℂ* melalui exp : ℂ → ℂ*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: (1) Hitung π₁(Ω); (2) Bila Ω terhubung sederhana (seperti bidang berlubang ℂ \ (−∞, 0]), logaritma kontinu eksis dan unik hingga tambahan 2πik; (3) Bila ada loop dengan bilangan lilitan ≠ 0 di sekitar 0 (seperti annulus {1 kurang dari |z| kurang dari 2}), logaritma kontinu mustahil ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada annulus A = {z ∈ ℂ : 1 kurang dari |z| kurang dari 2}, loop γ(t) = 1,5 e^{2πit} memiliki citra i_*([γ]) = 1 ∈ ℤ = π₁(ℂ*), tidak termuat di exp_*(π₁(ℂ)) = {0}. Jawaban: tidak ada cabang logaritma kontinu pada annulus A. Latihan: Tentukan apakah cabang kontinu akar kuadrat √z ada pada annulus A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema integral Cauchy atau diferensiabilitas holomorfik secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat nyata Kriteria Pengangkatan pada cabang analisis kompleks.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan logaritma pada ℂ* berarti juga tidak ada logaritma pada domain terbuka seperti setengah bidang kanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Morfisme, Isomorfisme, dan Kategori Ruang Berkover</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan konsep homomorfisme dan isomorfisme antar-ruang berkover di atas basis B yang sama, serta mengaitkannya langsung dengan inklusi dan kesamaan subgrup di π₁(B, b₀).</p>

  <details>
  <summary><h3>A. Definisi morfisme dan isomorfisme ruang berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan peta antar-ruang berkover yang komutatif terhadap proyeksi ke ruang basis B. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta φ : E₁ → E₂ memenuhi p₂ ∘ φ = p₁ (Hatcher, 2002)</li>
    <li>Isomorfisme ruang berkover bila φ homeomorfisme</li>
    <li>Isomorfisme bertitik dasar (based isomorphism) φ(e₁) = e₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan dua peta berkover p₁ : E₁ → B dan p₂ : E₂ → B, peta kontinu φ : E₁ → E₂ disebut morfisme (homomorfisme) kover bila p₂ ∘ φ = p₁. Jika φ juga merupakan homeomorfisme, φ disebut isomorfisme kover.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji morfisme: (1) Pastikan φ kontinu; (2) Periksa p₂(φ(e)) = p₁(e) untuk semua e ∈ E₁; (3) Untuk isomorfisme, pastikan φ bijektif dan φ⁻¹ kontinu (sebenarnya otomatis karena setiap morfisme antar-kover adalah homeomorfisme lokal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta φ : ℝ → ℝ, φ(x) = x + 1, memenuhi e^{2πi(x+1)} = e^{2πix} dan merupakan homeomorfisme. Jawaban: translasi oleh bilangan bulat adalah isomorfisme (bahkan automorfisme) kover ℝ → S¹. Latihan: Apakah φ(x) = x + 1/2 merupakan morfisme kover untuk p(x) = e^{2πix}?</p>

  <h4>Batas Cakupan</h4>
  <p>Morfisme di sini selalu mempertahankan basis B yang sama (tidak memetakan B₁ ke B₂ berbeda).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi grup transformasi deck pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira homeomorfisme φ : E₁ → E₂ tanpa syarat p₂ ∘ φ = p₁ sudah merupakan isomorfisme kover.</p>

  </details>

  <details>
  <summary><h3>B. Sifat setiap morfisme antar-kover terhubung sebagai peta berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bila E₁ dan E₂ terhubung jalan serta terhubung jalan lokal, setiap morfisme φ : E₁ → E₂ otomatis merupakan peta berkover. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Homomorfisme lokal dari komposisi p₂ ∘ φ = p₁ (Massey, 1991)</li>
    <li>Surjektivitas φ dari keterbukaan dan ketertutupan citra φ(E₁)</li>
    <li>Memeriksa lingkungan terlipat rata di E₂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p₁ : E₁ → B dan p₂ : E₂ → B peta berkover atas B terhubung jalan lokal, dengan E₁, E₂ terhubung jalan, maka setiap morfisme φ : E₁ → E₂ adalah peta berkover.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bukti: (1) Ambil U terlipat rata bagi p₁ dan p₂ di sekitar b ∈ B; (2) Tiap lembaran V₁ ⊂ p₁⁻¹(U) dipetakan φ ke dalam satu lembaran V₂ ⊂ p₂⁻¹(U) karena V₁ terhubung jalan; (3) Pembatasan φ|_{V₁} = (p₂|_{V₂})⁻¹ ∘ p₁|_{V₁} adalah homeomorfisme; (4) Dengan sifat surjektif komponen pada E₂ yang terhubung jalan, φ surjektif dan terlipat rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta φ : S¹ → S¹, φ(z) = z², adalah morfisme dari kover p₆ : S¹ → S¹ (z ↦ z⁶) ke p₃ : S¹ → S¹ (z ↦ z³), karena (z²)³ = z⁶. Sekaligus φ sendiri adalah kover berlembar-2. Jawaban: morfisme φ membentuk segitiga kover p₆ = p₃ ∘ φ. Latihan: Buktikan bahwa jika φ bertitik dasar ada dari (E₁, e₁) ke (E₂, e₂), maka φ unik.</p>

  <h4>Batas Cakupan</h4>
  <p>Menuntut keterhubungan jalan pada kedua ruang total E₁ dan E₂.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi konsep menara kover (tower) pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira morfisme kover dapat gagal surjektif bila E₂ terhubung jalan.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria aljabar eksistensi morfisme bertitik dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan Kriteria Pengangkatan (Bab 5.B) ke syarat inklusi subgrup bagi morfisme bertitik dasar. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Morfisme bertitik dasar (E₁, e₁) → (E₂, e₂) ada ⇔ p₁*π₁(E₁, e₁) ⊂ p₂*π₁(E₂, e₂) (Hatcher, 2002)</li>
    <li>Ketunggalan morfisme dari Lemma Unique Lifting (Bab 3.A)</li>
    <li>Interpretasi kisi subgrup sebagai kategori kover</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan B terhubung jalan dan terhubung jalan lokal, serta E₁, E₂ terhubung jalan. Terdapat morfisme bertitik dasar φ : (E₁, e₁) → (E₂, e₂) jika dan hanya jika p₁*(π₁(E₁, e₁)) ⊂ p₂*(π₁(E₂, e₂)), dan jika ada maka φ tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: (1) Terapkan Kriteria Pengangkatan (Bab 5.B) pada f = p₁ : (E₁, e₁) → (B, b₀) terhadap kover p₂ : (E₂, e₂) → (B, b₀); (2) Karena p₁ bersifat homeomorfisme lokal, E₁ mewarisi keterhubungan jalan lokal dari B; (3) Ketunggalan mengikuti Bab 3.A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p₆(z) = z⁶ dan p₃(z) = z³ di S¹, p₆*(ℤ) = 6ℤ ⊂ 3ℤ = p₃*(ℤ), sehingga ada morfisme unik φ(z) = z² dengan φ(1) = 1. Sebaliknya, 4ℤ ⊄ 3ℤ sehingga tidak ada morfisme dari p₄ ke p₃. Jawaban: relasi inklusi subgrup mengatur penuh keberadaan morfisme kover. Latihan: Tentukan semua bilangan bulat positif m sehingga ada morfisme dari p_m ke p₆.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas morfisme bila B gagal terhubung jalan lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Pilar langsung bagi teorema keunikan isomorfisme (Bab 6.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa inklusi pada grup π₁(E₁) dan π₁(E₂) abstrak tanpa memetakan keduanya ke dalam π₁(B, b₀).</p>

  </details>

  <details>
  <summary><h3>D. Kriteria isomorfisme bertitik dasar dan tanpa titik dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kapan dua ruang berkover terhubung jalan saling isomorfik, baik dengan maupun tanpa mempertahankan titik dasar. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isomorfisme bertitik dasar ⇔ p₁*π₁(E₁, e₁) = p₂*π₁(E₂, e₂) (Lee, 2011)</li>
    <li>Isomorfisme bebas (tanpa titik dasar) ⇔ kedua subgrup konjugat di π₁(B, b₀)</li>
    <li>Konsekuensi keunikan topologis kover</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk E₁, E₂ terhubung jalan di atas B terhubung jalan dan terhubung jalan lokal: (1) (E₁, e₁) ≅ (E₂, e₂) jika dan hanya jika p₁*(π₁(E₁, e₁)) = p₂*(π₁(E₂, e₂)); (2) E₁ ≅ E₂ (tanpa titik dasar) jika dan hanya jika kedua subgrup tersebut konjugat di π₁(B, b₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti arah (1): (1) Kesamaan subgrup memberi dua inklusi sehingga ada morfisme unik φ : (E₁, e₁) → (E₂, e₂) dan ψ : (E₂, e₂) → (E₁, e₁); (2) Komposisi ψ ∘ φ adalah morfisme dari (E₁, e₁) ke dirinya sendiri; (3) Karena id_{E₁} juga memenuhi syarat sama, ketunggalan (Bab 3.A) memaksa ψ ∘ φ = id_{E₁}; serupa φ ∘ ψ = id_{E₂}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada S¹, dua kover berlembar-n mana pun memiliki subgrup citra yang sama yakni nℤ ⊂ ℤ, sehingga setiap kover terhubung berlembar-n atas S¹ wajib isomorfik dengan p_n : S¹ → S¹. Jawaban: kover terhubung atas S¹ unik untuk setiap derajat n. Latihan: Mengapa pada grup π₁(B) non-abelian, dua kover isomorfik dapat memiliki stabilizer berbeda pada titik dasar tetap?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ruang berkover tak terhubung.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketunggalan konstruksi klasifikasi pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua kover tanpa titik dasar isomorfik hanya bila subgrup citranya persis sama (cukup konjugat).</p>

  </details>

  <details>
  <summary><h3>E. Contoh komparasi dua kover non-isomorfik berderajat sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan dua ruang berkover 2-lembar atau 3-lembar di atas ruang yang sama yang tidak saling isomorfik. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang basis S¹ ∨ S¹ (gambar angka delapan) dengan π₁ = F₂ = ⟨a, b⟩ (Hatcher, 2002)</li>
    <li>Tiga subgrup indeks 2 yang berbeda di F₂</li>
    <li>Klasifikasi tiga kover 2-lembar non-isomorfik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada grup bebas F₂ = ⟨a, b⟩, setiap homomorfisme surjektif φ : F₂ → ℤ/2ℤ memiliki kernel berindeks 2 (yang otomatis normal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur enumerasi: (1) Hitung jumlah homomorfisme surjektif F₂ → ℤ/2ℤ (ada 2² − 1 = 3 peta); (2) Peta 1: a ↦ 1, b ↦ 0; Peta 2: a ↦ 0, b ↦ 1; Peta 3: a ↦ 1, b ↦ 1; (3) Karena setiap kernel normal, kelas konjugasinya berbeda satu sama lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketiga kover 2-lembar terhubung atas S¹ ∨ S¹ dibedakan oleh loop mana yang terangkat tertutup: pada kover 1 loop b tertutup dan a terbuka; pada kover 2 loop a tertutup dan b terbuka; pada kover 3 keduanya terbuka namun a*b tertutup. Jawaban: ada tepat 3 kelas isomorfisme kover 2-lembar terhubung atas S¹ ∨ S¹. Latihan: Tentukan berapa banyak subgrup indeks 2 pada π₁(T²) = ℤ².</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog penuh seluruh kover graf hingga derajat 4 dirinci pada Bab 12.B.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti konkret bahwa derajat kover yang sama tidak menjamin isomorfisme.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua kover 2-lembar terhubung di atas ruang yang sama selalu isomorfik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Ruang Berkover Universal dan Syarat Semilokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan eksistensi dan ketunggalan ruang berkover universal p : X̃ → X serta mengulas kondisi tepat keterhubungan sederhana semilokal.</p>

  <details>
  <summary><h3>A. Definisi ruang berkover universal dan ketunggalannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan kover universal sebagai kover terhubung sederhana dan membuktikan bahwa ia menutupi seluruh kover terhubung lain. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: E terhubung jalan dan π₁(E) = {1} (Hatcher, 2002)</li>
    <li>Sifat universal: memetakan ke setiap kover terhubung lain atas B</li>
    <li>Ketunggalan hingga isomorfisme kover</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta berkover p : X̃ → X disebut kover universal bila X̃ terhubung jalan dan terhubung sederhana (π₁(X̃) = {1}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketunggalan: Jika p₁ : X̃₁ → X dan p₂ : X̃₂ → X keduanya kover universal atas X terhubung jalan lokal, maka p₁*(π₁(X̃₁)) = {1} = p₂*(π₁(X̃₂)). Dari Bab 6.D, X̃₁ ≅ X̃₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis ℝ adalah kover universal dari S¹, bidang ℝ² dari T² dan botol Klein, serta bola Sⁿ (n ≥ 2) dari ℝPⁿ. Jawaban: semua kover universal atas basis yang sama saling isomorfik. Latihan: Mengapa S¹ bukan kover universal dari dirinya sendiri walaupun S¹ menutupi dirinya via p₂?</p>

  <h4>Batas Cakupan</h4>
  <p>Eksistensi X̃ memerlukan syarat topologis khusus pada Bab 7.B.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak hierarki kisi ruang berkover pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang berkover berlembar tak hingga selalu merupakan kover universal.</p>

  </details>

  <details>
  <summary><h3>B. Syarat keterhubungan sederhana semilokal (semilocally simply connected)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan syarat tepat agar suatu ruang X memiliki kover universal. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap x ∈ X punya lingkungan terbuka U sehingga i_*(π₁(U, x)) → π₁(X, x) trivial (Munkres, 2000)</li>
    <li>Perbedaan dengan locally simply connected (loop dikerutkan di X, bukan wajib di U)</li>
    <li>Syarat standar: terhubung jalan, terhubung jalan lokal, dan semilokal terhubung sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X disebut semilokal terhubung sederhana bila setiap x ∈ X memiliki lingkungan terbuka U sehingga setiap loop di U yang berbasis di x bersifat nullhomotopik di dalam X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan: (1) Locally simply connected: loop di U harus nullhomotopik di dalam U; (2) Semilocally simply connected: cukup nullhomotopik di ruang besar X; (3) Setiap manifold dan kompleks CW memenuhi keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ruang Y adalah kerucut atas anting Hawaii (Hawaiian earring), Y terhubung sederhana secara global (kontraktibel) sehingga setiap titik memenuhi syarat i_*(π₁(U)) ⊂ π₁(Y) = {1}. Jawaban: kerucut atas anting Hawaii bersifat semilokal terhubung sederhana meskipun tidak lokal terhubung sederhana di titik dasar antingnya. Latihan: Jelaskan mengapa setiap manifold topologis n-dimensi bersifat semilokal terhubung sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat semilokal terhubung sederhana pada anting Hawaii sendiri dibahas sebagai contoh tandingan di Bab 7.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi hipotesis utama bagi konstruksi kover universal Bab 7.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan semilocally simply connected dengan locally simply connected.</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi eksplisit kover universal dari kelas homotopi lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun X̃ sebagai ruang kelas homotopi ujung tetap lintasan yang berpangkal di x₀ ∈ X. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan X̃ = {[γ] : γ lintasan dari x₀ ke suatu x ∈ X} (Hatcher, 2002)</li>
    <li>Peta proyeksi p([γ]) = γ(1)</li>
    <li>Basis topologi U_{[γ]} = {[γ * η] : η lintasan di dalam U}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan X terhubung jalan, terhubung jalan lokal, dan semilokal terhubung sederhana. Tetapkan X̃ = {[γ] : γ(0) = x₀} dengan relasi homotopi ujung tetap dan p([γ]) = γ(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap konstruksi: (1) Kumpulan terbuka dasar B_X terdiri dari U terhubung jalan dengan i_*(π₁(U)) = {1}; (2) Definisikan U_{[γ]} = {[γ * η] : η lintasan di U mulai di γ(1)}; (3) Verifikasi koleksi {U_{[γ]}} membentuk basis topologi pada X̃; (4) Tunjukkan p⁻¹(U) = ⊔ U_{[γ]} terlipat rata; (5) Buktikan X̃ terhubung jalan dan π₁(X̃) = {1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk X = S¹ dan x₀ = 1, setiap kelas homotopi lintasan [γ] dari 1 ke e^{2πit₀} ditentukan secara unik oleh bilangan real akhir t₀ ∈ ℝ. Oleh karena itu X̃ = ℝ dengan p(t₀) = e^{2πit₀}. Jawaban: konstruksi lintasan mereproduksi tepat kover universal ℝ → S¹. Latihan: Verifikasi bahwa bila [γ'] ∈ U_{[γ]}, maka U_{[γ']} = U_{[γ]}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian detail keterpisahan setiap sifat basis dapat diringkas pada langkah (3)–(4) tanpa melewatkan peran syarat semilokal.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi inti yang langsung diperluas ke sebarang subgrup H di Bab 8.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa syarat i_*(π₁(U)) = {1} diperlukan agar pembatasan p|_{U_{[γ]}} bersifat injektif.</p>

  </details>

  <details>
  <summary><h3>D. Bukti π₁(X̃) trivial dan keunikan X̃</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara tegas bahwa konstruksi lintasan di Bab 7.C benar-benar menghasilkan ruang terhubung sederhana. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengangkatan loop di X̃ yang mulai di [c_{x₀}] (Lee, 2011)</li>
    <li>Rumus angkat t ↦ [γ_t] dengan γ_t(s) = γ(st)</li>
    <li>Kesimpulan [γ] = [c_{x₀}]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang loop γ di X berbasis x₀, angkat unik γ̃ di X̃ dengan γ̃(0) = [c_{x₀}] diberikan oleh γ̃(t) = [γ_t], di mana γ_t adalah pembatasan γ pada [0, t] yang diparameterisasi ulang ke [0, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Titik akhir angkat adalah γ̃(1) = [γ]; (2) Jika [γ] ∈ p_*(π₁(X̃, [c_{x₀}])), maka γ̃ wajib berupa loop tertutup sehingga γ̃(1) = γ̃(0); (3) Artinya [γ] = [c_{x₀}]; (4) Karena p_* injektif (Bab 4.A), π₁(X̃, [c_{x₀}]) = {1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = T² = S¹ × S¹, tidak ada loop non-trivial yang berakhir di titik awal [c_{(1,1)}] di X̃ = ℝ², sehingga π₁(ℝ²) = {0}. Jawaban: metode angkat γ_t memastikan π₁(X̃) selalu trivial. Latihan: Gunakan sifat universal Bab 7.A untuk membuktikan kover universal X̃ juga mengkover setiap ruang berkover terhubung E dari X.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi kover universal untuk ruang non-terhubung.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembuktian eksistensi dan ketunggalan kover universal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira [γ_t] tidak kontinu padahal ia secara langsung menjadi angkat unik γ.</p>

  </details>

  <details>
  <summary><h3>E. Contoh ruang tanpa kover universal: anting Hawaii (Hawaiian earring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa syarat semilokal terhubung sederhana tidak dapat dihilangkan melalui saksi anting Hawaii. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi H = ⋃_{n=1}^∞ C((1/n, 0), 1/n) ⊂ ℝ² (Munkres, 2000; Hatcher, 2002)</li>
    <li>Setiap lingkungan titik asal (0, 0) memuat lingkaran penuh C_n</li>
    <li>Ketidakmungkinan loop C_n dikerutkan di H</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anting Hawaii H adalah gabungan lingkaran-lingkaran di ℝ² berjari-jari 1/n yang berpusat di (1/n, 0) dan saling bersinggungan di titik asal (0, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti gagal semilokal: (1) Ambil sembarang lingkungan terbuka U ∋ (0, 0) di H; (2) Pilih n cukup besar sehingga lingkaran penuh C_n termuat di U; (3) Peta retraksi r_n : H → C_n yang meruntuhkan semua lingkaran lain ke (0, 0) menunjukkan inklusi C_n ↪ H menginduksi monomorfisme pada π₁; (4) Maka C_n tidak nullhomotopik di H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk lingkungan bola B((0, 0), 0,05) ∩ H, seluruh lingkaran C₅₀ berjari-jari 0,02 dan berdiameter 0,04 termuat penuh di dalamnya dan mewakili elemen tak trivial di π₁(H). Jawaban: H tidak memiliki kover universal. Latihan: Jelaskan mengapa H tetap terhubung jalan dan terhubung jalan lokal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi grup pokok π₁(H) yang tak terhitung.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan ketajaman hipotesis Bab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira anting Hawaii sama dengan bouquet terhitung tak hingga ⋁_{n=1}^∞ S¹ (yang memiliki topologi lemah dan tetap punya kover universal).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema Klasifikasi Ruang Berkover (Korespondensi Galois)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh teori Bab 1–7 ke dalam Korespondensi Galois Topologis antara subgrup dari π₁(X, x₀) dan kelas isomorfisme ruang berkover terhubung jalan di atas X.</p>

  <details>
  <summary><h3>A. Konstruksi ruang berkover X_H untuk sembarang subgrup H ≤ π₁(X, x₀)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun ruang berkover terhubung jalan dengan subgrup citra tepat sama dengan H. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi ekuivalensi pada X̃: [γ] ~ [γ'] ⇔ γ(1) = γ'(1) dan [γ * γ'⁻¹] ∈ H (Hatcher, 2002)</li>
    <li>Peta proyeksi p_H : X_H → X, p_H([[γ]]) = γ(1)</li>
    <li>Verifikasi lingkungan terlipat rata dan p_{H*}(π₁(X_H)) = H</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang X yang terhubung jalan, terhubung jalan lokal, dan semilokal terhubung sederhana, serta subgrup H ≤ π₁(X, x₀), definisikan X_H = X̃ / ~ dengan [γ] ~ [γ'] bila γ(1) = γ'(1) dan [γ * γ'⁻¹] ∈ H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) ~ adalah relasi ekuivalensi karena H adalah subgrup; (2) Topologi kuosien pada X_H memetakan terbuka U_{[γ]} secara homeomorfik ke U sehingga p_H peta berkover; (3) Loop γ di X terangkat tertutup di [[c_{x₀}]] ⇔ [γ] ~ [c_{x₀}] ⇔ [γ] ∈ H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk X = S¹ dan subgrup H = 3ℤ ≤ ℤ, relasi [t] ~ [t'] berarti t − t' ∈ 3ℤ, sehingga X_H = ℝ / 3ℤ ≅ S¹ dengan proyeksi p_H(t mod 3) = e^{2πit}. Jawaban: konstruksi mereproduksi kover berlembar-3 S¹ → S¹. Latihan: Tentukan ruang X_H bila H = {0} dan bila H = ℤ pada X = S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi alternatif melalui kuosien aksi grup deck X̃ / H disajikan pada Bab 10.B.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan bagian surjektif dari korespondensi klasifikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat 'H adalah subgrup' (tertutup perkalian dan invers) ketika memeriksa ~ adalah relasi ekuivalensi.</p>

  </details>

  <details>
  <summary><h3>B. Korespondensi Galois bertitik dasar (based coverings)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bijeksi antara subgrup H ≤ π₁(X, x₀) dan kelas isomorfisme kover terhubung bertitik dasar. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta Φ : {[(E, e₀)]} → {H ≤ π₁(X, x₀)} diberikan oleh p_*(π₁(E, e₀)) (Lee, 2011)</li>
    <li>Injektivitas dari Bab 6.D, surjektivitas dari Bab 8.A</li>
    <li>Keterbalikan urutan (inklusi subgrup ↔ morfisme kover)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X terhubung jalan, terhubung jalan lokal, dan semilokal terhubung sederhana, terdapat bijeksi antara kelas isomorfisme kover terhubung jalan bertitik dasar p : (E, e₀) → (X, x₀) dan himpunan seluruh subgrup dari π₁(X, x₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan sifat kisi: (1) H = {1} bersesuaian dengan kover universal X̃; (2) H = π₁(X, x₀) bersesuaian dengan kover trivial id : X → X; (3) H₁ ⊂ H₂ ⇔ terdapat morfisme bertitik dasar (X_{H₁}, e₁) → (X_{H₂}, e₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = T² dengan π₁(T²) = ℤ², subgrup H = 2ℤ × 3ℤ memiliki indeks 6 dan menghasilkan kover unik T² → T², (z, w) ↦ (z², w³). Jawaban: setiap kisi subgrup ℤ² menghasilkan tepat satu kelas isomorfisme kover torus bertitik dasar. Latihan: Berapa banyak subgrup indeks 3 pada ℤ²?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengklasifikasikan ruang berkover yang terhubung jalan.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak utama seluruh cabang ruang berkover.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira subgrup lebih besar menghasilkan kover berlembar lebih banyak (padahal indeksnya lebih kecil).</p>

  </details>

  <details>
  <summary><h3>C. Korespondensi kelas konjugasi untuk kover tanpa titik dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas klasifikasi ke ruang berkover terhubung jalan tanpa mengikat titik dasar. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergantian titik dasar e₀ → e₁ di serat p⁻¹(x₀) mengonjugasi H (Massey, 1991)</li>
    <li>Bijeksi antara kelas isomorfisme bebas dan kelas konjugasi subgrup di π₁(X, x₀)</li>
    <li>Catatan kasus π₁(X, x₀) abelian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan melupakan titik dasar, dua ruang berkover terhubung jalan E₁ dan E₂ atas X saling isomorfik jika dan hanya jika subgrup p₁*(π₁(E₁, e₁)) dan p₂*(π₁(E₂, e₂)) konjugat di π₁(X, x₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Peta dari kelas isomorfisme bebas ke kelas konjugasi subgrup terdefinisi baik (Bab 4.C); (2) Surjektif dari Bab 8.A; (3) Injektif dari Bab 6.D bagian (2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℝP² dengan π₁ = ℤ/2ℤ (abelian), hanya ada 2 kelas konjugasi subgrup: {0} (menghasilkan S²) dan ℤ/2ℤ (menghasilkan ℝP²). Jawaban: ℝP² tepat memiliki 2 kover terhubung hingga isomorfisme. Latihan: Tentukan banyaknya kover terhubung tak isomorfik atas ruang dengan π₁ = S₃ (daftar kelas konjugasi subgrup S₃).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ruang berkover tak terhubung (yang merupakan gabungan lepas kover terhubung).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada klasifikasi kover graf dan permukaan di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah subgrup biasa sebagai jumlah kover bebas pada grup non-abelian.</p>

  </details>

  <details>
  <summary><h3>D. Dualitas urutan inklusi dan sifat subgrup normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan struktur kisi subgrup dengan tower ruang berkover dan sifat simetri kover. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kover perantara X̃ → E → X untuk setiap H ≤ π₁(X) (Hatcher, 2002)</li>
    <li>Syarat H ◁ π₁(X) sebagai persiapan kover normal/Galois</li>
    <li>Analogi langsung dengan Teorema Fundamental Teori Galois</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rantai subgrup {1} ≤ H₁ ≤ H₂ ≤ π₁(X, x₀), terdapat menara morfisme kover X̃ → X_{H₁} → X_{H₂} → X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kamus analogi Galois: (1) Ekstensi lapangan ↔ ruang berkover; (2) Derajat ekstensi [K : F] ↔ jumlah lembaran |p⁻¹(x₀)|; (3) Ekstensi Galois (normal) ↔ kover reguler (normal) H ◁ π₁(X); (4) Grup Galois Gal(K/F) ↔ grup transformasi deck Deck(E/X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = S¹, rantai subgrup {0} ⊂ 6ℤ ⊂ 3ℤ ⊂ ℤ menghasilkan menara kover ℝ → S¹ →(z²) S¹ →(z³) S¹. Jawaban: setiap inklusi subgrup berindeks d menghasilkan kover perantara berderajat d. Latihan: Tuliskan rantai subgrup yang menghasilkan faktorisasi derajat 12 melalui 2 dan 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Analogi Galois bersifat konseptual dan aljabar; bukti formal automorfisme deck dibahas di Bab 9–10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke Bab 9 (Tindakan Deck).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kover perantara dari kover normal otomatis normal terhadap basis X.</p>

  </details>

  <details>
  <summary><h3>E. Contoh klasifikasi lengkap: kover atas S¹ dan T²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuntaskan daftar lengkap seluruh kelas isomorfisme kover terhubung atas lingkaran dan torus. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atas S¹: kover trivial, p_n (n ≥ 2), dan ℝ (Lee, 2011)</li>
    <li>Atas T²: kover berlembar hingga (T² dengan kisi indeks berhingga), silinder S¹ × ℝ, dan kover universal ℝ²</li>
    <li>Mengapa semua kover terhubung atas T² berwujud T², S¹ × ℝ, atau ℝ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subgrup dari π₁(T²) = ℤ² adalah kisi bebas berperingkat 0, 1, atau 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi berdasarkan peringkat H ≤ ℤ²: (1) Peringkat 0 (H = {0}) → X_H = ℝ²; (2) Peringkat 1 (H ≅ ℤ) → X_H ≅ S¹ × ℝ (silinder); (3) Peringkat 2 (H ≅ ℤ², indeks d hingga) → X_H ≅ T² (kover torus berlembar-d).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Subgrup H = ⟨(2, 1), (0, 3)⟩ ≤ ℤ² memiliki determinan |2·3 − 1·0| = 6, sehingga menghasilkan kover 6-lembar T² → T². Sementara H = ⟨(1, 1)⟩ berperingkat 1 menghasilkan silinder ℝ² / ⟨(1, 1)⟩ ≅ S¹ × ℝ. Jawaban: peringkat subgrup menentukan penuh tipe homeomorfisme kover torus. Latihan: Hitung derajat kover torus yang bersesuaian dengan subgrup H = ⟨(3, 1), (1, 2)⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi kover atas permukaan ber-genus g ≥ 2 secara lengkap (lihat Bab 12.C).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan daftar lengkap dua contoh paling penting.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ada kover terhubung atas T² yang berwujud botol Klein (padahal semua kover terhubung atas ruang orientabel tetap orientabel).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Transformasi Deck (Automorfisme Ruang Berkover)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan grup transformasi deck Deck(E/B), membuktikan sifat ketunggalannya di setiap titik serat, serta menghubungkan Deck(E/B) secara aljabar dengan normalizer N(H)/H.</p>

  <details>
  <summary><h3>A. Definisi grup transformasi deck Deck(E/B)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan automorfisme ruang berkover sebagai grup terhadap komposisi fungsi. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deck(E/B) = {φ : E → E homeomorfisme dengan p ∘ φ = p} (Hatcher, 2002)</li>
    <li>Struktur grup terhadap komposisi</li>
    <li>Aksi kiri bebas pada serat p⁻¹(b₀)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi deck (covering transformation) bagi peta berkover p : E → B adalah homeomorfisme φ : E → E yang memenuhi p ∘ φ = p. Himpunan semua transformasi deck membentuk grup Deck(E/B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi aksi bebas: Jika E terhubung jalan dan φ ∈ Deck(E/B) memiliki satu titik tetap φ(e₀) = e₀, maka φ dan id_E adalah dua angkat dari p yang cocok di e₀; menurut Lemma Unique Lifting (Bab 3.A), φ = id_E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kover p : ℝ → S¹, p(t) = e^{2πit}, setiap translasi T_n(t) = t + n (n ∈ ℤ) memenuhi p(t + n) = p(t), sehingga Deck(ℝ/S¹) ≅ ℤ. Pada S² → ℝP², Deck(S²/ℝP²) = {id, −id} ≅ ℤ/2ℤ. Jawaban: setiap elemen tak trivial dalam Deck(E/B) bekerja tanpa titik tetap. Latihan: Tentukan Deck(S¹/S¹) untuk p_n(z) = zⁿ.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas aksi grup Deck pada E; teori aksi grup topologis umum berada di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi karakterisasi kover normal (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat E terhubung jalan saat menyatakan transformasi deck tak trivial tidak punya titik tetap.</p>

  </details>

  <details>
  <summary><h3>B. Aksi bebas dan penghitungan orde maksimum |Deck(E/B)| ≤ |p⁻¹(b₀)|</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan batas atas ukuran grup transformasi deck melalui serat. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Injektivitas peta evaluasi φ ↦ φ(e₀) ke serat p⁻¹(b₀) (Lee, 2011)</li>
    <li>Kapan kesamaan |Deck(E/B)| = |p⁻¹(b₀)| tercapai</li>
    <li>Makna aksi transitif pada serat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta berkover terhubung jalan p : E → B dan titik dasar e₀ ∈ p⁻¹(b₀), peta evaluasi ev : Deck(E/B) → p⁻¹(b₀), ev(φ) = φ(e₀), bersifat injektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: Jika φ₁(e₀) = φ₂(e₀), maka φ₂⁻¹ ∘ φ₁ adalah transformasi deck yang mengunci e₀, sehingga φ₂⁻¹ ∘ φ₁ = id_E atau φ₁ = φ₂. Oleh karena itu |Deck(E/B)| ≤ |p⁻¹(b₀)|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kover 3-lembar graf S¹ ∨ S¹ yang memiliki subgrup H tidak normal, ada tiga titik serat tetapi hanya satu transformasi deck (identitas), sehingga |Deck| = 1 kurang dari 3. Jawaban: aksi Deck pada serat tidak selalu transitif. Latihan: Hitung |Deck(E/B)| bila E adalah kover 2-lembar terhubung (mengapa selalu 2?).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas orde berlaku sebagai ketaksamaan kardinalitas untuk kover berderajat tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung definisi kover normal (reguler) di Bab 10.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira |Deck(E/B)| selalu sama dengan derajat kover |p⁻¹(b₀)|.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Isomorfisme Deck(E/B) ≅ N(H) / H</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema sentral yang menghitung grup transformasi deck secara aljabar melalui normalizer subgrup H = p_*(π₁(E, e₀)). (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi normalizer N_G(H) = {g ∈ G : gHg⁻¹ = H} (Hatcher, 2002; Massey, 1991)</li>
    <li>Kriteria eksistensi φ(e₀) = e₁ ⇔ p_*π₁(E, e₁) = p_*π₁(E, e₀)</li>
    <li>Homomorfisme surjektif N(H) → Deck(E/B) dengan kernel H</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : (E, e₀) → (B, b₀) peta berkover terhubung jalan (dengan B terhubung jalan lokal) dan H = p_*(π₁(E, e₀)), maka Deck(E/B) ≅ N_{π₁(B, b₀)}(H) / H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Garis besar bukti: (1) Transformasi deck φ dengan φ(e₀) = e₁ ada ⇔ p_*π₁(E, e₁) = H (Bab 6.D); (2) Karena p_*π₁(E, e₁) = [γ]⁻¹H[γ] (untuk e₁ = e₀ · [γ]), syarat itu setara dengan [γ] ∈ N(H); (3) Definisikan Φ : N(H) → Deck(E/B) dengan Φ([γ]) = φ_{[γ]} (pemetaan e₀ ↦ e₀ · [γ]); (4) Periksa ker(Φ) = H dan gunakan Teorema Isomorfisme Pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika π₁(B) = S₃ dan H = ⟨(12)⟩ (berindeks 3), maka normalizer N_{S₃}(H) = H karena subgrup orde 2 di S₃ tidak normal dan tak ada elemen di luar H yang menormalisasinya. Oleh karena itu Deck(E/B) ≅ H/H = {1}. Jawaban: kover 3-lembar ini memiliki grup deck trivial. Latihan: Hitung Deck(E/B) bila π₁(B) = D₄ dan H subgrup refleksi berorde 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk grup abelian π₁(B), N(H) selalu sama dengan π₁(B) sehingga Deck ≅ π₁(B)/H.</p>

  <h4>Keterkaitan</h4>
  <p>Alat hitung aljabar utama bagi seluruh Bab 10 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah H normal atau hanya menghitung indeks [G : H] untuk mencari |Deck|.</p>

  </details>

  <details>
  <summary><h3>D. Kasus khusus kover universal: Deck(X̃/X) ≅ π₁(X, x₀)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema normalizer pada H = {1} untuk memperoleh identifikasi langsung antara grup pokok dan grup transformasi deck kover universal. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila H = {1}, maka N_G({1}) = G dan G / {1} = G (Lee, 2011)</li>
    <li>Cara baru menghitung π₁(X) melalui grup simetri kover universal</li>
    <li>Contoh: π₁(S¹), π₁(T²), π₁(ℝPⁿ), dan π₁(K)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : X̃ → X adalah kover universal dari ruang X (terhubung jalan dan terhubung jalan lokal), maka Deck(X̃/X) ≅ π₁(X, x₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung π₁ via Deck: (1) Bangun atau kenali kover universal X̃ → X; (2) Daftar seluruh homeomorfisme φ : X̃ → X yang mengawetkan serat (p ∘ φ = p); (3) Identifikasi struktur grup komposisi dari transformasi tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kover universal torus T² adalah ℝ² dengan p(x, y) = (e^{2πix}, e^{2πiy}). Transformasi deck adalah seluruh translasi T_{m,n}(x, y) = (x + m, y + n) untuk (m, n) ∈ ℤ². Jawaban: π₁(T²) ≅ Deck(ℝ²/T²) ≅ ℤ². Latihan: Hitung π₁(ℝPⁿ) (n ≥ 2) memakai Deck(Sⁿ/ℝPⁿ).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ini menuntut kita mengetahui terlebih dahulu bahwa X̃ benar-benar terhubung sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik favorit menghitung grup pokok botol Klein dan ruang lensa di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Deck(E/X) untuk menghitung π₁(X) padahal E belum terbukti terhubung sederhana.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan Deck pada kover 3-lembar dan 4-lembar graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara visual perbedaan antara kover ber-Deck penuh dan kover ber-Deck trivial pada graf bunga S¹ ∨ S¹. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Visualisasi kover 3-lembar siklik (Deck ≅ ℤ/3ℤ) (Hatcher, 2002)</li>
    <li>Visualisasi kover 3-lembar tak normal (Deck trivial)</li>
    <li>Pengamatan langsung simetri rotasi graf</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf bunga B₂ = S¹ ∨ S¹, kover berlembar-n digambarkan sebagai graf berarah teratur berderajat masuk 2 dan keluar 2 (label panah a dan b) pada n simpul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis simetri: Transformasi deck tepat merupakan automorfisme graf berarah yang melestarikan label dan arah panah a dan b. Bila graf bersifat simetris rotasi penuh pada n simpul, kover bersifat normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kover 3-lembar dengan siklus panah a sepanjang 1 → 2 → 3 → 1 dan panah b mengunci 1 → 1, 2 → 2, 3 → 3 memiliki simetri rotasi 1 ↦ 2 ↦ 3 ↦ 1 sehingga Deck ≅ ℤ/3ℤ. Sebaliknya, bila panah b mengunci 1 → 1 dan menukar 2 ↔ 3, tidak ada automorfisme tak trivial yang mempertahankan label sehingga Deck = {1}. Jawaban: simetri graf mencerminkan persis N(H)/H. Latihan: Gambarkan kover 4-lembar atas B₂ dengan grup deck ℤ/2ℤ × ℤ/2ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh seluruh kover graf hingga dirangkum di Bab 12.B.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas makna geometris dari Normalizer N(H)/H.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira simetri graf tak berlabel otomatis menjadi transformasi deck (harus mempertahankan label dan arah).</p>

  </details>

  <details>
  <summary><h3>F. Aksi terdiskontinuitas wajar (covering space action)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan syarat aksi grup agar kuosien E → E/G membentuk peta berkover. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi covering space action (properly discontinuous) (Hatcher, 2002)</li>
    <li>Setiap e ∈ E punya lingkungan terbuka U dengan g(U) ∩ U = ∅ untuk semua g ≠ 1</li>
    <li>Bukti Deck(E/B) selalu bekerja sebagai covering space action</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksi grup G pada ruang E disebut aksi ruang berkover (covering space action) bila setiap e ∈ E memiliki lingkungan terbuka U sehingga seluruh translasi {g(U)}_{g∈G} saling lepas (g₁(U) ∩ g₂(U) = ∅ untuk g₁ ≠ g₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti untuk Deck(E/B): Ambil b = p(e) dan pilih U_B terlipat rata di sekitar b. Lembaran V ⊂ p⁻¹(U_B) yang memuat e bersifat terbuka dan untuk setiap φ ∈ Deck(E/B) tak trivial, φ(V) jatuh di lembaran berbeda sehingga φ(V) ∩ V = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aksi grup ℤ pada ℝ lewat n · x = x + n memiliki lingkungan U = (x − 1/4, x + 1/4) yang semua translasinya (x + n − 1/4, x + n + 1/4) saling lepas. Jawaban: aksi translasi ℤ adalah aksi ruang berkover. Latihan: Tunjukkan bahwa aksi rotasi ℤ/nℤ pada S¹ adalah aksi ruang berkover, sedangkan rotasi pada ℂ (memuat titik tetap 0) bukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum aksi grup non-bebas atau orbifold berada di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi konstruksi ruang kuosien E/G di Bab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah 'aksi bebas' seolah sudah cukup menjamin aksi ruang berkover pada grup tak hingga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kover Normal (Reguler) dan Konstruksi Kuosien Grup</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada kover normal (Galois/reguler), membuktikan kesetaraan antara sifat normal subgrup, aksi transitif Deck, dan kuosien E/G.</p>

  <details>
  <summary><h3>A. Karakterisasi kover normal (reguler / Galois)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan tiga definisi ekuivalen bagi ruang berkover normal. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi 1: Deck(E/B) bertindak transitif pada serat p⁻¹(b₀) (Hatcher, 2002)</li>
    <li>Definisi 2: H = p_*(π₁(E, e₀)) subgrup normal di π₁(B, b₀)</li>
    <li>Definisi 3: setiap loop di B terangkat seluruhnya tertutup atau seluruhnya terbuka</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta berkover terhubung jalan p : E → B (atas B terhubung jalan lokal) disebut normal (reguler) bila untuk setiap e₁, e₂ ∈ p⁻¹(b₀) terdapat transformasi deck φ ∈ Deck(E/B) dengan φ(e₁) = e₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti ekuivalensi: (1) Deck transitif ⇔ N(H) = π₁(B) ⇔ H ◁ π₁(B) (Bab 9.C); (2) Bila H normal, maka stabilizer setiap titik serat sama dengan H sehingga loop di B masuk ke H (terangkat tertutup di semua titik) atau di luar H (terangkat terbuka di semua titik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Semua kover universal normal (H = {1} ◁ G). Semua kover atas ruang ber-π₁ abelian (S¹, T², ℝPⁿ) otomatis normal. Sebaliknya, kover 3-lembar graf B₂ dengan Deck trivial (Bab 9.E) bukan kover normal. Jawaban: sifat normal menyamakan semua sudut pandang titik dalam satu serat. Latihan: Buktikan setiap kover berlembar-2 terhubung selalu normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kover bercabang Galois dalam geometri aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan peran sentral Deck(E/B) ≅ π₁(B)/H untuk kover normal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kover normal harus memiliki grup Deck yang abelian.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Kuosien: E → E/G sebagai kover normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika grup G bekerja secara covering space action pada ruang E, maka proyeksi kuosien q : E → E/G adalah peta berkover normal. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan ruang orbit E/G dengan topologi kuosien (Hatcher, 2002; Lee, 2011)</li>
    <li>Verifikasi q⁻¹(q(U)) = ⊔_{g∈G} g(U)</li>
    <li>Bila E terhubung jalan, maka Deck(E / (E/G)) ≅ G</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan G bekerja pada E melalui aksi ruang berkover (Bab 9.F). Maka proyeksi kuosien q : E → E/G adalah peta berkover normal; bila E terhubung jalan, Deck(E / (E/G)) = G dan G ≅ π₁(E/G) / q_*(π₁(E)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Untuk e ∈ E, pilih U terbuka dengan {g(U)}_{g∈G} saling lepas; (2) Karena q peta terbuka (q⁻¹(q(W)) = ⋃ g(W) terbuka), q(U) terbuka di E/G; (3) Prapeta q⁻¹(q(U)) = ⊔ g(U) dan q|_{g(U)} bijektif kontinu terbuka (homeomorfisme); (4) Jelas G bertindak transitif pada setiap orbit (serat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grup G = ℤ² bekerja pada E = ℝ² dengan (m, n) · (x, y) = (x + m, y + n). Kuosiennya ℝ²/ℤ² adalah torus T² dengan q : ℝ² → T² kover normal universal dan π₁(T²) ≅ ℤ². Jawaban: konstruksi kuosien menjadi pabrik utama pembentuk ruang berkover normal. Latihan: Verifikasi aksi antipodal ℤ/2ℤ pada Sⁿ menghasilkan kover normal Sⁿ → ℝPⁿ.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus aksi grup dengan titik tetap atau orbit non-tertutup dibahas di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan pembangunan ruang lensa L(p, q) dan botol Klein pada Bab 10.C–D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira syarat 'aksi bebas' cukup untuk membuat q : E → E/G peta berkover pada grup tak hingga.</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi ruang berkover dari aksi grup pada botol Klein</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Teorema Kuosien pada grup non-abelian tak hingga yang bekerja di ℝ² untuk membentuk botol Klein K. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Generator a(x, y) = (x + 1, −y) dan b(x, y) = (x, y + 1) di ℝ² (Hatcher, 2002)</li>
    <li>Hubungan ab = b⁻¹a (grup G = ℤ ⋊ ℤ)</li>
    <li>Kover ganda orientabel T² → K dari subgrup indeks 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup G pada ℝ² dibangkitkan oleh translasi vertikal b(x, y) = (x, y + 1) dan glide reflection a(x, y) = (x + 1, −y). Verifikasi: a(b(x, y)) = (x + 1, −y − 1) = b⁻¹(a(x, y)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa bahwa setiap elemen g = a^m b^n memetakan (x, y) ke (x + m, (−1)^m(y + n)); (2) Aksi adalah covering space action karena bola jari-jari 1/4 saling lepas di bawah g ≠ id; (3) Kuosien ℝ²/G adalah botol Klein K sehingga π₁(K) ≅ ⟨a, b | ab = b⁻¹a⟩; (4) Subgrup ⟨a², b⟩ ≅ ℤ² berindeks 2 menghasilkan kover ganda orientabel T² → K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak antara (x, y) dan a(x, y) = (x + 1, −y) minimal 1 pada koordinat x, sehingga bola terbuka jari-jari 1/4 di sekitar setiap titik tidak pernah memotong bayangannya di bawah a^m b^n untuk (m, n) ≠ (0, 0). Jawaban: π₁(K) ≅ ℤ ⋊ ℤ dan T² menutupi K secara 2-lembar. Latihan: Tunjukkan bahwa ⟨a², b⟩ adalah subgrup normal berindeks 2 di π₁(K).</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi penuh permukaan non-orientabel berada di Bab 12.C / Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh klasik aplikasi Teorema Kuosien pada grup non-abelian.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan relasi botol Klein sebagai ab = ba (itu menghasilkan torus T²).</p>

  </details>

  <details>
  <summary><h3>D. Ruang lensa L(p, q) sebagai kuosien bola S³</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun keluarga manifold 3-dimensi melalui aksi grup siklik ℤ/pℤ pada S³ ⊂ ℂ². (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi g(z₁, z₂) = (e^{2πi/p} z₁, e^{2πiq/p} z₂) dengan gcd(p, q) = 1 (Hatcher, 2002; Massey, 1991)</li>
    <li>Verifikasi aksi bebas grup hingga pada ruang Hausdorff ⇒ covering space action</li>
    <li>Hasil: π₁(L(p, q)) ≅ ℤ/pℤ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat p ≥ 2 dan q relatif prima terhadap p, grup siklik ℤ/pℤ bertindak pada S³ = {(z₁, z₂) ∈ ℂ² : |z₁|² + |z₂|² = 1} via k · (z₁, z₂) = (ζ^k z₁, ζ^{kq} z₂) dengan ζ = e^{2πi/p}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji aksi ruang berkover: (1) Jika k · (z₁, z₂) = (z₁, z₂) dan z₁ ≠ 0, maka ζ^k = 1 sehingga p | k (serupa jika z₂ ≠ 0 karena gcd(p, q) = 1); (2) Setiap aksi bebas oleh grup berhingga pada ruang Hausdorff selalu merupakan aksi ruang berkover; (3) Kuosien S³ / (ℤ/pℤ) = L(p, q) memiliki kover universal S³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p = 2, q = 1, aksi adalah (z₁, z₂) ↦ (−z₁, −z₂) sehingga L(2, 1) = ℝP³ dengan π₁(ℝP³) ≅ ℤ/2ℤ. Untuk p = 5, q = 2, L(5, 2) memiliki kover universal S³ berlembar-5 dan π₁(L(5, 2)) ≅ ℤ/5ℤ. Jawaban: seluruh L(p, q) berbagi kover universal S³. Latihan: Mengapa syarat gcd(p, q) = 1 mutlak diperlukan?</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi homeomorfisme/homotopi antar-ruang lensa L(p, q₁) vs L(p, q₂) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan Teorema Kuosien dalam topologi manifold berdimensi 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat gcd(p, q) = 1 sehingga titik (0, z₂) menjadi titik tetap.</p>

  </details>

  <details>
  <summary><h3>E. Sifat universal kuosien terhadap peta ekuivarian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan peta kontinu f : E → Y turun secara mulus menjadi peta f̄ : E/G → Y di ruang basis kuosien. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat f(g · e) = f(e) untuk semua g ∈ G dan e ∈ E (Willard, 1970)</li>
    <li>Ketunggalan f̄ dan kontinuitas lewat sifat universal topologi kuosien</li>
    <li>Hubungan dengan pengindeksan peta antara dua kover normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika q : E → E/G kover normal dan f : E → Y kontinu memenuhi f(g · e) = f(e) untuk semua g ∈ G, maka terdapat tepat satu peta kontinu f̄ : E/G → Y sehingga f̄ ∘ q = f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) Uji invariansi terhadap setiap generator grup G; (2) Definisikan f̄([e]) = f(e); (3) Sifat universal topologi kuosien menjamin f̄ kontinu dan unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f : ℝ → ℝ, f(t) = cos(2πt), invarian terhadap translasi ℤ karena cos(2π(t + n)) = cos(2πt), sehingga turun secara unik menjadi peta kontinu f̄ : S¹ → ℝ, f̄(e^{2πit}) = cos(2πt). Jawaban: fungsi periodik tepat merupakan fungsi pada kover universal yang turun ke lingkaran. Latihan: Uji apakah f(x, y) = sin(2πx) cos(2πy) turun ke botol Klein K.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sifat universal topologis kontinu, bukan diferensiabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung langsung menuju sifat menara kover normal di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menurunkan fungsi f ke E/G tanpa memeriksa invariansi pada seluruh generator grup G.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Menara Ruang Berkover, Penutupan Normal, dan Subgrup Perantara</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah struktur menara kover X̃ → E₁ → E₂ → X dan konstruksi penutupan normal (Galois closure) untuk kover yang belum normal.</p>

  <details>
  <summary><h3>A. Relasi antara kover perantara X_K → X_H → X</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika K ≤ H ≤ π₁(X, x₀), maka peta perantara X_K → X_H adalah peta berkover berderajat [H : K]. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta p_{K,H} : X_K → X_H sebagai morfisme kover atas X (Hatcher, 2002)</li>
    <li>Indeks relatif [H : K] dan keterhubungan sifat normal relatif</li>
    <li>Syarat K ◁ H tidak menuntut H ◁ π₁(X)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rantai subgrup K ≤ H ≤ G = π₁(X, x₀), terdapat morfisme kover unik p_{K,H} : X_K → X_H di atas X dengan p_H ∘ p_{K,H} = p_K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis sifat: (1) p_{K,H} adalah peta berkover terhubung jalan (Bab 6.B); (2) Jumlah lembarannya adalah [H : K]; (3) p_{K,H} adalah kover normal ⇔ K ◁ H (di dalam H, bukan harus di dalam G); (4) Bila K ◁ H, maka Deck(X_K / X_H) ≅ H / K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada G = S₃, ambil K = {1} ≤ H = ⟨(12)⟩ ≤ S₃. Maka X_K → X_H adalah kover normal berderajat 2 (Deck ≅ ℤ/2ℤ), dan X_H → X berderajat 3 (Deck trivial). Total derajat menara adalah 2 × 3 = 6 = |S₃|. Jawaban: sifat normal pada kover perantara bersifat relatif terhadap H. Latihan: Tunjukkan bahwa pada rantai K ≤ H ≤ G berlaku [G : K] = [G : H][H : K].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas menara kover tak hingga (profinite completion) secara aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kamus Galois dari Bab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira X_K → X_H normal hanya jika X_H → X juga normal.</p>

  </details>

  <details>
  <summary><h3>B. Penutupan normal (normal / Galois closure) suatu kover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kover normal terkecil yang menutupi suatu kover tak normal E → X. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi inti normal (normal core): core_G(H) = ⋂_{g∈G} gHg⁻¹ (Massey, 1991)</li>
    <li>Kover X_{core(H)} → X sebagai penutupan normal minimal</li>
    <li>Penghitungan indeks [G : core_G(H)] ≤ n! untuk kover berderajat n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subgrup H ≤ G = π₁(X, x₀), inti normal H adalah core_G(H) = ⋂_{g∈G} gHg⁻¹, yaitu subgrup normal terbesar di dalam G yang termuat pada H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penutupan normal: (1) Identifikasi aksi kanan G pada himpunan koset H \ G (n elemen); (2) Ini memberi homomorfisme ρ : G → S_n; (3) Periksa ker(ρ) = core_G(H); (4) Maka G / core_G(H) ≅ im(ρ) ≤ S_n sehingga derajat penutupan normal membagi n!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kover 3-lembar tak normal graf B₂ (terkait subgrup indeks 3 di S₃, H = ⟨(12)⟩), inti normalnya adalah {1} (trivial) karena irisan ketiga konjugat ⟨(12)⟩, ⟨(13)⟩, ⟨(23)⟩ hanya {1}. Penutupan normalnya adalah kover berlembar 6 = 3! dengan grup deck S₃. Jawaban: derajat penutupan normal bernilai 6. Latihan: Jika suatu kover berderajat 4 memiliki penutupan normal berderajat 24, grup deck apakah yang muncul?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori perluasan lapangan aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan cara menormalisasi setiap kover berderajat hingga.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penutupan normal kover berlembar-n selalu berderajat tepat n! (faktanya cukup membagi n!).</p>

  </details>

  <details>
  <summary><h3>C. Irisan subgrup dan hasil kali serat (fiber product / pullback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan padanan geometris dari irisan dua subgrup H₁ ∩ H₂ sebagai komponen dari pullback E₁ ×_X E₂. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi E₁ ×_X E₂ = {(e₁, e₂) ∈ E₁ × E₂ : p₁(e₁) = p₂(e₂)} (Lee, 2011)</li>
    <li>Subgrup citra komponen bertitik dasar (e₁, e₂) adalah H₁ ∩ H₂</li>
    <li>Kondisi keterhubungan E₁ ×_X E₂ (bila H₁ H₂ = G)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali serat (pullback) dari p₁ : E₁ → X dan p₂ : E₂ → X adalah subruang E₁ ×_X E₂ = {(e₁, e₂) ∈ E₁ × E₂ : p₁(e₁) = p₂(e₂)} dengan proyeksi p(e₁, e₂) = p₁(e₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji subgrup: (1) Loop γ di X terangkat tertutup di (e₁, e₂) ⇔ γ terangkat tertutup di e₁ sekaligus di e₂; (2) Oleh karena itu p_*(π₁(komponen (e₁, e₂))) = H₁ ∩ H₂; (3) Indeks [G : H₁ ∩ H₂] sama dengan derajat komponen bertitik dasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = S¹, ambil E₁ (kover p₂, H₁ = 2ℤ) dan E₂ (kover p₃, H₂ = 3ℤ). Irisan H₁ ∩ H₂ = 6ℤ, sehingga pullback p₂ ×_{S¹} p₃ terhubung jalan dan isomorfik dengan kover p₆ : S¹ → S¹. Sebaliknya, untuk p₂ dan p₂, H₁ ∩ H₂ = 2ℤ dan pullback terpecah menjadi dua salinan lepas p₂. Jawaban: pullback tidak selalu terhubung jalan. Latihan: Kapan pullback p_m ×_{S¹} p_n di atas S¹ terhubung jalan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pullback kategori homotopi (homotopy pullback) umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi padanan geometris operasi irisan subgrup pada kisi Galois.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pullback dua kover terhubung pasti tetap terhubung jalan.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan subgrup ⟨H₁, H₂⟩ dan sifat kover bersama maksimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan subgrup yang dibangkitkan oleh H₁ ∪ H₂ sebagai kover terbesar yang ditutupi oleh E₁ sekaligus E₂. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ⟨H₁, H₂⟩ sebagai subgrup terkecil memuat H₁ dan H₂ (Hatcher, 2002)</li>
    <li>Padanan geometris: ruang berkover X_{⟨H₁, H₂⟩} yang dipetakan oleh X_{H₁} dan X_{H₂}</li>
    <li>Contoh pada S¹: lcm dan gcd</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua kover bertitik dasar E₁ = X_{H₁} dan E₂ = X_{H₂}, kover X_{⟨H₁, H₂⟩} adalah kover bersama maksimal di bawah keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: Pada X = S¹ dengan H₁ = mℤ dan H₂ = nℤ, diperoleh H₁ ∩ H₂ = lcm(m, n)ℤ dan ⟨H₁, H₂⟩ = gcd(m, n)ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 4 dan n = 6 pada S¹, irisan 4ℤ ∩ 6ℤ = 12ℤ (kover p₁₂ menutupi p₄ dan p₆), sedangkan gabungan ⟨4ℤ, 6ℤ⟩ = 2ℤ (kover p₂ ditutupi oleh p₄ dan p₆). Jawaban: operasi lcm dan gcd pada ℤ adalah cermin langsung dari pullback dan kover bersama maksimal. Latihan: Hitung H₁ ∩ H₂ dan ⟨H₁, H₂⟩ untuk m = 10 dan n = 15.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau ruang berkover bertitik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup struktur kisi penuh (lattice) dalam korespondensi Galois topologis.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara irisan (kover di atas) dan gabungan subgrup (kover di bawah).</p>

  </details>

  <details>
  <summary><h3>E. Sifat Galois: indeks dan hubungan antara subgrup normal dan kuosien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum bagaimana menara kover normal bekerja saat K ◁ G dan H ≤ G dengan K ≤ H. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Isomorfisme Ketiga dalam bahasa kover (Massey, 1991)</li>
    <li>(G/K) / (H/K) ≅ G/H</li>
    <li>Kaitan Deck(X_K / X) dan Deck(X_H / X)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika K ◁ G dan K ≤ H ≤ G, maka H ◁ G jika dan hanya jika H/K ◁ G/K, dan dalam kasus tersebut Deck(X_H / X) ≅ Deck(X_K / X) / Deck(X_K / X_H).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Terapkan Deck(X_K / X) = G/K dan Deck(X_K / X_H) = H/K; (2) Gunakan Teorema Isomorfisme Ketiga grup untuk menyimpulkan (G/K)/(H/K) ≅ G/H = Deck(X_H / X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada S¹, ambil K = 12ℤ, H = 4ℤ, G = ℤ. Grup Deck(p₁₂) = ℤ/12ℤ, grup Deck relatif Deck(p₁₂/p₄) = 4ℤ/12ℤ ≅ ℤ/3ℤ, dan kuosiennya (ℤ/12ℤ)/(ℤ/3ℤ) ≅ ℤ/4ℤ = Deck(p₄). Jawaban: seluruh relasi kuosien grup selaras dengan menara ruang berkover. Latihan: Uji relasi yang sama untuk K = 6ℤ, H = 2ℤ, G = ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas menara kover tak berhingga derajat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan penerapan pada kover permukaan ber-genus tinggi di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Deck(X_H / X) adalah subgrup dari Deck(X_K / X) (padahal berupa kuosien).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Klasifikasi Kover Graf, Permukaan, dan Manifold Klasik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teori ruang berkover untuk mengklasifikasikan kover graf (termasuk Teorema Nielsen–Schreier), kover permukaan kompak, dan kover ganda orientabel manifold.</p>

  <details>
  <summary><h3>A. Kover graf berderajat hingga dan Teorema Nielsen–Schreier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap subgrup dari grup bebas adalah grup bebas memakai ruang berkover graf. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf sebagai kompleks CW berdimensi 1 (Hatcher, 2002)</li>
    <li>Setiap kover dari graf juga merupakan graf</li>
    <li>Bukti geometris Teorema Nielsen–Schreier dan rumus peringkat 1 + d(r − 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan G = F_r adalah grup bebas berperingkat r ≥ 1, direalisasikan sebagai π₁(⋁_{i=1}^r S¹). Jika H ≤ F_r berindeks d hingga, maka H = π₁(E) di mana E adalah graf kover berlembar-d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung karakteristik Euler χ: (1) Graf basis B_r punya 1 simpul dan r sisi sehingga χ(B_r) = 1 − r; (2) Kover berlembar-d memiliki χ(E) = d · χ(B_r) = d(1 − r); (3) Pilih pohon rentang T di E (memuat d − 1 sisi); (4) Jumlah sisi di luar T adalah peringkat H: rank(H) = 1 − χ(E) = 1 + d(r − 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk F₂ (r = 2) dan subgrup indeks d = 3, setiap kover terhubung memiliki 3 simpul dan 6 sisi; pohon rentangnya punya 2 sisi sehingga tersisa 4 sisi. Maka setiap subgrup indeks 3 dari F₂ adalah grup bebas F₄ (rank = 1 + 3(2−1) = 4). Jawaban: H ≅ F₄. Latihan: Hitung peringkat subgrup indeks 5 dari F₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk subgrup berindeks tak hingga, argumen pohon rentang tetap bekerja melalui Zorn's Lemma tetapi di luar fokus hitungan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu aplikasi paling terkenal teori ruang berkover dalam teori grup kombinatorik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira subgrup indeks 2 dari F₂ isomorfik dengan F₂ (padahal F₃).</p>

  </details>

  <details>
  <summary><h3>B. Penghitungan jumlah kover berderajat n atas graf bunga B₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aksi monodromi F₂ → S_n untuk menghitung kover berlabel dan tak berlabel berlembar-n. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bijeksi homomorfisme transitif F₂ → S_n dengan kover bertitik dasar berlabel (Massey, 1991)</li>
    <li>Pembagian oleh (n − 1)! untuk mendapatkan kover bertitik dasar tak berlabel</li>
    <li>Enumerasi eksplisit untuk n = 2 dan n = 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kover berlembar-n dari B₂ = S¹ ∨ S¹, pilihan label {1, …, n} pada serat p⁻¹(x₀) menentukan pasangan permutasi (σ_a, σ_b) ∈ S_n × S_n yang bertindak transitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus hitung: (1) Hitung jumlah pasangan (σ_a, σ_b) ∈ S_n × S_n yang membangkitkan subgrup transitif di S_n (sebut T_n); (2) Jumlah kover bertitik dasar (kelas subgrup indeks n) adalah T_n / (n − 1)!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 2, S₂ × S₂ memiliki 4 pasangan, dan 3 di antaranya transitif (kecuali (id, id)). Karena (2−1)! = 1, terdapat tepat 3 kover 2-lembar bertitik dasar atas B₂ (selaras dengan Bab 6.E). Untuk n = 3, diketahui T₃ = 26 pasangan transitif sehingga ada 26 / 2! = 13 subgrup indeks 3 di F₂. Jawaban: jumlah subgrup indeks 3 di F₂ adalah 13. Latihan: Daftar mana saja di antara 13 subgrup tersebut yang normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus umum Hurwitz untuk permukaan ber-genus tinggi di luar karakterisasi Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan contoh Bab 6.E dengan metode kombinatorik tepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan (n − 1)! saat berpindah dari pasangan permutasi ke jumlah subgrup.</p>

  </details>

  <details>
  <summary><h3>C. Karakteristik Euler dan kover berlembar hingga atas permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai sifat multiplikatif karakteristik Euler χ(E) = d · χ(B) untuk menentukan genus permukaan berkover. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk permukaan kompak tertutup orientabel Σ_g: χ(Σ_g) = 2 − 2g (Hatcher, 2002; Lee, 2011)</li>
    <li>Rumus Riemann–Hurwitz tak bercabang: g_E = 1 + d(g_B − 1)</li>
    <li>Pembatasan: Σ_g (g ≥ 2) tidak dapat menutupi Σ_h dengan h ≥ g secara sejati</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : E → B adalah peta berkover berlembar-d antara permukaan kompak tertutup, maka χ(E) = d · χ(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung χ(B); (2) Kalikan d untuk memperoleh χ(E); (3) Jika E orientabel, selesaikan 2 − 2g_E = d(2 − 2g_B) untuk mendapatkan g_E = 1 + d(g_B − 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Σ_g menutupi permukaan orientabel ber-genus 2 secara 3-lembar, maka χ(Σ_g) = 3(2 − 4) = −6, sehingga 2 − 2g = −6 atau g = 4. Jawaban: kover 3-lembar dari Σ₂ adalah Σ₄. Sebaliknya, Σ₂ tidak mungkin menutupi T² karena χ(T²) = 0. Latihan: Tentukan genus permukaan orientabel yang menutupi botol Klein K secara 2-lembar (χ(K) = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Kover bercabang Riemann (di mana ada titik ramifikasi) tidak termasuk cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju cabang Permukaan dan Homologi (Buku 29).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira permukaan ber-genus lebih kecil bisa menutupi permukaan ber-genus lebih besar.</p>

  </details>

  <details>
  <summary><h3>D. Kover ganda orientabel (orientable double cover) bagi manifold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kover 2-lembar orientabel bagi setiap manifold topologis non-orientabel. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi orientasi lokal di tiap titik x ∈ M (Hatcher, 2002; Lee, 2011)</li>
    <li>Konstruksi M̃ = {(x, μ_x) : μ_x orientasi lokal di x}</li>
    <li>Kover ganda S² → ℝP² dan T² → K sebagai contoh utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang manifold n-dimensi M, himpunan pasangan M̃ = {(x, μ_x)} (dua pilihan orientasi lokal di tiap x) dilengkapi topologi lokal menghasilkan kover 2-lembar p : M̃ → M dengan M̃ selalu orientabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keterhubungan: (1) Jika M orientabel, M̃ terpecah menjadi dua salinan lepas M ⊔ M; (2) Jika M non-orientabel, M̃ terhubung jalan dan menjadi kover normal berderajat 2 (Deck ≅ ℤ/2ℤ); (3) Subgrup citra adalah kernel homomorfisme orientasi w₁ : π₁(M) → {±1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada botol Klein K, kover ganda orientabelnya adalah torus T² (χ = 0). Pada bidang projektif ℝP², kover ganda orientabelnya adalah bola S² (χ = 2). Jawaban: setiap manifold non-orientabel memiliki tepat satu kover ganda orientabel terhubung. Latihan: Tentukan kover ganda orientabel dari jumlah terhubung ℝP² # ℝP² # ℝP² (permukaan non-orientabel dengan χ = −1).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti formal orientasi lokal memakai homologi lokal Hₙ(M, M \ {x}; ℤ) diserahkan ke Buku 29–33.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh paling geometris dari kover normal indeks 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua kover ganda dari manifold non-orientabel otomatis orientabel (contoh: K menutupi K secara 2-lembar).</p>

  </details>

  <details>
  <summary><h3>E. Kover universal permukaan dan geometri hiperbolik ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau secara ringkas klasifikasi kover universal permukaan kompak tertutup. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga geometri seragam: S² (χ lebih dari 0), ℝ² (χ = 0), dan ℍ² (χ kurang dari 0) (Lee, 2011)</li>
    <li>Kover universal S²/ℝP² → S², T²/K → ℝ², Σ_g (g ≥ 2) → ℍ² (homeomorfik ℝ²)</li>
    <li>Semua permukaan dengan g ≥ 1 memiliki kover universal ℝ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap permukaan kompak tertutup terhubung memiliki kover universal yang homeomorfik ke S² (untuk S², ℝP²) atau ke ℝ² (untuk T², K, dan semua permukaan ber-genus lebih tinggi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi cepat: (1) χ lebih dari 0 (S², ℝP²) → kover universal S²; (2) χ = 0 (T², K) → kover universal ℝ² (Euclidean); (3) χ kurang dari 0 (g ≥ 2) → kover universal ℝ² (model bidang hiperbolik ℍ²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Permukaan Σ₂ (genus 2, χ = −2) memiliki kover universal homeomorfik dengan bidang ℝ², dengan grup transformasi deck π₁(Σ₂) = ⟨a₁, b₁, a₂, b₂ | [a₁, b₁][a₂, b₂] = 1⟩ yang bekerja sebagai isometri disk Poincaré ℍ². Jawaban: π₁(Σ₂) bekerja tanpa titik tetap pada ℝ². Latihan: Mengapa semua grup pokok Σ_g (g ≥ 1) bebas torsi?</p>

  <h4>Batas Cakupan</h4>
  <p>Detail metrik Riemannian dan kurvatur konstan berada di luar cakupan topologi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis klasifikasi kover permukaan pada cabang Topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya torus T² dan botol Klein K yang memiliki kover universal homeomorfik ℝ².</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Struktur Manifold dan Grup Topologis pada Ruang Berkover</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah pengangkatan struktur ekstra (topologi manifold dan struktur grup topologis/Lie) ke ruang berkover, termasuk kover universal grup topologis.</p>

  <details>
  <summary><h3>A. Pengangkatan struktur manifold topologis dan diferensiabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa ruang berkover dari manifold topologis selalu menjadi manifold berdimensi sama. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta berkover mewariskan lokal Euclidean dan Hausdorff (Lee, 2011)</li>
    <li>Verifikasi second-countability bila derajat kover terhitung</li>
    <li>Penarikan balik atlas mulus (smooth structure) pada manifold halus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika M adalah manifold topologis berdimensi n dan p : E → M adalah peta berkover dengan E terhubung jalan, maka E selalu merupakan manifold topologis berdimensi n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Lokal Euclidean dan Hausdorff diwariskan langsung (Bab 2.E); (2) Karena π₁(M) selalu terhitung untuk manifold second-countable, derajat kover [π₁(M) : H] paling banyak terhitung; (3) Oleh karena itu E memiliki basis terbuka terhitung (second-countable).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang berkover ℝ² → T² dan S³ → L(p, q) keduanya merupakan manifold berdimensi sama (2 dan 3) dan mewarisi atlas diferensiabel dari basisnya. Jawaban: kover terhubung dari manifold selalu berupa manifold. Latihan: Jelaskan mengapa kover tak terhubung dari S¹ dengan tak terhitung banyak komponen ℝ gagal second-countable.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam manifold diferensiabel dan submersi sejati dibahas pada Buku 34–36.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin bahwa kover universal grup Lie tetap merupakan manifold.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat second-countability saat mengklaim sembarang kover manifold adalah manifold.</p>

  </details>

  <details>
  <summary><h3>B. Pengangkatan struktur grup ke ruang berkover grup topologis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang berkover terhubung G̃ dari grup topologis G dapat diberi struktur grup topologis sehingga p : G̃ → G homomorfisme. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih titik dasar ẽ ∈ p⁻¹(e) sebagai identitas baru (Massey, 1991; Lee, 2011)</li>
    <li>Angkat peta perkalian μ(x, y) = xy dan invers ι(x) = x⁻¹ memakai Kriteria Pengangkatan</li>
    <li>Verifikasi aksioma grup memakai Lemma Unique Lifting</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan G grup topologis terhubung jalan dan terhubung jalan lokal, serta p : (G̃, ẽ) → (G, e) peta berkover terhubung jalan. Maka terdapat tepat satu struktur grup topologis pada G̃ dengan identitas ẽ sehingga p homomorfisme grup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi: (1) Definisikan f : G̃ × G̃ → G via f(a, b) = p(a)p(b) dan angkat menjadi μ̃ : G̃ × G̃ → G̃ dengan μ̃(ẽ, ẽ) = ẽ (perlu syarat f_*π₁(G̃×G̃) ⊂ p_*π₁(G̃), terpenuhi karena pada grup topologis π₁ abelian dan perkalian menginduksi penjumlahan); (2) Angkat ι ∘ p menjadi ι̃ dengan ι̃(ẽ) = ẽ; (3) Buktikan asosiatif, identitas, dan invers memakai ketunggalan angkat di ẽ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grup S¹ memiliki kover universal p : ℝ → S¹, p(t) = e^{2πit}. Memilih ẽ = 0 ∈ p⁻¹(1) memaksa perkalian terangkat menjadi penjumlahan biasa (x, y) ↦ x + y dan invers x ↦ −x. Jawaban: (ℝ, +) menjadi grup topologis universal bagi (S¹, ·). Latihan: Tentukan struktur grup pada kover universal dari SO(2) × SO(2) ≅ T².</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat komutatif π₁ grup topologis (argumen Eckmann–Hilton) ditinjau ringkas; teori grup topologis umum berada di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu hasil terindah yang menggabungkan aljabar grup dengan Kriteria Pengangkatan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menentukan titik identitas ẽ ∈ p⁻¹(e) sebelum mengangkat perkalian.</p>

  </details>

  <details>
  <summary><h3>C. Kernel peta berkover grup sebagai subgrup diskrit sentral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika p : G̃ → G adalah homomorfisme kover antara grup topologis terhubung, maka ker(p) selalu berupa subgrup diskrit dan sentral di G̃. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ker(p) = p⁻¹(e) bersifat diskrit (Bab 1.C) (Lee, 2011)</li>
    <li>Bukti sentralitas: peta konjugasi g ↦ ghg⁻¹ kontinu dan nilainya berada di ker(p) diskrit</li>
    <li>Akibat langsung: π₁(G, e) selalu abelian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : G̃ → G homomorfisme kover dengan G̃ terhubung jalan, maka ker(p) termuat di dalam pusat Z(G̃) (yaitu gh = hg untuk semua g ∈ G̃, h ∈ ker(p)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Untuk h ∈ ker(p) tetap, tinjau peta kontinu c_h : G̃ → G̃, c_h(g) = ghg⁻¹; (2) Karena ker(p) normal, citra c_h berada di ker(p) yang bertopologi diskrit; (3) Karena G̃ terhubung dan c_h(ẽ) = h, maka c_h konstan h, artinya gh = hg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kover universal SU(2) ≅ S³ → SO(3) (derajat 2), kernelnya adalah {I, −I} ≅ ℤ/2ℤ yang memang diskrit dan berada di pusat SU(2). Jawaban: semua elemen kernel berkomutasi dengan seluruh G̃. Latihan: Gunakan sifat sentral ini untuk membuktikan bahwa bila G̃ terhubung sederhana, π₁(G) ≅ ker(p) selalu abelian.</p>

  <h4>Batas Cakupan</h4>
  <p>Aksi grup Lie umum dan aljabar Lie berada di luar cakupan buku ini (Buku 38).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa SU(2) → SO(3) adalah kover ganda normal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira subgrup diskrit dalam grup non-abelian selalu sentral (hanya berlaku bila subgrup tersebut normal dan grup induknya terhubung).</p>

  </details>

  <details>
  <summary><h3>D. Kover ganda spin: SU(2) ≅ S³ → SO(3) ≅ ℝP³</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memaparkan contoh ikonik dalam fisika matematika tentang kover universal grup rotasi 3-dimensi. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Realisasi SU(2) sebagai bola satuan S³ dalam kuaternion ℍ (Hatcher, 2002)</li>
    <li>Aksi konjugasi q · v = q v q⁻¹ pada kuaternion murni v ∈ ℝ³</li>
    <li>Verifikasi kernel {±1} dan hasil π₁(SO(3)) ≅ ℤ/2ℤ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup kuaternion satuan S³ = {q ∈ ℍ : |q| = 1} bertindak pada ℝ³ (ruang kuaternion murni {xi + yj + zk}) melalui rotasi Φ(q)(v) = qvq⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Verifikasi Φ(q) mempertahankan norma dan orientasi sehingga Φ(q) ∈ SO(3); (2) Buktikan Φ surjektif (rotasi sudut θ terhadap sumbu u dicapai oleh q = cos(θ/2) + u sin(θ/2)); (3) Hitung ker(Φ) = {q : qvq⁻¹ = v ∀v} = {±1}; (4) Karena S³ kompak dan SO(3) Hausdorff, Φ adalah kover ganda universal dan SO(3) ≅ ℝP³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rotasi 2π terhadap sumbu z bersesuaian dengan jalur dari q(0) = 1 ke q(2π) = cos(π) + k sin(π) = −1 di S³ (bukan loop tertutup!). Baru rotasi 4π yang kembali ke q(4π) = 1. Jawaban: π₁(SO(3)) ≅ ℤ/2ℤ. Latihan: Tunjukkan kuaternion q mana yang mewakili rotasi 90° terhadap sumbu x.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori representasi spinor dan grup Spin(n) (n ≥ 4) berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi puncak kover grup topologis pada geometri 3D dan mekanika kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rotasi 2π mewakili elemen trivial pada π₁(SO(3)).</p>

  </details>

  <details>
  <summary><h3>E. Sifat kover produk dan torus maksimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa kover grup produk sama dengan produk kover grup masing-masing. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>G̃₁ × G̃₂ sebagai kover universal bagi G₁ × G₂ (Massey, 1991)</li>
    <li>Isomorfisme Deck(G̃₁ × G̃₂ / G₁ × G₂) ≅ Deck(G̃₁/G₁) × Deck(G̃₂/G₂)</li>
    <li>Contoh: ℝⁿ → Tⁿ dan S³ × S³ → SO(4)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua grup topologis terhubung jalan lokal G₁, G₂ dengan kover universal G̃₁, G̃₂, hasil kali p₁ × p₂ : G̃₁ × G̃₂ → G₁ × G₂ adalah kover universal grup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: (1) Dari Bab 2.B, p₁ × p₂ adalah peta berkover; (2) Karena π₁(G̃₁ × G̃₂) ≅ π₁(G̃₁) × π₁(G̃₂) = {1}, ruang total terhubung sederhana; (3) Oleh karena itu π₁(G₁ × G₂) ≅ π₁(G₁) × π₁(G₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk G = S¹ × SO(3), kover universalnya adalah ℝ × S³ dengan kernel ℤ × ℤ/2ℤ, sehingga π₁(S¹ × SO(3)) ≅ ℤ × ℤ/2ℤ. Jawaban: produk kover universal selalu menyederhanakan analisis grup produk. Latihan: Tentukan kover universal dari U(1) × U(1) × SO(3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur grup Lie semisimple umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 tentang grup topologis dan kover.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira π₁(SO(4)) ≅ ℤ (padahal ℤ/2ℤ karena S³ × S³ → SO(4) berderajat 2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Ruang Berkover dalam Kerangka Teori Kategori dan Bundel Serat</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninjau posisi ruang berkover dari sudut pandang lebih tinggi: sebagai bundel serat berlembar diskrit dan sebagai ekuivalensi kategori dengan G-set.</p>

  <details>
  <summary><h3>A. Ruang berkover sebagai bundel serat berlembar diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memosisikan peta berkover sebagai kasus khusus bundel serat (fiber bundle) dengan serat diskrit F. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi trivialisasi lokal ϕ : p⁻¹(U) → U × F (Hatcher, 2002)</li>
    <li>Perbandingan peta berkover vs bundel serat Hopf S³ → S²</li>
    <li>Mengapa bundel serat tetap memiliki sifat angkat homotopi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta berkover p : E → B (dengan B terhubung) tepat merupakan bundel serat p : E → B dengan serat tipikal F berupa ruang diskrit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kesetaraan: (1) p⁻¹(U) = ⊔_{α∈F} V_α homeomorfik ke U × F melalui v ↦ (p(v), α); (2) Sebaliknya, trivialisasi lokal U × F memisahkan lembaran U × {α} yang terbuka saling lepas karena F diskrit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bundel Hopf S¹ → S³ → S² memiliki serat S¹ (bukan diskrit) sehingga bukan peta berkover, melainkan bundel serat. Sementara S² → ℝP² memiliki serat diskrit {±1} sehingga sekaligus bundel serat dan peta berkover. Jawaban: kediskritan serat memisahkan ruang berkover dari bundel serat umum. Latihan: Sebutkan dua perbedaan utama antara S³ → S² dan ℝ → S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori bundel vektor dan kelas karakteristik berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori ruang berkover dengan topik homotopi lanjutan pada Buku 24.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua bundel serat lokal trivial adalah ruang berkover.</p>

  </details>

  <details>
  <summary><h3>B. Kategori Cov(X) dan ekuivalensi dengan kategori π₁(X)-Set</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan korespondensi kategorikal penuh antara seluruh ruang berkover atas X (termasuk yang tak terhubung) dan himpunan ber-aksi π₁(X, x₀). (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungtor serat F : Cov(X) → π₁(X, x₀)-Set, F(E) = p⁻¹(x₀) (Lee, 2011)</li>
    <li>Orbit aksi π₁(X, x₀) ↔ komponen jalan ruang berkover E</li>
    <li>Korespondensi morfisme kover ↔ peta ekuivarian G-set</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang X yang terhubung jalan, terhubung jalan lokal, dan semilokal terhubung sederhana, terdapat ekuivalensi kategori antara kategori seluruh ruang berkover Cov(X) dan kategori himpunan kanan dengan aksi grup G = π₁(X, x₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kamus ekuivalensi: (1) Kover terhubung jalan ↔ G-set transitif; (2) Gabungan lepas kover E₁ ⊔ E₂ ↔ gabungan lepas G-set F(E₁) ⊔ F(E₂); (3) Morfisme kover φ : E₁ → E₂ ↔ peta G-ekuivarian f : F(E₁) → F(E₂); (4) Kover universal X̃ ↔ aksi kanan reguler G pada dirinya sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk X = S¹ (G = ℤ), setiap kover (bahkan tak terhubung) diklasifikasikan sepenuhnya oleh koleksi orbit aksi ℤ. Kover p₂ ⊔ p₃ bersesuaian dengan ℤ-set (ℤ/2ℤ) ⊔ (ℤ/3ℤ). Jawaban: ekuivalensi kategori merangkum seluruh klasifikasi kover tanpa terbatas pada komponen tunggal. Latihan: Tentukan G-set yang bersesuaian dengan kover trivial id : X → X.</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke fundamental groupoid Π₁(X) hanya disinggung sebagai catatan pada Bab 14.C.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 3–10 dalam satu bahasa kategorikal bersih.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat aksi kanan vs aksi kiri saat memeriksa sifat ekuivarian f(e · g) = f(e) · g.</p>

  </details>

  <details>
  <summary><h3>C. Grupoid pokok Π₁(X) dan penghilangan ketergantungan titik dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat bagaimana penggunaan grupoid pokok menyederhanakan formulasi angkat lintasan tanpa memilih titik dasar tunggal. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Objek Π₁(X) adalah titik x ∈ X; morfisme adalah kelas homotopi lintasan (Massey, 1991)</li>
    <li>Peta berkover sebagai fungtor ke Set yang menjaga isomorfisme bintang</li>
    <li>Keuntungan saat ruang basis X tidak terhubung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grupoid pokok Π₁(X) memiliki himpunan objek X, dan himpunan morfisme Hom(x, y) berisi kelas homotopi ujung tetap dari lintasan x ke y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Interpretasi kover: Setiap ruang berkover p : E → X mendefinisikan fungtor Π₁(X) → Set yang mengirim x ↦ p⁻¹(x) dan [γ] : x → y menjadi bijeksi pengangkatan serat p⁻¹(x) → p⁻¹(y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang tak terhubung X = S¹ ⊔ S², grupoid pokok memproses komponen S¹ (grup ℤ) dan S² (grup {1}) secara serentak tanpa harus memilih titik dasar tunggal. Jawaban: grupoid pokok membebaskan klasifikasi dari asumsi keterhubungan X. Latihan: Buktikan bahwa untuk setiap lintasan γ dari x ke y, peta transport serat p⁻¹(x) → p⁻¹(y) adalah bijeksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal seluruh aksioma kategori grupoid di luar fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pemahaman perubahan titik dasar dari Bab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungtor Π₁(X) → Set gagal terdefinisi bila X memiliki lebih dari satu komponen jalan.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakbergantungan dari titik dasar dalam perhitungan isomorfisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai sudut pandang G-set untuk menghitung jumlah isomorfisme antar-kover tanpa titik dasar secara cepat. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aut_G(G/H) ≅ N_G(H)/H (Lee, 2011)</li>
    <li>Iso(E₁, E₂) kosong jika subgrup tidak konjugat</li>
    <li>Penerapan langsung pada kover berderajat hingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua G-set transitif G/H₁ dan G/H₂ isomorfik sebagai G-set jika dan hanya jika H₁ dan H₂ adalah subgrup konjugat di dalam G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Peta G-ekuivarian f : G/H₁ → G/H₂ ditentukan penuh oleh f(H₁) = gH₂; (2) Syarat well-defined memaksa H₁gH₂ = gH₂ ⇔ g⁻¹H₁g ⊂ H₂; (3) Bila f isomorfisme, berlaku kesamaan g⁻¹H₁g = H₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika G = S₃, H₁ = ⟨(12)⟩, dan H₂ = ⟨(13)⟩, keduanya konjugat oleh g = (23) sehingga G/H₁ ≅ G/H₂ sebagai S₃-set. Maka kedua kover 3-lembarnya isomorfik tanpa titik dasar. Jawaban: konjugasi subgrup setara dengan isomorfisme G-set. Latihan: Hitung banyaknya elemen Hom_{S₃}(S₃/H₁, S₃/H₁).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk aksi transitif (kover terhubung jalan).</p>

  <h4>Keterkaitan</h4>
  <p>Bukti aljabar singkat yang memverifikasi ulang Bab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka ada peta ekuivarian dari G/H₁ ke G/H₂ untuk sebarang dua subgrup berindeks sama.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan sifat fungtorial dan batasan teori ruang berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peta posisi teori ruang berkover terhadap topologi aljabar yang lebih luas. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan ke homotopi tinggi πₙ(E) ≅ πₙ(B) untuk n ≥ 2 (Hatcher, 2002)</li>
    <li>Kaitan ke teori grup aksi (Buku 38) dan homologi (Buku 29–33)</li>
    <li>Kapan harus berpindah dari peta berkover ke fibration/homologi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta berkover p : E → B menginduksi isomorfisme pada semua grup homotopi tinggi πₙ(E) → πₙ(B) untuk n ≥ 2, sehingga seluruh perbedaan informasi homotopi berada pada π₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan penggunaan: (1) Gunakan ruang berkover saat masalah bergantung pada π₁, lifting, atau simetri diskrit; (2) Berpindahlah ke barisan panjang eksak bundel serat bila serat memiliki dimensi positif; (3) Berpindahlah ke aksi grup umum (Buku 38) bila ada titik tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena S² adalah kover ganda ℝP², segera diperoleh πₙ(ℝP²) ≅ πₙ(S²) untuk semua n ≥ 2 (termasuk fakta π₃(ℝP²) ≅ π₃(S²) ≅ ℤ). Jawaban: kover universal menjadi jembatan menuju perhitungan grup homotopi tinggi ruang basis. Latihan: Tentukan π₂(T²) dan π₃(T²) dari fakta kover universal ℝ² → T².</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti isomorfisme πₙ(E) ≅ πₙ(B) berada pada Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 26 dengan seluruh sisa cabang Topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira π₁(E) ≅ π₁(B) juga berlaku pada peta berkover (seharusnya hanya injektif).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kover pada Kompleks CW dan Poligon Fundamental</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara praktis membangun ruang berkover secara kombinatorik dari sel-sel kompleks CW dan mengidentifikasi permukaan/graf hasil kover.</p>

  <details>
  <summary><h3>A. Pengangkatan struktur seluler kompleks CW ke ruang berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika B kompleks CW dan p : E → B peta berkover, maka E mewarisi struktur kompleks CW alami. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap cakram terbuka e^k ⊂ B terhubung sederhana sehingga terangkat homeomorfik (Hatcher, 2002)</li>
    <li>Pengangkatan peta penempelan φ : S^{k−1} → B^{(k−1)} ke E</li>
    <li>Jumlah k-sel di E tepat sama dengan d dikali jumlah k-sel di B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p : E → B peta berkover berderajat d (hingga atau tak hingga) dan B memiliki struktur kompleks CW, maka prapeta dari setiap sel terbuka e^k terpecah menjadi d buah sel terbuka k-dimensi yang saling lepas di E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konstruksi sel E: (1) Angkat 0-skeleton B^{(0)} menjadi d buah titik per 0-sel; (2) Untuk tiap 1-sel (dengan peta karakteristik Φ : [0, 1] → B), angkat d buah lintasan dari masing-masing titik awal di serat; (3) Untuk k ≥ 2, karena cakram D^k terhubung sederhana, angkat Φ : D^k → B untuk tiap titik serat dari Φ(0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Torus T² dibangun dari 1 buah 0-sel, 2 buah 1-sel (a, b), dan 1 buah 2-sel. Kover 2-lembar T² → T² memiliki tepat 2 buah 0-sel, 4 buah 1-sel, dan 2 buah 2-sel, dengan χ(E) = 2 − 4 + 2 = 0. Jawaban: struktur CW langsung menghasilkan χ(E) = d · χ(B). Latihan: Hitung jumlah 0-sel, 1-sel, dan 2-sel pada kover universal S² → ℝP².</p>

  <h4>Batas Cakupan</h4>
  <p>Detail aksioma topologi lemah kompleks CW tingkat lanjut berada di luar fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan bagi pembuktian karakteristik Euler pada Bab 12.A dan Bab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peta penempelan 1-sel selalu terangkat menjadi loop tertutup di E.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi kover dari poligon fundamental dan penempelan sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan metode potong-dan-tempel poligon untuk membangun kover ruang 2-dimensi secara eksplisit. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Poligon persegi untuk T² dan K, segi-2g untuk Σ_g (Massey, 1991)</li>
    <li>Menyalin d buah poligon dan menempelkan sisi sesuai permutasi monodromi</li>
    <li>Verifikasi hasil permukaan dengan menghitung V − E + F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk permukaan kompak dengan satu 2-sel poligon P, kover berlembar-d dibangun dari d salinan poligon P₁, …, P_d dengan aturan identifikasi sisi ditentukan oleh aksi monodromi π₁(B) pada {1, …, d}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) Beri label sisi poligon P dengan generator a, b, …; (2) Tentukan permutasi σ_a, σ_b ∈ S_d; (3) Tempelkan sisi keluar a milik salinan P_i ke sisi masuk a milik salinan P_{σ_a(i)}; (4) Hitung V, E, F setelah identifikasi untuk mengenali topologi permukaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membangun kover ganda orientabel botol Klein K (aba⁻¹b = 1) dengan σ_a = (12) dan σ_b = id, tempelkan dua persegi P₁ dan P₂ sepanjang sisi a yang dibalik secara saling silang. Hasilnya adalah persegi panjang ganda dengan sisi berlawanan sejajar (identifikasi torus T²). Jawaban: dua salinan poligon K membentuk torus T². Latihan: Hitung V, E, F untuk konstruksi penempelan dua persegi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode visual ini paling efektif untuk derajat kecil (d ≤ 4).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10.C dan Bab 12.C dengan konstruksi geometris konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mempertahankan arah panah sisi saat menempelkan poligon P_i ke P_{σ_a(i)}.</p>

  </details>

  <details>
  <summary><h3>C. Presentasi grup pokok dari ruang berkover (metode Reidemeister–Schreier pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan intuisi menemukan generator dan relasi bagi H = p_*(π₁(E)) melalui pohon rentang kompleks 1-skeleton E. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih pohon rentang T di dalam 1-skeleton E (Hatcher, 2002)</li>
    <li>Setiap sisi di luar T memberi satu generator H</li>
    <li>Setiap 2-sel terangkat di E memberi satu relasi pada H</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kompleks CW E yang menutupi B, generator bagi π₁(E) bersesuaian dengan sisi E^{(1)} \ T (di mana T pohon rentang E^{(1)}), sedangkan relasinya adalah pembacaan batas dari seluruh 2-sel E^{(2)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Algoritma ringkas: (1) Bangun graf 1-skeleton E^{(1)}; (2) Tentukan pohon rentang T (d − 1 sisi); (3) Catat setiap sisi luar e ∈ E^{(1)} \ T sebagai generator unik via jalur pohon; (4) Angkat setiap relasi B dari tiap titik awal serat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kover 2-lembar atas T² dengan σ_a = (12) dan σ_b = id, pohon rentang T = {sisi a dari 1→2}. Sisi luar adalah a₂ = a², b₁ = b, dan b₂ = aba⁻¹. Mengangkat relasi aba⁻¹b⁻¹ dari 1 dan 2 memberi hubungan b₁ = b₂ dan a₂b₁ = b₁a₂, sehingga H = ⟨a², b⟩ ≅ ℤ². Jawaban: metode pohon rentang menghasilkan tepat generator dan relasi subgrup H. Latihan: Temukan generator subgrup indeks 2 dari F₂ = ⟨a, b⟩ ketika σ_a = (12) dan σ_b = (12).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma aljabar murni Reidemeister–Schreier dalam teori grup kombinatorik tidak dirinci di luar versi grafis CW ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori graf (Bab 12.A) dengan presentasi grup permukaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung sisi pohon rentang T sebagai generator (padahal sisi T dikontraksikan menjadi titik).</p>

  </details>

  <details>
  <summary><h3>D. Contoh: pengangkatan sel pada ℝP² dan torus berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konstruksi kover universal dan kover berlembar-2 pada ruang CW klasik ber-2-sel. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ℝP² = e⁰ ∪ e¹ ∪_2 e² dan pengangkatan ke S² (Massey, 1991)</li>
    <li>Penghitungan 2 buah 0-sel, 2 buah 1-sel (ekuator), dan 2 buah 2-sel (belahan utara/selatan)</li>
    <li>Kover ganda dari torus berlubang satu (homotopi ekuivalen dengan B₂)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta penempelan 2-sel pada ℝP² membungkus lingkaran S¹ dua kali (derajat 2) ke 1-skeleton S¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi angkat: (1) Dua 0-sel di kutub ekuator {1, −1}; (2) Dua 1-sel membentuk lingkaran ekuator S¹; (3) Peta penempelan derajat 2 terangkat menjadi loop tertutup yang memutari ekuator tepat satu kali, sehingga menempelkan 2 cakram pada belahan utara dan selatan menghasilkan S².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah sel hasil pengangkatan ℝP² berlembar-2 adalah V = 2, E = 2, F = 2 sehingga χ = 2 − 2 + 2 = 2 (tepat bola S²). Jawaban: struktur CW kover ganda ℝP² adalah dekomposisi ekuator standar S². Latihan: Lakukan perhitungan serupa untuk kover universal ℂP² (mengapa tidak perlu mengangkat sel?).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang kompleks proyeksi ℂPⁿ atau Grassmannian umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi geometri pengangkatan 2-sel.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas 2-sel ℝP² terangkat mengelilingi seluruh ekuator dua kali.</p>

  </details>

  <details>
  <summary><h3>E. Ruang berkover untuk jumlah baji (wedge sum) dan produk ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempelajari bagaimana kover dibangun di atas gabungan baji X ∨ Y. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kover universal dari S¹ ∨ S² (Hatcher, 2002)</li>
    <li>Visualisasi berupa garis ℝ dengan satu bola S² menempel di setiap titik bilangan bulat ℤ</li>
    <li>Menghitung π₁ dan π₂ dari visualisasi kover universal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk B = S¹ ∨ S², ruang berkover universal E dibentuk dari garis ℝ dengan satu salinan bola S² ditempelkan pada setiap titik n ∈ ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis: (1) Verifikasi proyeksi p : E → S¹ ∨ S² yang melipat ℝ ke S¹ via e^{2πit} dan mengirim tiap S² identitas ke S² basis; (2) Setiap titik basis memiliki lingkungan terlipat rata; (3) Karena tiap S² terhubung sederhana dan ℝ kontraktibel, π₁(E) = {1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kover universal E dari S¹ ∨ S², bola S² yang ditempel di titik 0, 1, 2, … menunjukkan bahwa grup homotopi π₂(S¹ ∨ S²) isomorfik dengan jumlah langsung tak hingga ⨁_{n∈ℤ} ℤ (sebagai modul ℤ[ℤ]). Jawaban: kover universal mengungkap struktur π₂ secara visual. Latihan: Gambarkan kover universal dari ℝP² ∨ S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan formal homologi kover universal dan modul grup berada pada Buku 29–33.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu konstruksi visual paling terkenal dalam buku Hatcher.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kover universal dari S¹ ∨ S² hanya menempelkan satu bola S² saja pada titik 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi pada Analisis Kompleks dan Permukaan Riemann Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana konsep ruang berkover muncul alami pada peta eksponensial, fungsi akar, dan prinsip monodromi dalam analisis kompleks.</p>

  <details>
  <summary><h3>A. Prinsip monodromi untuk analitik kontinuasi sepanjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa analitik kontinuasi suatu elemen fungsi di domain terhubung sederhana menghasilkan fungsi tunggal global. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogy lintasan di domain Ω ⊂ ℂ dengan angkat pada kover universal Ω̃ (Massey, 1991)</li>
    <li>Homotopy Lifting menjamin hasil akhir sama pada lintasan homotopik</li>
    <li>Eksistensi cabang global pada domain terhubung sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan Ω ⊂ ℂ adalah domain terhubung jalan dan terhubung sederhana. Jika suatu elemen fungsi holomorfik f₀ dapat dilanjutkan secara analitik sepanjang setiap lintasan di Ω, maka kontinuasi tersebut mendefinisikan fungsi holomorfik tunggal f di seluruh Ω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bukti topologis: (1) Dua lintasan γ₁, γ₂ dari z₀ ke z₁ di Ω homotopik ujung tetap karena π₁(Ω) = {1}; (2) Peta kontinuasi analitik bekerja layaknya angkat lintasan pada ruang kover berkas kuman (germ sheaf); (3) Menurut Homotopy Lifting (Bab 3.C), kuman akhir di z₁ sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi logaritma log(z) dimulai dari kuman di z₀ = 1. Di domain terhubung sederhana Ω = ℂ \ (−∞, 0], semua lintasan dari 1 ke z = −1 + i homotopik sehingga cabang utama Log(z) tunggal dan holomorfik. Jawaban: π₁(Ω) = {1} menjamin ketunggalan cabang. Latihan: Mengapa kontinuasi analitik √z sepanjang lingkaran satuan menghasilkan nilai −√z setelah satu putaran?</p>

  <h4>Batas Cakupan</h4>
  <p>Detail teori sheaf kuman holomorfik dan permukaan Riemann umum di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas aplikasi logaritma dari Bab 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi holomorfik yang bisa dilanjutkan sepanjang setiap loop pasti bernilai tunggal (perlu π₁ trivial).</p>

  </details>

  <details>
  <summary><h3>B. Peta p_n(z) = zⁿ pada ℂ* sebagai kover berderajat n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis peta pangkat kompleks pada bidang berlubang ℂ* = ℂ \ {0} sebagai peta berkover tak bercabang. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi p_n : ℂ* → ℂ* adalah peta berkover berlembar-n (Hatcher, 2002)</li>
    <li>Serat {w : wⁿ = z₀} dan grup Deck ≅ ℤ/nℤ (rotasi oleh akar satuan)</li>
    <li>Mengapa titik z = 0 harus dibuang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta p_n : ℂ* → ℂ*, p_n(z) = zⁿ (n ≥ 1), bersifat surjektif dan homeomorfisme lokal di seluruh ℂ* karena turunannya nz^{n−1} ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti terlipat rata: Untuk z₀ = r e^{iθ₀} ∈ ℂ*, ambil irisan cakram terbuka U = ℂ* \ {t e^{i(θ₀+π)} : t ≥ 0}. Prapeta p_n⁻¹(U) terpecah menjadi n sektor sudut terbuka berlebar 2π/n yang masing-masing dipetakan homeomorfik ke U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 3 dan z₀ = 8, serat p₃⁻¹(8) adalah {2, 2e^{2πi/3}, 2e^{4πi/3}}. Transformasi deck φ_k(z) = e^{2πik/3} z (k = 0, 1, 2) memutar serat secara siklik, sehingga Deck(ℂ*/ℂ*) ≅ ℤ/3ℤ. Jawaban: p₃ adalah kover normal 3-lembar di atas ℂ*. Latihan: Hitung citra p₃*(π₁(ℂ*)) di dalam π₁(ℂ*) ≅ ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Kover bercabang z ↦ zⁿ pada seluruh ℂ berada di luar definisi peta berkover baku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan contoh p_n : S¹ → S¹ pada bidang kompleks.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan titik 0 dalam domain ℂ lalu mengklaim z ↦ zⁿ adalah peta berkover.</p>

  </details>

  <details>
  <summary><h3>C. Kondisi keberadaan cabang kontinu akar ke-n dan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Kriteria Pengangkatan untuk menentukan secara aljabar kapan suatu fungsi holomorfik tak pernah nol f : Ω → ℂ* memiliki akar ke-n atau logaritma. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar ke-n dari f ada ⇔ f_*(π₁(Ω)) ⊂ nℤ (Massey, 1991)</li>
    <li>Logaritma dari f ada ⇔ f_*(π₁(Ω)) = {0}</li>
    <li>Aplikasi langsung pada f(z) = z² − 1 di domain berlubang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain terhubung jalan Ω ⊂ ℂ dan peta kontinu tak pernah nol f : Ω → ℂ*, f memiliki akar ke-n kontinu g : Ω → ℂ* (gⁿ = f) tepat ketika bilangan lilitan f ∘ γ terhadap 0 habis dibagi n untuk setiap loop γ di Ω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: (1) Hitung generator π₁(Ω); (2) Evaluasi bilangan lilitan deg(f ∘ γ_i) = (1/2πi) ∮_{γ_i} f'(z)/f(z) dz; (3) Uji apakah n | deg(f ∘ γ_i) untuk semua i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Ω = ℂ \ {−1, 1}, tinjau f(z) = z² − 1 = (z − 1)(z + 1). Loop kecil mengelilingi 1 memiliki bilangan lilitan 1 (tidak habis dibagi 2), sehingga √(z² − 1) tidak ada pada Ω. Sebaliknya, pada Ω' = ℂ \ [−1, 1], loop yang mengelilingi seluruh segmen [−1, 1] memiliki bilangan lilitan 1 + 1 = 2 (habis dibagi 2), sehingga cabang kontinu √(z² − 1) eksis di Ω'. Jawaban: pemotongan segmen [−1, 1] membuat akar kuadrat menjadi bernilai tunggal. Latihan: Apakah √(z³ − 1) memiliki cabang kontinu pada ℂ \ {w : |w| ≤ 2}?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi permukaan Riemann kompak bagi fungsi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Kriteria Pengangkatan (Bab 5.B) yang paling sering muncul di analisis kompleks.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan cabang akar kuadrat gagal ada di semua domain yang tidak terhubung sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Kover universal bidang berlubang ganda ℂ \ {0, 1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan ruang berkover universal bidang berlubang dua titik dengan graf bunga B₂ dan grup bebas F₂. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deformasi retraksi ℂ \ {0, 1} ≃ S¹ ∨ S¹ (Hatcher, 2002)</li>
    <li>π₁(ℂ \ {0, 1}) ≅ F₂ non-abelian</li>
    <li>Gambaran kover universal homeomorfik dengan bidang ℝ²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena ℂ \ {0, 1} adalah manifold 2-dimensi terbuka dengan dua lubang, ia homotopi ekuivalen dengan B₂ = S¹ ∨ S¹ sehingga π₁(ℂ \ {0, 1}) ≅ F₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Bangun kover universal E dengan konstruksi kelas homotopi (Bab 7.C); (2) Karena ℂ \ {0, 1} adalah permukaan terbuka terhubung dengan χ = −1, E bersifat homeomorfik ke disk terbuka (atau ℝ²); (3) Grup Deck(E / (ℂ \ {0, 1})) ≅ F₂ bekerja sebagai isometri disk Poincaré.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta modular lambda λ : ℍ → ℂ \ {0, 1} adalah realisasi eksplisit kover universal ℂ \ {0, 1} dari setengah bidang atas ℍ, dengan grup transformasi deck Γ(2) ≅ F₂ di dalam PSL(2, ℤ). Jawaban: ℍ adalah kover universal dari ℂ \ {0, 1}. Latihan: Jelaskan mengapa tidak ada kover universal ℂ \ {0, 1} yang berupa ℂ (sebutkan hubungan dengan Teorema Picard).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail fungsi eliptik modular λ berada di luar cakupan topologi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh non-trivial kover universal non-abelian pada analisis kompleks.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kover universal dari ℂ \ {0, 1} hanya berupa pohon Cayley F₂ (sebenarnya berupa bidang 2D yang memuat pohon tersebut sebagai retraksi deformasi).</p>

  </details>

  <details>
  <summary><h3>E. Hubungan bilangan lilitan topologis dan indeks Cauchy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjembatani definisi bilangan lilitan melalui angkat ℝ → S¹ dengan integral kontur kompleks. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan deg(γ) = (1/2πi) ∮_γ dz/z (Massey, 1991)</li>
    <li>Bukti bahwa perubahan argumen Δ arg(γ) = 2π (γ̃(1) − γ̃(0))</li>
    <li>Konsistensi definisi topologis dan analitis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk loop mulus sepotong-sepotong γ : [0, 1] → ℂ*, angkat unik γ̃ di ℂ melalui exp(w) = z memenuhi γ(t) = exp(γ̃(t)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Derivasi: Hitung (1/2πi) ∫₀¹ γ'(t)/γ(t) dt = (1/2πi) ∫₀¹ γ̃'(t) dt = (γ̃(1) − γ̃(0))/(2πi) ∈ ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk loop γ(t) = 3 e^{4πit} pada [0, 1], angkatnya adalah γ̃(t) = ln 3 + 4πit sehingga (γ̃(1) − γ̃(0))/(2πi) = 4πi / (2πi) = 2. Jawaban: indeks Cauchy tepat menyamai bilangan lilitan topologis 2. Latihan: Hitung indeks Cauchy dari γ(t) = 2 e^{−6πit} melalui angkat logaritma.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kurva mulus sepotong-sepotong (definisi topologis Bab 3.D tetap berlaku untuk kurva kontinu sebarang).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori ruang berkover dengan analisis kompleks klasik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira integral kontur ∮ dz/z dapat berbeda dari bilangan lilitan topologis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Ruang Berkover dalam Fisika Matematika dan Simetri Diskrit</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah penerapan ringkas ruang berkover pada konsep geometris yang berkaitan dengan simetri diskrit, khususnya fase Berry/Aharonov–Bohm, pita Möbius, dan kristalografi kisi.</p>

  <details>
  <summary><h3>A. Kisi Bravais dan torus Brillouin sebagai ruang kuosien ℝⁿ / Λ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sel satuan kristal periodik sebagai domain fundamental kover universal ℝⁿ → Tⁿ. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Grup translasi kisi Λ ≅ ℤⁿ bekerja pada ℝⁿ (Lee, 2011)</li>
    <li>Kover universal ℝⁿ → ℝⁿ/Λ ≅ Tⁿ</li>
    <li>Fungsi Bloch sebagai fungsi pada ℝⁿ yang berubah fase di bawah tindakan Deck</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi Bravais Λ ⊂ ℝⁿ adalah subgrup diskrit berperingkat n yang bekerja melalui translasi (v, x) ↦ x + v (covering space action).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan dengan kover: (1) Proyeksi q : ℝⁿ → ℝⁿ/Λ ≅ Tⁿ adalah kover normal universal; (2) Deck(ℝⁿ/Tⁿ) = Λ ≅ ℤⁿ; (3) Vektor gelombang k menentukan karakter χ_k : Λ → S¹ sehingga fungsi Bloch memenuhi ψ_k(x + v) = χ_k(v) ψ_k(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kristal 1D periodik dengan konstanta kisi a = 2 Å, grup deck adalah 2ℤ yang bekerja pada ℝ, menghasilkan ruang basis lingkaran S¹ berkeliling 2 Å (dan zona Brillouin pertama [−π/2, π/2] Å⁻¹). Jawaban: periodisitas kristal memodelkan fungsi gelombang lewat karakter grup deck kover universal. Latihan: Tentukan zona Brillouin pertama untuk kisi persegi 2D berkonstanta a.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori pita energi elektronik dan persamaan Schrödinger berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi nyata dari Teorema Kuosien Bab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira domain fundamental (sel satuan) identik dengan ruang basis tanpa menempelkan batas berlawanan.</p>

  </details>

  <details>
  <summary><h3>B. Efek Aharonov–Bohm dan ruang konfigurasi berlubang ℝ² \ {0}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan bagaimana solenoid tak tembus menciptakan ruang konfigurasi tidak terhubung sederhana dengan π₁ ≅ ℤ. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang konfigurasi elektron B = ℝ² \ D² ≃ S¹ (Hatcher, 2002)</li>
    <li>Perbedaan fase antara dua jalur tidak homotopik</li>
    <li>Pengangkatan fungsi gelombang ke kover universal ℝ × (0, ∞)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solenoid ideal memaksa ruang konfigurasi elektron menjadi B = ℝ² \ {0} yang memiliki kover universal p : ℝ × (0, ∞) → ℝ² \ {0}, (θ, r) ↦ (r cos θ, r sin θ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis: (1) Dua jalur interferensi γ₁ (atas) dan γ₂ (bawah) di sekitar solenoid membentuk loop γ₁ * γ₂⁻¹ dengan bilangan lilitan 1 ≠ 0; (2) Kedua jalur terangkat menjadi dua titik ujung berbeda pada serat yang terpisah translasi θ ↦ θ + 2π; (3) Perbedaan fase kuantum bergantung pada fluks magnet Φ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena π₁(ℝ² \ {0}) ≅ ℤ, jalur yang memutari solenoid k kali mengalami pergeseran fase proporsional terhadap k · (qΦ/ℏ), walaupun medan magnet B = 0 di seluruh lintasan elektron. Jawaban: topologi ruang konfigurasi (kover universal) mendasari fase non-lokal. Latihan: Mengapa efek serupa hilang pada ruang konfigurasi ℝ³ \ {0} (medan monopole di luar cakupan)?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kuantum terperinci berada di luar fokus topologi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi intuitif dari Sifat Angkat Lintasan Bab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua lintasan di ℝ² \ {0} dengan titik awal dan akhir sama selalu memiliki angkat yang berakhir di titik sama.</p>

  </details>

  <details>
  <summary><h3>C. Pita Möbius sebagai kover dan bundel garis atas S¹</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan struktur pita Möbius M dari kover 2-lembar silinder C → M. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kover ganda orientabel silinder C = S¹ × (−1, 1) → pita Möbius M (Lee, 2011)</li>
    <li>Aksi involusi (z, t) ↦ (−z, −t) pada C</li>
    <li>Keterkaitan dengan subgrup indeks 2 dari π₁(M) ≅ ℤ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita Möbius terbuka M adalah kuosien dari silinder C = S¹ × (−1, 1) oleh involusi bebas τ(z, t) = (−z, −t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: (1) τ² = id dan τ tanpa titik tetap karena z ≠ −z untuk semua z ∈ S¹; (2) Karena grup {id, τ} ≅ ℤ/2ℤ berhingga dan C Hausdorff, C → M adalah kover normal ganda; (3) Ini merupakan kover ganda orientabel dari manifold non-orientabel M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis tengah lingkaran z ↦ (z, 0) pada C melipat dua kali menutupi lingkaran tengah pita Möbius M. Jika kita menelusuri batas pita Möbius, ia tetap satu lingkaran yang terangkat menjadi dua komponen batas terpisah pada C. Jawaban: silinder menutupi pita Möbius secara 2-lembar normal. Latihan: Verifikasi bahwa M tetap homotopi ekuivalen dengan S¹ sehingga π₁(M) ≅ ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi umum bundel garis real berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh konkret kover ganda orientabel (Bab 12.D) berdimensi 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pita Möbius merupakan kover 2-lembar dari silinder (arah proyeksi terbalik: silinder menutupi pita Möbius).</p>

  </details>

  <details>
  <summary><h3>D. Ruang konfigurasi dua partikel identik Conf₂(ℝ²) / S₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pertukaran dua partikel identik di bidang membentuk kover ganda dan membuka peluang statistik anyon. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang konfigurasi terurut Conf₂(ℝ²) = {(x₁, x₂) ∈ ℝ² × ℝ² : x₁ ≠ x₂} ≃ S¹ (Hatcher, 2002)</li>
    <li>Kuosien tak terurut UConf₂(ℝ²) = Conf₂(ℝ²) / S₂</li>
    <li>Kover ganda normal Conf₂(ℝ²) → UConf₂(ℝ²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua partikel tak terbedakan di bidang ℝ², grup simetri S₂ bekerja bebas dengan menukar (x₁, x₂) ↦ (x₂, x₁).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan π₁: (1) Peta (x₁, x₂) ↦ (x₁ − x₂)/||x₁ − x₂|| menunjukkan Conf₂(ℝ²) ≃ S¹; (2) Aksi S₂ bersesuaian dengan antipoda v ↦ −v pada S¹ sehingga UConf₂(ℝ²) ≃ ℝP¹ ≅ S¹; (3) Di ℝ³, Conf₂(ℝ³) ≃ S² sehingga UConf₂(ℝ³) ≃ ℝP² dengan π₁ = ℤ/2ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dimensi 2 (bidang), pertukaran dua partikel dua kali menghasilkan loop non-trivial di π₁(UConf₂(ℝ²)) ≅ ℤ (memungkinkan fase sembarang / anyon). Pada dimensi 3, pertukaran dua kali trivial di π₁(UConf₂(ℝ³)) ≅ ℤ/2ℤ (hanya boson ±1 dan fermion). Jawaban: perbedaan topologi kover ganda di ℝ² vs ℝ³ membedakan statistik anyon dan boson/fermion. Latihan: Sebutkan kover universal dari UConf₂(ℝ²) dan UConf₂(ℝ³).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori grup kepang (braid group B_n) untuk n ≥ 3 partikel hanya disinggung singkat pada subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan indah antara ruang berkover dan fisika partikel modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka aksi pertukaran dua partikel pada ℝ² dan ℝ³ menghasilkan grup pokok yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Grup kepang B_n sebagai grup pokok ruang konfigurasi tak terurut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan gambaran singkat kover berderajat n! antara ruang konfigurasi terurut dan tak terurut untuk n partikel di bidang. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta berkover normal Conf_n(ℝ²) → UConf_n(ℝ²) berderajat n! (Massey, 1991)</li>
    <li>Grup deck S_n dan barisan eksak pendek 1 → PB_n → B_n → S_n → 1</li>
    <li>Makna topologis grup kepang murni PB_n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 2 titik berbeda di ℝ², aksi bebas grup simetris S_n pada Conf_n(ℝ²) menghasilkan kover normal berderajat n! dengan basis UConf_n(ℝ²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan aljabar: Grup pokok basis disebut grup kepang B_n = π₁(UConf_n(ℝ²)), subgrup citra disebut grup kepang murni PB_n = π₁(Conf_n(ℝ²)), dan grup transformasi deck memberikan kuosien B_n / PB_n ≅ S_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 3, derajat kover adalah 3! = 6, sehingga indeks [B₃ : PB₃] = 6. Sebuah kepang berada di PB₃ tepat ketika setiap tali kembali ke posisi awalnya sendiri. Jawaban: PB₃ adalah subgrup normal berindeks 6 di dalam B₃. Latihan: Periksa konsistensi rumus ini untuk n = 2 (B₂ ≅ ℤ, PB₂ ≅ 2ℤ, B₂/PB₂ ≅ ℤ/2ℤ).</p>

  <h4>Batas Cakupan</h4>
  <p>Presentasi Artin penuh untuk grup kepang B_n tidak dibahas rinci di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan contoh kover normal berderajat n!.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira B_n dan S_n isomorfik (padahal S_n hanya kuosien berhingga dari grup tak hingga B_n).</p>

  </details>

  <details>
  <summary><h3>F. Batas aplikasi: ruang orbit dengan titik tetap (orbifold)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan kuosien oleh simetri diskrit gagal menjadi ruang berkover karena adanya titik tetap. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh rotasi C_n pada ℝ² yang mengunci titik asal (0, 0) (Lee, 2011)</li>
    <li>Kegagalan lingkungan terlipat rata di titik singular kerucut</li>
    <li>Penegasan batas cakupan ke Buku 38</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika aksi grup diskrit G pada ruang E memiliki titik tetap (stabilizer non-trivial G_x ≠ {1}), maka proyeksi kuosien E → E/G gagal menjadi peta berkover di titik orbit [x].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diagnosis: (1) Cari titik x dengan g · x = x untuk suatu g ≠ 1; (2) Di sekitar [x] ∈ E/G, setiap lingkungan terbuka hanya memiliki komponen tunggal yang terlipat masuk (ramified); (3) Bila titik tetap dibuang, E \ Sing → (E \ Sing)/G kembali menjadi peta berkover.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rotasi 180° (z ↦ −z) pada bidang kompleks ℂ memiliki titik tetap tunggal z = 0. Kuosien ℂ / (ℤ/2ℤ) bukan kover di titik 0, tetapi setelah membuang 0 kita kembali memperoleh kover ganda ℂ* → ℂ* (z ↦ z²). Jawaban: kegagalan sifat bebas selalu merusak struktur kover di titik tetap. Latihan: Identifikasi titik tetap aksi grup refleksi {id, r} dengan r(x, y) = (x, −y) pada ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Teori orbifold penuh dan aksi grup umum menjadi ranah Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas Buku 26 terhadap Buku 38.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan Teorema Kuosien Bab 10.B pada aksi grup yang memiliki titik tetap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Diagnostik, Contoh Tandingan, dan Kesalahan Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan seluruh contoh tandingan penting dan kesalahan pembuktian paling sering muncul dalam teori ruang berkover agar pembaca mampu menguji setiap hipotesis secara kritis.</p>

  <details>
  <summary><h3>A. Tabel diagnostik hipotesis utama teori ruang berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan lima teorema inti buku beserta syarat topologis wajibnya dan contoh kegagalan bila syarat dihapus. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unique Lifting (Bab 3.A) → butuh Y terhubung</li>
    <li>Lifting Criterion (Bab 5.B) → butuh Y terhubung jalan &amp; lokal terhubung jalan</li>
    <li>Universal Cover (Bab 7.C) → butuh semilokal terhubung sederhana (Hatcher, 2002)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa lima syarat: (1) Surjektif &amp; terlipat rata; (2) Keterhubungan domain Y; (3) Keterhubungan jalan lokal Y; (4) Semilokal terhubung sederhana X; (5) Covering space action (bukan sekadar aksi bebas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: Sebelum menerapkan teorema mana pun dari Bab 3–10, verifikasi kelima syarat di atas secara eksplisit satu per satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika membuktikan π₁(E) ↪ π₁(B), kita tidak butuh B semilokal terhubung sederhana (cukup sifat angkat homotopi dari peta berkover). Namun untuk membangun kover universal X̃, syarat semilokal wajib dipenuhi (gagal di anting Hawaii, Bab 7.E). Jawaban: mengenali hipotesis minimal mencegah pembuktian cacat. Latihan: Sebutkan syarat mana yang gagal pada aksi rotasi irasional ℤ di S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan teorema baru; fokus pada sintesis hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh kehati-hatian metodologis dari Bab 1–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan semua teorema dengan asumsi diam-diam bahwa ruang bersifat manifold.</p>

  </details>

  <details>
  <summary><h3>B. Aksi bebas yang gagal menjadi aksi ruang berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan contoh klasik grup tak hingga yang bertindak bebas namun tidak membentuk peta berkover pada kuosiennya. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi translasi irasional ℤ pada S¹: n · z = e^{2πinα} z dengan α irasional (Lee, 2011)</li>
    <li>Setiap orbit rapat di S¹ sehingga tak ada lingkungan U yang saling lepas</li>
    <li>Kuosien S¹ / ℤ ber-topologi indiscrete (bukan Hausdorff)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk α ∈ ℝ \ ℚ, aksi ℤ pada S¹ diberikan oleh n · z = e^{2πinα} z. Aksi ini bebas karena e^{2πinα} = 1 ⇒ nα ∈ ℤ ⇒ n = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti gagal covering space action: (1) Orbit setiap titik rapat di S¹ (teorema Kronecker); (2) Maka untuk setiap lingkungan terbuka tak kosong U ⊂ S¹, selalu ada n ≠ 0 sehingga (n · U) ∩ U ≠ ∅; (3) Oleh karena itu S¹ → S¹/ℤ bukan peta berkover.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil α = √2 dan busur terbuka kecil U sepanjang 0,01 di sekitar 1 ∈ S¹. Karena kelipatan {n√2} rapat mod 1, ada bilangan bulat n sehingga e^{2πin√2} ∈ U, memaksa (n · U) ∩ U ≠ ∅. Jawaban: aksi bebas oleh grup tak hingga belum tentu covering space action. Latihan: Mengapa setiap aksi bebas oleh grup berhingga pada ruang Hausdorff selalu covering space action?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi aksi ergodik atau foliations Kronecker pada torus.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh tandingan paling tajam untuk Bab 9.F dan Bab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'aksi bebas' dengan 'covering space action' untuk grup tak hingga.</p>

  </details>

  <details>
  <summary><h3>C. Kover tak terhubung dan jebakan perhitungan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kesalahan umum ketika menerapkan rumus indeks dan keunikan pada ruang berkover E yang tidak terhubung jalan. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>E = ℝ ⊔ ℝ → S¹ memiliki derajat tak hingga namun bukan kover universal (Munkres, 2000)</li>
    <li>E = S¹ ⊔ S¹ → S¹ dengan p(z) = z (identitas pada dua salinan) memiliki derajat 2 tetapi p_*π₁(E₀) = ℤ (indeks 1)</li>
    <li>Penyesuaian wajib dengan kategori G-set (Bab 14.B)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus indeks [π₁(B) : p_*π₁(E)] = |p⁻¹(b₀)| hanya sah apabila E terhubung jalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diagnosis: (1) Pecah E menjadi komponen-komponen jalan E = ⊔ E_α; (2) Terapkan rumus indeks pada masing-masing pembatasan p|_{E_α} → B secara terpisah; (3) Jumlahkan derajat seluruh komponen: |p⁻¹(b₀)| = ∑_α [π₁(B) : p_*π₁(E_α)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada E = S¹ ⊔ S¹ → S¹ di mana komponen pertama memetakan z ↦ z² (indeks 2) dan komponen kedua memetakan z ↦ z³ (indeks 3), total lembaran serat adalah 2 + 3 = 5, bukan indeks satu komponen saja. Jawaban: indeks subgrup hanya menghitung lembaran komponen jalan yang memuat titik dasar e₀. Latihan: Tentukan jumlah lembaran total untuk E = S¹ ⊔ S¹ dengan p(z) = z di kedua komponen.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau ruang basis B yang terhubung jalan lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa ekuivalensi G-set (Bab 14.B) lebih umum daripada korespondensi subgrup tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung derajat kover tak terhubung dari satu subgrup citra p_*(π₁(E, e₀)).</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan membedakan ruang berkover dan homeomorfisme lokal tak lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau beberapa variasi peta non-berkover yang sangat menyerupai peta berkover. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p : (0, 2) → S¹ (Bab 1.D) dan p : ℂ → ℂ, z ↦ z² (titik cabang 0) (Massey, 1991)</li>
    <li>Proyeksi ℝ² \ {(0, 0)} → T² (lubang yang merusak lipatan)</li>
    <li>Daftar cek cepat: periksa selalu titik ekstrem/batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu homeomorfisme lokal surjektif p : E → B gagal menjadi peta berkover bila ada minimal satu lintasan γ : [0, 1] → B yang gagal diangkat penuh (bocor keluar dari E).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji gagal: (1) Cari titik lubang atau batas yang dihapus dari E; (2) Buat lintasan γ di B yang melintasi bayangan titik hilang tersebut; (3) Verifikasi angkat terpotong sebelum t = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p : ℝ² \ {(0, 0)} → T², p(x, y) = (e^{2πix}, e^{2πiy}), pilih lintasan γ(t) = (e^{2πi(t − 1/2)}, 1) di T² dan titik awal e₀ = (−1/2, 0). Angkat unik γ̃(t) = (t − 1/2, 0) berhenti tepat di titik hilang (0, 0) pada t = 1/2. Jawaban: p gagal memiliki sifat angkat lintasan sehingga bukan peta berkover. Latihan: Uji apakah pembatasan p : ℝ \ {0} → S¹ merupakan peta berkover.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kelengkapan metrik ruang berkover Riemannian.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat angkat lintasan (Bab 3.B) sebagai alat uji penolak.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membuang satu titik dari ruang berkover E hanya memengaruhi satu serat saja.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan klasik pada subgrup konjugat dan normalizer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kekeliruan aljabar saat menghitung Deck(E/B) dan jumlah kover bebas pada grup non-abelian. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengira H₁ ≅ H₂ (isomorfik sebagai grup abstrak) berarti kover X_{H₁} ≅ X_{H₂} (Hatcher, 2002)</li>
    <li>Mengira |Deck(E/B)| = [G : H] untuk semua kover</li>
    <li>Mengira konjugasi subgrup tidak berpengaruh pada jumlah kelas kover bebas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isomorfisme abstrak antara subgrup H₁ dan H₂ sama sekali tidak menjamin isomorfisme ruang berkover X_{H₁} dan X_{H₂}; syarat yang sah adalah konjugasi di dalam G = π₁(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda: (1) Pada G = ℤ², H₁ = 2ℤ × ℤ dan H₂ = ℤ × 2ℤ keduanya abstrak ≅ ℤ² dan berindeks 2 namun tidak sama (di grup abelian, tidak konjugat) sehingga menghasilkan dua kover torus bertitik dasar berbeda (meski keduanya homeomorfik sebagai ruang abstrak, keduanya tidak isomorfik sebagai kover di atas T²!); (2) Selalu periksa N_G(H)/H untuk menghitung Deck(E/B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T² dengan π₁ = ℤ², kover p(z, w) = (z², w) (H₁ = 2ℤ × ℤ) dan q(z, w) = (z, w²) (H₂ = ℤ × 2ℤ) memiliki ruang total sama (T²) namun tidak isomorfik sebagai kover atas T² karena loop (1, 0) terangkat terbuka pada p dan tertutup pada q. Jawaban: isomorfisme kover wajib mempertahankan proyeksi ke basis. Latihan: Cari dua subgrup indeks 3 di F₂ yang sama-sama ≅ F₄ namun tidak konjugat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi automorfisme luar Out(G) pada ruang basis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh daftar jebakan umum sebelum masuk ke evaluasi sintesis Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti syarat konjugasi subgrup dengan isomorfisme grup abstrak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis, Peta Konsep, dan Masalah Evaluasi Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh alur kerja teori ruang berkover dalam satu peta keputusan strategis, menghubungkannya dengan buku-buku tetangga di rumpun 06, serta menutup dengan masalah evaluasi lintas bab.</p>

  <details>
  <summary><h3>A. Peta keputusan menyeluruh: menganalisis ruang berkover dari nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan diagram alir langkah demi langkah untuk membuktikan sifat, menghitung Deck, dan mengklasifikasikan kover dari ruang X. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Verifikasi sifat lokal X (terhubung jalan, lokal terhubung jalan, semilokal terhubung sederhana)</li>
    <li>Langkah 2: Hitung π₁(X, x₀) dan pilih/daftar subgrup H ≤ π₁(X, x₀)</li>
    <li>Langkah 3: Tentukan derajat [G : H], kenormalan H ◁ G, dan Deck ≅ N_G(H)/H (Hatcher, 2002)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja kanonik: (1) Verifikasi definisi evenly covered atau kriteria kekompakan/kuosien; (2) Uji keterangkatan peta via Lifting Criterion; (3) Klasifikasikan kover lewat kelas konjugasi subgrup π₁(X); (4) Identifikasi grup simetri melalui normalizer N(H)/H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan ini pada setiap soal baru di cabang Topologi untuk menghindari loncatan logika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menganalisis botol Klein K, mulai dari kover universal ℝ² → K (kuosien G = ⟨a, b | ab = b⁻¹a⟩), periksa subgrup indeks 2 (ada 3 subgrup normal), dan simpulkan kover 2-lembar terhubung atas K terdiri dari 1 torus T² dan 2 botol Klein K (salah satunya via ⟨a, b²⟩). Jawaban: satu alur kerja menghasilkan klasifikasi penuh kover indeks 2 atas K. Latihan: Terapkan alur yang sama untuk menghitung seluruh kover terhubung atas ℝP² × S¹ berderajat ≤ 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ruang berkover di luar asumsi terhubung jalan lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis strategis seluruh Bab 1–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencari Deck(E/B) tanpa memeriksa apakah E terhubung jalan dan H normal.</p>

  </details>

  <details>
  <summary><h3>B. Rangkuman korespondensi aljabar–geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh kamus translasi antara konsep topologi ruang berkover dan konsep teori grup dalam satu referensi cepat. (Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kover universal ↔ {1}; Kover trivial ↔ G (Lee, 2011)</li>
    <li>Kover normal ↔ H ◁ G; Grup Deck ↔ N_G(H)/H</li>
    <li>Pullback ↔ H₁ ∩ H₂; Penutupan normal ↔ core_G(H)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sifat geometris utama pada Cov(X) memiliki padanan aljabar eksak pada subgrup dari G = π₁(X, x₀) atau pada kategori G-Set.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel pemeriksaan cepat: (1) Derajat = [G : H]; (2) Jumlah komponen pullback mengikuti orbit ganda H₁ \ G / H₂; (3) Kover bebas isomorfik ⇔ H₁ dan H₂ konjugat di G; (4) Peta kover ada ⇔ inklusi subgrup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila G = D₃ ≅ S₃ dan kover memiliki derajat 3, maka H pasti salah satu subgrup orde 2 (⟨(12)⟩, ⟨(13)⟩, ⟨(23)⟩). Karena ketiganya konjugat, hanya ada 1 kelas kover bebas berderajat 3; karena tidak normal, Deck trivial; dan core_G(H) = {1} memberi penutupan normal berderajat 6. Jawaban: seluruh sifat geometri terbaca langsung dari tabel aljabar S₃. Latihan: Lakukan pembacaan yang sama untuk G = Q₈ (grup kuaternion orde 8) dan H = ⟨−1⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk ruang tak terhubung, gunakan bahasa grupoid pokok Π₁(X) dari Bab 14.C.</p>

  <h4>Keterkaitan</h4>
  <p>Pegangan ringkas untuk meninjau ulang seluruh isi buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan koset kiri dan koset kanan saat menghitung stabilizer titik serat berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Keterkaitan rumpun 06 dan transisi ke cabang Homologi &amp; Manifold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas cakupan Buku 26 dan posisinya sebagai jembatan menuju Buku 24, 25, 29, dan 38. (Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prasyarat dari Buku 24/25 (definisi homotopi dan π₁ dasar)</li>
    <li>Jembatan ke Buku 29–33 (homologi permukaan &amp; CW)</li>
    <li>Batas tegas ke Buku 38 (aksi grup umum dan grup Lie) (Massey, 1991)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumpun 06 menempatkan Buku 26 sebagai sintesis akhir antara homotopi dasar, grup pokok, dan konstruksi ruang berkover.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan baca lanjutan: (1) Lanjutkan ke Buku 24 untuk bukti πₙ(E) ≅ πₙ(B) (n ≥ 2) dan bundel serat umum; (2) Lanjutkan ke Buku 29 untuk klasifikasi permukaan dan homologi; (3) Lanjutkan ke Buku 38 untuk aksi grup topologis dengan titik tetap dan grup Lie.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Bab 12.D kita telah melihat kover ganda orientabel S² → ℝP² dan T² → K; pada Buku 29–33 konstruksi orientasi lokal ini diformalkan secara penuh melalui grup homologi lokal Hₙ(M, M \ {x}). Jawaban: ruang berkover menjadi fondasi alami bagi orientasi manifold dan homologi. Latihan: Identifikasi tiga subbab di Buku 26 yang paling langsung dipakai sebagai alat di Buku 38.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan definisi homologi singular atau aksi grup Lie umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kesinambungan rumpun 06. Homotopi, Grup Pokok, dan Ruang Berkover.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang materi teori homotopi tinggi yang merupakan domain Buku 24.</p>

  </details>

  <details>
  <summary><h3>D. Strategi membaca dan menyelesaikan bukti konstruksi ruang berkover</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan panduan praktis agar pembaca terbiasa membangun diagram komutatif dan memakai ketunggalan angkat. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu gambar diagram segitiga komutatif p ∘ f̃ = f (Willard, 1970)</li>
    <li>Tandai titik dasar (y₀, e₀, b₀) secara tegas sebelum memakai π₁</li>
    <li>Uji jawaban dengan contoh sederhana ℝ → S¹ dan S² → ℝP²</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga aturan emas pengerjaan bukti: (1) Tulis diagram komutatif; (2) Periksa hipotesis keterhubungan lokal dan titik dasar; (3) Pakai Lemma Unique Lifting (Bab 3.A) untuk membuktikan identitas dan asosiatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika menemui soal baru, coba selalu kasus uji S¹ → S¹ (abelian) dan B₂ = S¹ ∨ S¹ (non-abelian) untuk memverifikasi dugaan awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan dua morfisme kover φ₁, φ₂ : E → E identik, cukup buktikan keduanya sepakat di satu titik e₀ ∈ E (selama E terhubung jalan). Jawaban: sifat ketunggalan angkat adalah alat penyederhana bukti paling kuat dalam buku ini. Latihan: Gunakan aturan ini untuk membuktikan bahwa setiap automorfisme kover berlembar-2 terhubung memiliki orde paling tinggi 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bersifat panduan metodologis belajar, bukan teorema formal tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca menyelesaikan soal evaluasi di Bab 19.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan kesamaan dua peta angkat titik demi titik padahal cukup di satu titik dasar.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi terpadu dan paket masalah sintesis lintas bab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan paket soal puncak yang memadukan pengangkatan, klasifikasi Galois, tindakan deck, dan konstruksi CW. (Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: Verifikasi peta berkover &amp; aksi ruang berkover (Bab 1–2, 9–10)</li>
    <li>Bagian 2: Angkat peta &amp; kriteria lifting (Bab 3–5, 16)</li>
    <li>Bagian 3: Klasifikasi subgrup, kover graf, dan permukaan (Bab 6–8, 11–12, 15) (Hatcher, 2002)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soal evaluasi terbagi dalam tiga tingkat kesulitan: (1) Verifikasi dan perhitungan derajat; (2) Klasifikasi kover berlembar kecil dan grup Deck; (3) Pembuktian sifat umum dan contoh tandingan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rubrik mandiri: Pastikan setiap jawaban memuat pemeriksaan eksplisit syarat keterhubungan, perhitungan indeks [G : H] yang benar, pemisahan jelas antara subgrup sama vs konjugat, dan verifikasi normalizer untuk Deck.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal puncak: Tentukan seluruh kelas isomorfisme (tanpa titik dasar) kover terhubung berlembar-2 atas ruang B = ℝP² × S¹, lengkap dengan grup pokok dan grup transformasi deck masing-masing. Jawaban: karena π₁(B) = (ℤ/2ℤ) × ℤ abelian, setiap subgrup indeks 2 otomatis normal dan merupakan kernel homomorfisme surjektif φ : (ℤ/2ℤ) × ℤ → ℤ/2ℤ. Ada tepat 3 peta surjektif: (1) (1,0)↦1, (0,1)↦0 → kover S² × S¹; (2) (1,0)↦0, (0,1)↦1 → kover ℝP² × S¹; (3) (1,0)↦1, (0,1)↦1 → kuosien (S² × S¹)/⟨(−x, −z)⟩ (kover berlembar-2 terhubung dengan Deck ≅ ℤ/2ℤ dan π₁ ≅ ℤ). Seluruh ketiganya normal dengan Deck ≅ ℤ/2ℤ. Latihan: Tentukan berapa banyak kelas isomorfisme kover berlembar-2 atas ℝP² × ℝP².</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci ringkas memandu verifikasi tanpa mengubah blueprint menjadi buku solusi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup resmi seluruh Blueprint Buku 26.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor (1, 0) ↦ 1, (0, 1) ↦ 1 yang menghasilkan kover ketiga tak terduga pada produk ruang.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Hatcher, A. (2002). <em>Algebraic Topology</em>. Cambridge University Press. ISBN 978-0-521-79540-1.</li>
  <li>Lee, J. M. (2011). <em>Introduction to Topological Manifolds</em> (2nd ed.). Springer-Verlag. ISBN 978-1-4419-7939-1.</li>
  <li>Massey, W. S. (1991). <em>A Basic Course in Algebraic Topology</em>. Springer-Verlag. ISBN 978-0-387-97430-9.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall. ISBN 978-0-13-181629-9.</li>
  <li>Willard, S. (1970). <em>General Topology</em>. Addison-Wesley. (Cetak ulang Dover Publications, 2004, ISBN 978-0-486-43479-6.)</li>
</ul>
