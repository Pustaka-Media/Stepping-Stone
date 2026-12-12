<h1>Aksi Grup: Orbit, Stabilizer, dan Kombinatorika Simetri</h1>

<h2>Daftar Bab Buku 15</h2>

<details>
<summary><h2>Bab 1: Aksi kiri dan konsistensi operasi</h2></summary>
<p><strong>Catatan:</strong> Aksi grup menghubungkan operasi abstrak grup G dengan transformasi terstruktur pada himpunan X tanpa mewajibkan adanya operasi aljabar di X.</p>

<details>
<summary><h3>A. Dua aksioma aksi kiri</h3></summary>
<p><strong>Catatan:</strong> Sebuah pemetaan G × X → X dinamai aksi kiri apabila memenuhi aksioma identitas dan aksioma kompatibilitas asosiatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan definisi aksi kiri grup G pada himpunan X serta menguji kedua aksiomanya pada pemetaan konkret.</p>
<h4>Poin bahasan</h4>
<p>Berbeda dari operasi biner pada himpunan tunggal, aksi kiri mengambil satu unsur grup g ∈ G dan satu titik x ∈ X lalu memberi titik baru g·x ∈ X. Dua syarat mutlak harus terpenuhi bagi semua g, h ∈ G dan x ∈ X: unsur identitas grup e tidak mengubah titik apa pun, dan penerapan berurutan h lalu g = penerapan produk gh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi kiri grup G pada himpunan X (dinamai G-himpunan) adalah pemetaan · : G × X → X, (g, x) ↦ g·x yang memenuhi: (1) e·x = x ∀x ∈ X; dan (2) (gh)·x = g·(h·x) ∀g, h ∈ G dan x ∈ X.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji kandidat rumus φ(g, x) = g·x: 1) pastikan nilai g·x selalu berada kembali di X (ketertutupan); 2) substitusi g = e dan periksa apakah e·x = x ∀x ∈ X; 3) hitung (gh)·x dan bandingkan dengan g·(h·x) ∀g, h ∈ G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uji apakah G = (ℤ, +) beraksi di kiri pada X = ℝ² melalui rumus n·(u, v) = (u + 2n, v − n). 1) Untuk setiap n ∈ ℤ dan (u, v) ∈ ℝ², hasil (u + 2n, v − n) jelas anggota ℝ². 2) Identitas di (ℤ, +) adalah n = 0, sehingga 0·(u, v) = (u + 0, v − 0) = (u, v). 3) Untuk m, n ∈ ℤ, (m + n)·(u, v) = (u + 2(m + n), v − (m + n)) = ((u + 2n) + 2m, (v − n) − m) = m·(n·(u, v)). Hasil akhir: Kedua aksioma terpenuhi sehingga pemetaan tersebut adalah aksi kiri yang sah. Verifikasi: Ambil m = 3, n = −1, (u, v) = (5, 4); (3 + (−1))·(5, 4) = 2·(5, 4) = (9, 2), sedangkan 3·((−1)·(5, 4)) = 3·(3, 5) = (9, 2). Latihan: Uji apakah G = GL₂(ℝ) beraksi di kiri pada X = ℝ² melalui A·v = Av (perkalian matriks-vektor baku).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada syarat aksioma aksi kiri secara abstrak; bijektif setiap transformasi dibahas di B dan contoh gagalnya aksi dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Membangun fondasi seluruh Buku 15 dari prasyarat definisi grup (Buku 12) menuju bukti bijektivitas di B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §1.7 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>B. Setiap unsur memberi bijeksi</h3></summary>
<p><strong>Catatan:</strong> Dari dua aksioma aksi kiri saja, setiap g ∈ G otomatis mendefinisikan pemetaan bijektif λ_g : X → X dengan invers λ_{g⁻¹}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan pemetaan geser σ_g(x) = g·x selalu injektif dan surjektif ∀g ∈ G.</p>
<h4>Poin bahasan</h4>
<p>dapat dibalik pada transformasi σ_g tidak perlu diasumsikan terpisah karena muncul langsung dari keberadaan invers g⁻¹ di G. Komposisi σ_{g⁻¹} ∘ σ_g memetakan setiap titik ke (g⁻¹g)·x = e·x = x, demikian pula σ_g ∘ σ_{g⁻¹} = id_X.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap g ∈ G, pemetaan transformasi yang diinduksi oleh g adalah σ_g : X → X dengan σ_g(x) = g·x, yang adalah anggota grup simetrik Sym(X) karena (σ_g)⁻¹ = σ_{g⁻¹}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari invers transformasi aksi pada titik y ∈ X, terapkan g⁻¹·y dan verifikasi bahwa g·(g⁻¹·y) = (gg⁻¹)·y = e·y = y serta g⁻¹·(g·x) = (g⁻¹g)·x = x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi grup siklik ℤ₆ pada himpunan X = {0, 1, 2, 3, 4, 5} lewat k·x = (x + k) mod 6. Untuk g = 4, tentukan σ₄ dan inversnya. 1) Hitung σ₄(x) = (x + 4) mod 6, memberi 0↦4, 1↦5, 2↦0, 3↦1, 4↦2, 5↦3. 2) Invers aditif di ℤ₆ adalah g⁻¹ = 2, sehingga σ₂(y) = (y + 2) mod 6. Hasil akhir: σ₄ adalah bijeksi di Sym(X) dengan invers σ₂. Verifikasi: σ₂(σ₄(3)) = σ₂(1) = 3 dan σ₄(σ₂(5)) = σ₄(1) = 5. Latihan: Untuk aksi GL₂(ℝ) pada ℝ² lewat A·v = Av, tentukan rumus eksplisit invers dari σ_A dengan A = [[2, 1], [1, 1]].</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan bijektivitas tiap σ_g; penggabungan seluruh σ_g menjadi homomorfisme G → Sym(X) dibahas di Bab 2A.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan aksioma subbab A dan menjadi jembatan langsung menuju representasi permutasi di Bab 2A. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §1.7 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>C. Aksi trivial</h3></summary>
<p><strong>Catatan:</strong> Aksi grup tidak harus menggerakkan titik; memetakan setiap pasangan (g, x) ke x tetap adalah aksi yang sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali aksi trivial beserta ciri orbit singleton dan kernel penuhnya sebagai kasus batas dalam klasifikasi aksi.</p>
<h4>Poin bahasan</h4>
<p>Aksi trivial membuktikan ukuran grup G tidak memaksa adanya pergerakan di X. Pada aksi trivial, seluruh grup bertindak seolah-olah identitas saja, sehingga pemetaan ke Sym(X) meruntuhkan seluruh G ke permutasi identitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi trivial dari G pada X didefinisikan oleh g·x = x ∀g ∈ G dan x ∈ X. Pada aksi ini, setiap titik bertetap global dan seluruh grup G menjadi kernel aksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa e·x = x dan (gh)·x = x = g·(h·x); catat bahwa aksi trivial adalah satu-satunya aksi dengan seluruh G menstabilkan setiap titik X.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau G = S₃ (berorde 6) yang beraksi pada X = {a, b, c, d} secara trivial: π·x = x ∀π ∈ S₃ dan x ∈ X. 1) Untuk π = (1 2 3) dan x = b, diperoleh (1 2 3)·b = b. 2) Untuk π = (1 2) dan σ = (2 3), ((1 2)(2 3))·c = (1 2 3)·c = c, = (1 2)·((2 3)·c) = (1 2)·c = c. Hasil akhir: Seluruh 6 permutasi memberi id_X pada X. Verifikasi: Tidak ada dua titik berbeda yang saling terhubung oleh aksi sehingga X terpecah menjadi 4 orbit berukuran 1. Latihan: Tentukan syarat pada |G| agar aksi trivial dari G pada X berfaithful (setia).</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas aksi trivial murni sebagai kasus dasar; konsep umum kernel dan faithfulness dibahas terstruktur di Bab 2C–2D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi subbab B dengan kasus ekstrem saat seluruh σ_g = id_X dan memberi pembanding bagi aksi natural di subbab D. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>D. Aksi natural permutasi</h3></summary>
<p><strong>Catatan:</strong> Grup simetrik S_n beserta subgrupnya beraksi pada himpunan indeks {1, 2, ..., n} melalui evaluasi fungsi bijektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan aksi natural S_n (dan subgrup seperti A_n serta D_n) pada himpunan indeks {1, ..., n} sesuai konvensi komposisi kanan-ke-kiri.</p>
<h4>Poin bahasan</h4>
<p>Setiap permutasi σ ∈ S_n adalah bijeksi pada {1, 2, ..., n}, sehingga σ·i = σ(i) otomatis memenuhi aksioma aksi kiri apabila komposisi ditulis sebagai (στ)(i) = σ(τ(i)). Subgrup apa pun H ≤ S_n mewarisi aksi natural ini melalui pembatasan domain ke H.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi natural S_n pada X = {1, 2, ..., n} adalah pemetaan S_n × X → X : σ·i = σ(i), dengan komposisi fungsi (στ)·i = σ(τ(i)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung (στ)·i pada notasi siklus (konvensi kanan-ke-kiri): 1) tentukan j = τ(i) dari faktor kanan τ; 2) tentukan σ(j) dari faktor kiri σ; 3) cocokkan dengan siklus hasil perkalian στ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Di S₄, ambil σ = (1 3 4) dan τ = (1 2)(3 4), dan hitung (στ)·3 serta σ·(τ·3). 1) Hitung τ·3 = τ(3) = 4, lalu σ·(τ·3) = σ(4) = 1. 2) Hitung produk siklus στ = (1 3 4)(1 2)(3 4) dengan melacak tiap titik (1↦2↦2, 2↦1↦3, 3↦4↦1, 4↦3↦4), sehingga στ = (1 2 3). 3) Evaluasi (στ)·3 = (1 2 3)(3) = 1. Hasil akhir: (στ)·3 = 1 = σ·(τ·3). Verifikasi: Cek seluruh 4 titik untuk στ = (1 2 3): i=1→2→2, i=2→1→3, i=3→4→1, i=4→3→4, cocok sempurna dengan (1 2 3). Latihan: Hitung (στ)·i ∀i ∈ {1, 2, 3, 4} dengan σ = (2 4) dan τ = (1 2 3 4).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aksi natural di himpunan titik {1, ..., n}; aksi S_n pada himpunan bagian berukuran k atau tupel dibahas di Bab 14 dan 16.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan kalkulus permutasi Buku 13 dengan kerangka aksi grup dan menjadi prototipe bagi pemetaan ke Sym(X) di Bab 2. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §1.7 dan §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>E. Formula yang gagal sebagai aksi</h3></summary>
<p><strong>Catatan:</strong> Banyak rumus yang tampak wajar—seperti konjugasi terbalik g⁻¹xg atau perkalian kanan xg—gagal menjadi aksi kiri karena membalik urutan faktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendeteksi dan membuktikan kegagalan kandidat rumus aksi kiri menggunakan contoh tandingan eksplisit pada grup non-abelian.</p>
<h4>Poin bahasan</h4>
<p>Pada grup non-abelian, urutan faktor (gh)·x terhadap g·(h·x) sering kali terbalik apabila rumus tidak menempatkan invers dengan benar. Menguji rumus pada grup non-abelian terkecil seperti S₃ segera menyingkap pelanggaran aksioma kedua (atau aksioma identitas bila ada pemetaan konstan).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kandidat rumus ★ : G × X → X gagal menjadi aksi kiri apabila terdapat x ∈ X sehingga e ★ x ≠ x, atau terdapat g, h ∈ G dan x ∈ X sehingga (gh) ★ x ≠ g ★ (h ★ x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengaudit kandidat rumus ★: 1) cek e ★ x = x; 2) jabarkan (gh) ★ x dan g ★ (h ★ x) secara simbolik; 3) jika muncul urutan terbalik hg alih-alih gh, pilih dua unsur tak komutatif di S₃ untuk memberi contoh tandingan numerik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uji apakah rumus g ★ x = xg (perkalian kanan di G = X = S₃) adalah aksi kiri. 1) Cek identitas: e ★ x = xe = x (lolos). 2) Cek asosiatif: (gh) ★ x = x(gh), sedangkan g ★ (h ★ x) = g ★ (xh) = (xh)g = xhg. 3) Ambil g = (1 2), h = (2 3), dan x = e di S₃. Hitung (gh) ★ e = e((1 2)(2 3)) = (1 2 3), sedangkan g ★ (h ★ e) = (1 2) ★ (2 3) = (2 3)(1 2) = (1 3 2). Hasil akhir: Karena (1 2 3) ≠ (1 3 2), rumus g ★ x = xg bukan aksi kiri. Verifikasi: Penggantian menjadi g ★ x = xg⁻¹ memulihkan (gh) ★ x = x(gh)⁻¹ = xh⁻¹g⁻¹ = g ★ (h ★ x) menjadi aksi kiri yang sah. Latihan: Buktikan dengan contoh tandingan di S₃ bahwa rumus g ★ x = g⁻¹xg bukan aksi kiri.</p>
<h4>Batas Cakupan</h4>
<p>Khusus membahas audit kegagalan aksi kiri (tidak membahas teori umum aksi kanan kecuali sebagai catatan pembalik invers).</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dengan pagar anti-kesalahan sebelum melangkah ke sudut pandang homomorfisme di Bab 2. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §1.7 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Aksi sebagai homomorfisme ke permutasi</h2></summary>
<p><strong>Catatan:</strong> Setiap aksi kiri grup G pada X berpadanan bijektif dengan homomorfisme grup Φ : G → Sym(X) yang dinamai representasi permutasi.</p>

<details>
<summary><h3>A. Peta aksi ke Sym(X)</h3></summary>
<p><strong>Catatan:</strong> Mengumpulkan seluruh transformasi bijektif σ_g ke satu pemetaan Φ(g) = σ_g memberi homomorfisme grup dari G ke Sym(X).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan pemetaan Φ : G → Sym(X) dengan Φ(g) = σ_g adalah homomorfisme grup.</p>
<h4>Poin bahasan</h4>
<p>Aksioma kompatibilitas (gh)·x = g·(h·x) bila diterjemahkan ke bahasa fungsi berbunyi σ_{gh}(x) = (σ_g ∘ σ_h)(x) ∀x ∈ X. Akibatnya, Φ(gh) = Φ(g) ∘ Φ(h), tepat memenuhi definisi homomorfisme grup dari Buku 14.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi permutasi yang diasosiasikan dengan aksi kiri G pada X adalah homomorfisme Φ : G → Sym(X) : Φ(g)(x) = g·x ∀g ∈ G dan x ∈ X.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membangun Φ pada himpunan hingga X = {x₁, ..., x_m}: 1) daftarkan nilai g·x_i ∀generator g ∈ G; 2) tuliskan tiap Φ(g) sebagai permutasi pada indeks {1, ..., m}; 3) verifikasi Φ(gh) = Φ(g) ∘ Φ(h) pada generator.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi grup dihedral D₄ = ⟨r, s | r⁴ = s² = e, srs = r⁻¹⟩ pada 4 titik sudut bujur sangkar yang diberi label X = {1, 2, 3, 4} berurutan melingkar, dengan r memutar 90° (1→2→3→4→1) dan s mencerminkan terhadap sumbu melalui 1 dan 3 (menukar 2 dan 4). 1) Tentukan Φ(r) = (1 2 3 4) ∈ S₄ dan Φ(s) = (2 4) ∈ S₄. 2) Hitung Φ(sr) = Φ(s)Φ(r) = (2 4)(1 2 3 4) = (1 4)(2 3), dan Φ(r⁻¹s) = (1 4 3 2)(2 4) = (1 4)(2 3). Hasil akhir: Φ : D₄ → S₄ adalah homomorfisme dengan Φ(r) = (1 2 3 4) dan Φ(s) = (2 4). Verifikasi: Cek relasi srs = r⁻¹ lewat Φ: (2 4)(1 2 3 4)(2 4) = (1 4 3 2) = Φ(r)⁻¹. Latihan: Susun representasi permutasi Φ : ℤ₃ → S₃ untuk aksi penjumlahan modulo 3 pada {0, 1, 2}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konstruksi Φ dari aksi yang sudah diberikan; konstruksi arah balik dari homomorfisme ke aksi dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan bijeksi Bab 1B dengan teori homomorfisme Buku 14 dan langsung dipadankan dengan arah sebaliknya di subbab B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §1.7 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>B. Dari homomorfisme ke aksi</h3></summary>
<p><strong>Catatan:</strong> setiap homomorfisme grup ψ : G → Sym(X) mendefinisikan aksi kiri yang sah melalui rumus g·x = ψ(g)(x).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonstruksi aksi kiri dari sebarang homomorfisme ψ : G → Sym(X) dan membuktikan korespondensi bijektif antara aksi dan representasi permutasi.</p>
<h4>Poin bahasan</h4>
<p>Dua sudut pandang—aksi sebagai pemetaan G × X → X dan aksi sebagai homomorfisme G → Sym(X)—adalah hal yang sama secara matematis. Pengetahuan tentang homomorfisme (kernel, citra, teorema isomorfisme) karenanya langsung berlaku ∀aksi grup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan homomorfisme ψ : G → Sym(X), aksi kiri induksi didefinisikan oleh g·x = ψ(g)(x). Karena ψ(e) = id_X dan ψ(gh) = ψ(g) ∘ ψ(h), kedua aksioma aksi kiri terpenuhi otomatis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menurunkan aksi dari ψ : G → Sym(X): 1) pastikan ψ benar-benar homomorfisme; 2) tetapkan g·x := ψ(g)(x); 3) cek e·x = ψ(e)(x) = x dan (gh)·x = ψ(gh)(x) = (ψ(g) ∘ ψ(h))(x) = g·(h·x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Diberikan homomorfisme tanda sgn : S₃ → {±1} ≅ Sym({A, B}) dengan sgn(π) = 1 memetakan ke id dan sgn(π) = −1 memetakan ke transposisi (A B). 1) Tentukan aksi S₃ pada X = {A, B}: (1 2)·A = B karena sgn((1 2)) = −1, sedangkan (1 2 3)·A = A karena sgn((1 2 3)) = 1. 2) Hitung ((1 2)(1 2 3))·A = (2 3)·A = B, = (1 2)·((1 2 3)·A) = (1 2)·A = B. Hasil akhir: Homomorfisme ψ = sgn memberi aksi sah S₃ pada 2 titik. Verifikasi: Unsur identitas () memetakan A↦A dan B↦B karena sgn(()) = 1. Latihan: Tentukan aksi grup ℤ₄ pada {1, 2} yang diinduksi oleh homomorfisme ψ(k) = (1 2)^(k mod 2).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ekuivalensi dua definisi aksi; analisis kernel homomorfisme Φ dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi korespondensi dua arah dengan subbab A dan membuka analisis kernel di C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §1.7 dan §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>C. Kernel aksi</h3></summary>
<p><strong>Catatan:</strong> Kernel aksi adalah himpunan unsur grup yang bertindak sebagai identitas di seluruh X, dan otomatis normal di G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan kernel aksi G-himpunan serta memanfaatkan normalitasnya untuk mendeteksi subgrup normal.</p>
<h4>Poin bahasan</h4>
<p>Karena aksi G pada X setara dengan homomorfisme Φ : G → Sym(X), kernel Φ adalah {g ∈ G | g·x = x ∀x ∈ X}. Mengidentifikasi kernel aksi sering kali menjadi cara tercepat membuktikan keberadaan subgrup normal tak trivial di G.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kernel dari aksi G pada X didefinisikan sebagai ker(Φ) = {g ∈ G | g·x = x, ∀x ∈ X}. Karena ker(Φ) adalah kernel homomorfisme, selalu berlaku ker(Φ) ⊴ G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung ker(Φ): 1) tulis syarat g·x = x ∀elemen basis atau seluruh x ∈ X; 2) cari irisan solusi g ∈ G memenuhi seluruh persamaan secara serempak; 3) verifikasi hasilnya adalah subgrup normal G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi grup quaternion Q₈ = {±1, ±i, ±j, ±k} pada himpunan X = {±i, ±j, ±k} melalui konjugasi q·x = qxq⁻¹. 1) Hitung aksi q = −1: (−1)x(−1)⁻¹ = (−1)x(−1) = x ∀x ∈ X, sehingga −1 ∈ ker(Φ). 2) Hitung aksi q = i pada x = j: iji⁻¹ = iji(−1) = k(−i) = −j ≠ j, sehingga i ∉ ker(Φ); demikian pula −i, ±j, ±k membalik tanda unsur lain. Hasil akhir: ker(Φ) = {1, −1} ⊴ Q₈ berorde 2. Verifikasi: Indeks [Q₈ : ker(Φ)] = 8/2 = 4 dan Q₈/{±1} ≅ V₄ terbenam dalam S₆ melalui aksi pada 6 unsur. Latihan: Tentukan kernel aksi GL₂(ℝ) pada himpunan garis melalui titik asal di ℝ² melalui perkalian matriks.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi dan perhitungan kernel aksi; kasus saat kernel = {e} dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan teori kernel Buku 14 pada representasi permutasi subbab A–B dan menjadi dasar bagi aksi faithful di subbab D. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>D. Aksi faithful</h3></summary>
<p><strong>Catatan:</strong> Aksi dinamai faithful (setia) apabila kernelnya trivial, sehingga dua unsur grup berbeda selalu menginduksi permutasi berbeda pada X.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan faithful aksi dan menyimpulkan penyematan (embedding) G ↪ Sym(X).</p>
<h4>Poin bahasan</h4>
<p>Apabila ker(Φ) = {e}, maka homomorfisme Φ : G → Sym(X) berinjektif. Jadi, G isomorfik terhadap subgrup citra Φ(G) ≤ Sym(X), yang berarti struktur G dapat direpresentasikan tanpa kehilangan informasi sebagai permutasi atas X.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi G pada X dinamai faithful apabila ker(Φ) = {e}, yakni g·x = x ∀x ∈ X hanya dipenuhi oleh g = e. Ekuivalennya, Φ : G → Sym(X) injektif dan G ≅ Φ(G) ≤ Sym(X).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan aksi berfaithful: 1) asumsikan g·x = x berlaku ∀x ∈ X; 2) pilih satu atau beberapa titik uji x₀ ∈ X sehingga g·x₀ = x₀ memaksa g = e (atau hitung |ker(Φ)| = 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Buktikan aksi D₃ (grup simetri segitiga beraturan, orde 6) pada himpunan 3 titik sudut {1, 2, 3} berfaithful, sedangkan aksi D₄ pada himpunan 2 diagonalnya tidak faithful. 1) Pada D₃, setiap unsur g selain e memindahkan sedikitnya satu titik sudut (rotasi r mengirim 1↦2; refleksi s mengirim 2↦3), sehingga ker(Φ) = {e} dan Φ : D₃ → S₃ injektif (bahkan isomorfisme). 2) Pada D₄, rotasi 180° (r²) memetakan tiap diagonal ke dirinya sendiri (diagonal {1, 3} tetap {1, 3}, diagonal {2, 4} tetap {2, 4}), sehingga r² ∈ ker(Φ) ≠ {e}. Hasil akhir: Aksi D₃ pada 3 sudut faithful (G ↪ S₃), sedangkan aksi D₄ pada 2 diagonal tidak faithful (kernel memuat ⟨r²⟩). Verifikasi: |D₄| = 8 &gt; |S₂| = 2, sehingga menurut prinsip rumah merpati Φ : D₄ → S₂ mustahil injektif. Latihan: Tunjukkan bahwa aksi SL₂(ℝ) pada ℝ² melalui perkalian matriks berfaithful.</p>
<h4>Batas Cakupan</h4>
<p>Membahas injektivitas Φ; pemfaktoran aksi tidak faithful lewat grup hasil bagi dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan kernel subbab C untuk menetapkan kriteria penyematan dan menyiapkan Teorema Cayley di Bab 7. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>E. Melewati quotient kernel</h3></summary>
<p><strong>Catatan:</strong> Setiap aksi G pada X yang tidak faithful selalu menurunkan aksi faithful dari hasil bagi G/ker(Φ) pada himpunan X yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memfaktorkan aksi tak faithful melalui grup hasil bagi G/K (dengan K = ker(Φ)) dan membuktikan keterdefinisian baik serta faithful-nya.</p>
<h4>Poin bahasan</h4>
<p>Menurut Teorema Isomorfisme Pertama, pemetaan Φ : G → Sym(X) terfaktor menjadi G → G/K → Sym(X) dengan K = ker(Φ). Dua unsur dalam koset yang sama (gK = hK) memberi efek tepat sama pada setiap titik X, sehingga aksi G/K pada X terdefinisi baik dan selalu faithful.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika K = ker(Φ) ⊴ G, maka aksi terinduksi G/K pada X didefinisikan oleh (gK)·x = g·x, yang terdefinisi baik dan memiliki kernel trivial {K}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung K = ker(Φ). 2) Buktikan well-definedness: jika g₁K = g₂K, maka g₂ = g₁k untuk k ∈ K, sehingga g₂·x = (g₁k)·x = g₁·(k·x) = g₁·x. 3) Buktikan faithful: (gK)·x = x ∀x ∈ X ⇒ g ∈ K ⇒ gK = K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi ℤ₆ pada X = {0, 1, 2} dengan n·x = (x + 2n) mod 3. 1) Cari kernel K: n·x = x ∀x ⇔ 2n ≡ 0 (mod 3) ⇔ 3 | n, sehingga K = {0, 3} = ⟨3⟩ ⊴ ℤ₆. 2) Bentuk grup hasil bagi ℤ₆/K = {0+K, 1+K, 2+K} ≅ ℤ₃ dan definisikan (n+K)·x = (x + 2n) mod 3. 3) Cek keterdefinisian baik untuk wakil 1 dan 4 dalam 1+K: 1·0 = 2 mod 3 = 2, dan 4·0 = 8 mod 3 = 2. Hasil akhir: Aksi ℤ₆/⟨3⟩ pada {0, 1, 2} faithful dengan citra subgrup berorde 3 di S₃. Verifikasi: Hanya coset 0+K yang menstabilkan seluruh {0, 1, 2}, sedangkan 1+K mengirim 0↦2↦1↦0. Latihan: Faktorkan aksi Q₈ pada {±i, ±j, ±k} lewat konjugasi menjadi aksi faithful dari Q₈/{±1} ≅ V₄.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemfaktoran lewat kernel global aksi; kajian penstabil satu titik tertentu dimulai di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Teorema Isomorfisme Pertama (Buku 14) ke representasi permutasi subbab A–D. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Stabilizer titik dan subgroup</h2></summary>
<p><strong>Catatan:</strong> Alih-alih menuntut unsur grup menetapkan seluruh X, kita dapat membatasi fokus pada unsur-unsur yang menetapkan satu titik spesifik x ∈ X.</p>

