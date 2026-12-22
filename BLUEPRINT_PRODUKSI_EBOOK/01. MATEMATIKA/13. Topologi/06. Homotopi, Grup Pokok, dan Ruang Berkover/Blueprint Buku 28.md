<h1>Aplikasi Grup Pokok: Teorema Dasar Polinomial, Borsuk-Ulam, dan Titik Tetap</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> aplikasi grup pokok π₁(S¹) ≅ ℤ untuk Teorema Non-Retraksi D² → S¹, Teorema Dasar Aljabar (beserta kestabilan dan faktorisasi polinomial), Teorema Titik Tetap Brouwer dimensi 2 (beserta variasi domain cembung, Perron–Frobenius 3×3, permainan simetris 3-strategi, dan Poincaré–Miranda 2D), medan vektor planar dan Teorema Bola Berbulu S², serta Teorema Borsuk–Ulam untuk S¹ dan S² (beserta ℝP², Lusternik–Schnirelmann, Ham Sandwich 2D, kalung, dan pengantar metode kombinatorial). Konstruksi dasar homotopi dan ruang berkover dirujuk sebagai prasyarat dari Buku 24–27; klasifikasi permukaan dan homologi umum (dimensi tinggi n ≥ 3) diserahkan ke Buku 29–33.</p>

<p><strong>Catatan Produksi:</strong> 19 bab, 96 subbab (18 bab × 5 subbab + Bab 19 × 6 subbab), seluruh subbab memuat 8 label Brief berurutan sesuai standar produksi, 6 sumber otoritatif primer terverifikasi [S1]–[S6], serta seluruh notasi dan perbandingan numerik dibersihkan agar lolos validator HTML/XML tanpa galat.</p>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
<li><strong>[S1]</strong> Hatcher, A. (2002). <em>Algebraic Topology</em>. Cambridge University Press. ISBN 978-0-521-79540-1 (Bab 1: The Fundamental Group, §1.1–1.3, teorema retraksi, FTA, Brouwer, dan Borsuk–Ulam).</li>
<li><strong>[S2]</strong> Munkres, J. R. (2000). <em>Topology</em> (ed. 2). Prentice Hall. ISBN 0-13-181629-2 (§55 Retractions and Fixed Points, §56 The Fundamental Theorem of Algebra, §57 The Borsuk-Ulam Theorem).</li>
<li><strong>[S3]</strong> Massey, W. S. (1991). <em>A Basic Course in Algebraic Topology</em> (GTM 127). Springer-Verlag. ISBN 0-387-97450-X (Bab II §6 Brouwer Fixed-Point Theorem in Dimension 2; Bab V §9 Borsuk–Ulam Theorem for S²).</li>
<li><strong>[S4]</strong> Matoušek, J. (2003). <em>Using the Borsuk–Ulam Theorem: Lectures on Topological Methods in Combinatorics and Geometry</em> (Universitext). Springer-Verlag. ISBN 978-3-540-00362-5 (formulasi ekuivalen Borsuk–Ulam, teorema ham sandwich, dan aplikasi kombinatorial).</li>
<li><strong>[S5]</strong> Lee, J. M. (2011). <em>Introduction to Topological Manifolds</em> (ed. 2, GTM 202). Springer. ISBN 978-1-4419-7939-1 (Bab 7–11: grup pokok, ruang berkover, derajat pemetaan S¹ → S¹, dan aplikasi klasik).</li>
<li><strong>[S6]</strong> Maunder, C. R. F. (1980; cetak ulang Dover 1996). <em>Algebraic Topology</em>. Cambridge University Press / Dover. ISBN 0-486-69131-4 (homotopi, indeks lilitan, dan argumen titik tetap).</li>
</ul>

