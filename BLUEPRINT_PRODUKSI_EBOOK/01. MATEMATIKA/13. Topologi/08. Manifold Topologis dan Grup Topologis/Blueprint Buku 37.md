<h1>Grup Topologis: Kontinuitas dan Operasi</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Bidang:</strong> 01. Matematika | <strong>Cabang:</strong> 13. Topologi | <strong>Rumpun:</strong> 08. Manifold Topologis dan Grup Topologis</p>
<p><strong>Batas Cakupan:</strong> grup topologis, kekontinuan operasi perkalian dan inversi, persekitaran identitas, subgrup dan kuotien topologis, homomorfisma kontinu, grup kompak, serta contoh grup Lie dari sisi ke-manifold-an; aljabar Lie menjadi milik cabang Aljabar Buku 30, teori grup abstrak menjadi milik cabang Aljabar Buku 12–16, simetri bidang menjadi milik Geometri Buku 19, dan definisi manifold menjadi milik Buku 34.</p>
<p><strong>Rujukan Primer:</strong> Folland, G. B. (2016). <em>A Course in Abstract Harmonic Analysis</em> (Ed. 2). CRC Press (Bab 2); Lee, J. M. (2011). <em>Introduction to Topological Manifolds</em> (Ed. 2). Springer (Bab 3 &amp; 7); Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall (Bab 2 §22).</p>