<details>
<summary><h3>A. Definisi penstabil (stabilizer)</h3></summary>
<p><strong>Catatan:</strong> Penstabil titik x (G_x) adalah himpunan unsur g ∈ G yang memetakan x kembali ke dirinya sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan definisi formal stabilizer titik dan menghitung anggotanya pada aksi berhingga maupun kontinu.</p>
<h4>Poin bahasan</h4>
<p>Setiap titik x ∈ X memilih sekumpulan unsur grup yang tidak menggerakkan posisi x. Untuk titik yang berbeda, himpunan penstabilnya bisa berbeda, mencerminkan tingkat simetri lokal di sekitar titik tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G-himpunan X dan titik x ∈ X, stabilizer (penstabil) dari x dalam G adalah G_x = Stab_G(x) = {g ∈ G | g·x = x}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan G_x secara eksplisit: 1) tulis persamaan g·x = x sesuai rumus aksi; 2) selesaikan persamaan tersebut untuk g ∈ G; 3) daftarkan semua solusi dan catat ukurannya |G_x|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi S₄ pada X = {1, 2, 3, 4} dan hitung G₄ = Stab_{S₄}(4). 1) Syarat σ·4 = 4 berarti permutasi σ memetakan 4 ke 4, sehingga hanya dapat mempermutasikan {1, 2, 3}. 2) Himpunan semua permutasi pada {1, 2, 3} yang menetapkan 4 tepat isomorfik dengan S₃, berisi (), (1 2), (1 3), (2 3), (1 2 3), (1 3 2). Hasil akhir: G₄ = {(), (1 2), (1 3), (2 3), (1 2 3), (1 3 2)} berorde 6. Verifikasi: Untuk setiap σ ∈ G₄, evaluasi σ(4) = 4, sedangkan (1 4) ∉ G₄ karena (1 4)(4) = 1 ≠ 4. Latihan: Tentukan stabilizer titik v = (1, 0) ∈ ℝ² pada aksi SO₂(ℝ) melalui rotasi baku.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi dan enumerasi G_x; bukti bahwa G_x selalu membentuk subgrup dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Memindahkan fokus dari kernel global (Bab 2C) ke ketetapan lokal satu titik dan menjadi fondasi bagi subbab B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>B. Stabilizer adalah subgroup</h3></summary>
<p><strong>Catatan:</strong> Himpunan penstabil G_x selalu tertutup terhadap identitas, perkalian, dan invers sehingga membentuk subgrup G_x ≤ G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan G_x ≤ G ∀titik x ∈ X menggunakan uji subgrup baku.</p>
<h4>Poin bahasan</h4>
<p>Berbeda dengan himpunan unsur yang sekadar menggerakkan titik x ke y (yang bukan subgrup bila x ≠ y), kondisi g·x = x terjaga di bawah komposisi maupun invers. inilah yang memungkinkan penggunaan koset dari G_x dalam Teorema Orbit–Stabilizer di Bab 5.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap x ∈ X, G_x ≤ G. e ∈ G_x; jika g, h ∈ G_x maka gh ∈ G_x; dan jika g ∈ G_x maka g⁻¹ ∈ G_x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti tiga langkah: (1) e·x = x ⇒ e ∈ G_x; (2) jika g, h ∈ G_x, maka (gh)·x = g·(h·x) = g·x = x ⇒ gh ∈ G_x; (3) jika g ∈ G_x, terapkan g⁻¹ pada g·x = x untuk memperoleh x = e·x = (g⁻¹g)·x = g⁻¹·(g·x) = g⁻¹·x ⇒ g⁻¹ ∈ G_x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada aksi GL₂(ℝ) di ℝ², ambil titik x = (1, 0)ᵀ dan uji struktur subgrup dari G_x. 1) Hitung syarat A(1, 0)ᵀ = (1, 0)ᵀ untuk A = [[a, b], [c, d]] ∈ GL₂(ℝ): kolom pertama harus (1, 0)ᵀ, sehingga a = 1, c = 0, dan det(A) = d ≠ 0. Jadi G_x = {[[1, b], [0, d]] | b ∈ ℝ, d ∈ ℝ\{0}}. 2) Uji perkalian dua anggota: [[1, b₁], [0, d₁]][[1, b₂], [0, d₂]] = [[1, b₂ + b₁d₂], [0, d₁d₂]] ∈ G_x karena d₁d₂ ≠ 0. 3) Uji invers: [[1, b], [0, d]]⁻¹ = [[1, −b/d], [0, 1/d]] ∈ G_x. Hasil akhir: G_x terbukti adalah subgrup sejati GL₂(ℝ) (dan bukan subgrup normal). Verifikasi: Cek dengan b = 2, d = 3: [[1, 2], [0, 3]][[1, −2/3], [0, 1/3]] = [[1, 0], [0, 1]] = I₂. Latihan: Buktikan bahwa G_x untuk aksi rotasi-refleksi D₅ pada 5 sudut pentagon selalu berorde 2 dan adalah subgrup.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan G_x ≤ G (tidak selalu normal); hubungan antara stabilizer titik-titik dalam satu orbit dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan uji subgrup Buku 12 pada definisi subbab A dan menjadi prasyarat langsung pembentukan koset G/G_x di Bab 5. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>C. Stabilizer titik lain</h3></summary>
<p><strong>Catatan:</strong> Jika dua titik x dan y berada dalam satu orbit (y = g·x), maka penstabil keduanya saling konjugat: G_y = gG_x g⁻¹.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan rumus konjugasi stabilizer G_{g·x} = gG_x g⁻¹ serta menyimpulkan titik-titik seorbit memiliki stabilizer yang isomorfik.</p>
<h4>Poin bahasan</h4>
<p>Meskipun G_x dan G_y dapat berbeda sebagai himpunan bagian dari G, struktur abstraknya identik karena konjugasi adalah automorfisme dalam. Akibat langsungnya adalah |G_x| = |G_y| kapan pun x dan y terhubung oleh aksi grup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika y = g·x untuk g ∈ G dan x ∈ X, maka Stab_G(y) = g Stab_G(x) g⁻¹ = {ghg⁻¹ | h ∈ Stab_G(x)}, sehingga G_y ≅ G_x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti kesamaan dua arah: (⊆) jika k ∈ G_{g·x}, maka k·(g·x) = g·x ⇒ (g⁻¹kg)·x = x ⇒ g⁻¹kg ∈ G_x ⇒ k ∈ gG_x g⁻¹; (⊇) untuk h ∈ G_x, (ghg⁻¹)·(g·x) = (gh)·x = g·(h·x) = g·x ⇒ ghg⁻¹ ∈ G_{g·x}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada aksi D₄ = ⟨r, s⟩ di sudut bujur sangkar {1, 2, 3, 4} (r = (1 2 3 4), s = (2 4)), titik 1 dan 2 terhubung oleh 2 = r·1. Diketahui G₁ = {e, s} = {e, (2 4)}. Hitung G₂ memakai rumus konjugasi. 1) Hitung rsr⁻¹ = r(2 4)r⁻¹ = (1 3) (karena r memetakan 2↦3 dan 4↦1). 2) Di D₄, rsr⁻¹ = r²s, sehingga G₂ = rG₁r⁻¹ = {e, r²s}. Hasil akhir: G₂ = {e, (1 3)} = {e, r²s}, berorde 2 = |G₁|. Verifikasi: Cek langsung pada titik 2: (r²s)·2 = r²·4 = 2, sedangkan s·2 = 4 ≠ 2, membuktikan G₁ ≠ G₂ namun saling konjugat. Latihan: Jika G = S₄ beraksi pada himpunan pasangan tak terurut {i, j} dari {1, 2, 3, 4}, hitung G_{{1, 2}} dan turunkan G_{{2, 4}} dengan konjugasi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas hubungan stabilizer antar-titik dalam satu orbit; irisan stabilizer beberapa titik dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Memperluas subbab B dan menjelaskan mengapa ukuran orbit di Bab 5 hanya bergantung pada satu titik wakil. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1 (Latihan 4.1.1); Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>D. Stabilizer beberapa titik</h3></summary>
<p><strong>Catatan:</strong> Penstabil bersama dari sekumpulan titik S ⊆ X adalah irisan penstabil tiap titiknya: G_S = ⋂_{x ∈ S} G_x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan stabilizer titik demi titik (pointwise stabilizer) dari stabilizer himpunan (setwise stabilizer) dan menghitung irisannya.</p>
<h4>Poin bahasan</h4>
<p>Dalam geometri dan teori grup, menetapkan himpunan S secara titik demi titik (g·x = x untuk tiap x ∈ S) jauh lebih ketat daripada sekadar memetakan S ke dirinya sendiri (g·S = S). Penstabil titik demi titik selalu subgrup penstabil himpunan, bahkan menjadi subgrup normalnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subhimpunan S ⊆ X, stabilizer titik demi titik didefinisikan sebagai Fix_G(S) = {g ∈ G | g·x = x, ∀x ∈ S} = ⋂_{x ∈ S} G_x, sedangkan stabilizer himpunan adalah G_{S} = {g ∈ G | g·S = S}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari Fix_G(S): 1) tentukan G_x ∀x ∈ S; 2) ambil irisan himpunan seluruh G_x tersebut; 3) jika perlu bandingkan dengan G_{S} dengan mengikutsertakan permutasi internal di S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada aksi natural S₄ di {1, 2, 3, 4}, ambil S = {1, 2}. Bandingkan stabilizer titik demi titik Fix_{S₄}(S) dengan stabilizer himpunan G_{S}. 1) G₁ berisi 6 permutasi pada {2, 3, 4}, dan G₂ berisi 6 permutasi pada {1, 3, 4}. Irisannya Fix_{S₄}({1, 2}) = G₁ ∩ G₂ hanya mengizinkan permutasi pada {3, 4}, yaitu {(), (3 4)} berorde 2. 2) Stabilizer himpunan G_{{1, 2}} juga mengizinkan (1 2) menukar 1 dan 2, sehingga G_{{1, 2}} = {(), (1 2), (3 4), (1 2)(3 4)} berorde 4. Hasil akhir: Fix_{S₄}({1, 2}) berorde 2, sedangkan G_{{1, 2}} berorde 4 dan memuat Fix_{S₄}({1, 2}) sebagai subgrup normal berindeks 2. Verifikasi: Pada (1 2), (1 2)·{1, 2} = {2, 1} = {1, 2}, namun (1 2)·1 = 2 ≠ 1 sehingga (1 2) ∈ G_{{1, 2}} \ Fix_{S₄}({1, 2}). Latihan: Hitung G₁ ∩ G₂ ∩ G₃ untuk aksi S₅ pada {1, 2, 3, 4, 5}.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan stabilizer titik demi titik dan himpunan; kasus saat S = X mengarah langsung ke kernel aksi di E.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani stabilizer lokal subbab A–C dengan kernel global di E. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>E. Kernel versus stabilizer</h3></summary>
<p><strong>Catatan:</strong> Kernel aksi = irisan seluruh stabilizer titik di X: ker(Φ) = ⋂_{x ∈ X} G_x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan hubungan ker(Φ) = ⋂_{x ∈ X} G_x serta menjelaskan mengapa kernel selalu normal di G sedangkan G_x tidak harus normal.</p>
<h4>Poin bahasan</h4>
<p>Satu unsur g berada di kernel iff ia menetapkan setiap x ∈ X, yaitu g ∈ G_x ∀x ∈ X. Bila aksi bertransitif, seluruh G_x saling konjugat, sehingga irisan ⋂_{g ∈ G} gG_{x₀}g⁻¹ adalah subgrup normal terbesar dari G yang termuat di G_{x₀} (core subgrup).</p>
<h4>Definisi &amp; notasi</h4>
<p>ker(Φ) = ⋂_{x ∈ X} G_x. Selalu berlaku ker(Φ) ≤ G_x ≤ G ∀x ∈ X, dengan ker(Φ) ⊴ G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung kernel lewat stabilizer: 1) pilih titik uji x₁ dan tentukan G_{x₁}; 2) iris dengan G_{x₂} dari titik lain (jika transitif, cukup iris konjugat gG_{x₁}g⁻¹); 3) berhenti begitu irisan tinggal {e} (aksi faithful) atau stabil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi D₄ = ⟨r, s⟩ pada 4 sudut {1, 2, 3, 4} (r = (1 2 3 4), s = (2 4)). 1) Dari subbab C, G₁ = {e, s} dan G₂ = {e, r²s}. 2) Hitung irisannya: G₁ ∩ G₂ = {e, s} ∩ {e, r²s} = {e}. 3) Karena ker(Φ) = G₁ ∩ G₂ ∩ G₃ ∩ G₄ ⊆ G₁ ∩ G₂ = {e}, maka ker(Φ) = {e}. Hasil akhir: Aksi D₄ pada 4 sudut memiliki kernel trivial (faithful) meskipun tiap G_i berorde 2 dan tidak normal di D₄. Verifikasi: Cek normalitas G₁: r·s·r⁻¹ = r²s ∉ G₁, membuktikan G₁ tidak normal, sementara irisannya {e} normal. Latihan: Untuk aksi S₃ pada dirinya sendiri lewat konjugasi, hitung tiap stabilizer (centralizer) dan verifikasi irisannya = pusat Z(S₃) = {()}.</p>
<h4>Batas Cakupan</h4>
<p>Menutup perbandingan kernel dan stabilizer secara umum; analisis khusus core subgrup pada aksi koset dibahas di Bab 8C.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 2C dengan Bab 3A–3D dan menjadi pijakan bagi konsep core di Bab 8C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Orbit dan partisi himpunan</h2></summary>
<p><strong>Catatan:</strong> Sementara stabilizer melihat ke grup G, orbit melihat ke himpunan X untuk memetakan ke mana saja titik dapat berpindah.</p>

<details>
<summary><h3>A. Definisi orbit</h3></summary>
<p><strong>Catatan:</strong> Orbit dari titik x ∈ X adalah himpunan seluruh bayangan yang dapat dicapai dari x oleh unsur-unsur grup G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan orbit titik dan mendaftarkan elemen-elemen orbit secara lengkap pada aksi grup berhingga maupun tak hingga.</p>
<h4>Poin bahasan</h4>
<p>Orbit O_x (atau G·x) mengumpulkan seluruh titik yang terhubung ke x oleh aksi grup. Mengidentifikasi orbit membagi permasalahan besar pada himpunan X menjadi komponen-komponen simetri yang independen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G-himpunan X dan x ∈ X, orbit dari x di bawah G adalah G·x = Orb_G(x) = {g·x | g ∈ G} ⊆ X.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membangun G·x: 1) mulai dengan himpunan {x}; 2) terapkan pembangkit-pembangkit grup G (dan inversnya) secara berulang hingga tidak ada titik baru yang muncul; 3) kumpulkan seluruh titik yang tercapai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau subgrup H = ⟨(1 2 3), (4 5)⟩ ≤ S₅ (berorde 6) yang beraksi secara natural pada X = {1, 2, 3, 4, 5}. 1) Mulai dari x = 1: (1 2 3)·1 = 2, (1 2 3)²·1 = 3, dan (4 5) menetapkan 1, 2, 3. Jadi H·1 = {1, 2, 3}. 2) Mulai dari x = 4: (4 5)·4 = 5 dan (1 2 3) menetapkan 4, 5. Jadi H·4 = {4, 5}. Hasil akhir: X terpecah menjadi dua orbit: H·1 = {1, 2, 3} dan H·4 = {4, 5}. Verifikasi: Cek setiap pasangan dalam {1, 2, 3} dan {4, 5}: jumlah ukuran orbit 3 + 2 = 5 = |X|, dan tak ada unsur H yang memindahkan titik antar-kedua himpunan tersebut. Latihan: Tentukan orbit titik (3, 4) ∈ ℝ² di bawah grup rotasi SO₂(ℝ).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi dan komputasi orbit tunggal; struktur relasi ekuivalensi antar-titik dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Berpasangan dengan stabilizer (Bab 3) untuk membentuk dua pilar Teorema Orbit–Stabilizer di Bab 5. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>B. Relasi satu orbit</h3></summary>
<p><strong>Catatan:</strong> Relasi "y berada pada orbit yang = x" (y = g·x untuk g ∈ G) adalah relasi ekuivalensi pada himpunan X.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan refleksif, simetris, dan transitif dari relasi satu orbit menggunakan kedua aksioma aksi kiri beserta invers grup.</p>
<h4>Poin bahasan</h4>
<p>Ketiga relasi ekuivalensi berkorespondensi tepat satu-satu dengan ketiga aksioma grup dan aksi: refleksivitas dari unsur identitas e, simetri dari invers g⁻¹, dan transitivitas dari ketertutupan perkalian hg. Kelas ekuivalensi dari relasi ini tepat adalah orbit-orbit aksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Definisikan relasi ~ pada X dengan x ~ y iff terdapat g ∈ G sehingga y = g·x. Kelas ekuivalensi [x] = orbit G·x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti tiga sifat: (1) Refleksif: x = e·x ⇒ x ~ x; (2) Simetris: jika y = g·x, maka g⁻¹·y = g⁻¹·(g·x) = (g⁻¹g)·x = x ⇒ y ~ x; (3) Transitif: jika y = g·x dan z = h·y, maka z = h·(g·x) = (hg)·x ⇒ x ~ z.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada aksi G = ℤ₄ di X = ℤ₁₂ dengan k·x = (x + 3k) mod 12, tunjukkan simetris dan transitif antara x = 2, y = 5, z = 11. 1) y = 1·2 = (2 + 3) mod 12 = 5, maka invers 1 di ℤ₄ adalah 3, dan 3·5 = (5 + 9) mod 12 = 2 (simetris). 2) z = 2·5 = (5 + 6) mod 12 = 11, maka (2 + 1)·2 = 3·2 = (2 + 9) mod 12 = 11 = z (transitif). Hasil akhir: Titik {2, 5, 8, 11} membentuk satu kelas ekuivalensi modulo aksi. Verifikasi: Seluruh kelas ekuivalensi di ℤ₁₂ adalah {0, 3, 6, 9}, {1, 4, 7, 10}, dan {2, 5, 8, 11}, tiap berukuran 4. Latihan: Tunjukkan relasi satu orbit pada aksi konjugasi matriks GL₂(ℝ) di M₂(ℝ) (yakni relasi matriks serupa).</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan relasi ekuivalensi; konsekuensi partisinya pada himpunan X dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aksioma aksi dengan teori relasi ekuivalensi dan langsung memberi partisi di C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>C. Orbit disjoint atau sama</h3></summary>
<p><strong>Catatan:</strong> Dua orbit tidak pernah bertumpang tindih sebagian: ∀x, y ∈ X, berlaku G·x = G·y atau (G·x) ∩ (G·y) = ∅.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan partisi orbit dan menyusun persamaan penjumlahan kardinalitas himpunan berhingga dari ukuran orbit-orbitnya.</p>
<h4>Poin bahasan</h4>
<p>Karena orbit adalah kelas-kelas ekuivalensi, himpunan X terpartisi sempurna menjadi gabungan saling lepas dari orbit-orbitnya. Ketika X berhingga, |X| = jumlah ukuran seluruh orbit yang berbeda—dasar dari persamaan kelas (Bab 11) dan rumus Burnside (Bab 13).</p>
<h4>Definisi &amp; notasi</h4>
<p>X = ⊔_{i ∈ I} G·x_i (gabungan saling lepas atas himpunan wakil orbit {x_i}). Jika X berhingga, |X| = ∑_{i ∈ I} |G·x_i|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan (G·x) ∩ (G·y) ≠ ∅ ⇒ G·x = G·y: ambil z ∈ (G·x) ∩ (G·y), sehingga x ~ z dan z ~ y, lalu pakai transitivitas untuk memperoleh x ~ y. Untuk menghitung partisi X berhingga: daftarkan satu titik, temukan orbitnya, coret dari X, dan ulangi hingga X habis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi grup V₄ = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} pada himpunan 6 subhimpunan berukuran 2 dari {1, 2, 3, 4}: X = {{1,2}, {1,3}, {1,4}, {2,3}, {2,4}, {3,4}}. 1) Ambil x₁ = {1, 2}. Terapkan ketiga unsur tak identitas V₄: (1 2)(3 4)·{1, 2} = {1, 2}; (1 3)(2 4)·{1, 2} = {3, 4}; (1 4)(2 3)·{1, 2} = {4, 3} = {3, 4}. Jadi Orb({1, 2}) = {{1, 2}, {3, 4}}. 2) Ambil x₂ = {1, 3}; diperoleh Orb({1, 3}) = {{1, 3}, {2, 4}}. 3) Sisa elemen memberi Orb({1, 4}) = {{1, 4}, {2, 3}}. Hasil akhir: X terpartisi menjadi 3 orbit saling lepas tiap berukuran 2, dan 2 + 2 + 2 = 6 = |X|. Verifikasi: Tidak ada elemen V₄ yang memetakan {1, 2} ke {1, 3}, sehingga irisan antar-orbit memang kosong. Latihan: Tentukan partisi orbit dari aksi ⟨(1 2)(3 4)⟩ pada himpunan bagian berukuran 2 dari {1, 2, 3, 4}.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemartisian X menjadi orbit; kasus khusus ketika seluruh X hanya terdiri atas satu orbit dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Mengubah bukti relasi ekuivalensi subbab B menjadi dekomposisi kardinalitas yang kelak melahirkan persamaan kelas di Bab 11C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>D. Aksi transitif</h3></summary>
<p><strong>Catatan:</strong> Sebuah aksi dinamai transitif apabila himpunan X hanya memiliki satu orbit penuh, sehingga titik mana pun dapat dikirim ke titik lainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji ketransitifan aksi grup dan membedakan aksi transitif dari aksi tak transitif meskipun kernelnya trivial.</p>
<h4>Poin bahasan</h4>
<p>Pada aksi transitif, seluruh X berhomogen di mata grup G: tidak ada titik yang istimewa karena setiap stabilizer saling konjugat dan berukuran sama. Banyak hasil kuat—seperti pemodelan aksi oleh koset di Bab 8E—berlaku khusus untuk aksi transitif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi G pada X tak kosong dinamai transitif jika ∀x, y ∈ X terdapat g ∈ G dengan g·x = y (ekuivalen: G·x = X untuk suatu/semua x ∈ X).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji ketransitifan pada X: pilih satu titik pangkal x₀ ∈ X dan buktikan setiap y ∈ X dapat ditulis sebagai g·x₀; atau hitung |G·x₀| dan periksa apakah = |X|. Untuk menyangkal ketransitifan, tunjukkan satu invarian (misal panjang vektor atau orde unsur) berbeda antara dua titik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan aksi A₄ (berorde 12) pada X = {1, 2, 3, 4} dengan aksi A₄ pada Y = {pasangan berurut (i, j) dengan i ≠ j} (|Y| = 12) dan Z = ℝ² \ {(0, 0)} oleh SO₂(ℝ). 1) Pada X, (1 2)(3 4)·1 = 2, (1 2 3)·1 = 2, (1 3 2)·1 = 3, dan (1 4)(2 3)·1 = 4, sehingga A₄·1 = {1, 2, 3, 4} = X (transitif). 2) Pada Y, ambil (1, 2). Apakah (2, 1) dapat dicapai. Unsur A₄ yang mengirim 1↦2 dan 2↦1 harus memuat transposisi (1 2), sehingga sisa {3, 4} harus berupa (3 4) agar genap: (1 2)(3 4) ∈ A₄! Cek juga ke (1, 3): (2 3 4)·(1, 2) = (1, 3). A₄ transitif pada seluruh 12 pasangan (i, j) karena G_{(1, 2)} = {e} dan 12/1 = 12. 3) aksi SO₂(ℝ) pada ℝ² \ {(0, 0)} tidak transitif karena rotasi menjaga norma √(u² + v²), sehingga (1, 0) dan (2, 0) tidak pernah seorbit. Hasil akhir: Aksi A₄ pada {1, 2, 3, 4} dan pada pasangan terurut bertransitif; aksi SO₂(ℝ) pada ℝ² \ {(0, 0)} tidak transitif. Verifikasi: Pada aksi SO₂(ℝ), orbit titik (r, 0) adalah lingkaran berjari-jari r &gt; 0. Latihan: Tentukan apakah aksi konjugasi S₄ pada dirinya sendiri bertransitif.</p>
<h4>Batas Cakupan</h4>
<p>Membahas transitivitas tunggal (1-transitivitas); aksi dua-transitif dibahas di Bab 16B.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan konsep orbit subbab A–C dan menyiapkan penguraian aksi umum menjadi blok-blok transitif di E. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>E. Penguraian menjadi aksi transitif</h3></summary>
<p><strong>Catatan:</strong> Setiap G-himpunan X selalu dapat diurai menjadi gabungan saling lepas dari sub-himpunan G-invarian yang tiap beraksi secara transitif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mereduksi analisis sebarang aksi grup menjadi studi atas tiap komponen orbit transitifnya.</p>
<h4>Poin bahasan</h4>
<p>Karena setiap orbit O_i = G·x_i tertutup di bawah G (g ∈ G dan y ∈ O_i ⇒ g·y ∈ O_i), pembatasan aksi G ke O_i terdefinisi baik dan otomatis transitif. Prinsip dekomposisi ini menjadikan aksi transitif sebagai "atom" penyusun seluruh G-himpunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subhimpunan Y ⊆ X dinamai G-invarian jika g·Y ⊆ Y ∀g ∈ G. Setiap orbit G·x adalah subhimpunan G-invarian minimal yang tak kosong, sehingga aksi G |_{G·x} selalu transitif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Partisikan X menjadi orbit-orbit O₁, O₂, ..., O_k. 2) Pada tiap O_i, hitung representasi permutasi Φ_i : G → Sym(O_i) dan stabilizer wakil x_i. 3) Gabungkan kernel aksi global sebagai ker(Φ) = ⋂_{i=1}^k ker(Φ_i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi ℤ₄ = {0, 1, 2, 3} pada himpunan 6 titik X = {a, b, c, d, p, q} di mana generator 1 bertindak sebagai permutasi (a b c d)(p q). 1) Temukan dua orbit tak saling lepas: O₁ = {a, b, c, d} berukuran 4 dan O₂ = {p, q} berukuran 2. 2) Pada O₁, aksi ℤ₄ transitif dengan Φ₁(1) = (a b c d) dan ker(Φ₁) = {0}. Pada O₂, aksi ℤ₄ transitif dengan Φ₂(1) = (p q) dan ker(Φ₂) = {0, 2}. Hasil akhir: Aksi terurai menjadi gabungan aksi transitif pada O₁ dan O₂, dengan kernel global ker(Φ) = {0} ∩ {0, 2} = {0} (faithful). Verifikasi: (a b c d)(p q) memiliki orde kpk(4, 2) = 4, cocok dengan orde ℤ₄. Latihan: Uraikan aksi grup D₃ pada himpunan 6 sisi dan sudut segitiga menjadi komponen-komponen orbit transitifnya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas dekomposisi orbit hingga tingkat transitif; penghitungan ukuran tiap orbit melalui koset dibahas di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 dengan mereduksi aksi umum menjadi aksi transitif dan langsung memotivasi rumus ukuran orbit di Bab 5. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Orbit–stabilizer sebagai bijeksi koset</h2></summary>
<p><strong>Catatan:</strong> Teorema Orbit–Stabilizer bukan sekadar persamaan hitung, melainkan bijeksi kanonik antara koset kiri G/G_x dengan titik-titik dalam orbit G·x.</p>

<details>
<summary><h3>A. Map koset menuju orbit</h3></summary>
<p><strong>Catatan:</strong> Setiap koset kiri gG_x membawa titik x ke satu tujuan tunggal g·x, sehingga mendefinisikan pemetaan Ψ : G/G_x → G·x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan pemetaan kanonik Ψ(gG_x) = g·x dan memahami intuisi mengapa semua unsur dalam satu koset kiri memetakan x ke titik yang sama.</p>
<h4>Poin bahasan</h4>
<p>Jika kita ingin mengirim x ke y = g·x, kita bisa terlebih dahulu menerapkan transformasi apa pun h ∈ G_x yang membiarkan x diam, lalu menerapkan g. Karena itu seluruh koset gG_x mengirim x ke titik y yang identik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G-himpunan X dan x ∈ X, pemetaan orbit kanonik adalah Ψ : G/G_x → G·x : Ψ(gG_x) = g·x, dengan G/G_x menyatakan himpunan koset kiri G_x dalam G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung G_x. 2) Daftarkan seluruh koset kiri g₁G_x, g₂G_x, ... 3) Evaluasi g_i·x ∀wakil koset g_i untuk memperoleh titik-titik di G·x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi S₃ pada X = {1, 2, 3} dengan titik pangkal x = 1. 1) Stabilizer G₁ = {(), (2 3)}. 2) Koset kiri G₁ di S₃ adalah eG₁ = {(), (2 3)}, (1 2)G₁ = {(1 2), (1 2 3)}, dan (1 3)G₁ = {(1 3), (1 3 2)}. 3) Evaluasi Ψ pada tiap koset: Ψ(eG₁) = ()·1 = 1 (juga (2 3)·1 = 1); Ψ((1 2)G₁) = (1 2)·1 = 2 (juga (1 2 3)·1 = 2); Ψ((1 3)G₁) = (1 3)·1 = 3 (juga (1 3 2)·1 = 3). Hasil akhir: Ketiga koset kiri terpetakan ke tiga titik orbit {1, 2, 3}. Verifikasi: Setiap koset berukuran 2 dan kedua unsurnya mengirim 1 ke titik identik. Latihan: Susun pemetaan Ψ untuk aksi D₄ pada sudut {1, 2, 3, 4} dengan x = 1 dan G₁ = {e, s}.</p>
<h4>Batas Cakupan</h4>
<p>Memperkenalkan definisi Ψ; bukti formal bahwa Ψ bebas dari pemilihan wakil koset dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan koset kiri (Buku 12) dengan orbit (Bab 4) dan stabilizer (Bab 3) serta menyiapkan bukti well-definedness di subbab B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>B. Map bebas wakil</h3></summary>
<p><strong>Catatan:</strong> Pemetaan Ψ(gG_x) = g·x terdefinisi baik karena g₁G_x = g₂G_x mengakibatkan g₁·x = g₂·x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan secara aljabar bahwa nilai Ψ bebas dari wakil koset yang dipilih, serta mendeteksi kesalahan bila koset kanan dipakai secara keliru.</p>
<h4>Poin bahasan</h4>
<p>Menguji well-definedness adalah syarat wajib setiap pemetaan dari himpunan koset. Di sini kesamaan koset kiri g₁G_x = g₂G_x setara dengan g₁⁻¹g₂ ∈ G_x, yang berarti g₁⁻¹g₂ membiarkan x tetap, sehingga g₂·x = g₁·x.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan Ψ : G/G_x → G·x terdefinisi baik (well-defined) iff ∀g₁, g₂ ∈ G, g₁G_x = g₂G_x ⇒ g₁·x = g₂·x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti langsung: Asumsikan g₁G_x = g₂G_x. Maka g₂ = g₁h untuk h ∈ G_x. Akibatnya g₂·x = (g₁h)·x = g₁·(h·x) = g₁·x. Peringatan: memakai koset kanan G_x g untuk aksi kiri gagal karena hg·x tidak selalu = g·x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada aksi S₃ di {1, 2, 3} dengan x = 1 dan G₁ = {(), (2 3)}, tunjukkan bahwa koset kanan G₁(1 2) gagal memberi peta bebas wakil untuk aksi kiri. 1) Hitung G₁(1 2) = {(), (2 3)}(1 2) = {(1 2), (1 3 2)}. 2) Evaluasi titik 1 di bawah dua wakil dari koset kanan yang sama: (1 2)·1 = 2, sedangkan (1 3 2)·1 = 3 ≠ 2. 3) pada koset kiri (1 2)G₁ = {(1 2), (1 2 3)}, berlaku (1 2)·1 = 2 dan (1 2 3)·1 = 2. Hasil akhir: Koset kiri menjamin kebebasan wakil (nilai selalu 2), sedangkan koset kanan memberi konflik (2 vs 3). Verifikasi: (1 2)⁻¹(1 2 3) = (1 2)(1 2 3) = (2 3) ∈ G₁. Latihan: Buktikan well-definedness Ψ untuk koset kiri pada sebarang G-himpunan X.</p>
<h4>Batas Cakupan</h4>
<p>Khusus membuktikan kebebasan wakil (well-definedness) pemetaan Ψ; onto dan injektif dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti definisi subbab A dan membuka bukti bijektivitas di C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>C. Onto dan injektif orbit map</h3></summary>
<p><strong>Catatan:</strong> Pemetaan kanonik Ψ : G/G_x → G·x selalu surjektif (onto) dan injektif (satu-satu), sehingga adalah bijeksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan surjektif dan injektif dari Ψ serta menegaskan bahwa Ψ bahkan berG-ekuivarian.</p>
<h4>Poin bahasan</h4>
<p>Surjektivitas Ψ langsung mengikuti definisi orbit karena setiap unsur di G·x berbentuk g·x = Ψ(gG_x). Injektivitasnya adalah kebalikan langkah well-definedness: g₁·x = g₂·x memaksa (g₁⁻¹g₂)·x = x, sehingga g₁⁻¹g₂ ∈ G_x dan g₁G_x = g₂G_x.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan Ψ : G/G_x → G·x adalah bijeksi kanonik dengan tambahan h·Ψ(gG_x) = Ψ((hg)G_x) ∀h, g ∈ G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti surjektif: Ambil y ∈ G·x, maka ∃g ∈ G dengan y = g·x = Ψ(gG_x). Bukti injektif: Jika Ψ(g₁G_x) = Ψ(g₂G_x), maka g₁·x = g₂·x ⇒ (g₁⁻¹g₂)·x = e·x = x ⇒ g₁⁻¹g₂ ∈ G_x ⇒ g₁G_x = g₂G_x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada aksi G = ℤ pada ℝ melalui translasi n·r = r + 2n, ambil x = 0,5. Tentukan Ψ dan tunjukkan bijektifnya meskipun G dan X tak hingga. 1) Hitung stabilizer G_{0,5} = {n ∈ ℤ | 0,5 + 2n = 0,5} = {0}. 2) Koset kiri G/G_{0,5} adalah {{n} | n ∈ ℤ}, dan orbit G·0,5 = {0,5 + 2n | n ∈ ℤ}. 3) Ψ({n}) = 0,5 + 2n jelas surjektif ke seluruh orbit dan injektif karena 0,5 + 2n₁ = 0,5 + 2n₂ ⇒ n₁ = n₂. Hasil akhir: Ψ adalah bijeksi eksak antara ℤ/{0} dan {..., −1,5, 0,5, 2,5, ...}. Verifikasi: Cek ekuivariansi untuk m = 3 dan n = −1: m + Ψ({n}). 3·Ψ({−1}) = 3·(−1,5) = 4,5, = Ψ({3 + (−1)}) = Ψ({2}) = 0,5 + 4 = 4,5. Latihan: Buktikan injektivitas Ψ untuk aksi D₆ pada himpunan 6 sudut heksagon beraturan.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan bijektivitas Ψ bagi grup berhingga maupun tak hingga; rumus hitung kardinalitas untuk grup berhingga dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan subbab B dan langsung memberi Teorema Orbit–Stabilizer numerik di subbab D. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>D. Rumus ukuran orbit</h3></summary>
<p><strong>Catatan:</strong> Karena Ψ : G/G_x → G·x adalah bijeksi, ukuran orbit titik = indeks penstabilnya: |G·x| = [G : G_x] = |G| / |G_x|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan Teorema Orbit–Stabilizer |G| = |G·x| · |G_x| untuk menghitung ukuran grup simetri, ukuran orbit, maupun orde stabilizer.</p>
<h4>Poin bahasan</h4>
<p>Rumus |G·x| = [G : G_x] berlaku bahkan bila G tak hingga (menggunakan indeks), dan bagi grup berhingga G menjadi |G| = |G·x| · |G_x|. Kekuatan praktisnya luar biasa: untuk menghitung orde grup simetri objek geometris, kita cukup mengalikan jumlah posisi satu bagian yang dapat dicapai (|G·x|) dengan orde penstabil bagian itu (|G_x|).</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Orbit–Stabilizer: Untuk aksi grup G pada X dan titik x ∈ X, berlaku |G·x| = [G : G_x]. Jika G berhingga, maka |G| = |G·x| · |G_x|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tiga pola pakai: (1) Cari |G_x| jika |G| dan |G·x| diketahui: |G_x| = |G| / |G·x|; (2) Cari |G·x| jika |G| dan |G_x| diketahui: |G·x| = |G| / |G_x|; (3) Cari |G| dari objek simetris: |G| = (jumlah citra satu komponen) × (orde penstabil komponen itu).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung orde grup simetri rotasi kubus R ⊂ SO₃(ℝ) dengan menerapkan Teorema Orbit–Stabilizer pada himpunan X = {6 sisi kubus}. 1) Pilih satu sisi tetap f₀ (misal sisi atas). Setiap sisi kubus dapat diputar ke posisi atas dengan rotasi yang tepat, sehingga aksi R pada X transitif dan |R·f₀| = 6. 2) Hitung R_{f₀}, yaitu rotasi 3D yang menjaga sisi atas f₀ tetap di tempatnya: hanya rotasi terhadap sumbu vertikal melalui pusat f₀ sebesar 0°, 90°, 180°, dan 270°, sehingga |R_{f₀}| = 4. Hasil akhir: |R| = |R·f₀| · |R_{f₀}| = 6 × 4 = 24. Verifikasi: Hitung ulang memakai himpunan 8 titik sudut kubus: |R·v₀| = 8 (transitif pada 8 sudut) dan |R_{v₀}| = 3 (rotasi 120° terhadap diagonal ruang melalui v₀), memberi 8 × 3 = 24 yang identik. Latihan: Hitung orde grup simetri rotasi oktahedron beraturan dengan memakai sisi segitiga dan titik sudutnya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penerapan rumus hitung Orbit–Stabilizer; implikasi keterbagian pada klasifikasi aksi dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Mengubah bijeksi subbab C menjadi alat komputasi utama yang kelak dipakai di seluruh Bab 6–18. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>E. Orbit harus membagi ukuran grup</h3></summary>
<p><strong>Catatan:</strong> Untuk setiap aksi grup berhingga G pada X, panjang setiap orbit wajib menjadi pembagi dari |G|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan kendala keterbagian |G·x| | |G| untuk menyaring kemungkinan partisi orbit yang sah dan membuktikan ketidakmungkinan aksi transitif.</p>
<h4>Poin bahasan</h4>
<p>Karena |G| = |G·x| · |G_x| dengan keduanya bilangan bulat positif, tidak mungkin ada orbit berukuran 4 pada aksi grup berorde 10. Kendala aritmetika inilah yang menjadi kunci di balik pembuktian pusat p-group (Bab 12) dan analisis kelas konjugasi (Bab 11).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk grup berhingga G yang beraksi pada X, berlaku |G·x| | |G| ∀x ∈ X. Akibatnya, jika aksi bertransitif pada X berhingga, maka |X| | |G|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengaudit kemungkinan ukuran orbit aksi G pada X: 1) daftarkan semua pembagi positif dari |G|; 2) periksa apakah setiap ukuran orbit yang diklaim termasuk dalam daftar pembagi tersebut; 3) periksa apakah jumlah seluruh ukuran orbit = |X|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Misalkan grup G berorde 15 beraksi pada himpunan X berukuran 11. Tentukan seluruh kemungkinan ukuran orbit dan buktikan pasti ada minimal satu titik tetap. 1) Pembagi positif dari 15 adalah 1, 3, 5, dan 15. 2) Karena |X| = 11 &lt; 15, tidak mungkin ada orbit berukuran 15, sehingga tiap orbit hanya boleh berukuran 1, 3, atau 5. 3) Jika tidak ada orbit berukuran 1 (titik tetap), maka setiap orbit berukuran 3 atau 5. Persamaan 3a + 5b = 11 memiliki solusi bulat tak negatif a = 2, b = 1 (partisi 3 + 3 + 5 = 11 tanpa titik tetap). jika |X| = 7, persamaan 3a + 5b = 7 tidak punya solusi bulat tak negatif (b=0 memberi 3a=7; b=1 memberi 3a=2). Hasil akhir: Untuk |G| = 15 dan |X| = 11, ukuran orbit yang mungkin adalah kombinasi dari {1, 3, 5} berjumlah 11 (termasuk 3+3+5 tanpa titik tetap); sedangkan untuk |X| = 7, wajib ada minimal 1 titik tetap (misal 1+1+5 atau 1+3+3). Verifikasi: Cek 15 | 15 tidak dilanggar: 3 | 15, 5 | 15, 1 | 15, dan 3+3+5 = 11. Latihan: Buktikan bahwa setiap aksi grup berorde 21 pada himpunan berukuran 8 wajib memiliki sedikitnya satu titik tetap.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kendala keterbagian dasar dari Orbit–Stabilizer; aturan kongruensi khusus p-group dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 5 dengan konsekuensi aritmetika Teorema Orbit–Stabilizer yang langsung dipakai untuk analisis titik tetap di Bab 6 dan 12. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