<details>
<summary><h2>Bab 1: Kerangka Aplikasi Grup Pokok dan Bilangan Lilit</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka merumuskan bagaimana isomorfisme π₁(S¹, 1) ≅ ℤ dan sifat pengangkatan pada ruang berkover p: ℝ → S¹ diubah menjadi alat pembuktian non-eksistensi dan eksistensi klasik. Fokus diletakkan pada arsitektur logis tiga teorema puncak buku ini tanpa mengulang konstruksi grup pokok dari Buku 24–26.</p>
  <details>
  <summary><h3>A. Peta Bukti Berbasis Grup Pokok</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan sifat fungsional π₁ dengan pola pembuktian kontradiksi pada S¹, D², dan S².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rantai implikasi dari sifat funktorial π₁ menuju teorema retraksi, Teorema Dasar Aljabar, Brouwer dimensi 2, dan Borsuk–Ulam dimensi 2 [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tiga pola argumen utama: ketidakmungkinan retraksi dari D² ke S¹, pengaitan homomorfisme π₁(S¹) → π₁(S¹) dengan derajat lilit, serta pengangkatan pemetaan ganjil melalui ruang berkover ganda. Perbandingan peran prasyarat dari Buku 24–27 dengan sasaran aplikasi Buku 28.</p>
  <h4>Definisi &amp; notasi</h4><p>Funktor π₁ memetakan ruang bertitik dasar (X, x₀) ke grup π₁(X, x₀) dan pemetaan kontinu f: (X, x₀) → (Y, y₀) ke homomorfisme f*: π₁(X, x₀) → π₁(Y, y₀) [S1]. Notasi identitas (id_X)* = id_{π₁(X,x₀)} dan (g ∘ f)* = g* ∘ f*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi kontradiksi standar: andaikan objek kontinu terlarang F ada, faktorisasikan id_{S¹} = F ∘ i, lalu terapkan π₁ untuk memperoleh 1_ℤ = F* ∘ i* melalui grup trivial {0} atau subgrup berparitas berlawanan. Verifikasi bahwa setiap pemetaan mempertahankan titik dasar atau menggunakan isomorfisme perubahan lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan tidak ada pemetaan kontinu F: D² → S¹ dengan F(z) = z³ untuk semua z ∈ S¹. Latihan: susun diagram komutatif untuk menguji apakah F: D² → S¹ dengan F(e^{iθ}) = e^{i·0} dapat dikesampingkan dengan π₁.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang konstruksi kelas homotopi lintasan atau bukti formal eksistensi ruang berkover universal ℝ → S¹ yang telah dibahas pada Buku 24–26.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan seluruh Bab 2–19; memanfaatkan hasil dasar π₁(S¹) ≅ ℤ dari Buku 25 dan sifat pengangkatan lintasan dari Buku 26.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat kontinu pada pemetaan F atau lupa menyamakan titik dasar sebelum menyusun identitas (g ∘ f)* = g* ∘ f*.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Lilit dan Pengangkatan Lintasan Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derajat lintasan tertutup di S¹ secara operasional melalui pengangkatan ke ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan bilangan lilit W(γ) dari lintasan tertutup γ: [0, 1] → S¹ dan membuktikan ketunggalan nilai bulatnya [S2][S5].</p>
  <h4>Poin bahasan</h4><p>Pengangkatan unik γ̃: [0, 1] → ℝ untuk γ: [0, 1] → S¹ dengan p(t) = e^{2πit}. Ketergantungan nilai γ̃(1) − γ̃(0) terhadap pilihan titik awal γ̃(0). Sifat aditif bilangan lilit terhadap konkatenasi lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta berkover standar p: ℝ → S¹, p(t) = (cos 2πt, sin 2πt) = e^{2πit} [S2]. Bilangan lilit (winding number) didefinisikan sebagai deg(γ) = γ̃(1) − γ̃(0) ∈ ℤ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan γ(0) = γ(1); (2) pilih t₀ ∈ ℝ dengan p(t₀) = γ(0); (3) bangun γ̃ kontinu dengan γ̃(0) = t₀ dan p ∘ γ̃ = γ; (4) evaluasi W = γ̃(1) − γ̃(0). Untuk γ(s) = e^{2πi·k·s}, γ̃(s) = k·s sehingga W = k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan γ₁(s) = e^{6πis} memiliki γ̃₁(s) = 3s sehingga W(γ₁) = 3; lintasan balik γ₂(s) = e^{−4πis} memberi W(γ₂) = −2. Latihan: hitung bilangan lilit lintasan gabungan γ₁ * γ₂ dan verifikasi hasilnya 3 + (−2) = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas lintasan di S¹ dan ℝ² \ {0} lewat proyeksi radial z/|z|; integral garis kompleks (1/(2πi))∫ d z/z hanya disebut sebagai jembatan ke analisis kompleks.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi Bab 2 (derajat pemetaan lingkaran) dan Bab 5–6 (homotopi keluarga lingkaran pada polinomial).</p>
  <h4>Kesalahan umum</h4><p>Menulis γ̃(1) − γ̃(0) tanpa menjamin γ(0) = γ(1), sehingga menghasilkan bilangan real bukan bulat.</p>
  </details>
  <details>
  <summary><h3>C. Invariansi Homotopi Derajat Lilit</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dua lintasan tertutup di S¹ homotopik jika dan hanya jika bilangan lilitnya sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teorema pengangkatan homotopi untuk menyimpulkan kekekalan bilangan lilit sepanjang deformasi kontinu [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Homotopi bebas antar-lintasan tertutup H: [0, 1] × [0, 1] → S¹ dengan H(0, t) = H(1, t). Pengangkatan H̃: [0, 1] × [0, 1] → ℝ. Kontinuitas fungsi integer t ↦ H̃(1, t) − H̃(0, t).</p>
  <h4>Definisi &amp; notasi</h4><p>H: I × I → S¹ adalah homotopi lintasan tertutup (free loop homotopy) jika H(0, t) = H(1, t) untuk semua t ∈ I [S1]. Bilangan lilit lintasan pada waktu t adalah d(t) = H̃(1, t) − H̃(0, t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bukti: angkat H menjadi H̃ kontinu di ℝ; karena p(H̃(1, t)) = H(1, t) = H(0, t) = p(H̃(0, t)), maka d(t) ∈ ℤ; karena [0, 1] terhubung dan d kontinu, d(t) konstan, sehingga d(0) = d(1). Akibatnya, jika γ₀ nol-homotopik (d(0) = 0), maka d(1) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: deformasi γ_t(s) = e^{4πis} + 0,5·t untuk t ∈ [0, 1] tidak pernah menyentuh titik asal 0 karena |e^{4πis} + 0,5t| ≥ 1 − 0,5 = 0,5 &gt; 0, sehingga bilangan lilitnya konstan W = 2. Latihan: uji secara aljabar apakah keluarga γ_t(s) = e^{2πis} + t·e^{−2πis} untuk t ∈ [0, 0,8] menjaga W = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji kelas homotopi bebas pada ruang non-abelian umum (yang bergantung pada kelas konjugasi π₁).</p>
  <h4>Keterkaitan</h4><p>Sifat d(0) = d(1) menjadi mesin utama pembuktian Teorema Dasar Aljabar di Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua lintasan homotopik di ℂ selalu tetap homotopik di ℂ \ {0}; setiap deformasi wajib terbukti menghindari titik 0.</p>
  </details>
  <details>
  <summary><h3>D. Invariansi Terhadap Proyeksi Radial ke Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Mengubah lintasan di ℝ² \ {0} menjadi lintasan di S¹ tanpa mengubah bilangan lilit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan retraksi deformasi r: ℝ² \ {0} → S¹, r(z) = z/|z|, untuk memindahkan perhitungan grup pokok dari bidang berlubang ke lingkaran [S1].</p>
  <h4>Poin bahasan</h4><p>Rumus retraksi deformasi H(z, t) = (1 − t)z + t(z/|z|). Pembuktian H(z, t) ≠ 0 untuk semua z ≠ 0 dan t ∈ [0, 1]. Ekuivalensi π₁(ℝ² \ {0}, 1) ≅ π₁(S¹, 1) ≅ ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Retraksi deformasi kuat r: ℝ² \ {0} → S¹ dengan inklusi i: S¹ ↪ ℝ² \ {0} memenuhi r ∘ i = id_{S¹} dan i ∘ r ≃ id_{ℝ²\{0}} rel S¹ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi H(z, t) ≠ 0: tulis H(z, t) = ((1 − t) + t/|z|)·z. Karena (1 − t) ≥ 0, t/|z| ≥ 0, dan keduanya tidak mungkin nol serentak di t ∈ [0, 1], koefisien skalar selalu positif tegas sehingga H(z, t) ≠ 0. Maka W_0(γ) := W(γ/|γ|).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan elips γ(s) = (3 cos 2πs, 2 sin 2πs) di ℝ² \ {0} memiliki proyeksi radial r(γ(s)) homotopik ke (cos 2πs, sin 2πs) karena keduanya berada pada kuadran yang sama di setiap s, sehingga W_0(γ) = 1. Latihan: tunjukkan elips tergeser (5 + 2 cos 2πs, sin 2πs) memiliki W_0 = 0 dengan meretraksinya ke titik (5, 0).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada satu lubang tunggal di ℝ² (titik 0 atau z₀); kasus bidang dengan k ≥ 2 lubang diserahkan ke teori grup bebas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Digunakan terus-menerus pada analisis polinomial p(z) pada lingkaran |z| = R di Bab 5–7 dan analisis medan vektor di Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Menulis r(γ(s)) untuk lintasan yang sempat melewati z = 0; pembagian |z| tidak terdefinisi di titik nol.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Homotopi Lintasan Berbasis Dominasi Modulus</h3></summary>
  <p><strong>Catatan:</strong> Menyusun versi topologis dari Prinsip Rouché untuk membandingkan bilangan lilit dua lintasan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema dominasi: jika |f(s) − g(s)| &lt; |f(s)| untuk semua s ∈ S¹, maka f dan g tidak nol dan memiliki bilangan lilit sama [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Homotopi garis lurus H(s, t) = (1 − t)f(s) + t·g(s) = f(s) + t(g(s) − f(s)). Ketaksamaan segitiga terbalik untuk mencegah H(s, t) = 0. Perbandingan langsung dengan syarat klasik |g(s)| &lt; |f(s)| pada suku dominan polinomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan f, g: S¹ → ℂ kontinu. Syarat dominasi ketat: modulus selisih |f(s) − g(s)| kurang dari |f(s)| untuk setiap s ∈ S¹ (ekuivalen, segmen lurus antara f(s) dan g(s) tidak memuat 0), menurut [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: |H(s, t)| = |f(s) + t(g(s) − f(s))| ≥ |f(s)| − t|g(s) − f(s)| ≥ |f(s)| − |g(s) − f(s)| &gt; 0 untuk seluruh t ∈ [0, 1]. Karena H tidak pernah bernilai 0, maka W_0(f) = W_0(g). Akibat khusus: bila |h(s)| &lt; |f(s)|, ambil g = f + h sehingga W_0(f + h) = W_0(f).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z³ + 2z + 1 pada lingkaran |z| = 3, ambil f(z) = z³ dan h(z) = 2z + 1. Maka |f(z)| = 27 dan |h(z)| ≤ 2(3) + 1 = 7 &lt; 27, sehingga W_0(p|_{|z|=3}) = W_0(z³) = 3. Latihan: tentukan jari-jari bulat R terkecil agar |z⁴| mengalahkan |−3z³ + 5z − 2| pada |z| = R.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fungsi kontinu tanpa menuntut sifat holomorfik atau keterdiferensialan kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama menuju bukti Teorema Dasar Aljabar (Bab 5) dan estimasi lokasi akar pada cakram (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ketaksamaan lemah ≤ alih-alih &lt;; ketika |h(s)| = |f(s)| dapat terjadi f(s) + h(s) = 0 dan bilangan lilit tidak terdefinisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Derajat Pemetaan Lingkaran dan Sifat Aljabarnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan kalkulus derajat untuk pemetaan kontinu f: S¹ → S¹ melalui homomorfisme induksi f*: π₁(S¹) → π₁(S¹). Seluruh sifat komposisi, paritas, dan perluasan ke cakram D² disiapkan untuk pembuktian Borsuk–Ulam dan Brouwer.</p>
  <details>
  <summary><h3>A. Definisi Derajat Melalui Homomorfisme π₁</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan setiap pemetaan kontinu f: S¹ → S¹ dengan satu bilangan bulat deg(f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deg(f) dari f*: π₁(S¹, 1) → π₁(S¹, f(1)) dan membuktikan kebebasannya terhadap pemilihan titik dasar [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Isomorfisme baku Φ: ℤ → π₁(S¹, 1), Φ(k) = [ω_k] dengan ω_k(s) = e^{2πiks}. Identifikasi π₁(S¹, f(1)) ≅ ℤ melalui translasi rotasi R_{f(1)⁻¹}. Rumus f*(1) = d·1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f: S¹ → S¹ kontinu, derajat deg(f) ∈ ℤ adalah bilangan bulat unik sedemikian sehingga lintasan s ↦ f(e^{2πis}) memiliki bilangan lilit deg(f) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: tulis γ(s) = f(e^{2πis}), angkat menjadi γ̃: [0, 1] → ℝ, lalu deg(f) = γ̃(1) − γ̃(0). Tidak tergantung pada pilihan rotasi karena rotasi c·z pada S¹ hanya menggeser γ̃(s) sebesar konstanta arg(c)/(2π), yang saling meniadakan dalam γ̃(1) − γ̃(0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f_n(z) = z^n memberi γ(s) = e^{2πins}, γ̃(s) = ns, sehingga deg(f_n) = n. Peta konjugasi c(z) = z̄ memberi γ(s) = e^{−2πis}, sehingga deg(c) = −1. Latihan: hitung derajat f(e^{2πis}) = e^{2πi(2s + sin(2πs)/(4π))}.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada derajat S¹ → S¹ menggunakan π₁; derajat umum S^n → S^n via homologi H_n(S^n) dibahas pada buku homologi (Buku 31–33).</p>
  <h4>Keterkaitan</h4><p>Memakai hasil bilangan lilit dari Bab 1 dan menopang teorema perluasan ke cakram di Bab 2.D serta Borsuk–Ulam di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira peta konstan memiliki derajat 1; peta konstan f(z) = z₀ selalu memiliki deg(f) = 0.</p>
  </details>
  <details>
  <summary><h3>B. Derajat Komposisi dan Peta Homotopik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat multiplikatif deg(g ∘ f) = deg(g)·deg(f) dan invariansi homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan funktorialitas π₁ untuk menghitung derajat komposisi dan memverifikasi kapan dua pemetaan lingkaran saling homotopik [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Bukti deg(g ∘ f) = deg(g)·deg(f). Klasifikasi kelas homotopi [S¹, S¹] ≅ ℤ (teorema Hopf dimensi 1). Konsekuensi untuk homeomorfisme S¹ → S¹: hanya deg = +1 atau −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua pemetaan f, g: S¹ → S¹ dikatakan homotopik (f ≃ g) bila ada H: S¹ × [0, 1] → S¹ kontinu dengan H(z, 0) = f(z) dan H(z, 1) = g(z) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti multiplikatif: (g ∘ f)* = g* ∘ f*. Bila f*(m) = d_f·m dan g*(m) = d_g·m, maka (g ∘ f)*(1) = g*(d_f) = d_g·d_f. Bila h homeomorfisme, h ∘ h⁻¹ = id_{S¹} ⇒ deg(h)·deg(h⁻¹) = 1 ⇒ deg(h) ∈ {−1, +1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peta f(z) = z³ diikuti g(z) = z̄⁻² = z² menghasilkan g(f(z)) = z⁶ dan deg(g ∘ f) = 2·3 = 6. Latihan: tunjukkan tidak ada pemetaan kontinu f: S¹ → S¹ dengan f(f(z)) = z³ untuk semua z ∈ S¹ (karena d² = 3 tidak memiliki solusi d ∈ ℤ).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi [S^n, S^n] ≅ ℤ untuk n ≥ 2 berada di luar lingkup π₁.</p>
  <h4>Keterkaitan</h4><p>Kaidah paritas d² = k dan komposisi dipakai langsung untuk merumuskan rintangan pemetaan ganjil di Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan derajat saat mengomposisikan pemetaan; penjumlahan hanya berlaku untuk perkalian titikwise f(z)·g(z), bukan komposisi f(g(z)).</p>
  </details>
  <details>
  <summary><h3>C. Derajat Perkalian Titikwise dan Konjugasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derajat f(z)·g(z), 1/f(z), dan refleksi z̄ pada S¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus deg(f·g) = deg(f) + deg(g) dan deg(1/f) = −deg(f) sebagai alat aljabar untuk menguraikan polinomial dan rasio [S2].</p>
  <h4>Poin bahasan</h4><p>Struktur grup abelian pada [S¹, S¹] melalui perkalian bilangan kompleks modulus 1. Pembuktian deg(f·g) = deg(f) + deg(g) menggunakan penjumlahan pengangkatan f̃ + g̃ di ℝ. Derajat f(z)/|f(z)| untuk f: S¹ → ℂ \ {0}.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f, g: S¹ → S¹, hasil kali titikwise (f·g)(z) = f(z)g(z) tetap memetakan S¹ ke S¹ karena |f(z)g(z)| = 1 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f̃ dan g̃ adalah pengangkatan s ↦ f(e^{2πis}) dan s ↦ g(e^{2πis}), maka p(f̃(s) + g̃(s)) = e^{2πif̃(s)}·e^{2πig̃(s)} = f(e^{2πis})g(e^{2πis}). Jadi f̃ + g̃ adalah pengangkatan f·g, sehingga deg(f·g) = (f̃(1) + g̃(1)) − (f̃(0) + g̃(0)) = deg(f) + deg(g).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f(z) = z² dan g(z) = z̄ = z⁻¹, deg(f·g) = 2 + (−1) = 1. Untuk h(z) = (z² + 0,2)/(1 + 0,2z²) pada S¹, faktorisasi pembilang dan penyebut memudahkan perhitungan derajat. Latihan: buktikan deg(f^k) = k·deg(f) untuk semua k ∈ ℤ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji struktur H-ruang atau grup-G pada ruang selain S¹.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada bukti eksistensi akar polinomial berfaktor (Bab 6) dan identifikasi medan vektor radial/tangensial (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan deg(f·g) = deg(f)·deg(g) akibat mencampuradukkan perkalian titikwise dengan komposisi fungsi.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Perluasan Pemetaan Lingkaran ke Cakram D²</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan derajat nol secara persis dengan keterluasan kontinu f: S¹ → S¹ ke F: D² → S¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa f: S¹ → S¹ dapat diperluas kontinu menjadi F: D² → S¹ jika dan hanya jika f nol-homotopik, yakni deg(f) = 0 [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Konstruksi homotopi radial H(z, t) = F(t·z) dari perluasan F ke peta konstan F(0). Konstruksi balik perluasan F(r·z) = H(z, r) dari homotopi H dengan H(z, 0) konstan. Pembuktian sifat ekuivalen 3 arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakram tertutup satuan D² = {z ∈ ℂ : |z| ≤ 1} dengan batas ∂D² = S¹ [S1]. Perluasan F: D² → S¹ memenuhi F|_{S¹} = f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah (⇒): jika F ada, definisikan H(z, t) = F(tz); maka H(z, 1) = f(z) dan H(z, 0) = F(0) konstan, sehingga deg(f) = 0. Langkah (⇐): jika deg(f) = 0, ada H: S¹ × [0, 1] → S¹ dengan H(z, 1) = f(z) dan H(z, 0) = c; definisikan F(rz) = H(z, r) (terdefinisi kontinu di r = 0 karena S¹ kompak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(z) = z memiliki deg(f) = 1 ≠ 0, sehingga tidak dapat diperluas kontinu ke D² → S¹. Sebaliknya, f(z) = e^{i·Re(z)} memiliki pengangkatan kontinu di seluruh S¹ yang terdefinisi periodik, sehingga deg(f) = 0 dan perluasannya F(z) = e^{i·Re(z)} ada. Latihan: uji apakah f(z) = z/|z| pada batas persegi dapat diperluas ke interior persegi tanpa memotong titik 0.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada target S¹ (atau ℝ² \ {0}); perluasan dengan target manifold berdimensi lebih tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Teorema inti yang langsung melahirkan Teorema Non-Retraksi (Bab 3), Teorema Titik Tetap Brouwer (Bab 9), dan keberadaan nol polinomial (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu fungsi f: D² → ℝ² tidak punya nol hanya karena f|_{S¹} ≠ 0; syarat yang dibutuhkan adalah deg(f|_{S¹}) ≠ 0.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan Ganjil Lingkaran dan Paritas Derajat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema Borsuk–Ulam satu dimensi dalam versi derajat: pemetaan ganjil S¹ → S¹ selalu berderajat ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika f: S¹ → S¹ kontinu memenuhi f(−z) = −f(z) untuk semua z ∈ S¹, maka deg(f) ganjil, khususnya deg(f) ≠ 0 [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Analisis pengangkatan γ̃: [0, 1/2] → ℝ untuk lintasan setengah lingkaran s ↦ f(e^{2πis}). Kondisi antipodal p(γ̃(1/2)) = −p(γ̃(0)) sehingga γ̃(1/2) − γ̃(0) = k + 1/2 dengan k ∈ ℤ. Relasi simetri γ̃(s + 1/2) = γ̃(s) + (k + 1/2).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan ganjil (antipodal-preserving) f: S¹ → S¹ memenuhi f(−z) = −f(z) untuk semua z ∈ S¹ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: misalkan α(s) = γ̃(s + 1/2) − γ̃(s). Karena p(α(s)) = f(−e^{2πis})/f(e^{2πis}) = −1 = e^{iπ}, maka α(s) ∈ ℤ + 1/2. Karena [0, 1/2] terhubung dan α kontinu, α(s) = k + 1/2 konstan. Maka deg(f) = γ̃(1) − γ̃(0) = (γ̃(1) − γ̃(1/2)) + (γ̃(1/2) − γ̃(0)) = 2k + 1 (ganjil)!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f(z) = z³, f(−z) = −z³ = −f(z) dan deg(f) = 3 (ganjil). Untuk f(z) = z², f(−z) = z² ≠ −f(z) (bukan ganjil) dan deg(f) = 2 (genap). Latihan: buktikan tidak ada pemetaan kontinu ganjil f: S¹ → S¹ yang nol-homotopik.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani pemetaan ganjil S¹ → S¹; varian S¹ → ℝ diselesaikan dengan Teorema Nilai Antara di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah kunci paling tajam dalam bukti Teorema Borsuk–Ulam untuk S² di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat f(−z) = f(z) (genap) menghasilkan derajat ganjil; sebaliknya, pemetaan genap S¹ → S¹ justru selalu berderajat genap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teorema Non-Retraksi Cakram ke Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkristalkan teorema non-retraksi r: D² → S¹ sebagai corak paling murni dari metode grup pokok, lengkap dengan ekuivalensinya terhadap perluasan pemetaan dan bentuk domain homeomorfik lainnya.</p>
  <details>
  <summary><h3>A. Pernyataan dan Bukti Non-Retraksi D² ke S¹</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan tidak ada retraksi kontinu dari cakram tertutup D² ke batas lingkarannya S¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti lengkap ketidakmungkinan retraksi r: D² → S¹ menggunakan diagram komutatif π₁ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Definisi retraksi r: X → A dengan r ∘ i = id_A. Penerapan π₁ pada S¹ ↪ D² → S¹. Kontradiksi antara id_ℤ yang injektif dan faktorisasi melalui grup trivial π₁(D²) = {0}.</p>
  <h4>Definisi &amp; notasi</h4><p>Subruang A ⊆ X disebut retrak (retract) dari X bila ada pemetaan kontinu r: X → A sehingga r(a) = a untuk semua a ∈ A [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagram: S¹ —i→ D² —r→ S¹ dengan r ∘ i = id_{S¹}. Terapkan π₁ dengan titik dasar x₀ = 1 ∈ S¹: r* ∘ i* = (id_{S¹})* = id_{π₁(S¹,1)}. Karena D² konveks (kontraktibel), π₁(D², 1) = {0}, sehingga i* adalah peta nol dan r* ∘ i* harus nol; kontradiksi dengan id_ℤ ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tandingan bila D² dilubangi: D² \ {0} memiliki retraksi kontinu ke S¹, yaitu r(z) = z/|z|. Contoh tandingan bila syarat kontinu dilonggarkan: r(z) = z/|z| untuk z ≠ 0 dan r(0) = 1. Latihan: tunjukkan bahwa persegi tertutup [−1, 1]² juga tidak memiliki retraksi kontinu ke batasnya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dimensi 2 (D² ke S¹); kasus n ≥ 3 membutuhkan homologi H_{n-1}(S^{n-1}) atau grup homotopi π_{n-1}.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung bagi Teorema Titik Tetap Brouwer dimensi 2 (Bab 9) dan analisis solusi sistem non-linear (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan tidak ada pemetaan kontinu sama sekali dari D² ke S¹; yang mustahil hanyalah pemetaan yang menahan setiap titik S¹ tetap (r|_{S¹} = id_{S¹}).</p>
  </details>
  <details>
  <summary><h3>B. Retrak Deformasi, Kontraktibilitas, dan Contoh Tandingan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan retraksi biasa, retraksi deformasi, dan ruang kontraktibel agar pembaca tidak salah menggeneralisasi teorema non-retraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan subruang menjadi retrak dari ruang induk yang memiliki grup pokok tak trivial [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Kriteria injektivitas i*: π₁(A, a₀) → π₁(X, a₀) dan surjektivitas r*: π₁(X, a₀) → π₁(A, a₀) bagi setiap retrak A ⊆ X. Contoh silinder, pita Möbius, dan torus berlubang.</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah retrak deformasi dari X bila r ∘ i = id_A dan i ∘ r ≃ id_X [S1]. Syarat perlu retrak: i* injektif dan r* surjektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: dari r* ∘ i* = id_{π₁(A)}, jika i*(α) = 1 maka α = r*(i*(α)) = r*(1) = 1 (injektif), dan setiap β ∈ π₁(A) adalah citra r*(i*(β)) (surjektif). Untuk pita Möbius M dengan lingkaran tengah C: i*(1) = 1 (isomorfisme), sedangkan batas ∂M melilit dua kali sehingga i*([∂M]) = 2 ∈ ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas ∂M pita Möbius tidak dapat menjadi retrak dari M! Bukti: jika r: M → ∂M retraksi, maka r* ∘ i* = id_ℤ. Padahal i*(1) = 2 sehingga r*(2) = 1, artinya 2·r*(1) = 1 dalam ℤ, mustahil! Latihan: periksa apakah meridian S¹ × {1} merupakan retrak dari torus T² = S¹ × S¹.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklasifikasi semua retrak absolut (AR/ANR) dalam topologi dimensi tak hingga.</p>
  <h4>Keterkaitan</h4><p>Pola r*(2) = 1 dipakai ulang untuk menguji rintangan pemetaan pada ruang proyektif ℝP² (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengira i* injektif sudah cukup menjamin A merupakan retrak dari X; kasus batas pita Möbius membantah hal tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakmungkinan Retraksi Domain Homeomorfik dan Cembung</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan teorema non-retraksi dari D² ke setiap himpunan cembung kompak berinterior tak kosong di ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun homeomorfisme eksplisit antara D² dan himpunan cembung kompak K ⊆ ℝ² untuk memindahkan hasil non-retraksi [S2].</p>
  <h4>Poin bahasan</h4><p>Transfer sifat retrak di bawah homeomorfisme h: (D², S¹) → (K, ∂K). Konstruksi proyeksi radial dari titik interior p ∈ int(K). Kasus segitiga Δ², persegi, dan elips.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan K ⊆ ℝ² disebut cembung kompak (compact convex set) bila untuk setiap x, y ∈ K dan t ∈ [0, 1], (1 − t)x + ty ∈ K, serta K tertutup dan terbatas [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ada retraksi r: K → ∂K dan homeomorfisme h: (D², S¹) → (K, ∂K), maka r̃ = h⁻¹ ∘ r ∘ h: D² → S¹ adalah retraksi kontinu D² → S¹, kontradiksi. Untuk domain bintang terhadap p ∈ int(K), fungsi gauge Minkowski μ_K(v) = inf{λ &gt; 0 : p + v/λ ∈ K} memberi homeomorfisme eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk persegi K = [−1, 1]², homeomorfisme eksplisit dari D² menggunakan norma ‖z‖_2 / ‖z‖_∞ memetakan S¹ ke ∂K. Latihan: tunjukkan bahwa cincin tertutup {1 ≤ |z| ≤ 2} dapat diretraksi ke lingkaran luar {|z| = 2} melalui r(z) = 2z/|z|, namun tidak dapat diretraksi ke gabungan kedua lingkaran batasnya {|z| = 1} ∪ {|z| = 2}.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk domain berdimensi 2 yang homeomorfik dengan D²; tidak membahas teorema ekstensi Tietze umum.</p>
  <h4>Keterkaitan</h4><p>Diperlukan untuk versi umum Teorema Titik Tetap Brouwer pada segitiga, persegi, dan simpleks standar Δ² (Bab 9–10).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan proyeksi radial dari titik yang terletak pada batas ∂K alih-alih di interior int(K), sehingga peta tidak terdefinisi pada seluruh ∂K.</p>
  </details>
  <details>
  <summary><h3>D. Ekuivalensi Non-Retraksi dengan Non-Perluasan Identitas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun jembatan antara teorema non-retraksi, derajat pemetaan, dan ketiadaan akar nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ekuivalensi tiga pernyataan: tidak ada retraksi D² → S¹, id_{S¹} tidak nol-homotopik, dan setiap f: D² → ℝ² dengan f|_{S¹} = id memiliki nol di D² [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pengurangan langsung satu pernyataan ke pernyataan lainnya. Generalisasi dari f|_{S¹} = id ke sembarang f|_{S¹} dengan derajat tak nol. Penegasan bahwa seluruh sifat ini adalah wajah berbeda dari satu fakta π₁(S¹) ≅ ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pernyataan P1 (non-retraksi D² → S¹), P2 (id_{S¹} tidak nol-homotopik), dan P3 (setiap ekstensi kontinu F: D² → ℝ² dari id_{S¹} punya nol di int(D²)) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus bukti: (P1 ⇒ P3) jika F(z) ≠ 0 di D², definisikan r(z) = F(z)/|F(z)| maka r retraksi D² → S¹; (P3 ⇒ P2) jika H: S¹ × [0, 1] → S¹ homotopi ke konstan c, maka F(rz) = H(z, r) adalah ekstensi tanpa nol; (P2 ⇒ P1) jika r retraksi, H(z, t) = r(tz) adalah homotopi dari id_{S¹} ke r(0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk F(z) = z + 0,5·z̄² pada D², pada S¹ berlaku |0,5·z̄²| = 0,5 &lt; 1 = |z|, sehingga W_0(F|_{S¹}) = 1 ≠ 0 dan F wajib memiliki nol di dalam D² (nyata: z = 0 adalah nol!). Latihan: jelaskan mengapa setiap pemetaan kontinu f: D² → S¹ justru wajib memiliki titik tetap (petunjuk: pandang S¹ sebagai subruang dari D² lalu terapkan teorema titik tetap Brouwer 2D).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengeksplorasi ekuivalensi tingkat π₁ dimensi 2.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh fondasi Bab 1–3 sebelum masuk ke Teorema Dasar Aljabar (Bab 4–7) dan Brouwer (Bab 8–10).</p>
  <h4>Kesalahan umum</h4><p>Mengira F(z) ≠ 0 di S¹ sudah menjamin F punya nol di D²; kontradiksi baru muncul bila deg(F|_{S¹}) ≠ 0.</p>
  </details>
  <details>
  <summary><h3>E. Sifat Terbuka-Terbatas dan Batas Penerapan Non-Retraksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan teorema non-retraksi gagal saat hipotesis kekompakan, keterhubungan, atau kesederhanaan domain dihilangkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga contoh tandingan klasik yang menggugurkan non-retraksi ketika syarat D² dilonggarkan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kasus 1: cakram terbuka U = { |z| &lt; 1 } tidak memuat batasnya sehingga tak ada definisi retraksi ke S¹. Kasus 2: cakram berlubang D² \ {p} dengan p ∈ int(D²) selalu dapat diretraksi ke S¹. Kasus 3: cakram dengan tak terhingga banyak jari-jari atau torus.</p>
  <h4>Definisi &amp; notasi</h4><p>Lubang tunggal pada D² \ {p} mengubah grup pokok dari {0} menjadi ℤ, menghilangkan penghalang retraksi [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat domain: untuk menguji apakah ada retraksi r: X → A, periksa (1) apakah A tertutup dalam X, (2) apakah i*: π₁(A) → π₁(X) memiliki retraksi aljabar (left inverse), dan (3) apakah domain dapat dideformasi menjadi kasus yang sudah diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ruang ℝ² \ {0}, retraksi ke S¹ ada karena π₁(ℝ² \ {0}) = ℤ = π₁(S¹). Sebaliknya, pada D² \ {p} untuk p = (0,5, 0), proyeksi radial dari p memetakan D² \ {p} secara kontinu ke S¹. Latihan: buktikan bahwa pada bidang proyeksi ℝP² tidak ada retraksi ke garis proyeksi ℝP¹ ⊂ ℝP².</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji retraksi untuk ruang topologi tak metrisasi atau ruang dengan jumlah lubang tak terhitung.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan kewaspadaan analitik agar syarat kontinu dan domain tanpa lubang selalu diperiksa pada Bab 4–19.</p>
  <h4>Kesalahan umum</h4><p>Melupakan lubang tersembunyi akibat singularitas 1/z atau pembagian penyebut yang mungkin bernilai nol di dalam cakram.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Persiapan Kompleks: Polinomial, Pertumbuhan, dan Lingkaran Besar</h2></summary>
<p><strong>Catatan:</strong> Sebelum membuktikan Teorema Dasar Aljabar secara topologis, bab ini membangun batas modulus suku dominan pada polinomial kompleks monik dan perilaku geometris pemetaan z ↦ z^n di atas lingkaran besar |z| = R.</p>
  <details>
  <summary><h3>A. Bentuk Monik dan Pemisahan Suku Dominan</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi sembarang polinomial kompleks tak konstan ke bentuk monik p(z) = z^n + a_{n−1}z^{n−1} + … + a₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ketaksamaan penguasaan suku dominan |p(z) − z^n| &lt; |z^n| pada lingkaran |z| = R yang cukup besar [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Normalisasi dengan membagi koefisien utama a_n ≠ 0. Estimasi batas Cauchy R &gt; 1 + max|a_k| dan batas jumlah R &gt; max(1, ∑|a_k|). Perbandingan keketatan kedua batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial monik derajat n ≥ 1: p(z) = z^n + q(z) dengan q(z) = ∑_{k=0}^{n−1} a_k z^k, a_k ∈ ℂ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk |z| = R ≥ 1: |q(z)| ≤ ∑_{k=0}^{n−1} |a_k| R^k ≤ R^{n−1} ∑_{k=0}^{n−1} |a_k|. Agar |q(z)| &lt; R^n = |z^n|, cukup R &gt; ∑_{k=0}^{n−1} |a_k| dan R ≥ 1, yaitu pilih R = max(1, ∑|a_k| + ε) atau R = 1 + ∑|a_k|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z³ − 2iz² + 5z − 1, jumlah modulus koefisien rendah adalah 2 + 5 + 1 = 8, sehingga pada |z| = 9 berlaku |q(z)| ≤ 8·9² = 648 &lt; 729 = |z³|. Batas Cauchy 1 + max{2, 5, 1} = 6 memberi |q(z)| ≤ 2·36 + 5·6 + 1 = 103 &lt; 216 = 6³ (lebih ketat!). Latihan: cari jari-jari R untuk p(z) = 2z⁴ − 6z² + 12.</p>
  <h4>Batas Cakupan</h4><p>Hanya menargetkan keberadaan batas atas jari-jari akar; estimasi tajam menggunakan poligon Newton atau metode Graeffe berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Batas R digunakan langsung pada konstruksi lingkaran besar di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengambil R = ∑|a_k| tanpa syarat R ≥ 1 (misal p(z) = z² + 0,5, di mana 0,5 &lt; 1 membuat |z| = 0,5 gagal mendominasi suku z²).</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan Lingkaran z ↦ z^n dan Derajatnya</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi secara eksplisit bahwa pemetaan f_n: S¹ → S¹, f_n(z) = z^n, menginduksi perkalian oleh n pada π₁(S¹).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan deg(f_n) = n untuk setiap bilangan bulat n ≥ 1 dan mengaitkannya dengan jumlah pengelilingan titik asal [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Parametrisasi z(s) = e^{2πis} menjadi (z(s))^n = e^{2πins}. Bukti melalui pengangkatan ke ℝ bahwa f_n*(1) = n. Akibat aljabar: f_n tidak nol-homotopik karena n ≠ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta pangkat ke-n pada lingkaran: f_n(e^{2πis}) = e^{2πins} dengan pengangkatan f̃_n(s) = ns pada ℝ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi derajat: deg(f_n) = f̃_n(1) − f̃_n(0) = n·1 − n·0 = n. Untuk n ≥ 1, karena n ≠ 0 di dalam ℤ, peta f_n*: ℤ → ℤ tidak pernah menjadi homomorfisme nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 4, lintasan s ↦ (e^{2πis})^4 mengunjungi titik 1 sebanyak 4 kali pada s = 0, 1/4, 1/2, 3/4, dengan arah berlawanan jarum jam. Latihan: buktikan bahwa f_n: S¹ → S¹ merupakan ruang berkover berlembar n (n-sheeted covering).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji perilaku analitik peta z^n di luar S¹ seperti kekonformalan lokal.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam langkah penutupan bukti Teorema Dasar Aljabar (Bab 5) dan penghitungan multiplisitas akar (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengira f_n bersifat injektif pada S¹ untuk n ≥ 2; justru setiap titik pada S¹ memiliki tepat n prapeta.</p>
  </details>
  <details>
  <summary><h3>C. Keluarga Lintasan Lingkaran pada Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pemetaan lingkaran berparameter g_r: S¹ → S¹ dari nilai polinomial p(z) pada |z| = r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun fungsi g_r(z) = p(rz)/|p(rz)| ketika p tidak punya nol dan menganalisis perilakunya saat r → 0 dan r → R [S2].</p>
  <h4>Poin bahasan</h4><p>Keluarga homotopi kontinu H(z, r) = p(rz)/|p(rz)| untuk r ∈ [0, R]. Perilaku di r = 0: g_0(z) = p(0)/|p(0)| = a₀/|a₀| (peta konstan, deg = 0). Perilaku di r = R: g_R ≃ f_n (deg = n).</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan polinomial p: ℂ → ℂ tanpa akar pada D_R = {|z| ≤ R}, keluarga lintasan ternormalisasi didefinisikan sebagai H(z, r) = p(rz)/|p(rz)| ∈ S¹ untuk (z, r) ∈ S¹ × [0, R] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontinuitas H terjamin karena penyebut |p(rz)| ≥ m &gt; 0 pada cakram kompak D_R (oleh Teorema Nilai Ekstrem Weierstrass). Oleh invariansi homotopi derajat, deg(g_0) = deg(g_R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z² + 4 dengan R = 1, p tidak punya akar di D₁, sehingga g_0(z) = 1 dan g_1(z) = (z² + 4)/|z² + 4| berada di kuadran kanan (Re &gt; 0), maka keduanya berderajat 0. Latihan: uji secara numerik di 8 titik sudut apakah g_1(z) untuk p(z) = z² − 0,25 melilit titik asal.</p>
  <h4>Batas Cakupan</h4><p>Berlaku selama tidak ada akar di sepanjang cakram D_R; kasus akar tepat pada batas |z| = R ditangani dengan pergeseran ε di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan estimasi modulus Bab 4.A dengan kontradiksi derajat Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi p(rz)/|p(rz)| tanpa terlebih dahulu mengasumsikan atau membuktikan p(rz) ≠ 0 di seluruh D_R.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Batas Bawah Polinomial di Luar Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menjamin semua akar kompleks polinomial monik berada di dalam cakram terbuka |z| &lt; R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan |p(z)| ≥ R^n − ∑|a_k|R^k &gt; 0 untuk seluruh |z| ≥ R [S2].</p>
  <h4>Poin bahasan</h4><p>Penerapan ketaksamaan segitiga terbalik |z^n + q(z)| ≥ |z|^n − |q(z)|. Bukti tak ada akar pada wilayah |z| ≥ R. Visualisasi annulus aman di sekitar tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk R ≥ max(1, ∑_{k=0}^{n−1} |a_k| + 1), batas bawah eksplisit |p(z)| ≥ |z|^{n−1}(|z| − ∑|a_k|) &gt; 0 berlaku untuk setiap |z| ≥ R [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: bila |z| ≥ R ≥ 1, maka |q(z)| ≤ ∑|a_k|·|z|^k ≤ |z|^{n−1} ∑|a_k|. Jadi |p(z)| ≥ |z|^n − |z|^{n−1} ∑|a_k| = |z|^{n−1}(|z| − ∑|a_k|) &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z³ + z + 1, ∑|a_k| = 2. Pada |z| ≥ 3, |p(z)| ≥ 3²(3 − 2) = 9 &gt; 0, jadi semua akar (nyata: satu akar real dekat −0,682 dan dua akar kompleks modulus ≈ 1,211) pasti memenuhi |z| &lt; 3. Latihan: tentukan batas bawah |p(z)| pada |z| ≥ 4 untuk p(z) = z⁴ − 2z³ + 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan batas bawah modulus akar terkecil (untuk itu cukup ganti z → 1/z selama a₀ ≠ 0).</p>
  <h4>Keterkaitan</h4><p>Memastikan jumlah akar dalam cakram D_R sama dengan total seluruh akar di ℂ pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua akar berjarak paling jauh max|a_k|; contoh z² − 3z + 1 menunjukkan batas Cauchy adalah 1 + max|a_k| = 4, sementara √2 kadang bisa melampaui koefisien terbesar.</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan Analisis vs. Topologi pada Bilangan Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan prasyarat bukti topologis dengan bukti analisis kompleks (Teorema Liouville).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kritis mengapa bukti berbasis π₁ hanya memerlukan kontinuitas dan struktur ruang berkover tanpa integral kontur [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Daftar prasyarat bukti π₁: kekompakan D_R, kontinuitas fungsi aljabar, isomorfisme π₁(S¹) ≅ ℤ. Perbandingan dengan bukti Liouville (holomorfik + Cauchy) dan bukti Galois (teorema dasar aljabar + nilai antara polinomial ganjil).</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti topologis murni hanya menggunakan peta kontinu ℂ → ℂ dan sifat aljabar π₁(S¹); bukti analitik menggunakan keterdiferensialan kompleks f'(z) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks evaluasi bukti: identifikasi tiga pilar masing-masing metode—(a) metode π₁: derajat pemetaan S¹ → S¹; (b) metode Liouville: fungsi utuh terbatas konstan; (c) metode aljabar murni: akar real polinomial berderajat ganjil dan akar kuadrat kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bukti π₁ bahkan otomatis berlaku bagi fungsi kontinu p(z) = z^n + q(z) dengan q(z) = z̄^{n−1} (bukan polinomial analitik!), membuktikan keberadaan nol z + 0,5·z̄ = 0 di D₁. Latihan: jelaskan mengapa bukti Liouville tidak dapat langsung diterapkan pada fungsi tak holomorfik p(z) = z² + 0,5·z̄.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun bukti penuh Teorema Liouville atau Teorema Sylow/Galois; perbandingan hanya bersifat metodologis.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan pembaca mengenai kekuatan metode topologi sebelum memasuki bukti formal Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim bukti topologis sepenuhnya 'tanpa analisis'; tetap diperlukan sifat kelengkapan ℝ untuk kekompakan dan Teorema Nilai Ekstrem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teorema Dasar Aljabar Melalui Grup Pokok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bukti lengkap Teorema Dasar Aljabar menggunakan dua homotopi pada lingkaran dan isomorfisme π₁(S¹) ≅ ℤ, sekaligus memverifikasi contoh tandingan dan ketunggalan struktur buktinya.</p>
  <details>
  <summary><h3>A. Pernyataan Formal dan Arsitektur Bukti Kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap polinomial kompleks berderajat n ≥ 1 memiliki sedikitnya satu akar di ℂ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti kontradiksi lengkap dari asumsi p(z) ≠ 0 di seluruh ℂ menuju kontradiksi 0 = n di ℤ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Asumsi kontradiksi: p(z) ≠ 0 untuk semua z ∈ ℂ. Pemilihan jari-jari besar R &gt; max(1, ∑|a_k|). Pembentukan dua homotopi: H₁ (dominasi z^n ke p(Rz) di |z| = 1) dan H₂ (penyusutan jari-jari p(Rz) ke p(0) konstan).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Dasar Aljabar (FTA): jika p(z) = a_n z^n + … + a₀ ∈ ℂ[z] dengan n ≥ 1 dan a_n ≠ 0, maka ∃ z₀ ∈ ℂ sehingga p(z₀) = 0 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai bukti: (1) bagi a_n agar monik; (2) bila p tanpa nol, f(z) = p(Rz)/|p(Rz)| terdefinisi di D₁; (3) H₁(z, t) = (z^n + t·q(Rz)/R^n)/|z^n + t·q(Rz)/R^n| menghubungkan f_n (deg = n) dengan f (deg = deg(f)); (4) H₂(z, t) = p(tRz)/|p(tRz)| menghubungkan f dengan peta konstan p(0)/|p(0)| (deg = 0); (5) jadi n = deg(f_n) = deg(f) = 0, kontradiksi dengan n ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z² + 1, R = 2 memberi |q(2z)| = 1 &lt; 4 = |2z|². Bila diasumsikan tanpa nol, kita terpaksa menyimpulkan 2 = 0 dalam ℤ. Latihan: tuliskan secara eksplisit rumus H₁(z, t) dan H₂(z, t) untuk p(z) = z³ − z + 2 dengan R = 4.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan keberadaan minimal satu akar kompleks; faktorisasi linier lengkap dan multiplisitas dilanjutkan pada Bab 6–7.</p>
  <h4>Keterkaitan</h4><p>Memadukan estimasi Bab 4.A dan invariansi derajat Bab 2.B; menjadi salah satu dari tiga teorema puncak Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa penyebut H₁(z, t) tidak pernah nol pada seluruh t ∈ [0, 1] saat menyimpulkan H₁ kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Homotopi Pertama (Suku Dominan)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa langkah demi langkah bahwa H₁(z, t) kontinu di seluruh S¹ × [0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa z^n + t·q(Rz)/R^n ≠ 0 untuk semua (z, t) ∈ S¹ × [0, 1] menggunakan batas R [S1].</p>
  <h4>Poin bahasan</h4><p>Substitusi w = Rz dengan |w| = R. Bentuk ekuivalen p_t(w) = w^n + t·q(w) untuk t ∈ [0, 1]. Ketaksamaan segitiga terbalik untuk t ∈ [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Homotopi dominasi: p_t(Rz) = R^n z^n + t·q(Rz), t ∈ [0, 1] [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: untuk |z| = 1 dan 0 ≤ t ≤ 1, |p_t(Rz)| ≥ R^n − t|q(Rz)| ≥ R^n − |q(Rz)| ≥ R^n − R^{n−1}∑|a_k| = R^{n−1}(R − ∑|a_k|) &gt; 0. Karena p_t(Rz) ≠ 0 di himpunan kompak S¹ × [0, 1], maka H₁(z, t) = p_t(Rz)/|p_t(Rz)| kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z³ + 3z² − 2 dan R = 6, ∑|a_k| = 5, maka |p_t(6z)| ≥ 36·(6 − 5) = 36 &gt; 0 untuk seluruh t ∈ [0, 1] dan |z| = 1. Latihan: cari nilai t ∈ [0, 1] di mana p_t(z) = z² + t·2 justru memiliki nol pada |z| = 1 (bukti bahwa R terlalu kecil menggagalkan H₁!).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim H₁ menghindari nol di dalam cakram terbuka |z| &lt; 1; hanya pada batas |z| = 1.</p>
  <h4>Keterkaitan</h4><p>Memastikan validitas teknis langkah (3) pada Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira |p(Rz)| &gt; 0 pada |z| = 1 otomatis menjamin |z^n + t·q(Rz)/R^n| &gt; 0; syarat kuat |q(Rz)| &lt; R^n wajib dipakai.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Homotopi Kedua (Kontraksi ke Nilai di Nol)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika p tak punya akar di cakram tertutup D_R, maka p(Rz)/|p(Rz)| nol-homotopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kekompakan D_R dan sifat p(0) ≠ 0 untuk membuktikan keabsahan H₂(z, t) = p(tRz)/|p(tRz)| [S2].</p>
  <h4>Poin bahasan</h4><p>Kontinuitas H₂ pada S¹ × [0, 1]. Perbandingan dengan sifat ekstensi cakram pada Bab 2.D (mengambil F(z) = p(Rz)/|p(Rz)| untuk z ∈ D₁). Kasus p(0) = 0 ditangani langsung (z₀ = 0 adalah akar!).</p>
  <h4>Definisi &amp; notasi</h4><p>Homotopi kontraksi: H₂(z, t) = p(tRz)/|p(tRz)| dengan H₂(z, 1) = p(Rz)/|p(Rz)| dan H₂(z, 0) = p(0)/|p(0)| [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila p tak punya akar di D_R, maka himpunan citra {p(w) : |w| ≤ R} kompak dan tidak memuat 0, sehingga min_{|w|≤R} |p(w)| = δ &gt; 0. Jadi H₂ kontinu dan W_0(p|_{|w|=R}) = W_0(const) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z + 5 dengan R = 1, δ = 4 &gt; 0, sehingga H₂ kontinu dan W_0 = 0. Sebaliknya, untuk p(z) = z − 0,5 dengan R = 1, H₂ gagal tepat di t = 0,5 dan z = 1 (akar z = 0,5). Latihan: tuliskan bukti ekuivalen menggunakan perluasan F: D² → S¹ dari Bab 2.D.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji perilaku H₂ pada akar yang terletak persis di lingkaran batas |w| = R.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan bukti FTA di Bab 5.A dan melompat ke bukti versi umum (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kasus khusus a₀ = 0 yang membuat p(0) = 0 dan perlu segera diselesaikan tanpa memasuki homotopi H₂.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Alternatif dengan Peta Induksi π₁ pada S¹</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan versi ringkas Hatcher yang memakai kelas lintasan di π₁(S¹, 1) secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kejelasan bentuk homotopi bebas dengan bentuk berbasis titik dasar pada π₁(S¹, 1) [S1].</p>
  <h4>Poin bahasan</h4><p>Normalisasi titik dasar menggunakan f_r(s) = (p(re^{2πis})/p(r)) / |p(re^{2πis})/p(r)| sehingga f_r(0) = 1 untuk seluruh r ∈ [0, R]. Bukti bahwa f_0 adalah lintasan konstan 1 dan f_R homotopik dengan ω_n rel {0, 1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan berbasis titik dasar (based loop) di S¹: γ: [0, 1] → S¹ dengan γ(0) = γ(1) = 1 ∈ S¹ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika p(z) ≠ 0 di ℂ, definisikan f_r(s) = [p(re^{2πis})/p(r)] / |p(re^{2πis})/p(r)|. Karena f_r(0) = f_r(1) = 1, maka [f_r] ∈ π₁(S¹, 1) terdefinisi tanpa perlu rotasi tambahan. Kontinuitas dalam r memberi [f_0] = [f_R] = 0, padahal [f_R] = n (homotopi ke ω_n rel {0, 1}).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z² + 1 dan r = 2, p(2) = 5 sehingga f_2(0) = 1 dan f_2(1/2) = 1, lalu f_2(1/4) = (−3)/3 = −1. Latihan: periksa apakah homotopi dominasi p_t(Re^{2πis})/p_t(R) juga tetap mengunci titik dasar di 1 untuk semua t ∈ [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Hanya versi S¹ bertitik dasar; varian ruang proyektif kompleks tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan keselarasan penuh antara pendekatan Hatcher [S1] dan pendekatan Munkres [S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi p(r) saat memakai π₁(S¹, 1), sehingga titik awal lintasan f_r(0) berpindah-pindah dan kelas [f_r] tidak berada di grup yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Tandingan pada Medan Real dan Kuaternion</h3></summary>
  <p><strong>Catatan:</strong> Menguji mengapa bukti FTA dengan π₁(S¹) gagal pada ℝ dan memerlukan kehati-hatian pada kuaternion ℍ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas aljabar dan topologis mengapa polinomial real p(x) = x² + 1 tidak punya akar real dan bagaimana topologi S³ menyelamatkan versi kuaternion [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Di ℝ, bola satuan S⁰ = {−1, +1} tak terhubung sehingga π₁(S⁰) = {0}; x² + 1 tak dapat menggunakan argumen lilitan. Di ℍ, bola satuan S³ memiliki π₃(S³) ≅ ℤ (di luar cakupan π₁) untuk polinomial monik tunggal seperti q^n + q^{n−1} + ….</p>
  <h4>Definisi &amp; notasi</h4><p>Medan real ℝ (batas S⁰ diskret), medan kompleks ℂ (batas S¹ dengan π₁(S¹) ≅ ℤ), dan aljabar pembagian kuaternion ℍ (batas S³) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria gagal pada ℝ: untuk p(x) = x² + 1, p(−R)/|p(−R)| = +1 dan p(R)/|p(R)| = +1 (tanda sama!), sehingga Teorema Nilai Antara gagal memicu perubahan tanda. Sebaliknya, untuk derajat ganjil n, (−R)^n dan R^n berlawanan tanda sehingga selalu ada akar real.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p(x) = x² + 1 tidak memiliki akar di ℝ; p(x) = x³ + x + 1 memiliki akar real karena p(−1) = −1 &lt; 0 &lt; 1 = p(0). Contoh kuaternion: q² + 1 = 0 punya tak hingga banyak akar q = i cos θ + j sin θ di S² ⊂ ℍ. Latihan: jelaskan mengapa polinomial kuaternion q·i − i·q = 1 justru tidak punya akar di ℍ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji bukti formal Teorema Dasar Aljabar untuk kuaternion dengan derajat H₃(S³).</p>
  <h4>Keterkaitan</h4><p>Menegaskan kekhasan dimensi 2 (ℂ) sebagai satu-satunya ruang tempat π₁(S¹) langsung melahirkan FTA.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan setiap polinomial monik non-komutatif atas ℍ pasti punya akar seperti di ℂ; sifat non-komutatif memungkinkan suku campuran seperti qi − iq menghilangkan suku dominan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Faktorisasi Polinomial, Perturbasi Kontinu, dan Lokasi Akar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas bukti keberadaan satu akar menjadi faktorisasi penuh atas ℂ, keberadaan nol untuk fungsi kontinu yang terdominasi z^n, serta keterbatasan pergeseran akar terhadap perturbasi kecil.</p>
  <details>
  <summary><h3>A. Faktorisasi Linier Lengkap dengan Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bahwa setiap polinomial kompleks berderajat n memiliki tepat n akar jika dihitung dengan multiplisitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan Teorema Dasar Aljabar (Bab 5) dengan algoritma pembagian polinomial di ℂ[z] untuk membentuk faktorisasi lengkap [S2].</p>
  <h4>Poin bahasan</h4><p>Langkah basis n = 1. Langkah induksi: ambil akar z₁ dari Bab 5, bagi p(z) = (z − z₁)q(z) dengan deg(q) = n − 1, ulangi induksi hingga diperoleh c∏(z − z_k)^{m_k} dengan ∑m_k = n.</p>
  <h4>Definisi &amp; notasi</h4><p>Multiplisitas aljabar m_k akar z_k adalah bilangan bulat terbesar m ≥ 1 sehingga (z − z_k)^m membagi p(z) dalam ℂ[z] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) jika n = 0 berhenti; (2) temukan z₁ dengan p(z₁) = 0; (3) pakai Teorema Sisa bahwa (z − z₁) | p(z) sehingga p(z) = (z − z₁)q(z); (4) terapkan hipotesis induksi pada q(z). Jumlah derajat memenuhi ∑m_k = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p(z) = z³ − 3z² + 4 memiliki akar z₁ = −1, hasil bagi q(z) = z² − 4z + 4 = (z − 2)², sehingga faktorisasi lengkap (z + 1)(z − 2)² dengan jumlah multiplisitas 1 + 2 = 3. Latihan: faktorkan z⁴ + 4 atas ℂ dan verifikasi modulus keempat akarnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma numerik pencarian akar (Newton–Raphson, Durand–Kerner).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil eksistensi Bab 5 dengan interpretasi geometris jumlah lilitan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu polinomial berderajat n selalu punya n akar berbeda; yang dijamin adalah jumlah akar beserta multiplisitasnya sama dengan n.</p>
  </details>
  <details>
  <summary><h3>B. Keberadaan Nol pada Cakram untuk Gangguan Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Memperluas argumen FTA ke fungsi kontinu f(z) = z^n + h(z) yang tidak perlu analitik atau polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika h: D_R → ℂ kontinu dan |h(z)| &lt; R^n pada batas |z| = R, maka f(z) = z^n + h(z) memiliki sedikitnya satu nol di interior |z| &lt; R [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Homotopi dominasi pada |z| = R membuktikan W_0(f|_{|z|=R}) = n ≠ 0. Bila f tanpa nol di D_R, kontraksi radial ke f(0) memberi W_0 = 0, kontradiksi. Kasus z^n + c·z̄^k.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema eksistensi nol bertopologi: f = g + h pada D_R kompak dengan |h| kurang dari |g| di ∂D_R dan W_0(g|_{∂D_R}) ≠ 0, sesuai [S1] dan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: bila f ≠ 0 di D_R, maka deg(f(Rz)/|f(Rz)|) = 0 (kontraksi radial). Di sisi lain, karena |h(Rz)| &lt; |g(Rz)| di S¹, homotopi dominasi memberi deg(f(Rz)/|f(Rz)|) = deg(g(Rz)/|g(Rz)|) ≠ 0. Kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(z) = z² + 0,4·z̄ + 0,3 di cakram D₁. Pada |z| = 1, |0,4·z̄ + 0,3| ≤ 0,7 &lt; 1 = |z²|, sehingga f wajib punya nol di |z| &lt; 1 (tidak bisa ditemukan oleh rumus kuadrat!). Latihan: buktikan f(z) = z³ + 0,2·sin(|z|)·e^{−iθ} memiliki minimal satu nol di cakram satuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin jumlah nol tepat n untuk fungsi tak holomorfik (misal z + 2z̄ memiliki nol tunggal, sedangkan z² + 0,4z̄ bisa punya hingga 4 nol real/kompleks!).</p>
  <h4>Keterkaitan</h4><p>Menggunakan teorema dominasi Bab 1.E dan menjadi batu loncatan menuju teori indeks medan vektor di Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan f(z) = z^n + h(z) punya tepat n nol tanpa syarat holomorfik; syarat itu hanya sah untuk fungsi holomorfik (Rouché).</p>
  </details>
  <details>
  <summary><h3>C. Kestabilan Lokasi Akar di Sekitar Cakram Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika polinomial p tak punya nol di lingkaran |z − z₀| = r tetapi punya W_0(p|_{∂D(z₀,r)}) ≠ 0, maka gangguan kecil tetap menyisakan akar di dalam cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas toleransi ε = min_{|z−z₀|=r} |p(z)| sehingga setiap fungsi kontinu f dengan |f − p| &lt; ε pada ∂D(z₀, r) wajib memiliki nol di D(z₀, r) [S2].</p>
  <h4>Poin bahasan</h4><p>Eksistensi nilai minimum positif ε oleh kekompakan lingkaran batas. Bukti kontradiksi melalui homotopi garis lurus antara p dan f pada batas cakram. Contoh kestabilan akar ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran isolasi C = {z ∈ ℂ : |z − z₀| = r} dengan δ = min_{z∈C} |p(z)| &gt; 0 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan p(z) ≠ 0 pada C; (2) cari batas bawah δ &gt; 0 bagi |p(z)| di C; (3) bila |f(z) − p(z)| &lt; δ di seluruh C, maka W_0(f|_C) = W_0(p|_C); (4) jika W_0(p|_C) ≠ 0, maka f wajib memiliki nol di dalam C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p(z) = z² − 1 punya akar di z = 1. Pada lingkaran |z − 1| = 0,5, |z + 1| ≥ 1,5 sehingga |p(z)| = |z − 1|·|z + 1| ≥ 0,5·1,5 = 0,75. Setiap perturbasi |h(z)| &lt; 0,75 pada lingkaran itu menjamin p + h masih punya akar di dalam |z − 1| &lt; 0,5. Latihan: cari toleransi ε pada |z − 2| = 0,4 untuk p(z) = z(z − 2).</p>
  <h4>Batas Cakupan</h4><p>Hanya menjamin keberadaan minimal satu akar untuk perturbasi kontinu; jumlah eksak akar dengan multiplisitas untuk polinomial dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memakai hasil Bab 6.B pada cakram tergeser D(z₀, r) bukan hanya di pusat asal.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai minimum |p(z)| di seluruh cakram tertutup (yang pasti 0 bila ada akar!) alih-alih pada lingkaran batas C saja.</p>
  </details>
  <details>
  <summary><h3>D. Indeks Titik Nol Terisolasi untuk Peta Bidang</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan indeks lokal ind(f, z₀) dari suatu nol terisolasi z₀ ∈ ℂ menggunakan bilangan lilit lingkaran kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indeks nol terisolasi untuk fungsi holomorfik sederhana maupun fungsi anti-holomorfik seperti z̄^k [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Kebebasan ind(f, z₀) terhadap jari-jari ε &gt; 0 yang cukup kecil (homotopi pada anulus bebas nol). Contoh z^k (indeks +k), z̄^k (indeks −k), dan (x, y) ↦ (x, −y) (indeks −1). Interpretasi orientasi lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila f: U → ℂ kontinu dan z₀ ∈ U satu-satunya nol f di D(z₀, r) ⊆ U, indeks lokal didefinisikan sebagai ind(f, z₀) = W_0(s ↦ f(z₀ + ε e^{2πis})) untuk setiap 0 &lt; ε ≤ r [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti kebebasan ε: untuk 0 &lt; ε₁ &lt; ε₂ ≤ r, H(s, t) = f(z₀ + ((1 − t)ε₁ + tε₂)e^{2πis}) kontinu dan tak pernah bernilai 0 karena anulus bebas nol; maka W_0 pada ε₁ sama dengan W_0 pada ε₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(z) = z³ − 3z di z₀ = 0: di dekat 0, f(z) ≈ −3z, sehingga ind(f, 0) = +1 (karena perkalian konstanta −3 tak nol tidak mengubah derajat lilit). Untuk g(z) = z̄², ind(g, 0) = −2. Latihan: hitung ind(f, 0) untuk f(x, y) = (x² − y², −2xy).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk nol terisolasi di ℝ²; kasus himpunan nol kontinu (kurva atau cakram) berada di luar definisi indeks lokal ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa bersama antara faktorisasi polinomial (Bab 7) dan indeks titik tetap/medan vektor (Bab 11–12).</p>
  <h4>Kesalahan umum</h4><p>Mengira indeks lokal nol selalu positif; pemetaan pembalik orientasi seperti z̄ memiliki indeks negatif.</p>
  </details>
  <details>
  <summary><h3>E. Penghapusan Singularity Lokal dan Keterbatasan Homotopi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan fungsi kontinu dengan indeks 0 tetap dapat memiliki nol tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan contoh tandingan eksplisit f: D² → ℂ dengan W_0(f|_{S¹}) = 0 tetapi tetap memiliki nol di int(D²) [S2].</p>
  <h4>Poin bahasan</h4><p>Sifat syarat cukup versus syarat perlu: W_0(f|_{S¹}) ≠ 0 menjamin adanya nol, tetapi W_0(f|_{S¹}) = 0 tidak menjamin f bebas nol. Contoh pasangan nol berindeks +1 dan −1 yang saling meniadakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan nol berlawanan: f(z) = (z − 0,3)(z̄ + 0,3) = |z|² + 0,3(z − z̄) − 0,09 memiliki dua nol di z = 0,3 (indeks +1) dan z = −0,3 (indeks −1) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan indeks total: di lingkaran besar |z| = 1, suku |z|² = 1 lebih besar dari |0,3(2i Im z) − 0,09| ≤ 0,6 + 0,09 = 0,69, sehingga W_0(f|_{S¹}) = W_0(1) = 0, walaupun ada 2 nol di dalam cakram!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(z) = z·z̄ − 0,25 = |z|² − 0,25 bahkan bernilai real positif konstan 0,75 di seluruh S¹ (jadi W_0 = 0), namun himpunan nolnya adalah seluruh lingkaran |z| = 0,5! Latihan: konstruksikan polinomial tak holomorfik di D₁ dengan W_0 = 0 yang punya nol tunggal di z = 0 (petunjuk: f(z) = |z|²).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji indeks Morse atau kategori Lusternik–Schnirelmann.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan logika (konvers) sebelum memasuki teorema penghitungan jumlah akar di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'tidak ada nol di D_R' dari fakta 'bilangan lilit pada ∂D_R bernilai 0'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Bilangan Lilit, Multiplisitas, dan Jembatan ke Argumen Kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan bilangan lilit polinomial pada batas domain dengan jumlah multiplisitas seluruh akar di dalamnya melalui sifat aditif derajat dan penguraian lokal.</p>
  <details>
  <summary><h3>A. Aditivitas Bilangan Lilit Terhadap Faktor Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan W_0(p|_C) sama dengan jumlah W_0((z − z_k)^{m_k}|_C) untuk setiap akar z_k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan deg(f·g) = deg(f) + deg(g) dari Bab 2.C untuk menghitung tepat jumlah akar polinomial di dalam lingkaran C [S2].</p>
  <h4>Poin bahasan</h4><p>Substitusi faktorisasi p(z) = c∏(z − z_k)^{m_k} ke dalam bilangan lilit di atas lingkaran C = ∂D(z₀, r) yang bebas akar. Evaluasi W_0((z − z_k)|_C) = 1 jika z_k di dalam C dan 0 jika z_k di luar C.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran berarah positif C(s) = z₀ + r·e^{2πis}. Untuk setiap titik z_k ∉ C, lintasan s ↦ C(s) − z_k berada di ℂ \ {0} [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: jika |z_k − z₀| &lt; r, segmen t ↦ C(s) − ((1 − t)z_k + t·z₀) tak pernah nol sehingga W_0(C − z_k) = W_0(r e^{2πis}) = 1. Jika |z_k − z₀| &gt; r, segmen t ↦ (1 − t)(z₀ − z_k) + t(C(s) − z_k) tak nol sehingga W_0 = 0. Maka W_0(p|_C) = ∑_{|z_k − z₀|&lt;r} m_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p(z) = (z − 0,2)²(z + 0,5)(z − 3) pada lingkaran satuan |z| = 1. Akar di dalam adalah 0,2 (m = 2) dan −0,5 (m = 1); akar 3 di luar. Jadi W_0(p|_{S¹}) = 2 + 1 + 0 = 3. Latihan: hitung W_0(p|_C) untuk C: |z − 2| = 1,5 pada polinomial yang sama.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada fungsi polinomial (dan rasio polinomial pada Subbab B); kasus meromorfik umum berada dalam analisis kompleks.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Teorema Dasar Aljabar (Bab 4–7) dengan bentuk kuantitatif Prinsip Argumen versi topologis.</p>
  <h4>Kesalahan umum</h4><p>Mengira akar tepat di batas C tetap dapat dihitung; bilangan lilit tidak terdefinisi bila p punya nol di sepanjang C.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Lilit Fungsi Rasional (Nol Dikurangi Kutub)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bilangan lilit rasio polinomial R(z) = p(z)/q(z) di lingkaran yang bebas nol dan kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus W_0(R|_C) = Z_C − P_C dengan Z_C jumlah multiplisitas nol dan P_C jumlah orde kutub di dalam C [S2].</p>
  <h4>Poin bahasan</h4><p>Penggunaan sifat deg(f/g) = deg(f) − deg(g). Penyederhanaan faktor sekutu (lubang yang dapat dihapus) sebelum menghitung Z_C dan P_C. Interpretasi geometris kutub sebagai lilitan searah jarum jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi rasional tereduksi R(z) = p(z)/q(z) dengan fpb(p, q) = 1. Tidak ada akar p maupun q yang terletak pada lingkaran C [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: W_0(R|_C) = W_0(p|_C) − W_0(q|_C) = ∑_{z_k ∈ int(C)} m_k − ∑_{w_j ∈ int(C)} p_j = Z_C − P_C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R(z) = (z² − 0,25) / (z − 0,1)³ pada |z| = 1. Di dalam cakram terdapat 2 nol (±0,5) dan 1 kutub orde 3 (0,1), sehingga W_0(R|_{S¹}) = 2 − 3 = −1. Latihan: hitung W_0(R|_{|z|=2}) untuk R(z) = (z − 1)(z − 3)/(z² + 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji titik singular esensial seperti e^{1/z}.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aditivitas derajat Bab 2.C dan Bab 7.A ke kasus fungsi rasional yang sering dipakai dalam analisis sistem dan teori kontrol.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penyederhanaan faktor sekutu bila ada akar bersama pada batas C; sebaiknya sederhanakan dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Jumlah Indeks Nol pada Domain Berlubang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah indeks nol di dalam anulus {r₁ &lt; |z| &lt; r₂} sebagai selisih bilangan lilit batas luar dan batas dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika f kontinu pada anulus tertutup dan hanya punya nol terisolasi z₁, …, z_k di interiornya, maka ∑ ind(f, z_j) = W_0(f|_{|z|=r₂}) − W_0(f|_{|z|=r₁}) [S5].</p>
  <h4>Poin bahasan</h4><p>Konstruksi pemotongan cakram/anulus menjadi daerah sederhana atau penggunaan teorema penguraian batas pada grup abelian ℤ. Interpretasi bahwa lilitan terkonservasi kecuali saat melintasi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Anulus A = {z ∈ ℂ : r₁ ≤ |z| ≤ r₂} dengan 0 &lt; r₁ &lt; r₂ dan batas berarah positif C_out (|z| = r₂) dan C_in (|z| = r₁) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk polinomial/fungsi dengan nol terisolasi di dalam A, hilangkan cakram kecil D(z_j, ε) di sekitar setiap nol. Jumlah bilangan lilit pada batas terluar sama dengan jumlah bilangan lilit pada seluruh lubang dalam: W_0(f|_{C_out}) = W_0(f|_{C_in}) + ∑ ind(f, z_j).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f(z) = z³ − 0,01z = z(z² − 0,01) pada anulus 0,05 ≤ |z| ≤ 1: pada |z| = 1, W_0 = 3; pada |z| = 0,05, hanya akar 0 di dalam sehingga W_0 = 1. Selisih 3 − 1 = 2 sesuai tepat dengan dua akar ±0,1 di dalam anulus! Latihan: gunakan selisih bilangan lilit untuk membuktikan adanya nol pada anulus tanpa menghitung akarnya secara eksplisit.</p>
  <h4>Batas Cakupan</h4><p>Sketsa bukti lengkap menggunakan subdivisi poligonal sederhana; formalitas penuh siklus homologi disimpan untuk Buku 31–33.</p>
  <h4>Keterkaitan</h4><p>Jembatan konseptual menuju teorema indeks Poincaré–Hopf pada cakram di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan W_0(C_out) + W_0(C_in) padahal kedua lingkaran sama-sama berarah berlawanan jarum jam; yang benar adalah selisih W_0(C_out) − W_0(C_in).</p>
  </details>
  <details>
  <summary><h3>D. Hubungan ke Prinsip Argumen dan Kriteria Nyquist</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan versi topologis bilangan lilit dengan aplikasi klasik analisis kompleks dan kestabilan sistem kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual bagaimana kriteria kestabilan Nyquist membaca lokasi akar karakteristik 1 + G(s)H(s) = 0 melalui bilangan lilit [S2].</p>
  <h4>Poin bahasan</h4><p>Pemetaan kontur D-Nyquist (separuh bidang kanan). Korelasi antara tidak adanya lilitan titik kritis −1 + 0i dan ketiadaan akar tak stabil. Penjelasan mengapa sifat topologis tetap tahan terhadap ketidakpastian kecil model.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi lingkar terbuka L(s) = G(s)H(s); fungsi karakteristik F(s) = 1 + L(s) memiliki nol tepat di titik L(s) = −1 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi langsung: W_0(1 + L|_C) = W_{−1}(L|_C). Bila kontur C mengelilingi separuh bidang kanan secara searah jarum jam, Z_C = P_C + N dengan N jumlah lilitan searah jarum jam L(C) mengitari −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila L(s) tidak punya kutub di bidang kanan (P_C = 0) dan kurva Nyquist tidak mengelilingi titik −1 (N = 0), maka Z_C = 0 (sistem stabil!). Latihan: jika L(s) memiliki 1 kutub di bidang kanan, berapa kali dan ke arah mana kurva L(C) wajib melilit −1 agar sistem lingkar tertutup stabil?</p>
  <h4>Batas Cakupan</h4><p>Hanya menyentuh ide topologis bilangan lilit pada kriteria Nyquist; perancangan kontroler Bode/PID berada pada bidang kelistrikan (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi praktis Teorema Dasar Aljabar topologis pada ilmu rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Melupakan arah kontur Nyquist (searah jarum jam di bidang kanan), sehingga membalik tanda N dan salah menilai kestabilan.</p>
  </details>
  <details>
  <summary><h3>E. Kontinuitas Akar Polinomial Terhadap Koefisien</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa akar polinomial monik bergantung secara kontinu terhadap perubahan kecil koefisiennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kestabilan bilangan lilit (Bab 6.C dan 7.A) untuk membuktikan jika koefisien p_k cukup dekat dengan p, maka setiap cakram D(z_j, ε) di sekitar akar z_j memuat tepat m_j akar p_k [S2].</p>
  <h4>Poin bahasan</h4><p>Pemilihan ε cukup kecil sehingga cakram D(z_j, ε) saling lepas. Penetapan batas bawah δ = min |p(z)| pada gabungan lingkaran batas. Bukti bahwa p_k yang dekat dengan p memiliki W_0(p_k|_{∂D_j}) = W_0(p|_{∂D_j}) = m_j.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan p(z) = z^n + ∑ a_k z^k dan p̃(z) = z^n + ∑ ã_k z^k dengan max_k |ã_k − a_k| &lt; η [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi gangguan di |z| ≤ M: |p̃(z) − p(z)| ≤ ∑_{k=0}^{n−1} |ã_k − a_k| M^k &lt; η·(1 + M + … + M^{n−1}). Pilih η sehingga batas ini kurang dari δ_j = min_{|z−z_j|=ε} |p(z)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p(z) = z² − 1 dan akar z₁ = 1, pada lingkaran |z − 1| = 0,2 berlaku |z| ≤ 1,2 dan |p(z)| = 0,2·|z + 1| ≥ 0,2·1,8 = 0,36. Bila koefisien berubah dengan |Δa₁|·1,2 + |Δa₀| &lt; 0,36, maka p̃ pasti tetap punya tepat 1 akar di dalam |z − 1| &lt; 0,2. Latihan: amati pecahan akar ganda pada p(z) = z² − ε menjadi ±√ε (pergeseran orde ε^{1/2}, tetap kontinu meski tidak terdiferensialkan di ε = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas laju konvergensi Hölder atau teori gangguan matriks (Gershgorin).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian analisis polinomial (Bab 4–7) sebelum masuk ke Teorema Titik Tetap Brouwer (Bab 8–10).</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan akar selalu sebanding linier O(ε) terhadap perubahan koefisien; pada akar ber-multiplisitas m, pergeseran akar berskala O(ε^{1/m}).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Geometri Cakram dan Konstruksi Retraksi dari Titik Tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun jembatan geometris murni dari pengandaian 'f: D² → D² tidak memiliki titik tetap' menuju konstruksi eksplisit sebuah retraksi kontinu r: D² → S¹.</p>
  <details>
  <summary><h3>A. Arsitektur Bukti Kontradiksi Brouwer Dimensi 2</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan Teorema Titik Tetap Brouwer pada cakram D² dan struktur reduksinya ke Teorema Non-Retraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana setiap pemetaan kontinu f: D² → D² bebas titik tetap menghasilkan sinar unik dari f(x) melewati x menuju S¹ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pernyataan Teorema Brouwer dimensi 2. Ide geometris penembakan sinar r(x) = f(x) + t(x)·(x − f(x)). Mengapa f(x) ≠ x diperlukan agar vektor arah v(x) = x − f(x) tidak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik tetap (fixed point) pemetaan f: X → X adalah titik x* ∈ X dengan f(x*) = x* [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap x ∈ D², asumsikan f(x) ≠ x sehingga v(x) = x − f(x) ≠ 0. Cari t(x) &gt; 0 sehingga r(x) = f(x) + t(x)(x − f(x)) memenuhi ‖r(x)‖ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1D analog: untuk f: [−1, 1] → [−1, 1] bebas titik tetap, sinar dari f(x) melewati x selalu menembak +1 (jika x &gt; f(x)) atau −1 (jika x &lt; f(x)), menciptakan retraksi kontinu [−1, 1] → {−1, +1} yang mustahil karena [−1, 1] terhubung. Latihan: gambar posisi f(x), x, dan r(x) untuk tiga titik uji: f(x) = (0, 0), x = (0,5, 0); f(x) = (0, 0,5), x = (1, 0); f(x) = (−0,5, 0), x = (0, 0,5).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyusun konstruksi untuk cakram satuan Euklides D²; domain cembung kompak umum diturunkan lewat homeomorfisme di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memakai hasil non-retraksi Bab 3.A dan langsung menghasilkan pembuktian formal Brouwer di Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Menembakkan sinar dari x ke arah f(x) alih-alih dari f(x) melewati x; bila f(x) ∈ int(D²) dan x ∈ S¹, sinar dari x ke f(x) justru menabrak sisi seberang S¹ sehingga r(x) ≠ x!</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Rumus Aljabar Eksplisit Retraksi Sinar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup parameter skalar t(x) dari persamaan kuadrat ‖f(x) + t·v(x)‖² = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan kuadrat ‖v‖²t² + 2⟨f, v⟩t + (‖f‖² − 1) = 0 dan membuktikan keberadaan akar positif unik t(x) [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Ekspansi hasil kali dalam ‖f + tv‖² = 1. Analisis tanda konstanta c = ‖f‖² − 1 ≤ 0. Pemeriksaan kasus batas ‖f(x)‖ = 1 dan x ∈ S¹.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor arah v(x) = x − f(x), koefisien a = ‖v‖² &gt; 0, b = 2⟨f(x), v(x)⟩, dan c = ‖f(x)‖² − 1 ≤ 0 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Diskriminan Δ = b² − 4ac = 4⟨f, v⟩² + 4‖v‖²(1 − ‖f‖²) ≥ 0. Pilih akar positif/tak negatif: t(x) = (−b + √Δ) / (2a). Verifikasi: t(x) ≥ 1 selalu karena substitusi t = 1 memberi ‖f + 1·v‖² = ‖x‖² ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: misalkan f(x) = (0, 0) dan x = (0,6, 0,8). Maka v = (0,6, 0,8), a = 1, b = 0, c = −1, t = (0 + √4)/2 = 1, dan r(x) = (0,6, 0,8) = x! Contoh lain: f(x) = (0, 0), x = (0,3, 0,4) memberi a = 0,25, b = 0, c = −1, t = 2, r(x) = (0,6, 0,8) ∈ S¹. Latihan: hitung r(x) bila f(x) = (0,6, 0) dan x = (0,6, 0,5).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada hasil kali dalam standar ℝ² (dan sesungguhnya langsung sah di ℝ^n).</p>
  <h4>Keterkaitan</h4><p>Rumus t(x) dipakai langsung pada verifikasi kontinuitas di Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Memilih akar kuadrat bertanda minus (−b − √Δ)/(2a), yang selalu menghasilkan t ≤ 0 dan menembak ke belakang f(x) sehingga r(x) ≠ x pada x ∈ S¹.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Kontinuitas dan Sifat Identitas di Batas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa r: D² → S¹ yang dibangun di Bab 8.B kontinu di seluruh D² dan memenuhi r(x) = x untuk setiap x ∈ S¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelancaran setiap operasi aljabar pada t(x) dan memverifikasi bahwa x ∈ S¹ memberi t(x) = 1 [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Kontinuitas a, b, c karena f dan operasi hasil kali dalam kontinu. Bukti penyebut 2a = 2‖x − f(x)‖² &gt; 0 di seluruh D². Pembuktian diskriminan Δ ≥ 0 sehingga akar kuadrat kontinu. Kasus x ∈ S¹: ‖x‖ = 1 sehingga akar t = 1 memenuhi persamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat batas retraksi: untuk setiap x ∈ S¹ (‖x‖ = 1), ‖f(x) + 1·(x − f(x))‖² = ‖x‖² = 1 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti t(x) = 1 saat x ∈ S¹: pada persamaan kuadrat g(t) = at² + bt + c, diketahui a &gt; 0, c ≤ 0, dan g(1) = ‖x‖² − 1 = 0. Karena produk dua akar adalah c/a ≤ 0, akar kedua memenuhi t₂ ≤ 0 &lt; 1, sehingga satu-satunya akar positif (yaitu t(x)) adalah 1. Maka r(x) = f(x) + 1·(x − f(x)) = x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus tepi: x = (1, 0) ∈ S¹ dan f(x) = (1, 0) tidak boleh terjadi karena asumsi tanpa titik tetap. Bagaimana jika x = (1, 0) dan f(x) = (0, 1)? Maka v = (1, −1), a = 2, b = −2, c = 0, Δ = 4, t = (2 + 2)/4 = 1, dan r(x) = (1, 0) = x! Latihan: periksa kasus batas ‖f(x)‖ = 1 dengan x ∈ int(D²) (misal x = (0, 0), f(x) = (1, 0)).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengecek kontinuitas; sifat keterdiferensialan (smoothness) tidak dibutuhkan dalam argumen π₁.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan konstruksi yang langsung dipakai dalam bukti Brouwer di Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Merasa cemas ketika c = 0 (yaitu f(x) ∈ S¹) dan takut akar berubah menjadi 0; karena t₂ = 0 dan t₁ = 1 &gt; 0, t₁ tetap positif tegas saat x ∈ S¹.</p>
  </details>
  <details>
  <summary><h3>D. Alternatif Konstruksi Retraksi dari Segmen Garis</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa cara lain menyusun r(x) dengan memilih titik potong segmen f(x)x dengan S¹ secara geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rumus t(x) berpusat di f(x) dengan rumus berpusat di x: r(x) = x + s(x)·(x − f(x)) [S1].</p>
  <h4>Poin bahasan</h4><p>Translasi parameter s = t − 1 ≥ 0. Persamaan kuadrat baru: ‖v‖²s² + 2⟨x, v⟩s + (‖x‖² − 1) = 0. Keunggulan: ketika x ∈ S¹, suku konstan langsung 0 dan ⟨x, v⟩ = ⟨x, x − f(x)⟩ = 1 − ⟨x, f(x)⟩ &gt; 0!</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter translasi s(x) = t(x) − 1 ≥ 0 dengan r(x) = x + s(x)(x − f(x)) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi di x ∈ S¹: karena ‖f(x)‖ ≤ 1 dan f(x) ≠ x, Cauchy–Schwarz memberi ⟨x, f(x)⟩ &lt; ‖x‖·‖f(x)‖ ≤ 1, sehingga 2⟨x, v⟩ &gt; 0. Jadi s²·a + s·b = 0 punya akar 0 dan −b/a &lt; 0, sehingga akar s ≥ 0 unik adalah s(x) = 0 dan r(x) = x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x = (0,6, 0,8) ∈ S¹ dan f(x) = (0, 0). Maka ⟨x, v⟩ = ⟨x, x⟩ = 1 &gt; 0, ‖x‖² − 1 = 0, sehingga s = 0 dan r(x) = x. Latihan: tunjukkan bahwa s(x) = 0 untuk x ∈ S¹ juga mudah diverifikasi lewat fungsi implisit.</p>
  <h4>Batas Cakupan</h4><p>Ekuivalen secara aljabar dengan Bab 8.B; sekadar menawarkan penyederhanaan bukti di S¹.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca yang membaca referensi Hatcher [S1] memahami perbedaan penulisan dengan Munkres [S2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan akar s = −b/a saat x ∈ S¹ dan lupa bahwa ⟨x, v⟩ &gt; 0 memaksa akar tak negatif menjadi 0.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Tandingan Bila Syarat Cakram Dilanggar</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa ruang-ruang sederhana yang mirip cakram namun memiliki pemetaan kontinu bebas titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis 4 contoh tandingan klasik: cakram terbuka, lingkaran S¹, anulus, dan cakram tak terbatas ℝ² [S2].</p>
  <h4>Poin bahasan</h4><p>Translasi pada ℝ². Rotasi tak nol pada S¹ dan anulus. Pengecilan/pergeseran pada cakram terbuka { |z| &lt; 1 } via f(z) = (z + 1)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta bebas titik tetap f: X → X memenuhi f(x) ≠ x untuk seluruh x ∈ X [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langsung: (1) pada ℝ², f(z) = z + 1 (tak terbatas); (2) pada S¹, f(z) = −z (tidak kontraktibel / tak terisi); (3) pada cakram terbuka int(D²), f(z) = (1 + z)/2 (tidak kompak; titik tetap 1 hilang di batas!); (4) pada anulus {1/2 ≤ |z| ≤ 1}, f(z) = i·z (berlubang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh menarik: pada cakram terbuka int(D²), f(x, y) = ((x + 1)/2, y/2) memetakan seluruh cakram ke dalam dirinya sendiri tanpa satu pun titik tetap. Latihan: konstruksikan pemetaan kontinu bebas titik tetap pada gabungan dua cakram tertutup terpisah.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani contoh tandingan di ℝ²; contoh tak kompak di ruang Hilbert berdimensi tak hingga disinggung di Bab 10.E.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tajam mengapa setiap kata dalam hipotesis Teorema Brouwer (kompak, cembung, kontinu, memetakan ke diri sendiri) bersifat esensial.</p>
  <h4>Kesalahan umum</h4><p>Mengira suatu fungsi f: D² → ℝ² kontinu wajib punya titik tetap; citra f(D²) wajib tetap berada di dalam D² (misal f(z) = z + 2 jelas tidak punya titik tetap).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teorema Titik Tetap Brouwer pada Dimensi 2</h2></summary>
<p><strong>Catatan:</strong> Bab ini merampungkan bukti Teorema Titik Tetap Brouwer pada cakram D² serta mengembangkan konsekuensi geometris dan aljabarnya pada bidang, termasuk teorema titik tetap bagi matriks stokastik 3×3.</p>
  <details>
  <summary><h3>A. Bukti Lengkap Teorema Titik Tetap Brouwer (n = 2)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan konstruksi retraksi sinar Bab 8 dengan Teorema Non-Retraksi Bab 3 untuk membuktikan Brouwer dimensi 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan bukti formal dan tuntas bahwa setiap f: D² → D² kontinu mempunyai minimal satu titik tetap [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Rangkuman hipotesis (domain D², kontinu, kodomain ⊆ D²). Bukti kontradiksi 3 baris. Catatan bahwa teorema menjamin eksistensi, bukan ketunggalan dan bukan algoritma.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Titik Tetap Brouwer (n = 2): setiap pemetaan kontinu f: D² → D² memiliki setidaknya satu x* ∈ D² dengan f(x*) = x* [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: andaikan ∀x ∈ D², f(x) ≠ x. Bangun retraksi kontinu r: D² → S¹ dari Bab 8.B–8.C. Maka r* ∘ i* = id_{π₁(S¹)} memfaktorkan id_ℤ melalui π₁(D²) = {0}, kontradiksi. Maka ∃ x* ∈ D² dengan f(x*) = x*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(z) = 0,5·i·z̄ + 0,2 memetakan D² ke D² (karena |f(z)| ≤ 0,7 ≤ 1), maka wajib punya titik tetap (verifikasi cepat: z = x + iy memberi x = 0,5y + 0,2 dan y = 0,5x, sehingga x = 0,2/0,75 = 4/15 dan y = 2/15). Latihan: gunakan Brouwer untuk membuktikan adanya solusi sistem x = cos(y)/2, y = sin(x)/2 pada cakram satuan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dimensi 2; pembuktian Brouwer untuk dimensi n ≥ 3 memerlukan homologi singular (Buku 31–33) atau Lema Sperner.</p>
  <h4>Keterkaitan</h4><p>Puncak kedua dari Buku 28; menjadi fondasi langsung bagi Bab 10 (domain cembung, Perron–Frobenius, dan permainan).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan titik tetap f: D² → D² harus tunggal; contoh f = id_{D²} memiliki tak terhingga banyak titik tetap.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Brouwer untuk Peta pada Batas S¹ ke Dalam D²</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan versi yang sedikit lebih kuat: jika f: D² → ℝ² kontinu dan f(S¹) ⊆ D², maka f masih punya titik tetap di D².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan teorema ini dari versi standar dengan mengomposisikan f bersama proyeksi metrik ke D² [S2].</p>
  <h4>Poin bahasan</h4><p>Konstruksi retraksi proyeksi P: ℝ² → D² dengan P(w) = w jika ‖w‖ ≤ 1 dan P(w) = w/‖w‖ jika ‖w‖ &gt; 1. Peta g = P ∘ f: D² → D² punya titik tetap x*. Pembuktian x* juga merupakan titik tetap f!</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi radial ke cakram: P(w) = w / max(1, ‖w‖) untuk w ∈ ℝ² [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: misalkan x* ∈ D² titik tetap g = P ∘ f, sehingga P(f(x*)) = x*. Jika ‖f(x*)‖ &gt; 1, maka x* = f(x*)/‖f(x*)‖ ∈ S¹, sehingga menurut hipotesis f(S¹) ⊆ D², haruslah ‖f(x*)‖ ≤ 1, kontradiksi! Jadi ‖f(x*)‖ ≤ 1 dan f(x*) = P(f(x*)) = x*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(x, y) = (2 − 2x², 0) mengirim seluruh S¹ ke mana? Di (1, 0), f = (0, 0) ∈ D²; di (0, 1), f = (2, 0) ∉ D² (gagal syarat!). Ambil f(x, y) = (1,5(1 − x² − y²), 0): seluruh S¹ terpetakan ke (0, 0) ∈ D², sehingga f tetap punya titik tetap di int(D²) meski f(0, 0) = (1,5, 0) keluar cakram! Latihan: cari titik tetap eksak f(x, y) = (1,5(1 − x² − y²), 0).</p>
  <h4>Batas Cakupan</h4><p>Hanya memanfaatkan syarat batas lemah f(S¹) ⊆ D²; kondisi inward-pointing yang lebih umum (Leray–Schauder) dibahas dalam analisis fungsional.</p>
  <h4>Keterkaitan</h4><p>Sering digunakan dalam pembuktian eksistensi solusi persamaan diferensial periodik di ℝ².</p>
  <h4>Kesalahan umum</h4><p>Mengira titik tetap g = P ∘ f tidak pernah jatuh pada batas S¹; justru bagian inti bukti memeriksa apakah ‖f(x*)‖ &gt; 1 memaksa x* ∈ S¹.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi: Matriks Non-Negatif dan Teorema Perron–Frobenius (3×3)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap matriks 3×3 berentri positif tegas memiliki vektor eigen berentri non-negatif (bahkan positif) untuk nilai eigen positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Brouwer pada simpleks standar Δ² = {(x, y, z) ∈ ℝ³ : x, y, z ≥ 0, x + y + z = 1} untuk membuktikan eksistensi vektor eigen Perron–Frobenius [S2][S5].</p>
  <h4>Poin bahasan</h4><p>Homeomorfisme Δ² ≅ D². Definisi pemetaan f(v) = Av / (∑_i (Av)_i). Mengapa A &gt; 0 (atau A ≥ 0 tanpa kolom nol) menjamin penyebut tidak pernah nol. Analisis titik tetap Av* = λv* dengan λ = ∑(Av*)_i &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpleks standar 2-dimensi: Δ² = {v ∈ ℝ³ : v_i ≥ 0, ∑_{i=1}^3 v_i = 1} [S5]. Matriks stokastik kolom memiliki ∑_i A_{ij} = 1 sehingga Av ∈ Δ² langsung tanpa normalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk matriks A ∈ ℝ^{3×3} dengan A_{ij} &gt; 0: definisikan f: Δ² → Δ² oleh f(v) = Av / ‖Av‖_1. Karena A_{ij} &gt; 0 dan v ≠ 0, maka (Av)_i &gt; 0 untuk setiap i sehingga ‖Av‖_1 &gt; 0 dan f kontinu. Menurut Brouwer, ∃ v* ∈ Δ² dengan Av* = λv* di mana λ = ‖Av*‖_1 &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh matriks stokastik kolom: A = [[0,5, 0,2, 0,3], [0,3, 0,6, 0,1], [0,2, 0,2, 0,6]]. Vektor tetap v* ∈ Δ² memenuhi Av* = v* (distribusi stasioner rantai Markov 3 keadaan!). Latihan: buktikan bahwa jika v* titik tetap dan A_{ij} &gt; 0, maka seluruh komponen v*_i pasti positif tegas (tidak ada yang 0).</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan eksistensi nilai/vektor eigen positif dimensi 3; ketunggalan dan kesederhanaan nilai eigen Perron dibahas di aljabar linier.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana topologi cakram memecahkan teorema utama aljabar matriks dan probabilitas rantai Markov.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan f(v) = Av/‖Av‖_1 pada matriks non-negatif yang memiliki satu kolom nol penuh, sehingga ‖Av‖_1 bisa bernilai 0 pada titik sudut simpleks.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan dengan Teorema Titik Tetap Banach</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat eksistensi murni Brouwer dengan sifat konstruktif-tunggal kontraksi Banach.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hipotesis, kesimpulan, dan batas aplikasi antara Brouwer dan Banach pada cakram D² [S2].</p>
  <h4>Poin bahasan</h4><p>Syarat kontraksi d(f(x), f(y)) ≤ k·d(x, y) dengan k &lt; 1. Keunggulan Banach: titik tetap tunggal dan iterasi Picard x_{n+1} = f(x_n) pasti konvergen. Keunggulan Brouwer: tidak butuh k &lt; 1 maupun konstanta Lipschitz.</p>
  <h4>Definisi &amp; notasi</h4><p>Banach membutuhkan ruang metrik lengkap + konstanta kontraksi 0 ≤ k &lt; 1; Brouwer membutuhkan ruang cembung kompak (D²) + kontinuitas saja [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks perbandingan: (1) Brouwer: eksistensi ya, ketunggalan tidak, algoritma iterasi tidak dijamin (rotasi z ↦ iz punya titik tetap 0 namun iterasi tak pernah konvergen dari z₀ ≠ 0); (2) Banach: eksistensi ya, ketunggalan ya, iterasi konvergen geometris O(k^n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(x, y) = (−y, x) (rotasi 90° di D²) memenuhi Brouwer tetapi tidak memenuhi Banach (k = 1); iterasi dari (1, 0) berputar selamanya tanpa pernah mencapai (0, 0). Latihan: uji apakah f(z) = 0,5·z + 0,25 memenuhi kedua teorema tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan bukti ulang Banach (sudah dibahas pada Buku 04–05 ruang metrik).</p>
  <h4>Keterkaitan</h4><p>Mencegah pembaca menyangka iterasi x_{n+1} = f(x_n) pasti konvergen setiap kali Brouwer berlaku.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengaproksimasi titik tetap Brouwer dengan iterasi sederhana pada peta yang hanya kontinu atau isometrik.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Pendekatan Titik Tetap dan Titik ε-Tetap</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis apa yang terjadi pada barisan pemetaan kontinu f_n → f secara seragam pada D².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika x_n titik tetap f_n dan f_n → f seragam di D², maka setiap titik limit barisan (x_n) adalah titik tetap f [S2].</p>
  <h4>Poin bahasan</h4><p>Ekstraksi sub-barisan konvergen x_{n_k} → x* melalui kekompakan D². Bukti ‖f(x*) − x*‖ ≤ ‖f(x*) − f(x_{n_k})‖ + ‖f(x_{n_k}) − f_{n_k}(x_{n_k})‖ + ‖x_{n_k} − x*‖ → 0. Konsep titik ε-tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik ε-tetap (ε-fixed point) memenuhi ‖f(x) − x‖ &lt; ε [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: bila f_n konvergen seragam ke f, maka ∀η &gt; 0, ∃N sehingga ∀n ≥ N, sup_{x∈D²} ‖f_n(x) − f(x)‖ &lt; η. Memakai kontinuitas f dan x_{n_k} → x*, didapat f(x*) = x*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f_n(x, y) = ((1 − 1/n)x, (1 − 1/n)y) konvergen seragam ke id_{D²}. Semua titik tetap f_n adalah (0, 0), yang memang titik tetap id_{D²}. Latihan: periksa apakah syarat konvergensi titik demi titik (bukan seragam) cukup menjamin limit titik tetap tetap titik tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan komputasional titik tetap Scarf atau kompleksitas PPAD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat analitik Brouwer sebelum beralih ke aplikasi luar pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan himpunan titik tetap Fix(f_n) pasti konvergen ke seluruh himpunan Fix(f) (pada contoh di atas Fix(f_n) = {(0,0)} bukan seluruh D²).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Variasi dan Aplikasi Teorema Titik Tetap Brouwer</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas Brouwer dari D² ke domain cembung kompak planar umum serta menerapkan hasilnya pada keseimbangan permainan 2-strategi/3-strategi dan solusi sistem persamaan non-linear.</p>
  <details>
  <summary><h3>A. Transfer Brouwer ke Domain Cembung Kompak di ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Brouwer berlaku pada setiap himpunan cembung kompak tak kosong K ⊆ ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus interior kosong (ruas garis/titik) maupun interior tak kosong (homeomorfik ke D²) secara lengkap [S2].</p>
  <h4>Poin bahasan</h4><p>Klasifikasi dimensi afin K ⊆ ℝ²: dimensi 0 (titik tunggal), dimensi 1 (ruas garis kompak [a, b], diselesaikan dengan Teorema Nilai Antara), dimensi 2 (int(K) ≠ ∅, homeomorfik ke D² lewat Bab 3.C). Konjugasi g = h⁻¹ ∘ f ∘ h.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain cembung kompak K ⊆ ℝ² dengan homeomorfisme h: D² → K bila int(K) ≠ ∅ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila g = h⁻¹ ∘ f ∘ h: D² → D², maka Brouwer memberi y* ∈ D² dengan g(y*) = y*. Terapkan h: f(h(y*)) = h(y*), jadi x* = h(y*) ∈ K titik tetap f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persegi satuan [0, 1]² dan segitiga Δ² keduanya berdimensi afin 2. Untuk segitiga dengan titik sudut v₁, v₂, v₃, setiap titik dinyatakan unik oleh koordinat barysentrik λ₁v₁ + λ₂v₂ + λ₃v₃. Latihan: buktikan setiap himpunan kompak cembung K ⊆ ℝ² dengan interior kosong pasti berupa satu titik atau satu ruas garis tertutup.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada K ⊆ ℝ²; untuk dimensi lebih tinggi K ⊆ ℝ^n diperlukan Brouwer dimensi n.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3.C dan Bab 9.A menjadi teorema aplikasi siap pakai untuk Bab 10.B–10.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan proyeksi radial untuk K tanpa memeriksa apakah int(K) tak kosong.</p>
  </details>
  <details>
  <summary><h3>B. Eksistensi Keseimbangan Nash pada Permainan Berstrategi 3</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan eksistensi keseimbangan Nash campuran simetris untuk permainan 2-pemain dengan 3 strategi murni pada simpleks strategi Δ² serta menjelaskan batas dimensi untuk permainan tak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Brouwer 2D secara cermat pada permainan simetris 3-strategi (satu ruang strategi Δ²) dan menjelaskan batas dimensi untuk permainan tak simetris [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Konstruksi peta perbaikan Nash (Nash's map) T: Δ² → Δ² untuk permainan simetris 2-pemain 3-strategi. Definisi gain g_i(p) = max(0, u(e_i, p) − u(p, p)). Bukti titik tetap T(p*) = p* adalah keseimbangan Nash simetris!</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk permainan simetris ber-payoff matriks A ∈ ℝ^{3×3} dan strategi campuran p ∈ Δ²: gain g_i(p) = max(0, (Ap)_i − p^T Ap), dan T_i(p) = (p_i + g_i(p)) / (1 + ∑_j g_j(p)) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti titik tetap adalah Nash: bila T(p*) = p*, maka p*_i·∑g_j(p*) = g_i(p*). Bila ∑g_j(p*) &gt; 0, maka g_i(p*) &gt; 0 hanya ketika p*_i &gt; 0, sehingga semua strategi dalam dukungan p* memiliki payoff &gt; p*^T Ap*, kontradiksi dengan rata-rata tertimbang ∑ p*_i (Ap*)_i = p*^T Ap*. Jadi g_i(p*) = 0 untuk semua i!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permainan Batu-Gunting-Kertas (payoff simetris A = [[0, −1, 1], [1, 0, −1], [−1, 1, 0]]). Titik tetap unik T adalah p* = (1/3, 1/3, 1/3). Latihan: uji secara numerik nilai g_i(p) dan T(p) untuk p = (0,5, 0,5, 0) pada permainan Batu-Gunting-Kertas.</p>
  <h4>Batas Cakupan</h4><p>Catatan batas jujur: permainan tak simetris 2-pemain 3-strategi hidup di Δ² × Δ² (dimensi 4!), sehingga membutuhkan Brouwer 4D; hanya permainan simetris 3-strategi atau tak simetris 2-strategi (Δ¹ × Δ¹ ≅ [0, 1]²) yang cukup ditangani oleh Brouwer 2D!</p>
  <h4>Keterkaitan</h4><p>Memakai langsung Brouwer pada simpleks Δ² dari Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim Δ² × Δ² cukup dibuktikan dengan Brouwer 2D; dimensi ruang produk adalah 2 + 2 = 4.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Nilai Antara Dua Dimensi (Poincaré–Miranda 2D)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika f = (f₁, f₂): [−1, 1]² → ℝ² kontinu dengan tanda berlawanan pada sisi-sisi berseberangan, maka ada nol bersama f₁ = f₂ = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan Teorema Poincaré–Miranda pada persegi [−1, 1]² dari Teorema Titik Tetap Brouwer [S2].</p>
  <h4>Poin bahasan</h4><p>Kondisi tanda: f₁(−1, y) ≤ 0 ≤ f₁(1, y) dan f₂(x, −1) ≤ 0 ≤ f₂(x, 1). Konstruksi peta g(x, y) = (x − ε·f₁(x, y), y − ε·f₂(x, y)) atau g(x, y) = (max(−1, min(1, x − f₁)), max(−1, min(1, y − f₂))). Analisis titik tetap g!</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan g: [−1, 1]² → [−1, 1]² dengan komponen g₁(x, y) = clamp_{[-1,1]}(x − f₁(x, y)) dan g₂(x, y) = clamp_{[-1,1]}(y − f₂(x, y)) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi titik tetap (x*, y*): jika f₁(x*, y*) &gt; 0, maka x* − f₁ &lt; x* sehingga clamp hanya tetap di x* bila x* = −1; namun di x* = −1 diketahui f₁(−1, y*) ≤ 0, kontradiksi! Argumen simetris meniadakan f₁ &lt; 0, f₂ &gt; 0, dan f₂ &lt; 0. Jadi f₁(x*, y*) = f₂(x*, y*) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f₁(x, y) = x + 0,5·sin(y) dan f₂(x, y) = y − 0,5·cos(x) pada [−1, 1]². Cek sisi: f₁(−1, y) ≤ −0,5 &lt; 0 &lt; 0,5 ≤ f₁(1, y) dan f₂(x, −1) ≤ −1 &lt; 0 &lt; 0,5 ≤ f₂(x, 1). Maka wajib ada nol bersama! Latihan: gunakan Poincaré–Miranda 2D pada persegi [−1, 1]² untuk membuktikan bahwa sistem f₁(x, y) = x³ + y − 0,2 = 0 dan f₂(x, y) = y³ − x + 0,1 = 0 memiliki paling sedikit satu solusi bersama di dalam persegi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada persegi 2D; versi n-dimensi ekuivalen dengan Brouwer n-dimensi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Brouwer (Bab 9) dengan keberadaan nol fungsi non-linear bidang (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda pada salah satu sisi sehingga g₁ tetap menempel di x* = +1 ketika f₁ &gt; 0.</p>
  </details>
  <details>
  <summary><h3>D. Keberadaan Solusi Persamaan Non-Linear dengan Sifat Kontraktif Lemah</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pencarian solusi F(x) = 0 pada domain D² menjadi pencarian titik tetap f(x) = x − αF(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan syarat batas agar f(x) = x − αF(x) memetakan D² ke D² sehingga Brouwer menjamin solusi F(x*) = 0 [S2].</p>
  <h4>Poin bahasan</h4><p>Pemilihan skalar α &gt; 0. Syarat sudut ⟨x, F(x)⟩ ≥ 0 di batas S¹. Perbandingan dengan Teorema Poincaré–Miranda pada persegi.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor bidang kontinu F: D² → ℝ². Titik nol F(x*) = 0 identik dengan titik tetap f_α(x) = x − αF(x) untuk setiap α ≠ 0 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ⟨x, F(x)⟩ &gt; 0 di seluruh S¹, definisikan P sebagai proyeksi ke D² dan ambil g = P ∘ f_α untuk sembarang α &gt; 0. Jika x* ∈ S¹ merupakan titik tetap P ∘ f_α, maka x* − αF(x*) = λx* dengan λ ≥ 1, sehingga −α⟨x*, F(x*)⟩ = (λ − 1)‖x*‖² ≥ 0, kontradiksi dengan ⟨x*, F(x*)⟩ &gt; 0! Jadi x* ∈ int(D²) dan F(x*) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: F(x, y) = (x + 0,5y³, y − 0,5x³). Pada S¹: ⟨(x, y), F(x, y)⟩ = x² + y² + 0,5(xy³ − x³y) = 1 + 0,5xy(y² − x²) ≥ 1 − 0,25 = 0,75 &gt; 0. Maka F wajib punya nol di int(D²) (memang (0, 0)!). Latihan: uji syarat ⟨x, F(x)⟩ &gt; 0 untuk F(x, y) = (x + 0,2y + 0,1, y − 0,2x + 0,1).</p>
  <h4>Batas Cakupan</h4><p>Hanya menjamin keberadaan solusi; metode numerik Newton untuk aproksimasi solusi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi medan vektor mengarah ke luar/dalam untuk Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kondisi ⟨x, F(x)⟩ &lt; 0 dengan f_α = x − αF(x); bila F mengarah ke dalam, gunakan f_α = x + αF(x).</p>
  </details>
  <details>
  <summary><h3>E. Batas Brouwer pada Dimensi Tak Hingga (Catatan Peringatan)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dengan contoh tandingan eksplisit bahwa Brouwer gagal pada bola satuan tertutup ruang Hilbert ℓ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kekompakan tertutup-terbatas (Heine–Borel) di ℝ² menjadi krusial bagi validitas Teorema Brouwer [S2].</p>
  <h4>Poin bahasan</h4><p>Definisi ruang ℓ² dan bola satuan tertutup B = {x ∈ ℓ² : ∑ x_k² ≤ 1}. Konstruksi operator Kakutani f(x) = (√(1 − ‖x‖²), x₁, x₂, …). Pembuktian ‖f(x)‖ = 1 dan f tak punya titik tetap!</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang barisan kuadrat terjumlahkan ℓ² dengan norma ‖x‖_2 = (∑_{k=1}^∞ x_k²)^{1/2} [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti tanpa titik tetap: misalkan f(x) = x. Maka x₁ = √(1 − ‖x‖²) ≥ 0 dan x_{k+1} = x_k untuk semua k ≥ 1. Karena ∑ x_k² ≤ 1, deret konstan memaksa x_k = 0 untuk semua k. Substitusi x_1 = 0 memberi √(1 − 0) = 1 = 0, kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh evaluasi: f(0, 0, …) = (1, 0, 0, …) ∈ S^∞. Latihan: tunjukkan bahwa untuk x = (1/2, 1/2, 0, …), ‖x‖² = 1/2 dan f(x) = (1/√2, 1/2, 1/2, 0, …) memiliki norma tepat 1.</p>
  <h4>Batas Cakupan</h4><p>Sekadar catatan batas konseptual; Teorema Titik Tetap Schauder (yang mengembalikan syarat kompak untuk f(B)) dibahas pada analisis fungsional.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Brouwer (Bab 8–10) dengan pemahaman penuh mengenai batas ruang berdimensi hingga.</p>
  <h4>Kesalahan umum</h4><p>Mengira 'tertutup dan terbatas' sudah identik dengan 'kompak' pada ruang vektor normasi sembarang; itu hanya berlaku di dimensi hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Medan Vektor pada Cakram dan Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan Teorema Titik Tetap Brouwer dan derajat pemetaan lingkaran menjadi bahasa medan vektor planar, sebagai jembatan menuju Teorema Bola Berbulu dimensi 2 dan indeks Poincaré–Hopf lokal.</p>
  <details>
  <summary><h3>A. Medan Vektor Tak Nol pada Cakram dan Derajat Batas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis medan vektor kontinu V: D² → ℝ² \ {0} melalui pemetaan lingkaran ternormalisasi v(z) = V(z)/‖V(z)‖.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap medan vektor kontinu tanpa nol pada D² wajib memiliki derajat batas deg(v|_{S¹}) = 0 [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Identifikasi V(x, y) ∈ ℝ² \ {0} dengan fungsi kompleks ℂ \ {0}. Penerapan langsung teorema perluasan Bab 2.D. Konsekuensi bagi medan vektor radial masuk dan radial keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan vektor planar V: D² → ℝ² disebut tak nol (nonvanishing) pada D² bila V(x) ≠ (0, 0) untuk seluruh x ∈ D² [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika V(x) ≠ 0 di seluruh D², maka F(x) = V(x)/‖V(x)‖ kontinu dari D² ke S¹, sehingga deg(F|_{S¹}) = 0. Kontraposisi: jika deg(V|_{S¹}) ≠ 0, maka ∃ x* ∈ D² dengan V(x*) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: medan radial keluar V(x, y) = (x, y) pada S¹ memiliki V = id_{S¹} berderajat +1 ≠ 0, maka wajib punya nol di D² (benar: di (0, 0)). Medan putar V(x, y) = (−y, x) memiliki derajat +1, juga wajib punya nol. Medan seragam V(x, y) = (1, 0) memiliki derajat 0 dan memang bebas nol. Latihan: hitung derajat batas medan kuadrupol V(x, y) = (x² − y², 2xy).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada D²; medan vektor pada manifold kompak berdimensi lebih tinggi memerlukan kelas Euler/karakteristik Euler.</p>
  <h4>Keterkaitan</h4><p>Mengubah bahasa titik tetap Bab 9–10 ke bahasa aliran/medan vektor yang dipakai pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan medan vektor berderajat +1 di S¹ pasti punya sumber (source) di dalam D²; derajat +1 juga dapat dihasilkan oleh pusat (center) atau fokus (spiral).</p>
  </details>
  <details>
  <summary><h3>B. Medan Vektor Mengarah Keluar/Masuk pada Batas S¹</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa medan vektor kontinu yang selalu mengarah ke luar (atau ke dalam) di S¹ pasti memiliki titik nol di interior D².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan lewat homotopi garis lurus bahwa ⟨x, V(x)⟩ &gt; 0 di S¹ memaksa deg(V|_{S¹}) = +1 [S5].</p>
  <h4>Poin bahasan</h4><p>Homotopi H(x, t) = (1 − t)x + tV(x) pada S¹. Verifikasi ⟨x, H(x, t)⟩ &gt; 0 sehingga H(x, t) ≠ 0. Kasus mengarah masuk ⟨x, V(x)⟩ &lt; 0 memberi homotopi ke −x yang juga berderajat +1 (di ℝ²!).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat mengarah keluar (outward-pointing): ⟨x, V(x)⟩ &gt; 0 untuk semua x ∈ S¹; mengarah masuk: ⟨x, V(x)⟩ &lt; 0 untuk semua x ∈ S¹ [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: ⟨x, (1 − t)x + tV(x)⟩ = (1 − t)‖x‖² + t⟨x, V(x)⟩ &gt; 0 untuk seluruh t ∈ [0, 1]. Jadi H(x, t) ≠ 0, maka deg(V|_{S¹}) = deg(id_{S¹}) = +1 ≠ 0. Untuk mengarah masuk, deg(−id_{S¹}) = (−1)² = +1 (di ℝ², rotasi 180°!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: medan vektor f(x) − x untuk f: D² → D² tanpa titik tetap di S¹ memenuhi ⟨x, f(x) − x⟩ = ⟨x, f(x)⟩ − 1 &lt; 0 (mengarah masuk!), langsung mengembalikan bukti Brouwer! Latihan: buktikan bahwa medan vektor V(x, y) = (−x, −y) memiliki derajat +1, bukan −1.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada cakram D²; di bola dimensi ganjil D³, deg(−id_{S²}) = −1 (tetap tak nol!).</p>
  <h4>Keterkaitan</h4><p>Menyediakan bukti paling jernih bagi Teorema Bola Berbulu dimensi 2 melalui pemetaan stereografis di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemetaan antipodal −id pada S¹ berderajat −1; dalam ℂ, −z = e^{iπ}z adalah rotasi 180° sehingga tetap berderajat +1!</p>
  </details>
  <details>
  <summary><h3>C. Medan Vektor Tangensial pada Lingkaran S¹</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis medan vektor kontinu pada D² yang menyinggung batas lingkaran S¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap medan vektor kontinu pada D² yang menyinggung S¹ tanpa nol di S¹ juga memiliki derajat batas +1 dan wajib punya nol di int(D²) [S5].</p>
  <h4>Poin bahasan</h4><p>Syarat tangensial ⟨x, V(x)⟩ = 0 dan V(x) ≠ 0 di S¹. Ekspresi V(x) = λ(x)·Jx dengan J(x, y) = (−y, x) dan λ: S¹ → ℝ \ {0} kontinu. Karena S¹ terhubung, λ bertanda konstan (selalu + atau selalu −).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator rotasi +90° di ℝ²: J(x, y) = (−y, x), memenuhi ⟨x, Jx⟩ = 0 dan ‖Jx‖ = ‖x‖ [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: karena λ(x) ≠ 0 kontinu pada S¹ terhubung, maka λ(x) &gt; 0 untuk semua x (homotopik ke +J) atau λ(x) &lt; 0 untuk semua x (homotopik ke −J). Keduanya adalah rotasi (±90°) pada S¹ sehingga keduanya memiliki derajat +1 ≠ 0!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: medan kecepatan fluida berputar di dalam cangkir bundar yang menyinggung dinding cangkir tanpa stagnasi di tepi pasti memiliki sedikitnya satu titik tenang (stagnation point) di tengah cangkir. Latihan: periksa apakah medan V(x, y) = (x²y, −x³) menyinggung S¹ dan temukan titik nolnya.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan syarat V(x) ≠ 0 pada S¹; bila V(x) boleh nol di tepi S¹, dapat dibuat contoh tanpa nol di int(D²).</p>
  <h4>Keterkaitan</h4><p>Langsung mendasari intuisi Teorema Bola Berbulu untuk aliran angin di permukaan bumi (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan medan tangensial berlawanan arah jarum jam (+J) dan searah jarum jam (−J) saling berlawanan derajat (+1 dan −1); keduanya sama-sama berderajat +1.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Indeks Titik Kritis Planar (Sumber, Pelana, Dipol)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung indeks lokal berbagai tipe titik kritis medan vektor menggunakan derajat lilit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi indeks +1 (sumber/sink/pusat), −1 (pelana/saddle), dan +2 (dipol) secara aljabar melalui matriks Jacobian atau bilangan kompleks [S5].</p>
  <h4>Poin bahasan</h4><p>Kasus linier V(x) = Ax dengan det(A) ≠ 0: ind(V, 0) = sgn(det A). Kasus non-linier: pelana (x, −y), monyet/monkey saddle (x² − y², −2xy), dan dipol (x² − y², 2xy).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk matriks invertibel A ∈ GL(2, ℝ), tanda determinan sgn(det A) ∈ {−1, +1} menentukan orientasi lokal peta linier [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: (1) untuk V linier Ax dengan det A ≠ 0, hitung det A: positif → indeks +1, negatif → indeks −1; (2) untuk V non-linier homogen derajat k dalam z atau z̄, z^k memberi +k dan z̄^k memberi −k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik pelana V(x, y) = (x, −y) memiliki det [[1, 0], [0, −1]] = −1 sehingga indeks −1. Dipol V(z) = z² = (x² − y², 2xy) memiliki indeks +2. Pelana monyet V(z) = z̄² = (x² − y², −2xy) memiliki indeks −2. Latihan: hitung indeks V(x, y) = (2x + y, x − 3y).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi indeks topologis; analisis kestabilan dinamis nilai eigen kompleks (spiral stabil vs. tak stabil) berada pada persamaan diferensial.</p>
  <h4>Keterkaitan</h4><p>Alat hitung konkret untuk analisis medan vektor S² pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira sumber dan sink memiliki indeks berlawanan (+1 dan −1); keduanya sama-sama memiliki det A &gt; 0 sehingga sama-sama berindeks +1.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Titik Kritis dan Prinsip Indeks Gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menguji secara operasional mengapa dua titik pelana saja tidak dapat hidup sendirian di dalam cakram dengan aliran radial keluar di batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aditivitas indeks untuk memeriksa kelayakan konfigurasi titik kritis planar yang diberikan [S5].</p>
  <h4>Poin bahasan</h4><p>Persamaan keseimbangan indeks: ∑ ind(V, p_j) = deg(V|_{S¹}). Pembuktian mustahilnya hanya ada pelana (indeks −1) bila batas mengarah keluar (+1).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi titik kritis terisolasi {p₁, …, p_k} ⊂ int(D²) dengan indeks {i₁, …, i_k} harus memenuhi ∑_{j=1}^k i_j = deg(V|_{S¹}) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan: bila aliran di S¹ radial keluar (deg = +1) dan ada n_s titik pelana (indeks −1) serta n_c sumber/sink/pusat (indeks +1), maka n_c − n_s = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem ekologi atau fluida di cakram bundar dengan aliran keluar memiliki 2 sumber dan 1 pelana: 2 − 1 = 1 (sah!). Mustahil hanya memiliki 1 sumber dan 1 pelana (1 − 1 = 0 ≠ 1). Latihan: rancang rumus eksplisit medan vektor di D² dengan 2 sumber (misal di ±0,5) dan 1 pelana (di 0), lalu cek derajat di S¹.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan vektor ber-titik kritis terisolasi; tidak mencakup titik singular kurva penuh.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri persiapan medan vektor planar sebelum loncat ke geometri bola S² (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Melupakan potensi keberadaan titik kritis derajat tinggi (seperti dipol +2) saat hanya menghitung sumber (+1) dan pelana (−1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Teorema Bola Berbulu (Dimensi 2) dan Medan Vektor pada S²</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bukti lengkap Teorema Bola Berbulu pada S² dengan memanfaatkan proyeksi stereografis dan perhitungan indeks medan vektor planar dari Bab 11.</p>
  <details>
  <summary><h3>A. Definisi Medan Vektor Singgung pada Bola S²</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan konsep medan vektor kontinu yang menyinggung permukaan bola satuan S² ⊂ ℝ³.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi syarat ortogonalitas ⟨x, V(x)⟩ = 0 untuk setiap x ∈ S² dan menyajikan contoh medan yang hanya memiliki satu atau dua nol [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Bidang singgung T_x S² = {v ∈ ℝ³ : ⟨x, v⟩ = 0}. Contoh rotasi bumi V(x, y, z) = (−y, x, 0) dengan dua titik nol di kutub (0, 0, ±1). Contoh dipol dengan satu titik nol di kutub utara (0, 0, 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan vektor singgung kontinu pada S² adalah fungsi kontinu V: S² → ℝ³ sedemikian sehingga ⟨x, V(x)⟩ = 0 untuk semua x ∈ S² [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ortogonalitas untuk rotasi bumi: ⟨(x, y, z), (−y, x, 0)⟩ = −xy + xy + 0 = 0. Titik nol terjadi saat (−y, x, 0) = (0, 0, 0) ⇒ x = y = 0 ⇒ z = ±1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh medan dengan dua nol (kutub utara dan selatan): V₁(x, y, z) = (−y, x, 0). Contoh aliran dari kutub selatan ke utara (gradien tinggi z): V₂(x, y, z) = (−xz, −yz, 1 − z²). Latihan: buktikan bahwa V₂ benar-benar menyinggung S² dan tentukan seluruh titik nolnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani S²; teorema umum untuk semua bola berdimensi genap S^{2k} membutuhkan derajat homologi.</p>
  <h4>Keterkaitan</h4><p>Menjadi konteks langsung bagi pembuktian tak adanya V tak nol di Bab 12.B–12.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat ⟨x, V(x)⟩ = 0; medan normal keluar V(x) = x memang tak pernah nol di S², tetapi tidak menyinggung S².</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi Stereografis dan Transformasi Medan Vektor</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan medan vektor singgung pada S² \ {N} ke medan vektor planar pada ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rumus proyeksi stereografis dari kutub utara N = (0, 0, 1) dan memeriksa perilaku derajat medan vektor di dekat N [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Peta σ_N(x, y, z) = (x/(1 − z), y/(1 − z)) beserta inversnya σ_N⁻¹(u, v) = (2u, 2v, u² + v² − 1)/(u² + v² + 1). Transformasi diferensial dσ_N yang mengawetkan sudut (konformal). Perubahan arah medan konstan saat diproyeksikan ke kutub selatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi stereografis σ_N: S² \ {N} → ℝ² dan proyeksi dari kutub selatan σ_S: S² \ {S} → ℝ² [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila V kontinu dan tak nol di seluruh S², khususnya V(N) ≠ 0. Di dekat kutub utara, dalam peta σ_S (di mana N adalah titik asal (0, 0)), medan σ_S* V mendekati vektor konstan tak nol c = (a, b) ≠ 0. Peta peralihan antar-bagan koordinat adalah inversi kompleks w = 1/z (atau z̄⁻¹ = z/|z|²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: medan konstan horizontal di bidang (u, v) yaitu W(u, v) = (1, 0) dipetakan ke sekitar titik tak hingga; lewat perubahan koordinat w = 1/z (sehingga z = 1/w), vektor kecepatan konstan dw/dt = 1 pada bagan w bertransformasi ke bagan z menurut dz/dt = (dz/dw)(dw/dt) = (−1/w²)(1) = −z². Pada lingkaran |z| = ε dengan orientasi berlawanan jarum jam (z = εe^{iθ}), vektor −z² = −ε²e^{2iθ} berputar dua kali dalam arah positif sehingga memiliki derajat (indeks) +2 di titik asal bagan z (kutub utara)! Latihan: hitung derajat medan (−y, x, 0) pada σ_N dan σ_S, lalu jumlahkan kedua indeks (1 + 1 = 2!).</p>
  <h4>Batas Cakupan</h4><p>Transformasi Jacobian ditulis dalam bentuk operasional 2D/kompleks tanpa mensyaratkan teori manifold Riemannian umum.</p>
  <h4>Keterkaitan</h4><p>Kunci bukti Teorema Bola Berbulu S² tanpa perlu menggunakan homologi H₂(S²).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan medan konstan di bagan σ_S tetap memiliki indeks 0 di bagan σ_N; justru perubahan koordinat inversi menghasilkan indeks +2 (sejalan dengan χ(S²) = 2!).</p>
  </details>
  <details>
  <summary><h3>C. Bukti Teorema Bola Berbulu (n = 2)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan tidak ada medan vektor singgung kontinu yang tak pernah nol di seluruh S².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti tuntas dari perhitungan indeks +2 pada bagan stereografis dan kontradiksi derajat 0 di ℝ² [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Asumsi kontradiksi: V kontinu tak nol di S². Proyeksi V ke W = dσ_N(V) yang tak nol di seluruh ℝ². Perhitungan deg(W|_{|z|=R}) = +2 menggunakan hubungan inversi dengan kutub utara. Kontradiksi dengan deg = 0 karena W tak nol pada cakram D_R!</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Bola Berbulu (Hairy Ball Theorem) pada S²: setiap medan vektor singgung kontinu V: S² → ℝ³ wajib memiliki minimal satu titik p ∈ S² dengan V(p) = 0 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: bila V(p) ≠ 0 di S², maka W di ℝ² bebas nol sehingga W_0(W|_{|z|=R}) = 0. Di sisi lain, di sekitar kutub utara N (dalam peta σ_S), V mendekati vektor konstan tak nol w₀ ≠ 0. Melalui peta transisi inversi kompleks w = 1/z, vektor w₀ di w terpetakan menjadi −z²·w₀ di z, yang memiliki derajat W_0(−z²w₀|_{|z|=R}) = +2. Kontradiksi: 0 = 2!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi: rotasi bumi V(x, y, z) = (−y, x, 0) mempunyai 2 nol berindeks +1 dan +1 (jumlah 2). Medan dipol dari proyeksi medan konstan (1, 0) memiliki tepat 1 nol di kutub utara berindeks +2 (jumlah 2). Latihan: verifikasi bahwa pada bola S² tidak mungkin hanya ada 1 nol berindeks +1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan kasus dimensi genap tinggi S^{2k} (k ≥ 2).</p>
  <h4>Keterkaitan</h4><p>Memadukan konsep indeks Bab 11 dan menyandingkan S² dengan pembuktian Borsuk–Ulam di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan jumlah nol pada S² harus selalu 2; yang benar adalah jumlah INDEKS semua nol harus 2, sehingga satu nol tunggal berindeks +2 dimungkinkan.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Alternatif Melalui Homotopi S² ke Peta Antipodal</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa sifat Bola Berbulu S² setara dengan fakta bahwa id_{S²} tidak homotopik ke −id_{S²}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan medan vektor tak nol V pada S² dengan homotopi kosinus-sinus H(x, t) = cos(πt)x + sin(πt)·(V(x)/‖V(x)‖) [S1].</p>
  <h4>Poin bahasan</h4><p>Pembuktian ‖H(x, t)‖ = 1 untuk seluruh (x, t) ∈ S² × [0, 1] karena ⟨x, V(x)⟩ = 0. Evaluasi di t = 0 memberi x dan t = 1 memberi −x. Kontras dengan S¹ dan S³ yang memiliki medan vektor tak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Homotopi bola besar (great-circle homotopy): H(x, t) = cos(πt)x + sin(πt)U(x) dengan U(x) = V(x)/‖V(x)‖ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: ‖H(x, t)‖² = cos²(πt)‖x‖² + 2cos(πt)sin(πt)⟨x, U(x)⟩ + sin²(πt)‖U(x)‖² = cos²(πt) + 0 + sin²(πt) = 1. Jadi H(x, t) ∈ S² selalu!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh di S¹: U(x, y) = (−y, x) menghasilkan H((x, y), t) = (x cos πt − y sin πt, x sin πt + y cos πt), yaitu rotasi halus dari id_{S¹} ke −id_{S¹}. Contoh di S³ ⊂ ℍ: U(q) = i·q menghasilkan medan vektor tak nol. Latihan: tuliskan medan vektor singgung tak nol eksplisit pada S³ dengan koordinat (x₁, x₂, x₃, x₄).</p>
  <h4>Batas Cakupan</h4><p>Diperlukan fakta id_{S²} ≄ −id_{S²} (tidak dibuktikan lewat π₁ saja, hanya dipakai sebagai pembanding struktur).</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman pembaca antara bukti stereografis murni (Bab 12.C) dan bukti homotopi buku teks Hatcher [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengklaim S² tidak bisa disisir karena 'semua bola S^n tidak bisa disisir'; bola berdimensi ganjil S¹, S³, S⁵ justru selalu punya medan vektor tak nol!</p>
  </details>
  <details>
  <summary><h3>E. Contoh Tandingan pada Torus T² dan Interpretasi Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perubahan topologi dari bola S² (χ = 2) ke torus T² (χ = 0) membolehkan medan vektor tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun medan vektor singgung tak nol pada torus T² = S¹ × S¹ dan mengaitkan Bola Berbulu dengan fenomena meteorologi (mata siklon) [S1].</p>
  <h4>Poin bahasan</h4><p>Konstruksi aliran paralel sepanjang lingkaran bujur atau lintang pada T². Mengapa tidak ada titik tenang pada T². Interpretasi meteorologi: jika angin berembus kontinu di seluruh permukaan bumi, pasti ada setidaknya satu titik dengan kecepatan angin horizontal nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Torus T² = S¹ × S¹ dapat disematkan di ℝ³ dengan koordinat θ, φ ∈ [0, 2π) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Medan vektor tak nol eksplisit pada T²: V(θ, φ) = ∂/∂θ (kecepatan konstan sepanjang lingkaran besar torus), yang selalu memiliki norma positif konstan. Di permukaan bumi S², hipotesis kontinu pada aliran udara horizontal V = (u, v) memaksa ∃ p ∈ S² dengan u(p) = v(p) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada donat T² = {( (2 + cos φ)cos θ, (2 + cos φ)sin θ, sin φ )}, medan V = (−(2 + cos φ)sin θ, (2 + cos φ)cos θ, 0) memenuhi ‖V‖ = 2 + cos φ ≥ 1 &gt; 0 di seluruh torus! Latihan: verifikasi bahwa V tegak lurus terhadap vektor normal permukaan donat di setiap titik.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyentuh batasan model fisik atmosfer (mengabaikan komponen vertikal angin dan batas lapisan atmosfer).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan medan vektor (Bab 11–12) sebelum masuk ke puncak ketiga buku: Teorema Borsuk–Ulam (Bab 13–15).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'selalu ada badai siklon' dari Teorema Bola Berbulu; teorema hanya menjamin adanya titik berangin nol (bisa pula pusat tekanan tinggi/tenang biasa).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Teorema Borsuk–Ulam untuk S¹ dan S²</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bukti lengkap Teorema Borsuk–Ulam pada S¹ (menggunakan Teorema Nilai Antara) dan pada S² (menggunakan pemetaan ganjil S¹ → S¹ serta sifat π₁(S¹) ≅ ℤ).</p>
  <details>
  <summary><h3>A. Teorema Borsuk–Ulam Satu Dimensi (S¹ → ℝ)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap fungsi kontinu f: S¹ → ℝ memiliki sepasang titik antipodal dengan nilai sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkonstruksi fungsi ganjil bantu g(x) = f(x) − f(−x) dan menerapkan Teorema Nilai Antara pada lintasan setengah lingkaran [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Sifat g(−x) = −g(x). Bila g(x₀) = 0 maka selesai; bila g(x₀) &gt; 0 maka g(−x₀) &lt; 0 sehingga TVT memberi c di antara x₀ dan −x₀ dengan g(c) = 0. Interpretasi suhu di khatulistiwa bumi.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Borsuk–Ulam (n = 1): untuk setiap f: S¹ → ℝ kontinu, ∃ x ∈ S¹ sehingga f(x) = f(−x) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: definisikan g(θ) = f(cos θ, sin θ) − f(−cos θ, −sin θ) pada [0, π]. Perhatikan g(π) = −g(0). Jika g(0) = 0 pilih θ* = 0; jika tidak, g(0)·g(π) &lt; 0 sehingga oleh Teorema Nilai Antara ∃ θ* ∈ (0, π) dengan g(θ*) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(x, y) = x² + 3y bahkan memenuhi f(x, y) = f(−x, −y) di sepanjang sumbu-x (y = 0). Contoh tak simetris: f(x, y) = e^x + sin(y). Latihan: buktikan bahwa pada setiap lingkaran batas persegi selalu ada dua titik berlawanan melalui pusat dengan suhu sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani peta S¹ → ℝ; peta S¹ → ℝ² dengan mudah bisa injektif (inklusi standar S¹ ↪ ℝ²).</p>
  <h4>Keterkaitan</h4><p>Langkah pemanasan dan pola pemetaan ganjil g(x) = f(x) − f(−x) yang digunakan ulang untuk S² di Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira f(x) = f(−x) hanya terjadi pada sepasang titik unik; fungsi konstan memenuhi di seluruh S¹.</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan dan Arsitektur Bukti Borsuk–Ulam pada S²</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap pemetaan kontinu f: S² → ℝ² memiliki sepasang titik antipodal dengan nilai sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mereduksi masalah ke ketidakmungkinan pemetaan kontinu ganjil g: S² → S¹ dengan g(−x) = −g(x) [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Konstruksi g(x) = (f(x) − f(−x)) / ‖f(x) − f(−x)‖ bila diasumsikan f(x) ≠ f(−x) untuk seluruh x ∈ S². Pembatasan g ke khatulistiwa S¹ ⊂ S² sebagai peta ganjil S¹ → S¹ (berderajat ganjil!). Pembatasan g ke belahan bumi utara D²₊ sebagai perluasan kontinu (berderajat 0!).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Borsuk–Ulam (n = 2): ∀ f: S² → ℝ² kontinu, ∃ x ∈ S² sehingga f(x) = f(−x) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai kontradiksi: (1) andaikan ∀x ∈ S², f(x) ≠ f(−x); (2) bentuk g: S² → S¹, g(x) = (f(x) − f(−x))/‖f(x) − f(−x)‖ (kontinu dan ganjil); (3) di satu sisi, pembatasan h = g|_{S¹} adalah peta ganjil S¹ → S¹ sehingga deg(h) ganjil (Bab 2.E); (4) di sisi lain, h dapat diperluas kontinu ke belahan utara D²₊ ≅ D² sehingga deg(h) = 0 (Bab 2.D); (5) kontradiksi karena 0 bilangan genap!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh meteorologi klasik: bila suhu T(p) dan tekanan P(p) kontinu di seluruh permukaan bumi S², selalu ada sepasang titik tepat berlawanan di bumi dengan suhu dan tekanan persis sama. Latihan: tuliskan secara eksplisit homeomorfisme proyeksi (x, y, z) ↦ (x, y) dari belahan utara S²₊ ke cakram D².</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembuktian dimensi 2 via π₁(S¹); versi dimensi n ≥ 3 memerlukan homologi atau teori indeks ℤ/2 (di luar cakupan Buku 28).</p>
  <h4>Keterkaitan</h4><p>Puncak ketiga Buku 28; secara eksplisit memadukan Bab 2.D (perluasan ke cakram) dan Bab 2.E (derajat peta ganjil).</p>
  <h4>Kesalahan umum</h4><p>Mengira f: S² → ℝ² sendiri harus berupa peta ganjil; f boleh sembarang fungsi kontinu, fungsi ganjil dibentuk dari selisih g(x) = f(x) − f(−x).</p>
  </details>
  <details>
  <summary><h3>C. Ketidakmungkinan Peta Ganjil S² → S¹ dan Komposisi</h3></summary>
  <p><strong>Catatan:</strong> Menguji implikasi langsung Borsuk–Ulam dalam bahasa pemetaan ekuivarian ℤ/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ekuivalensi antara pernyataan Borsuk–Ulam, ketiadaan peta ganjil S² → S¹, dan ketiadaan peta ganjil D² → S¹ yang ganjil di batas [S3][S4].</p>
  <h4>Poin bahasan</h4><p>Tiga pernyataan ekuivalen: (BU) ∀ f: S² → ℝ² ∃ x: f(x) = f(−x); (Odd) ∄ g: S² → S¹ kontinu dengan g(−x) = −g(x); (Disk) ∄ h: D² → S¹ kontinu dengan h(−z) = −h(z) untuk semua z ∈ S¹.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan g: S^m → S^n dikatakan ekuivarian ℤ/2 (atau ganjil) bila g(−x) = −g(x) untuk setiap x ∈ S^m [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti (BU ⇒ Odd): bila g: S² → S¹ ⊂ ℝ² ganjil ada, terapkan BU untuk memperoleh g(x) = g(−x) = −g(x) ⇒ g(x) = 0, mustahil di S¹! Bukti (Odd ⇒ Disk): bila h: D² → S¹ ganjil di S¹ ada, perluas ke belahan selatan dengan h(x, y, −√(1 − x² − y²)) = −h(−x, −y, √(1 − x² − y²)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inklusi standar S¹ ↪ S² tidak dapat memiliki retraksi ganjil S² → S¹. Latihan: periksa apakah ada pemetaan kontinu f: S² → ℝ² dengan f(−x) = −f(x) tanpa nol (langsung ditolak oleh BU).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengeksplorasi aksi ℤ/2 pada S¹, D², dan S².</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bentuk aljabar peta ekuivarian untuk ruang proyektif ℝP² di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa dalam ekstensi (Odd ⇒ Disk) ke khatulistiwa z = 0, definisi belahan utara dan selatan wajib cocok persis: di z = 0 harus berlaku h(x, y) = −h(−x, −y), tepat karena syarat ganjil di batas!</p>
  </details>
  <details>
  <summary><h3>D. Bukti Langsung Versi Munkres (Menggunakan Homotopi Lingkaran)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan penyajian visual Munkres §57 yang menurunkan garis lintang dari khatulistiwa menuju kutub utara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bagaimana perubahan lintasan lintang h_t(s) = g(cos t cos 2πs, cos t sin 2πs, sin t) menghasilkan homotopi dari peta ganjil ke peta konstan [S2].</p>
  <h4>Poin bahasan</h4><p>Parametrisasi garis lintang pada t ∈ [0, π/2]. Pada t = 0 (khatulistiwa), h_0 adalah peta ganjil sehingga [h_0] berderajat ganjil (≠ 0). Pada t = π/2 (kutub utara), h_{π/2}(s) = g(0, 0, 1) konstan sehingga berderajat 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga lintasan lintang H(s, t) = g(cos(πt/2)cos(2πs), cos(πt/2)sin(2πs), sin(πt/2)) ∈ S¹ untuk (s, t) ∈ [0, 1]² [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap t, H(0, t) = H(1, t) sehingga H adalah homotopi lintasan tertutup di S¹. Menurut Bab 1.C, bilangan lilit konstan terhadap t, sehingga W(H(·, 0)) = W(H(·, 1)) = 0. Padahal H(·, 0) ganjil ⇒ W ganjil ≠ 0, kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bola S² yang dibungkus oleh f(x, y, z) = (x, y), di khatulistiwa g(x, y, 0) = (x, y) punya W = 1, dan di kutub utara f(0, 0, 1) = (0, 0) memang menyebabkan g gagal terdefinisi (titik antipodal N dan S memiliki f(N) = f(S) = (0, 0)!). Latihan: uji di mana g gagal terdefinisi untuk f(x, y, z) = (x + z, y − z).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori pengangkatan penuh dari Bab 1.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesetaraan antara pendekatan belahan bumi (Hatcher) dan pendekatan garis lintang (Munkres).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan garis bujur (meridian) sebagai pengganti garis lintang tanpa memeriksa kecocokan ujung di kedua kutub.</p>
  </details>
  <details>
  <summary><h3>E. Batas Validitas: S² → ℝ³ dan Peta Tak Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tajam mengapa menaikkan dimensi kodomain satu langkah saja menggugurkan Borsuk–Ulam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis contoh tandingan untuk f: S² → ℝ³ (inklusi identitas) dan f: S² → ℝ² tak kontinu [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Kasus 1: f: S² → ℝ³ dengan f(x) = x jelas injektif sehingga f(x) ≠ f(−x) untuk seluruh x. Kasus 2: peta tak kontinu pada S² dengan memilih satu titik dari tiap pasangan antipodal {x, −x} (Aksioma Pemilihan!).</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi kritis Borsuk–Ulam: domain S^n terhadap kodomain ℝ^k hanya menjamin tabrakan antipodal bila k ≤ n [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria gagal: (1) jika k &gt; n, inklusi standar S^n ↪ ℝ^{n+1} ⊆ ℝ^k bebas tabrakan antipodal; (2) jika kontinuitas dibuang, petakan belahan utara tertutup minus separuh khatulistiwa ke (1, 0) dan sisanya ke (−1, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh eksplisit tak kontinu di S²: f(x, y, z) = (1, 0) jika z &gt; 0, atau (z = 0 dan y &gt; 0), atau (z = y = 0 dan x = 1); dan f = (−1, 0) untuk semua titik lainnya. Maka f(−p) = −f(p) ≠ f(p) di seluruh S²! Latihan: periksa apakah ada pemetaan kontinu f: S² → ℝ² yang bersifat f(−x) ≠ f(x) jika kita melubangi satu titik pada S².</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas generalisasi teorema Borsuk–Ulam untuk aksi grup siklik ℤ/p (p prima ganjil).</p>
  <h4>Keterkaitan</h4><p>Membatasi klaim sebelum melompat ke aplikasi ruang proyektif ℝP² (Bab 14) dan pembagian adil (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan teorema Borsuk–Ulam berlaku untuk pemetaan dari S² ke ℝ³.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Ruang Proyektif ℝP², Grup Pokoknya, dan Formulasi Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menafsirkan Teorema Borsuk–Ulam melalui ruang proyeksi real ℝP² = S² / {x ∼ −x} beserta ruang berkover gandanya S² → ℝP², untuk memberi wawasan struktural yang lebih mendalam.</p>
  <details>
  <summary><h3>A. Konstruksi ℝP² sebagai Hasil Bagi Antipodal S²</h3></summary>
  <p><strong>Catatan:</strong> Membangun bidang proyektif real ℝP² dan mengidentifikasi ruang berkover gandanya p: S² → ℝP².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan korespondensi antara pemetaan kontinu ganjil/genap pada S² dengan pemetaan kontinu yang turun ke ℝP² [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Definisi relasi ekuivalensi x ∼ −x pada S². Topologi hasil bagi dan sifat p: S² → ℝP² sebagai kover berlembar 2. Penggambaran sebagai cakram D² dengan titik batas antipodal disatukan.</p>
  <h4>Definisi &amp; notasi</h4><p>ℝP² = S² / (x ∼ −x) dengan proyeksi kanonik p: S² → ℝP², p(x) = [x] = {x, −x} [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat universal hasil bagi: fungsi kontinu f: S² → Y turun menjadi f̄: ℝP² → Y (dengan f = f̄ ∘ p) jika dan hanya jika f bersifat genap: f(−x) = f(x) untuk seluruh x ∈ S².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f(x, y, z) = (x², y², z²) bersifat genap di S², sehingga turun menjadi peta kontinu pada ℝP². Sebaliknya, f(x, y, z) = z bersifat ganjil sehingga tidak terdefinisi pada ℝP². Latihan: buktikan bahwa pemetaan kontinu f: S² → ℝ² turun menjadi pemetaan kontinu f̄: ℝP² → ℝ² pada hasil bagi antipodal jika dan hanya jika f(x) = f(−x) untuk semua x ∈ S².</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani dimensi 2 (ℝP²); struktur CW-kompleks dan kohomologi ℝP^n berada di buku homologi/kohomologi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ruang ℝP² untuk menghitung π₁(ℝP²) ≅ ℤ/2 di Bab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira ℝP² dapat disematkan di ℝ³ tanpa pemotongan diri (self-intersection); penematan di ℝ³ selalu gagal karena teorema Borsuk–Ulam/orientabilitas.</p>
  </details>
  <details>
  <summary><h3>B. Grup Pokok ℝP² ≅ ℤ/2 dan Pembuktiannya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung π₁(ℝP²) ≅ ℤ/2 melalui ruang berkover universal S² → ℝP².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pengangkatan lintasan pada p: S² → ℝP² untuk membuktikan bahwa lintasan antar-titik antipodal mewakili elemen berorde 2 [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Konektivitas dan kesederhanaan-terhubung S² (π₁(S²) = {0}). Pembuktian sifat elemen tak trivial α = [p ∘ γ] dengan γ lintasan dari N ke S. Bukti α² = 1 dan α ≠ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk N = (0, 0, 1) dan S = (0, 0, −1), lintasan γ(t) = (sin πt, 0, cos πt) di S² memproyeksikan lintasan tertutup ω = p ∘ γ di ℝP² [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti π₁(ℝP², [N]) ≅ ℤ/2: karena S² terhubung sederhana, setiap lintasan tertutup β di ℝP² terangkat ke lintasan β̃ di S² mulai dari N dan berakhir di p⁻¹([N]) = {N, S}. Jika berakhir di N, β̃ tertutup di S² (kontraktibel) sehingga [β] = 1. Jika berakhir di S, β homotopik dengan ω sehingga [β] = [ω]. Maka hanya ada 2 elemen: {1, [ω]} ≅ ℤ/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan penuh mengelilingi khatulistiwa S¹ di S² memetakan lintasan ω² di ℝP² yang justru kontraktibel (melompat kembali ke N!). Latihan: jelaskan mengapa grup ℤ/2 tidak memiliki subgrup tak trivial selain {0} dan ℤ/2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bukti penuh bahwa π₁(S²) = {0} (dipakai sebagai prasyarat dari Buku 27).</p>
  <h4>Keterkaitan</h4><p>Diperlukan langsung untuk membuktikan tidak adanya pemetaan ℝP² → ℝP¹ tak trivial pada Bab 14.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis proyektif ℝP¹ ⊂ ℝP² adalah retrak dari ℝP²; hal tersebut ditolak di Bab 14.C karena tidak ada homomorfisme surjektif ℤ/2 → ℤ.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakmungkinan Retraksi ℝP² ke ℝP¹ (ℤ/2 → ℤ)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan tidak ada homomorfisme tak trivial φ: ℤ/2 → ℤ dan menggunakannya untuk menyimpulkan tiadanya retraksi ℝP² → ℝP¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap pemetaan kontinu g: ℝP² → S¹ bersifat nol-homotopik [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Homomorfisme φ: ℤ/2 → ℤ: karena 2φ(1) = φ(2) = φ(0) = 0 dalam ℤ, maka φ(1) = 0. Konsekuensi bagi setiap pemetaan kontinu g: ℝP² → S¹: g*: π₁(ℝP²) → π₁(S¹) adalah peta nol!</p>
  <h4>Definisi &amp; notasi</h4><p>Homomorfisme nol dari ℤ/2 ke ℤ: Hom(ℤ/2, ℤ) = {0} [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ada retraksi r: ℝP² → ℝP¹ ≅ S¹, maka r* ∘ i* = id_{π₁(ℝP¹)} = id_ℤ harus memfaktorkan id_ℤ melalui π₁(ℝP²) ≅ ℤ/2. Karena setiap homomorfisme ℤ/2 → ℤ adalah peta nol, didapat 1 = 0, kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pita Möbius M tertanam di dalam ℝP² sebagai komplemen cakram terbuka. Batas ∂M berderajat 2 dalam π₁(M) ≅ ℤ; saat cakram dilekatkan kembali untuk membentuk ℝP², relasi 2 = 0 ditambahkan. Latihan: gunakan fakta Hom(ℤ/2, ℤ) = {0} untuk membuktikan tidak ada pemetaan kontinu g: ℝP² → S¹ yang membungkus ℝP¹ dengan derajat ganjil.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada target S¹ (ℝP¹); kasus target ℝP² ke ℝP² membutuhkan homologi atau derajat mod 2.</p>
  <h4>Keterkaitan</h4><p>Jembatan struktural dari ℝP² ke Borsuk–Ulam pada Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena ada retraksi lokal maka ada retraksi global; seluruh sifat ℝP² yang tertutup mencegah pemetaan global ke S¹.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Borsuk–Ulam Lewat Pemetaan ℝP² → S¹</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tiadanya peta ganjil S² → S¹ (Bab 13.C) dengan sifat Hom(ℤ/2, ℤ) = {0} di Bab 14.C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bila g: S² → S¹ kontinu ganjil ada, maka g memunculkan pemetaan ḡ: ℝP² → ℝP¹ yang menginduksi homomorfisme tak trivial ℤ/2 → ℤ [S1].</p>
  <h4>Poin bahasan</h4><p>Menyusun peta hasil bagi ḡ([x]) = [g(x)] ∈ S¹/{z ∼ −z} = ℝP¹ ≅ S¹. Mengamati pengangkatan lintasan ω dari N ke S di S² memetakan lintasan antipodal g(N) ke −g(N) di S¹, yang menjadi generator ℝP¹! Kontradiksi dengan Hom(ℤ/2, ℤ) = {0}.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kuadrat z ↦ z² memetakan S¹/{z ∼ −z} secara homeomorfik ke S¹, sehingga ℝP¹ ≅ S¹ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagram komutatif: p₁ ∘ g = ḡ ∘ p₂. Ambil lintasan γ di S² dari N ke S; maka g ∘ γ lintasan di S¹ dari g(N) ke −g(N). Di dalam ℝP¹, lintasan p₁ ∘ g ∘ γ melilit sebanyak bilangan ganjil k (tidak nol!). Maka ḡ*([ω]) = k ≠ 0 dalam π₁(ℝP¹) ≅ ℤ, padahal ḡ*: ℤ/2 → ℤ wajib bernilai 0!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi: untuk g: S² → ℝ² tanpa titik antipodal berlawanan (diandaikan), f(x) = g(x) − g(−x) terdefinisi tanpa nol. Membaginya dengan norma memberi peta ganjil S² → S¹, yang langsung memicu kontradiksi diagram di atas. Latihan: gambar diagram komutatif antara S², ℝP², S¹, dan ℝP¹.</p>
  <h4>Batas Cakupan</h4><p>Menyajikan sudut pandang ekuivalen Hatcher [S1] untuk melengkapi bukti Munkres di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup keterkaitan antara grup pokok ruang berkover ganda dan Teorema Borsuk–Ulam.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ḡ memetakan S² ke ℝP¹; yang memetakan ke ℝP¹ adalah ḡ: ℝP² → ℝP¹, sementara g tetap memetakan S² → S¹.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Lusternik–Schnirelmann untuk Penutupan S² oleh 3 Himpunan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika S² ditutupi oleh 3 himpunan tertutup A₁, A₂, A₃, maka minimal satu himpunan memuat sepasang titik antipodal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Teorema Borsuk–Ulam pada fungsi jarak d(x, A₁) dan d(x, A₂) untuk membuktikan penutupan 3 himpunan pada S² [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Konstruksi f(x) = (d(x, A₁), d(x, A₂)). Penerapan Borsuk–Ulam memberi x* ∈ S² dengan f(x*) = f(−x*). Analisis kasus d(x*, A₁) = 0, d(x*, A₂) = 0, dan keduanya positif (yang memaksa x*, −x* ∈ A₃!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak titik x ke himpunan tertutup tak kosong A: d(x, A) = inf_{a∈A} ‖x − a‖; bersifat kontinu dan bernilai 0 jika dan hanya jika x ∈ A [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: misalkan S² = A₁ ∪ A₂ ∪ A₃ dengan A_i tertutup. Bentuk f: S² → ℝ², f(x) = (d(x, A₁), d(x, A₂)). Borsuk–Ulam memberi x* ∈ S² dengan d(x*, A₁) = d(−x*, A₁) dan d(x*, A₂) = d(−x*, A₂). (i) Jika d(x*, A₁) = 0, maka x*, −x* ∈ A₁; (ii) jika d(x*, A₂) = 0, maka x*, −x* ∈ A₂; (iii) jika keduanya &gt; 0, maka x*, −x* ∉ A₁ ∪ A₂ sehingga haruslah x*, −x* ∈ A₃!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tandingan bila 4 himpunan tertutup dipakai: proyeksikan empat sisi tetrahedron beraturan ke S². Tidak ada satu pun sisi yang memuat pasangan titik antipodal! Latihan: jelaskan mengapa teorema tetap sah bila A₁, A₂, A₃ adalah 3 himpunan terbuka (gunakan penyusutan atau klaim penutup).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kasus S² dengan 3 himpunan; versi n-dimensi dengan n + 1 himpunan mengikuti Borsuk–Ulam n-dimensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka bagi seluruh aplikasi kombinatorial dan geometris di Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sembarang himpunan A_i tanpa syarat tertutup atau terbuka; bila A_i boleh tak terukur/diskret sembarang, S² bahkan bisa dipartisi menjadi 2 himpunan tanpa pasangan antipodal (ambil satu titik per pasang {x, −x}).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Klasik Borsuk–Ulam: Ham Sandwich dan Pemotongan Bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan Teorema Borsuk–Ulam dimensi 2 pada masalah geometri pemotongan adil (fair division) pada bidang ℝ² (sandwich 2 bahan) dan pengiris dua daerah kompak.</p>
  <details>
  <summary><h3>A. Teorema Ham Sandwich pada Bidang ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap dua daerah kompak terukur A₁, A₂ ⊆ ℝ² dapat dibelah tepat dua oleh satu garis lurus yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan arah garis normal u ∈ S² menjadi dua fungsi selisih luas kontinu f(u) = (f₁(u), f₂(u)) dan menerapkan Borsuk–Ulam S² → ℝ² [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Representasi garis terarah di ℝ² melalui vektor normal satuan di S² (trik penyematan ℝ² pada bidang z = 1 di ℝ³!). Pengaitan titik antipodal u dan −u sebagai dua setengah bidang yang saling berlawanan arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap titik u = (a, b, c) ∈ S², definisikan setengah bidang tertutup H_u = {(x, y) ∈ ℝ² : ax + by + c ≥ 0} [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi kontinu: f_i(u) = μ(A_i ∩ H_u) untuk i = 1, 2 (di mana μ adalah luas Lebesgue). Terapkan Borsuk–Ulam S² → ℝ²: ∃ u* ∈ S² dengan f₁(u*) = f₁(−u*) dan f₂(u*) = f₂(−u*). Perhatikan bahwa batas ∂H_u* memiliki luas 0, sehingga μ(A_i ∩ H_u*) + μ(A_i ∩ H_{−u*}) = μ(A_i), maka keduanya tepat sama dengan ½μ(A_i)!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus khusus u* = (0, 0, ±1): H_{(0,0,1)} = seluruh ℝ² sehingga f_i(u*) = μ(A_i) sementara f_i(−u*) = 0; itu tak mungkin sama bila μ(A_i) &gt; 0, jadi garis pemotong selalu berhingga di ℝ²! Latihan: cari garis pemotong simultan untuk cakram satuan di (0, 0) dan persegi [2, 4] × [0, 2].</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan untuk dua objek di ℝ² (yang cukup dengan Borsuk–Ulam S²); tiga objek di ℝ³ (roti, ham, keju 3D) memerlukan Borsuk–Ulam S³.</p>
  <h4>Keterkaitan</h4><p>Aplikasi geometri langsung paling terkenal dari Teorema Borsuk–Ulam S² (Bab 13.B).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kasus u* = (0, 0, ±1) yang melambangkan 'garis di tak hingga'; bukti harus eksplisit menyingkirkan kasus tersebut menggunakan μ(A_i) &gt; 0.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Kontinuitas Fungsi Luas dan Pemisahan Himpunan Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi secara cermat bahwa f_i(u) = μ(A_i ∩ H_u) benar-benar kontinu terhadap u ∈ S².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika setiap garis lurus berpotongan dengan A_i dalam himpunan berluas 0, maka u_n → u berimplikasi μ(A_i ∩ H_{u_n}) → μ(A_i ∩ H_u) [S4].</p>
  <h4>Poin bahasan</h4><p>Kekompakan A_i memastikan batas garis meleset paling banyak sebesar ε. Penerapan Teorema Konvergensi Terdominasi (atau pendekatan langsung dengan pita selebar δ). Kasus tandingan bila A_i berupa himpunan titik diskret (bobot diskret tidak selalu bisa dibelah 1/2!).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi indikator χ_{A_i ∩ H_u}(x, y) untuk setiap (x, y) ∈ ℝ² \ ∂H_u [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena luas garis ∂H_u nol (μ(∂H_u) = 0), untuk hampir semua (x, y) ∈ A_i berlaku lim_{n→∞} χ_{H_{u_n}}(x, y) = χ_{H_u}(x, y). Dengan dominasi |χ| ≤ χ_{A_i} dan μ(A_i) &lt; ∞, Teorema Konvergensi Terdominasi memberi lim μ(A_i ∩ H_{u_n}) = μ(A_i ∩ H_u).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tandingan diskret: misalkan A₁ = {(0, 0)} (1 titik) dan A₂ = {(1, 0)} (1 titik); garis pembagi tepat harus melewati kedua titik itu. Bila ada 3 titik tak segaris di A₁, mustahil membagi 3 menjadi 1,5 dan 1,5 dengan satu garis. Latihan: jelaskan bagaimana melunakkan titik diskret menjadi cakram kecil berjari-jari ε agar teorema Ham Sandwich tetap berlaku.</p>
  <h4>Batas Cakupan</h4><p>Asumsi terukur Lebesgue dengan ukuran berhingga μ(A_i) &lt; ∞ dipakai secara eksplisit tanpa mengembangkan teori ukuran dari nol.</p>
  <h4>Keterkaitan</h4><p>Menjamin keabsahan langkah penggunaan Borsuk–Ulam di Bab 15.A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan teorema Ham Sandwich pada daerah berluas tak hingga (seperti seluruh setengah bidang) tanpa verifikasi keterbatasan ukuran.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan Bidang dengan Garis Ganda dan Kalung Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Borsuk–Ulam satu dimensi dan dua dimensi pada masalah pembagian daerah oleh satu kurva atau dua titik potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Teorema Pembagian Kalung (Necklace Splitting) untuk 2 jenis manik-manik dengan 2 potongan pada segmen [0, 1] [S4].</p>
  <h4>Poin bahasan</h4><p>Pemodelan kalung kontinu pada [0, 1] dengan 2 warna (kepadatan tak negatif). Pemilihan titik potong (x₁, x₂) dari koordinat bola S²: x² + y² + z² = 1 dengan panjang potongan x², y², z²! Definisi selisih pencurian tiap pencuri.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta dari S² ke ℝ² untuk pemotongan [0, 1] menjadi 3 interval dengan panjang p₁ = x², p₂ = y², p₃ = z² (∑ p_j = 1). Tanda dari x, y, z menentukan siapa (pencuri A atau pencuri B) yang mengambil interval tersebut [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan f_k(x, y, z) = ∑_{j=1}^3 sgn(u_j)·μ_k(I_j) untuk k = 1, 2 (di mana u = (x, y, z) ∈ S²). Jelas f bersifat kontinu dan ganjil: f(−u) = −f(u)! Borsuk–Ulam memberi u* dengan f(u*) = f(−u*) = −f(u*) ⇒ f(u*) = (0, 0), artinya pembagian adil!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kalung dengan 2 warna: [0, 1/2] merah dan [1/2, 1] biru. Cukup potong di t₁ = 1/4 dan t₂ = 3/4: I₁ = [0, 1/4] (1/4 merah), I₂ = [1/4, 3/4] (1/4 merah + 1/4 biru), I₃ = [3/4, 1] (1/4 biru). Pencuri A ambil I₂; Pencuri B ambil I₁ dan I₃! Masing-masing mendapat tepat 1/4 merah dan 1/4 biru! Latihan: periksa apakah tanda (+, −, +) pada u = (√0,25, −√0,5, √0,25) menghasilkan f(u) = (0, 0).</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani kasus 2 pencuri dan 2 warna (t = 2, cukup pakai S²); kasus umum k warna memerlukan Borsuk–Ulam S^k.</p>
  <h4>Keterkaitan</h4><p>Salah satu aplikasi kombinatorika paling elegan dalam buku Matoušek [S4] yang hanya membutuhkan Borsuk–Ulam S².</p>
  <h4>Kesalahan umum</h4><p>Menggunakan x, y, z sebagai batas potongan langsung alih-alih x², y², z²; syarat kuadrat wajib dipakai agar panjang tiap potongan selalu tak negatif dan berjumlah 1.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Titik Keseimbangan Tali dan Pusat Luas Bidang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema Titik Potong S² untuk membagi keliling poligon atau satu himpunan kompak oleh dua garis tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap daerah kompak terukur A ⊆ ℝ² dapat dibagi menjadi 4 bagian sama luas oleh dua garis lurus yang saling tegak lurus [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Pemilihan arah θ ∈ [0, π/2]. Untuk setiap θ, ada garis unik L_θ sejajar arah θ dan L_θ^⊥ tegak lurusnya yang masing-masing membagi luas A menjadi tepat setengah. Definisikan g(θ) = selisih luas kuadran I dan II.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi selisih kuadran: misalkan kedua garis L_θ dan L_θ^⊥ memotong A menjadi 4 kuadran dengan luas Q₁, Q₂, Q₃, Q₄ secara siklik. Karena L_θ membelah A, Q₁ + Q₂ = Q₃ + Q₄ = μ(A)/2; karena L_θ^⊥ membelah A, Q₁ + Q₄ = Q₂ + Q₃ = μ(A)/2. Maka Q₁ = Q₃ dan Q₂ = Q₄! [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hanya perlu menyamakan Q₁ = Q₂! Definisikan g(θ) = Q₁(θ) − Q₂(θ). Ketika θ berpindah ke θ + π/2, garis L_θ dan L_θ^⊥ bertukar peran sehingga kuadran I berpindah ke kuadran II dan g(π/2) = −g(0). Dengan Teorema Nilai Antara, ∃ θ* ∈ [0, π/2] sehingga g(θ*) = 0, artinya Q₁ = Q₂ = Q₃ = Q₄ = μ(A)/4!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persegi satuan [0, 1]² jelas dibagi 4 sama luas oleh sumbu x = 0,5 dan y = 0,5. Untuk segitiga sama sisi, garis tinggi dan garis sejajar alas pada jarak √(1/2) memotong dengan rasio yang perlu dicek via θ*. Latihan: buktikan bahwa jika A memiliki garis tak unik yang membagi luas menjadi setengah, kita cukup memilih garis median secara konsisten agar L_θ tetap kontinu.</p>
  <h4>Batas Cakupan</h4><p>Cukup memakai Teorema Nilai Antara (analog Borsuk–Ulam 1D); disertakan sebagai pembanding dimensi agar pembaca tidak berlebihan memakai alat berat S².</p>
  <h4>Keterkaitan</h4><p>Membedakan masalah yang cukup diatasi oleh 1D (kuadran tegak lurus) dengan masalah yang sungguh memerlukan S² (Ham Sandwich 2 daerah).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua kuadran Q₁, Q₂, Q₃, Q₄ harus diperiksa terpisah; sifat aljabar Q₁ + Q₂ = Q₁ + Q₄ otomatis memaksa Q₁ = Q₃ dan Q₂ = Q₄.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Kapan Pembagian Adil Tidak Bisa Bersifat Unik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas kesimpulan eksistensi pada Teorema Ham Sandwich dan Pembagian Kalung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan contoh eksplisit di mana terdapat tak terhingga banyak garis pembelah adil sekaligus menyoroti bahwa teorema topologis tidak memberi algoritma pencarian cepat [S4].</p>
  <h4>Poin bahasan</h4><p>Dua cakram konsentris A₁, A₂: setiap garis melalui pusat bersama membelah keduanya sama rata. Dua daerah tak terhubung dengan simetri titik. Catatan kompleksitas komputasi: eksistensi terjamin, algoritma eksak bergantung pada struktur geometri (poligon vs. kurva umum).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila A₁ dan A₂ keduanya simetris sentral terhadap titik pusat yang sama p₀, maka setiap garis melewati p₀ merupakan solusi Ham Sandwich [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek simetri: refleksi titik x ↦ 2p₀ − x memetakan A_i ∩ H_u secara kongruen ke A_i ∩ H_{−u} untuk setiap garis melalui p₀, sehingga seluruh keluarga garis 1-parameter adalah solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cakram |z| ≤ 1 dan cincin 2 ≤ |z| ≤ 3 memiliki pusat sama (0, 0), jadi setiap garis y = mx adalah pembelah Ham Sandwich. Latihan: rancang sepasang himpunan kompak A₁, A₂ yang garis pembelah Ham Sandwich-nya benar-benar unik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma komputasi geometri Lo–Matoušek–Steiger (O(n) untuk titik planar).</p>
  <h4>Keterkaitan</h4><p>Menjaga sikap kritis mengenai perbedaan 'eksistensi topologis' dan 'ketunggalan/konstruksi algoritmik'.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan satu garis pembelah tunggal dari Teorema Borsuk–Ulam padahal teorema hanya menyatakan keberadaan minimal satu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metode Topologis dalam Kombinatorika dan Geometri Bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan aplikasi lanjutan Borsuk–Ulam pada geometri kombinatorial bidang, khususnya teorema antipodal grafik dan jarak titik pada lingkaran maupun bola.</p>
  <details>
  <summary><h3>A. Teorema Gale–Borsuk dan Lema Tucker Dimensi 2</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan versi kombinatorial diskret dari Teorema Borsuk–Ulam pada triangulasi cakram D².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pernyataan Lema Tucker 2D dan bagaimana Lema Tucker melahirkan bukti diskret dari Borsuk–Ulam S² [S4].</p>
  <h4>Poin bahasan</h4><p>Triangulasi simetris antipodal pada cakram D² (simetri di batas S¹). Pelabelan titik sudut oleh {+1, −1, +2, −2} yang bersifat antipodal di batas: λ(−v) = −λ(v). Kesimpulan: ada satu sisi (edge) yang berlabel komplementer (+1 dan −1, atau +2 dan −2).</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi komplementer (complementary edge) adalah segmen uv dalam triangulasi dengan λ(u) = −λ(v) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah hubungan (Tucker ⇒ BU): bila ada f: S² → ℝ² tanpa tabrakan antipodal, bangun g: D² → S¹ ganjil di batas; beri label titik sudut triangulasi halus menurut tanda koordinat terbesar dari g(v) (yaitu ±1 atau ±2). Karena kekompakan dan kontinuitas seragam, untuk triangulasi cukup halus tidak mungkin ada sisi komplementer, kontradiksi dengan Lema Tucker!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh triangulasi kecil: bagi D² menjadi 4 kuadran dengan pusat 0 dan 4 titik batas (±1, 0), (0, ±1). Label batas: (1, 0) → +1, (−1, 0) → −1, (0, 1) → +2, (0, −1) → −2. Apa pun label titik pusat 0 (misal +1), sisi dari 0 ke (−1, 0) berlabel (+1, −1), sebuah sisi komplementer! Latihan: periksa semua 4 kemungkinan label pusat 0 ∈ {±1, ±2}.</p>
  <h4>Batas Cakupan</h4><p>Bukti kombinatorial Lema Tucker via lintasan jalan acak (path-following argument) hanya diringkas secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Borsuk–Ulam kontinu (Bab 13) dengan bukti kombinatorial modern dalam Matoušek [S4].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan triangulasi sembarang yang tidak simetris terhadap pusat di batas S¹, sehingga sifat λ(−v) = −λ(v) tidak dapat dirumuskan.</p>
  </details>
  <details>
  <summary><h3>B. Penutupan Segitiga/Poligon Cembung oleh Himpunan Berdiameter Lebih Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema Lusternik–Schnirelmann (Bab 14.E) pada masalah Borsuk dimensi 3 tentang pemartisian bola S².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bola S² tidak dapat dipartisi menjadi 3 himpunan berdiameter kurang dari 2 (diameter S² itu sendiri) [S4].</p>
  <h4>Poin bahasan</h4><p>Jika S² = A₁ ∪ A₂ ∪ A₃, maka dengan mengambil penutup tertutup tetap diam(Ā_i) = diam(A_i). Terapkan Lusternik–Schnirelmann (Bab 14.E): salah satu Ā_i memuat pasangan titik antipodal {x, −x}, sehingga diam(A_i) = ‖x − (−x)‖ = 2!</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter himpunan A ⊆ ℝ³: diam(A) = sup_{x, y ∈ A} ‖x − y‖. Untuk bola satuan S², diam(S²) = 2 [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: misalkan S² = A₁ ∪ A₂ ∪ A₃. Tutup tiap himpunan: S² = Ā₁ ∪ Ā₂ ∪ Ā₃. Menurut Bab 14.E, ∃ i dan ∃ x ∈ S² sehingga {x, −x} ⊆ Ā_i. Karena penutup mengawetkan supremum jarak, diam(A_i) = diam(Ā_i) ≥ ‖x − (−x)‖ = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyeksi 4 muka tetrahedron beraturan ke S² mempartisi S² menjadi 4 bagian tertutup berdiameter ketat kurang dari 2 (yakni 2√(2/3) ≈ 1,6330 &lt; 2, jarak Euklides antara dua titik sudut tetrahedron beraturan pada S² (sedangkan panjang busur geodesiknya arccos(−1/3) ≈ 1,9106 rad)). Latihan: buktikan bahwa pada lingkaran S¹, pemartisian menjadi 2 bagian selalu menyisakan minimal satu bagian berdiameter 2.</p>
  <h4>Batas Cakupan</h4><p>Sekadar catatan sejarah bahwa konjektur Borsuk umum ternyata salah pada dimensi tinggi (Kahn–Kalai 1993).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Teorema Lusternik–Schnirelmann dari Bab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 3 bagian bola tidak boleh ada yang berdiameter tepat 2; yang benar adalah minimal satu bagian pasti berdiameter 2 (dan 4 bagian baru bisa &lt; 2).</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Geometri pada Grafik Kneser (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif bagaimana bilangan kromatik grafik Kneser KG(n, k) berkaitan dengan penutupan bola S^{n−2k+1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kasus dasar KG(4, 1) = K₄ dan bagaimana pembuktian Lovász/Bárány memanfaatkan Teorema Borsuk–Ulam untuk batas bawah χ(KG(n, k)) = n − 2k + 2 [S4].</p>
  <h4>Poin bahasan</h4><p>Definisi grafik Kneser KG(n, k): simpul = subhimpunan berukuran k dari {1, …, n}, sisi = dua subhimpunan saling lepas. Contoh KG(5, 2) = grafik Petersen (χ = 3). Hubungan penutupan bola S² dengan pewarnaan 3 warna untuk d = n − 2k + 1 = 3 (yakni n = 2k + 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik Kneser KG(n, k) memiliki simpul C(n, k) dan bilangan kromatik χ(KG(n, k)) = n − 2k + 2 (teorema Lovász 1978) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sketsa bukti kasus χ(KG(4, 1)) ≥ 4 atau χ(KG(5, 2)) ≥ 3: ambil 2k + 2 titik di posisi umum pada bola S². Andaikan KG(2k + 2, k) dapat diwarnai dengan 2 warna. Definisikan 2 himpunan terbuka U₁, U₂ dari setengah bola yang memuat subhimpunan k titik berwarna i, lalu lengkapi dengan sisa titik U₃; tidak adanya sisi monokromatik mencegah dua setengah bola berlawanan masuk ke U_i yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: KG(5, 2) adalah grafik Petersen yang terkenal tidak bipartit (χ = 3, mempunyai siklus ganjil panjang 5). Latihan: gambar grafik Kneser KG(3, 1) dan verifikasi χ = 3 − 2 + 2 = 3 (yaitu segitiga K₃).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyentuh ide pengantar bagi d = 2 (S²); bukti penuh Lovász untuk seluruh n, k berada pada Buku 31–33 (homologi/Borsuk–Ulam umum).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan daya jangkau tak terduga Teorema Borsuk–Ulam pada teori grafik diskret.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim teorema Lovász membuktikan batas atas χ ≤ n − 2k + 2; batas atas diperoleh dari pewarnaan rakus (greedy coloring) sederhana, sedangkan Borsuk–Ulam membuktikan batas bawah.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Tertutup Sederhana dan Pasangan Titik pada Jarak Tertentu</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap kurva tertutup kontinu pada ℝ² mengandung sedikitnya satu pasangan titik yang dihubungkan oleh garis dengan arah tertentu, atau dua titik yang saling mengapit persegi/jajargenjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji aplikasi pemetaan S¹ × S¹ atau S² untuk masalah jarak dan titik tengah kurva planar [S4].</p>
  <h4>Poin bahasan</h4><p>Pencarian jajargenjang (parallelogram) terinskripsi pada kurva tertutup γ: S¹ → ℝ². Peta titik tengah: m(s, t) = (γ(s) + γ(t))/2 untuk {s, t} ⊆ S¹ (topologi pita Möbius!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jajargenjang tak terdegenerasi terbentuk bila terdapat dua pasangan titik berbeda {s₁, t₁} dan {s₂, t₂} dengan titik tengah sama: γ(s₁) + γ(t₁) = γ(s₂) + γ(t₂) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ide uji cepat: untuk sembarang arah u ∈ S¹, proyeksi ⟨γ(s), u⟩ mencapai maksimum dan minimum di dua titik, menciptakan tali sejajar. Untuk bukti penuh jajargenjang/persegi panjang (teorema Toeplitz/Vaughan), digunakan sifat keterbenaman pita Möbius di ℝ³.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada elips x²/4 + y² = 1, setiap pasangan tali simetris terhadap (0, 0) memiliki titik tengah (0, 0) sehingga membentuk tak hingga banyak jajargenjang terinskripsi. Latihan: tunjukkan setiap segitiga pada ℝ² selalu memuat tak hingga banyak jajargenjang terinskripsi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim pembuktian penuh Konjektur Persegi Terinskripsi (masih terbuka untuk kurva Jordan sembarang!).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri bidang kontinu dengan batas masalah terbuka topologi.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kemudahan bukti jajargenjang/persegi panjang dengan kesukaran ekstrem pembuktian persegi terinskripsi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Alat: TVT, π₁(S¹), dan Homologi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan masalah geometri-kombinatorika mana yang cukup diselesaikan oleh TVT, mana oleh π₁(S¹), dan mana yang menuntut homologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel keputusan metodologis untuk memilih invarian topologis yang paling hemat bagi suatu soal pembuktian [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Level 1 (TVT / 1D): titik tetap [a, b], Borsuk–Ulam S¹ → ℝ, pemotongan 4 kuadran bidang. Level 2 (π₁(S¹) / 2D): non-retraksi D² → S¹, FTA, Brouwer D², Bola Berbulu S², Borsuk–Ulam S², Ham Sandwich 2D. Level 3 (Homologi/Kohomologi / n ≥ 3): Brouwer D^n, Borsuk–Ulam S^n, Ham Sandwich ℝ^n, invarian dimensi ℝ^m ≄ ℝ^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas efisiensi alat: π₁(S¹) menangkap seluruh informasi homologi derajat 1 dari lingkaran tanpa konstruksi kompleks rantai [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan alat: (1) periksa dimensi ruang domain/kodomain; (2) periksa apakah argumen dapat direduksi ke pemetaan S¹ → S¹ (derajat lilit atau paritas); (3) bila rintangan muncul di S^n dengan n ≥ 2, alihkan ke homologi H_n (Buku 31–33).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan ℝ² ≄ ℝ¹ dengan keterhubungan (tanpa π₁!); buktikan ℝ² ≄ ℝ³ dengan π₁(ℝ² \ {0}) = ℤ ≠ {0} = π₁(ℝ³ \ {0}); tetapi buktikan ℝ³ ≄ ℝ⁴ tidak cukup dengan π₁ karena keduanya ber-π₁ trivial setelah dilubangi! Latihan: tentukan level alat terendah yang dibutuhkan untuk membuktikan setiap dari 5 teorema berikut: Ham Sandwich 3D, Brouwer 2D, FTA, Bola Berbulu S⁴, dan keberadaan titik tengah antipodal suhu di khatulistiwa.</p>
  <h4>Batas Cakupan</h4><p>Sekadar peta keputusan metodologis sebelum masuk ke sintesis dan batas cakupan di Bab 17–19.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan navigasi bagi pembaca yang akan melanjutkan ke Buku 29–33 (Permukaan dan Homologi).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan Borsuk–Ulam S³ atau ℝ³ ≄ ℝ⁴ dengan memaksakan π₁ pada bola berdimensi tinggi yang justru semuanya terhubung sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesatuan Tiga Teorema Puncak dan Pembuktian Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesis ketiga teorema puncak—Teorema Dasar Aljabar, Teorema Titik Tetap Brouwer 2D, dan Teorema Borsuk–Ulam 2D—serta memetakan kesamaan struktural dan perbedaannya sebagai satu kesatuan argumen π₁(S¹).</p>
  <details>
  <summary><h3>A. Diagram Implikasi Antar-Teorema dalam Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Menggambar jaringan logis dari π₁(S¹) ≅ ℤ menuju seluruh teorema utama dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi alur logis tanpa lingkaran (acyclic) dari pengangkatan p: ℝ → S¹ ke lima hasil puncak: Non-Retraksi, FTA, Brouwer 2D, Bola Berbulu S², dan Borsuk–Ulam S² [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Akar bersama: eksistensi dan ketunggalan pengangkatan p: ℝ → S¹. Cabang A: Non-Retraksi → Brouwer 2D → Perron–Frobenius / Nash / Poincaré–Miranda. Cabang B: Derajat f_n = n → FTA → Prinsip Argumen. Cabang C: Derajat peta ganjil → Borsuk–Ulam S² → Lusternik–Schnirelmann → Ham Sandwich 2D.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf ketergantungan terarah (DAG) pembuktian tanpa penalaran sirkuler [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit ketergantungan: pastikan setiap langkah pembuktian hanya mengutip simpul yang sudah dibuktikan pada bab sebelumnya; verifikasi tidak ada sifat homologi S² yang diselipkan diam-diam pada bukti π₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bukti FTA memakai derajat z^n = n dan ekstensi cakram, tidak memakai Brouwer; sebaliknya bukti Brouwer memakai non-retraksi, tidak memakai FTA. Latihan: gambar pohon bukti lengkap yang menempatkan Bab 1–16 pada posisinya masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan dependensi internal Buku 28 dengan asumsi π₁(S¹) dan π₁(S²) dari Buku 25–27 sudah mapan.</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis arsitektural sebelum analisis komparatif di Bab 17.B–17.E.</p>
  <h4>Kesalahan umum</h4><p>Menulis bukti melingkar dengan membuktikan non-retraksi dari Brouwer sekaligus membuktikan Brouwer dari non-retraksi.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Strategi Kontradiksi: Homotopi vs. Paritas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua mekanisme pembuktian yang dipakai: n ≠ 0 (FTA, Brouwer) dan ganjil ≠ 0 (Borsuk–Ulam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan suatu masalah menghasilkan kontradiksi '1 = 0' atau 'n = 0', dan kapan menghasilkan kontradiksi '2k + 1 = 0' [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Analisis nilai derajat pada tiga teorema: FTA membandingkan deg = n ≥ 1 dengan 0; Brouwer membandingkan deg = 1 dengan 0; Bola Berbulu membandingkan deg = 2 dengan 0; Borsuk–Ulam membandingkan deg = 2k + 1 dengan 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Rintangan integral (∈ ℤ) versus rintangan paritas (∈ ℤ/2) pada peta S¹ → S¹ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketahanan rintangan terhadap kelipatan dua: untuk pemetaan z ↦ z² di FTA, deg = 2 ≠ 0 tetap memberi akar; tetapi untuk Borsuk–Ulam, pemetaan ganjil tetap memberi hasil di ℤ/2 karena 2k + 1 ≡ 1 (mod 2)!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tidak ada pemetaan kontinu f: D² → S¹ dengan f(z) = z² di S¹ (rintangan 2 ≠ 0); tidak ada pemetaan ganjil f: D² → S¹ (rintangan 2k + 1 ≡ 1 mod 2). Latihan: klasifikasikan setiap rintangan pada Bab 3, 5, 9, 12, dan 13 ke dalam rintangan integral atau paritas.</p>
  <h4>Batas Cakupan</h4><p>Sekadar pengamatan struktural pada tingkat π₁(S¹).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara konseptual mengapa Borsuk–Ulam tetap bekerja baik dengan derajat mod 2 pada homologi dimensi tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengira rintangan paritas selalu gagal membedakan f_n untuk n genap; pada FTA kita wajib memakai rintangan integral penuh ℤ, bukan ℤ/2.</p>
  </details>
  <details>
  <summary><h3>C. Uji Ketajaman Hipotesis: Apa yang Terjadi Jika Satu Syarat Dilepas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks uji ketahanan bagi keempat teorema utama ketika satu asumsi (kontinu, kompak, cembung, atau dimensi) dihapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah masing-masing teorema tetap benar atau langsung gugur pada setiap pelanggaran hipotesis [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Tabel 4 teorema × 4 syarat: (1) lepas kontinu, (2) lepas kompak/terbatas, (3) lepas cembung/tanpa lubang, (4) tambah dimensi kodomain/ganti medan.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks ketajaman hipotesis dengan satu contoh tandingan eksplisit per sel gagal [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiap sel: contoh gagal Brouwer tanpa kompak adalah f(z) = (z + 1)/2 di int(D²); tanpa cembung adalah f(z) = −z di S¹; tanpa kontinu adalah f(0) = 1 dan f(z) = 0 untuk z ≠ 0. Lakukan evaluasi paralel untuk FTA, Bola Berbulu, dan Borsuk–Ulam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelepasan 'holomorfik' pada FTA justru TIDAK menggugurkan keberadaan nol untuk z^n + q(z) dengan |q| &lt; |z^n|, meskipun menggugurkan jumlah tepat n nol! Latihan: cari contoh tandingan Bola Berbulu bila bola S² diganti S² tanpa satu titik (S² \ {N} ≅ ℝ²).</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum contoh tandingan terverifikasi dari bab-bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menguatkan penguasaan konseptual dan pencegahan generalisasi berlebih.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu contoh tandingan untuk 'tidak kontinu' membuktikan suatu teorema tidak berguna; contoh tandingan justru menandai batas persis tempat topologi berlaku.</p>
  </details>
  <details>
  <summary><h3>D. Peran Kekompakan dan Teorema Nilai Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana hampir seluruh konstruksi penormalisasi g/‖g‖ bergantung diam-diam pada kekompakan domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak seluruh tempat dalam buku di mana kekompakan D², S¹, atau S² digunakan untuk menjamin min |f| = δ &gt; 0 atau kontinuitas peta hasil bagi [S2].</p>
  <h4>Poin bahasan</h4><p>Audit kekompakan di Bab 4.C (min |p(w)| &gt; 0), Bab 6.C (toleransi ε), Bab 8.C (kontinuitas r), Bab 10.E (kegagalan di ℓ²), dan Bab 14.E (jarak ke himpunan tertutup A_i).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada domain kompak K, setiap fungsi kontinu f: K → (0, ∞) mencapai minimum positif tegas δ = min_{x∈K} f(x) &gt; 0 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji langkah bukti: setiap kali muncul ungkapan '1/|f(x)| kontinu', pastikan baik syarat f(x) ≠ 0 maupun kontinuitas f sudah diverifikasi. Bila muncul '∃ δ &gt; 0 sehingga |f(x)| ≥ δ', pastikan domain kompak sudah disebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh gagal tanpa kompak: f(x) = e^{−x} pada [0, ∞) selalu positif tegas, namun inf f = 0 sehingga perturbasi kecil e^{−x} − 0,01 dapat menciptakan nol baru! Latihan: periksa apakah argumen kestabilan akar Bab 6.C masih bekerja pada cakram terbuka tanpa mengetahui nilai di batas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian Teorema Heine–Borel atau Weierstrass (Buku 11–14).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fondasi topologi titik-himpunan (Bagian 03–04 Buku 11–18) dengan aplikasi topologi aljabar.</p>
  <h4>Kesalahan umum</h4><p>Menulis '|f(x)| &gt; 0 ⇒ ∃ ε &gt; 0 sehingga |f(x)| &gt; ε' tanpa menyebut kekompakan domain.</p>
  </details>
  <details>
  <summary><h3>E. Transisi dari Metode π₁ ke Homologi dan Derajat Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara jujur batas jangkauan π₁(S¹) dan apa yang menanti pembaca pada rumpun 07 (Buku 29–33).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana setiap alat dalam Buku 28 memiliki padanan langsung dalam homologi singular H_n(S^n) ≅ ℤ [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Kamus paralel: π₁(S¹) ≅ ℤ ↔ H_n(S^n) ≅ ℤ; derajat f: S¹ → S¹ ↔ derajat f: S^n → S^n; Non-retraksi D² → S¹ ↔ Non-retraksi D^{n+1} → S^n; Brouwer D² ↔ Brouwer D^n; Borsuk–Ulam S² ↔ Borsuk–Ulam S^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada dimensi n ≥ 2, grup homotopi π_n(S^n) ≅ ℤ lebih sukar dihitung langsung dibandingkan homologi singular H_n(S^n) ≅ ℤ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencana kelanjutan: (1) pahami klasifikasi permukaan dan karakteristik Euler χ(S) (Buku 29–30); (2) bangun homologi singular dan barisan eksak panjang (Buku 31–32); (3) ulangi teorema non-retraksi, Brouwer, Bola Berbulu, dan Borsuk–Ulam untuk seluruh dimensi n ≥ 1 (Buku 33).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada S², Bola Berbulu kita buktikan lewat trik stereografis di Bab 12; dengan homologi H₂(S²) ≅ ℤ, seluruh bola berdimensi genap S^{2k} langsung teratasi lewat deg(−id_{S^{2k}}) = (−1)^{2k+1} = −1 ≠ +1! Latihan: periksa apakah rumus (−1)^{n+1} memberikan −1 untuk n = 0, 2, 4 dan +1 untuk n = 1, 3, 5.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar konseptual; tidak mendefinisikan grup homologi atau operator batas ∂ secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kurikuler resmi dari Rumpun 06 (Buku 28) ke Rumpun 07 (Buku 29–33).</p>
  <h4>Kesalahan umum</h4><p>Mengira homologi membuat π₁ menjadi usang; π₁ justru bersifat non-abelian dan sering lebih tajam daripada H₁ (yang hanya merupakan abelianisasi π₁).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Bank Studi Kasus dan Latihan Pembuktian Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan studi kasus sintetik yang memadukan seluruh perangkat Buku 28—bilangan lilit, derajat, retraksi, Brouwer, medan vektor, dan Borsuk–Ulam—untuk melatih kemandirian pembuktian pembaca.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Pemetaan Cakram ke Bidang dan Nol Paksa</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan menurunkan keberadaan nol untuk keluarga pemetaan non-linier non-polinomial di D².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan soal pembuktian keberadaan nol untuk f(z) = z³ + (1/2)sin(|z|)z̄² + (1/4)e^{iz} pada D₁ tanpa menggunakan kalkulus diferensial [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Estimasi batas atas |h(z)| pada lingkaran |z| = 1. Penerapan homotopi dominasi (Bab 1.E dan 6.B). Pemeriksaan |e^{iz}| = e^{−Im(z)} ≤ e¹ ≈ 2,718! (Perangkap! (1/4)e¹ ≈ 0,680!).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas eksponensial kompleks: |e^{iz}| = |e^{i(x+iy)}| = e^{−y} ≤ e^{|y|} ≤ e¹ pada |z| = 1 [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dominasi di |z| = 1: ambil g(z) = z³ (|g| = 1) dan h(z) = 0,5·sin(1)·z̄² + 0,25·e^{iz}. Maka |h(z)| ≤ 0,5·0,842 + 0,25·2,719 ≈ 0,421 + 0,680 = 1,101 &gt; 1 (GAGAL di |z| = 1!). Ganti koefisien ke 0,1·e^{iz}: |h(z)| ≤ 0,421 + 0,272 = 0,693 &lt; 1 (BERHASIL!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terselesaikan di atas menunjukkan bahaya mengira |e^{iz}| = 1 untuk seluruh z ∈ ℂ (itu hanya benar jika z ∈ ℝ!). Latihan: cari nilai koefisien positif λ terbesar agar z³ + 0,5·sin(|z|)z̄² + λ·e^{iz} pasti memiliki nol di cakram satuan berdasarkan estimasi segitiga.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi estimasi batas atas kasar; penentuan batas eksak tanpa ketaksamaan segitiga memerlukan metode numerik.</p>
  <h4>Keterkaitan</h4><p>Menguji ketelitian estimasi Bab 4 dan homotopi dominasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menulis |e^{iz}| = 1 untuk z ∈ S¹; identitas |e^{it}| = 1 hanya berlaku untuk t bilangan REAL.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Matriks Pita Möbius dan Masalah Ekstensi Batas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis masalah retraksi dan perluasan pemetaan pada ruang selain cakram (pita Möbius dan silinder).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keterluasan pemetaan kontinu dari batas ke interior pada silinder S¹ × [0, 1] dan pita Möbius M [S1].</p>
  <h4>Poin bahasan</h4><p>Silinder: batas terdiri dari 2 lingkaran C₀, C₁; f: ∂(S¹ × I) → S¹ dapat diperluas jika dan hanya jika deg(f|_{C₀}) = deg(f|_{C₁}). Pita Möbius: batas berupa 1 lingkaran tunggal yang melilit inti dua kali; f: ∂M → S¹ dapat diperluas jika dan hanya jika deg(f) genap!</p>
  <h4>Definisi &amp; notasi</h4><p>Homomorfisme inklusi batas i*: π₁(∂M) → π₁(M) memetakan 1 ↦ 2 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria perluasan M → S¹: f: ∂M → S¹ berderajat d diperluas kontinu ke M bila ada φ: ℤ → ℤ sehingga φ(2) = d, yakni 2φ(1) = d, yang berarti d harus GENAP! Sebaliknya, setiap peta berderajat ganjil d = 2k + 1 pada ∂M mustahil diperluas ke M → S¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan identitas id: ∂M → ∂M berderajat 1 (ganjil), sehingga tidak ada retraksi M → ∂M (mengonfirmasi Bab 3.B). Sebaliknya, f(z) = z² pada ∂M berderajat 2 (genap), sehingga dapat diperluas kontinu ke seluruh pita Möbius! Latihan: konstruksikan rumus perluasan eksplisit F: M → S¹ untuk f berderajat 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi target S¹; target lain seperti S² tidak memiliki penghalang π₁.</p>
  <h4>Keterkaitan</h4><p>Mengasah intuisi homomorfisme perluasan (Bab 2.D dan 3.B) pada ruang ber-π₁ non-trivial.</p>
  <h4>Kesalahan umum</h4><p>Mengira derajat nol adalah satu-satunya syarat perluasan pemetaan ke ruang kompak berbatas; itu hanya berlaku bila ruang induk terhubung sederhana seperti D².</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Tiga Masalah Titik Tetap Planar</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan tiga soal klasik titik tetap: pemetaan cakram ke dalam diri sendiri, matriks stokastik 3×3, dan persamaan integral sederhana (versi aproksimasi diskret).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Brouwer 2D pada fungsi dengan syarat batas tak biasa termasuk pemetaan tak isometrik dan non-polinomial [S2].</p>
  <h4>Poin bahasan</h4><p>Soal 1: buktikan f: D² → ℝ² kontinu dengan f(x) = −x pada S¹ punya titik nol di int(D²). Soal 2: buktikan matriks probabilitas 3×3 yang berkolom positif memiliki distribusi stasioner. Soal 3: tunjukkan pasangan pemetaan f, g: D² → D² tidak harus berbagi titik tetap bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh tandingan titik tetap bersama: f(z) = 0 dan g(z) = 0,5 (konstan berbeda, tak ada z dengan f(z) = g(z) = z); bahkan bila f ∘ g = g ∘ f sekalipun, terdapat contoh kontinu (Boyce/Huneke 1969) tanpa titik tetap bersama pada [0, 1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyelesaian Soal 1: andaikan f(x) ≠ 0 di D², definisikan r(x) = −f(x)/‖f(x)‖. Karena di S¹ berlaku f(x) = −x, maka r(x) = −(−x)/1 = x! Terbentuk retraksi kontinu D² → S¹, kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f(x, y) = (−x + 0,2(1 − x² − y²), −y), pada S¹ berlaku f(x, y) = (−x, −y) = −(x, y), sehingga wajib punya nol di int(D²). Latihan: selesaikan Soal 1 secara alternatif dengan membandingkan deg(f|_{S¹}) = deg(−id_{S¹}) = +1 ≠ 0.</p>
  <h4>Batas Cakupan</h4><p>Contoh Boyce/Huneke hanya dikutip sebagai catatan fakta; konstruksinya tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Memadukan teknik Bab 3, 9, dan 11 dalam penyelesaian soal pembuktian ringkas.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda minus saat mengubah f(x) = −x menjadi retraksi r(x) = −f(x)/‖f(x)‖, sehingga justru menghasilkan antipodal di S¹.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Pemotongan Daerah dan Masalah Antipodal pada S²</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema Borsuk–Ulam dan Lusternik–Schnirelmann pada soal geometri kompetisi tingkat lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika 3 titik/lingkaran besar pada S² dipertimbangkan, atau fungsi jarak ke 2 himpunan tertutup diukur, selalu ditemukan titik antipodal memenuhi syarat [S4].</p>
  <h4>Poin bahasan</h4><p>Soal 1: buktikan untuk setiap f: S² → ℝ kontinu dan c ∈ ℝ, ada pasangan titik antipodal dengan f(x) = f(−x) — bahkan bila f diberikan bersama fungsi jarak d(x, K). Soal 2: buktikan bahwa setiap kurva tertutup di ℝ² yang merupakan citra S¹ tidak boleh menjadi pemetaan ganjil bebas nol dari S².</p>
  <h4>Definisi &amp; notasi</h4><p>Bila f: S² → ℝ² kontinu dan f(S²) termuat dalam suatu garis lurus L ⊂ ℝ², maka masalah mereduksi menjadi Borsuk–Ulam 1D (S² → ℝ) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh soal kompetisi: misalkan f: S² → ℝ kontinu dan S² = A ∪ B dengan A, B tertutup. Buktikan bahwa salah satu dari A atau B memuat sepasang titik antipodal {x, −x} dengan f(x) = f(−x)! Bukti: bentuk F(x) = (f(x), d(x, A)) ∈ ℝ². Borsuk–Ulam memberi x* dengan f(x*) = f(−x*) dan d(x*, A) = d(−x*, A). Jika d = 0 maka x*, −x* ∈ A; jika d &gt; 0 maka x*, −x* ∈ B!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: f(x, y, z) = z, A = belahan utara tertutup {z ≥ 0}, B = belahan selatan tertutup {z ≤ 0}. Titik antipodal (1, 0, 0) dan (−1, 0, 0) berada di A (dan B!) serta memiliki z = 0 = f(−x). Latihan: selesaikan variasi di mana A, B keduanya terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji soal olimpiade yang membutuhkan teori derajat S^n untuk n ≥ 3.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan gagasan Bab 13.B (Borsuk–Ulam) dan Bab 14.E (Lusternik–Schnirelmann).</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi indikator 1_A yang tak kontinu alih-alih fungsi jarak d(x, A) yang selalu kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Pembuktian Topologi Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rubrik pemeriksaan diri bagi pembaca saat menulis bukti aplikasi grup pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kelengkapan bukti sendiri melalui 6 pos pemeriksaan formal sebelum menyimpulkan suatu teorema terbukti [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pos 1: domain &amp; kodomain tertulis eksplisit. Pos 2: kontinuitas tiap fungsi (terutama hasil bagi/akar kuadrat) terbukti. Pos 3: sifat tidak nol penyebut diperiksa pada seluruh domain. Pos 4: titik dasar disamakan saat menerapkan π₁. Pos 5: invariansi derajat/homotopi dikutip dengan syarat batas lengkap. Pos 6: konklusi tidak melampaui hipotesis (eksistensi ≠ ketunggalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist verifikasi deduktif untuk pembuktian berbasis π₁(S¹) dan kover p: ℝ → S¹ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: baca bukti mundur dari kesimpulan ke hipotesis; tandai setiap pembagian oleh f(x) atau ‖v‖; verifikasi apakah kasus khusus (titik dasar berubah, f(0) = 0, u* = (0, 0, ±1)) sudah ditangani secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit bug klasik: 'karena |f(z)| &gt; 0 pada S¹, maka H(z, t) = t·f(z) + (1 − t)z juga tak nol.' Audit Pos 3 langsung menangkap kesalahan: f(z) = −z memenuhi |f| = 1 di S¹, tetapi H(z, 0,5) = 0! Latihan: audit ulang satu bukti singkat dari buku catatan sendiri memakai keenam pos di atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian formal dengan pemeriksa bukti berbasis komputer (Lean/Coq).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian latihan terpadu di Bab 18 dan mengantar pembaca menuju Bab 19 (Glosarium, Notasi, dan Daftar Pustaka).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebuah sketsa gambar geometris sudah cukup menggantikan pemeriksaan pembagian nol dan kontinuitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Glosarium Istilah, Ringkasan Rumus, dan Rujukan Utama</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menghimpun glosarium Bahasa Indonesia–Inggris, ringkasan teorema serta rumus utama Buku 28, panduan lanjut ke Rumpun 07 (Permukaan dan Homologi), dan daftar pustaka terverifikasi.</p>
  <details>
  <summary><h3>A. Glosarium Istilah Teknis Topologi Aljabar (ID–EN)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan padanan istilah teknis utama yang digunakan secara konsisten sepanjang Bab 1–18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merujuk padanan baku Bahasa Indonesia beserta istilah Inggris aslinya untuk seluruh konsep kunci Buku 28 [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pasangan istilah: bilangan lilit (winding number), derajat pemetaan (degree of a map), grup pokok (fundamental group), homotopi bebas (free homotopy), indeks titik kritis (index of a critical point), medan vektor singgung (tangent vector field), pemetaan ganjil/ekuivarian (odd/equivariant map), pengangkatan lintasan (path lifting), proyeksi stereografis (stereographic projection), retrak (retract), retraksi deformasi (deformation retraction), ruang berkover (covering space), ruang proyektif real (real projective plane), titik antipodal (antipodal points), titik tetap (fixed point).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar konsistensi istilah lintas buku dalam cabang 13. Topologi (mengikuti [S1], [S2], dan [S5]).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan istilah baku Indonesia sebagai nama utama dengan istilah Inggris dalam tanda kurung pada kemunculan pertama di tiap bab; pertahankan notasi standar internasional π₁, S¹, S², D², ℝP², deg, W_0, ind.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemakaian konsisten: 'retraksi deformasi (deformation retraction)', bukan 'penyusutan deformasi'. Latihan: periksa kembali konsistensi penggunaan 'grup pokok' dan 'titik tetap' di naskah final.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kosakata yang muncul di Buku 28; istilah homologi/kohomologi dicatat terpisah pada Buku 31–33.</p>
  <h4>Keterkaitan</h4><p>Menjaga keseragaman editorial seluruh seri 13. Topologi.</p>
  <h4>Kesalahan umum</h4><p>Mencampur 'titik tetap' dengan 'titik invarian' atau 'bilangan lilit' dengan 'jumlah rotasi' tanpa definisi perbedaan.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan Notasi dan Simbol Standar</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan seluruh simbol himpunan, ruang, dan operator yang dipakai di Buku 28.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca memiliki satu rujukan cepat untuk arti setiap simbol tanpa ambiguitas notasi [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Himpunan: ℕ, ℤ, ℝ, ℂ, ℍ, I = [0, 1]. Bola &amp; cakram: S¹ = {|z| = 1}, D² = {|z| ≤ 1}, S² ⊂ ℝ³, Δ² (simpleks 2D), ℝP² (bidang proyektif real). Operator: π₁(X, x₀), f*, p: ℝ → S¹, W_0(γ), deg(f), ind(V, p), diam(A), d(x, A), ⟨x, y⟩.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi notasi: titik dasar ditulis eksplisit saat membahas homomorfisme induksi f*; derajat S¹ → S¹ ditulis deg(f); bilangan lilit lintasan di ℝ² \ {0} ditulis W_0(γ) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ambiguitas: simbol S dipakai baik untuk kutub selatan bola maupun himpunan; biasakan menulis p_S atau S_pole bila berada dalam paragraf yang sama dengan bola S².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gunakan Δ² khusus untuk simpleks standar 2D dan gunakan D (huruf latin besar italic) untuk diskriminan kuadrat Δ = b² − 4ac agar tidak tertukar pada konteks Bab 8. Latihan: susun daftar simbol untuk bab-bab aplikasi pilihan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendaftar simbol homologi (H_n, ∂_n, Z_n, B_n) yang baru diperkenalkan pada Rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat pendamping Bab 1–18.</p>
  <h4>Kesalahan umum</h4><p>Memakai huruf p sekaligus untuk polinomial p(z), proyeksi p: ℝ → S¹, dan titik p ∈ S² dalam satu subbab yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Lembar Ringkasan Teorema dan Rumus Kunci</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh hasil utama Buku 28 dalam satu lembar referensi padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan pernyataan satu kalimat untuk setiap teorema puncak beserta lokasi bab dan syarat berlakunya [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Daftar 10 hasil utama: (1) deg(g ∘ f) = deg(g)deg(f); (2) deg(f·g) = deg(f) + deg(g); (3) f: S¹ → S¹ meluas ke D² ⇔ deg(f) = 0; (4) f ganjil di S¹ ⇒ deg(f) ganjil; (5) non-retraksi D² → S¹; (6) FTA (∃ z ∈ ℂ: p(z) = 0); (7) Brouwer 2D (∃ x ∈ D²: f(x) = x); (8) Bola Berbulu S² (∃ p ∈ S²: V(p) = 0); (9) Borsuk–Ulam S² (∃ x ∈ S²: f(x) = f(−x)); (10) Ham Sandwich 2D.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap entri menyertakan pasangan (hipotesis wajib, kesimpulan eksistensial, dan bab referensi) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus retraksi sinar r(x) = f(x) + t(x)(x − f(x)) dengan t(x) = (−b + √(b² − 4ac))/(2a), serta rumus batas Cauchy R = 1 + max|a_k| untuk pemakaian cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penggunaan cepat: untuk memeriksa adanya nol pada polinomial derajat 3 dengan koefisien maksimum 4, gunakan R = 5. Latihan: uji hafalan dengan menuliskan satu contoh tandingan bagi masing-masing dari 10 hasil utama saat satu hipotesis dihapus.</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum hasil yang benar-benar dibuktikan atau diturunkan di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh isi Buku 28 dari Bab 1 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengutip teorema tanpa menuliskan prasyarat dimensi atau kontinuitasnya.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan dan Rencana Lanjut ke Rumpun 07</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas tegas antara Buku 28 (Rumpun 06) dengan Buku 29–33 (Rumpun 07).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memandu pembaca yang telah menguasai Buku 28 untuk melangkah ke klasifikasi permukaan, bidang proyektif, dan teori homologi singular [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Topik yang sengaja ditunda: klasifikasi permukaan kompak tertutup (Buku 29), triangulasi dan karakteristik Euler umum (Buku 30), konstruksi homologi singular dan barisan eksak panjang (Buku 31–32), serta derajat S^n → S^n untuk n ≥ 2 dan Borsuk–Ulam/Brouwer dimensi sembarang (Buku 33).</p>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat lulus Buku 28 menuju Buku 29: menguasai argumen pengangkatan p: ℝ → S¹, perhitungan derajat S¹ → S¹, dan struktur π₁(ℝP²) ≅ ℤ/2 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan baca lanjut: (1) Buku 29 (Klasifikasi Permukaan); (2) Buku 30 (Bidang dan Karakteristik Euler); (3) Buku 31–32 (Homologi); (4) Buku 33 (Aplikasi Homologi dan Dimensi Tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang ingin membuktikan Teorema Ham Sandwich 3D (roti, ham, keju) perlu melanjutkan hingga Buku 33 (Borsuk–Ulam S³). Latihan: pilih satu teorema dari Buku 28 yang paling ingin diperluas ke dimensi 3 dan catat alat baru yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan materi atau contoh dari Buku 29–33 selain penanda arah belajar.</p>
  <h4>Keterkaitan</h4><p>Memastikan kesinambungan mulus dalam seri 13. Topologi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan topik dimensi n ≥ 3 tidak dapat dibuktikan hanya karena tidak tercakup dalam metode π₁ Buku 28.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer dan Panduan Pembacaan</h3></summary>
  <p><strong>Catatan:</strong> Mencatat seluruh 6 sumber otoritatif terverifikasi yang menopang isi dan notasi Buku 28.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan daftar rujukan akurat lengkap dengan penerbit, tahun, edisi, dan ISBN terverifikasi beserta peta bab rujukan [S1][S2][S3][S4][S5][S6].</p>
  <h4>Poin bahasan</h4><p>Pemetaan sumber ke topik: Hatcher [S1] untuk π₁, non-retraksi, FTA, ℝP², dan Bola Berbulu; Munkres [S2] untuk bukti §55–§57 yang sistematis; Massey [S3] untuk Brouwer 2D dan Borsuk–Ulam S²; Matoušek [S4] untuk Ham Sandwich, Lusternik–Schnirelmann, Tucker, dan Kneser; Lee [S5] untuk derajat S¹ → S¹ dan medan vektor; Maunder [S6] untuk referensi klasik tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Enam rujukan akademik terverifikasi: [S1] Hatcher (2002), [S2] Munkres (2000), [S3] Massey (1991), [S4] Matoušek (2003), [S5] Lee (2011), [S6] Maunder (1980/1996).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keterlacakan: setiap klaim teorema, batasan cakupan, dan variasi aplikasi pada Bab 1–19 merujuk langsung ke satu atau lebih label [S1]–[S6] yang tercantum di bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Panduan baca mandiri: mulai dengan Munkres §55–57 [S2] untuk kelengkapan detail dasar, lengkapi intuisi geometris dengan Hatcher Bab 1 [S1], lalu perluas wawasan kombinatorial lewat Matoušek Bab 1–2 [S4]. Latihan: cocokkan bukti non-retraksi di Munkres §55 dengan bukti Hatcher §1.1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan sumber blog, catatan kuliah tak terverifikasi, atau rujukan yang tahun/ISBN-nya tidak dapat diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterlacakan bibliografis seluruh Blueprint Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan tahun cetak ulang sebagai tahun terbit pertama tanpa keterangan edisi, atau mengarang nomor ISBN/DOI.</p>
  </details>
  <details>
  <summary><h3>F. Catatan Editorial untuk Penulisan Naskah Buku</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan produksi naskah agar konsistensi matematis, ilustrasi, dan latihan terjaga saat blueprint diubah menjadi ebook.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun standar gambar teknis, kotak bukti, dan verifikasi perhitungan untuk tahap produksi berikutnya.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan ilustrasi vektor: diagram pengangkatan p: ℝ → S¹, homotopi dominasi pada |z| = R, retraksi sinar f(x) → x → r(x), proyeksi stereografis bola S², medan vektor sumber/pelana/dipol, dan pembelah Ham Sandwich 2D. Standar penandaan asumsi kontinu/kompak di awal setiap teorema.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bab naskah akhir disarankan memuat 1 diagram pengantar, 1 kotak ringkasan teorema, minimal 3 contoh terhitung langkah demi langkah, dan 6–10 latihan berjenjang, merujuk konsistensi notasi pada [S1] dan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar verifikasi pra-terbit naskah: (1) uji setiap contoh polinomial/matriks dengan skrip Python; (2) periksa tanda pada semua hasil kali dalam dan indeks medan vektor; (3) pastikan rujukan silang nomor bab dan gambar sinkron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh spesifikasi gambar: gambar retraksi sinar Bab 8 wajib menampilkan cakram D², lingkaran S¹, titik f(x), titik x, vektor arah v = x − f(x), dan titik potong r(x) pada S¹ dengan label jelas. Latihan editorial: susun daftar 15 gambar prioritas tinggi dari Bab 1–18.</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa panduan produksi internal; tidak berisi naskah lengkap atau tata letak halaman akhir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Blueprint produksi dengan tahap penulisan, ilustrasi, dan penyuntingan buku.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan gambar dibuat ulang tanpa memeriksa kesesuaian arah vektor dan panah orientasi lintasan berarah positif.</p>
  </details>
</details>