<details>
<summary><h2>Bab 1: Gagasan grup topologis</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan penyatuan struktur aljabar (grup) dan struktur ruang (topologi) melalui aksioma kontinuitas.</p>
  <details>
  <summary><h3>A. Definisi grup topologis (G, ·, T)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan dua operasi wajib yang harus kontinu pada grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis definisi eksak grup topologis dengan topologi produk pada G × G.</p>
  <h4>Poin bahasan</h4>
  <p>G adalah himpunan dengan struktur grup dan topologi T sehingga (1) perkalian m: G × G → G, (g, h) ↦ gh kontinu; dan (2) inversi i: G → G, g ↦ g^{-1} kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m: G × G → G kontinu ∧ i: G → G kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan konvensi: sebagian pustaka menambahkan syarat Hausdorff (T_2), namun buku ini mengikuti Folland/Munkres yang memisahkannya sebagai sifat eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (R, +) dengan topologi biasa memiliki m(x, y) = x + y dan i(x) = −x yang keduanya kontinu. Latihan: periksa apakah sembarang grup dengan topologi diskret selalu menjadi grup topologis (ya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang aksioma grup asosiatif/identitas (Aljabar Buku 12–16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh Buku 37. Sumber: Folland, G. B. (2016), A Course in Abstract Harmonic Analysis (Ed. 2), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa kontinuitas masing-masing variabel secara terpisah (separately continuous) tanpa memeriksa kontinuitas bersama di G × G.</p>
  </details>
  <details>
  <summary><h3>B. Aksioma tunggal ekuivalen: μ(g, h) = g h^{-1}</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan dua syarat kontinuitas menjadi satu fungsi gabungan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kontinuitas m dan i setara dengan kontinuitas μ: G × G → G, (g, h) ↦ gh^{-1}.</p>
  <h4>Poin bahasan</h4>
  <p>Jika m dan i kontinu, maka μ = m ∘ (id × i) kontinu. Sebaliknya, jika μ kontinu, maka i(h) = μ(e, h) kontinu dan m(g, h) = μ(g, i(h)) kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(m ∧ i kontinu) ⇔ (μ(g, h) = gh^{-1} kontinu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan μ untuk memotong separuh pekerjaan saat memverifikasi grup topologis baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (R^*, ·), μ(x, y) = x / y kontinu di R^* × R^* sehingga R^* langsung menjadi grup topologis. Latihan: verifikasi rumus μ(A, B) = A B^{-1} pada grup matriks GL(n, R).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma seragam (uniformity).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke Bab 3. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada grup tak abelian μ(g, h) = gh^{-1} sama dengan h^{-1}g.</p>
  </details>
  <details>
  <summary><h3>C. Homeomorfisma translasi kiri, translasi kanan, dan konjugasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat homogenitas penuh grup topologis: setiap titik tampak sama seperti identitas e.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa L_a(x) = ax, R_a(x) = xa, dan c_a(x) = axa^{-1} seluruhnya homeomorfisma G → G.</p>
  <h4>Poin bahasan</h4>
  <p>L_a kontinu karena merupakan pembatasan m pada {a} × G; inversnya adalah L_{a^{-1}} yang juga kontinu. Hal serupa berlaku bagi R_a dan inversi i(x) = x^{-1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_a, R_a, c_a, i ∈ Homeo(G) untuk semua a ∈ G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memindahkan sifat lokal dari titik g ke identitas e, terapkan homeomorfisma L_{g^{-1}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (R, +), L_a(x) = x + a menggeser interval (−ε, ε) menjadi (a − ε, a + ε). Latihan: buktikan bahwa jika U terbuka di G dan S sembarang subhimpunan G, maka SU dan US keduanya terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur berkas vektor translasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat bukti terpenting pada Bab 4 dan Bab 6. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan translasi kiri aU dan translasi kanan Ua pada grup tak abelian.</p>
  </details>
  <details>
  <summary><h3>D. Homogenitas ruang dan implikasinya bagi topologi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa seluruh sifat lokal di grup topologis cukup diperiksa di satu titik identitas e.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi sifat-sifat yang otomatis seragam di seluruh G.</p>
  <h4>Poin bahasan</h4>
  <p>G adalah ruang homogen: untuk setiap g, h ∈ G terdapat homeomorfisma L_{hg^{-1}} yang mengirim g ke h; akibatnya G first-countable ⇔ first-countable di e, lokal kompak ⇔ lokal kompak di e.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ g, h ∈ G, ∃ Φ ∈ Homeo(G) : Φ(g) = h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu reduksi masalah sifat lokal (keterhubungan lokal, kekompakan lokal, basis lingkungan) ke titik e.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grup topologis tidak mungkin memiliki tepat satu titik terisolasi; bila {e} terbuka, maka setiap {g} = g{e} terbuka sehingga G diskret. Latihan: buktikan G bersifat T_0 ⇒ G otomatis T_1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang homogen umum G/H selain catatan singkat (Buku 38).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci penyederhanaan Bab 4. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan suatu grup topologis lokal kompak pada setiap titik terpisah alih-alih di e saja.</p>
  </details>
  <details>
  <summary><h3>E. Topologi ekstrem: diskret dan indiskret</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa dua topologi trivial yang selalu cocok dengan sembarang struktur grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan sifat separasi dan kekompakan pada (G, T_diskret) dan (G, T_indiskret).</p>
  <h4>Poin bahasan</h4>
  <p>Pada T_diskret, semua fungsi kontinu sehingga G selalu grup topologis Hausdorff lokal kompak; pada T_indiskret, prapeta G = G × G dan prapeta ∅ = ∅ sehingga selalu grup topologis namun tidak Hausdorff (jika |G| ≥ 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap grup abstrak memiliki minimal 2 topologi grup: diskret dan indiskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan grup diskret untuk contoh T_2 sederhana dan grup indiskret untuk contoh penyangkal non-T_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grup hingga G dengan T_diskret kompak dan Hausdorff, sedangkan Z dengan T_indiskret kompak namun gagal T_0. Latihan: tunjukkan setiap grup hingga yang T_1 pasti berpola topologi diskret.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi profinit pada Bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 sebelum katalog contoh utama Bab 2. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira topologi kofinit pada grup tak hingga selalu membentuk grup topologis (gagal pada perkalian bersama; dibahas di Bab 3).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Contoh grup topologis</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan katalog utama grup topologis aditif, multiplikatif, matriks, hingga ruang fungsi.</p>
  <details>
  <summary><h3>A. Grup aditif (R^n, +), (Q, +), dan (Z, +)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh paling dasar grup topologis abelian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat kekompakan, keterhubungan, dan keterbukaan subgrup pada ketiga ruang.</p>
  <h4>Poin bahasan</h4>
  <p>(R^n, +) terhubung, lokal kompak, tak kompak. (Q, +) tak terhubung, tak lokal kompak, padat di R. (Z, +) diskret, lokal kompak, subgrup tertutup di R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R^n, Q, Z merupakan grup topologis di bawah penjumlahan biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat subruang terhadap (R^n, +) untuk memverifikasi kekontinuan operasi di Q dan Z dengan instan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih x − y kontinu di R^n × R^n sehingga otomatis kontinu di Q × Q dan Z × Z. Latihan: apakah himpunan irasional R \ Q tertutup terhadap penjumlahan? (Tidak, bukan subgrup).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian topologis (completion).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keluarga pembanding bagi tabel Bab 11. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Q adalah grup topologis lokal kompak karena merupakan subgrup R.</p>
  </details>
  <details>
  <summary><h3>B. Grup multiplikatif (R^*, ·), (R_+, ·), dan (C^*, ·)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan grup perkalian real dan kompleks sebagai ruang tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa keterhubungan dan dekomposisi produk ketiga grup.</p>
  <h4>Poin bahasan</h4>
  <p>R^* = R \ {0} punya 2 komponen ({−1, 1} × R_+); R_+ = (0, ∞) terhubung dan isomorfik topologis dengan (R, +) melalui exp/ln; C^* = C \ {0} terhubung dan isomorfik topologis dengan S^1 × R_+.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R^* ≅ Z/2Z × R; C^* ≅ S^1 × R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bentuk polar z = r e^{iθ} untuk memisahkan komponen kompak S^1 dari komponen tak kompak R_+.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: logaritma natural ln: (R_+, ·) → (R, +) adalah isomorfisma grup topologis. Latihan: buktikan R^* tidak isomorfik topologis dengan C^* (banyaknya komponen: 2 vs 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kompleks pada C^*.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat keterhubungan Buku 11 dengan grup topologis. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyertakan 0 ke dalam grup multiplikatif.</p>
  </details>
  <details>
  <summary><h3>C. Grup lingkaran S^1 dan torus T^n = (S^1)^n</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan contoh utama grup topologis kompak abelian terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan struktur grup perkalian bilangan kompleks satuan pada S^1.</p>
  <h4>Poin bahasan</h4>
  <p>S^1 = {z ∈ C : |z| = 1} di bawah perkalian kompleks e^{iθ_1} · e^{iθ_2} = e^{i(θ_1 + θ_2)}; inversnya adalah konjugat kompleks z^{-1} = z̄. Torus T^n = S^1 × ... × S^1 adalah produk berhingga grup topologis kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 ≅ (R/Z, +); T^n ≅ (R^n/Z^n, +).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta eksponensial e(t) = e^{2πit} untuk melihat kesetaraan S^1 dengan kuotien R/Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^1, invers e^{iπ/3} adalah e^{-iπ/3} = 1/2 − i√3/2. Latihan: buktikan T^2 adalah grup topologis kompak abelian terhubung berdimensi 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian kasus mendalam S^1 dirinci pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Bab 6, 8, dan 18. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S^2 juga dapat diberi struktur grup topologis (salah — teorema bola berbulu / Hopf).</p>
  </details>
  <details>
  <summary><h3>D. Grup matriks GL(n, R), GL(n, C), dan SL(n, R)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh utama grup topologis tak abelian berdimensi hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kontinuitas perkalian dan inversi matriks memakai rumus polinom dan kofaktor.</p>
  <h4>Poin bahasan</h4>
  <p>Entri AB adalah polinomial dalam entri A dan B sehingga kontinu; entri A^{-1} = adj(A)/det(A) adalah fungsi rasional dengan penyebut det(A) ≠ 0 sehingga kontinu di GL(n, R).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GL(n, R) = {A ∈ M_n(R) : det(A) ≠ 0} ⊂ R^{n^2} (subruang terbuka).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk SL(n, R) = det^{-1}({1}), cukup gunakan sifat subgrup tertutup dari GL(n, R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: GL(2, R) berdimensi 4 dengan dua komponen (det &gt; 0 dan det &lt; 0), sedangkan SL(2, R) berdimensi 3 dan terhubung. Latihan: tunjukkan bahwa grup matriks segitiga atas tak singular membentuk subgrup tertutup di GL(n, R).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur aljabar Lie gl(n, R) (Aljabar Buku 30).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan utama Bab 9 (grup Lie). Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan kontinuitas inversi di seluruh M_n(R) (tidak terdefinisi bila det(A) = 0).</p>
  </details>
  <details>
  <summary><h3>E. Grup ortogonal O(n), SO(n), dan uniter U(n), SU(n)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keluarga grup matriks kompak klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kekompakan O(n) dan U(n) menggunakan teorema Heine–Borel.</p>
  <h4>Poin bahasan</h4>
  <p>O(n) = {A ∈ GL(n, R) : A^T A = I} tertutup (prapeta {I} di bawah peta kontinu A ↦ A^T A) dan terbatas (norma Frobenius ∥A∥_F = √n) sehingga kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>O(n) kompak (2 komponen); SO(n) = O(n) ∩ det^{-1}({1}) kompak terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ketertutupan lewat persamaan matriks kontinu dan keterbatasan lewat norma kolom/baris sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SO(2) homeomorfik dan isomorfik grup topologis dengan S^1 melalui matriks rotasi R(θ); SU(2) homeomorfik dengan S^3. Latihan: buktikan setiap matriks di U(n) memiliki ∥A∥_F = √n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi grup kompak (Peter–Weyl).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh pokok Bab 8 dan Bab 18. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira O(n) terhubung (terputus menjadi det = +1 dan det = −1).</p>
  </details>
  <details>
  <summary><h3>F. Bilangan p-adik (Q_p, +) dan grup kuaternion satuan S^3</h3></summary>
  <p><strong>Catatan:</strong> Memperluas wawasan contoh ke grup non-Euclid dan kuaternion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan Z_p (kompak terputus total) dan S^3 = Sp(1) (kompak terhubung tak abelian).</p>
  <h4>Poin bahasan</h4>
  <p>Kuaternion satuan q = a + bi + cj + dk dengan a^2+b^2+c^2+d^2 = 1 membentuk grup topologis tak abelian pada S^3. Sementara Z_p (bilangan bulat p-adik) adalah grup topologis kompak metrisabel terputus total.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^3 ≅ SU(2) (grup topologis pada bola 3D).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan invers q^{-1} = q̄ / ∥q∥^2 = q̄ pada S^3 untuk memastikan kontinuitas inversi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^3, ij = k ≠ −k = ji sehingga tak abelian. Latihan: buktikan S^1 tertanam sebagai subgrup tertutup di S^3 melalui z = a + bi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika penuh medan p-adik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan memperlihatkan variasi luar biasa grup topologis. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap grup topologis pada bola S^n harus abelian (salah pada S^3).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Memeriksa kekontinuan operasi</h2></summary>
<p><strong>Catatan:</strong> Melatih metode teknis untuk memverifikasi apakah pasangan (G, T) benar-benar membentuk grup topologis.</p>
  <details>
  <summary><h3>A. Uji kontinuitas dengan barisan/net dan basis persekitaran e</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria lokal di identitas e untuk memastikan kontinuitas m dan i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kriteria lingkungan U · U ⊆ V dan U^{-1} ⊆ V.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk grup metrisabel, m kontinu ⇔ (x_n → x ∧ y_n → y ⇒ x_n y_n → xy). Secara umum: untuk setiap lingkungan terbuka V memuat gh, terdapat U_1 memuat g dan U_2 memuat h sehingga U_1 U_2 ⊆ V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di e: ∀ W lingkungan e, ∃ U lingkungan e sehingga U U^{-1} ⊆ W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kontinuitas m dan i pada titik (e, e) dan e saja, lalu periksa kekontinuan translasi kiri/kanan serta konjugasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (R, +), untuk W = (−ε, ε), pilih U = (−ε/2, ε/2) sehingga U − U = (−ε, ε) ⊆ W. Latihan: lakukan uji U − U ⊆ W pada ruang bernorma (V, ∥·∥).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori filter atau struktur seragam secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.B langsung ke sifat lokal Bab 4. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kontinuitas m dan i di titik (e, e) saja sudah cukup tanpa memeriksa kontinuitas translasi dan konjugasi.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa produk langsung G × H dan produk tak hingga ∏ G_α</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa produk Kartesius grup topologis dengan topologi produk selalu menjadi grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kontinuitas operasi komponen demi komponen pada topologi produk.</p>
  <h4>Poin bahasan</h4>
  <p>Peta perkalian dan inversi pada ∏ G_α bekerja per koordinat: (g_α)(h_α) = (g_α h_α) dan (g_α)^{-1} = (g_α^{-1}). Oleh sifat universal topologi produk, keduanya kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∏_α G_α (topologi produk) adalah grup topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup periksa bahwa proyeksi π_α ∘ m = m_α ∘ (π_α × π_α) kontinu untuk setiap α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus tak hingga T^ω = ∏_{n=1}^∞ S^1 adalah grup topologis kompak abelian terhubung. Latihan: buktikan bahwa produk dua grup topologis Hausdorff tetap Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi kotak pada produk tak hingga diuji sebagai contoh penyangkal di Bab 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai kembali sifat universal produk Buku 08. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira topologi kotak pada R^ω selalu membuat (R^ω, +) cocok dengan argumen proyeksi (pada penjumlahan masih grup topologis, tetapi perkalian skalar gagal kontinu).</p>
  </details>
  <details>
  <summary><h3>C. Uji subgrup dan topologi subruang</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hasil sederhana bahwa setiap subgrup H ≤ G dengan topologi subruang adalah grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kontinuitas pembatasan m|_{H × H} dan i|_H.</p>
  <h4>Poin bahasan</h4>
  <p>Jika H ⊆ G subgrup, maka topologi subruang pada H × H dari G × G sama dengan topologi produk T_H × T_H; pembatasan peta kontinu m dan i tetap kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H ≤ G ⇒ (H, T_H) grup topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup periksa aksioma subgrup (tertutup terhadap ab^{-1}) untuk mengonfirmasi H mewarisi status grup topologis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grup rotasi SO(3) adalah subgrup dari GL(3, R) sehingga otomatis menjadi grup topologis. Latihan: buktikan himpunan matriks diagonal tak singular adalah grup topologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat ketertutupan subgrup dibahas terpisah di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan Bab 5. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa H tertutup terhadap invers (bukan sekadar monoid).</p>
  </details>
  <details>
  <summary><h3>D. Contoh gagal: garis Sorgenfrey (R_ℓ, +)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa memperhalus topologi R menjadi basis [a, b) merusak kontinuitas inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan i(x) = −x gagal kontinu pada R_ℓ.</p>
  <h4>Poin bahasan</h4>
  <p>Pilih himpunan terbuka U = [0, 1) di R_ℓ; prapetanya di bawah inversi i(x) = −x adalah i^{-1}([0, 1)) = (−1, 0], yang TIDAK terbuka di R_ℓ (titik 0 tidak memiliki lingkungan [0, ε) ⊆ (−1, 0]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(R_ℓ, +) BUKAN grup topologis (i gagal kontinu, walau + tetap kontinu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa inversi i secara terpisah bila topologi tidak simetris terhadap 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (R_ℓ, +), penjumlahan m(x, y) = x + y masih kontinu karena [x, x+ε/2) + [y, y+ε/2) ⊆ [x+y, x+y+ε), tetapi inversi hancur. Latihan: uji apakah (R, +) dengan topologi sinar atas (a, ∞) membentuk grup topologis (tidak, i gagal kontinu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas semigrup topologis secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh penyangkal favorit terhadap anggapan 'penjumlahan kontinu sudah cukup'. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa setelah membuktikan m kontinu dan lupa memeriksa inversi i.</p>
  </details>
  <details>
  <summary><h3>E. Contoh gagal: topologi kofinit pada (Z, +)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa topologi simetris (inversi kontinu) pun dapat gagal pada kontinuitas perkalian bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan m(x, y) = x + y gagal kontinu pada (Z, T_kofinit).</p>
  <h4>Poin bahasan</h4>
  <p>Di (Z, T_kofinit), inversi i(x) = −x kontinu dan setiap translasi x ↦ x + a kontinu. Namun himpunan U = Z \ {0} terbuka; prapetanya m^{-1}(Z \ {0}) = {(x, y) : x + y ≠ 0} memiliki komplemen {(x, −x) : x ∈ Z} yang tidak tertutup di topologi produk T_kofinit × T_kofinit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(Z, T_kofinit) adalah grup semitopologis, BUKAN grup topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mematahkan kontinuitas bersama m, tunjukkan komplemen m^{-1}(U) tidak termuat dalam gabungan berhingga kotak tertutup (baris/kolom).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (Z, T_kofinit), m^{-1}({0}) = {(x, −x)} adalah diagonal terbalik yang gagal tertutup di produk topologi kofinit. Latihan: periksa apakah topologi kofinit pada grup hingga membentuk grup topologis (ya, karena sama dengan diskret).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Ellis (grup semitopologis kompak Hausdorff).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan memperlihatkan pentingnya uji bersama di G × G. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kontinuitas di masing-masing variabel (separately continuous) otomatis menjamin kontinuitas bersama (jointly continuous).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sifat persekitaran identitas</h2></summary>
<p><strong>Catatan:</strong> Mempelajari struktur lokal lingkungan sekitar elemen identitas e yang mengendalikan seluruh geometri global grup topologis.</p>
  <details>
  <summary><h3>A. Lingkungan simetris (U = U^{-1}) di sekitar identitas e</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keberadaan basis lingkungan terbuka yang kebal terhadap inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi lingkungan simetris dari sembarang lingkungan terbuka V memuat e.</p>
  <h4>Poin bahasan</h4>
  <p>Jika V lingkungan terbuka memuat e, maka V^{-1} = i(V) juga terbuka memuat e; bentuk U = V ∩ V^{-1}, maka U terbuka, e ∈ U, U ⊆ V, dan U^{-1} = U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ V ∋ e terbuka, ∃ U = V ∩ V^{-1} terbuka simetris dengan e ∈ U ⊆ V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu awali argumen lokal di grup topologis dengan mengganti lingkungan awal memakai U = V ∩ V^{-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (R, +), dari V = (−1, 3) diperoleh U = (−1, 3) ∩ (−3, 1) = (−1, 1) yang simetris. Latihan: hitung lingkungan simetris dari (1/2, 4) di (R_+, ·) (hasil: (1/2, 2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma metrik invariansi kiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik standar pertama di Bab 4. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai gabungan V ∪ V^{-1} alih-alih irisan (gabungan tidak menjamin U ⊆ V).</p>
  </details>
  <details>
  <summary><h3>B. Akar kuadrat lingkungan: eksistensi U dengan U^2 ⊆ V</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap lingkungan e memuat lingkungan lebih kecil yang hasil kalinya tetap di dalam V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan kontinuitas perkalian di (e, e) untuk membagi lingkungan.</p>
  <h4>Poin bahasan</h4>
  <p>Karena m(e, e) = e ∈ V dan m kontinu, terdapat lingkungan terbuka U_1, U_2 memuat e dengan U_1 U_2 ⊆ V; ambil U = U_1 ∩ U_2 (dan simetrisasi U ∩ U^{-1}) sehingga UU ⊆ V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ V ∋ e, ∃ U ∋ e simetris terbuka dengan U^2 ⊆ V (dan induktif U^n ⊆ V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan U^2 ⊆ V untuk membuktikan sifat separasi (Hausdorff dan reguler) tanpa memakai jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (R, +), untuk V = (−ε, ε), ambil U = (−ε/2, ε/2) sehingga U + U = (−ε, ε). Latihan: carilah U simetris pada (R_+, ·) sehingga U^2 ⊆ (1/4, 4) (hasil: (1/2, 2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Birkhoff–Kakutani secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bukti langsung Bab 4.C. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyimetrisasi U bila argumen selanjutnya membutuhkan U U^{-1} ⊆ V.</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalensi aksioma pemisahan: T_0 ⇒ T_1 ⇒ T_2 ⇒ T_3</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keajaiban topologis bahwa pada grup topologis, T_0 otomatis mengangkat ruang hingga reguler (T_3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa grup topologis T_1 selalu Hausdorff (T_2).</p>
  <h4>Poin bahasan</h4>
  <p>Ambil x ≠ y sehingga xy^{-1} ≠ e; karena T_1, G \ {xy^{-1}} adalah lingkungan terbuka e; pilih U simetris terbuka memuat e dengan U^2 ⊆ G \ {xy^{-1}}. Maka Ux dan Uy adalah lingkungan terbuka x dan y yang saling lepas!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G grup topologis: T_0 ⇔ T_1 ⇔ T_2 ⇔ T_3 (bahkan Tychonoff / T_{3½}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti disjoin: jika z ∈ Ux ∩ Uy, maka z = u_1 x = u_2 y ⇒ xy^{-1} = u_1^{-1} u_2 ∈ U^{-1} U = U^2, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grup topologis yang gagal T_2 pasti juga gagal T_0 (contoh: topologi indiskret pada |G| ≥ 2). Latihan: buktikan cl({e}) adalah subgrup tertutup normal dari G dan G/cl({e}) selalu Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti T_2 ⇒ T_{3½} (Pontryagin) hanya disinggung sebagai hasil klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan drastis grup topologis dari ruang topologi umum. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ada grup topologis yang T_1 tetapi tidak T_2 (seperti topologi kofinit — mustahil di grup topologis).</p>
  </details>
  <details>
  <summary><h3>D. Rumus penutup subhimpunan cl(A) = ⋂_{U ∋ e} AU</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penutup himpunan A langsung memakai seluruh lingkungan terbuka e.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa x ∈ cl(A) jika dan hanya jika xU ∩ A ≠ ∅ untuk semua U lingkungan terbuka e.</p>
  <h4>Poin bahasan</h4>
  <p>x ∈ cl(A) ⇔ ∀ U ∋ e terbuka, xU^{-1} ∩ A ≠ ∅ ⇔ x ∈ AU; karena U dapat diganti simetris, cl(A) = ⋂_{U ∋ e} AU = ⋂_{U ∋ e} UA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cl(A) = ⋂_{U ∈ N(e)} AU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus ini untuk membuktikan sifat penutup subgrup H (Bab 5.A) dan sifat normalitas cl(H).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (R, +), untuk A = (0, 1), cl(A) = ⋂_{ε &gt; 0} (−ε, 1 + ε) = [0, 1]. Latihan: gunakan rumus ini untuk membuktikan setiap grup topologis bersifat reguler (T_3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran Haar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 5. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa irisan ini adalah irisan atas SEMUA lingkungan terbuka e, bukan hanya satu U.</p>
  </details>
  <details>
  <summary><h3>E. Sifat lingkungan kompak pada grup lokal kompak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bagaimana satu lingkungan kompak K ∋ e menghasilkan basis lingkungan kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa grup lokal kompak Hausdorff memiliki penutup lingkungan kompak di dalam tiap U terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Pada grup Hausdorff lokal kompak, setiap titik punya lingkungan terbuka V dengan cl(V) kompak; lewat homogenitas translasi, setiap g ∈ G memiliki basis lingkungan kompak gK.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G grup T_2 lokal kompak ⇔ ∃ K kompak memuat lingkungan terbuka e.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Banyak teorema analisis harmonis (ukuran Haar, dualitas Pontryagin) memakai grup Hausdorff lokal kompak (LCA).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R^n, T^n, GL(n, R), dan Z_p seluruhnya lokal kompak Hausdorff; sedangkan Q dan ruang Hilbert berdimensi tak hingga tidak lokal kompak. Latihan: buktikan bahwa jika G lokal kompak, maka G = ⋃ K_n bila G juga σ-kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi integral Haar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 menuju sifat subgrup Bab 5. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat 'kompak' sama dengan 'lokal kompak'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Subgrup dan subruang</h2></summary>
<p><strong>Catatan:</strong> Mempelajari interaksi antara struktur aljabar subgrup dan sifat topologis (terbuka, tertutup, diskret, padat).</p>
  <details>
  <summary><h3>A. Penutup subgrup (dan subgrup normal) tetap berupa subgrup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kestabilan struktur aljabar terhadap operasi penutup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika H ≤ G, maka cl(H) ≤ G (dan normal bila H normal).</p>
  <h4>Poin bahasan</h4>
  <p>Karena μ(x, y) = xy^{-1} kontinu dan μ(H × H) ⊆ H, maka μ(cl(H) × cl(H)) = μ(cl(H × H)) ⊆ cl(μ(H × H)) ⊆ cl(H).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H ≤ G ⇒ cl(H) ≤ G; H ⊴ G ⇒ cl(H) ⊴ G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen serupa dengan konjugasi c_a(H) = H ⇒ c_a(cl(H)) ⊆ cl(H) untuk membuktikan normalitas penutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penutup dari subgrup Q ≤ R adalah seluruh R; penutup dari subgrup Z + √2 Z ≤ R juga R. Latihan: buktikan bahwa pusat Z(G) = {g ∈ G : gx = xg ∀ x} selalu tertutup bila G Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema kepadatan Kronecker penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 1.B dan Bab 4.D. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira interior int(H) suatu subgrup juga otomatis membentuk subgrup (salah bila e ∉ int(H)).</p>
  </details>
  <details>
  <summary><h3>B. Setiap subgrup terbuka otomatis tertutup (klopen)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat klasik paling mengejutkan mengenai subgrup terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan bukti dua baris memakai dekomposisi koset.</p>
  <h4>Poin bahasan</h4>
  <p>Jika H ≤ G terbuka, maka setiap koset gH = L_g(H) terbuka; komplemen G \ H = ⋃_{g ∉ H} gH adalah gabungan himpunan terbuka sehingga terbuka, akibatnya H tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H ≤ G ∧ H terbuka ⇒ H tertutup (klopen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat ini untuk menunjukkan bahwa bila G terhubung, satu-satunya subgrup terbuka adalah G sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam GL(n, R), GL^+(n, R) adalah subgrup terbuka sekaligus tertutup. Latihan: buktikan bahwa subgrup H terbuka ⇔ int(H) ≠ ∅.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebalikannya (subgrup tertutup tidak selalu terbuka, misalnya Z ⊂ R).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori koset dengan sifat klopen Buku 11. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap subgrup tertutup (seperti {0} atau Z di R) otomatis terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Komponen identitas G_0 sebagai subgrup tertutup normal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa komponen terhubung yang memuat identitas e mewarisi struktur grup normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan G_0 adalah subgrup tertutup normal dari G.</p>
  <h4>Poin bahasan</h4>
  <p>G_0 terhubung memuat e; untuk a, b ∈ G_0, himpunan a G_0^{-1} terhubung dan memuat e (saat dipilih a ∈ G_0), sehingga a G_0^{-1} ⊆ G_0. Ketertutupan mengikuti Buku 11 Bab 7.C. Normalitas karena c_g(G_0) terhubung memuat e.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_0 = C(e) adalah subgrup tertutup normal di G; G / G_0 terputus total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Semua komponen lain di G adalah koset g G_0 (hasil homeomorfisma translasi kiri).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada GL(n, R), G_0 = GL^+(n, R) (determinan positif) dan G / G_0 ≅ Z/2Z. Latihan: tentukan komponen identitas bagi O(n) (hasil: SO(n)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup Lie terhubung sederhana (universal cover).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan komponen Buku 11 dengan struktur grup. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira G_0 selalu terbuka (pada grup terputus total seperti Q, G_0 = {0} tidak terbuka).</p>
  </details>
  <details>
  <summary><h3>D. Subgrup diskret selalu tertutup (bila G Hausdorff)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa subgrup diskret H tidak dapat memiliki titik limit di luar dirinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan lingkungan U^2 ⊆ V yang tidak memuat titik lain dari H.</p>
  <h4>Poin bahasan</h4>
  <p>Karena H diskret, ada lingkungan terbuka V memuat e sehingga V ∩ H = {e}; pilih U simetris terbuka dengan U^2 ⊆ V. Untuk sembarang x ∈ G, lingkungan xU hanya memuat paling banyak 1 titik dari H (jika h_1, h_2 ∈ xU ∩ H, maka h_1^{-1} h_2 ∈ U^2 ∩ H = {e} ⇒ h_1 = h_2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G Hausdorff ∧ H ≤ G diskret ⇒ H tertutup di G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat ini memastikan kuotien G / H selalu Hausdorff apabila H diskret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z adalah subgrup diskret dari R sehingga tertutup; SL(n, Z) adalah subgrup diskret tertutup dari SL(n, R). Latihan: buktikan setiap grup hingga di dalam grup Hausdorff selalu diskret dan tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lattice diskret dan volume kofinit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat penting bagi Bab 6 dan Buku 38. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sembarang himpunan diskret (bukan subgrup) di R selalu tertutup (salah pada {1/n : n ≥ 1}).</p>
  </details>
  <details>
  <summary><h3>E. Grup terhubung dibangkitkan oleh sembarang persekitaran identitas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa himpunan kecil U di sekitar e sudah cukup membangkitkan seluruh grup terhubung G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan G = ⋃_{n=1}^∞ U^n bagi setiap lingkungan terbuka U memuat e.</p>
  <h4>Poin bahasan</h4>
  <p>Ganti U menjadi simetris V = U ∩ U^{-1}; maka H = ⋃_{n=1}^∞ V^n adalah subgrup terbuka (karena memuat V) sehingga klopen oleh Bab 5.B; karena G terhubung, H = G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G terhubung ∧ U terbuka ∋ e ⇒ G = ⟨U⟩ = ⋃_{n=1}^∞ (U ∩ U^{-1})^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema ini dipakai untuk membuktikan sifat global homomorfisma hanya dari perilaku lokal di sekitar e.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap matriks di GL^+(n, R) dapat ditulis sebagai hasil kali berhingga matriks yang sangat dekat dengan matriks identitas I. Latihan: tunjukkan bahwa pada (R, +), (−ε, ε) membangkitkan seluruh R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangkitan aljabar Lie oleh peta eksponensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebagai akibat elegan Bab 5.B. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menerapkan teorema ini pada grup tak terhubung seperti R^* (lingkungan (1/2, 2) hanya membangkitkan R_+).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Grup hasil bagi topologis</h2></summary>
<p><strong>Catatan:</strong> Membangun struktur grup topologis pada ruang koset G / H melalui topologi kuotien.</p>
  <details>
  <summary><h3>A. Ruang koset G / H dan sifat terbuka peta proyeksi q</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa proyeksi kanonik q: G → G / H selalu merupakan peta terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan q(U) terbuka di G / H untuk setiap U terbuka di G.</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta jenuh dari q(U) adalah q^{-1}(q(U)) = UH = ⋃_{h ∈ H} R_h(U); karena tiap R_h homeomorfisma, UH terbuka di G, sehingga menurut definisi topologi kuotien, q(U) terbuka di G / H.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q: G → G / H kontinu, surjektif, dan terbuka (open map).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat bahwa q umumnya terbuka tetapi belum tentu tertutup (kecuali misalnya H kompak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi q: R → R/Z memetakan setiap interval terbuka (a, b) menjadi busur terbuka pada S^1. Latihan: buktikan bahwa jika H ≤ G dan U terbuka di G, maka q(U) terbuka di G/H bahkan bila H tidak normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan aksi grup umum pada G/H dirujuk ke Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kuotien Buku 08 dengan struktur grup. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peta kuotien q selalu bersifat peta tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Hausdorff pada G / H: H tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan karakterisasi tepat kapan ruang kuotien G / H bersifat Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan G / H Hausdorff (atau T_1) jika dan hanya jika subgrup H tertutup di G.</p>
  <h4>Poin bahasan</h4>
  <p>Arah (⇒): singleton {eH} tertutup di G/H, sehingga H = q^{-1}({eH}) tertutup di G. Arah (⇐): jika xH ≠ yH, maka x^{-1} y ∉ H; karena H tertutup, cari U simetris dengan x^{-1} y ∉ U^2 H, maka q(xU) dan q(yU) disjoin terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G / H Hausdorff ⇔ H tertutup di G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa ketertutupan subgrup H sebelum memperlakukan G / H sebagai ruang Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R / Z Hausdorff (karena Z tertutup di R), sedangkan R / Q berpola topologi indiskret (karena cl(Q) = R). Latihan: periksa apakah GL(n, R) / SL(n, R) Hausdorff (ya, SL tertutup).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat normalitas umum G / H.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke Bab 12 dan Bab 14. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun kuotien G / Q lalu menganggap dua koset berbeda dapat dipisahkan lingkungan terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Struktur grup topologis pada G / N saat N normal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kontinuitas perkalian dan inversi pada grup hasil bagi G / N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat terbuka q untuk membuktikan q × q juga berupa peta kuotien.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram m_bar ∘ (q × q) = q ∘ m komutatif; karena q kontinu dan terbuka, maka q × q juga kontinu surjektif dan terbuka sehingga berupa peta kuotien. Akibatnya kontinuitas q ∘ m menjamin kontinuitas m_bar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N ⊴ G ⇒ G / N grup topologis; N tertutup ⇒ G / N grup topologis Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat universal peta kuotien pada q × q (tidak berlaku otomatis untuk sembarang peta kuotien non-terbuka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R^n / Z^n dengan operasi penjumlahan koset adalah grup topologis torus T^n. Latihan: buktikan inversi pada G / N kontinu memakai diagram i_bar ∘ q = q ∘ i.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian aljabar bahwa G/N adalah grup (Aljabar Buku 12–16).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Bab 6.A secara langsung. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa q × q adalah peta kuotien saat menurunkan kontinuitas m_bar.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Isomorfisma Pertama versi topologis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan φ̄: G / ker(φ) → H menjadi isomorfisma grup topologis (bukan hanya aljabar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan syarat bijeksi kontinu dari homeomorfisma pada G / ker(φ).</p>
  <h4>Poin bahasan</h4>
  <p>Jika φ: G → H homomorfisma kontinu surjektif, maka peta terinduksi φ̄: G / ker(φ) → H adalah bijeksi kontinu; φ̄ menjadi isomorfisma grup topologis jika dan hanya jika φ peta terbuka (open map).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ terbuka kontinu surjektif ⇒ G / ker(φ) ≅_{top} H.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah φ peta terbuka (misal menggunakan Teorema Peta Terbuka saat G σ-kompak lokal kompak dan H Hausdorff lokal kompak, atau langsung cek pada gambar bola).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta exp: R → S^1, t ↦ e^{2πit} kontinu, surjektif, dan terbuka dengan ker = Z sehingga R / Z ≅_{top} S^1. Latihan: periksa apakah GL(n, R) / SL(n, R) ≅_{top} R^* memakai det.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Peta Terbuka Banach secara analitis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti kajian Bab 7 dan Bab 18. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan G / ker(φ) ≅_{top} H hanya dari fakta φ kontinu surjektif tanpa memeriksa keterbukaan φ.</p>
  </details>
  <details>
  <summary><h3>E. Kekompakan dan keterhubungan pada G / H</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan sifat pewarisan keterhubungan dan kekompakan ke ruang kuotien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kriteria kekompakan G dari sifat kompak H dan G / H.</p>
  <h4>Poin bahasan</h4>
  <p>Karena q kontinu surjektif, G kompak ⇒ G/H kompak dan G terhubung ⇒ G/H terhubung. Sebaliknya, bila H tertutup dan kedua ruang H serta G/H kompak (atau keduanya terhubung), maka G juga kompak (atau terhubung).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(H kompak ∧ G/H kompak) ⇒ G kompak; (H terhubung ∧ G/H terhubung) ⇒ G terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kriteria 'tiga serangkai' ini untuk membuktikan kekompakan grup klasik seperti O(n) atau SO(n) lewat induksi pada O(n)/O(n−1) ≅ S^{n-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena SO(n−1) kompak dan SO(n)/SO(n−1) ≅ S^{n-1} kompak, induksi membuktikan SO(n) kompak dan terhubung untuk semua n ≥ 2. Latihan: terapkan prinsip yang sama pada U(n)/U(n−1) ≅ S^{2n-1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh pemanjatan kekompakan dirujuk ke Folland.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju homomorfisma kontinu Bab 7. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.4 &amp; §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa H tertutup saat memakai arah kebalikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Homomorfisma kontinu</h2></summary>
<p><strong>Catatan:</strong> Mempelajari peta yang melestarikan struktur grup sekaligus topologi beserta ciri-cirinya.</p>
  <details>
  <summary><h3>A. Kontinuitas homomorfisma cukup diperiksa di titik identitas e</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jika homomorfisma φ: G → H kontinu di e, maka φ otomatis kontinu di seluruh G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan reduksi kontinuitas ke titik identitas memakai translasi kiri.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sembarang a ∈ G, φ = L_{φ(a)} ∘ φ ∘ L_{a^{-1}}; karena translasi kiri adalah homeomorfisma, kontinuitas φ di e menjamin kontinuitas φ di a.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ homomorfisma: (φ kontinu di e) ⇔ (φ kontinu di seluruh G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji kontinuitas homomorfisma dengan memeriksa prapeta lingkungan identitas V ∋ e_H.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta determinan det: GL(n, R) → R^* kontinu di I karena polinom kontinu di I. Latihan: adaptasi argumen yang sama untuk menunjukkan φ peta terbuka ⇔ φ(U) lingkungan e_H untuk tiap lingkungan terbuka U ∋ e_G.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diferensial homomorfisma di e (aljabar Lie).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan homogenitas Bab 1.C. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat 'kontinu di satu titik ⇒ kontinu di mana-mana' berlaku bagi fungsi non-homomorfisma.</p>
  </details>
  <details>
  <summary><h3>B. Kernel tertutup bila kodomain Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa prapeta identitas ker(φ) selalu berupa subgrup normal tertutup saat H Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketertutupan ker(φ) dalam satu baris.</p>
  <h4>Poin bahasan</h4>
  <p>Karena H Hausdorff, singleton {e_H} tertutup di H; karena φ kontinu, ker(φ) = φ^{-1}({e_H}) tertutup di G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H Hausdorff ∧ φ kontinu ⇒ ker(φ) ⊴ G tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen ini untuk membuktikan SL(n, R) = ker(det) dan O(n) tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SL(n, C) adalah kernel det: GL(n, C) → C^* sehingga tertutup. Latihan: buktikan jika dua homomorfisma kontinu φ_1, φ_2: G → H (H Hausdorff) cocok pada subgrup padat D ⊆ G, maka φ_1 = φ_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kernel non-tertutup pada ruang non-Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5.A dan Bab 6.B. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan syarat H Hausdorff saat mengklaim ker(φ) tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Isomorfisma grup topologis vs bijeksi kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa sebuah homomorfisma bijektif kontinu belum tentu mempunyai invers kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh penyangkal klasik homomorfisma bijektif kontinu yang bukan isomorfisma topologis.</p>
  <h4>Poin bahasan</h4>
  <p>Ambil identitas id: (R, T_diskret) → (R, T_biasa); id adalah homomorfisma bijektif kontinu, tetapi inversnya id^{-1}: R_biasa → R_diskret gagal kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ isomorfisma topologis ⇔ φ homomorfisma bijektif, kontinu, dan φ^{-1} kontinu (terbuka).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kekompakan domain + Hausdorff kodomain (Bab 8) untuk otomatis menjamin φ^{-1} kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: contoh kontinu tak diskret yang populer adalah lilitan garis irasional pada torus f: R → T^2, t ↦ (e^{2πit}, e^{2πi√2 t}) yang injektif kontinu namun bukan penyematan ke citranya. Latihan: jelaskan mengapa R^* → R^* (x ↦ x^3) adalah isomorfisma topologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema graf tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali peringatan homeomorfisma Buku 10. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bijeksi + homomorfisma + kontinu sudah cukup untuk menyebut dua grup topologis identik.</p>
  </details>
  <details>
  <summary><h3>D. Contoh klasik: eksponensial, determinan, dan proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa sifat aljabar-topologis tiga homomorfisma paling penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kernel, citra, dan keterbukaan dari exp, det, dan proyeksi.</p>
  <h4>Poin bahasan</h4>
  <p>exp: (R, +) → (R_+, ·) isomorfisma; exp(2πit): (R, +) → S^1 surjektif terbuka dengan ker = Z; det: GL(n, R) → R^* surjektif terbuka dengan ker = SL(n, R).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga peta merupakan homomorfisma kontinu terbuka surjektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Teorema Isomorfisma Pertama Bab 6.D untuk mendapatkan identifikasi kuotien masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: det: GL(2, R) → R^* menginduksi GL(2, R)/SL(2, R) ≅_{top} R^*. Latihan: periksa kernel peta z ↦ z^k dari S^1 ke S^1 (hasil: akar satuan ke-k, C_k).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksponensial matriks Lie secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh Bab 2 dengan Bab 6.D. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peta z ↦ z^2 pada C^* memiliki invers global kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Automorfisma topologis Aut(G) dan contoh pada R dan S^1</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan himpunan semua isomorfisma grup topologis dari G ke dirinya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan Aut_top(R) dan Aut_top(S^1).</p>
  <h4>Poin bahasan</h4>
  <p>Homomorfisma kontinu f: (R, +) → (R, +) ditentukan oleh f(1) = a (pertama pada Z, lalu Q, lalu R lewat kepadatan) sehingga f(x) = ax dengan a ≠ 0. Pada S^1, hanya ada z ↦ z dan z ↦ z^{-1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aut_top(R, +) ≅ R^*; Aut_top(S^1) ≅ Z/2Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kepadatan subgrup Q di R atau sifat pengangkatan (lifting) untuk mengklasifikasikan homomorfisma kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu-satunya automorfisma kontinu non-trivial pada S^1 adalah konjugasi kompleks z ↦ z̄ (pencerminan). Latihan: tentukan semua homomorfisma kontinu φ: S^1 → S^1 (hasil: z ↦ z^k untuk k ∈ Z).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi kompak-terbuka pada Aut(G).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju sifat istimewa grup kompak Bab 8. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa f(x) = ax membutuhkan kontinuitas agar solusi patologis basis Hamel tidak ikut terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Grup topologis kompak</h2></summary>
<p><strong>Catatan:</strong> Mempelajari sifat luar biasa yang muncul ketika kekompakan ditambahkan pada grup topologis.</p>
  <details>
  <summary><h3>A. Otomatisasi isomorfisma dari bijeksi kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap homomorfisma kontinu bijektif dari grup kompak ke grup Hausdorff selalu isomorfisma topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teorema tertutup-ke-tertutup pada homomorfisma grup kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan tertutup F di G kompak ⇒ φ(F) kompak di H Hausdorff ⇒ φ(F) tertutup di H; jadi φ peta tertutup dan bijektif sehingga φ^{-1} kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G kompak ∧ H Hausdorff ∧ φ kontinu bijektif ⇒ G ≅_{top} H.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ini untuk membuktikan SO(2) ≅_{top} S^1 dan R/Z ≅_{top} S^1 tanpa menghitung invers eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta R/Z → S^1, [t] ↦ e^{2πit} adalah bijeksi kontinu dari ruang kompak ke Hausdorff, otomatis isomorfisma topologis. Latihan: terapkan teorema yang sama pada peta kuotien SU(2) / {±I} → SO(3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Peter–Weyl.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 7.C. Sumber: Folland, G. B. (2016), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema ini saat G tidak kompak (misalnya f: R → T^2 di Bab 7.C).</p>
  </details>
  <details>
  <summary><h3>B. Produk dan subgrup tertutup grup kompak</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan kestabilan kekompakan di bawah operasi subgrup tertutup, kuotien, dan produk sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan Teorema Tychonoff untuk membentuk grup kompak tak berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Subgrup tertutup dari grup kompak selalu kompak; citra kontinu dan kuotien grup kompak selalu kompak; produk sewenang-wenang ∏ G_α grup kompak tetap kompak (Tychonoff).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga grup kompak Hausdorff tertutup terhadap: subgrup tertutup, kuotien tertutup, dan produk sewenang-wenang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ketertutupan H sebelum mengklaim H kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus tak terhitung (S^1)^R dan grup Cantor {−1, +1}^ω adalah grup topologis kompak Hausdorff. Latihan: buktikan bahwa jika H ≤ G adalah subgrup kompak di grup Hausdorff, maka H tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Tychonoff (Buku 12–13).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3.B dan 6.E. Sumber: Folland, G. B. (2016), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira subgrup sembarang (seperti Q ⊂ R/Z) tetap kompak.</p>
  </details>
  <details>
  <summary><h3>C. Konsep kekontinuan seragam dan ketiadaan subgrup tak hingga kecil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa setiap grup kompak memiliki keteraturan yang kuat pada skala kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami arti sifat 'no small subgroups' pada grup Lie kompak vs grup profinit.</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah grup memiliki sifat tanpa subgrup kecil (NSS) bila ada lingkungan terbuka U ∋ e yang tidak memuat satu pun subgrup selain {e}. Grup Lie kompak selalu NSS, sedangkan Z_p memiliki subgrup terbuka p^n Z_p yang menyusut ke 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup kompak S^1, SO(n), U(n) memenuhi NSS; Z_p gagal NSS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek lingkungan bola kecil sekitar identitas: di S^1, setiap subgrup non-trivial memuat titik berjarak ≥ 1 dari 1 (atau memutari seluruh lingkaran).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^1, busur terbuka |arg(z)| &lt; π/3 tidak memuat subgrup tak trivial karena menggandakan sudut akan keluar dari busur. Latihan: tunjukkan setiap subgrup tak trivial di (R, +) harus keluar dari (−ε, ε).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Hilbert's Fifth Problem (Yamabe/Gleason).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif ke grup Lie Bab 9. Sumber: Folland, G. B. (2016), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua grup kompak Hausdorff adalah grup Lie (salah pada Z_p dan T^ω).</p>
  </details>
  <details>
  <summary><h3>D. Subgrup terbuka pada grup kompak selalu berindeks hingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika H ≤ G terbuka dan G kompak, maka banyaknya koset [G : H] berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan definisi penutup terbuka hingga berhingga pada dekomposisi koset.</p>
  <h4>Poin bahasan</h4>
  <p>Semua koset {gH : g ∈ G} membentuk penutup terbuka saling lepas bagi G; karena G kompak, harus ada subpenutup berhingga — yang berarti seluruh koset memang berjumlah berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G kompak ∧ H ≤ G terbuka ⇒ [G : H] &lt; ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akibat langsung: jika G kompak dan diskret, maka G wajib berupa grup hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Z_p (kompak), setiap subgrup terbuka p^n Z_p memiliki indeks tepat p^n (berhingga). Latihan: buktikan setiap grup kompak yang memiliki sifat diskret pasti berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran Haar terstandar μ(G) = 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.B bersama kekompakan. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa koset saling lepas sehingga subpenutup berhingga berarti semua koset memang berhingga.</p>
  </details>
  <details>
  <summary><h3>E. Contoh utama: grup kompak terhubung vs terputus total</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua kutub ekstrim struktur global grup kompak Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan S^1, T^n, SO(n), SU(n) terhadap Z_p dan C_2^ω.</p>
  <h4>Poin bahasan</h4>
  <p>Kutub terhubung: manifold kompak klasik seperti T^n, SO(n), U(n), SU(n). Kutub terputus total: grup profinit (limit invers grup hingga) seperti Z_p dan {0, 1}^ω.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G kompak: komponen identitas G_0 tertutup normal, dan G / G_0 adalah grup profinit (kompak terputus total).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dekomposisi ini untuk memisahkan bagian kontinu dari bagian diskret/profinit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grup ortogonal O(n) memiliki G_0 = SO(n) dan G / G_0 ≅ Z/2Z. Latihan: sebutkan satu contoh grup kompak tak abelian yang terhubung (SO(3) atau SU(2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas limit invers secara teknis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju pengenalan grup Lie Bab 9. Sumber: Folland, G. B. (2016), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen identitas G_0 pada grup kompak selalu terbuka (gagal pada T^ω atau Z_p).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Grup Lie sebagai contoh</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan grup Lie sebagai grup topologis yang sekaligus menjadi manifold mulus, dilihat dari sisi ke-manifold-annya.</p>
  <details>
  <summary><h3>A. Definisi grup Lie (dari sisi manifold dan kontinuitas)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan grup Lie tanpa memasuki aljabar Lie (milik Aljabar Buku 30).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dua lapis struktur pada grup Lie: manifold halus dan grup topologis.</p>
  <h4>Poin bahasan</h4>
  <p>G adalah grup Lie jika G merupakan manifold halus berdimensi hingga dan peta perkalian m: G × G → G serta inversi i: G → G bersifat mulus (C^∞).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup Lie = Grup topologis + struktur manifold halus dengan m, i kelas C^∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua syarat utama: dimensi manifold hingga dan kehalusan operasi di sekitar atlas lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R^n (dim n), S^1 (dim 1), T^n (dim n), GL(n, R) (dim n^2), SL(n, R) (dim n^2 − 1). Latihan: hitung dimensi manifold dari SO(3) (dim = 3(3−1)/2 = 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur aljabar Lie, komutator, dan representasi dasar menjadi milik Aljabar Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 34 (manifold) dan Buku 37 (grup topologis). Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sembarang grup topologis berdimensi hingga otomatis grup Lie (harus lokal Euclid).</p>
  </details>
  <details>
  <summary><h3>B. Grup matriks klasik: GL(n, R), SL(n, R), O(n), SO(n), U(n), SU(n)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum enam keluarga grup Lie paling terkenal beserta dimensi dan kekompakannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan dimensi manifold dan status kompak/terhubung tiap keluarga.</p>
  <h4>Poin bahasan</h4>
  <p>GL(n, R): dim n^2, tak kompak, 2 komp. SL(n, R): dim n^2 − 1, tak kompak, terhubung. O(n): dim n(n−1)/2, kompak, 2 komp. SO(n): dim n(n−1)/2, kompak, terhubung. U(n): dim n^2, kompak, terhubung. SU(n): dim n^2 − 1, kompak, terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Enam keluarga grup Lie klasik (subgrup tertutup dari GL(n, C)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta Teorema Subgrup Tertutup Cartan: setiap subgrup tertutup dari grup Lie otomatis berupa grup Lie tertanam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 2, SO(2) dim 1 (≅ S^1), SU(2) dim 3 (≅ S^3), SL(2, R) dim 3. Latihan: hitung dimensi U(3) (dim = 9) dan SU(3) (dim = 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Teorema Subgrup Tertutup Cartan berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan kuantitatif di Bab 11 dan 17. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengingat dimensi O(n) sebagai n(n+1)/2 (itu dimensi matriks simetris).</p>
  </details>
  <details>
  <summary><h3>C. Bentuk topologis grup Lie berdimensi rendah (dim 1 dan 2)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan betapa sedikitnya pilihan manifold yang dapat menjadi grup Lie berdimensi 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi semua grup Lie terhubung berdimensi 1.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap grup Lie terhubung berdimensi 1 isomorfik topologis dengan (R, +) (tak kompak) atau S^1 (kompak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dim = 1 terhubung ⇒ R atau S^1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dimensi 2 terhubung abelian, pilihannya adalah R^2, R × S^1 (silinder), dan T^2 (torus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak ada grup Lie berdimensi 1 yang homeomorfik dengan interval tertutup [0, 1] karena memiliki titik batas. Latihan: sebutkan mengapa angka '8' (S^1 ∨ S^1) bukan grup Lie (bukan manifold di titik temu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasikan grup Lie dimensi 2 tak abelian (grup afin ax + b).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterbatasan manifold akibat homogenitas grup. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S^2 adalah grup Lie berdimensi 2.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan grup topologis umum vs grup Lie</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan grup topologis yang bukan grup Lie memakai tiga contoh uji cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan alasan kegagalan Q, Z_p, dan T^ω menjadi grup Lie.</p>
  <h4>Poin bahasan</h4>
  <p>Q: gagal lokal Euclid (tidak terhubung lokal). Z_p: gagal lokal Euclid (terputus total). T^ω: berdimensi tak hingga (tidak lokal Euclid R^n).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup Lie ⊂ Grup topologis lokal kompak Hausdorff (inklusi ketat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah titik e memiliki lingkungan terbuka homeomorfik dengan R^n (dimensi hingga).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (Z, +) dengan topologi diskret secara formal adalah grup Lie berdimensi 0 (karena R^0 = {0} dan terhitung). Latihan: periksa mengapa grup diskret tak terhitung gagal memenuhi syarat second-countable manifold.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup Lie Banach berdimensi tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan grup Lie dengan presisi di dalam semesta Buku 37. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua grup kompak terhubung adalah grup Lie (gagal pada T^ω).</p>
  </details>
  <details>
  <summary><h3>E. Grup Lie sebagai latar mulus bagi aksi grup (Buku 38)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran grup Lie saat beraksi pada bola, bidang, atau ruang fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat transisi konseptual dari grup ke ruang orbit.</p>
  <h4>Poin bahasan</h4>
  <p>Grup rotasi SO(3) beraksi pada bola S^2; grup S^1 beraksi pada S^{2n+1} menghasilkan CP^n; grup GL(n, R) beraksi pada R^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup Lie G + Ruang X ⇒ Aksi G × X → X (Buku 38).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan praktis: sifat kompak grup Lie sangat menyederhanakan sifat Hausdorff ruang orbit G \ X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aksi S^1 pada C^{n+1} \ {0} menghasilkan ruang projektif kompleks CP^n. Latihan: sebutkan grup matriks yang beraksi secara alami pada S^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membuktikan sifat orbit/stabilizer (Buku 38).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju hubungan dengan grup fundamental Bab 10. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7 &amp; 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur definisi aksi grup dengan definisi grup itu sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Grup topologis dan grup pokok</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan interaksi istimewa antara struktur grup topologis G dengan grup fundamental π_1(G, e).</p>
  <details>
  <summary><h3>A. Grup fundamental grup topologis selalu abelian (argumen Eckmann–Hilton)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema klasik bahwa π_1(G, e) selalu komutatif bagi sembarang grup topologis G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kesetaraan antara penggabungan loop (α * β) dan perkalian titik-demi-titik (α · β).</p>
  <h4>Poin bahasan</h4>
  <p>Pada grup topologis G, dua loop α, β: [0, 1] → G berbasis e memiliki operasi titik-demi-titik (α · β)(t) = α(t)β(t) yang juga loop berbasis e. Melalui argumen Eckmann–Hilton: α * β ≃ α · β ≃ β * α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G grup topologis ⇒ π_1(G, e) selalu abelian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis (α * c_e) · (c_e * β) = α * β lalu ubah urutan menjadi (c_e * β) · (α * c_e) = β * α dengan homotopi kotak [0, 1]^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: π_1(S^1) = Z (abelian), π_1(T^n) = Z^n (abelian), π_1(SO(3)) = Z/2Z (abelian). Latihan: gunakan fakta ini untuk menyimpulkan bunga dua lingkaran S^1 ∨ S^1 (π_1 = F_2 tak abelian) mustahil diberi struktur grup topologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat abelian π_n(X) untuk n ≥ 2 secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 24 langsung dengan Buku 37. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat abelian π_1(G) menuntut grup G sendiri menjadi abelian (gagal pada SO(3) dan SU(2)).</p>
  </details>
  <details>
  <summary><h3>B. Konsekuensi cepat: ruang mana yang mustahil menjadi grup topologis</h3></summary>
  <p><strong>Catatan:</strong> Memakai π_1 tak abelian sebagai alat penyangkal struktur grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyingkirkan S^1 ∨ S^1, permukaan Σ_g (g ≥ 2), dan botol Klein K dari kelas grup topologis.</p>
  <h4>Poin bahasan</h4>
  <p>π_1(S^1 ∨ S^1) = F_2 tak abelian; π_1(Σ_g) untuk g ≥ 2 tak abelian; π_1(K) = ⟨a, b | aba^{-1}b⟩ tak abelian. Karena π_1 masing-masing tak abelian, tidak satu pun dapat menjadi grup topologis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_1(X) tak abelian ⇒ X tidak dapat diberi struktur grup topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dulu apakah π_1(X) bersifat abelian sebelum mencoba merancang perkalian kontinu pada X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu-satunya permukaan tertutup orientabel yang merupakan grup topologis adalah torus T^2 (g=1, π_1 = Z^2). Latihan: periksa apakah RP^2 bisa menjadi grup topologis memakai argumen ini? (Tidak cukup, karena π_1(RP^2) = Z/2Z abelian — harus memakai argumen χ(RP^2) = 1 ≠ 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang-H (H-space) secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi uji sifat lokal Bab 1.D. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka π_1 abelian menjamin ruang adalah grup topologis (salah pada RP^2 dan S^2).</p>
  </details>
  <details>
  <summary><h3>C. Grup peliput (covering group) dan pengangkatan operasi grup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat bahwa ruang peliput terhubung p: G̃ → G dapat diberi struktur grup topologis unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami contoh klasik R → S^1 dan SU(2) → SO(3).</p>
  <h4>Poin bahasan</h4>
  <p>Untuk grup topologis terhubung lokal dan semilokal-sederhana G, pilih titik dasar ẽ ∈ p^{-1}(e); sifat pengangkatan tunggal memungkinkan perkalian dan inversi pada G diangkat secara unik ke G̃ sehingga p menjadi homomorfisma kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p: G̃ → G adalah homomorfisma peliput dengan ker(p) diskret sentral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat penting: setiap subgrup normal diskret N ⊴ G pada grup terhubung G otomatis berada di pusat Z(G)!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R adalah peliput universal S^1 (ker = Z ⊂ Z(R)); SU(2) ≅ S^3 adalah peliput ganda universal SO(3) (ker = {±I} = Z(SU(2))). Latihan: sebutkan peliput universal dari torus T^n (hasil: R^n, ker = Z^n).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh teorema pengangkatan dirujuk ke Buku 26.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 26 (ruang berkover) dengan grup topologis. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa ker(p) selalu berupa subgrup diskret di dalam pusat Z(G̃) bila G̃ terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Bukti singkat: subgrup normal diskret di grup terhubung adalah sentral</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lemma cantik bahwa untuk N ⊴ G diskret dan G terhubung, setiap n ∈ N komut dengan seluruh G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan sifat fungsi kontinu dari ruang terhubung ke ruang diskret.</p>
  <h4>Poin bahasan</h4>
  <p>Tetapkan n ∈ N; definisikan peta kontinu c_n: G → N, g ↦ gng^{-1}. Karena G terhubung dan N diskret, citra c_n(G) terhubung di ruang diskret sehingga harus konstan bernilai c_n(e) = n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(G terhubung ∧ N ⊴ G diskret) ⇒ N ⊆ Z(G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen yang sama untuk menyimpulkan setiap grup fundamental π_1(G) menjadi abelian bila bertindak lewat konjugasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ker(SU(2) → SO(3)) = {±I} memang tepat berada di pusat SU(2). Latihan: apakah subgrup normal diskret pada grup tak terhubung harus berada di pusat? (Tidak, lihat Z ⊴ D_∞ pada grup dihedral tak hingga diskret).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi konjugasi grup Lie penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Buku 11 Bab 10.E secara elegan. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa syarat 'G terhubung' saat mengklaim subgrup normal diskret berada di pusat.</p>
  </details>
  <details>
  <summary><h3>E. Grup pokok dari grup kuotien G / H (H diskret)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan langsung antara π_1(G / H) dan H bila G terhubung sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teorema peliput untuk menghitung π_1(S^1), π_1(T^n), dan π_1(SO(3)).</p>
  <h4>Poin bahasan</h4>
  <p>Jika G terhubung sederhana dan H ≤ G subgrup diskret, maka q: G → G / H adalah peta peliput universal sehingga π_1(G / H) ≅ H.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(G simply connected ∧ H diskret) ⇒ π_1(G / H) ≅ H.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identifikasi SO(3) ≅ SU(2)/{±I} untuk langsung membaca π_1(SO(3)) ≅ Z/2Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: π_1(R/Z) = π_1(S^1) ≅ Z; π_1(R^n/Z^n) = π_1(T^n) ≅ Z^n. Latihan: gunakan fakta SU(2) ≅ S^3 terhubung sederhana untuk mendapatkan π_1(SO(3)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori grup deck transformation (Buku 26).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju tabel rujukan Bab 11. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus π_1(G/H) ≅ H saat G tidak terhubung sederhana (contoh gagal: S^1 / {±1} ≅ S^1 memiliki π_1 = Z bukan Z/2Z).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel grup dan sifat topologinya</h2></summary>
<p><strong>Catatan:</strong> Menyusun matriks perbandingan 12+ grup topologis utama terhadap sifat aljabar dan topologisnya.</p>
  <details>
  <summary><h3>A. Kolom standar tabel: abelian, kompak, terhubung, lokal kompak, Lie</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan lima indikator evaluasi seragam pada tabel grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan format referensi cepat yang memisahkan sifat aljabar dari sifat ruang.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: Nama Grup, Abelian?, Kompak?, Terhubung?, Lokal Kompak?, Grup Lie? (beserta catatan dimensi/komponen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi biner Ya/Tidak untuk setiap properti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sifat abelian dulu, lalu kompak, terhubung, lokal kompak, dan terakhir lokal Euclid (Lie).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris untuk S^1 adalah Ya, Ya, Ya, Ya, Ya (dim 1). Latihan: lengkapi baris kosong bagi grup trivial {e}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kolom karakter dualitas Pontryagin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2, 4, 8, dan 9. Sumber: Folland, G. B. (2016), Bab 2 §2.1–2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan 'terhubung' dengan 'lokal kompak'.</p>
  </details>
  <details>
  <summary><h3>B. Baris grup abelian klasik: R^n, Z, Q, S^1, T^n, T^ω, Z_p</h3></summary>
  <p><strong>Catatan:</strong> Mengisi profil tujuh grup topologis abelian terpenting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan mana yang kompak, mana yang terhubung, dan mana yang berupa grup Lie.</p>
  <h4>Poin bahasan</h4>
  <p>R^n: Ya/Tidak/Ya/Ya/Ya. Z: Ya/Tidak/Tidak/Ya/Ya (dim 0). Q: Ya/Tidak/Tidak/Tidak/Tidak. S^1, T^n: Ya/Ya/Ya/Ya/Ya. T^ω: Ya/Ya/Ya/Ya/Tidak. Z_p: Ya/Ya/Tidak/Ya/Tidak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua grup dalam baris ini bersifat Hausdorff dan abelian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan kontras Q (tidak lokal kompak) vs Z_p (kompak terputus total) vs T^ω (kompak dimensi tak hingga).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T^ω memenuhi semua syarat grup kompak terhubung namun gagal grup Lie karena berdimensi tak hingga. Latihan: tambahkan baris bagi grup diskret Z/nZ (semua Ya, dim 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan ruang Hilbert ℓ^2 sebagai grup aditif (gagal lokal kompak).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat bagi Bab 12–14. Sumber: Folland, G. B. (2016), Bab 2 §2.1–2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai Q sebagai lokal kompak atau menandai T^ω sebagai grup Lie.</p>
  </details>
  <details>
  <summary><h3>C. Baris grup matriks tak abelian: GL, SL, O, SO, U, SU</h3></summary>
  <p><strong>Catatan:</strong> Mengisi profil enam grup matriks klasik berdimensi hingga (n ≥ 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan grup kompak dari tak kompak, serta grup terhubung dari dua komponen.</p>
  <h4>Poin bahasan</h4>
  <p>GL(n, R): Tidak/Tidak/Tidak(2)/Ya/Ya. SL(n, R): Tidak/Tidak/Ya/Ya/Ya. O(n): Tidak/Ya/Tidak(2)/Ya/Ya. SO(n): Tidak/Ya/Ya/Ya/Ya (SO(2) abelian!). U(n): Tidak/Ya/Ya/Ya/Ya (U(1) abelian!). SU(n): Tidak/Ya/Ya/Ya/Ya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n = 2, catat pengecualian SO(2) ≅ U(1) ≅ S^1 yang abelian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda determinan untuk memisahkan 2 komponen GL(n, R) dan O(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh grup matriks tertutup berdimensi hingga merupakan grup Lie lokal kompak. Latihan: periksa status abelian dan kekompakan bagi SL(2, Z) (Tidak, Tidak, Tidak/diskret, Ya, Ya dim 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup simplektik Sp(2n, R).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 2.D–2.E dan Bab 9.B. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira SO(2) tak abelian karena mengeneralisasi kasus n ≥ 3.</p>
  </details>
  <details>
  <summary><h3>D. Tabel pelestarian konstruksi: subgrup, produk, dan kuotien</h3></summary>
  <p><strong>Catatan:</strong> Merangkum operasi mana yang melestarikan sifat grup topologis, Hausdorff, kompak, dan terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah pemakaian klaim pewarisan yang tidak sah.</p>
  <h4>Poin bahasan</h4>
  <p>Subgrup tertutup: semua Ya (kecuali terhubung). Produk sembarang: grup topologis, T_2, kompak, terhubung Ya; lokal kompak hanya jika hampir semua kompak. Kuotien G/N (N tertutup): grup topologis, T_2, kompak, terhubung, lokal kompak Ya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketertutupan N adalah syarat wajib agar G/N mempertahankan T_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk baris lokal kompak produk sebelum mengklaim R^ω lokal kompak (gagal!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produk tak hingga T^ω tetap kompak dan lokal kompak, sedangkan R^ω gagal lokal kompak. Latihan: sebutkan syarat pada subgrup H ≤ G agar H mewarisi kekompakan G (H tertutup).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi produk semidirek topologis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 08 dengan Bab 3, 5, 6, dan 8. Sumber: Folland, G. B. (2016), Bab 2 §2.1–2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira produk tak terhitung grup lokal kompak selalu tetap lokal kompak.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa sebelum menjawab soal grup topologis</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 4 langkah diagnostik cepat untuk mengaudit klaim mengenai grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membiasakan pembaca memeriksa kontinuitas bersama, inversi, ketertutupan, dan keterbukaan peta.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Periksa m dan i kontinu bersama (atau μ(g, h) = gh^{-1}); (2) Cek sifat T_0 untuk langsung menyimpulkan T_2 dan T_3; (3) Sebelum membentuk G/N, periksa apakah N normal dan tertutup; (4) Sebelum mengklaim G/ker ≅ H, periksa keterbukaan φ (atau kekompakan G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 4 langkah verifikasi grup topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan juga argumen homogenitas L_a untuk mereduksi seluruh uji lokal ke elemen identitas e.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji langkah (4) langsung menyelamatkan pembaca dari jebakan lilitan irasional R → T^2. Latihan: terapkan keempat langkah pada peta GL(2, C) → C^* oleh determinan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti formal dalam naskah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju katalog miskonsepsi Bab 12. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai Teorema Isomorfisma Pertama aljabar tanpa memeriksa syarat peta terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum grup topologis</h2></summary>
<p><strong>Catatan:</strong> Membongkar lima kesalahan penalaran paling sering terjadi dalam teori grup topologis.</p>
  <details>
  <summary><h3>A. Mengira bijeksi homomorfisma kontinu selalu isomorfisma topologis</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan menerapkan Teorema Isomorfisma aljabar langsung ke kategori topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan contoh tandingan id: R_diskret → R_biasa dan R → T^2.</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah homomorfisma bijektif kontinu bisa gagal memiliki invers kontinu; diperlukan sifat terbuka/tertutup (misalnya G kompak dan H Hausdorff).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bijektif + kontinu + homomorfisma ⇏ isomorfisma grup topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tambahkan bukti kontinuitas φ^{-1} atau keterbukaan φ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada grup Lie, setiap homomorfisma bijektif kontinu antara dua grup second-countable lokal kompak adalah isomorfisma, tetapi gagal pada R_diskret (tidak second-countable!). Latihan: buktikan bahwa f(x) = x pada (R, T_diskret) → (R, T_biasa) bukan isomorfisma topologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema graf tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 6.D dan 7.C. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti membuktikan isomorfisma setelah menunjukkan φ bijektif dan kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Lupa memeriksa ketertutupan H sebelum memakai sifat Hausdorff G / H</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh kuotien R / Q yang runtuh menjadi topologi indiskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa H padat ⇒ G / H indiskret.</p>
  <h4>Poin bahasan</h4>
  <p>Karena Q padat di R, setiap himpunan terbuka tak kosong U di R memenuhi U + Q = R; akibatnya satu-satunya himpunan terbuka di R / Q adalah ∅ dan R / Q!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cl(H) = G ⇒ G / H bertopologi indiskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah H tertutup sebelum menyimpulkan G / H berupa ruang Hausdorff atau manifold.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kuotien R / (Z + √2 Z) juga bertopologi indiskret karena Z + √2 Z padat di R. Latihan: tentukan topologi kuotien dari R / cl(Q) (ruang satu titik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas C*-algebra non-komutatif bagi foliasi irasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas Bab 6.B. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira R / Q memiliki topologi mirip lingkaran karena Q memuat bilangan pecahan.</p>
  </details>
  <details>
  <summary><h3>C. Mengira perkalian terpisah kontinu sudah cukup</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan kembali contoh (Z, T_kofinit) di mana translasi dan inversi kontinu namun grup gagal menjadi grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan grup semitopologis dari grup topologis sejati.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat x ↦ gx, x ↦ xg, dan x ↦ x^{-1} kontinu belum menjamin (g, h) ↦ gh kontinu secara bersama pada G × G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup semitopologis ⊃ Grup topologis (inklusi ketat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tes barisan ganda (x_n → x dan y_n → y ⇒ x_n y_n → xy) atau uji lingkungan U_1 U_2 ⊆ V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (Z, T_kofinit), kedua variabel terpisah kontinu, tetapi barisan (n, −n) merusak kontinuitas penjumlahan bersama. Latihan: jelaskan mengapa topologi kotak pada R^ω tetap membuat penjumlahan bersama kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup paratopologis (inversi tidak kontinu).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 3.D dan 3.E. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan uji kontinuitas bersama pada G × G.</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan subgrup tertutup dengan subgrup terbuka</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan pembalikan Bab 5.B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh subgrup tertutup yang gagal terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Benar bahwa setiap subgrup terbuka pasti tertutup; salah bahwa setiap subgrup tertutup pasti terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terbuka ⇒ Tertutup; Tertutup ⇏ Terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah subgrup tertutup H terbuka ⇔ int(H) ≠ ∅ (atau bila indeks [G : H] berhingga!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: {0} dan Z adalah subgrup tertutup di (R, +) namun tidak terbuka. Latihan: buktikan bahwa jika H ≤ G tertutup dan berindeks hingga [G : H] &lt; ∞, maka H otomatis terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup kompak profinit.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 5.B. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 'H tertutup' untuk menyimpulkan 'H klopen'.</p>
  </details>
  <details>
  <summary><h3>E. Mengira setiap grup topologis terputus total harus diskret</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh Q dan Z_p sebagai grup terputus total tanpa titik terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan konsep 'komponen berupa singleton' dari 'singleton terbuka'.</p>
  <h4>Poin bahasan</h4>
  <p>Pada Q dan bilangan bulat p-adik Z_p, komponen identitas G_0 = {0}, namun tidak ada satu pun titik terisolasi sehingga keduanya bukan ruang diskret.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diskret ⇒ Terputus total; Terputus total ⇏ Diskret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah {e} terbuka di G untuk memastikan apakah grup benar-benar diskret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grup Cantor {0, 1}^ω adalah grup kompak terputus total yang tidak diskret. Latihan: buktikan sebuah grup hingga terputus total pasti diskret.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi grup profinit.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum masuk ke latihan Bab 13–14. Sumber: Folland, G. B. (2016), Bab 2 §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Z_p tidak kompak karena tampak mirip Q yang terputus total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan memeriksa operasi</h2></summary>
<p><strong>Catatan:</strong> Serangkaian latihan terukur untuk memverifikasi status grup topologis dan menguji sifat lokal.</p>
  <details>
  <summary><h3>A. Menguji status grup topologis pada grup matriks khusus</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembuktian kontinuitas μ(A, B) = A B^{-1} pada subgrup tertutup GL(n, R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa grup matriks Heisenberg H_3 dan grup afin Aff(1, R) adalah grup topologis.</p>
  <h4>Poin bahasan</h4>
  <p>H_3 terdiri dari matriks segitiga atas 3×3 dengan diagonal utama (1, 1, 1). Aff(1, R) = {[[a, b], [0, 1]] : a ≠ 0, b ∈ R}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan subruang GL(n, R) atau tulis rumus invers eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus invers [[a, b], [0, 1]]^{-1} = [[1/a, −b/a], [0, 1]] lalu cek kontinuitas tiap entri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: H_3 homeomorfik dengan R^3 (karena 3 parameter bebas x, y, z ∈ R) dan inversnya berupa polinom sehingga langsung grup topologis (bahkan grup Lie!). Latihan: buktikan Aff(1, R) homeomorfik dengan R^* × R dan tentukan banyaknya komponen (2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar Lie Heisenberg.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2.D dan 3.C. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa syarat a ≠ 0 pada Aff(1, R).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa apakah sebuah topologi buatan cocok dengan (G, +)</h3></summary>
  <p><strong>Catatan:</strong> Melatih deteksi kegagalan pada kontinuitas inversi maupun perkalian bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji tiga topologi non-standar pada (Z, +) dan (R, +).</p>
  <h4>Poin bahasan</h4>
  <p>Uji: (1) topologi p-adik pada Z (basis a + p^n Z); (2) topologi limit atas (−∞, b] pada R; (3) topologi inklusi titik 0 pada (R, +).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terapkan uji U − U ⊆ W dan i^{-1}(U) terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada (1), setiap a + p^n Z berupa koset subgrup sehingga (a + p^n Z) − (b + p^n Z) = (a − b) + p^n Z terbuka — SAH! Pada (2), inversi gagal kontinu. Pada (3), penjumlahan gagal kontinu di (1, −1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: topologi p-adik (1) adalah grup topologis Hausdorff terputus total yang tidak diskret! Latihan: periksa apakah topologi sinar terbuka (a, ∞) pada (R, +) adalah grup topologis (tidak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian topologi p-adik menjadi Z_p.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 3.A, 3.D, dan 3.E. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap topologi inklusi titik 0 aman karena 0 adalah identitas.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan sifat persekitaran identitas U^2 ⊆ V secara eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi eksplisit lingkungan simetris dan akar kuadrat lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan radius δ untuk U = B(e, δ) sehingga U U^{-1} ⊆ B(e, ε) pada R^n, S^1, dan GL(2, R).</p>
  <h4>Poin bahasan</h4>
  <p>Pada R^n: δ = ε/2. Pada S^1 (sudut θ): δ = ε/2. Pada GL(2, R) (norma operator): gunakan ∥AB − I∥ ≤ ∥A − I∥∥B − I∥ + ∥A − I∥ + ∥B − I∥.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih δ kecil sehingga 2δ + δ^2 &lt; ε pada lingkungan matriks I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa syarat inversi tetap berada di dalam bola sekitar I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: jika ∥A − I∥ ≤ 1/2, maka deret Neumann menjamin A^{-1} ada dan ∥A^{-1} − I∥ ≤ 2∥A − I∥. Latihan: tentukan δ eksplisit pada (R_+, ·) agar (1 − δ, 1 + δ)^2 ⊆ (1 − 1/2, 1 + 1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidaksamaan submultiplikatif aljabar Banach penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4.A dan 4.B secara numerik. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih δ = ε tanpa membagi dengan faktor pengali norma.</p>
  </details>
  <details>
  <summary><h3>D. Latihan sifat homogenitas dan titik terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembuktian bahwa sifat lokal di e menyebar ke seluruh G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan tiga proposisi pendek memakai translasi kiri L_a.</p>
  <h4>Poin bahasan</h4>
  <p>Buktikan: (1) G lokal kompak di e ⇒ G lokal kompak di semua g; (2) G memiliki satu titik terisolasi ⇒ G diskret; (3) U ⊆ G terbuka dan H ≤ G sembarang ⇒ HU terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan homeomorfisma L_g atau R_h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada soal (3), tulis HU = ⋃_{h ∈ H} R_h(U) sebagai gabungan himpunan terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: soal (3) langsung dipakai untuk membuktikan proyeksi G → G/H terbuka pada Bab 6.A. Latihan: buktikan bahwa jika G memiliki subgrup diskret H dan U terbuka memuat e dengan U^{-1}U ∩ H = {e}, maka seluruh koset hU saling lepas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi diskret umum (Buku 38).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 1.C dan 1.D. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis U = HU tanpa membuktikan tiap translasi R_h(U) terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menentukan komponen identitas G_0</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi komponen identitas dan grup komponen G / G_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan G_0 dan G / G_0 untuk empat grup: R^*, GL(n, C), O(n), dan Z × S^1.</p>
  <h4>Poin bahasan</h4>
  <p>R^*: G_0 = R_+, G/G_0 ≅ Z/2Z. GL(n, C): terhubung sehingga G_0 = GL(n, C) dan G/G_0 = {e}. O(n): G_0 = SO(n), G/G_0 ≅ Z/2Z. Z × S^1: G_0 = {0} × S^1, G/G_0 ≅ Z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_0 = komponen terhubung yang memuat e.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat bahwa GL(n, C) terhubung (berbeda dari GL(n, R) yang punya 2 komponen!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada GL(n, C), dua titik di C^* (seperti 1 dan −1) dapat disambungkan oleh busur e^{iθ} sehingga det(A) tidak memutus ruang. Latihan: tentukan G_0 dari grup matriks afin Aff(1, R) (hasil: a &gt; 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan keterhubungan SL(n, C).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan mengaitkan Bab 5.C. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira GL(n, C) memiliki dua komponen seperti GL(n, R).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan grup hasil bagi</h2></summary>
<p><strong>Catatan:</strong> Berfokus pada penghitungan, pembuktian isomorfisma topologis, dan uji Hausdorff ruang kuotien G / H.</p>
  <details>
  <summary><h3>A. Menguji Hausdorff pada G / H memakai ketertutupan H</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeriksaan cepat apakah hasil kuotien membentuk ruang Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan status Hausdorff dari empat kuotien: R/Z, R/Q, R^2/(R × {0}), dan GL(2, R)/O(2).</p>
  <h4>Poin bahasan</h4>
  <p>Z tertutup di R → Ya. Q padat di R → Tidak (indiskret). R × {0} tertutup di R^2 → Ya (≅ R). O(2) kompak (tertutup) di GL(2, R) → Ya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G / H Hausdorff ⇔ H tertutup di G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memverifikasi ketertutupan H, tulis H sebagai prapeta titik tunggal dari fungsi kontinu (seperti det atau proyeksi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: O(2) tertutup karena merupakan prapeta {I} di bawah A ↦ A^T A. Latihan: uji status Hausdorff bagi R^2 / (Z + √2 Z) × {0} (tidak Hausdorff).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat normalitas G / H.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6.B. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat normalitas atau ketertutupan H.</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan isomorfisma topologis memakai Teorema Isomorfisma Pertama</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi ruang kuotien dengan grup terkenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan tiga isomorfisma: (1) R^n / Z^n ≅_{top} T^n; (2) GL(n, R) / SL(n, R) ≅_{top} R^*; (3) U(n) / SU(n) ≅_{top} S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Tentukan homomorfisma φ kontinu surjektif terbuka dengan ker(φ) = H.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (3), U(n) kompak dan S^1 Hausdorff, sehingga Bab 8.A langsung menjamin isomorfisma topologis tanpa uji terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis φ, (2) buktikan homomorfisma, (3) hitung ker(φ), (4) periksa surjektif, (5) buktikan terbuka atau pakai kekompakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada (3), φ = det: U(n) → S^1 kontinu surjektif dengan ker = SU(n); karena U(n) kompak, U(n)/SU(n) ≅_{top} S^1. Latihan: buktikan C^* / R_+ ≅_{top} S^1 memakai z ↦ z / |z|.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isomorfisma aljabar murni tanpa kontinuitas.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6.D dan 8.A. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa peta φ bersifat terbuka pada domain tak kompak seperti R^n atau GL(n, R).</p>
  </details>
  <details>
  <summary><h3>C. Mengidentifikasi ruang koset G / H saat H tidak normal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh geometris indah ketika G / H bukan grup melainkan ruang homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi SO(3) / SO(2) ≅ S^2 dan U(2) / U(1) ≅ S^3.</p>
  <h4>Poin bahasan</h4>
  <p>SO(3) beraksi transitif pada bola S^2 dengan penstabil kutub utara adalah SO(2) (rotasi sumbu-z). Karena SO(3) kompak dan S^2 Hausdorff, bijeksi orbit-stabilizer otomatis homeomorfisma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SO(n) / SO(n−1) ≅ S^{n-1}; U(n) / U(n−1) ≅ S^{2n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan evaluasi pada satu titik dasar p_0 ∈ X: g ↦ g · p_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: evaluasi matriks R ∈ SO(3) pada vektor e_3 = (0, 0, 1) menghasilkan bola S^2 dengan penstabil rotasi xy-plane ≅ SO(2). Latihan: identifikasi ruang koset O(3) / O(2) (hasil: S^2 juga).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema orbit-stabilizer umum untuk aksi grup dibahas lengkap di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan langsung menuju Buku 38. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7 &amp; 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira SO(3) / SO(2) memiliki struktur grup (SO(2) tidak normal di SO(3)).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung ruang kuotien pada produk dan subgrup diskret</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyederhanaan (G × H) / (K × L) ≅_{top} (G / K) × (H / L).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan bentuk topologis (R × S^1) / (Z × {1}) dan (R × R) / (Z × √2 Z).</p>
  <h4>Poin bahasan</h4>
  <p>Pada kasus pertama, kuotien berlaku per faktor menghasilkan (R/Z) × S^1 = S^1 × S^1 = T^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q_1 × q_2 adalah peta kuotien karena q_1 dan q_2 keduanya peta terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta produk peta terbuka tetap terbuka agar tidak terjebak syarat umum peta kuotien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: (R^2) / (Z × Z) ≅ T^2; (C^*) / {2^n : n ∈ Z} ≅ S^1 × S^1 = T^2 (melalui koordinat polar!). Latihan: identifikasi C^* / {±1} (homeomorfik dengan C^* melalui z ↦ z^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas foliasi Kronecker secara analitis.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 3.B dan 6.A. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan hasil (R/Z) × (R/Z) tanpa memverifikasi subgrupnya benar-benar berupa produk K × L.</p>
  </details>
  <details>
  <summary><h3>E. Latihan sifat kekompakan kuotien dari grup tak kompak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa grup tak kompak seperti R^n dapat memiliki kuotien kompak terhadap subgrup diskret (lattice).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa GL(n, R) / SL(n, R) tak kompak namun R^n / Z^n kompak.</p>
  <h4>Poin bahasan</h4>
  <p>R^n / Z^n adalah citra kontinu dari kubus kompak [0, 1]^n sehingga kompak. Sebaliknya, GL(n, R) / SL(n, R) ≅ R^* tidak kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup tak kompak / lattice kokompak = ruang kompak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari himpunan kompak K ⊆ G (domain fundamental) yang memotong setiap koset gH minimal satu kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: untuk Z ≤ R, domain fundamental kompaknya adalah [0, 1] karena setiap bilangan real x berbeda bilangan bulat dari suatu t ∈ [0, 1]. Latihan: sebutkan domain fundamental kompak bagi Z^2 ≤ R^2 (hasil: [0, 1]^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kokompakitas SL(n, Z) dalam SL(n, R).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita Bab 15. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kuotien grup tak kompak selalu tak kompak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita simetri yang dapat digerakkan</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan persoalan aplikasi rotasi, robotika, dan sinyal periodik ke dalam model grup topologis.</p>
  <details>
  <summary><h3>A. Menggerakkan benda tegar 2D: grup E(2) dan SE(2)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan posisi dan orientasi robot beroda di lantai datar sebagai grup topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan struktur manifold dan operasi pada SE(2) = R^2 ⋊ SO(2).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap konfigurasi ditentukan oleh posisi (x, y) ∈ R^2 dan sudut hadap θ ∈ S^1; perkaliannya menggabungkan rotasi dan translasi secara kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SE(2) homeomorfik sebagai ruang dengan R^2 × S^1 (dim 3), tetapi BUKAN produk langsung sebagai grup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa non-komutativitas: berputar 90° lalu maju 1 meter berbeda hasil dari maju 1 meter lalu berputar 90°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang konfigurasi SE(2) terhubung-jalur dan lokal kompak namun tidak kompak (karena R^2 tak terbatas). Latihan: hitung dimensi grup gerak benda tegar 3D SE(3) = R^3 ⋊ SO(3) (dim = 3 + 3 = 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kinematika balik robotika.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2.C dan 2.E. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis SE(2) sebagai grup produk langsung R^2 × S^1 (keliru secara aljabar).</p>
  </details>
  <details>
  <summary><h3>B. Rotasi kamera 3D dan penghindaran gimbal lock dengan S^3</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara topologis mengapa kuaternion satuan S^3 lebih unggul daripada tiga sudut Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan fakta peta peliput ganda SU(2) ≅ S^3 → SO(3) bersifat kontinu dan bebas singularitas lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga sudut Euler (roll, pitch, yaw) gagal membentuk peta global mulus pada SO(3) sehingga memunculkan singularitas gimbal lock saat pitch = ±90°; sebaliknya S^3 adalah grup topologis kompak mulus tanpa singularitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SO(3) ≅ S^3 / {±1} ≅ RP^3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap rotasi sudut θ terhadap sumbu satuan u diwakili oleh kuaternion q = cos(θ/2) + sin(θ/2) u ∈ S^3 (dengan q dan −q menghasilkan rotasi yang sama!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rotasi 360° (θ = 2π) memetakan q = 1 ke q = −1 di S^3 — menggambarkan sabuk peliput ganda (plate trick). Latihan: hitung kuaternion q bagi rotasi 180° terhadap sumbu-z (hasil: q = k).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma interpolasi SLERP secara komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kegunaan nyata Bab 2.F dan 10.C. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kuaternion q dan −q menghasilkan dua rotasi fisik berbeda di R^3.</p>
  </details>
  <details>
  <summary><h3>C. Jam dinding dan sinyal periodik sebagai grup S^1 dan T^2</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan fase osilator harmonis dan pergeseran waktu periodik pada grup kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penjumlahan fase sebagai operasi grup topologis S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal periodik periode P hidup pada R / PZ ≅ S^1; dua osilator independen hidup pada torus T^2 = S^1 × S^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio frekuensi rasional ⇒ lintasan tertutup di T^2; irasional ⇒ lintasan padat (dense) di T^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji rasio ω_1 / ω_2 ∈ Q untuk menentukan apakah pola sinyal berulang setelah waktu T tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika ω_1 = 1 dan ω_2 = √2, kurva (e^{2πit}, e^{2πi√2 t}) tidak pernah kembali ke titik awal tetapi mendekati setiap titik T^2 sedekat mungkin. Latihan: berapa kali osilator 1 dan 2 berputar saat ω_1 = 2 dan ω_2 = 3 sampai kembali ke (1, 1)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema ergodik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.C dan 7.C ke fisika gelombang. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lintasan irasional pada T^2 lama-kelamaan mengisi seluruh T^2 secara bijektif (padat, bukan surjektif!).</p>
  </details>
  <details>
  <summary><h3>D. Perubahan skala dan penguatan sinyal pada (R_+, ·)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan faktor perbesaran (gain) dan pelemahan sinyal dalam skala desibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan isomorfisma grup topologis logaritma ln: (R_+, ·) → (R, +).</p>
  <h4>Poin bahasan</h4>
  <p>Mengalikan dua penguatan g_1 · g_2 di (R_+, ·) berubah menjadi penjumlahan ln(g_1) + ln(g_2) di (R, +), dan membalik penguatan menjadi negasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala dB = 20 log_{10}(g) adalah isomorfisma grup topologis (R_+, ·) → (R, +).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta isomorfisma untuk mengubah masalah perkalian kontinu menjadi penjumlahan linier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penguatan 10× adalah +20 dB; penguatan 0,1× (inversnya) adalah −20 dB. Latihan: periksa kontinuitas inversi di sekitar g = 1 pada skala desibel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter frekuensi.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2.B. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi logaritma untuk faktor penguatan negatif (tidak berada di R_+).</p>
  </details>
  <details>
  <summary><h3>E. Mengelompokkan simetri kontinu pola tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Membedakan simetri diskret (kisi Z^2) dari simetri kontinu (translasi R^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi subgrup tertutup diskret di dalam grup translasi kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Kristal 2D mempertahankan simetri translasi oleh subgrup diskret Z^2 ⊂ R^2 sehingga ruang sel satuannya berupa kuotien kompak T^2 = R^2 / Z^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup translasi kontinu R^2; grup kisi kristal Z^2 (diskret kokompak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah subgrup simetri memuat titik limit di luar dirinya untuk membedakan simetri diskret dari kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder memiliki simetri translasi kontinu 1 arah (R) dan rotasi kontinu (S^1), membentuk grup R × S^1. Latihan: tentukan grup simetri orientasi sebuah bola padat berpusat di titik asal (SO(3)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi 17 grup wallpaper.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 menuju penilaian visual Bab 16. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira subgrup simetri kristal memiliki titik akumulasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir sifat grup dari gambar</h2></summary>
<p><strong>Catatan:</strong> Melatih intuisi geometris untuk menilai apakah sebuah ruang yang digambarkan dapat menjadi grup topologis.</p>
  <details>
  <summary><h3>A. Uji titik batas dan titik cabang (homogenitas visual)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan homogenitas Bab 1.D untuk langsung mencoret ruang yang memiliki titik istimewa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ketidakmungkinan struktur grup pada [0, 1], D^2, huruf 'T', dan kerucut.</p>
  <h4>Poin bahasan</h4>
  <p>Karena setiap dua titik pada grup topologis dihubungkan oleh homeomorfisma, tidak boleh ada titik yang tampak 'berbeda secara lokal' (seperti titik ujung, sudut cabang, atau puncak kerucut).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik ujung / titik cabang / titik singular ⇒ BUKAN grup topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: apakah setiap titik di gambar memiliki lingkungan lokal yang tampak persis sama?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [0, 1] punya titik ujung 0, 1 (berbeda dari titik tengah 1/2) sehingga bukan grup topologis. Latihan: gunakan uji ini untuk mencoret kerucut tertutup {(x, y, z) : z = √(x^2 + y^2)} dari kelas grup topologis? (Hati-hati: kerucut topologis itu homeomorfik dengan R^2, jadi lulus uji homogenitas!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas karakterisasi manifold homogen.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1.D secara visual. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertipu oleh titik sudut visual padahal secara topologis homeomorfik dengan bidang (seperti puncak kerucut).</p>
  </details>
  <details>
  <summary><h3>B. Uji karakteristik Euler: χ(G) = 0 untuk grup Lie kompak berdimensi ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan fakta bahwa setiap grup Lie kompak berdimensi positif memiliki medan vektor tak nol di mana-mana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan χ ≠ 0 untuk mencoret bola S^2, RP^2, dan CP^n.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan menggeser satu vektor singgung tak nol v ∈ T_e G memakai translasi kiri (L_g)_*(v), terbentuk medan vektor tak nol di seluruh G; menurut Teorema Poincaré–Hopf, ini memaksa χ(G) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G grup Lie kompak, dim(G) ≥ 1 ⇒ χ(G) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa χ(M) untuk permukaan kompak: di antara semua permukaan tertutup, hanya torus T^2 (dan botol Klein K) yang χ = 0 (K dicoret oleh π_1 tak abelian!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^2 memiliki χ = 2 ≠ 0, RP^2 memiliki χ = 1 ≠ 0, Σ_2 memiliki χ = −2 ≠ 0 — ketiganya mustahil menjadi grup Lie kompak! Latihan: gunakan uji ini untuk mencoret S^4 (χ = 2) dan CP^2 (χ = 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Poincaré–Hopf berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 36 Bab 7 dengan grup Lie. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan χ(G) = 0 pada grup Lie berdimensi 0 (grup hingga G memiliki χ(G) = |G| ≥ 1!).</p>
  </details>
  <details>
  <summary><h3>C. Uji kekompakan dan keterbatasan gambar di R^n</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dari sketsa tertutup/terbatas di R^n apakah grup topologis bersifat kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan gambar terbatas tertutup (O(2), S^1) dari tak terbatas (R, R^*, GL(n, R)).</p>
  <h4>Poin bahasan</h4>
  <p>Pada R^n, subgrup tertutup kompak ⇔ terbatas (Heine–Borel). Jika kurva atau permukaan grup meluas ke tak hingga (seperti garis atau hiperbola), maka grup tak kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subgrup tertutup di R^n: kompak ⇔ tertutup dan terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek kedua syarat: apakah grup menyertakan titik batasnya (tertutup) dan apakah normanya terbatas?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva hiperbola xy = 1 di R^2 homeomorfik dengan R^* (tak terbatas → tak kompak). Latihan: apakah bola satuan S^3 di R^4 kompak? (Ya, tertutup dan terbatas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kekompakan pada ruang berdimensi tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2.E dan Bab 8. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bola terbuka B(0, 1) kompak hanya karena terbatas.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir komponen dari potongan gambar yang terpisah</h3></summary>
  <p><strong>Catatan:</strong> Membaca banyaknya koset G / G_0 langsung dari potongan terhubung pada gambar grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh komponen tampak identik secara topologis.</p>
  <h4>Poin bahasan</h4>
  <p>Karena setiap komponen adalah translasi gG_0, seluruh potongan terhubung pada gambar grup topologis wajib homeomorfik satu sama lain!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ g, h ∈ G, komponen C(g) ≅ C(h).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah gambar terdiri atas satu lingkaran dan satu garis terpisah (S^1 ⊔ R), maka ruang tersebut pasti BUKAN grup topologis!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^1 ⊔ S^1 (dua lingkaran identik) dapat menjadi grup topologis (Z/2Z × S^1), tetapi S^1 ⊔ {p} mustahil. Latihan: apakah R^2 ⊔ R dapat diberi struktur grup topologis? (Tidak, beda dimensi komponen!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang homogen tak terhubung umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.C secara visual. Sumber: Folland, G. B. (2016), Bab 2 Prop. 2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat bahwa semua komponen grup topologis harus homeomorfik.</p>
  </details>
  <details>
  <summary><h3>E. Merangkum uji kelayakan grup topologis pada permukaan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan uji π_1 abelian (Bab 10.B) dan uji χ = 0 (Bab 16.B) untuk seluruh permukaan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa torus T^2 adalah satu-satunya permukaan tertutup yang menjadi grup Lie.</p>
  <h4>Poin bahasan</h4>
  <p>Dari daftar semua permukaan tertutup (S^2, T^2, Σ_g, RP^2, K, N_k): hanya T^2 dan K yang χ = 0; K gugur karena π_1(K) tak abelian; tersisa hanya T^2!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan tertutup grup Lie ⇔ T^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan: hasil ini menjadi ilustrasi paling elegan bagaimana sifat aljabar dan topologi saling mengunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk dimensi 1 tertutup terhubung, satu-satunya adalah S^1; untuk dimensi 2 tertutup terhubung, satu-satunya adalah T^2. Latihan: periksa mengapa untuk dimensi 3 bola S^3 justru kembali menjadi grup Lie (karena χ(S^3) = 0 dan kuaternion!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasikan grup Lie kompak dimensi 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum hubungan ke fisika Bab 17. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan χ = 0 saja sudah cukup tanpa menyaring K memakai π_1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Grup topologis dan fisika</h2></summary>
<p><strong>Catatan:</strong> Memberikan gambaran ringkas peran grup topologis dan grup Lie kompak dalam fisika modern.</p>
  <details>
  <summary><h3>A. Simetri kontinu ruang-waktu dan grup SO(3), O(3)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan rotasi dan pencerminan ruang tiga dimensi dengan grup matriks kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan komponen rotasi murni SO(3) dari pencerminan tak proper (det = −1).</p>
  <h4>Poin bahasan</h4>
  <p>Invariansi hukum fisika terhadap rotasi kontinu diwakili oleh aksi SO(3); penambahan transformasi paritas (pencerminan) memperbesar grup menjadi O(3) = SO(3) × {±I}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>O(3) = SO(3) ∪ (−I)·SO(3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda determinan (+1 vs −1) untuk menentukan apakah transformasi menjaga arah tangan (chirality).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hukum gravitasi Newton invarian di bawah seluruh O(3), sedangkan interaksi lemah melanggar paritas (hanya SO(3)). Latihan: mengapa −I berada di pusat O(3)? (Karena komut dengan semua matriks).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup Lorentz SO^+(1, 3) secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.E dan 15.B dengan fisika klasik. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan rotasi murni SO(3) dengan seluruh O(3).</p>
  </details>
  <details>
  <summary><h3>B. Konsep spinor dan peliput ganda SU(2) → SO(3)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara topologis mengapa partikel spin-1/2 kembali ke tandanya setelah rotasi 720°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan dua nilai ±I ∈ ker(SU(2) → SO(3)) dengan sifat non-trivial π_1(SO(3)) = Z/2Z.</p>
  <h4>Poin bahasan</h4>
  <p>Loop rotasi 360° di SO(3) adalah generator non-trivial π_1(SO(3)) = Z/2Z sehingga terangkat menjadi jalur dari I ke −I di SU(2) ≅ S^3; butuh dua kali putaran (720°) agar kembali ke I di SU(2)!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_1(SO(3)) = Z/2Z; peliput universal: SU(2) ≅ S^3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Representasi spinor hidup di grup peliput universal SU(2) alih-alih di SO(3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks Pauli membentuk basis bagi ruang singgung di I pada SU(2). Latihan: hitung elemen SU(2) yang mewakili rotasi 360° (hasil: −I).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar Clifford atau persamaan Dirac.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 10.C dan 10.E. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 360° selalu berupa loop yang dapat dikerutkan menjadi titik di SO(3).</p>
  </details>
  <details>
  <summary><h3>C. Grup gauge kompak U(1), SU(2), dan SU(3)</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan peran ketiga grup Lie kompak abelian/tak abelian sebagai landasan Model Standar fisika partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dimensi dan kekompakan ketiga grup gauge klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Elektromagnetisme: U(1) ≅ S^1 (dim 1, abelian). Gaya lemah/elektrolemah: SU(2) (dim 3, kompak terhubung). Gaya kuat (QCD): SU(3) (dim 8, kompak terhubung).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup gauge Model Standar: U(1) × SU(2) × SU(3) (dimensi total 1 + 3 + 8 = 12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta Bab 9.B untuk menghitung dimensi total 1 + 3 + 8 = 12 (terkait 12 boson gauge!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produk langsung ketiga grup kompak terhubung ini tetap merupakan grup Lie kompak terhubung berdimensi 12. Latihan: hitung jumlah dimensi U(1) × SU(2) × SU(3) bila SU(3) diganti SU(4) (1 + 3 + 15 = 19).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori medan kuantum atau berkas utama (principal bundles).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9.B dengan konteks sains populer akurat. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar dimensi U(n) (n^2) dengan dimensi SU(n) (n^2 − 1).</p>
  </details>
  <details>
  <summary><h3>D. Simetri fase dan deret Fourier sebagai analisis harmonis pada S^1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat bahwa karakter kontinu grup kompak S^1 tepat adalah fungsi e^{2πint}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan seluruh homomorfisma kontinu S^1 → S^1 dengan mode frekuensi Fourier.</p>
  <h4>Poin bahasan</h4>
  <p>Homomorfisma kontinu χ_n: S^1 → S^1 berbentuk z ↦ z^n (n ∈ Z), yang pada model R/Z adalah t ↦ e^{2πint}. Himpunan semua karakter (grup dual Pontryagin Ŝ^1) isomorfik dengan Z diskret!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ŝ^1 = Hom_cont(S^1, S^1) ≅ Z; Ẑ ≅ S^1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dualitas ini adalah inti mengapa sinyal kontinu periodik (S^1) memiliki spektrum frekuensi diskret (Z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada grup kompak abelian S^1, seluruh representasi tak tereduksi berdimensi 1 dan tepat berupa χ_n(t) = e^{2πint}. Latihan: apa grup dual bagi torus T^2 = S^1 × S^1? (Z^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian teorema dualitas Pontryagin penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7.E ke analisis harmonis. Sumber: Folland, G. B. (2016), Bab 4 §4.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal non-periodik pada R memiliki spektrum diskret (dual dari R adalah R sendiri).</p>
  </details>
  <details>
  <summary><h3>E. Jembatan konseptual menuju Buku 38 (Aksi Grup dan Ruang Orbit)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh teori grup topologis yang dibangun di sini segera dipakai untuk membedah ruang orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan tiga peran grup topologis dalam aksi grup kontinu G × X → X.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 37 fokus pada sifat internal G; Buku 38 fokus pada cara G menggerakkan titik di ruang eksternal X, membentuk orbit G·x, penstabil G_x, dan kuotien G \ X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup Topologis (Buku 37) → Aksi Grup, Orbit, Penstabil, Kuotien (Buku 38).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat tiga teorema yang paling sering dipakai ulang di Buku 38: homogenitas, subgrup tertutup/diskret, dan kekompakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh transisi: grup S^1 pada Bab 18 akan beraksi pada S^3 (aksi Hopf) untuk menghasilkan ruang orbit S^2 di Buku 38. Latihan reflektif: sebutkan satu sifat grup G yang langsung membuat ruang orbit mudah ditangani (kekompakan G).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membuktikan teorema ruang orbit di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terpadu S^1 Bab 18. Sumber: Lee, J. M. (2011), Introduction to Topological Manifolds (Ed. 2), Bab 7 &amp; 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan kuotien G/H terhadap subgrup dengan kuotien umum ruang orbit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus grup putaran lingkaran</h2></summary>
<p><strong>Catatan:</strong> Sintesis akhir Buku 37 dengan membedah secara menyeluruh grup lingkaran S^1 dari lima sudut pandang.</p>
  <details>
  <summary><h3>A. Empat wujud isomorfik grup putaran lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh model S^1 yang tersebar lintas bab menjadi satu daftar ekuivalensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan isomorfisma grup topologis antara S^1, U(1), SO(2), dan R / Z.</p>
  <h4>Poin bahasan</h4>
  <p>S^1 = {z ∈ C : |z| = 1}; U(1) = {1×1 matriks uniter}; SO(2) = {rotasi 2×2}; R / Z = grup kuotien penjumlahan modulo 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 ≅_{top} U(1) ≅_{top} SO(2) ≅_{top} R / Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta θ ↦ e^{iθ} ↦ R(θ) untuk berpindah bebas antar keempat model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perkalian e^{iα}·e^{iβ} pada S^1 tepat bersesuaian dengan perkalian matriks R(α)R(β) = R(α + β) pada SO(2) dan [α/2π] + [β/2π] pada R/Z. Latihan: tuliskan matriks SO(2) yang bersesuaian dengan z = i ∈ S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi dimensi tinggi SO(2).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2.C, 2.E, dan 6.D. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2π saat membandingkan model R/Z dengan model sudut radian R/(2πZ).</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi kekontinuan dan kekompakan S^1</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan langsung seluruh uji Bab 3 dan Bab 8 pada S^1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa m, i, basis lingkungan simetris, serta sifat kompak abelian terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Perkalian (z, w) ↦ zw dan inversi z ↦ z̄ kontinu sebagai pembatasan dari C; S^1 tertutup dan terbatas di C sehingga kompak; busur terbuka {e^{iθ} : |θ| &lt; ε} membentuk basis lingkungan simetris di 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 adalah grup Lie kompak, abelian, terhubung, berdimensi 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan: kekompakan S^1 otomatis menjamin bahwa setiap homomorfisma kontinu bijektif dari S^1 ke grup Hausdorff adalah isomorfisma topologis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk lingkungan W = {e^{iθ} : |θ| &lt; ε}, akar kuadrat lingkungannya adalah U = {e^{iθ} : |θ| &lt; ε/2}. Latihan: buktikan S^1 memenuhi sifat tanpa subgrup kecil (NSS) memakai ε = π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran Lebesgue terstandar pada S^1.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3, 4, dan 8 dalam satu kasus nyata. Sumber: Folland, G. B. (2016), Bab 2 §2.1–2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jarak garis lurus biasa di R^2 alih-alih panjang busur saat menjelaskan sudut tanpa menyatakan ekuivalensinya.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi seluruh subgrup tertutup S^1</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dikotomi menakjubkan: setiap subgrup tertutup dari S^1 adalah salah satu dari hanya tiga kemungkinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan subgrup tertutup H ≤ S^1 pasti berupa {1}, grup hingga C_n, atau seluruh S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Lewat prapeta q^{-1}(H) ≤ R, setiap subgrup tertutup dari R adalah {0}, aZ (a &gt; 0), atau R; memetakan kembali ke R/Z menghasilkan {1}, C_n (akar satuan ke-n), atau seluruh S^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subgrup tertutup S^1 = {{1}} ∪ {C_n : n ≥ 1} ∪ {S^1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Subgrup tak tertutup yang padat di S^1 diperoleh dengan mengambil α ∈ R \ Q lalu membentuk ⟨e^{2πiα}⟩ = {e^{2πikα} : k ∈ Z}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan {e^{2πik√2} : k ∈ Z} adalah subgrup tak hingga yang padat di S^1 sehingga penutupnya adalah seluruh S^1. Latihan: tentukan semua elemen dari subgrup tertutup C_4 ⊂ S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasikan subgrup tak tertutup S^1.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.A, 5.D, dan 6.B. Sumber: Folland, G. B. (2016), Bab 2 §2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S^1 memiliki subgrup tertutup tak hingga yang sejati (seperti Z di R).</p>
  </details>
  <details>
  <summary><h3>D. Seluruh homomorfisma kontinu dan ruang kuotien S^1</h3></summary>
  <p><strong>Catatan:</strong> Mendaftarkan secara tuntas peta S^1 → S^1 serta hasil kuotien S^1 / C_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa S^1 / C_n selalu isomorfik topologis kembali dengan S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Peta kontinu φ_n(z) = z^n (n ≥ 1) adalah homomorfisma surjektif dari grup kompak S^1 ke Hausdorff S^1 dengan ker(φ_n) = C_n; menurut Bab 6.D dan 8.A, S^1 / C_n ≅_{top} S^1!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 / C_n ≅_{top} S^1 untuk setiap n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup tunjukkan φ_n(z) = z^n surjektif kontinu dengan kernel tepat berisi akar satuan ke-n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kuotien S^1 / {±1}, identitas peta z ↦ z^2 langsung membuktikan ruang kuotien tersebut tetap berupa lingkaran S^1 (sehingga RP^1 ≅ S^1). Latihan: verifikasi bahwa peta z ↦ z^0 mengirim seluruh S^1 ke {1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat homologi peta z ↦ z^n.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6.D, 7.D, dan 8.A. Sumber: Hatcher, A. (2002), Algebraic Topology, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S^1 / {±1} berupa setengah lingkaran tertutup [0, π] (ujungnya teridentifikasi kembali menjadi lingkaran!).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Buku 37 dan transisi menuju Buku 38</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh hasil utama Buku 37 menggunakan cermin grup S^1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan teori kontinuitas, persekitaran identitas, kuotien, dan grup Lie sebelum memasuki aksi grup.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pelajaran inti: (1) kontinuitas bersama μ(g, h) = gh^{-1}; (2) homogenitas mereduksi sifat lokal ke e; (3) T_0 ⇒ T_1 ⇒ T_2 ⇒ T_3; (4) G/H Hausdorff ⇔ H tertutup; (5) π_1(G) abelian dan G kompak ⇒ bijeksi kontinu otomatis isomorfisma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 adalah prototipe sempurna grup topologis kompak terhubung abelian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa Bab 11.E setiap kali menghadapi grup topologis baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh transisi ke Buku 38: setelah mengenal S^1 secara utuh, Buku 38 akan membiarkan grup diskret maupun kontinu seperti Z/2Z dan S^1 beraksi pada berbagai ruang untuk membentuk ruang orbit seperti RP^n, CP^n, dan torus terlipat. Latihan reflektif: bandingkan ketiga model utama yang dipelajari pada Rumpun 08 sejauh ini (CW, grup topologis, dan ruang kuotien).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai mendefinisikan aksi grup umum di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 37 menuju Buku 38 (Aksi Grup pada Ruang). Sumber: Folland, G. B. (2016), Bab 2 §2.1–2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan grup topologis dengan grup abstrak tanpa memeriksa kontinuitas dan ketertutupan.</p>
  </details>
</details>