</details>
<details>
<summary><h2>Bab 6: Bebas, reguler dan titik tetap</h2></summary>
<p><strong>Catatan:</strong> Kekuatan aksi diukur melalui himpunan titik tetap setiap unsur dan ketiadaan stabilizer tak trivial.</p>

<details>
<summary><h3>A. Aksi bebas</h3></summary>
<p><strong>Catatan:</strong> Aksi dinamai bebas apabila tidak ada unsur selain identitas memiliki titik tetap, sehingga setiap G_x = {e}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan kebebasan aksi dan menurunkan konsekuensi bahwa setiap orbit berpadanan bijektif dengan G.</p>
<h4>Poin bahasan</h4>
<p>Pada aksi bebas, hanya unsur identitas e yang dapat memetakan titik kembali ke dirinya sendiri. Akibat langsung Teorema Orbit–Stabilizer adalah setiap orbit pada aksi bebas berukuran tepat |G|, sehingga |G| wajib membagi |X| bila X berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi G pada X dinamai bebas (free) jika G_x = {e} ∀x ∈ X, yakni g·x = x untuk x ∈ X memaksa g = e.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji kebebasan: 1) tulis g·x = x ∀x ∈ X; 2) buktikan g = e. Jika ditemukan satu g ≠ e dan satu x₀ ∈ X dengan g·x₀ = x₀, aksi tidak bebas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi grup ℤ₃ = {0, 1, 2} pada himpunan 6 titik X = {0, 1, 2, 3, 4, 5} lewat k·x = (x + 2k) mod 6. 1) Uji k·x = x, yakni x + 2k ≡ x (mod 6) ⇔ 2k ≡ 0 (mod 6). 2) Untuk k ∈ {0, 1, 2}, nilai 2k adalah 0, 2, 4 mod 6, sehingga hanya k = 0 memenuhi 2k ≡ 0 (mod 6). Hasil akhir: G_x = {0} ∀x ∈ X, jadi aksi bebas dengan 2 orbit berukuran 3: {0, 2, 4} dan {1, 3, 5}. Verifikasi: Cek k = 1 pada x = 0 memberi 2 ≠ 0, dan k = 2 memberi 4 ≠ 0; jumlah ukuran orbit 3 + 3 = 6 = |X|. Latihan: Tentukan apakah aksi rotasi grup siklik ℤ₄ pada himpunan 4 titik sudut bujur sangkar berbebas.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada syarat bebas tanpa mewajibkan aksi bertransitif; penggabungan bebas dan transitif dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan stabilizer Bab 3 dan Orbit–Stabilizer Bab 5 untuk mendefinisikan aksi bebas sebelum memadukannya dengan transitivitas di subbab B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>B. Aksi reguler</h3></summary>
<p><strong>Catatan:</strong> Aksi dinamai reguler (atau transitif tajam) apabila ia sekaligus transitif dan bebas, sehingga tepat ada satu g ∈ G yang membawa x ke y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan keunikan unsur pemindah g pada aksi reguler serta menyimpulkan |G| = |X|.</p>
<h4>Poin bahasan</h4>
<p>Transitivitas menjamin eksistensi g ∈ G dengan g·x = y, sedangkan kebebasan menjamin ketunggalan g tersebut. Jadi, himpunan X dapat diidentifikasi secara bijektif dengan grup G sendiri begitu satu titik pangkal x₀ dipilih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi G pada X dinamai reguler jika aksi tersebut transitif dan bebas: ∀x, y ∈ X ada tepat satu g ∈ G sehingga g·x = y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buktikan transitivitas (satu orbit penuh G·x₀ = X). 2) Buktikan kebebasan (G_{x₀} = {e}). 3) Simpulkan |X| = |G·x₀| = |G| / |G_{x₀}| = |G|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi grup Klein V₄ = {e, a, b, c} pada himpunan 4 sudut persegi panjang X = {1, 2, 3, 4} (dengan a = (1 2)(3 4), b = (1 3)(2 4), c = (1 4)(2 3)). 1) Dari titik 1, V₄·1 = {e·1, a·1, b·1, c·1} = {1, 2, 3, 4} = X (transitif). 2) Hanya e yang memetakan 1↦1, sehingga G₁ = {e} (bebas, karena seluruh titik seorbit). Hasil akhir: Aksi V₄ pada 4 sudut persegi panjang adalah aksi reguler, dengan |X| = 4 = |V₄|. Verifikasi: Untuk pasangan x = 2 ke y = 3, satu-satunya unsur yang memetakan 2↦3 adalah c = (1 4)(2 3). Latihan: Buktikan bahwa aksi S₃ pada dirinya sendiri lewat translasi kiri berreguler, sedangkan aksinya pada {1, 2, 3} tidak reguler.</p>
<h4>Batas Cakupan</h4>
<p>Membahas aksi reguler secara umum; contoh kanonik translasi kiri pada G sendiri dibahas mendalam di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan transitivitas Bab 4D dengan kebebasan subbab A dan menjadi fondasi Teorema Cayley di Bab 7. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1–4.2; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>C. Titik tetap global</h3></summary>
<p><strong>Catatan:</strong> Himpunan titik tetap global X^G berisi semua titik di X yang tidak pernah digerakkan oleh unsur grup mana pun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan himpunan titik tetap global X^G dan menghubungkannya dengan orbit berukuran 1 serta persamaan kelas.</p>
<h4>Poin bahasan</h4>
<p>Titik x berada di X^G tepat ketika orbitnya hanyalah {x} dan penstabilnya adalah seluruh G. Dalam aksi konjugasi grup pada dirinya sendiri, X^G tepat menjadi pusat grup Z(G), sehingga ukuran X^G langsung mengukur bagian komutatif dari sistem.</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan titik tetap global (fixed points of G) adalah X^G = {x ∈ X | g·x = x, ∀g ∈ G} = {x ∈ X | G_x = G} = {x ∈ X | |G·x| = 1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan X^G: 1) cukup periksa syarat g·x = x untuk himpunan pembangkit S dari G (karena jika pembangkit menetapkan x, seluruh produk dan inversnya juga menetapkan x); 2) ambil irisan titik tetap seluruh pembangkit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan X^G untuk aksi D₄ = ⟨r, s⟩ pada himpunan 9 titik kisi X = {−1, 0, 1} × {−1, 0, 1} di bidang Kartesius (rotasi 90° r(u, v) = (−v, u) dan refleksi s(u, v) = (u, −v)). 1) Syarat r(u, v) = (u, v) memberi −v = u dan u = v, yang memaksa u = v = 0. 2) Uji titik (0, 0) terhadap pembangkit kedua s: s(0, 0) = (0, 0). Hasil akhir: X^{D₄} = {(0, 0)}, berisi 1 titik tetap global. Verifikasi: Seluruh 8 titik lain berpindah oleh r: misalnya (1, 0)↦(0, 1)↦(−1, 0)↦(0, −1) dan (1, 1)↦(−1, 1)↦(−1, −1)↦(1, −1). Latihan: Tentukan X^G untuk aksi S₃ pada dirinya sendiri lewat konjugasi g·x = gxg⁻¹.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada titik tetap serempak oleh seluruh grup X^G; titik tetap oleh satu unsur tunggal g dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Mempersiapkan pemisahan suku |X^G| dalam persamaan kelas Bab 11C dan kongruensi p-group Bab 12B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>D. Titik tetap unsur</h3></summary>
<p><strong>Catatan:</strong> Untuk satu unsur g ∈ G, himpunan titik tetap X^g = {x ∈ X | g·x = x} menghitung jumlah titik yang didiamkan oleh g saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung X^g dan |X^g| (atau Fix(g)) untuk berbagai tipe transformasi grup sebagai persiapan langsung Rumus Burnside.</p>
<h4>Poin bahasan</h4>
<p>Berbeda dari X^G yang menuntut ketetapan terhadap semua unsur G, X^g hanya menguji satu g pada satu waktu. Dua unsur yang saling konjugat dalam G selalu memiliki jumlah titik tetap yang sama: |X^{hgh⁻¹}| = |X^g|, karena h memetakan X^g secara bijektif ke X^{hgh⁻¹}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk g ∈ G, himpunan titik tetap unsur g adalah X^g = Fix_X(g) = {x ∈ X | g·x = x}, dengan X^G = ⋂_{g ∈ G} X^g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada aksi permutasi: |X^g| adalah jumlah siklus berpanjang 1 (titik diam) dalam dekomposisi siklus lengkap permutasi Φ(g). Untuk matriks linear A: X^A adalah ruang eigen λ = 1 (kernel dari A − I).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada aksi D₄ pada himpunan X = {4 sudut, 4 sisi} (|X| = 8) persegi, hitung |X^g| untuk g = r (rotasi 90°), g = r² (rotasi 180°), dan g = s (refleksi sumbu melalui dua sudut berseberangan). 1) Rotasi 90° r memutar ke-4 sudut dalam satu siklus-4 dan ke-4 sisi dalam satu siklus-4, jadi |X^r| = 0. 2) Rotasi 180° r² menukar sudut berseberangan dan menukar sisi berseberangan, jadi |X^{r²}| = 0. 3) Refleksi s melalui sudut 1 dan 3 menetapkan sudut 1 dan 3 (2 titik tetap), menukar sudut 2↔4, dan menukar sisi {1,2}↔{3,2} serta {1,4}↔{3,4}, jadi |X^s| = 2. Hasil akhir: |X^r| = 0, |X^{r²}| = 0, dan |X^s| = 2. Verifikasi: Jika refleksi s' adalah sumbu melalui titik tengah dua sisi berseberangan, |X^{s'}| = 2 (dua sisi diam, semua sudut tertukar). Latihan: Hitung |X^g| untuk aksi S₄ pada himpunan 6 pasang tak terurut {i, j} saat g = (1 2)(3 4) dan g = (1 2 3).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penghitungan X^g per unsur; rata-rata |X^g| atas seluruh grup menjadi inti Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan kuantitas utama |X^g| untuk argumen hitung ganda Rumus Burnside di Bab 13. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>E. Aksi faithful tetapi tidak bebas</h3></summary>
<p><strong>Catatan:</strong> Aksi faithful hanya mensyaratkan ⋂_x G_x = {e}, sedangkan aksi bebas mensyaratkan setiap G_x = {e}; akibatnya banyak aksi faithful yang tidak bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan syarat global faithfulness dari syarat lokal kebebasan serta mengonstruksi contoh aksi faithful yang tidak bebas.</p>
<h4>Poin bahasan</h4>
<p>Kesalahan konseptual yang sering terjadi adalah menyamakan "kernel trivial" dengan "stabilizer trivial". Setiap aksi bebas pada X tak kosong pasti faithful, tetapi kebalikannya salah: unsur g ≠ e boleh menetapkan satu atau beberapa titik asalkan ia tetap menggerakkan minimal satu titik lain di X.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi bebas ⇒ aksi faithful (jika X ≠ ∅), namun aksi faithful ⇏ aksi bebas. Secara simbolik: (∀x, G_x = {e}) ⇒ (⋂_{x ∈ X} G_x = {e}), tetapi irisan dapat trivial meski tiap G_x ≠ {e}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan aksi faithful tetapi tidak bebas: 1) tunjukkan satu unsur g ≠ e dan satu titik x₀ ∈ X sehingga g·x₀ = x₀ (jadi tidak bebas); 2) tunjukkan bahwa ∀g ≠ e terdapat y ∈ X dengan g·y ≠ y (jadi kernel {e}).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi natural S₃ pada X = {1, 2, 3}. 1) Uji kebebasan: untuk x₀ = 1, stabilizer G₁ = {(), (2 3)} ≠ {()}, sebab (2 3)·1 = 1. Jadi aksi tidak bebas. 2) Uji faithfulness: ker(Φ) = G₁ ∩ G₂ ∩ G₃ = {(), (2 3)} ∩ {(), (1 3)} ∩ {(), (1 2)} = {()}. Hasil akhir: Aksi natural S₃ pada {1, 2, 3} berfaithful tetapi tidak bebas. Verifikasi: |S₃| = 6 ≠ 3 = |X| sehingga mustahil reguler maupun bebas (pada X berukuran 3, aksi bebas berorde 6 mustahil karena 6 ∤ 3). Latihan: Berikan contoh aksi grup ℤ₄ yang berfaithful tetapi tidak bebas pada himpunan berukuran 6.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemisahan konsep faithful vs bebas; kasus ekstrem saat G_x = G (titik tetap) dibahas di F.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 2D, 3E, dan 6A untuk mencegah kekeliruan logika antara kernel dan stabilizer. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>F. Orbit singleton dan stabilizer penuh</h3></summary>
<p><strong>Catatan:</strong> Bagi titik x ∈ X, pernyataan |G·x| = 1, G_x = G, dan x ∈ X^G adalah tiga cara berbeda untuk menyatakan hal identik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menukar pakai tiga karakterisasi titik tetap global (orbit singleton, stabilizer penuh, dan anggota X^G) dalam pembuktian.</p>
<h4>Poin bahasan</h4>
<p>Ekuivalensi tiga sudut pandang ini sangat penting saat membaca persamaan kelas (Bab 11C) atau menganalisis p-group (Bab 12B). Kapan pun satu titik membentuk orbit berukuran 1, kita langsung tahu stabilizer-nya seluruh G; dan kapan pun subgrup atau unsur tetap di bawah seluruh konjugasi, orbitnya pasti singleton.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap x ∈ X: x ∈ X^G ⇔ G·x = {x} ⇔ |G·x| = 1 ⇔ G_x = G ⇔ [G : G_x] = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rantai ekuivalensi: x ∈ X^G ⇔ (∀g ∈ G, g·x = x) ⇔ G·x = {x} (dan karena G·x ⊆ X tak kosong, ini setara |G·x| = 1) ⇔ [G : G_x] = 1 ⇔ G_x = G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi konjugasi grup D₄ = ⟨r, s⟩ pada dirinya sendiri: g·x = gxg⁻¹. Identifikasi seluruh unsur dengan orbit singleton. 1) Hitung pusat Z(D₄) = {x ∈ D₄ | gx = xg, ∀g ∈ D₄}. Cek r dan s: sr = r³s ≠ rs, sehingga r, s ∉ Z(D₄), namun sr² = r²s dan rr² = r²r. Jadi X^{D₄} = Z(D₄) = {e, r²}. 2) Periksa stabilizer (centralizer) dan orbit untuk x = r²: C_{D₄}(r²) = D₄ (berorde 8) dan |D₄·r²| = 8/8 = 1, sehingga orbitnya {r²}. Hasil akhir: Unsur e dan r² tepat memiliki orbit singleton, stabilizer penuh D₄, dan termasuk X^{D₄}. Verifikasi: Enam unsur lain terpecah menjadi tiga orbit berukuran 2: {r, r³}, {s, r²s}, dan {rs, r³s}, dengan 1 + 1 + 2 + 2 + 2 = 8 = |D₄|. Latihan: Buktikan bahwa subgrup H ≤ G bernormal di G iff orbit H di bawah konjugasi pada himpunan subgrup adalah singleton {H}.</p>
<h4>Batas Cakupan</h4>
<p>Menutup klasifikasi dasar tipe aksi dan titik tetap sebelum masuk ke konstruksi besar Teorema Cayley di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 3–6 dan menjadi batu loncatan menuju aplikasi aksi konjugasi di Bab 9–12. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1 dan §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Cayley dan aksi translasi grup</h2></summary>
<p><strong>Catatan:</strong> Setiap grup dapat beraksi pada himpunannya sendiri melalui perkalian kiri, yang langsung melahirkan Teorema Cayley bahwa setiap grup berhingga terbenam di S_n.</p>

<details>
<summary><h3>A. Translasi kiri</h3></summary>
<p><strong>Catatan:</strong> Pemetaan g·x = gx pada X = G dinamai aksi translasi kiri dan selalu memenuhi aksioma aksi grup berkat asosiatif G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan aksi translasi kiri grup pada dirinya sendiri serta membuktikan ia berreguler.</p>
<h4>Poin bahasan</h4>
<p>Saat G bertindak pada X = G dengan g·x = gx, unsur identitas e·x = x dan asosiatif (gh)·x = (gh)x = g(hx) = g·(h·x) langsung terpenuhi. Bahkan aksi ini selalu transitif (karena untuk y mana pun, y = (yx⁻¹)·x) dan bebas (gx = x ⇒ g = e).</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi translasi kiri dari G pada dirinya sendiri adalah pemetaan L : G × G → G : g·x = gx (perkalian grup).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menuliskan permutasi translasi kiri λ_g : G → G bagi grup berhingga G = {x₁, ..., x_n}: 1) kalikan setiap x_i di sebelah kiri oleh g; 2) susun hasilnya sebagai permutasi pada indeks {1, ..., n} dalam notasi siklus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau G = ℤ₄ = {0, 1, 2, 3} dengan aksi translasi kiri (penjumlahan modulo 4). Tentukan λ₁ dan λ₂ sebagai permutasi di S₄ (pada label {0, 1, 2, 3}). 1) Untuk g = 1: 1+0=1, 1+1=2, 1+2=3, 1+3=0 mod 4, sehingga λ₁ = (0 1 2 3). 2) Untuk g = 2: 2+0=2, 2+1=3, 2+2=0, 2+3=1 mod 4, sehingga λ₂ = (0 2)(1 3). Hasil akhir: λ₀ = (), λ₁ = (0 1 2 3), λ₂ = (0 2)(1 3), λ₃ = (0 3 2 1). Verifikasi: Cek komposisi λ₁ ∘ λ₁ = (0 1 2 3)(0 1 2 3) = (0 2)(1 3) = λ₂, dan setiap permutasi selain λ₀ tidak memiliki titik tetap. Latihan: Tuliskan permutasi λ_g ∀6 unsur S₃ pada label {1, 2, 3, 4, 5, 6} sesuai daftar elemennya.</p>
<h4>Batas Cakupan</h4>
<p>Khusus membahas konstruksi aksi translasi kiri pada G; bukti penyematan injektif ke Sym(G) dibahas di B dan C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan kerangka aksi reguler Bab 6B untuk membangun aksi kanonik pada grup itu sendiri. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 6.</p>

</details>

<details>
<summary><h3>B. Faithfulness translasi</h3></summary>
<p><strong>Catatan:</strong> Aksi translasi kiri selalu memiliki kernel trivial {e} karena gx = x untuk satu unsur saja (misal x = e) sudah memaksa g = e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan faithful aksi translasi kiri serta menganalisis panjang siklus setiap permutasi λ_g.</p>
<h4>Poin bahasan</h4>
<p>Karena ge = g, unsur g berbeda selalu memberi λ_g(e) yang berbeda. Lebih jauh lagi, pada grup berhingga G, setiap siklus dalam dekomposisi siklus λ_g memiliki panjang identik, yaitu orde(g)!</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi reguler kiri λ : G → Sym(G) dengan λ(g)(x) = gx memiliki ker(λ) = {e}, dan jika |G| = n serta ord(g) = d, maka λ(g) terurai menjadi n/d siklus lepas tiap berpanjang d.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti faithful: g ∈ ker(λ) ⇒ λ_g(e) = e ⇒ ge = e ⇒ g = e. Untuk struktur siklus λ_g: orbit dari x di bawah ⟨g⟩ adalah {x, gx, g²x, ..., g^{d−1}x} berukuran tepat d = ord(g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada grup dihedral D₃ = {e, r, r², s, rs, r²s} berorde 6, periksa struktur siklus permutasi translasi kiri untuk g = r (orde 3) dan g = s (orde 2). 1) Untuk g = r: r·e = r, r·r = r², r·r² = e membentuk siklus-3 (e r r²); dan r·s = rs, r·rs = r²s, r·r²s = s membentuk siklus-3 kedua (s rs r²s). Jadi λ_r = (e r r²)(s rs r²s), terdiri dari 6/3 = 2 siklus berpanjang 3. 2) Untuk g = s (dengan sr = r²s): s·e = s ⇒ (e s); s·r = r²s ⇒ (r r²s); s·r² = rs ⇒ (r² rs). Jadi λ_s = (e s)(r r²s)(r² rs), terdiri dari 6/2 = 3 siklus berpanjang 2. Hasil akhir: Tidak ada unsur selain e memiliki titik tetap, membuktikan ker(λ) = {e} dengan struktur siklus seragam. Verifikasi: Jumlah panjang siklus 3 + 3 = 6 dan 2 + 2 + 2 = 6, dan tanda permutasi λ_s adalah (−1)³ = −1 (ganjil!). Latihan: Tentukan struktur siklus permutasi translasi kiri dari unsur i ∈ Q₈.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada faithful dan struktur siklus λ_g; pernyataan lengkap Teorema Cayley dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aksi translasi subbab A dengan Teorema Cayley di C dan teorema paritas grup berorde 2m. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 6.</p>

</details>

<details>
<summary><h3>C. Teorema Cayley</h3></summary>
<p><strong>Catatan:</strong> Teorema Cayley menyatakan setiap grup G isomorfik terhadap subgrup dari simetrik Sym(G) (atau S_n bila |G| = n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Teorema Cayley dari representasi reguler kiri dan menggunakannya untuk merealisasikan grup abstrak sebagai grup permutasi.</p>
<h4>Poin bahasan</h4>
<p>Karena λ : G → Sym(G) adalah homomorfisme injektif, Teorema Isomorfisme Pertama memberi G ≅ λ(G) ≤ Sym(G). Secara historis, hasil ini menunjukkan teori grup abstrak dan teori grup permutasi memiliki cakupan objek identik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Cayley: Setiap grup G isomorfik terhadap subgrup dari Sym(G). jika |G| = n, maka G isomorfik terhadap subgrup dari S_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur bukti: (1) Definisikan λ : G → Sym(G) dengan λ(g)(x) = gx; (2) Buktikan λ(g) bijektif (inversnya λ(g⁻¹)); (3) Buktikan λ homomorfisme (λ(gh) = λ(g) ∘ λ(h)); (4) Buktikan λ injektif (λ(g) = id ⇒ g = λ(g)(e) = e); (5) Simpulkan G ≅ Im(λ) ≤ Sym(G).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Terapkan konstruksi Teorema Cayley pada grup siklik ℤ₃ = {0, 1, 2} untuk menyematkannya ke S₃. 1) Hitung λ₀, λ₁, λ₂ pada {0, 1, 2}: λ₀ = id, λ₁ = (0 1 2), λ₂ = (0 2 1). 2) Dengan mengidentifikasi label {0, 1, 2} → {1, 2, 3}, citranya adalah subgrup {(), (1 2 3), (1 3 2)} = A₃ ≤ S₃. Hasil akhir: ℤ₃ ≅ A₃ ≤ S₃. Verifikasi: Orde λ₁ adalah 3 dan λ₁ ∘ λ₁ = (0 1 2)(0 1 2) = (0 2 1) = λ₂, cocok dengan penjumlahan 1 + 1 = 2 di ℤ₃. Latihan: Terapkan Teorema Cayley untuk menyematkan grup Q₈ sebagai subgrup berorde 8 di S₈.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian dan konstruksi baku Teorema Cayley; contoh khusus V₄ ↪ S₄ dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Merangkum subbab A–B menjadi salah satu teorema paling terkenal di aljabar abstrak dan menyiapkan studi kasus subbab D. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 6.</p>

</details>

<details>
<summary><h3>D. Cayley untuk C2×C2</h3></summary>
<p><strong>Catatan:</strong> Konstruksi Cayley menyematkan grup empat-Klein C₂ × C₂ ke S₄ tepat sebagai subgrup normal V₄ yang terdiri dari identitas dan tiga produk dua transposisi lepas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung representasi Cayley dari C₂ × C₂ di S₄ dan menunjukkan mengapa hasilnya bukan sekadar {(), (1 2), (3 4), (1 2)(3 4)}.</p>
<h4>Poin bahasan</h4>
<p>Di S₄, terdapat dua tipe subgrup berorde 4 yang isomorfik dengan C₂ × C₂: subgrup tak reguler {(), (1 2), (3 4), (1 2)(3 4)} memiliki transposisi tunggal, dan subgrup reguler V₄ = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)}. Representasi Cayley selalu memberi tipe kedua karena setiap unsur tak identitas bertindak tanpa titik tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G = C₂ × C₂ = {(0,0), (1,0), (0,1), (1,1)} dengan indeks 1, 2, 3, 4, citra Cayley adalah V₄ = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} ⊴ S₄.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Beri label 1=(0,0), 2=(1,0), 3=(0,1), 4=(1,1). 2) Hitung tabel penjumlahan koordinat modulo 2 untuk tiap unsur tak nol. 3) Terjemahkan tiap baris tabel menjadi permutasi di S₄.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bangun representasi Cayley λ : C₂ × C₂ → S₄ memakai label 1=(0,0), 2=(1,0), 3=(0,1), 4=(1,1). 1) Untuk a = (1,0): a + (0,0) = (1,0) [1↔2], a + (0,1) = (1,1) [3↔4], sehingga λ(a) = (1 2)(3 4). 2) Untuk b = (0,1): b + (0,0) = (0,1) [1↔3], b + (1,0) = (1,1) [2↔4], sehingga λ(b) = (1 3)(2 4). 3) Untuk c = (1,1): c + (0,0) = (1,1) [1↔4], c + (1,0) = (0,1) [2↔3], sehingga λ(c) = (1 4)(2 3). Hasil akhir: Im(λ) = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} = V₄ ⊴ S₄. Verifikasi: Cek λ(a) ∘ λ(b) = (1 2)(3 4)(1 3)(2 4) = (1 4)(2 3) = λ(c), dan semua unsur tak identitas berorde 2 serta bebas titik tetap. Latihan: Tunjukkan bahwa subgrup {(), (1 2), (3 4), (1 2)(3 4)} juga isomorfik dengan C₂ × C₂ tetapi tidak dapat muncul dari aksi translasi kiri.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada studi kasus C₂ × C₂ di S₄; pertanyaan apakah n = |G| adalah derajat permutasi terkecil dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Memberikan contoh konkret Teorema Cayley subbab C sekaligus memperlihatkan efisiensi vs pemborosan derajat yang dikaji di subbab E. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 6.</p>

</details>

<details>
<summary><h3>E. Batas derajat embedding</h3></summary>
<p><strong>Catatan:</strong> Teorema Cayley menjamin G terbenam di S_{|G|}, namun sering kali G dapat dibenamkan ke S_k yang jauh lebih kecil melalui aksi pada koset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mencari penyematan minimal G ↪ S_m dengan m &lt; |G| dan menentukan batas bawah m menggunakan keterbagian |G| | m!.</p>
<h4>Poin bahasan</h4>
<p>Meskipun S₃ berorde 6, ia sudah terbenam secara identik di S₃ (m = 3), tidak perlu ke S₆ (berorde 720). jika G punya subgrup H dengan core(H) = {e} berindeks m = [G : H], maka G terbenam di S_m. Syarat perlu dasar agar G ↪ S_m adalah |G| membagi m!.</p>
<h4>Definisi &amp; notasi</h4>
<p>Derajat permutasi minimal μ(G) adalah bilangan asli m terkecil sehingga terdapat injeksi G ↪ S_m. Menurut Teorema Cayley, μ(G) ≤ |G|, sedangkan teorema Lagrange pada S_m memberi syarat perlu |G| | m!.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari m terkecil dengan |G| | m!. 2) Uji apakah ada subgrup atau gabungan subgrup yang memberi aksi faithful pada m titik; untuk grup tunggal, cari subgrup berindeks kecil dengan core trivial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan derajat permutasi minimal μ(D₄) dan μ(ℤ₆). 1) Untuk D₄ (|D₄| = 8): 3! = 6 tidak habis dibagi 8, sedangkan 4! = 24 habis dibagi 8, sehingga μ(D₄) ≥ 4. Karena D₄ beraksi secara faithful pada 4 sudut persegi (Bab 2D), D₄ ↪ S₄, sehingga μ(D₄) = 4 &lt; 8. 2) Untuk ℤ₆ (|ℤ₆| = 6): 3! = 6, namun satu-satunya subgrup S₃ berorde 6 adalah S₃ sendiri yang non-abelian! Cek S₄ (4! = 24): tidak ada unsur berorde 6 di S₄ (maksimum orde unsur S₄ adalah 4). Cek S₅ (5! = 120): permutasi (1 2)(3 4 5) berorde kpk(2, 3) = 6, memberi subgrup siklik berorde 6 di S₅! Hasil akhir: μ(D₄) = 4 dan μ(ℤ₆) = 5 (keduanya lebih kecil dari batas Cayley tiap 8 dan 6). Verifikasi: Di S₄, partisi 4 adalah 4, 3+1, 2+2, 2+1+1, 1+1+1+1 dengan orde 4, 3, 2, 2, 1—tak satu pun = 6. Latihan: Buktikan bahwa derajat permutasi minimal untuk Q₈ adalah μ(Q₈) = 8 (tidak bisa diperkecil di bawah 8).</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 7 dengan analisis efisiensi penyematan; mekanisme umum aksi pada koset kiri H ≤ G dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi langsung bagi aksi koset dan core subgrup di Bab 8 yang menyempurnakan penyematan Cayley. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Aksi pada koset dan core subgroup</h2></summary>
<p><strong>Catatan:</strong> Dengan membiarkan G beraksi pada himpunan koset kiri G/H alih-alih pada G sendiri, kita memperoleh aksi transitif dengan ukuran himpunan [G : H].</p>

