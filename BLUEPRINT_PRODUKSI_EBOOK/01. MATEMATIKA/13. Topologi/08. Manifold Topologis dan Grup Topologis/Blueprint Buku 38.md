<h1>Aksi Grup pada Ruang: Ruang Orbit dan Kuotien</h1>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Bidang:</strong> 01. Matematika | <strong>Cabang:</strong> 13. Topologi | <strong>Rumpun:</strong> 08. Manifold Topologis dan Grup Topologis</p>
<p><strong>Batas Cakupan:</strong> aksi grup kontinu, orbit, penstabil, ruang orbit, induksi topologi kuotien pada ruang orbit, aksi bebas dan proper, serta pembentukan manifold lewat aksi grup; topologi kuotien umum menjadi milik Buku 08, teori grup abstrak menjadi milik Aljabar Buku 12–16, dan tindakan deck pada ruang berkover menjadi milik Buku 26.</p>
<p><strong>Rujukan Primer:</strong> Lee, J. M. (2011). <em>Introduction to Topological Manifolds</em> (Ed. 2). Springer (Bab 3 &amp; Bab 12: <em>Group Actions</em>); Bredon, G. E. (1972). <em>Introduction to Compact Transformation Groups</em>. Academic Press (Bab 1); Hatcher, A. (2002). <em>Algebraic Topology</em>. Cambridge University Press (Bab 1 §1.3).</p>

