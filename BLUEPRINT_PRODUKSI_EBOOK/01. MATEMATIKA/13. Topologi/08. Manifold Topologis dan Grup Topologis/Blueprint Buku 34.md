<h1>Pengantar Manifold Topologis: Definisi, Manifold dengan Batas, dan Klasifikasi Satu-Dimensi</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 13. Topologi — Kelompok 08. Manifold Topologis dan Grup Topologis — Blueprint Buku 34 (18 bab, 91 subbab).</p>

<p><strong>Batas Cakupan:</strong> definisi manifold topologis, manifold berbatas, klasifikasi satu-dimensi, dan sifat dasarnya; klasifikasi permukaan kompak dua-dimensi menjadi milik Buku 29, dan kelengkungan beserta geometri Riemann menjadi milik cabang Geometri.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Gale, D. (1987). The classification of 1-manifolds: A take-home exam. <em>American Mathematical Monthly</em>, 94(2), 170–175.</li>
<li>Guillemin, V., &amp; Pollack, A. (1974). <em>Differential Topology</em>. Prentice-Hall.</li>
<li>Lee, J. M. (2011). <em>Introduction to Topological Manifolds</em> (Ed. 2). Springer.</li>
<li>Milnor, J. W. (1965). <em>Topology from the Differentiable Viewpoint</em>. University Press of Virginia.</li>
<li>Munkres, J. R. (1984). <em>Elements of Algebraic Topology</em>. Addison-Wesley.</li>
<li>Steen, L. A., &amp; Seebach, J. A. (1995). <em>Counterexamples in Topology</em>. Dover Publications.</li>
<li>Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall.</li>
</ul>

<h2>Daftar Bab Buku 34</h2>