<details>
<summary><h3>A. Aksi koset kiri</h3></summary>
<p><strong>Catatan:</strong> Untuk sebarang subgrup H ≤ G, perkalian kiri g·(xH) = (gx)H mendefinisikan aksi kiri yang sah pada himpunan koset kiri G/H.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan keterdefinisian baik aksi koset kiri G pada G/H dan menyusun representasi permutasinya di S_{[G:H]}.</p>
<h4>Poin bahasan</h4>
<p>Berbeda dari perkalian dua koset (yang menuntut H normal), aksi unsur g pada koset xH tidak memerlukan normalitas H sama sekali! Jika x₁H = x₂H, maka x₂ = x₁h untuk h ∈ H, sehingga gx₂ = gx₁h ∈ (gx₁)H dan koset (gx₁)H = (gx₂)H selalu sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan H ≤ G, aksi koset kiri adalah pemetaan G × (G/H) → G/H : g·(xH) = (gx)H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftarkan seluruh m = [G : H] koset kiri c₁ = eH, c₂ = g₂H, ..., c_m = g_mH. 2) Untuk pembangkit g ∈ G, hitung g·c_i = (gg_i)H dan cocokkan dengan daftar c₁, ..., c_m untuk memperoleh permutasi di S_m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada G = S₃, ambil H = {(), (2 3)} (berorde 2, tidak normal di S₃). Susun aksi koset kiri S₃ pada S₃/H. 1) Daftarkan ketiga koset kiri: c₁ = H = {(), (2 3)}, c₂ = (1 2)H = {(1 2), (1 2 3)}, c₃ = (1 3)H = {(1 3), (1 3 2)}. 2) Hitung aksi g = (1 2): (1 2)·c₁ = (1 2)H = c₂; (1 2)·c₂ = (1 2)(1 2)H = H = c₁; (1 2)·c₃ = (1 2)(1 3)H = (1 3 2)H = c₃. Jadi Φ((1 2)) = (1 2) ∈ S₃. 3) Hitung aksi g = (1 2 3): (1 2 3)·c₁ = (1 2 3)H = c₂; (1 2 3)·c₂ = (1 3 2)H = c₃; (1 2 3)·c₃ = H = c₁. Jadi Φ((1 2 3)) = (1 2 3) ∈ S₃. Hasil akhir: Meskipun H tidak normal, aksi S₃ pada S₃/H terdefinisi baik dan memberi isomorfisme S₃ → S₃. Verifikasi: Cek dua wakil dari c₂, yakni (1 2) dan (1 2 3), di bawah (2 3): (2 3)(1 2) = (1 3 2) ∈ c₃ dan (2 3)(1 2 3) = (1 3) ∈ c₃, keduanya tepat memberi c₃. Latihan: Susun aksi koset kiri A₄ pada A₄/H untuk H = ⟨(1 2 3)⟩ (berindeks 4).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konstruksi dan well-definedness aksi koset kiri; transitif dan stabilizer-nya dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Memperumum aksi translasi Bab 7 (kasus H = {e}) ke sebarang subgrup H ≤ G dan menjadi dasar analisis core di subbab C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>B. Transitivitas aksi koset</h3></summary>
<p><strong>Catatan:</strong> Aksi G pada G/H selalu transitif, dengan stabilizer dari koset pangkal eH = subgrup H sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan ketransitifan aksi koset kiri dan menentukan stabilizer sebarang koset gH sebagai gHg⁻¹.</p>
<h4>Poin bahasan</h4>
<p>Untuk mencapai sebarang koset xH dari koset identitas H, cukup kalikan di kiri dengan x karena x·H = xH. g menstabilkan H iff gH = H ⇔ g ∈ H. Untuk koset lain xH, rumus konjugasi stabilizer (Bab 3C) langsung memberi Stab_G(xH) = xHx⁻¹.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada aksi koset kiri G di G/H: (1) G·(H) = G/H (transitif); (2) Stab_G(H) = H; dan (3) Stab_G(xH) = xHx⁻¹.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti transitif: untuk c₁ = xH dan c₂ = yH, unsur g = yx⁻¹ memenuhi g·(xH) = (yx⁻¹x)H = yH. Bukti stabilizer H: g·H = H ⇔ gH = H ⇔ g ∈ H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada aksi S₄ pada S₄/H dengan H = D₄ = ⟨(1 2 3 4), (2 4)⟩ (berorde 8, indeks [S₄ : H] = 3), tentukan stabilizer ketiga koset kiri dan verifikasi ketransitifannya. 1) Koset kiri H di S₄ ada 3 buah: c₁ = H, c₂ = (1 2)H, dan c₃ = (2 3)H (karena (1 3) = (1 2 3 4)(2 4)(1 4 3 2) ∈ H, sedangkan (2 3) ∉ H). 2) Stabilizer c₁ = H adalah H sendiri; stabilizer c₂ = (1 2)H adalah (1 2)H(1 2)⁻¹; dan stabilizer c₃ = (2 3)H adalah (2 3)H(2 3)⁻¹. 3) Untuk berpindah dari c₂ ke c₃, ambil g = (2 3)(1 2)⁻¹ = (2 3)(1 2) = (1 3 2), maka g·c₂ = (2 3)H = c₃. Hasil akhir: Aksi S₄ pada 3 koset H bertransitif dengan stabilizer tiap konjugat dari D₄. Verifikasi: Ketiga stabilizer (ketiga subgrup Sylow-2 di S₄) tiap berorde 8, cocok dengan 24/3 = 8. Latihan: Tunjukkan bahwa pada aksi G pada G/H, unsur g menstabilkan seluruh koset xH iff g ∈ ⋂_{x ∈ G} xHx⁻¹.</p>
<h4>Batas Cakupan</h4>
<p>Membahas transitivitas dan stabilizer individu tiap koset; irisan semua stabilizer koset menjadi fokus subbab C.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan subbab A dengan rumus stabilizer konjugat Bab 3C dan memunculkan definisi core subgrup di C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>C. Core subgroup</h3></summary>
<p><strong>Catatan:</strong> Kernel aksi G pada G/H adalah irisan seluruh konjugat H, yang sekaligus adalah subgrup normal terbesar dari G yang termuat di H (dinamai core_G(H)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung core_G(H) = ⋂_{x ∈ G} xHx⁻¹ dan membuktikan teorema batas indeks: jika [G : H] = n, maka G/core_G(H) terbenam di S_n.</p>
<h4>Poin bahasan</h4>
<p>Dari Bab 3E, kernel aksi adalah irisan semua stabilizer titik. Karena stabilizer koset xH adalah xHx⁻¹, maka ker(Φ) = ⋂_{x ∈ G} xHx⁻¹. Akibatnya, jika p adalah bilangan prima terkecil pembagi |G| dan [G : H] = p, maka indeks [G : ker(Φ)] membagi p!, yang memaksa ker(Φ) = H sehingga H ⊴ G!</p>
<h4>Definisi &amp; notasi</h4>
<p>Core dari subgrup H ≤ G adalah Core_G(H) = ⋂_{g ∈ G} gHg⁻¹. Berlaku Core_G(H) ⊴ G, Core_G(H) ≤ H, dan jika N ⊴ G dengan N ≤ H maka N ≤ Core_G(H).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung Core_G(H): 1) bentuk representasi Φ : G → S_{[G:H]}; 2) tentukan ker(Φ) lewat pembagi [G : ker(Φ)] | [G : H]! atau dengan mengiris konjugat-konjugat H; 3) jika |G| tidak membagi [G : H]!, maka Core_G(H) wajib tak trivial (sehingga G tidak sederhana).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Gunakan aksi koset kiri dan Core_G(H) untuk membuktikan setiap grup G berorde 28 memiliki subgrup normal sejati tak trivial (tidak sederhana), bahkan bila hanya diketahui punya subgrup berindeks 4 atau 7. Misal H ≤ G berindeks 4 ([G : H] = 4, sehingga |H| = 7). 1) Aksi G pada G/H memberi homomorfisme Φ : G → S₄ dengan K = Core_G(H) = ker(Φ) ≤ H. 2) Menurut Teorema Isomorfisme Pertama, G/K ≅ Im(Φ) ≤ S₄, sehingga [G : K] | 24. Di sisi lain, [G : K] | |G| = 28. 3) Pembagi persekutuan terbesar fpb(24, 28) = 4, sehingga [G : K] membagi 4. Karena K ≤ H dan [G : H] = 4, kita peroleh [G : K] ≥ 4, yang memaksa [G : K] = 4 = [G : H]. Hasil akhir: K = H, sehingga subgrup H berorde 7 wajib normal di G! Verifikasi: Di sini H berindeks 4 di berorde 28, dan tidak ada unsur berorde 7 di S₄ (28 ∤ 24), sehingga kernel Φ tidak mungkin trivial. Latihan: Hitung Core_{S₄}(H) untuk H = D₄ (berorde 8) di S₄.</p>
<h4>Batas Cakupan</h4>
<p>Membahas dan aplikasi Core_G(H) untuk pembuktian non-kesederhanaan; kasus khusus saat H sendiri normal dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 3E dan 8A–B menjadi salah satu alat paling tajam untuk membuktikan keberadaan subgrup normal sebelum mempelajari Teorema Sylow di Buku 16. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>D. Kasus subgroup normal</h3></summary>
<p><strong>Catatan:</strong> Jika H ⊴ G, maka seluruh konjugat gHg⁻¹ = H, sehingga Core_G(H) = H dan aksi G pada G/H terfaktor melalui aksi reguler G/H pada dirinya sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan pada aksi koset kiri G/H, berlaku ker(Φ) = H iff H ⊴ G.</p>
<h4>Poin bahasan</h4>
<p>Ketika H normal di G, aksi koset kiri tidak lagi membawa informasi di H karena seluruh H runtuh ke kernel. Representasi Φ : G → Sym(G/H) lalu memunculkan aksi translasi kiri grup hasil bagi G/H pada dirinya sendiri—yakni konstruksi Cayley untuk G/H.</p>
<h4>Definisi &amp; notasi</h4>
<p>H ⊴ G ⇔ Core_G(H) = H ⇔ ker(Φ_{G/H}) = H. Dalam kasus ini, citra Im(Φ_{G/H}) ≅ G/H bertindak secara reguler pada G/H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji dua arah: jika H ⊴ G, maka ∀x ∈ G, xHx⁻¹ = H, sehingga Core_G(H) = ⋂ xHx⁻¹ = H. jika Core_G(H) = H, maka karena Core_G(H) selalu normal di G, otomatis H ⊴ G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan aksi koset kiri S₃ pada S₃/N dengan N = A₃ = {(), (1 2 3), (1 3 2)} ⊴ S₃ terhadap kasus H = {(), (2 3)} di A. 1) Koset kiri A₃ hanya ada dua: c₁ = A₃ dan c₂ = (1 2)A₃. 2) Hitung permutasi oleh generator S₃: Φ((1 2 3)) = id (karena (1 2 3) ∈ A₃), dan Φ((1 2)) = (c₁ c₂). 3) Tentukan kernelnya: ker(Φ) = A₃ = Core_{S₃}(A₃), dan Im(Φ) ≅ S₃/A₃ ≅ ℤ₂. Hasil akhir: Karena A₃ normal, seluruh A₃ masuk ke kernel, berbeda dengan H = {(), (2 3)} yang ber-core trivial {()}. Verifikasi: Periksa gHg⁻¹ untuk H = {(), (2 3)}: (1 2)H(1 2)⁻¹ = {(), (1 3)}, irisannya {()} ≠ H. Latihan: Tentukan kernel dan citra aksi koset kiri D₄ pada D₄/⟨r²⟩.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penyederhanaan aksi koset saat H normal; teorema klasifikasi aksi transitif umum dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aksi koset umum subbab C kembali ke teori grup hasil bagi (Buku 14) dan menyiapkan teorema karakterisasi aksi transitif di subbab E. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.2; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>E. Model aksi transitif</h3></summary>
<p><strong>Catatan:</strong> Setiap aksi transitif grup G pada himpunan X isomorfik (G-ekuivarian) dengan aksi koset kiri G pada G/G_{x₀} ∀titik pangkal x₀ ∈ X.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan semua aksi transitif G pada X dapat dimodelkan secara persis oleh G/H dengan H = G_{x₀}.</p>
<h4>Poin bahasan</h4>
<p>Pada Bab 5C kita melihat Ψ : G/G_{x₀} → X (karena X = G·x₀) adalah bijeksi. Lebih kuat lagi, ∀h ∈ G berlaku h·Ψ(gG_{x₀}) = h·(g·x₀) = (hg)·x₀ = Ψ((hg)G_{x₀}) = Ψ(h·(gG_{x₀})). Jadi Ψ melestarikan aksi G sepenuhnya! Inilah alasan mengapa klasifikasi aksi transitif G = klasifikasi kelas konjugasi subgrup H ≤ G.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua G-himpunan X dan Y dinamai isomorfik (G-ekuivarian) jika ada bijeksi f : X → Y dengan f(g·x) = g·f(x) ∀g ∈ G, x ∈ X. Untuk setiap aksi transitif G pada X dan x₀ ∈ X, berlaku X ≅ G/G_{x₀} sebagai G-himpunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih satu titik x₀ ∈ X dan tentukan H = G_{x₀}. 2) Gunakan bijeksi Ψ(gH) = g·x₀ untuk menerjemahkan setiap pertanyaan tentang X (seperti stabilizer titik lain atau jumlah aksi transitif tak isomorfik) ke G/H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Klasifikasikan seluruh aksi transitif grup siklik ℤ₄ pada himpunan hingga ekuivariansi (isomorfisme G-himpunan). 1) Setiap aksi transitif ℤ₄ isomorfik dengan ℤ₄/H untuk subgrup H ≤ ℤ₄. 2) Karena ℤ₄ abelian, dua subgrup saling konjugat hanya jika sama, sehingga daftar kelas konjugasi subgrup ℤ₄ adalah H₁ = {0} (indeks 4), H₂ = {0, 2} (indeks 2), dan H₃ = ℤ₄ (indeks 1). Hasil akhir: Tepat terdapat 3 aksi transitif tak isomorfik dari ℤ₄: pada 4 titik (reguler), pada 2 titik (kernel {0, 2}), dan pada 1 titik (trivial). Verifikasi: Jumlah titiknya 4, 2, dan 1, semuanya pembagi dari |ℤ₄| = 4. Latihan: Tentukan berapa banyak aksi transitif tak isomorfik yang dimiliki S₃ (petunjuk: hitung jumlah kelas konjugasi subgrup di S₃).</p>
<h4>Batas Cakupan</h4>
<p>Menutup kajian aksi pada himpunan luar/koset; Bab 9–12 beralih ke aksi paling fundamental di teori grup itu sendiri: aksi konjugasi.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 5 dan 8 dalam satu teorema klasifikasi dan mengantar ke studi kelas konjugasi subgrup serta unsur di Bab 9–10. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1–4.2; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Konjugasi dan centralizer unsur</h2></summary>
<p><strong>Catatan:</strong> Ketika grup G beraksi pada dirinya sendiri lewat konjugasi g·x = gxg⁻¹, orbitnya adalah kelas konjugasi dan penstabilnya adalah centralizer unsur.</p>

<details>
<summary><h3>A. Aksi konjugasi</h3></summary>
<p><strong>Catatan:</strong> Pemetaan g·x = gxg⁻¹ mendefinisikan aksi kiri yang sah dari G pada dirinya sendiri dan setiap unsur g menginduksi automorfisme dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan konjugasi g·x = gxg⁻¹ adalah aksi kiri sekaligus automorfisme grup, berbeda dari konjugasi kanan g⁻¹xg.</p>
<h4>Poin bahasan</h4>
<p>Tidak seperti translasi kiri (yang mengubah struktur perkalian karena g(xy) ≠ (gx)(gy)), konjugasi menjaga perkalian: g(xy)g⁻¹ = (gxg⁻¹)(gyg⁻¹). Inilah sebabnya aksi konjugasi menyingkap struktur internal grup G—bagian mana yang gagal komutatif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi konjugasi grup G pada dirinya sendiri didefinisikan oleh g·x = gxg⁻¹ ∀g, x ∈ G. Pemetaan i_g(x) = gxg⁻¹ dinamai automorfisme dalam (inner automorphism) dari G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi aksioma: (1) e·x = exe⁻¹ = x; (2) (gh)·x = (gh)x(gh)⁻¹ = g(hxh⁻¹)g⁻¹ = g·(h·x). Verifikasi automorfisme: i_g(xy) = gxyg⁻¹ = (gxg⁻¹)(gyg⁻¹) = i_g(x)i_g(y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung hasil aksi konjugasi oleh g = (1 2 3) pada x = (1 2) dan y = (2 3) di S₃, lalu verifikasi homomorfismenya pada xy. 1) Invers g⁻¹ = (1 3 2). Hitung g·x = (1 2 3)(1 2)(1 3 2) = (2 3) (karena g memetakan 1↦2, 2↦3, sehingga siklus (1 2) menjadi (2 3)). 2) Hitung g·y = (1 2 3)(2 3)(1 3 2) = (3 1) = (1 3). 3) Hitung xy = (1 2)(2 3) = (1 2 3), maka g·(xy) = (1 2 3)(1 2 3)(1 3 2) = (1 2 3). Hasil akhir: (g·x)(g·y) = (2 3)(1 3) = (1 2 3) = g·(xy). Verifikasi: Aturan cepat konjugasi permutasi σ(a₁ ... a_k)σ⁻¹ = (σ(a₁) ... σ(a_k)) memberi hasil langsung tanpa perkalian panjang. Latihan: Tentukan hasil konjugasi A·B = ABA⁻¹ untuk A = [[1, 1], [0, 1]] dan B = [[2, 0], [0, 3]] di GL₂(ℝ).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aksi konjugasi pada unsur G; orbit dari aksi ini dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Memulai kajian aksi konjugasi (Bab 9–11) menggunakan aturan aksi kiri Bab 1 dan kalkulus siklus Buku 13. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>B. Kelas konjugasi</h3></summary>
<p><strong>Catatan:</strong> Orbit unsur x ∈ G di bawah konjugasi dinamai kelas konjugasi dari x, yang mempartisi G menjadi himpunan unsur-unsur "sejenis".</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kelas konjugasi seluruh unsur di berhingga (S_n dan D_n) serta memahami arti partisi kelas konjugasi.</p>
<h4>Poin bahasan</h4>
<p>Di grup abelian, setiap kelas konjugasi hanyalah singleton {x} karena gxg⁻¹ = x. Di grup non-abelian, unsur-unsur non-pusat berkelompok ke kelas konjugasi berukuran ≥ 2. Khusus di S_n, dua permutasi saling konjugat iff keduanya memiliki tipe siklus yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kelas konjugasi dari x ∈ G adalah Cl_G(x) = {gxg⁻¹ | g ∈ G}. Karena adalah orbit dari aksi konjugasi, kelas-kelas konjugasi berbeda saling lepas dan mempartisi G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mendaftarkan kelas konjugasi di grup kecil G: 1) masukkan e ke {e} (dan setiap unsur pusat ke singleton-nya); 2) ambil unsur x berikutnya dan hitung gxg⁻¹ untuk pembangkit G hingga orbitnya tertutup; 3) ulangi hingga jumlah ukuran seluruh kelas = |G|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan seluruh kelas konjugasi di grup quaternion Q₈ = {±1, ±i, ±j, ±k}. 1) 1 dan −1 komutatif dengan semua unsur, sehingga Cl(1) = {1} dan Cl(−1) = {−1}. 2) Konjugasi i oleh j memberi jij⁻¹ = ji(−j) = (−k)(−j) = kj = −i, dan konjugasi oleh i atau −1 menjaga i tetap, jadi Cl(i) = {i, −i}. 3) Dengan simetri siklik i → j → k, diperoleh Cl(j) = {j, −j} dan Cl(k) = {k, −k}. Hasil akhir: Q₈ terpartisi menjadi 5 kelas konjugasi dengan ukuran 1, 1, 2, 2, 2 (jumlah = 8). Verifikasi: Cek k(j)k⁻¹ = kj(−k) = (−i)(−k) = ik = −j, memastikan −j ∈ Cl(j). Latihan: Tentukan partisi kelas konjugasi di S₄ beserta ukuran tiap kelas menurut tipe siklusnya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi dan enumerasi kelas konjugasi; rumus ukuran kelas melalui centralizer dibahas di C dan D.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan partisi orbit Bab 4C pada aksi konjugasi subbab A dan menyiapkan definisi centralizer di subbab C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 23.</p>

</details>

<details>
<summary><h3>C. Centralizer unsur</h3></summary>
<p><strong>Catatan:</strong> Stabilizer dari unsur x ∈ G di bawah konjugasi tepat adalah centralizer C_G(x), yaitu himpunan unsur yang komutatif dengan x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan C_G(x) = Stab_G(x) pada aksi konjugasi, menghitung C_G(x) secara eksplisit, dan memastikan ⟨x⟩ ≤ C_G(x).</p>
<h4>Poin bahasan</h4>
<p>Persamaan g·x = x untuk aksi konjugasi berbunyi gxg⁻¹ = x, yang ekuivalen dengan gx = xg. Karena setiap pangkat x^k jelas komutatif dengan x, subgrup siklik ⟨x⟩ selalu termuat di C_G(x)—fakta yang sering mempercepat pencarian C_G(x) karena |⟨x⟩| = ord(x) harus membagi |C_G(x)|.</p>
<h4>Definisi &amp; notasi</h4>
<p>Centralizer dari unsur x dalam G adalah C_G(x) = {g ∈ G | gxg⁻¹ = x} = {g ∈ G | gx = xg}. Selalu berlaku ⟨x⟩ ≤ C_G(x) ≤ G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung orde x untuk mendapat batas bawah ⟨x⟩ ≤ C_G(x). 2) Uji unsur-unsur di luar ⟨x⟩ menggunakan syarat gx = xg (atau pada S_n, gunakan permutasi yang menjaga struktur siklus x). 3) Verifikasi hasil adalah subgrup G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung centralizer C_{S₄}(σ) untuk σ = (1 2)(3 4) ∈ S₄. 1) Unsur τ ∈ S₄ komutatif dengan σ iff τστ⁻¹ = σ. Dengan aturan konjugasi siklus, τ harus memetakan himpunan pasangan {{1, 2}, {3, 4}} ke dirinya sendiri. 2) Setiap pasangan dapat dibalik di tempatnya (memberi (1 2) dan (3 4)), atau kedua pasangan dapat ditukar sekaligus (misal (1 3)(2 4)). Jumlah cara adalah 2 × 2 × 2 = 8. 3) Daftarkan ke-8 unsurnya: (), (1 2), (3 4), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3), (1 3 2 4), (1 4 2 3). Hasil akhir: C_{S₄}((1 2)(3 4)) adalah subgrup berorde 8 (isomorfik D₄). Verifikasi: Cek τ = (1 3 2 4): τ(1 2)(3 4)τ⁻¹ = (3 4)(2 1) = (1 2)(3 4) = σ! Dan [S₄ : C_{S₄}(σ)] = 24/8 = 3, = jumlah permutasi bertipe (2, 2) di S₄. Latihan: Hitung C_{D₅}(r) dan C_{D₅}(s) pada grup dihedral D₅ berorde 10.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada centralizer satu unsur; penggunaan |C_G(x)| untuk menghitung ukuran kelas konjugasi dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Mengidentifikasi stabilizer aksi konjugasi dan langsung dipasangkan dengan Teorema Orbit–Stabilizer di D. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>D. Ukuran kelas</h3></summary>
<p><strong>Catatan:</strong> Teorema Orbit–Stabilizer pada aksi konjugasi menyatakan ukuran kelas konjugasi x = indeks centralizer-nya: |Cl_G(x)| = [G : C_G(x)].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan rumus |Cl_G(x)| = |G| / |C_G(x)| untuk menghitung ukuran kelas konjugasi maupun mendeteksi ukuran centralizer.</p>
<h4>Poin bahasan</h4>
<p>Dua unsur dalam G memberi koset kiri berbeda atas C_G(x) iff keduanya mengonjugasi x ke unsur berbeda. Bagi grup berhingga, akibatnya ukuran setiap kelas konjugasi wajib membagi |G|; bahkan karena ord(x) | |C_G(x)|, maka |Cl_G(x)| = |G| / |C_G(x)| selalu membagi |G| / ord(x).</p>
<h4>Definisi &amp; notasi</h4>
<p>|Cl_G(x)| = [G : C_G(x)]. Untuk G berhingga, |Cl_G(x)| = |G| / |C_G(x)|, sehingga |Cl_G(x)| membagi |G|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung ukuran kelas tipe siklus di S_n atau kelas di grup berhingga: pilih salah satu jalur tercepat—hitung jumlah permutasi bertipe sama lalu bagi n! dengannya untuk mendapat |C_{S_n}(σ)|, atau hitung |C_G(x)| lalu bagi |G|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung ukuran kelas konjugasi σ = (1 2 3) dan τ = (1 2 3 4 5) di grup alternasi A₅ (berorde 60), tanpa mengira keduanya otomatis sebesar di S₅. 1) Di S₅, banyak siklus-3 adalah C(5, 3) × 2! = 20, sehingga |C_{S₅}(σ)| = 120/20 = 6. Unsur C_{S₅}(σ) berbentuk (1 2 3)^a · π dengan π ∈ Sym({4, 5}), yaitu ada 3 unsur genap (saat π = id) dan 3 unsur ganjil (saat π = (4 5)). Jadi |C_{A₅}(σ)| = 3, sehingga |Cl_{A₅}(σ)| = 60/3 = 20. 2) Untuk τ = (1 2 3 4 5), di S₅ ada 4! = 24 siklus-5 sehingga |C_{S₅}(τ)| = 120/24 = 5. Karena ⟨τ⟩ = C_{S₅}(τ) seluruhnya terdiri dari permutasi genap, C_{A₅}(τ) = ⟨τ⟩ berorde 5. Akibatnya |Cl_{A₅}(τ)| = 60/5 = 12 ≠ 24! Hasil akhir: Kelas siklus-3 di A₅ tetap berukuran 20, sedangkan 24 siklus-5 di S₅ terpecah menjadi dua kelas konjugasi berukuran 12 di A₅. Verifikasi: Cek dua kelas siklus-5 di A₅: jumlah seluruh kelas A₅ adalah 1 (id) + 15 (tipe (2,2)) + 20 (siklus-3) + 12 + 12 = 60 = |A₅|. Latihan: Tentukan ukuran kelas konjugasi dari (1 2 3) di A₄ (berorde 12).</p>
<h4>Batas Cakupan</h4>
<p>Membahas rumus indeks centralizer dan pemecahan kelas pada subgrup seperti A_n; invarian orde di bawah konjugasi dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Bab 5D ke aksi konjugasi dan langsung menyuplai suku-suku ukuran kelas untuk persamaan kelas di Bab 11C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>E. Konjugasi menjaga orde</h3></summary>
<p><strong>Catatan:</strong> Unsur-unsur dalam satu kelas konjugasi selalu memiliki orde yang sama: ord(gxg⁻¹) = ord(x) (dan untuk produk ab, ord(ab) = ord(ba)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan konjugasi mempertahankan orde unsur dan menggunakannya untuk menyaring partisi kelas konjugasi serta membuktikan ord(ab) = ord(ba).</p>
<h4>Poin bahasan</h4>
<p>Karena konjugasi i_g(x) = gxg⁻¹ adalah automorfisme grup, berlaku (gxg⁻¹)^k = g(x^k)g⁻¹ ∀k ∈ ℤ. Jadi (gxg⁻¹)^k = e ⇔ x^k = e, yang memaksa ord(gxg⁻¹) = ord(x). Trik cepat: ab dan ba selalu saling konjugat karena ba = b(ab)b⁻¹, sehingga ord(ab) = ord(ba)!</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika y ∈ Cl_G(x), maka ord(y) = ord(x). ab dan ba = b(ab)b⁻¹ selalu sekelas konjugasi dan berorde sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti cepat: (gxg⁻¹)^k = gx^kg⁻¹ = e ⇔ x^k = g⁻¹eg = e. Aplikasi cepat: untuk memisahkan kelas konjugasi, kelompokkan dahulu unsur-unsur berdasarkan ordenya; unsur berbeda orde tak pernah sekelas konjugat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Di grup GL₂(ℝ), ambil dua matriks A = [[1, 1], [0, 1]] dan B = [[1, 0], [1, 1]] (keduanya berorde tak hingga), atau lebih konkret di GL₂(ℤ₃) (mod 3), ambil A = [[1, 1], [0, 1]] dan B = [[1, 0], [1, 1]]. Hitung ord(AB) dan ord(BA), lalu cek konjugasinya. 1) Hitung AB = [[1, 1], [0, 1]][[1, 0], [1, 1]] = [[2, 1], [1, 1]] (mod 3). Hitung pangkatnya mod 3: (AB)² = [[5, 3], [3, 2]] ≡ [[2, 0], [0, 2]] = −I, sehingga (AB)⁴ ≡ I dan ord(AB) = 4. 2) Hitung BA = [[1, 0], [1, 1]][[1, 1], [0, 1]] = [[1, 1], [1, 2]] (mod 3). 3) Karena BA = B(AB)B⁻¹, BA pasti berorde 4 juga! Hasil akhir: ord(AB) = ord(BA) = 4 meskipun AB ≠ BA. Verifikasi: Cek langsung (BA)² = [[2, 3], [3, 5]] ≡ [[2, 0], [0, 2]] = −I (mod 3), sehingga (BA)⁴ ≡ I dan (BA)² ≠ I. Latihan: Di D₄, buktikan secara cepat mengapa r dan s tidak mungkin sekelas konjugasi, lalu cek apakah s dan rs memiliki orde sama tetapi berbeda kelas konjugasi.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 9 dengan invarian orde pada konjugasi unsur; Bab 10 beralih ke aksi konjugasi pada himpunan subgrup.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis kelas konjugasi unsur sebelum memindahkan aksi konjugasi ke tingkat subgrup di Bab 10. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 23.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Normalizer dan aksi pada subgrup</h2></summary>
<p><strong>Catatan:</strong> Grup G dapat beraksi melalui konjugasi bukan hanya pada unsur, melainkan pada himpunan seluruh subgrupnya—melahirkan konsep normalizer dan jumlah subgrup konjugat.</p>