<details>
<summary><h2>Bab 1: Gagasan aksi grup pada ruang</h2></summary>
<p><strong>Catatan:</strong> Merumuskan aksi grup kontinu kiri dan kanan beserta hubungannya dengan grup homeomorfisma.</p>
  <details>
  <summary><h3>A. Definisi aksi grup kontinu kiri α: G × X → X</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dua aksioma aljabar bersama satu syarat kontinuitas pada aksi grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi formal aksi kiri grup topologis G pada ruang topologi X.</p>
  <h4>Poin bahasan</h4>
  <p>Peta kontinu α: G × X → X, (g, x) ↦ g·x memenuhi (1) identitas: e·x = x untuk semua x ∈ X; dan (2) asosiatif: (gh)·x = g·(h·x) untuk semua g, h ∈ G dan x ∈ X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α: G × X → X kontinu; e·x = x; (gh)·x = g·(h·x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada aksi diskret G, syarat kontinuitas α setara dengan syarat bahwa peta θ_g(x) = g·x kontinu untuk setiap g ∈ G.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi rotasi SO(2) pada R^2 melalui (R(θ), v) ↦ R(θ)v bersifat kontinu. Latihan: periksa kedua aksioma aljabar dan kontinuitas untuk aksi translasi (R, +) pada R melalui (t, x) ↦ x + t.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori aksi grup abstrak pada himpunan (Aljabar Buku 12–16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pondasi seluruh Buku 38 dan meneruskan Buku 37. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kontinuitas bersama di G × X ketika G bukan grup diskret.</p>
  </details>
  <details>
  <summary><h3>B. Homomorfisma ekuivalen θ: G → Homeo(X)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan setiap elemen g ∈ G bertindak sebagai homeomorfisma pada X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa θ_g(x) = g·x memiliki invers kontinu θ_{g^{-1}}.</p>
  <h4>Poin bahasan</h4>
  <p>θ_g kontinu sebagai pembatasan α pada {g} × X; komposisi θ_g ∘ θ_{g^{-1}} = θ_e = id_X = θ_{g^{-1}} ∘ θ_g sehingga θ_g ∈ Homeo(X) dan θ(gh) = θ_g ∘ θ_h.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θ: G → Homeo(X), θ(g)(x) = g·x adalah homomorfisma grup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati: untuk G tak diskret, homomorfisma ke Homeo(X) belum otomatis menjamin kontinuitas bersama α: G × X → X tanpa topologi yang cocok (misalnya kompak-terbuka bila X lokal kompak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap bilangan bulat n ∈ Z bertindak pada R lewat homeomorfisma x ↦ x + n. Latihan: buktikan invers homeomorfisma refleksi x ↦ −x adalah dirinya sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi kompak-terbuka secara mendalam (Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aksi grup dengan grup automorfisma ruang. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap homomorfisma G → Homeo(X) selalu menghasilkan aksi bersama kontinu pada G × X.</p>
  </details>
  <details>
  <summary><h3>C. Aksi kanan dan konversi antara aksi kiri dan kanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konvensi aksi kanan (x, g) ↦ x·g yang sering muncul pada ruang koset dan berkas utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi sembarang aksi kiri menjadi aksi kanan (dan sebaliknya) memakai inversi grup.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi kanan memenuhi x·e = x dan (x·g)·h = x·(gh). Diberikan aksi kiri g·x, tetapkan x·g := g^{-1}·x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x·g := g^{-1}·x ⇒ (x·g)·h = h^{-1}·(g^{-1}·x) = (gh)^{-1}·x = x·(gh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa urutan perkalian saat mengonversi agar tidak terbalik pada grup tak abelian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada grup matriks GL(n, R), perkalian kolom Av adalah aksi kiri, sedangkan perkalian baris v^T A adalah aksi kanan. Latihan: verifikasi bahwa (x, g) ↦ g·x gagal menjadi aksi kanan bila G tak abelian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi dua sisi (bi-action).</p>
  <h4>Keterkaitan</h4>
  <p>Menyeragamkan notasi sebelum definisi ruang orbit G \ X vs X / G. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai x·g = g·x pada grup tak abelian saat mengonversi aksi kiri menjadi aksi kanan.</p>
  </details>
  <details>
  <summary><h3>D. Aksi efektif (faithful) dan aksi transitif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua sifat kualitas aksi grup pada suatu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan aksi efektif (kernel trivial) dari aksi transitif (satu orbit).</p>
  <h4>Poin bahasan</h4>
  <p>Aksi efektif jika hanya e yang memperbaiki semua titik: ker(θ) = {e}. Aksi transitif jika untuk setiap x, y ∈ X terdapat g ∈ G sehingga g·x = y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efektif: (∀ x, g·x = x) ⇒ g = e. Transitif: ∀ x, y, ∃ g : g·x = y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika aksi tidak efektif dengan kernel N = ker(θ), maka G / N beraksi efektif pada X dengan orbit yang persis sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SO(3) beraksi efektif dan transitif pada S^2; sedangkan SU(2) beraksi transitif namun TIDAK efektif pada S^2 (kernel = {±I}). Latihan: apakah aksi Z/2Z pada R oleh x ↦ −x efektif? (Ya). Transitif? (Tidak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi k-transitif tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar klasifikasi ruang homogen Bab 8. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'efektif' (tidak ada g ≠ e yang diam di SEMUA titik) dengan 'bebas' (tidak ada g ≠ e yang diam di SATU titik pun).</p>
  </details>
  <details>
  <summary><h3>E. Peta ekuivarian antar ruang-G</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan peta kontinu f: X → Y yang selaras dengan aksi grup G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan syarat komutatif f(g·x) = g·f(x) untuk peta ekuivarian.</p>
  <h4>Poin bahasan</h4>
  <p>Jika G beraksi pada X dan Y, peta kontinu f: X → Y disebut G-ekuivarian bila f(g·x) = g·f(x) untuk semua g ∈ G dan x ∈ X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(g·x) = g·f(x) ⇒ f menurunkan peta kontinu f̄: G\X → G\Y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta ekuivarian selalu memetakan orbit ke dalam orbit dan penstabil memenuhi G_x ⊆ G_{f(x)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi radial f: R^n \ {0} → S^{n-1}, x ↦ x / ∥x∥ bersifat O(n)-ekuivarian. Latihan: buktikan bahwa f(x) = ∥x∥^2 adalah peta O(n)-invarian (ekuivarian terhadap aksi trivial pada R).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kategori ruang-G.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 menuju definisi orbit dan penstabil Bab 2. Sumber: Bredon, G. E. (1972), Introduction to Compact Transformation Groups, Bab 1 §1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa G_x hanya termuat (⊆) di G_{f(x)}, bukan harus sama persis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Orbit dan penstabil</h2></summary>
<p><strong>Catatan:</strong> Memecah ruang X menjadi kelas-kelas ekuivalensi lintasan aksi (orbit) beserta subgrup simetri tiap titik (penstabil).</p>
  <details>
  <summary><h3>A. Definisi orbit G·x dan partisi ruang X</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan relasi ekuivalensi yang dibangkitkan oleh aksi grup G pada X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa himpunan seluruh orbit membentuk partisi disjoin bagi X.</p>
  <h4>Poin bahasan</h4>
  <p>Relasi x ~ y ⇔ ∃ g ∈ G : y = g·x adalah refleksif (e), simetris (g^{-1}), dan transitif (hg). Kelas ekuivalensinya G·x = {g·x : g ∈ G} disebut orbit dari x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G·x = α(G × {x}); X = ⊔_{orbit} G·x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua orbit G·x dan G·y pasti identik atau saling lepas sama sekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi SO(2) di R^2, orbit (0, 0) adalah titik tunggal {(0, 0)}, sedangkan orbit (r, 0) (r &gt; 0) adalah lingkaran berjari-jari r. Latihan: tentukan semua orbit aksi Z/2Z pada R oleh x ↦ −x.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi orbit ruang dimensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar definisi ruang orbit Bab 3. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh orbit dalam satu aksi harus memiliki bentuk atau dimensi yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Definisi subgrup penstabil (isotropy group) G_x</h3></summary>
  <p><strong>Catatan:</strong> Mengukur simetri internal tiap titik x ∈ X terhadap aksi grup G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa G_x adalah subgrup tertutup dari G bila X Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>G_x = {g ∈ G : g·x = x} adalah prapeta singleton {x} di bawah peta evaluasi kontinu ev_x: G → X, g ↦ g·x; karena X Hausdorff, {x} tertutup sehingga G_x tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_x = ev_x^{-1}({x}) ≤ G (tertutup bila X Hausdorff).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji subgrup untuk memverifikasi G_x, lalu uji ketertutupan dengan memeriksa sifat T_2 pada X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi SO(3) di R^3, penstabil (0, 0, 0) adalah seluruh SO(3), sedangkan penstabil (0, 0, 1) adalah rotasi sumbu-z ≅ SO(2). Latihan: tentukan penstabil titik (1, 0) pada aksi O(2) di R^2 (refleksi sumbu-x ≅ Z/2Z).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tipe orbit konjugasi secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat subgrup tertutup Buku 37 Bab 5 dengan aksi grup. Sumber: Bredon, G. E. (1972), Bab 1 §1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penstabil dua titik berbeda selalu identik.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan konjugasi penstabil sepanjang satu orbit</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa titik-titik yang berada dalam satu orbit memiliki subgrup penstabil yang saling konjugat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan identitas G_{g·x} = g G_x g^{-1}.</p>
  <h4>Poin bahasan</h4>
  <p>h ∈ G_{g·x} ⇔ h(g·x) = g·x ⇔ (g^{-1} h g)·x = x ⇔ g^{-1} h g ∈ G_x ⇔ h ∈ g G_x g^{-1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_{g·x} = g G_x g^{-1} (sehingga G_{g·x} ≅_{top} G_x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada grup abelian G, seluruh titik dalam satu orbit memiliki penstabil yang persis sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi SO(3) di S^2, penstabil kutub utara adalah rotasi sumbu-z, dan penstabil kutub ekuator (1, 0, 0) adalah rotasi sumbu-x (keduanya konjugat di SO(3)). Latihan: buktikan bahwa himpunan titik tetap X^G = {x : G_x = G} selalu tertutup bila X Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strata tipe orbit secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 2.A dan 2.B. Sumber: Bredon, G. E. (1972), Bab 1 §1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik g dan g^{-1} sehingga menulis G_{g·x} = g^{-1} G_x g.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Orbit-Penstabil versi topologis (bijeksi kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Membangun peta bijeksi kontinu alami dari ruang koset G / G_x menuju orbit G·x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kapan bijeksi G / G_x → G·x menjadi homeomorfisma.</p>
  <h4>Poin bahasan</h4>
  <p>Peta evaluasi ev_x: G → G·x kontinu surjektif dan konstan pada setiap koset gG_x sehingga turun menjadi bijeksi kontinu β: G / G_x → G·x. Bila G kompak dan X Hausdorff, β otomatis homeomorfisma!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G kompak ∧ X Hausdorff ⇒ G / G_x ≅ G·x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kasus G kompak, gunakan fakta ruang koset G/G_x kompak dan orbit G·x ⊆ X Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi SO(3) di S^2, orbit e_3 adalah seluruh S^2 dan penstabilnya SO(2), sehingga SO(3) / SO(2) ≅ S^2! Latihan: gunakan argumen yang sama untuk membuktikan U(2) / U(1) ≅ S^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus non-kompak (ketika β gagal homeomorfisma) dibahas pada contoh penyangkal Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Buku 37 Bab 6.D dan 8.A. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira G / G_x selalu homeomorfik dengan G·x tanpa memeriksa kekompakan G atau keterbukaan peta.</p>
  </details>
  <details>
  <summary><h3>E. Sifat topologis orbit: ketertutupan dan keterhubungan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kapan orbit G·x bersifat tertutup atau terhubung di dalam X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan akibat kekompakan atau keterhubungan grup G pada orbitnya.</p>
  <h4>Poin bahasan</h4>
  <p>G kompak ∧ X Hausdorff ⇒ setiap orbit G·x kompak sehingga tertutup di X. G terhubung ⇒ setiap orbit G·x terhubung di X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G kompak ⇒ G·x tertutup; G terhubung ⇒ G·x terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika G tidak kompak, orbit G·x bisa gagal tertutup (contoh: aksi R_+ pada R oleh perkalian memberi orbit (0, ∞) yang tidak tertutup!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi irasional Z pada S^1 oleh rotasi sudut 2π√2, setiap orbit bersifat padat namun TIDAK tertutup di S^1! Latihan: tentukan semua orbit tertutup pada aksi perkalian R^* di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika minimalitas aksi irasional secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat sifat Hausdorff ruang orbit di Bab 5. Sumber: Bredon, G. E. (1972), Bab 1 §3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap orbit selalu berupa himpunan tertutup di X.</p>
  </details>
  <details>
  <summary><h3>F. Titik tetap X^G dan himpunan stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi titik-titik yang sama sekali tidak bergerak di bawah aksi seluruh grup G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketertutupan X^G = {x ∈ X : g·x = x ∀ g ∈ G} saat X Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk tiap g ∈ G, himpunan Fix(g) = {x ∈ X : θ_g(x) = x} tertutup di ruang Hausdorff X (ekualizer dua peta kontinu); maka X^G = ⋂_{g ∈ G} Fix(g) tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X^G = ⋂_{g ∈ G} Fix(g) tertutup di X (bila X Hausdorff).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik tetap adalah orbit berukuran tunggal (singleton) yang sering menjadi sumber singularitas ruang orbit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi rotasi SO(2) di R^2, satu-satunya titik tetap adalah (0, 0). Pada aksi Z/2Z di S^2 oleh refleksi bidang-xy, titik tetapnya adalah ekuator S^1. Latihan: tentukan Fix(g) bagi refleksi (x, y) ↦ (x, −y) di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema titik tetap Lefschetz.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum konstruksi ruang orbit Bab 3. Sumber: Bredon, G. E. (1972), Bab 1 §1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan titik tetap global (X^G = ∅) berarti aksi bersifat bebas (masih mungkin ada g ≠ e dengan titik tetap!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ruang orbit</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan ruang orbit X / G beserta sifat universal pemetaan invarian.</p>
  <details>
  <summary><h3>A. Definisi ruang orbit X / G dan peta proyeksi π: X → X / G</h3></summary>
  <p><strong>Catatan:</strong> Membentuk himpunan seluruh orbit dan memberinya topologi kuotien dari X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi formal X / G beserta syarat keterbukaan himpunan di X / G.</p>
  <h4>Poin bahasan</h4>
  <p>X / G = {G·x : x ∈ X} dengan peta surjektif π(x) = G·x. Topologi kuotien: U ⊆ X / G terbuka ⇔ π^{-1}(U) terbuka di X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π: X → X / G adalah peta kuotien kanonik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati himpunan jenuh (G-invarian): A ⊆ X jenuh ⇔ g·A = A untuk semua g ∈ G.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk aksi translasi Z pada R, ruang orbit R / Z adalah lingkaran S^1. Latihan: jelaskan mengapa π^{-1}(π(V)) = G·V = ⋃_{g ∈ G} g·V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh teori topologi kuotien umum (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi objek utama Bab 3–18. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi G/H (ruang koset) dengan X/G (ruang orbit).</p>
  </details>
  <details>
  <summary><h3>B. Sifat universal ruang orbit terhadap fungsi G-invarian</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap peta kontinu yang bernilai tetap di tiap orbit turun unik ke X / G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan sifat universal untuk membuktikan homeomorfisma X / G ≅ Y tanpa menyelidiki invers.</p>
  <h4>Poin bahasan</h4>
  <p>Peta kontinu f: X → Y disebut G-invarian bila f(g·x) = f(x) untuk semua g, x. Sifat universal: terdapat tepat satu peta kontinu f̄: X / G → Y sehingga f̄ ∘ π = f.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu G-invarian ⇔ ∃! f̄: X / G → Y kontinu dengan f̄ ∘ π = f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan f(x) = ∥x∥ untuk mengidentifikasi ruang orbit R^n / SO(n) ≅ [0, ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi SO(2) di R^2, fungsi norma f(x, y) = √(x^2 + y^2) kontinu, surjektif, dan SO(2)-invarian sehingga turun menjadi bijeksi kontinu (bahkan homeomorfisma!) R^2 / SO(2) ≅ [0, ∞). Latihan: gunakan f(x) = x^2 untuk mengidentifikasi R / (Z/2Z) ≅ [0, ∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kategori klimit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat identifikasi ruang orbit paling praktis di seluruh Buku 38. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa f̄ bersifat homeomorfisma memerlukan uji terbuka atau kekompakan (bijeksi kontinu belum cukup).</p>
  </details>
  <details>
  <summary><h3>C. Hubungan ke ruang kuotien G / H saat aksi transitif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika X memiliki satu orbit tunggal, ruang orbit X / G menjadi titik tunggal, namun X sendiri homeomorfik dengan G / G_x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan X / G (himpunan orbit) dari G / G_x (model ruang homogen bagi X).</p>
  <h4>Poin bahasan</h4>
  <p>Jika G beraksi transitif pada X dan G kompak (X Hausdorff), maka X ≅ G / G_x, sedangkan X / G = {∗} (ruang satu titik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transitif ⇒ X / G = {∗}; dan X ≅ G / G_x (bila G kompak atau peta evaluasi terbuka).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bedakan ruang mana yang dibagi: X/G membagi X oleh orbit; G/H membagi G oleh koset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^2 adalah ruang homogen SO(3) / SO(2), sedangkan ruang orbit S^2 / SO(3) hanyalah satu titik {∗}. Latihan: apa ruang orbit dari aksi GL(n, R) pada R^n \ {0}? (Satu titik {∗}).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur manifold homogen umum secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kembali Bab 2.D. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara notasi X / G (ruang orbit) dan G / G_x (model transitif X).</p>
  </details>
  <details>
  <summary><h3>D. Domain fundamental untuk menggambarkan ruang orbit</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep daerah wakil F ⊆ X yang memotong setiap orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan domain fundamental kompak untuk memvisualisasikan X / G.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan tertutup F ⊆ X adalah domain fundamental bila π(F) = X / G dan bagian interior int(F) hanya memotong tiap orbit paling banyak satu kali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X / G diperoleh dengan merekatkan titik-titik setara pada batas ∂F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup gambar F lalu terapkan identifikasi batas untuk melihat bentuk akhir ruang orbit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk aksi Z^2 pada R^2, F = [0, 1]^2 memberi torus T^2. Untuk aksi Z/2Z pada S^2 (antipodal), F = belahan atas S^2_+ memberi RP^2. Latihan: sebutkan satu domain fundamental bagi aksi Z/2Z pada R oleh x ↦ −x (hasil: [0, ∞)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas domain fundamental Dirichlet pada bidang hiperbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode utama pada Bab 4, 15, 16, dan 18. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira domain fundamental F harus berupa himpunan terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Sifat pewarisan keterhubungan dan kekompakan pada X / G</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan sifat dasar yang selalu turun dari X ke ruang orbit X / G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan X kompak ⇒ X / G kompak dan X terhubung ⇒ X / G terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Karena π: X → X / G kontinu dan surjektif, seluruh citra sifat yang diawetkan peta kontinu langsung berlaku pada X / G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak ⇒ X/G kompak; X terhubung (atau terhubung-jalur) ⇒ X/G terhubung (atau terhubung-jalur).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta ini untuk menyimpulkan kekompakan RP^n dan CP^n dari bola S^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RP^n = S^n / {±1} dan CP^n = S^{2n+1} / S^1 langsung kompak dan terhubung-jalur sebagai ruang orbit dari bola. Latihan: apakah X / G bisa kompak padahal X tak kompak? (Ya: R / Z ≅ S^1!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat Hausdorff X / G (dibahas lengkap di Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebelum contoh orbit sederhana Bab 4. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka X / G tak kompak selalu berarti X tak kompak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Contoh orbit sederhana</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan lima contoh aksi grup klasik beserta bentuk ruang orbit dan domain fundamentalnya.</p>
  <details>
  <summary><h3>A. Translasi bilangan bulat Z pada R dan Z^n pada R^n</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pembentukan lingkaran S^1 dan torus T^n sebagai ruang orbit grup diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi R / Z ≅ S^1 dan R^n / Z^n ≅ T^n memakai sifat universal Bab 3.B.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi (k, x) ↦ x + k bebas; setiap orbit berupa himpunan diskret x + Z; peta q(x) = e^{2πix} bersifat Z-invarian, kontinu, surjektif, dan terbuka (atau domain fundamental [0, 1]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R / Z ≅ S^1; R^n / Z^n ≅ T^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk R^n / Z^n, gunakan kubus [0, 1]^n sebagai domain fundamental dengan pasangan sisi berhadapan disamakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R^2 / Z^2, titik (0,2; 0,7) dan (3,2; −1,3) berada di orbit yang sama. Latihan: identifikasi ruang orbit R^2 / (Z × {0}) (silinder S^1 × R).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup deck transformation (Buku 26).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali Buku 37 Bab 6.D ke bahasa ruang orbit. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa R / Z berbeda dari R / (2πZ) hanya karena faktor skala 2π.</p>
  </details>
  <details>
  <summary><h3>B. Aksi antipodal Z/2Z pada bola S^n menghasilkan RP^n</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pembentukan ruang projektif real sebagai ruang orbit grup beranggota dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan struktur orbit {x, −x} pada S^n dan kebebasan aksinya.</p>
  <h4>Poin bahasan</h4>
  <p>Grup Z/2Z = {1, −1} beraksi oleh (−1)·x = −x; karena x ≠ −x pada S^n, tidak ada titik tetap sehingga aksi bebas. Setiap orbit tepat berisi 2 titik antipodal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^n / {±1} ≅ RP^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan belahan atas tertutup S^n_+ ≅ D^n untuk melihat bagaimana batas ekuator teridentifikasi antipodal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 1, S^1 / {±1} ≅ RP^1 ≅ S^1; untuk n = 2, S^2 / {±1} ≅ RP^2. Latihan: apa hasil aksi antipodal Z/2Z pada seluruh R^n (bukan S^n)? (Kerucut tak terbatas dengan puncak singular di 0!).</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur sel CW RP^n tidak diulang (Buku 36 Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 36 dengan ruang orbit. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aksi x ↦ −x pada R^n juga bebas (gagal di x = 0!).</p>
  </details>
  <details>
  <summary><h3>C. Aksi lingkaran S^1 pada C^{n+1} \ {0} dan S^{2n+1} menghasilkan CP^n</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aksi grup kontinu kompak berdimensi 1 yang menghasilkan ruang projektif kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesetaraan antara (C^{n+1} \ {0}) / C^* dan S^{2n+1} / S^1.</p>
  <h4>Poin bahasan</h4>
  <p>S^1 = {λ ∈ C : |λ| = 1} beraksi oleh λ·(z_0, ..., z_n) = (λz_0, ..., λz_n). Karena |λ| = 1, aksi menjaga norma dan bersifat bebas pada S^{2n+1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^{2n+1} / S^1 ≅ (C^{n+1} \ {0}) / C^* = CP^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kasus n = 1, proyeksi S^3 → S^3 / S^1 ≅ CP^1 ≅ S^2 adalah fibrasi Hopf yang terkenal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: orbit titik (1, 0) ∈ S^3 adalah lingkaran {(e^{iθ}, 0) : θ ∈ [0, 2π)}. Latihan: jelaskan mengapa setiap orbit aksi S^1 pada S^{2n+1} homeomorfik dengan S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat homologi fibrasi Hopf.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh klasik pertama aksi grup kontinu kompak yang menghasilkan manifold mulus. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengeluarkan titik asal 0 saat membentuk kuotien C^{n+1} / C^* (bila 0 ikut, ruang menjadi tidak Hausdorff!).</p>
  </details>
  <details>
  <summary><h3>D. Aksi refleksi Z/2Z pada R dan pada S^1</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh aksi grup berhingga yang memiliki titik tetap sehingga ruang orbit berbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi R / (Z/2Z) ≅ [0, ∞) dan S^1 / (Z/2Z) ≅ [−1, 1].</p>
  <h4>Poin bahasan</h4>
  <p>Pada R oleh x ↦ −x, orbit adalah {x, −x} (ukuran 2) dan {0} (titik tetap). Pada S^1 oleh z ↦ z̄ (refleksi sumbu-x), titik tetapnya adalah {−1, +1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R / (x ~ −x) ≅ [0, ∞); S^1 / (z ~ z̄) ≅ [−1, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungsi invarian f(x) = |x| (pada R) dan f(x, y) = x (pada S^1) bersama sifat universal Bab 3.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi refleksi di S^1, domain fundamentalnya adalah setengah lingkaran atas yang ujungnya −1 dan +1 menjadi batas interval [−1, 1]. Latihan: tentukan ruang orbit S^2 / (Z/2Z) oleh refleksi (x, y, z) ↦ (x, y, −z) (hasil: cakram tertutup D^2!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur orbifold berbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras tajam terhadap aksi bebas Bab 4.B. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang orbit dari manifold tanpa batas (seperti S^1) tidak pernah mempunyai batas.</p>
  </details>
  <details>
  <summary><h3>E. Aksi rotasi SO(2) pada R^2 menghasilkan sinar [0, ∞)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh aksi grup Lie kompak dengan titik tetap di asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan R^2 / SO(2) ≅ [0, ∞) melalui peta norma.</p>
  <h4>Poin bahasan</h4>
  <p>Orbit titik (0, 0) adalah titik tunggal {(0, 0)}; orbit setiap titik lain adalah lingkaran berjari-jari r = ∥v∥ &gt; 0. Fungsi f(v) = ∥v∥ adalah peta kontinu, surjektif, dan SO(2)-invarian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R^2 / SO(2) ≅ [0, ∞) (dan umumnya R^n / O(n) ≅ [0, ∞)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan homeomorfisma penuh, periksa f̄: R^2 / SO(2) → [0, ∞) bersifat terbuka (gambar bola terbuka di R^2 memuat selang terbuka di [0, ∞)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi serupa SO(3) di R^3, orbit adalah bola-bola konsentris sehingga R^3 / SO(3) ≅ [0, ∞). Latihan: tentukan ruang orbit (R^2 \ {0}) / SO(2) (hasil: (0, ∞) ≅ R).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemotongan simpelktik (symplectic reduction).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum analisis topologi kuotien Bab 5. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan orbit 0 tetap berdimensi 1 seperti orbit lainnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Topologi kuotien pada ruang orbit</h2></summary>
<p><strong>Catatan:</strong> Mengkaji sifat-sifat halus topologi kuotien pada X / G seperti keterbukaan π, sifat tertutup, dan kondisi Hausdorff.</p>
  <details>
  <summary><h3>A. Peta proyeksi orbit π: X → X / G selalu berupa peta terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan fakta kuat bahwa proyeksi ruang orbit jauh lebih baik daripada peta kuotien sewenang-wenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan π(U) terbuka di X / G untuk setiap U terbuka di X.</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta jenuh dari π(U) adalah π^{-1}(π(U)) = G·U = ⋃_{g ∈ G} θ_g(U); karena tiap θ_g homeomorfisma, G·U terbuka di X sehingga π(U) terbuka di X / G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π: X → X / G selalu kontinu, surjektif, dan terbuka (open map).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan keterbukaan π untuk memeriksa basis lingkungan dan sifat first/second-countable pada X / G.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi SO(2) di R^2, citra bola terbuka B((0, 0), r) oleh π adalah [0, r) yang terbuka di [0, ∞). Latihan: buktikan bahwa jika X second-countable, maka X / G juga otomatis second-countable.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim π selalu peta tertutup (benar bila G kompak!).</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Buku 37 Bab 6.A. Sumber: Bredon, G. E. (1972), Bab 1 Prop. 1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat 'terbuka' membutuhkan G menjadi grup diskret atau kompak (berlaku untuk SEMUA aksi grup kontinu!).</p>
  </details>
  <details>
  <summary><h3>B. Syarat perlu dan cukup agar X / G Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat Hausdorff ruang orbit dengan ketertutupan relasi orbit di X × X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan kriteria R = {(x, g·x)} tertutup di X × X.</p>
  <h4>Poin bahasan</h4>
  <p>Karena π peta terbuka, X / G Hausdorff jika dan hanya jika relasi ekuivalensi R = {(x, g·x) : g ∈ G, x ∈ X} adalah himpunan tertutup di dalam X × X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π terbuka ⇒ (X / G Hausdorff ⇔ R tertutup di X × X).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah dua barisan x_n → x dan g_n·x_n → y memaksa y ∈ G·x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi perkalian R^* pada R, ambil x_n = 1/n → 0 dan g_n = n sehingga g_n·x_n = 1 → 1, padahal 1 ∉ R^*·0 = {0}; maka R / R^* tidak Hausdorff! Latihan: periksa apakah semua titik pada R / R^* memiliki orbit tertutup (tidak, {0} tertutup tetapi R^* terbuka padat!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi aljabar GIT (Geometric Invariant Theory).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat uji Hausdorff utama di seluruh Buku 38. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa bahwa setiap orbit G·x tertutup (perlu, tetapi belum tentu cukup tanpa aksi proper!).</p>
  </details>
  <details>
  <summary><h3>C. G kompak ⇒ π tertutup dan X / G selalu Hausdorff (saat X Hausdorff)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema paling penting dan nyaman mengenai aksi grup kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa ketika G kompak dan X Hausdorff, ruang orbit X / G selalu Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk F tertutup di X, G × F → X mengirim (g, x) ↦ g·x; karena G kompak, proyeksi ke X bersifat tertutup (Tube Lemma), sehingga G·F tertutup di X ⇒ π tertutup! Dua orbit disjoin G·x, G·y tertutup sehingga dapat dipisahkan lingkungan terbuka invarian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G kompak ∧ X Hausdorff ⇒ π tertutup ∧ X / G Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memisahkan dua orbit kompak G·x dan G·y di X Hausdorff, pisahkan dulu dengan U, V terbuka disjoin, lalu bentuk lingkungan jenuh U_inv = ⋂_{g ∈ G} g·U.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi S^1 pada S^3 (kompak) dan Z/2Z pada T^2 (hingga → kompak) otomatis menghasilkan ruang orbit Hausdorff. Latihan: gunakan fakta ini untuk menyimpulkan X / G normal bila G kompak dan X normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Lemma Tube (Buku 12) tidak diulang panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jaminan kualitas bagi seluruh Bab 7 dan 18. Sumber: Bredon, G. E. (1972), Bab 1 Teor. 3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai teorema ini saat G = R atau G = Z (tak kompak).</p>
  </details>
  <details>
  <summary><h3>D. Aksi grup tak kompak: definisi aksi proper</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan syarat pengganti kekompakan untuk grup tak kompak seperti Z, R, atau GL(n, R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi aksi proper melalui peta Θ(g, x) = (g·x, x).</p>
  <h4>Poin bahasan</h4>
  <p>Aksi kontinu G × X → X disebut proper jika peta Θ: G × X → X × X, (g, x) ↦ (g·x, x) bersifat proper (prapeta setiap himpunan kompak adalah kompak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk grup diskret G pada lokal kompak X: proper ⇔ ∀ K kompak, {g ∈ G : g·K ∩ K ≠ ∅} berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ruang orbit, aksi proper otomatis menjamin relasi R tertutup di X × X sehingga X / G selalu Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi translasi Z^n pada R^n bersifat proper karena untuk bola kompak K = B̄(0, R), hanya berhingga k ∈ Z^n yang memenuhi (k + K) ∩ K ≠ ∅. Latihan: tunjukkan bahwa setiap aksi grup kompak G pada ruang Hausdorff X selalu bersifat proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat slice theorem (Palais) untuk grup non-kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat teorema manifold Bab 8. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aksi bebas tak kompak (seperti rotasi irasional Z pada S^1) otomatis proper (salah!).</p>
  </details>
  <details>
  <summary><h3>E. Pewarisan sifat lokal kompak dan keterhubungan lokal ke X / G</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa sifat lokal yang langsung turun ke ruang orbit berkat keterbukaan π.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan X lokal kompak ⇒ X / G lokal kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Jika K kompak memuat lingkungan terbuka U ∋ x, maka π(K) kompak memuat π(U) terbuka (karena π terbuka!) yang memuat π(x).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X lokal kompak ⇒ X/G lokal kompak; X locally connected ⇒ X/G locally connected.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sifat T_2 lokal kompak, gabungkan Bab 5.C (atau 5.D) dengan hasil ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk aksi proper Z^n pada R^n, R^n lokal kompak Hausdorff ⇒ T^n lokal kompak Hausdorff. Latihan: buktikan X / G first-countable bila X first-countable.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat metrisabilitas umum X / G.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju kajian aksi bebas Bab 6. Sumber: Bredon, G. E. (1972), Bab 1 §3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa bukti 'X lokal kompak ⇒ X/G lokal kompak' bergantung mutlak pada keterbukaan π.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aksi bebas</h2></summary>
<p><strong>Catatan:</strong> Mempelajari aksi tanpa titik tetap oleh elemen non-identitas beserta perannya membentuk ruang peliput dan manifold.</p>
  <details>
  <summary><h3>A. Definisi aksi bebas dan hubungan dengan penstabil trivial</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aksi bebas dalam dua bentuk ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kebebasan aksi ⇔ G_x = {e} untuk setiap x ∈ X.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi bebas bila g·x = x untuk suatu x ∈ X ⇒ g = e. Ekuivalen: ∀ x ∈ X, G_x = {e}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi bebas ⇔ ∀ x ∈ X, G_x = {e} (⇔ ∀ g ≠ e, Fix(g) = ∅).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa seluruh titik x ∈ X; cukup satu titik tetap bagi satu g ≠ e untuk menggugurkan kebebasan aksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi translasi Z pada R bebas; aksi antipodal Z/2Z pada S^n bebas; aksi refleksi Z/2Z pada R TIDAK bebas (0 tetap). Latihan: uji kebebasan aksi Z/nZ pada S^1 oleh rotasi 2π/n (bebas!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi bebas hampir di mana-mana.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat utama Bab 6.B–6.E. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'aksi efektif' sama dengan 'aksi bebas' (aksi SO(3) pada S^2 efektif tetapi tidak bebas!).</p>
  </details>
  <details>
  <summary><h3>B. Aksi covering space (properly discontinuous) oleh grup diskret</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat lokal lingkungan pengasingan agar π: X → X / G menjadi peta peliput.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis definisi setiap titik x memiliki lingkungan U dengan g·U ∩ U = ∅ untuk semua g ≠ e.</p>
  <h4>Poin bahasan</h4>
  <p>Bila setiap x ∈ X memiliki lingkungan terbuka U sehingga seluruh translasi {g·U : g ∈ G} saling lepas, maka π: X → X / G adalah peta peliput reguler (normal covering map).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ x ∈ X, ∃ U terbuka ∋ x : (g ≠ e ⇒ g·U ∩ U = ∅).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada aksi bebas grup hingga pada ruang Hausdorff, kondisi ini otomatis terpenuhi!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi Z di R, untuk setiap x pilih U = (x − 1/3, x + 1/3); maka (k + U) ∩ U = ∅ untuk semua k ≠ 0. Latihan: pilih lingkungan U eksplisit bagi aksi Z/2Z antipodal pada S^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori lifting dan grup deck (Buku 26).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aksi diskret langsung ke Buku 26. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka aksi bebas oleh grup diskret selalu merupakan aksi covering space (gagal pada rotasi irasional Z pada S^1!).</p>
  </details>
  <details>
  <summary><h3>C. Contoh gagal: aksi bebas yang bukan covering space</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan aksi rotasi sudut irasional Z pada S^1 bersifat bebas tetapi gagal terputus wajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tidak ada lingkungan terbuka U pada S^1 yang translasi irasionalnya saling lepas.</p>
  <h4>Poin bahasan</h4>
  <p>Definisikan k·z = e^{2πikα} z dengan α ∈ R \ Q. Karena kα ∉ Z untuk semua k ≠ 0, aksi bebas. Namun karena orbit {e^{2πikα}} padat di S^1, setiap busur terbuka U memuat titik lain dari orbitnya sehingga g·U ∩ U ≠ ∅ untuk tak hingga k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bebas + Diskret ⇏ Covering space action (bahkan X/G tidak Hausdorff!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji lingkungan pengasingan: bila untuk setiap busur terbuka U terdapat k ≠ 0 dengan e^{2πikα} U ∩ U ≠ ∅, maka syarat covering space action langsung gugur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^1 / ⟨e^{2πi√2}⟩, setiap himpunan terbuka tak kosong di S^1 terjenuhkan menjadi seluruh S^1 sehingga ruang orbitnya bertopologi indiskret! Latihan: sebutkan syarat tambahan agar aksi bebas diskret otomatis covering space (aksi proper / grup hingga).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas foliasi Kronecker.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan peringatan Bab 5.D dan 6.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ruang orbit dari aksi bebas grup diskret selalu berupa manifold.</p>
  </details>
  <details>
  <summary><h3>D. Aksi bebas grup hingga pada ruang Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk grup hingga G, syarat bebas saja sudah cukup menjamin sifat covering space.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi lingkungan pengasingan U menggunakan sifat Hausdorff pada titik-titik orbit.</p>
  <h4>Poin bahasan</h4>
  <p>Ambil x ∈ X; karena G bebas dan hingga, titik-titik {g·x : g ∈ G} berjumlah |G| titik berbeda. Di ruang Hausdorff, pisahkan seluruh titik tersebut dengan himpunan terbuka U_g saling lepas; lalu bentuk U = ⋂_{g ∈ G} g^{-1}·U_g.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G hingga ∧ X Hausdorff ∧ aksi bebas ⇒ π: X → X / G peta peliput berderajat |G|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akibat langsung: bila X manifold berdimensi n, maka X / G otomatis manifold berdimensi n!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi Z/2Z antipodal pada S^n langsung membuktikan RP^n adalah manifold n-dimensi dan π: S^n → RP^n peta peliput ganda. Latihan: periksa apakah aksi bebas Z/pZ pada S^3 (ruang lensa L(p, q)) otomatis menghasilkan manifold 3-dimensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasikan ruang lensa hingga homeomorfisma.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 7 dan Bab 8. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 Prop. 1.40.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan bukti irisan U = ⋂ g^{-1}·U_g untuk grup tak hingga (irisan tak hingga tidak menjamin U terbuka!).</p>
  </details>
  <details>
  <summary><h3>E. Aksi bebas kontinu oleh grup kompak (S^1 pada S^{2n+1})</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat mengapa aksi bebas grup Lie kompak menghasilkan ruang orbit tanpa singularitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan aksi bebas S^1 pada S^3 dengan ruang orbit CP^1 ≅ S^2.</p>
  <h4>Poin bahasan</h4>
  <p>Pada aksi bebas dan proper oleh grup Lie G pada manifold M, Teorema Quotient Manifold menjamin M / G berupa manifold unik berdimensi dim(M) − dim(G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi bebas &amp; proper: dim(M / G) = dim(M) − dim(G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rumus dimensi pada fibrasi Hopf: dim(S^3 / S^1) = 3 − 1 = 2 (= dim(S^2)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: CP^n = S^{2n+1} / S^1 memiliki dimensi (2n + 1) − 1 = 2n. Latihan: hitung dimensi ruang proyeksi kuaternionik HP^n = S^{4n+3} / S^3 (dim = 4n).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti rinci Teorema Quotient Manifold halus berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju aksi grup hingga Bab 7. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan dim(G) saat menghitung dimensi ruang orbit grup kontinu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aksi grup hingga dan kuotien</h2></summary>
<p><strong>Catatan:</strong> Mengkaji sifat-sifat khusus ketika grup G beranggota berhingga beraksi pada ruang kompak maupun manifold.</p>
  <details>
  <summary><h3>A. Sifat tertutup peta π dan jaminan Hausdorff untuk semua aksi grup hingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa bahkan bila aksi TIDAK bebas, ruang orbit X / G dari grup hingga selalu Hausdorff (bila X Hausdorff).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Bab 5.C langsung pada grup hingga (setiap grup hingga bersifat kompak).</p>
  <h4>Poin bahasan</h4>
  <p>Karena setiap grup hingga diskret adalah ruang kompak, maka π: X → X / G selalu terbuka dan tertutup, serta X / G selalu Hausdorff bila X Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G hingga ∧ X Hausdorff ⇒ X / G Hausdorff (tanpa syarat aksi bebas!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Namun tanpa syarat bebas, X / G dapat memiliki titik singular / batas dan gagal menjadi manifold!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R / (Z/2Z) (aksi x ↦ −x, tak bebas di 0), ruang orbitnya [0, ∞) tetap Hausdorff meski memiliki titik batas 0. Latihan: periksa status Hausdorff ruang orbit S^2 / D_4 (selalu Hausdorff).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur aljabar ring invarian.</p>
  <h4>Keterkaitan</h4>
  <p>Menggenapi Bab 5.C untuk grup hingga. Sumber: Bredon, G. E. (1972), Bab 1 Teor. 3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat Hausdorff X / G memerlukan aksi bebas.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan karakteristik Euler pada aksi bebas grup hingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus pembagian tepat χ(X) = |G| · χ(X / G) bila aksi bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus peliput untuk menghitung χ(RP^n) dan χ(L(p, q)).</p>
  <h4>Poin bahasan</h4>
  <p>Jika X kompleks CW berhingga dan G beraksi bebas secara seluler, tiap sel di X / G memiliki tepat |G| salinan sel di X sehingga c_k(X) = |G| · c_k(X / G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi bebas seluler grup hingga: χ(X / G) = χ(X) / |G|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta ini sebagai uji larangan aksi bebas: jika |G| tidak habis membagi χ(X), maka G tidak dapat beraksi bebas pada X!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: χ(S^2) = 2 dan |Z/2Z| = 2 → χ(RP^2) = 2 / 2 = 1. Sebaliknya, Z/3Z mustahil beraksi bebas pada S^2 karena 3 tidak habis membagi 2! Latihan: gunakan rumus ini untuk menunjukkan tidak ada aksi bebas Z/nZ (n ≥ 2) pada D^2 (χ(D^2) = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus Lefschetz / Burnside penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 36 Bab 7 langsung ke aksi grup. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus χ(X / G) = χ(X) / |G| saat aksi memiliki titik tetap (gagal pada refleksi S^1: χ(S^1) = 0, χ([−1, 1]) = 1!).</p>
  </details>
  <details>
  <summary><h3>C. Uji titik tetap pada S^{2n} (hanya Z/2Z yang bisa beraksi bebas)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan akibat indah dari rumus Euler 7.B pada bola berdimensi genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika grup hingga G beraksi bebas pada S^{2n}, maka |G| ≤ 2.</p>
  <h4>Poin bahasan</h4>
  <p>Karena χ(S^{2n}) = 2, berdasarkan χ(S^{2n}) = |G| · χ(S^{2n} / G) (atau argumen derajat Lefschetz), |G| harus membagi 2 sehingga |G| = 1 atau |G| = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi bebas G pada S^{2n} ⇒ G ≅ {e} atau G ≅ Z/2Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ini menjelaskan mengapa S^2 dan S^4 memiliki sangat sedikit ruang peliput di bawahnya (hanya RP^{2n}), berbeda drastis dari S^3 yang dapat dibagi oleh sembarang Z/pZ!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^2, hanya {e} dan Z/2Z yang dapat beraksi bebas; pada S^3, seluruh grup siklik Z/pZ (p ≥ 1) beraksi bebas membentuk ruang lensa L(p, q). Latihan: uji apakah Z/4Z dapat beraksi bebas pada S^2 (tidak).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh teorema derajat Lefschetz berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi menawan Bab 7.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi batas |G| ≤ 2 ke bola berdimensi ganjil S^{2n+1} (salah!).</p>
  </details>
  <details>
  <summary><h3>D. Ruang orbit S^2 / Z_n (spindle) dan kerucut lokal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek titik tetap terisolasi pada ruang orbit permukaan 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif bentuk sudut kerucut 2π/n di sekitar citra titik tetap.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi rotasi Z_n pada R^2 (sudut 2π/n) memiliki satu titik tetap di (0, 0); domain fundamentalnya adalah sektor sudut 2π/n yang dua tepinya direkatkan membentuk kerucut (tetap homeomorfik dengan R^2!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R^2 / Z_n ≅ R^2 (secara topologis), tetapi membawa sudut kerucut 2π/n (orbifold).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dimensi 2, titik tetap rotasi tetap memberi lingkungan topologis R^2, berbeda dari refleksi yang memberi setengah bidang R^2_+ (dengan batas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi rotasi Z_n pada S^2 memiliki 2 titik tetap (kutub utara dan selatan) dan ruang orbitnya secara topologis tetap homeomorfik dengan S^2 (spindle). Latihan: bandingkan jumlah titik tetap rotasi 180° pada R^2 dengan refleksi pada R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur diferensial orbifold.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan Bab 8 dan Bab 9. Sumber: Bredon, G. E. (1972), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap titik tetap pada dimensi 2 otomatis merusak sifat topologis manifold (gagal pada rotasi Z_n di R^2!).</p>
  </details>
  <details>
  <summary><h3>E. Contoh klasik: botol Klein sebagai kuotien torus oleh Z/2Z bebas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan aksi involusi bebas pada torus T^2 = R^2 / Z^2 yang menghasilkan botol Klein K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kebebasan aksi τ(x, y) = (x + 1/2, −y) pada T^2.</p>
  <h4>Poin bahasan</h4>
  <p>τ^2(x, y) = (x + 1, y) ≡ (x, y) mod Z^2 sehingga mendefinisikan aksi Z/2Z; tidak ada titik tetap karena x + 1/2 ≢ x mod Z. Jadi T^2 / ⟨τ⟩ adalah manifold tertutup non-orientabel dengan χ = χ(T^2)/2 = 0 → botol Klein K!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>K ≅ T^2 / ⟨(x, y) ↦ (x + 1/2, −y)⟩.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup gunakan sifat bebas dan χ = 0 + sifat membalik orientasi (det(Jac τ) = −1) untuk mengidentifikasi K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: τ adalah aksi bebas yang membalik orientasi sehingga kuotiennya adalah permukaan non-orientabel. Latihan: periksa apakah σ(x, y) = (−x, −y) pada T^2 bebas? (Tidak — 4 titik tetap; dibahas penuh di Bab 18!).</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian kasus refleksi/involusi bertitik tetap di torus dirinci penuh di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju kajian manifold Bab 8. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka semua involusi pada T^2 menghasilkan botol Klein.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ruang orbit sebagai manifold</h2></summary>
<p><strong>Catatan:</strong> Merangkum kriteria lengkap kapan sebuah ruang orbit X / G benar-benar menjadi manifold topologis tanpa batas.</p>
  <details>
  <summary><h3>A. Teorema utama: aksi bebas dan covering space pada manifold</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat cukup standar agar X / G mewarisi struktur manifold n-dimensi dari X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan lokal Euclid, Hausdorff, dan second-countable bagi X / G.</p>
  <h4>Poin bahasan</h4>
  <p>Bila M manifold n-dimensi dan G grup diskret yang beraksi secara covering space (terutama: aksi bebas dan proper), maka M / G adalah manifold n-dimensi (tanpa batas) dan π: M → M / G peta peliput lokal homeomorfisma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(M manifold n-D ∧ aksi G diskret bebas &amp; proper) ⇒ M / G manifold n-D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tiga syarat manifold: lokal Euclid (lewat peta peliput π), Hausdorff (aksi proper Bab 5.D), second-countable (Bab 5.A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R^n / Z^n = T^n, S^n / {±1} = RP^n, dan T^2 / ⟨τ⟩ = K seluruhnya terbukti manifold lewat satu teorema ini. Latihan: verifikasi bahwa aksi (x, y) ↦ (x + 1, −y) pada R^2 bebas dan proper sehingga menghasilkan pita Möbius (manifold 2D).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi manifold mulus tak bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 5.D, 6.B, dan Buku 34. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa sifat Hausdorff (second-countable dan lokal Euclid saja tidak cukup).</p>
  </details>
  <details>
  <summary><h3>B. Kasus grup Lie kompak beraksi bebas pada manifold</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan perluasan teorema Bab 8.A saat G berdimensi positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan dimensi ruang orbit dan memverifikasi empat contoh utama.</p>
  <h4>Poin bahasan</h4>
  <p>Bila G grup Lie kompak beraksi mulus dan bebas pada manifold mulus M, maka M / G adalah manifold mulus berdimensi dim(M) − dim(G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dim(M / G) = dim(M) − dim(G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta bahwa kekompakan G otomatis menjamin aksi bersifat proper.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^{2n+1} / S^1 = CP^n (dim 2n); S^{4n+3} / S^3 = HP^n (dim 4n); SO(3) / SO(2) = S^2 (dim 2). Latihan: hitung dimensi manifold kuotien Stiefel/Grassmann Gr_1(R^{n+1}) = RP^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Quotient Manifold Theorem berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 6.E dan Buku 37 Bab 9. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi ruang orbit sama dengan dim(M) bila G kompak berdimensi ≥ 1.</p>
  </details>
  <details>
  <summary><h3>C. Manifold homogen G / H saat H subgrup tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa untuk grup Lie G dan subgrup tertutup H ≤ G, aksi translasi kanan H pada G selalu bebas dan proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ruang koset G / H sebagai manifold berdimensi dim(G) − dim(H).</p>
  <h4>Poin bahasan</h4>
  <p>H beraksi pada G lewat (g, h) ↦ gh. Aksi ini selalu bebas (gh = g ⇒ h = e) dan proper (karena H tertutup di G). Maka G / H adalah manifold berdimensi dim(G) − dim(H).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G grup Lie ∧ H ≤ G tertutup ⇒ G / H manifold berdimensi dim(G) − dim(H).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta ini untuk membangun ruang-ruang geometri besar seperti bola S^n dan Grassmannian Gr_k(R^n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SO(n+1) / SO(n) ≅ S^n (dim: (n+1)n/2 − n(n−1)/2 = n). Latihan: hitung dimensi manifold Grassmannian Gr_2(R^4) = O(4)/(O(2) × O(2)) (dim: 6 − (1 + 1) = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur ruang simetris Riemann.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 37 Bab 6 dengan Bab 8. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa H harus berupa subgrup tertutup (bukan padat seperti Q).</p>
  </details>
  <details>
  <summary><h3>D. Kapan aksi bebas tetap menghasilkan manifold berorientasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat sederhana orientabilitas ruang orbit M / G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah setiap elemen g ∈ G melestarikan orientasi M.</p>
  <h4>Poin bahasan</h4>
  <p>Jika M adalah manifold berorientasi dan G diskret beraksi bebas secara proper, maka M / G berorientasi jika dan hanya jika setiap homeomorfisma θ_g melestarikan orientasi M.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M orientabel: M / G orientabel ⇔ ∀ g ∈ G, θ_g melestarikan orientasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada bola S^n, peta antipodal x ↦ −x adalah komposisi n + 1 refleksi sehingga memiliki determinan (−1)^{n+1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n ganjil, det(−I) = (−1)^{n+1} = +1 sehingga RP^{2m+1} orientabel! Untuk n genap, det(−I) = −1 sehingga RP^{2m} (seperti RP^2) non-orientabel! Latihan: periksa orientabilitas T^2 / ⟨τ⟩ (τ membalik orientasi → botol Klein non-orientabel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orientabilitas secara homologi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan pola orientabilitas RP^n dan botol Klein dengan satu baris. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengingat paritas: RP^2 non-orientabel, RP^3 orientabel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan aksi bebas vs tak bebas terhadap manifold</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jalur pengambilan keputusan sebelum menyatakan X / G adalah manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan tiga hasil yang mungkin muncul: manifold tanpa batas, manifold berbatas, atau ruang bukan manifold.</p>
  <h4>Poin bahasan</h4>
  <p>Bebas + proper ⇒ manifold tanpa batas. Ada titik tetap refleksi ⇒ manifold berbatas (contoh: [0, ∞), D^2). Ada titik tetap berdimensi lebih tinggi / aksi tak proper ⇒ biasanya bukan manifold (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta hasil: (1) Manifold tanpa batas; (2) Manifold berbatas; (3) Non-manifold / singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa (a) apakah aksi proper (Hausdorff), dan (b) apakah aksi bebas (tanpa singularitas lokal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R^2 / Z_2 (refleksi x-axis) memberi setengah bidang (manifold berbatas); R^2 / Z_2 (inversi titik asal) memberi kerucut (homeomorfik R^2); R^3 / Z_2 (inversi asal) BUKAN manifold di 0 (Bab 9!). Latihan: klasifikasikan hasil aksi Z_2 pada R^2 oleh (x, y) ↦ (−x, y) (setengah bidang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang orbifold berstrata umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju contoh non-manifold Bab 9. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keberadaan titik tetap di R^3 dengan kasus jinak di R^2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Contoh kuotien yang bukan manifold</h2></summary>
<p><strong>Catatan:</strong> Mempelajari empat mekanisme utama yang menggagalkan ruang orbit X / G menjadi manifold topologis.</p>
  <details>
  <summary><h3>A. Singularitas kerucut pada R^3 / {±1} dan R^n / {±1} (n ≥ 3)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa membagi R^3 oleh peta antipodal x ↦ −x merusak sifat lokal Euclid di titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan lingkungan titik [0] di R^3 / {±1} adalah kerucut atas RP^2, bukan R^3.</p>
  <h4>Poin bahasan</h4>
  <p>Potong bola satuan sekitar [0] di R^3 / {±1} dan buang titik [0]; hasilnya homotopi ekuivalen dengan S^2 / {±1} = RP^2, sedangkan R^3 \ {0} homotopi ekuivalen dengan S^2 (π_1 = 0 ≠ Z/2Z = π_1(RP^2)!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 3: π_1((R^n/{±1}) \ {[0]}) = π_1(RP^{n-1}) = Z/2Z ≠ 0 = π_1(R^n \ {0}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen grup fundamental lingkungan tertusuk untuk membuktikan ketidakmungkinan homeomorfisma lokal ke R^n!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 2, S^1 / {±1} ≅ S^1 sehingga R^2 / {±1} kebetulan tetap manifold (≅ R^2). Pada n = 3, π_1(RP^2) = Z/2Z merusak lokal Euclid di [0]! Latihan: terapkan uji ini pada R^4 / {±1} (π_1(RP^3) = Z/2Z → bukan manifold!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas resolusi singularitas aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara rigor kasus Bab 8.E. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena R^2 / {±1} homeomorfik dengan R^2, maka R^3 / {±1} juga homeomorfik dengan R^3.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan Hausdorff akibat orbit tidak tertutup: R / R^*</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh klasik ruang orbit 2 titik yang gagal menjadi manifold karena bukan Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis daftar seluruh himpunan terbuka pada ruang orbit R / R^*.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi perkalian R^* pada R memiliki tepat 2 orbit: {0} (tertutup) dan R^* (terbuka padat). Di ruang orbit X = {a, b} (a = [{0}], b = [R^*]), himpunan terbukanya adalah {∅, {b}, {a, b}} (ruang Sierpiński!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R / R^* ≅ ruang Sierpiński (bukan T_1, bukan Hausdorff).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah satu titik orbit berada di penutup titik orbit lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi GL(n, R) pada M_n(R) oleh konjugasi, matriks nilpoten memiliki matriks nol 0 di penutup orbitnya sehingga ruang orbitnya tidak Hausdorff! Latihan: tentukan semua himpunan terbuka pada ruang orbit R^2 / R_+ (aksi skala positif).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang moduli aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 5.B dengan contoh kecil eksplisit. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang orbit yang hanya memiliki 2 titik pasti bersifat diskret.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan T_1 akibat orbit padat: S^1 / ⟨e^{2πi√2}⟩</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ruang orbit dengan tak terhitung banyak titik namun bertopologi indiskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan setiap himpunan terbuka tak kosong di S^1 yang dijenuhkan oleh rotasi irasional menjadi seluruh S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Ambil U ⊆ S^1 terbuka tak kosong; karena setiap orbit {e^{2πik√2} z} padat di S^1, setiap orbit pasti memotong U sehingga G·U = S^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 / ⟨e^{2πi√2}⟩ memiliki tak terhitung titik dengan topologi indiskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan Bab 6.C: ini terjadi karena aksi Z tidak proper.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hal serupa terjadi pada ruang orbit aksi R di torus T^2 sepanjang garis kemiringan irasional y = √2 x. Latihan: mengapa aksi rasional rotasi sudut 2π/5 pada S^1 justru menghasilkan manifold? (Orbit hingga, grup hingga → hasil S^1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri non-komutatif Connes.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 6.C. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang orbit bebas yang memiliki tak terhitung banyak orbit selalu memiliki topologi yang masuk akal secara geometris.</p>
  </details>
  <details>
  <summary><h3>D. Ruang orbit memiliki batas: R / (Z/2Z) dan R^n / O(n)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa titik tetap refleksi menghasilkan batas yang menggagalkan syarat manifold tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan lingkungan titik batas 0 pada [0, ∞) dari lingkungan R.</p>
  <h4>Poin bahasan</h4>
  <p>Pada [0, ∞), menghapus titik 0 tidak memutus ruang (tetap terhubung!), sedangkan menghapus titik mana pun di R memutus ruang menjadi 2 komponen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R / (Z/2Z) ≅ [0, ∞) adalah manifold BERBATAS (bukan manifold tanpa batas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen titik potong (cut-point) Buku 11 Bab 7.E untuk membedakan titik batas dari titik interior.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi O(n) di R^n, ruang orbitnya [0, ∞) memiliki batas 0 (citra titik asal). Latihan: uji mengapa cakram tertutup D^2 = S^2 / (refleksi) bukan manifold tanpa batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema inversi domain untuk manifold berbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4.D dan 4.E. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan manifold berbatas dengan manifold tanpa batas.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan diagnostik: empat penyebab kegagalan manifold pada X / G</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan keempat contoh Bab 9 ke dalam tabel cepat sebab-akibat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyebab kegagalan hanya dari sifat aksi G pada X.</p>
  <h4>Poin bahasan</h4>
  <p>1) Orbit padat (tak proper) → gagal T_0 (indiskret). 2) Orbit tak tertutup (titik tetap di penutup orbit lain) → gagal T_1/T_2 (Sierpiński). 3) Titik tetap refleksi → muncul batas. 4) Titik tetap non-planar (n ≥ 3) → singularitas kerucut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat penyakit ruang orbit: indiskret, non-Hausdorff, berbatas, singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa keempat poin ini pada setiap aksi grup baru sebelum menyebut X / G manifold.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi Z/2Z pada C^2 oleh (z_1, z_2) ↦ (−z_1, −z_2) memberi kerucut atas RP^3 di asal (penyakit ke-4!). Latihan: klasifikasikan penyakit ruang orbit dari aksi perkalian R^* pada R^2 (penyakit ke-2: non-Hausdorff).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian resolusi blow-up.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju hubungan grup pokok Bab 10. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat 'non-Hausdorff' adalah satu-satunya cara X / G gagal menjadi manifold.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Ruang orbit dan grup pokok</h2></summary>
<p><strong>Catatan:</strong> Mempelajari bagaimana aksi bebas covering space langsung menentukan grup fundamental ruang orbit X / G.</p>
  <details>
  <summary><h3>A. Teorema utama: X terhubung sederhana ⇒ π_1(X / G) ≅ G</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aksi grup diskret bebas dan proper langsung ke perhitungan π_1 ruang orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bila X terhubung sederhana dan G beraksi secara covering space, maka π_1(X / G) ≅ G.</p>
  <h4>Poin bahasan</h4>
  <p>Peta proyeksi π: X → X / G adalah peta peliput reguler (Bab 6.B) dengan X terhubung sederhana; oleh teori ruang berkover (Buku 26), grup transformasi deck tepat isomorfik dengan G sehingga π_1(X / G) ≅ G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(X simply connected ∧ aksi G covering space) ⇒ π_1(X / G) ≅ G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung π_1(Y), cari ruang peliput universal X dan grup G yang beraksi secara covering space dengan Y ≅ X / G.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: π_1(S^1) = π_1(R/Z) ≅ Z; π_1(T^n) = π_1(R^n/Z^n) ≅ Z^n; π_1(RP^n) = π_1(S^n/{±1}) ≅ Z/2Z untuk n ≥ 2. Latihan: hitung π_1 dari ruang lensa L(p, q) = S^3 / Z_p (hasil: Z/pZ).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema klasifikasi penuh ruang peliput milik Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 24, 26, dan 38. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 Prop. 1.40.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus π_1(X / G) ≅ G saat X tidak terhubung sederhana (contoh gagal: π_1(S^1/{±1}) = Z ≠ Z/2Z).</p>
  </details>
  <details>
  <summary><h3>B. Barisan eksak pendek ketika X terhubung-jalur namun tidak simply connected</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hubungan umum 1 → π_1(X) → π_1(X / G) → G → 1 untuk aksi covering space.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi G sebagai kuotien π_1(X / G) / π_*(π_1(X)).</p>
  <h4>Poin bahasan</h4>
  <p>Bila X terhubung-jalur dan lokal terhubung-jalur serta G beraksi secara covering space, maka π_*: π_1(X) → π_1(X / G) injektif dengan citra subgrup normal, dan π_1(X / G) / π_*(π_1(X)) ≅ G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1 → π_1(X) →^{π_*} π_1(X / G) → G → 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta π_1(X / G) → G mengirim sebuah loop γ di X / G ke elemen g ∈ G yang menghubungkan titik awal γ̃(0) dan titik akhir γ̃(1) hasil angkatannya di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada botol Klein K = T^2 / ⟨τ⟩, 1 → Z^2 → π_1(K) → Z/2Z → 1. Latihan: periksa barisan eksak ini pada S^1 → S^1/{±1} ≅ S^1 (1 → Z →^{×2} Z → Z/2Z → 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat ekstensi grup ko-homologi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 10.A ke seluruh aksi covering space. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 Prop. 1.40.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa π_*(π_1(X)) wajib menjadi subgrup normal (akibat regulernya peta peliput π).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa contoh botol Klein memiliki grup fundamental tak abelian</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan peran elemen pengangkat τ ∈ Z/2Z pada 1 → Z^2 → π_1(K) → Z/2Z → 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan relasi aba^{-1} = b^{-1} dari konjugasi τ terhadap generator torus.</p>
  <h4>Poin bahasan</h4>
  <p>Pada T^2, generator a dan b adalah lintasan (t, 0) dan (0, t); τ(x, y) = (x + 1/2, −y) membalik tanda sumbu-y sehingga pengangkatan loop τ mengubah b menjadi b^{-1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_1(K) = ⟨a, b | aba^{-1} = b^{-1}⟩ (tak abelian).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang: (a)(b)(a^{-1}) = b^{-1} berbeda dari b karena b^2 ≠ 1 di grup bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: walaupun K merupakan kuotien grup abelian (T^2) oleh grup abelian (Z/2Z), π_1(K) tidak abelian karena ekstensi bersifat semidirek. Latihan: bandingkan π_1(K) dengan π_1(T^2) = Z^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas presentasi penuh semua permukaan Σ_g.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7.E dan 10.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dari 1 → A → E → B → 1 dengan A, B abelian bahwa E otomatis abelian.</p>
  </details>
  <details>
  <summary><h3>D. Aksi grup dengan titik tetap: mengapa π_1(X / G) bisa menyusut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif teorema Armstrong bahwa titik tetap menghancurkan elemen grup deck yang memilikinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kasus R / (Z/2Z) = [0, ∞) dan S^2 / Z_n ≅ S^2.</p>
  <h4>Poin bahasan</h4>
  <p>Jika g ∈ G memiliki titik tetap x_0 ∈ X, maka loop di X yang bergerak dari x_0 ke g·x_0 = x_0 hanyalah loop konstan sehingga terpetakan trivial ke π_1(X / G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X terhubung sederhana dan G dibangkitkan oleh elemen-elemen yang memiliki titik tetap, maka π_1(X / G) = {e}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta ini untuk menebak π_1 ruang orbit aksi refleksi dan rotasi sebelum membuktikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^2 / Z_n (rotasi kutub), generator Z_n memperbaiki kutub utara sehingga π_1(S^2 / Z_n) = {e} (sesuai fakta S^2 / Z_n ≅ S^2!). Latihan: cek π_1(T^2 / ⟨(−x, −y)⟩) memakai teorema Armstrong (semua elemen punya titik tetap → hasil simply connected ≅ S^2! dibahas di Bab 18).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Teorema Armstrong berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan langsung menuju kajian kasus Bab 18. Sumber: Bredon, G. E. (1972), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai π_1(X / G) ≅ G pada aksi yang memiliki titik tetap.</p>
  </details>
  <details>
  <summary><h3>E. Kasus grup Lie kompak terhubung (S^1 pada S^3 → CP^1)</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan sekilas efek aksi bebas grup kontinu terhubung pada π_1 menggunakan barisan eksak panjang fibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami barisan π_1(G) → π_1(M) → π_1(M / G) → π_0(G) = 0.</p>
  <h4>Poin bahasan</h4>
  <p>Pada fibrasi Hopf S^1 → S^3 → S^2, karena S^1 terhubung (π_0 = 0) dan S^3 terhubung sederhana (π_1 = 0), maka π_1(S^2) = 0. Demikian pula untuk CP^n = S^{2n+1}/S^1, π_1(CP^n) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G terhubung &amp; aksi bebas proper ⇒ π_1(M) → π_1(M / G) surjektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan aksi diskret (dim G = 0): di sana π_0(G) = G, sehingga π_1(M / G) justru bertambah besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk CP^n (n ≥ 1), π_1(CP^n) = 0; bahkan π_2(CP^n) ≅ π_1(S^1) = Z. Latihan: gunakan fakta S^3 terhubung dan S^3 / S^1 = S^2 untuk menyimpulkan π_1(S^2) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Barisan eksak panjang homotopi lengkap dirujuk ke Buku 24–25.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju tabel rujukan Bab 11. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 4 §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus aksi diskret π_1(X/G) ≅ G pada grup kontinu seperti S^1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel aksi dan orbitnya</h2></summary>
<p><strong>Catatan:</strong> Menyusun matriks evaluasi terpadu untuk 10+ aksi grup klasik lengkap dengan jenis orbit, kebebasan, dan ruang orbit.</p>
  <details>
  <summary><h3>A. Kolom standar tabel aksi: bebas?, proper?, orbit khas, ruang orbit</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan lima kolom seragam pada tabel rujukan aksi grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang kerangka evaluasi cepat untuk membedakan aksi jinak dari aksi patologis.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: Aksi (G pada X), Bebas?, Proper?, Bentuk Orbit Khas, Ruang Orbit X / G (serta status manifold).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap aksi dinilai pada 4 indikator utama sebelum mengidentifikasi X / G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kolom Proper terlebih dulu (otomatis Ya bila G kompak), lalu Bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris untuk Z pada R oleh translasi adalah Ya, Ya, Z (diskret), S^1 (manifold 1D). Latihan: lengkapi baris kosong bagi aksi trivial G pada X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kolom dimensi orbifold.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2, 4, 5, 6, 8, dan 9. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan kolom 'Bebas' dengan kolom 'Efektif'.</p>
  </details>
  <details>
  <summary><h3>B. Baris aksi grup diskret: Z pada R, Z^n pada R^n, Z/2Z pada S^n, dan irasional</h3></summary>
  <p><strong>Catatan:</strong> Mengisi profil empat aksi grup diskret paling populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan aksi covering space terhadap aksi irasional non-proper.</p>
  <h4>Poin bahasan</h4>
  <p>Z pada R: Ya/Ya/diskret/S^1. Z^n pada R^n: Ya/Ya/lattice/T^n. Z/2Z antipodal pada S^n: Ya/Ya/2 titik/RP^n. Z irasional pada S^1: Ya/Tidak/padat/indiskret.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya baris Z irasional pada S^1 yang gagal proper dan gagal Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda Tidak pada kolom Proper sebagai alarm otomatis adanya masalah Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi Z/2Z pada R oleh x ↦ −x adalah Tidak/Ya/{±x} atau {0}/[0, ∞) (manifold berbatas). Latihan: tambahkan baris bagi aksi bebas τ(x, y) = (x+1/2, −y) pada T^2 (Ya/Ya/2 titik/botol Klein).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan grup Fuchsian pada bidang hiperbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat bagi latihan Bab 13–14. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai aksi Z irasional pada S^1 sebagai aksi proper.</p>
  </details>
  <details>
  <summary><h3>C. Baris aksi grup kontinu kompak: SO(2) pada R^2, SO(3) pada S^2, S^1 pada S^{2n+1}</h3></summary>
  <p><strong>Catatan:</strong> Mengisi profil tiga aksi grup Lie kompak klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan aksi transitif, aksi ber-titik-tetap, dan aksi bebas.</p>
  <h4>Poin bahasan</h4>
  <p>SO(2) pada R^2: Tidak/Ya/lingkaran &amp; {0}/[0, ∞) (berbatas). SO(3) pada S^2: Tidak/Ya/S^2 (transitif)/{∗} (1 titik). S^1 pada S^{2n+1}: Ya/Ya/S^1/CP^n (manifold 2n-D).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh baris ini otomatis Proper karena G kompak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus dim(M / G) = dim(M) − dim(G) hanya pada baris yang kolom Bebas-nya bernilai Ya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^1 di S^{2n+1}, kolom Bebas = Ya sehingga dim(CP^n) = 2n + 1 − 1 = 2n. Latihan: tambahkan baris bagi S^3 pada S^{4n+3} (Ya/Ya/S^3/HP^n, dim 4n).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan aksi adjoin G pada aljabar Lie g.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4.C, 4.E, dan 8.B. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan dim(M) − dim(G) pada aksi SO(3) di S^2 (gagal karena tak bebas!).</p>
  </details>
  <details>
  <summary><h3>D. Baris aksi grup tak kompak tak bebas: R^* pada R, GL(n, R) pada R^n</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan perilaku orbit campuran (terbuka dan tertutup) pada grup kontinu tak kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan R^* pada R terhadap GL(n, R) pada R^n.</p>
  <h4>Poin bahasan</h4>
  <p>R^* pada R: Tidak/Tidak/{0} &amp; R^*/ruang Sierpiński. GL(n, R) pada R^n: Tidak/Tidak/{0} &amp; R^n\{0}/ruang Sierpiński. R_+ pada R: Tidak/Tidak/{0}, (−∞, 0), (0, ∞)/3 titik non-T_1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Adanya orbit {0} di dalam penutup orbit lain langsung membuat X / G gagal T_1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup periksa apakah {0} ⊆ cl(G·v) untuk suatu v ≠ 0 guna membuktikan kegagalan T_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi perkalian R_+ di R^n \ {0} (titik 0 dibuang!), aksi menjadi bebas dan proper dengan ruang orbit S^{n-1}! Latihan: tentukan ruang orbit (R^n \ {0}) / R^* (hasil: RP^{n-1}).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orbit nilpoten GL(n, C) pada matriks.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 9.B. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuang titik asal 0 saat ingin mendapatkan ruang projektif RP^{n-1} dari R^n / R^*.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa sebelum menganalisis aksi grup baru</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alur kerja 4 langkah untuk mengaudit aksi G pada X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan umum pada kebebasan, ketertutupan, dan ruang orbit.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Periksa aksioma aljabar &amp; kontinuitas bersama di G × X; (2) Cari titik tetap &amp; penstabil G_x; (3) Cek sifat proper (atau kekompakan G) untuk status Hausdorff X/G; (4) Gunakan sifat universal peta invarian atau domain fundamental untuk mengidentifikasi X/G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 4 langkah audit aksi grup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memverifikasi manifold, pastikan langkah (2) memberi G_x = {e} (bebas) dan langkah (3) bernilai Ya (proper).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengikuti 4 langkah pada aksi antipodal Z/2Z di S^2 langsung membawa ke RP^2 (manifold 2D kompak non-orientabel). Latihan: terapkan 4 langkah pada aksi (x, y) ↦ (x + 1, y) di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti rigor pada naskah akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju katalog kesalahan Bab 12. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengidentifikasi X/G dari sketsa tanpa memeriksa apakah G beraksi secara proper.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum ruang orbit</h2></summary>
<p><strong>Catatan:</strong> Membongkar lima jebakan penalaran paling sering terjadi saat bekerja dengan aksi grup dan ruang orbit.</p>
  <details>
  <summary><h3>A. Mengira setiap aksi bebas otomatis menghasilkan manifold</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kembali dua alasan gagal: aksi tak proper (rotasi irasional S^1) dan ruang asal bukan manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan perlunya syarat ganda: bebas DAN proper.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi bebas hanya menghilangkan titik tetap lokal (penstabil trivial); ia tidak mencegah orbit padat/berhimpit yang menghancurkan sifat Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bebas ⇏ Covering space; Bebas ⇏ X/G Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pasangkan kata 'bebas' dengan 'proper' (atau 'G kompak') saat mengklaim X/G manifold.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi Z pada S^1 oleh rotasi irasional 2π√2 adalah aksi bebas grup diskret namun menghasilkan topologi indiskret! Latihan: sebutkan syarat tambahan paling sederhana bagi aksi bebas grup hingga pada ruang Hausdorff (tidak ada — sudah otomatis proper!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi lokal bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 6.C dan 8.A. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'karena G beraksi bebas, maka X / G adalah manifold' tanpa memeriksa properness.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan 'aksi efektif' dengan 'aksi bebas'</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan dua konsep berbeda yang sering tertukar dalam buku pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan syarat ker(θ) = {e} versus ∀ x, G_x = {e}.</p>
  <h4>Poin bahasan</h4>
  <p>Efektif menuntut tidak ada g ≠ e yang memperbaiki SELURUH X; bebas menuntut tidak ada g ≠ e yang memperbaiki SATU titik pun di X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bebas ⇒ Efektif (bila X ≠ ∅); Efektif ⇏ Bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah ada titik tetap x dengan penstabil G_x ≠ {e} untuk memisahkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi SO(2) pada R^2 efektif (hanya rotasi 0° yang memperbaiki semua titik) namun TIDAK bebas (semua rotasi memperbaiki titik asal (0, 0)!). Latihan: uji status efektif dan bebas bagi aksi Z/2Z pada R^2 oleh (x, y) ↦ (x, −y).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi kuasi-efektif.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 1.D dan 6.A. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tidak adanya elemen non-identitas yang memperbaiki seluruh ruang berarti aksi bebas.</p>
  </details>
  <details>
  <summary><h3>C. Mengira bijeksi kontinu G / G_x → G·x selalu homeomorfisma</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh aksi non-kompak ketika peta orbit-penstabil gagal menjadi homeomorfisma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan contoh lilitan garis irasional R pada torus T^2.</p>
  <h4>Poin bahasan</h4>
  <p>Biarkan (R, +) beraksi pada T^2 oleh t·(z, w) = (e^{2πit} z, e^{2πi√2 t} w). Orbit titik (1, 1) memiliki penstabil trivial {0}, sehingga β: R → orbit adalah bijeksi kontinu, tetapi inversnya gagal kontinu (orbit padat di T^2 sehingga setiap bola di orbit memuat titik dari t yang jauh!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G tak kompak ⇒ G / G_x → G·x bisa gagal homeomorfisma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup periksa apakah G kompak (atau β terbuka) sebelum menulis G / G_x ≅ G·x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di orbit (1, 1) tersebut, barisan waktu t_n → ∞ bisa membuat t_n·(1, 1) → (1, 1) di T^2 meskipun t_n ↛ 0 di R! Latihan: mengapa masalah ini tidak pernah terjadi pada aksi SO(3) di S^2? (Karena SO(3) kompak!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Peta Terbuka grup second-countable.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 2.D. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan orbit yang berpenstabil trivial pada aksi R selalu homeomorfik dengan R.</p>
  </details>
  <details>
  <summary><h3>D. Mengira himpunan titik tetap X^G sudah memuat seluruh titik singular</h3></summary>
  <p><strong>Catatan:</strong> Membedakan titik tetap global X^G dari titik yang hanya diperbaiki oleh sebagian elemen g ∈ G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan contoh titik singular dengan G_x sejati ({e} ⊊ G_x ⊊ G).</p>
  <h4>Poin bahasan</h4>
  <p>Pada aksi grup beranggota ≥ 3 seperti D_3 atau Z/4Z, suatu titik x bisa tidak masuk X^G tetapi tetap memiliki penstabil non-trivial G_x = Z/2Z sehingga merusak kebebasan di x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan titik tak bebas = ⋃_{g ≠ e} Fix(g) ⊇ X^G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa seluruh subgrup penstabil G_x, bukan hanya mencari titik yang diam di bawah semua g ∈ G.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi Z/4Z pada C^2 oleh i·(z_1, z_2) = (i z_1, −z_2), titik (0, z_2) (z_2 ≠ 0) diperbaiki oleh elemen −1 ∈ Z/4Z sehingga G_x = {±1} ≠ {1}, walau (0, z_2) ∉ X^G! Latihan: cari ⋃_{g ≠ e} Fix(g) pada aksi grup Klein V_4 = {±1} × {±1} di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas stratifikasi orbifold.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 2.F dan 6.A. Sumber: Bredon, G. E. (1972), Bab 1 §1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecek X^G = ∅ lalu langsung menyimpulkan aksi bebas.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan rumus χ(X / G) = χ(X) / |G| pada aksi bertitik tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perhitungan tandingan sederhana ketika titik tetap merusak pembagian tepat Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan aksi antipodal S^1 (bebas) versus aksi refleksi S^1 (2 titik tetap).</p>
  <h4>Poin bahasan</h4>
  <p>Pada S^1 oleh antipodal (bebas): χ(S^1) = 0, χ(RP^1) = 0 = 0/2 (cocok). Pada S^1 oleh refleksi (2 titik tetap): χ(S^1) = 0, tetapi ruang orbitnya [−1, 1] memiliki χ = 1 ≠ 0/2!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ(X / G) = χ(X) / |G| HANYA berlaku bila aksi bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk aksi tak bebas pada kompleks CW berhingga, jumlahkan kontribusi titik tetap menggunakan rumus Burnside / Riemann–Hurwitz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi rotasi Z_2 di S^2 (2 titik tetap kutub), ruang orbitnya S^2 sehingga χ(S^2/Z_2) = 2 ≠ 2/2 = 1! Latihan: periksa rumus Riemann–Hurwitz sederhana pada S^2 / Z_2: 2 = 2·2 − 2(1) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus Riemann–Hurwitz penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum latihan Bab 13–14. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi χ(X) dengan |G| tanpa memeriksa apakah aksi benar-benar bebas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan orbit</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertahap untuk menentukan orbit, penstabil, titik tetap, dan kebebasan suatu aksi grup.</p>
  <details>
  <summary><h3>A. Menentukan orbit dan penstabil pada aksi matriks dasar</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan eksplisit G·x dan G_x untuk aksi SO(2), O(2), dan GL(2, R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan identifikasi orbit dan penstabil bagi titik v = (1, 0) dan v = (0, 0).</p>
  <h4>Poin bahasan</h4>
  <p>Uji: (1) SO(2) pada R^2; (2) O(2) pada R^2; (3) grup matriks segitiga atas B ⊂ GL(2, R) pada garis-garis RP^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tulis syarat Mv = v dalam bentuk sistem persamaan linier untuk menemukan penstabil G_v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada aksi B di RP^1, matriks [[a, b], [0, d]] mengirim garis vertikal [1 : 0] ke dirinya sendiri (titik tetap!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada aksi O(2) di R^2, orbit (1, 0) adalah S^1, dan penstabilnya terdiri dari matriks I dan diag(1, −1) (≅ Z/2Z). Latihan: tentukan orbit dan penstabil (1, 0, 0) pada aksi SO(3) di R^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orbit koadjoin aljabar Lie.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2.A–2.B. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3 &amp; 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan matriks refleksi pada penstabil O(2) (hanya menulis {I}).</p>
  </details>
  <details>
  <summary><h3>B. Menguji kebebasan, efektivitas, dan sifat transitif</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemilahan tepat ketiga sifat dasar pada empat aksi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengisi status Efektif / Bebas / Transitif bagi setiap aksi.</p>
  <h4>Poin bahasan</h4>
  <p>Uji: (1) Z/3Z pada S^1 oleh rotasi 2π/3; (2) GL(n, R) pada R^n; (3) SO(n) pada S^{n-1} (n ≥ 2); (4) aksi konjugasi G pada dirinya sendiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan definisi Bab 1.D dan Bab 6.A secara langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada (4), elemen yang memperbaiki semua g ∈ G adalah pusat Z(G), sehingga aksi efektif ⇔ Z(G) = {e}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: (1) Ya/Ya/Tidak; (2) Ya/Tidak/Tidak (0 tetap); (3) Ya/Tidak (untuk n ≥ 3)/Ya; (4) Efektif ⇔ Z(G) = {e}, Tidak/Tidak. Latihan: uji ketiganya pada aksi S^1 di S^3 (fibrasi Hopf: Ya/Ya/Tidak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi n-transitif.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 1.D dan 6.A. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai aksi SO(2) pada S^1 sebagai tidak bebas (padahal bebas DAN transitif!).</p>
  </details>
  <details>
  <summary><h3>C. Menentukan himpunan titik tetap Fix(g) dan X^G</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian persamaan g·x = x untuk tiap elemen grup diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung Fix(g) dan X^G pada aksi grup dihedral D_4 pada persegi [−1, 1]^2.</p>
  <h4>Poin bahasan</h4>
  <p>D_4 memiliki 8 elemen: identitas (seluruh persegi), rotasi 90°/180°/270° (hanya pusat (0, 0)), 4 refleksi (masing-masing satu garis sumbu/diagonal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X^G = ⋂_{g ∈ D_4} Fix(g) = {(0, 0)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pula bahwa ⋃_{g ≠ e} Fix(g) adalah gabungan 4 garis simetri (jauh lebih besar daripada X^G!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada aksi D_4 di S^1 (sebagai grup simetri persegi tertanam), setiap refleksi punya 2 titik tetap sedangkan rotasi bebas. Latihan: tentukan Fix(g) bagi tiap elemen Z/2Z × Z/2Z yang beraksi di R^2 oleh (x, y) ↦ (±x, ±y).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema pembagian ruang simetri.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2.F dan 12.D. Sumber: Bredon, G. E. (1972), Bab 1 §1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencari X^G dan melupakan titik tetap masing-masing elemen g ≠ e.</p>
  </details>
  <details>
  <summary><h3>D. Membuktikan ketertutupan orbit dan sifat proper</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan uji barisan dan definisi himpunan kompak untuk properness.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan aksi (t, (x, y)) ↦ (x + t, y) di R^2 proper dan aksi (t, (x, y)) ↦ (e^t x, e^{-t} y) tidak proper.</p>
  <h4>Poin bahasan</h4>
  <p>Pada aksi translasi: untuk K = B̄(0, M), |t| &gt; 2M memaksa (K + (t, 0)) ∩ K = ∅ (kompak!). Pada aksi hiperbolik: ambil x_n = (e^{-n}, 0) → (0, 0) dan t_n = n sehingga t_n·x_n = (1, 0) → (1, 0) ∉ orbit (0, 0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan kriteria barisan: x_n → x dan g_n·x_n → y ⇒ {g_n} punya subbarisan konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria barisan ini jauh lebih cepat untuk membuktikan ketidak-properan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: ruang orbit aksi hiperbolik tersebut memuat titik (0, 0) di penutup orbit hiperbola xy = 1 sehingga gagal Hausdorff! Latihan: buktikan aksi translasi Z^2 di R^2 proper menggunakan norma maksimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi geodesic flow.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 5.B dan 5.D. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira orbit tertutup untuk setiap titik otomatis menjamin aksi proper.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mencari orbit melalui peta ekuivarian</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemanfaatan Bab 1.E untuk menyederhanakan penentuan orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan proyeksi radial S^{n-1} ⊂ R^n \ {0} untuk menurunkan orbit O(n) pada R^n \ {0}.</p>
  <h4>Poin bahasan</h4>
  <p>Peta f(x) = x / ∥x∥ adalah O(n)-ekuivarian; dua titik x, y ∈ R^n \ {0} berada di orbit yang sama jika dan hanya jika ∥x∥ = ∥y∥.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(g·x) = g·f(x) ⇒ f memetakan orbit ke orbit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan fungsi O(n)-invarian ∥x∥ dengan sifat transitif O(n) pada bola satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: peta (x, y) ↦ x^2 + y^2 memetakan orbit SO(2) di R^2 tepat ke titik-titik [0, ∞). Latihan: rancang satu peta kontinu GL(n, R)-invarian dari M_n(R) ke R (contoh: det(A) atau tr(A) untuk aksi konjugasi!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori invarian polinomial penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum latihan kuotien Bab 14. Sumber: Bredon, G. E. (1972), Bab 1 §1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis fungsi ekuivarian untuk aksi non-invarian tanpa memeriksa syarat komutatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan kuotien</h2></summary>
<p><strong>Catatan:</strong> Berfokus pada identifikasi eksak bentuk ruang orbit X / G memakai sifat universal, domain fundamental, dan uji manifold.</p>
  <details>
  <summary><h3>A. Mengidentifikasi ruang orbit aksi grup pada R^2</h3></summary>
  <p><strong>Catatan:</strong> Melatih visualisasi dan pembuktian homeomorfisma tiga aksi berbeda pada bidang R^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan ruang orbit: (1) (x, y) ↦ (x + 1, y); (2) (x, y) ↦ (x + 1, −y); (3) (x, y) ↦ (x + 1, y) dan (x, y) ↦ (x, y + 1).</p>
  <h4>Poin bahasan</h4>
  <p>Hasil: (1) silinder S^1 × R (orientabel); (2) pita Möbius tak terbatas (non-orientabel); (3) torus T^2 (kompak orientabel).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain fundamental ketiganya adalah pita [0, 1] × R (untuk 1, 2) atau persegi [0, 1]^2 (untuk 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar domain fundamental, lalu perhatikan arah tanda panah pada sisi x = 0 dan x = 1 saat disamakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: aksi (2) adalah contoh klasik aksi Z bebas proper yang membalik orientasi sehingga menghasilkan manifold non-orientabel! Latihan: identifikasi ruang orbit dari aksi Z pada R^2 oleh (x, y) ↦ (x + 1, y + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi 17 grup wallpaper.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 3.D dan 8.A. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3 &amp; 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar arah panah sehingga pita Möbius salah diidentifikasi sebagai silinder.</p>
  </details>
  <details>
  <summary><h3>B. Mengidentifikasi ruang orbit aksi pada S^1 dan S^2</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi kuotien bola oleh grup hingga dan grup kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan ruang orbit: (1) S^1 / Z_n (rotasi 2π/n); (2) S^2 / Z_2 (antipodal); (3) S^2 / Z_2 (refleksi xy); (4) S^2 / SO(2) (rotasi sumbu-z).</p>
  <h4>Poin bahasan</h4>
  <p>Hasil: (1) S^1 (melalui z ↦ z^n); (2) RP^2; (3) cakram tertutup D^2; (4) interval tertutup [−1, 1] (melalui fungsi tinggi z!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh 4 aksi berasal dari grup kompak sehingga ruang orbit otomatis Hausdorff kompak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari fungsi kontinu invarian surjektif ke ruang target yang dikenal, lalu pakai kekompakan domain + Hausdorff target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada (4), proyeksi z-koordinat f(x, y, z) = z adalah peta SO(2)-invarian surjektif dari S^2 (kompak) ke [−1, 1] (Hausdorff) yang bijektif pada orbit sehingga S^2 / SO(2) ≅ [−1, 1]! Latihan: identifikasi S^2 / O(2) (rotasi + refleksi x-y → [0, 1]!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang orbit aksi tak trivial grup ikosahedral pada S^2.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 3.B dan 5.C. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa dua titik di belahan utara dan selatan dengan tinggi z sama pada (3) berada di orbit yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan homeomorfisma ruang orbit menggunakan sifat universal</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan bukti lengkap homeomorfisma X / G ≅ Y dalam 4 langkah baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan R^2 / O(2) ≅ [0, ∞) dan (C \ {0}) / {±1} ≅ C \ {0}.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah: (1) tulis f: X → Y kontinu surjektif; (2) periksa f(x) = f(y) ⇔ x ~ y (menjamin f̄ bijektif); (3) gunakan sifat universal (f̄ kontinu); (4) buktikan f̄ terbuka (atau pakai kekompakan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bijeksi kontinu + terbuka ⇔ homeomorfisma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada (C \ {0}) / {±1}, gunakan f(z) = z^2 yang kontinu, surjektif, terbuka, dan tepat memenuhi z^2 = w^2 ⇔ z = ±w.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada f(x, y) = x^2 + y^2 dari R^2 ke [0, ∞), citra bola terbuka B((x, y), ε) memuat interval terbuka sekitar x^2 + y^2 di [0, ∞) sehingga f̄ terbuka. Latihan: buktikan C / S^1 ≅ [0, ∞) memakai f(z) = |z|.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuotien aljabar polihedron.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 3.B dan 5.A. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pembuktian pada langkah (3) (bijeksi kontinu) tanpa membuktikan keterbukaan f̄.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung ruang orbit aksi ber-kombinasi (Z^2 dan Z/2Z → botol Klein)</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi ruang orbit bertahap (X / N) / (G / N) ≅ X / G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa membagi R^2 oleh grup gerak luncur (glide reflection) menghasilkan botol Klein.</p>
  <h4>Poin bahasan</h4>
  <p>Grup G dibangkitkan oleh a(x, y) = (x, y + 1) dan b(x, y) = (x + 1, −y). Subgrup normal N = ⟨a, b^2⟩ ≅ Z^2 memberi R^2 / N = T^2; kemudian G / N ≅ Z/2Z beraksi oleh b pada T^2 menghasilkan botol Klein K!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N ⊴ G ⇒ X / G ≅ (X / N) / (G / N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teknik membagi bertahap (stage-by-stage quotient) sangat menyederhanakan aksi grup non-abelian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: b^2(x, y) = (x + 2, y) sehingga domain fundamental N adalah [0, 2] × [0, 1] (torus), lalu b mengidentifikasi (x, y) ~ (x + 1, −y). Latihan: verifikasi bahwa N normal di G (b a b^{-1} = a^{-1} ∈ N).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur grup ekstensi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 7.E dengan konstruksi bertahap. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membagi oleh subgrup H yang tidak normal secara bertahap.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji apakah X / G berupa manifold (lengkap dengan alasan)</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengambilan keputusan tegas: manifold tanpa batas, berbatas, atau non-manifold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan status manifold bagi: (1) S^3 / Z_p (lensa), (2) R^3 / {±1}, (3) R^2 / R_+, (4) S^1 / {±1}.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Manifold 3D kompak (bebas, hingga). (2) Non-manifold (singularitas kerucut di [0]). (3) Non-manifold (non-Hausdorff di [0]). (4) Manifold 1D kompak (≅ S^1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terapkan checklist Bab 11.E dan 4 penyakit Bab 9.E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan satu kalimat alasan spesifik (misalnya 'π_1 lingkungan tertusuk adalah Z/2Z ≠ 0') untuk setiap putusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada (3), orbit {0} berada di penutup setiap sinar terbuka R_+·v sehingga titik [{0}] gagal memiliki lingkungan terbuka terpisah! Latihan: klasifikasikan (R^3 \ {0}) / R_+ (manifold 2D kompak ≅ S^2!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manifold topologis berdimensi ≥ 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita Bab 15. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan R^3 / {±1} dari (R^3 \ {0}) / {±1} ≅ RP^2 × R (yang terakhir adalah manifold!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita menyamakan titik yang setara</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan situasi dunia nyata ketika dua konfigurasi dianggap identik ke dalam model ruang orbit.</p>
  <details>
  <summary><h3>A. Konfigurasi dua partikel tak terbedakan di garis dan bidang</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan sistem dua partikel identik sebagai ruang orbit aksi tukar Z/2Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan bentuk ruang konfigurasi tak terurut {(x_1, x_2) : x_1 ≠ x_2} / (Z/2Z).</p>
  <h4>Poin bahasan</h4>
  <p>Pada garis R: ruang terurut (R^2 \ Δ) punya 2 komponen (x_1 &lt; x_2 dan x_1 &gt; x_2); aksi tukar (x_1, x_2) ↦ (x_2, x_1) menukar kedua komponen sehingga ruang orbitnya satu bidang miring terbuka x_1 &lt; x_2 (≅ R^2!). Pada bidang R^2: (R^4 \ Δ) / Z_2 ≃ S^1 sehingga memiliki π_1 = Z (grup kepang B_2); sedangkan pada R^3 hasilnya π_1 = Z/2Z (terkait statistik boson/fermion).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Conf_2(M) = (M × M \ Δ) / Z_2 (aksi bebas!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dimensi 2 (R^2), partikel tak terbedakan bahkan memunculkan braid group B_2 = Z sebagai π_1!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tumbukan diizinkan di R, maka R^2 / Z_2 menghasilkan setengah bidang {(x, y) : x ≤ y} (manifold berbatas dengan batas tumbukan Δ). Latihan: berapa π_1 dari ruang konfigurasi dua partikel identik di R^3? (Z/2Z karena (R^3 \ {0})/Z_2 ≃ RP^2!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik anyon secara fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi nyata menakjubkan dari Bab 4.B dan 10.A. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira diagonal tumbukan Δ tetap bisa masuk tanpa menciptakan batas atau singularitas.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan poligon kongruen hingga rotasi dan translasi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan ruang bentuk (shape space) segitiga atau titik-titik berurutan pada bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dimensi ruang orbit (R^2)^k / SE(2) untuk konfigurasi k titik.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga titik (k = 3) memiliki 6 derajat kebebasan; SE(2) berdimensi 3 (2 translasi + 1 rotasi). Bila titik tidak segaris, aksi SE(2) bebas sehingga ruang bentuk berdimensi 6 − 3 = 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dim(Shape Space) = 2k − dim(SE(2)) = 2k − 3 (untuk k ≥ 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta Bab 8.B: kurangkan dimensi grup simetri saat aksi bersifat bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang bentuk 3 titik tak terkolinear hingga translasi, rotasi, dan penskalaan (tambah R_+, dim 1) berdimensi 6 − 4 = 2 (terkait bola bentuk Kendall S^2!). Latihan: hitung dimensi ruang bentuk 4 titik di R^2 hingga SE(2) (8 − 3 = 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik Procrustes.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Buku 37 Bab 15.A dan Bab 8.B. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengeluarkan konfigurasi kolinear atau berimpit saat menerapkan aksi bebas.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali pola ubin lantai dan kaleidoskop simetri</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gambar pola berulang pada ubin lantai dengan domain fundamental ruang orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan bentuk satu potongan kain/ubin minimal yang membangkitkan seluruh pola lewat simetri.</p>
  <h4>Poin bahasan</h4>
  <p>Pola berulang di bidang R^2 memiliki grup simetri wallpaper G; ruang orbit R^2 / G menyimpan seluruh informasi motif tanpa pengulangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu ubin minimal = domain fundamental F bagi R^2 / G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi titik pada tepi ubin sesuai dengan rotasi dan pencerminan yang memetakan tepi ke tepi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pola kisi persegi murni (p1) memberi R^2 / Z^2 = T^2; pola dengan tambahan refleksi horizontal-vertikal (pmm) memberi persegi tertutup dengan batas cermin! Latihan: tentukan bentuk ruang orbit bagi pola segitiga sama sisi di bawah aksi rotasi D_3 di sekitar pusatnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasikan seluruh 17 grup wallpaper.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3.D dan 18. Sumber: Bredon, G. E. (1972), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira domain fundamental ubin harus berupa persegi panjang.</p>
  </details>
  <details>
  <summary><h3>D. Simetri kalibrasi sensor dan eliminasi fase global dalam kuantum</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan ruang keadaan murni kuantum sebagai ruang orbit fase global S^1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ruang keadaan qubit sebagai S^3 / S^1 = CP^1 ≅ S^2 (bola Bloch).</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah vektor keadaan qubit ternormalisasi berada di S^3 ⊂ C^2; namun dua keadaan ψ dan e^{iθ} ψ secara fisik identik! Jadi ruang keadaan fisik adalah ruang orbit S^3 / S^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang keadaan qubit = S^3 / S^1 = CP^1 ≅ S^2 (bola Bloch).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Secara umum, sistem n-level kuantum memiliki ruang keadaan CP^{n-1} = S^{2n-1} / S^1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik |0⟩ = (1, 0) dan e^{iθ}|0⟩ berada di satu orbit S^1 yang memetakan ke kutub utara bola Bloch. Latihan: hitung dimensi ruang keadaan sistem 3-level (qutrit) CP^2 (dim = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator kepadatan campuran.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi elegan Bab 4.C dan 6.E. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan ruang keadaan qubit sebagai S^3 alih-alih S^3 / S^1.</p>
  </details>
  <details>
  <summary><h3>E. Merancang jalur melingkar tanpa arah (garis tak berarah)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ruang semua garis melalui titik asal di R^n adalah ruang orbit RP^{n-1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan dua vektor tak nol u, v membentuk garis yang sama ⇔ u = λv untuk suatu λ ∈ R^*.</p>
  <h4>Poin bahasan</h4>
  <p>Pada R^n \ {0}, grup R^* beraksi oleh perkalian skalar; menyamakan seluruh titik segaris menghasilkan (R^n \ {0}) / R^* = RP^{n-1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RP^{n-1} = (R^n \ {0}) / R^* ≅ S^{n-1} / {±1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada grafika komputer atau visi komputer (deteksi tepi), sudut garis θ dan θ + π harus disamakan karena garis tidak memiliki panah arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan semua garis tak berarah di bidang datar R^2 membentuk ruang orbit RP^1 ≅ S^1 (berbeda dengan arah vektor yang juga S^1 tetapi periodenya 2π vs π!). Latihan: mengapa dua sudut 10° dan 190° dipetakan ke titik sama di RP^1?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyeksi perspektif kamera penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 menuju taksiran visual Bab 16. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan S^{n-1} sebagai ruang garis tak berarah padahal S^{n-1} membedakan u dan −u.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir bentuk ruang orbit</h2></summary>
<p><strong>Catatan:</strong> Melatih keterampilan membaca bentuk topologis akhir X / G langsung dari sketsa aksi dan domain fundamental.</p>
  <details>
  <summary><h3>A. Metode potong-dan-rekatkan pada domain fundamental</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur visual tiga langkah untuk menebak bentuk X / G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode batas domain fundamental pada silinder, kerucut, dan bantal.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah: (1) pilih daerah tertutup F terkecil yang menangkap tiap orbit; (2) tandai panah identifikasi pada tepi ∂F yang setara; (3) rekatkan tepi sesuai panah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang orbit ≅ F / (identifikasi batas ∂F).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pastikan interior int(F) benar-benar bebas dari pasangan titik dalam orbit yang sama!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi refleksi Z_2 di S^1, F = setengah lingkaran atas dengan dua ujung yang tidak teridentifikasi → segmen [−1, 1]. Pada aksi rotasi Z_2 di S^1, kedua ujung justru teridentifikasi → S^1! Latihan: gambar F dan identifikasi tepinya untuk aksi (x, y) ↦ (x, −y) pada silinder S^1 × [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode topologi aljabar penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 3.D secara praktis. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merekatkan dua sisi yang tidak teridentifikasi oleh grup.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir dimensi ruang orbit: dim(X) − dim(orbit khas)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus cepat pengurangan dimensi untuk memperkirakan dimensi X / G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kasus orbit berdimensi 0 (diskret) versus orbit berdimensi ≥ 1.</p>
  <h4>Poin bahasan</h4>
  <p>Jika orbit generik (paling umum) berdimensi k, maka ruang orbit memiliki dimensi tepat dim(X) − k.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dim(X / G) ≈ dim(X) − dim(G·x_{generik}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta dim(G·x) = dim(G) − dim(G_x) untuk menghitung dimensi orbit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aksi SO(3) di R^3, orbit generik (di luar asal) berupa bola S^2 berdimensi 2 sehingga dim(R^3 / SO(3)) = 3 − 2 = 1 (sesuai [0, ∞)!). Latihan: taksir dimensi ruang orbit aksi S^1 pada T^3 oleh rotasi satu koordinat (3 − 1 = 2, yakni T^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati bila aksi tak proper (contoh: irasional).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas rumus Bab 8.B ke aksi tak bebas. Sumber: Bredon, G. E. (1972), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan dim(G) langsung tanpa mengurangkan dim(G_x) saat aksi tidak efektif atau tak bebas (pada SO(3) di R^3, dim(G) = 3 tetapi dim(orbit) = 2!).</p>
  </details>
  <details>
  <summary><h3>C. Mengenali munculnya batas dari titik tetap refleksi</h3></summary>
  <p><strong>Catatan:</strong> Membaca langsung apakah X / G berbatas dengan memeriksa apakah terdapat cermin ber-kodimensi 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi sumbu refleksi sebagai calon batas manifold X / G.</p>
  <h4>Poin bahasan</h4>
  <p>Bila elemen g ≠ e bertindak sebagai refleksi terhadap subruang berdimensi n − 1 (kodimensi 1), maka citra himpunan tetap Fix(g) di X / G menjadi dinding batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kodimensi Fix(g) = 1 (refleksi) ⇒ muncul batas ∂(X / G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan kodimensi 2 (rotasi di R^2) yang melipat bidang menjadi kerucut tanpa batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi refleksi Z_2 pada torus T^2 oleh (x, y) ↦ (x, −y) memiliki 2 lingkaran tetap y = 0 dan y = 1/2 sehingga ruang orbitnya adalah silinder berbatas S^1 × [0, 1/2]! Latihan: identifikasi batas pada aksi refleksi (x, y, z) ↦ (x, y, −z) di bola S^2 (ekuator S^1 adalah batas cakram D^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sudut refleksi Coxeter.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4.D dan Bab 9.D. Sumber: Bredon, G. E. (1972), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sumbu rotasi di R^3 menciptakan batas.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali lipatan 'bantal' (pillowcase) dari rotasi 180°</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bentuk S^2 hasil membagi persegi panjang oleh lipatan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara visual bagaimana dua sisi tertutup membentuk permukaan bantal.</p>
  <h4>Poin bahasan</h4>
  <p>Lipat sebuah persegi panjang tertutup sepanjang garis tengahnya dan rekatkan tepi-tepi terbuka sesuai arah panah identifikasi rotasi 180°; kedua muka tertutup membentuk kantong tertutup (homeomorfik dengan S^2!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persegi [0, 1/2] × [0, 1] dengan tepi direkatkan simetris titik tengah → S^2 (pillowcase).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa banyaknya sudut kerucut (4 sudut masing-masing bersudut π) dan hitung karakteristik Euler selulernya (χ = 2!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gambaran pillowcase ini adalah jawaban tepat untuk kajian kasus Bab 18 (kuotien torus oleh involusi σ(x, y) = (−x, −y)). Latihan: verifikasi χ dari domain fundamental persegi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian kasus penuh σ pada T^2 dibahas tuntas di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi visual utama bagi Bab 18. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka 4 sudut kerucut menggagalkan sifat topologis S^2.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan χ dan π_1 sebagai pemeriksa kewajaran tebakan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah tebakan bentuk X / G konsisten dengan rumus Euler dan grup fundamental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyingkirkan tebakan ruang orbit yang salah dengan satu perhitungan cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk aksi bebas grup hingga, wajib berlaku χ(X / G) = χ(X) / |G| dan π_1(X / G) berindeks |G| di atas π_1(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kewajaran: orientabilitas, kekompakan, batas, χ, dan π_1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika hasil tebakanmu untuk T^2 / (Z/2Z bebas) memiliki χ = 2, langsung tahu tebakan itu salah (seharusnya χ = 0 → K atau T^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada involusi bebas T^2 / ⟨τ⟩, karena τ membalik orientasi dan χ = 0, satu-satunya permukaan tertutup yang cocok adalah botol Klein K! Latihan: gunakan uji yang sama bila involusi bebas pada T^2 melestarikan orientasi (hasil: torus T^2!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invarian homologi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju hubungan pola simetri Bab 17. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada tebakan visual tanpa menguji nilai χ atau orientabilitasnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Orbit dan pola</h2></summary>
<p><strong>Catatan:</strong> Mengkaji kaitan estetika dan struktur antara aksi grup, pola geometris berulang, dan ruang orbit.</p>
  <details>
  <summary><h3>A. Grup kisi translasi dan pola periodik 1D (frieze groups)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tujuh pola pita berulang 1D sebagai aksi grup diskret pada pita R × [−1, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan translasi, refleksi vertikal, refleksi horizontal, rotasi 180°, dan glide reflection pada pita.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap pola pita memuat subgrup translasi Z; elemen tambahan membagi silinder (R/Z) × [−1, 1] lebih lanjut menjadi pita Möbius, segmen, atau pita setengah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup pita (frieze): subgrup diskret isometri R × [−1, 1] dengan bagian translasi ≅ Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah pola memiliki (a) cermin vertikal, (b) cermin horizontal, (c) rotasi 180°, atau (d) glide reflection.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pola jejak kaki kiri-kanan bergantian adalah aksi glide reflection (a(x, y) = (x + 1, −y)) yang ruang orbitnya adalah pita Möbius! Latihan: identifikasi simetri pola garis lurus 'HHHHH' (memiliki cermin vertikal, horizontal, dan rotasi 180°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kelengkapan klasifikasi 7 grup frieze.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 14.A dan 15.C dengan pola nyata. Sumber: Bredon, G. E. (1972), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pola jejak kaki kiri-kanan memiliki sumbu cermin horizontal.</p>
  </details>
  <details>
  <summary><h3>B. Konsep ruang orbit dua dimensi dan orbifold bidang</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan notasi ringkas Conway (magic notation) bagi titik sudut dan cermin ruang orbit 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal tiga fitur lokal ruang orbit pola bidang: titik putar (gyration), garis cermin, dan sudut cermin.</p>
  <h4>Poin bahasan</h4>
  <p>Titik putar orde-n menyumbang (1 − 1/n); sudut cermin orde-n menyumbang ½(1 − 1/n). Untuk pola datar Euclid, jumlah totalnya wajib tepat sama dengan χ(permukaan dasar)!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus orbifold datar: χ_orb = χ(X/G) − ∑ (1 − 1/n_i) − ½ ∑ (1 − 1/m_j) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus ini sebagai pembatasan ketat mengapa di bidang datar hanya ada rotasi orde 2, 3, 4, dan 6 (teorema restriksi kristalografi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pola bantal (S^2 dengan 4 titik putar orde 2, yaitu p2): χ_orb = 2 − 4(1 − 1/2) = 2 − 2 = 0! Latihan: periksa S^2 dengan 3 titik putar orde 2, 4, dan 4 (pola p4): 2 − (1/2 + 3/4 + 3/4) = 0!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kelengkapan klasifikasi 17 grup wallpaper.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumus Euler Buku 36 dengan ruang orbit Buku 38. Sumber: Conway, J. H., Burgiel, H., &amp; Goodman-Strauss, C. (2008), The Symmetries of Things, Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/2 pada titik sudut yang berada di tepi garis cermin.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa rotasi orde 5 tidak dapat mengubin bidang secara periodik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan akibat cepat teorema restriksi kristalografi pada aksi grup ruang orbit 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar sederhana bahwa rotasi sudut 2π/5 tidak cocok dengan kisi translasi diskret.</p>
  <h4>Poin bahasan</h4>
  <p>Jika g rotasi sudut θ memelihara kisi translasi v, maka g(v) + g^{-1}(v) = (2 cos θ) v harus anggota kisi sehingga 2 cos θ ∈ Z. Nilai yang mungkin hanya 2 cos θ ∈ {−2, −1, 0, 1, 2} ⇒ orde n ∈ {1, 2, 3, 4, 6}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde rotasi yang kompatibel dengan kisi 2D: {1, 2, 3, 4, 6}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 5, 2 cos(2π/5) = (√5 − 1)/2 ≈ 0,618 ∉ Z sehingga mustahil!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hal ini juga tampak pada pola bola sepak (Buku 36 Bab 15.A) di mana segilima tidak pernah dapat menutup bidang datar sendiri tanpa melengkung menjadi bola. Latihan: uji n = 8 memakai rumus 2 cos(π/4) = √2 ∉ Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuasikristal (Penrose tiling).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali Buku 36 Bab 15.A ke aksi grup. Sumber: Conway, J. H., Burgiel, H., &amp; Goodman-Strauss, C. (2008), The Symmetries of Things, Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan ubin periodik segilima disebabkan oleh masalah bentuk geometri alih-alih hukum aljabar kisi.</p>
  </details>
  <details>
  <summary><h3>D. Ruang orbit pola bola (grup polihedral SO(3) hingga)</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan lima keluarga grup hingga yang beraksi pada bola S^2 dan bentuk ruang orbitnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal Z_n, D_n, T (tetrahedral, orde 12), O (oktahedral, orde 24), dan I (ikosahedral, orde 60).</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh aksi rotasi murni grup hingga pada S^2 menghasilkan ruang orbit S^2 dengan 2 atau 3 titik putar (untuk T: (2, 3, 3); O: (2, 3, 4); I: (2, 3, 5)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ_orb(S^2 / G) = 2 / |G| &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi untuk ikosahedral I: 2 − (1/2 + 2/3 + 4/5) = 2 − 59/30 = 1/30 = 2/60!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simetri rotasi dadu kubus adalah grup oktahedral O berorde 24, dengan 3 jenis sumbu putar (muka orde-4, sudut orde-3, rusuk orde-2). Latihan: verifikasi rumus orbifold bagi grup tetrahedral T (2 − (1/2 + 2/3 + 2/3) = 1/6 = 2/12).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup refleksi penuh polihedral.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas rumus orbifold Bab 17.B ke kelengkungan positif. Sumber: Thurston, W. P. (1979/2002), The Geometry and Topology of Three-Manifolds, Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung orde grup rotasi kubus sebagai 48 (itu termasuk refleksi; rotasi murni berorde 24).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan posisi Buku 38 sebagai penutup Rumpun 08</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan seluruh trilogi Buku 36–38 dalam gambaran besar cabang 13. Topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan pembangunan sel (CW), grup topologis, dan aksi grup.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 34–35 memperkenalkan manifold; Buku 36 merakit ruang dari sel CW; Buku 37 membekali ruang dengan operasi grup kontinu; Buku 38 membiarkan grup membentuk ruang baru lewat orbit dan kuotien.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CW (36) + Grup Topologis (37) + Aksi Grup &amp; Kuotien (38) = Penutup Rumpun 08.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan: kajian kasus Bab 18 akan memakai seluruh alat utama Buku 36, 37, dan 38 sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh sintesis: torus T^2 adalah kompleks CW (1, 2, 1), grup Lie kompak abelian, sekaligus ruang orbit R^2 / Z^2 yang pada Bab 18 akan dibagi oleh aksi pencerminan/involusi. Latihan reflektif: susun satu diagram keterkaitan pendek antara RP^n, S^n, dan Z/2Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membahas cabang 14. Trigonometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terakhir Bab 18. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan istilah 'ruang kuotien subgrup' dengan 'ruang orbit'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus kuotien torus oleh pencerminan</h2></summary>
<p><strong>Catatan:</strong> Sintesis akhir seluruh Buku 38 dan Rumpun 08 dengan membedah tiga involusi Z/2Z berbeda pada torus T^2 = R^2 / Z^2.</p>
  <details>
  <summary><h3>A. Model torus T^2 = R^2 / Z^2 dan tiga involusi Z/2Z alami</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan dengan presisi tiga aksi Z/2Z pada torus untuk dibandingkan secara berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis rumus eksplisit untuk σ_1 (refleksi), σ_2 (rotasi 180°), dan τ (glide/bebas).</p>
  <h4>Poin bahasan</h4>
  <p>Pada titik [x, y] ∈ R^2 / Z^2: (1) σ_1(x, y) = (x, −y) (pencerminan garis y=0, y=1/2); (2) σ_2(x, y) = (−x, −y) (involusi hipereliptik); (3) τ(x, y) = (x + 1/2, −y) (bebas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ_1^2 = σ_2^2 = τ^2 = id_{T^2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa ketiga rumus terdefinisi baik (well-defined) modulo Z^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: σ_1(0,2; 0,3) = (0,2; 0,7) mod Z^2; σ_2(0,2; 0,3) = (0,8; 0,7) mod Z^2. Latihan: uji bahwa σ_1 ∘ σ_2(x, y) = (−x, y) yang merupakan refleksi terhadap sumbu-y.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi matriks SL(2, Z) penuh pada T^2.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4.A, 4.D, dan 7.E dalam satu kajian kasus. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil modulo Z^2 saat mencari titik tetap.</p>
  </details>
  <details>
  <summary><h3>B. Analisis orbit dan titik tetap dari σ_1 (pencerminan) menghasilkan silinder</h3></summary>
  <p><strong>Catatan:</strong> Menentukan seluruh titik tetap, domain fundamental, dan ruang orbit dari pencerminan σ_1(x, y) = (x, −y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan T^2 / ⟨σ_1⟩ ≅ S^1 × [0, 1/2] (silinder berbatas).</p>
  <h4>Poin bahasan</h4>
  <p>Titik tetap σ_1: y ≡ −y mod Z ⇒ 2y ∈ Z ⇒ y = 0 atau y = 1/2 (dua lingkaran sejajar!). Domain fundamental: F = [0, 1] × [0, 1/2] dengan sisi kiri-kanan x=0 dan x=1 disamakan searah (membentuk silinder!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T^2 / ⟨σ_1⟩ ≅ S^1 × [0, 1/2] (manifold berbatas, χ = 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungsi invarian eksplisit f(x, y) = (e^{2πix}, cos(2πy)) dari T^2 ke S^1 × [−1, 1] bersama kekompakan T^2 untuk bukti homeomorfisma penuh!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas silinder {cos(2πy) = ±1} tepat adalah citra dari kedua lingkaran titik tetap y = 0 dan y = 1/2. Latihan: hitung hasil kuotien bila σ_1 diganti pencerminan diagonal σ_d(x, y) = (y, x) (hasil: pita Möbius tertutup!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur diferensial sudut pada batas.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3.B, 4.D, dan 16.C secara terpadu. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan titik tetap y ≡ −y mod Z hanya terdiri dari y = 0 (melupakan y = 1/2!).</p>
  </details>
  <details>
  <summary><h3>C. Analisis orbit dan titik tetap dari σ_2 (rotasi 180°) menghasilkan bola S^2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pembentukan permukaan 'pillowcase' (bola S^2) dari involusi σ_2(x, y) = (−x, −y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan 4 titik tetap σ_2 dan mengidentifikasi ruang orbit T^2 / ⟨σ_2⟩ ≅ S^2.</p>
  <h4>Poin bahasan</h4>
  <p>Titik tetap σ_2: 2x ∈ Z dan 2y ∈ Z ⇒ tepat 4 titik: (0, 0), (1/2, 0), (0, 1/2), (1/2, 1/2). Domain fundamental: F = [0, 1] × [0, 1/2] dengan sisi bawah (x, 0) ~ (1−x, 0), sisi atas (x, 1/2) ~ (1−x, 1/2), dan sisi samping (0, y) ~ (1, y).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T^2 / ⟨σ_2⟩ ≅ S^2 (pillowcase dengan 4 sudut kerucut orde-2; χ_top = 2, χ_orb = 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lipat persegi F sepanjang x = 1/2 lalu rekatkan seluruh tepi yang berhadapan sesuai panah → kantong tertutup 2-muka homeomorfik dengan S^2!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi 2-ke-1 dari torus (kurva eliptik) ke S^2 (bola Riemann) oleh fungsi ℘ Weierstrass persis merupakan peta kuotien ini dengan 4 titik cabang! Latihan: verifikasi rumus orbifold 2 − 4(1 − 1/2) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi eliptik Weierstrass secara analitis.</p>
  <h4>Keterkaitan</h4>
  <p>Menggenapi Bab 16.D dan 17.B. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa 3 titik tetap lainnya (1/2, 0), (0, 1/2), dan (1/2, 1/2) selain (0, 0).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan menyeluruh ketiga kuotien: silinder, bola S^2, dan botol Klein</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan hasil σ_1, σ_2, dan τ berdampingan dalam satu sintesis akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jumlah titik tetap, batas, orientabilitas, χ_top, dan π_1 ketiga hasil kuotien.</p>
  <h4>Poin bahasan</h4>
  <p>σ_1 (refleksi): 2 lingkaran tetap → Silinder S^1 × I (berbatas, orientabel, χ=0, π_1=Z). σ_2 (rotasi 180°): 4 titik tetap → Bola S^2 (tanpa batas, orientabel, χ=2, π_1=0). τ (bebas): 0 titik tetap → Botol Klein K (tanpa batas, non-orientabel, χ=0, π_1 tak abelian).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga aksi Z/2Z pada ruang sama (T^2) ⇒ tiga topologi ruang orbit berbeda total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan betapa besar pengaruh struktur titik tetap terhadap topologi global hasil kuotien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hanya τ yang memenuhi rumus bebas χ(T^2/⟨τ⟩) = χ(T^2)/2 = 0 dan 1 → Z^2 → π_1(K) → Z/2Z → 1. Latihan: cek bahwa σ_1 dan σ_2 keduanya melanggar rumus χ/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas involusi berordo ≥ 3 pada T^2.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh pelajaran Bab 7, 8, 9, 10, dan 16. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua aksi dari grup sama (Z/2Z) pada ruang sama (T^2) harus memberi ruang orbit yang serupa.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Buku 38 dan penutup cabang 13. Topologi</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh rangkaian Buku 38 serta mengakhiri perjalanan 38 buku pada cabang 13. Topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum benang merah akhir dari ruang metrik (Buku 01) hingga ruang orbit aksi grup (Buku 38).</p>
  <h4>Poin bahasan</h4>
  <p>Tiga prinsip inti Buku 38: (1) sifat terbuka π: X → X/G berlaku universal; (2) kekompakan G atau aksi proper menjamin sifat Hausdorff X/G; (3) kebebasan aksi menjamin tidak adanya singularitas lokal dan membuka jalan bagi teorema π_1 serta χ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akhir cabang 13. Topologi (Rumpun 01–08) → transisi menuju cabang 14. Trigonometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa Bab 11.E sebagai panduan saat menerapkan aksi grup di bidang geometri, fisika, atau analisis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penutup: proyeksi bola Bloch (CP^1), ruang proyeksi real (RP^n), torus (T^n), botol Klein (K), dan pillowcase (S^2) semuanya lahir dari satu bahasa tunggal: aksi grup kontinu dan ruang orbit! Latihan reflektif akhir: rangkum perbedaan antara kuotien X/A (Buku 36), G/H (Buku 37), dan X/G (Buku 38).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai memasuki materi sudut dan fungsi cabang 14. Trigonometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh Buku 38 dan cabang 13. Topologi. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan aksi diskret covering space dengan aksi grup kompak berdimensi positif.</p>
  </details>
</details>
