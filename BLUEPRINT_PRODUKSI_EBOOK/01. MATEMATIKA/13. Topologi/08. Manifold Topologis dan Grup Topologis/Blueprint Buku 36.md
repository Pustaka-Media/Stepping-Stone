<h1>Kompleks Sel dan Ruang CW</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Bidang:</strong> 01. Matematika | <strong>Cabang:</strong> 13. Topologi | <strong>Rumpun:</strong> 08. Manifold Topologis dan Grup Topologis</p>
<p><strong>Batas Cakupan:</strong> pembangunan sel, ruang CW, sifat topologis ruang CW, karakteristik Euler seluler, dan kedekatannya dengan manifold; teori homotopi pendahulunya menjadi milik Buku 24, dan homologi sel sebagai alat perhitungan menjadi milik Buku 33.</p>
<p><strong>Rujukan Primer:</strong> Hatcher, A. (2002). <em>Algebraic Topology</em>. Cambridge University Press (Bab 0 &amp; Lampiran: <em>Topology of Cell Complexes</em>); Lee, J. M. (2011). <em>Introduction to Topological Manifolds</em> (Ed. 2). Springer (Bab 5); Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall (Bab 2 §22).</p>

<details>
<summary><h2>Bab 1: Gagasan sel dan penempelan</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan sel terbuka maupun tertutup berdimensi n serta operasi ruang tempel (adjunction space).</p>
  <details>
  <summary><h3>A. Sel terbuka e^n dan cakram tertutup D^n beserta batasnya S^{n-1}</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan blok pembangun utama seluruh kompleks CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan n-sel terbuka e^n, cakram satuan tertutup D^n, dan bola batas S^{n-1}.</p>
  <h4>Poin bahasan</h4>
  <p>D^n = {x ∈ R^n : ∥x∥ ≤ 1}; int(D^n) = {x ∈ R^n : ∥x∥ &lt; 1} = e^n; ∂D^n = S^{n-1}; kasus khusus n = 0 memberi D^0 = e^0 = {0} dan ∂D^0 = ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>e^n ≅ int(D^n); S^{n-1} = {x ∈ R^n : ∥x∥ = 1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap dimensi n ≥ 0, identifikasi bagian interior yang bebas dari batas sebagai sel terbuka e^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0-sel adalah titik tunggal; 1-sel terbuka adalah (−1, 1) dengan batas S^0 = {−1, 1}; 2-sel terbuka adalah cakram terbuka dengan batas S^1. Latihan: tuliskan pasangan (D^3, ∂D^3) beserta dimensi batasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma manifold halus pada D^n.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa dasar bagi seluruh Buku 36. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 0-sel memiliki batas tak kosong (padahal S^{-1} = ∂D^0 = ∅).</p>
  </details>
  <details>
  <summary><h3>B. Ruang tempel (adjunction space) X ∪_f Y</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan perekatkan dua ruang topologi sepanjang subruang tertutup memakai peta kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan konstruksi formal ruang kuotien X ∪_f Y dari data (X, Y, A, f).</p>
  <h4>Poin bahasan</h4>
  <p>Diberikan ruang X, Y, subruang tertutup A ⊆ Y, dan peta kontinu f: A → X; bentuk gabungan lepas X ⊔ Y lalu identifikasi a ~ f(a) untuk setiap a ∈ A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ∪_f Y = (X ⊔ Y) / (a ~ f(a), ∀ a ∈ A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keterbukaan W di X ∪_f Y melalui prapeta q^{-1}(W): W terbuka ⇔ q^{-1}(W) ∩ X terbuka di X dan q^{-1}(W) ∩ Y terbuka di Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika X = {p}, Y = D^n, A = S^{n-1}, dan f konstan, maka {p} ∪_f D^n homeomorfik dengan S^n. Latihan: identifikasi hasil X ∪_f Y saat X = [0, 1], Y = [0, 1], A = {0, 1}, dan f(0) = 0, f(1) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pushout kategori secara abstrak penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai kembali konstruksi topologi kuotien Buku 08. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa relasi ekuivalensi pada X ∪_f Y juga menyamakan dua titik a_1, a_2 ∈ A apabila f(a_1) = f(a_2).</p>
  </details>
  <details>
  <summary><h3>C. Peta penempelan (attaching map) φ: S^{n-1} → X</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan ruang tempel secara khusus pada kasus Y = D^n dan A = S^{n-1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan penambahan satu n-sel ke ruang X melalui peta kontinu φ: S^{n-1} → X.</p>
  <h4>Poin bahasan</h4>
  <p>φ hanya didefinisikan pada batas S^{n-1}; interior e^n = D^n \ S^{n-1} masuk secara bijektif (bahkan homeomorfik ke subruang terbuka di X ∪_φ D^n).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ∪_φ D^n = (X ⊔ D^n) / (x ~ φ(x), ∀ x ∈ S^{n-1}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan φ kontinu dari S^{n-1} ke ruang target X; peta tidak perlu injektif maupun surjektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menempelkan satu 2-sel ke lingkaran S^1 memakai φ(z) = z^2 menghasilkan bidang projektif real RP^2. Latihan: identifikasi ruang yang diperoleh bila φ(z) = z adalah identitas S^1 → S^1 (hasilnya D^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derajat homotopi peta φ secara rinci (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi operasi induktif pembangun kerangka CW di Bab 2. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peta penempelan φ wajib injektif seperti penyematan.</p>
  </details>
  <details>
  <summary><h3>D. Peta karakteristik (characteristic map) Φ: D^n → X</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ekstensi alami cakram D^n ke dalam ruang CW setelah sel ditempelkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan peta penempelan φ (domain S^{n-1}) dari peta karakteristik Φ (domain D^n).</p>
  <h4>Poin bahasan</h4>
  <p>Φ adalah komposisi inklusi D^n ↪ X ⊔ D^n dengan peta kuotien q: X ⊔ D^n → X ∪_φ D^n; pembatasannya Φ|_{S^{n-1}} sama dengan φ, sedangkan Φ|_{int(D^n)} adalah homeomorfisma ke sel terbuka e^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Φ: D^n → X, dengan Φ|_{S^{n-1}} = φ dan Φ(int(D^n)) = e^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua syarat: (1) Φ kontinu di seluruh D^n, (2) Φ|_{int(D^n)} menyematkan int(D^n) ke e^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^1 = e^0 ∪ e^1, peta karakteristik Φ(t) = (cos 2πt, sin 2πt) untuk t ∈ [0, 1] tidak injektif di ujung {0, 1} namun injektif di (0, 1). Latihan: tuliskan peta karakteristik Φ untuk 2-sel pada torus T^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peta karakteristik untuk sel halus CW (smooth).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 1.C dan langsung dipakai di Bab 5. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan Φ dengan homeomorfisma D^n → cl(e^n) (gagal jika φ tidak injektif, seperti pada S^1).</p>
  </details>
  <details>
  <summary><h3>E. Kompleks CW berhingga vs tak berhingga</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran awal transisi dari penempelan berhingga ke konstruksi induktif tak berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan peran topologi lemah ketika jumlah sel tidak berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kasus berhingga, X adalah hasil langkah berhingga X_0 ⊆ X_1 ⊆ ... ⊆ X_n; pada kasus tak berhingga, X = ⋃_{n=0}^∞ X^n diberi topologi lemah terhadap seluruh kerangka X^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U ⊆ X terbuka ⇔ ∀ n ≥ 0, U ∩ X^n terbuka di X^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah jumlah sel berhingga sebelum memakai argumen kekompakan langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^∞ = ⋃_{n=0}^∞ S^n adalah kompleks CW tak berhingga dengan dua sel di setiap dimensi n ≥ 0. Latihan: daftarkan jumlah sel pada kompleks CW berhingga untuk silinder S^1 × [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Aksioma lengkap topologi lemah dirinci di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 sebagai jembatan ke konstruksi induktif Bab 2. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kompleks CW selalu kompak (salah bila sel berjumlah tak hingga).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Membentuk ruang dari sel</h2></summary>
<p><strong>Catatan:</strong> Menyusun prosedur konstruksi induktif ruang CW dimensi demi dimensi beserta struktur partisinya.</p>
  <details>
  <summary><h3>A. Langkah dasar: kerangka nol X^0 sebagai ruang diskret</h3></summary>
  <p><strong>Catatan:</strong> Memulai pembangunan ruang CW dari himpunan titik diskret yang berfungsi sebagai 0-sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan X^0 sebagai ruang diskret berhingga atau tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap titik di X^0 adalah sebuah 0-sel tertutup sekaligus terbuka; tidak ada peta penempelan yang diperlukan pada tahap 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X^0 = ⊔_{α ∈ I_0} e^0_α (topologi diskret).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih minimal satu titik dasar untuk setiap komponen terhubung yang ingin dibangun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus T^2 cukup dimulai dengan 1 titik X^0 = {v}; graf segmen tertutup [0, 1] memakai X^0 = {0, 1}. Latihan: berapa 0-sel minimum untuk membangun gabungan lepas tiga lingkaran S^1 ⊔ S^1 ⊔ S^1?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membatasi kardinalitas X^0 hanya pada himpunan terhitung.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal konstruksi rekursif Bab 2.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi X^0 topologi indiskret atau topologi subruang R yang tidak diskret.</p>
  </details>
  <details>
  <summary><h3>B. Langkah induktif: menempelkan n-sel serentak ke X^{n-1}</h3></summary>
  <p><strong>Catatan:</strong> Membangun kerangka X^n dari X^{n-1} dengan menempelkan keluarga {D^n_α} secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi X^n sebagai ruang tempel terhadap gabungan lepas ⊔_α D^n_α.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk setiap α ∈ I_n disediakan peta penempelan kontinu φ_α: S^{n-1}_α → X^{n-1}; gabungkan semuanya menjadi φ: ⊔_α S^{n-1}_α → X^{n-1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X^n = X^{n-1} ∪_φ (⊔_{α ∈ I_n} D^n_α).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penempelan antar sel berdimensi sama n tidak memengaruhi hasil homeomorfisma X^n karena semuanya hanya menempel pada X^{n-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari X^0 = {v}, tempelkan dua 1-sel a dan b ke v untuk memperoleh X^1 = S^1 ∨ S^1 (bouquet dua lingkaran). Latihan: rancang X^1 berupa kerangka kubus 3D (8 simpul, 12 rusuk).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penempelan sel dimensi berbeda secara acak (sel n hanya boleh menempel ke X^{n-1}).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.A dengan pola induktif. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan 2-sel baru melompati batas ke interior 2-sel lain alih-alih ke kerangka X^1.</p>
  </details>
  <details>
  <summary><h3>C. Inklusi alamiah X^{n-1} ↪ X^n sebagai subruang tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kerangka lama terbenam secara tertutup di dalam kerangka baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa X^{n-1} tertutup di X^n dan mewarisi topologi aslinya.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk U ⊆ X^{n-1} terbuka, q^{-1}(U) = U ⊔ (⋃_α φ_α^{-1}(U)) terbuka di X^{n-1} ⊔ (⊔ D^n_α), sehingga U terbuka di X^n; komplemen X^n \ X^{n-1} = ⊔ e^n_α terbuka karena prapetanya adalah ⊔ int(D^n_α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X^{n-1} tertutup di X^n dan topologi subruang dari X^n tepat sama dengan topologi asal X^{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta komplemen tiap sel terbuka e^n_α adalah ruang yang menyisakan himpunan tertutup di tiap cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: X^0 = {v} tertutup di X^1 = S^1, dan X^1 = S^1 ∨ S^1 tertutup di torus T^2. Latihan: tunjukkan bahwa setiap sel terbuka e^n_α terbuka relatif di dalam X^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat deformation retract X^{n-1} di dalam X^n.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat validitas filtrasi Bab 4. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sel terbuka e^n selalu terbuka di seluruh ruang X (hanya terbuka di X^n).</p>
  </details>
  <details>
  <summary><h3>D. Struktur sel sebagai partisi himpunan X = ⊔ e^n_α</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap titik x ∈ X terletak pada tepat satu sel terbuka unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan sifat partisi disjoin kompleks CW berdasarkan dimensi terkecil pemuat titik.</p>
  <h4>Poin bahasan</h4>
  <p>Karena X = ⋃_n X^n dan X^n \ X^{n-1} = ⊔_{α ∈ I_n} e^n_α, setiap titik x ∈ X memiliki satu dimensi unik n dan satu indeks α sehingga x ∈ e^n_α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X = ⊔_{n ≥ 0} ⊔_{α ∈ I_n} e^n_α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengidentifikasi struktur sel suatu ruang X, pastikan seluruh sel terbuka saling lepas dan gabungannya tepat menutup X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus T^2 terpartisi menjadi 1 titik v, 2 busur terbuka a, b, dan 1 persegi terbuka σ. Latihan: verifikasi partisi RP^2 menjadi e^0 ⊔ e^1 ⊔ e^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi handle manifold.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat definisi intrinsik (C) dan (W) di Bab 5. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung batas sel (seperti ujung 1-sel) dua kali saat menyusun partisi.</p>
  </details>
  <details>
  <summary><h3>E. Definisi ekuivalen: kondisi (C) closure-finite dan (W) weak topology</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konstruksi induktif (ekstrinsik) dengan definisi aksiomatis Whitehead (intrinsik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan arti singkatan CW: Closure-finite Weak topology.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi (C): penutup setiap sel e^n_α hanya memotong berhingga banyak sel terbuka lain. Kondisi (W): A ⊆ X tertutup ⇔ A ∩ cl(e^n_α) tertutup di cl(e^n_α) untuk setiap sel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ruang CW ⇔ ruang Hausdorff dengan partisi sel {e^n_α} dan peta karakteristik {Φ_α} yang memenuhi (C) dan (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan (C) untuk membuktikan setiap cakram kompak D^n hanya menyentuh berhingga sel pada kerangka sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penutup 2-sel pada torus T^2 memotong tepat 4 sel (1 titik v, 2 rusuk a, b, dan dirinya sendiri). Latihan: periksa apakah syarat (C) terpenuhi pada konstruksi induktif X^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti rinci ekuivalensi kedua definisi dirujuk ke Lampiran Hatcher.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal nama CW dan menjembatani Bab 5. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira huruf C pada CW berarti 'Compact' (C berarti 'Closure-finite').</p>
  </details>
  <details>
  <summary><h3>F. Dimensi kompleks CW dan kasus tak berhingga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi dimensi ruang CW berdasarkan dimensi sel terbesarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kompleks CW berdimensi hingga dari kompleks CW berdimensi tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Jika terdapat n maksimum sehingga I_n ≠ ∅, maka dim(X) = n dan X = X^n; jika I_n ≠ ∅ untuk tak hingga n, maka dim(X) = ∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dim(X) = sup {n ≥ 0 : I_n ≠ ∅}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup periksa indeks tertinggi yang memiliki sel terbuka tak kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap graf adalah kompleks CW berdimensi 1; T^2 berdimensi 2; CP^∞ dan S^∞ berdimensi ∞. Latihan: tentukan dimensi ruang CW dari D^2 × S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dimensi Lebesgue secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan klasifikasi dimensi dasar. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang CW berdimensi hingga harus memiliki berhingga banyak sel (salah, misalnya R sebagai garis bilangan adalah CW 1-dimensi dengan ℵ_0 sel).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Contoh ruang CW sederhana</h2></summary>
<p><strong>Catatan:</strong> Membangun koleksi contoh klasik ruang CW mulai dari bola hingga permukaan tertutup dan ruang projektif.</p>
  <details>
  <summary><h3>A. Bola S^n (dua konstruksi CW berbeda)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu ruang topologi dapat memiliki banyak struktur CW berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan struktur CW minimal (2 sel) dan struktur CW ekuator (2n + 2 sel) bagi S^n.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi minimal: 1 sel e^0 dan 1 sel e^n dengan peta konstan φ: S^{n-1} → e^0. Konstruksi ekuator: dua sel di setiap dimensi 0, 1, ..., n (belahan utara dan selatan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^n = e^0 ∪ e^n (minimal) atau S^n = ⋃_{k=0}^n (e^k_+ ∪ e^k_-).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih struktur minimal untuk perhitungan Euler cepat, dan struktur ekuator bila membutuhkan peta antipodal simetris (untuk RP^n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^2 memiliki 2 sel (1 titik + 1 cakram) pada struktur minimal, atau 6 sel (2 titik, 2 busur, 2 belahan) pada struktur ekuator. Latihan: tuliskan peta penempelan bagi struktur ekuator S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi semua dekomposisi CW bagi S^n.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas konsep CW terhadap Buku 08. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira struktur sel CW bersifat tunggal (invarian unik) seperti triangulasi tertentu.</p>
  </details>
  <details>
  <summary><h3>B. Torus T^2, silinder, dan pita Möbius</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan diagram perekatkan poligon persegi menjadi struktur sel CW eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan kata penempelan (attaching word) batas 2-sel pada kerangka X^1.</p>
  <h4>Poin bahasan</h4>
  <p>Torus T^2: 1 buah 0-sel, 2 buah 1-sel (a, b), 1 buah 2-sel ditempel melalui kata aba^{-1}b^{-1}. Silinder: 2 buah 0-sel, 3 buah 1-sel, 1 buah 2-sel (atau 1, 2, 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T^2 = e^0 ∪ (e^1_a ∪ e^1_b) ∪_{aba^{-1}b^{-1}} e^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti keliling batas poligon berlawanan arah jarum jam dan catat urutan serta arah panah setiap rusuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pita Möbius memiliki struktur CW sederhana berupa 2 buah 0-sel (v_1, v_2), 3 buah 1-sel (dua tepi a, b dan satu garis sambung c), serta 1 buah 2-sel dengan kata acbc (a tepi bawah v_1 → v_2, c garis sambung kanan v_2 → v_1, b tepi atas v_1 → v_2, c garis sambung kiri v_2 → v_1). Latihan: tuliskan kata penempelan bagi botol Klein (aba^{-1}b).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan grup fundamental π_1 lewat kata tersebut (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kuotien persegi Buku 08 ke bahasa sel. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar arah panah sehingga kata aba^{-1}b^{-1} berubah menjadi botol Klein atau RP^2.</p>
  </details>
  <details>
  <summary><h3>C. Permukaan orientabel bergenus g (Σ_g)</h3></summary>
  <p><strong>Catatan:</strong> Memperumum struktur CW torus ke seluruh permukaan tertutup orientabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan dekomposisi CW minimal bagi Σ_g dengan 1 + 2g + 1 = 2g + 2 sel.</p>
  <h4>Poin bahasan</h4>
  <p>Kerangka X^0 = {v}; kerangka X^1 = ⋁_{i=1}^{2g} S^1 berupa bunga 2g lingkaran (a_1, b_1, ..., a_g, b_g); tempelkan satu 2-sel memakai produk komutator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Σ_g = e^0 ∪ (⋁_{i=1}^g (e^1_{a_i} ∪ e^1_{b_i})) ∪_φ e^2, kata ∏_{i=1}^g [a_i, b_i].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan poligon beraturan bersisi 4g dengan pasangan rusuk yang diidentifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk g = 2 (torus ganda), terdapat 1 buah 0-sel, 4 buah 1-sel, dan 1 buah 2-sel dengan batas oktagon a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}. Latihan: hitung total sel struktur minimal untuk Σ_3 (1 + 6 + 1 = 8 sel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema klasifikasi permukaan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan Euler Bab 7. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung jumlah sisi poligon sebagai 2g alih-alih 4g.</p>
  </details>
  <details>
  <summary><h3>D. Ruang projektif real RP^n dan kompleks CP^n</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua contoh paling elegan struktur CW dengan tepat satu sel di setiap dimensi relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun RP^n dan CP^n secara induktif memakai peta proyeksi kuotien bola.</p>
  <h4>Poin bahasan</h4>
  <p>RP^n = RP^{n-1} ∪_q D^n dengan q: S^{n-1} → RP^{n-1} proyeksi dua-ke-satu (antipodal); CP^n = CP^{n-1} ∪_q D^{2n} dengan q: S^{2n-1} → CP^{n-1} peta Hopf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RP^n = e^0 ∪ e^1 ∪ ... ∪ e^n; CP^n = e^0 ∪ e^2 ∪ ... ∪ e^{2n}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa bola terbuka di bagian belahan atas S^n_+ homeomorfik dengan D^n terbuka dan terpetakan bijektif ke RP^n \ RP^{n-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: CP^1 = e^0 ∪ e^2 ≅ S^2; RP^1 = e^0 ∪ e^1 ≅ S^1. Latihan: daftarkan seluruh sel dan dimensinya bagi CP^3 (4 sel: dimensi 0, 2, 4, 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian kasus penuh RP^n dibahas lebih dalam di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan efisiensi struktur CW dibandingkan triangulasi simplicial. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka CP^n memiliki sel berdimensi ganjil.</p>
  </details>
  <details>
  <summary><h3>E. Bouquet lingkaran ⋁_α S^1 dan garis bilangan real R</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh kompleks CW tak kompak atau dengan sel tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun struktur CW sederhana pada garis R dan bunga lingkaran ⋁_n S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Garis R: X^0 = Z dan 1-sel e^1_n = (n, n + 1) untuk setiap n ∈ Z. Bouquet ⋁_α S^1: X^0 = {v} dan satu 1-sel e^1_α dengan peta konstan ke v untuk setiap α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R = Z ∪ (⊔_{n ∈ Z} (n, n + 1)); ⋁_α S^1 = {v} ∪ (⊔_α e^1_α).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat (C) dan (W): di R, setiap interval tertutup [n, n + 1] tertutup di R dan himpunan tertutup lokal tepat sama dengan tertutup di R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bunga tak hingga terhitung ⋁_{n=1}^∞ S^1 adalah ruang CW berdimensi 1 yang tidak kompak dan tidak first-countable di v. Latihan: bangun struktur CW bagi bidang R^2 memakai grid Z^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dengan Hawaiian earring dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan jembatan ke Bab 5 dan 6. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Hawaiian earring homeomorfik dengan bunga tak hingga ⋁_{n=1}^∞ S^1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kerangka dan penyaringan</h2></summary>
<p><strong>Catatan:</strong> Mempelajari barisan filtrasi kerangka X^0 ⊆ X^1 ⊆ X^2 ⊆ ... beserta sifat subkompleks.</p>
  <details>
  <summary><h3>A. Definisi kerangka-k (k-skeleton) X^k</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan potongan ruang CW yang hanya memuat sel berdimensi ≤ k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi X^k untuk setiap k ≥ 0 sebagai ruang CW tersendiri.</p>
  <h4>Poin bahasan</h4>
  <p>X^k = ⋃_{n=0}^k ⋃_{α ∈ I_n} e^n_α; setiap X^k adalah subruang tertutup sekaligus subkompleks berdimensi ≤ k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X^0 ⊆ X^1 ⊆ X^2 ⊆ ... ⊆ X = ⋃_{k=0}^∞ X^k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung sifat yang hanya bergantung pada sel rendah (seperti komponen terhubung), cukup periksa X^1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerangka-1 dari RP^2 adalah S^1; kerangka-1 dari kubus padat adalah 8 simpul + 12 rusuk. Latihan: tentukan X^0, X^1, dan X^2 dari CP^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema aproksimasi seluler (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi konstruksi Bab 2. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut sel terbuka e^k sebagai 'kerangka-k' (seharusnya gabungan seluruh sel berdimensi ≤ k).</p>
  </details>
  <details>
  <summary><h3>B. Subkompleks CW dan pasangan CW (X, A)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bagian ruang CW yang merupakan ruang CW tersendiri secara utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa syarat suatu gabungan sel A ⊆ X menjadi subkompleks.</p>
  <h4>Poin bahasan</h4>
  <p>A ⊆ X adalah subkompleks jika A adalah himpunan tertutup di X yang berupa gabungan sel-sel terbuka (sehingga jika e^n_α ⊆ A, maka seluruh cl(e^n_α) ⊆ A).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A subkompleks X ⇔ A tertutup di X ∧ A gabungan dari beberapa sel terbuka X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah penutup setiap sel di A tetap berada di dalam A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap kerangka X^k adalah subkompleks; pada T^2, lingkaran meridian S^1_a = e^0 ∪ e^1_a adalah subkompleks, sedangkan busur terbuka e^1_a bukan subkompleks. Latihan: berikan contoh subkompleks pada RP^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pasangan CW dalam homologi relatif (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ruang kuotien X/A di Subbab 4.C. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa ketertutupan A ketika membentuk subkompleks dari tak hingga sel.</p>
  </details>
  <details>
  <summary><h3>C. Ruang kuotien X / A terhadap subkompleks A</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa menciutkan subkompleks A menjadi satu titik selalu menghasilkan ruang CW baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan daftar sel ruang kuotien X/A dari sel X dan A.</p>
  <h4>Poin bahasan</h4>
  <p>Jika A ≠ ∅ subkompleks dari X, maka X/A mewarisi struktur CW dengan 1 buah 0-sel baru (titik [A]) ditambah seluruh sel terbuka X \ A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sel(X/A) = {e^0_{[A]}} ∪ {e^n_α : e^n_α ⊆ X \ A}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan komposisi q ∘ Φ_α sebagai peta karakteristik baru bagi sel di luar A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada D^n dengan subkompleks A = S^{n-1}, D^n / S^{n-1} ≅ S^n dengan sel e^0 ∪ e^n. Latihan: tentukan struktur sel dari T^2 / S^1_a (1 buah 0-sel, 1 buah 1-sel, 1 buah 2-sel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema eksisi homologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kuotien Buku 08 dengan subkompleks CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menciutkan himpunan A yang tidak tertutup sehingga gagal menghasilkan ruang Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Produk dua kompleks CW (X × Y) pada kasus lokal kompak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan topologi produk pada X × Y selaras dengan topologi CW sel produk e^m_α × e^n_β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan dimensi dan peta karakteristik sel produk e^m_α × e^n_β.</p>
  <h4>Poin bahasan</h4>
  <p>Karena D^m × D^n ≅ D^{m+n}, sel produk berdimensi m + n; bila X dan Y keduanya CW berhingga (atau satu di antaranya lokal kompak), topologi produk tepat sama dengan topologi lemah CW.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X × Y memiliki sel {e^m_α × e^n_β} berdimensi m + n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup pasangkan semua sel X dengan semua sel Y dan jumlahkan dimensinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T^2 = S^1 × S^1 dengan S^1 = e^0 ∪ e^1 menghasilkan (e^0×e^0), (e^0×e^1), (e^1×e^0), (e^1×e^1) yaitu tepat 1, 2, 1 sel. Latihan: hitung sel produk S^1 × S^2 (struktur minimal: 1, 1, 1, 1 sel).</p>
  <h4>Batas Cakupan</h4>
  <p>Peringatan kegagalan topologi produk pada kasus tak terhitung dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani produk Buku 08 ke teori CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap topologi produk selalu sama dengan topologi CW untuk sembarang dua CW tak berhingga.</p>
  </details>
  <details>
  <summary><h3>E. Sifat penyaringan terhadap himpunan kompak</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lemma penting bahwa setiap subhimpunan kompak K ⊆ X hanya memotong berhingga banyak sel terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan bukti kontradiksi melalui himpunan tak hingga yang diskret dan tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Jika K memotong tak hingga sel terbuka, pilih satu titik x_i ∈ K ∩ e_i dari tiap sel; himpunan S = {x_i} memiliki irisan berhingga (tertutup) dengan setiap sel tertutup (berkat kondisi C), sehingga oleh kondisi W, S dan semua subhimpunannya tertutup — jadi S tertutup diskret tak hingga di K, kontradiksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>K ⊆ X kompak ⇒ K termuat dalam subkompleks berhingga (khususnya K ⊆ X^N untuk suatu N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teknik 'pilih satu titik per sel' adalah argumen standar utama untuk ruang CW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap lintasan kontinu γ: [0, 1] → S^∞ pasti termuat di dalam suatu bola berdimensi hingga S^N. Latihan: gunakan fakta ini untuk menyimpulkan sifat kompak X ⇔ X memiliki berhingga banyak sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat CW sebagai k-space secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi kunci pembuktian Bab 5 dan 8. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggunakan kondisi (C) closure-finite saat membuktikan S ∩ cl(e) berhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Syarat topologi lemah</h2></summary>
<p><strong>Catatan:</strong> Membedah makna tepat topologi lemah (weak topology), uji kontinuitas, dan mengapa ia penting bagi ruang CW tak berhingga.</p>
  <details>
  <summary><h3>A. Definisi topologi lemah terhadap keluarga subruang penutup</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan topologi paling halus yang membuat seluruh inklusi kerangka X^n ↪ X kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan definisi formal topologi lemah (final topology / coherent topology).</p>
  <h4>Poin bahasan</h4>
  <p>Diberikan X = ⋃_α A_α dengan masing-masing A_α bertopologi, topologi lemah menetapkan U ⊆ X terbuka ⇔ U ∩ A_α terbuka di A_α untuk semua α (ekuivalen untuk himpunan tertutup).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F ⊆ X tertutup ⇔ ∀ α, F ∩ A_α tertutup di A_α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memeriksa ketertutupan atau keterbukaan pada X, cukup potong himpunan dengan setiap A_α lalu periksa di masing-masing A_α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^∞ = ⋃ S^n, himpunan F tertutup ⇔ F ∩ S^n tertutup di S^n untuk semua n ≥ 0. Latihan: periksa apakah {1/n : n ≥ 1} tertutup pada kompleks CW garis R = Z ∪ ⋃ (n, n + 1) (tidak, karena 0 ∈ cl({1/n}) di [0, 1]).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi lemah analisis fungsional (Banach).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan topologi akhir Buku 10 dengan ruang CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar istilah 'topologi lemah' (weak topology = koheren/paling halus terhadap inklusi) dengan 'topologi awal' (initial = paling kasar).</p>
  </details>
  <details>
  <summary><h3>B. Uji kontinuitas fungsi f: X → Y pada ruang CW</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat universal bahwa f kontinu jika dan hanya jika pembatasannya pada tiap sel tertutup kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan pembuktian kontinuitas peta keluar dari kompleks CW.</p>
  <h4>Poin bahasan</h4>
  <p>Karena X memiliki topologi lemah terhadap {Φ_α(D^n_α)}, untuk setiap V ⊆ Y tertutup, f^{-1}(V) tertutup ⇔ Φ_α^{-1}(f^{-1}(V)) = (f ∘ Φ_α)^{-1}(V) tertutup di D^n_α untuk semua α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu ⇔ ∀ α, f ∘ Φ_α: D^n_α → Y kontinu (⇔ ∀ k, f|_{X^k} kontinu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendefinisikan peta kontinu f dari X ke Y, cukup tentukan f di tiap cakram D^n_α secara kontinu dan serasi pada batas S^{n-1}_α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membangun fungsi kontinu f: RP^∞ → Y cukup dengan mendefinisikan f_n: RP^n → Y yang serasi f_{n+1}|_{RP^n} = f_n. Latihan: verifikasi bahwa peta f: [0, ∞) → R kontinu bila kontinu di setiap [n, n + 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan homotopi secara penuh (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan praktis utama pemakaian topologi lemah. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan uji ini pada arah sebaliknya (fungsi ke dalam X alih-alih keluar dari X).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa topologi lemah berbeda dari topologi subruang R^∞</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh eksplisit himpunan yang tertutup di S^∞ (CW) tetapi tidak tertutup di subruang ℓ^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan S^∞ bertopologi CW dari bola satuan ruang Hilbert S(ℓ^2).</p>
  <h4>Poin bahasan</h4>
  <p>Ambil barisan x_n = √(1 − 1/n^2) e_1 + (1/n) e_n untuk n ≥ 2 pada S^∞ (∥x_n∥ = 1); di ℓ^2 jaraknya ke e_1 adalah √((√(1 − 1/n^2) − 1)^2 + 1/n^2) → 0, sedangkan di S^∞ (CW), himpunan {x_n : n ≥ 2} memotong tiap S^N pada berhingga titik sehingga tertutup dan tidak memuat e_1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi lemah CW lebih halus (strictly finer) daripada topologi subruang ℓ^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan barisan titik yang menempuh tak hingga dimensi untuk memisahkan kedua topologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan (1/n)e_n di R^∞ (CW) tidak memiliki titik limit 0 karena himpunan {(1/n)e_n} tertutup di setiap R^N. Latihan: periksa bahwa fungsi f(x_1, x_2, ...) = ∑ n x_n kontinu pada R^∞ (CW) karena pada tiap R^N jumlahnya berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Hilbert secara analitis.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan intuisi penting pada ruang berdimensi tak hingga. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap R^∞ bertopologi CW metrisabel (gagal karena tidak first-countable di 0).</p>
  </details>
  <details>
  <summary><h3>D. Kondisi closure-finite (C) sebagai pengimbang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa syarat setiap sel tertutup hanya memotong berhingga sel mutlak diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan akibat yang muncul bila syarat (C) dilanggar.</p>
  <h4>Poin bahasan</h4>
  <p>Jika satu 2-sel tertutup boleh memotong tak hingga 0-sel, maka himpunan 0-sel yang menyusun batas tidak lagi bersifat berhingga sehingga argumen Bab 4.E runtuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi (C): ∀ α, cl(e^n_α) ⊆ gabungan berhingga sel terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi sifat (C) dengan memeriksa kekompakan gambar φ_α(S^{n-1}) di dalam kerangka X^{n-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada konstruksi induktif, S^{n-1} kompak sehingga φ_α(S^{n-1}) kompak di X^{n-1}, otomatis memotong berhingga sel oleh Bab 4.E. Latihan: jelaskan mengapa konstruksi induktif selalu menjamin (C).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleks sel non-CW umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.E dan Bab 4.E. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat (C) berarti setiap 0-sel hanya boleh disentuh berhingga banyak sel lain (itu definisi locally finite, bukan closure-finite).</p>
  </details>
  <details>
  <summary><h3>E. Kompleks CW lokal berhingga (locally finite) dan metrisabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan sebuah kompleks CW memiliki basis terhitung lokal atau bersifat metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan syarat agar ruang CW menjadi lokal kompak dan metrisabel.</p>
  <h4>Poin bahasan</h4>
  <p>X locally finite berarti setiap titik x ∈ X memiliki lingkungan yang hanya memotong berhingga banyak sel; untuk ruang CW, lokal kompak ⇔ lokal berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ruang CW: lokal kompak ⇔ lokal berhingga (⇔ tiap sel tertutup hanya menyentuh berhingga sel lain).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah setiap simpul memiliki derajat berhingga pada kompleks berdimensi 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis R (tiap titik menyentuh paling banyak 2 rusuk) lokal berhingga dan metrisabel; bunga tak hingga ⋁_{n=1}^∞ S^1 tidak lokal berhingga di v sehingga gagal lokal kompak dan gagal first-countable. Latihan: periksa apakah grid Z^2 di R^2 lokal berhingga (ya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan penuh teorema metrisabilitas Nagata–Smirnov untuk CW.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan Bab 6. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan closure-finite dengan locally finite.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Contoh ruang bukan CW</h2></summary>
<p><strong>Catatan:</strong> Menguji batas definisi CW melalui lima contoh ruang penting yang gagal memenuhi salah satu aksioma CW.</p>
  <details>
  <summary><h3>A. Anting Hawaii (Hawaiian earring) H</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa gabungan lingkaran berjari-jari 1/n di R^2 gagal menjadi kompleks CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan H tidak memenuhi sifat lokal maupun topologi lemah dari bunga lingkaran ⋁_{n=1}^∞ S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Pada H, barisan titik p_n = (2/n, 0) konvergen ke (0, 0) di topologi subruang R^2, sehingga {(2/n, 0)} tidak tertutup; sebaliknya pada ⋁_{n=1}^∞ S^1 bertopologi CW, himpunan 1 titik per lingkaran selalu tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H ≇ ⋁_{n=1}^∞ S^1 (topologi CW).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen himpunan tertutup S = {p_n} untuk membedakan topologi H dari topologi CW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: H kompak dan metrisabel namun bukan CW; sedangkan ⋁_{n=1}^∞ S^1 adalah CW namun tidak kompak dan tidak metrisabel. Latihan: jelaskan mengapa H tidak dapat diberi struktur CW lain karena H gagal semilocally simply connected di (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti rinci π_1(H) milik Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali kontras dengan Buku 11 Bab 18.C. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Hawaiian earring sama dengan kompleks CW 1-dimensi berjumlah sel tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Himpunan Cantor C</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ruang kompak terputus total tak terhitung tidak dapat diberi struktur CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan sifat terhubung lokal dari ruang CW untuk menyangkal keberadaan struktur CW pada C.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kompleks CW bersifat terhubung lokal (bahkan terhubung-jalur lokal); karena himpunan Cantor C terputus total tanpa titik terisolasi, C gagal terhubung lokal sehingga mustahil berupa ruang CW.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X CW ⇒ X locally path-connected; C tidak locally connected ⇒ C bukan CW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup gunakan kegagalan sifat universal CW (Bab 8) untuk menyangkal status CW suatu ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bilangan rasional Q juga terputus total tanpa titik terisolasi sehingga bukan CW. Latihan: periksa apakah ruang diskret tak terhitung dapat menjadi ruang CW (ya, sebagai X^0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat Cantor dalam topologi umum (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat Bab 8 secara cepat sebagai penyaring. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua ruang kompak metrisabel pasti memiliki struktur CW.</p>
  </details>
  <details>
  <summary><h3>C. Kurva sinus topologis S̄</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kegagalan keterhubungan-jalur lokal pada S̄ memutus kemungkinan struktur CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membantah status CW bagi S̄ = {(x, sin(1/x))} ∪ ({0} × [−1, 1]).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap ruang CW yang terhubung otomatis terhubung-jalur (karena CW selalu locally path-connected); karena S̄ terhubung tetapi tidak terhubung-jalur, S̄ bukan ruang CW.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S̄ terhubung ∧ S̄ tidak terhubung-jalur ⇒ S̄ bukan CW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji terlebih dahulu apakah ruang terhubung namun gagal terhubung-jalur; jika ya, ruang tersebut bukan CW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: comb space K (terhubung-jalur tetapi gagal lokal) juga bukan ruang CW. Latihan: jelaskan mengapa deleted comb space K_d bukan ruang CW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti panjang S̄ gagal jalur (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 11 dengan klasifikasi CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendekomposisi S̄ menjadi 0-sel, 1-sel garis vertikal, dan 1-sel kurva sinus (gagal karena kondisi penempelan).</p>
  </details>
  <details>
  <summary><h3>D. Ruang bukan Hausdorff dan topologi kofinit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa ruang non-Hausdorff otomatis keluar dari definisi kompleks CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan setiap ruang CW bersifat Hausdorff (bahkan normal T_4).</p>
  <h4>Poin bahasan</h4>
  <p>Topologi kofinit pada himpunan tak hingga X gagal Hausdorff (dua himpunan terbuka tak kosong selalu beririsan), sehingga bukan kompleks CW.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X CW ⇒ X Hausdorff (T_2) dan normal (T_4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa aksioma T_2 paling awal sebelum mencoba mengonstruksi sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis dengan dua titik asal (line with two origins) adalah manifold lokal namun bukan Hausdorff sehingga bukan CW. Latihan: periksa apakah ruang Sierpiński {a, b} dengan T = {∅, {a}, {a, b}} dapat menjadi CW (tidak, bukan T_1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma separasi rinci (Buku 15–16).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat Hausdorff Bab 8. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang terhubung lokal otomatis menjadi ruang CW.</p>
  </details>
  <details>
  <summary><h3>E. Produk dua kompleks CW tak berhingga (Dowker's example)</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan fakta lanjutan bahwa topologi produk pada X × Y bisa gagal menjadi CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi agar produk dua CW tetap berupa CW.</p>
  <h4>Poin bahasan</h4>
  <p>Jika X dan Y keduanya CW dengan masing-masing memiliki tak terhitung banyak sel (misalnya dua bunga tak terhitung), topologi produk X × Y dapat gagal memiliki topologi lemah sel produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X, Y CW terhitung ⇒ X × Y (topologi produk) tetap CW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kasus umum tanpa asumsi terhitung, selalu berikan X × Y topologi lemah (compactly generated product) alih-alih topologi produk biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R × R dan S^1 × S^∞ tetap CW dalam topologi produk biasa karena salah satunya lokal kompak. Latihan: sebutkan syarat pada faktor agar X × Y otomatis CW (keduanya terhitung atau salah satunya lokal kompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti teknis contoh Dowker tidak dijabarkan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan melengkapi Bab 4.D. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produk dua kompleks CW selalu berupa kompleks CW tanpa memeriksa kardinalitas atau kekompakan lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rumus karakteristik Euler untuk CW</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan invarian hitung paling terkenal dari kompleks CW berhingga: jumlah berganti-ganti sel per dimensi.</p>
  <details>
  <summary><h3>A. Definisi χ(X) = ∑ (−1)^n c_n</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan karakteristik Euler seluler untuk kompleks CW berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung χ(X) langsung dari banyaknya n-sel c_n pada X.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk kompleks CW berhingga X dengan c_n menyatakan banyak n-sel, χ(X) = c_0 − c_1 + c_2 − c_3 + ... = ∑_{n=0}^d (−1)^n c_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(X) = ∑_{n=0}^d (−1)^n c_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar (c_0, c_1, c_2, ...), beri tanda +, −, +, −, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola S^2 minimal (c_0=1, c_2=1) memberi χ(S^2) = 1 − 0 + 1 = 2; struktur ekuator (c_0=2, c_1=2, c_2=2) memberi 2 − 2 + 2 = 2. Latihan: hitung χ(D^n) dari struktur CW 0-sel dan n-sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Invariansi homotopi penuh χ(X) dirujuk ke homologi seluler Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas rumus polihedron V − E + F = 2 ke semua dimensi. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan angka 0 bagi dimensi yang tidak memiliki sel sehingga salah tanda (−1)^n.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan χ pada S^n, T^2, RP^n, dan CP^n</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan rumus χ pada seluruh contoh utama Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup χ untuk empat keluarga ruang klasik.</p>
  <h4>Poin bahasan</h4>
  <p>S^n: 1 + (−1)^n. T^2: 1 − 2 + 1 = 0. RP^n: ∑_{k=0}^n (−1)^k = 1 jika n genap, 0 jika n ganjil. CP^n: ∑_{k=0}^n (−1)^{2k} = n + 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(S^n) = 1 + (−1)^n; χ(RP^n) = (1 + (−1)^n)/2; χ(CP^n) = n + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas dimensi n untuk S^n dan RP^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: χ(S^3) = 0, χ(RP^2) = 1, χ(RP^3) = 0, χ(CP^2) = 3. Latihan: hitung χ(S^2 × S^2) dan verifikasi kesamaannya dengan χ(S^2)·χ(S^2) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kelas Chern atau Euler vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan Bab 3.A–3.D. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menduga χ(RP^3) = 1 karena mengira semua RP^n sama.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik Euler permukaan tertutup Σ_g dan N_k</h3></summary>
  <p><strong>Catatan:</strong> Menghitung χ bagi permukaan orientabel bergenus g dan non-orientabel k-crosscap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus χ(Σ_g) = 2 − 2g dan χ(N_k) = 2 − k dari struktur sel minimal.</p>
  <h4>Poin bahasan</h4>
  <p>Σ_g memiliki c_0 = 1, c_1 = 2g, c_2 = 1 sehingga χ(Σ_g) = 1 − 2g + 1 = 2 − 2g. N_k = #^k RP^2 memiliki c_0 = 1, c_1 = k, c_2 = 1 sehingga χ(N_k) = 2 − k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(Σ_g) = 2 − 2g; χ(N_k) = 2 − k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan χ sebagai sidik jari numerik untuk mengklasifikasikan permukaan tertutup setelah menentukan orientabilitasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: botol Klein adalah N_2 sehingga χ(K) = 2 − 2 = 0 (sama dengan χ(T^2), dibedakan oleh orientabilitas). Latihan: tentukan genus permukaan orientabel bila χ = −6 (g = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema klasifikasi permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3.C secara kuantitatif. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar rumus 2 − 2g untuk permukaan non-orientabel (gagal pada RP^2 yang memiliki χ = 1).</p>
  </details>
  <details>
  <summary><h3>D. Sifat multiplikatif produk dan aditif gabungan / kuotien</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan tiga aturan aljabar cepat untuk menghitung χ ruang gabungan atau produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus χ(X × Y), χ(X ∪ Y), dan χ(X / A) tanpa mendaftar semua sel ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Produk: χ(X × Y) = χ(X)·χ(Y). Gabungan subkompleks: χ(X ∪ Y) = χ(X) + χ(Y) − χ(X ∩ Y). Kuotien: χ(X / A) = χ(X) − χ(A) + 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(X × Y) = χ(X)χ(Y); χ(X ∪ Y) = χ(X) + χ(Y) − χ(X ∩ Y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan inklusi-eksklusi pada jumlah sel c_n untuk membuktikan ketiga identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: χ(T^2) = χ(S^1 × S^1) = 0·0 = 0; χ(S^1 ∨ S^1) = χ(S^1) + χ(S^1) − χ({p}) = 0 + 0 − 1 = −1. Latihan: hitung χ(Σ_2 × CP^1) = (−2)·2 = −4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat fibration χ(E) = χ(B)·χ(F).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4.C–4.D dengan perhitungan cepat. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambah +1 pada rumus kuotien χ(X / A) = χ(X) − χ(A) + 1 (untuk 0-sel hasil penciutan A).</p>
  </details>
  <details>
  <summary><h3>E. Efek subdivisi seluler terhadap karakteristik Euler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kombinatorial mengapa membagi satu sel menjadi dua sel baru tidak mengubah χ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi perubahan (Δc_0, Δc_1, Δc_2) saat melakukan subdivisi rusuk atau muka.</p>
  <h4>Poin bahasan</h4>
  <p>Membagi 1 rusuk oleh 1 titik baru menambah Δc_0 = +1, Δc_1 = +1 sehingga Δχ = 1 − 1 = 0; membagi 1 muka 2-sel oleh 1 rusuk baru menambah Δc_1 = +1, Δc_2 = +1 sehingga Δχ = −1 + 1 = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subdivisi k-sel menjadi dua k-sel oleh (k−1)-sel: Δχ = (−1)^{k-1}(+1) + (−1)^k(+1) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih bersih di tiap dimensi yang tersentuh operasi subdivisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memotong persegi T^2 sepanjang diagonal menambah 1 rusuk dan 1 segitiga sehingga (1, 2, 1) → (1, 3, 2), tetapi 1 − 3 + 2 = 0 tetap. Latihan: hitung perubahan (c_0, c_1, c_2) jika satu titik diletakkan di tengah muka segitiga lalu dihubungkan ke ketiga sudut (+1, +3, +2; Δχ = 1 − 3 + 2 = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti invariansi topologis umum dirujuk ke Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum sifat topologis umum Bab 8. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menempelkan titik lepas di luar X tidak mengubah χ (itu menambah Δc_0 = +1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sifat ruang CW</h2></summary>
<p><strong>Catatan:</strong> Merangkum sifat-sifat topologis istimewa yang otomatis dimiliki oleh setiap kompleks CW.</p>
  <details>
  <summary><h3>A. Kompleks CW selalu Hausdorff (T_2) dan normal (T_4)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hasil fundamental separasi ruang CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan gagasan pembuktian induktif bahwa dua himpunan tertutup disjoin dapat dipisahkan pada setiap kerangka.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan memperluas fungsi kontinu f: A ∪ B → [0, 1] (bernilai 0 di A, 1 di B) sel demi sel memakai Lemma Tietze pada cakram D^n, terbentuk fungsi Urysohn kontinu pada seluruh X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ruang CW ⇒ X Hausdorff (T_2) dan normal (T_4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode perluasan bertahap di atas kerangka X^n untuk mengonstruksi lingkungan terbuka pemisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan kompleks CW tak terhitung seperti ⋁_R S^1 tetap normal (T_4) meskipun tidak metrisabel. Latihan: jelaskan mengapa sifat normal pada ruang T_1 langsung menjamin sifat reguler (T_3).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti rinci lemma ekstensi perluasan Urysohn dirujuk ke Lampiran Hatcher.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penyaring Bab 6.D. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran Prop. A.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat normal pada CW berarti CW selalu metrisabel.</p>
  </details>
  <details>
  <summary><h3>B. Keterhubungan dan keterhubungan-jalur lokal pada CW</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap titik di kompleks CW memiliki basis lingkungan terbuka yang dapat dikerutkan (terhubung-jalur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan implikasi cepat: CW terhubung ⇔ CW terhubung-jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk lingkungan terbuka U memuat x ∈ e^n_α, bangun lingkungan V bertahap: mulai dari bola terbuka kecil di e^n_α, lalu tambahkan kerah (collar) terbuka kecil di dalam tiap sel dimensi lebih tinggi yang menempel di sekitar V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ruang CW ⇒ X locally contractible ⇒ X locally path-connected.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil ini untuk mengganti sifat terhubung dengan terhubung-jalur pada seluruh ruang CW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen terhubung setiap kompleks CW selalu klopen dan berimpit dengan komponen jalurnya. Latihan: jelaskan mengapa fakta ini langsung menyingkirkan C dan S̄ dari kelas CW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi kerah teknis secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 11 Bab 9 langsung ke teori CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran Prop. A.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap kompleks CW terhubung secara global (salah, X^0 dengan 2 titik tak terhubung).</p>
  </details>
  <details>
  <summary><h3>C. Kekompakan ruang CW: kompak ⇔ berhingga sel</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan karakterisasi aljabar-kombinatorial kekompakan pada kompleks CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan ekuivalensi penuh antara kekompakan dan keberhinggaan jumlah sel.</p>
  <h4>Poin bahasan</h4>
  <p>Arah (⇐): X adalah gabungan berhingga citra kontinu cakram kompak D^n_α sehingga kompak. Arah (⇒): menurut Bab 4.E, himpunan kompak X hanya dapat memotong berhingga banyak sel terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ruang CW kompak ⇔ X memiliki berhingga banyak sel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa kekompakan suatu ruang CW, cukup hitung apakah ∑_n |I_n| &lt; ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^∞ dan R (garis Z ∪ ⋃ (n, n+1)) memiliki tak hingga sel sehingga gagal kompak; RP^n dan T^2 memiliki berhingga sel sehingga kompak. Latihan: apakah bunga terhitung ⋁_{n=1}^∞ S^1 kompak? (Tidak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang CW kompak-lokal secara detail ulang (Bab 5.E).</p>
  <h4>Keterkaitan</h4>
  <p>Menggenapi hasil Bab 4.E. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran Prop. A.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kompleks CW berdimensi hingga pasti kompak (gagal pada garis R).</p>
  </details>
  <details>
  <summary><h3>D. Parakompakan dan keberadaan partisi satuan</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan sifat lanjut bahwa seluruh kompleks CW bersifat parakompak (teorema Miyazaki).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan parakompakan dengan konstruksi geometris dan ruang berkover.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap penutup terbuka pada kompleks CW memiliki penghalusan terbuka lokal berhingga (locally finite refinement).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ruang CW ⇒ X parakompak (T_2 + setiap penutup terbuka punya penghalusan lokal berhingga).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat ini memastikan tersedianya partisi satuan kontinu pada setiap kompleks CW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang proyeksi tak hingga RP^∞ parakompak walau tidak lokal kompak. Latihan: sebutkan perbedaan antara locally finite pada sel dan locally finite pada penutup terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh teorema Miyazaki berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi profil sifat topologis ruang CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira parakompakan hanya dimiliki oleh ruang metrisabel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan posisi CW terhadap kelas manifold topologis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan syarat ruang CW dengan manifold topologis (lokal Euclid, Hausdorff, second-countable).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa tidak semua CW adalah manifold, namun banyak manifold memiliki struktur CW.</p>
  <h4>Poin bahasan</h4>
  <p>Manifold kompak selalu dapat diberi struktur CW berhingga (untuk dimensi ≤ 3 selalu dapat ditriangulasi; untuk semua dimensi kompak halus memakai teori Morse). Sebaliknya, bunga S^1 ∨ S^1 adalah CW tetapi bukan manifold di titik temu v.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Manifold halus ⊂ (ruang yang punya struktur CW); CW ⊄ Manifold.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah titik simpul v memiliki lingkungan lokal Euclid R^n untuk membedakan CW umum dari manifold.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RP^2 adalah CW sekaligus manifold; huruf 'T' adalah CW 1-dimensi tetapi bukan manifold 1-dimensi. Latihan: tentukan apakah kerangka-1 kubus merupakan manifold (bukan, titik sudut berderajat 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manifold topologis tak tertriangulasi (E_8 manifold).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju perbandingan dengan kompleks simplicial Bab 9. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kompleks CW dengan triangulasi manifold.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Hubungan dengan kompleks simplicial</h2></summary>
<p><strong>Catatan:</strong> Membandingkan kompleks CW dengan kompleks simplicial klasik dari sisi efisiensi, fleksibilitas, dan keterkaitan.</p>
  <details>
  <summary><h3>A. Simpleks standar Δ^n dan kompleks simplicial</h3></summary>
  <p><strong>Catatan:</strong> Meninjau blok pembangun kaku berupa titik, segmen, segitiga, dan tetrahedron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis definisi sederhana kompleks simplicial sebagai gabungan simpleks yang beririsan pada muka bersama.</p>
  <h4>Poin bahasan</h4>
  <p>Δ^n = {(t_0, ..., t_n) ∈ R^{n+1} : t_i ≥ 0, ∑ t_i = 1}; syarat kompleks simplicial: setiap muka dari anggota K berada di K, dan irisan dua simpleks adalah kosong atau satu muka bersama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δ^n ≅ D^n; irisan σ_1 ∩ σ_2 ∈ {∅} ∪ K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan dua simpul yang berbeda tidak dihubungkan lebih dari satu rusuk (tidak ada loop maupun rusuk ganda).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga padat Δ^2 memiliki 3 simpul, 3 rusuk, dan 1 muka. Latihan: mengapa satu lingkaran S^1 dengan 1 simpul dan 1 rusuk bukan kompleks simplicial?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas homologi simplicial penuh (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik pembanding langsung bagi CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar 1 rusuk melingkar (loop) lalu menyebutnya kompleks simplicial.</p>
  </details>
  <details>
  <summary><h3>B. Setiap kompleks simplicial adalah kompleks CW khusus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa struktur simplicial (Δ-kompleks) tertanam alami sebagai subkelas ruang CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi syarat tambahan yang harus dipenuhi oleh CW agar menjadi kompleks simplicial.</p>
  <h4>Poin bahasan</h4>
  <p>Karena Δ^n ≅ D^n dan ∂Δ^n ≅ S^{n-1}, setiap kompleks simplicial memenuhi penempelan induktif CW dengan peta penempelan berupa penyematan linier pada muka-muka Δ^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompleks simplicial ⊂ Δ-kompleks ⊂ Kompleks CW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis X^k sebagai gabungan semua simpleks berdimensi ≤ k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas tetrahedron ∂Δ^3 adalah kompleks simplicial sekaligus struktur CW bagi S^2 dengan (c_0, c_1, c_2) = (4, 6, 4). Latihan: verifikasi χ(∂Δ^3) = 4 − 6 + 4 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas subdivisi barisik (barycentric subdivision) secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan simplicial dalam hierarki CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kompleks CW harus berupa gabungan simpleks yang kaku.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa CW jauh lebih hemat sel daripada simplicial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jumlah sel minimal untuk S^2, T^2, dan RP^2 pada kedua model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendemonstrasikan efisiensi perhitungan ruang CW.</p>
  <h4>Poin bahasan</h4>
  <p>Pada S^2: CW butuh 2 sel, simplicial minimum 4 simpul + 6 rusuk + 4 segitiga = 14 sel. Pada T^2: CW butuh 4 sel (1, 2, 1), simplicial minimum 7 simpul + 21 rusuk + 14 segitiga = 42 sel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T^2: CW (4 sel) vs Simplicial minimum (42 sel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perhitungan homologi atau Euler, selalu pilih struktur CW minimal ketimbang triangulasi simplicial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RP^2 butuh 3 sel (1, 1, 1) pada CW, tetapi minimum 6 simpul + 15 rusuk + 10 segitiga = 31 sel pada triangulasi simplicial (hemicosahedron). Latihan: hitung perbandingan sel bagi S^1 (CW 2 sel vs simplicial minimum 3+3 = 6 sel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan batas bawah 7 simpul pada triangulasi torus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama transisi menuju Buku 33. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu membangun triangulasi puluhan segitiga saat 1 sel sudah cukup.</p>
  </details>
  <details>
  <summary><h3>D. Kompleks Delta (Δ-kompleks) sebagai jembatan tengah</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan Δ-kompleks Hatcher yang membolehkan identifikasi muka tanpa larangan loop ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan Δ-kompleks dari simplicial biasa dan dari CW umum.</p>
  <h4>Poin bahasan</h4>
  <p>Δ-kompleks memakai Δ^n dan membolehkan simpul-simpul satu simpleks diidentifikasi, tetapi peta penempelan muka harus tetap bersifat afin/linier preserving order.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simplicial ⊂ Δ-kompleks ⊂ CW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai panah urutan simpul (0 → 1 → 2) pada tiap segitiga untuk mendefinisikan Δ-kompleks torus (1 simpul, 3 rusuk, 2 segitiga).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus T^2 sebagai Δ-kompleks cukup memakai 2 segitiga dengan 1 simpul dan 3 rusuk (6 sel total: 1, 3, 2; χ = 1 − 3 + 2 = 0). Latihan: bangun Δ-kompleks untuk pita Möbius memakai 2 segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas set simplicial (simplicial sets) kategori.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum antara Bab 9.A dan 9.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka Δ-kompleks membolehkan satu 2-sel ditempelkan melalui peta konstan ke 1 titik (itu hanya di CW).</p>
  </details>
  <details>
  <summary><h3>E. Kapan triangulasi simplicial tetap dipilih</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan situasi ketika sifat linier kaku pada simpleks lebih menguntungkan daripada fleksibilitas CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi aplikasi kombinatorika, grafika komputer (mesh), dan algoritma komputasi.</p>
  <h4>Poin bahasan</h4>
  <p>Triangulasi simplicial unggul untuk pemodelan mesh 3D, interpolasi linier potongan-demi-potongan, dan algoritma komputasi topologi data (persistent homology).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CW unggul untuk bukti &amp; teori; simplicial unggul untuk komputasi mesh &amp; geometri PL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih representasi sesuai tujuan: analitis/teori vs numerik/komputasional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perangkat lunak CAD dan pemrosesan citra 3D menyimpan permukaan bola sebagai mesh segitiga (simplicial), bukan 1 titik + 1 cakram. Latihan: sebutkan satu keunggulan dan satu kelemahan model simplicial dibanding CW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma komputasi mesh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum praktek perakitan Bab 10. Sumber: Munkres, J. R. (1984), Elements of Algebraic Topology, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap struktur simplicial sudah usang dan tidak berguna sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Membangun ruang dari data sel</h2></summary>
<p><strong>Catatan:</strong> Melatih penerjemahan spesifikasi aljabar/kombinatorial (jumlah sel dan kata penempelan) menjadi bentuk geometris.</p>
  <details>
  <summary><h3>A. Membaca spesifikasi 2-kompleks: (c_0, c_1, c_2) dan kata batas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bentuk permukaan dari daftar simpul, rusuk berarah, dan kata penempelan 2-sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi sketsa poligon identifikasi dari data (X^0, X^1, kata φ).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap huruf pada kata penempelan melambangkan 1-sel dengan arah; eksponen +1 searah, −1 berlawanan arah; ujung tiap huruf harus bersesuaian membentuk loop tertutup di X^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Presentasi 2-kompleks: ⟨e^1_1, ..., e^1_m | w_1, ..., w_k⟩.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar poligon bersisi |w| untuk tiap kata w, beri tanda panah sesuai huruf dan eksponen, lalu rekatkan sisi berlabel sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ⟨a, b | abab^{-1}⟩ merekatkan sisi a searah dan sisi b berlawanan arah sehingga menghasilkan botol Klein. Latihan: identifikasi ruang dari ⟨a | a^2⟩ (RP^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prezentasi grup fundamental dari kata tersebut secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 3.B–3.C secara terbalik. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan rusuk tanpa memeriksa arah panahnya.</p>
  </details>
  <details>
  <summary><h3>B. Ruang dunce hat dan kompleks dengan satu kata tiga huruf</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan contoh klasik 2-kompleks kontraktif dari 1 titik, 1 rusuk, dan 1 segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis ruang yang dibangun dari kata penempelan a^2 a^{-1} pada satu 0-sel dan satu 1-sel.</p>
  <h4>Poin bahasan</h4>
  <p>Dunce hat dibangun dari 1 buah 0-sel, 1 buah 1-sel (a), dan 1 buah 2-sel (segitiga) dengan ketiga sisinya diidentifikasi ke a: dua searah, satu berlawanan arah (kata a · a · a^{-1}).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dunce hat: (c_0, c_1, c_2) = (1, 1, 1), kata aaa^{-1}; χ = 1 − 1 + 1 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan dari RP^2 (kata a^2) dan ruang Moore M(Z/3, 1) (kata a^3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang Moore M(Z/n, 1) diperoleh dengan menempelkan 2-sel ke S^1 memakai peta z ↦ z^n (kata a^n). Latihan: hitung karakteristik Euler M(Z/n, 1) untuk semua n ≥ 2 (selalu 1 − 1 + 1 = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa dunce hat kontraktif secara homotopi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekayaan data sel berdimensi 2. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap 2-kompleks dengan (1, 1, 1) dan χ = 1 pasti homeomorfik dengan RP^2.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah struktur sel dengan mengempiskan pohon rentang (spanning tree)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan kompleks CW berhingga terhubung agar hanya memiliki satu 0-sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan operasi penciutan X / T terhadap pohon rentang T di kerangka X^1.</p>
  <h4>Poin bahasan</h4>
  <p>Karena setiap pohon berhingga T kontraktif, menciutkan subkompleks T ⊆ X^1 menjadi satu titik mempertahankan tipe homotopi X sambil menurunkan c_0 menjadi tepat 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung ⇒ X ≃ X / T dengan c_0(X / T) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pohon rentang T pada X^1 yang memuat seluruh simpul tanpa siklus, lalu hapus seluruh simpul kecuali 1 dan seluruh rusuk di T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas tetrahedron (4 simpul, 6 rusuk, 4 muka) memiliki pohon rentang 3 rusuk; mengempiskannya memberi (1, 3, 4) dengan χ = 1 − 3 + 4 = 2. Latihan: tentukan sisa (c_0, c_1, c_2) pada kubus (8, 12, 6) setelah mengempiskan pohon rentang (1, 5, 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa X / T selalu homotopi ekuivalen ke X secara umum (pasangan CW memiliki HEP, Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori graf dengan penyederhanaan CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 Prop. 0.17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengempiskan siklus (bukan pohon) lalu mengira tipe homotopi tetap sama.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun ruang dari pasangan peta penempelan yang homotopik</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan prinsip bahwa mengubah peta penempelan φ menjadi φ' yang homotopik tidak mengubah tipe homotopi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan homotopi peta penempelan untuk menyederhanakan penempelan sel.</p>
  <h4>Poin bahasan</h4>
  <p>Jika φ_0 ≃ φ_1: S^{n-1} → X, maka X ∪_{φ_0} D^n ≃ X ∪_{φ_1} D^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ_0 ≃ φ_1 ⇒ X ∪_{φ_0} D^n ≃ X ∪_{φ_1} D^n (ekuivalen homotopi, walau belum tentu homeomorfik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sederhanakan peta penempelan rumit ke peta standar (misal z ↦ z^k pada S^1) dalam kelas homotopinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menempelkan 2-sel ke S^1 memakai peta penempelan nol-homotopik (derajat 0) menghasilkan ruang yang homotopi ekuivalen dengan S^1 ∨ S^2. Latihan: apa hasil homotopi bila 2-sel ditempelkan dengan peta berderajat 1? (Ruang kontraktif D^2 ≃ *).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti rinci lemma homotopi tempel dirujuk ke Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fleksibilitas desain sel CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 Prop. 0.18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira φ_0 ≃ φ_1 menjamin homeomorfisma penuh (hanya menjamin ekuivalensi homotopi).</p>
  </details>
  <details>
  <summary><h3>E. Merancang ruang CW dengan karakteristik Euler target</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi balik: diberikan bilangan bulat χ ∈ Z, bangun kompleks CW berhingga dengan nilai tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan bouquet lingkaran dan bola untuk mewujudkan sembarang bilangan bulat sebagai χ(X).</p>
  <h4>Poin bahasan</h4>
  <p>Untuk k ≤ 0, bangun bouquet ⋁_{i=1}^{1-k} S^1 yang memiliki χ = 1 − (1 − k) = k. Untuk k ≥ 1, bangun gabungan lepas k buah titik (atau CP^{k-1} yang terhubung dan memiliki χ = k).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ k ∈ Z, ∃ ruang CW berhingga terhubung X dengan χ(X) = k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ruang terhubung: tambahkan 1-sel untuk menurunkan χ sebesar 1, dan tambahkan 2-sel (peta konstan ke 0-sel) untuk menaikkan χ sebesar 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^2 ∨ S^2 memiliki (c_0, c_1, c_2) = (1, 0, 2) sehingga χ = 3; torus ganda Σ_2 memiliki χ = −2. Latihan: bangun satu ruang CW terhubung 2-dimensi dengan χ = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut ruang hasil harus berupa manifold.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju tabel rujukan Bab 11. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira χ suatu ruang CW terhubung harus selalu ≤ 2 (itu hanya batas permukaan tertutup).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel ruang dan susunan selnya</h2></summary>
<p><strong>Catatan:</strong> Menyusun tabel referensi cepat bagi 12+ ruang topologi baku lengkap dengan (c_0, c_1, ...), χ, dan status manifold.</p>
  <details>
  <summary><h3>A. Kolom standar tabel CW: dimensi, tuple sel, χ, dan kompak</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan format baku tabel audit struktur sel agar seragam dan mudah dipindai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan lima kolom wajib: Nama Ruang, Dimensi, Tuple (c_0, c_1, ...), χ(X), dan Kompak / Manifold.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan struktur CW minimal untuk setiap ruang standar sambil mencatat alternatif bila penting.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tuple sel = (c_0, c_1, ..., c_d); χ = ∑ (−1)^k c_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi jumlah berganti-ganti tuple sel cocok dengan nilai χ yang sudah diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris untuk S^1 adalah Dim=1, (1, 1), χ=0, Kompak=Ya, Manifold=Ya. Latihan: lengkapi baris kosong bagi ruang titik tunggal {p}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kolom grup homologi penuh (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3, 7, dan 8 dalam satu tabel. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jumlah sel minimal dengan jumlah simpleks triangulasi dalam satu kolom tanpa label.</p>
  </details>
  <details>
  <summary><h3>B. Baris ruang dimensi 0–2: D^n, S^1, S^2, T^2, K, RP^2, dan Σ_g</h3></summary>
  <p><strong>Catatan:</strong> Mengisi nilai struktur CW minimal untuk seluruh ruang berdimensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi tuple sel dan χ bagi tujuh ruang dasar.</p>
  <h4>Poin bahasan</h4>
  <p>D^2: (1, 1, 1) atau (1, 0, 0)? Perhatikan: D^2 sebagai CW memiliki batas S^1 sehingga minimal (1, 1, 1), χ = 1. S^1: (1, 1), χ=0. S^2: (1, 0, 1), χ=2. T^2: (1, 2, 1), χ=0. K: (1, 2, 1), χ=0. RP^2: (1, 1, 1), χ=1. Σ_g: (1, 2g, 1), χ=2−2g.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi penting: semua permukaan tertutup minimal memiliki c_0 = 1 dan c_2 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas dan nilai: untuk T^2 dan K tuple sama (1, 2, 1), perbedaannya hanya pada kata penempelan 2-sel (aba^{-1}b^{-1} vs aba^{-1}b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: botol Klein dan torus berbagi tuple sel identik (1, 2, 1) dan χ = 0. Latihan: tambahkan baris bagi permukaan non-orientabel N_3 = RP^2 # RP^2 # RP^2 (tuple (1, 3, 1), χ = −1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan permukaan dengan batas lebih dari 1 komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat bagi latihan Bab 13–14. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tuple D^2 sebagai (1, 0, 1) (itu adalah bola S^2, bukan cakram D^2).</p>
  </details>
  <details>
  <summary><h3>C. Baris ruang dimensi tinggi: S^n, RP^n, CP^n, dan S^m × S^n</h3></summary>
  <p><strong>Catatan:</strong> Mengisi nilai struktur CW minimal untuk keluarga ruang berdimensi n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat pola sederhana sel dimensi tinggi dalam satu tampilan.</p>
  <h4>Poin bahasan</h4>
  <p>S^n: c_0=1, c_n=1, χ=1+(−1)^n. RP^n: c_k=1 untuk 0 ≤ k ≤ n, χ=(1+(−1)^n)/2. CP^n: c_{2k}=1 untuk 0 ≤ k ≤ n, χ=n+1. S^m × S^n (m, n ≥ 1, m ≠ n): 1 sel tiap dimensi 0, m, n, m+n; χ=(1+(−1)^m)(1+(−1)^n).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sel total: S^n (2), RP^n (n+1), CP^n (n+1), S^m × S^n (4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus produk Bab 4.D untuk memperoleh tuple sel S^m × S^n dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^1 × S^3 memiliki 4 sel pada dimensi 0, 1, 3, 4 sehingga χ = 1 − 1 + 0 − 1 + 1 = 0. Latihan: tentukan jumlah sel dan χ untuk S^2 × S^4 (4 sel; dimensi 0, 2, 4, 6; χ = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan ruang projektif kuaternionik HP^n kecuali catatan ringkas (sel dimensi 0, 4, ..., 4n).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3.D dan 7.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa S^2 × S^2 memiliki 2 buah 2-sel (dimensi 0: 1, dimensi 2: 2, dimensi 4: 1).</p>
  </details>
  <details>
  <summary><h3>D. Baris ruang non-kompak &amp; tak hingga: R, ⋁_n S^1, S^∞, RP^∞, CP^∞</h3></summary>
  <p><strong>Catatan:</strong> Merekam struktur sel dan sifat topologi lima kompleks CW tak berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keterbilangan, kekompakan lokal, dan metrisabilitas kelima ruang.</p>
  <h4>Poin bahasan</h4>
  <p>R: ℵ_0 sel, dim 1, lokal kompak &amp; metrisabel. ⋁_{n=1}^∞ S^1: ℵ_0 sel, dim 1, bukan lokal kompak. S^∞: 2 sel tiap dimensi, dim ∞. RP^∞: 1 sel tiap dimensi, dim ∞. CP^∞: 1 sel tiap dimensi genap, dim ∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh kelima ruang bersifat Hausdorff, normal, parakompak, namun tidak kompak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sifat lokal berhingga untuk menentukan apakah ruang bersifat lokal kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak satu pun dari S^∞, RP^∞, CP^∞ yang bersifat first-countable atau metrisabel. Latihan: sebutkan satu-satunya ruang dalam daftar ini yang merupakan manifold topologis (hanya R).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat ruang Eilenberg–MacLane K(G, n).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 3.E, 5.E, dan 8.C. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut RP^∞ sebagai manifold topologis berdimensi tak hingga (gagal first-countable).</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validasi konstruksi kompleks CW</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 5 pemeriksaan cepat untuk memastikan sebuah skema sel benar-benar membentuk ruang CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan penempelan sebelum menghitung χ atau homologi.</p>
  <h4>Poin bahasan</h4>
  <p>(1) X^0 diskret; (2) tiap n-sel hanya ditempelkan lewat peta kontinu φ: S^{n-1} → X^{n-1}; (3) sel terbuka saling lepas dan menutup X; (4) kondisi closure-finite (C); (5) topologi lemah (W) bila tak berhingga sel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 5 langkah verifikasi CW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan pula pada kasus khusus: apakah ruang hasil berhingga sel (otomatis kompak) dan apakah setiap titik memiliki lingkungan R^d (manifold)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji skema 1 titik + 2 rusuk untuk S^1 ∨ S^1 memenuhi seluruh 5 langkah dengan mudah. Latihan: terapkan checklist ini pada konstruksi silinder dari 2 simpul, 3 rusuk, dan 1 persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti formal dalam kasus ruang patologis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju katalog miskonsepsi Bab 12. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah (2) dengan menempelkan 2-sel melintasi bagian interior 2-sel lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum ruang CW</h2></summary>
<p><strong>Catatan:</strong> Membongkar lima kesalahan konsep paling sering terjadi saat membangun dan menganalisis kompleks CW.</p>
  <details>
  <summary><h3>A. Mengira penutup setiap sel e^n selalu homeomorfik dengan D^n</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah paham antara peta karakteristik Φ dan penyematan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan contoh eksplisit sel yang penutupnya bukan cakram tertutup D^n.</p>
  <h4>Poin bahasan</h4>
  <p>Pada struktur minimal S^1 = e^0 ∪ e^1, sel terbuka e^1 homeomorfik dengan (0, 1), tetapi penutupnya cl(e^1) adalah seluruh lingkaran S^1, bukan [0, 1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Φ: D^n → cl(e^n) selalu kontinu surjektif, tetapi TIDAK harus injektif di batas S^{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat bahwa Φ berupa homeomorfisma hanya berlaku pada kompleks CW reguler (regular CW complex).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bola S^2 = e^0 ∪ e^2, seluruh batas S^1 diciutkan ke satu titik e^0 sehingga cl(e^2) = S^2 ≇ D^2. Latihan: sebutkan satu struktur CW bagi S^1 yang bersifat reguler (2 buah 0-sel dan 2 buah 1-sel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat CW reguler secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 1.D. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis cl(e^n) ≅ D^n tanpa syarat injektivitas peta penempelan φ.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan huruf 'C' pada CW dengan 'Compact'</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan arti istilah historis Whitehead: Closure-finite Weak topology.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh ruang CW yang tidak kompak untuk mematahkan anggapan tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Huruf C berarti closure-finite (penutup tiap sel hanya memotong berhingga sel terbuka); banyak ruang CW terkenal seperti R, ⋁_{n=1}^∞ S^1, dan S^∞ sama sekali tidak kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C = Closure-finite; W = Weak topology.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bedakan tiga istilah berbeda: berhingga sel (kompak), lokal berhingga (lokal kompak), dan penutup-berhingga (closure-finite).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang diskret tak terhitung X^0 adalah kompleks CW yang memenuhi (C) secara trivial namun gagal kompak. Latihan: jelaskan mengapa setiap kompleks CW berhingga otomatis closure-finite.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sejarah penamaan Whitehead lebih jauh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas Bab 2.E dan 5.D. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak status CW bagi garis R dengan alasan 'R tidak kompak'.</p>
  </details>
  <details>
  <summary><h3>C. Mencoba menghitung χ pada ruang CW berjumlah sel tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rumus ∑ (−1)^n c_n tidak terdefinisi tanpa syarat keberhinggaan sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bentuk deret tak tentu yang muncul bila dipaksakan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada S^∞, c_n = 2 untuk semua n ≥ 0 sehingga ∑ (−1)^n c_n = 2 − 2 + 2 − 2 + ... (divergen). Pada RP^∞, 1 − 1 + 1 − 1 + ... (divergen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Euler seluler ∑ (−1)^n c_n hanya sah bila ∑ c_n &lt; ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kompleks CW berhingga sebelum menerapkan rumus Bab 7.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk CP^∞, c_{2k} = 1 sehingga deret menjadi 1 + 1 + 1 + ... = +∞. Latihan: periksa apakah χ(R) terdefinisi melalui garis Z ∪ ⋃ (n, n+1) (deret tak hingga tak konvergen; secara homotopi R ≃ * sehingga χ homotopi = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Euler karakteristik homotopi atau L^2 Euler characteristic.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi batas tegas bagi rumus Bab 7.A. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan deret berganti-ganti divergen secara sembarangan untuk RP^∞ atau S^∞.</p>
  </details>
  <details>
  <summary><h3>D. Mengira urutan penempelan antar sel berdimensi sama memengaruhi hasil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa seluruh n-sel dapat ditempelkan sekaligus dalam satu operasi ruang tempel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan bahwa peta φ_α hanya mengarah ke X^{n-1}, bukan ke sel berdimensi n lain.</p>
  <h4>Poin bahasan</h4>
  <p>Karena daerah kodomain φ_α adalah X^{n-1}, menempelkan e^n_1 dulu lalu e^n_2 menghasilkan ruang yang homeomorfik dengan menempelkan e^n_2 dulu lalu e^n_1 atau serentak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X^{n-1} ∪_{φ_1} D^n_1 ∪_{φ_2} D^n_2 ≅ X^{n-1} ∪_{φ_1 ⊔ φ_2} (D^n_1 ⊔ D^n_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berbeda dengan urutan antar-dimensi: 2-sel tidak bisa ditempelkan sebelum 1-sel yang menjadi batasnya ada di X^1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua rusuk a dan b pada T^2 dapat ditempelkan pada {v} dalam urutan mana pun dan hasilnya tetap S^1 ∨ S^1. Latihan: berikan contoh kenapa urutan dimensi penting (misal 2-sel RP^2 membutuhkan 1-sel S^1 terlebih dulu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan pembangunan dalam teori Morse.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 2.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan penempelan dua 2-sel berurutan sambil membiarkan batas 2-sel kedua masuk ke interior 2-sel pertama.</p>
  </details>
  <details>
  <summary><h3>E. Mengira setiap ruang CW yang kompak adalah manifold</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan beberapa contoh kompleks CW berhingga yang gagal menjadi manifold di satu titik atau sepanjang satu garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji syarat lokal Euclid pada bouquet lingkaran dan kerucut.</p>
  <h4>Poin bahasan</h4>
  <p>S^1 ∨ S^1 memiliki tepat 3 sel (kompak) namun di titik temu v setiap lingkungan terhubung terpecah menjadi 4 cabang bila v dibuang (R memiliki 2 cabang). Demikian pula dua bola yang bertemu di satu titik S^2 ∨ S^2 bukan manifold.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompak CW ⊄ Manifold.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji penghapusan satu titik lokal (local homology / cut-point pada bola kecil) untuk menyangkal sifat lokal Euclid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dunce hat adalah CW berhingga kompak tetapi gagal menjadi manifold 2-dimensi sepanjang rusuk a karena 3 lembaran bertemu di satu rusuk. Latihan: periksa mengapa S^2 ∨ S^1 bukan manifold di titik temu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori manifold topologis dimensi 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum masuk ke latihan Bab 13–14. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap karena ruang CW tersusun dari cakram lokal D^n, maka setiap titik otomatis memiliki lingkungan D^n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan menyusun sel</h2></summary>
<p><strong>Catatan:</strong> Serangkaian latihan terstruktur untuk merancang dekomposisi CW dan memverifikasi peta penempelannya.</p>
  <details>
  <summary><h3>A. Merancang struktur CW minimal bagi ruang hasil irisan dan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemilihan 0-sel, 1-sel, dan 2-sel paling sedikit untuk gambar 1D dan 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun struktur CW minimal untuk tiga bangun: angka '8', huruf 'θ' (theta), dan cakram berlubang (anulus).</p>
  <h4>Poin bahasan</h4>
  <p>Angka '8': (1, 2). Huruf 'θ': (2, 3). Anulus S^1 × [0, 1]: (2, 3, 1) memakai dua simpul (satu di batas dalam, satu di batas luar), tiga rusuk (dua lingkaran batas dan satu garis potong), serta satu 2-sel persegi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa partisi e^n_α dan peta batas φ_α pada tiap kasus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Potong bangun sepanjang kurva sederhana sampai terbuka menjadi cakram datar (2-sel) dan catat rusuk yang terpotong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: anulus dengan 1 simpul? Dapat dilakukan bila dua lingkaran disambung 1 garis? Itu butuh minimal 2 simpul agar terhindar dari loop yang menyatu. Latihan: rancang struktur CW minimal untuk silinder dengan 1 buah 2-sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meminta verifikasi aksioma CW tak berhingga pada tingkat ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1–3 secara langsung. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 1 simpul untuk batas dalam dan batas luar yang tidak bersinggungan pada anulus.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun struktur CW untuk ruang hasil perekatkan tepi poligon</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembacaan diagram identifikasi segitiga, persegi, dan heksagon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tuple sel dan kata penempelan dari tiga poligon berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Uji: (1) persegi dengan sisi kiri-kanan sama arah dan atas-bawah sama arah (T^2), (2) persegi dengan dua sisi atas-bawah disatukan berlawanan arah saja (pita Möbius), (3) heksagon dengan sisi berseberangan disamakan searah (T^2 lagi!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lacak identifikasi sudut secara teliti untuk menemukan c_0 (banyaknya kelas ekuivalensi simpul).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari satu sudut, ikuti semua identifikasi rusuk yang menempel padanya untuk menentukan sudut mana saja yang menjadi satu titik di hasil kuotien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada heksagon dengan pasangan sisi berseberangan searah (kata batas abca^{-1}b^{-1}c^{-1}), lacak 6 sudut: terbagi menjadi 2 kelas simpul sehingga (c_0, c_1, c_2) = (2, 3, 1), χ = 2 − 3 + 1 = 0 (torus!). Latihan: lacak kelas simpul persegi RP^2 (kata abab).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi permukaan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 3.B dan 10.A. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh 4 sudut persegi selalu menjadi tepat 1 simpul (gagal pada RP^2 yang memiliki 2 kelas sudut untuk kata abab!).</p>
  </details>
  <details>
  <summary><h3>C. Membangun struktur CW bagi S^1 × S^2 dan S^2 ∨ S^2</h3></summary>
  <p><strong>Catatan:</strong> Melatih perbedaan antara produk Kartesius dan jumlah baji (wedge sum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan daftar sel, dimensi, dan peta penempelan kedua ruang.</p>
  <h4>Poin bahasan</h4>
  <p>S^1 × S^2: pakai produk Bab 4.D menghasilkan 1 buah 0-sel, 1 buah 1-sel, 1 buah 2-sel, 1 buah 3-sel. S^2 ∨ S^2: 1 buah 0-sel, dua buah 2-sel dengan peta penempelan konstan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 × S^2: (1, 1, 1, 1), χ = 0; S^2 ∨ S^2: (1, 0, 2), χ = 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada S^1 × S^2, sel 3-dimensi ditempelkan pada S^1 ∨ S^2 melalui peta batas S^2 → S^1 ∨ S^2 yang mewakili relasi komutator (sel torus 3D).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: dimensi maksimum S^1 × S^2 adalah 3, sedangkan S^2 ∨ S^2 hanya 2. Latihan: tuliskan tuple sel minimal dari T^3 = S^1 × S^1 × S^1 (1, 3, 3, 1; χ = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung grup fundamental S^1 × S^2.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4.D secara eksplisit. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dimensi pada wedge sum (menulis dim(S^2 ∨ S^2) = 4, salah!).</p>
  </details>
  <details>
  <summary><h3>D. Menyusun struktur CW bagi ruang kuotien X / A</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan Bab 4.C untuk mendapatkan struktur sel ruang hasil penciutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tuple sel hasil dari menciutkan subkompleks pada T^2, S^2, dan RP^2.</p>
  <h4>Poin bahasan</h4>
  <p>Uji: (1) T^2 / S^1_a (buang 1-sel a, gabung ke 0-sel); (2) RP^2 / RP^1; (3) S^2 / S^0 (dua kutub disatukan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tuple(X / A) menghapus semua sel di A dan menyisakan satu 0-sel [A].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap kasus, tandai sel mana yang berada di A lalu ganti seluruhnya dengan tepat satu 0-sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: RP^2 / RP^1 membuang 0-sel dan 1-sel lalu menyisakan 1 buah 0-sel baru + 1 buah 2-sel, hasilnya S^2! Latihan: identifikasi hasil T^2 / (S^1_a ∨ S^1_b) (keduanya dihapus → S^2!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat cofiber penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4.C dengan hasil geometris nyata. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menciutkan himpunan terbuka alih-alih subkompleks tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Latihan verifikasi aksioma CW pada ruang contoh buatan</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan menentukan apakah suatu skema sel sah atau cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit tiga usulan skema sel terhadap checklist Bab 11.E.</p>
  <h4>Poin bahasan</h4>
  <p>Uji: (1) X = R dengan 0-sel {0} ∪ {1/n : n ≥ 1} dan sel lainnya; (2) X = R^2 dengan 0-sel Z^2, 1-sel kisi, 2-sel kotak satuan; (3) S^2 dengan 1 buah 0-sel dan 1 buah 2-sel yang menempel melalui peta z ↦ z^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa diskretitas X^0, closure-finiteness (C), dan weak topology (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada usulan (1), titik 0 bukan titik terisolasi di X^0 sehingga X^0 gagal diskret! Pada usulan (3), hasil penempelan adalah RP^2 bukan S^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: hanya usulan (2) (kisi Z^2 di R^2) yang merupakan struktur CW sah untuk ruang yang diklaim. Latihan: perbaiki usulan (1) agar menjadi struktur CW yang sah bagi [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleks CW non-Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan verifikasi rigor. Sumber: Hatcher, A. (2002), Algebraic Topology, Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan syarat bahwa X^0 wajib diskret.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Euler CW</h2></summary>
<p><strong>Catatan:</strong> Kumpulan soal hitungan karakteristik Euler memakai tuple sel, produk, gabungan, dan subdivisi.</p>
  <details>
  <summary><h3>A. Menghitung χ dari tuple sel dan memeriksa konsistensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan tanda (−1)^n pada kompleks berdimensi 2, 3, dan 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung χ untuk empat kompleks CW yang diberikan lewat tuple selnya.</p>
  <h4>Poin bahasan</h4>
  <p>Uji: (1) (4, 6, 4) → 2 (tetrahedron); (2) (8, 12, 6, 1) → 1 (kubus padat 3D); (3) (1, 0, 1, 0, 1) → 3 (CP^2); (4) (1, 1, 1, 1) → 0 (RP^3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ = ∑_{k=0}^d (−1)^k c_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan tanda +, −, +, − di atas tiap komponen tuple sebelum menjumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada kubus padat 3D (8, 12, 6, 1), χ = 8 − 12 + 6 − 1 = 1 (sesuai fakta D^3 kontraktif!). Latihan: hitung χ untuk batas hiperkubus 4D S^3 yang memiliki tuple (16, 32, 24, 8) (hasil: 16 − 32 + 24 − 8 = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meminta bukti homologi seluler.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7.A–7.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan sel berdimensi ganjil c_3 pada perhitungan 3-kompleks.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung χ memakai sifat produk dan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Melatih dekomposisi cepat ruang besar ke dalam faktor-faktor sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan χ(Σ_2 × RP^2), χ(S^2 ∨ T^2), dan χ(T^2 # T^2).</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan χ(X × Y) = χ(X)χ(Y), χ(X ∨ Y) = χ(X) + χ(Y) − 1, dan rumus jumlah terhubung permukaan χ(M_1 # M_2) = χ(M_1) + χ(M_2) − 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(M_1 # M_2) = χ(M_1) + χ(M_2) − 2 (dua 2-sel dibuang, batas S^1 disatukan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan dulu apakah operasi berupa produk, wedge sum, atau connected sum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: χ(Σ_2 × RP^2) = (−2)·1 = −2; χ(S^2 ∨ T^2) = 2 + 0 − 1 = 1; χ(T^2 # T^2) = 0 + 0 − 2 = −2. Latihan: hitung χ(RP^2 # T^2) (1 + 0 − 2 = −1 = χ(N_3)!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas connected sum dimensi n ≥ 3 secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 7.D ke connected sum permukaan. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan 1 alih-alih 2 pada rumus connected sum dua permukaan.</p>
  </details>
  <details>
  <summary><h3>C. Mengidentifikasi permukaan tertutup dari nilai χ dan orientabilitas</h3></summary>
  <p><strong>Catatan:</strong> Melatih klasifikasi balik: diberikan data (c_0, c_1, c_2) dan sifat orientabilitas, tentukan nama permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan identifikasi 3 permukaan tertutup yang disajikan lewat jumlah sel.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus 1: orientabel, (6, 12, 6) → χ = 0 → torus T^2. Kasus 2: non-orientabel, (5, 10, 5) → χ = 0 → botol Klein K. Kasus 3: orientabel, (10, 30, 16) → χ = −4 → Σ_3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientabel: g = (2 − χ)/2; Non-orientabel: k = 2 − χ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung χ terlebih dulu, pastikan paritas sesuai (orientabel wajib genap), lalu pecahkan persamaan untuk g atau k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: tidak ada permukaan tertutup orientabel dengan χ = −1 karena (2 − (−1))/2 = 3/2 bukan bilangan bulat! Latihan: identifikasi permukaan non-orientabel dengan tuple (4, 9, 4) (χ = −1 → N_3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kelengkapan klasifikasi permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7.C secara analitis. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira χ = 0 sudah cukup untuk menyimpulkan ruang adalah torus tanpa memeriksa orientabilitas.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung χ ruang hasil kuotien X / A</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan rumus χ(X / A) = χ(X) − χ(A) + 1 pada pasangan subkompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan χ dari tiga kuotien CW tanpa menggambar ulang seluruh sel.</p>
  <h4>Poin bahasan</h4>
  <p>Uji: (1) S^2 / {p, q} (A = S^0, χ = 2); (2) T^2 / S^1_a (χ(S^1) = 0); (3) Σ_2 / S^1_non-separating.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(X / A) = χ(X) − χ(A) + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan A ≠ ∅ dan A merupakan subkompleks tertutup sebelum memakai rumus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: χ(S^2 / {p, q}) = 2 − 2 + 1 = 1 (ruang homotopi ekuivalen dengan S^2 ∨ S^1 yang χ = 2 + 0 − 1 = 1!). Latihan: hitung χ(RP^3 / RP^1) (0 − 0 + 1 = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung χ untuk kuotien oleh aksi grup dengan titik tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 7.D dan Bab 13.D. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus χ(X / A) saat A = ∅ (hasilnya X sendiri, bukan tambah 1).</p>
  </details>
  <details>
  <summary><h3>E. Latihan memantau Δχ pada modifikasi sel (penambahan &amp; penciutan)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan nilai χ secara bertahap ketika sel baru ditempelkan satu demi satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melacak deret χ(X^0), χ(X^1), ..., χ(X^d) saat merakit ruang CW.</p>
  <h4>Poin bahasan</h4>
  <p>Menempelkan 1 buah n-sel baru selalu mengubah χ sebesar tepat (−1)^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(X ∪_φ D^n) = χ(X) + (−1)^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap langkah pembangunan induktif, cukup tambahkan +1 untuk sel genap dan −1 untuk sel ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: membangun RP^4 sel demi sel memberi deret χ: 1 → 0 → 1 → 0 → 1. Latihan: tuliskan deret χ saat membangun CP^4 sel demi sel (1 → 2 → 3 → 4 → 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derajat seluler.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita Bab 15. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat peta penempelan φ (misal berderajat 2 vs berderajat 5) memengaruhi nilai Δχ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita membangun bentuk dari tambalan</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan masalah praktis desain permukaan, arsitektur mesh, dan penambalan topologi ke dalam bahasa CW.</p>
  <details>
  <summary><h3>A. Merancang tambalan panel pada bola geodesik dan sepak bola</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pola segilima dan segienam pada permukaan bola dengan rumus Euler c_0 − c_1 + c_2 = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa pola bola sepak standar selalu memuat tepat 12 panel segilima.</p>
  <h4>Poin bahasan</h4>
  <p>Misalkan terdapat p segilima dan h segienam, dengan setiap simpul berderajat 3; maka 2c_1 = 5p + 6h dan 3c_0 = 2c_1 = 5p + 6h. Substitusikan ke c_0 − c_1 + c_2 = 2 dengan c_2 = p + h untuk memperoleh p = 12.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>c_0 = (5p + 6h)/3, c_1 = (5p + 6h)/2, c_2 = p + h ⇒ p/6 = 2 ⇒ p = 12.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang koefisien h: (6/3 − 6/2 + 1)h = (2 − 3 + 1)h = 0, sehingga jumlah segienam h tidak terbatas oleh rumus Euler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola sepak klasik (icosahedron terpancung) memiliki p = 12 segilima dan h = 20 segienam (c_2 = 32 muka, c_1 = 90 rusuk, c_0 = 60 simpul; 60 − 90 + 32 = 2). Latihan: uji molekul fullerene C_60 dan C_70 (keduanya tetap memiliki 12 segilima!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri kelengkungan Gauss–Bonnet.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan rumus Bab 7.A pada persoalan nyata. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi jumlah sisi total dengan 2 saat menghitung rusuk c_1.</p>
  </details>
  <details>
  <summary><h3>B. Menambal lubang pada permukaan mesh 3D</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan proses penutupan lubang melingkar pada permukaan sebagai penempelan 2-sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan perubahan karakteristik Euler ketika k lubang pada permukaan ditutup cakram.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap lubang memiliki batas S^1; menambal 1 lubang sama dengan menempelkan satu 2-sel sepanjang S^1, yang menaikkan χ sebesar +1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan Σ_{g, b} (genus g, b lubang): χ(Σ_{g, b}) = 2 − 2g − b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memulihkan permukaan tertutup dari hasil pindai 3D berlubang, hitung Δχ = +b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder adalah S^2 dengan 2 lubang (g=0, b=2) sehingga χ = 2 − 0 − 2 = 0; menambal kedua ujungnya memberi S^2 (χ = 2). Latihan: berapa nilai χ torus dengan 3 lubang melingkar (g=1, b=3 → χ = −3)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma triangulasi lubang grafika komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 14.E ke pemodelan 3D. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambal lubang tidak mengubah c_2.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur kabel dan papan sirkuit dengan sifat graf planar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan batas Euler untuk menentukan apakah jaringan sirkuit dapat dicetak tanpa persilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan ketidaksamaan e ≤ 3v − 6 bagi graf sederhana terhubung planar.</p>
  <h4>Poin bahasan</h4>
  <p>Graf tertanam di S^2 tanpa persilangan membentuk struktur CW dengan tiap muka berbatas ≥ 3 rusuk sehingga 3c_2 ≤ 2c_1; gabungkan dengan c_0 − c_1 + c_2 = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf planar sederhana (v ≥ 3): e ≤ 3v − 6; graf bipartit planar: e ≤ 2v − 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah sambungan kabel e dengan batas 3v − 6 sebelum mencoba menggambar tata letak planar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf lengkap K_5 memiliki v = 5, e = 10 &gt; 3(5) − 6 = 9 sehingga mustahil dicetak tanpa persilangan di bidang datar (namun bisa di torus!). Latihan: buktikan K_{3,3} (bipartit, v=6, e=9) tidak planar memakai 2v − 4 = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema Kuratowski penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7.A pada topologi jaringan. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan e ≤ 3v − 6 pada graf yang memiliki loop atau rusuk ganda.</p>
  </details>
  <details>
  <summary><h3>D. Menyatukan peta petak dunia gim menjadi permukaan tanpa batas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk global peta permainan video dengan mekanisme tembus sisi (wrap-around).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ruang hasil penyambungan tepi peta persegi panjang pada berbagai aturan gim.</p>
  <h4>Poin bahasan</h4>
  <p>Tembus kiri-kanan dan atas-bawah searah menghasilkan torus T^2 (1, 2, 1; χ=0). Tembus kiri-kanan terbalik dan atas-bawah searah menghasilkan botol Klein K. Tembus kiri-kanan saja menghasilkan silinder.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan wrap-around gim = peta penempelan 2-sel persegi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai panah arah di keempat sisi peta gim lalu bandingkan dengan diagram identifikasi Bab 3.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta permainan klasik seperti Asteroids atau Pac-Man dua sumbu hidup pada torus T^2. Latihan: bila seorang pemain keluar tepi atas lalu muncul di tepi bawah dengan posisi x terbalik (x ↦ 1 − x), sedangkan tepi kiri-kanan tembus normal, ruang apakah yang terbentuk? (Botol Klein).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri metrik datar pada torus.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3.B dan 10.A dengan dunia interaktif. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua tepi yang direkatkan terbalik akan menghasilkan pita Möbius tertutup (hasilnya botol Klein atau RP^2).</p>
  </details>
  <details>
  <summary><h3>E. Merancang kerangka bangunan modular kubah dan rangka batang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung simpul, batang, dan panel pada kubah polihedral tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek konsistensi jumlah komponen sambungan sebelum perakitan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kubah setengah bola yang tertutup lantai dasar datar, struktur membentuk bola topologis S^2 sehingga V − E + F = 2; jika lantai tidak dihitung sebagai panel, maka V − E + F_kubah = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kubah terbuka (tanpa lantai) ≅ D^2 ⇒ V − E + F = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu perjelas apakah panel dasar (alas) dimasukkan dalam hitungan c_2 atau tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kubah piramida beralas segiempat memiliki V = 5, E = 8, F_kubah = 4 → 5 − 8 + 4 = 1 (jika alas dihitung, F = 5 → 5 − 8 + 5 = 2). Latihan: hitung jumlah rusuk rangka kubah segitiga tertutup dengan 12 simpul (V=12 → E = 3V − 6 = 30, F = 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis gaya struktural mekanika.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 menuju optimasi jumlah sel Bab 16. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus 2 untuk kubah terbuka tanpa menyertakan muka alas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir jumlah sel minimum</h2></summary>
<p><strong>Catatan:</strong> Menganalisis batas bawah teoretis banyaknya n-sel yang diperlukan untuk membangun sebuah kompleks CW.</p>
  <details>
  <summary><h3>A. Batas bawah sel dari banyaknya komponen terhubung (c_0 ≥ |π_0|)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tiap komponen terhubung pada kompleks CW wajib memuat minimal satu 0-sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan c_0 ≥ |komponen(X)|.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap n-sel untuk n ≥ 1 memiliki batas S^{n-1} tak kosong yang menempel ke X^{n-1}; oleh sebab itu, sel berdimensi ≥ 1 tidak dapat menciptakan komponen terhubung baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>c_0(X) ≥ |π_0(X)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ruang CW terhubung, jumlah 0-sel minimum selalu tepat c_0 = 1 (dapat dicapai lewat Bab 10.C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gabungan lepas S^1 ⊔ S^2 memiliki 2 komponen sehingga c_0 minimum = 2. Latihan: berapa 0-sel minimum untuk ruang diskret beranggotakan 5 titik? (5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jumlah komponen jalur non-CW.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Buku 11 Bab 7 dengan struktur CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 1 buah 0-sel cukup untuk membangun dua lingkaran yang saling lepas.</p>
  </details>
  <details>
  <summary><h3>B. Batas bawah sel total dari jumlah peringkat homologi (Morse inequalities)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan prinsip penting bahwa banyaknya n-sel c_n tidak boleh lebih kecil dari bilangan Betti b_n(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan ketidaksamaan Morse lemah untuk menaksir c_n minimum tanpa konstruksi langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Pada homologi seluler (yang diantisipasi dari Buku 33), b_n = rank(H_n(X)) ≤ c_n; demikian pula total sel ≥ ∑ b_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>c_n(X) ≥ b_n(X) untuk semua n ≥ 0; ∑ c_n ≥ ∑ b_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menaksir apakah sebuah struktur CW sudah minimal, bandingkan tuple selnya dengan bilangan Betti ruang tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus T^2 memiliki bilangan Betti (b_0, b_1, b_2) = (1, 2, 1), sehingga struktur CW (1, 2, 1) terbukti minimal secara mutlak! Latihan: gunakan bilangan Betti S^n (1 di 0 dan n) untuk membuktikan struktur 2 sel adalah minimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh ketidaksamaan Morse berada di luar lingkup buku ini (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Memberi jembatan motivasi kuat menuju homologi seluler Bab 17. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira c_n = b_n selalu tercapai (gagal bila ada torsi seperti pada RP^2 yang memiliki b_1 = 0 tetapi wajib punya c_1 ≥ 1!).</p>
  </details>
  <details>
  <summary><h3>C. Batas bawah 1-sel dari banyaknya generator grup fundamental</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jumlah rusuk pada struktur CW dengan c_0 = 1 paling sedikit sama dengan jumlah generator minimum π_1(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan presentasi π_1(X) untuk menaksir c_1 minimum pada ruang bertorsi seperti RP^2.</p>
  <h4>Poin bahasan</h4>
  <p>Karena setiap 1-sel menambah 1 generator bagi π_1(X^1) dan menempelkan 2-sel hanya menambah relasi, maka c_1 ≥ jumlah generator minimum π_1(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk c_0 = 1: c_1(X) ≥ rank_gen(π_1(X)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kasus RP^2, π_1(RP^2) = Z/2Z butuh minimal 1 generator sehingga c_1 ≥ 1 meskipun b_1 = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RP^2 memiliki tuple minimal (1, 1, 1): c_0=1 (terhubung), c_1=1 (generator Z/2Z), c_2=1 (relasi 2a=0). Latihan: taksir c_1 minimum bagi torus ganda Σ_2 (π_1 butuh 4 generator → c_1 ≥ 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung presentasi grup fundamental kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 24 langsung ke optimasi CW. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira b_1 = 0 berarti tidak dibutuhkan 1-sel sama sekali (gagal pada RP^2 dan ruang lensa!).</p>
  </details>
  <details>
  <summary><h3>D. Batas bawah dari karakteristik Euler χ(X)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan taksiran cepat pada c_0 + c_2 ≥ χ untuk kompleks 2-dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan persamaan c_0 − c_1 + c_2 = χ untuk membatasi jumlah sel berdimensi genap atau ganjil.</p>
  <h4>Poin bahasan</h4>
  <p>Karena seluruh c_k ≥ 0, jumlah sel berdimensi genap memenuhi ∑ c_{2k} ≥ χ, dan jumlah sel berdimensi ganjil memenuhi ∑ c_{2k+1} ≥ −χ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∑ c_{2k} ≥ max(0, χ); ∑ c_{2k+1} ≥ max(0, −χ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran ini cepat tetapi kasar bila χ dekat dengan 0 (misal torus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk CP^5 (χ = 6), pasti dibutuhkan minimal 6 buah sel berdimensi genap; karena struktur standar CP^5 tepat memiliki 6 sel (0, 2, 4, 6, 8, 10), struktur tersebut terbukti minimal! Latihan: gunakan batas ini untuk menyimpulkan Σ_5 (χ = −8) membutuhkan minimal 8 buah 1-sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koefisien bidang Z/p.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7.A dengan optimasi sel. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa batas ini hanya menjamin jumlah total sel genap/ganjil, bukan distribusi per dimensi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan sel minimum CW vs sel minimum triangulasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum celah efisiensi eksponensial maupun linier antara CW dan kompleks simplicial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan ringkas jumlah sel minimum pada lima ruang utama.</p>
  <h4>Poin bahasan</h4>
  <p>S^1: 2 vs 6. S^2: 2 vs 14. T^2: 4 vs 42. RP^2: 3 vs 31. CP^2: 3 vs jauh lebih besar (triangulasi minimum CP^2 oleh Kühnel–Banchoff memakai 9 simpul dan total 255 simpleks (9 simpul, 36 rusuk, 84 segitiga, 90 tetrahedra, dan 36 4-simpleks)!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CW selalu memenuhi sel_min(CW) ≤ sel_min(Simplicial).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas bawah 16.A–16.D untuk membuktikan keoptimalan struktur CW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dimensi tinggi CP^n, struktur CW tetap hanya memakai n + 1 sel. Latihan: periksa apakah RP^3 minimal memakai 4 sel CW (1, 1, 1, 1) (ya, tiap dimensi menyumbang informasi torsi/dimensi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan batas bawah 9 simpul triangulasi CP^2.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebagai puncak optimasi desain sel. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sel minimum CW selalu sama dengan 2 (hanya benar untuk bola S^n!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ruang CW dan homologi</h2></summary>
<p><strong>Catatan:</strong> Memberikan jembatan konseptual ringkas menuju Buku 33 (Homologi Seluler) tanpa mengambil alih seluruh perhitungan Buku 33.</p>
  <details>
  <summary><h3>A. Grup rantai seluler C_n(X) sebagai grup abelian bebas atas n-sel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana struktur sel CW langsung diubah menjadi objek aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi grup rantai C_n(X) beserta peringkatnya.</p>
  <h4>Poin bahasan</h4>
  <p>C_n(X) = H_n(X^n, X^{n-1}) ≅ ⊕_{α ∈ I_n} Z, sehingga pangkat bebas C_n(X) tepat sama dengan banyaknya n-sel c_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C_n(X) ≅ Z^{c_n} (kompleks CW berhingga).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satu basis generator diberikan untuk setiap n-sel terbuka e^n_α (setelah dipilih orientasi sel).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk torus T^2 (1, 2, 1), kompleks rantai selulernya adalah 0 → Z → Z^2 → Z → 0. Latihan: tuliskan bentuk kompleks rantai seluler bagi CP^2 (sel hanya di dimensi genap: 0 → Z → 0 → Z → 0 → Z → 0!).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema pembuktian H_n^{CW}(X) ≅ H_n(X) menjadi milik Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke Buku 33 sesuai Batas Cakupan. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira grup rantai C_n(X) langsung sama dengan grup homologi H_n(X) (hanya sama bila semua peta batas d_n = 0).</p>
  </details>
  <details>
  <summary><h3>B. Konsep peta batas seluler d_n: C_n → C_{n-1}</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan secara intuitif bagaimana peta batas membaca derajat penempelan sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami rumus batas d_n(e^n_α) = ∑_β d_{αβ} e^{n-1}_β tanpa menurunkan sifat derajat penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien d_{αβ} ∈ Z adalah derajat peta komposisi S^{n-1}_α →^{φ_α} X^{n-1} → X^{n-1} / (X^{n-1} \ e^{n-1}_β) ≅ S^{n-1}_β.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_n(e^n_α) = ∑_β d_{αβ} e^{n-1}_β dengan d_{n-1} ∘ d_n = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 2-kompleks, d_2 cukup menghitung jumlah bersih (dengan tanda +/−) berapa kali kata penempelan melewati tiap rusuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T^2 (kata aba^{-1}b^{-1}), rusuk a muncul +1 dan −1 sehingga bersih 0; demikian juga b → d_2 = 0! Pada RP^2 (kata a^2), d_2(e^2) = 2 e^1. Latihan: hitung d_2 bagi botol Klein (kata aba^{-1}b → d_2(e^2) = 2 e^1_b).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan matriks derajat dimensi tinggi menjadi milik Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan hubungan kata penempelan Bab 3.B dan 10.A dengan aljabar. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjumlahkan eksponen bertanda saat menghitung d_2 dari kata penempelan.</p>
  </details>
  <details>
  <summary><h3>C. Kemudahan instan ketika tidak ada dua sel berdimensi berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik menakjubkan: jika c_n = 0 pada semua dimensi ganjil, maka H_n(X) langsung terbaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan grup homologi CP^n dan S^n (n ≥ 2) tanpa menghitung satu pun peta batas.</p>
  <h4>Poin bahasan</h4>
  <p>Jika seluruh peta batas d_n otomatis bernilai 0 (karena domain atau kodomain bernilai 0), maka H_n(X) ≅ C_n(X) = Z^{c_n}!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CP^n: H_{2k}(CP^n) = Z (0 ≤ k ≤ n), lainnya 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek celah dimensi pada tuple sel: setiap kali sel hanya muncul pada dimensi genap, semua d_n = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena CP^∞ hanya memiliki 1 sel di tiap dimensi genap 0, 2, 4, ..., maka H_{2k}(CP^∞) = Z dan H_{2k+1}(CP^∞) = 0 untuk semua k ≥ 0. Latihan: terapkan prinsip celah dimensi yang sama pada S^2 × S^4 (tuple di 0, 2, 4, 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koefisien cincin selain Z.</p>
  <h4>Keterkaitan</h4>
  <p>Mengungkap puncak efisiensi desain CW di Bab 3.D. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan trik ini pada RP^n (gagal karena RP^n memiliki sel berurutan di semua dimensi!).</p>
  </details>
  <details>
  <summary><h3>D. Bukti aljabar mengapa χ(X) adalah invarian homotopi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rumus seluler Bab 7.A dengan jumlah berganti-ganti bilangan Betti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan identitas Euler–Poincaré: ∑ (−1)^n c_n = ∑ (−1)^n rank(H_n(X)).</p>
  <h4>Poin bahasan</h4>
  <p>Berdasarkan teorema rank-nullity pada kompleks rantai berhingga 0 → C_d → ... → C_0 → 0, jumlah berganti-ganti peringkat C_n tepat sama dengan jumlah berganti-ganti peringkat homologi H_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(X) = ∑ (−1)^n c_n = ∑ (−1)^n b_n(X).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena grup homologi H_n(X) bersifat invarian terhadap ekuivalensi homotopi, maka χ(X) juga tidak bergantung pada pilihan struktur CW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada RP^2, tuple sel (1, 1, 1) memberi 1 − 1 + 1 = 1; bilangan Betti (1, 0, 0) juga memberi 1 − 0 + 0 = 1. Latihan: verifikasi identitas yang sama pada botol Klein (c = (1, 2, 1), b = (1, 1, 0)).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti aljabar homologi penuh dirujuk ke Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pertanyaan terbuka tentang invariansi χ sejak Bab 7.A. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira b_n tidak dipengaruhi torsi padahal torsi hanya tidak muncul di rank (b_n = rank bagian bebas H_n).</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 36 dalam Rumpun 08 menuju Buku 37–38</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran ruang CW sebagai latar geometris sebelum masuk ke grup topologis dan aksi grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum benang merah konstruksi sel menuju struktur simetri kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 36 membangun ruang kompleks secara modular (CW); Buku 37 beralih ke ruang yang memiliki operasi grup kontinu; Buku 38 menyatukan grup dan ruang lewat aksi grup dan ruang orbit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CW (Buku 36) → Grup Topologis (Buku 37) → Aksi Grup &amp; Kuotien (Buku 38).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan: ruang projektif RP^n dan CP^n yang dibangun di sini akan muncul kembali sebagai ruang orbit aksi grup pada Buku 38.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh keterkaitan: RP^n adalah CW (Buku 36) sekaligus ruang orbit S^n / {±1} oleh aksi grup Z/2Z (Buku 38). Latihan reflektif: bandingkan cara membangun S^1 sebagai CW versus sebagai grup topologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membahas aksioma grup topologis di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terpadu RP^n Bab 18. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap teori CW hanya berguna untuk dimensi 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus susunan sel bidang projektif</h2></summary>
<p><strong>Catatan:</strong> Sintesis akhir Buku 36 dengan membedah secara utuh ruang projektif real RP^2 dan perumumannya RP^n melalui struktur CW.</p>
  <details>
  <summary><h3>A. Tiga model berbeda bidang projektif RP^2</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan tiga sudut pandang standar RP^2 yang sering muncul lintas buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ekuivalensi antara model garis di R^3, kuotien bola S^2 / antipodal, dan cakram D^2 / antipodal batas.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Ruang semua garis melalui titik asal di R^3; (2) S^2 / (x ~ −x); (3) cakram tertutup D^2 dengan titik antipodal pada batas S^1 disamakan (z ~ −z).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RP^2 = (R^3 \ {0})/R^* ≅ S^2 / {±1} ≅ D^2 / (z ~ −z, z ∈ S^1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil belahan atas tertutup S^2_+ ≅ D^2; tiap titik di interior mewakili 1 garis unik, sedangkan titik ekuator S^1 memiliki pasangan antipodal di ekuator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi titik (x, y, z) ∈ S^2_+ ke (x, y) ∈ D^2 memindahkan seluruh struktur antipodal ke batas S^1. Latihan: tuliskan pasangan antipodal bagi titik (1/√2, 1/√2) pada batas D^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur diferensial penuh RP^2.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 08 dan Buku 36. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa pasangan antipodal pada batas S^1 hanya berlaku di tepi D^2, bukan di interior D^2.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi CW minimal RP^2: satu 0-sel, satu 1-sel, satu 2-sel</h3></summary>
  <p><strong>Catatan:</strong> Membangun RP^2 langkah demi langkah mulai dari {v} hingga cakram D^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan secara eksak kerangka X^0, X^1, X^2, dan kedua peta penempelan.</p>
  <h4>Poin bahasan</h4>
  <p>X^0 = {v}; tempelkan satu 1-sel dengan peta konstan S^0 → {v} untuk mendapat X^1 = S^1 (sebenarnya RP^1); tempelkan satu 2-sel D^2 ke S^1 melalui peta penempelan dua-ke-satu φ(z) = z^2 (kata a^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RP^2 = e^0 ∪ e^1 ∪_{a^2} e^2; χ(RP^2) = 1 − 1 + 1 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kecocokan dengan model D^2 / (z ~ −z): peta z ↦ z^2 pada S^1 tepat mengidentifikasi z dan −z karena (−z)^2 = z^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik z = e^{iθ} dan −z = e^{i(θ+π)} sama-sama dipetakan oleh φ ke e^{2iθ} pada X^1 = S^1. Latihan: jelaskan mengapa struktur CW minimal RP^2 bukan CW reguler (cl(e^1) = S^1 ≇ [0, 1]).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas triangulasi 6 simpul RP^2 secara ulang (Bab 9.C).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1.C, 3.D, dan 12.A secara terpadu. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira φ(z) = z^2 gagal kontinu di z = −1.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi RP^2 menjadi pita Möbius dan cakram tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memotong RP^2 menjadi dua potongan geometris familiar sepanjang satu lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa menempelkan cakram D^2 ke tepi pita Möbius menghasilkan RP^2.</p>
  <h4>Poin bahasan</h4>
  <p>Pada model D^2 / (z ~ −z), ambil cakram tengah berjari-jari 1/2 (menghasilkan D^2); sisa anulus luar 1/2 ≤ r ≤ 1 dengan batas luar diidentifikasi antipodal tepat membentuk pita Möbius M.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RP^2 = M ∪_{∂M ≅ S^1} D^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa batas pita Möbius ∂M adalah satu lingkaran tunggal S^1 (bukan dua lingkaran seperti silinder), sehingga tepat bisa ditutup oleh satu cakram D^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fakta bahwa RP^2 memuat pita Möbius langsung membuktikan RP^2 bersifat non-orientabel. Latihan: hitung χ(M ∪_{S^1} D^2) = χ(M) + χ(D^2) − χ(S^1) = 0 + 1 − 0 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas embedding RP^2 di R^4 (Boy's surface di R^3).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal nama crosscap bagi pita Möbius bertutup cakram. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka batas pita Möbius terdiri dari dua lingkaran lepas.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan induktif ke RP^n dan RP^∞</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh tangga ruang projektif real terbentuk dari penempelan satu sel per dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis filtrasi kerangka RP^0 ⊂ RP^1 ⊂ RP^2 ⊂ ... ⊂ RP^∞ beserta rumus χ(RP^n).</p>
  <h4>Poin bahasan</h4>
  <p>Pada langkah ke-n, tempelkan D^n ke RP^{n-1} memakai proyeksi kuotien dua-ke-satu q: S^{n-1} → RP^{n-1}. RP^∞ = ⋃_{n=0}^∞ RP^n dengan topologi lemah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RP^n = e^0 ∪ e^1 ∪ ... ∪ e^n; χ(RP^n) = 1 (n genap), 0 (n ganjil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas: χ(RP^{2m}) = 1 dan χ(RP^{2m+1}) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rantai seluler RP^n adalah 0 → Z → Z → ... → Z → 0 dengan peta batas berganti-ganti 0, 2, 0, 2, ... Latihan: hitung kelompok homologi RP^2 dari d_2(e^2) = 2 e^1 (H_0 = Z, H_1 = Z/2Z, H_2 = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh d_k(e^k) = (1 + (−1)^k) e^{k-1} dirujuk ke Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kajian kasus dari RP^2 ke seluruh keluarga dimensi. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira RP^∞ kompak (gagal karena memiliki tak hingga sel).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Buku 36: pelajaran desain CW untuk ruang umum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip-prinsip inti yang dibawa pembaca setelah menyelesaikan seluruh 18 bab Buku 36.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan hubungan antara sel, topologi lemah, efisiensi χ, dan homologi.</p>
  <h4>Poin bahasan</h4>
  <p>Empat pilar: (1) bangun modular memakai peta penempelan φ: S^{n-1} → X^{n-1}; (2) jamin kekonsistenan lewat (C) dan (W); (3) hitung χ dari tuple sel berhingga; (4) validasi sifat T_4, lokal kontrak, dan batas bawah sel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompak CW ⇔ berhingga sel; χ(X) = ∑ (−1)^n c_n = ∑ (−1)^n b_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa Bab 11.E setiap kali merancang struktur CW baru pada riset atau naskah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh rangkuman angka kunci: S^n (2 sel), T^2 (4 sel, χ=0), RP^n (n+1 sel), CP^n (n+1 sel, χ=n+1). Latihan reflektif: jelaskan dengan kata sendiri perbedaan peran peta φ dan peta Φ dalam satu paragraf.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membahas operasi grup kontinu (mulai Buku 37).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 36 menuju Buku 37 (Grup Topologis). Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 0 &amp; Lampiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan kompleks CW dengan kompleks simplicial atau mengabaikan syarat topologi lemah.</p>
  </details>
</details>