<details>
<summary><h3>A. Konjugat subgroup</h3></summary>
<p><strong>Catatan:</strong> Untuk sebarang subgrup H ≤ G dan unsur g ∈ G, himpunan gHg⁻¹ adalah subgrup dari G yang isomorfik dengan H, dan pemetaan g·H = gHg⁻¹ mendefinisikan aksi kiri pada himpunan subgrup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan konjugasi himpunan subgrup mendefinisikan aksi kiri yang sah serta memetakan subgrup ke subgrup isomorfik berorde sama.</p>
<h4>Poin bahasan</h4>
<p>Karena automorfisme dalam i_g : G → G memetakan subgrup ke subgrup, gHg⁻¹ = i_g(H) otomatis adalah subgrup G yang isomorfik dengan H. Aksi ini sangat penting karena orbit dari subgrup H tepat adalah himpunan subgrup yang konjugat dengannya (seperti seluruh subgrup Sylow-p).</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan Sub(G) adalah himpunan subgrup G. Aksi konjugasi pada Sub(G) didefinisikan oleh g·H = gHg⁻¹ = {ghg⁻¹ | h ∈ H}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk menghitung gHg⁻¹, cukup konjugasikan pembangkit-pembangkit H: jika H = ⟨S⟩, maka gHg⁻¹ = ⟨gSg⁻¹⟩. 2) Verifikasi eHe⁻¹ = H dan (ab)H(ab)⁻¹ = a(bHb⁻¹)a⁻¹.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan seluruh konjugat subgrup H = {(), (1 2)} ≤ S₃ dan verifikasi bahwa semuanya berorde 2 dan isomorfik dengan ℤ₂. 1) Karena H = ⟨(1 2)⟩, ∀σ ∈ S₃ berlaku σHσ⁻¹ = ⟨σ(1 2)σ⁻¹⟩. 2) Konjugat dari transposisi (1 2) di S₃ adalah seluruh transposisi: (1 2), (1 3) [oleh (2 3)], dan (2 3) [oleh (1 3)]. Hasil akhir: Orbit konjugasi H di Sub(S₃) memiliki 3 anggota: {(), (1 2)}, {(), (1 3)}, dan {(), (2 3)}. Verifikasi: Cek (1 2 3){(), (1 2)}(1 3 2) = {(), (2 3)}, dan tidak ada subgrup berorde 2 lain di S₃. Latihan: Tentukan orbit konjugasi dari subgrup H = ⟨s⟩ di D₄ (berorde 8).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi aksi konjugasi subgrup dan contoh konjugat; stabilizer dari aksi ini dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Mengangkat aksi konjugasi Bab 9 dari unsur ke himpunan bagian Sub(G) dan menyiapkan definisi normalizer di subbab B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>B. Normalizer subgroup</h3></summary>
<p><strong>Catatan:</strong> Stabilizer dari subgrup H ≤ G di bawah konjugasi pada Sub(G) dinamai normalizer N_G(H), yaitu subgrup terbesar tempat H menjadi normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan normalizer N_G(H), membuktikan H ⊴ N_G(H), serta membedakannya dari C_G(H).</p>
<h4>Poin bahasan</h4>
<p>Persamaan g·H = H berbunyi gHg⁻¹ = H (sebagai kesamaan himpunan, bukan titik demi titik). Setiap unsur h ∈ H jelas memenuhi hHh⁻¹ = H, sehingga H ≤ N_G(H) selalu berlaku, bahkan H ⊴ N_G(H). Bila G berhingga, cukup periksa gHg⁻¹ ⊆ H karena ukuran himpunan berhingga sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Normalizer dari H ≤ G dalam G adalah N_G(H) = {g ∈ G | gHg⁻¹ = H}. Selalu berlaku H ⊴ N_G(H) ≤ G, dan N_G(H) adalah subgrup terbesar dari G yang memuat H sebagai subgrup normal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari N_G(H): 1) catat bahwa H ≤ N_G(H) sehingga |H| | |N_G(H)| | |G|; 2) uji unsur g di luar H (atau pembangkit koset) dengan memeriksa apakah setiap pembangkit H tetap berada di H saat dikonjugasi oleh g.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung normalizer N_{D₄}(H) untuk H = ⟨s⟩ = {e, s} ≤ D₄ (berorde 8). 1) Karena H ≤ N_{D₄}(H), orde N_{D₄}(H) harus kelipatan 2 pembagi 8, yaitu 2, 4, atau 8. 2) Uji konjugasi s oleh r, r², dan rs: rsr⁻¹ = r²s ∉ H, sehingga r ∉ N_{D₄}(H); r²sr⁻² = s ∈ H, sehingga r² ∈ N_{D₄}(H); dan (rs)s(rs)⁻¹ = rsr⁻¹ = r²s ∉ H. 3) Karena r² ∈ N_{D₄}(H) dan s ∈ H, subgrup ⟨r², s⟩ = {e, r², s, r²s} berorde 4 termuat di N_{D₄}(H); dan karena N_{D₄}(H) ≠ D₄ (sebab r ∉ N_{D₄}(H)), ordenya tepat 4. Hasil akhir: N_{D₄}(⟨s⟩) = {e, r², s, r²s} ≅ V₄ berorde 4. Verifikasi: Cek (r²s)s(r²s)⁻¹ = r²s ∈ H (tepatnya, (r²s)s(r²s)⁻¹ = r²sss r² = r²s r² = r⁴s = s ∈ H!). Latihan: Hitung N_{S₄}(H) untuk H = ⟨(1 2 3 4)⟩ ≤ S₄.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi dan perhitungan N_G(H); penghitungan jumlah konjugat H lewat indeks N_G(H) dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aksi konjugasi subbab A dengan konsep stabilizer Bab 3 dan membuka rumus jumlah konjugat di subbab C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>C. Ukuran orbit subgroup</h3></summary>
<p><strong>Catatan:</strong> Jumlah subgrup berbeda di G yang konjugat dengan H = indeks normalizer-nya: |{gHg⁻¹ | g ∈ G}| = [G : N_G(H)].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan Teorema Orbit–Stabilizer pada aksi konjugasi subgrup untuk menghitung jumlah konjugat H serta membatasi jumlah subgrup Sylow.</p>
<h4>Poin bahasan</h4>
<p>Karena N_G(H) adalah stabilizer H pada aksi Sub(G), jumlah subgrup yang konjugat dengan H = [G : N_G(H)], yang wajib membagi [G : H] karena H ≤ N_G(H) ≤ G. Fakta bahwa jumlah subgrup konjugat selalu membagi [G : H] menjadi tulang punggung pembuktian Teorema Sylow di Buku 16.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah subgrup konjugat dari H dalam G adalah |Orb_G(H)| = [G : N_G(H)], yang membagi [G : H] = |G| / |H|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung [G : H]. 2) Cari N_G(H) (atau hitung langsung semua gHg⁻¹ yang berbeda). 3) Verifikasi bahwa jumlah konjugat × |N_G(H)| = |G|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah subgrup konjugat dari H = ⟨(1 2 3)⟩ ≤ A₄ (|A₄| = 12, |H| = 3). 1) Karena H ≤ N_{A₄}(H) ≤ A₄ dan [A₄ : H] = 4, maka |N_{A₄}(H)| hanya mungkin 3, 6, atau 12. 2) Cek apakah ada unsur berorde 2 di A₄ (misal σ = (1 2)(3 4)) yang menormalkan H: σ(1 2 3)σ⁻¹ = (2 1 4) = (1 4 2) ∉ H, sehingga tidak ada unsur berorde 2 di N_{A₄}(H). Karena seluruh unsur berorde 3 lain juga tidak menormalkan H (misalnya (1 2 4)(1 2 3)(1 4 2) = (2 4 3) ∉ H), diperoleh N_{A₄}(H) = H berorde 3. Hasil akhir: Jumlah subgrup konjugat H di A₄ adalah [A₄ : N_{A₄}(H)] = 12/3 = 4. Verifikasi: Keempat konjugat H adalah ⟨(1 2 3)⟩, ⟨(1 2 4)⟩, ⟨(1 3 4)⟩, dan ⟨(2 3 4)⟩, dan 4 × 3 = 12 = |A₄|. Latihan: Hitung jumlah subgrup konjugat dari H = ⟨(1 2 3 4)⟩ di S₄.</p>
<h4>Batas Cakupan</h4>
<p>Membahas jumlah konjugat subgrup secara umum; kondisi khusus saat jumlah konjugatnya tepat 1 dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Bab 5D ke aksi subbab A–B dan langsung menyiapkan jembatan menuju Teorema Sylow (Buku 16). Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>D. Normal iff normalizer penuh</h3></summary>
<p><strong>Catatan:</strong> Subgrup H normal di G iff normalizer-nya adalah seluruh grup G (N_G(H) = G), yang setara dengan memiliki tepat 1 konjugat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan ekuivalensi H ⊴ G ⇔ N_G(H) = G ⇔ |Orb_G(H)| = 1 untuk menguji normalitas subgrup secara cepat.</p>
<h4>Poin bahasan</h4>
<p>Jika kelas tipe subgrup (misal satu-satunya subgrup berorde d) hanya berjumlah 1 di G, maka subgrup tersebut tidak punya konjugat lain, sehingga orbitnya singleton, N_G(H) = G, dan H wajib normal di G. Prinsip "unik ⇒ normal" ini adalah cara paling ringkas membuktikan normalitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>H ⊴ G ⇔ N_G(H) = G ⇔ [G : N_G(H)] = 1 ⇔ satu-satunya konjugat H adalah H sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan H ⊴ G lewat keunikan: tunjukkan bahwa H adalah satu-satunya subgrup G berorde |H| (atau invarian konjugasi lain); karena konjugat gHg⁻¹ juga berorde |H|, maka gHg⁻¹ = H ∀g ∈ G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Gunakan prinsip normalizer penuh untuk membuktikan subgrup V₄ = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} normal di S₄, sedangkan subgrup K = {(), (1 2), (3 4), (1 2)(3 4)} tidak normal di S₄. 1) Konjugasi mempertahankan tipe siklus. V₄ memuat identitas dan seluruh 3 permutasi bertipe (2, 2) di S₄. Karena himpunan permutasi bertipe (2, 2) invarian di bawah konjugasi, gV₄g⁻¹ = V₄ ∀g ∈ S₄, sehingga N_{S₄}(V₄) = S₄ dan V₄ ⊴ S₄. 2) Untuk K, konjugasikan dengan (1 3): (1 3)(1 2)(1 3) = (2 3) ∉ K, sehingga (1 3) ∉ N_{S₄}(K). Bahkan N_{S₄}(K) = D₄ berorde 8, memberi [S₄ : N_{S₄}(K)] = 24/8 = 3 konjugat K. Hasil akhir: V₄ normal (1 konjugat, normalizer S₄), sedangkan K tidak normal (3 konjugat, normalizer berorde 8). Verifikasi: K = ⟨(1 2), (3 4)⟩, dan ketiga konjugatnya berpadanan dengan 3 cara mempartisi {1, 2, 3, 4} menjadi dua pasang. Latihan: Buktikan bahwa jika H satu-satunya subgrup siklik berorde 5 di grup berorde 20, maka H ⊴ G.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ekuivalensi normalitas dengan normalizer penuh; perbandingan dengan centralizer subgrup dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 6F dengan subbab B–C dan menjadi alat pembuktian normalitas langsung di luar Teorema Indeks 2. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>E. Centralizer subgroup dan normalizer</h3></summary>
<p><strong>Catatan:</strong> Setiap unsur yang komutatif dengan seluruh H pasti menormalkan H, sehingga C_G(H) ⊴ N_G(H), dengan hasil bagi N_G(H)/C_G(H) terbenam di Aut(H).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan C_G(H) (komutatif titik demi titik) dari N_G(H) (stabilizer himpunan), membuktikan C_G(H) ⊴ N_G(H), dan menerapkan Teorema N/C.</p>
<h4>Poin bahasan</h4>
<p>Aksi konjugasi N_G(H) pada subgrup H mendefinisikan homomorfisme Ψ : N_G(H) → Aut(H) (sebab konjugasi adalah automorfisme dan gHg⁻¹ = H). Kernel homomorfisme ini adalah unsur g ∈ N_G(H) memenuhi ghg⁻¹ = h ∀h ∈ H—tepat adalah C_G(H)! Jadi C_G(H) ⊴ N_G(H) dan N_G(H)/C_G(H) ↪ Aut(H).</p>
<h4>Definisi &amp; notasi</h4>
<p>Centralizer subgrup H adalah C_G(H) = {g ∈ G | ghg⁻¹ = h, ∀h ∈ H}. Berlaku C_G(H) ⊴ N_G(H) dan N_G(H)/C_G(H) isomorfik terhadap subgrup dari Aut(H) (Teorema N/C).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung N_G(H) dan C_G(H). 2) Hitung |Aut(H)| dan gunakan fakta bahwa [N_G(H) : C_G(H)] membagi |Aut(H)|. 3) Jika |G| dan |Aut(H)| relatif prima, simpulkan N_G(H) = C_G(H).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Terapkan Teorema N/C pada H = ⟨(1 2 3)⟩ ≤ S₃. 1) Karena H ⊴ S₃, diperoleh N_{S₃}(H) = S₃ (berorde 6). 2) Hitung C_{S₃}(H): unsur yang komutatif dengan (1 2 3) hanyalah H sendiri (berorde 3), sebab (1 2)(1 2 3)(1 2) = (1 3 2) ≠ (1 2 3). Jadi C_{S₃}(H) = H berorde 3. 3) Hitung hasil bagi N_{S₃}(H)/C_{S₃}(H) = S₃/H berorde 6/3 = 2. Di sisi lain, Aut(ℤ₃) ≅ ℤ₃× ≅ ℤ₂ berorde 2. Hasil akhir: N_{S₃}(H)/C_{S₃}(H) ≅ Aut(H) ≅ ℤ₂, memperlihatkan C_G(H) sejati lebih kecil daripada N_G(H) meskipun keduanya subgrup normal dari N_G(H). Verifikasi: Aksi (1 2) memetakan (1 2 3) ↦ (1 3 2) = (1 2 3)⁻¹, yaitu automorfisme inversi di Aut(ℤ₃). Latihan: Gunakan Teorema N/C untuk membuktikan setiap grup berorde 15 (memuat subgrup normal berorde 5 dan 3) bersiklik, karena fpb(15, |Aut(ℤ₅)|) = fpb(15, 4) = 1 dan fpb(15, |Aut(ℤ₃)|) = 1.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 10 dengan Teorema N/C; implikasinya pada pusat dan persamaan kelas dibahas di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi perbedaan stabilizer titik demi titik vs himpunan (Bab 3D) ke tingkat subgrup dan menyiapkan alat ampuh klasifikasi grup. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.4 (Teorema N/C pada §4.4); Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

</details>
<details>
<summary><h2>Bab 11: Pusat dan persamaan kelas</h2></summary>
<p><strong>Catatan:</strong> Memisahkan kelas konjugasi berukuran 1 (pusat grup Z(G)) dari kelas berukuran lebih besar memberi persamaan kelas yang mengikat struktur grup berhingga.</p>

<details>
<summary><h3>A. Pusat grup</h3></summary>
<p><strong>Catatan:</strong> Pusat grup Z(G) adalah himpunan unsur yang komutatif dengan setiap unsur G, yang = himpunan titik tetap aksi konjugasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan pusat Z(G), menghubungkannya dengan centralizer dan kelas konjugasi singleton, serta menghitung Z(G) pada grup konkret.</p>
<h4>Poin bahasan</h4>
<p>Unsur z ∈ G berada di Z(G) iff gz = zg ∀g ∈ G, yang setara dengan gzg⁻¹ = z (yakni C_G(z) = G atau |Cl_G(z)| = 1). Jadi Z(G) = ⋂_{x ∈ G} C_G(x) dan G abelian iff Z(G) = G.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pusat (center) dari G adalah Z(G) = {z ∈ G | gz = zg, ∀g ∈ G} = {z ∈ G | |Cl_G(z)| = 1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis syarat zx = xz untuk himpunan pembangkit x ∈ S dari G. 2) Selesaikan sistem persamaan tersebut untuk z ∈ G. 3) Verifikasi setiap solusi memang komutatif dengan seluruh pembangkit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan pusat grup dihedral D₆ = ⟨r, s | r⁶ = s² = e, srs = r⁻¹⟩ (berorde 12). 1) Uji unsur rotasi r^k (0 ≤ k ≤ 5): agar sr^k = r^k s, karena sr^k s = r^{-k}, diperlukan r^{-k} = r^k ⇔ r^{2k} = e ⇔ 6 | 2k ⇔ k ∈ {0, 3}. Jadi dari rotasi, hanya e dan r³ yang komutatif dengan s. 2) Uji unsur refleksi r^k s terhadap r: r(r^k s) = r^{k+1} s, sedangkan (r^k s)r = r^{k-1} s; karena r^{k+1} ≠ r^{k-1} (6 ∤ 2), tak ada refleksi yang komutatif dengan r. Hasil akhir: Z(D₆) = {e, r³} berorde 2. Verifikasi: r³·r = r⁴ = r·r³ dan s·r³ = r^{-3}s = r³s. Latihan: Tentukan pusat grup D₅ (berorde 10) dan jelaskan perbedaan hasilnya dengan D₆.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi dan perhitungan Z(G); pembuktian normalitas Z(G) serta hasil baginya dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan titik tetap global Bab 6C dengan aksi konjugasi Bab 9 dan menyiapkan normalitas Z(G) di subbab B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.2 dan §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>B. Pusat adalah subgroup normal</h3></summary>
<p><strong>Catatan:</strong> Karena Z(G) adalah kernel dari aksi konjugasi G pada dirinya sendiri, Z(G) selalu normal di G (bahkan karakteristik).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Z(G) ⊴ G lewat kernel aksi konjugasi serta menerapkan kriteria G/Z(G) siklik ⇒ G abelian.</p>
<h4>Poin bahasan</h4>
<p>Aksi konjugasi Φ : G → Aut(G) mengirimkan g ke automorfisme dalam i_g(x) = gxg⁻¹. Kernelnya adalah {g ∈ G | gxg⁻¹ = x, ∀x ∈ G} = Z(G), sehingga Z(G) ⊴ G dan G/Z(G) ≅ Inn(G). jika G/Z(G) siklik, maka setiap unsur berbentuk g_0^k z saling komutatif sehingga G wajib abelian!</p>
<h4>Definisi &amp; notasi</h4>
<p>Z(G) ⊴ G, dengan G/Z(G) ≅ Inn(G) ≤ Aut(G). Jika G/Z(G) siklik, maka G abelian (sehingga Z(G) = G dan G/Z(G) trivial).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti G/Z(G) siklik ⇒ G abelian: misalkan G/Z(G) = ⟨aZ(G)⟩; maka sebarang x, y ∈ G dapat ditulis x = a^m z₁ dan y = a^n z₂ (z₁, z₂ ∈ Z(G)), sehingga xy = a^{m+n}z₁z₂ = yx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Gunakan kriteria G/Z(G) siklik untuk membuktikan setiap grup G berorde pq (dengan p, q prima dan |Z(G)| &gt; 1) wajib abelian, serta analisis D₄/Z(D₄). 1) Misal |G| = 15 = 3 × 5 dan |Z(G)| &gt; 1. Karena |Z(G)| membagi 15, kemungkinannya |Z(G)| ∈ {3, 5, 15}. Jika |Z(G)| = 3 maka |G/Z(G)| = 5 (prima, jadi siklik!), yang memaksa G abelian dan |Z(G)| = 15 (kontradiksi). Demikian pula |Z(G)| = 5 memberi |G/Z(G)| = 3 (siklik, kontradiksi). Jadi wajib |Z(G)| = 15 (G abelian). 2) Pada D₄ (orde 8), Z(D₄) = {e, r²} berorde 2, sehingga D₄/Z(D₄) berorde 4. Karena D₄ non-abelian, D₄/Z(D₄) tidak mungkin siklik (ℤ₄), sehingga wajib isomorfik dengan V₄ ≅ ℤ₂ × ℤ₂! Hasil akhir: Z(D₄) ⊴ D₄ dan D₄/Z(D₄) ≅ V₄. Verifikasi: Di D₄/Z(D₄), (rZ)² = r²Z = Z, (sZ)² = Z, dan (rsZ)² = Z, sehingga semua unsur tak identitas berorde 2. Latihan: Buktikan bahwa Z(Q₈) ⊴ Q₈ dan tentukan grup hasil bagi Q₈/Z(Q₈).</p>
<h4>Batas Cakupan</h4>
<p>Membahas normalitas Z(G) dan G/Z(G); persamaan partisi ukuran seluruh kelas konjugasi dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan kernel aksi Bab 2C pada aksi konjugasi Bab 9A dan menjadi batu loncatan menuju persamaan kelas di subbab C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>C. Persamaan kelas</h3></summary>
<p><strong>Catatan:</strong> Persamaan kelas mempartisi orde grup berhingga G menjadi ukuran pusatnya ditambah jumlah indeks centralizer wakil-wakil kelas konjugasi non-pusat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan dan membuktikan Persamaan Kelas untuk grup berhingga serta menguji keabsahan kandidat persamaan kelas.</p>
<h4>Poin bahasan</h4>
<p>Karena kelas-kelas konjugasi mempartisi G, jumlah ukurannya = |G|. Kelas berukuran 1 tepat membentuk Z(G), sedangkan tiap kelas non-pusat K_i = Cl_G(x_i) memiliki ukuran [G : C_G(x_i)] = |G| / |C_G(x_i)| ≥ 2 yang membagi |G|.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan Kelas (The Class Equation): Untuk grup berhingga G, |G| = |Z(G)| + ∑_{i=1}^k [G : C_G(x_i)], dengan x₁, ..., x_k adalah wakil dari setiap kelas konjugasi berukuran lebih besar dari 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyusun Persamaan Kelas: 1) tentukan Z(G) dan catat |Z(G)|; 2) partisi G \ Z(G) menjadi kelas-kelas konjugasi; 3) tulis |G| sebagai penjumlahan suku 1 (sebanyak |Z(G)| kali, atau ditulis |Z(G)|) ditambah ukuran tiap kelas non-pusat, dan cek bahwa tiap suku membagi |G|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Susun Persamaan Kelas grup alternasi A₄ (berorde 12). 1) Periksa pusat Z(A₄): tak ada unsur selain () yang komutatif dengan semua unsur (misal (1 2)(3 4) tidak komutatif dengan (1 2 3)), jadi |Z(A₄)| = 1. 2) Hitung kelas non-pusat: tiga unsur tipe (2, 2) yakni (1 2)(3 4), (1 3)(2 4), (1 4)(2 3) saling konjugat melalui (1 2 3), membentuk 1 kelas berukuran 3 (dengan |C_{A₄}| = 4). 3) Delapan siklus-3 terpecah menjadi dua kelas di A₄ karena |C_{A₄}((1 2 3))| = 3, sehingga tiap kelas berukuran 12/3 = 4: satu kelas berisi {(1 2 3), (1 4 2), (1 3 4), (2 4 3)} dan satu lagi berisi inversnya {(1 3 2), (1 2 4), (1 4 3), (2 3 4)}. Hasil akhir: Persamaan Kelas A₄ adalah 12 = 1 + 3 + 4 + 4. Verifikasi: Seluruh suku (1, 3, 4, 4) membagi 12, dan 1 + 3 + 4 + 4 = 12 = |A₄|. Latihan: Susun Persamaan Kelas untuk grup dihedral D₅ (berorde 10) dan grup simetrik S₄ (berorde 24).</p>
<h4>Batas Cakupan</h4>
<p>Membahas formulasi dan penyusunan Persamaan Kelas umum; contoh detail S₃ dibahas di subbab D dan aplikasi p-group di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 4C (partisi orbit), Bab 9D (ukuran kelas), dan subbab A–B menjadi persamaan paling fundamental untuk grup berhingga. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>D. Menyusun kelas S3</h3></summary>
<p><strong>Catatan:</strong> Grup S₃ (berorde 6) adalah grup non-abelian terkecil dan memiliki persamaan kelas 6 = 1 + 2 + 3, sesuai tiga tipe siklusnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun seluruh kelas konjugasi, centralizer tiap wakil, dan persamaan kelas S₃ secara lengkap serta membuktikan ukuran 1 + 2 + 3 adalah satu-satunya partisi non-abelian untuk orde 6.</p>
<h4>Poin bahasan</h4>
<p>Di S₃, unsur-unsurnya terbagi menurut tipe siklus: 1 identitas (), 2 siklus-3 {(1 2 3), (1 3 2)}, dan 3 transposisi {(1 2), (1 3), (2 3)}. Masing-masing tipe siklus membentuk tepat satu kelas konjugasi, memberikan centralizer berorde 6, 3, dan 2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan kelas S₃: 6 = 1 + 2 + 3, berkorespondensi dengan Cl(()) = {()}, Cl((1 2 3)) = {(1 2 3), (1 3 2)}, dan Cl((1 2)) = {(1 2), (1 3), (2 3)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung C_{S₃}(σ) untuk wakil tiap kelas. 2) Hitung [S₃ : C_{S₃}(σ)] = 6 / |C_{S₃}(σ)|. 3) Jumlahkan seluruh ukuran kelas dan cek grup hasil bagi atau normalitas gabungan kelas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Lakukan audit lengkap kelas konjugasi di S₃ dan tunjukkan cara membaca subgrup normal S₃ langsung dari persamaan kelas 6 = 1 + 2 + 3. 1) C_{S₃}(()) = S₃ (orde 6, ukuran kelas 1); C_{S₃}((1 2 3)) = ⟨(1 2 3)⟩ (orde 3, ukuran kelas 2); C_{S₃}((1 2)) = ⟨(1 2)⟩ (orde 2, ukuran kelas 3). 2) Subgrup normal N ⊴ S₃ harus adalah gabungan kelas konjugasi yang memuat () dan memiliki ukuran |N| membagi 6. 3) Uji kombinasi suku {1, 2, 3} yang memuat 1: 1 (trivial), 1 + 2 = 3 (membagi 6 ⇒ A₃ ⊴ S₃!), 1 + 3 = 4 (tidak membagi 6), dan 1 + 2 + 3 = 6 (S₃ sendiri). Hasil akhir: Persamaan kelas 6 = 1 + 2 + 3 tidak hanya membuktikan Z(S₃) = {()}, melainkan juga membuktikan A₃ adalah satu-satunya subgrup normal sejati tak trivial di S₃. Verifikasi: Gabungan {()} ∪ {(1 2 3), (1 3 2)} tertutup terhadap perkalian dan tepat adalah A₃. Latihan: Lakukan analisis serupa pada persamaan kelas D₄ (8 = 1 + 1 + 2 + 2 + 2) untuk mendaftar seluruh subgrup normal D₄.</p>
<h4>Batas Cakupan</h4>
<p>Studi kasus tuntas S₃; pembatasan interpretasi keliru tentang pusat trivial dan kesederhanaan grup dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Memberikan ilustrasi paling transparan dari Persamaan Kelas subbab C dan cara membacanya untuk mendeteksi subgrup normal. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 23.</p>

</details>

<details>
<summary><h3>E. Pusat trivial bukan sederhana</h3></summary>
<p><strong>Catatan:</strong> Memiliki pusat trivial Z(G) = {e} tidak berarti grup G sederhana (simple); banyak grup dengan Z(G) = {e} tetap memiliki subgrup normal sejati tak trivial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membantah miskonsepsi "Z(G) = {e} ⇒ G sederhana" dengan contoh tandingan nyata dan membedakan Z(G) dari himpunan subgrup normal.</p>
<h4>Poin bahasan</h4>
<p>Jika G sederhana dan non-abelian, memang Z(G) harus {e} (karena Z(G) ⊴ G). Namun implikasi sebaliknya tidak berlaku: subgrup normal N ⊴ G dapat terbentuk dari gabungan beberapa kelas konjugasi yang berukuran lebih dari 1, seperti A_n ⊴ S_n atau V₄ ⊴ A₄.</p>
<h4>Definisi &amp; notasi</h4>
<p>(G sederhana non-abelian) ⇒ Z(G) = {e}, namun Z(G) = {e} ⇏ G sederhana. Subgrup normal adalah gabungan kelas konjugasi (termasuk {e}) yang tertutup terhadap operasi grup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyangkal klaim kesederhanaan dari Z(G) = {e}: tunjukkan Z(G) = {e}, lalu tampilkan satu subgrup normal N ⊴ G dengan 1 &lt; |N| &lt; |G| (sebagai gabungan {e} dan satu atau lebih kelas konjugasi non-pusat).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Berikan dua contoh tandingan eksplisit: S₃ (berorde 6) dan A₄ (berorde 12). 1) Pada S₃, persamaan kelas 6 = 1 + 2 + 3 memberi |Z(S₃)| = 1, tetapi A₃ (berorde 1 + 2 = 3) adalah subgrup normal sejati tak trivial di S₃. 2) Pada A₄, persamaan kelas 12 = 1 + 3 + 4 + 4 memberi |Z(A₄)| = 1, tetapi gabungan kelas 1 + 3 = 4 membentuk V₄ = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} yang normal di A₄. Hasil akhir: Baik S₃ maupun A₄ memiliki pusat trivial tetapi tidak sederhana. Verifikasi: Pada S₄ (24 = 1 + 3 + 6 + 6 + 8), Z(S₄) = {()}, namun baik V₄ (1 + 3 = 4) maupun A₄ (1 + 3 + 8 = 12) normal di S₄. Latihan: Tunjukkan bahwa grup dihedral D₅ (berorde 10) memiliki pusat trivial namun memuat subgrup normal berorde 5.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 11 dengan pagar logika tentang pusat dan kesederhanaan; Bab 12 menerapkan persamaan kelas ke p-group.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan hasil subbab C–D untuk meluruskan kekeliruan logika sebelum masuk ke teorema-teorema p-group di Bab 12. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Akibat aksi bagi grup pangkat prima</h2></summary>
<p><strong>Catatan:</strong> Ketika grup berorde pangkat prima (p-group) beraksi pada himpunan berhingga, kongruensi modulo p memaksa hasil struktural yang kuat seperti Z(G) ≠ {e}.</p>

<details>
<summary><h3>A. Orbit p-group</h3></summary>
<p><strong>Catatan:</strong> Jika grup berorde p^n (p prima) beraksi pada himpunan hingga X, maka ukuran setiap orbit bukan titik tetap pasti habis dibagi p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan setiap orbit aksi p-group berukuran 1 atau kelipatan p (yakni p^k dengan k ≥ 1).</p>
<h4>Poin bahasan</h4>
<p>Menurut Teorema Orbit–Stabilizer, |G·x| membagi |G| = p^n. Karena pembagi dari p^n hanyalah p^k (0 ≤ k ≤ n), setiap orbit hanya bisa berukuran 1 (k = 0, titik tetap global) atau p^k dengan k ≥ 1 (kelipatan p).</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup G dinamai p-group berhingga jika |G| = p^n untuk bilangan prima p dan bilangan bulat n ≥ 1. Untuk setiap x ∈ X pada aksi G di X, berlaku |G·x| = 1 atau p | |G·x|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan |G| = p^n. 2) Bagi semua orbit X menjadi dua kelompok: orbit berukuran 1 (yang membentuk X^G) dan orbit berukuran p^{k_i} dengan k_i ≥ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi 2-group D₄ (orde 2³ = 8) pada himpunan 6 sisi kubus atau lebih sederhana pada himpunan X = {6 subhimpunan berisi 2 dari {1, 2, 3, 4}} lewat aksi D₄ ≤ S₄ (r = (1 2 3 4), s = (2 4)). 1) Hitung orbit {1, 2}: r mengirim {1, 2}→{2, 3}→{3, 4}→{4, 1}, dan s mempertahankan himpunan 4 sisi persegi ini, sehingga Orb({1, 2}) berukuran 4 = 2². 2) Hitung orbit {1, 3} (diagonal): r mengirim {1, 3}→{2, 4}→{1, 3}, dan s menjaga {1, 3} tetap, sehingga Orb({1, 3}) = {{1, 3}, {2, 4}} berukuran 2 = 2¹. Hasil akhir: Ukuran orbitnya adalah 4 dan 2 (keduanya kelipatan p = 2; jumlah = 6). Verifikasi: Masing-masing pembagi 8, dan |X| = 6 ≡ 0 (mod 2) sehingga titik tetap global memang 0 ≡ 0 (mod 2). Latihan: Untuk aksi ℤ₉ (orde 3²) pada himpunan berukuran 10, buktikan mengapa aksi tersebut wajib memiliki sedikitnya satu titik tetap.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ukuran tiap orbit p-group; rumus kongruensi global |X| ≡ |X^G| (mod p) dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan keterbagian orbit Bab 5E khusus untuk |G| = p^n dan langsung memberi kongruensi titik tetap di subbab B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>B. Congruence titik tetap</h3></summary>
<p><strong>Catatan:</strong> Untuk setiap aksi p-group G pada himpunan hingga X, jumlah titik tetap global kongruen dengan ukuran X modulo p: |X^G| ≡ |X| (mod p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan teorema kongruensi titik tetap |X^G| ≡ |X| (mod p) dan memakainya untuk menjamin eksistensi titik tetap.</p>
<h4>Poin bahasan</h4>
<p>Jika kita menjumlahkan ukuran seluruh orbit pada partisi X, kita memperoleh |X| = |X^G| + ∑ |G·x_i| di mana setiap suku pada penjumlahan kedua habis dibagi p. Mengambil modulo p di kedua ruas langsung melenyapkan seluruh orbit tak trivial dan menyisakan |X| ≡ |X^G| (mod p).</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Kongruensi Titik Tetap p-group: Jika |G| = p^n dan G beraksi pada himpunan hingga X, maka |X| ≡ |X^G| (mod p). jika p ∤ |X|, maka X^G ≠ ∅.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung |X| mod p. 2) Jika |X| ≢ 0 (mod p), langsung simpulkan |X^G| ≥ 1 (ada titik tetap). 3) Jika |X| ≡ 0 (mod p) dan sudah diketahui ada 1 titik tetap (misal e pada konjugasi), maka wajib ada sedikitnya p titik tetap (karena |X^G| ≥ 1 dan p | |X^G| ⇒ |X^G| ≥ p)!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Misalkan grup G berorde 27 = 3³ beraksi pada himpunan X berukuran 17. Berapa jumlah minimum titik tetap global yang mungkin. 1) Hitung 17 mod 3 = 2. 2) Menurut teorema kongruensi, |X^G| ≡ 2 (mod 3). 3) Karena |X^G| ≥ 0 dan |X^G| ≤ 17, nilai yang mungkin adalah 2, 5, 8, 11, 14, atau 17. Hasil akhir: Aksi wajib memiliki sedikitnya 2 titik tetap global (tidak mungkin 0 atau 1). Verifikasi: Jika terdapat 2 titik tetap, sisa 15 titik terpecah misalnya menjadi lima orbit berukuran 3 atau satu orbit 9 dan dua orbit 3 (karena 15 = 9 + 3 + 3). Latihan: Buktikan bahwa setiap aksi grup berorde 16 pada himpunan berukuran 25 memiliki sedikitnya satu titik tetap.</p>
<h4>Batas Cakupan</h4>
<p>Membahas teorema kongruensi umum |X^G| ≡ |X| (mod p); penerapannya pada aksi konjugasi p-group dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan subbab A dengan partisi orbit Bab 4C untuk menciptakan alat bukti paling ringkas bagi pusat p-group di subbab C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>C. Pusat p-group nontrivial</h3></summary>
<p><strong>Catatan:</strong> Setiap grup berhingga berorde p^n (p prima, n ≥ 1) memiliki pusat tak trivial: |Z(G)| ≥ p (sehingga untuk n ≥ 2, p-group tidak pernah sederhana).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Z(G) ≠ {e} ∀p-group berhingga memakai Persamaan Kelas dan kongruensi modulo p.</p>
<h4>Poin bahasan</h4>
<p>Dengan membiarkan p-group G beraksi pada dirinya sendiri lewat konjugasi, kita punya X = G dan X^G = Z(G). Menurut subbab B, |Z(G)| ≡ |G| = p^n ≡ 0 (mod p). Karena e ∈ Z(G), kita tahu |Z(G)| ≥ 1, dan satu-satunya kelipatan p yang ≥ 1 adalah ≥ p!</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Pusat p-group: Jika |G| = p^n (p prima, n ≥ 1), maka p | |Z(G)|, sehingga Z(G) ≠ {e}. Akibatnya, untuk n ≥ 2, G memuat subgrup normal berorde p (dari Teorema Cauchy pada Z(G)), sehingga G bukan grup sederhana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti tiga baris via Persamaan Kelas: |G| = |Z(G)| + ∑ [G : C_G(x_i)]. Karena setiap suku [G : C_G(x_i)] &gt; 1 membagi p^n, maka p membagi tiap [G : C_G(x_i)]. Karena p membagi |G|, p juga membagi |Z(G)|. Karena e ∈ Z(G), |Z(G)| ≥ p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Terapkan analisis ini pada sembarang grup G berorde 8 = 2³. Tentukan kemungkinan ukuran |Z(G)| dan bentuk persamaan kelasnya. 1) Karena |G| = 2³, maka 2 | |Z(G)| dan |Z(G)| | 8, sehingga |Z(G)| ∈ {2, 4, 8}. 2) Uji kemungkinan |Z(G)| = 4: maka |G/Z(G)| = 8/4 = 2 (prima, sehingga siklik!). Menurut Bab 11B, G/Z(G) siklik memaksa G abelian, sehingga |Z(G)| = 8 (kontradiksi dengan 4). 3) Jadi untuk grup non-abelian berorde 8 (seperti D₄ dan Q₈), wajib |Z(G)| = 2, dan sisa 6 unsur terpecah menjadi tiga kelas berukuran 2 (8 = 2 + 2 + 2 + 2, atau 1 + 1 + 2 + 2 + 2 bila 1 dipisah per unsur pusat). Hasil akhir: Setiap grup berorde 8 memiliki |Z(G)| = 2 (jika non-abelian) atau |Z(G)| = 8 (jika abelian). Verifikasi: Cocok sempurna dengan Z(D₄) = {e, r²} dan Z(Q₈) = {1, −1}. Latihan: Buktikan bahwa setiap grup berorde 27 memiliki pusat berorde 3 atau 27, dan selalu memiliki subgrup normal berorde 3 dan berorde 9.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan Z(G) ≠ {e} untuk p^n; implikasi khusus untuk n = 2 (grup berorde p²) dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Puncak penerapan Persamaan Kelas (Bab 11C) bersama kongruensi titik tetap (subbab B), yang langsung mengklasifikasikan grup orde p² di subbab D. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

