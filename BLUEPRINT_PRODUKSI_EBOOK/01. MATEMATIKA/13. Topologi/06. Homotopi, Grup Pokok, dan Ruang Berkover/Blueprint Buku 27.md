<h1>Teorema Seifert-van Kampen dan Presentasi Grup</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> perhitungan grup pokok lewat teorema Seifert–van Kampen, produk bebas, produk bebas beramalgamasi, dan presentasi grup tersambung; materi teori grup abstrak menjadi milik cabang Aljabar Buku 12–16, teori ruang berkover menjadi milik Buku 26, teori homologi singular menjadi milik Buku 31–33, dan penerapan lanjut hasil hitungannya menjadi milik Buku 28.</p>

<details>
<summary><h2>Bab 1: Motivasi Dekomposisi Ruang dan Strategi Penggabungan Gelung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka buku dengan menjelaskan mengapa perhitungan langsung grup pokok ruang kompleks sering sulit dilakukan dan bagaimana pemecahan ruang menjadi irisan terbuka sederhana menjembatani geometri lokal ke struktur aljabar global.</p>

  <details>
  <summary><h3>A. Keterbatasan perhitungan langsung pada ruang majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan metode ruang berkover langsung pada ruang berlubang majemuk serta merumuskan alasan penggunaan dekomposisi terbuka. (Munkres, 2000; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Hambatan mencari ruang berkover universal secara langsung; gagasan memotong ruang X = U ∪ V; peran gelung di irisan U ∩ V; prasyarat grup pokok dasar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X ruang topologi berpangkalan di x₀; U, V ⊆ X terbuka dengan x₀ ∈ U ∩ V; π₁(X, x₀) grup pokok; i_U: U ↪ X dan i_V: V ↪ X inklusi kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis awal: (1) periksa apakah X memiliki kover universal sederhana seperti ℝ → S¹ atau S² → ℝP²; (2) jika π₁(X) diduga tak-abelian atau tak-berhingga bercabang (misalnya baji dua lingkaran S¹ ∨ S¹), pecah X = U ∪ V agar U, V, dan U ∩ V memiliki grup pokok yang mudah dihitung; (3) catat homomorfisme terinduksi (i_U)_*: π₁(U, x₀) → π₁(X, x₀) dan (i_V)_*: π₁(V, x₀) → π₁(X, x₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada angka delapan X = S¹ ∨ S¹ dengan titik baji x₀, kover universalnya adalah pohon tak-berhingga bertingkat 4 yang sulit dibangun tanpa terlebih dahulu mengetahui bahwa π₁(S¹ ∨ S¹) adalah grup bebas berpangkat 2. Sebaliknya, memilih U = S¹_a ∪ busur terbuka kecil dari S¹_b dan V = S¹_b ∪ busur terbuka kecil dari S¹_a memberikan U ≃ S¹, V ≃ S¹, dan U ∩ V yang dapat dikerutkan ke x₀. Latihan: Tunjukkan bahwa untuk S² dengan x₀ ∈ S², memilih U = S² \ {N} dan V = S² \ {S} menghasilkan U ≅ ℝ², V ≅ ℝ², dan U ∩ V ≅ S¹ × ℝ; prediksikan π₁(S²) sebelum pembuktian formal.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas motivasi dan strategi dekomposisi; pernyataan formal teorema Seifert–van Kampen dibahas di Bab 7, sedangkan konstruksi kover pohon dibahas di Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: definisi grup pokok dan homotopi dari Buku 24–25. Menyiapkan kerangka kerja untuk Subbab 1.B dan seluruh konstruksi aljabar di Bab 2–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menerapkan pemotongan tertutup X = A ∪ B tanpa memperluasnya menjadi lingkungan terbuka yang tepat sebelum memeriksa deformasi-retraksi.</p>

  </details>

  <details>
  <summary><h3>B. Homomorfisme terinduksi dari inklusi subruang terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun peta aljabar yang menghubungkan grup pokok potongan U, V, dan irisan U ∩ V melalui fungsi inklusi. (Munkres, 2000; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Inklusi kontinu j_U: U ∩ V ↪ U, j_V: U ∩ V ↪ V, i_U: U ↪ X, i_V: V ↪ X; komutativitas diagram inklusi; sifat fungtorial π₁.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram inklusi memenuhi i_U ∘ j_U = i_V ∘ j_V: U ∩ V ↪ X; peta terinduksi φ₁ = (j_U)_*, φ₂ = (j_V)_*, ψ₁ = (i_U)_*, ψ₂ = (i_V)_* dengan ψ₁ ∘ φ₁ = ψ₂ ∘ φ₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyusun diagram komutatif: (1) tetapkan titik pangkal x₀ ∈ U ∩ V; (2) tuliskan kelas pembangkit [γ] pada π₁(U ∩ V, x₀); (3) hitung citra φ₁([γ]) = [j_U ∘ γ] di π₁(U, x₀) dan φ₂([γ]) = [j_V ∘ γ] di π₁(V, x₀); (4) verifikasi bahwa kedua gelung tersebut menjadi homotopis di X melalui ψ₁ ∘ φ₁ = ψ₂ ∘ φ₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada S² = U ∪ V dengan U = S² \ {N}, V = S² \ {S}, maka U ∩ V = S² \ {N, S} memiliki pembangkit khatulistiwa [γ] dengan π₁(U ∩ V, x₀) ≅ ℤ. Karena U dan V dapat dikerutkan, π₁(U, x₀) = {e} dan π₁(V, x₀) = {e}, sehingga φ₁([γ]) = e dan φ₂([γ]) = e. Latihan: Untuk torus T² yang dipotong menjadi U = T² \ {p} dan V = cakram terbuka sekitar p, identifikasi π₁(U ∩ V) ≅ ℤ dan tentukan citra pembangkitnya [aba⁻¹b⁻¹] di π₁(U) ≅ F₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa diagram tersebut bersifat pushout; sifat universal pushout aljabar ditangani di Bab 3 dan pembuktian topologis di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.A dan fungtorialitas π₁ (Buku 25). Terkait langsung dengan diagram pushout pada Bab 3.B dan Bab 7.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kesamaan titik pangkal x₀ saat membandingkan citra [γ] di π₁(U, x₀) dan π₁(V, x₀).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa gelung gabungan harus dikunci oleh sifat komutativitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara geometris bagaimana satu gelung di irisan U ∩ V memaksa identifikasi elemen tertentu antara π₁(U) dan π₁(V). (Munkres, 2000; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Relasi identifikasi dari irisan; contoh gelung yang terputus menjadi dua kata; perbandingan torus T² dan bola S²; intuisi relasi pembatas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap ω ∈ π₁(U ∩ V, x₀), elemen ψ₁(φ₁(ω)) dan ψ₂(φ₂(ω)) wajib sama di π₁(X, x₀), atau setara φ₁(ω)φ₂(ω)⁻¹ = e dalam kuosien penggabungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi relasi geometris: (1) pilih gelung pembangkit ω di U ∩ V; (2) nyatakan ω sebagai kata dalam pembangkit π₁(U); (3) nyatakan ω sebagai kata dalam pembangkit π₁(V); (4) samakan kedua kata tersebut sebagai relasi baru ketika membentuk π₁(X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada silinder S¹ × (−1, 1) yang dibentuk dari dua potongan melingkar U dan V yang beririsan di dua pita vertikal terputus, gelung yang melintasi kedua pita menghasilkan satu putaran penuh yang tidak terlihat jika hanya melihat masing-masing pita secara terpisah. Pada contoh terhubung, yaitu torus T² = (T² \ {p}) ∪ D², gelung batas ∂D² menjadi trivial di D², sedangkan di T² \ {p} ia berbunyi aba⁻¹b⁻¹, memaksa relasi ab = ba. Latihan: Jika S² dibangun dari dua cakram tertutup yang diperluas menjadi setengah-bola terbuka, jelaskan mengapa relasi dari khatulistiwa menghasilkan grup trivial.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memberi intuisi geometris untuk kasus satu atau dua gelung pembangkit; formulasi subgrup normal yang dibangkitkan oleh relasi dikaji formal pada Bab 3 dan Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.B. Menyiapkan motivasi untuk produk bebas beramalgamasi di Bab 3 dan penempelan sel-2 di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa setiap gelung baru di X selalu sekadar hasil penjumlahan komutatif gelung di U dan di V.</p>

  </details>

  <details>
  <summary><h3>D. Subdivisi Lebesgue pada selang [0, 1] untuk gelung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan lema bilangan Lebesgue untuk memecah sembarang gelung γ: [0, 1] → X menjadi rangkaian lintasan pendek yang masing-masing termuat seluruhnya di U atau di V. (Munkres, 2000; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Kover terbuka {[0,1] ∩ γ⁻¹(U), [0,1] ∩ γ⁻¹(V)}; bilangan Lebesgue δ &gt; 0; partisi 0 = t₀ &lt; t₁ &lt; ... &lt; t_m = 1; faktorisasi lintasan γ = γ₁ ∗ γ₂ ∗ ... ∗ γ_m.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kover terbuka 𝒰 = {γ⁻¹(U), γ⁻¹(V)} dari ruang metrik kompak [0, 1], terdapat δ &gt; 0 sehingga setiap subselang [t_{k−1}, t_k] berpanjang t_k − t_{k−1} &lt; δ termuat seluruhnya dalam γ⁻¹(U) atau γ⁻¹(V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemecahan gelung: (1) tarik balik kover {U, V} ke [0, 1] melalui γ kontinu; (2) manfaatkan kekompakan [0, 1] untuk memperoleh bilangan Lebesgue δ &gt; 0; (3) pilih bilangan bulat m &gt; 1/δ dan bentuk partisi seragam t_k = k/m; (4) gabungkan subselang berurutan yang sama-sama masuk ke U (atau V) agar diperoleh pergantian minimal antara U dan V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan γ: [0, 1] → S¹ diberikan oleh γ(t) = e^{2πit}, dengan U = S¹ \ {−1} dan V = S¹ \ {1}. Himpunan tarik balik adalah γ⁻¹(U) = [0, 1/2) ∪ (1/2, 1] dan γ⁻¹(V) = (0, 1). Jarak antara {0, 1} dan {1/2} memberi δ = 1/4 yang valid (setiap selang berpanjang &lt; 1/4 pasti seluruhnya di γ⁻¹(U) atau γ⁻¹(V)). Dengan m = 5, titik partisi t = 0, 1/5, 2/5, 3/5, 4/5, 1 memberi: [0, 2/5] ⊂ γ⁻¹(U), [2/5, 3/5] ⊂ γ⁻¹(V), [3/5, 1] ⊂ γ⁻¹(U). Latihan: Untuk γ(t) = e^{4πit} pada kover yang sama, tentukan nilai m terkecil sehingga partisi seragam memenuhi syarat Lebesgue.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas subdivisi 1-dimensi untuk satu gelung; subdivisi 2-dimensi pada persegi [0, 1]² untuk homotopi dikaji di Bab 7.C.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: lema bilangan Lebesgue pada ruang metrik kompak (Munkres 2000 §27). Menjadi landasan surjektivitas di Bab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih partisi terlalu kasar tanpa memeriksa apakah setiap subselang benar-benar masuk utuh ke salah satu himpunan terbuka.</p>

  </details>

  <details>
  <summary><h3>E. Peta cakupan buku dan batas terhadap Aljabar dan Buku 28</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan alur progresi 20 bab buku ini serta menegaskan batas tegas antara cabang Topologi dan cabang Aljabar Abstrak maupun aplikasi lanjutan. (Munkres, 2000; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Peta modul: fondasi aljabar (Bab 2–6), teorema inti (Bab 7–9), komputasi ruang dasar &amp; CW (Bab 10–13), permukaan (Bab 14–16), penyederhanaan &amp; contoh tandingan (Bab 17–18), aplikasi awal (Bab 19–20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Acuan batas lintas buku: teori grup abstrak umum merujuk Buku 12–16 (Aljabar); konstruksi kover merujuk Buku 26; aplikasi mendalam (simpul lanjutan, manifold 3D, klasifikasi ruang berkover via presentasi) merujuk Buku 28 dan Buku 29–33.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur navigasi belajar: (1) kuasai konstruksi aljabar Bab 2–6 sebagai bahasa sasaran; (2) pelajari bukti lengkap Seifert–van Kampen Bab 7–9; (3) latih perhitungan standar Bab 10–16; (4) asah ketajaman terhadap kegagalan hipotesis dan isomorfisme presentasi di Bab 17–20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pembaca ingin menentukan apakah π₁(Σ₂) ≅ ⟨a₁, b₁, a₂, b₂ | [a₁, b₁][a₂, b₂] = 1⟩ bersifat abelian, Bab 6.C dan Bab 14.D menggunakan abelisasi π₁(Σ₂)^{ab} ≅ ℤ⁴ untuk membuktikan ketidakisomorfannya dengan π₁(T²) ≅ ℤ², tetapi teorema struktur modul atas PID secara menyeluruh tetap dirujuk ke Buku 15. Latihan: Kelompokkan lima ruang (S², S¹ ∨ S¹, ℝP², T², K) ke bab komputasi utama masing-masing dalam buku ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian detail teori grup abstrak (seperti teorema Sylow) atau teori homologi singular yang menjadi milik Buku 31–33.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: orientasi awal di Buku 24–26. Menutup Bab 1 dan mengantarkan pembaca langsung ke fondasi aljabar Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati Bab 2–6 dan langsung menghafal rumus presentasi tanpa memahami sifat universal produk bebas dan relasi normal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Produk Bebas Grup dan Sifat Universalnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun produk bebas keluarga grup secara formal melalui kata tereduksi, membuktikan sifat universalnya, dan memaparkan ciri-ciri dasarnya sebagai target aljabar utama Seifert–van Kampen saat irisan terhubung sederhana.</p>

  <details>
  <summary><h3>A. Definisi kata tereduksi atas gabungan terpisah grup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan konstruksi himpunan kata tereduksi untuk membentuk produk bebas dari dua grup G₁ dan G₂ atau keluarga berindeks {G_α}. (Lee, 2011; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Gabungan terpisah ∐_α G_α; kata berpanjang n berupa barisan g₁g₂⋯g_n; syarat non-identitas dan pergantian indeks α_i ≠ α_{i+1}; kata kosong e.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keluarga grup {G_α}_{α ∈ A}, kata tereduksi adalah barisan berhingga w = g₁g₂⋯g_n (n ≥ 0) dengan g_i ∈ G_{α_i} \ {1_{α_i}} dan α_i ≠ α_{i+1} untuk setiap 1 ≤ i &lt; n. Himpunan semua kata tereduksi dinotasikan ∗_{α ∈ A} G_α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mereduksi kata sembarang: (1) hapus semua huruf identitas 1_α; (2) jika dua huruf bersebelahan g_i, g_{i+1} berasal dari grup indeks sama G_α, ganti dengan hasil kali g_ig_{i+1} ∈ G_α; (3) jika hasil kali itu sama dengan 1_α, hapus huruf tersebut dan ulangi langkah (2) hingga tidak ada lagi huruf identitas atau indeks kembar berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℤ₂ ∗ ℤ₃ dengan ℤ₂ = ⟨a | a² = 1⟩ dan ℤ₃ = ⟨b | b³ = 1⟩, kata w = a · b · b² · a · b · a direduksi bertahap: b·b² = b³ = 1 → hapus → a·a = a² = 1 → hapus → tersisa ba, yang sudah tereduksi berpanjang 2. Latihan: Reduksi kata x = a b² a b a⁻¹ b⁻¹ dalam ℤ₄ ∗ ℤ₃ (dengan a⁴ = 1, b³ = 1) menjadi kata tereduksi dan nyatakan panjangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan objek himpunan kata tereduksi dan operasi reduksi; bukti asosiatifitas perkalian menggunakan metode Artin/van der Waerden disajikan di Subbab 2.B.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: aksioma grup dan hasil kali langsung (Buku 12). Menjadi dasar operasi grup pada Subbab 2.B dan produk bebas beramalgamasi di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa elemen G₁ dan G₂ saling komutatif di dalam produk bebas sehingga menukar ab menjadi ba.</p>

  </details>

  <details>
  <summary><h3>B. Operasi perkalian, asosiatifitas, dan bukti struktur grup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa konkatenasi diikuti reduksi pada kata tereduksi memenuhi aksioma grup lengkap, khususnya sifat asosiatif. (Lee, 2011; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Konkatenasi kata; operasi λ_g (perkalian kiri oleh g ∈ G_α) pada himpunan kata tereduksi W; pembuktian asosiatifitas via permutasi Sym(W).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g ∈ G_α \ {1_α} dan w = g₁⋯g_n ∈ W, definisikan λ_g(w) = gw bila α ≠ α₁ atau n = 0; λ_g(w) = (gg₁)g₂⋯g_n bila α = α₁ dan gg₁ ≠ 1_α; serta λ_g(w) = g₂⋯g_n bila α = α₁ dan gg₁ = 1_α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian asosiatifitas (metode van der Waerden, Hatcher 2002 §1.2; Lee 2011 Bab 9): (1) tunjukkan λ_{1_α} = id_W dan λ_g ∘ λ_h = λ_{gh} untuk g, h ∈ G_α; (2) simpulkan λ_g ∈ Sym(W) bijektif; (3) definisikan peta ψ: W → Sym(W) dengan ψ(g₁⋯g_n) = λ_{g₁} ∘ ⋯ ∘ λ_{g_n}; (4) verifikasi ψ(w)(e) = w sehingga ψ injektif; (5) karena komposisi di Sym(W) asosiatif, operasi pada W ikut asosiatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada G₁ = ℤ₂ = ⟨a⟩ dan G₂ = ℤ₂ = ⟨b⟩, hitung (ab · b) · a = a · a = e dan ab · (b · a) = ab · ba = a(bb)a = a·a = e. Verifikasi injektivitas λ_a pada {e, b, ab, ba}: λ_a(e) = a, λ_a(b) = ab, λ_a(ab) = b, λ_a(ba) = aba; tidak ada dua kata berbeda yang dipetakan sama. Latihan: Buktikan secara langsung dengan pengecekan kasus bahwa λ_g(λ_h(w)) = λ_{gh}(w) untuk g, h ∈ G_α pada kata awal w = g₁⋯g_n dengan g₁ ∈ G_α.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma solusi masalah kata untuk produk bebas dengan relasi tambahan; topik itu masuk Bab 5 dan Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.A. Diperlukan untuk memvalidasi inklusi ι_α: G_α ↪ ∗_α G_α pada Subbab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim asosiatifitas cukup dengan 'jelas dari reduksi kata' tanpa membuktikan bahwa urutan reduksi tidak memengaruhi hasil akhir.</p>

  </details>

  <details>
  <summary><h3>C. Inklusi kanonik dan sifat universal produk bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan serta membuktikan sifat universal produk bebas sebagai koproduk dalam kategori grup Grp. (Lee, 2011; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Inklusi kanonik ι_α: G_α ↪ ∗_α G_α; homomorfisme uji φ_α: G_α → H; perpanjangan tunggal Φ: ∗_α G_α → H; keunikan hingga isomorfisme.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan grup H dan keluarga homomorfisme {φ_α: G_α → H}_{α ∈ A}, terdapat tepat satu homomorfisme Φ: ∗_{α ∈ A} G_α → H sehingga Φ ∘ ι_α = φ_α untuk setiap α ∈ A, yakni Φ(g₁g₂⋯g_n) = φ_{α₁}(g₁)φ_{α₂}(g₂)⋯φ_{α_n}(g_n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembuktian dan pemakaian sifat universal: (1) konstruksikan Φ pada kata tereduksi; (2) periksa Φ(w₁w₂) = Φ(w₁)Φ(w₂) dengan induksi terhadap panjang penghapusan reduksi di sambungan kata; (3) buktikan ketunggalan karena citra ι_α(G_α) membangkitkan ∗_α G_α; (4) gunakan argumen panah standar untuk membuktikan bahwa dua grup yang memenuhi sifat universal yang sama pasti isomorfik secara unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membangun homomorfisme Φ: ℤ₂ ∗ ℤ₃ → S₃, cukup tetapkan Φ(a) = (1 2) (berorde 2) dan Φ(b) = (1 2 3) (berorde 3). Karena keduanya memenuhi relasi masing-masing, Φ terdefinisi dengan baik dan surjektif karena S₃ dibangkitkan oleh (1 2) dan (1 2 3). Hitung Φ(abab) = (12)(123)(12)(123) = (13)(13) = id. Latihan: Tentukan berapa banyak homomorfisme berbeda dari ℤ₂ ∗ ℤ₃ ke S₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kategori abstrak umum dibatasi pada bahasa koproduk di Grp; teori kategori umum tidak dibahas dalam buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.B. Dimanfaatkan langsung untuk sifat universal produk bebas beramalgamasi di Bab 3.B dan bukti Seifert–van Kampen di Bab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan peta Φ pada pembangkit tanpa mengecek apakah φ_α menghormati relasi internal masing-masing grup G_α.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan mendasar produk bebas dengan hasil kali langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara struktural dan kardinalitas antara produk bebas G₁ ∗ G₂ dan hasil kali langsung G₁ × G₂ beserta proyeksi kanoniknya. (Lee, 2011; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Komutativitas elemen beda faktor; orde grup; peta kanonik q: G₁ ∗ G₂ → G₁ × G₂; inti ker(q) sebagai penutup normal komutator campuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk G₁, G₂ nontrival, terdapat homomorfisme surjektif kanonik q: G₁ ∗ G₂ → G₁ × G₂ yang diinduksi oleh g₁ ↦ (g₁, 1) dan g₂ ↦ (1, g₂). Inti ker(q) adalah subgrup normal yang dibangkitkan oleh {[g₁, g₂] = g₁g₂g₁⁻¹g₂⁻¹ : g₁ ∈ G₁, g₂ ∈ G₂}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membandingkan dua grup: (1) hitung kardinalitas (bila G₁, G₂ nontrival maka |G₁ ∗ G₂| = ℵ₀ bahkan ketika G₁ dan G₂ berhingga); (2) periksa keberadaan elemen berorde tak-berhingga g₁g₂; (3) periksa pusat grup Z(G₁ ∗ G₂) = {1} untuk |G₁|, |G₂| ≥ 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan ℤ₂ × ℤ₂ dan ℤ₂ ∗ ℤ₂: yang pertama berorde 4 dan abelian (grup Klein V₄), sedangkan ℤ₂ ∗ ℤ₂ ≅ D_∞ (grup dihedral tak-berhingga) yang memuat elemen ab berorde tak-berhingga karena (ab)^n adalah kata tereduksi berpanjang 2n untuk setiap n ≥ 1. Latihan: Tunjukkan bahwa elemen a(ba)⁻¹ = ab⁻¹a⁻¹ bukan identitas di ℤ₂ ∗ ℤ₂ dan buktikan bahwa pusat Z(ℤ₂ ∗ ℤ₂) trivial.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema subgrup Kurosh secara penuh; struktur subgrup produk bebas disinggung sekilas pada Bab 11 dan Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.C. Menghubungkan produk bebas dengan abelisasi di Bab 6.C dan grup pokok baji lingkaran di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan π₁(S¹ ∨ S¹) = ℤ ∗ ℤ dengan π₁(T²) = ℤ × ℤ karena keduanya memiliki dua pembangkit berorde tak-berhingga.</p>

  </details>

  <details>
  <summary><h3>E. Elemen berorde hingga dan sifat bebas torsi pada produk bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan klasifikasi konjugat elemen berorde hingga dalam produk bebas G₁ ∗ G₂ dan kaitannya dengan keterpisahan faktor. (Lee, 2011; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Kata tereduksi secara siklik (cyclically reduced); konjugasi ke kata tereduksi siklik; orde kata campuran berpanjang ≥ 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah kata tereduksi w = g₁⋯g_n (n ≥ 2) tereduksi secara siklik bila α₁ ≠ α_n. Jika w tereduksi secara siklik berpanjang ≥ 2, maka w^k memiliki panjang kn sehingga w berorde tak-berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menentukan semua elemen berorde hingga di G₁ ∗ G₂: (1) ambil sembarang kata tereduksi w; (2) konjugasikan w berulang kali dengan huruf pertamanya jika α₁ = α_n hingga diperoleh kata tereduksi secara siklik u; (3) bila panjang u ≥ 2, maka u (dan w) berorde tak-berhingga; (4) bila panjang u ≤ 1, maka u ∈ G₁ atau u ∈ G₂, sehingga w adalah konjugat dari elemen faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℤ₃ ∗ ℤ₅ = ⟨a | a³ = 1⟩ ∗ ⟨b | b⁵ = 1⟩, kata w = a b a² b⁴ a² tidak tereduksi siklik karena diawali a dan diakhiri a². Konjugasi dengan a² menghasilkan a² w a = b a² b⁴ (berpanjang 3, diawali b, diakhiri b⁴). Konjugasi lagi dengan b⁻¹: b⁻¹(b a² b⁴)b = a² b⁵ = a² (panjang 1, berorde 3). Maka w berorde 3. Latihan: Tentukan apakah w = a b² a b⁻¹ berorde hingga atau tak-berhingga dalam ℤ₃ ∗ ℤ₅.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap klasifikasi subgrup hingga dalam produk bebas merujuk Lyndon &amp; Schupp (2001) Bab IV; buku ini cukup membuktikan kasus elemen.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.A–2.D. Digunakan di Bab 17 untuk membedakan grup pokok berdasarkan ada-tidaknya torsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka bahwa produk dua elemen berorde hingga a (orde 2) dan b (orde 3) di ℤ₂ ∗ ℤ₃ pasti berorde KPK(2, 3) = 6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Produk Bebas Beramalgamasi dan Pushout Grup</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas produk bebas dengan menambahkan relasi identifikasi dari sebuah grup perantara C, membangun pushout aljabar dalam kategori grup sebagai wujud presisi kesimpulan Seifert–van Kampen.</p>

  <details>
  <summary><h3>A. Konstruksi G₁ ∗_C G₂ sebagai kuosien produk bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan produk bebas beramalgamasi dua grup G₁ dan G₂ sepanjang grup C melalui homomorfisme φ₁: C → G₁ dan φ₂: C → G₂. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Subgrup normal yang dibangkitkan oleh himpunan S = {φ₁(c)φ₂(c)⁻¹ : c ∈ C}, ditulis ⟨⟨S⟩⟩; definisi kuosien G₁ ∗_C G₂ = (G₁ ∗ G₂) / ⟨⟨S⟩⟩.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan homomorfisme φ₁: C → G₁ dan φ₂: C → G₂, produk bebas beramalgamasi didefinisikan sebagai G₁ ∗_C G₂ := (G₁ ∗ G₂) / N, dengan N = ⟨⟨ι₁(φ₁(c)) ι₂(φ₂(c))⁻¹ : c ∈ C⟩⟩ adalah penutup normal dari elemen-elemen selisih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur eksplisit menghitung G₁ ∗_C G₂: (1) tuliskan himpunan pembangkit C; (2) cukup ambil elemen pembangkit {c_k} dari C (tidak perlu seluruh isi C karena φ₁, φ₂ homomorfisme); (3) bentuk relasi r_k = ι₁(φ₁(c_k)) ι₂(φ₂(c_k))⁻¹ = 1; (4) bentuk kuosien produk bebas oleh penutup normal ⟨⟨r_k⟩⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk G₁ = ℤ = ⟨a⟩, G₂ = ℤ = ⟨b⟩, C = ℤ = ⟨c⟩ dengan φ₁(c) = a² dan φ₂(c) = b³, diperoleh G₁ ∗_C G₂ = ⟨a, b | a² = b³⟩, yang isomorfik dengan grup simpul trefoil. Jika C = {1} trivial, maka N = {1} dan G₁ ∗_{1} G₂ = G₁ ∗ G₂. Latihan: Tunjukkan bahwa apabila C = ℤ = ⟨c⟩ dengan φ₁(c) = a dan φ₂(c) = b², maka ⟨a, b | a = b²⟩ ≅ ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat agar peta kanonik G₁ → G₁ ∗_C G₂ bersifat injektif secara umum (teorema normal form); kasus injektif disinggung pada Subbab 3.D.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.C dan grup kuosien (Buku 12). Menjadi target aljabar tepat bagi teorema Seifert–van Kampen pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil penutup normal N = ⟨⟨S⟩⟩ dan hanya membagi oleh subgrup biasa yang dibangkitkan oleh S.</p>

  </details>

  <details>
  <summary><h3>B. Diagram pushout dan sifat universal produk bebas beramalgamasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa G₁ ∗_C G₂ beserta peta kanonik q₁, q₂ memenuhi sifat universal pushout dalam kategori grup Grp. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Diagram komutatif pushout; peta kanonik q_i = π ∘ ι_i: G_i → G₁ ∗_C G₂; pasangan uji ψ_i: G_i → H dengan ψ₁ ∘ φ₁ = ψ₂ ∘ φ₂; homomorfisme tunggal Ψ: G₁ ∗_C G₂ → H.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap grup H dan homomorfisme ψ₁: G₁ → H, ψ₂: G₂ → H yang memenuhi ψ₁ ∘ φ₁ = ψ₂ ∘ φ₂, terdapat tepat satu homomorfisme Ψ: G₁ ∗_C G₂ → H sehingga Ψ ∘ q₁ = ψ₁ dan Ψ ∘ q₂ = ψ₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian sifat universal: (1) gunakan sifat universal produk bebas (Bab 2.C) untuk memperoleh Ψ̃: G₁ ∗ G₂ → H; (2) periksa untuk setiap c ∈ C bahwa Ψ̃(ι₁(φ₁(c))ι₂(φ₂(c))⁻¹) = ψ₁(φ₁(c))ψ₂(φ₂(c))⁻¹ = 1_H; (3) karena ker(Ψ̃) subgrup normal, N ⊆ ker(Ψ̃); (4) terapkan teorema isomorfisme pertama untuk menurunkan Ψ: (G₁ ∗ G₂)/N → H secara unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika G₁ = ⟨a⟩, G₂ = ⟨b⟩, C = ⟨c⟩ dengan φ₁(c) = a², φ₂(c) = b³, untuk memetakan G = ⟨a, b | a² = b³⟩ ke S₃ lewat ψ₁(a) = (123) dan ψ₂(b) = (12), periksa syarat komutatif: ψ₁(φ₁(c)) = (123)² = (132) ≠ id = (12)³ = ψ₂(φ₂(c)), sehingga pasangan ini tidak menurunkan homomorfisme. Sebaliknya ψ₁(a) = (12) dan ψ₂(b) = (123) memberi (12)² = id = (123)³, sehingga Ψ tunggal ada dan surjektif ke S₃. Latihan: Tentukan pasangan (ψ₁, ψ₂) ke GL₂(ℤ) yang memvalidasi adanya peta dari ⟨a, b | a² = b³⟩ ke PSL₂(ℤ).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan sifat universal untuk dua grup G₁, G₂; perumuman ke diagram kolimit keluarga terbuka berindeks dikaji di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.A dan Bab 2.C. Dipakai langsung sebagai bentuk kesimpulan utama Seifert–van Kampen (Bab 7.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat komutativitas ψ₁ ∘ φ₁ = ψ₂ ∘ φ₂ saat mendefinisikan homomorfisme keluar dari pushout.</p>

  </details>

  <details>
  <summary><h3>C. Kasus khusus ketika φ₁ atau φ₂ surjektif atau trivial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk penyederhanaan instan produk bebas beramalgamasi pada kasus ekstrem yang sering muncul di topologi. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Kasus C trivial; kasus φ₂ trivial (membunuh citra φ₁(C)); kasus φ₁ dan φ₂ surjektif; isomorfisme dengan kuosien tunggal G₁/⟨⟨φ₁(C)⟩⟩.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G₂ = {1} (sehingga φ₂ trivial), maka G₁ ∗_C {1} ≅ G₁ / ⟨⟨φ₁(C)⟩⟩. Jika φ₂: C → G₂ merupakan isomorfisme, maka G₁ ∗_C G₂ ≅ G₁ dengan q₂ = q₁ ∘ φ₁ ∘ φ₂⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi cepat: (1) periksa apakah salah satu faktor G_i trivial — bila ya, ganti G₁ ∗_C G₂ dengan kuosien faktor satunya oleh citra normal C; (2) periksa apakah φ₂ isomorfisme — bila ya, eliminasi seluruh pembangkit G₂ melalui sifat universal; (3) periksa apakah keduanya surjektif dan catat ker(φ₁) serta ker(φ₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bola S² = U ∪ V dengan U, V dapat dikerutkan (G₁ = G₂ = {1}) dan C = ℤ, langsung diperoleh {1} ∗_ℤ {1} = {1}. Pada penempelan sel-2 e² ke ruang Y sepanjang peta α: S¹ → Y, di mana G₁ = π₁(Y), G₂ = π₁(D²) = {1}, dan C = π₁(S¹) = ℤ, diperoleh π₁(Y ∪_α e²) ≅ π₁(Y) / ⟨⟨α_*(1)⟩⟩. Latihan: Hitung ℤ ∗_ℤ ℤ₂ ketika φ₁(1) = 2 dan φ₂(1) = 1 (mod 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyelesaikan kasus aljabar; aplikasi geometris penempelan sel-2 secara lengkap dibahas di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.A–3.B. Kunci utama untuk Bab 10 (baji) dan Bab 12 (penempelan sel-2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa bila G₂ = {1} maka irisan C tidak berpengaruh apa-apa terhadap G₁.</p>

  </details>

  <details>
  <summary><h3>D. Amalgamasi injektif versus non-injektif dalam contoh aljabar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan produk bebas beramalgamasi klasik (saat φ₁, φ₂ injektif) dengan pushout umum (saat φ₁ atau φ₂ memiliki kernel nontrival). (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Injektivitas q₁, q₂ ketika φ₁, φ₂ injektif (Lyndon &amp; Schupp 2001 Bab IV); contoh kolaps ketika salah satu φ_i tidak injektif; syarat embedding.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema klasik: Jika kedua φ₁: C → G₁ dan φ₂: C → G₂ injektif, maka peta kanonik q₁: G₁ → G₁ ∗_C G₂ dan q₂: G₂ → G₁ ∗_C G₂ juga injektif, dan q₁(G₁) ∩ q₂(G₂) = q₁(φ₁(C)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan sebelum mengasumsikan G₁ tertanam di pushout: (1) uji ker(φ₁) = {1} dan ker(φ₂) = {1}; (2) jika salah satu gagal, cari elemen c ∈ ker(φ₁) \ ker(φ₂) karena elemen φ₂(c) ≠ 1 otomatis dibunuh di pushout; (3) perhatikan bahwa dalam topologi (Seifert–van Kampen), peta inklusi irisan sering tidak injektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan G₁ = ℤ₂ = ⟨a | a² = 1⟩, G₂ = ℤ₃ = ⟨b | b³ = 1⟩, C = ℤ = ⟨c⟩ dengan φ₁(c) = a dan φ₂(c) = b. Di sini φ₁, φ₂ tidak injektif: c² ∈ ker(φ₁) memaksa b² = 1 di pushout; digabung dengan b³ = 1 diperoleh b = 1, lalu a = 1. Jadi G₁ ∗_C G₂ = {1}. Sebaliknya untuk ⟨a, b | a² = b³⟩, φ₁(c) = a² dan φ₂(c) = b³ keduanya injektif sehingga kedua faktor ℤ tertanam injektif. Latihan: Tentukan hasil pushout dari ℤ₄ = ⟨a⟩ dan ℤ₆ = ⟨b⟩ sepanjang C = ℤ = ⟨c⟩ dengan φ₁(c) = a² dan φ₂(c) = b³.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti teorema bentuk normal untuk amalgamasi injektif (Schreier) tidak ditulis penuh; pembaca dirujuk ke Lyndon &amp; Schupp (2001) Bab IV §2.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.A–3.C. Penting untuk memahami mengapa π₁(U) belum tentu menjadi subgrup π₁(X) di Bab 7 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tanpa bukti bahwa q₁: π₁(U) → π₁(X) selalu injektif dalam setiap penerapan Seifert–van Kampen.</p>

  </details>

  <details>
  <summary><h3>E. Contoh kanonik: PSL₂(ℤ) sebagai ℤ₂ ∗ ℤ₃ dan grup trefoil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dua contoh terkenal produk bebas beramalgamasi untuk mengilustrasikan kekuatan komputasi konstruksi ini. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Grup modular PSL₂(ℤ) = SL₂(ℤ)/{±I}; matriks S dan ST; presentasi grup simpul trefoil ⟨a, b | a² = b³⟩; proyeksi ke S₃ dan PSL₂(ℤ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam SL₂(ℤ), misalkan S = [[0,−1],[1,0]] (S⁴ = I, S² = −I) dan U = ST = [[0,−1],[1,1]] (U³ = −I, U⁶ = I). Di SL₂(ℤ) keduanya mengidentifikasi −I sehingga SL₂(ℤ) ≅ ℤ₄ ∗_{ℤ₂} ℤ₆, sedangkan di PSL₂(ℤ) keduanya menghasilkan ℤ₂ ∗ ℤ₃.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi relasi matriks: (1) hitung S² dan U³ secara eksak di SL₂(ℤ); (2) verifikasi bahwa −I menjadi elemen pusat berorde 2 yang diidentifikasi bersama; (3) periksa bahwa ⟨a, b | a² = b³⟩ memiliki pusat ⟨a²⟩ = ⟨b³⟩ ≅ ℤ sehingga kuosiennya oleh pusat tepat ℤ₂ ∗ ℤ₃ ≅ PSL₂(ℤ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi matriks: S = [[0,−1],[1,0]] → S² = [[−1,0],[0,−1]] = −I. T = [[1,1],[0,1]] → ST = [[0,−1],[1,1]] → (ST)² = [[−1,−1],[1,0]] → (ST)³ = [[−1,0],[0,−1]] = −I. Oleh karena itu π₁(S³ \ trefoil) / Z ≅ PSL₂(ℤ) ≅ ℤ₂ ∗ ℤ₃. Latihan: Tunjukkan bahwa kuosien ⟨a, b | a² = b³⟩ oleh relasi tambahan ab = 1 menjadi siklik trivial {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa S dan T membangkitkan seluruh SL₂(ℤ) secara penuh (itu pembuktian aritmetika Euclidean dalam aljabar/teori bilangan); di sini fokus pada struktur amalgamasi.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.A–3.D. Akan dipakai kembali pada Bab 19 (simpul torus) untuk menginterpretasi ⟨a, b | a² = b³⟩ secara topologis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira grup simpul trefoil ⟨a, b | a² = b³⟩ isomorfik dengan ℤ₂ ∗ ℤ₃ tanpa membagi terlebih dahulu oleh pusat ⟨a²⟩.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Grup Bebas, Kata Tereduksi, dan Bentuk Normal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan produk bebas pada salinan-salinan grup siklik tak-berhingga ℤ untuk membangun grup bebas F(S), mempelajari pangkat (rank), serta peran fundamentalnya sebagai bahan baku setiap presentasi grup.</p>

  <details>
  <summary><h3>A. Definisi grup bebas atas himpunan alfabet S</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan grup bebas F(S) melalui alfabet S, invers formal S⁻¹, dan kata tereduksi yang bebas dari pasangan bersebelahan s s⁻¹ atau s⁻¹ s. (Robinson, 1996; Lyndon & Schupp, 2001)</p>

  <h4>Poin bahasan</h4>
  <p>Alfabet pembangkit S; himpunan invers formal S⁻¹ yang saling lepas dengan S; huruf x ∈ S ∪ S⁻¹; kata tereduksi; panjang kata |w|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F(S) adalah himpunan kata tereduksi atas S ∪ S⁻¹, yakni barisan berhingga x₁⋯x_n (n ≥ 0) tanpa substring s s⁻¹ atau s⁻¹ s untuk setiap s ∈ S, dengan perkalian konkatenasi diikuti penghapusan pasangan invers berurutan. Secara ekuivalen, F(S) ≅ ∗_{s ∈ S} ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah reduksi kata: (1) pindai kata dari kiri ke kanan mencari pasangan s s⁻¹ atau s⁻¹ s; (2) hapus pasangan tersebut; (3) ulangi hingga tidak ada lagi pasangan invers yang bertetangga; (4) panjang kata tereduksi akhir |w| tunggal (tidak tergantung urutan penghapusan karena isomorfisme dengan ∗_{s ∈ S} ℤ pada Bab 2.B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada F({a, b}), kata w = a b b⁻¹ a⁻¹ b a direduksi: hapus b b⁻¹ → a a⁻¹ b a → hapus a a⁻¹ → b a, dengan |w| = 2. Invers dari b a adalah a⁻¹ b⁻¹ (bukan b⁻¹ a⁻¹). Latihan: Hitung kata tereduksi dan panjang dari [a, b] = aba⁻¹b⁻¹ dan dari w = a² b a⁻¹ b⁻¹ b a⁻¹ a³ b⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Cayley berhingga secara mendalam; pohon Cayley dari F₂ disinggung sekilas pada Subbab 4.D dan dirujuk ke Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2 (produk bebas). Menjadi fondasi langsung definisi presentasi grup di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa (ab)⁻¹ = a⁻¹b⁻¹ atau menghilangkan urutan posisi huruf saat melakukan reduksi.</p>

  </details>

  <details>
  <summary><h3>B. Sifat universal grup bebas dan keunikan hingga isomorfisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat universal F(S) terhadap pemetaan himpunan f: S → H dan menurunkan fakta bahwa setiap grup merupakan kuosien suatu grup bebas. (Robinson, 1996; Lyndon & Schupp, 2001)</p>

  <h4>Poin bahasan</h4>
  <p>Peta penyisipan himpunan ι: S ↪ F(S); fungsi sembarang f: S → H ke grup H; perluasan homomorfisme tunggal f̃: F(S) → H; epimorfisme kanonik F(G) ↠ G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap grup H dan fungsi himpunan f: S → H, terdapat tepat satu homomorfisme grup f̃: F(S) → H dengan f̃ ∘ ι = f. Akibatnya, untuk sembarang grup G, fungsi identitas id_G: G → G meluas menjadi epimorfisme F(G) ↠ G, sehingga G ≅ F(G) / R untuk subgrup normal R = ker(F(G) ↠ G).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aplikasi sifat universal: (1) tentukan himpunan pembangkit S bagi grup G; (2) petakan tiap s ∈ S ke dirinya sendiri di G; (3) gunakan sifat universal untuk memperoleh epimorfisme π: F(S) ↠ G; (4) karakteristikkan subgrup normal relasi R = ker(π).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk grup dihedral D₄ = ⟨r, s | r⁴ = s² = 1, srs = r⁻¹⟩, ambil S = {a, b} dan f(a) = r, f(b) = s. Perluasan f̃: F₂ → D₄ bersifat surjektif karena |D₄| = 8 dibangkitkan oleh r dan s. Perhatikan f̃(a⁴) = r⁴ = 1, f̃(b²) = s² = 1, dan f̃(baba) = srsr = r⁻¹r = 1, sehingga ketiganya masuk ke ker(f̃). Latihan: Buktikan bahwa jika S = {a} beranggota 1, maka F(S) ≅ ℤ dengan f̃(a^n) = f(a)^n.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian sifat bebas-kardinalitas untuk himpunan S tak-terhingga penuh dibatasi pada kasus himpunan berhingga dan terhitung.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.A dan Bab 2.C. Digunakan untuk mendefinisikan presentasi ⟨S | R⟩ secara formal pada Bab 5.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka bahwa F(S) adalah grup bebas dalam arti 'tanpa elemen' atau menyamakannya dengan grup abelian bebas ℤ^{|S|}.</p>

  </details>

  <details>
  <summary><h3>C. Invariansi pangkat grup bebas via abelisasi atau Hom(F, ℤ₂)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika F(S) ≅ F(T) dengan S, T berhingga, maka |S| = |T| sehingga pangkat (rank) grup bebas terdefinisi baik. (Robinson, 1996; Lyndon & Schupp, 2001)</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah homomorfisme |Hom(F(S), ℤ₂)| = 2^{|S|}; perbandingan ruang vektor F(S)^{ab} ⊗ ℤ₂; definisi pangkat (rank) F_n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S berhingga, sifat universal memberi bijeksi Hom(F(S), ℤ₂) ≅ {fungsi S → ℤ₂}, sehingga |Hom(F(S), ℤ₂)| = 2^{|S|}. Jika F(S) ≅ F(T), maka |Hom(F(S), ℤ₂)| = |Hom(F(T), ℤ₂)|, yang memaksa |S| = |T|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian invariansi pangkat: (1) gunakan sifat universal F(S) untuk menghitung |Hom(F(S), ℤ₂)|; (2) perhatikan bahwa isomorfisme φ: F(S) → F(T) menginduksi bijeksi φ^*: Hom(F(T), ℤ₂) → Hom(F(S), ℤ₂); (3) samakan kardinalitas 2^{|S|} = 2^{|T|}; (4) tarik kesimpulan |S| = |T| (atau gunakan dimensi ruang vektor atas 𝔽₂ untuk kasus tak-berhingga).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan metode ini, langsung terbukti bahwa F₂ tidak isomorfik dengan F₃ karena |Hom(F₂, ℤ₂)| = 4 sedangkan |Hom(F₃, ℤ₂)| = 8. Lebih jauh lagi, F₂ tidak isomorfik dengan ℤ³ karena |Hom(ℤ³, ℤ₂)| = 8 ≠ 4. Latihan: Gunakan Hom(−, ℤ₃) untuk membuktikan bahwa F₂ dan F₃ tak-isomorfik, dan periksa apakah argumen ini dapat membedakan F₂ dengan ℤ².</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan invariansi pangkat grup bebas; pangkat dari abelisasi umum (teorema basis abelian) dirujuk ke Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.B. Teknik menghitung Hom(G, H) ini diperluas secara besar-besaran pada Bab 17 untuk membedakan presentasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membedakan F₂ dan ℤ² hanya dengan menghitung |Hom(G, A)| untuk grup abelian A (keduanya selalu sama).</p>

  </details>

  <details>
  <summary><h3>D. Subgrup grup bebas: gambaran Nielsen–Schreier dan rumus indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan teorema Nielsen–Schreier melalui intuisi ruang berkover graf dan menghitung pangkat subgrup berindeks hingga. (Robinson, 1996; Lyndon & Schupp, 2001)</p>

  <h4>Poin bahasan</h4>
  <p>Teorema Nielsen–Schreier; indeks subgrup [F_n : H] = k; rumus pangkat subgrup r(H) = 1 + k(n − 1); fakta F_∞ tertanam dalam F₂.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H ≤ F_n adalah subgrup berindeks hingga k = [F_n : H] &lt; ∞, maka H bebas dengan pangkat r(H) = 1 + k(n − 1) (Hatcher 2002 Prop. 1A.2 &amp; 1A.5; Lyndon &amp; Schupp 2001 Bab I).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung pangkat subgrup indeks k: (1) modelkan F_n sebagai π₁(⋁_{i=1}^n S¹) yang punya 1 verteks dan n sisi; (2) bangun ruang berkover k-lembar X̃ yang sesuai dengan H; (3) X̃ adalah graf terhubung dengan V = k verteks dan E = kn sisi; (4) pilih pohon rentang T dengan V − 1 = k − 1 sisi; (5) sisa sisi yang menjadi pembangkit bebas berjumlah E − (V − 1) = kn − k + 1 = 1 + k(n − 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada F₂ (n = 2), setiap subgrup berindeks k = 2 pasti isomorfik dengan F₃ karena r(H) = 1 + 2(2 − 1) = 3. Contoh konkret: ker(φ: F₂ → ℤ₂) dengan φ(a) = 1, φ(b) = 0 dibangkitkan secara bebas oleh {a², b, aba⁻¹}. Untuk k = 3, r(H) = 1 + 3(1) = 4. Latihan: Hitung pangkat subgrup berindeks 4 di dalam F₃, dan verifikasi berapa jumlah sisi pohon rentang serta sisi tersisa pada graf berkovernya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti aljabar murni tanpa ruang berkover (reduksi Nielsen) dirujuk ke Lyndon &amp; Schupp (2001) Bab I §2; bukti topologis lengkap dibahas di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.C dan teori dasar ruang berkover (Buku 26). Menjembatani aljabar ke komputasi graf di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa subgrup dari F₂ selalu memiliki pangkat ≤ 2 (faktanya F₂ memuat subgrup bebas dari segala pangkat n ∈ ℕ dan bahkan ℵ₀).</p>

  </details>

  <details>
  <summary><h3>E. Kata tereduksi secara siklik dan kelas konjugasi di grup bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kapan dua kata dalam F(S) saling konjugat serta cara menentukan perwakilan terpendeknya. (Robinson, 1996; Lyndon & Schupp, 2001)</p>

  <h4>Poin bahasan</h4>
  <p>Pergeseran siklik (cyclic permutation) huruf; kata tereduksi secara siklik; masalah konjugasi dalam grup bebas; penentuan akar prima.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua kata tereduksi secara siklik u, v ∈ F(S) saling konjugat di F(S) jika dan hanya jika v merupakan permutasi siklik dari u (misalnya u = xy dan v = yx).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur memutuskan konjugasi u ~ v di F(S): (1) reduksi siklik u menjadi u′ dengan menghapus huruf awal x dan huruf akhir x⁻¹ secara bersamaan hingga tak mungkin lagi; (2) lakukan hal sama pada v menjadi v′; (3) periksa apakah |u′| = |v′|; (4) jika sama, uji apakah v′ muncul sebagai substring sepanjang |u′| dari u′u′.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah u = a b a² b⁻¹ a⁻¹ dan v = b a² b⁻¹ saling konjugat di F₂: untuk u, huruf pertama a dan terakhir a⁻¹ saling menghapus sehingga u′ = b a² b⁻¹, lalu b dan b⁻¹ saling menghapus menjadi u″ = a². Untuk v = b a² b⁻¹, reduksi siklik menjadi v″ = a². Karena u″ = v″ = a², maka u dan v saling konjugat. Latihan: Tentukan apakah u = a b a⁻¹ b⁻¹ dan v = b⁻¹ a⁻¹ b a saling konjugat di F₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah konjugasi pada grup berpresentasi umum tidak dapat diselesaikan secara algoritmik (teorema Novikov–Boone); bab ini khusus pada F(S).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.A. Berguna saat memeriksa kesamaan dua relator melingkar dalam presentasi permukaan (Bab 14–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa reduksi biasa tanpa melakukan reduksi siklik saat menguji konjugasi atau kesetaraan relator.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Presentasi Grup: Pembangkit, Relator, dan Sifat Universal</h2></summary>

<p><strong>Catatan:</strong> Bab ini meresmikan notasi presentasi ⟨S | R⟩ sebagai kuosien grup bebas F(S) oleh penutup normal relator R, membuktikan sifat universal pemetaan, dan menegaskan jebakan antara presentasi dan grup itu sendiri.</p>

  <details>
  <summary><h3>A. Definisi formal presentasi ⟨S | R⟩ dan penutup normal ⟨⟨R⟩⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan presentasi grup ⟨S | R⟩ secara eksak sebagai kuosien F(S) / ⟨⟨R⟩⟩ serta membedakan pembangkit, relator, dan relasi. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan pembangkit S; himpunan relator R ⊆ F(S); penutup normal ⟨⟨R⟩⟩ = ⟨w r^{±1} w⁻¹ : r ∈ R, w ∈ F(S)⟩; penulisan persamaan u = v yang berarti relator u v⁻¹ ∈ R.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup yang dipresentasikan oleh pasangan (S, R) adalah ⟨S | R⟩ := F(S) / ⟨⟨R⟩⟩, dengan ⟨⟨R⟩⟩ adalah subgrup normal terkecil di F(S) yang memuat R. Pasangan (S, R) disebut presentasi berhingga bila |S| &lt; ∞ dan |R| &lt; ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur membaca presentasi: (1) ubah setiap relasi persamaan u = v menjadi relator u v⁻¹; (2) pastikan semua huruf dalam R berasal dari S ∪ S⁻¹; (3) bentuk F(S); (4) bagi dengan semua konjugat dari unsur R dan produknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Presentasi ⟨a, b | a² = b² = (ab)³ = 1⟩ memiliki S = {a, b} dan R = {a², b², ababab}, yang menghasilkan grup simetri S₃ berorde 6. Perhatikan bahwa ⟨a | a^n = 1⟩ ≅ ℤ_n, sedangkan ⟨a | ∅⟩ = F₁ ≅ ℤ. Latihan: Tuliskan himpunan relator eksplisit R untuk presentasi grup quaternion Q₈ = ⟨i, j | i⁴ = 1, i² = j², jij⁻¹ = i⁻¹⟩ dan periksa orde setiap pembangkit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode enumerasi koset Todd–Coxeter secara algoritmik penuh; metode komputasi dibatasi pada contoh kecil dan abelisasi di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4 (grup bebas). Menjadi bahasa utama seluruh sisa buku (Bab 6–20).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penutup normal ⟨⟨R⟩⟩ dengan subgrup biasa ⟨R⟩, misalnya mengira ⟨a, b | a² = 1, b² = 1⟩ hanya punya relator a², b² tanpa konjugat bab⁻¹a⁻¹.</p>

  </details>

  <details>
  <summary><h3>B. Sifat universal presentasi untuk membangun homomorfisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kriteria eksistensi dan ketunggalan homomorfisme φ: ⟨S | R⟩ → H melalui pengecekan relator di dalam grup target H. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria relasi terpenuhi: f̃(r) = 1_H untuk setiap r ∈ R; teorema von Dyck; ketunggalan φ ditentukan oleh citra pembangkit S.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan presentasi G = ⟨S | R⟩, grup H, dan fungsi f: S → H, terdapat homomorfisme tunggal φ: G → H dengan φ(s̄) = f(s) untuk semua s ∈ S jika dan hanya jika untuk setiap relator r ∈ R berlaku f̃(r) = 1_H di dalam H (dengan f̃: F(S) → H perluasan unik dari f).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur membangun dan menguji homomorfisme keluar dari ⟨S | R⟩: (1) tetapkan target f(s) ∈ H untuk setiap s ∈ S; (2) substitusikan f(s) ke setiap relator r ∈ R; (3) periksa apakah hasilnya sama dengan 1_H; (4) jika semua benar, φ dijamin ada dan terdefinisi baik; (5) jika perlu surjektivitas, pastikan {f(s)} membangkitkan H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan sifat universal untuk memetakan G = ⟨a, b | aba⁻¹b⁻¹ = 1⟩ ke H = ℤ × ℤ: tetapkan f(a) = (1, 0), f(b) = (0, 1). Cek relator: f̃(aba⁻¹b⁻¹) = (1,0)+(0,1)−(1,0)−(0,1) = (0,0), sah. Jadi φ: G → ℤ² ada. Sebaliknya, memetakan ⟨a, b | a² = b³ = (ab)² = 1⟩ ke ℤ₃ dengan f(a) = 1, f(b) = 0 gagal karena f̃(a²) = 2 ≠ 0 (mod 3). Latihan: Buktikan dengan sifat universal bahwa ⟨a, b | aba⁻¹ = b⁻¹⟩ memiliki homomorfisme surjektif ke D_n untuk setiap n genap.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konstruksi homomorfisme keluar dari G; tidak membuktikan keberadaan presentasi tak-terhingga rekursif untuk grup sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.A dan Bab 4.B. Menjadi alat utama di Bab 17 untuk membuktikan dua grup presentasi tidak isomorfik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek relator hanya sebagai kondisi perlu dan lupa bahwa itu sudah cukup tanpa perlu mengecek konjugatnya (karena ker(f̃) sudah normal).</p>

  </details>

  <details>
  <summary><h3>C. Satu grup memiliki banyak presentasi berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan dengan contoh nyata bahwa satu grup abstrak dapat ditulis dengan banyak presentasi berjumlah pembangkit dan relator berbeda. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Ketidaktunggalan presentasi; presentasi trivial tersembunyi; perbandingan ⟨a | a = 1⟩ vs ⟨a, b | a² = b³, a³ = b⁴⟩; kesetaraan isomorfisme.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup yang isomorfik dapat memiliki (|S|, |R|) yang berlainan: sebagai contoh grup trivial {1} memiliki presentasi ⟨∅ | ∅⟩, ⟨a | a = 1⟩, maupun ⟨a, b | a²b⁻³ = 1, a³b⁻⁴ = 1⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kesetaraan dua presentasi sederhana: (1) bangun φ: G₁ → G₂ memakai sifat universal (Subbab 5.B); (2) bangun ψ: G₂ → G₁ memakai sifat universal; (3) periksa ψ ∘ φ = id pada semua pembangkit S₁ dan φ ∘ ψ = id pada semua pembangkit S₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan G₁ = ⟨a, b | a² = b³, a³ = b⁴⟩ adalah trivial: dari a² = b³ dan a³ = b⁴, bagi kedua persamaan sehingga a = b; substitusi ke a² = b³ menghasilkan a² = a³ sehingga a = 1 dan b = 1. Latihan: Tunjukkan bahwa ⟨a, b | ab = 1, b² = 1⟩ ≅ ℤ₂ dengan membangun φ dan ψ eksplisit ke ⟨x | x² = 1⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Manipulasi sistematis pengubahan presentasi lewat 4 langkah Tietze akan dirinci formal pada Bab 6.D.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.A–5.B. Memperingatkan pembaca agar tidak mengidentifikasi grup hanya dari jumlah huruf S di permukaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua grup berbeda hanya karena yang satu tertulis dengan 2 pembangkit dan yang lain dengan 3 pembangkit.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung orde grup kecil dari presentasi secara manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan teknik penentuan batas atas orde grup menggunakan pengurutan kata normal untuk presentasi klasik seperti D_n dan Q₈. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Batas atas orde lewat penulisan ulang kata (rewriting); kombinasi batas atas dengan homomorfisme surjektif ke grup model (batas bawah).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan |⟨S | R⟩| = N dengan model grup M berorde N: (1) tunjukkan |⟨S | R⟩| ≤ N dengan membuktikan setiap kata dapat ditulis dalam bentuk kanonik berjumlah ≤ N; (2) bangun epimorfisme φ: ⟨S | R⟩ ↠ M memakai Subbab 5.B sehingga |⟨S | R⟩| ≥ N; (3) simpulkan φ isomorfisme.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian standar: (1) gunakan relasi untuk memindahkan semua satu pembangkit ke kiri pembangkit lain (normal ordering); (2) batasi eksponen masing-masing pembangkit; (3) hitung banyaknya bentuk normal yang mungkin; (4) cocokkan dengan epimorfisme ke grup konkret (seperti simetri poligon atau matriks).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan ⟨r, s | r^n = 1, s² = 1, srs = r⁻¹⟩ ≅ D_n (berorde 2n): dari srs = r⁻¹ dan s² = 1 didapat sr = r⁻¹s, sehingga setiap huruf s dapat digeser ke kanan menjadi r^i s^j dengan 0 ≤ i &lt; n dan j ∈ {0, 1}. Maka orde ≤ 2n. Karena aksi rotasi dan refleksi segi-n beraturan menghasilkan epimorfisme ke D_n (orde 2n), keduanya isomorfik. Latihan: Terapkan metode batas atas + bawah yang sama untuk membuktikan ⟨a, b | a⁴ = 1, a² = b², bab⁻¹ = a⁻¹⟩ ≅ Q₈ (berorde 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode rewriting manual tidak selalu berhenti untuk presentasi besar; topik itu masuk sistem rewriting Knuth–Bendix di teori grup komputasional.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.B–5.C. Mengasah keterampilan manipulasi kata sebelum masuk ke permukaan kompak di Bab 14–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan batas atas |G| ≤ N lalu langsung mengklaim |G| = N tanpa menunjukkan batas bawah (bisa saja grupnya runtuh menjadi {1}).</p>

  </details>

  <details>
  <summary><h3>E. Presentasi tak-berhingga dan masalah kata sebagai batas teoritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan sekilas keterbatasan algoritma dalam teori presentasi grup, termasuk presentasi Baumslag–Solitar dan ketakterpecahan masalah kata. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Grup Baumslag–Solitar BS(m, n) = ⟨a, b | ab^m a⁻¹ = b^n⟩; pernyataan masalah kata (word problem), masalah konjugasi, dan masalah isomorfisme (Dehn, 1911).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah kata Dehn: diberikan presentasi berhingga ⟨S | R⟩ dan kata w ∈ F(S), putuskan secara algoritmik apakah w ∈ ⟨⟨R⟩⟩ (yakni w = 1 di grup). Teorema Novikov–Boone menyatakan terdapat presentasi berhingga yang masalah katanya tak-terpecahkan (Lyndon &amp; Schupp 2001 Bab IV &amp; V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi kewajaran saat menghadapi presentasi sulit: (1) periksa apakah grupnya abelian, bebas, berhingga kecil, atau permukaan (semua punya masalah kata terpecahkan); (2) bila tidak langsung terlihat trivial, gunakan representasi linier atau kuosien berhingga sebagai penguji negatif (jika φ(w) ≠ 1 maka w ≠ 1); (3) jangan berharap ada algoritma universal untuk semua presentasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada BS(1, 2) = ⟨a, b | aba⁻¹ = b²⟩, peta a ↦ [[2,0],[0,1]], b ↦ [[1,1],[0,1]] ke GL₂(ℚ) memenuhi aba⁻¹ = [[2,0],[0,1]][[1,1],[0,1]][[1/2,0],[0,1]] = [[1,2],[0,1]] = b², yang membuktikan bahwa b^k ≠ 1 untuk semua k ≠ 0. Latihan: Periksa apakah peta matriks yang sama dapat disesuaikan untuk membuktikan BS(1, 3) = ⟨a, b | aba⁻¹ = b³⟩ tak-trivial dan memuat elemen berorde tak-berhingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema Novikov–Boone atau teorema Higman embedding; cukup menyatakan posisinya sebagai batas teoritis presentasi grup.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.A–5.D. Menutup Bab 5 dan memotivasi invarian terhitung seperti abelisasi pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji apakah kata w trivial hanya dengan membatasi panjang kata reduksi sementara (kata trivial dapat membengkak sangat besar sebelum menyusut).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Homomorfisme, Abelisasi, dan Transformasi Tietze</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan dua alat kerja pokok untuk memanipulasi dan menganalisis presentasi grup: abelisasi sebagai invarian linier yang mudah dihitung, serta empat transformasi Tietze yang menjaga kelas isomorfisme presentasi.</p>

  <details>
  <summary><h3>A. Subgrup komutator [G, G] dan kuosien abelisasi G^{ab}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan subgrup komutator dan menunjukkan sifat universal abelisasi sebagai kuosien abelian terbesar dari sebuah grup. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Komutator [g, h] = ghg⁻¹h⁻¹; subgrup komutator [G, G]; abelisasi G^{ab} = G / [G, G]; peta proyeksi π: G ↠ G^{ab}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subgrup komutator [G, G] adalah subgrup yang dibangkitkan oleh semua [g, h] = ghg⁻¹h⁻¹ (g, h ∈ G). [G, G] selalu normal di G, G^{ab} = G/[G, G] selalu abelian, dan setiap homomorfisme φ: G → A ke grup abelian A terfaktor secara unik melalui π: G ↠ G^{ab}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur membuktikan sifat universal abelisasi: (1) untuk sembarang g, h ∈ G, hitung φ([g, h]) = φ(g)φ(h)φ(g)⁻¹φ(h)⁻¹ = 1_A karena A abelian; (2) simpulkan [G, G] ⊆ ker(φ); (3) terapkan teorema isomorfisme pertama untuk memperoleh φ̄: G^{ab} → A yang unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S₃, elemen komutator [(12), (123)] = (12)(123)(12)(132) = (123) sehingga A₃ ⊆ [S₃, S₃]. Karena S₃/A₃ ≅ ℤ₂ abelian, [S₃, S₃] = A₃ dan S₃^{ab} ≅ ℤ₂. Untuk grup bebas F_n, F_n^{ab} ≅ ℤ^n. Latihan: Hitung abelisasi D₄^{ab} dan Q₈^{ab} lalu jelaskan mengapa keduanya isomorfik meskipun D₄ ≇ Q₈.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema struktur grup abelian berhingga/terbangkit berhingga secara lengkap dirujuk ke Buku 15 (Aljabar Linear &amp; Modul).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5.B. Diperlukan untuk menghitung abelisasi dari presentasi di Subbab 6.B dan grup pokok permukaan di Bab 14–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa himpunan semua komutator {[g, h]} sendiri sudah merupakan subgrup (padahal secara umum perlu diambil subgrup yang dibangkitkannya).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung abelisasi langsung dari presentasi ⟨S | R⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun metode matriks relasi untuk menghitung abelisasi ⟨S | R⟩^{ab} sebagai kuosien grup abelian bebas ℤ^{|S|}. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Eksponen total pembangkit s dalam relator r; matriks relasi M berukuran |R| × |S| atas ℤ; penyederhanaan lewat operasi baris/kolom elementer (bentuk normal Smith).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G = ⟨s₁, …, s_n | r₁, …, r_m⟩, maka G^{ab} ≅ ℤ^n / ⟨v₁, …, v_m⟩, dengan v_i = (e_{i1}, …, e_{in}) ∈ ℤ^n dan e_{ij} adalah jumlah semua eksponen s_j yang muncul dalam relator r_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur matriks: (1) daftarkan pembangkit sebagai kolom (s₁, …, s_n); (2) untuk tiap relator r_i, jumlahkan pangkat tiap s_j (abaikan urutan huruf karena komutatif); (3) susun matriks M ∈ M_{m×n}(ℤ); (4) terapkan operasi baris dan kolom unimodular (tukar, kalikan −1, tambah kelipatan bulat) hingga diperoleh matriks diagonal diag(d₁, …, d_k, 0, …, 0); (5) baca G^{ab} ≅ ℤ_{d₁} ⊕ ⋯ ⊕ ℤ_{d_k} ⊕ ℤ^{n−k} (abaikan ℤ₁ = {0}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung abelisasi grup simpul trefoil G = ⟨a, b | a²b⁻³ = 1⟩: matriks M = [2  −3]. Operasi kolom: C₂ ← C₂ + C₁ menghasilkan [2  −1]; tukar dan balik tanda → [1  2]; C₂ ← C₂ − 2C₁ → [1  0]. Jadi G^{ab} ≅ (ℤ/1ℤ) ⊕ ℤ ≅ ℤ. Untuk botol Klein K dengan ⟨a, b | abab⁻¹ = 1⟩: jumlah eksponen a = 2, b = 0, sehingga M = [2  0] dan π₁(K)^{ab} ≅ ℤ₂ ⊕ ℤ. Latihan: Hitung abelisasi G = ⟨a, b, c | a²b³ = 1, b⁶c⁻² = 1, a⁴c⁻² = 1⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian umum keunikan bentuk normal Smith dirujuk ke teori modul atas PID (Buku 15); di sini cukup prosedur reduksi matriks bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.A dan Bab 5.A. Dipakai langsung untuk menghitung H₁(Σ) di Bab 14–16 dan membedakan grup di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memindahkan relator ke satu sisi (u v⁻¹ = 1) sehingga salah tanda ketika menjumlahkan eksponen variabel.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan abelisasi dengan grup homologi pertama H₁(X)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat fakta jembatan (teorema Hurewicz dimensi 1) bahwa abelisasi grup pokok meramalkan H₁(X) tanpa memasuki pembuktian homologi penuh. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Teorema Hurewicz dimensi 1: H₁(X; ℤ) ≅ π₁(X, x₀)^{ab} untuk X terhubung jalan; interpretasi geometris sebagai kehilangan urutan gelung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang X yang terhubung jalan, π₁(X, x₀)^{ab} isomorfik dengan grup homologi singular pertama H₁(X; ℤ) (Hatcher 2002 Teorema 2A.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemanfaatan lintas bab: (1) hitung presentasi π₁(X) via Seifert–van Kampen; (2) jalankan algoritma matriks relasi Subbab 6.B untuk memperoleh π₁(X)^{ab}; (3) baca peringkat bagian bebas sebagai bilangan Betti pertama β₁(X) dan faktor siklik hingga sebagai torsi homologi pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bidang proyektif real ℝP² dengan π₁(ℝP²) = ⟨a | a² = 1⟩ ≅ ℤ₂, diperoleh H₁(ℝP²) ≅ ℤ₂ (murni torsi). Untuk permukaan terorientasi genus g, relator ∏[a_i, b_i] memiliki eksponen total nol untuk semua huruf, sehingga H₁(Σ_g) ≅ ℤ^{2g} (β₁ = 2g). Latihan: Bandingkan H₁(T²), H₁(K), dan H₁(ℝP² # ℝP²); tunjukkan bahwa dua ruang terakhir memiliki abelisasi identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi rantai singular, batas ∂, dan bukti penuh teorema Hurewicz sepenuhnya menjadi milik cabang Homologi (Buku 31–33).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.B. Menjelaskan hubungan buku ini dengan Buku 29–33 secara transparan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa π₁(X)^{ab} menentukan π₁(X) secara lengkap (contoh tandingan: grup trefoil vs S¹ yang sama-sama berabelisasi ℤ).</p>

  </details>

  <details>
  <summary><h3>D. Empat transformasi Tietze untuk memodifikasi presentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan empat operasi dasar Tietze (T1, T2, T3, T4) dan membuktikan bahwa semuanya menjaga kelas isomorfisme grup yang dipresentasikan. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>T1 (tambah relator konsekuensi), T2 (hapus relator konsekuensi), T3 (tambah pembangkit baru beserta relasi definisinya), T4 (hapus pembangkit terdefinisi dengan substitusi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi pada ⟨S | R⟩: T1 menambah r ∈ ⟨⟨R⟩⟩ ke R; T2 menghapus r ∈ ⟨⟨R \ {r}⟩⟩; T3 menambah y ∉ S dan relator y⁻¹w (w ∈ F(S)); T4 menghapus y ∈ S dan relator y⁻¹w (w ∈ F(S \ {y})) lalu mengganti semua y di R \ {y⁻¹w} dengan w.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyederhanakan presentasi secara sah: (1) cari relator berpola y = w dengan y hanya muncul linear sekali di relator tersebut; (2) substitusikan w untuk y di seluruh relator lain (T1/T2); (3) hapus y dan relator y⁻¹w (T4); (4) ulangi hingga tidak ada pembangkit yang dapat dieliminasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan G = ⟨a, b, c | ab = c, bc = a, c² = 1⟩: pakai T4 untuk menghapus c dengan substitusi c = ab → ⟨a, b | bab = a, abab = 1⟩. Dari bab = a diperoleh b(ab) = a ⇒ abab = a² = 1, sehingga relator kedua berubah menjadi a² = 1. Latihan: Gunakan langkah T1–T4 secara berurutan untuk menunjukkan ⟨a, b | a²b⁻¹ = 1, b³a⁻¹ = 1⟩ ≅ ℤ₅.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Tietze penuh (setiap dua presentasi berhingga dari grup isomorfik terhubung oleh barisan berhingga T1–T4) dibahas di Subbab 6.E dan dirujuk ke Lyndon &amp; Schupp (2001) Bab II.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.A–5.C. Menjadi mesin aljabar utama penyederhanaan pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus pembangkit y menggunakan relator y⁻¹w padahal w masih mengandung huruf y sendiri.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan teorema Tietze dan batas algoritmiknya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pernyataan teorema Tietze sebagai jembatan konseptual antara presentasi berbeda, serta mengapa ia tidak otomatis menghasilkan algoritma penyederhanaan. (Lyndon & Schupp, 2001; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Ekivalensi Tietze; karakterisasi isomorfisme dua presentasi berhingga; ketiadaan batas panjang barisan operasi Tietze.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua presentasi berhingga ⟨S₁ | R₁⟩ dan ⟨S₂ | R₂⟩ merepresentasikan grup yang isomorfik jika dan hanya jika salah satunya dapat diubah menjadi yang lain melalui barisan berhingga transformasi Tietze T1–T4 (Lyndon &amp; Schupp 2001 Bab II §2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bukti konseptual (arah isomorfisme ⇒ Tietze): (1) asumsikan S₁ ∩ S₂ = ∅; (2) untuk tiap t ∈ S₂ nyatakan citra φ⁻¹(t) sebagai kata w_t ∈ F(S₁) lalu tambahkan (t, t⁻¹w_t) via T3; (3) tambahkan semua relator R₂ sebagai konsekuensi via T1; (4) secara simetris, nyatakan s ∈ S₁ sebagai kata v_s ∈ F(S₂) dan tambahkan s⁻¹v_s via T1; (5) hapus semua relator R₁ via T2 lalu hapus semua s ∈ S₁ via T4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan arah bukti di atas pada G₁ = ⟨a | a⁴ = 1⟩ dan G₂ = ⟨b | b⁴ = 1⟩ dengan φ(a) = b³: tambah b beserta b⁻¹a³ (T3) → ⟨a, b | a⁴ = 1, b = a³⟩; tambah b⁴ = 1 (T1, karena a¹² = (a⁴)³ = 1); tambah a = b³ (T1, karena b³ = a⁹ = a); hapus a⁴ = 1 (T2); hapus a beserta a = b³ (T4) → tersisa ⟨b | b⁴ = 1⟩. Latihan: Tuliskan barisan Tietze eksplisit untuk mengubah ⟨a | a = 1⟩ menjadi ⟨b | b² = 1, b³ = 1⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyediakan perangkat lunak penyederhanaan otomatis; penekanan pada keterampilan verifikasi tangan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.D. Mengakhiri blok fondasi aljabar (Bab 2–6) sebelum masuk ke teorema utama Seifert–van Kampen (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa penyederhanaan Tietze selalu menuntut penurunan jumlah pembangkit |S| di setiap langkah (faktanya kadang harus menambah pembangkit sementara via T3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teorema Seifert–van Kampen: Pernyataan dan Bukti Skematis</h2></summary>

<p><strong>Catatan:</strong> Bab inti buku ini menyajikan teorema Seifert–van Kampen secara formal dalam bentuk pushout (amalgamasi), lalu membedah dua bagian buktinya secara lengkap: surjektivitas melalui subdivisi gelung dan ketunggalan/injektivitas melalui subdivisi persegi homotopi.</p>

  <details>
  <summary><h3>A. Pernyataan formal teorema untuk dua himpunan terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan pernyataan lengkap teorema Seifert–van Kampen beserta seluruh hipotesis topologis dan kesimpulan pushout aljabarnya. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Hipotesis: X = U ∪ V; U, V terbuka; U, V, dan U ∩ V terhubung jalan (path-connected); x₀ ∈ U ∩ V. Kesimpulan: Ψ: π₁(U, x₀) ∗_{π₁(U∩V, x₀)} π₁(V, x₀) → π₁(X, x₀) adalah isomorfisme.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan diagram inklusi i_U: U ↪ X, i_V: V ↪ X, j_U: U ∩ V ↪ U, j_V: U ∩ V ↪ V dengan x₀ ∈ U ∩ V. Jika U, V, U ∩ V terbuka dan terhubung jalan, maka homomorfisme kanonik Ψ: π₁(U, x₀) ∗_{π₁(U∩V, x₀)} π₁(V, x₀) → π₁(X, x₀) yang diinduksi oleh (i_U)_* dan (i_V)_* adalah isomorfisme (Hatcher 2002 Teorema 1.20; Munkres 2000 Teorema 70.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa sebelum menerapkan teorema: (1) pastikan X = U ∪ V benar-benar meliputi seluruh X; (2) verifikasi U dan V terbuka dalam topologi X (otomatis U ∩ V terbuka); (3) verifikasi U, V, dan U ∩ V masing-masing tak-kosong dan terhubung jalan; (4) pastikan x₀ ∈ U ∩ V; (5) susun presentasi masing-masing dan bentuk pushout.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bola S² = {x ∈ ℝ³ : ‖x‖ = 1} dengan U = S² \ {(0,0,1)}, V = S² \ {(0,0,−1)}, x₀ = (1,0,0): (1) U ∪ V = S²; (2) keduanya komplemen titik sehingga terbuka; (3) U ≅ ℝ², V ≅ ℝ², U ∩ V ≅ S¹ × ℝ semuanya terhubung jalan; (4) π₁(U) = π₁(V) = {1}, π₁(U ∩ V) ≅ ℤ. Kesimpulan: π₁(S²) ≅ {1} ∗_ℤ {1} = {1}. Latihan: Periksa semua 5 syarat untuk torus T² = U ∪ V dengan U = T² \ {p} dan V = cakram terbuka sekitar p.</p>

  <h4>Batas Cakupan</h4>
  <p>Versi multihimpunan terbuka dibahas di Bab 9; versi grupoid fundamental untuk irisan tak-terhubung disebut sekilas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 1, Bab 3 (pushout), dan Bab 1.D (Lebesgue). Diuraikan buktinya pada Subbab 7.B–7.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan irisan tertutup A ∩ B tanpa menjamin adanya perluasan terbuka yang terdeformasi-retraksi ke A, B, dan A ∩ B.</p>

  </details>

  <details>
  <summary><h3>B. Langkah 1: Eksistensi homomorfisme Ψ dan pembuktian surjektivitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa peta Ψ: π₁(U) ∗_{π₁(U∩V)} π₁(V) → π₁(X) terdefinisi baik dan setiap kelas gelung di π₁(X, x₀) masuk dalam citranya. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Komutativitas (i_U)_* ∘ (j_U)_* = (i_V)_* ∘ (j_V)_*; pemecahan gelung γ = γ₁ ∗ ⋯ ∗ γ_m; lintasan penghubung α_k dari x₀ ke titik bagi γ(t_k) di dalam U ∩ V.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap partisi 0 = t₀ &lt; t₁ &lt; ⋯ &lt; t_m = 1 dengan γ([t_{k−1}, t_k]) termuat di A_k ∈ {U, V}, apabila titik bagi γ(t_k) ∈ U ∩ V (gabungkan subselang bersebelahan bertipe sama), pilih lintasan α_k di U ∩ V dari x₀ ke γ(t_k) (α₀ = α_m = c_{x₀}). Maka γ ≃ (α₀ ∗ γ₁ ∗ ᾱ₁) ∗ (α₁ ∗ γ₂ ∗ ᾱ₂) ∗ ⋯ ∗ (α_{m−1} ∗ γ_m ∗ ᾱ_m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembuktian surjektivitas: (1) pastikan Ψ terdefinisi baik lewat sifat universal pushout (Bab 3.B); (2) ambil sembarang gelung γ berbasis x₀ di X; (3) terapkan subdivisi Lebesgue (Subbab 1.D) dan gabungkan potongan bertetangga yang sama-sama di U atau di V sehingga setiap titik sambungan γ(t_k) berada di U ∩ V; (4) sisipkan ᾱ_k ∗ α_k ≃ c_{γ(t_k)} di tiap sambungan dengan α_k ⊂ U ∩ V; (5) tiap faktor [α_{k−1} ∗ γ_k ∗ ᾱ_k] adalah elemen π₁(U, x₀) atau π₁(V, x₀), sehingga [γ] ∈ im(Ψ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan γ pada S² = U ∪ V dipecah menjadi γ₁ di U (dari x₀ = (1,0,0) ke q = (0,1,0)), γ₂ di V (dari q ke r = (−1,0,0)), dan γ₃ di U (dari r kembali ke x₀). Karena U ∩ V ≅ S¹ × ℝ terhubung jalan, selalu ada lintasan α₁, α₂ di dalam U ∩ V yang menghubungkan x₀ ke q dan r, sehingga faktorisasi sah. Latihan: Tunjukkan bahwa pada faktorisasi 3 potong dengan α₀ = α₃ = c_{x₀}, penyisipan ᾱ₁ ∗ α₁ dan ᾱ₂ ∗ α₂ tidak mengubah kelas homotopi gelung γ.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan keberadaan Ψ dan surjektivitas; langkah injektivitas memerlukan homotopi 2-dimensi yang dibahas di Subbab 7.C–7.D.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.A dan Subbab 1.D. Membangun paruh pertama bukti isomorfisme Seifert–van Kampen.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih lintasan penghubung α_k hanya di dalam X (bukan di dalam U ∩ V), sehingga gagal memastikan α_{k−1} ∗ γ_k ∗ ᾱ_k seluruhnya di dalam A_k.</p>

  </details>

  <details>
  <summary><h3>C. Langkah 2: Pemecahan homotopi persegi [0, 1]² menjadi sel kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan lema bilangan Lebesgue versi 2-dimensi pada persegi [0, 1]² untuk memecah homotopi F antar dua gelung menjadi kisi persegi kecil yang masing-masing masuk ke U atau V. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Homotopi relatif ujung F: [0, 1] × [0, 1] → X; kisi m × n dengan subpersegi R_{i,j} = [s_{i−1}, s_i] × [t_{j−1}, t_j]; diameter diagonal √(Δs² + Δt²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena [0, 1]² kompak, kover terbuka {F⁻¹(U), F⁻¹(V)} memiliki bilangan Lebesgue δ &gt; 0. Pilih m, n &gt; √2/δ sehingga diameter tiap subpersegi R_{i,j} kurang dari δ; maka setiap F(R_{i,j}) seluruhnya termuat di U atau di V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyusun jaring homotopi: (1) bagi [0, 1] × [0, 1] menjadi kisi persegi seragam berukuran m × n dengan diameter &lt; δ; (2) beri label tiap sel R_{i,j} dengan U atau V; (3) perhatikan bahwa pada setiap rusuk bersama antara sel berlabel U dan sel berlabel V, citra F(rusuk) masuk ke U ∩ V; (4) pada setiap titik sudut yang bersinggungan dengan sel U dan sel V, citra F(sudut) berada di U ∩ V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan sebuah homotopi F(s, t) memiliki bilangan Lebesgue δ = 0,25. Karena diameter persegi berukuran 1/m × 1/m adalah √2/m, syarat √2/m &lt; 0,25 menghasilkan m &gt; 4√2 ≈ 5,66, sehingga cukup m = n = 6 (36 sel kecil). Untuk sudut kisi (s_i, t_j) yang seluruh 4 sel sekitarnya berlabel U, F(s_i, t_j) hanya perlu di U (bukan harus U ∩ V). Latihan: Hitung ukuran kisi persegi minimal n × n jika bilangan Lebesgue untuk homotopi F adalah δ = 0,1.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk kover terbuka umum dengan 3+ himpunan (Bab 9), dipakai trik penggeseran sedikit sisi vertikal (staggering) agar tiap titik sudut maksimal berbatasan dengan 3 sel (Hatcher 2002 hal. 44).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.B. Digunakan langsung untuk menyelesaikan bukti injektivitas pada Subbab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan syarat panjang sisi 1/m &lt; δ alih-alih diameter diagonal √2/m &lt; δ sehingga ada sel yang ujungnya bocor keluar dari U atau V.</p>

  </details>

  <details>
  <summary><h3>D. Langkah 3: Pembuktian injektivitas melalui pergeseran sel demi sel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pembuktian teorema Seifert–van Kampen dengan menunjukkan bahwa faktorisasi dua gelung homotopis memberikan elemen sama di dalam produk bebas beramalgamasi. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Faktorisasi dasar dari baris ke baris pada kisi; hubungan kesetaraan di P = π₁(U) ∗_{π₁(U∩V)} π₁(V); kebebasan pilihan lintasan penghubung α_k.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan P = π₁(U, x₀) ∗_{π₁(U∩V, x₀)} π₁(V, x₀). Definisikan faktorisasi sebuah gelung γ sebagai barisan (f₁, …, f_k) dengan f_i lintasan di A_i ∈ {U, V} dan f₁ ∗ ⋯ ∗ f_k = γ. Elemen terkait di P adalah Φ(f₁, …, f_k) = [α₀ f₁ ᾱ₁] ⋯ [α_{k−1} f_k ᾱ_k] ∈ P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian ketunggalan dan injektivitas (Munkres 2000 §70; Hatcher 2002 §1.2): (1) tunjukkan Φ tidak bergantung pada pilihan lintasan penghubung α_i di U ∩ V (mengganti α_i dengan β_i menyisipkan [α_i β̄_i] ∈ π₁(U ∩ V), yang bernilai sama di q₁ dan q₂); (2) tunjukkan menggeser melintasi satu sel persegi R_{i,j} (yang seluruhnya di U atau V) tidak mengubah nilai di P karena batas sel tersebut homotopis trivial di dalam U (atau V); (3) ulangi melintasi semua baris dari t = 0 ke t = 1 sehingga faktorisasi γ₀ dan γ₁ sama nilainya di P.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau satu sel persegi R dengan 4 sisi: bawah a, kanan b, atas c, kiri d (sehingga a ∗ b ≃ d ∗ c di dalam U). Misalkan titik sudut dihubungkan ke x₀ oleh α₀, α₁, α₂, α₃ di U ∩ V (jika sudutnya di perbatasan U ∩ V). Di dalam grup P, nilai bawah-kanan adalah [α₀ a ᾱ₁][α₁ b ᾱ₂] = [α₀ (a ∗ b) ᾱ₂], dan nilai kiri-atas adalah [α₀ d ᾱ₃][α₃ c ᾱ₂] = [α₀ (d ∗ c) ᾱ₂]. Karena R ⊂ U, a ∗ b ≃ d ∗ c di U, maka keduanya identik di π₁(U) dan otomatis identik di P. Latihan: Buktikan langkah (1) secara eksplisit saat α_i diganti oleh β_i di titik sudut yang terletak di dalam U ∩ V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti versi grupoid (Ronald Brown) untuk irisan tak-terhubung; kasus irisan tak-terhubung cukup dibahas sebagai batasan pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.C dan Subbab 3.B. Melengkapi pembuktian formal teorema utama buku ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengecekan independensi pilihan lintasan α_i atau menganggap perubahan satu lintasan bebas tanpa syarat α_i β̄_i berada di U ∩ V.</p>

  </details>

  <details>
  <summary><h3>E. Contoh aplikasi pertama: π₁(S^n) = {1} untuk semua n ≥ 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema Seifert–van Kampen yang baru dibuktikan untuk menunjukkan secara cepat bahwa semua bola berdimensi tinggi terhubung sederhana. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Bola n-dimensi S^n ⊂ ℝ^{n+1}; proyeksi stereografis U = S^n \ {N} ≅ ℝ^n, V = S^n \ {S} ≅ ℝ^n; keterhubungan jalan U ∩ V ≅ S^{n−1} × ℝ untuk n ≥ 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 2, S^n = U ∪ V dengan U = S^n \ {N}, V = S^n \ {S}, dan U ∩ V ≅ S^{n−1} × (−1, 1). Karena n − 1 ≥ 1, S^{n−1} terhubung jalan; maka U ∩ V terhubung jalan, sehingga π₁(S^n) ≅ {1} ∗_{π₁(U∩V)} {1} = {1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aplikasi: (1) gunakan proyeksi stereografis untuk mengonfirmasi U ≅ ℝ^n dan V ≅ ℝ^n; (2) periksa keterhubungan jalan S^{n−1}: benar untuk n − 1 ≥ 1 (n ≥ 2); (3) perhatikan mengapa argumen gagal pada n = 1 (karena S⁰ = {−1, +1} tidak terhubung jalan); (4) terapkan Subbab 3.C (pushout dengan dua faktor trivial adalah trivial).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada S³ ⊂ ℝ⁴, ambil N = (0,0,0,1) dan S = (0,0,0,−1). Titik pangkal x₀ = (1,0,0,0) ∈ U ∩ V. Proyeksi stereografis dari N memetakan U homeomorfik ke ℝ³ yang konveks (dapat dikerutkan), jadi π₁(U, x₀) = {1}. Begitu pula π₁(V, x₀) = {1}. Irisan U ∩ V homeomorfik dengan S² × ℝ yang terhubung jalan. Oleh karena itu π₁(S³, x₀) = {1}. Latihan: Jelaskan secara geometris di mana letak kegagalan langkah yang sama saat n = 1 (lingkaran S¹).</p>

  <h4>Batas Cakupan</h4>
  <p>Grup homotopi tinggi π_k(S^n) (k ≥ 2) tidak dapat dihitung dengan Seifert–van Kampen dan berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.A–7.D. Akan dipakai sebagai bahan baku komputasi bola dan penempelan sel di Bab 12 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyimpulkan π_k(S^n) = {1} untuk k ≥ 2 dengan alasan yang sama, padahal π₃(S²) ≅ ℤ.</p>

  </details>

  <details>
  <summary><h3>F. Interpretasi praktis menggunakan lingkungan terbuka yang mengerut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan jembatan operasional agar dekomposisi kompleks sel/ruang tertutup A, B dapat diubah menjadi dekomposisi terbuka U, V yang memenuhi hipotesis teorema. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Deformasi-retraksi U → A, V → B, dan U ∩ V → A ∩ B; kerah (collar neighborhood); aturan praktis menempelkan poligon/CW.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X = A ∪ B dengan A, B tertutup, namun terdapat lingkungan terbuka U ⊇ A dan V ⊇ B sedemikian hingga A adalah retrak deformasi kuat U, B dari V, dan A ∩ B dari U ∩ V, maka π₁(X) ≅ π₁(A) ∗_{π₁(A∩B)} π₁(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perluasan terbuka standar: (1) mulai dari potongan tertutup yang mudah dilihat secara geometris (mis. dua lingkaran bersentuhan di x₀); (2) perbesar sedikit tiap potongan ke dalam tetangganya menggunakan busur/cakram terbuka kecil; (3) pastikan perluasan tersebut dapat dikerutkan kembali (deformasi-retraksi) ke potongan asal dan irisannya; (4) terapkan Seifert–van Kampen pada (U, V) lalu ganti grup pokok U, V, U ∩ V oleh A, B, A ∩ B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang angka delapan X = A ∪ B (dua lingkaran A, B yang hanya berpotongan di x₀), himpunan A dan B tidak terbuka dan A ∩ B = {x₀} bukan lingkungan terbuka. Perluas menjadi U = A ∪ (busur terbuka sepanjang ε di B dekat x₀) dan V = B ∪ (busur terbuka sepanjang ε di A dekat x₀). Jelas U ≃ A ≅ S¹, V ≃ B ≅ S¹, dan U ∩ V berupa palang silang terbuka yang dapat dikerutkan ke {x₀}. Maka π₁(X) ≅ ℤ ∗_{1} ℤ = F₂. Latihan: Gambarkan perluasan terbuka U dan V untuk bola S² yang ditempelkan satu cakram khatulistiwa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat umum lingkungan retrak (NDR-pair) secara penuh; contoh formal retrak CW dirujuk ke Hatcher (2002) Lampiran A.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.A dan deformasi-retraksi (Buku 24). Menjadi teknik standar untuk Bab 10, 12, 14, dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menerapkan teorema pada A, B tertutup tanpa memeriksa apakah keduanya memiliki lingkungan terbuka yang cocok (misalnya gagal pada Anting Hawaii).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Peran Syarat Keterbukaan dan Keterhubungan Jalan Irisan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji ketajaman setiap hipotesis teorema Seifert–van Kampen melalui contoh nyata dan contoh tandingan klasik: kegagalan bila irisan tak-terhubung jalan, bila potongan tidak terbuka, atau bila titik pangkal tak-dijaga.</p>

  <details>
  <summary><h3>A. Mengapa irisan kosong atau tak-terhubung jalan mematahkan teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara konkret bagaimana ketidak-terhubungan jalan U ∩ V menghancurkan kesimpulan pushout meskipun U dan V masing-masing dapat dikerutkan. (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Komponen jalan U ∩ V; hilangnya lintasan α_k; contoh klasik lingkaran S¹ = (S¹ \ {−1}) ∪ (S¹ \ {1}).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada S¹ = U ∪ V dengan U = S¹ \ {−1} ≅ ℝ dan V = S¹ \ {1} ≅ ℝ, diperoleh U ∩ V = S¹ \ {−1, 1} yang memiliki tepat dua komponen jalan (busur atas dan busur bawah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis kegagalan: (1) hitung π₁(U) = {1} dan π₁(V) = {1}; (2) jika seseorang tetap menerapkan rumus pushout pada komponen x₀ = i, prediksi rumus adalah {1} ∗_{1} {1} = {1}; (3) bandingkan dengan fakta sebenarnya π₁(S¹) ≅ ℤ ≠ {1}; (4) tunjukkan celah: gelung penuh e^{2πit} berpindah dari busur atas ke busur bawah melalui titik ±1 yang tidak dapat dihubungkan di dalam U ∩ V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil gelung γ(t) = e^{2πit} pada S¹ dengan x₀ = i ∈ busur atas. Pecah γ menjadi γ₁ (di U dari i ke −i melewati +1) dan γ₂ (di V dari −i ke i melewati −1). Untuk membentuk faktorisasi [γ₁ ∗ ᾱ] · [α ∗ γ₂], diperlukan lintasan α di U ∩ V dari x₀ = i ke −i, yang mustahil ada karena −i berada di busur bawah. Latihan: Cari satu pasangan terbuka lain pada torus T² yang keduanya terhubung sederhana namun gagal memenuhi teorema Seifert–van Kampen karena irisannya terputus.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan mekanisme kegagalan pada teorema klasik; perbaikan menggunakan grupoid fundamental dirujuk sekilas pada Subbab 8.E.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7.A–7.B. Mencegah kesalahan penggunaan teorema pada dekomposisi melingkar (seperti S¹ dan silinder).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa π₁(U ∩ V, x₀) = {1} sudah cukup untuk menghasilkan produk bebas tanpa mengecek apakah U ∩ V hanya punya satu komponen jalan.</p>

  </details>

  <details>
  <summary><h3>B. Syarat keterbukaan versus penutup tertutup: Anting Hawaii</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan contoh klasik Anting Hawaii untuk membuktikan bahwa syarat keterbukaan (atau keberadaan lingkungan retrak) bersifat esensial. (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Anting Hawaii ℍ = ⋃_{n=1}^∞ C_n dengan C_n = {(x, y) ∈ ℝ² : (x − 1/n)² + y² = 1/n²}; titik akumulasi p = (0, 0); pemisahan ganjil-genap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ℍ = A ∪ B dengan A = ⋃_{k=1}^∞ C_{2k−1} dan B = ⋃_{k=1}^∞ C_{2k}, keduanya tertutup di ℍ dan A ∩ B = {(0, 0)} terhubung jalan, namun tidak ada lingkungan terbuka U ⊇ A dan V ⊇ B yang terdeformasi-retraksi ke A dan B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi kasus Anting Hawaii: (1) perhatikan bahwa pada ℍ setiap lingkungan terbuka titik pangkal p = (0, 0) memuat bola B((0,0), ε) sehingga sudah mencakup seluruh lingkaran C_n dengan diameter 2/n &lt; ε; (2) akibatnya setiap lingkungan terbuka U dari A memuat tak-berhingga lingkaran genap dari B; (3) maka π₁(U) ≇ π₁(A) dan argumen perluasan terbuka Subbab 7.F gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ε = 0,05, bola terbuka B((0,0), 0,05) di ℝ² memuat penuh setiap lingkaran C_n dengan 2/n &lt; 0,05, yaitu n ≥ 41 (termasuk C₄₂, C₄₄, C₄₆, … dari B!). Bahkan π₁(ℍ) tak-terhitung (Hatcher 2002 Contoh 1.25). Latihan: Jelaskan mengapa pada pemisahan X = C₁ ∪ (⋃_{n≥2} C_n) perluasan terbuka U dan V masih bisa dibuat, berbeda dengan pemisahan ganjil-genap.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh bahwa π₁(ℍ) tak-terhitung dan bukan grup bebas tidak dikerjakan di sini (dirujuk ke Hatcher 2002 Contoh 1.25 &amp; Buku 26).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.F. Melatih kepekaan membedakan ruang kompleks CW berdimensi lokal bagus dengan ruang patologis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim bahwa ℍ = A ∪ B selalu gagal untuk setiap dekomposisi, padahal memisahkan satu lingkaran terisolasi C₁ tetap dapat dilakukan secara sah.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa contoh lingkaran dengan busur tertutup juga harus hati-hati</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan antara kegagalan yang muncul karena topologi patologis dan kegagalan yang muncul karena pemilihan potongan yang terlalu sempit (mis. dua titik). (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Contoh dua setengah-lingkaran tertutup S¹ = A ∪ B; dua buah titik A ∩ B = {−1, +1}; perbedaan dengan dua potongan terbuka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika S¹ = A ∪ B dengan A = {e^{iθ} : 0 ≤ θ ≤ π} dan B = {e^{iθ} : π ≤ θ ≤ 2π}, maka A dan B keduanya tertutup dan dapat dikerutkan, serta A ∩ B = {−1, +1} terdiri atas 2 titik (tak-terhubung jalan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur memeriksa apakah potongan tertutup dapat diperbaiki: (1) periksa jumlah komponen jalan A ∩ B; (2) bila lebih dari 1 komponen, perluasan terbuka U dan V hanya akan memperbesar titik menjadi busur kecil yang tetap terputus (gagal syarat keterhubungan irisan); (3) bila 1 komponen, uji apakah ada retrak deformasi dari lingkungan terbuka U, V, U ∩ V ke A, B, A ∩ B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada S¹ = A ∪ B di atas, perluas A menjadi U = {e^{iθ} : −ε &lt; θ &lt; π + ε} dan B menjadi V = {e^{iθ} : π − ε &lt; θ &lt; 2π + ε} (dengan ε = 0,1). Walaupun sekarang U ≃ A dan V ≃ B terhubung jalan, irisan U ∩ V terdiri dari dua busur terbuka terpisah sekitar θ = 0 dan θ = π, sehingga tetap tidak memenuhi teorema klasik. Latihan: Cari dekomposisi dua cakram tertutup pada silinder S¹ × [0, 1] yang gagal dengan alasan sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan khusus dekomposisi dua potongan pada S¹ yang menghasilkan HNN-ekstensi dibahas sekilas di Subbab 8.E.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.A–8.B. Menegaskan perbedaan antara dua alasan kegagalan teorema.</p>

  <h4>Kesalahan umum</h4>
  <p>Berpikir bahwa menebalkan himpunan tertutup A, B menjadi terbuka U, V otomatis akan membuat irisannya menjadi terhubung jalan.</p>

  </details>

  <details>
  <summary><h3>D. Menangani ruang terputus dengan membatasi pada komponen jalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan aturan praktis ketika ruang X, U, atau V memiliki lebih dari satu komponen jalan dengan titik pangkal x₀ tetap. (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Komponen jalan yang memuat x₀; fakta π₁(X, x₀) hanya mendeteksi komponen jalan x₀; penghilangan komponen tak-terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang X sebarang dengan x₀ ∈ X, jika X₀ adalah komponen jalan X yang memuat x₀, maka inklusi X₀ ↪ X menginduksi isomorfisme π₁(X₀, x₀) ≅ π₁(X, x₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kerja pada ruang terputus: (1) identifikasi komponen jalan X₀ yang memuat x₀; (2) buang seluruh komponen lain dari X (tidak berpengaruh pada π₁(X, x₀)); (3) pastikan potongan U dan V yang dipilih di dalam X₀ tetap terhubung jalan beserta irisannya U ∩ V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan X = S² ⊔ T² dengan titik pangkal x₀ ∈ S². Maka π₁(X, x₀) = π₁(S², x₀) = {1}, sedangkan bila titik pangkal dipilih x₁ ∈ T², maka π₁(X, x₁) ≅ ℤ². Bila irisan U ∩ V memiliki dua komponen C₁ (memuat x₀) dan C₂ (tidak memuat x₀), jangan menyisipkan C₂ dalam π₁(U ∩ V, x₀) — dan ingat teorema Seifert–van Kampen tetap tidak berlaku. Latihan: Berikan contoh ruang terhubung X dengan U, V terbuka terhubung jalan di mana U ∩ V punya tepat 3 komponen jalan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan titik pangkal antar-komponen jalan (karena tidak ada lintasan penghubung antar-komponen).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.A. Mengaitkan peran titik pangkal x₀ dengan grupoid fundamental pada Subbab 8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung grup pokok ruang X tanpa menentukan di komponen jalan mana titik pangkal berada.</p>

  </details>

  <details>
  <summary><h3>E. Gambaran alternatif: teorema grupoid van Kampen (Brown)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan secara ringkas versi grupoid fundamental (Ronald Brown) yang mampu menghitung π₁(S¹) dari dua busur terbuka dengan irisan dua komponen. (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Grupoid fundamental Π₁(X, A) dengan himpunan titik pangkal A ⊆ X; kasus A = {+1, −1} pada S¹; keterkaitan dengan ekstensi HNN.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S¹ = U ∪ V dengan U ∩ V memiliki dua komponen jalan, pilih himpunan titik pangkal A = {x₀, x₁} dengan satu titik di tiap komponen U ∩ V. Maka Π₁(S¹, A) adalah pushout grupoid dari Π₁(U, A) dan Π₁(V, A) sepanjang Π₁(U ∩ V, A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ilustrasi alur perhitungan S¹ via grupoid: (1) pada U ∩ V (dua busur terpisah), tidak ada panah antara x₀ dan x₁, hanya identitas; (2) pada U (kontraktibel), ada tepat satu panah u: x₀ → x₁; (3) pada V (kontraktibel), ada tepat satu panah v: x₁ → x₀; (4) komposisi vu adalah gelung bebas di x₀ tanpa relasi tambahan, menghasilkan grup simpul Aut(x₀) = ⟨vu⟩ ≅ ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah ruang graf atau silinder dipecah menjadi dua potongan U, V terhubung sederhana yang irisannya memiliki k komponen jalan terhubung sederhana C₁, …, C_k, menambahkan k − 1 rusuk bebas menghasilkan produk bebas dengan F_{k−1}. Latihan: Bandingkan jumlah pembangkit yang muncul dari lingkaran S¹ (k = 2 → F₁ = ℤ) dengan graf theta Θ yang terdiri dari 2 simpul dihubungkan 3 busur (k = 3 → F₂ = ℤ ∗ ℤ).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya gambaran intuitif sebagai pelengkap konseptual; teori grupoid dan pembuktian Brown berada di luar cakupan utama buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.A–8.D. Membantu memahami kasus ekstrem tanpa meninggalkan ketelitian teorema klasik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan notasi grupoid dengan notasi pushout grup biasa sehingga menulis π₁(X, {x₀, x₁}) seolah-olah selalu berupa grup.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Versi Multihimpunan dan Dekomposisi Terbuka Berindeks</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperumum Seifert–van Kampen dari dua himpunan terbuka menjadi keluarga terbuka {U_α}_{α ∈ A} berhingga maupun tak-berhingga dengan syarat irisan ganda dan tripel terhubung jalan.</p>

  <details>
  <summary><h3>A. Pernyataan teorema untuk keluarga terbuka {U_α}_{α ∈ A}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan versi umum teorema Seifert–van Kampen (Hatcher Teorema 1.20) untuk keluarga terbuka {U_α} dengan semua irisan ganda dan tripel terhubung jalan. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Kover terbuka {U_α}_{α ∈ A} memuat x₀ ∈ U_α; irisan ganda U_α ∩ U_β dan irisan tripel U_α ∩ U_β ∩ U_γ terhubung jalan; homomorfisme Φ: ∗_α π₁(U_α, x₀) → π₁(X, x₀) dan subgrup normal N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan X = ⋃_{α ∈ A} U_α dengan setiap U_α terbuka, terhubung jalan, dan memuat x₀. (1) Jika semua U_α ∩ U_β terhubung jalan, maka Φ: ∗_α π₁(U_α, x₀) → π₁(X, x₀) surjektif. (2) Jika semua U_α ∩ U_β ∩ U_γ terhubung jalan, maka ker(Φ) = N, yaitu subgrup normal yang dibangkitkan oleh {ι_α(ω) ι_β(ω)⁻¹ : ω ∈ im(π₁(U_α ∩ U_β, x₀))} (Hatcher 2002 Teorema 1.20).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aplikasi versi multihimpunan: (1) periksa x₀ ∈ ⋂_α U_α; (2) periksa keterhubungan jalan semua U_α; (3) periksa semua irisan ganda U_α ∩ U_β (untuk surjektivitas); (4) periksa semua irisan tripel U_α ∩ U_β ∩ U_γ (untuk ketunggalan/kernel N); (5) bentuk kuosien (∗_α π₁(U_α)) / N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus khusus dua himpunan A = {1, 2}: irisan ganda hanya U₁ ∩ U₂, dan irisan tripel hanya mengulang U₁ ∩ U₂ (karena 2 indeks pasti berulang), sehingga langsung kembali ke pernyataan pushout Bab 7.A. Untuk baji 3 lingkaran S¹ ∨ S¹ ∨ S¹ dengan x₀ di titik baji, ambil U_i = S¹_i ∪ (busur terbuka kecil dari dua lingkaran lainnya); semua U_i ∩ U_j = U₁ ∩ U₂ ∩ U₃ berupa bintang terbuka (dapat dikerutkan), sehingga π₁ = ℤ ∗ ℤ ∗ ℤ = F₃. Latihan: Verifikasi syarat irisan ganda dan tripel pada kover 3 himpunan terbuka S² = U₁ ∪ U₂ ∪ U₃ yang masing-masing memuat kutub selatan dan utara.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus di mana tidak semua U_α memuat titik pangkal yang sama x₀ (untuk itu perlu penggabungan induktif atau pohon rentang).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7.A–7.D. Menjadi kunci pembuktian jumlah baji berhingga maupun tak-berhingga di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengecekan irisan tripel U_α ∩ U_β ∩ U_γ padahal irisan ganda sudah terhubung jalan (lihat contoh tandingan Subbab 9.C).</p>

  </details>

  <details>
  <summary><h3>B. Induksi untuk kover berhingga dan batas limit untuk kover tak-berhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan induksi sederhana berhasil untuk keluarga berhingga dan mengapa kekompakan [0, 1] memungkinkan perumuman ke kover tak-berhingga. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Kekompakan [0, 1] dan [0, 1]²; citra gelung atau homotopi hanya menyentuh berhingga banyak himpunan U_α; limit langsung (kolimit).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X = ⋃_{α ∈ A} U_α dengan A tak-berhingga, setiap gelung γ: [0, 1] → X memiliki citra kompak sehingga termuat dalam gabungan berhingga U_{α₁} ∪ ⋯ ∪ U_{α_k}; hal serupa berlaku untuk setiap homotopi F: [0, 1]² → X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti kasus tak-berhingga: (1) surjektivitas: ambil γ di X, liput γ([0, 1]) oleh berhingga U_{α₁}, …, U_{α_k}, terapkan argumen subdivisi Lebesgue Bab 7.B untuk menulis [γ] sebagai kata dalam π₁(U_{α_j}); (2) injektivitas: ambil homotopi F antara γ₀ dan γ₁, liput F([0, 1]²) oleh berhingga U_{α_j}, gunakan kisi dengan penggeseran sudut (staggering) sehingga tiap sudut hanya bertemu maksimal 3 sel U_{α_i}, U_{α_j}, U_{α_k}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan X = ⋁_{α ∈ ℝ} S¹_α adalah baji tak-terhitung lingkaran dengan topologi lemah (terbuka iff irisan dengan tiap S¹_α terbuka). Ambil U_α = S¹_α ∪ (gabungan semua busur terbuka setengah lingkaran di S¹_β untuk β ≠ α). Setiap U_α terbuka, terhubung jalan, dan irisan ganda maupun tripel semuanya berbentuk bintang dapat dikerutkan. Maka π₁(X) ≅ ∗_{α ∈ ℝ} ℤ. Latihan: Jelaskan mengapa pada argumen di atas, satu gelung γ tetap hanya mampu mengunjungi berhingga banyak lingkaran S¹_α.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi produk tak-terhitung ∏_α S¹ (untuk produk berlaku π₁(∏ X_α) ≅ ∏ π₁(X_α) secara langsung tanpa van Kampen).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.A. Melengkapi bukti untuk baji tak-berhingga di Bab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah baji tak-berhingga dengan topologi lemah sama dengan Anting Hawaii (padahal di Anting Hawaii satu gelung bisa melilit tak-berhingga banyak lingkaran).</p>

  </details>

  <details>
  <summary><h3>C. Contoh tandingan saat irisan ganda terhubung tetapi irisan tripel terputus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun contoh tiga himpunan terbuka pada S¹ di mana setiap U_i dan setiap U_i ∩ U_j terhubung jalan, tetapi U₁ ∩ U₂ ∩ U₃ tidak (kosong). (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Kover tiga busur terbuka pada S¹; verifikasi U_i ∩ U_j terhubung jalan; kegagalan syarat x₀ ∈ U₁ ∩ U₂ ∩ U₃.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada S¹, ambil tiga busur terbuka masing-masing sepanjang 2/3 lingkaran: U₁ = (0, 2/3), U₂ = (1/3, 1), U₃ = (2/3, 1) ∪ [0, 1/3) (mod 1). Di sini tiap U_i dan U_i ∩ U_j adalah satu busur terbuka (terhubung sederhana), namun U₁ ∩ U₂ ∩ U₃ = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnosis: (1) periksa semua 3 himpunan U_i: semua ≅ ℝ; (2) periksa semua 3 irisan ganda: U₁∩U₂ = (1/3, 2/3), U₂∩U₃ = (2/3, 1), U₁∩U₃ = (0, 1/3), semua ≅ ℝ; (3) periksa irisan tripel U₁∩U₂∩U₃ = ∅ — tidak memuat x₀; (4) bila syarat tripel diabaikan, rumus keliru memberi {1} bukan ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan versi 3 himpunan pada S² (kover oleh 3 setengah-bola yang berpusat di titik sudut segitiga sama sisi di khatulistiwa): ketiga U_i memuat kutub utara x₀, ketiga irisan ganda terhubung jalan, dan irisan tripel U₁ ∩ U₂ ∩ U₃ berupa segitiga sferis di sekitar kutub utara yang terhubung jalan. Jadi S² lulus semua syarat versi multihimpunan. Latihan: Cari satu kover 3 himpunan terbuka pada torus T² dengan irisan ganda dan tripel terhubung jalan yang memuat x₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema syaraf (nerve theorem) dalam topologi kombinatorial yang menjelaskan fenomena S¹ dari saraf segitiga kosong dirujuk ke literatur lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.A. Memperkuat pemahaman mengapa hipotesis tripel bersifat nyata, bukan sekadar teknis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa syarat irisan ganda terhubung secara otomatis menjamin irisan tripel terhubung.</p>

  </details>

  <details>
  <summary><h3>D. Strategi dekomposisi bertahap dua-per-dua dibanding sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi penerapan Seifert–van Kampen secara rekursif dua-per-dua dengan penerapan sekaligus memakai kover multihimpunan. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Penggabungan bertahap X_k = X_{k−1} ∪ U_k; syarat irisan (X_{k−1}) ∩ U_k; trade-off kemudahan verifikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode induksi dua-per-dua membentuk rantai X₁ ⊆ X₂ ⊆ ⋯ ⊆ X_n = X dengan X_k = X_{k−1} ∪ U_k. Pada setiap langkah k, cukup verifikasi bahwa X_{k−1}, U_k, dan X_{k−1} ∩ U_k terhubung jalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur memilih strategi: (1) jika semua potongan berbagi satu lingkungan pusat kontraktibel di x₀ (seperti baji ruang), gunakan versi multihimpunan langsung; (2) jika ruang dibangun berlapis (seperti CW-kompleks atau penempelan sel satu per satu), gunakan metode bertahap dua-per-dua; (3) pada kasus graf, gunakan pohon rentang terlebih dahulu (Bab 11).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jumlah baji S¹ ∨ S¹ ∨ S¹, metode sekaligus langsung memberi ℤ ∗ ℤ ∗ ℤ. Sebaliknya pada bola dengan dua lingkaran menempel di titik berbeda (baji di x₀ dan baji lain di x₁), menggunakan metode bertahap memudahkan pengamatan: tempelkan lingkaran pertama pada x₀ (tetap π₁ = ℤ), lalu tempelkan lingkaran kedua pada x₁ yang terhubung oleh jalur ke x₀ (menghasilkan ℤ ∗ ℤ). Latihan: Rancang urutan dekomposisi dua-per-dua untuk torus dua lubang Σ₂ dari torus satu lubang T².</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk ruang dengan tak-berhingga banyak sel berdimensi ≥ 2, perlu menggabungkan induksi hingga dengan argumen kekompakan (Subbab 9.B / Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.A–9.B. Mengarahkan pilihan taktik di Bab 10–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan induksi dua-per-dua secara ceroboh tanpa mengecek apakah irisan terhadap gabungan sebelumnya X_{k−1} ∩ U_k tetap terhubung jalan.</p>

  </details>

  <details>
  <summary><h3>E. Kover terbuka berindeks pada ruang dengan lubang berhingga ℝ² \ {p₁, …, p_k}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung grup pokok bidang berlubang n titik sebagai contoh konkret penerapan bersih versi multihimpunan. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Bidang berlubang X = ℝ² \ {p₁, …, p_k}; potongan setengah-bidang terbuka yang saling tumpang tindih; deformasi-retraksi ke baji k lingkaran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k ≥ 1 titik berbeda p₁, …, p_k ∈ ℝ², π₁(ℝ² \ {p₁, …, p_k}) ≅ F_k (grup bebas berpangkat k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dekomposisi langsung: (1) dengan rotasi bidang bila perlu, pastikan koordinat x seluruh p_i berbeda: x₁ &lt; x₂ &lt; ⋯ &lt; x_k; (2) pilih titik pembatas c_i di antara x_i dan x_{i+1} serta jalur vertikal terbuka selebar ε; (3) bentuk potongan terbuka U_i = {(x, y) ∈ ℝ² : c_{i−1} − ε &lt; x &lt; c_i + ε} \ {p_i} (dengan c₀ = −∞, c_k = +∞); (4) terapkan induksi dua-per-dua (tiap irisan pita vertikal terbuka ≅ ℝ² dapat dikerutkan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 3 dengan p₁ = (0,0), p₂ = (2,0), p₃ = (4,0): pilih c₁ = 1, c₂ = 3, ε = 0,2. U₁ = (−∞, 1,2) × ℝ \ {p₁} ≃ S¹; U₂ = (0,8, 3,2) × ℝ \ {p₂} ≃ S¹; U₃ = (2,8, +∞) × ℝ \ {p₃} ≃ S¹. Irisan U₁ ∩ U₂ = (0,8, 1,2) × ℝ ≅ ℝ² kontraktibel, dan (U₁ ∪ U₂) ∩ U₃ = (2,8, 3,2) × ℝ ≅ ℝ² kontraktibel. Hasil akhir: π₁(ℝ² \ {p₁, p₂, p₃}) ≅ ℤ ∗ ℤ ∗ ℤ = F₃. Latihan: Mengapa prosedur pita vertikal ini tidak dapat dipakai langsung untuk menghitung π₁(ℝ³ \ {p₁, p₂, p₃})? (Hitung pula nilai sebenarnya).</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang ℝ³ dengan lubang titik memiliki π₁ trivial; perhitungan untuk komplemen kaitan (link) garis di ℝ³ dibahas di Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.D. Memperlihatkan bagaimana pemilihan koordinat menyederhanakan verifikasi irisan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap π₁(ℝ² \ {p₁, …, p_k}) adalah ℤ^k (abelian) karena setiap lubang memberi satu putaran melingkar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Jumlah Baji (Wedge Sum) dan Buktian Bentuk Bebas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah operasi topologis jumlah baji X ∨ Y, membuktikan bahwa grup pokoknya adalah produk bebas π₁(X) ∗ π₁(Y) di bawah kondisi keterbukaan lokal (good pair), serta mengevaluasi contoh baji lingkaran dan ruang majemuk.</p>

  <details>
  <summary><h3>A. Definisi jumlah baji X ∨ Y dan syarat titik pangkal baik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan ruang hasil bagi X ∨ Y dan syarat agar titik pangkal x₀ memiliki lingkungan terbuka yang dapat dikerutkan di masing-masing faktor. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Topologi kuosien X ∨ Y = (X ⊔ Y) / (x₀ ~ y₀); pasangan baik (good pair) atau titik pangkal terdeformasi lokal; retraksi lingkungan V_X → {x₀}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang berpangkalan (X, x₀) dan (Y, y₀), titik pangkal x₀ disebut baik (nondegenerate) bila terdapat lingkungan terbuka V_X ⊆ X dari x₀ yang terdeformasi-retraksi ke {x₀}. Bila kedua x₀ dan y₀ baik, maka π₁(X ∨ Y, ∗) ≅ π₁(X, x₀) ∗ π₁(Y, y₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembuktian via Seifert–van Kampen: (1) definisikan U = X ∪ V_Y dan V = Y ∪ V_X di dalam X ∨ Y; (2) pastikan U, V terbuka karena V_X, V_Y terbuka; (3) karena V_Y ≃ {y₀}, tunjukkan U ≃ X (demikian pula V ≃ Y); (4) perhatikan U ∩ V = V_X ∨ V_Y ≃ {∗} sehingga π₁(U ∩ V) = {1}; (5) simpulkan π₁(X ∨ Y) ≅ π₁(X) ∗_{1} π₁(Y) = π₁(X) ∗ π₁(Y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik pangkal x₀ pada manifold topologis n-dimensi (seperti S^n, T^n, ℝP^n) selalu baik karena memiliki lingkungan bola terbuka B^n yang kontraktibel. Oleh karena itu π₁(T² ∨ ℝP²) ≅ ℤ² ∗ ℤ₂ dan π₁(S¹ ∨ ℝP²) ≅ ℤ ∗ ℤ₂. Latihan: Tunjukkan secara eksplisit bagaimana retraksi deformasi kuat dari V_Y ke {y₀} diperluas (dengan identitas pada X) menjadi retraksi deformasi kuat dari U = X ∪ V_Y ke X.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang patologis baji tanpa titik pangkal baik secara menyeluruh (seperti baji dua Anting Hawaii di titik akumulasi).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7.A dan Bab 7.F. Dipakai di seluruh bab ini dan perhitungan CW di Bab 11–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap π₁(X ∨ Y) ≅ π₁(X) ∗ π₁(Y) berlaku untuk sembarang pasangan ruang tanpa memeriksa lingkungan kontraktibel di titik baji.</p>

  </details>

  <details>
  <summary><h3>B. Grup pokok buket lingkaran ⋁_{i=1}^n S¹ dan kata gelung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung grup pokok baji berhingga n lingkaran serta memetakan secara geometris setiap kata tereduksi di F_n ke kelas homotopi gelung konkret. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Buket n lingkaran (rose graph) R_n = ⋁_{i=1}^n S¹_i; pembangkit terorientasi a₁, …, a_n; korespondensi kata ↔ lintasan melingkar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 1, R_n = ⋁_{i=1}^n S¹_i memiliki π₁(R_n, x₀) ≅ F_n = ⟨a₁, …, a_n | ∅⟩, dengan a_i adalah kelas gelung yang mengelilingi lingkaran ke-i satu kali berlawanan arah jarum jam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menerjemahkan gelung ke kata: (1) beri nama dan arah panah pada tiap kelopak lingkaran S¹_i; (2) telusuri gelung berbasis x₀ dan catat a_i jika melewati S¹_i searah panah, a_i⁻¹ jika berlawanan; (3) batalkan belokan balik langsung (a_i diikuti a_i⁻¹) yang sesuai homotopi tarik-mundur; (4) hasil kata tereduksi tunggal adalah wakil di F_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada angka delapan R₂ = S¹_a ∨ S¹_b, komutator a b a⁻¹ b⁻¹ adalah gelung yang mengelilingi a maju, b maju, a mundur, lalu b mundur. Meskipun setiap kelopak dilewati sekali maju dan sekali mundur, kata tersebut sudah tereduksi berpanjang 4 sehingga ≠ 1 di F₂ (berbeda drastis dengan torus T²). Latihan: Gambar secara skematis gelung yang mewakili kata a² b⁻¹ a⁻¹ b dan periksa apakah kata itu sudah tereduksi siklik.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan buket lingkaran dengan kover graf berhingga dan grup subgrup F_n dibahas mendalam di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.A dan Bab 4.A. Merupakan 1-rangka kanonik untuk permukaan di Bab 14–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gelung a b a⁻¹ b⁻¹ pada angka delapan dapat ditarik ke titik karena jumlah putaran bersih masing-masing kelopak adalah 0.</p>

  </details>

  <details>
  <summary><h3>C. Baji tak-berhingga lingkaran dan perbandingan dengan Anting Hawaii</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan topologi lemah pada ⋁_{n=1}^∞ S¹ dengan topologi subruang bidang pada Anting Hawaii ℍ. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Topologi lemah (CW-topology) pada W = ⋁_{n=1}^∞ S¹; peta kontinu bijektif j: W → ℍ yang bukan homeomorfisme; F_∞ = ∗_{n=1}^∞ ℤ (terhitung) vs π₁(ℍ) (tak-terhitung).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>W = ⋁_{n=1}^∞ S¹ diberi topologi: A ⊆ W terbuka ⇔ A ∩ S¹_n terbuka di S¹_n untuk setiap n. Dengan topologi ini, π₁(W, x₀) ≅ F_∞ = ∗_{n=1}^∞ ℤ yang kardinalitasnya terhitung (ℵ₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur membandingkan W dan ℍ: (1) definisikan bijeksi kontinu j: W → ℍ yang memetakan kelopak S¹_n ke lingkaran C_n; (2) periksa lingkungan x₀: di W ada terbuka yang hanya memuat busur pendek di setiap kelopak (termasuk kelopak C_{1000}); di ℍ setiap terbuka di (0,0) memuat seluruh C_n untuk n besar; (3) akibatnya j⁻¹ tidak kontinu; (4) simpulkan π₁(W) ≇ π₁(ℍ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gelung γ: [0, 1] → W harus berhenti pada berhingga banyak kelopak (jika tidak, pilih satu titik p_k ∈ γ([0,1]) ∩ (S¹_{n_k} \ {x₀}); himpunan {p_k} tertutup diskrit tak-berhingga di W, bertentangan dengan kekompakan γ([0, 1])). Oleh karena itu tiap elemen π₁(W) adalah kata berpanjang berhingga di F_∞. Sebaliknya di ℍ, gelung yang melilit C_n pada selang [1/(n+1), 1/n] untuk semua n ∈ ℕ adalah kontinu. Latihan: Tunjukkan bahwa himpunan {p_k} yang memilih tepat satu titik tak-baji di setiap kelopak W adalah tertutup dan diskrit.</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur lengkap π₁(ℍ) (bukan grup bebas, memuat produk tak-berhingga) di luar cakupan buku ini; dirujuk ke Hatcher (2002) Contoh 1.25.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.B dan Subbab 9.B. Menjelaskan secara tuntas mengapa topologi sangat menentukan hasil aljabar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa dua ruang yang saling terhubung oleh bijeksi kontinu pasti memiliki grup pokok isomorfik.</p>

  </details>

  <details>
  <summary><h3>D. Contoh campuran: S¹ ∨ S², ℝP² ∨ ℝP², dan T² ∨ S¹</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung grup pokok beberapa jumlah baji campuran dan menganalisis sifat-sifat aljabarnya (torsi, pusat, dan abelisasi). (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Grup dihedral tak-berhingga D_∞ ≅ ℤ₂ ∗ ℤ₂; abelisasi jumlah baji (G ∗ H)^{ab} ≅ G^{ab} ⊕ H^{ab}; identifikasi faktor torsi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk baji ruang dengan titik pangkal baik: π₁(S¹ ∨ S²) ≅ ℤ ∗ {1} ≅ ℤ; π₁(ℝP² ∨ ℝP²) ≅ ℤ₂ ∗ ℤ₂ ≅ D_∞; π₁(T² ∨ S¹) ≅ ℤ² ∗ ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi sifat aljabar pasca-komputasi: (1) hitung π₁(X) dan π₁(Y); (2) bentuk produk bebas π₁(X) ∗ π₁(Y); (3) hitung abelisasi sebagai jumlah langsung π₁(X)^{ab} ⊕ π₁(Y)^{ab}; (4) periksa ada-tidaknya elemen berorde hingga (Subbab 2.E).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan T² ∨ S¹ dan S¹ ∨ S¹ ∨ S¹ (R₃): abelisasi keduanya identik, yaitu ℤ² ⊕ ℤ = ℤ³. Namun π₁(T² ∨ S¹) = ℤ² ∗ ℤ mengandung subgrup ℤ² (mis. ⟨a, b⟩ dengan ab = ba), sedangkan π₁(R₃) = F₃ tidak memuat subgrup isomorfik dengan ℤ² (karena setiap subgrup dari grup bebas adalah bebas, Bab 4.D). Jadi T² ∨ S¹ ≇ R₃. Latihan: Buktikan bahwa ℝP² ∨ ℝP² tidak setara homotopi dengan botol Klein K menggunakan keberadaan elemen berorde 2 (π₁(K) bebas torsi).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sistematis membedakan presentasi grup tak-abelian berabelisasi sama akan dilanjutkan pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.A dan Bab 2.D–2.E. Mengasah teknik pembedaan ruang melalui aljabar sebelum Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa menempelkan bola S² pada titik pangkal ruang X akan menambah pembangkit baru pada π₁(X).</p>

  </details>

  <details>
  <summary><h3>E. Efek perubahan titik pangkal pada baji ruang terhubung jalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika X dan Y terhubung jalan dengan titik pangkal baik, pemilihan titik tempel x₁ ≠ x₀ pada X tetap menghasilkan grup pokok yang sama. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Busur penghubung [0, 1]; pembentukan ruang bantu barbel Z = (X ⊔ [0, 1] ⊔ Y) / (x₁ ~ 0, 1 ~ y₀); pemotongan di tengah batang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan X, Y ruang terhubung jalan dan x₀, x₁ ∈ X serta y₀ ∈ Y titik pangkal baik. Ruang barbel Z = (X ⊔ [0, 1] ⊔ Y) / (x₁ ~ 0, 1 ~ y₀) memiliki π₁(Z, 1/2) ≅ π₁(X, x₁) ∗ π₁(Y, y₀) ≅ π₁(X, x₀) ∗ π₁(Y, y₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti untuk ruang barbel Z: (1) definisikan U = X ∪ [0, 2/3) dan V = (1/3, 1] ∪ Y; (2) jelas U, V terbuka, U ≃ X, V ≃ Y, dan U ∩ V = (1/3, 2/3) ≅ ℝ kontraktibel; (3) pilih titik pangkal z₀ = 1/2 ∈ U ∩ V; (4) terapkan Seifert–van Kampen sehingga π₁(Z, z₀) ≅ π₁(X, x₁) ∗ π₁(Y, y₀).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan ruang angka delapan (dua lingkaran menempel langsung di satu titik) dengan ruang kacamata (dua lingkaran dihubungkan oleh satu batang garis [0, 1]). Walaupun ruang kacamata memiliki 2 titik cabang alih-alih 1, pemotongan di tengah batang memberi U ≃ S¹, V ≃ S¹, U ∩ V ≅ ℝ, sehingga π₁(kacamata) ≅ ℤ ∗ ℤ = F₂, isomorfik dengan angka delapan. Latihan: Hitung π₁ dari ruang yang dibentuk dari satu bola S² dengan dua lingkaran S¹_a dan S¹_b yang ditempelkan di kutub utara dan kutub selatan secara terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi penuh tipe homotopi ruang baji dengan titik berbeda di ruang non-CW berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.A–10.D. Membuka jalan bagi perhitungan graf umum dengan banyak simpul di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Berpikir bahwa memisahkan titik tempel dengan sebuah garis penghubung menambah satu pembangkit ekstra pada grup pokok.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Grup Pokok Graf Berhingga dan Kompleks 1-Dimensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan pohon rentang dan pengkerutan subkompleks kontraktibel untuk membuktikan bahwa grup pokok setiap graf terhubung adalah grup bebas, lalu memberikan prosedur membaca pembangkitnya langsung dari diagram graf.</p>

  <details>
  <summary><h3>A. Pohon, keterkerutan (contractibility), dan pohon rentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan graf sebagai kompleks CW 1-dimensi, pohon sebagai graf terhubung tanpa siklus, serta sifat kontraktibel pohon berhingga. (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Graf G = (V, E) dengan himpunan simpul V dan sisi E; derajat simpul; daun (simpul berderajat 1); pohon rentang (maximal tree) T ⊆ G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf terhubung berhingga G dengan |V| simpul dan |E| sisi, sebuah pohon rentang T memuat seluruh |V| simpul dan tepat |V| − 1 sisi. Setiap pohon dapat dikerutkan (kontraktibel) sehingga π₁(T) = {1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti bahwa pohon berhingga T kontraktibel (induksi pada |V|): (1) bila |V| = 1, T satu titik sehingga kontraktibel; (2) bila |V| ≥ 2, pilih satu daun v beserta satu sisi e yang terhubung dengannya; (3) kerutkan sisi e ke titik ujung lainnya (deformasi-retraksi kuat); (4) T \ ({v} ∪ int(e)) adalah pohon dengan |V| − 1 simpul, selesai oleh induksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf lengkap K₄ (|V| = 4, |E| = 6), pohon rentang T memiliki |V| − 1 = 3 sisi (misalnya berbentuk bintang dengan pusat simpul 1 dan sisi {12, 13, 14}, atau jalur 1–2–3–4). Sisa sisi di luar T berjumlah 6 − 3 = 3 sisi. Latihan: Tentukan jumlah sisi pohon rentang dan sisa sisi di luar pohon rentang untuk graf bipartit lengkap K_{3,3} (|V| = 6, |E| = 9).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian eksistensi pohon rentang untuk graf tak-berhingga memerlukan lema Zorn (Hatcher 2002 Prop. 1A.1); di sini fokus pada graf berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10.B dan deformasi-retraksi (Buku 24). Menyiapkan kerangka reduksi graf pada Subbab 11.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa satu graf terhubung memiliki tepat satu pohon rentang (padahal K₄ punya 16 pohon rentang menurut rumus Cayley n^{n−2}).</p>

  </details>

  <details>
  <summary><h3>B. Homotopi ekuivalensi G ≃ G/T ke buket lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa mengkerutkan pohon rentang T menjadi satu titik menghasilkan buket lingkaran dengan |E| − |V| + 1 kelopak. (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Ruang kuosien G / T; teorema penyusutan subkompleks kontraktibel (Hatcher Prop. 0.17); rumus peringkat r = |E| − |V| + 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf terhubung berhingga G = (V, E) dengan pohon rentang T, peta kuosien q: G → G/T adalah ekuivalensi homotopi, dan G/T ≅ ⋁_{e ∈ E \ T} S¹_e. Oleh karena itu π₁(G, x₀) ≅ F_r dengan r = |E| − |V| + 1 = 1 − χ(G).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menghitung π₁(G) via pohon rentang: (1) periksa keterhubungan G; (2) temukan satu pohon rentang T (dengan |V| − 1 sisi); (3) beri orientasi pada setiap sisi tersisa e ∈ E \ T; (4) untuk tiap sisi e dari u ke v, bentuk gelung γ_e = α_u ∗ e ∗ ᾱ_v dengan α_u, α_v lintasan unik di dalam T dari x₀ ke u dan v; (5) nyatakan π₁(G, x₀) = ⟨γ_e : e ∈ E \ T | ∅⟩ ≅ F_r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada K₄ dengan x₀ = simpul 1 dan pohon bintang T = {12, 13, 14}, ketiga sisi tersisa adalah e₁ = (2,3), e₂ = (2,4), e₃ = (3,4). Gelung pembangkit bebasnya adalah γ₁ = (1→2→3→1), γ₂ = (1→2→4→1), γ₃ = (1→3→4→1). Jadi π₁(K₄) ≅ F₃ (r = 6 − 4 + 1 = 3). Latihan: Gunakan pohon jalur T = {12, 23, 34} pada K₄ dan tuliskan tiga gelung pembangkit yang baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh teorema ekuivalensi homotopi X → X/A untuk pasangan CW (X, A) dengan A kontraktibel dirujuk ke Hatcher (2002) Prop. 0.17.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.A dan Bab 10.B. Digunakan langsung sebagai 1-rangka saat menghitung presentasi permukaan dan kompleks CW di Bab 12–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sisi pohon rentang ke dalam himpunan pembangkit bebas atau salah menghitung tanda r = |V| − |E| + 1.</p>

  </details>

  <details>
  <summary><h3>C. Membaca siklus sebarang sebagai kata dalam pembangkit pohon rentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan aturan cepat untuk mengubah sembarang gelung berbasis x₀ pada graf G menjadi kata tereduksi di grup bebas F_r = ⟨γ_e⟩. (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Proyeksi lintasan ke sisi non-pohon; penghapusan lintasan pulang-pergi di dalam pohon T; pembatalan invers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika γ = e₁^{ε₁} e₂^{ε₂} ⋯ e_k^{ε_k} adalah gelung tertutup di G berbasis x₀ (ε_i ∈ {±1}), maka kelas [γ] di π₁(G, x₀) sama dengan kata yang diperoleh dengan menghapus semua huruf e_i yang berada di pohon rentang T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian aturan cepat: (1) sisipkan ᾱ_v ∗ α_v di setiap simpul perantara v sepanjang γ; (2) setiap segmen α_u ∗ e_i^{ε_i} ∗ ᾱ_v untuk e_i ∈ T membentuk gelung di dalam pohon T yang dapat dikerutkan (identitas); (3) setiap segmen untuk e_i ∉ T tepat merupakan pembangkit γ_{e_i}^{ε_i}; (4) reduksi kata yang tersisa di F_r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada K₄ (T = {12, 13, 14}), tinjau gelung siklik γ = (1→2→3→4→2→1). Urutan sisinya adalah: (12) [T], (23) = e₁, (34) = e₃, (42) = e₂⁻¹, (21) [T]. Hapus semua sisi pohon T, langsung diperoleh [γ] = e₁ e₃ e₂⁻¹ ∈ F₃. Latihan: Ubah gelung (1→4→3→2→4→1) pada K₄ menjadi kata tereduksi dalam basis {e₁, e₂, e₃}.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku apabila x₀ berada pada pohon T (bila x₀ tidak di pohon, otomatis tidak mungkin karena T memuat semua simpul).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.B. Sangat sering dipakai saat membaca kata batas sel-2 pada kompleks CW di Bab 12–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua gelung berbeda pada graf sama sebagai elemen sama hanya karena melewati himpunan sisi yang sama tanpa memedulikan urutan.</p>

  </details>

  <details>
  <summary><h3>D. Bukti topologis rumus Nielsen–Schreier untuk subgrup berindeks hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kembali teori graf ke Bab 4.D dengan membuktikan bahwa setiap subgrup H ≤ F_n berindeks k bersifat bebas berpangkat 1 + k(n − 1). (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Ruang berkover k-lembar G̃ → R_n; pengangkatan struktur CW graf; invariansi karakteristik Euler χ(G̃) = k · χ(R_n).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang berkover p: G̃ → R_n berderajat k (R_n = buket n lingkaran dengan V = 1, E = n), graf G̃ memiliki Ṽ = k dan Ẽ = kn. Karena p_*: π₁(G̃) → π₁(R_n) injektif dengan citra H, maka H ≅ π₁(G̃) ≅ F_r dengan r = Ẽ − Ṽ + 1 = kn − k + 1 = 1 + k(n − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konstruksi eksplisit pembangkit bebas H: (1) bangun graf berkover k-lembar dari aksi koset kanan H \ F_n oleh {a₁, …, a_n}; (2) pilih pohon rentang T di G̃; (3) terapkan prosedur Subbab 11.B untuk memperoleh tepat 1 + k(n − 1) gelung di G̃; (4) proyeksikan setiap gelung ke bawah melalui p untuk mendapatkan basis bebas H di dalam F_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil H = ker(φ: F₂ → ℤ₃) dengan φ(a) = 1, φ(b) = 1 (mod 3). Graf berkover G̃ memiliki 3 simpul {0, 1, 2} dengan panah a dan b dari i ke (i+1) mod 3 (total 6 sisi). Pilih pohon rentang T = {a: 0→1, a: 1→2}. Empat sisi non-pohon memberi 4 pembangkit bebas (sesuai rumus 1 + 3(2−1) = 4): a³, b a⁻¹, a b a⁻², a² b. Latihan: Gambarkan graf berkover 2-lembar untuk subgrup H = ker(φ: F₂ → ℤ₂) dengan φ(a) = 1, φ(b) = 0, dan temukan 3 pembangkit bebasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti untuk subgrup berindeks tak-berhingga (Hatcher 2002 Prop. 1A.2) memerlukan lema Zorn untuk pohon rentang graf tak-berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.B, Bab 4.D, dan teori ruang berkover (Buku 26). Memperlihatkan sinergi kuat antara van Kampen dan kover.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa G̃ benar-benar terhubung (kover yang terputus tidak mewakili satu subgrup berindeks k).</p>

  </details>

  <details>
  <summary><h3>E. Graf ganda, gelung sendiri (self-loop), dan graf tak-terhubung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan rumus r = |E| − |V| + 1 tetap akurat pada multigraf (banyak sisi antara dua simpul) dan graf dengan gelung sendiri (self-loop). (Hatcher, 2002; Massey, 1991)</p>

  <h4>Poin bahasan</h4>
  <p>Multigraf dan pseudograf; kontribusi self-loop (+1 ke |E|, tidak pernah masuk pohon T); graf terhubung vs c komponen jalan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus r = |E| − |V| + 1 berlaku untuk setiap multigraf terhubung berhingga (termasuk yang memiliki sisi paralel dan self-loop). Jika graf memiliki c komponen jalan, setiap komponen G_i punya π₁(G_i) ≅ F_{|E_i| − |V_i| + 1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aplikasi pada multigraf: (1) pastikan pohon rentang T tidak pernah mengambil self-loop atau membentuk pasangan sisi paralel; (2) beri label unik pada setiap sisi paralel e₁, e₂, … agar orientasi dan kata gelung tak ambigu; (3) hitung r = |E| − |V| + 1 lalu verifikasi jumlah sisi tersisa di luar T tepat sama dengan r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf theta Θ memiliki |V| = 2 dan |E| = 3 sisi paralel e₁, e₂, e₃ dari u ke v. Pohon rentang T = {e₁} memuat 1 sisi; maka π₁(Θ) ≅ F₂ dengan pembangkit e₂ e₁⁻¹ dan e₃ e₁⁻¹ (r = 3 − 2 + 1 = 2). Untuk satu simpul dengan 2 self-loop (angka delapan R₂): |V| = 1, |E| = 2, r = 2 − 1 + 1 = 2. Latihan: Hitung grup pokok dari graf dua simpul yang dihubungkan oleh 2 sisi paralel, dengan 1 self-loop di simpul pertama dan 2 self-loop di simpul kedua.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi lanjutan grup pokok graf pada Bass–Serre theory berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.B. Menutup Bab 11 dan menjadi dasar untuk 1-rangka CW di Bab 12–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret sisi paralel atau self-loop sebelum menghitung |E|, sehingga mendapatkan pangkat F_r yang terlalu kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Penempelan Sel 2-Dimensi dan Efek Menambahkan Relator</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan operasi geometris menempelkan cakram 2-dimensi e² sepanjang peta pengait φ: S¹ → Y menjadi operasi aljabar membagi grup pokok π₁(Y) oleh penutup normal kelas gelung ⟨⟨φ_*(1)⟩⟩.</p>

  <details>
  <summary><h3>A. Konstruksi ruang penempelan Y ∪_φ e²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan ruang hasil bagi Y ∪_φ e² secara formal menggunakan peta pengait φ: ∂D² → Y dan mengidentifikasi prasyarat titik pangkal. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Cakram tertutup D² = {z ∈ ℂ : |z| ≤ 1}; batas S¹ = ∂D²; peta kontinu φ: S¹ → Y; topologi kuosien Y ∪_φ D² = (Y ⊔ D²) / (z ~ φ(z)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan ruang terhubung jalan Y dan peta pengait φ: S¹ → Y, ruang X = Y ∪_φ D² dibentuk dengan mengidentifikasi setiap titik z ∈ ∂D² dengan φ(z) ∈ Y. Tetapkan titik pangkal pada y₀ = φ(1) ∈ Y (bila perlu ubah titik pangkal lewat lintasan di Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memvisualisasikan penempelan sel-2: (1) identifikasi gelung gambar φ(S¹) di dalam Y; (2) perhatikan bahwa interior sel int(D²) menjadi 'tambalan membran' yang mengisi gelung tersebut; (3) akibatnya di dalam X, gelung φ menjadi batas cakram sehingga dapat dikerutkan ke titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh 1: Y = S¹ dan φ: S¹ → S¹ peta derajat n, φ(z) = z^n. Untuk n = 1, diperoleh cakram D² (kontraktibel); untuk n = 2, diperoleh bidang proyektif real ℝP². Contoh 2: Y = S¹_a ∨ S¹_b dan φ mengikuti kata aba⁻¹b⁻¹, diperoleh torus T². Latihan: Deskripsikan ruang yang terbentuk bila Y = S¹ ∨ S¹ dan φ mengikuti kata abab⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan penempelan satu sel-2; pembuktian efek pada π₁ dibahas lengkap pada Subbab 12.B.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: topologi kuosien dan Bab 7.F. Fondasi geometris langsung untuk Bab 13–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa peta φ harus injektif (padahal φ boleh menempeli satu lingkaran berkali-kali atau memetakan seluruh S¹ ke satu titik).</p>

  </details>

  <details>
  <summary><h3>B. Teorema efek penempelan sel-2 pada grup pokok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara lengkap menggunakan Seifert–van Kampen bahwa menempelkan sel-2 menambahkan tepat satu relator φ_*(1) ke π₁(Y). (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi terbuka U = X \ {0} (dengan 0 pusat D²) dan V = int(D²); deformasi-retraksi U → Y; irisan U ∩ V = int(D²) \ {0} ≃ S¹.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y terhubung jalan dan X = Y ∪_φ D² dengan y₀ = φ(1), maka inklusi i: Y ↪ X menginduksi epimorfisme i_*: π₁(Y, y₀) ↠ π₁(X, y₀) dengan ker(i_*) = ⟨⟨[φ]⟩⟩, sehingga π₁(X, y₀) ≅ π₁(Y, y₀) / ⟨⟨[φ]⟩⟩ (Hatcher 2002 Prop. 1.26).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembuktian (trik pusat cakram Hatcher): (1) pilih titik pusat p = 0 ∈ int(D²); (2) bentuk U = X \ {0} dan V = int(D²); keduanya terbuka, terhubung jalan, dan U ∩ V = int(D²) \ {0} ≅ S¹ × (0, 1) terhubung jalan; (3) U terdeformasi-retraksi secara radial ke Y (mendorong keluar dari pusat 0 ke batas ∂D²), sehingga π₁(U) ≅ π₁(Y); (4) V kontraktibel sehingga π₁(V) = {1}; (5) pilih titik pangkal x₀ di U ∩ V dan terapkan pushout Subbab 3.C untuk membunuh citra pembangkit U ∩ V, yang homotopis dengan [φ] (lewat jalur radial ke φ(1)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang kap (dunce hat / penutup n-lipat M(ℤ_n, 1) = S¹ ∪_{z^n} D²): Y = S¹ dengan π₁(Y) = ⟨a⟩ ≅ ℤ, dan peta φ(z) = z^n memberikan [φ] = a^n. Maka π₁(S¹ ∪_{z^n} D²) ≅ ⟨a | a^n = 1⟩ ≅ ℤ_n. Untuk n = 2, langsung diperoleh π₁(ℝP²) ≅ ℤ₂. Latihan: Tunjukkan bahwa menempelkan sel-2 sepanjang peta konstan φ(z) = y₀ menghasilkan π₁(X) ≅ π₁(Y) (dan bahkan X ≃ Y ∨ S²).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan grup homotopi tinggi π₂(X) (sel-2 yang ditempel pada peta trivial justru menciptakan pembangkit S² baru di π₂).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.A, Bab 7.A, dan Bab 3.C. Teorema paling produktif dalam seluruh perhitungan presentasi grup pokok.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan penutup normal ⟨⟨[φ]⟩⟩ dan hanya membagi dengan subgrup siklik ⟨[φ]⟩.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakpekaan terhadap perubahan titik pangkal dan orientasi φ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa mengganti peta pengait φ dengan gelung terkonjugasi α ∗ φ ∗ ᾱ atau dengan invers φ̄ menghasilkan penutup normal yang identik. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Kebebasan titik pangkal pada peta pengait; konjugat α [φ] α⁻¹ ∈ ⟨⟨[φ]⟩⟩; invers [φ]⁻¹ ∈ ⟨⟨[φ]⟩⟩; homotopi bebas φ ≃ φ′.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ₀, φ₁: S¹ → Y homotopis bebas (tanpa harus menjaga titik pangkal), maka kelas [φ₀] dan [φ₁] saling konjugat (setelah dihubungkan jalur di Y), sehingga ⟨⟨[φ₀]⟩⟩ = ⟨⟨[φ₁]⟩⟩ dan π₁(Y ∪_{φ₀} D²) ≅ π₁(Y ∪_{φ₁} D²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengecekan praktis: (1) saat membaca batas poligon sel-2, pembaca bebas memulai dari titik sudut mana saja; (2) pembaca bebas menelusuri batas searah jarum jam atau berlawanan jarum jam; (3) kata yang terbaca mungkin berupa permutasi siklik atau invers, namun keduanya selalu menghasilkan penutup normal ⟨⟨r⟩⟩ yang persis sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada torus T² = R₂ ∪_φ D², membaca batas persegi mulai sudut kiri-bawah berlawanan arah jarum jam memberi r₁ = aba⁻¹b⁻¹. Membaca mulai sudut kanan-bawah memberi r₂ = ba⁻¹b⁻¹a = a⁻¹ r₁ a. Membaca searah jarum jam memberi r₃ = bab⁻¹a⁻¹ = r₁⁻¹. Karena r₂ dan r₃ keduanya berada di ⟨⟨r₁⟩⟩, ketiganya menghasilkan presentasi yang identik. Latihan: Buktikan bahwa untuk setiap r ∈ G, ⟨⟨r⟩⟩ = ⟨⟨r⁻¹⟩⟩ = ⟨⟨g r g⁻¹⟩⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sifat homotopi bebas dari ruang Y ∪_φ D² sendiri (bukan sekadar π₁), rujuk Hatcher (2002) Prop. 0.18.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.B dan Bab 4.E. Menghilangkan kekhawatiran saat memilih titik awal pembacaan relator CW.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua presentasi permukaan berbeda karena yang satu menulis aba⁻¹b⁻¹ dan yang lain menulis bab⁻¹a⁻¹.</p>

  </details>

  <details>
  <summary><h3>D. Menempelkan beberapa sel-2 sekaligus: ruang presentasi K(G, 1) awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperumum teorema penempelan ke sejumlah berhingga maupun tak-berhingga sel-2 {e²_α}, serta menunjukkan cara merealisasikan sembarang presentasi ⟨S | R⟩ sebagai π₁ kompleks 2-dimensi. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Kompleks presentasi (presentation 2-complex) X_{⟨S|R⟩}; satu simpul x₀; |S| sel-1 membentuk buket lingkaran; |R| sel-2 ditempel mengikuti kata r ∈ R.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap presentasi grup G = ⟨S | R⟩ dapat direalisasikan sebagai grup pokok dari kompleks CW 2-dimensi X_{⟨S|R⟩} = (⋁_{s ∈ S} S¹_s) ∪_{r ∈ R} e²_r, sehingga π₁(X_{⟨S|R⟩}, x₀) ≅ ⟨S | R⟩ (Hatcher 2002 Cor. 1.28).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur membangun ruang realisasi untuk ⟨S | R⟩: (1) mulai dengan satu 0-sel x₀; (2) tempelkan satu lingkaran terorientasi e¹_s untuk setiap pembangkit s ∈ S sehingga 1-rangkanya adalah ⋁_{s ∈ S} S¹_s dengan π₁ = F(S); (3) untuk setiap relator r ∈ R, tempelkan satu cakram 2-dimensi e²_r sepanjang gelung yang mengeja kata r; (4) terapkan induksi Subbab 12.B untuk berhingga sel-2 (dan argumen kekompakan Bab 9.B untuk tak-berhingga).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membangun ruang X dengan π₁(X) ≅ ℤ₂ × ℤ₃ ≅ ℤ₆ menggunakan presentasi ⟨a, b | a² = 1, b³ = 1, aba⁻¹b⁻¹ = 1⟩: mulai dari x₀, tempel 2 lingkaran a dan b (angka delapan R₂), lalu tempel 3 cakram 2-dimensi dengan peta pengait masing-masing mengikuti kata a², b³, dan aba⁻¹b⁻¹. Sebagai verifikasi, abelisasi langsung memberi ℤ₂ ⊕ ℤ₃ ≅ ℤ₆. Latihan: Rancang kompleks presentasi 2-dimensi untuk grup dihedral D₃ = ⟨r, s | r³ = 1, s² = 1, srsr = 1⟩ (hitung jumlah 0-sel, 1-sel, 2-sel, dan karakteristik Euler-nya).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi ruang Eilenberg–MacLane K(G, 1) (membunuh π_k untuk k ≥ 2 dengan sel berdimensi ≥ 3) dibahas singkat pada Bab 13 dan Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.B–12.C dan Bab 5.A. Menjawab pertanyaan 'apakah setiap grup adalah grup pokok suatu ruang topologi?'.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk menempelkan sel-2 secara terpisah pada banyak kata, setiap sel-2 diberi pusat p_α sendiri lalu dideformasi-retraksi bersama-sama.</p>

  </details>

  <details>
  <summary><h3>E. Contoh: ruang proyektil semu (pseudo-projective plane) dan silinder terpilin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung grup pokok kompleks 2-dimensi klasik seperti ruang Moore M(ℤ_m, 1) dan gabungan baji sel-2 berderajat berbeda. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Ruang M(ℤ_m, 1) = S¹ ∪_{z^m} D²; ruang gabungan M(ℤ_m, 1) ∪_{z^n} D² dengan FPB(m, n); contoh π₁(M(ℤ_4, 1) ∪_{z^6} D²) ≅ ℤ₂.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X dibangun dari S¹ dengan menempelkan dua cakram e²_1 (derajat m) dan e²_2 (derajat n), maka π₁(X) ≅ ⟨a | a^m = 1, a^n = 1⟩ ≅ ℤ_{FPB(m, n)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) identifikasi 1-rangka S¹ dengan pembangkit a; (2) catat relator a^m = 1 dan a^n = 1 dari kedua sel-2; (3) gunakan identitas Bézout m·u + n·v = FPB(m, n) untuk menyimpulkan ⟨⟨a^m, a^n⟩⟩ = ⟨a^{FPB(m, n)}⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 4 dan n = 6: FPB(4, 6) = 2 karena 6 − 4 = 2. Jadi menempelkan satu cakram derajat 4 dan satu cakram derajat 6 pada S¹ menghasilkan π₁ = ⟨a | a⁴ = 1, a⁶ = 1⟩ = ⟨a | a² = 1⟩ ≅ ℤ₂. Bila m = 3 dan n = 5 (saling prima), FPB(3, 5) = 1 sehingga X terhubung sederhana (π₁ = {1}). Latihan: Tentukan grup pokok dari ruang yang diperoleh dengan menempelkan tiga cakram berderajat 12, 18, dan 30 pada S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan apakah M(ℤ_3, 1) ∪_{z^5} D² kontraktibel atau sekadar terhubung sederhana melibatkan homologi H₂ (Buku 31–33).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.B dan 12.D. Contoh komputasi tajam mengenai efek beberapa relator pada satu pembangkit.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menempelkan sel-2 berderajat 4 dan 6 memberi π₁ ≅ ℤ_4 × ℤ_6 atau ℤ_{KPK(4,6)} = ℤ_{12}.</p>

  </details>

  <details>
  <summary><h3>F. Penempelan sel berdimensi tinggi e^k (k ≥ 3): mengapa π₁ tidak berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dengan Seifert–van Kampen bahwa menempelkan sel berdimensi k ≥ 3 sama sekali tidak memengaruhi grup pokok. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Sel k-dimensi D^k dengan batas S^{k−1}; dekomposisi U = X \ {0} ≃ Y dan V = int(D^k); keterhubungan sederhana U ∩ V ≃ S^{k−1} untuk k ≥ 3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X = Y ∪_φ D^k dengan k ≥ 3 dan Y terhubung jalan, maka inklusi Y ↪ X menginduksi isomorfisme π₁(Y, y₀) ≅ π₁(X, y₀) (Hatcher 2002 Prop. 1.26).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti singkat: (1) definisikan U = X \ {0} (dengan 0 pusat D^k) dan V = int(D^k); (2) U terdeformasi-retraksi ke Y sehingga π₁(U) ≅ π₁(Y), dan V kontraktibel sehingga π₁(V) = {1}; (3) U ∩ V = int(D^k) \ {0} ≅ S^{k−1} × (0, 1); (4) karena k ≥ 3, maka k − 1 ≥ 2, sehingga berdasarkan Bab 7.E, π₁(S^{k−1}) = {1}; (5) simpulkan π₁(X) ≅ π₁(Y) ∗_{1} {1} = π₁(Y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ruang proyektil real n-dimensi ℝP^n (n ≥ 2), struktur CW-nya memiliki tepat satu sel di setiap dimensi 0, 1, 2, …, n. Sel 0 dan 1 membentuk S¹; sel 2 ditempel dengan derajat 2 menghasilkan ℝP² dengan π₁ = ℤ₂; sel 3, 4, …, n semua berdimensi ≥ 3 sehingga tidak mengubah π₁. Akibatnya π₁(ℝP^n) ≅ ℤ₂ untuk semua n ≥ 2 (termasuk ℝP^∞). Latihan: Gunakan fakta serupa untuk membuktikan π₁(ℂP^n) = {1} untuk semua n ≥ 1 (mengingat ℂP^n hanya memiliki sel di dimensi genap 0, 2, 4, …, 2n).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek penempelan sel-k pada grup homotopi π_k berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.B dan Bab 7.E. Menyiapkan lompatan langsung menuju teorema 2-rangka kompleks CW di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa ruang dengan lebih banyak sel berdimensi tinggi otomatis memiliki grup pokok yang lebih besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kompleks CW Umum dan Penyajian dari 2-Rangka</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan seluruh hasil graf (Bab 11) dan penempelan sel (Bab 12) menjadi satu algoritma terpadu untuk menghitung presentasi grup pokok setiap kompleks CW terhubung dari 2-rangkanya X².</p>

  <details>
  <summary><h3>A. Teorema reduksi ke 2-rangka: π₁(X) ≅ π₁(X²)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa grup pokok sembarang kompleks CW terhubung X ditentukan sepenuhnya oleh 2-rangkanya X². (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Rangka berjenjang X⁰ ⊆ X¹ ⊆ X² ⊆ ⋯ ⊆ X; topologi lemah CW; argumen kekompakan gelung dan homotopi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kompleks CW terhubung X, inklusi X² ↪ X menginduksi isomorfisme π₁(X², x₀) ≅ π₁(X, x₀) (Hatcher 2002 Cor. 1.28 &amp; Prop. A.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: (1) dengan induksi memakai Bab 12.F, setiap inklusi X^n ↪ X^{n+1} untuk n ≥ 2 menginduksi isomorfisme π₁(X^n) ≅ π₁(X^{n+1}); (2) karena X memiliki topologi lemah CW, setiap subhimpunan kompak (seperti citra gelung γ([0,1]) atau homotopi F([0,1]²)) hanya memotong berhingga banyak sel sehingga termuat di suatu X^N berdimensi hingga; (3) akibatnya inklusi X² ↪ X bersifat surjektif dan injektif pada π₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruang proyektil kuaternionik ℍP^n hanya memiliki sel di dimensi 0, 4, 8, …, 4n. Maka 2-rangkanya (ℍP^n)² hanyalah satu titik {x₀}. Oleh karena itu langsung diperoleh π₁(ℍP^n) = {1} untuk semua n ≥ 1. Latihan: Tentukan 2-rangka dari produk bola S² × S³ (dengan struktur sel standar 1 sel-0, 1 sel-2, 1 sel-3, 1 sel-5) dan hitung π₁(S² × S³).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian teknis bahwa himpunan kompak dalam kompleks CW hanya menyentuh berhingga sel dirujuk ke Hatcher (2002) Prop. A.1.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12.F. Menjadikan perhitungan π₁ untuk CW berdimensi tinggi sangat praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari sel berdimensi 3 atau 4 saat diminta menulis presentasi grup pokok sebuah kompleks CW.</p>

  </details>

  <details>
  <summary><h3>B. Algoritma lengkap membaca presentasi π₁(X) dari struktur CW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan prosedur empat langkah standar untuk membaca presentasi ⟨S | R⟩ langsung dari 0-sel, 1-sel, pohon rentang, dan peta pengait 2-sel. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>1-rangka X¹ sebagai graf terhubung; pohon rentang T ⊆ X¹; pembangkit S = E(X¹) \ E(T); relator R dari peta pengait φ_α: S¹ → X¹.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X adalah kompleks CW terhubung dengan 1-rangka X¹, pohon rentang T ⊆ X¹, dan keluarga 2-sel {e²_α} dengan peta pengait seluler φ_α: S¹ → X¹, maka π₁(X) ≅ ⟨e ∈ X¹ \ T | [φ_α] = 1 untuk setiap α⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur empat langkah: (1) identifikasi 1-rangka X¹ dan pastikan terhubung; (2) pilih satu pohon rentang T ⊆ X¹ (boleh mengkerutkan T menjadi satu titik x₀ secara homotopis); (3) beri label dan orientasi pada setiap 1-sel yang tersisa di X¹ \ T sebagai pembangkit S; (4) telusuri batas setiap 2-sel e²_α, tulis urutan 1-sel yang dilewati, lalu hapus semua huruf 1-sel milik T untuk memperoleh relator r_α ∈ R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan X adalah kompleks 2-dimensi hasil membagi batas segi-6 (berorientasi) dengan 3 pasangan sisi teridentifikasi tertentu: pertama identifikasi simpul menjadi kelas ekivalensi untuk memperoleh V = |X⁰| dan E = |X¹|. Bila V = 2 dan E = 3 dengan 1 pohon sisi t, maka S = {a, b}. Jika batas satu sel-2 mengeja kata a t b t⁻¹ a⁻¹ b⁻¹, setelah menghapus t dan t⁻¹ diperoleh relator r = aba⁻¹b⁻¹ dan π₁(X) ≅ ℤ². Latihan: Hitung presentasi π₁ untuk ruang CW yang dibentuk dari satu persegi dengan batas diberi label a b a b (baca urutan 0-sel, 1-sel, pohon rentang, dan relatornya).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku ketika peta pengait φ_α bersifat seluler (memetakan S¹ ke dalam X¹); aproksimasi seluler non-seluler dibahas di Subbab 13.C.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.A, Bab 11.B–11.C, dan Bab 12.D. Menjadi algoritma induk bagi Bab 14–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus 1-sel milik pohon rentang dari jumlah total 2-sel, padahal pohon rentang hanya memengaruhi daftar pembangkit S.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa peta pengait sel-2 dapat dihomotopikan ke dalam X¹</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif peran teorema aproksimasi seluler agar sembarang peta pengait φ: S¹ → X¹ tetap terjamin dapat ditulis sebagai kata dalam S. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Peta seluler φ: S¹ → X¹; homotopi pengait (tidak mengubah π₁ sesuai Bab 12.C); jaminan homotopi ke 1-rangka karena domain S¹ berdimensi 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan teorema aproksimasi seluler, setiap peta kontinu φ: S¹ → X (dengan X kompleks CW) homotopis bebas dengan suatu peta seluler φ̃: S¹ → X¹ yang melintasi berhingga 1-sel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasional: (1) bila diketahui peta pengait φ memetakan batas cakram ke kombinasi lintasan poligonal di X¹, peta tersebut sudah seluler; (2) bila φ diberikan secara halus pada graf/permukaan, proyeksikan secara lokal agar melintas simpul dan sisi tanpa berayun bolak-balik; (3) batalkan setiap lintasan balik e e⁻¹ pada kata batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gelung di permukaan torus T² yang memotong diagonal persegi [0,1]² dari (0,0) ke (1,1) dapat dihomotopikan ke tepi bawah lalu tepi kanan (a∗b) atau tepi kiri lalu tepi atas (b∗a). Di dalam 1-rangka X¹ = R₂, keduanya direpresentasikan oleh kata ab dan ba, yang setara modulo relator aba⁻¹b⁻¹. Latihan: Tunjukkan bahwa gelung diagonal ganda dari (0,0) ke (2,1) pada kisi penutup ℝ² turun menjadi kata yang homotopis dengan a²b di torus.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh teorema aproksimasi seluler untuk dimensi sebarang dirujuk ke Hatcher (2002) Teorema 4.8.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.B dan Bab 12.C. Menjamin kelengkapan algoritma membaca presentasi pada CW umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa peta kontinu dari S¹ ke dalam 1-rangka X¹ selalu otomatis berupa kombinasi berhingga sisi tanpa perlu aproksimasi seluler.</p>

  </details>

  <details>
  <summary><h3>D. Contoh kompleks CW 2-dimensi: pita Möbius dan dunce hat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan algoritma 2-rangka pada dua ruang klasik: pita Möbius M dan topi bodoh (dunce hat) D. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Pita Möbius M (persegi dengan 1 pasang sisi terpilin); dunce hat D (segitiga dengan ketiga sisi diidentifikasi dengan satu orientasi a, a, a⁻¹).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita Möbius M memiliki π₁(M) ≅ ℤ (sama dengan lingkaran inti). Dunce hat D memiliki satu 0-sel, satu 1-sel (a), dan satu 2-sel dengan relator a a a⁻¹ = a, sehingga π₁(D) = ⟨a | a = 1⟩ = {1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perhitungan: (1) pada pita Möbius (persegi dengan sisi kiri-kanan b teridentifikasi terbalik dan atas-bawah a, c bebas): ada 2 simpul, 3 sisi {a, b, c}; pelacakan sudut menghasilkan 2 simpul v₁ dan v₂, dengan ketiga sisi a, b, c masing-masing menghubungkan v₁ dan v₂ (tidak ada gelung). Pilih pohon rentang T = {b} sehingga pembangkit tersisa {a, c}. Penelusuran batas persegi memberikan relator c b⁻¹ a⁻¹ b⁻¹ = 1; setelah menghapus b⁻¹, diperoleh c a⁻¹ = 1 (c = a), sehingga π₁(M) ≅ ⟨a | ∅⟩ ≅ ℤ. (2) Pada dunce hat: 1 simpul, 1 sisi a, relator a·a·a⁻¹ = a = 1 ⇒ {1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dunce hat adalah contoh terkenal ruang CW 2-dimensi yang dapat dikerutkan (kontraktibel) namun tidak dapat dikerutkan secara kolaps elementer (collapsible) karena setiap sisi bebas tidak ada. Untuk pita Möbius, periksa abelisasi dari ⟨a, c | c a⁻¹ = 1⟩: M = [−1 1], hasilnya ℤ. Latihan: Hitung π₁ dari ruang yang dibentuk dari segitiga dengan batas diberi label a, a, a (tiga kali arah yang sama). Kunci ringkas latihan: ruang segitiga a, a, a (3-fold dunce hat) memiliki π₁ = ⟨a | a³ = 1⟩ ≅ ℤ₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat kontraktibel penuh dunce hat dan teorema kolapsibilitas sederhana berada di luar cakupan buku ini serta dirujuk ke teori homotopi CW lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.B. Menguji pemahaman pada kasus identifikasi sisi tak-standar.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pita Möbius, lupa mengidentifikasi simpul secara cermat sehingga mengira batasnya hanya menghasilkan dua relator atau salah membaca arah sisi b.</p>

  </details>

  <details>
  <summary><h3>E. Grup pokok hasil kali Kartesius X × Y via struktur CW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan konsistensi antara perhitungan π₁(X × Y) via teorema produk (Buku 25) dan perhitungan presentasi langsung dari 2-rangka CW produk. (Hatcher, 2002; Lee, 2011)</p>

  <h4>Poin bahasan</h4>
  <p>Isomorfisme π₁(X × Y) ≅ π₁(X) × π₁(Y); sel produk e^p × e^q; kemunculan komutator [a, b] dari sel-2 e¹_a × e¹_b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X = ⟨S_X | R_X⟩ dan Y = ⟨S_Y | R_Y⟩ adalah kompleks presentasi, maka 2-rangka dari X × Y berisi 1-sel S_X ∪ S_Y serta 2-sel R_X, R_Y, dan sel-2 produk e¹_s × e¹_t yang tepat menambahkan relasi komutator [s, t] = 1 untuk semua s ∈ S_X, t ∈ S_Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi pada contoh X = S¹, Y = ℝP²: (1) X × Y memiliki sel 1-dimensi a (dari S¹) dan b (dari ℝP²); (2) sel 2-dimensi terdiri dari e⁰ × e² (relator b² = 1) dan e¹ × e¹ (relator aba⁻¹b⁻¹ = 1); (3) presentasi dari algoritma CW adalah ⟨a, b | b² = 1, ab = ba⟩ ≅ ℤ × ℤ₂, tepat sama dengan π₁(S¹) × π₁(ℝP²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T² = S¹ × S¹, ada 1 sel-0, 2 sel-1 (a, b), dan 1 sel-2 (e¹_a × e¹_b) dengan relator aba⁻¹b⁻¹ = 1, menghasilkan ⟨a, b | aba⁻¹b⁻¹ = 1⟩ ≅ ℤ². Untuk ℝP² × ℝP², sel 2-dimensi menghasilkan relator a² = 1, b² = 1, dan aba⁻¹b⁻¹ = 1, sehingga diperoleh ℤ₂ × ℤ₂. Latihan: Tuliskan daftar sel berdimensi 0, 1, dan 2 untuk produk ℝP² × S¹ × S¹ dan baca presentasi π₁-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah topologi produk untuk kompleks CW tak-terhitung (kapan X × Y ber-topologi CW) dirujuk ke Hatcher (2002) Lampiran Prop. A.6.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.B dan sifat produk π₁ (Buku 25). Memperjelas mengapa sel e¹ × e¹ selalu memunculkan relasi komutator.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa π₁(X × Y) sama dengan produk bebas π₁(X) ∗ π₁(Y) (itu milik baji X ∨ Y, bukan produk Kartesius).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Grup Pokok Permukaan Kompak Terorientasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan presentasi kanonik grup pokok untuk seluruh permukaan kompak tertutup terorientasi Σ_g (genus g ≥ 0) menggunakan poligon dasar 4g-sisi dan algoritma 2-rangka Seifert–van Kampen.</p>

  <details>
  <summary><h3>A. Poligon dasar 4g-sisi dan skema kata batas permukaan Σ_g</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkonstruksi permukaan kompak terorientasi genus g sebagai kuosien poligon 4g-sisi dengan pola identifikasi sisi standar. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Genus g ≥ 0; poligon 4g-sisi P_{4g}; kata batas w_g = [a₁, b₁][a₂, b₂]⋯[a_g, b_g] = a₁b₁a₁⁻¹b₁⁻¹ ⋯ a_gb_ga_g⁻¹b_g⁻¹; pengamatan seluruh 4g simpul jatuh menjadi satu simpul.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g ≥ 1, Σ_g adalah ruang kuosien poligon P_{4g} dengan 1 sel-0, 2g sel-1 ({a_1, b_1, …, a_g, b_g}), dan 1 sel-2 yang ditempel sepanjang kata batas w_g = ∏_{i=1}^g [a_i, b_i]. Untuk g = 0, Σ₀ = S².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur memverifikasi satu kelas simpul (vertex cycle): (1) mulai dari sudut pangkal a₁; (2) telusuri penggabungan pasangan sisi yang berlabel sama dengan orientasi searah; (3) lacak seluruh 4g sudut poligon dan buktikan semuanya masuk dalam satu kelas ekuivalensi tunggal; (4) simpulkan |V| = 1 dan 1-rangkanya adalah buket 2g lingkaran R_{2g}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada torus (g = 1, persegi 4-sisi dengan kata aba⁻¹b⁻¹): lacak sudut mulai pangkal a (v₁) → ujung b (v₂) → karena a⁻¹ menyamakan ujung a dengan ujung b, v₂ sama dengan v₃ → teruskan melalui b⁻¹ sehingga v₁ = v₂ = v₃ = v₄ (tepat 1 simpul). Karakteristik Euler: χ(T²) = 1 − 2 + 1 = 0. Pada genus 2 (oktagon 8-sisi): |V| = 1, |E| = 4, |F| = 1, sehingga χ(Σ₂) = 1 − 4 + 1 = −2. Latihan: Verifikasi secara eksplisit bahwa seluruh 8 sudut pada oktagon berlabel a₁b₁a₁⁻¹b₁⁻¹a₂b₂a₂⁻¹b₂⁻¹ teridentifikasi menjadi tepat 1 simpul.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap teorema klasifikasi permukaan kompak (bahwa setiap permukaan kompak terorientasi homeomorfik ke salah satu Σ_g) dibahas di Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 13.B. Menyiapkan model CW langsung untuk presentasi di Subbab 14.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis orientasi sisi kedua sebagai a_i alih-alih a_i⁻¹ sehingga menghasilkan permukaan tak-terorientasi.</p>

  </details>

  <details>
  <summary><h3>B. Presentasi kanonik π₁(Σ_g) = ⟨a₁, b₁, …, a_g, b_g | ∏[a_i, b_i] = 1⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan algoritma Seifert–van Kampen (Bab 13.B) untuk menurunkan presentasi baku grup pokok Σ_g. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Grup permukaan (surface group) π₁(Σ_g); 2g pembangkit; 1 relator komutator tunggal; kasus khusus g = 0 ({1}) dan g = 1 (ℤ²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap g ≥ 1, grup pokok permukaan kompak terorientasi genus g memiliki presentasi π₁(Σ_g) ≅ ⟨a₁, b₁, …, a_g, b_g | [a₁, b₁][a₂, b₂]⋯[a_g, b_g] = 1⟩ (Hatcher 2002 §1.2; Massey 1991 Bab IV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penurunan dua cara (ekuivalen): (1) via CW: 1-rangka R_{2g} memberi grup bebas F_{2g}, satu sel-2 memberi satu relator ∏[a_i, b_i] = 1; (2) via van Kampen klasik: ambil U = Σ_g \ {p} (dengan p pusat poligon P_{4g}) yang terdeformasi-retraksi ke batas poligon R_{2g}, ambil V cakram terbuka sekitar p, dan bunuh citra batas ∂V ≃ ∏[a_i, b_i].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk g = 2, diperoleh π₁(Σ₂) = ⟨a₁, b₁, a₂, b₂ | a₁b₁a₁⁻¹b₁⁻¹a₂b₂a₂⁻¹b₂⁻¹ = 1⟩. Berbeda dengan g = 1 (ℤ², abelian), untuk g ≥ 2 grup π₁(Σ_g) tidak abelian. Bukti cepat ketidakabelianan Σ₂: definisikan φ: π₁(Σ₂) → F₂ = ⟨x, y⟩ dengan φ(a₁) = x, φ(b₁) = 1, φ(a₂) = y, φ(b₂) = 1; periksa relator: [x, 1][y, 1] = 1·1 = 1 (sah). Karena citranya adalah F₂ yang tak-abelian, π₁(Σ₂) pasti tak-abelian. Latihan: Perluas trik proyeksi φ: π₁(Σ_g) ↠ F_g ini untuk membuktikan bahwa π₁(Σ_g) tak-abelian untuk semua g ≥ 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa π₁(Σ_g) untuk g ≥ 2 bersifat bebas torsi atau hyperbolic (itu topik teori grup geometris di luar cakupan buku ini).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.A dan Bab 12.B. Hasil ini akan dibandingkan dengan permukaan tak-terorientasi di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa relasi [a₁, b₁][a₂, b₂] = 1 memaksa masing-masing [a₁, b₁] = 1 dan [a₂, b₂] = 1 (itu keliru; keduanya hanya saling invers).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Σ_g \ {titik} mengerut ke buket 2g lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeksplorasi secara geometris mengapa membuang satu titik dari permukaan kompak genus g menghasilkan grup bebas F_{2g}. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Retraksi deformasi radial pada poligon P_{4g} \ {p} menuju ∂P_{4g}; grup pokok permukaan berlubang (punctured surface).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p₁, …, p_k ∈ Σ_g adalah k ≥ 1 titik berbeda, maka Σ_g \ {p₁, …, p_k} terdeformasi-retraksi ke kompleks 1-dimensi (graf) sehingga grup pokoknya bebas berpangkat 2g + k − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur untuk k = 1: (1) letakkan titik p tepat di pusat poligon P_{4g}; (2) dorong setiap titik P_{4g} \ {p} secara radial lurus keluar ke tepi ∂P_{4g}; (3) setelah kuosien sisi, tepi ∂P_{4g} tepat menjadi R_{2g} = ⋁_{i=1}^{2g} S¹; (4) akibatnya π₁(Σ_g \ {p}) ≅ F_{2g}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk torus berlubang satu T² \ {p} (g = 1, k = 1), pangkat bebasnya adalah 2(1) + 1 − 1 = 2, sehingga π₁(T² \ {p}) ≅ F₂ (bukan ℤ²). Jika dua titik dibuang (T² \ {p₁, p₂}), pangkat bebasnya adalah 2(1) + 2 − 1 = 3, sehingga F₃. Latihan: Tentukan pangkat grup bebas dari permukaan genus 3 dengan 4 titik terbuang (Σ₃ \ {p₁, p₂, p₃, p₄}).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan k &gt; 1 dapat diuji dengan menghitung karakteristik Euler graf retrak: χ(Σ_g \ {k titik}) = 2 − 2g − k = 1 − r ⇒ r = 2g + k − 1.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.A–14.B. Digunakan kembali pada dekomposisi jumlah terhubung di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap π₁(T² \ {p}) tetap ℤ² karena 'hanya satu titik yang hilang' (di dimensi 2, satu titik sudah menghilangkan membran sel-2).</p>

  </details>

  <details>
  <summary><h3>D. Abelisasi π₁(Σ_g)^{ab} ≅ ℤ^{2g} dan pembedaan antar-genus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar ketat bahwa permukaan kompak terorientasi dengan genus berbeda g₁ ≠ g₂ tidak pernah homeomorfik maupun ekuivalen homotopi. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Eksponen total nol pada relator komutator; π₁(Σ_g)^{ab} ≅ ℤ^{2g}; invariansi pangkat abelian bebas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap g ≥ 0, abelisasi grup permukaan adalah π₁(Σ_g)^{ab} ≅ ℤ^{2g}. Oleh karena itu, jika g₁ ≠ g₂, maka π₁(Σ_{g₁}) ≇ π₁(Σ_{g₂}) dan Σ_{g₁} tidak ekuivalen homotopi dengan Σ_{g₂}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: (1) periksa relator tunggal r_g = ∏_{i=1}^g a_i b_i a_i⁻¹ b_i⁻¹; (2) untuk setiap pembangkit a_i, jumlah eksponennya (+1) + (−1) = 0; hal sama untuk b_i; (3) matriks relasi M berukuran 1 × 2g adalah matriks nol [0  0  ⋯  0]; (4) berdasarkan Bab 6.B, π₁(Σ_g)^{ab} ≅ ℤ^{2g} / {0} = ℤ^{2g}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan membandingkan pangkat bebas 2g, langsung terbukti S² (0), T² (2), Σ₂ (4), Σ₃ (6) saling tidak ekuivalen homotopi. Lebih lanjut, menggunakan Hom(−, ℤ₂), |Hom(π₁(Σ_g), ℤ₂)| = 2^{2g} = 4^g yang unik menentukan g. Latihan: Gunakan metode Hom(−, ℤ₂) untuk membedakan π₁(Σ₂) dari grup bebas F₃ dan F₅.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat bahwa Σ_g bahkan membedakan dirinya sendiri dari permukaan tak-terorientasi diuji bersama di Bab 15–16.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.B dan Bab 6.B. Demonstrasi utama kekuatan invarian abelisasi dari presentasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa relator ∏[a_i, b_i] = 1 mengurangi dimensi abelisasi dari 2g menjadi 2g − 1.</p>

  </details>

  <details>
  <summary><h3>E. Sifat non-komutatif dan subgrup berindeks hingga pada Σ_g (g ≥ 2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan keterkaitan presentasi π₁(Σ_g) dengan karakteristik Euler dan kover permukaan terorientasi. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan genus kover Σ_h → Σ_g berderajat d: 2 − 2h = d(2 − 2g); rumus Riemann–Hurwitz tak-bercabang h = 1 + d(g − 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Σ_h → Σ_g adalah ruang berkover tak-bercabang berderajat d (dengan g ≥ 2), maka χ(Σ_h) = d·χ(Σ_g), sehingga 2 − 2h = d(2 − 2g), atau h = 1 + d(g − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi keberadaan kover d-lembar untuk Σ_g: (1) bangun epimorfisme φ: π₁(Σ_g) ↠ ℤ_d (mudah karena π₁(Σ_g)^{ab} ≅ ℤ^{2g}); (2) ker(φ) adalah subgrup normal berindeks d; (3) kover terkait adalah permukaan tertutup terorientasi Σ_h dengan h = 1 + d(g − 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Σ₂ (g = 2), setiap kover 2-lembar (d = 2) pasti merupakan Σ₃ karena h = 1 + 2(2 − 1) = 3. Untuk d = 3, diperoleh Σ₄ (h = 1 + 3(1) = 4). Bandingkan dengan torus T² (g = 1): h = 1 + d(0) = 1, sehingga setiap kover hingga dari torus tetaplah torus. Latihan: Tentukan genus h dari ruang berkover 5-lembar permukaan genus 4 (Σ₄).</p>

  <h4>Batas Cakupan</h4>
  <p>Kover bercabang (branched covers) dan bukti umum rumus Riemann–Hurwitz dirujuk ke Buku 26 dan Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.B dan teori ruang berkover (Buku 26). Memperlihatkan kegunaan praktis presentasi untuk mempelajari kover.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus kover graf r(H) = 1 + d(n − 1) untuk genus permukaan (rumusnya mirip, tetapi untuk permukaan g menggantikan n, bukan 2g).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Grup Pokok Permukaan Kompak Tak-Terorientasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan presentasi kanonik permukaan kompak tertutup tak-terorientasi N_k = #_{i=1}^k ℝP² (k ≥ 1) menggunakan poligon dasar 2k-sisi, memeriksa kasus ℝP² dan botol Klein K, serta menghitung abelisasinya.</p>

  <details>
  <summary><h3>A. Poligon dasar 2k-sisi untuk permukaan N_k = #_{i=1}^k ℝP²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkonstruksi permukaan kompak tak-terorientasi dengan k silang-topi (crosscap) sebagai kuosien poligon 2k-sisi. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Silang-topi (crosscap); kata batas w_k = c₁² c₂² ⋯ c_k²; verifikasi satu kelas simpul; karakteristik Euler χ(N_k) = 2 − k.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k ≥ 1, N_k adalah kuosien poligon P_{2k} dengan 1 sel-0, k sel-1 ({c₁, …, c_k}), dan 1 sel-2 yang ditempel sepanjang kata batas w_k = c₁² c₂² ⋯ c_k². Karakteristik Euler-nya adalah χ(N_k) = 1 − k + 1 = 2 − k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi identifikasi simpul pada P_{2k}: (1) beri label pasangan sisi berurutan c_i, c_i searah di keliling batas; (2) ujung pertama c_i sama dengan pangkal kedua c_i, dan ujung kedua c_i sama dengan pangkal c_{i+1}; (3) penelusuran menunjukkan seluruh 2k sudut jatuh pada satu simpul tunggal; (4) akibatnya 1-rangka adalah buket k lingkaran R_k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 1 (bidang proyektif real ℝP² = N₁): poligon 2-sisi (bigon) dengan batas c₁c₁ memiliki 1 sel-0, 1 sel-1, 1 sel-2, χ = 1. Untuk k = 2 (N₂ ≅ botol Klein K): persegi 4-sisi dengan batas c₁²c₂² memiliki 1 sel-0, 2 sel-1, 1 sel-2, χ = 0. Latihan: Gambarkan poligon 6-sisi untuk N₃ = ℝP² # ℝP² # ℝP² dan lacak identitas keenam sudutnya untuk membuktikan semuanya menyatu menjadi 1 simpul.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti homeomorfisme N₂ ≅ K (perbandingan kata batas c₁²c₂² dan aba⁻¹b) dijelaskan eksplisit pada Subbab 15.C.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 13.B dan Bab 14.A. Fondasi langsung presentasi di Subbab 15.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memberi pangkat negatif pada salah satu c_i sehingga menuliskan c_i c_i⁻¹ (itu akan membatalkan silang-topi menjadi S²).</p>

  </details>

  <details>
  <summary><h3>B. Presentasi kanonik π₁(N_k) = ⟨c₁, …, c_k | c₁² c₂² ⋯ c_k² = 1⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan algoritma 2-rangka Seifert–van Kampen untuk menurunkan presentasi baku grup pokok N_k. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>k pembangkit {c₁, …, c_k}; 1 relator tunggal c₁²c₂²⋯c_k² = 1; kasus k = 1 (ℤ₂) dan k = 2 (grup botol Klein).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k ≥ 1, π₁(N_k) ≅ ⟨c₁, c₂, …, c_k | c₁² c₂² ⋯ c_k² = 1⟩ (Hatcher 2002 §1.2; Massey 1991 Bab IV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penurunan: (1) identifikasi 1-rangka sebagai buket k lingkaran R_k dengan π₁(R_k) = F_k = ⟨c₁, …, c_k⟩; (2) buang titik pusat poligon p ∈ int(P_{2k}) sehingga N_k \ {p} ≃ R_k; (3) tempel kembali cakram D² sepanjang batas c₁²c₂²⋯c_k²; (4) terapkan Subbab 12.B untuk memperoleh kuosien F_k / ⟨⟨c₁²⋯c_k²⟩⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 1: π₁(ℝP²) = ⟨c₁ | c₁² = 1⟩ ≅ ℤ₂. Untuk k = 3: π₁(N₃) = ⟨c₁, c₂, c₃ | c₁²c₂²c₃² = 1⟩. Uji ketidakabelianan N₃: petakan ke S₃ lewat c₁ ↦ (12), c₂ ↦ (23), c₃ ↦ (12); cek relator: (12)²(23)²(12)² = id·id·id = id (sah), secara lebih sederhana petakan c₁ ↦ (12), c₂ ↦ (23), dan c₃ ↦ id — citra ⟨(12), (23)⟩ = S₃ tak-abelian, jadi π₁(N₃) tak-abelian (pola ini berlaku pula untuk semua k ≥ 2 dengan c₃, …, c_k ↦ id). Latihan: Gunakan sifat universal untuk membuktikan π₁(N_k) tak-abelian untuk semua k ≥ 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat bahwa π₁(N_k) bebas torsi untuk semua k ≥ 2 tidak dibuktikan di sini; pembuktian geometris memanfaatkan kover universal ℝ² (Buku 26).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.A dan Bab 12.B. Dimanfaatkan kembali pada abelisasi Subbab 15.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa relasi c₁²c₂²⋯c_k² = 1 berarti setiap c_i berorde 2 (faktanya hanya untuk k = 1).</p>

  </details>

  <details>
  <summary><h3>C. Ekivalensi dua presentasi botol Klein: c₁²c₂² = 1 dan abab⁻¹ = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar melalui transformasi Tietze bahwa presentasi silang-topi N₂ dan presentasi persegi klasik botol Klein K adalah isomorfik. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi pembangkit a = c₁c₂, b = c₁ (atau c₂ = b⁻¹a); kesamaan penutup normal relator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Presentasi G₁ = ⟨c₁, c₂ | c₁²c₂² = 1⟩ isomorfik dengan G₂ = ⟨a, b | abab⁻¹ = 1⟩ (atau setara ⟨a, b | aba⁻¹ = b⁻¹⟩).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transformasi Tietze eksplisit: (1) mulai dari ⟨c₁, c₂ | c₁²c₂² = 1⟩; (2) tambahkan a = c₁c₂ dan b = c₁ (T3); (3) nyatakan c₁ = b dan c₂ = b⁻¹a; (4) substitusikan ke relator: c₁²c₂² = b² (b⁻¹a)(b⁻¹a) = b a b⁻¹ a = 1; (5) lakukan pergeseran siklik (konjugasi oleh b⁻¹) untuk memperoleh a b⁻¹ a b = 1 ⇔ b⁻¹ a b = a⁻¹; ganti b dengan b⁻¹ sehingga menjadi b a b⁻¹ = a⁻¹, lalu tukar nama a ↔ b untuk memperoleh tepat a b a⁻¹ = b⁻¹; (6) hapus c₁, c₂ (T4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek substitusi balik: pada ⟨x, y | x y x⁻¹ = y⁻¹⟩, tetapkan c₁ = x dan c₂ = x⁻¹ y. Hitung c₁² c₂² = x² (x⁻¹y)(x⁻¹y) = x y x⁻¹ y = (y⁻¹) y = 1 (tepat). Sebaliknya c₁c₂ = x(x⁻¹y) = y. Latihan: Tunjukkan bahwa botol Klein memiliki presentasi ketiga ⟨u, v | uvu = v⟩ dengan substitusi eksplisit.</p>

  <h4>Batas Cakupan</h4>
  <p>Secara geometris transformasi ini sesuai dengan operasi potong-dan-tempel (cut-and-paste) pada persegi dasar botol Klein (Massey 1991 Bab I).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.B dan Bab 6.D (Tietze). Contoh ideal penerapan transformasi Tietze pada dua presentasi topologis berbeda.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru saat mensubstitusi invers: menulis (b⁻¹a)² = b⁻²a² padahal b dan a tidak komutatif.</p>

  </details>

  <details>
  <summary><h3>D. Abelisasi π₁(N_k)^{ab} ≅ ℤ^{k−1} ⊕ ℤ₂ dan torsi ℤ₂</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung abelisasi grup pokok permukaan tak-terorientasi menggunakan metode matriks relasi dan membuktikan ketidakisomorfannya dengan semua permukaan terorientasi. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Matriks relasi [2  2  ⋯  2]; transformasi kolom unimodular; hasil ℤ^{k−1} ⊕ ℤ₂; adanya tepat satu faktor torsi ℤ₂.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k ≥ 1, π₁(N_k)^{ab} ≅ ℤ^{k−1} ⊕ ℤ₂. Secara khusus, π₁(N_k) tidak pernah isomorfik dengan π₁(Σ_g) untuk sebarang pasangan (k, g).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur reduksi matriks relasi: (1) relator tunggal c₁²c₂²⋯c_k² = 1 memberi vektor eksponen [2, 2, …, 2] berukuran 1 × k; (2) lakukan operasi kolom C_j ← C_j − C₁ untuk semua j = 2, …, k; (3) matriks berubah menjadi [2, 0, …, 0]; (4) baca langsung kuosien ℤ^k / ⟨(2, 0, …, 0)⟩ ≅ ℤ₂ ⊕ ℤ^{k−1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa kasus kecil: untuk k = 1 (ℝP²), ℤ⁰ ⊕ ℤ₂ = ℤ₂. Untuk k = 2 (K), ℤ¹ ⊕ ℤ₂ = ℤ ⊕ ℤ₂. Untuk k = 3 (N₃), ℤ² ⊕ ℤ₂. Bandingkan dengan Σ_g yang selalu berabelisasi ℤ^{2g} (bebas torsi): karena faktor torsi adalah invarian isomorfisme, tak ada N_k yang ekuivalen homotopi dengan Σ_g. Latihan: Gunakan perubahan basis y₁ = c₁ + c₂ + ⋯ + c_k, y₂ = c₂, …, y_k = c_k untuk memverifikasi 2y₁ = 0 secara langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi torsi ℤ₂ ini membedakan terorientasi vs tak-terorientasi murni dari aljabar, tanpa perlu definisi orientasi manifold (Buku 29).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.B dan Bab 6.B. Bersama Bab 14.D menuntaskan pembedaan seluruh permukaan kompak tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa karena torsi muncul di abelisasi π₁(N_k)^{ab}, maka grup π₁(N_k) sendiri harus memiliki elemen berorde 2 (salah untuk k ≥ 2).</p>

  </details>

  <details>
  <summary><h3>E. Kover orientasi dua-lembar N_k ← Σ_{k−1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung genus permukaan terorientasi yang mengkover N_k secara 2-lembar lewat homomorfisme orientasi φ: π₁(N_k) ↠ ℤ₂. (Massey, 1991; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Homomorfisme orientasi φ(c_i) = 1 ∈ ℤ₂; indeks 2 ker(φ); karakteristik Euler kover χ(Σ_g) = 2χ(N_k) ⇒ g = k − 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k ≥ 1, peta φ: π₁(N_k) → ℤ₂ yang mengirim setiap pembangkit c_i ↦ 1 (mod 2) terdefinisi baik (karena relator memiliki jumlah eksponen genap 2k ≡ 0 mod 2). Kover 2-lembar yang sesuai adalah Σ_{k−1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) uji relator c₁²⋯c_k²: φ(c₁²⋯c_k²) = 2 + 2 + ⋯ + 2 = 2k ≡ 0 (mod 2), sah; (2) karena φ surjektif, ker(φ) berindeks 2 di π₁(N_k); (3) hitung karakteristik Euler kover: 2 − 2g = 2χ(N_k) = 2(2 − k) = 4 − 2k ⇒ g = k − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus k = 1 (ℝP²): g = 1 − 1 = 0, jadi kover 2-lembarnya adalah S² = Σ₀. Kasus k = 2 (botol Klein K): g = 2 − 1 = 1, jadi kover orientasinya adalah torus T² = Σ₁. Kasus k = 3 (N₃): g = 2, jadi kover orientasinya adalah Σ₂. Latihan: Untuk botol Klein ⟨a, b | aba⁻¹ = b⁻¹⟩, tentukan peta φ: π₁(K) → ℤ₂ yang benar agar ker(φ) isomorfik dengan ℤ² dengan menguji apakah ⟨a, b²⟩ atau ⟨a², b⟩ yang bersifat abelian. Kunci ringkas latihan: pada aba⁻¹ = b⁻¹ berlaku a² b a⁻² = b, sehingga ⟨a², b⟩ ≅ ℤ² merupakan subgrup normal indeks 2 yang sesuai dengan kover torus (φ(a) = 1, φ(b) = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kover orientasi dua-lembar dari permukaan tertutup N_k; klasifikasi umum seluruh subgrup berindeks hingga pada π₁(N_k) merujuk Buku 26 dan Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.B–15.D dan Bab 26 (ruang berkover). Menghubungkan kembali Bab 14 dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan homomorfisme φ(c_i) = 1 gagal jika k ganjil (padahal tiap c_i muncul berpangkat 2 sehingga total eksponen 2k selalu genap untuk setiap k).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Jumlah Terhubung Permukaan dan Invarian Euler–Abelisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah operasi geometris jumlah terhubung M₁ # M₂ pada permukaan kompak dengan Seifert–van Kampen, serta menjelaskan identitas aljabar terkenal Dyck: T² # ℝP² ≅ ℝP² # ℝP² # ℝP².</p>

  <details>
  <summary><h3>A. Definisi jumlah terhubung M₁ # M₂ dan dekomposisi terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan operasi jumlah terhubung dua permukaan kompak dengan membuang masing-masing satu cakram terbuka dan menempelkan lingkaran batasnya. (Massey, 1991; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Cakram terbuka D₁ ⊂ M₁, D₂ ⊂ M₂; silinder penggabung S¹ × (−1, 1); dekomposisi U = M₁ \ D₁′ dan V = M₂ \ D₂′ dengan irisan U ∩ V ≅ S¹ × (−1, 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua permukaan tertutup terhubung M₁ dan M₂, jumlah terhubung M₁ # M₂ memiliki dekomposisi terbuka U ≃ M₁ \ {p₁}, V ≃ M₂ \ {p₂}, dan U ∩ V ≅ S¹ × (−1, 1) ≃ S¹ (terhubung jalan). Oleh karena itu π₁(M₁ # M₂) ≅ π₁(M₁ \ {p₁}) ∗_{ℤ} π₁(M₂ \ {p₂}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyusun presentasi jumlah terhubung: (1) tuliskan presentasi π₁(M₁) = ⟨S₁ | r₁⟩ dan π₁(M₂) = ⟨S₂ | r₂⟩ dengan tepat satu relator batas poligon; (2) buang satu titik dari masing-masing, sehingga M_i \ {p_i} punya π₁ bebas F(S_i) dengan gelung batas ∂D_i berupa kata r_i; (3) di irisan S¹, identifikasi pembangkit r₁ dengan r₂⁻¹ (atau r₁r₂ = 1); (4) peroleh π₁(M₁ # M₂) = ⟨S₁ ⊔ S₂ | r₁ r₂ = 1⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Σ₁ # Σ₁ = T² # T² = Σ₂: r₁ = [a₁, b₁] dan r₂ = [a₂, b₂], sehingga amalgamasi sepanjang ℤ menghasilkan ⟨a₁, b₁, a₂, b₂ | [a₁, b₁][a₂, b₂] = 1⟩. Pada ℝP² # ℝP² = K: r₁ = c₁² dan r₂ = c₂², sehingga dihasilkan ⟨c₁, c₂ | c₁² c₂² = 1⟩. Latihan: Gunakan aturan ini untuk menuliskan presentasi π₁ dari jumlah terhubung Σ₂ # N₁.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk jumlah terhubung manifold berdimensi n ≥ 3, irisan U ∩ V ≃ S^{n−1} terhubung sederhana sehingga hasilnya justru produk bebas π₁(M₁) ∗ π₁(M₂).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 14.C dan Bab 15.B. Langsung dipakai untuk membuktikan identitas Dyck di Subbab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa π₁(M₁ # M₂) sama dengan π₁(M₁) ∗ π₁(M₂) (salah di dimensi 2 karena irisan lingkarannya S¹ tidak terhubung sederhana).</p>

  </details>

  <details>
  <summary><h3>B. Teorema Dyck: T² # ℝP² ≅ ℝP² # ℝP² # ℝP² pada level grup pokok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar melalui transformasi Tietze bahwa presentasi ⟨a, b, c | aba⁻¹b⁻¹c² = 1⟩ isomorfik dengan π₁(N₃) = ⟨x, y, z | x²y²z² = 1⟩. (Massey, 1991; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Presentasi T² # ℝP²: ⟨a, b, c | aba⁻¹b⁻¹c² = 1⟩; abelisasi ℤ² ⊕ ℤ₂; transformasi aljabar menuju jumlah tiga kuadrat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat isomorfisme grup ⟨a, b, c | [a, b] c² = 1⟩ ≅ ⟨x, y, z | x² y² z² = 1⟩, yang mencerminkan teorema geometris Dyck: T² # ℝP² ≅ N₃.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rantai transformasi Tietze lengkap dari ⟨x, y, z | x²y²z² = 1⟩: (1) tetapkan p = x dan q = xy (sehingga x = p, y = p⁻¹q), sehingga relator menjadi p²(p⁻¹q)(p⁻¹q)z² = pqp⁻¹qz² = 1; (2) tetapkan c = qz (q = cz⁻¹), diperoleh pcz⁻¹p⁻¹cz = 1; (3) tetapkan u = cz (z = c⁻¹u), diperoleh pcu⁻¹cp⁻¹u = 1; (4) tetapkan a = pc (p = ac⁻¹), diperoleh (ac⁻¹)cu⁻¹c(ca⁻¹)u = au⁻¹c²a⁻¹u = 1; (5) susun ulang secara siklik menjadi ua⁻¹u⁻¹ac⁻² = 1, lalu ganti nama a′ = u, b′ = a⁻¹, dan c′ = c⁻¹ untuk memperoleh ⟨a′, b′, c′ | a′b′a′⁻¹b′⁻¹c′² = 1⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi cepat substitusi balik pada ⟨a′, b′, c′ | a′b′a′⁻¹b′⁻¹c′² = 1⟩: dengan c = c′⁻¹, u = a′, a = b′⁻¹, diperoleh u = cz = a′, a = pc = b′⁻¹, sehingga p = b′⁻¹c′, z = c′u = c′a′, q = cz⁻¹ = c′⁻²a′⁻¹. Sebagai kontrol konsistensi, abelisasi kedua presentasi sama-sama memberikan ℤ² ⊕ ℤ₂ (vektor eksponen [0, 0, 2] untuk [a, b]c² = 1 dan [2, 2, 2] untuk x²y²z² = 1). Latihan: Periksa vektor eksponen abelisasi dari presentasi K # ℝP² = ⟨p, q, c | pqp⁻¹qc² = 1⟩, yaitu [0, 2, 2], dan reduksi menjadi ℤ² ⊕ ℤ₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti geometris penuh dengan gunting-dan-tempel poligon Dyck (mengubah pegangan torus menjadi 2 silang-topi saat ada 1 silang-topi) dirujuk ke Massey (1991) Bab I §5.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16.A dan Bab 15.C. Mengonfirmasi mengapa daftar klasifikasi permukaan kompak cukup memuat Σ_g dan N_k.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa T² # ℝP² berbeda dari N₃ karena yang satu 'memuat torus'.</p>

  </details>

  <details>
  <summary><h3>C. Invarian karakteristik Euler χ dan tabel lengkap permukaan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh hubungan antara genus, jumlah silang-topi, karakteristik Euler, presentasi π₁, dan abelisasi dalam satu peta klasifikasi utuh. (Massey, 1991; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan Σ_g (g = 0, 1, 2, 3) dan N_k (k = 1, 2, 3, 4); sifat χ(M₁ # M₂) = χ(M₁) + χ(M₂) − 2; pasangan ber-Euler sama (T² vs K, Σ₂ vs N₄).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan permukaan berkarakteristik Euler sama: χ(Σ_g) = 2 − 2g dan χ(N_{2g}) = 2 − 2g. Walaupun Euler keduanya identik, π₁(Σ_g)^{ab} ≅ ℤ^{2g} (bebas torsi) sedangkan π₁(N_{2g})^{ab} ≅ ℤ^{2g−1} ⊕ ℤ₂ (bertorsi ℤ₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi permukaan kompak tertutup M dari presentasi atau data χ: (1) hitung abelisasi π₁(M)^{ab}; (2) jika bebas torsi, M terorientasi sehingga M ≅ Σ_g dengan 2g = pangkat(π₁(M)^{ab}); (3) jika memiliki faktor torsi ℤ₂, M tak-terorientasi sehingga M ≅ N_k dengan k − 1 = pangkat bagian bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan pasangan χ = −2: Σ₂ memiliki π₁^{ab} ≅ ℤ⁴, sedangkan N₄ memiliki π₁^{ab} ≅ ℤ³ ⊕ ℤ₂. Keduanya mempunyai χ = −2, 1 sel-0, 4 sel-1, dan 1 sel-2, tetapi tidak homeomorfik dan tidak ekuivalen homotopi. Latihan: Diberikan sebuah poligon 12-sisi dengan seluruh 12 sudut teridentifikasi menjadi 1 simpul, tentukan semua kandidat permukaan tertutup yang mungkin dan cara membedakannya dari abelisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi permukaan tak-kompak atau berbatas (dengan boundary components b ≥ 1) dirujuk ke Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 14.D, Bab 15.D, dan Subbab 16.A. Sintesis menyeluruh blok permukaan kompak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa karakteristik Euler χ saja sudah cukup untuk menentukan permukaan tertutup tanpa informasi orientabilitas atau torsi abelisasi.</p>

  </details>

  <details>
  <summary><h3>D. Permukaan berbatas: mengapa grup pokoknya selalu bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa membuang r ≥ 1 cakram terbuka dari permukaan kompak Σ_g atau N_k selalu menghasilkan ruang yang homotopis dengan graf (grup pokok bebas). (Massey, 1991; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Permukaan kompak dengan b ≥ 1 komponen batas; retraksi deformasi ke 1-rangka; pangkat r = 1 − χ(M) = 2g + b − 1 (terorientasi) atau k + b − 1 (tak-terorientasi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap permukaan kompak terhubung M dengan b ≥ 1 komponen batas terdeformasi-retraksi ke suatu graf berhingga, sehingga π₁(M) bebas dengan pangkat r = 1 − χ(M).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menghitung pangkat grup bebas dari permukaan berbatas: (1) hitung χ(M) = χ(M_tertutup) − b (membuang 1 cakram menurunkan χ sebesar 1); (2) terapkan rumus r = 1 − χ(M); (3) untuk terorientasi genus g dengan b batas: r = 2g + b − 1; (4) untuk tak-terorientasi k silang-topi dengan b batas: r = k + b − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: celana (pair of pants) adalah bola S² dikurangi 3 cakram terbuka (g = 0, b = 3): χ = 2 − 3 = −1, maka π₁(celana) ≅ F₂ (r = 0 + 3 − 1 = 2). Torus berbatas 1 lingkaran (g = 1, b = 1): χ = 0 − 1 = −1, maka π₁ ≅ F₂. Perhatikan bahwa keduanya sama-sama mempunyai π₁ ≅ F₂ (dan keduanya bahkan setara homotopi, meski tidak homeomorfik karena jumlah komponen batas berbeda). Latihan: Hitung pangkat π₁ dari botol Klein berbatas 2 lingkaran dan pita Möbius (k = 1, b = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Dekomposisi celana (pants decomposition) pada permukaan hiperbolik dan koordinat Fenchel–Nielsen dibahas di Buku 29–30.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.C dan Subbab 16.C. Menjelaskan mengapa batas permukaan menghapus relator sel-2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membedakan celana dengan torus berlubang satu hanya memakai grup pokok π₁ (keduanya sama-sama F₂).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan peran permukaan sebagai ruang berkover dan 2-kompleks teladan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kembali hasil Bab 14–16 dengan ruang berkover (Buku 26) untuk memetakan posisi grup permukaan di dalam topologi aljabar. (Massey, 1991; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Kover universal: S² (g = 0, k = 1), ℝ² (Σ_g untuk g ≥ 1, N_k untuk k ≥ 2); grup fundamental sebagai grup tindakan deck.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh permukaan tertutup selain S² dan ℝP² memiliki kover universal ℝ² (terhubung dan kontraktibel), sehingga merupakan ruang asferis K(π, 1) (Hatcher 2002 §1.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan cepat: (1) periksa χ(M) &gt; 0: hanya S² (χ = 2, π₁ = {1}) dan ℝP² (χ = 1, π₁ = ℤ₂); (2) χ(M) = 0: T² (π₁ = ℤ²) dan K (π₁ = ℤ ⋊ ℤ); (3) χ(M) &lt; 0: seluruh Σ_g (g ≥ 2) dan N_k (k ≥ 3) yang memiliki geometri hiperbolik ℍ².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Σ₂, oktagon hiperbolik beraturan dengan semua sudut dalam π/4 tepat mengubin bidang hiperbolik ℍ² (8 × π/4 = 2π di tiap simpul), memvisualisasikan kover universalnya. Pada T², persegi euklides bersudut π/2 mengubin ℝ². Latihan: Kelompokkan kelima ruang {S², ℝP², T², K, N₃} berdasarkan geometri kover universalnya (sferis, euklides, atau hiperbolik).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian geometri Riemann/hiperbolik penuh (teorema uniformisasi) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16.C–16.D dan Buku 26. Menutup blok permukaan (Bab 14–16) sebelum beralih ke analisis presentasi (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ℝP² memiliki kover universal ℝ² (padahal kover universalnya adalah S², sehingga π₂(ℝP²) ≅ ℤ ≠ 0).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Menyederhanakan Presentasi dan Membedakan Grup Tak-Isomorfik</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum persenjataan aljabar praktis untuk membuktikan dua presentasi berbeda (atau sama): transformasi Tietze terarah, uji abelisasi, pencarian pusat dan torsi, serta penghitungan jumlah homomorfisme |Hom(G, H)| ke grup berhingga.</p>

  <details>
  <summary><h3>A. Strategi sistematis menyederhanakan presentasi hasil van Kampen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan kerja praktis untuk merampingkan presentasi yang muncul dari dekomposisi terbuka berlapis. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Eliminasi pembangkit linear; substitusi berulang; uji apakah relator tersisa adalah konsekuensi relator lain; deteksi grup siklik/trivial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Heuristik Tietze efektif: (1) cari relator berpanjang 1 (s = 1) dan hapus s; (2) cari relator yang memuat satu pembangkit s tepat sekali dengan eksponen ±1, selesaikan s dalam huruf lain, lalu substitusikan; (3) periksa apakah ada pasangan pembangkit yang saling komutatif; (4) cek abelisasi sebagai kontrol kewajaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur langkah demi langkah: (1) tulis semua pembangkit dan relator hasil van Kampen dalam satu daftar bersih; (2) terapkan langkah (1)–(2) hingga tidak ada lagi pembangkit linear; (3) cek apakah ada kata yang bisa disederhanakan lewat pergeseran siklik (mis. x a x⁻¹ = 1 ⇒ a = 1); (4) verifikasi setiap langkah tidak merusak keakuratan dengan menghitung ulang abelisasi sebelum dan sesudah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan G = ⟨a, b, c | a = b², b = c³, ac = 1⟩: substitusikan a = b² ke ac = 1 → b²c = 1; substitusikan b = c³ → c⁶c = c⁷ = 1. Hapus a dan b (T4), tersisa ⟨c | c⁷ = 1⟩ ≅ ℤ₇. Cek abelisasi awal: [1 −2 0; 0 1 −3; 1 0 1] memiliki determinan |1(1) + 2(3)| = 7, sesuai dengan ℤ₇. Latihan: Sederhanakan presentasi G = ⟨x, y, z | xy = z, yz = x, xz = y⟩ dan tentukan ordenya.</p>

  <h4>Batas Cakupan</h4>
  <p>Ingat bahwa beberapa presentasi (seperti presentasi trivial tersembunyi) tetap tidak memiliki indikator sederhana; untuk itu gunakan batas di Bab 5.E.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6.D dan Bab 13.B. Menjadi standar pengecekan hasil di Bab 18–20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret pembangkit yang muncul berpangkat 2 (mis. a² = b) seolah-olah bisa disubstitusikan langsung seperti pangkat 1.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan grup via abelisasi dan urutan elemen berhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai dua invarian dasar paling cepat — abelisasi G^{ab} dan ada-tidaknya torsi — untuk membuktikan dua grup tidak isomorfik. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Uji abelisasi G₁^{ab} ≇ G₂^{ab}; uji abelian vs tak-abelian; uji torsi (ada elemen berorde k &gt; 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G₁ ≅ G₂, maka wajib berlaku: (1) G₁^{ab} ≅ G₂^{ab}; (2) G₁ abelian iff G₂ abelian; (3) untuk setiap n ≥ 2, G₁ memuat elemen berorde n iff G₂ memuat elemen berorde n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyaringan berjenjang: (1) bandingkan abelisasi lewat matriks relasi (Bab 6.B); (2) bila abelisasi sama, uji apakah salah satunya abelian sementara satunya tak-abelian (mis. lewat epimorfisme ke grup tak-abelian kecil seperti S₃); (3) bila keduanya tak-abelian, periksa keberadaan elemen berorde hingga atau subgrup ℤ².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dua grup berabelisasi ℤ²: ℤ² (torus T², abelian) dan F₂ (angka delapan R₂, tak-abelian), serta bandingkan dengan ⟨a, b, c | ab = ba, ac = ca, bc = cb, c² = 1⟩ yang berabelisasi ℤ² ⊕ ℤ₂ sehingga langsung terpisah dari ℤ². Contoh abelisasi sama tapi beda: π₁(S¹) = ℤ vs grup trefoil ⟨a, b | a² = b³⟩ (abelisasi sama-sama ℤ, tetapi grup trefoil tak-abelian karena memetakan surjektif ke S₃!). Latihan: Gunakan urutan invarian di atas untuk membedakan ℤ × ℤ₂, ℤ₂ ∗ ℤ, dan K (botol Klein). Kunci ringkas latihan: abelisasi ketiganya sama-sama ℤ ⊕ ℤ₂; ℤ × ℤ₂ abelian, sedangkan ℤ₂ ∗ ℤ dan K tak-abelian; ℤ₂ ∗ ℤ memuat elemen berorde 2, sedangkan K bebas torsi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup uji abelisasi, sifat abelian, dan keberadaan torsi; invarian penghitungan homomorfisme ke grup berhingga dibahas di Subbab 17.C.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6.B dan Bab 2.E. Dilengkapi oleh invarian |Hom(G, H)| pada Subbab 17.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan G₁ ≅ G₂ hanya karena seluruh uji dasar (abelisasi dan orde elemen) memberikan hasil sama.</p>

  </details>

  <details>
  <summary><h3>C. Invarian jumlah homomorfisme |Hom(G, H)| ke grup berhingga H</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sifat universal presentasi (Bab 5.B) untuk menghitung jumlah eksak homomorfisme dari G ke grup target berhingga seperti S₃, A₄, atau D₄. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Penghitungan solusi tupel (h₁, …, h_n) ∈ H^n yang memenuhi seluruh relator R; invarian isomorfisme |Hom(G, H)|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap grup berhingga tetap H, fungsi G ↦ |Hom(G, H)| adalah invarian isomorfisme. Untuk presentasi G = ⟨s₁, …, s_n | r₁, …, r_m⟩, |Hom(G, H)| sama dengan banyaknya tupel (h₁, …, h_n) ∈ H^n sehingga r_i(h₁, …, h_n) = 1_H untuk seluruh i = 1, …, m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perhitungan |Hom(G, S₃)|: (1) daftar semua elemen S₃ beserta ordenya: 1 elemen orde 1, 3 transposisi orde 2, 2 siklus-3 orde 3; (2) petakan tiap pembangkit s_j ke elemen S₃ yang memenuhi relator; (3) hitung jumlah tupel sah secara sistematis; (4) bandingkan hasil untuk G₁ dan G₂ — bila berbeda, G₁ ≇ G₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung |Hom(G, S₃)| untuk grup trefoil G₁ = ⟨a, b | a² = b³⟩ dan G₂ = ℤ (S¹): di G₂ = ⟨t | ∅⟩, t dapat dipetakan ke semua 6 elemen S₃, jadi |Hom(ℤ, S₃)| = 6. Di G₁ = ⟨a, b | a² = b³⟩, di S₃, himpunan nilai kuadrat adalah {a² : a ∈ S₃} = {id, (123), (132)} dan himpunan nilai pangkat tiga adalah {b³ : b ∈ S₃} = {id, (12), (13), (23)}, sehingga irisan keduanya hanyalah {id}. Maka a² = id (4 pilihan: id atau 3 transposisi) dan b³ = id (3 pilihan: id atau 2 siklus-3). Total |Hom(G₁, S₃)| = 4 × 3 = 12 ≠ 6. Maka G₁ ≇ ℤ. Latihan: Hitung |Hom(G, S₃)| untuk grup simpul torus T(2, 5) = ⟨a, b | a² = b⁵⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk penghitungan dengan H besar, disarankan membagi berdasarkan kelas konjugasi atau memakai perhitungan komputer terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.B dan Bab 5.B. Metode paling kuat di tingkat dasar untuk membedakan presentasi tak-abelian.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan homomorfisme trivial (semua pembangkit dipetakan ke 1_H) saat menghitung total |Hom(G, H)|.</p>

  </details>

  <details>
  <summary><h3>D. Menggunakan pusat grup Z(G) untuk memisahkan presentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan cara menghitung atau membuktikan ketidak-trivialan pusat grup Z(G) langsung dari relasi presentasi. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Pusat Z(G) = {z ∈ G : zg = gz ∀ g ∈ G}; contoh Z(⟨a, b | a² = b³⟩) = ⟨a²⟩ nontrival vs Z(F₂) = {1} trivial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G₁ ≅ G₂, maka Z(G₁) ≅ Z(G₂). Elemen z ∈ G masuk ke pusat Z(G) jika dan hanya jika z komutatif dengan setiap pembangkit s ∈ S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur memeriksa apakah kata z di pusat: (1) uji z s z⁻¹ = s untuk setiap pembangkit s ∈ S memakai relasi presentasi; (2) bila semua benar, maka z ∈ Z(G); (3) untuk membuktikan z ≠ 1 di G, cukup tunjukkan ada homomorfisme φ: G → H dengan φ(z) ≠ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada grup simpul trefoil G = ⟨a, b | a² = b³⟩, elemen z = a² = b³ jelas komutatif dengan a (karena a·a² = a²·a) dan dengan b (karena b·b³ = b³·b). Jadi z ∈ Z(G). Uji ketidak-trivialannya memakai abelisasi φ: G → ℤ dengan φ(a) = 3, φ(b) = 2 (cek: φ(a²) = 6 = φ(b³)): diperoleh φ(z) = 6 ≠ 0, sehingga z memiliki orde tak-berhingga dan Z(G) ≅ ℤ. Ini sekaligus membedakan G dari F₂ maupun ℤ₂ ∗ ℤ₃ (yang pusatnya trivial). Latihan: Buktikan bahwa pada grup simpul torus T(p, q) = ⟨a, b | a^p = b^q⟩ (dengan FPB(p, q) = 1), elemen a^p = b^q berada di pusat dan berorde tak-berhingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Membuktikan bahwa tidak ada elemen lain di pusat (yaitu Z(G) = ⟨a²⟩ tepat) memakai sifat Z(ℤ₂ ∗ ℤ₃) = {1} dari Bab 2.D.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.C dan Bab 3.E. Sangat penting pada klasifikasi grup simpul torus di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim sebuah elemen z berada di pusat hanya karena z komutatif dengan satu pembangkit.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pembedaan dua grup pokok ruang topologi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur keputusan (decision tree) terpadu bagi pembaca saat ingin membuktikan apakah dua ruang X dan Y memiliki grup pokok berbeda. (Lyndon & Schupp, 2001; Robinson, 1996)</p>

  <h4>Poin bahasan</h4>
  <p>Alur berurutan: kardinalitas/abelian → abelisasi G^{ab} → torsi → pusat Z(G) → |Hom(G, S₃)| / grup hingga → subgrup indeks kecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila salah satu invarian dalam daftar periksa berbeda nilainya antara π₁(X) dan π₁(Y), maka X dan Y pasti tidak ekuivalen homotopi (dan otomatis tidak homeomorfik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur eksekusi cepat: (1) uji apakah salah satu trivial dan satunya tak-trivial; (2) hitung dan bandingkan abelisasi; (3) uji sifat abelian; (4) periksa pusat dan torsi; (5) hitung |Hom(π₁, S₃)| atau |Hom(π₁, A₄)|; (6) bila semua masih sama, uji apakah keduanya memang isomorfik dengan mencari transformasi Tietze eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bedakan ketiga ruang: T² ∨ S¹, ℝP² # T², dan S¹ ∨ S¹ ∨ S¹. Abelisasi berturut-turut: ℤ³, ℤ² ⊕ ℤ₂, dan ℤ³. Ini langsung memisahkan ℝP² # T² dari dua lainnya. Untuk memisahkan T² ∨ S¹ (π₁ = ℤ² ∗ ℤ) dari R₃ (π₁ = F₃), bandingkan |Hom(−, S₃)|: F₃ memiliki 6³ = 216 homomorfisme, sedangkan ℤ² ∗ ℤ memiliki |Hom(ℤ², S₃)| × 6. Di S₃, pasangan elemen yang saling komutatif: 1×6 + 3×2 + 2×3 = 18 pasangan, sehingga |Hom(ℤ² ∗ ℤ, S₃)| = 18 × 6 = 108 ≠ 216. Langsung terpisah! Latihan: Hitung |Hom(G, S₃)| untuk π₁(Σ₂) dan bandingkan dengan |Hom(F₄, S₃)|.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila semua invarian di atas cocok, metode ini belum cukup untuk membuktikan isomorfisme; isomorfisme wajib dibuktikan dengan peta eksplisit dua arah atau Tietze.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.A–17.D. Mengakhiri bab strategi aljabar sebelum bab contoh tandingan topologis (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan dua ruang tidak homeomorfik hanya karena rumus presentasi π₁-nya tampak berbeda panjangnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Komplemen Lingkaran, Konus, dan Contoh Tandingan van Kampen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji ketangkasan penggunaan Seifert–van Kampen pada konstruksi topologis yang sering menjebak: kerucut (cone), suspensi, komplemen subruang di ℝ³ (termasuk lingkaran yang bertaut), dan jebakan kover tak-standar.</p>

  <details>
  <summary><h3>A. Kerucut CX dan suspensi SX: mengapa π₁(SX) selalu trivial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan menggunakan Seifert–van Kampen bahwa suspensi SX dari setiap ruang terhubung jalan X bersifat terhubung sederhana. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Kerucut CX = (X × [0, 1]) / (X × {1}); suspensi SX = (X × [−1, 1]) / (X × {−1}, X × {1}); sifat kontraktibel CX.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X adalah ruang tak-kosong terhubung jalan, maka kerucut CX kontraktibel (π₁(CX) = {1}) dan suspensi SX memenuhi π₁(SX) = {1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti untuk SX: (1) definisikan dua potongan terbuka U = SX \ {kutub utara} dan V = SX \ {kutub selatan}; (2) U terdeformasi-retraksi ke kutub selatan sehingga U kontraktibel (π₁(U) = {1}); demikian pula V kontraktibel (π₁(V) = {1}); (3) irisan U ∩ V ≅ X × (−1, 1) terhubung jalan karena X terhubung jalan; (4) terapkan Seifert–van Kampen: π₁(SX) ≅ {1} ∗_{π₁(X)} {1} = {1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus khusus: suspensi dari lingkaran S¹ adalah bola S², sehingga langsung terkonfirmasi π₁(S²) = {1}. Suspensi dari torus T² adalah ST², yang ternyata terhubung sederhana meski bukan manifold. Bandingkan bila X tidak terhubung jalan, misalnya X = S⁰ = {−1, +1}: maka SX = S¹, dan syarat keterhubungan U ∩ V gagal karena S⁰ × (−1, 1) punya 2 komponen jalan — dan memang π₁(S¹) = ℤ ≠ {1}. Latihan: Jelaskan mengapa pada X = ℝP² ⊔ S¹, π₁(SX) tidak trivial dan hitung nilainya secara tepat. Kunci ringkas latihan: suspensi gabungan terpisah dari dua ruang terhubung jalan membentuk dua kutub yang dihubungkan oleh dua bagian kontraktibel sehingga setara homotopi dengan S¹ (π₁ ≅ ℤ).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas grup pokok kerucut dan suspensi biasa (unreduced suspension); suspensi tereduksi dan teorema suspensi Freudenthal berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7.A dan Bab 8.A. Mengilustrasikan peran tajam syarat keterhubungan jalan pada ruang abstrak.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa π₁(SX) = {1} untuk setiap ruang X termasuk X yang tidak terhubung jalan.</p>

  </details>

  <details>
  <summary><h3>B. Komplemen lingkaran di ℝ³: bukti bahwa π₁(ℝ³ \ S¹) ≅ ℤ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung grup pokok komplemen lingkaran standar S¹ di dalam ℝ³ (atau S³) dengan dekomposisi Seifert–van Kampen. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Lingkaran satuan S¹ = {(x, y, 0) : x² + y² = 1} ⊂ ℝ³; kompakfikasi S³ \ S¹; torus penuh / sumbu z; hasil π₁(ℝ³ \ S¹) ≅ ℤ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lingkaran standar S¹ ⊂ ℝ³, komplemen ℝ³ \ S¹ terdeformasi-retraksi ke S¹ ∨ S² sehingga π₁(ℝ³ \ S¹) ≅ ℤ. Pada S³, S³ \ S¹ ≅ S¹ × ℝ² sehingga π₁(S³ \ S¹) ≅ ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada ℝ³ \ S¹ melalui kompakfikasi satu titik S³ (Hatcher 2002 Contoh 1.23): (1) pandang S³ = {(z₁, z₂) ∈ ℂ² : |z₁|² + |z₂|² = 1} dengan lingkaran standar S¹ = {z₂ = 0}; (2) tunjukkan S³ \ S¹ ≅ S¹ × ℝ² sehingga π₁(S³ \ S¹) ≅ ℤ; (3) buang satu titik ∞ ∈ S³ \ S¹ untuk memperoleh ℝ³ \ S¹, dan berdasarkan Bab 7.E serta Bab 12.F (membuang satu titik dari 3-manifold tidak mengubah π₁ karena lingkungan bola berlubang B³ \ {∞} ≃ S² terhubung sederhana), simpulkan π₁(ℝ³ \ S¹) ≅ ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai pengingat bahaya pemotongan naif pada ℝ³ \ S¹: memilih U = ℝ³ \ D² (komplemen cakram tertutup satuan) dan V = B((0,0,0), 1) memang memberikan U ≃ S² dan V ≃ {0} (keduanya terhubung sederhana), tetapi irisan U ∩ V = B((0,0,0), 1) \ {(x, y, 0)} terpecah menjadi dua belahan terbuka sehingga syarat keterhubungan jalan irisan gagal. Dengan kompakfikasi S³ \ S¹ ≅ S¹ × ℝ², diperoleh π₁(ℝ³ \ S¹) ≅ π₁(S³ \ S¹) ≅ ℤ tanpa jebakan irisan terputus. Latihan: Tunjukkan secara eksplisit mengapa ℝ³ \ (S¹ ∪ sumbu z) homeomorfik ke T² × ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan untuk simpul non-trivial (bukan lingkaran standar) memerlukan metode Wirtinger atau dekomposisi torus yang dibahas di Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7.E dan Bab 12.F. Memperlihatkan jebakan dekomposisi naif dan kekuatan kompakfikasi satu titik S³.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa π₁(ℝ³ \ S¹) = {1} hanya karena ℝ³ \ {titik} terhubung sederhana (di ℝ³, objek berdimensi kodimensi 2 menghasilkan π₁ nontrival).</p>

  </details>

  <details>
  <summary><h3>C. Komplemen dua lingkaran di ℝ³: lepas versus bertaut (Hopf link)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan grup pokok komplemen dua lingkaran terpisah dengan komplemen kaitan Hopf (Hopf link) di ℝ³. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Dua lingkaran lepas (unlink) L₀: π₁(ℝ³ \ L₀) ≅ F₂; kaitan Hopf L_H: π₁(S³ \ L_H) ≅ ℤ² (karena S³ \ L_H ≅ T² × ℝ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kaitan Hopf L_H = {z₁ = 0} ∪ {z₂ = 0} di S³ ⊂ ℂ², komplemennya adalah {(z₁, z₂) ∈ S³ : z₁ ≠ 0, z₂ ≠ 0} yang homeomorfik ke S¹ × S¹ × (0, π/2) ≃ T², sehingga π₁(S³ \ L_H) ≅ ℤ² (abelian!). Sebaliknya, untuk dua lingkaran lepas L₀, π₁(S³ \ L₀) ≅ ℤ ∗ ℤ = F₂ (tak-abelian!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembuktian L_H vs L₀: (1) untuk L_H, tulis z₁ = r e^{iθ}, z₂ = √(1 − r²) e^{iφ} dengan r ∈ (0, 1); pemetaan (z₁, z₂) ↦ (e^{iθ}, e^{iφ}, r) adalah homeomorfisme ke T² × (0, 1); (2) untuk L₀, pisahkan kedua lingkaran dengan bidang datar H ⊂ ℝ³ menjadi dua setengah-ruang terbuka U, V yang irisannya H ≅ ℝ² kontraktibel, sehingga π₁(ℝ³ \ L₀) ≅ π₁(U) ∗_{1} π₁(V) ≅ ℤ ∗ ℤ = F₂; (3) karena ℤ² ≇ F₂, keduanya tidak dapat dilepas (unlinked).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembuktian ini memberikan bukti topologis murni yang sangat elegan bahwa dua mata rantai kaitan Hopf tidak dapat dipisahkan di ℝ³ tanpa memotong salah satunya. Latihan: Gunakan fakta π₁(S³ \ L) ≅ π₁(ℝ³ \ L) (membuang 1 titik dari 3-manifold tak mengubah π₁) untuk memverifikasi bahwa komplemen dua garis sejajar di ℝ³ memiliki π₁ ≅ F₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kaitan Borromean atau simpul hiperbolik lainnya dilanjutkan pada Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 18.B dan Bab 2.D. Aplikasi memukau Seifert–van Kampen pada topologi dimensi 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa π₁(ℝ³ \ (dua lingkaran lepas)) adalah ℤ² karena ada dua lingkaran.</p>

  </details>

  <details>
  <summary><h3>D. Perangkap dekomposisi dua-setengah-ruang pada ruang berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesalahan umum saat memotong ruang berdimensi 3 dengan bidang datar yang memotong objek terbuang (lingkaran/garis). (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Potongan bidang memotong S¹ di dua titik; irisan menjadi ℝ² \ {2 titik} yang punya π₁ ≅ F₂; pengamatan pembatalan relator.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika lingkaran S¹ ⊂ ℝ³ dipotong melintang oleh bidang datar H = {x = 0}, maka U = {x &gt; −ε} \ S¹ dan V = {x &lt; ε} \ S¹ keduanya ≅ ℝ³ \ (busur) ≅ ℝ³ (kontraktibel!), tetapi irisan U ∩ V = (−ε, ε) × (ℝ² \ {2 titik}) ≃ R₂ yang ber-π₁ ≅ F₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi kasus ini: (1) pastikan apakah irisan U ∩ V terhubung jalan — ya, ℝ² \ {2 titik} terhubung jalan; (2) perhatikan bahwa pada U ∩ V ada dua pembangkit a, b (mengelilingi kedua titik potong S¹); (3) di dalam U (sebelah kanan), busur S¹ menghubungkan kedua titik sehingga memaksa relasi ab = 1; (4) di dalam V (sebelah kiri), busur S¹ memaksa relasi yang sama ab = 1; (5) hasilnya bukan {1}, melainkan ⟨a, b | ab = 1⟩ ≅ ℤ!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan umum yang sering terjadi adalah mengklaim bahwa setengah-ruang U = {x &gt; −ε} \ (setengah lingkaran) bersifat kontraktibel sehingga menyimpulkan pushout pasti trivial {1}. Faktanya, sebuah gelung yang mengait setengah lingkaran di dalam U tidak dapat dikerutkan, sehingga π₁(U) = ⟨t⟩ ≅ ℤ dan π₁(V) = ⟨s⟩ ≅ ℤ. Dengan irisan U ∩ V ≃ ℝ² \ {2 titik} yang memiliki π₁(U ∩ V) = ⟨a, b⟩ ≅ F₂ serta peta inklusi φ₁(a) = t, φ₁(b) = t⁻¹ dan φ₂(a) = s, φ₂(b) = s⁻¹, pushout Seifert–van Kampen menghasilkan ⟨t, s | t = s, t⁻¹ = s⁻¹⟩ ≅ ℤ secara konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi tajam ini menegaskan mengapa sebelum menulis π₁(U) = {1}, seseorang wajib memeriksa apakah sebuah busur yang ujung-ujungnya di batas dapat dikerutkan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 18.B dan Bab 3.A. Menghindarkan jebakan visual dalam topologi 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa komplemen setengah lingkaran di dalam setengah-ruang terbuka adalah kontraktibel (padahal ia masih mengait gelung ℤ!).</p>

  </details>

  <details>
  <summary><h3>E. Komplemen titik di ℝ^n dan perbedaan tajam antar-dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan π₁(ℝ^n \ {0}) untuk n = 1, 2, 3, … sebagai pengingat hubungan dimensi bola dengan syarat irisan Seifert–van Kampen. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Retraksi deformasi radial ℝ^n \ {0} → S^{n−1}; klasifikasi berdasarkan n = 1 (tak-terhubung), n = 2 (ℤ), n ≥ 3 ({1}).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap n ≥ 1, ℝ^n \ {0} terdeformasi-retraksi ke S^{n−1}. Akibatnya π₁(ℝ^1 \ {0}, 1) = {1} (hanya melihat komponen positif), π₁(ℝ² \ {0}) ≅ ℤ, dan π₁(ℝ^n \ {0}) = {1} untuk semua n ≥ 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi komplemen k titik berbeda di ℝ^n: (1) bila n = 2, gunakan Bab 9.E → F_k; (2) bila n ≥ 3, gunakan induksi Seifert–van Kampen dengan bola terbuka U sekitar p_k dan V = ℝ^n \ {p_k}: irisan U ∩ V ≅ S^{n−1} × (0, 1) terhubung sederhana, sehingga π₁(ℝ^n \ {p₁, …, p_k}) = {1} untuk semua k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsekuensi topologis langsung: ℝ² tidak pernah homeomorfik dengan ℝ^n (n ≥ 3) karena membuang 1 titik membuat π₁(ℝ² \ {p}) = ℤ sedangkan π₁(ℝ^n \ {p}) = {1}. Demikian pula ℝ¹ tidak homeomorfik dengan ℝ^n (n ≥ 2) karena membuang 1 titik memutus keterhubungan jalan ℝ¹. Latihan: Buktikan bahwa ℝ² \ {2 titik} tidak homeomorfik dengan ℝ² \ {3 titik} menggunakan abelisasi grup pokoknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti invariansi dimensi umum ℝ^m ≇ ℝ^n untuk m, n ≥ 3 memerlukan homologi singular H_k (Buku 31–33).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7.E dan Bab 9.E. Ringkasan jernih perbandingan dimensi ruang euklides.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus F_k (untuk bidang ℝ² berlubang k titik) secara membabi buta pada ruang ℝ³ berlubang k titik.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan katalog contoh tandingan Seifert–van Kampen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun satu tabel ringkas seluruh contoh tandingan kegagalan hipotesis yang telah dibedah sepanjang buku untuk referensi cepat pembaca. (Hatcher, 2002; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <p>Pelanggaran irisan tak-terhubung (S¹); pelanggaran irisan tripel (kover 3 busur S¹); pelanggaran keterbukaan/NDR (Anting Hawaii ℍ); pelanggaran titik pangkal baik (baji patologis).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hipotesis teorema Seifert–van Kampen (X = U ∪ V, U &amp; V terbuka, x₀ ∈ U ∩ V, U, V, U ∩ V terhubung jalan, serta U_α ∩ U_β ∩ U_γ terhubung jalan untuk kover 3+) bersifat independen dan tak dapat dihapus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit cepat setiap kali hasil perhitungan π₁ terasa mencurigakan: (1) periksa keterhubungan jalan irisan ganda; (2) periksa keterhubungan jalan irisan tripel jika ada ≥ 3 himpunan; (3) periksa apakah himpunan terbuka benar-benar terbuka dalam topologi X (bukan sekadar topologi induksi keliru); (4) cek apakah semua himpunan memuat titik pangkal x₀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus uji diagnostik: (a) S¹ = A ∪ B dengan A, B dua busur tertutup (gagal: U ∩ V dua komponen); (b) ℍ = ganjil ∪ genap (gagal: tidak ada perluasan terbuka retrak); (c) S¹ = U₁ ∪ U₂ ∪ U₃ tiga busur panjang 2/3 (gagal: U₁ ∩ U₂ ∩ U₃ = ∅); (d) S¹ ∨ S¹ salah hitung jadi ℤ² (gagal: menganggap pushout bersifat komutatif!). Latihan: Cocokkan empat hipotesis teorema dengan empat contoh tandingan di atas dan jelaskan secara singkat hasil keliru apa yang muncul jika hipotesisnya diabaikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog ini tidak mencakup patologi teori himpunan lanjutan seperti ruang panjang (long line) atau garis Warsaw (Warsaw circle).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7–9 dan Subbab 18.A–18.E. Menutup bab evaluasi kritis dan mengantar ke aplikasi awal di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal daftar contoh tandingan tanpa mampu menunjuk hipotesis spesifik mana yang dilanggar oleh masing-masing contoh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Aplikasi Awal: Presentasi Grup Simpul Torus dan Wirtinger</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan dua aplikasi awal paling ikonik Seifert–van Kampen pada teori simpul 3-dimensi: perhitungan langsung grup simpul torus T(p, q) ≅ ⟨a, b | a^p = b^q⟩ dan algoritma presentasi Wirtinger untuk diagram simpul umum.</p>

  <details>
  <summary><h3>A. Definisi simpul torus T(p, q) dan dekomposisi torus solid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan simpul torus T(p, q) pada permukaan torus standar T² ⊂ S³ dan menyiapkan dekomposisi terbuka dua torus solid. (Lickorish, 1997; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Bilangan bulat koprima p, q ≥ 2 dengan FPB(p, q) = 1; dekomposisi Heegaard S³ = V₁ ∪_{T²} V₂; lingkaran meridian dan longitudinal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S³ = {(z₁, z₂) ∈ ℂ² : |z₁|² + |z₂|² = 1} dipecah menjadi dua torus solid V₁ = {|z₁| ≤ 1/√2} dan V₂ = {|z₂| ≤ 1/√2} yang beririsan di torus standar T² = {|z₁| = |z₂| = 1/√2}. Simpul torus T(p, q) adalah kurva (e^{ipθ}, e^{iqθ})/√2 di atas T².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyusun potongan terbuka pada X = S³ \ T(p, q): (1) perluas V₁ \ T(p, q) menjadi U = (V₁ ∪ kerah tipis) \ T(p, q) yang terdeformasi-retraksi ke lingkaran inti V₁ (sehingga π₁(U) = ⟨a⟩ ≅ ℤ); (2) perluas V₂ \ T(p, q) menjadi W = (V₂ ∪ kerah tipis) \ T(p, q) yang terdeformasi-retraksi ke lingkaran inti V₂ (sehingga π₁(W) = ⟨b⟩ ≅ ℤ); (3) irisan U ∩ W terdeformasi-retraksi ke T² \ T(p, q) ≅ S¹ × ℝ (sebuah pita silinder terbuka, π₁(U ∩ W) = ⟨c⟩ ≅ ℤ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bagaimana kurva T(p, q) melilit torus T² tepat p kali ke arah sumbu pertama (a) dan q kali ke arah sumbu kedua (b). Karena FPB(p, q) = 1, kurva tersebut membentuk satu komponen tunggal (sebuah simpul, bukan kaitan banyak komponen). Untuk p = 2, q = 3 diperoleh simpul trefoil T(2, 3). Latihan: Jelaskan apa yang terjadi jika FPB(p, q) = 2 (misalnya p = 2, q = 4) terhadap jumlah komponen kurva di atas T².</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi ini dibatasi pada konstruksi awal presentasi; invarian polinomial simpul (Alexander/Jones) dan simpul hiperbolik dibahas mendalam pada Buku 28 dan Lickorish (1997).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3.E dan Bab 7.A. Menyiapkan penurunan presentasi pada Subbab 19.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara arah lilitan p (pada lingkaran inti V₁) dan q (pada lingkaran inti V₂) ketika menuliskan relasi amalgamasi.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan presentasi π₁(S³ \ T(p, q)) ≅ ⟨a, b | a^p = b^q⟩</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema Seifert–van Kampen pada dekomposisi torus solid untuk membuktikan presentasi grup simpul torus dan membuktikan ketidak-trivialannya. (Lickorish, 1997; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Peta inklusi φ₁(c) = a^p dan φ₂(c) = b^q; produk bebas beramalgamasi ℤ ∗_ℤ ℤ; bukti simpul trefoil benar-benar tersimpul.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat koprima p, q ≥ 2, grup simpul torus memiliki presentasi π₁(S³ \ T(p, q)) ≅ ⟨a, b | a^p = b^q⟩ (Hatcher 2002 Contoh 1.24; Lickorish 1997).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti ketidak-trivialan simpul (bahwa T(p, q) bukan simpul trivial / unknot): (1) gunakan sifat pushout untuk memperoleh G = ⟨a, b | a^p = b^q⟩; (2) bagi G oleh pusat ⟨a^p⟩ = ⟨b^q⟩ untuk mendapatkan kuosien G / Z ≅ ℤ_p ∗ ℤ_q; (3) karena p, q ≥ 2, produk bebas ℤ_p ∗ ℤ_q tak-abelian; (4) akibatnya G tak-abelian sehingga G ≇ ℤ = π₁(S³ \ unknot).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk simpul trefoil T(2, 3), diperoleh ⟨a, b | a² = b³⟩. Kuosien oleh ⟨a²⟩ memberi ℤ₂ ∗ ℤ₃ yang tak-abelian (bahkan memetakan surjektif ke S₃ melalui a ↦ (12), b ↦ (123)). Sedangkan untuk T(3, 5), diperoleh ⟨a, b | a³ = b⁵⟩ yang kuosiennya ℤ₃ ∗ ℤ₅. Perhatikan pula bahwa T(p, q) ≅ T(q, p) karena tukar pembangkit a ↔ b memberi ⟨a, b | a^p = b^q⟩ ≅ ⟨b, a | b^q = a^p⟩. Latihan: Buktikan menggunakan |Hom(−, ℤ_p ∗ ℤ_q)| atau pusat bahwa T(2, 3) dan T(2, 5) memiliki grup simpul yang tidak isomorfik.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi lengkap seluruh grup simpul torus (bahwa T(p, q) ≅ T(p′, q′) iff {p, q} = {p′, q′}) merujuk literatur teori simpul lanjutan (Lickorish 1997).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 19.A dan Bab 17.D. Menghubungkan kembali contoh PSL₂(ℤ) di Bab 3.E ke geometri 3-dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan abelisasi π₁(S³ \ T(p, q))^{ab} untuk membedakan trefoil dari unknot (gagal total karena abelisasi setiap grup simpul selalu ℤ).</p>

  </details>

  <details>
  <summary><h3>C. Gagasan geometris presentasi Wirtinger dari diagram simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan algoritma presentasi Wirtinger yang mengaitkan setiap busur atas (over-arc) diagram simpul dengan satu pembangkit dan setiap persilangan dengan satu relasi konjugasi. (Lickorish, 1997; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Diagram simpul terorientasi dengan n busur atas dan n persilangan; pembangkit x_i (gelung meridian di sekitar busur ke-i); aturan tanda persilangan positif dan negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk diagram simpul terorientasi dengan n busur x₁, …, x_n dan n persilangan c₁, …, c_n, presentasi Wirtinger memiliki bentuk ⟨x₁, …, x_n | r₁, …, r_n⟩ dengan setiap relator r_k berpola x_i x_j x_i⁻¹ x_k⁻¹ = 1 (persilangan positif) atau x_i⁻¹ x_j x_i x_k⁻¹ = 1 (persilangan negatif) (Hatcher 2002 §1.2; Lickorish 1997 Bab 11).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur membangun presentasi Wirtinger: (1) orientasikan simpul dan beri label berurutan x₁, …, x_n pada setiap busur yang tidak terputus (berhenti hanya di under-crossing); (2) letakkan titik pangkal p jauh di atas bidang proyeksi (di mata pengamat); (3) x_i adalah gelung dari p turun melingkari busur i menurut aturan tangan kanan lalu kembali ke p; (4) di setiap persilangan di mana busur i melintas di atas transisi busur j → k, catat relasi konjugasi x_k = x_i x_j x_i⁻¹ (atau x_i⁻¹ x_j x_i sesuai arah tangan kanan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sifat ajaib presentasi Wirtinger: satu relator dari n relator selalu merupakan konsekuensi dari n − 1 relator lainnya (karena batas bola besar di sekitar seluruh diagram trivial di S³ \ K). Selain itu, abelisasi dari setiap relasi x_k = x_i x_j x_i⁻¹ selalu memberikan x_k = x_j, sehingga seluruh pembangkit x₁ = x₂ = ⋯ = x_n menyatu dan selalu menghasilkan abelisasi ℤ. Latihan: Gambarkan diagram simpul unknot dengan 1 lilitan (satu persilangan) dan tuliskan relasi Wirtinger yang muncul untuk memastikan hasilnya ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian penuh Wirtinger memakai kotak prisma Seifert–van Kampen dirujuk ke Hatcher (2002) hal. 54–55 dan Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7.A dan Bab 12.B. Pengantar operasional yang sangat bermanfaat sebelum masuk ke teori simpul penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah arah tangan kanan pada persilangan positif versus negatif sehingga menukar x_i x_j x_i⁻¹ dengan x_i⁻¹ x_j x_i.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung presentasi Wirtinger simpul trefoil dan ekivalensinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan algoritma Wirtinger pada diagram 3-persilangan simpul trefoil dan membuktikan hasilnya isomorfik dengan ⟨a, b | a² = b³⟩. (Lickorish, 1997; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Diagram trefoil dengan 3 busur x₁, x₂, x₃; tiga relasi konjugasi x₁x₂x₁⁻¹ = x₃, x₂x₃x₂⁻¹ = x₁, x₃x₁x₃⁻¹ = x₂; eliminasi x₃ via Tietze menjadi ⟨x₁, x₂ | x₁x₂x₁ = x₂x₁x₂⟩.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Presentasi Wirtinger simpul trefoil tereduksi menjadi presentasi kepang (braid presentation) ⟨x, y | xyx = yxy⟩, yang isomorfik dengan presentasi torus ⟨a, b | a² = b³⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transformasi Tietze membuktikan ⟨x, y | xyx = yxy⟩ ≅ ⟨a, b | a² = b³⟩: (1) tambahkan a = xyx dan b = xy (T3); (2) verifikasi bahwa x = b⁻¹a (karena b⁻¹a = y⁻¹x⁻¹xyx = x) dan y = x⁻¹b = a⁻¹b²; (3) periksa relator: xyx = a, sedangkan yxy = (a⁻¹b²)(b⁻¹a)(a⁻¹b²) = a⁻¹b³. Menyamakan keduanya memberi a = a⁻¹b³ ⇔ a² = b³; (4) hapus x dan y (T4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi balik di ⟨a, b | a² = b³⟩: tetapkan x = b⁻¹a dan y = a⁻¹b². Hitung xy = (b⁻¹a)(a⁻¹b²) = b. Hitung xyx = b(b⁻¹a) = a. Hitung yxy = (a⁻¹b²)b = a⁻¹b³ = a⁻¹a² = a. Jadi xyx = yxy terpenuhi eksak. Latihan: Gunakan transformasi ini untuk memetakan trefoil langsung ke grup simetri S₃ dengan x ↦ (12), y ↦ (23) lalu hitung citra a dan b (harus berorde 2 dan 3). Kunci ringkas latihan: a = xyx ↦ (12)(23)(12) = (13) (orde 2) dan b = xy ↦ (12)(23) = (123) (orde 3), sesuai Bab 3.E.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas simpul trefoil T(2, 3); perluasan presentasi Wirtinger untuk simpul figure-eight dan simpul berpersilangan banyak merujuk Buku 28 dan Lickorish (1997).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 19.B–19.C dan Bab 6.D. Mempertunjukkan kekuatan transformasi Tietze dalam menyatukan dua rumus topologis berbeda.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa relasi ketiga x₃x₁x₃⁻¹ = x₂ adalah konsekuensi dari dua relasi pertama setelah eliminasi x₃.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan menuju Buku 28 (aplikasi lanjutan grup pokok)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas yang jelas antara pengantar aplikasi di buku ini dengan pembahasan mendalam simpul, manifold 3-dimensi, dan kover lanjutan di Buku 28. (Lickorish, 1997; Hatcher, 2002)</p>

  <h4>Poin bahasan</h4>
  <p>Peta transisi ke Buku 28: simpul figure-eight, polinomial Alexander dari turunan Fox, teorema Van Kampen untuk HNN &amp; dekomposisi Jaco–Shalen–Johannson, aplikasi ruang berkover.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi simpul umum melalui grup simpul (teorema Gordon–Luecke), teori kaitan, serta sifat aljabar mendalam dari presentasi grup permukaan dan 3-manifold merupakan cakupan Buku 28.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah persiapan sebelum melanjutkan ke Buku 28: (1) pastikan mahir menjalankan Tietze T1–T4 tanpa salah invers; (2) pahami pembedaan grup via |Hom(G, H)| dan pusat Z(G); (3) kuasai hubungan antara ruang berkover, indeks subgrup, dan presentasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai contoh transisi, simpul figure-eight K₄₁ memiliki presentasi Wirtinger yang dapat direduksi menjadi dua pembangkit dan satu relator, dan tidak seperti trefoil, grupnya tidak memiliki pusat nontrival (karena merupakan simpul hiperbolik). Latihan: Tuliskan 3 alasan mengapa metode grup simpul torus (dekomposisi dua torus solid) tidak berlaku langsung untuk simpul figure-eight.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti teorema Gordon–Luecke maupun geometri hiperbolik 3-dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 19.A–19.D. Mengantarkan pembaca ke kajian kasus terpadu penutup (Bab 20).</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha mengklasifikasi seluruh simpul dengan rumus a^p = b^q padahal rumus itu hanya berlaku untuk simpul torus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Kajian Kasus Terpadu: Dari Skema Potongan hingga Invarian Aljabar</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh keterampilan buku — pemilihan kover terbuka, pemeriksaan syarat, perhitungan pushout/CW, penyederhanaan Tietze, serta analisis invarian aljabar — dalam lima kajian kasus lengkap lintas tipe ruang.</p>

  <details>
  <summary><h3>A. Kajian kasus 1: Dua lingkaran bersinggungan vs dua lingkaran bertaut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara utuh seluruh alur Seifert–van Kampen dari spesifikasi topologis sampai invarian aljabar pada dua ruang yang tampak mirip secara sepintas. (Hatcher, 2002; Massey, 1991; Lickorish, 1997)</p>

  <h4>Poin bahasan</h4>
  <p>Angka delapan R₂ = S¹ ∨ S¹ (1-dimensi) vs torus T² = S¹ × S¹ (2-dimensi) vs kaitan Hopf S³ \ L_H (3-dimensi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R₂ memiliki π₁ = F₂ = ⟨a, b | ∅⟩; T² memiliki π₁ = ℤ² = ⟨a, b | [a, b] = 1⟩; S³ \ L_H memiliki π₁ = ℤ² (homotopis dengan T² × ℝ, tetapi bukan T²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit terpadu: (1) periksa struktur dekomposisi terbuka dan syarat keterhubungan jalan irisan; (2) tulis presentasi awal; (3) sederhanakan dengan Tietze bila perlu; (4) hitung abelisasi, sifat abelian, dan |Hom(−, S₃)|; (5) tarik kesimpulan perbedaan tipe homotopi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel perbandingan cepat: R₂ (abelisasi ℤ², tak-abelian, |Hom(−, S₃)| = 36), T² (abelisasi ℤ², abelian, |Hom(−, S₃)| = 18), S³ \ L_H (abelisasi ℤ², abelian, |Hom(−, S₃)| = 18). Perhatikan bahwa T² dan S³ \ L_H memang setara homotopi (S³ \ L_H ≅ T² × (0, 1)), sehingga seluruh invarian grup pokoknya identik. Latihan: Jelaskan mengapa menambahkan satu cakram 2-dimensi pada R₂ sepanjang kata aba⁻¹b⁻¹ langsung mengubah R₂ menjadi T² dan memotong |Hom(−, S₃)| tepat separuhnya dari 36 menjadi 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan dimensi penuh (mis. membedakan T² dari T² × ℝ) membutuhkan kekompakan, bukan grup pokok.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10.B, Bab 14.B, dan Bab 18.C. Sintesis pertama yang membandingkan ruang berdimensi berbeda.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan fakta bahwa dua ruang tak-homeomorfik (seperti T² dan T² × ℝ) tetap boleh memiliki grup pokok isomorfik.</p>

  </details>

  <details>
  <summary><h3>B. Kajian kasus 2: Kompleks CW hasil identifikasi sisi kubus/oktagon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan seluruh alur 2-rangka CW dari gambar poligon dasar sampai penentuan apakah ruang tersebut permukaan standar atau ruang singuler. (Hatcher, 2002; Massey, 1991; Lickorish, 1997)</p>

  <h4>Poin bahasan</h4>
  <p>Poligon 6-sisi dengan kata batas a b c a⁻¹ b⁻¹ c⁻¹; pelacakan kelas simpul; perhitungan Euler dan abelisasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinjau heksagon H dengan kata batas w = a b c a⁻¹ b⁻¹ c⁻¹. Pelacakan sudut: v₁ (pangkal a) = v₄ (ujung a) → teruskan ke b, c menghasilkan tepat 2 kelas simpul: V = {v₁, v₂}. Jadi χ = 2 − 3 + 1 = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur lengkap: (1) lacak kelas simpul secara sistematis (jangan berasumsi |V| = 1); (2) pilih pohon rentang T = {a} (menghubungkan v₁ ke v₂); (3) hapus a dan a⁻¹ dari relator: tersisa b c b⁻¹ c⁻¹ = 1; (4) baca hasil: π₁(H) = ⟨b, c | bcb⁻¹c⁻¹ = 1⟩ ≅ ℤ² (ternyata torus T²!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi topologis: jika kita tempel sepasang sisi yang sama lalu gabungkan dua segitiga, heksagon abca⁻¹b⁻¹c⁻¹ adalah representasi torus standar yang simpul utamanya dibagi menjadi 2 titik (sudut ganjil vs sudut genap), sehingga 1-rangkanya graf dua simpul dengan 3 sisi paralel (graf dengan 2 simpul dan 3 sisi paralel, yakni graf Θ). Dengan pohon rentang T = {a}, sisa 2 sisi memberi F₂ dan 1 sel-2 memberi [b, c] = 1 ⇒ ℤ². Latihan: Hitung |V|, pohon rentang, presentasi π₁, dan abelisasi dari heksagon dengan kata batas a b c a b c. Kunci ringkas latihan: pelacakan sudut memberi |V| = 3, pohon rentang 2 sisi, dan 1 pembangkit tersisa d dengan relator d² = 1 sehingga menghasilkan ℝP².</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau satu contoh heksagon teridentifikasi; klasifikasi penuh seluruh skema poligon 2n-sisi dibahas sistematis pada Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 13.B, Bab 14.A, dan Bab 15.A. Melatih disiplin menghitung kelas simpul secara akurat.</p>

  <h4>Kesalahan umum</h4>
  <p>Secara otomatis menganggap setiap poligon 2n-sisi memiliki tepat satu kelas simpul |V| = 1.</p>

  </details>

  <details>
  <summary><h3>C. Kajian kasus 3: Ruang X dengan dua pembangkit dan dua relator terkopel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kompleks CW 2-dimensi X = R₂ ∪_{a²b⁻³} e²_1 ∪_{a³b⁻⁴} e²_2 untuk melihat fenomena presentasi kompleks yang runtuh menjadi trivial. (Hatcher, 2002; Massey, 1991; Lickorish, 1997)</p>

  <h4>Poin bahasan</h4>
  <p>Presentasi ⟨a, b | a² = b³, a³ = b⁴⟩; bukti keruntuhan Tietze; abelisasi trivial; perbandingan dengan kompleks Poincaré.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada presentasi G = ⟨a, b | a² = b³, a³ = b⁴⟩, matriks abelisasi adalah M = [[2, −3], [3, −4]] yang determinannya 2(−4) − (−3)(3) = −8 + 9 = +1 (unimodular!), sehingga G^{ab} = {0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi tuntas: (1) periksa abelisasi terlebih dahulu (det = 1 memberi sinyal bahwa G mungkin trivial atau grup sempurna / perfect group); (2) coba manipulasi Tietze: bagi persamaan kedua oleh pertama (a³b⁻⁴)(a²b⁻³)⁻¹ → a = b; (3) substitusikan a = b ke a² = b³ ⇒ a² = a³ ⇒ a = 1 ⇒ b = 1; (4) simpulkan π₁(X) = {1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan grup biner ikosahedral I* = ⟨a, b | a² = b³ = (ab)⁵⟩ (grup pokok bola homologi Poincaré!). Matriks abelisasinya juga memiliki determinan ±1 sehingga (I*)^{ab} = {0}, namun I* tidak trivial — ordenya tepat 120 (memetakan surjektif ke A₅ berorde 60). Latihan: Hitung determinan matriks relasi abelisasi dari ⟨a, b | a² = b³, a² = (ab)⁵⟩ untuk mengonfirmasi bahwa grup itu bersifat sempurna (perfect).</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan apakah suatu presentasi sempurna berorde 1 atau berorde &gt; 1 membutuhkan representasi ke grup sederhana non-abelian seperti A₅ (di luar algoritma matriks).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5.C, Bab 6.B, dan Bab 17.A. Menekankan bahwa abelisasi trivial ≠ grup trivial.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu grup presentasi pasti trivial segera setelah menemukan abelisasinya {0}.</p>

  </details>

  <details>
  <summary><h3>D. Kajian kasus 4: Bola dengan k jembatan (handles) dan ruang majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung grup pokok dari ruang campuran S² yang dilengkapi dua lubang silinder yang diidentifikasi pada batas lingkaran (mirip torus bertumpuk). (Hatcher, 2002; Massey, 1991; Lickorish, 1997)</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi S² \ {4 cakram} = permukaan berbatas (r = 3); menempel dua sel silinder S¹ × I; efek HNN vs induksi langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kita mengambil bola S² dengan dua titik kutub diidentifikasi menjadi satu titik (pinched torus S² / (N ~ S)), ruang tersebut setara homotopi dengan S² ∨ S¹ sehingga π₁ ≅ ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti untuk S² / (N ~ S): (1) gunakan ruang bantu Z = S² ∪ [0, 1] dengan 0 ditempel di N dan 1 ditempel di S; (2) Z setara homotopi dengan S² / (N ~ S) (karena [0, 1] kontraktibel dan pasangan CW baik); (3) gunakan strategi baji langsung: tarik sebuah busur meridian γ dari N ke S di atas S², lalu kerutkan meridian tersebut (karena γ kontraktibel di dalam pasangan CW baik) sehingga S² / (N ~ S) ≃ S² ∨ S¹; (4) maka π₁(S² / (N ~ S)) ≅ π₁(S²) ∗ π₁(S¹) = ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perumuman langsung: bila k buah pasangan titik berbeda di S² diidentifikasi ke satu titik tunggal, hasilnya homotopis dengan S² ∨ (⋁_{i=1}^{k} S¹) atau untuk 2k titik diidentifikasi jadi 1 titik: S² ∨ R_{2k−1}, sehingga π₁ ≅ F_{2k−1}. Latihan: Gunakan trik kerutkan jalur kontraktibel ini untuk menghitung π₁ dari torus T² yang dua titik berbeda p₁ ≠ p₂ diidentifikasi menjadi satu titik. Kunci ringkas latihan: kerutkan satu busur penghubung dari p₁ ke p₂ sehingga ruangnya homotopis dengan T² ∨ S¹, menghasilkan π₁ ≅ ℤ² ∗ ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada teknik pengkerutan busur kontraktibel untuk identifikasi titik; pembahasan umum ekstensi HNN dari penempelan silinder berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 10.A, Bab 11.B, dan Bab 14.B. Teknik ampuh menyederhanakan identifikasi titik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memotong S² / (N ~ S) menjadi dua belahan bola tanpa memperhatikan bahwa titik baji membuat irisannya tidak tunggal.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa akhir penguasaan Seifert–van Kampen dan presentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan rubrik verifikasi diri lengkap bagi penulis dan pembaca sebelum melangkah dari Buku 27 ke Buku 28 dan cabang Homologi. (Hatcher, 2002; Massey, 1991; Lickorish, 1997)</p>

  <h4>Poin bahasan</h4>
  <p>Lima pilar kompetensi: (1) konstruksi aljabar (∗, ∗_C, F(S), ⟨S | R⟩); (2) verifikasi hipotesis Seifert–van Kampen; (3) algoritma CW &amp; permukaan; (4) manipulasi Tietze; (5) pembedaan invarian aljabar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria kelulusan konsep: pembaca mampu memvalidasi keabsahan setiap penerapan Seifert–van Kampen, menurunkan presentasi tanpa menghafal, serta membuktikan dua grup pokok tak-isomorfik dengan bukti lengkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi mandiri 5 langkah pada sembarang ruang uji X: (1) sketsa ruang dan tentukan apakah paling efisien memakai van Kampen 2-himpunan, multihimpunan, pohon rentang graf, atau 2-rangka CW; (2) verifikasi seluruh syarat keterbukaan dan keterhubungan jalan irisan; (3) bangun presentasi awal secara rapi; (4) sederhanakan dengan Tietze T1–T4 sambil memantau abelisasi sebagai penjaga; (5) uji sifat aljabar akhir (torsi, pusat, Hom ke grup berhingga).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji sintesis penutup: berikan tiga ruang X₁ = ℝP² ∨ S¹, X₂ = T² \ {p}, dan X₃ = S¹ × ℝP². Gunakan seluruh 5 langkah untuk menghasilkan π₁(X₁) = ℤ₂ ∗ ℤ (abelisasi ℤ₂ ⊕ ℤ, tak-abelian, ada torsi orde 2), π₁(X₂) = F₂ (abelisasi ℤ², tak-abelian, bebas torsi), dan π₁(X₃) = ℤ × ℤ₂ (abelisasi ℤ₂ ⊕ ℤ, abelian, ada torsi orde 2). Ketiganya terbukti saling berbeda secara tuntas. Latihan: Ulangi uji sintesis yang sama untuk trio {Σ₂, N₃, S³ \ T(2, 3)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang latihan yang telah dibahas di bab-bab sebelumnya; hanya menyatukan kerangka keputusan akhir buku.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: seluruh Bab 1–19. Menutup Buku 27 dan membuka jalan mulus menuju Buku 28 (Aplikasi Lanjutan Grup Pokok).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada penulisan rumus presentasi mentah tanpa memverifikasi syarat topologis maupun membandingkan invarian dasarnya.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Hatcher, A. (2002). <em>Algebraic Topology</em>. Cambridge University Press. ISBN 978-0-521-79540-1.</li>
  <li>Lee, J. M. (2011). <em>Introduction to Topological Manifolds</em> (2nd ed.). Springer-Verlag. ISBN 978-1-4419-7939-1.</li>
  <li>Lickorish, W. B. R. (1997). <em>An Introduction to Knot Theory</em> (Graduate Texts in Mathematics, Vol. 175). Springer-Verlag. ISBN 978-0-387-98254-0.</li>
  <li>Lyndon, R. C., &amp; Schupp, P. E. (2001). <em>Combinatorial Group Theory</em> (Classics in Mathematics, Vol. 89). Springer-Verlag. ISBN 978-3-540-41158-1.</li>
  <li>Massey, W. S. (1991). <em>A Basic Course in Algebraic Topology</em>. Springer-Verlag. ISBN 978-0-387-97430-9.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall. ISBN 978-0-13-181629-9.</li>
  <li>Robinson, D. J. S. (1996). <em>A Course in the Theory of Groups</em> (2nd ed.). Springer-Verlag. ISBN 978-1-4419-8594-1.</li>
</ul>