<details>
<summary><h2>Bab 1: Gagasan manifold topologis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan manifold topologis berdimensi n sebagai ruang yang di sekitar setiap titiknya tampak persis seperti ruang Euclidean ℝⁿ, ditambah dua syarat global (Hausdorff dan second-countable).</p>
  <details>
  <summary><h3>A. Intuisi &#x27;lokal datar, global melengkung&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — A. Intuisi &#x27;lokal datar, global melengkung&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa bumi (bola S²) terasa seperti bidang datar di sekitar pengamat meskipun bentuk globalnya melengkung tertutup.</p>
  <h4>Poin bahasan</h4><p>Analogi bola bumi dan peta atlas; perbedaan sifat lokal vs global.</p>
  <h4>Definisi &amp; notasi</h4><p>Manifold topologis berdimensi n adalah ruang topologi Hausdorff, terhitung kedua (second-countable), dan bersifat lokal Euclidean berdimensi n (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu dua lapis: (1) lokal — apakah setiap titik punya lingkungan terbuka homeomorfik ke bola terbuka ℝⁿ; (2) global — apakah T₂ dan second-countable.</p>
  <h4>Contoh &amp; latihan</h4><p>Lingkaran S¹ secara lokal mirip garis ℝ (bukan melingkar!), dan torus T² secara lokal mirip bidang ℝ² (seperti peta permainan layar menyambung!), namun global keduanya bukan ℝ maupun ℝ². Latihan: Sebutkan satu sifat global yang membedakan S¹ dari ℝ meskipun keduanya lokal 1-dimensi.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi permukaan kompak 2D menjadi milik Buku 29, dan geometri Riemann menjadi milik cabang Geometri.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sifat lokal-metrisabel dan homologi lokal dari Buku 18 dan Buku 32–33.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang yang lokal Euclidean harus berwujud halus tanpa sudut (kubus berongga tetap manifold topologis!).</p>
  </details>
  <details>
  <summary><h3>B. Definisi resmi sifat lokal Euclidean berdimensi n</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — B. Definisi resmi sifat lokal Euclidean berdimensi n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan secara presisi bahwa setiap titik p ∈ M memiliki lingkungan terbuka U yang homeomorfik terhadap himpunan terbuka V ⊆ ℝⁿ (atau bola terbuka Bⁿ).</p>
  <h4>Poin bahasan</h4><p>Homeomorfisma φ: U → V ⊆ ℝⁿ; ekuivalensi V terbuka di ℝⁿ vs bola terbuka Bⁿ vs seluruh ℝⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang topologi M bersifat lokal Euclidean berdimensi n jika setiap p ∈ M mempunyai lingkungan terbuka U yang homeomorfik ke suatu subhimpunan terbuka V di ℝⁿ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap p ∈ M, tunjukkan (1) U terbuka memuat p; (2) φ: U → V bijektif kontinu dengan invers kontinu; (3) V terbuka di ℝⁿ (dengan satu dimensi n tetap).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran S¹ ⊂ ℝ², titik kutub utara (0, 1) mempunyai lingkungan U = {(x, y) ∈ S¹ : y positif} yang homeomorfik ke (−1, 1) ⊂ ℝ lewat proyeksi (x, y) ↦ x! Latihan: Tuliskan rumus homeomorfisma invers φ⁻¹: (−1, 1) → U tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada topologi sembarang tanpa struktur diferensial.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat pertama dan paling ikonik dalam definisi manifold.</p>
  <h4>Kesalahan umum</h4><p>Menulis φ: U → ℝⁿ tanpa mensyaratkan bahwa citra V terbuka (atau lupa mengecek kekontinuan invers φ⁻¹).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa satu dimensi n harus sama di seluruh komponen</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — C. Mengapa satu dimensi n harus sama di seluruh komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa jika ruang bersifat lokal ℝⁿ pada satu bagian dan lokal ℝᵐ (m ≠ n) pada bagian lain, ia bukan manifold murni.</p>
  <h4>Poin bahasan</h4><p>Dimensi tetap n; contoh gagal: bola S² menempel satu segmen 1D; invariansi dimensi dari Buku 32.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan invariansi dimensi (H_k(ℝⁿ, ℝⁿ \ {0}) = ℤ hanya di k = n), sebuah manifold terhubung memiliki satu bilangan bulat tunggal n sebagai dimensinya (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu titik di tiap bagian ruang; pastikan seluruh titik memiliki lingkungan homeomorfik ke ℝⁿ dengan angka n yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Gabungan bola S² yang ditempeli sebuah antena garis [0, 1] bukan manifold karena titik pada bola punya lingkungan ℝ², sedangkan titik pada antena punya lingkungan ℝ¹! Latihan: Bagaimana status gabungan lepas S¹ ⊔ S² (tak terhubung, dimensi berbeda)?</p>
  <h4>Batas Cakupan</h4><p>Beberapa penulis mengizinkan komponen berbeda berdimensi berbeda, namun standar Lee/Munkres menuntut satu n tetap.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil invariansi dimensi Buku 32 Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira gabungan S² ∪ [0, 1] bisa disebut manifold 2-dimensi karena bagian terbesarnya 2-dimensi.</p>
  </details>
  <details>
  <summary><h3>D. Peran singkat dua syarat global: Hausdorff dan second-countable</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — D. Peran singkat dua syarat global: Hausdorff dan second-countable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat mengapa definisi manifold tidak cukup hanya dengan lokal Euclidean (mencegah garis dua titik asal dan garis panjang).</p>
  <h4>Poin bahasan</h4><p>T₂ menolak garis dua titik asal; second-countable menolak garis panjang; akibat metrisabel &amp; parakompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan syarat Hausdorff dan second-countable menjamin setiap manifold topologis bersifat metrisabel dan parakompak menurut teorema Urysohn maupun Smirnov (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai dua pos jaga: cek T₂ (cegah percabangan limit ganda) dan cek basis terhitung (cegah ukuran ruang terlalu raksasa seperti garis panjang).</p>
  <h4>Contoh &amp; latihan</h4><p>Garis dengan dua titik asal memenuhi lokal ℝ¹ dan second-countable tetapi gagal T₂; garis panjang memenuhi lokal ℝ¹ dan T₂ tetapi gagal second-countable! Latihan: Sebutkan satu sifat bagus yang otomatis dimiliki manifold berkat gabungan lokal Euclidean + T₂ + second-countable.</p>
  <h4>Batas Cakupan</h4><p>Detail penuh sifat T₂ dan second-countable dibahas pada Bab 9 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 18 (metrisasi) langsung ke Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Menghapus syarat Hausdorff atau second-countable ketika menyatakan definisi manifold.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengenali apakah empat ruang sederhana adalah manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — E. Latihan mengenali apakah empat ruang sederhana adalah manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji cepat empat objek geometris akrab: parabola y = x², huruf T, bola pejal D² (tanpa tepi vs bertutup), dan kubus berongga.</p>
  <h4>Poin bahasan</h4><p>Parabola (Ya, 1D); huruf T (Tidak, titik cabang); cakram terbuka (Ya, 2D); kubus berongga (Ya, 2D).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat manifold topologis adalah invarian homeomorfisma, sehingga kubus berongga yang homeomorfik ke bola S² tetap merupakan manifold 2-dimensi (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap objek, cari apakah ada titik &#x27;mencurigakan&#x27; (persimpangan, sudut, atau tepi), lalu uji apakah lingkungannya homeomorfik ke bola terbuka ℝⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kubus berongga, titik sudut sekalipun memiliki lingkungan yang dapat diratakan secara homeomorfik menjadi bidang terbuka ℝ²! Sebaliknya pada huruf T, titik tengah bercabang tiga tidak homeomorfik ke ℝ¹. Latihan: Tentukan status manifold bagi grafik huruf V (y = |x|) di ℝ².</p>
  <h4>Batas Cakupan</h4><p>Latihan intuisi visual pembuka.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan lokal Euclidean Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menolak grafik y = |x| atau kubus berongga sebagai manifold topologis hanya karena memiliki titik sudut tajam.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan terhadap Buku 29 dan Geometri Riemann</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — F. Batas cakupan terhadap Buku 29 dan Geometri Riemann.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas peran Buku 34 (definisi manifold, batas, klasifikasi 1D) terhadap Buku 29 (klasifikasi permukaan 2D) dan geometri diferensial/Riemann.</p>
  <h4>Poin bahasan</h4><p>Buku 34: manifold topologis, batas, atlas, klasifikasi 1D; Buku 29: klasifikasi permukaan 2D; Geometri: kelengkungan Riemann.</p>
  <h4>Definisi &amp; notasi</h4><p>Manifold topologis hanya membutuhkan peta transisi kontinu (homeomorfisma); syarat keterdiferensialan (smooth) dan kelengkungan berada di geometri diferensial (Lee, 2011, Bab 1–2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika soal hanya menanyakan apakah ruang lokal Euclidean / berbatas / 1D → Buku 34; bila menanyakan genus dan klasifikasi permukaan kompak → Buku 29; bila menanyakan metrik tensor/kelengkungan → Geometri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuktikan lingkaran S¹ dan garis ℝ adalah satu-satunya 1-manifold terhubung tanpa batas masuk Buku 34; menghitung kelengkungan Gauss bola S² masuk Geometri diferensial. Latihan: Klasifikasikan mana yang termasuk Buku 34: (a) definisi atlas kontinu, (b) pembuktian bahwa Σ_g mengklasifikasi semua permukaan orientabel kompak.</p>
  <h4>Batas Cakupan</h4><p>Penjaga batas cakupan lintas buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 menautkan Buku 33 → 34.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan syarat &#x27;peta transisi harus C^∞&#x27; ke dalam definisi manifold topologis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Peta lokal dan atlas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan konsep peta koordinat lokal (chart), fungsi transisi antar dua peta yang tumpang tindih, serta atlas yang meliputi seluruh manifold.</p>
  <details>
  <summary><h3>A. Definisi peta koordinat (chart) (U, φ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — A. Definisi peta koordinat (chart) (U, φ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pasangan (U, φ) sebagai &#x27;lembar peta&#x27; yang memberi koordinat (x₁, ..., x_n) ∈ ℝⁿ pada setiap titik p ∈ U.</p>
  <h4>Poin bahasan</h4><p>Domain peta U terbuka di M; citra φ(U) terbuka di ℝⁿ; fungsi koordinat x_i = π_i ∘ φ.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah peta koordinat (coordinate chart) pada M adalah pasangan (U, φ) di mana U ⊆ M terbuka dan φ: U → φ(U) ⊆ ℝⁿ adalah homeomorfisma onto himpunan terbuka di ℝⁿ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membangun satu peta: pilih subruang terbuka U ⊆ M, tuliskan rumus koordinat φ(p) = (x₁(p), ..., x_n(p)), buktikan φ kontinu, bijektif ke V terbuka, dan tulis invers φ⁻¹ yang kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹, peta belahan atas U_N = {(x, y) ∈ S¹ : y positif} memakai φ_N(x, y) = x ∈ (−1, 1) dengan invers φ_N⁻¹(x) = (x, √(1 − x²)) yang jelas kontinu! Latihan: Tuliskan tiga peta terbuka lain (U_S, U_E, U_W) yang melengkapi liputan S¹.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut keterdiferensialan φ.</p>
  <h4>Keterkaitan</h4><p>Bahan baku langsung untuk atlas (Bab 2.C).</p>
  <h4>Kesalahan umum</h4><p>Memilih U berupa himpunan tertutup (seperti belahan bola tertutup termasuk ekuator) sebagai domain peta koordinat.</p>
  </details>
  <details>
  <summary><h3>B. Peta transisi φ_β ∘ φ_α⁻¹ pada daerah tumpang tindih</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — B. Peta transisi φ_β ∘ φ_α⁻¹ pada daerah tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rumus perubahan koordinat saat dua lembar peta (U_α, φ_α) dan (U_β, φ_β) saling bertumpang tindih di U_α ∩ U_β.</p>
  <h4>Poin bahasan</h4><p>Domain φ_α(U_α ∩ U_β) terbuka di ℝⁿ; citra φ_β(U_α ∩ U_β); homeomorfisma transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada dua peta yang tumpang tindih, fungsi transisi τ_{βα} = φ_β ∘ φ_α⁻¹: φ_α(U_α ∩ U_β) → φ_β(U_α ∩ U_β) merupakan homeomorfisma antar dua himpunan terbuka di ℝⁿ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Cari irisan U_α ∩ U_β. Langkah 2: Tentukan citra φ_α(U_α ∩ U_β). Langkah 3: Substitusikan φ_α⁻¹ ke dalam rumus φ_β.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹ dengan U_N (y positif, φ_N(x, y) = x) dan U_E (x positif, φ_E(x, y) = y): irisannya adalah kuadran I; φ_N(U_N ∩ U_E) = (0, 1); dan peta transisinya adalah τ(x) = φ_E(x, √(1 − x²)) = √(1 − x²) dari (0, 1) ke (0, 1)! Latihan: Hitung peta transisi antara dua proyeksi stereografis S² (utara dan selatan).</p>
  <h4>Batas Cakupan</h4><p>Pada manifold topologis, peta transisi cukup kontinu (homeomorfisma).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi definisi manifold diferensial di jenjang lanjut.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis urutan komposisi peta transisi atau salah menentukan domainnya di M alih-alih di ℝⁿ.</p>
  </details>
  <details>
  <summary><h3>C. Definisi atlas sebagai koleksi peta yang meliput M</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — C. Definisi atlas sebagai koleksi peta yang meliput M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun koleksi {(U_α, φ_α)} sehingga ⋃_α U_α = M, serta memahami atlas minimal pada Sⁿ.</p>
  <h4>Poin bahasan</h4><p>Liputan penuh M = ⋃ U_α; atlas 2 peta stereografis untuk Sⁿ vs atlas 2n + 2 proyeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah atlas pada manifold M adalah koleksi peta koordinat 𝒜 = {(U_α, φ_α)} sedemikian sehingga gabungan seluruh domain U_α menutupi M sepenuhnya (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan M memiliki atlas: tampilkan satu daftar eksplisit {(U_α, φ_α)} lalu periksa bahwa tidak ada satu pun titik M yang terlewat dari ⋃ U_α.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyeksi stereografis dari kutub utara N dan kutub selatan S memberi atlas super ringkas hanya 2 peta untuk seluruh Sⁿ (U₁ = Sⁿ \ {N} dan U₂ = Sⁿ \ {S})! Bandingkan dengan proyeksi koordinat yang butuh 2n + 2 peta! Latihan: Mengapa lingkaran S¹ tidak mungkin ditutupi hanya oleh satu peta tunggal (atlas beranggota 1)?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sembarang dimensi n ≥ 1.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebuah manifold kompak boleh memiliki atlas beranggota 1 (sebenarnya citra terbuka ℝⁿ tidak pernah kompak!).</p>
  </details>
  <details>
  <summary><h3>D. Mengapa peta transisi stereografis pada S¹ berbentuk x ↦ 1/x</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — D. Mengapa peta transisi stereografis pada S¹ berbentuk x ↦ 1/x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara eksplisit rumus proyeksi stereografis S¹ → ℝ dari utara dan selatan lalu memverifikasi sifat inversnya.</p>
  <h4>Poin bahasan</h4><p>φ_N(x, y) = x/(1 − y); φ_S(x, y) = x/(1 + y); komposisi φ_S ∘ φ_N⁻¹(u) = 1/u.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada lingkaran S¹ dengan proyeksi stereografis dari kutub utara dan selatan, peta transisi pada ℝ \ {0} tepat berupa invers u ↦ 1/u (Guillemin dan Pollack, 1974, Bab 1, §1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan garis melalui (0, 1) dan (x, y) memotong sumbu y = 0 untuk φ_N(x, y) = x/(1 − y), lalu kalikan φ_N · φ_S = x²/(1 − y²) = 1!</p>
  <h4>Contoh &amp; latihan</h4><p>Dari x² + y² = 1 diperoleh x² = 1 − y², sehingga φ_N(x, y) · φ_S(x, y) = x²/(1 − y²) = 1 → langsung menghasilkan φ_S ∘ φ_N⁻¹(u) = 1/u untuk semua u ∈ ℝ \ {0}! Latihan: Buktikan bahwa pada bola S², peta transisi stereografis adalah u ↦ u / ‖u‖² pada ℝ² \ {0}.</p>
  <h4>Batas Cakupan</h4><p>Salah satu perhitungan transisi paling indah dan penting dalam matematika.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar acuan pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuang titik u = 0 dari domain peta transisi u ↦ 1/u.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membangun atlas minimal pada silinder dan torus</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — E. Latihan membangun atlas minimal pada silinder dan torus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun atlas eksplisit beranggota 2 peta untuk silinder S¹ × ℝ dan 4 peta untuk torus T² = S¹ × S¹.</p>
  <h4>Poin bahasan</h4><p>Produk peta (U_α × V_β, φ_α × ψ_β); jumlah peta produk = |𝒜₁| × |𝒜₂|.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 𝒜₁ atlas pada M₁ dan 𝒜₂ atlas pada M₂, maka koleksi peta produk {(U × V, φ × ψ)} membentuk atlas bagi manifold produk M₁ × M₂ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil atlas 2 peta stereografis pada tiap faktor S¹ lalu bentuk pasangan produk Cartesiannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder S¹ × ℝ cukup 2 peta: (U_N × ℝ, φ_N × id) dan (U_S × ℝ, φ_S × id). Torus T² = S¹ × S¹ cukup 2 × 2 = 4 peta! Latihan: Tuliskan jumlah peta produk minimal untuk membangun atlas pada T³ = S¹ × S¹ × S¹ dan S² × S¹.</p>
  <h4>Batas Cakupan</h4><p>Teknik konstruksi atlas cepat untuk manifold produk.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 5 (contoh manifold 2D).</p>
  <h4>Kesalahan umum</h4><p>Mengira torus T² bisa ditutupi hanya dengan 2 peta produk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Manifold dengan batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas definisi manifold agar mencakup ruang yang memiliki tepi rapi seperti selang tertutup [0, 1], cakram tertutup D², dan pita Möbius menggunakan setengah ruang tertutup ℍⁿ.</p>
  <details>
  <summary><h3>A. Mengenal setengah ruang tertutup ℍⁿ = {x ∈ ℝⁿ : x_n ≥ 0}</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — A. Mengenal setengah ruang tertutup ℍⁿ = {x ∈ ℝⁿ : x_n ≥ 0}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan setengah ruang atas tertutup ℍⁿ dan topologi subruangnya sebagai model lokal baru bagi titik-titik batas.</p>
  <h4>Poin bahasan</h4><p>ℍⁿ; titik dalam (x_n positif); titik batas ∂ℍⁿ (x_n = 0); lingkungan terbuka relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Setengah ruang tertutup berdimensi n adalah ℍⁿ = {(x₁, ..., x_n) ∈ ℝⁿ : x_n ≥ 0} dengan topologi subruang dari ℝⁿ; batasnya adalah ∂ℍⁿ = {x ∈ ℍⁿ : x_n = 0} (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan dua jenis lingkungan terbuka di ℍⁿ: bola terbuka penuh (untuk titik x_n positif) dan setengah bola terbuka yang menyertakan alas datarnya (untuk titik x_n = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℍ¹ = [0, ∞), himpunan [0, 1) adalah lingkungan terbuka relatif dari titik batas 0; pada ℍ², setengah cakram {(x, y) : x² + y² kurang dari 1, y ≥ 0} adalah lingkungan terbuka relatif dari titik (0, 0). Latihan: Jelaskan mengapa ℍⁿ bukan subhimpunan terbuka di dalam ℝⁿ.</p>
  <h4>Batas Cakupan</h4><p>Dasar dari seluruh teori manifold berbatas.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan ruang seperti [0, 1] dan D² masuk dalam kategori manifold berbatas.</p>
  <h4>Kesalahan umum</h4><p>Menyebut [0, 1) tertutup di ℍ¹ karena ujung kirinya memakai tanda siku.</p>
  </details>
  <details>
  <summary><h3>B. Definisi manifold berbatas (interior dan batas ∂M)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — B. Definisi manifold berbatas (interior dan batas ∂M).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tegas titik interior (peta ke terbuka di ℝⁿ) dari titik batas (peta ke terbuka di ℍⁿ dengan φ(p) ∈ ∂ℍⁿ).</p>
  <h4>Poin bahasan</h4><p>Titik interior vs titik batas; notasi ∂M; sifat Invariansi Batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Manifold topologis berbatas berdimensi n adalah ruang Hausdorff second-countable di mana setiap titik punya lingkungan terbuka homeomorfik ke terbuka di ℝⁿ atau terbuka di ℍⁿ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan setiap titik p ∈ M: bila ada peta dengan φ(p) di int(ℍⁿ) maka p ∈ int(M); bila φ(p) ∈ ∂ℍⁿ maka p ∈ ∂M.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cakram tertutup D² = {x² + y² ≤ 1}: setiap titik dengan x² + y² kurang dari 1 adalah titik interior; setiap titik pada lingkaran tepi x² + y² = 1 adalah titik batas sehingga ∂D² = S¹! Latihan: Tentukan int(M) dan ∂M bagi silinder tertutup S¹ × [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu titik pun yang dapat menjadi titik interior sekaligus titik batas (Invariansi Batas).</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil homologi lokal Buku 32 Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas manifold ∂M sama dengan batas topologis ruang M di dalam ruang ambient ℝᵏ.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa batas ∂M tidak mungkin bertemu int(M) (Invariansi Batas)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — C. Mengapa batas ∂M tidak mungkin bertemu int(M) (Invariansi Batas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara singkat mengapa sebuah titik tidak bisa dipetakan ke int(ℍⁿ) oleh satu peta dan ke ∂ℍⁿ oleh peta lain.</p>
  <h4>Poin bahasan</h4><p>H_k(ℝⁿ, ℝⁿ \ {0}) = ℤ (k = n) vs H_k(ℍⁿ, ℍⁿ \ {0}) = 0 (semua k); peran homologi lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan homologi lokal dari Buku 32, himpunan titik interior dan titik batas pada manifold berbatas selalu saling lepas (int(M) ∩ ∂M = ∅) (Lee, 2011, Bab 2; Munkres, 1984, Bab 3, §31).</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan ada p yang punya peta ke 0 ∈ ℝⁿ sekaligus peta ke 0 ∈ ∂ℍⁿ; ini menginduksi isomorfisma ℤ = H_n(ℝⁿ, ℝⁿ \ {0}) ≅ H_n(ℍⁿ, ℍⁿ \ {0}) = 0 — kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat ini memastikan lingkaran tepi ∂D² = S¹ bersifat intrinsik dan pasti dipetakan ke tepi oleh setiap homeomorfisma D² → D²! Latihan: Jelaskan mengapa pada n = 1, hal yang sama dapat dibuktikan tanpa homologi (memakai keterhubungan saat titik p dibuang!).</p>
  <h4>Batas Cakupan</h4><p>Memperlihatkan mengapa homologi lokal sangat berguna bagi manifold.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat Buku 32 Bab 6.E ke Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik batas ditentukan oleh pilihan peta koordinat tertentu (bukan sifat intrinsik ruang).</p>
  </details>
  <details>
  <summary><h3>D. Sifat penting: batas ∂M adalah manifold tanpa batas berdimensi n − 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — D. Sifat penting: batas ∂M adalah manifold tanpa batas berdimensi n − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa membatasi peta batas ke ∂ℍⁿ ≅ ℝ^{n−1} otomatis menjadikan ∂M sebuah manifold tanpa batas berdimensi n − 1.</p>
  <h4>Poin bahasan</h4><p>∂(∂M) = ∅; ∂D² = S¹ (1D tanpa batas); ∂(S¹ × [0, 1]) = S¹ ⊔ S¹.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika M adalah manifold berbatas berdimensi n, maka batasnya ∂M merupakan manifold (tanpa batas) berdimensi n − 1 tertutup di dalam M (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil setiap peta batas (U, φ) pada M, batasi domainnya ke U ∩ ∂M dan citranya ke φ(U) ∩ ∂ℍⁿ ≅ terbuka di ℝ^{n−1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pita Möbius M (manifold 2D berbatas): batasnya ∂M adalah tepat satu lingkaran S¹ (manifold 1D tanpa batas!). Pada bola pejal D³ (3D berbatas): batasnya ∂D³ = S² (2D tanpa batas!). Latihan: Tentukan batas dari ruang produk [0, 1] × [0, 1] (persegi tertutup) dan periksa status sudutnya.</p>
  <h4>Batas Cakupan</h4><p>Sifat dasar yang digunakan juga pada Teorema Stokes di kalkulus manifold.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan contoh 2D di Bab 5 dengan klasifikasi 1D di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menulis ∂D² = [0, 1] atau lupa bahwa ∂(∂M) selalu kosong.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menentukan ∂M pada empat ruang berbatas</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — E. Latihan menentukan ∂M pada empat ruang berbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dimensi, int(M), dan ∂M untuk [0, 1), S¹ × [0, 1], setengah bola utara tertutup, dan kubus pejal [0, 1]³.</p>
  <h4>Poin bahasan</h4><p>Cek titik tepi; cek titik sudut kubus pejal (tetap homeomorfik ke ℍ³!).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah kubus pejal [0, 1]³ homeomorfik terhadap bola pejal D³ sehingga merupakan manifold topologis 3-dimensi berbatas dengan batas homeomorfik ke S² (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap ruang, sebut (1) dimensi n; (2) apakah punya batas; (3) ruang yang homeomorfik ke ∂M.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci: [0, 1) → n=1, ∂={0}; S¹ × [0, 1] → n=2, ∂=S¹ ⊔ S¹; setengah bola tertutup → n=2, ∂=S¹; kubus pejal [0, 1]³ → n=3, ∂≅S²! Latihan: Tentukan ∂M untuk manifold 1D yang merupakan gabungan lepas [0, 1] ⊔ [0, ∞) ⊔ S¹.</p>
  <h4>Batas Cakupan</h4><p>Latihan pengenalan batas manifold.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menolak persegi tertutup [0, 1]² sebagai manifold berbatas 2D karena adanya 4 titik sudut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Contoh manifold dimensi satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendaftarkan seluruh contoh utama 1-manifold topologis — tanpa batas maupun dengan batas — sebagai persiapan langsung menuju klasifikasi penuh Bab 6.</p>
  <details>
  <summary><h3>A. Garis real ℝ dan selang terbuka (a, b)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — A. Garis real ℝ dan selang terbuka (a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa seluruh selang terbuka (a, b) homeomorfik ke ℝ dan menjadi model baku 1-manifold tak kompak tanpa batas.</p>
  <h4>Poin bahasan</h4><p>Homeomorfisma tan: (−π/2, π/2) → ℝ; selang terbuka (a, ∞) via ln.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap selang terbuka tak kosong (a, b) ⊆ ℝ (terbatas maupun tak terbatas) homeomorfik terhadap ℝ (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fungsi garis linear untuk mengubah (a, b) ke (−π/2, π/2), lalu terapkan fungsi tan(x) untuk memetakannya ke seluruh ℝ.</p>
  <h4>Contoh &amp; latihan</h4><p>Homeomorfisma eksplisit φ: (0, 1) → ℝ diberikan oleh φ(t) = tan(π(t − 0,5)), dengan invers φ⁻¹(y) = 0,5 + (1/π)arctan(y)! Latihan: Tuliskan homeomorfisma eksplisit dari (0, ∞) ke ℝ.</p>
  <h4>Batas Cakupan</h4><p>Model tunggal bagi semua 1-manifold terhubung tak kompak tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam bukti klasifikasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira selang terbatas (0, 1) berbeda secara topologis dari garis tak terbatas ℝ.</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran S¹ sebagai satu-satunya 1-manifold kompak terhubung tanpa batas</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — B. Lingkaran S¹ sebagai satu-satunya 1-manifold kompak terhubung tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati sifat kekompakan S¹, atlas dua peta stereografis, serta ketidakmungkinannya homeomorfik dengan ℝ.</p>
  <h4>Poin bahasan</h4><p>S¹ kompak, ℝ tidak kompak; S¹ \ {p} terhubung, ℝ \ {p} terputus.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran S¹ bukan hanya tidak homeomorfik dengan ℝ (karena kompak vs tak kompak), tetapi keduanya juga dibedakan oleh titik potong: S¹ \ {p} tetap terhubung sementara ℝ \ {p} terputus (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat invarian topologis: (1) kekompakan; (2) keterhubungan setelah membuang satu titik p.</p>
  <h4>Contoh &amp; latihan</h4><p>Selain itu, setiap busur terbuka di S¹ (bila tidak seluruh S¹) homeomorfik ke ℝ, sehingga S¹ jelas merupakan manifold 1D tanpa batas! Latihan: Mengapa kurva elips x²/4 + y²/9 = 1 juga homeomorfik dengan S¹?</p>
  <h4>Batas Cakupan</h4><p>Satu-satunya bentuk kompak tanpa batas di dimensi 1.</p>
  <h4>Keterkaitan</h4><p>Dibuktikan penuh pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira kelengkungan elips yang tidak konstan mengubah kelas homeomorfisma 1-manifold topologisnya.</p>
  </details>
  <details>
  <summary><h3>C. Selang tertutup [0, 1] dan sinar setengah tertutup [0, ∞)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — C. Selang tertutup [0, 1] dan sinar setengah tertutup [0, ∞).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua model baku 1-manifold terhubung berbatas: [0, 1] (dua titik batas, kompak) dan [0, ∞) (satu titik batas, tak kompak).</p>
  <h4>Poin bahasan</h4><p>∂[0, 1] = {0, 1} (2 titik); ∂[0, ∞) = {0} (1 titik); [0, 1) ≅ [0, ∞).</p>
  <h4>Definisi &amp; notasi</h4><p>Selang tertutup [0, 1] memiliki tepat dua titik batas dan bersifat kompak, sedangkan [0, ∞) memiliki tepat satu titik batas dan tidak kompak (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Invariansi Batas: hitung kardinalitas |∂M| (0, 1, atau 2) untuk langsung memisahkan keempat jenis 1-manifold terhubung!</p>
  <h4>Contoh &amp; latihan</h4><p>Keempat tipe 1-manifold terhubung dibedakan tuntas hanya oleh |∂M|: 0 (kompak → S¹, tak kompak → ℝ); 1 (→ [0, ∞)); 2 (→ [0, 1])! Latihan: Berikan homeomorfisma eksplisit yang menunjukkan [0, 1) ≅ [0, ∞).</p>
  <h4>Batas Cakupan</h4><p>Daftar lengkap seluruh 1-manifold terhubung!</p>
  <h4>Keterkaitan</h4><p>Menyiapkan klasifikasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira [0, 1) dan [0, ∞) adalah dua kelas homeomorfisma yang berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Contoh 1-manifold tak terhubung (gabungan lepas)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — D. Contoh 1-manifold tak terhubung (gabungan lepas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana menggabungkan secara lepas koleksi terhitung salinan ℝ, S¹, [0, 1], dan [0, ∞) tetap membentuk 1-manifold yang sah.</p>
  <h4>Poin bahasan</h4><p>Syarat terhitung dari second-countable; contoh ℝ \ {0} ≅ ℝ ⊔ ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah 1-manifold yang tak terhubung dapat memiliki paling banyak terhitung banyak komponen karena syarat second-countable (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah banyaknya komponen terhubung terhitung (berhingga atau ℕ) dan apakah masing-masing komponen sendiri adalah 1-manifold.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan ℝ \ {0} adalah 1-manifold tanpa batas dengan 2 komponen (keduanya ≅ ℝ); himpunan ⋃_{n=1}^∞ (n, n + 0,5) adalah 1-manifold dengan terhitung banyak komponen! Latihan: Mengapa gabungan lepas tak terhitung salinan garis ℝ bukan manifold topologis menurut definisi standar?</p>
  <h4>Batas Cakupan</h4><p>Menekankan peran second-countable pada ruang tak terhubung.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 10 (keterbilangan).</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan ℝ \ {0} gagal menjadi manifold karena tidak terhubung.</p>
  </details>
  <details>
  <summary><h3>E. Contoh bukan manifold 1D (simpul T, angka 8, sisir)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — E. Contoh bukan manifold 1D (simpul T, angka 8, sisir).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menolak ruang-ruang mirip kurva yang melanggar sifat lokal Euclidean di satu titik cabang atau titik limit.</p>
  <h4>Poin bahasan</h4><p>Grafik huruf T, X, figur delapan S¹ ∨ S¹; uji pemotongan titik cabang (≥ 3 komponen!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika membuang satu titik p dari lingkungan terbuka terhubung U di ruang 1D menghasilkan tiga atau lebih komponen terhubung, maka U tidak mungkin homeomorfik ke ℝ maupun [0, ∞) (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang titik cabang p dari sembarang lingkungan terbuka kecil U sekitar p, lalu hitung banyaknya komponen terhubung pada U \ {p} (pada ℝ hanya 2, pada [0, ∞) hanya 1!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada figur delapan S¹ ∨ S¹, membuang titik persimpangan pusat p memecah lingkungan silang kecilnya menjadi 4 komponen terhubung (4 ≠ 1, 2) → BUKAN 1-manifold! Latihan: Tentukan banyaknya komponen lokal U \ {p} di titik tengah huruf Y dan di titik puncak sudut huruf V.</p>
  <h4>Batas Cakupan</h4><p>Alat penolakan paling cepat untuk kurva bercabang.</p>
  <h4>Keterkaitan</h4><p>Digunakan intensif pada Bab 7 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira figur delapan S¹ ∨ S¹ adalah manifold 1D karena merupakan gabungan dua lingkaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Contoh manifold dimensi dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan ragam contoh manifold topologis 2-dimensi (permukaan) baik tanpa batas maupun berbatas, tanpa masuk pembuktian klasifikasi penuh Buku 29.</p>
  <details>
  <summary><h3>A. Bidang ℝ², bola S², dan silinder S¹ × ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — A. Bidang ℝ², bola S², dan silinder S¹ × ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati tiga permukaan dasar yang sudah akrab beserta sifat kekompakan dan orientabilitasnya.</p>
  <h4>Poin bahasan</h4><p>ℝ² (tak kompak, 1 peta); S² (kompak, 2 peta); S¹ × ℝ (tak kompak, 2 peta).</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang ℝ², bola S², dan silinder S¹ × ℝ seluruhnya merupakan 2-manifold tanpa batas yang Hausdorff dan second-countable (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek liputan peta: ℝ² memakai id; S² memakai dua proyeksi stereografis; S¹ × ℝ memakai dua peta produk (Bab 2.E).</p>
  <h4>Contoh &amp; latihan</h4><p>Bola S² bersifat kompak sementara silinder S¹ × ℝ tidak kompak (misal tidak ada batas bawah/atas bagi koordinat z). Latihan: Sebutkan apakah ruang ℝ² \ {0} homeomorfik dengan silinder S¹ × ℝ (petunjuk: gunakan koordinat polar!).</p>
  <h4>Batas Cakupan</h4><p>Pintu masuk ke permukaan 2D.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke permukaan non-orientabel di 5.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira silinder tak terbatas S¹ × ℝ homeomorfik ke bidang ℝ² penuh (gagal: H₁ = ℤ ≠ 0!).</p>
  </details>
  <details>
  <summary><h3>B. Torus T² dan torus berlubang g (Σ_g)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — B. Torus T² dan torus berlubang g (Σ_g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau torus sebagai produk S¹ × S¹ serta permukaan genus g sebagai jumlah terhubung g buah torus.</p>
  <h4>Poin bahasan</h4><p>T² = S¹ × S¹ (4 peta produk); jumlah terhubung M₁ # M₂ mempertahankan sifat manifold.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil jumlah terhubung dari dua n-manifold terhubung tanpa batas selalu merupakan n-manifold terhubung tanpa batas (Lee, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang satu cakram terbuka dari tiap permukaan, lalu tempelkan sepanjang pita anulus terbuka di sekitar tepi kedua lubang untuk menjaga sifat lokal ℝ².</p>
  <h4>Contoh &amp; latihan</h4><p>Torus ganda Σ₂ = T² # T² adalah manifold 2D kompak tanpa batas dengan H₁ = ℤ⁴ dan χ = −2! Latihan: Mengapa jumlah terhubung dua bola S² # S² kembali homeomorfik dengan S²?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi penuh permukaan kompak berada di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil homologi Buku 32–33 dengan manifold.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan dua torus hanya di satu titik (baji T² ∨ T²) lalu mengiranya tetap 2-manifold (bukan!).</p>
  </details>
  <details>
  <summary><h3>C. Pita Möbius (berbatas) dan botol Klein K (tanpa batas)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — C. Pita Möbius (berbatas) dan botol Klein K (tanpa batas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa pita Möbius tetap merupakan 2-manifold berbatas meskipun non-orientabel, dan botol Klein merupakan 2-manifold tanpa batas.</p>
  <h4>Poin bahasan</h4><p>Pita Möbius: ∂M ≅ S¹; botol Klein: hasil bagi persegi, tanpa batas, tak terbenam di ℝ³.</p>
  <h4>Definisi &amp; notasi</h4><p>Pita Möbius adalah 2-manifold berbatas non-orientabel, sedangkan botol Klein adalah 2-manifold kompak tanpa batas yang tidak dapat dibenamkan di ℝ³ tanpa perpotongan diri (Lee, 2011, Bab 2 dan 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa lingkungan di sekitar garis tempel berpelintiran: dua setengah cakram di ujung kanan dan kiri menyatu membentuk satu cakram terbuka penuh di pita Möbius!</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun representasi visual botol Klein di ℝ³ tampak saling memotong diri, sebagai ruang topologi abstrak (hasil bagi persegi), setiap titiknya mempunyai lingkungan homeomorfik ke cakram terbuka ℝ² → sah sebagai 2-manifold! Latihan: Mengapa model botol Klein yang berpotongan diri di ℝ³ bukanlah subruang yang homeomorfik ke botol Klein sejati?</p>
  <h4>Batas Cakupan</h4><p>Memisahkan konsep manifold abstrak dari pembenaman di ℝ³.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menolak botol Klein sebagai manifold hanya karena gambarnya di ℝ³ tampak menembus dirinya sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Bidang proyektif nyata ℝP² sebagai hasil bagi S² / {x ∼ −x}</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — D. Bidang proyektif nyata ℝP² sebagai hasil bagi S² / {x ∼ −x}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat lokal ℝ² pada ℝP² menggunakan dua proyeksi lokal atau bola belahan terbuka yang tak memuat pasangan antipodal.</p>
  <h4>Poin bahasan</h4><p>Peta kuotient q: S² → ℝP² adalah homeomorfisma lokal; ℝP² kompak, non-orientabel, tanpa batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena aksi antipodal x ↦ −x pada S² bebas dan berhingga, peta kuotient q: S² → ℝP² merupakan homeomorfisma lokal sehingga ℝP² adalah 2-manifold kompak tanpa batas (Lee, 2011, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap titik q(x) ∈ ℝP², ambil bola terbuka kecil U ⊂ S² di sekitar x yang lepas dari −U; pembatasan q|_U adalah homeomorfisma ke lingkungan terbuka q(U) ≅ ℝ²!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bola S², bola terbuka berjari-jari 1 (jarak sudut kurang dari π/2) di sekitar x selalu lepas dari bayangan antipodalnya −U, sehingga langsung memetakan secara homeomorfik ke ℝP²! Latihan: Tunjukkan bahwa argumen yang sama membuktikan ℝPⁿ adalah n-manifold kompak untuk setiap n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Cara paling bersih membuktikan hasil bagi antipodal adalah manifold.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali di Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Mengira ℝP² memiliki batas karena sering digambar dari cakram D² yang tepinya beridentifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Contoh bukan manifold 2D (kerucut ganda dan baji bola)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — E. Contoh bukan manifold 2D (kerucut ganda dan baji bola).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menolak dua bola S² ∨ S² yang menempel di satu titik p memakai pembuangan titik p (memecah lingkungan lokal jadi 2 komponen!).</p>
  <h4>Poin bahasan</h4><p>S² ∨ S²; dua bidang berpotongan di garis; bola menempel antena garis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang S² ∨ S², membuang titik tempel p dari lingkungan kecil U memecah U \ {p} menjadi dua komponen terpisah, padahal di ℝ² \ {0} tetap terhubung (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil lingkungan kecil U di sekitar titik tempel p, buang p, lalu uji keterhubungan U \ {p} dibandingkan ℝ² \ {0} (terhubung!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kerucut ganda {(x, y, z) : x² + y² = z²} di titik puncak (0, 0, 0), membuang (0, 0, 0) langsung memisahkan bagian atas (z positif) dan bagian bawah (z negatif) menjadi 2 komponen → BUKAN 2-manifold! Latihan: Tentukan mengapa gabungan dua bidang xy dan xz di ℝ³ bukan 2-manifold di sepanjang sumbu-x.</p>
  <h4>Batas Cakupan</h4><p>Penerapan elegan uji keterhubungan lokal di dimensi 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji titik cabang 1D di Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kerucut ganda (gagal di puncak!) dengan kerucut tunggal z = √(x² + y²) (sah, homeomorfik ke ℝ²!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Klasifikasi manifold dimensi satu terkompak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan mahakarya Buku 34: Teorema Klasifikasi 1-Manifold — setiap 1-manifold terhubung (dengan atau tanpa batas) pasti homeomorfik ke tepat satu dari ℝ, S¹, [0, ∞), atau [0, 1].</p>
  <details>
  <summary><h3>A. Pernyataan resmi Teorema Klasifikasi 1-Manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — A. Pernyataan resmi Teorema Klasifikasi 1-Manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan keempat kelas homeomorfisma 1-manifold terhubung secara lengkap dan saling lepas.</p>
  <h4>Poin bahasan</h4><p>Tanpa batas: ℝ (tak kompak), S¹ (kompak); dengan batas: [0, ∞) (tak kompak), [0, 1] (kompak).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Klasifikasi 1-Manifold: Setiap manifold topologis 1-dimensi terhubung (mungkin berbatas) homeomorfik terhadap tepat salah satu dari ℝ, S¹, [0, ∞), atau [0, 1] (Lee, 2011, Bab 5, Teorema 5.27; Gale, 1987).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua pertanyaan pembeda: (1) apakah ruang kompak? (2) berapa banyaknya titik batas (0, 1, atau 2)?</p>
  <h4>Contoh &amp; latihan</h4><p>Jika M kompak tanpa batas → pasti S¹! Jika M kompak berbatas → pasti [0, 1]! Jika tak kompak tanpa batas → pasti ℝ! Jika tak kompak berbatas → pasti [0, ∞)! Latihan: Mengapa keempat ruang ini tidak ada satu pun yang saling homeomorfik?</p>
  <h4>Batas Cakupan</h4><p>Teorema puncak Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menjadi analog dimensi-1 bagi klasifikasi permukaan kompak Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Menyebut [0, 1) sebagai kelas ke-5 (padahal [0, 1) ≅ [0, ∞)!).</p>
  </details>
  <details>
  <summary><h3>B. Gagasan utama bukti: menyambung peta selang (parametrasi panjang)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — B. Gagasan utama bukti: menyambung peta selang (parametrasi panjang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur bukti Gale (1987) yang menempelkan peta-peta selang terbuka berurutan hingga mencapai maksimal secara Zorn/induksi terhitung.</p>
  <h4>Poin bahasan</h4><p>Liputan terhitung selang terbuka; pemanjangan peta selang; sifat maksimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan mengurutkan peta terbuka terhitung dan memperluas pemetaan selang secara bertahap (menggunakan sifat Hausdorff dan second-countable), diperoleh parametrasi global oleh selang atau lingkaran (Gale, 1987; Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bentuk koleksi terhitung peta ke selang terbuka (pakai second-countable). Langkah 2: Susun parametrasi φ: I → M pada domain selang I sebesar mungkin. Langkah 3: Jika φ(I) ≠ M, cek ujung I apakah bertemu titik batas baru (menuju S¹ atau [0, 1]) atau bertabrakan dengan sifat Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran S¹, saat selang parametrasi φ: (0, 2π) → S¹ diperpanjang mendekati ujung 2π, ia menyentuh kembali titik awal φ(0) tanpa berhenti → membentuk pemetaan kuotient S¹! Latihan: Mengapa pada bukti ini kita memerlukan syarat second-countable untuk memastikan tidak perlu perpanjangan tak terhitung (menghindari garis panjang)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur bukti yang jernih tanpa teknis bertele-tele.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh syarat definisi (lokal ℝ, T₂, second-countable) ke satu bukti besar.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap 1-manifold lokal ℝ + T₂ otomatis masuk dalam daftar empat ruang (salah: garis panjang!).</p>
  </details>
  <details>
  <summary><h3>C. Bagaimana syarat Hausdorff dipakai saat dua selang bertemu</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — C. Bagaimana syarat Hausdorff dipakai saat dua selang bertemu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami fenomena dua ujung peta selang yang harus bertemu secara bersih (membentuk S¹) atau terpisah — tanpa bercabang ganda seperti garis dua titik asal.</p>
  <h4>Poin bahasan</h4><p>Cek batas limit lim_{t→b⁻} φ(t); ketunggalan limit dari Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat Hausdorff memastikan bahwa bila dua barisan parameter mendekati titik batas yang sama di M, keduanya tidak mungkin membelah menjadi dua titik berbeda sekaligus (Gale, 1987).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bahwa irisan dua peta selang yang tumpang tindih hanya memiliki 1 atau 2 komponen terhubung; bila ada titik batas kembar, langsung melanggar T₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garis dengan dua titik asal, kedua cabang 0_a dan 0_b sama-sama menjadi limit dari barisan 1/n sehingga membongkar asumsi tunggalnya batas ujung selang! Latihan: Jelaskan secara singkat mengapa garis bercabang dua (huruf Y) pun gagal diuji di tahap lokal ℝ.</p>
  <h4>Batas Cakupan</h4><p>Memperjelas peran spesifik T₂ dalam bukti klasifikasi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.D dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat T₂ hanya dipakai untuk menjaga limit barisan biasa tanpa hubungannya dengan pemanjangan selang.</p>
  </details>
  <details>
  <summary><h3>D. Kasus khusus kompak: membuktikan hanya S¹ dan [0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — D. Kasus khusus kompak: membuktikan hanya S¹ dan [0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan mengapa ketika M kompak dan terhubung, dua kemungkinan tak kompak (ℝ dan [0, ∞)) langsung tersingkir.</p>
  <h4>Poin bahasan</h4><p>M kompak ⇒ liputan berhingga selang; ujung terbuka tak mungkin berhenti menggantung di dalam ruang kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap 1-manifold terhubung yang kompak tidak mungkin homeomorfik terhadap ℝ atau [0, ∞) sehingga tepat terbagi menjadi S¹ (bila ∂M = ∅) dan [0, 1] (bila ∂M ≠ ∅) (Milnor, 1965, Appendix).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah M punya titik batas: bila ada titik batas, selang parametrasi pasti membentur titik batas kedua di ujung lainnya (membentuk [0, 1]); bila tak ada, kedua ujung menyatu membentuk S¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva tertutup sederhana (Jordan curve) di ℝ² adalah ruang kompak terhubung yang lokal 1D sehingga menurut teorema ini pasti homeomorfik dengan S¹! Latihan: Mengapa kurva lissajous tanpa perpotongan diri di bidang datar selalu homeomorfik ke S¹?</p>
  <h4>Batas Cakupan</h4><p>Hasil yang paling sering dipakai dalam aplikasi geometri.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan klasifikasi Bab 14 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan syarat &#x27;terhubung&#x27; (bila kompak tak terhubung, bisa berupa S¹ ⊔ S¹ ⊔ [0, 1]!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengklasifikasikan lima kurva 1-manifold terhubung</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — E. Latihan mengklasifikasikan lima kurva 1-manifold terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kelas homeomorfisma (ℝ, S¹, [0, ∞), atau [0, 1]) dari lima kurva eksplisit tanpa menggambar rinci.</p>
  <h4>Poin bahasan</h4><p>Parabola y = x²; hiperbola satu cabang; spiral logaritmik e^{iθ}r(θ) (θ ∈ ℝ); busur setengah lingkaran tertutup; kurva cos(θ), sin(θ) pada [0, 2π).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi 1-manifold terhubung cukup memeriksa kekompakan dan jumlah titik batas |∂M| (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa (1) apakah himpunan tertutup &amp; terbatas di ℝⁿ (kompak?); (2) berapa banyaknya titik batas di ujung kurva?</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci: parabola y = x² → tak kompak tanpa batas → ℝ! Satu cabang hiperbola → ℝ! Busur setengah lingkaran tertutup → kompak dengan 2 ujung → [0, 1]! Latihan: Klasifikasikan kurva {(t, sin(1/t)) : t ∈ (0, 1]} dan himpunan {(x, y) : x² + y² = 1, y ≥ 0}.</p>
  <h4>Batas Cakupan</h4><p>Latihan cepat penutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyebut kurva {(t, sin(1/t)) : t ∈ (0, 1]} gagal manifold (ia tetap homeomorfik ke [0, ∞) karena proyeksi ke t!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Mengenali manifold dari grafik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kriteria praktis mengenali apakah himpunan level F(x, y) = c atau grafik fungsi kontinu merupakan manifold topologis (atau gagal di titik singular).</p>
  <details>
  <summary><h3>A. Grafik fungsi kontinu selalu homeomorfik ke domainnya</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — A. Grafik fungsi kontinu selalu homeomorfik ke domainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa untuk sembarang fungsi kontinu f: U → ℝ (U terbuka di ℝⁿ), grafik Γ_f = {(x, f(x)) : x ∈ U} selalu merupakan n-manifold!</p>
  <h4>Poin bahasan</h4><p>Proyeksi π(x, f(x)) = x; invers kontinu x ↦ (x, f(x)); bebas syarat turunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik Γ_f dari sembarang fungsi kontinu f: U → ℝⁿ pada himpunan terbuka U ⊆ ℝᵐ selalu homeomorfik terhadap U sehingga merupakan m-manifold topologis (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta proyeksi tunggal φ(x, y) = x dari Γ_f ke U dan inversnya φ⁻¹(x) = (x, f(x)); keduanya otomatis kontinu tanpa memerlukan turunan!</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik fungsi Weierstrass (kontinu namun tak terdiferensial di mana pun!) tetap merupakan 1-manifold topologis yang homeomorfik ke ℝ! Latihan: Tunjukkan bahwa grafik z = √(x² + y²) (kerucut tunggal) merupakan 2-manifold topologis meski runcing di titik asal.</p>
  <h4>Batas Cakupan</h4><p>Fakta mengejutkan: titik tajam pada grafik fungsi kontinu tidak merusak sifat manifold topologis!</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kembali mengapa y = |x| lulus di Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi kontinu harus terdiferensial agar grafiknya menjadi manifold topologis.</p>
  </details>
  <details>
  <summary><h3>B. Himpunan level reguler F(x, y) = c (uji gradien tak nol)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — B. Himpunan level reguler F(x, y) = c (uji gradien tak nol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai Teorema Fungsi Implisit secara praktis: bila ∇F ≠ 0 di setiap titik pada kurva F(x, y) = c, maka kurva tersebut pasti 1-manifold!</p>
  <h4>Poin bahasan</h4><p>Syarat ∇F = (F_x, F_y) ≠ (0, 0); lokal menjadi grafik y = g(x) atau x = h(y).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika F: U ⊆ ℝⁿ → ℝ^k terdiferensial kontinu (C¹) dan matriks Jacobian DF(p) ber-rank penuh k pada setiap p ∈ F⁻¹(c), maka F⁻¹(c) adalah manifold berdimensi n − k (Guillemin dan Pollack, 1974, Bab 1, §4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gradien ∇F(x, y), cari solusi sistem ∇F(x, y) = (0, 0) bersamaan dengan F(x, y) = c; bila tak ada solusi (nilai reguler), langsung simpulkan manifold!</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lingkaran x² + y² = 1: ∇F = (2x, 2y) hanya bernilai (0, 0) di (0, 0) yang tidak memenuhi x² + y² = 1! Maka S¹ langsung terbukti 1-manifold! Latihan: Gunakan uji gradien untuk memeriksa permukaan bola x² + y² + z² = 4 dan torus ((√(x²+y²) − 2)² + z² = 1).</p>
  <h4>Batas Cakupan</h4><p>Alat diagnostik tercepat untuk kurva dan permukaan implisit.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna pada soal Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah titik kritis ∇F = 0 benar-benar berada di atas kurva F = c atau tidak.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali titik singular pada kurva aljabar (x² = y³ dan xy = 0)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — C. Mengenali titik singular pada kurva aljabar (x² = y³ dan xy = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati dua perilaku berbeda saat ∇F = 0 di atas kurva: titik persimpangan (xy = 0, gagal manifold!) vs titik lancip/cusp (y² = x³, tetap manifold topologis!).</p>
  <h4>Poin bahasan</h4><p>xy = 0 di (0, 0) → 4 cabang (bukan 1-manifold!); y² = x³ di (0, 0) → homeomorfik ke ℝ (tetap 1-manifold!).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji gradien hanya syarat cukup bagi manifold mulus; kurva dengan titik lancip seperti y² = x³ gagal uji gradien namun tetap homeomorfik ke ℝ melalui parametrasi t ↦ (t², t³) (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menemukan titik kritis p dengan ∇F(p) = 0, jangan langsung menolak manifold topologis — periksa apakah p adalah persimpangan (gagal lokal ℝ) atau sekadar lancip (bisa tetap 1-manifold!).</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva xy = 0 gagal di (0, 0) karena membuang (0, 0) memisahkan 4 lengan; sebaliknya kurva y² = x³ diparametrasi secara bijektif-kontinu oleh φ⁻¹(t) = (t², t³) dari ℝ dengan invers kontinu φ(x, y) = y/x (diperluas 0 di (0, 0)) → tetap 1-manifold topologis! Latihan: Tentukan status manifold topologis bagi kurva x² − y² = 0 di ℝ².</p>
  <h4>Batas Cakupan</h4><p>Pembedaan sangat halus antara manifold topologis vs manifold diferensial.</p>
  <h4>Keterkaitan</h4><p>Melindungi pembaca dari jebakan penolakan palsu pada kurva cusp.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan F⁻¹(c) bukan manifold topologis begitu menemukan satu titik dengan ∇F = 0.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali permukaan berbatas dari pertidaksamaan F(x, y) ≤ c</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — D. Mengenali permukaan berbatas dari pertidaksamaan F(x, y) ≤ c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kapan daerah tertutup yang dibatasi kurva reguler menjadi manifold berbatas.</p>
  <h4>Poin bahasan</h4><p>Cakram x² + y² ≤ 1 (2-manifold berbatas); persegi [0, 1]² (2-manifold berbatas).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika c nilai reguler dari F: ℝⁿ → ℝ, maka himpunan sublevel {x : F(x) ≤ c} merupakan n-manifold berbatas dengan batas tepat {x : F(x) = c} (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ∇F ≠ 0 pada tepi F(x) = c: bila terpenuhi, daerah {F(x) ≤ c} otomatis memiliki lingkungan ℍⁿ di setiap titik tepinya!</p>
  <h4>Contoh &amp; latihan</h4><p>Bola pejal x² + y² + z² ≤ 9 memiliki ∇F = (2x, 2y, 2z) ≠ 0 di permukaan r = 3 sehingga otomatis 3-manifold berbatas dengan batas bola S²! Latihan: Uji apakah daerah {(x, y) : x² + y² ≤ 1 dan y ≥ 0} (setengah cakram tertutup) adalah 2-manifold berbatas.</p>
  <h4>Batas Cakupan</h4><p>Kriteria cepat untuk manifold berbatas implisit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 dan Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis himpunan {F(x) ≤ c} sebagai manifold tanpa batas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji empat grafik dan kurva implisit</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — E. Latihan menguji empat grafik dan kurva implisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan status manifold topologis dan dimensinya untuk z = x² − y², x² + y² − z² = 0, x² + y² − z² = 1, dan y² = x²(x + 1).</p>
  <h4>Poin bahasan</h4><p>Pelana (2D); kerucut ganda (gagal di 0); hiperboloid lembar 1 (2D); kurva nodal (gagal di 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kombinasi uji gradien dan uji pemotongan titik kritis mengklasifikasikan seluruh kurva dan permukaan kuadrik secara akurat (Guillemin dan Pollack, 1974, Bab 1, §4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji gradien dulu; bila ada titik kritis di atas ruang, periksa keterhubungan/cabang di sekitar titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci cepat: z = x² − y² → grafik → 2-manifold! x² + y² − z² = 1 → ∇F ≠ 0 di seluruh permukaan → 2-manifold! x² + y² − z² = 0 → gagal di (0, 0, 0) (kerucut ganda!). Latihan: Jelaskan mengapa kurva y² = x²(x + 1) gagal menjadi 1-manifold di (0, 0).</p>
  <h4>Batas Cakupan</h4><p>Latihan diagnostik praktis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencampur hiperboloid lembar 1 (x² + y² − z² = 1, sah) dengan kerucut ganda (x² + y² − z² = 0, gagal).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Manifold dan kekompakan lokal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa setiap manifold topologis otomatis bersifat lokal kompak (dan akibatnya ruang Baire), serta melihat bagaimana kekompakan lokal bekerja pada manifold berbatas.</p>
  <details>
  <summary><h3>A. Mengapa setiap manifold bersifat lokal kompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — A. Mengapa setiap manifold bersifat lokal kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa tiap titik p ∈ M mempunyai lingkungan terbuka U dengan penutup kompak cl(U) yang termuat di dalam satu peta koordinat.</p>
  <h4>Poin bahasan</h4><p>Ambil bola tertutup B̄(φ(p), r) ⊆ φ(U); tarik kembali lewat φ⁻¹; sifat Hausdorff menjamin tertutup di M.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap manifold topologis (dengan atau tanpa batas) bersifat lokal kompak Hausdorff karena setiap titik mempunyai lingkungan pra-kompak yang homeomorfik ke bola tertutup ℝⁿ atau ℍⁿ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil peta (U, φ) di sekitar p, pilih r kecil sehingga B̄(φ(p), r) ⊆ φ(U), lalu tetapkan K = φ⁻¹(B̄(φ(p), r)); K kompak di U sehingga di M, dan tertutup di M sebab M Hausdorff!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran S¹, meski memakai peta terbuka φ(U) = (−1, 1), kita cukup mengambil bola tertutup [−0,5; 0,5] ⊂ (−1, 1) dan menariknya kembali menjadi busur tertutup kompak di S¹! Latihan: Mengapa syarat Hausdorff penting agar himpunan kompak K dipastikan tertutup di M?</p>
  <h4>Batas Cakupan</h4><p>Sifat otomatis yang selalu dimiliki manifold.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sifat parakompak dan metrisabel di Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Mengira domain peta terbuka U itu sendiri harus memiliki penutup kompak di dalam U.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa setiap manifold bersifat lokal terhubung dan lokal terhubung-lintasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — B. Mengapa setiap manifold bersifat lokal terhubung dan lokal terhubung-lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa lingkungan bola terbuka di tiap titik terhubung-lintasan, sehingga komponen terhubung manifold tepat sama dengan komponen terhubung-lintasan.</p>
  <h4>Poin bahasan</h4><p>Bola terbuka Bⁿ terhubung-lintasan; akibat komponen terhubung terbuka dan juga merupakan manifold.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap titik manifold memiliki basis lingkungan bola terbuka yang terhubung-lintasan, maka sebuah manifold terhubung jika dan hanya jika terhubung-lintasan (Lee, 2011, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat bahwa tiap bola B(φ(p), r) ⊆ φ(U) bersifat cembung sehingga terhubung-lintasan, lalu tarik balik lewat φ⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang &#x27;kurva sinus topologis&#x27; {(x, sin(1/x)) : x positif} ∪ ({0} × [−1, 1]) bersifat terhubung namun tidak terhubung-lintasan — akibatnya ia langsung MUSTAHIL berupa manifold topologis! Latihan: Jelaskan mengapa pada setiap manifold, komponen terhubungnya pasti berupa himpunan terbuka sekaligus tertutup.</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna untuk membedakan ruang patologis dari manifold.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang lokal kompak pasti bersifat lokal terhubung-lintasan (salah: himpunan Cantor!).</p>
  </details>
  <details>
  <summary><h3>C. Ruang tak lokal kompak yang gagal menjadi manifold (ℚ dan C[0, 1])</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — C. Ruang tak lokal kompak yang gagal menjadi manifold (ℚ dan C[0, 1]).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menolak ruang bilangan rasional ℚ dan ruang fungsi berdimensi tak hingga C[0, 1] sebagai manifold berdimensi berhingga.</p>
  <h4>Poin bahasan</h4><p>ℚ tidak lokal kompak; C[0, 1] tidak lokal kompak (dari Buku 19 Bab 17.B).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap manifold berdimensi berhingga bersifat lokal kompak, baik ℚ maupun ruang Banach berdimensi tak hingga seperti C[0, 1] tidak mungkin menjadi manifold berdimensi berhingga (Munkres, 2000, Bab 3, §29).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah ada bola tertutup kecil yang kompak di sekitar satu titik; bila gagal, langsung tolak status manifold berdimensi berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam ℚ, setiap lingkungan terbuka (−ε, ε) ∩ ℚ mengandung barisan rasional yang konvergen ke bilangan irasional √2/k ∉ ℚ, sehingga tak ada lingkungan berpenutup kompak! Latihan: Jelaskan hubungan kegagalan lokal kompak C[0, 1] (Buku 19) dengan statusnya terhadap manifold berdimensi berhingga.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan kembali ke Buku 19 Bab 17.B.</p>
  <h4>Keterkaitan</h4><p>Memperkuat daftar uji cepat Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang ℚ yang tampak &#x27;padat di sepanjang garis&#x27; bersifat lokal Euclidean berdimensi 1.</p>
  </details>
  <details>
  <summary><h3>D. Akibat σ-kompak dan sifat Baire pada manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — D. Akibat σ-kompak dan sifat Baire pada manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa manifold (lokal kompak + second-countable) otomatis σ-kompak, sehingga menjadi gabungan terhitung himpunan kompak.</p>
  <h4>Poin bahasan</h4><p>Liputan terhitung bola pra-kompak; M = ⋃_{k=1}^∞ K_k dengan K_k ⊆ int(K_{k+1}); sifat Baire.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap manifold topologis bersifat σ-kompak dan memiliki exhausti oleh himpunan kompak K₁ ⊆ int(K₂) ⊆ K₂ ⊆ ... (Lee, 2011, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil basis terhitung berisi himpunan terbuka pra-kompak (dari second-countable + lokal kompak), lalu bentuk K_k sebagai gabungan berhingga penutupnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang ℝ², exhausti kompak standar adalah cakram tertutup K_k = {x² + y² ≤ k²} untuk k = 1, 2, 3, ...! Pada silinder S¹ × ℝ: K_k = S¹ × [−k, k]! Latihan: Tuliskan satu exhausti kompak serupa bagi manifold terbuka (0, 1).</p>
  <h4>Batas Cakupan</h4><p>Alat penting untuk membangun partisi kesatuan dan sifat parakompak.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali ke Buku 18 (parakompak).</p>
  <h4>Kesalahan umum</h4><p>Menulis exhausti kompak untuk (0, 1) memakai [0, 1 − 1/k] (gagal karena 0 ∉ (0, 1)!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan membangun exhausti kompak untuk tiga manifold terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — E. Latihan membangun exhausti kompak untuk tiga manifold terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun barisan himpunan kompak K_k yang meliput penuh (0, 1), ℝ² \ {0}, dan S¹ × (0, ∞).</p>
  <h4>Poin bahasan</h4><p>K_k ⊆ int(K_{k+1}); ⋃ K_k = M; K_k kompak di dalam M.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi exhausti kompak menunjukkan secara nyata bagaimana manifold tak kompak tetap dapat didekati dari dalam oleh bagian-bagian kompak (Lee, 2011, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jauhi setiap titik batas atau lubang yang hilang sebesar jarak 1/k, dan batasi jauhnya titik dari asal oleh k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ² \ {0}: gunakan anulus tertutup K_k = {1/k ≤ ‖x‖ ≤ k}! Setiap titik x ≠ 0 jatuh di int(K_k) untuk k cukup besar! Latihan: Tuliskan exhausti kompak eksplisit bagi ruang terbuka S¹ × (0, ∞) dan ℝ \ {−1, 1}.</p>
  <h4>Batas Cakupan</h4><p>Latihan konkret aplikasi sifat lokal kompak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih K_k yang menyentuh lubang terbuang (misal {0 ≤ ‖x‖ ≤ k}) sehingga K_k bukan subhimpunan M.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Manifold dan sifat separasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan peran khusus syarat Hausdorff (T₂) pada manifold dan memperlihatkan bahwa manifold otomatis bersifat regular, normal, dan metrisabel.</p>
  <details>
  <summary><h3>A. Mengapa lokal Euclidean saja sudah menjamin T₁ tetapi belum T₂</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — A. Mengapa lokal Euclidean saja sudah menjamin T₁ tetapi belum T₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa tiap singleton {x} tertutup di ruang lokal Euclidean, namun memisahkan dua titik berbeda tetap butuh aksioma T₂.</p>
  <h4>Poin bahasan</h4><p>T₁ otomatis dari bola lokal; gagal T₂ pada garis dengan dua titik asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis real dengan dua titik asal bersifat lokal Euclidean berdimensi 1 dan second-countable (serta T₁), tetapi gagal menjadi manifold karena gagal Hausdorff (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menolak T₂ pada ruang lokal Euclidean, cari dua titik kembar (0_a dan 0_b) yang seluruh lingkungannya bertumpuk di titik-titik positif/negatif di dekat nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garis dengan dua titik asal, titik 0_a tertutup (komplemennya terbuka) dan 0_b tertutup, namun tidak ada dua himpunan terbuka saling lepas yang memuat 0_a dan 0_b masing-masing! Latihan: Jelaskan mengapa sifat &#x27;semua ruang lokal Euclidean otomatis T₁&#x27; benar.</p>
  <h4>Batas Cakupan</h4><p>Menjawab secara tajam mengapa T₂ wajib ditulis di dalam definisi manifold.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 18 Bab 8.D dengan Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup memeriksa sifat T₁ (singleton tertutup) pada ruang lokal Euclidean agar otomatis Hausdorff.</p>
  </details>
  <details>
  <summary><h3>B. Contoh lain non-Hausdorff: branching line (garis bercabang)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — B. Contoh lain non-Hausdorff: branching line (garis bercabang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati ruang yang berbentuk satu sinar (−∞, 0) yang terbelah dua di t = 0 menjadi dua sinar paralel [0, ∞)_a dan [0, ∞)_b.</p>
  <h4>Poin bahasan</h4><p>Kedua titik cabang 0_a dan 0_b tak terpisahkan oleh terbuka lepas; muncul pada foliations/ruang daun.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis bercabang (branching line) bersifat lokal Euclidean berdimensi 1 dan second-countable namun gagal Hausdorff di sepasang titik asal 0_a dan 0_b (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk dua peta terbuka: (−∞, 0) ∪ [0, ∞)_a ≅ ℝ dan (−∞, 0) ∪ [0, ∞)_b ≅ ℝ; tunjukkan setiap lingkungan terbuka 0_a dan 0_b selalu beririsan di (−ε, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun seluruh ruang tampak mulus seperti huruf Y yang tidak menempel di satu titik melainkan terbelah menjadi dua titik batas terpisah, ketidakterpisahan 0_a vs 0_b membuatnya gagal menjadi manifold! Latihan: Bandingkan sifat lokal titik cabang pada huruf Y (gagal lokal ℝ) vs garis bercabang (lulus lokal ℝ tapi gagal T₂).</p>
  <h4>Batas Cakupan</h4><p>Contoh klasik kedua setelah garis dua titik asal.</p>
  <h4>Keterkaitan</h4><p>Menegaskan alasan mengapa sifat T₂ melindungi ketunggalan limit.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan garis bercabang (lulus lokal ℝ, gagal T₂) dengan huruf Y (gagal lokal ℝ, lulus T₂).</p>
  </details>
  <details>
  <summary><h3>C. Bagaimana T₂ + lokal kompak langsung menghasilkan sifat regular (T₃) dan normal (T₄)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — C. Bagaimana T₂ + lokal kompak langsung menghasilkan sifat regular (T₃) dan normal (T₄).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat rantai peningkatan separasi: lokal kompak + T₂ ⇒ regular; + second-countable ⇒ normal dan metrisabel.</p>
  <h4>Poin bahasan</h4><p>Teorema Urysohn; setiap manifold otomatis T₃, T₄, parakompak, dan metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap manifold topologis bersifat regular (T₃), normal (T₄), parakompak, dan metrisabel sebagai akibat langsung dari lokal kompak + Hausdorff + second-countable (Lee, 2011, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun rantai implikasi: (lokal ℝⁿ) ⇒ lokal kompak; (+ T₂) ⇒ T₃; (+ second-countable) ⇒ Lindelöf ⇒ T₄ + parakompak + metrisabel (Urysohn).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai contoh, tidak ada satu pun manifold topologis yang dapat menjadi ruang non-normal seperti bidang Sorgenfrey ℝ_l² atau bidang Nemytskii! Latihan: Gunakan sifat normal T₄ manifold untuk menjelaskan mengapa setiap dua titik berbeda dapat dipisahkan oleh fungsi kontinu bernilai [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan secara utuh seluruh teori Buku 17–18 ke Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.D dan Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat normalitas (T₄) harus ditambahkan secara manual ke definisi manifold.</p>
  </details>
  <details>
  <summary><h3>D. Akibat limit barisan tunggal pada manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — D. Akibat limit barisan tunggal pada manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa pada setiap manifold, setiap barisan yang konvergen pasti mempunyai tepat satu titik limit.</p>
  <h4>Poin bahasan</h4><p>T₂ ⇒ ketunggalan limit; pentingnya bagi definisi kecepatan kurva dan kekontinuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Berkat sifat Hausdorff, setiap barisan titik di dalam sebuah manifold topologis hanya dapat konvergen ke paling banyak satu titik limit (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat memeriksa kekonvergenan lintasan γ(t_n) → p di dalam M, cukup tunjukkan ia konvergen di dalam satu peta lokal (U, φ) yang memuat p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garis dengan dua titik asal, barisan 1/n konvergen ke 0_a sekaligus 0_b — hal ini mustahil terjadi pada manifold sejati seperti ℝ maupun S¹! Latihan: Mengapa ketunggalan limit sangat penting bila kelak kita ingin mendefinisikan turunan kurva di sebuah manifold?</p>
  <h4>Batas Cakupan</h4><p>Penekanan manfaat praktis dari sifat T₂.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju manifold diferensial.</p>
  <h4>Kesalahan umum</h4><p>Mengira barisan di S¹ dapat memiliki dua titik limit berbeda karena bentuknya melingkar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji sifat T₂ pada tiga ruang kuotient lokal Euclidean</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — E. Latihan menguji sifat T₂ pada tiga ruang kuotient lokal Euclidean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah tiga ruang hasil bagi (ℝ/ℤ, ℝ/ℚ, dan garis dua titik asal) lulus syarat T₂ dan sah disebut manifold.</p>
  <h4>Poin bahasan</h4><p>ℝ/ℤ ≅ S¹ (Ya); ℝ/ℚ (tak diskrit, Tidak); garis dua titik asal (Tidak).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang kuotient dari sebuah manifold belum tentu Hausdorff; hanya kelas ekuivalensi yang tertutup dan rapi yang mempertahankan sifat T₂ (Lee, 2011, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah dua titik berbeda p ≠ q pada ruang hasil bagi dapat dipisahkan dua himpunan terbuka saling lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>ℝ/ℤ ≅ S¹ lulus T₂ sehingga sah menjadi 1-manifold! Sebaliknya ℝ/ℚ memiliki topologi tak diskrit (setiap terbuka tak kosong memuat seluruh ℝ/ℚ!) sehingga langsung gagal T₂! Latihan: Uji apakah ruang kuotient ℝ² / {x ∼ 2x} (untuk x ≠ 0, biarkan 0 sendiri) bersifat Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Latihan kritis terhadap operasi hasil bagi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 10 (keterbilangan).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil bagi dari manifold ℝ selalu otomatis kembali menjadi manifold.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Manifold dan keterbilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peran syarat second-countable pada manifold, meninjau contoh penolaknya (garis panjang), dan merangkum hubungan antara manifold dengan ruang metrisabel.</p>
  <details>
  <summary><h3>A. Mengapa garis panjang (long line) bukan manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — A. Mengapa garis panjang (long line) bukan manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati konstruksi garis panjang L = [0, ω₁) × [0, 1) dengan urutan leksikografis yang lokal ℝ¹ dan T₂ namun gagal second-countable.</p>
  <h4>Poin bahasan</h4><p>Ordinal pertama tak terhitung ω₁; sifat lokal ℝ¹ dan T₂; gagal basis terhitung dan gagal metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis panjang (long line) bersifat lokal Euclidean berdimensi 1, Hausdorff, dan normal, tetapi bukan manifold karena gagal memenuhi syarat second-countable (Steen dan Seebach, 1995, Bagian II, Contoh 45; Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan tiap titik punya lingkungan terbuka homeomorfik ke (−1, 1), lalu tunjukkan setiap keluarga selang terbuka terhitung selalu berhenti di bawah suatu ordinal β lebih awal dari ω₁ sehingga gagal meliput seluruh ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun di sekitar setiap titik garis panjang tampak persis seperti garis real biasa, panjangnya melampaui seluruh gabungan terhitung selang panjang-1! Latihan: Mengapa garis panjang tidak dapat diberi fungsi jarak metrik global yang menginduksi topologinya?</p>
  <h4>Batas Cakupan</h4><p>Contoh penyangkal paling terkenal bagi syarat second-countable.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 18 Bab 3.C dan Bab 6.B dengan Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang lokal ℝ¹ yang Hausdorff dan terhubung pasti homeomorfik ke ℝ atau S¹.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa ruang diskrit tak terhitung gagal menjadi 0-manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — B. Mengapa ruang diskrit tak terhitung gagal menjadi 0-manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa pada dimensi 0 (di mana bola terbuka ℝ⁰ hanyalah satu titik {0}), syarat second-countable membatasi 0-manifold hanya berukuran terhitung.</p>
  <h4>Poin bahasan</h4><p>0-manifold: topologi diskrit; second-countable ⇔ himpunan terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah 0-manifold topologis adalah ruang diskrit beranggotakan paling banyak terhitung banyak titik karena setiap singleton wajib termuat dalam basis (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah seluruh singleton {{x} : x ∈ M} membentuk koleksi terhitung; bila tak terhitung (seperti ℝ diskrit), nyatakan gagal second-countable.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan bilangan bulat ℤ dan himpunan berhingga {1, 2, 3} keduanya sah sebagai 0-manifold; sedangkan (ℝ, P(ℝ)) (diskrit tak terhitung) ditolak! Latihan: Apakah ruang Cantor K termasuk 0-manifold? (ingat: titik-titiknya tidak terisolasi!).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan konsistensi definisi bahkan pada kasus batas n = 0.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan baris 0-manifold pada tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ruang (ℝ, P(ℝ)) tetap boleh disebut 0-manifold karena ia metrisabel.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan second-countable dengan separabilitas dan Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — C. Hubungan second-countable dengan separabilitas dan Lindelöf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat bahwa karena manifold bersifat metrisabel, ketiga sifat keterbilangan (second-countable, separabel, Lindelöf) saling ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Di dalam ruang lokal Euclidean + T₂: second-countable ⇔ separabel ⇔ Lindelöf ⇔ σ-kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ruang yang lokal Euclidean dan Hausdorff, sifat terhitung kedua, Lindelöf, σ-kompak, dan parakompak seluruhnya terhubung erat; secara khusus setiap komponen terhubung manifold otomatis second-countable bila parakompak (Lee, 2011, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa untuk membuktikan sebuah manifold berdimensi n terhitung kedua, cukup tampilkan satu liputan atlas yang hanya beranggotakan terhitung banyak peta!</p>
  <h4>Contoh &amp; latihan</h4><p>Karena bola S² cukup ditutupi oleh 2 peta stereografis (masing-masing homeomorfik ke ℝ² yang punya basis terhitung!), S² langsung terbukti second-countable! Latihan: Jelaskan mengapa keberadaan atlas terhitung selalu menjamin ruang bersifat second-countable.</p>
  <h4>Batas Cakupan</h4><p>Shortcut pembuktian paling praktis untuk second-countable.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 18 Bab 9.A dengan Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan basis terhitung secara manual saat atlas berhingga (seperti 2 atau 4 peta) sudah diketahui.</p>
  </details>
  <details>
  <summary><h3>D. Akibat: setiap manifold dapat dibenamkan di ruang ℝᴺ (Whitney ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — D. Akibat: setiap manifold dapat dibenamkan di ruang ℝᴺ (Whitney ringkas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui sekilas bahwa syarat Hausdorff dan second-countable memungkinkan setiap manifold kompak dibenamkan ke dalam ℝᴺ untuk N cukup besar.</p>
  <h4>Poin bahasan</h4><p>Atlas berhingga pada manifold kompak; partisi kesatuan; pemetaan ke ℝᴺ.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap manifold topologis kompak berdimensi n dapat dibenamkan (embedded) sebagai subruang dari ruang Euclidean ℝᴺ untuk suatu N berhingga (Munkres, 2000, Bab 5, Teorema 36.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan liputan berhingga peta φ₁, ..., φ_k bersama partisi kesatuan {ψ_1, ..., ψ_k} untuk merakit pemetaan injektif kontinu ke ℝ^{k(n+1)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus T² kompak dapat dibenamkan di ℝ³; botol Klein K kompak dapat dibenamkan di ℝ⁴ (dan tak bisa di ℝ³!). Latihan: Mengapa syarat kompak mempermudah pembuktian pembenaman di ℝᴺ dibanding manifold tak kompak?</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan manfaat luar biasa dari seluruh syarat definisi manifold.</p>
  <h4>Keterkaitan</h4><p>Menautkan kembali ke partisi kesatuan Buku 18 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap manifold kompak 2D pasti dapat dibenamkan di dalam ℝ³ (salah: ℝP² dan K!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji syarat second-countable dengan atlas terhitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — E. Latihan menguji syarat second-countable dengan atlas terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara ringkas bahwa empat ruang (T², ℝP³, S¹ × ℝ, dan ⋃_{n∈ℤ} (n, n+1)) memenuhi syarat second-countable.</p>
  <h4>Poin bahasan</h4><p>Menampilkan banyaknya peta atlas; mengutip sifat gabungan terhitung basis terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan terhitung dari himpunan-himpunan terbuka yang masing-masing second-countable (homeomorfik ke terbuka ℝⁿ) selalu menghasilkan ruang yang second-countable (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup hitung ukuran atlas (berhingga atau ℕ) dan nyatakan bahwa tiap peta homeomorfik ke ℝⁿ (yang punya basis terhitung).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝP³: 4 peta standar U_i = {[x₀:x₁:x₂:x₃] : x_i ≠ 0} (masing-masing ≅ ℝ³) → gabungan 4 ruang second-countable → second-countable! Latihan: Tunjukkan jumlah peta yang cukup untuk membuktikan ℂPⁿ bersifat second-countable.</p>
  <h4>Batas Cakupan</h4><p>Latihan singkat yang mempercepat verifikasi definisi manifold.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel perbandingan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyebutkan bahwa gabungan terhitung dari basis terhitung tetap terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel ruang dan status manifold</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh ruang uji Buku 34 dalam satu tabel keputusan yang memisahkan manifold tanpa batas, manifold berbatas, dan bukan manifold.</p>
  <details>
  <summary><h3>A. Merumuskan kolom ruang, lokal Euclidean, T₂, C₂, dan status</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — A. Merumuskan kolom ruang, lokal Euclidean, T₂, C₂, dan status.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan lima kolom tabel baku: Ruang X, Lokal ℝⁿ / ℍⁿ, Hausdorff (T₂), Basis Terhitung (C₂), dan Status Manifold.</p>
  <h4>Poin bahasan</h4><p>Struktur 5 kolom baku; keterangan dimensi n dan jenis batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyajian tabular memisahkan secara tegas alasan mengapa suatu ruang gagal menjadi manifold: apakah gagal lokal Euclidean, gagal T₂, atau gagal C₂ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun header 5 kolom konsisten dan wajibkan tiap baris &#x27;Bukan&#x27; menunjuk tepat satu kolom yang bernilai Tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris acuan: S¹ | Ya (ℝ¹) | Ya | Ya | Manifold 1D tanpa batas. Latihan: Susun baris kerangka serupa untuk [0, 1] dan garis dua titik asal.</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke 11.B–11.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;Bukan manifold&#x27; tanpa mencatat syarat mana yang gagal.</p>
  </details>
  <details>
  <summary><h3>B. Mengisi baris ruang manifold sah (dimensi 0, 1, 2, 3)</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — B. Mengisi baris ruang manifold sah (dimensi 0, 1, 2, 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi baris untuk ℤ, ℝ, S¹, [0, 1], [0, ∞), ℝ², S², T², K, ℝP², D², pita Möbius, dan ℝP³.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tegas tanpa batas vs berbatas; penulisan ∂M.</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat 1-manifold terhubung (ℝ, S¹, [0, ∞), [0, 1]) bersama permukaan klasik dan ℝP³ memenuhi seluruh syarat manifold topologis (Lee, 2011, Bab 2 dan 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin seluruh hasil Bab 3–6 ke dalam tabel dan cantumkan dimensi n serta bentuk batas ∂M pada kolom status.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris Pita Möbius: Lokal ℍ² | T₂ = Ya | C₂ = Ya | Manifold 2D berbatas (∂M ≅ S¹). Baris Botol Klein K: Lokal ℝ² | T₂ = Ya | C₂ = Ya | Manifold 2D tanpa batas. Latihan: Tambahkan baris untuk S³ dan D³.</p>
  <h4>Batas Cakupan</h4><p>Bank ruang contoh positif utama Buku 34.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 13–16.</p>
  <h4>Kesalahan umum</h4><p>Menulis botol Klein K sebagai &#x27;Bukan manifold&#x27; karena tidak bisa dibenamkan di ℝ³.</p>
  </details>
  <details>
  <summary><h3>C. Mengisi baris enam contoh bukan manifold klasik</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — C. Mengisi baris enam contoh bukan manifold klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi baris penolakan untuk: huruf T / figur delapan, kerucut ganda, garis dua titik asal, garis panjang, ℚ, dan ℝ diskrit.</p>
  <h4>Poin bahasan</h4><p>Enam contoh gagal yang mencakup seluruh jenis kegagalan definisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Keenam contoh penyangkal klasik ini meliputi seluruh mekanisme kegagalan definisi manifold: lokal cabang, dimensi campur, non-Hausdorff, dan non-second-countable (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai satu huruf merah (Tidak) utama pada kolom yang menggagalkan masing-masing ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris Garis Panjang: Lokal ℝ¹ = Ya | T₂ = Ya | C₂ = Tidak | Bukan (gagal C₂). Baris Garis Dua Titik Asal: Lokal ℝ¹ = Ya | T₂ = Tidak | C₂ = Ya | Bukan (gagal T₂). Latihan: Tambahkan baris ke-7 untuk S² ∪ [0, 1] (dimensi campur) dan ke-8 untuk C[0, 1].</p>
  <h4>Batas Cakupan</h4><p>Bank contoh penyangkal utama Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 12 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4><p>Menandai figur delapan sebagai gagal T₂ (sebenarnya gagal lokal Euclidean di titik silang!).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi konsistensi baris terhadap sifat turunan</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — D. Verifikasi konsistensi baris terhadap sifat turunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap baris berstatus &#x27;Manifold&#x27; juga mematuhi sifat otomatis: lokal kompak, lokal terhubung, parakompak, dan metrisabel.</p>
  <h4>Poin bahasan</h4><p>Audit 3 sifat turunan wajib; pendeteksian cepat kesalahan klasifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang yang ditandai &#x27;Manifold&#x27; wajib otomatis bersifat lokal kompak, lokal terhubung-lintasan, normal, dan metrisabel (Lee, 2011, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ulang tiap baris &#x27;Ya&#x27; di tabel: bila ruang diketahui gagal metrisabel (seperti garis panjang) atau gagal lokal kompak (seperti ℚ), baris tersebut pasti salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat &#x27;ℚ tidak lokal kompak&#x27; langsung menolak ℚ dari status manifold berdimensi berapa pun! Latihan: Cek mengapa kurva sinus topologis gagal memenuhi audit sifat turunan Bab 8.B.</p>
  <h4>Batas Cakupan</h4><p>Disiplin verifikasi akhir tabel.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan rujukan Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Menerima baris &#x27;Manifold = Ya&#x27; padahal kolom C₂ bernilai &#x27;Tidak&#x27;.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menggunakan tabel untuk mematahkan dugaan salah</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — E. Latihan menggunakan tabel untuk mematahkan dugaan salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memindai tabel 11.B–11.C untuk membantah tiga dugaan salah tentang manifold.</p>
  <h4>Poin bahasan</h4><p>Dugaan &#x27;lokal ℝ¹ + T₂ ⇒ manifold&#x27;; &#x27;setiap manifold kompak terbenam di ℝ³&#x27;; &#x27;setiap permukaan ber-sudut gagal manifold&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemindaian baris &#x27;Bukan&#x27; dan baris &#x27;Ya&#x27; pada tabel menyediakan saksi penyangkal instan bagi pernyataan salah tentang manifold (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis satu nama ruang dari tabel sebagai saksi penyangkal bagi tiap pernyataan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dugaan: &#x27;Setiap ruang Hausdorff second-countable yang lokal Euclidean berdimensi 2 dapat digambar tanpa perpotongan diri di ℝ³.&#x27; Patahkan dengan botol Klein K dan ℝP²! Latihan: Cari saksi pada tabel untuk membantah &#x27;Setiap ruang lokal ℝ¹ yang second-countable adalah manifold&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Latihan penalaran cepat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan pernyataan salah tanpa menunjuk tepat satu contoh penyangkal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum manifold</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima jebakan tersering terkait definisi manifold topologis, batas manifold, titik sudut, serta klasifikasi dimensi satu.</p>
  <details>
  <summary><h3>A. Menolak ruang bersudut (kubus berongga, grafik |x|) sebagai manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — A. Menolak ruang bersudut (kubus berongga, grafik |x|) sebagai manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kekeliruan yang mencampuradukkan manifold topologis (homeomorfisma kontinu) dengan manifold diferensial (mulus C^∞).</p>
  <h4>Poin bahasan</h4><p>Kubus berongga ≅ S²; y = |x| ≅ ℝ; persegi [0, 1]² ≅ D².</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat sudut tajam atau ketiadaan turunan tidak merusak sifat manifold topologis karena peta koordinat hanya dituntut berupa homeomorfisma kontinu (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menolak ruang bersudut, cek apakah ruang tersebut dapat diratakan secara kontinu (tanpa robek/tempel) ke bola terbuka ℝⁿ atau ℍⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan kubus berongga jelas homeomorfik ke bola S² (cukup proyeksi radial dari pusat kubus!), sehingga merupakan 2-manifold topologis sah! Latihan: Apakah permukaan tetrahedron berongga juga merupakan 2-manifold topologis?</p>
  <h4>Batas Cakupan</h4><p>Kesalahan nomor satu pada pengantar manifold topologis.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.E dan Bab 7.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;grafik y = |x| bukan manifold topologis karena tidak terdiferensial di x = 0&#x27;.</p>
  </details>
  <details>
  <summary><h3>B. Mengira batas manifold ∂M sama dengan batas topologis ruang</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — B. Mengira batas manifold ∂M sama dengan batas topologis ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tajam batas intrinsik manifold (∂M) dari batas subhimpunan di dalam ruang ambient ℝᵏ.</p>
  <h4>Poin bahasan</h4><p>S¹ di ℝ²: batas ambient = S¹, namun sebagai manifold ∂S¹ = ∅!</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran S¹ memiliki batas topologis penuh di dalam ℝ², namun sebagai manifold 1-dimensi ia tidak memiliki batas sama sekali (∂S¹ = ∅) (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan batas manifold ∂M hanya dengan memeriksa peta lokal ke ℍⁿ (ada titik ujung x_n = 0 atau tidak), bukan dengan melihat ruang tempat M ditanamkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola S² di dalam ℝ³ adalah batas dari bola pejal D³, tetapi sebagai manifold 2-dimensi tersendiri, ∂S² = ∅! Sebaliknya cakram D² adalah 2-manifold berbatas dengan ∂D² = S¹! Latihan: Sebutkan batas topologis di ℝ³ vs batas manifold ∂M bagi permukaan torus T².</p>
  <h4>Batas Cakupan</h4><p>Pencegahan salah istilah paling sering di antara kedua jenis &#x27;batas&#x27;.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis ∂S¹ = S¹ karena melihat lingkaran berada di tepi cakram D².</p>
  </details>
  <details>
  <summary><h3>C. Mengira ruang harus berwujud subruang ℝⁿ agar menjadi manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — C. Mengira ruang harus berwujud subruang ℝⁿ agar menjadi manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa manifold didefinisikan secara intrinsik (melalui atlas abstrak), seperti ℝP² dan botol Klein K.</p>
  <h4>Poin bahasan</h4><p>Definisi intrinsik; kasus ℝP² dan K yang tak terbenam di ℝ³.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep manifold topologis bersifat murni intrinsik; tidak ada kewajiban menyematkan ruang ke ℝ³ atau ℝⁿ lebih dulu untuk memverifikasi status manifold (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi empat syarat langsung pada ruang abstrak M (lokal ℝⁿ, T₂, second-countable) memakai peta kuotient atau atlas.</p>
  <h4>Contoh &amp; latihan</h4><p>Botol Klein K didefinisikan secara sah sebagai hasil bagi persegi [0, 1]² dengan identifikasi tepi; ia adalah 2-manifold sejati meski tidak dapat digambar tanpa perpotongan di ℝ³! Latihan: Mengapa lingkaran S¹ tetap sama sebagai manifold abstrak baik ditulis sebagai hasil bagi [0, 1]/{0, 1} maupun x² + y² = 1?</p>
  <h4>Batas Cakupan</h4><p>Meluruskan cara pandang intrinsik vs ekstrinsik.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.C–5.D.</p>
  <h4>Kesalahan umum</h4><p>Menolak ruang hasil bagi abstrak sebagai manifold hanya karena belum diberi rumus koordinat di ℝ³.</p>
  </details>
  <details>
  <summary><h3>D. Lupa memisahkan kasus garis dua titik asal dari huruf Y</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — D. Lupa memisahkan kasus garis dua titik asal dari huruf Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara tegas bahwa keduanya gagal menjadi manifold karena alasan berbeda (gagal T₂ vs gagal lokal ℝ¹).</p>
  <h4>Poin bahasan</h4><p>Huruf Y: T₂ lulus, lokal ℝ¹ gagal; garis dua titik asal: lokal ℝ¹ lulus, T₂ gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Huruf Y memenuhi sifat Hausdorff tetapi gagal lokal Euclidean di titik cabang, sedangkan garis dua titik asal lulus lokal Euclidean tetapi gagal Hausdorff (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasangkan kedua ruang ini saat menguji pemahaman definisi: sebut tepat syarat mana yang gagal pada masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuang titik cabang dari huruf Y memecah lingkungannya menjadi 3 komponen; pada garis dua titik asal setiap titik punya lingkungan homeomorfik ke ℝ penuh! Latihan: Bagaimana dengan garis panjang (syarat mana yang lulus dan mana yang gagal)?</p>
  <h4>Batas Cakupan</h4><p>Menjaga ketepatan diagnosis penolakan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.B dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Menyebut garis dua titik asal gagal lokal Euclidean.</p>
  </details>
  <details>
  <summary><h3>E. Mengira klasifikasi 1-manifold juga berlaku pada ruang tak terhubung</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — E. Mengira klasifikasi 1-manifold juga berlaku pada ruang tak terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan pembacaan Teorema Klasifikasi Bab 6 agar selalu menyertakan syarat &#x27;terhubung&#x27;.</p>
  <h4>Poin bahasan</h4><p>Komponen terhubung = salah satu dari {ℝ, S¹, [0, ∞), [0, 1]}; ruang tak terhubung = gabungan lepas terhitungnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Klasifikasi 1-Manifold menyatakan bahwa setiap komponen terhubung dari sebuah 1-manifold homeomorfik ke ℝ, S¹, [0, ∞), atau [0, 1] (Gale, 1987).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah ruang M menjadi komponen-komponen terhubungnya terlebih dahulu, baru klasifikasikan satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang M = [0, 1] ∪ [2, 3] adalah 1-manifold kompak berbatas sah meski tidak homeomorfik ke [0, 1] (ia memiliki 2 komponen yang masing-masing ≅ [0, 1]!). Latihan: Sebutkan semua kemungkinan tipe 1-manifold kompak dengan tepat 2 komponen terhubung.</p>
  <h4>Batas Cakupan</h4><p>Ketelitian membaca hipotesis teorema.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menolak M = S¹ ⊔ S¹ sebagai 1-manifold kompak tanpa batas karena tidak terhubung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan memeriksa lokal Euclidean</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertingkat untuk membuktikan sifat lokal Euclidean melalui peta eksplisit maupun menolaknya dengan uji titik kritis.</p>
  <details>
  <summary><h3>A. Soal menyusun peta lokal pada S¹, parabola, dan elips</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — A. Soal menyusun peta lokal pada S¹, parabola, dan elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan secara lengkap domain terbuka U, rumus koordinat φ, dan invers kontinu φ⁻¹ untuk tiga kurva 1D.</p>
  <h4>Poin bahasan</h4><p>Parabola y = x² (1 peta); elips x²/4 + y²/9 = 1 (4 peta); bola S² (2 peta stereografis).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi sah sebuah peta koordinat (U, φ) menuntut penulisan eksplisit domain U terbuka, citra φ(U) terbuka di ℝⁿ, rumus φ, dan bukti kekontinuan φ⁻¹ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap peta, tulis empat unsur: (1) definisi U terbuka; (2) rumus φ(p); (3) himpunan V = φ(U); (4) rumus φ⁻¹(u).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada elips x²/4 + y²/9 = 1: peta atas U = {(x, y) : y positif} memakai φ(x, y) = x ∈ (−2, 2) dengan invers φ⁻¹(x) = (x, 3√(1 − x²/4))! Latihan: Tuliskan tiga peta sisa untuk menutupi seluruh elips tersebut.</p>
  <h4>Batas Cakupan</h4><p>Melatih penulisan peta yang rapi dan lengkap.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 2.A–2.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis citra φ(U) sebagai [−2, 2] tertutup (padahal U terbuka → citranya (−2, 2)!).</p>
  </details>
  <details>
  <summary><h3>B. Soal memeriksa titik cabang dan persimpangan pada ruang 1D</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — B. Soal memeriksa titik cabang dan persimpangan pada ruang 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah huruf X, figur delapan, lingkaran bertangkai (lollipop), dan kurva spiral memenuhi lokal ℝ¹.</p>
  <h4>Poin bahasan</h4><p>Uji pembuangan titik p: hitung komponen lokal U \ {p} untuk setiap calon titik gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika lingkungan terbuka kecil U di sekitar p menghasilkan |π₀(U \ {p})| ≥ 3, maka ruang gagal menjadi 1-manifold (baik tanpa maupun dengan batas) (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa semua titik pertemuan ruas, buang titik p, lalu cacah jumlah cabang yang keluar dari p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kurva &#x27;lollipop&#x27; (lingkaran S¹ ditempeli satu segmen garis [0, 1]): di titik sambung p muncul 3 cabang (2 busur lingkaran + 1 segmen) → BUKAN 1-manifold! Latihan: Tentukan berapa banyak titik gagal lokal ℝ¹ pada huruf &#x27;A&#x27; dan huruf &#x27;B&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Latihan cepat penolakan kurva.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa titik ujung bebas pada segmen saat menilai huruf T (ujung bebas lulus lokal ℍ¹, titik simpang gagal keduanya!).</p>
  </details>
  <details>
  <summary><h3>C. Soal memeriksa manifold berbatas pada daerah 2D</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — C. Soal memeriksa manifold berbatas pada daerah 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah persegi [0, 1]², cakram berlubang {1 ≤ r ≤ 2}, dan setengah bidang tertutup {y ≥ 0} termasuk 2-manifold berbatas.</p>
  <h4>Poin bahasan</h4><p>Identifikasi titik interior, titik tepi halus, dan titik sudut; batas ∂M.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap daerah tertutup poligonal cembung di ℝ² homeomorfik terhadap cakram tertutup D² sehingga merupakan 2-manifold berbatas (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek titik dalam (bola terbuka), titik sisi (setengah bola terbuka), dan titik sudut (sektor sudut homeomorfik ke setengah cakram via pelebaran sudut!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persegi [0, 1]², di titik sudut (0, 0) sudut siku 90° dilebarkan dua kali lipat menjadi 180° (melalui peta polar (r, θ) ↦ (r, 2θ)!) sehingga tepat homeomorfik ke setengah cakram ℍ²! Latihan: Sebutkan batas ∂M dari anulus tertutup {1 ≤ x² + y² ≤ 4}.</p>
  <h4>Batas Cakupan</h4><p>Membuat bukti homeomorfisma sudut menjadi konkret dan transparan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menolak anulus tertutup {1 ≤ r ≤ 2} karena batasnya tidak terhubung (S¹ ⊔ S¹ sah sebagai batas!).</p>
  </details>
  <details>
  <summary><h3>D. Soal menghitung fungsi transisi dua peta pada S²</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — D. Soal menghitung fungsi transisi dua peta pada S².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rumus peta transisi τ = φ_S ∘ φ_N⁻¹ antara dua proyeksi stereografis S² dari kutub utara dan selatan.</p>
  <h4>Poin bahasan</h4><p>φ_N(x, y, z) = (x/(1−z), y/(1−z)); hasil τ(u, v) = (u, v) / (u² + v²).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada S² dengan dua peta stereografis, peta transisi pada ℝ² \ {0} merupakan inversi lingkaran (u, v) ↦ (u, v)/(u² + v²) (Guillemin dan Pollack, 1974, Bab 1, §1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung φ_N(x, y, z) · φ_S(x, y, z) memakai identitas x² + y² = 1 − z² untuk memperoleh ‖φ_N‖² · ‖φ_S‖² = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk titik (x, y, z) ∈ S² dengan z ≠ ±1: arah (x, y) sama, dan hasil kali panjang ‖φ_N‖·‖φ_S‖ = (x² + y²)/(1 − z²) = 1 sehingga φ_S = φ_N / ‖φ_N‖²! Latihan: Evaluasi titik (3, 4) di bawah peta transisi inversi lingkaran tersebut dan cek hasil dua kali penerapannya.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan wajib pada setiap mata kuliah manifold.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 2.B dan Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis penyebut sebagai √(u² + v²) alih-alih u² + v².</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan dan kunci verifikasi lengkap status manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — E. Pembahasan dan kunci verifikasi lengkap status manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format kunci 4 butir: lokal Euclidean (beserta n &amp; batas), Hausdorff, second-countable, dan kesimpulan tegas.</p>
  <h4>Poin bahasan</h4><p>Empat baris baku; wajib menunjuk tepat satu syarat bila ditolak.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan status manifold hanya sah bila seluruh tiga syarat utama (lokal ℝⁿ/ℍⁿ, T₂, C₂) diperiksa secara terpisah (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 4 baris: (1) Lokal ℝⁿ/ℍⁿ; (2) T₂; (3) C₂; (4) Status akhir (Ya beserta n &amp; ∂M, atau Tidak beserta alasannya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: &#x27;Elips x²/4 + y²/9 = 1: (1) Lokal ℝ¹ (4 peta); (2) T₂ (subruang ℝ²); (3) C₂ (subruang ℝ²); (4) Manifold 1D kompak tanpa batas (≅ S¹).&#x27; Latihan: Tulis kunci 4 baris serupa untuk grafik z = |x| + |y| di ℝ³.</p>
  <h4>Batas Cakupan</h4><p>Standar jawaban mandiri.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyebut bahwa subruang dari ℝ² otomatis mewarisi sifat Hausdorff dan second-countable.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan klasifikasi dimensi satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan latihan pada penggunaan Teorema Klasifikasi 1-Manifold untuk mengelompokkan ruang satu dimensi terhubung maupun tak terhubung.</p>
  <details>
  <summary><h3>A. Soal mengklasifikasikan lima 1-manifold terhubung</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — A. Soal mengklasifikasikan lima 1-manifold terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kelas (ℝ, S¹, [0, ∞), atau [0, 1]) bagi lima ruang terhubung berbeda melalui cek kompak dan |∂M|.</p>
  <h4>Poin bahasan</h4><p>Selang (2, 7); [−3, 5]; (−∞, 0]; {e^{iθ} : 0 ≤ θ ≤ π}; grafik tan(x) pada (−π/2, π/2).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua invarian paling sederhana — kekompakan dan jumlah titik batas |∂M| — sudah sepenuhnya membedakan keempat kelas 1-manifold terhubung (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap ruang, jawab dua pertanyaan: (1) Kompak? (Ya/Tidak); (2) |∂M| = ? (0, 1, atau 2); lalu baca kelasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci: (2, 7) → Tidak, 0 → ℝ; [−3, 5] → Ya, 2 → [0, 1]; (−∞, 0] → Tidak, 1 → [0, ∞); busur atas tertutup → Ya, 2 → [0, 1]; grafik tan → Tidak, 0 → ℝ! Latihan: Klasifikasikan ruang hasil bagi [0, 1] / {0, 1} dan [0, 2) / {0, 1}.</p>
  <h4>Batas Cakupan</h4><p>Latihan klasifikasi dasar.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira grafik tan(x) pada (−π/2, π/2) gagal menjadi manifold karena punya asimtot vertikal.</p>
  </details>
  <details>
  <summary><h3>B. Soal membedakan 1-manifold tak terhubung</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — B. Soal membedakan 1-manifold tak terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dekomposisi komponen terhubung (misal ℝ ⊔ S¹ ⊔ [0, 1]) untuk himpunan seperti ℝ \ ℤ dan {x ∈ ℝ : sin(x) ≥ 0}.</p>
  <h4>Poin bahasan</h4><p>ℝ \ ℤ ≅ ⨆_{n∈ℤ} ℝ; {sin x ≥ 0} ≅ ⨆_{n∈ℤ} [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada 1-manifold tak terhubung, setiap komponen terhubung diklasifikasikan tersendiri sebagai salah satu dari {ℝ, S¹, [0, ∞), [0, 1]} (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah himpunan menjadi selang-selang maksimal saling lepas, klasifikasikan tiap selang, lalu pastikan jumlahnya terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan {x ∈ ℝ : cos(x) ≥ 0} adalah gabungan terhitung selang tutup [2kπ − π/2, 2kπ + π/2] → ⨆_{k∈ℤ} [0, 1] (1-manifold berbatas tak kompak dengan terhitung komponen)! Latihan: Klasifikasikan dekomposisi komponen untuk {x ∈ ℝ : x²(x² − 1) positif}.</p>
  <h4>Batas Cakupan</h4><p>Latihan dekomposisi komponen.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 4.D dan Bab 12.E.</p>
  <h4>Kesalahan umum</h4><p>Menolak {x ∈ ℝ : cos(x) ≥ 0} sebagai manifold karena batasnya memuat tak hingga banyak titik.</p>
  </details>
  <details>
  <summary><h3>C. Soal membuktikan dua ruang tidak homeomorfik memakai klasifikasi 1D</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — C. Soal membuktikan dua ruang tidak homeomorfik memakai klasifikasi 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ketiadaan isomorfisma antar keempat kelas (kompak vs tak kompak, titik batas) untuk membantah klaim homeomorfisma.</p>
  <h4>Poin bahasan</h4><p>ℝ ≇ [0, ∞); ℝ ≇ S¹; [0, 1] ≇ [0, ∞); S¹ ≇ [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat ruang model ℝ, S¹, [0, ∞), dan [0, 1] saling tidak homeomorfik karena memiliki pasangan (kompak, |∂M|) yang berbeda semua (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan tepat satu invarian pembeda (kekompakan, banyaknya titik batas, atau keterhubungan saat dibuang 1 titik).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengapa [0, 1] tidak homeomorfik ke S¹? Karena [0, 1] memiliki 2 titik batas (atau membuang titik tengah memutuskannya menjadi 2 komponen), sementara S¹ tanpa batas (tetap terhubung saat dibuang 1 titik)! Latihan: Berikan invarian pembeda tercepat antara ℝ dan [0, ∞).</p>
  <h4>Batas Cakupan</h4><p>Melatih argumen pembeda yang ringkas dan tajam.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4.B–4.C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membedakan [0, 1] dari [0, ∞) memakai keterhubungan saja (gagal karena keduanya terhubung!).</p>
  </details>
  <details>
  <summary><h3>D. Soal mengenali hasil bagi 1-manifold dari identifikasi ujung</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — D. Soal mengenali hasil bagi 1-manifold dari identifikasi ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kelas 1-manifold yang dihasilkan saat menempelkan ujung-ujung berhingga selang [0, 1] dan sinar [0, ∞).</p>
  <h4>Poin bahasan</h4><p>Tempel dua ujung [0, 1] → S¹; tempel dua titik ujung [0, ∞) dan [0, ∞) → ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Menempelkan dua titik batas dari dua 1-manifold berbatas pada titik tunggal menghilangkan kedua titik batas tersebut dan menghasilkan ruang lokal ℝ¹ (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar selang sebagai segmen, satukan titik sesuai aturan tempel, lalu periksa apakah ada simpul berderajat ≥ 3 (bila tidak, baca jumlah komponen, kompak, dan sisa |∂M|).</p>
  <h4>Contoh &amp; latihan</h4><p>Menempelkan 3 salinan [0, 1] membentuk segitiga tertutup menghasilkan tepat S¹! Menempelkan 2 salinan [0, ∞) di titik 0 menghasilkan ℝ! Latihan: Apa yang dihasilkan jika 3 salinan [0, ∞) ditempel bersama di titik 0?</p>
  <h4>Batas Cakupan</h4><p>Transisi halus menuju kajian kasus graf Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan 3 segmen [0, 1] di satu titik bersama lalu mengira hasilnya tetap 1-manifold.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca klasifikasi 1D untuk kurva yang tampak rumit</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — E. Latihan membaca klasifikasi 1D untuk kurva yang tampak rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bahwa kurva terlipat tanpa persimpangan seperti grafik y = sin(eˣ) atau kurva sederhana terbuka tanpa persimpangan tetap ≅ ℝ.</p>
  <h4>Poin bahasan</h4><p>Kurva parametrasi injektif ber-t ∈ [0, 1] (kompak → [0, 1]); kurva terbuka injektif pada ℝ (cek proper!).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah peta injektif kontinu f: [0, 1] → ℝⁿ selalu merupakan pembenaman (homeomorfisma ke citranya) karena [0, 1] kompak dan ℝⁿ Hausdorff (Munkres, 2000, Bab 3, Teorema 26.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah domain parametrasi kompak ([0, 1] → [0, 1], S¹ → S¹) dan petanya injektif kontinu; bila ya, citranya otomatis homeomorfik ke domain!</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva spiral di ℝ² yang diberikan oleh f(t) = (t·cos(20t), t·sin(20t)) untuk t ∈ [0, 1] bersifat injektif dan kontinu dari [0, 1] kompak ke ℝ² Hausdorff → otomatis homeomorfik ke [0, 1]! Latihan: Mengapa kurva injektif kontinu dari [0, ∞) ke S¹ yang melilit mendekati seluruh S¹ belum tentu homeomorfik ke [0, ∞)?</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan kekuatan besar kekompakan pada pembenaman kurva.</p>
  <h4>Keterkaitan</h4><p>Penutup latihan klasifikasi 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap peta kontinu injektif dari (0, 1) ke ℝ² pasti homeomorfik ke citranya (salah: figur angka 8 tertutup!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita mengenali ruang yang dapat dipetakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario nyata seperti ruang posisi robot, tata surya orbit, dan sistem pemetaan geografi menjadi identifikasi manifold beserta dimensinya.</p>
  <details>
  <summary><h3>A. Kasus ruang konfigurasi lengan robot planar</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — A. Kasus ruang konfigurasi lengan robot planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dimensi dan mengenali bentuk manifold bagi lengan robot dengan 1 sendi, 2 sendi putar, dan 1 sendi geser.</p>
  <h4>Poin bahasan</h4><p>1 sendi putar → S¹ (1D); 2 sendi putar → T² = S¹ × S¹ (2D); 1 putar + 1 geser terbatas → S¹ × [0, L] (2D berbatas).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang konfigurasi mekanisme dengan m sendi putar bebas dan r sendi geser terbatas memodelkan manifold produk T^m × [0, 1]^r berdimensi m + r (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan satu faktor S¹ untuk tiap sendi putar penuh 360°, faktor [0, L] untuk tiap sendi geser terbatas, lalu kalikan secara Cartesian.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lengan robot sederhana dengan 2 sendi putar penuh dan 1 capit pembuka linear [0, 5] cm memiliki ruang konfigurasi berupa manifold 3-dimensi berbatas S¹ × S¹ × [0, 5]! Latihan: Tentukan manifold ruang konfigurasi sebuah jarum jam biasa dan sebuah kompas magnetik datar.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi teknik mekanik dan robotika paling populer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.E dan Bab 5.B dengan dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Menulis ruang konfigurasi sendi putar penuh 360° sebagai [0, 360] (lupa 0° dan 360° adalah titik yang sama!).</p>
  </details>
  <details>
  <summary><h3>B. Kasus pemetaan permukaan bumi dan perlunya minimal 2 peta</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — B. Kasus pemetaan permukaan bumi dan perlunya minimal 2 peta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara topologis mengapa tidak mungkin membuat satu peta datar tunggal yang mencakup seluruh permukaan bumi S² tanpa robekan atau distorsi kutub.</p>
  <h4>Poin bahasan</h4><p>S² kompak vs terbuka ℝ² tak kompak; kebutuhan minimal 2 peta stereografis.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena bola S² kompak sedangkan tidak ada himpunan terbuka tak kosong di ℝ² yang kompak, setiap atlas bagi permukaan bumi S² wajib memiliki minimal dua peta (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta homeomorfisma melestarikan kekompakan untuk langsung menolak keberadaan satu peta global tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta dunia Mercator harus memotong garis tanggal 180° dan tak pernah benar-benar memuat kutub utara/selatan — bukti nyata perlunya peta kedua (peta kutub)! Latihan: Berapa minimal banyaknya peta koordinat untuk menutupi permukaan planet berbentuk torus?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan topologis yang mudah dipahami bagi kartografi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.C–2.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira kendala peta bumi hanya soal distorsi luas, bukan ketidakmungkinan topologis satu peta global.</p>
  </details>
  <details>
  <summary><h3>C. Kasus grafik jaringan jalan (persimpangan sebagai titik gagal)</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — C. Kasus grafik jaringan jalan (persimpangan sebagai titik gagal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan jaringan rel kereta atau jalan kota sebagai ruang 1D lalu mengenali tepat titik-titik mana yang merusak sifat manifold.</p>
  <h4>Poin bahasan</h4><p>Jalur lingkar tunggal → S¹ (sah); jalur dengan percabangan T → gagal di wesel cabang!</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap jaringan rel atau pipa bercabang gagal menjadi 1-manifold tepat pada titik-titik simpul berderajat ≥ 3 (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung derajat (banyaknya ruas bertemu) di setiap simpul jaringan; derajat 1 (batas), derajat 2 (interior), derajat ≥ 3 (titik gagal!).</p>
  <h4>Contoh &amp; latihan</h4><p>Rute bus melingkar kota tanpa cabang adalah 1-manifold kompak (S¹); bila ditambah 1 jalur cabang ke bandara, titik percabangan menjadi berderajat 3 sehingga ruang bukan 1-manifold! Latihan: Jika sebuah rel kota hanya berbentuk huruf &#x27;P&#x27;, berapa titik batas dan berapa titik gagal manifoldnya?</p>
  <h4>Batas Cakupan</h4><p>Jembatan praktis menuju kajian kasus graf Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4.E dan Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik buntu (derajat 1) adalah titik gagal manifold (sebenarnya titik batas sah!).</p>
  </details>
  <details>
  <summary><h3>D. Kasus ruang garis lurus pada bidang (pengantar ℝP²)</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — D. Kasus ruang garis lurus pada bidang (pengantar ℝP²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat mengapa kumpulan seluruh garis lurus melalui titik asal di ℝ² membentuk manifold 1D ℝP¹ ≅ S¹, dan di ℝ³ membentuk ℝP².</p>
  <h4>Poin bahasan</h4><p>Garis melalui asal ditentukan oleh sudut θ ∈ [0, π) dengan 0 ∼ π → ℝP¹ ≅ S¹!</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan seluruh garis lurus yang melalui titik asal di ℝⁿ membentuk ruang proyektif nyata ℝP^{n−1}, suatu manifold kompak tanpa batas berdimensi n − 1 (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi setiap garis melalui asal dengan pasangan dua titik antipodal tempat ia memotong bola satuan S^{n−1}, sehingga langsung diperoleh S^{n−1}/{x ∼ −x} = ℝP^{n−1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Arah sumbu mata bor atau polarisasi cahaya linear (arah θ sama dengan θ + 180°!) hidup di dalam ℝP¹ ≅ S¹ (1-manifold kompak)! Latihan: Berapakah dimensi manifold dari seluruh garis lurus melalui titik asal di ruang ℝ⁴?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi optik dan geometri klasik dari ruang proyektif.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira orientasi garis polarisasi cahaya memiliki ruang konfigurasi [0, π] tanpa menempelkan 0 dan π.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat keputusan pemetaan dalam ringkasan empat baris</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — E. Mencatat keputusan pemetaan dalam ringkasan empat baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum identifikasi manifold satu skenario nyata dalam empat baris padat.</p>
  <h4>Poin bahasan</h4><p>Objek/Ruang, Model Manifold &amp; Dimensi, Batas ∂M &amp; Kompak, Atlas/Catatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan empat baris menjaga keterlacakan antara asumsi fisis skenario dengan sifat topologis manifold modelnya (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi empat butir: (1) Deskripsi sistem; (2) Manifold &amp; dimensi n; (3) ∂M &amp; status kompak; (4) Jumlah peta atau titik gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan robot 2 sendi putar | T² = S¹ × S¹ (2D) | ∂ = ∅, kompak | Atlas 4 peta produk. Latihan: Tulis ringkasan 4 baris serupa untuk silinder pejal vertikal terbatas D² × [0, H].</p>
  <h4>Batas Cakupan</h4><p>Standar komunikasi teknis ringkas.</p>
  <h4>Keterkaitan</h4><p>Penutup bagian pemodelan cerita.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan &#x27;manifold&#x27; tanpa menyebut dimensi n atau status batas ∂M.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir dimensi manifold</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi menghitung cepat dimensi sebuah manifold (derajat kebebasan) dari deskripsi parameter, produk, dan kendala persamaan.</p>
  <details>
  <summary><h3>A. Menghitung dimensi melalui jumlah parameter bebas</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — A. Menghitung dimensi melalui jumlah parameter bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan &#x27;derajat kebebasan&#x27; mekanis atau jumlah koordinat lokal menjadi dimensi manifold n.</p>
  <h4>Poin bahasan</h4><p>dim(M) = jumlah parameter bebas independen; S¹ (1), T² (2), ℝP³ (3).</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi sebuah manifold topologis tepat sama dengan banyaknya koordinat real bebas yang dibutuhkan untuk menentukan satu titik di dalam satu peta lokal (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: &#x27;Berapa banyak angka real independen yang harus saya beri agar posisi titik di sekitar p terkunci tunggal?&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Posisi dan arah pandang sebuah pesawat datar (x, y, θ) memerlukan 3 angka bebas → manifold 3D (ℝ² × S¹)! Latihan: Berapakah dimensi ruang konfigurasi 5 partikel bebas yang masing-masing bergerak di atas lingkaran S¹?</p>
  <h4>Batas Cakupan</h4><p>Heuristik tercepat bagi sains dan rekayasa.</p>
  <h4>Keterkaitan</h4><p>Dikonfirmasi ulang dengan uji gradien di 16.B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sudut θ sebagai 2 koordinat (cos θ, sin θ) tanpa mengurangkan 1 kendala x² + y² = 1.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung dimensi dari rumus &#x27;ambient minus kendala independen&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — B. Menghitung dimensi dari rumus &#x27;ambient minus kendala independen&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aturan dim(F⁻¹(c)) = N − k saat N variabel di ℝᴺ dibatasi k persamaan reguler yang saling bebas.</p>
  <h4>Poin bahasan</h4><p>S² ⊂ ℝ³: 3 − 1 = 2; kurva perpotongan 2 permukaan di ℝ³: 3 − 2 = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika F: U ⊆ ℝᴺ → ℝᵏ memiliki rank penuh k pada F⁻¹(c), maka dimensi manifold himpunan levelnya tepat sama dengan N − k (Guillemin dan Pollack, 1974, Bab 1, §4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyaknya variabel N di ruang ambient ℝᴺ dan kurangkan banyaknya persamaan kendala independen k.</p>
  <h4>Contoh &amp; latihan</h4><p>Perpotongan bola x² + y² + z² = 1 dan bidang z = 0,5 di ℝ³ mempunyai N = 3 dan k = 2 → dimensi 3 − 2 = 1 (lingkaran S¹)! Latihan: Taksir dimensi himpunan matriks ortogonal O(3) = {A ∈ ℝ⁹ : AᵀA = I} (perhatikan AᵀA simetris sehingga ada 6 persamaan independen!).</p>
  <h4>Batas Cakupan</h4><p>Aturan emas bagi ruang matriks dan fisika teoretis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7.B dengan grup Lie dasar (Buku 36).</p>
  <h4>Kesalahan umum</h4><p>Mengira AᵀA = I (matriks 3×3) memberi 9 kendala independen (padahal simetris → hanya 6!).</p>
  </details>
  <details>
  <summary><h3>C. Aturan dimensi untuk produk, jumlah terhubung, dan batas</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — C. Aturan dimensi untuk produk, jumlah terhubung, dan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tiga aturan aritmetika cepat: dim(M × N) = dim M + dim N, dim(M # N) = dim M, dan dim(∂M) = dim M − 1.</p>
  <h4>Poin bahasan</h4><p>Produk: jumlah; jumlah terhubung: tetap; batas: kurang 1; ruang penutup: tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi ruang penutup dan jumlah terhubung mempertahankan dimensi manifold, operasi produk menjumlahkan dimensi, dan pengambilan batas menurunkan dimensi sebesar satu (Lee, 2011, Bab 2 dan 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan langsung ketiga operasi dasar tanpa membangun peta baru dari awal.</p>
  <h4>Contoh &amp; latihan</h4><p>dim(S¹ × S² × T²) = 1 + 2 + 2 = 5; dim(∂(D³ × [0, 1])) = (3 + 1) − 1 = 3! Latihan: Hitung dimensi dari batas manifold (T² # K) × [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Aritmetika dimensi yang wajib dikuasai.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada Buku 35–37.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah terhubung dua torus T² # T² berdimensi 2 + 2 = 4 (tetap 2!).</p>
  </details>
  <details>
  <summary><h3>D. Mengapa dimensi adalah invarian topologis (uji tidak homeomorfik)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — D. Mengapa dimensi adalah invarian topologis (uji tidak homeomorfik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa dua manifold dengan dimensi berbeda (m ≠ n) tidak pernah mungkin homeomorfik.</p>
  <h4>Poin bahasan</h4><p>Invariansi dimensi dari homologi lokal Buku 32; contoh ℝ² ≇ ℝ³, S² ≇ S³.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika M adalah m-manifold tak kosong dan N adalah n-manifold tak kosong dengan m ≠ n, maka M tidak mungkin homeomorfik terhadap N (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dimensi masing-masing ruang; bila berbeda, langsung simpulkan tidak homeomorfik tanpa menghitung grup homologi atau π₁.</p>
  <h4>Contoh &amp; latihan</h4><p>S³ dan ℝP² sama-sama kompak dan terhubung, namun dim(S³) = 3 ≠ 2 = dim(ℝP²) → langsung mustahil homeomorfik! Latihan: Jelaskan mengapa S¹ × S¹ tidak mungkin homeomorfik terhadap S³.</p>
  <h4>Batas Cakupan</h4><p>Alat eliminasi paling murah.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.C dan Buku 32 Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan T² ≇ S³ memakai π₁ atau Euler padahal beda dimensi sudah cukup.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menaksir dimensi lima ruang majemuk</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — E. Latihan menaksir dimensi lima ruang majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dimensi serta status batas bagi lima ruang: S² × [0, 1], ∂(D⁴), ℝP² × S¹, {(x, y, z) : x²+y²+z²=1, x+y+z=0}, dan S¹ ⊔ S¹.</p>
  <h4>Poin bahasan</h4><p>Lima taksiran cepat; verifikasi aturan aritmetika 16.A–16.C.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan taksiran dimensi memperkuat intuisi parameter bebas, kendala reguler, dan batas manifold (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dimensi n dan satu kata status (tanpa batas / berbatas) untuk tiap ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci: S² × [0, 1] → 3D berbatas; ∂(D⁴) = S³ → 3D tanpa batas; ℝP² × S¹ → 3D tanpa batas; irisan bola &amp; bidang → 1D tanpa batas; S¹ ⊔ S¹ → 1D tanpa batas! Latihan: Hitung dimensi bagi produk ℂP² × ∂(D² × [0, 1]).</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis penaksiran.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis dim(∂(D⁴)) = 4 alih-alih 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Manifold dan geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan jembatan dari manifold topologis (Buku 34) menuju klasifikasi permukaan (Buku 29), manifold diferensial, serta menyiapkan kajian kasus graf Bab 18.</p>
  <details>
  <summary><h3>A. Dari manifold topologis ke manifold mulus (C^∞)</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — A. Dari manifold topologis ke manifold mulus (C^∞).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami secara ringkas satu tambahan syarat yang mengubah manifold topologis menjadi manifold diferensial: seluruh peta transisi τ_{βα} wajib C^∞.</p>
  <h4>Poin bahasan</h4><p>Struktur halus (smooth structure); peta transisi terdiferensial; batas cakupan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah manifold mulus adalah manifold topologis yang dilengkapi atlas sehingga seluruh fungsi transisi φ_β ∘ φ_α⁻¹ terdiferensial tak hingga kali (C^∞) (Lee, 2011, Bab 1–2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan satu baris syarat pada definisi Bab 2.B: bukan hanya homeomorfisma, melainkan difeomorfisma C^∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Baik peta stereografis pada S¹ (u ↦ 1/u) maupun pada S² (u ↦ u/‖u‖²) sudah otomatis C^∞, sehingga atlas stereografis langsung menjadikan S¹ dan S² manifold mulus! Latihan: Mengapa grafik y = |x| merupakan 1-manifold topologis sah tetapi gagal mulus pada peta proyeksi biasa?</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar ringan; geometri diferensial menjadi milik cabang Geometri.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap manifold topologis selalu hanya memiliki satu struktur mulus (pada dimensi ≥ 4 bisa eksotik!).</p>
  </details>
  <details>
  <summary><h3>B. Peran manifold dalam klasifikasi permukaan kompak Buku 29</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — B. Peran manifold dalam klasifikasi permukaan kompak Buku 29.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa seluruh klasifikasi permukaan kompak tertutup (S², Σ_g, N_h) di Buku 29 tepat merupakan klasifikasi 2-manifold kompak tanpa batas.</p>
  <h4>Poin bahasan</h4><p>Dimensi 1: 4 kelas (Buku 34); Dimensi 2 kompak tanpa batas: S², Σ_g, N_h (Buku 29).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi 1-manifold terhubung pada Buku 34 merupakan langkah pertama sebelum klasifikasi permukaan kompak 2-dimensi pada Buku 29 (Lee, 2011, Bab 5–6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kompleksitas: di dimensi 1 cukup 2 invarian (kompak, |∂M|); di dimensi 2 kompak tanpa batas butuh orientabilitas dan karakteristik Euler χ!</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar seluruh 2-manifold kompak terhubung tanpa batas: S² (χ=2), T² (χ=0), Σ_g (χ=2−2g), ℝP² (χ=1), K (χ=0), dan N_h (χ=2−h)! Latihan: Mengapa di dimensi 3 ke atas klasifikasi menjadi jauh lebih rumit daripada dimensi 1 dan 2?</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan kembali Buku 34 dengan Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peta besar seluruh seri Topologi.</p>
  <h4>Kesalahan umum</h4><p>Mengira 2-manifold kompak tanpa batas hanya terdiri dari bola dan torus saja (lupa non-orientabel!).</p>
  </details>
  <details>
  <summary><h3>C. Peran manifold dalam grup topologis dan grup Lie (pengantar Buku 36)</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — C. Peran manifold dalam grup topologis dan grup Lie (pengantar Buku 36).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa grup yang sekaligus merupakan manifold (seperti S¹, T², SO(2), SO(3)) melahirkan grup Lie yang sangat indah.</p>
  <h4>Poin bahasan</h4><p>S¹ = U(1); perkalian kontinu; sifat homogen (setiap titik tampak identik).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah grup topologis yang struktur dasarnya adalah manifold mulus disebut grup Lie; contoh paling sederhana adalah lingkaran S¹ dan torus Tⁿ (Lee, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek bahwa ruang G adalah manifold (misal S¹) dan operasi perkalian serta inversnya kontinu (misal e^{iα} · e^{iβ} = e^{i(α+β)}).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹ = {z ∈ ℂ : |z| = 1}, karena perkalian bilangan kompleks kontinu dan S¹ adalah 1-manifold kompak, S¹ otomatis menjadi grup topologis sekaligus grup Lie! Latihan: Mengapa tidak ada satu pun permukaan tertutup Σ_g (g ≥ 2) yang dapat menjadi grup topologis (petunjuk: medan vektor tak nol / χ = 0)?</p>
  <h4>Batas Cakupan</h4><p>Jembatan ringan menuju Buku 36 (Grup Topologis).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumpun 08 (Buku 34 → 35 → 36).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap manifold kompak pasti dapat diberi struktur grup kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpan ringkasan tiga tahap belajar manifold</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — D. Menyimpan ringkasan tiga tahap belajar manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum alur penguasaan Buku 34: (1) uji definisi &amp; batas, (2) bangun atlas &amp; peta transisi, (3) klasifikasi dimensi 1.</p>
  <h4>Poin bahasan</h4><p>Tiga pilar utama Buku 34; kesiapan menuju studi lanjut.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pilar dasar — syarat definisi, konstruksi atlas/transisi, dan klasifikasi 1D — menjadi modal baku bagi seluruh cabang geometri dan fisika matematis modern (Lee, 2011, Bab 2–5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist 3 langkah setiap kali bertemu ruang baru: cek lokal ℝⁿ/ℍⁿ → cek T₂ &amp; C₂ → hitung dimensi &amp; ∂M.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh alur lengkap: saat bertemu ℝP¹, kita cek lokal ℝ¹ (2 peta), T₂ dan C₂ (dari atlas berhingga), lalu menyimpulkan 1-manifold kompak tanpa batas → pasti homeomorfik ke S¹! Latihan: Terapkan alur 3 langkah tersebut pada himpunan {z ∈ ℂ : 1 ≤ |z| ≤ 2}.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan akhir sebelum kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyebut nama klasifikasi tanpa memverifikasi syarat T₂ dan C₂ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan kajian kasus manifold dimensi satu dari graf Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — E. Menyiapkan kajian kasus manifold dimensi satu dari graf Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan empat graf berhingga (lintasan P₄, siklus C₅, bintang K₁,₃, dan graf bentuk &#x27;P&#x27;) untuk diaudit penuh sebagai 1-manifold pada Bab 18.</p>
  <h4>Poin bahasan</h4><p>P₄ (4 simpul berantai), C₅ (5 simpul melingkar), K₁,₃ (huruf Y), dan graf &#x27;P&#x27; (siklus + ekor).</p>
  <h4>Definisi &amp; notasi</h4><p>Kajian kasus keempat graf terhubung ini memperlihatkan secara gamblang bagaimana derajat setiap simpul graf sepenuhnya menentukan status 1-manifold dan klasifikasinya (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan lima kolom audit: (1) Banyaknya simpul &amp; derajat; (2) Titik gagal (deg ≥ 3); (3) Titik batas (deg = 1); (4) Status 1-manifold; (5) Kelas klasifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji awal cepat: pada lintasan P₄ derajat simpulnya adalah (1, 2, 2, 1) → lulus 1-manifold dengan 2 titik batas! Pada bintang K₁,₃ ada simpul berderajat 3 → gagal! Latihan: Prediksikan status 1-manifold untuk graf siklus berjumlah n simpul (C_n) dan graf pohon terhubung tanpa cabang.</p>
  <h4>Batas Cakupan</h4><p>Transisi langsung ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Agenda penutup terukur Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap graf berhingga yang terhubung pasti merupakan 1-manifold.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus manifold dimensi satu dari graf</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengaudit secara tuntas empat graf terhubung (P₄, C₅, K₁,₃, dan graf &#x27;P&#x27;) memakai definisi manifold berbatas dan Teorema Klasifikasi 1-Manifold.</p>
  <details>
  <summary><h3>A. Audit graf lintasan P₄ dan graf siklus C₅</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — A. Audit graf lintasan P₄ dan graf siklus C₅.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa P₄ merupakan 1-manifold kompak berbatas (≅ [0, 1]) dan C₅ merupakan 1-manifold kompak tanpa batas (≅ S¹).</p>
  <h4>Poin bahasan</h4><p>P₄: derajat (1, 2, 2, 1) → |∂| = 2 → [0, 1]; C₅: derajat (2, 2, 2, 2, 2) → |∂| = 0 → S¹.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap graf terhubung berhingga yang seluruh simpulnya berderajat ≤ 2 adalah 1-manifold kompak: homeomorfik ke [0, 1] bila memuat simpul berderajat 1, dan ke S¹ bila seluruh simpul berderajat 2 (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa derajat seluruh simpul: derajat 2 punya lingkungan terbuka ≅ (−1, 1); derajat 1 punya lingkungan terbuka relatif ≅ [0, 1); keduanya T₂ dan C₂ (subruang ℝ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P₄ (tiga segmen [0, 1] berantai): seluruh titik dalam dan 2 simpul tengah lokal ℝ¹, sedangkan 2 simpul ujung lokal ℍ¹ → kompak dengan |∂| = 2 → oleh klasifikasi Bab 6 tepat homeomorfik ke [0, 1]! Pada C₅: seluruh 5 simpul berderajat 2 → kompak tanpa batas → tepat homeomorfik ke S¹! Latihan: Verifikasi bahwa setiap graf lintasan P_k (k ≥ 2) homeomorfik ke [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Tahap 1 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3.B, 4.C, dan 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik simpul tengah P₄ (berderajat 2) gagal lokal ℝ¹ karena menyambungkan dua ruas garis.</p>
  </details>
  <details>
  <summary><h3>B. Audit graf bintang K₁,₃ (huruf Y) dan uji cabang lokal</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — B. Audit graf bintang K₁,₃ (huruf Y) dan uji cabang lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa K₁,₃ bukan 1-manifold akibat simpul pusat p berderajat 3 meski seluruh simpul tepi berderajat 1 lulus lokal ℍ¹.</p>
  <h4>Poin bahasan</h4><p>Derajat simpul (3, 1, 1, 1); lingkungan U \ {p} terpecah menjadi 3 komponen; gagal lokal ℝ¹ maupun ℍ¹.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf bintang K₁,₃, membuang titik pusat p dari sembarang lingkungan terbuka terhubung U memecah U \ {p} menjadi 3 komponen terhubung, menyangkal lokal ℝ¹ (2 komponen) dan lokal ℍ¹ (1 komponen) (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil lingkungan kecil U memuat p yang tak menyentuh ujung daun, buang p, lalu hitung tepat banyaknya komponen terhubung (3).</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun K₁,₃ kompak, Hausdorff, dan second-countable, keberadaan tepat satu simpul berderajat 3 langsung menggugurkannya sebagai 1-manifold! Latihan: Buktikan bahwa K₁,₃ juga tetap bukan 1-manifold bila satu daunnya diperpanjang menjadi sinar tak terbatas [0, ∞).</p>
  <h4>Batas Cakupan</h4><p>Tahap 2 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4.E dan Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyebut 3 simpul ujung K₁,₃ sebagai &#x27;batas manifold&#x27; padahal ruangnya sendiri bukan manifold.</p>
  </details>
  <details>
  <summary><h3>C. Audit graf &#x27;P&#x27; (siklus C₃ ditempeli satu ekor)</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — C. Audit graf &#x27;P&#x27; (siklus C₃ ditempeli satu ekor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa graf &#x27;P&#x27; gagal menjadi 1-manifold tepat di satu titik sambung (derajat 3), sekaligus melihat cara memperbaikinya (membuang titik sambung!).</p>
  <h4>Poin bahasan</h4><p>Derajat (3, 2, 2, 1); gagal lokal ℝ¹ di titik sambung; setelah titik sambung dibuang → 2 komponen ≅ ℝ ⊔ [0, ∞)!</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu titik singular berderajat 3 dibuang dari graf &#x27;P&#x27;, sisa ruangnya terpecah menjadi dua komponen terhubung yang masing-masing sah sebagai 1-manifold (ℝ dan [0, ∞)) (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan (1) titik sambung berderajat 3 gagal lokal ℝ¹/ℍ¹; (2) buang titik sambung tersebut, lalu identifikasi kedua komponen yang tersisa memakai klasifikasi Bab 6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf &#x27;P&#x27;: membuang titik sambung v langsung membuka lingkaran menjadi busur terbuka (≅ ℝ) dan memutus ekor menjadi selang setengah tertutup (≅ [0, ∞)) — keduanya langsung lulus 1-manifold! Latihan: Apa dua komponen 1-manifold yang tersisa bila titik persimpangan pusat dibuang dari figur delapan S¹ ∨ S¹?</p>
  <h4>Batas Cakupan</h4><p>Tahap 3 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4.D, Bab 6.A, dan Bab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa membuang titik sambung dari graf &#x27;P&#x27; meninggalkan dua selang tertutup [0, 1] (seharusnya terbuka di ujung yang dibuang!).</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan perbandingan akhir satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — D. Menyusun laporan perbandingan akhir satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh hasil audit graf P₄, C₅, K₁,₃, dan graf &#x27;P&#x27; ke dalam satu tabel lima kolom lengkap.</p>
  <h4>Poin bahasan</h4><p>Tabel 4 baris × 5 kolom; syarat mudah graf terhubung: max_v deg(v) ≤ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan tabular menegaskan kriteria satu baris: sebuah graf terhubung berhingga adalah 1-manifold (mungkin berbatas) jika dan hanya jika derajat maksimum semua simpulnya ≤ 2 (Lee, 2011, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin seluruh data derajat, titik batas, titik gagal, status, dan kelas dari 18.A–18.C ke satu tabel seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci tabel: P₄ → max deg 2 (|∂|=2) → Ya ≅ [0, 1]; C₅ → max deg 2 (|∂|=0) → Ya ≅ S¹; K₁,₃ → max deg 3 → Tidak (1 titik gagal); &#x27;P&#x27; → max deg 3 → Tidak (sisa pasca-buang: ℝ ⊔ [0, ∞))! Latihan: Verifikasi kriteria max deg ≤ 2 tersebut untuk satu titik tunggal terisolasi (K₁) sebagai 0-manifold.</p>
  <h4>Batas Cakupan</h4><p>Laporan penutup satu halaman kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mengira graf terhubung tanpa siklus (pohon) selalu merupakan 1-manifold (hanya benar bila pohon berupa lintasan P_k!).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi akhir dan jembatan ke Buku 35</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — E. Verifikasi akhir dan jembatan ke Buku 35.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh kompetensi manifold topologis, atlas, batas, dan klasifikasi 1D telah tuntas serta memberi pratinjau menuju kompleks simplicial atau buku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Checklist 3 butir akhir; rangkuman definisi + atlas + klasifikasi 1D; pratinjau ruang lanjut.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh pemahaman tentang peta lokal, manifold berbatas, dan invariansi dimensi pada Buku 34 menjadi fondasi langsung bagi struktur triangulasi simplicial dan topik geometri/topologi lanjut pada Buku 35 dan seterusnya (Lee, 2011, Bab 2–5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa akhir: (1) uji lokal ℝⁿ/ℍⁿ, T₂, dan C₂ secara terpisah; (2) bangun atlas &amp; peta transisi; (3) klasifikasikan 1-manifold terhubung memakai kompak dan |∂M|.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan ke buku selanjutnya: dengan bekal definisi manifold topologis (Buku 34) dan homologi seluler (Buku 33), Anda siap mempelajari bagaimana manifold direpresentasikan secara kombinatorial melalui kompleks simplicial dan triangulasi pada Buku 35! Latihan: Sebutkan dua sifat topologis yang otomatis dimiliki setiap manifold topologis berkat syarat Hausdorff dan second-countable.</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 34 langsung ke kelanjutan rumpun 08 (Manifold Topologis dan Grup Topologis).</p>
  <h4>Kesalahan umum</h4><p>Lupa menguasai syarat atlas kontinu sebelum melompat ke teori manifold diferensial atau triangulasi.</p>
  </details>
</details>