<details>
<summary><h3>D. Grup orde p² abelian</h3></summary>
<p><strong>Catatan:</strong> Setiap grup G berorde p² (p prima) pasti berabelian, dan isomorfik dengan ℤ_{p²} atau ℤ_p × ℤ_p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan setiap grup berorde p² adalah abelian dengan memadukan Teorema Pusat p-group dan kriteria G/Z(G) siklik.</p>
<h4>Poin bahasan</h4>
<p>Jika |G| = p², maka menurut subbab C pusat Z(G) memiliki orde p atau p². Jika |Z(G)| = p², G abelian. Jika |Z(G)| = p, maka |G/Z(G)| = p²/p = p (prima), sehingga G/Z(G) wajib siklik! Menurut Bab 11B, hal ini memaksa G abelian sehingga |Z(G)| = p², kontradiksi dengan asumsi awal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Grup Orde p²: Jika |G| = p² (p prima), maka G abelian. Lebih lanjut, G ≅ ℤ_{p²} (jika ada unsur berorde p²) atau G ≅ ℤ_p × ℤ_p (jika setiap unsur ≠ e berorde p).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti cepat: (1) |Z(G)| ∈ {p, p²} dari subbab C; (2) Jika |Z(G)| = p ⇒ |G/Z(G)| = p ⇒ G/Z(G) siklik ⇒ G abelian ⇒ |Z(G)| = p² (kontradiksi); (3) Jadi |Z(G)| = p² ⇒ G abelian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Terapkan teorema ini untuk mengklasifikasikan semua grup berorde 9 = 3² dan 49 = 7² hingga isomorfisme, serta cek tabel jumlah kelas konjugasinya. 1) Untuk |G| = 9: G wajib abelian, sehingga hanya ada dua tipe: ℤ₉ (memuat unsur berorde 9) dan ℤ₃ × ℤ₃ (semua unsur ≠ e berorde 3). 2) Untuk |G| = 49: G wajib abelian, sehingga hanya ada dua tipe: ℤ₄₉ dan ℤ₇ × ℤ₇. Hasil akhir: Tidak ada grup non-abelian berorde 4, 9, 25, 49, atau p² mana pun; seluruhnya memiliki persamaan kelas p² = 1 + 1 + ... + 1. Verifikasi: Orde non-abelian terkecil adalah 6 (S₃), diikuti 8 (D₄, Q₈), 10 (D₅), 12 (A₄, D₆, Dic₁₂)—tak ada yang berbentuk p². Latihan: Buktikan bahwa di grup G berorde p², setiap subgrup H ≤ G otomatis normal di G.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan abelian bagi orde p²; keterbatasan metode aksi saja untuk orde p³ dan klasifikasi penuh dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan klasifikasi p² sebagai kulminasi Bab 11–12 sebelum memperjelas batas kekuatan metode aksi grup di subbab E. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 23.</p>

</details>

<details>
<summary><h3>E. Aksi tidak memberi semua klasifikasi</h3></summary>
<p><strong>Catatan:</strong> Meski aksi p-group menjamin Z(G) ≠ {e} dan keabelianan orde p², aksi semata tidak memadai untuk mengklasifikasikan semua grup orde p³ atau orde komposit tanpa Teorema Sylow dan produk semilangsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali batas informasi diberikan persamaan kelas dan aksi grup dibandingkan klasifikasi struktural lengkap di Buku 16.</p>
<h4>Poin bahasan</h4>
<p>Dua grup non-isomorfik dapat memiliki persamaan kelas identik! Contoh klasiknya adalah D₄ dan Q₈: keduanya berorde 8, non-abelian, pusat berorde 2, dan memiliki persamaan kelas identik 8 = 1 + 1 + 2 + 2 + 2. Untuk membedakan keduanya atau mengklasifikasikan orde p³ (ada 5 grup: 3 abelian + 2 non-abelian), kita memerlukan orde unsur, subgrup Sylow, dan konstruksi ekstensi/produk semilangsung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Isomorfisme G₁ ≅ G₂ ⇒ persamaan kelas identik; tetapi persamaan kelas identik ⇏ G₁ ≅ G₂ (contoh: D₄ dan Q₈).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membedakan grup dengan persamaan kelas identik: periksa invarian tambahan seperti jumlah unsur berorde 2 (di D₄ ada 5 unsur berorde 2: r², s, rs, r²s, r³s; di Q₈ hanya ada 1 unsur berorde 2: −1) atau struktur hasil bagi oleh pusat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan D₄ dan Q₈ pada seluruh data yang terlihat oleh aksi konjugasi. 1) Pada D₄, ukuran kelas konjugasinya adalah {1, 1, 2, 2, 2} dengan |Z(D₄)| = 2 dan D₄/Z(D₄) ≅ V₄. 2) Pada Q₈, ukuran kelas konjugasinya juga {1, 1, 2, 2, 2} dengan |Z(Q₈)| = 2 dan Q₈/Z(Q₈) ≅ V₄. 3) Namun periksa orde unsur pada tiga kelas berukuran 2: di D₄, kelas {r, r³} berorde 4, sedangkan {s, r²s} dan {rs, r³s} berorde 2; di Q₈, ketiga kelas {±i}, {±j}, {±k} seluruhnya berorde 4! Hasil akhir: Persamaan kelas saja tidak membedakan D₄ dan Q₈; kita harus memeriksa orde unsur atau jumlah subgrup siklik untuk memisahkan keduanya. Verifikasi: D₄ memiliki 5 unsur berorde 2 dan 2 unsur berorde 4, sedangkan Q₈ memiliki 1 unsur berorde 2 dan 6 unsur berorde 4. Latihan: Cari dua grup abelian berorde 8 yang tidak isomorfik dan bandingkan persamaan kelas serta struktur orde unsurnya.</p>
<h4>Batas Cakupan</h4>
<p>Menutup kajian konjugasi dan p-group (Bab 9–12); klasifikasi grup abelian hingga dan Teorema Sylow dibahas tuntas di Buku 16.</p>
<h4>Keterkaitan</h4>
<p>Menetapkan batas tegas terhadap Buku 16 sekaligus menutup paruh pertama buku sebelum beralih ke kombinatorika pencacahan orbit (Rumus Burnside) di Bab 13–18. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.2.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Burnside melalui hitung ganda</h2></summary>
<p><strong>Catatan:</strong> Rumus Burnside (Lemma Cauchy–Frobenius) menghitung jumlah orbit berbeda pada X dengan mengambil rata-rata jumlah titik tetap atas seluruh unsur grup G.</p>

<details>
<summary><h3>A. Pasangan yang dihitung</h3></summary>
<p><strong>Catatan:</strong> Bukti Rumus Burnside bertumpu pada pencacahan himpunan pasangan tetap S = {(g, x) ∈ G × X | g·x = x} dengan dua urutan penjumlahan berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan himpunan pasangan insidensi S = {(g, x) ∈ G × X | g·x = x} dan merepresentasikannya sebagai matriks 0–1 (tabel tetap).</p>
<h4>Poin bahasan</h4>
<p>Hitung ganda (double counting) adalah teknik kombinatorika dasar: menyusun tabel berukuran |G| × |X| berisi 1 jika g·x = x dan 0 jika g·x ≠ x. Menjumlahkan entri 1 berdasarkan baris (unsur grup) dan berdasarkan kolom (titik di X) wajib memberi bilangan bulat |S| identik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G-himpunan berhingga X dengan grup berhingga G, definisikan S = {(g, x) ∈ G × X | g·x = x} ⊆ G × X.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bentuk tabel dengan baris g ∈ G dan kolom x ∈ X. 2) Isi entri (g, x) dengan 1 jika g·x = x dan 0 jika tidak. 3) Hitung total entri 1 dengan menjumlahkan per baris (subbab B) dan per kolom (subbab C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Susun himpunan S untuk aksi G = ℤ₂ = {0, 1} pada himpunan 4 titik X = {a, b, c, d} dengan 1 bertindak sebagai (a b)(c)(d). 1) Untuk g = 0 (identitas), 0·x = x berlaku ∀4 titik, memberi 4 pasangan: (0, a), (0, b), (0, c), (0, d). 2) Untuk g = 1, 1·a = b ≠ a, 1·b = a ≠ b, 1·c = c, dan 1·d = d, memberi 2 pasangan: (1, c), (1, d). Hasil akhir: |S| = 4 + 2 = 6 pasangan tetap. Verifikasi: Jika dihitung per titik x: a hanya tetap oleh 0 (1), b oleh 0 (1), c oleh 0 dan 1 (2), d oleh 0 dan 1 (2); jumlahnya 1 + 1 + 2 + 2 = 6 = |S|. Latihan: Daftarkan himpunan pasangan tetap S untuk aksi ℤ₃ pada segitiga sama sisi {1, 2, 3} dengan rotasi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pendefinisian himpunan pasangan S; penjumlahan menurut baris G dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Membuka rangkaian bukti Rumus Burnside (subbab A–E) dengan menggabungkan konsep X^g (Bab 6D) dan G_x (Bab 3A). Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>B. Hitung menurut unsur grup</h3></summary>
<p><strong>Catatan:</strong> Menjumlahkan pasangan (g, x) ∈ S berdasarkan unsur grup g ∈ G memberi ∑_{g ∈ G} |X^g|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan |S| = ∑_{g ∈ G} |X^g| dan menghitungnya secara efisien dengan mengelompokkan unsur G berdasarkan kelas konjugasi atau tipe simetri.</p>
<h4>Poin bahasan</h4>
<p>Pada tabel tetap, jumlah entri 1 di baris g = jumlah titik di X yang ditetapkan oleh g, yaitu |X^g| = |Fix(g)|. Karena dua unsur yang saling konjugat memiliki jumlah titik tetap yang sama (Bab 6D), kita cukup menghitung |X^g| satu kali ∀kelas konjugasi lalu mengalikan dengan ukuran kelasnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>|S| = ∑_{g ∈ G} |X^g|, dengan X^g = {x ∈ X | g·x = x}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kelompokkan unsur G ke kelas simetri atau tipe siklus. 2) Untuk tiap kelas, hitung |X^g| untuk satu wakil. 3) Kalikan ukuran kelas dengan |X^g| dan jumlahkan seluruhnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung |S| = ∑_{g ∈ D₄} |X^g| untuk aksi D₄ (orde 8) pada himpunan X = {8 titik sudut dan sisi persegi: 4 sudut + 4 sisi}. 1) Identitas e menetapkan seluruh 8 elemen (|X^e| = 8). 2) Dua rotasi 90° dan 270° (r, r³) memutar seluruh sudut dan sisi tanpa titik tetap (|X^r| = |X^{r³}| = 0). 3) Rotasi 180° (r²) menukar sudut dan sisi berseberangan (|X^{r²}| = 0). 4) Dua refleksi diagonal menetapkan 2 sudut dan menukar 4 sisi (|X^s| = 2), sedangkan dua refleksi tengah sisi menetapkan 2 sisi dan menukar 4 sudut (|X^{s'}| = 2). Hasil akhir: |S| = 8 + 0 + 0 + 0 + 2(2) + 2(2) = 16. Verifikasi: Nanti dengan Rumus Burnside, jumlah orbitnya adalah 16/8 = 2 (memang ada 2 orbit: 4 sudut dan 4 sisi!). Latihan: Hitung ∑_{g ∈ S₃} |X^g| untuk aksi S₃ pada himpunan 6 pasangan berurut (i, j) dengan i ≠ j dari {1, 2, 3}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas sisi pertama hitung ganda (penjumlahan atas g ∈ G); sisi kedua (penjumlahan atas x ∈ X) dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan |X^g| dari Bab 6D untuk menyusun ruas kanan Rumus Burnside dan dipasangkan dengan subbab C. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>C. Hitung menurut titik</h3></summary>
<p><strong>Catatan:</strong> Menjumlahkan pasangan (g, x) ∈ S berdasarkan titik x ∈ X memberi ∑_{x ∈ X} |G_x|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan |S| = ∑_{x ∈ X} |G_x| serta menyatukannya dengan subbab B menjadi persamaan ∑_{g ∈ G} |X^g| = ∑_{x ∈ X} |G_x|.</p>
<h4>Poin bahasan</h4>
<p>Pada tabel tetap, jumlah entri 1 di kolom x tepat adalah jumlah g ∈ G memenuhi g·x = x, yakni orde stabilizer |G_x|. Jadi penjumlahan seluruh kolom memberi ∑_{x ∈ X} |G_x|.</p>
<h4>Definisi &amp; notasi</h4>
<p>|S| = ∑_{x ∈ X} |G_x|, sehingga ∑_{g ∈ G} |X^g| = ∑_{x ∈ X} |G_x|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengevaluasi ∑_{x ∈ X} |G_x|: hitung |G_x| tiap titik x ∈ X (atau kelompokkan titik-titik yang seorbit karena |G_x| konstan pada setiap orbit) lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung ∑_{x ∈ X} |G_x| untuk aksi D₄ pada X = {4 sudut, 4 sisi} persegi dari subbab B, dan cocokkan dengan hasil |S| = 16. 1) Untuk setiap dari ke-4 sudut persegi, penstabilnya di D₄ terdiri dari e dan 1 refleksi diagonal yang melewatinya, jadi |G_{sudut}| = 2. 2) Untuk setiap dari ke-4 sisi persegi, penstabilnya di D₄ terdiri dari e dan 1 refleksi sumbu tengah sisi yang memotongnya tegak lurus, jadi |G_{sisi}| = 2. 3) Jumlahkan atas ke-8 elemen X: 4(2) + 4(2) = 8 + 8 = 16. Hasil akhir: ∑_{x ∈ X} |G_x| = 16, = ∑_{g ∈ D₄} |X^g| = 16 dari subbab B. Verifikasi: Setiap sudut punya orbit 4 dan stabilizer 2 (4 × 2 = 8 = |D₄|), dan setiap sisi punya orbit 4 dan stabilizer 2. Latihan: Hitung ∑_{x ∈ X} |G_x| untuk aksi ℤ₄ pada {0, 1, 2, 3} × {0, 1} dengan k·(a, b) = ((a + k) mod 4, b).</p>
<h4>Batas Cakupan</h4>
<p>Membahas sisi kedua hitung ganda (penjumlahan atas x ∈ X); penyederhanaan penjumlahan atas tiap orbit dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi subbab B dan menyiapkan langkah krusial pengelompokan per orbit di subbab D. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>D. Kontribusi satu orbit</h3></summary>
<p><strong>Catatan:</strong> Pada penjumlahan ∑_{x ∈ X} |G_x|, setiap orbit O = G·x₀ menyumbang total konstanta yang selalu = |G|, tidak peduli seberapa besar atau kecil orbit tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan ∑_{x ∈ O} |G_x| = |G| ∀orbit O dan menjelaskan mengapa orbit besar maupun kecil berbobot sama.</p>
<h4>Poin bahasan</h4>
<p>Inilah keajaiban Teorema Orbit–Stabilizer: dalam satu orbit O, setiap titik x ∈ O memiliki stabilizer berorde sama |G_x| = |G| / |O|. Karena ada |O| titik di O, jumlahnya adalah ∑_{x ∈ O} |G_x| = |O| · (|G| / |O|) = |G|! Jadi, ∑_{x ∈ X} |G_x| = (jumlah orbit) · |G|.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap orbit O ⊆ X, berlaku ∑_{x ∈ O} |G_x| = |O| · |G_{x₀}| = |G|. Akibatnya, ∑_{x ∈ X} |G_x| = |X/G| · |G|, dengan |X/G| adalah jumlah orbit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti tiga baris: Partisi X = ⊔_{i=1}^m O_i. Maka ∑_{x ∈ X} |G_x| = ∑_{i=1}^m (∑_{x ∈ O_i} |G_x|) = ∑_{i=1}^m (|O_i| · |G| / |O_i|) = ∑_{i=1}^m |G| = m · |G|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi S₃ (berorde 6) pada X = {1, 2, 3, 4, 5} dengan S₃ hanya memindahkan {1, 2, 3} dan membiarkan 4 dan 5 diam (ada 3 orbit: O₁ = {1, 2, 3}, O₂ = {4}, O₃ = {5}). Hitung kontribusi tiap orbit pada ∑_{x ∈ X} |G_x|. 1) Pada O₁ = {1, 2, 3}, tiap titik punya |G_x| = 2, sehingga kontribusi O₁ = 2 + 2 + 2 = 6 = |S₃|. 2) Pada O₂ = {4}, |G₄| = 6, sehingga kontribusi O₂ = 6 = |S₃|. 3) Pada O₃ = {5}, |G₅| = 6, sehingga kontribusi O₃ = 6 = |S₃|. Hasil akhir: Total ∑_{x ∈ X} |G_x| = 6 + 6 + 6 = 3 × 6 = 18, dan setiap orbit menyumbang tepat |S₃| = 6. Verifikasi: Cek lewat ∑_{g ∈ S₃} |X^g|: id menetapkan 5 titik, dua siklus-3 menetapkan 2 titik (4 dan 5), dan tiga transposisi menetapkan 3 titik (1 titik di {1,2,3} + 4 dan 5); total = 5 + 2(2) + 3(3) = 5 + 4 + 9 = 18. Latihan: Verifikasi kontribusi tiap orbit pada aksi ℤ₆ di {0, 1, 2, 3, 4, 5} dengan k·x = (x + 2k) mod 6.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan invarian bobot |G| per orbit; penyusunan rumus final Burnside dan aplikasinya dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan Teorema Orbit–Stabilizer (Bab 5D) untuk menjembatani subbab C langsung ke Rumus Burnside di E. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>E. Rumus Burnside</h3></summary>
<p><strong>Catatan:</strong> Rumus Burnside menyatakan jumlah orbit |X/G| adalah rata-rata aritmetika jumlah titik tetap atas seluruh unsur G: |X/G| = (1/|G|) ∑_{g ∈ G} |X^g|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Rumus Burnside dari subbab A–D dan menerapkannya untuk mencacah konfigurasi simetris tanpa mendaftarkan semua orbit satu per satu.</p>
<h4>Poin bahasan</h4>
<p>Menyamakan hasil subbab B (∑_{g ∈ G} |X^g|) dan subbab D (|X/G| · |G|) lalu membagi kedua ruas dengan |G| langsung memberi Rumus Burnside (juga dikenal sebagai Lemma Cauchy–Frobenius). Rumus ini mengubah masalah sulit "menghitung kelas ekuivalensi" menjadi masalah mekanis "menghitung titik tetap tiap simetri".</p>
<h4>Definisi &amp; notasi</h4>
<p>Rumus Burnside: Jika grup berhingga G beraksi pada himpunan hingga X, maka jumlah orbit adalah |X/G| = (1 / |G|) ∑_{g ∈ G} |X^g|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi grup simetri G dan ukuran |G|, serta himpunan objek tak tereduksi X. 2) Untuk setiap unsur (atau kelas konjugasi) g ∈ G, hitung |X^g|. 3) Jumlahkan seluruh |X^g| dan bagi dengan |G| (hasil harus selalu bilangan bulat; jika bukan bulat, pasti ada kesalahan hitung pada |X^g|!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah gelang berbeda (di bawah rotasi dan pembalikan, yaitu grup D₅ berorde 10) yang dibuat dari 5 manik dengan 2 warna (hitam dan putih). 1) Himpunan X berisi seluruh 2⁵ = 32 pewarnaan berindeks. Grup D₅ memiliki 10 unsur: 1 identitas e, 4 rotasi tak trivial (r, r², r³, r⁴ berorde 5), dan 5 refleksi (tiap melalui 1 manik dan menukar 2 pasang manik). 2) Hitung |X^g| tiap tipe: untuk e, |X^e| = 32; untuk keempat rotasi r^k (k = 1..4), kelima manik berada dalam 1 siklus panjang 5 sehingga harus berwarna sama, memberi |X^{r^k}| = 2¹ = 2; untuk kelima refleksi s_i, terdapat 1 manik tetap dan 2 pasang manik yang ditukar (3 siklus), memberi |X^{s_i}| = 2³ = 8. 3) Terapkan Rumus Burnside: |X/D₅| = (1/10) [32 + 4(2) + 5(8)] = (32 + 8 + 40) / 10 = 80 / 10 = 8. Hasil akhir: Tepat terdapat 8 gelang berbeda dengan 5 manik dan 2 warna di bawah D₅. Verifikasi: Daftarkan ke-8 pola berdasarkan jumlah manik hitam (0..5): 0 hitam (1), 1 hitam (1), 2 hitam: berdekatan atau terpisah 1 putih (2), 3 hitam: simetris dengan 2 putih (2), 4 hitam (1), 5 hitam (1); total = 1 + 1 + 2 + 2 + 1 + 1 = 8! Latihan: Hitung jumlah kalung berbeda dengan 4 manik dan 3 warna di bawah grup rotasi ℤ₄ (tanpa pembalikan) serta di bawah D₄ (dengan pembalikan).</p>
<h4>Batas Cakupan</h4>
<p>Menutup pembuktian dan aplikasi dasar Rumus Burnside; generalisasi sistematis ke aksi pada fungsi dan pewarnaan dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Puncak Bab 13 dan mesin utama pencacahan kombinatorika simetri di Bab 14–18. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Aksi pada fungsi dan subset</h2></summary>
<p><strong>Catatan:</strong> Masalah pewarnaan, pelabelan, dan pemilihan subhimpunan dimodelkan dengan mengangkat aksi grup G pada domain A menjadi aksi pada himpunan fungsi C^A dan subset.</p>

<details>
<summary><h3>A. Aksi fungsi sebagai pullback</h3></summary>
<p><strong>Catatan:</strong> Jika G beraksi di kiri pada domain A dan C adalah himpunan warna, maka aksi kiri G pada himpunan fungsi C^A wajib menggunakan invers: (g·f)(a) = f(g⁻¹·a).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan (g·f)(a) = f(g⁻¹·a) adalah aksi kiri yang sah pada C^A dan menjelaskan mengapa f(g·a) gagal pada grup non-abelian.</p>
<h4>Poin bahasan</h4>
<p>Agar pewarnaan baru g·f membawa warna lama titik a ke posisi baru g·a, warna di posisi baru y = g·a harus berasal dari warna lama di g⁻¹·y, yaitu (g·f)(y) = f(g⁻¹·y). Secara aljabar, invers g⁻¹ membalik urutan faktor saat dievaluasi: ((gh)·f)(a) = f((gh)⁻¹·a) = f(h⁻¹·(g⁻¹·a)) = (g·(h·f))(a).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G-himpunan A dan himpunan warna C, aksi pullback pada C^A = {f : A → C} didefinisikan oleh (g·f)(a) = f(g⁻¹·a) ∀g ∈ G dan a ∈ A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi titik asal g⁻¹·a. 2) Ambil nilai warna f(g⁻¹·a) untuk menentukan warna titik a setelah transformasi g. 3) Verifikasi pada dua unsur tak komutatif bahwa (gh)·f = g·(h·f).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Misalkan G = S₃ beraksi natural pada A = {1, 2, 3} dan C = {M, B, H} (Merah, Biru, Hijau). Ambil fungsi pewarnaan f dengan f(1)=M, f(2)=B, f(3)=H, serta g = (1 2) dan h = (1 2 3). Hitung ((gh)·f) dan bandingkan dengan g·(h·f). 1) Hitung gh = (1 2)(1 2 3) = (2 3), sehingga (gh)⁻¹ = (2 3). Maka ((gh)·f)(1) = f(1) = M, ((gh)·f)(2) = f(3) = H, ((gh)·f)(3) = f(2) = B. 2) Hitung dahulu h·f (dengan h⁻¹ = (1 3 2)): (h·f)(1) = f(3) = H, (h·f)(2) = f(1) = M, (h·f)(3) = f(2) = B. 3) Terapkan g = (1 2) (g⁻¹ = (1 2)) pada h·f: (g·(h·f))(1) = (h·f)(2) = M; (g·(h·f))(2) = (h·f)(1) = H; (g·(h·f))(3) = (h·f)(3) = B. Hasil akhir: ((gh)·f) = (M, H, B) = g·(h·f). Verifikasi: Jika keliru memakai f(g·a), untuk h = (1 2 3) dan g = (1 2), evaluasi di a = 1 memberi f((gh)·1) = f(1) = M, sedangkan (h·f)(g·1) = (h·f)(2) = f(h·2) = f(3) = H ≠ M! Latihan: Buktikan bahwa jika G abelian, maka f(g·a) kebetulan memenuhi aksioma aksi kiri tetapi membalik arah rotasi fisik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi aksi pullback pada fungsi C^A; syarat agar fungsi f ditetapkan oleh g dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aksioma aksi kiri (Bab 1) dengan pemodelan pewarnaan simetri dan langsung dipakai di B–C. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>B. Fungsi fixed oleh permutasi</h3></summary>
<p><strong>Catatan:</strong> Suatu fungsi pewarnaan f ∈ C^A tetap di bawah g (g·f = f) iff f = konstan pada setiap orbit subgrup ⟨g⟩ di A (setiap siklus permutasi g pada A).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan karakterisasi g·f = f ⇔ (f konstan pada setiap siklus g) dan menghitung |(C^A)^g| langsung dari jumlah siklus g.</p>
<h4>Poin bahasan</h4>
<p>Persamaan (g·f)(a) = f(a) ∀a ∈ A setara dengan f(g⁻¹·a) = f(a), yang berarti f(a) = f(g·a) = f(g²·a) = ... ∀titik dalam satu siklus yang dibentuk g pada A. Karena warna pada siklus berbeda dapat dipilih secara bebas dan independen dari C, jumlah fungsi tetap langsung berbentuk |C|^{c(g)}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk g ∈ G yang beraksi pada A berhingga, misalkan c(g) menyatakan jumlah orbit dari ⟨g⟩ pada A (yakni jumlah siklus lepas termasuk siklus panjang-1 dalam permutasi g pada A). Maka g·f = f ⇔ f konstan pada setiap siklus g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tuliskan aksi g pada domain A sebagai produk siklus lepas lengkap (sertakan semua titik tetap sebagai siklus berpanjang 1!). 2) Hitung total siklus c(g). 3) Setiap fungsi tetap bebas memilih 1 warna dari C untuk tiap siklus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau kubus yang ke-6 sisinya diwarnai dengan C = {Putih, Hitam, Emas} (|C| = 3). Hitung jumlah pewarnaan yang tetap di bawah rotasi g = rotasi 120° terhadap diagonal ruang yang menghubungkan dua sudut berseberangan. 1) Amati aksi rotasi 120° pada 6 sisi kubus: tiga sisi yang bertemu di satu sudut ujung diagonal berputar dalam satu siklus-3, dan tiga sisi yang bertemu di sudut ujung berlawanan berputar dalam satu siklus-3 kedua. 2) Total siklus pada A = {6 sisi} adalah c(g) = 2 (tidak ada sisi yang diam!). 3) Agar g·f = f, ketiga sisi di siklus pertama harus sama warna (3 pilihan) dan ketiga sisi di siklus kedua harus sama warna (3 pilihan). Hasil akhir: Jumlah pewarnaan sisi kubus yang ditetapkan oleh rotasi 120° adalah 3² = 9. Verifikasi: Jika rotasi g' adalah rotasi 180° terhadap sumbu yang menembus pusat dua sisi berseberangan, ke-2 sisi tersebut diam (2 siklus-1) dan ke-4 sisi lainnya berpasangan (2 siklus-2), sehingga c(g') = 2 + 2 = 4 dan |(C^A)^{g'}| = 3⁴ = 81. Latihan: Hitung c(g) dan jumlah pewarnaan tetap untuk aksi refleksi sudut persegi pada 4 sisi dan 4 sudutnya dengan k warna.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penentuan |(C^A)^g| untuk satu unsur g; integrasi ke rumus hitung penuh warna bebas dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menurunkan rumus kunci |C|^{c(g)} yang langsung digabungkan dengan Rumus Burnside di C. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>C. Rumus warna bebas</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan Rumus Burnside dengan karakterisasi siklus subbab B memberi rumus pencacahan warna bebas: |C^A / G| = (1/|G|) ∑_{g ∈ G} |C|^{c(g)}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan rumus (1/|G|) ∑_{g ∈ G} k^{c(g)} untuk menghitung jumlah pewarnaan objek 2D dan 3D (seperti persegi, kubus, tetrahedron) dengan k warna.</p>
<h4>Poin bahasan</h4>
<p>Rumus ini (kasus khusus Teorema Enumerasi Pólya sebelum pembobotan warna) memungkinkan kita menghitung pewarnaan hingga simetri tanpa memandang seberapa besar k, cukup dengan mengetahui daftar tipe siklus seluruh unsur G pada domain A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pewarnaan himpunan berhingga A dengan k = |C| warna di bawah grup simetri G, jumlah pewarnaan tak ekuivalen adalah N(k) = (1 / |G|) ∑_{g ∈ G} k^{c(g)}, dengan c(g) adalah jumlah siklus lepas g pada A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftarkan seluruh kelas konjugasi/geometris unsur G beserta jumlah unsurnya. 2) Untuk tiap kelas, tentukan c(g) pada himpunan elemen A yang diwarnai (hati-hati: sertakan siklus panjang 1!). 3) Hitung polinomial (1/|G|) ∑ n_i k^{c_i} dan evaluasi pada nilai k yang diminta.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah cara berbeda mewarnai 4 sisi persegi dengan k = 3 warna di bawah grup rotasi ℤ₄ (tanpa pembalikan) dan di bawah grup dihedral penuh D₄. 1) Untuk ℤ₄ (orde 4) pada 4 sisi: identitas e memberi c(e) = 4; rotasi 90° dan 270° (2 unsur) memberi 1 siklus-4 ⇒ c = 1; rotasi 180° (1 unsur) menukar 2 pasang sisi berhadapan ⇒ c = 2. Jadi N_{ℤ₄}(3) = (1/4)(3⁴ + 2·3¹ + 3²) = (81 + 6 + 9)/4 = 96/4 = 24. 2) Untuk D₄ (orde 8), tambahkan 4 refleksi: 2 refleksi sumbu tengah sisi menetapkan 2 sisi dan menukar 2 sisi lain (c = 2 + 1 = 3); 2 refleksi diagonal menukar 2 pasang sisi berdekatan tanpa titik tetap (c = 2). 3) Hitung N_{D₄}(3) = (1/8)[(81 + 6 + 9) + 2·3³ + 2·3²] = (96 + 54 + 18)/8 = 168/8 = 21. Hasil akhir: Terdapat 24 pewarnaan sisi persegi berbeda hingga rotasi dan 21 pewarnaan berbeda hingga rotasi dan refleksi. Verifikasi: Selisih 24 − 21 = 3 tepat berasal dari 3 pasang pola kiral (untuk 3 warna yang muncul dengan frekuensi 2, 1, 1 pada posisi bersebelahan tak simetris). Latihan: Hitung jumlah cara mewarnai 6 sisi kubus dengan k = 2 warna di bawah grup rotasi kubus R (berorde 24).</p>
<h4>Batas Cakupan</h4>
<p>Membahas pewarnaan bebas tanpa pembatasan bobot/jumlah tiap warna; aksi pada k-subset (bobot tetap) dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 13E dan 14B menjadi rumus kombinatorika paling sering dipakai, dan menyiapkan perbandingan dengan pewarnaan berbobot di subbab D dan Bab 15E. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>D. Aksi pada k-subset</h3></summary>
<p><strong>Catatan:</strong> Setiap aksi G pada A otomatis menginduksi aksi pada himpunan subhimpunan berukuran k, P_k(A), melalui g·S = {g·a | a ∈ S}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung orbit, stabilizer (setwise), dan titik tetap pada aksi G di P_k(A), serta menghubungkannya dengan pewarnaan berbobot tetap.</p>
<h4>Poin bahasan</h4>
<p>Memilih subhimpunan S ⊆ A berukuran k setara dengan memberi warna "1" pada k unsur di S dan warna "0" pada |A| − k unsur lainnya! Sebuah k-subset S ditetapkan oleh g (g·S = S) iff S adalah gabungan dari beberapa siklus lengkap permutasi g pada A yang jumlah panjangnya tepat k.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan P_k(A) = {S ⊆ A | |S| = k} (berukuran C(|A|, k)). Aksi induksi G pada P_k(A) adalah g·S = {g·a | a ∈ S}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung |P_k(A)^g|: 1) tulis panjang-panjang siklus permutasi g pada A sebagai partisi (l₁, l₂, ..., l_m); 2) hitung jumlah cara memilih subhimpunan siklus yang jumlah panjangnya = k (yaitu koefisien x^k pada ∏_{j=1}^m (1 + x^{l_j})).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah orbit dari aksi D₄ (berorde 8) pada himpunan P₂({1, 2, 3, 4}) (berukuran C(4, 2) = 6) dan cocokkan dengan Rumus Burnside. 1) Tipe panjang siklus D₄ pada 4 sudut {1, 2, 3, 4} adalah: e → (1,1,1,1); r, r³ → (4); r² → (2,2); 2 refleksi diagonal → (1,1,2); 2 refleksi tengah sisi → (2,2). 2) Hitung |P₂^g| (koefisien x² dalam ∏ (1 + x^{l_j})): untuk e: C(4, 2) = 6; untuk r, r³: siklus (4) tidak bisa menyusun 2 ⇒ 0; untuk r²: (1 + x²)² memberi koefisien x² = 2; untuk refleksi diagonal: (1 + x)²(1 + x²) memberi koefisien x² = 1 + 1 = 2; untuk refleksi tengah sisi: (1 + x²)² memberi koefisien x² = 2. 3) Hitung via Burnside: (1/8)[6 + 2(0) + 2 + 2(2) + 2(2)] = 16/8 = 2. Hasil akhir: Terdapat tepat 2 orbit pada 2-subset sudut persegi: sisi persegi (ukuran 4) dan diagonal persegi (ukuran 2). Verifikasi: 4 + 2 = 6 = C(4, 2), cocok sempurna dengan hasil Bab 12A! Latihan: Hitung jumlah orbit pada P₃({1, 2, 3, 4, 5, 6}) di bawah ℤ₆ (rotasi heksagon).</p>
<h4>Batas Cakupan</h4>
<p>Membahas himpunan bagian tak terurut P_k(A); aksi pada pasangan dan tupel berurut dibahas di E dan Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan pewarnaan berbobot tetap (subbab C) dengan aksi himpunan dan menyiapkan aksi diagonal pada tupel di subbab E. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>E. Aksi diagonal tuple</h3></summary>
<p><strong>Catatan:</strong> Aksi grup G pada X selalu terangkat menjadi aksi diagonal pada produk Kartesius X^k melalui g·(x₁, x₂, ..., x_k) = (g·x₁, g·x₂, ..., g·x_k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan aksi diagonal pada X^k, membuktikan stabilizer irisannya, dan menghitung titik tetapnya sebagai |X^g|^k.</p>
<h4>Poin bahasan</h4>
<p>Berbeda dengan k-subset (yang mengabaikan urutan), tupel berurut di X^k menjaga posisi tiap koordinat. Sebuah tupel (x₁, ..., x_k) ditetapkan oleh g iff g menetapkan setiap koordinatnya secara serempak, sehingga Stab_G(x₁, ..., x_k) = ⋂_{i=1}^k G_{x_i} dan |(X^k)^g| = |X^g|^k!</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi diagonal G pada X^k didefinisikan oleh g·(x₁, ..., x_k) = (g·x₁, ..., g·x_k). Berlaku G_{(x₁, ..., x_k)} = ⋂_{i=1}^k G_{x_i} dan |(X^k)^g| = |X^g|^k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung orbit pada X^k via Burnside: hitung |X^g| untuk tiap g ∈ G, pangkatkan dengan k, lalu rata-ratakan: |X^k / G| = (1/|G|) ∑_{g ∈ G} |X^g|^k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah orbit pada aksi diagonal S₃ (berorde 6) di X² = {1, 2, 3} × {1, 2, 3} (berukuran 9). 1) Hitung |X^g| untuk aksi natural S₃ di {1, 2, 3}: identitas e (1 unsur) menetapkan 3 titik; transposisi (3 unsur) menetapkan 1 titik; siklus-3 (2 unsur) menetapkan 0 titik. 2) Pangkatkan |X^g| dengan k = 2: untuk e memberi 3² = 9; untuk 3 transposisi memberi 1² = 1; untuk 2 siklus-3 memberi 0² = 0. 3) Terapkan Burnside: |X² / S₃| = (1/6)[9 + 3(1) + 2(0)] = 12/6 = 2. Hasil akhir: Tepat terdapat 2 orbit pada {1, 2, 3}²: diagonal {(1,1), (2,2), (3,3)} berukuran 3 dan off-diagonal (6 pasangan dengan i ≠ j) berukuran 6. Verifikasi: 3 + 6 = 9, dan aksi S₃ pada off-diagonal transitif karena ∀(i, j) dan (a, b) selalu ada permutasi yang mengirim i↦a, j↦b. Latihan: Hitung jumlah orbit aksi diagonal S₃ pada {1, 2, 3}³ (berukuran 27) dengan Rumus Burnside dan daftarkan struktur orbitnya (1+1+1 sama, 3 tipe dua-sama, 1 semua-beda).</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 14 dengan dasar aksi diagonal; studi mendalam tentang 2-transitivitas dan tupel 3 koordinat dilanjutkan di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan stabilizer irisan Bab 3D dengan Rumus Burnside Bab 13E serta mengantar langsung ke Bab 15 dan 16. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3.</p>

</details>

</details>
<details>
<summary><h2>Bab 15: Kata siklik dan stabilizer periode</h2></summary>
<p><strong>Catatan:</strong> Kata biner dan kalung melingkar dimodelkan lewat aksi grup siklik ℤ_n pada kata panjang n, tempat periode kata berkorespondensi dengan stabilizer-nya.</p>

<details>
<summary><h3>A. Aksi shift kata</h3></summary>
<p><strong>Catatan:</strong> Grup siklik ℤ_n beraksi di kiri pada himpunan kata A^n melalui pergeseran siklik indeks (shift).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan aksi shift siklik ℤ_n pada himpunan kata A^n dan memverifikasi kedua aksiomanya.</p>
<h4>Poin bahasan</h4>
<p>Jika kata w = (a₀, a₁, ..., a_{n−1}) dipandang sebagai fungsi dari ℤ_n ke alfabet A, aksi pullback (k·w)(i) = w((i − k) mod n) menggeser huruf posisi i − k ke posisi i. Kedua aksioma aksi kiri langsung terpenuhi karena penjumlahan modulo n asosiatif dan beridentitas 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk alfabet A dan panjang n ≥ 1, aksi shift kiri ℤ_n pada A^n didefinisikan oleh (k·w)_i = w_{(i − k) mod n} ∀k, i ∈ ℤ_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung 1·w: pindahkan huruf terakhir w_{n−1} ke posisi pertama dan geser w₀..w_{n−2} satu langkah ke kanan; ulangi k kali untuk k·w.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada ℤ₅ dan alfabet {0, 1}, ambil kata w = 10110 (indeks 0..4). Hitung 2·w dan (3 + 2)·w. 1) 1·(10110) = 01011, lalu 2·(10110) = 10101. 2) Hitung 3·(10101) = 10110 (shift 3 ke kanan: indeks 0..4 menjadi w₂, w₃, w₄, w₀, w₁ = 1,0,1,1,0). Hasil akhir: 3·(2·w) = 10110 = 0·w = ((3 + 2) mod 5)·w. Verifikasi: Rumus (2·w)₀ = w_{(0−2) mod 5} = w₃ = 1, (2·w)₁ = w₄ = 0, cocok dengan 10101. Latihan: Tentukan seluruh orbit dari kata w = 110100 di bawah shift ℤ₆.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aksi shift ℤ_n; identifikasi kata yang tetap di bawah shift r dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan aksi pullback Bab 14A ke domain siklik ℤ_n dan menyiapkan analisis periodisitas di B. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>B. Fixed oleh shift r</h3></summary>
<p><strong>Catatan:</strong> Suatu kata w ∈ A^n ditetapkan oleh shift r ∈ ℤ_n iff w berperiodik dengan periode d = fpb(r, n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan |(A^n)^r| = |A|^{fpb(r, n)} menggunakan jumlah siklus pergeseran modulo n.</p>
<h4>Poin bahasan</h4>
<p>Pergeseran oleh r pada ℤ_n membangkitkan subgrup ⟨r⟩ berorde n / fpb(r, n). Akibatnya ℤ_n terpartisi menjadi tepat c(r) = fpb(r, n) koset (siklus lepas), sehingga huruf pada indeks berjarak kelipatan fpb(r, n) wajib sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk r ∈ ℤ_n dan w ∈ A^n, r·w = w ⇔ w_i = w_{(i + d) mod n} ∀i, dengan d = fpb(r, n). Jumlah kata tetap adalah |(A^n)^r| = |A|^{fpb(r, n)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung d = fpb(r, n). 2) Pilih d huruf awal w₀..w_{d−1} secara bebas dari A (|A|^d cara), lalu ulangi blok sepanjang d itu sebanyak n/d kali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk panjang n = 6 dan alfabet biner |A| = 2, hitung |(A⁶)^r| untuk r = 2 dan r = 3. 1) Untuk r = 2, d = fpb(2, 6) = 2, sehingga kata tetap berpola u₁u₂u₁u₂u₁u₂, memberi 2² = 4 kata (000000, 010101, 101010, 111111). 2) Untuk r = 3, d = fpb(3, 6) = 3, sehingga kata tetap berpola u₁u₂u₃u₁u₂u₃, memberi 2³ = 8 kata. Hasil akhir: |(A⁶)²| = 4 dan |(A⁶)³| = 8. Verifikasi: Pergeseran 2 pada 101010 memberi 101010, sedangkan pergeseran 3 pada 100100 memberi 100100. Latihan: Tentukan jumlah kata biner panjang 12 yang tetap di bawah shift r = 8.</p>
<h4>Batas Cakupan</h4>
<p>Membahas titik tetap shift tunggal r; pencacahan seluruh orbit kata panjang 6 dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Mengkhususkan rumus siklus Bab 14B ke struktur subgrup siklik ℤ_n dan langsung dipakai di C. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>C. Burnside kata panjang enam</h3></summary>
<p><strong>Catatan:</strong> Dengan Rumus Burnside dan fpb(r, 6), jumlah kalung biner panjang 6 di bawah rotasi ℤ₆ adalah tepat 14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah orbit kata siklik panjang 6 dengan k warna melalui fungsi totien Euler φ(d) dan memverifikasinya secara manual.</p>
<h4>Poin bahasan</h4>
<p>Mengelompokkan r ∈ ℤ_n berdasarkan nilai d = fpb(r, n) (jumlah r dengan fpb(r, n) = d adalah φ(n/d)) mengubah Rumus Burnside menjadi bentuk ringkas (1/n) ∑_{d | n} φ(n/d) k^d.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah kata siklik panjang n atas k warna di bawah ℤ_n adalah N(n, k) = (1/n) ∑_{r=0}^{n−1} k^{fpb(r, n)} = (1/n) ∑_{d | n} φ(n/d) k^d.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n = 6: hitung fpb(r, 6) untuk r = 0..5 (6, 1, 2, 3, 2, 1), jumlahkan k^{fpb(r, 6)}, lalu bagi 6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah orbit kata biner (k = 2) panjang 6 di bawah ℤ₆. 1) Hitung |(A⁶)^r| untuk r = 0..5: r=0 ⇒ 2⁶=64; r=1,5 ⇒ 2¹=2; r=2,4 ⇒ 2²=4; r=3 ⇒ 2³=8. 2) Jumlahkan: 64 + 2 + 4 + 8 + 4 + 2 = 84. 3) Bagi 6: 84 / 6 = 14. Hasil akhir: Ada tepat 14 kata siklik biner panjang 6. Verifikasi: Pakai rumus totien: (1/6)[φ(1)2⁶ + φ(2)2³ + φ(3)2² + φ(6)2¹] = (1/6)[1·64 + 1·8 + 2·4 + 2·2] = 84/6 = 14. Latihan: Hitung jumlah kata siklik panjang 6 atas k = 3 warna di bawah ℤ₆.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pencacahan kelas rotasi; identifikasi periode minimal setiap wakil orbit dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan subbab B dan Bab 13E dan menyiapkan analisis periode minimal di subbab D. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>D. Periode minimal kata</h3></summary>
<p><strong>Catatan:</strong> Stabilizer kata w di ℤ_n adalah subgrup ⟨p⟩ ≤ ℤ_n di mana p adalah periode minimal w, sehingga ukuran orbitnya tepat p = n / |Stab(w)|.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan periode minimal p kata w, menghubungkannya dengan stabilizer ⟨p⟩, dan menghitung jumlah kata primitif (p = n).</p>
<h4>Poin bahasan</h4>
<p>Setiap subgrup ℤ_n berbentuk ⟨p⟩ untuk pembagi p | n (dengan orde n/p). Jika Stab_{ℤ_n}(w) = ⟨p⟩, maka w berulang setiap p langkah dan memiliki tepat p bentuk berbeda saat digeser.</p>
<h4>Definisi &amp; notasi</h4>
<p>Periode minimal kata w ∈ A^n adalah pembangkit positif terkecil p | n sehingga Stab_{ℤ_n}(w) = ⟨p⟩ (dengan p = n jika stabilizer trivial). Kata dengan p = n dinamai kata primitif (aperiodik).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftarkan pembagi positif d | n dari terkecil. 2) Uji apakah d·w = w; pembagi pertama yang lolos adalah p. 3) Hitung ukuran orbit |ℤ_n·w| = p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan periode minimal, stabilizer, dan ukuran orbit kata w₁ = 101010 dan w₂ = 110100 di bawah ℤ₆, serta jumlah seluruh kata biner primitif panjang 6. 1) Untuk w₁ = 101010: 1·w₁ = 010101 ≠ w₁, namun 2·w₁ = 101010 = w₁, sehingga p = 2, Stab = ⟨2⟩ = {0, 2, 4}, dan |Orbit| = 2. 2) Untuk w₂ = 110100: pembagi 1, 2, 3 semuanya gagal (2·w₂ = 001101 ≠ w₂; 3·w₂ = 100110 ≠ w₂), sehingga p = 6, Stab = {0}, dan |Orbit| = 6. 3) Jumlah kata biner berperiode membagi 6 adalah 2⁶ = 64; yang berperiode membagi 2 atau 3 adalah 2² + 2³ − 2¹ = 4 + 8 − 2 = 10 (dikurangi 2¹ karena periode 1 terhitung dua kali). Jadi ada 64 − 10 = 54 kata primitif, membentuk 54/6 = 9 orbit berukuran 6! Hasil akhir: w₁ berperiode 2 (orbit 2), w₂ primitif berperiode 6 (orbit 6), dan dari 14 orbit di subbab C, 9 berukuran 6, 2 berukuran 3 (001001 dan 011011), 1 berukuran 2 (101010), serta 2 berukuran 1 (000000 dan 111111). Verifikasi: 9(6) + 2(3) + 1(2) + 2(1) = 54 + 6 + 2 + 2 = 64 = 2⁶. Latihan: Tentukan jumlah orbit kata biner panjang 4 berdasarkan periode minimalnya (1, 2, 4).</p>
<h4>Batas Cakupan</h4>
<p>Membahas periode minimal dan dekomposisi orbit menurut pembagi n; pembatasan jumlah huruf tiap warna (bobot tetap) dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Teorema Orbit–Stabilizer (Bab 5D) pada aksi shift ℤ_n dan mengklarifikasi komposisi 14 orbit dari subbab C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §2.3 dan §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>E. Kata dengan bobot tetap</h3></summary>
<p><strong>Catatan:</strong> Himpunan kata biner panjang n berbobot w (tepat memuat w angka 1) berinvarian di bawah shift maupun permutasi indeks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah orbit kata biner berbobot tetap w di bawah ℤ_n memakai koefisien binomial siklus dan Rumus Burnside.</p>
<h4>Poin bahasan</h4>
<p>Karena pergeseran siklik tidak mengubah jumlah angka 1, himpunan W_{n, w} berukuran C(n, w) membentuk G-himpunan tersendiri. Suatu kata berbobot w tetap di bawah shift r (dengan d = fpb(r, n) siklus tiap berpanjang L = n/d) iff L membagi w, dan setiap siklus terisi seragam sehingga tepat ada C(d, w/L) kata tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk W_{n, w} = {kata biner panjang n dengan tepat w buah '1'}, jumlah kata tetap di bawah r ∈ ℤ_n adalah |(W_{n, w})^r| = C(d, w/L) jika L | w (di mana d = fpb(r, n), L = n/d), dan 0 jika L ∤ w.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk setiap r ∈ ℤ_n, hitung d = fpb(r, n) dan L = n/d. 2) Jika L | w, hitung C(d, w/L); jika tidak, kontribusi = 0. 3) Rata-ratakan atas r = 0..n−1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah kalung rotasi (ℤ₆) panjang 6 yang memuat tepat w = 3 angka 1 (dan 3 angka 0). 1) |W_{6, 3}| = C(6, 3) = 20. 2) Uji r = 0..5: r=0 (d=6, L=1 | 3) ⇒ C(6, 3) = 20; r=1,5 (d=1, L=6 ∤ 3) ⇒ 0; r=2,4 (d=2, L=3 | 3) ⇒ C(2, 1) = 2; r=3 (d=3, L=2 ∤ 3) ⇒ 0. 3) Rata-rata Burnside: (1/6)(20 + 0 + 2 + 0 + 2 + 0) = 24/6 = 4. Hasil akhir: Ada tepat 4 orbit kata biner panjang 6 berbobot 3 di bawah ℤ₆. Verifikasi: Keempat orbit tersebut adalah 111000 (orbit 6), 110100 (orbit 6), 101100 (orbit 6), dan 101010 (orbit 2); jumlah kata = 6 + 6 + 6 + 2 = 20 = C(6, 3). Latihan: Hitung jumlah orbit kata biner panjang 6 berbobot w = 2 di bawah ℤ₆.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 15 dengan kata siklik berbobot tetap; perluasan ke aksi pasangan/tupel berindeks dan 2-transitivitas dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aksi pada k-subset (Bab 14D) dengan kata siklik (subbab A–D) dan menjadi dasar studi bobot tiga dengan reversal di Bab 17E. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Orbit tuple dan pola kesamaan label</h2></summary>
<p><strong>Catatan:</strong> Aksi diagonal grup G pada produk Kartesius X^2 dan X^3 memisahkan pola kesamaan koordinat serta mengkarakterisasi aksi dua-transitif.</p>

<details>
<summary><h3>A. Diagonal dan off-diagonal</h3></summary>
<p><strong>Catatan:</strong> Pada aksi diagonal G di X², diagonal Δ = {(x, x)} dan komplemennya X² \ Δ selalu G-invarian dan tak pernah bercampur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Δ dan X² \ Δ adalah sub-himpunan G-invarian pada aksi diagonal serta menghitung batas bawah jumlah orbit di X².</p>
<h4>Poin bahasan</h4>
<p>Karena setiap unsur g ∈ G bertindak sebagai bijeksi pada X, berlaku x = y ⇔ g·x = g·y. Jadi pasangan identik (x, x) hanya dapat berpindah ke (g·x, g·x) ∈ Δ, sedangkan pasangan berbeda (x, y) (x ≠ y) selalu berpindah ke pasangan berbeda di X² \ Δ. Akibatnya, jika |X| ≥ 2, aksi G pada X² minimal memiliki 2 orbit!</p>
<h4>Definisi &amp; notasi</h4>
<p>Diagonal X² adalah Δ = {(x, x) | x ∈ X}, dan bagian off-diagonal adalah X² \ Δ = {(x, y) | x ≠ y}. Keduanya G-invarian di bawah g·(x, y) = (g·x, g·y).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung orbit pada Δ (yang isomorfik dengan orbit G pada X sendiri). 2) Hitung orbit pada X² \ Δ, atau gunakan Burnside |(X²)/G| = (1/|G|) ∑ |X^g|² lalu kurangi jumlah orbit X.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Analisis orbit aksi diagonal D₄ (berorde 8) pada X² dengan X = {1, 2, 3, 4} (4 sudut persegi). 1) Pada Δ = {(i, i)}, aksi D₄ transitif karena D₄ transitif pada 4 sudut, memberi 1 orbit berukuran 4. 2) Pada X² \ Δ (berukuran 12): pasangan berjarak sisi persegi seperti (1, 2) tetap berjarak sisi persegi di bawah D₄ (orbit berukuran 8, karena 4 sisi × 2 arah), sedangkan pasangan diagonal seperti (1, 3) tetap berjarak diagonal (orbit berukuran 4: (1,3), (3,1), (2,4), (4,2)). Hasil akhir: D₄ membagi X² menjadi 3 orbit: Δ (ukuran 4), pasangan sisi berurut (ukuran 8), dan pasangan diagonal berurut (ukuran 4). Verifikasi: 4 + 8 + 4 = 16 = 4², dan via Burnside: (1/8)[4² + 2(0)² + 0² + 2(2)² + 2(0)²] = (16 + 8)/8 = 3 orbit. Latihan: Tentukan partisi orbit Δ dan X² \ Δ untuk aksi diagonal ℤ₄ pada {0, 1, 2, 3}².</p>
<h4>Batas Cakupan</h4>
<p>Membahas dekomposisi Δ dan X² \ Δ; kasus khusus saat X² \ Δ menjadi tepat 1 orbit dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Memperdalam aksi diagonal Bab 14E dan langsung mendefinisikan aksi dua-transitif di B. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3.</p>

</details>

<details>
<summary><h3>B. Dua-transitif</h3></summary>
<p><strong>Catatan:</strong> Aksi G pada X (|X| ≥ 2) dinamai dua-transitif (2-transitif) jika ia transitif pada pasangan berbeda X² \ Δ, yang setara dengan memiliki tepat 2 orbit pada X².</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan ekuivalensi antara 2-transitivitas, jumlah orbit = 2 pada X², dan kriteria Burnside (1/|G|) ∑ |X^g|² = 2.</p>
<h4>Poin bahasan</h4>
<p>Jika G transitif pada X² \ Δ, maka G otomatis transitif pada X (sehingga Δ menjadi 1 orbit) dan X² \ Δ menjadi 1 orbit kedua. Dengan Rumus Burnside pada X², aksi G ber2-transitif iff rata-rata kuadrat titik tetapnya = 2!</p>
<h4>Definisi &amp; notasi</h4>
<p>G beraksi 2-transitif pada X (|X| ≥ 2) jika ∀x₁ ≠ x₂ dan y₁ ≠ y₂ di X terdapat g ∈ G dengan g·x₁ = y₁ dan g·x₂ = y₂. Ekuivalen: |(X²)/G| = 2 ⇔ (1/|G|) ∑_{g ∈ G} |X^g|² = 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji 2-transitivitas: (1) pastikan |X| ≥ 2 dan |G| kelipatan |X|(|X| − 1); (2) hitung (1/|G|) ∑ |X^g|² atau tunjukkan langsung transitivitas G_x pada X \ {x}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uji 2-transitivitas aksi natural A₄ (berorde 12) dan D₄ (berorde 8) pada X = {1, 2, 3, 4}. 1) Untuk A₄: identitas (1 unsur) memberi 4²=16; tiga unsur tipe (2,2) memberi 0²=0; delapan siklus-3 memberi 1²=1. Rata-rata: (1/12)[16 + 0 + 8(1)] = 24/12 = 2. Jadi A₄ ber2-transitif! 2) Untuk D₄: dari subbab A, rata-rata kuadrat titik tetapnya adalah 3 ≠ 2 (dan |D₄| = 8 tidak membagi 4 × 3 = 12). Hasil akhir: A₄ beraksi 2-transitif pada 4 titik, sedangkan D₄ tidak 2-transitif. Verifikasi: Pada A₄, |X² \ Δ| = 4 × 3 = 12 = |A₄|, sehingga aksi A₄ pada pasangan berbeda bahkan berreguler! Latihan: Buktikan memakai rumus rata-rata kuadrat bahwa S_n (n ≥ 2) dan A_n (n ≥ 4) selalu 2-transitif pada {1, ..., n}.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi dan uji Burnside 2-transitivitas; kasus reguler pada pasangan dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan subbab A dengan Rumus Burnside (Bab 13E) dan menyiapkan kajian reguler serta stabilizer pasangan di subbab C–D. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3.</p>

</details>

<details>
<summary><h3>C. Aksi reguler pada pasangan</h3></summary>
<p><strong>Catatan:</strong> Jika aksi G pada pasangan berbeda X² \ Δ berreguler (transitif tajam), maka |G| = |X|(|X| − 1) dan penstabil setiap dua titik berbeda trivial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali aksi 2-transitif tajam (reguler pada X² \ Δ), seperti grup afin AGL₁(𝔽_p) dan A₄, serta menghitung |G| = n(n − 1).</p>
<h4>Poin bahasan</h4>
<p>Pada aksi reguler di X² \ Δ, bukan hanya setiap pasangan (x₁, x₂) dapat dikirim ke (y₁, y₂), melainkan ada tepat satu unsur g ∈ G yang melakukannya. Contoh klasiknya adalah grup transformasi afin x ↦ ax + b (a ≠ 0) pada medan berhingga 𝔽_p yang berorde p(p − 1).</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi G pada X (|X| = n ≥ 2) dinamai 2-transitif tajam jika G beraksi reguler pada X² \ Δ, yang memaksa |G| = n(n − 1) dan G_x ∩ G_y = {e} ∀x ≠ y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Verifikasi |G| = n(n − 1). 2) Buktikan transitivitas pada X² \ Δ (cukup tunjukkan ∀pasangan x ≠ y terdapat g ∈ G yang memetakan (x₀, y₀) ↦ (x, y), atau buktikan G_{x₀} ∩ G_{y₀} = {e}).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tunjukkan bahwa grup afin G = {f_{a,b}(x) = (ax + b) mod 5 | a ∈ {1, 2, 3, 4}, b ∈ {0..4}} berorde 20 beraksi reguler pada pasangan berbeda dari ℤ₅. 1) Hitung |G| = 4 × 5 = 20 = 5 × 4 = |ℤ₅ × ℤ₅ \ Δ|. 2) Uji apakah sebarang pasangan (0, 1) dapat dikirim ke (y₁, y₂) dengan y₁ ≠ y₂ secara tunggal: syarat f_{a,b}(0) = y₁ memberi b = y₁, dan syarat f_{a,b}(1) = y₂ memberi a + y₁ ≡ y₂ (mod 5) ⇒ a = (y₂ − y₁) mod 5 ≠ 0. Hasil akhir: Karena (a, b) ditentukan secara tunggal untuk tiap y₁ ≠ y₂, aksi G pada pasangan berbeda di ℤ₅ berreguler (2-transitif tajam). Verifikasi: Untuk (y₁, y₂) = (3, 1), b = 3 dan a = (1 − 3) mod 5 = 3; cek f_{3,3}(0) = 3 dan f_{3,3}(1) = 6 mod 5 = 1. Latihan: Tunjukkan bahwa untuk S₃ pada {1, 2, 3}, aksinya pada pasangan berbeda juga reguler dengan |S₃| = 3 × 2 = 6.</p>
<h4>Batas Cakupan</h4>
<p>Membahas reguler pada X² \ Δ; hubungan antara 2-transitivitas dan penstabil titik tunggal dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan aksi reguler Bab 6B dengan subbab B dan menyiapkan karakterisasi penstabil di D. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>D. Stabilizer pasangan dan dua-transitivitas</h3></summary>
<p><strong>Catatan:</strong> Aksi transitif G pada X ber2-transitif iff stabilizer satu titik G_{x₀} beraksi secara transitif pada himpunan sisa X \ {x₀}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan karakterisasi rekursif G 2-transitif pada X ⇔ (G transitif pada X dan G_{x₀} transitif pada X \ {x₀}) dan menggunakannya secara praktis.</p>
<h4>Poin bahasan</h4>
<p>Mengirim (x₁, x₂) ke (y₁, y₂) dapat dipecah menjadi dua langkah: pertama, kirim x₁ ke x₀ dan y₁ ke x₀; kedua, di stabilizer G_{x₀} yang menjaga x₀ diam, kirim titik kedua ke tujuan yang diinginkan. Kriteria ini sangat menyederhanakan pembuktian 2-transitivitas pada grup besar seperti S_n atau GL_n.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk G-himpunan X (|X| ≥ 2): G 2-transitif pada X ⇔ G transitif pada X dan untuk (atau semua) x₀ ∈ X, G_{x₀} transitif pada X \ {x₀}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan G transitif pada X. 2) Pilih titik pangkal x₀ dan tentukan G_{x₀}. 3) Uji apakah G_{x₀} menggerakkan salah satu titik y₀ ≠ x₀ ke seluruh X \ {x₀}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Gunakan kriteria ini untuk membuktikan A₅ (berorde 60) ber2-transitif pada X = {1, 2, 3, 4, 5}, sedangkan V₄ pada {1, 2, 3, 4} tidak. 1) A₅ jelas transitif pada {1..5} (siklus-5 (1 2 3 4 5) ∈ A₅). 2) Stabilizer titik 5 di A₅ adalah (A₅)₅ = A₄ (berorde 12), yang beraksi pada X \ {5} = {1, 2, 3, 4}. Karena A₄ transitif pada {1, 2, 3, 4} (Bab 4D), A₅ wajib 2-transitif! 3) Pada V₄ di {1..4}, meskipun V₄ transitif, (V₄)₁ = {()} tidak transitif pada {2, 3, 4}. Hasil akhir: A₅ 2-transitif (orbit X² ada 2: Δ berukuran 5 dan X² \ Δ berukuran 20), sedangkan V₄ tidak 2-transitif. Verifikasi: Pada A₅, |G_{(1, 5)}| = |A₃| = 3 dan 60/3 = 20 = |X² \ Δ|. Latihan: Tunjukkan bahwa jika G 2-transitif pada himpunan hingga X berukuran n, maka |G| habis dibagi n(n − 1).</p>
<h4>Batas Cakupan</h4>
<p>Membahas karakterisasi stabilizer untuk pasangan; perluasan ke tupel tiga koordinat dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Memperdalam subbab B–C melalui penstabil Bab 3 dan membuka jalan menuju analisis tupel 3 koordinat di E. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>E. Tuple dengan tiga koordinat</h3></summary>
<p><strong>Catatan:</strong> Pada X³, ruang tupel terpartisi menjadi lima pola kesamaan koordinat (seluruhnya sama, tiga pola dua-sama, dan seluruhnya berbeda) yang invarian di bawah diagonal G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengklasifikasikan orbit aksi diagonal pada X³ berdasarkan 5 pola kesamaan (partisi 3, yakni bilangan Bell B₃ = 5) dan menghitung jumlah orbitnya via Burnside.</p>
<h4>Poin bahasan</h4>
<p>Untuk |X| ≥ 3, kesamaan koordinat (x₁, x₂, x₃) membagi X³ menjadi 5 blok G-invarian: x₁=x₂=x₃; x₁=x₂≠x₃; x₁=x₃≠x₂; x₂=x₃≠x₁; dan x₁, x₂, x₃ saling berbeda. Jadi, aksi pada X³ memiliki sedikitnya 5 orbit, dan tepat 5 iff G ber3-transitif!</p>
<h4>Definisi &amp; notasi</h4>
<p>G beraksi 3-transitif pada X (|X| ≥ 3) jika G transitif pada tupel 3 koordinat berbeda, yang setara dengan |(X³)/G| = 5 (dihitung via (1/|G|) ∑ |X^g|³ = 5).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung |(X³)/G| = (1/|G|) ∑_{g ∈ G} |X^g|³. 2) Bandingkan hasilnya dengan 5 (batas minimum bila |X| ≥ 3): jika = 5, G 3-transitif; jika lebih dari 5, cari orbit mana antara 5 pola yang terpecah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan aksi diagonal S₄ (berorde 24) dan A₄ (berorde 12) pada X³ dengan X = {1, 2, 3, 4}. 1) Untuk S₄: e (1) memberi 4³=64; transposisi (6) memberi 2³=8; siklus-3 (8) memberi 1³=1; siklus-4 (6) dan tipe (2,2) (3) memberi 0³=0. Rata-rata: (1/24)[64 + 6(8) + 8(1)] = (64 + 48 + 8)/24 = 120/24 = 5. 2) Untuk A₄: e (1) memberi 64; tipe (2,2) (3) memberi 0; siklus-3 (8) memberi 1. Rata-rata: (1/12)[64 + 8(1)] = 72/12 = 6. Hasil akhir: S₄ memiliki tepat 5 orbit pada X³ (sehingga S₄ 3-transitif), sedangkan A₄ memiliki 6 orbit karena 24 tupel tiga koordinat berbeda terpecah menjadi 2 orbit tiap berukuran 12! Verifikasi: Untuk S₄, ukuran 5 orbitnya adalah 4 + 12 + 12 + 12 + 24 = 64 = 4³; untuk A₄, orbit berukuran 24 terpecah dua (4 + 12 + 12 + 12 + 12 + 12 = 64). Latihan: Hitung jumlah orbit aksi diagonal D₄ pada {1, 2, 3, 4}³ via Burnside.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 16 dengan struktur orbit tupel; Bab 17 menggabungkan pergeseran siklik dengan pembalikan indeks (grup dihedral) pada kata.</p>
<h4>Keterkaitan</h4>
<p>Menggenapkan generalisasi Bab 14E dan 16A–D ke tupel tiga koordinat sebelum memadukan simetri refleksi di Bab 17. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Pembalikan indeks dan batas equivalence kata</h2></summary>
<p><strong>Catatan:</strong> Menambahkan operasi pembalikan urutan kata (reversal) memperbesar grup simetri dari ℤ_n menjadi grup dihedral D_n berorde 2n, dengan struktur titik tetap berbeda untuk n genap dan ganjil.</p>

<details>
<summary><h3>A. Grup transformasi indeks dua belas</h3></summary>
<p><strong>Catatan:</strong> Pada kata siklik panjang 6, gabungan shift dan pembalikan indeks membentuk grup dihedral D₆ berorde 12 yang terdiri atas 6 rotasi dan 6 refleksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodelkan transformasi indeks kata panjang 6 dengan D₆ (orde 12) dan menuliskan rumus aksi tiap unsurnya pada {0, 1, 2, 3, 4, 5}.</p>
<h4>Poin bahasan</h4>
<p>Selain pergeseran siklik r_k(i) = (i + k) mod 6, pembalikan kata diinduksi oleh refleksi dasar s(i) = (5 − i) mod 6 (atau (−i) mod 6). Komposisi sr_k memberi 6 refleksi yang berbeda: tiga di antaranya melalui dua indeks berhadapan (sumbu sudut) dan tiga lainnya tidak memiliki indeks tetap (sumbu sisi).</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup D₆ = ⟨r, s | r⁶ = s² = e, srs = r⁻¹⟩ beraksi pada indeks ℤ₆ oleh r·i = (i + 1) mod 6 dan s·i = (−i) mod 6 (sehingga r^k s·i = (k − i) mod 6).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan tipe refleksi r^k s pada ℤ_n: uji persamaan (k − i) ≡ i (mod n) ⇔ 2i ≡ k (mod n); jumlah solusi memberi jumlah titik tetap indeks!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Daftarkan dekomposisi siklus seluruh 6 refleksi r^k s (k = 0..5) pada indeks ℤ₆ = {0, 1, 2, 3, 4, 5}. 1) Untuk k genap (k = 0, 2, 4): pada k = 0, (0 − i) mod 6 memberi (0)(3)(1 5)(2 4) [4 siklus]; pada k = 2, (2 − i) mod 6 memberi (1)(4)(0 2)(3 5) [4 siklus]; pada k = 4, (4 − i) mod 6 memberi (2)(5)(0 4)(1 3) [4 siklus]. 2) Untuk k ganjil (k = 1, 3, 5): pada k = 1, (1 − i) mod 6 memberi (0 1)(2 5)(3 4) [3 siklus]; pada k = 3, (3 − i) mod 6 memberi (0 3)(1 2)(4 5) [3 siklus]; pada k = 5, (5 − i) mod 6 memberi (0 5)(1 4)(2 3) [3 siklus]. Hasil akhir: D₆ pada ℤ₆ memiliki 3 refleksi ber-4 siklus (k genap) dan 3 refleksi ber-3 siklus (k ganjil). Verifikasi: 2i ≡ k (mod 6) punya 2 solusi bila k genap dan 0 solusi bila k ganjil. Latihan: Tentukan dekomposisi siklus seluruh 5 refleksi D₅ pada ℤ₅.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemetaan indeks D₆; penghitungan kata tetap pada refleksi k genap dan k ganjil dibahas di subbab B dan C.</p>
<h4>Keterkaitan</h4>
<p>Memperluas aksi ℤ₆ Bab 15 menjadi D₆ dan memisahkan dua kelas refleksi untuk hitungan Burnside di B–D. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>B. Fixed words pada pembalikan genap</h3></summary>
<p><strong>Catatan:</strong> Pada pembalikan D_n dengan n genap dan sumbu melewati dua indeks tetap (r^k s, k genap), struktur siklusnya terdiri atas 2 titik tetap dan (n−2)/2 pasangan, memberi total (n+2)/2 siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung jumlah kata tetap pada refleksi bersumbu sudut untuk panjang n genap sebagai k^{(n+2)/2}.</p>
<h4>Poin bahasan</h4>
<p>Karena dua huruf pada titik tetap indeks bebas dipilih secara independen dan (n − 2)/2 pasang indeks simetris harus berwarna sama, jumlah derajat kebebasan warna adalah 2 + (n − 2)/2 = (n + 2)/2. Khusus untuk n = 6, nilai ini adalah 4 siklus.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk n genap dan refleksi g = r^k s dengan k genap, c(g) = (n + 2)/2, sehingga |(A^n)^g| = |A|^{(n + 2)/2}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi dua indeks tetap i₁ dan i₂ = (i₁ + n/2) mod n. 2) Pilih warna bebas untuk i₁, i₂, dan tiap dari (n − 2)/2 pasangan cermin. 3) Kalikan |A|^{(n+2)/2}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk kata biner panjang 6 (|A| = 2), daftarkan beberapa contoh kata tetap dan hitung total kata tetap di bawah refleksi g = r⁰s (memetakan i ↦ (−i) mod 6). 1) Siklus g pada ℤ₆ adalah (0)(3)(1 5)(2 4), sebanyak c(g) = 4 siklus. 2) Kata w = w₀w₁w₂w₃w₄w₅ tetap iff w₁ = w₅ dan w₂ = w₄, sedangkan w₀ dan w₃ bebas. 3) Hitung jumlah kata tetap: 2⁴ = 16. Hasil akhir: |(A⁶)^{r^k s}| = 16 ∀k ∈ {0, 2, 4}. Verifikasi: Cek w = 101010 (w₀=1, w₃=0, w₁=w₅=0, w₂=w₄=1): membalik indeks 0..5 lewat (−i) mod 6 memberi (w₀, w₅, w₄, w₃, w₂, w₁) = 101010 = w! Latihan: Hitung jumlah kata terner (|A| = 3) panjang 8 yang tetap di bawah refleksi sudut r⁰s.</p>
<h4>Batas Cakupan</h4>
<p>Khusus refleksi tipe sudut (k genap pada n genap); refleksi tipe sisi (k ganjil pada n genap) dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan hasil siklus subbab A untuk menghitung kontribusi kelas refleksi pertama sebelum melanjutkannya ke subbab C. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>C. Fixed words pada pembalikan ganjil</h3></summary>
<p><strong>Catatan:</strong> Pada pembalikan D_n dengan n genap dan sumbu tidak melewati indeks mana pun (r^k s, k ganjil), seluruh n indeks terpasang menjadi n/2 siklus berpanjang 2, memberi |A|^{n/2} kata tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan pembalikan tanpa titik tetap (k ganjil pada n genap) dari pembalikan dengan 1 titik tetap (pada n ganjil) serta menghitung kata tetapnya.</p>
<h4>Poin bahasan</h4>
<p>Kesalahan klasik dalam soal kalung D_n (n genap) adalah mengira semua n refleksi memiliki jumlah titik tetap yang sama! untuk n genap ada n/2 refleksi sudut dengan (n+2)/2 siklus dan n/2 refleksi sisi dengan n/2 siklus; sementara untuk n ganjil, seluruh n refleksi bertipe = (n+1)/2 siklus.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk n genap dan refleksi g = r^k s (k ganjil), c(g) = n/2, sehingga |(A^n)^g| = |A|^{n/2}. (Untuk n ganjil, setiap refleksi memiliki c(g) = (n+1)/2.)</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek paritas n. 2) Jika n genap dan k ganjil, pasangkan seluruh indeks (i, (k−i) mod n) tanpa sisa, memberi n/2 pasang dan |A|^{n/2} kata tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk kata biner panjang 6, hitung jumlah kata tetap di bawah g = r¹s (memetakan i ↦ (1 − i) mod 6, yaitu membalik kata w₀w₁w₂w₃w₄w₅ menjadi w₁w₀w₅w₄w₃w₂). 1) Dekomposisi siklus g adalah (0 1)(2 5)(3 4), sebanyak c(g) = 6/2 = 3 siklus. 2) Kata w tetap iff w₀ = w₁, w₂ = w₅, dan w₃ = w₄. 3) Jumlah pilihan bebas adalah 2³ = 8. Hasil akhir: |(A⁶)^{r^k s}| = 8 ∀k ∈ {1, 3, 5}. Verifikasi: Daftarkan dua di antaranya: 110110 (w₀=w₁=1, w₂=w₅=0, w₃=w₄=1) dan 001001; keduanya palindrom tergeser di bawah (0 1)(2 5)(3 4). Latihan: Bandingkan total titik tetap refleksi D₈ (n = 8 genap) dan D₇ (n = 7 ganjil) untuk pewarnaan biner.</p>
<h4>Batas Cakupan</h4>
<p>Menyelesaikan perhitungan titik tetap refleksi; penggabungan lengkap ke Rumus Burnside D₆ dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi subbab B dan langsung digabungkan dengan hasil ℤ₆ Bab 15C di D. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>D. Burnside dengan reversal tambahan</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan 6 rotasi dan 6 pembalikan D₆ pada kata biner panjang 6 mereduksi 14 kalung rotasi menjadi 13 gelang simetri dihedral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan Rumus Burnside dengan grup D_n pada kata/gelang panjang n genap maupun ganjil serta mengidentifikasi pasangan kiral.</p>
<h4>Poin bahasan</h4>
<p>Ketika refleksi ditambahkan, dua orbit rotasi yang adalah bayangan cermin satu sama lain (kiral) melebur menjadi satu orbit D_n, sedangkan orbit yang simetris terhadap cermin (akiral) tetap satu. Selisih jumlah orbit |X/ℤ_n| − |X/D_n| = jumlah pasangan kiral!</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kata panjang n (genap) atas k warna di bawah D_n (orde 2n): N_{D_n}(k) = (1/2) N_{ℤ_n}(k) + (1/4)(k^{(n+2)/2} + k^{n/2}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil jumlah titik tetap ℤ_n dari Bab 15C. 2) Tambahkan (n/2)·k^{(n+2)/2} + (n/2)·k^{n/2} untuk refleksi. 3) Bagi seluruh jumlah dengan 2n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah gelang biner panjang 6 di bawah D₆ (orde 12). 1) Dari Bab 15C, jumlah titik tetap pada 6 rotasi adalah 64 + 2 + 4 + 8 + 4 + 2 = 84. 2) Dari subbab B–C, 3 refleksi genap menyumbang 3 × 16 = 48 dan 3 refleksi ganjil menyumbang 3 × 8 = 24, sehingga total kontribusi refleksi = 72. 3) Hitung Burnside: (84 + 72) / 12 = 156 / 12 = 13. Hasil akhir: Terdapat tepat 13 gelang biner panjang 6 (turun 1 dari 14 orbit rotasi). Verifikasi: Satu-satunya pasangan kiral antara 14 orbit rotasi panjang 6 adalah dua pola berbobot 3 yang asimetris (110100 dan pembalikannya 001011 ≡ 101100), yang melebur menjadi 1 orbit di D₆! Latihan: Hitung jumlah gelang panjang 6 dengan k = 3 warna di bawah D₆.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pewarnaan bebas di bawah D_n; pembatasan pada kata berbobot 3 dengan reversal dibahas di E.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan subbab A–C dengan Bab 15C dan langsung menjelaskan peleburan pasangan kiral berbobot 3 di E. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>E. Bobot tiga dan reversal</h3></summary>
<p><strong>Catatan:</strong> Pada kata biner panjang 6 berbobot 3 di bawah D₆, dua orbit rotasi kiral melebur sehingga jumlah orbit turun dari 4 menjadi 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung orbit kata berbobot tetap di bawah D_n menggunakan distribusi siklus refleksi serta memverifikasi peleburan orbit kiral.</p>
<h4>Poin bahasan</h4>
<p>Pada refleksi sudut r^k s (k genap, siklus (1)(1)(2)(2)), bobot ganjil w = 3 dapat dicapai dengan memilih tepat 1 titik tetap = '1' (2 cara) dan 1 pasangan berpanjang 2 = '11' (2 cara), memberi 2 × 2 = 4 kata tetap. Pada refleksi sisi r^k s (k ganjil, siklus (2)(2)(2)), bobot 3 mustahil dibentuk karena setiap siklus berpanjang 2 (jumlah angka 1 selalu genap), sehingga kontribusinya 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah kata tetap di W_{n, w} di bawah refleksi g berstruktur siklus (1)^a (2)^b adalah koefisien x^w dalam (1 + x)^a (1 + x²)^b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil jumlah titik tetap rotasi pada W_{n, w} (dari Bab 15E). 2) Hitung koefisien x^w pada (1 + x)^a (1 + x²)^b untuk tiap tipe refleksi. 3) Rata-ratakan seluruhnya dengan 2n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah orbit kata biner panjang 6 berbobot w = 3 di bawah D₆. 1) Dari Bab 15E, total titik tetap pada 6 rotasi adalah 20 + 0 + 2 + 0 + 2 + 0 = 24. 2) Untuk 3 refleksi genap (a = 2, b = 2): koefisien x³ dalam (1 + x)²(1 + x²)² = (1 + 2x + x²)(1 + 2x² + x⁴) adalah 2·2 = 4, menyumbang 3 × 4 = 12. Untuk 3 refleksi ganjil (a = 0, b = 3): (1 + x²)³ hanya berpangkat genap, sehingga koefisien x³ = 0. 3) Rata-rata Burnside: (24 + 12 + 0) / 12 = 36 / 12 = 3. Hasil akhir: Terdapat tepat 3 orbit berbobot 3 di bawah D₆. Verifikasi: Keempat orbit rotasi dari Bab 15E (111000, 101010, serta 110100 &amp; 101100) menyatu menjadi 3 orbit dihedral dengan ukuran 6 (111000), 2 (101010), dan 12 (gabungan {110100, 101100}), jumlah = 6 + 2 + 12 = 20 = C(6, 3). Latihan: Hitung jumlah orbit kata biner panjang 6 berbobot w = 2 di bawah D₆.</p>
<h4>Batas Cakupan</h4>
<p>Menutup Bab 17 dengan studi lengkap kata simetris D_n; Bab 18 merangkum teknik audit dan sertifikasi hasil hitungan orbit.</p>
<h4>Keterkaitan</h4>
<p>Memadukan Bab 15E dan 17A–D sebagai contoh tuntas simetri berbobot tetap sebelum masuk ke protokol audit di Bab 18. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Pemeriksaan hitungan orbit dan batas simetri</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyediakan teknik verifikasi silang atas hasil Rumus Burnside: enumerasi eksplisit kasus kecil, kepekaan terhadap grup, peta ekuivarian, dan deteksi pembagian naif.</p>

<details>
<summary><h3>A. Enumerasi orbit binary kecil</h3></summary>
<p><strong>Catatan:</strong> Membandingkan keluaran Rumus Burnside dengan daftar orbit eksplisit pada ukuran kecil memastikan tidak ada kesalahan hitung siklus atau indeks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengaudit keluaran Rumus Burnside pada himpunan kecil dengan mendaftarkan setiap orbit, ukuran orbit, dan stabilizer wakilnya.</p>
<h4>Poin bahasan</h4>
<p>Rumus Burnside hanya memberi jumlah orbit, bukan ukuran tiap orbit. Dengan mendaftarkan seluruh orbit pada kasus uji kecil (seperti 2⁴ = 16 kata biner panjang 4) dan memeriksa ∑ |Orb(w_i)| = |X| serta |Orb(w_i)| · |Stab(w_i)| = |G|, kita menguji konsistensi menyeluruh teori Buku 15.</p>
<h4>Definisi &amp; notasi</h4>
<p>Uji konservasi kardinalitas: Untuk daftar wakil orbit {x₁, ..., x_m}, wajib berlaku ∑_{i=1}^m (|G| / |G_{x_i}|) = |X|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung m = |X/G| dengan Burnside. 2) Temukan m wakil orbit yang saling tak terhubung oleh aksi G. 3) Hitung |G_{x_i}| dan |G·x_i| = |G|/|G_{x_i}| tiap wakil, lalu pastikan totalnya tepat |X|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Audit hitungan Burnside untuk kata biner panjang 4 di bawah D₄ (orde 8). 1) Hitung Burnside: 1 id (16) + 2 rotasi 90° (2) + 1 rotasi 180° (4) + 2 refleksi sudut (8) + 2 refleksi sisi (4), total = (16 + 4 + 4 + 16 + 8)/8 = 48/8 = 6 orbit. 2) Daftar 6 wakil dan stabilizer-nya: 0000 (|Stab|=8, |Orb|=1); 1111 (|Stab|=8, |Orb|=1); 1000 (|Stab|=2, |Orb|=4); 1100 (|Stab|=2, |Orb|=4); 1010 (|Stab|=4, |Orb|=2); 1110 (|Stab|=2, |Orb|=4). Hasil akhir: Jumlah orbit = 6 dan ∑ |Orb| = 1 + 1 + 4 + 4 + 2 + 4 = 16 = 2⁴. Verifikasi: Tidak ada satu pun pasangan dari ke-6 wakil yang bisa saling diubah oleh rotasi maupun pembalikan. Latihan: Lakukan audit daftar orbit lengkap untuk kata biner panjang 4 di bawah ℤ₄ (orde 4).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada verifikasi silang kasus kecil; perbandingan hasil antar-grup berbeda dibahas di B.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 5D dan Bab 13E sebagai standar audit hitungan sebelum membandingkan efek pemilihan grup di subbab B. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>B. Grup berbeda memberi kelas berbeda</h3></summary>
<p><strong>Catatan:</strong> Jumlah kelas ekuivalensi pada himpunan X yang sama bergantung erat pada grup simetri G yang dipilih—bahkan dua grup berorde sama dapat memberi jumlah orbit berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan partisi orbit dari dua grup berbeda (misal H₁ &lt; H₂ atau dua grup berorde sama) pada himpunan X yang sama.</p>
<h4>Poin bahasan</h4>
<p>Memperbesar grup dari H ke G tidak pernah menambah jumlah orbit (|X/G| ≤ |X/H|). Lebih menarik lagi, dua subgrup berorde sama di S_n (misal ℤ₄ vs V₄ di S₄) dapat memberi struktur titik tetap berbeda sehingga jumlah orbitnya berlainan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika H ≤ G beraksi pada X, setiap G-orbit adalah gabungan beberapa H-orbit, sehingga |X/G| ≤ |X/H|. Jika G₁ ≇ G₂ dengan |G₁| = |G₂|, nilai (1/|G|) ∑ |X^g| bisa berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung |X/G₁| dan |X/G₂| via Burnside pada X yang sama. 2) Identifikasi unsur dengan jumlah titik tetap berbeda yang menyebabkan selisih totalnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan jumlah pewarnaan 4 sudut persegi {1, 2, 3, 4} dengan k = 2 warna di bawah dua grup berorde 4: G₁ = ⟨(1 2 3 4)⟩ ≅ ℤ₄ dan G₂ = V₄ = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)}. 1) Untuk G₁ (ℤ₄): e memberi 2⁴=16; (1 2 3 4) dan (1 4 3 2) memberi 2¹=2; (1 3)(2 4) memberi 2²=4. Jadi |X/G₁| = (16 + 2 + 2 + 4)/4 = 24/4 = 6. 2) Untuk G₂ (V₄): e memberi 2⁴=16; ketiga unsur tipe (2,2) tiap memberi 2²=4. Jadi |X/G₂| = (16 + 4 + 4 + 4)/4 = 28/4 = 7. Hasil akhir: Meski |ℤ₄| = |V₄| = 4, ℤ₄ memberi 6 kelas pewarnaan sedangkan V₄ memberi 7 kelas. Verifikasi: Pada bobot 2 (C(4, 2) = 6 pewarnaan): ℤ₄ menggabungkan {1,2}, {2,3}, {3,4}, {4,1} jadi 1 orbit dan {1,3}, {2,4} jadi 1 orbit (total 2); sedangkan V₄ memecah sisi menjadi 2 orbit ({1,2},{3,4} dan {1,4},{2,3}) plus 1 orbit diagonal (total 3). Latihan: Bandingkan jumlah pewarnaan biner pada {1, 2, 3, 4} untuk K = {(), (1 2), (3 4), (1 2)(3 4)} (berorde 4) dengan V₄ dan ℤ₄.</p>
<h4>Batas Cakupan</h4>
<p>Membahas perbandingan grup pada X yang sama; pemetaan yang mempertahankan aksi antar-himpunan berbeda dibahas di C.</p>
<h4>Keterkaitan</h4>
<p>Memperdalam kepekaan pemodelan grup simetri sebelum mengenalkan peta ekuivarian di subbab C. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>C. Peta equivariant</h3></summary>
<p><strong>Catatan:</strong> Peta f : X → Y antar dua G-himpunan dinamai G-ekuivarian jika f(g·x) = g·f(x), yang menjamin f memetakan orbit ke orbit dan G_x ≤ G_{f(x)}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan preservasi orbit dan pembesaran stabilizer pada peta G-ekuivarian serta menggunakannya untuk menurunkan peta terinduksi antar ruang orbit.</p>
<h4>Poin bahasan</h4>
<p>Sebagaimana homomorfisme adalah peta yang menjaga operasi grup, peta G-ekuivarian adalah morfisma antar G-himpunan yang menjaga aksi G. Jika f bijektif dan G-ekuivarian, maka |X/G| = |Y/G| dan G_{f(x)} = G_x; jika f hanya fungsi biasa, tetap berlaku G_x ≤ G_{f(x)}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan f : X → Y dinamai G-ekuivarian jika f(g·x) = g·f(x) ∀g ∈ G, x ∈ X. Peta ini menginduksi pemetaan terdefinisi baik f̄ : X/G → Y/G oleh f̄(G·x) = G·f(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji syarat f(g·x) = g·f(x) pada pembangkit G. 2) Gunakan G_x ≤ G_{f(x)} untuk menyimpulkan |G·f(x)| membagi |G·x|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau aksi D₄ pada X = {4 sudut persegi: 1, 2, 3, 4} dan Y = {2 diagonal persegi: d₁={1,3}, d₂={2,4}}. Definisikan f : X → Y dengan mengirim tiap sudut ke diagonal yang memuatnya (f(1) = f(3) = d₁, f(2) = f(4) = d₂). 1) Cek ekuivariansi untuk r = (1 2 3 4) dan s = (2 4): f(r·1) = f(2) = d₂ = r·d₁ = r·f(1), dan f(s·2) = f(4) = d₂ = s·d₂ = s·f(2). 2) Cek inklusi stabilizer pada x = 1: (D₄)₁ = {e, s} ≤ (D₄)_{d₁} = {e, r², s, r²s}, dengan |D₄·d₁| = 2 membagi |D₄·1| = 4. Hasil akhir: f adalah peta D₄-ekuivarian surjektif dari 4 sudut ke 2 diagonal. Verifikasi: Peta terinduksi f̄ mengirim satu-satunya orbit X ke satu-satunya orbit Y. Latihan: Buktikan bahwa pemetaan trace tr : M_n(ℝ) → ℝ berGL_n(ℝ)-ekuivarian jika GL_n(ℝ) beraksi melalui konjugasi di M_n(ℝ) dan secara trivial di ℝ.</p>
<h4>Batas Cakupan</h4>
<p>Membahas morfisma G-himpunan; kesalahan klasik membagi |X| langsung dengan |G| dibahas di D.</p>
<h4>Keterkaitan</h4>
<p>Memperumum isomorfisme koset Bab 8E ke sebarang peta antar G-himpunan sebelum menutup dengan audit kesalahan klasik di subbab D–E. Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1.</p>

</details>

<details>
<summary><h3>D. Mendeteksi naive division</h3></summary>
<p><strong>Catatan:</strong> Kesalahan paling umum dalam kombinatorika simetri adalah "pembagian naif" |X|/|G| yang hanya berlaku bila aksi berbebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendeteksi kekeliruan rumus |X|/|G| dan menjelaskan secara tepat suku koreksi titik tetap pada Rumus Burnside.</p>
<h4>Poin bahasan</h4>
<p>Rumus Burnside dapat ditulis ulang sebagai |X/G| = |X|/|G| + (1/|G|) ∑_{g ≠ e} |X^g|. Karena |X^g| ≥ 0, pembagian naif |X|/|G| selalu terlalu kecil (atau bahkan bukan bilangan bulat!) setiap kali ada unsur g ≠ e memiliki titik tetap di X.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pembagian naif |X|/|G| = |X/G| berlaku iff |X^g| = 0 ∀g ≠ e (yakni aksi G pada X berbebas). Dalam kasus umum, |X/G| = |X|/|G| + (1/|G|) ∑_{g ≠ e} |X^g| ≥ |X|/|G|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek apakah |X|/|G| bulat; jika tidak bulat, aksi pasti tidak bebas dan pembagian naif pasti salah. 2) Meskipun |X|/|G| kebetulan bulat, periksa apakah ada unsur g ≠ e dengan |X^g| &gt; 0 (jika ada, nilai sebenarnya selalu lebih besar dari |X|/|G|).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Audit dua klaim pembagian naif: (1) gelang biner panjang 6 di bawah D₆ (|X| = 64, |D₆| = 12); (2) pewarnaan 4 sudut persegi dengan 2 warna di bawah ℤ₄ (|X| = 16, |ℤ₄| = 4). 1) Pada kasus (1), 64/12 = 5,333... bukan bilangan bulat, langsung membuktikan ada pola yang tetap di bawah simetri tak trivial (hasil benar via Burnside = 13). 2) Pada kasus (2), 16/4 = 4 kebetulan bilangan bulat! Namun cek unsur g ≠ 0 di ℤ₄: rotasi 180° (r²) menetapkan 4 pewarnaan (0000, 1111, 0101, 1010) dan rotasi 90°/270° menetapkan 2 pewarnaan (0000, 1111). Sehingga hasil benar adalah 4 + (2 + 4 + 2)/4 = 4 + 2 = 6 ≠ 4. Hasil akhir: Pembagian naif gagal pada kedua kasus—termasuk saat |X|/|G| tampak bulat! Verifikasi: Selisih 6 − 4 = 2 tepat berasal dari rata-rata titik tetap g ≠ e. Latihan: Berikan contoh aksi grup pada pewarnaan dengan jumlah titik tetap 0 pada semua g ≠ e sehingga pembagian naif kebetulan eksak.</p>
<h4>Batas Cakupan</h4>
<p>Khusus membahas audit pembagian naif; daftar periksa akhir sertifikasi hasil orbit dirangkum di E.</p>
<h4>Keterkaitan</h4>
<p>Menutup celah kesalahan paling fatal dari Bab 6A dan 13E sebelum memberikan sertifikat audit akhir di subbab E. Rujukan: Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.3; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10, 2021), Bab 27.</p>

</details>

<details>
<summary><h3>E. Sertifikat orbit akhir</h3></summary>
<p><strong>Catatan:</strong> Setiap solusi pencacahan orbit dinyatakan terverifikasi apabila memenuhi lima sertifikat: kesahihan aksi, integritas Burnside, uji pembagi Orbit–Stabilizer, konservasi |X|, dan batas cakupan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun sertifikat verifikasi lengkap atas solusi aksi grup dan pencacahan orbit sebelum melangkah ke klasifikasi grup lanjutan di Buku 16.</p>
<h4>Poin bahasan</h4>
<p>Protokol sertifikat akhir menggabungkan seluruh perangkat Buku 15: memastikan rumus aksi memakai invers dengan benar (aksi kiri), memeriksa jumlah titik tetap seluruh kelas unsur hingga hasil rata-rata bulat, memverifikasi setiap ukuran orbit membagi |G|, dan memastikan jumlah ukuran orbit = |X|.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sertifikat Orbit Akhir terdiri atas: (1) definisi G-himpunan X yang sah; (2) tabel |X^g| lengkap atas |G| unsur; (3) hasil bulat m = (1/|G|) ∑ |X^g|; (4) daftar m wakil dengan |G·x_i| | |G|; dan (5) ∑_{i=1}^m |G·x_i| = |X|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan lima pos pemeriksaan berurutan pada setiap masalah kombinasi simetri atau dekomposisi grup; bila satu pos gagal, lacak kembali siklus g yang terlewat atau invers yang tertukar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Susun sertifikat orbit akhir untuk aksi grup rotasi tetrahedron beraturan T ≅ A₄ (|T| = 12) pada pewarnaan 4 sisinya dengan k = 2 warna (|X| = 2⁴ = 16). 1) Aksi T pada 4 sisi sah (identik dengan aksi natural A₄ pada {1, 2, 3, 4}). 2) Tabel |X^g|: e (1 unsur, 4 siklus) ⇒ 2⁴=16; 8 rotasi 120°/240° (tipe (3)(1), 2 siklus) ⇒ 2²=4; 3 rotasi 180° (tipe (2)(2), 2 siklus) ⇒ 2²=4. 3) Hitung Burnside: m = (1/12)[16 + 8(4) + 3(4)] = (16 + 32 + 12)/12 = 60/12 = 5 (bulat!). Langkah 4–5: Daftar 5 wakil (banyak sisi hitam 0, 1, 2, 3, 4): 0 hitam (|Stab|=12, |Orb|=1); 1 hitam (|Stab|=3, |Orb|=4); 2 hitam (|Stab|=2, |Orb|=6); 3 hitam (|Stab|=3, |Orb|=4); 4 hitam (|Stab|=12, |Orb|=1). Hasil akhir: Semua ukuran orbit {1, 4, 6, 4, 1} membagi 12, dan 1 + 4 + 6 + 4 + 1 = 16 = |X| (sertifikat lulus). Verifikasi: Nilai m = 5 cocok dengan jumlah bilangan 0..4 karena setiap bobot warna di tetrahedron membentuk tepat 1 orbit. Latihan: Susun sertifikat orbit akhir lengkap untuk pewarnaan 4 sisi tetrahedron dengan k = 3 warna di bawah T ≅ A₄ (target: m = 15).</p>
<h4>Batas Cakupan</h4>
<p>Menutup seluruh Buku 15 (Aksi Grup dan Kombinatorika Simetri); kajian Teorema Dasar Grup Abelian Hingga, Teorema Sylow, dan pengantar grup sederhana dilanjutkan di Buku 16.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan seluruh Bab 1–18 Buku 15 dan menjadi jembatan akhir menuju Buku 16 (Grup Abelian dan Pengantar Klasifikasi Grup Sederhana). Rujukan: Dummit &amp; Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §4.1–4.3; Judson, <em>Abstract Algebra: Theory and Applications</em> (2024), §14.1–14.3.</p>

</details>

</details>
