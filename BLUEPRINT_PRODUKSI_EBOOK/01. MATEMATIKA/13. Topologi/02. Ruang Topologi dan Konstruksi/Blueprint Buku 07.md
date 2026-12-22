<h1>Topologi Diskrit, Kolom, dan Topologi Urutan</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> tiga keluarga topologi baku — diskrit, kolom (particular-point beserta pembanding excluded-point dan kofinit), dan topologi pada ruang-urutan — beserta sifat keterbukaan, separasi, kekompakan, keterhubungan, dan konvergensinya; teori relasi serta urutan parsial menjadi milik cabang Logika Matematika Buku 26–28, definisi umum topologi/basis/subbasis menjadi milik Buku 06, dan konstruksi subruang, produk, serta kuosien menjadi milik Buku 08.</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall / Pearson. ISBN 978-0-13-181629-9. https://eu.pearson.com/products/9781292036786</li>
<li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (2nd ed.). Oxford University Press. ISBN 978-0-19-956308-1. https://global.oup.com/academic/product/introduction-to-metric-and-topological-spaces-9780199563081</li>
<li>Willard, S. (2004). <em>General Topology</em> (reprint of 1970 ed.). Dover Publications. ISBN 978-0-486-43479-7. https://store.doverpublications.com/products/9780486434797</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan topologi baku</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan alasan mengapa tiga keluarga topologi baku — diskrit, indiskrit/kolom (particular-point & kofinit), dan topologi urutan — selalu menjadi alat ukur utama dalam teori topologi.</p>
  <details>
  <summary><h3>A. Contoh yang selalu dipakai sebagai pembanding</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas contoh yang selalu dipakai sebagai pembanding secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan topologi baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran topologi baku sebagai 'titik nol dan titik ekstrem' saat menguji klaim atau teorema baru.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang ekstrem sebagai uji cepat; Tiga keluarga utama: diskrit, kolom/kofinit, urutan; Posisi pembanding terhadap R baku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap dugaan sifat topologis lazimnya diuji terlebih dahulu pada ruang diskrit, indiskrit, kofinit, particular-point, dan ruang terurut sebelum dibuktikan secara umum (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil satu pernyataan topologis (misal 'setiap barisan konvergen memiliki limit tunggal'). 2. Uji pada ekstrem paling halus (diskrit). 3. Uji pada ekstrem paling kasar (indiskrit) dan kolom/kofinit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pernyataan 'setiap himpunan hingga bersifat tertutup' benar di R baku dan diskrit, tetapi gagal di indiskrit (di {a, b}, {a} tidak tertutup) maupun particular-point (di τ_p, {p} terbuka bukan tertutup!). Latihan: uji apakah {a} tertutup pada topologi kofinit di N.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep ruang metrik dan aksioma umum topologi merujuk ke Buku 05 dan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan peta jalan Buku 06 menuju contoh baku khusus pada Buku 07 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira contoh baku hanya hiasan akademik tanpa daya uji terhadap teorema.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa satu himpunan X bisa memikul banyak sifat bertentangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mengapa satu himpunan x bisa memikul banyak sifat bertentangan secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan topologi baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana mengganti topologi pada himpunan X yang sama membalik kekompakan, keterhubungan, dan ketunggalan limit.</p>
  <h4>Poin bahasan</h4>
  <p>X tetap sama (misal R atau N); Sifat berubah drastis saat τ diganti; Peran contoh ekstrem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat topologis melekat pada pasangan (X, τ), bukan semata-mata pada himpunan dasar X (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan satu himpunan tak hingga X = R. 2. Bandingkan status kompak, terhubung, dan Hausdorff pada τ_ind, τ_cf, τ_p, τ_R, dan τ_disc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan R bersifat kompak sekaligus terhubung pada τ_ind, tidak terhubung dan tidak kompak pada τ_disc, terhubung tetapi tidak Hausdorff pada τ_cf, dan terhubung-lintasan namun tidak Hausdorff pada τ_p. Latihan: sebutkan satu sifat yang tetap berlaku pada kelima topologi tersebut (petunjuk: kardinalitas X).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema kekompakan dan keterhubungan penuh tidak dibuktikan ulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbandingan kehalusan Buku 06 Bab 4 ke studi perilaku Buku 07 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'R itu terhubung' tanpa menyadari asumsi topologi baku yang tersembunyi.</p>
  </details>
  <details>
  <summary><h3>C. Dua ekstrem kisi topologi: paling halus vs paling kasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas dua ekstrem kisi topologi: paling halus vs paling kasar secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan topologi baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memposisikan τ_ind dan τ_disc sebagai batas bawah dan batas atas universal dari seluruh topologi pada X.</p>
  <h4>Poin bahasan</h4>
  <p>τ_ind = {∅, X} (paling kasar); τ_disc = P(X) (paling halus); Seluruh topologi lain berada di antara keduanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang topologi τ pada X berlaku τ_ind ⊆ τ ⊆ τ_disc (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa inklusi kiri τ_ind ⊆ τ (langsung dari aksioma O1). 2. Periksa inklusi kanan τ ⊆ P(X) = τ_disc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, posisi topologi kolom τ_p, kofinit τ_cf, dan urutan baku τ_R semuanya berada ketat di antara τ_ind dan τ_disc. Latihan: urutkan τ_ind, τ_cf, τ_R, dan τ_disc dari paling kasar ke paling halus.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail lengkap masing-masing ekstrem dibahas pada Bab 2 dan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi pembanding untuk Bab 10 dan Bab 11 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira τ_p dan τ_cf berada di luar rentang [τ_ind, τ_disc].</p>
  </details>
  <details>
  <summary><h3>D. Peran topologi kolom dalam literatur pembanding</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peran topologi kolom dalam literatur pembanding secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan topologi baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konvensi istilah 'topologi kolom' (particular point topology τ_p) yang disandingkan dengan topologi kofinit τ_cf dalam buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Particular point topology: τ_p = {∅} ∪ {U ⊆ X : p ∈ U}; Topologi titik dikecualikan (excluded point) sebagai dual; Perbandingan dengan kofinit τ_cf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi kolom (particular point topology) pada X dengan titik khusus p ∈ X didefinisikan sebagai τ_p = {∅} ∪ {U ⊆ X : p ∈ U} (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan satu titik istimewa p ∈ X. 2. Masukkan ∅ ke τ_p. 3. Masukkan seluruh subset U ⊆ X yang mengandung p. 4. Verifikasi ketiga aksioma topologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3} dengan p = 1, diperoleh τ₁ = {∅, {1}, {1, 2}, {1, 3}, {1, 2, 3}} — tepat 5 anggota terbuka (1 + 2²). Latihan: tuliskan seluruh anggota τ_p pada X = {1, 2, 3} bila p = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam beberapa teks Bahasa Inggris juga dikenal 'included point topology'; keduanya merujuk struktur yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Diuraikan tuntas pada Bab 4 dan Bab 5 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar syarat 'p ∈ U' dengan 'p ∉ U' (itu adalah excluded point topology, bukan particular point!).</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan 18 bab Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peta jalan 18 bab buku 07 secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan topologi baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan urutan kerja dari diskrit/tak diskrit, kolom/kofinit, garis bilangan dan topologi urutan, hingga tabel sifat serta studi kasus hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 2–3: diskrit & tak diskrit; Bab 4–5: topologi kolom & sifatnya; Bab 6–9: garis bilangan & topologi urutan; Bab 10–18: sintesis, latihan, kasus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 07 menuntaskan seluruh contoh standar topologi sebelum Buku 08 beralih ke operasi pembentuk ruang baru (subruang, produk, kuosien) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pelajari definisi dan sifat tiga keluarga utama (Bab 2–9). 2. Bandingkan secara berdampingan (Bab 10–11). 3. Uji pemahaman pada kesalahan umum, latihan, dan studi kasus (Bab 12–18).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada akhir buku, pembaca dapat langsung menjelaskan mengapa topologi urutan pada himpunan hingga n elemen selalu runtuh menjadi topologi diskrit! Latihan: tulis dugaan awal Anda sebelum membaca Bab 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi subruang, produk, dan kuosien tetap milik Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan bersih dari Buku 06 menuju Buku 08 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan perbandingan sifat khusus di Bab 10–11 dan langsung menghafal definisi terpisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Topologi diskrit</h2></summary>
<p><strong>Catatan:</strong> Mengupas tuntas topologi diskrit τ_disc = P(X): basis titik tunggal, status metrizabel, kekontinuan fungsi, sifat separasi, dan kekompakan.</p>
  <details>
  <summary><h3>A. Definisi dan basis titik tunggal topologi diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi dan basis titik tunggal topologi diskrit secara presisi dan operasional sesuai ruang lingkup Bab 2: Topologi diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa P(X) memenuhi aksioma topologi dan memiliki koleksi titik tunggal {{x} : x ∈ X} sebagai basis minimal unik.</p>
  <h4>Poin bahasan</h4>
  <p>τ_disc = P(X); Basis minimal B = {{x} : x ∈ X}; Setiap subset bersifat klopen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada topologi diskrit (X, P(X)), setiap himpunan bagian A ⊆ X adalah terbuka sekaligus tertutup (klopen), dan untuk X hingga |τ_disc| = 2^|X| (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi ∅, X ∈ P(X). 2. Gabungan dan irisan sebarang subset X tetap subset X. 3. Nyatakan setiap A ⊆ X sebagai ⋃_{x ∈ A} {x}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a, b, c, d}, terdapat 2⁴ = 16 himpunan terbuka, seluruhnya klopen, dengan basis minimal {{a}, {b}, {c}, {d}}. Latihan: berapa banyak himpunan terbuka pada topologi diskrit di himpunan 10 elemen?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian metrik diskrit penuh merujuk ke Buku 01–05.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur atas bagi semua perbandingan kehalusan di Bab 10 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira topologi diskrit hanya dapat didefinisikan pada himpunan hingga.</p>
  </details>
  <details>
  <summary><h3>B. Asal metrik dan sifat metrizabilitas ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas asal metrik dan sifat metrizabilitas ruang diskrit secara presisi dan operasional sesuai ruang lingkup Bab 2: Topologi diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan τ_disc dengan metrik diskrit d(x, y) = 0 (x = y), 1 (x ≠ y) beserta perilaku bola terbuka berjari-jari ≤ 1.</p>
  <h4>Poin bahasan</h4>
  <p>Metrik diskrit d_disc(x, y); Bola terbuka B(x, 1/2) = {x}; Semua ruang diskrit bersifat metrizabel & Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang diskrit (X, P(X)) bersifat metrizabel dengan metrik d_disc(x, y) = 1 − δ_{xy}, sekaligus lengkap (complete) terhadap metrik tersebut (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk setiap x ∈ X, ambil r = 1/2. 2. Periksa B_d(x, 1/2) = {x} ∈ τ(d). 3. Simpulkan P(X) = τ(d_disc).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z dengan d_disc, setiap barisan Cauchy wajib akhirnya konstan (karena untuk ε = 1/2, d(x_m, x_n) &lt; 1/2 memaksa x_m = x_n!). Maka Z diskrit selalu lengkap. Latihan: apakah bola terbuka B(x, 1) pada d_disc juga sama dengan {x}?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ruang metrik lengkap umum tetap milik Buku 03–04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa seluruh titik di ruang diskrit bersifat terisolasi (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bola terbuka B(x, 2) pada d_disc sama dengan {x} (salah: B(x, 2) = X!).</p>
  </details>
  <details>
  <summary><h3>C. Kekontinuan fungsi dari dan menuju ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kekontinuan fungsi dari dan menuju ruang diskrit secara presisi dan operasional sesuai ruang lingkup Bab 2: Topologi diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan asimetri tajam antara ruang diskrit sebagai domain versus sebagai kodomain.</p>
  <h4>Poin bahasan</h4>
  <p>f : X_disc → Y selalu kontinu; g : X → Y_disc kontinu ⇔ semua serat g⁻¹({y}) terbuka di X; Contoh g : R_baku → {0, 1}_disc.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi f : (X, τ_disc) → (Y, τ_Y) kontinu tanpa syarat, sedangkan g : (X, τ_X) → (Y, τ_disc) kontinu tepat bila g konstan pada setiap komponen terhubung X (Munkres, 2000, Bab 2, §18).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk domain diskrit: f⁻¹(V) ⊆ X ⇒ f⁻¹(V) ∈ P(X). 2. Untuk kodomain diskrit: uji apakah setiap prapeta titik tunggal g⁻¹({y}) terbuka di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi indikator g(x) = 1 (x ≥ 0), 0 (x &lt; 0) dari R baku ke {0, 1}_disc tidak kontinu karena g⁻¹({1}) = [0, ∞) tidak terbuka di R baku. Latihan: beri contoh fungsi g : R_baku → R_disc yang kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: hanya fungsi konstan!</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali pada latihan diskrit Bab 13 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi dari R baku ke ruang diskrit bisa 'loncat' asalkan nilainya diskrit.</p>
  </details>
  <details>
  <summary><h3>D. Barisan konvergen, kekompakan, dan keterhubungan ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas barisan konvergen, kekompakan, dan keterhubungan ruang diskrit secara presisi dan operasional sesuai ruang lingkup Bab 2: Topologi diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah perilaku analitik ruang diskrit pada X hingga vs X tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Barisan konvergen ⇔ akhirnya konstan; Kompak ⇔ X hingga; Terhubung ⇔ |X| ≤ 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang diskrit (X, P(X)) kompak tepat bila X hingga, dan terhubung tepat bila |X| ≤ 1 (Munkres, 2000, Bab 3, §23–26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk kompak: liput X dengan {{x} : x ∈ X}; subliput hingga ada tepat bila X hingga. 2. Untuk terhubung: jika |X| ≥ 2, ambil partisi klopen {x} dan X \ {x}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada N diskrit, liputan terbuka {{1}, {2}, {3}, ...} tidak punya subliput hingga, sehingga N diskrit tidak kompak. Latihan: buktikan barisan x_n = 1/n di R diskrit tidak konvergen ke 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat perlu dan cukup yang tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur kontras bagi ruang indiskrit pada Bab 3 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan berbatas pada R diskrit seperti [0, 1] tetap kompak.</p>
  </details>
  <details>
  <summary><h3>E. Keterhitung-kedua dan titik terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas keterhitung-kedua dan titik terisolasi secara presisi dan operasional sesuai ruang lingkup Bab 2: Topologi diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kapan ruang diskrit bersifat second-countable dan menegaskan definisi titik terisolasi.</p>
  <h4>Poin bahasan</h4>
  <p>Titik terisolasi: {x} ∈ τ; Second-countable ⇔ X terhitung; Z diskrit vs R diskrit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik x dalam ruang diskrit adalah titik terisolasi, dan (X, P(X)) memiliki basis terhitung (second-countable) tepat bila X terhitung (|X| ≤ ℵ₀) (Willard, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bahwa setiap basis B bagi τ_disc wajib memuat semua titik tunggal {x}. 2. Maka |B| ≥ |X|. 3. Simpulkan basis terhitung ada tepat ketika |X| ≤ ℵ₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>N diskrit adalah second-countable (basis {{n} : n ∈ N}), sedangkan R diskrit TIDAK second-countable karena membutuhkan |R| = c elemen basis! Latihan: periksa apakah R diskrit tetap first-countable (ya, basis lokal di x cukup {{x}}!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan taksiran titik terisolasi dilanjutkan pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan contoh paling bersih ruang first-countable namun bukan second-countable (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keberadaan basis lokal terhitung di tiap titik dengan basis global terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Topologi tak diskrit</h2></summary>
<p><strong>Catatan:</strong> Mengupas topologi paling kasar τ_ind = {∅, X} (trivial/indiskrit) sebagai kebalikan sempurna dari topologi diskrit.</p>
  <details>
  <summary><h3>A. Definisi dan ketiadaan pilihan terbuka sejati</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi dan ketiadaan pilihan terbuka sejati secara presisi dan operasional sesuai ruang lingkup Bab 3: Topologi tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan τ_ind = {∅, X} serta akibat ekstrem berupa hanya adanya dua himpunan terbuka dan tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>τ_ind = {∅, X}; Basis minimal B = {X}; Hanya ∅ dan X yang klopen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada topologi tak diskrit (X, {∅, X}), satu-satunya lingkungan terbuka dari titik x ∈ X mana pun adalah seluruh ruang X (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek (O1): ∅, X ∈ τ_ind. 2. Gabungan dan irisan anggota {∅, X} selalu menghasilkan ∅ atau X. 3. Pastikan basis {X} cukup membangun seluruh τ_ind.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3, 4}, himpunan {1}, {1, 2}, dan {1, 2, 3} semuanya tidak terbuka dan tidak tertutup sekaligus! Latihan: tuliskan daftar himpunan tertutup τ_indᶜ pada X = {a, b}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang kasus |X| = 1 di mana diskrit dan indiskrit berimpit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kebalikan simetris dari Bab 2 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira {X} bukan basis karena tidak memuat ∅ (ingat ∅ = gabungan kosong!).</p>
  </details>
  <details>
  <summary><h3>B. Kekontinuan fungsi dari dan menuju ruang tak diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kekontinuan fungsi dari dan menuju ruang tak diskrit secara presisi dan operasional sesuai ruang lingkup Bab 3: Topologi tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dualitas kekontinuan sempurna terhadap ruang diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>g : X → Y_ind selalu kontinu; f : X_ind → Y_T1 kontinu ⇔ f konstan; Kontras dengan X_disc.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi g : (X, τ_X) → (Y, τ_ind) selalu kontinu; sebaliknya fungsi f : (X, τ_ind) → (Y, τ_Y) kontinu bila kodomain Y bersifat T₁ hanya jika f fungsi konstan (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk kodomain indiskrit: prapeta dari ∅ adalah ∅, prapeta dari Y adalah X; keduanya selalu terbuka di X. 2. Untuk domain indiskrit: jika f(x₁) ≠ f(x₂) dan Y bersifat T₁, ada V terbuka memuat f(x₁) tanpa f(x₂), sehingga f⁻¹(V) ≠ ∅, X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi liar f(x) = 1 (x rasional), 0 (x irasional) (fungsi Dirichlet) menjadi kontinu bila kodomainnya R indiskrit! Latihan: apakah fungsi f : R_ind → R_ind, f(x) = sin(x) kontinu?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian detail aksioma T₁ pada kodomain cukup diringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi simetri dengan Bab 2C (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya fungsi konstan yang kontinu menuju ruang indiskrit.</p>
  </details>
  <details>
  <summary><h3>C. Konvergensi barisan non-tunggal pada ruang tak diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konvergensi barisan non-tunggal pada ruang tak diskrit secara presisi dan operasional sesuai ruang lingkup Bab 3: Topologi tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana setiap barisan di (X, τ_ind) konvergen ke SEMUA titik di X sekaligus.</p>
  <h4>Poin bahasan</h4>
  <p>∀(x_n), ∀x ∈ X: x_n → x; Gagalnya sifat Hausdorff bila |X| ≥ 2; Hilangnya keunikan limit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang indiskrit (X, {∅, X}), untuk setiap barisan (x_n) dan setiap titik x ∈ X, satu-satunya lingkungan terbuka x adalah X yang memuat seluruh suku x_n, sehingga x_n → x (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil barisan (x_n) sebarang di X. 2. Ambil titik limit calon y ∈ X. 3. Periksa semua U ∈ τ_ind dengan y ∈ U (hanya X). 4. Karena x_n ∈ X untuk semua n ≥ 1, simpulkan x_n → y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R indiskrit, barisan bolak-balik x_n = (−1)ⁿ konvergen ke 0, ke 1, ke −1, dan ke π sekaligus! Latihan: jelaskan mengapa hal ini otomatis membuktikan R indiskrit tidak mungkin metrizabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan: untuk |X| ≤ 1, limit tetap tunggal karena hanya ada maksimal satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh penyangkal paling cepat untuk gagasan 'limit selalu tunggal' (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan barisan bolak-balik x_n = (−1)ⁿ divergen pada semua topologi di R.</p>
  </details>
  <details>
  <summary><h3>D. Kekompakan, keterhubungan, dan pseudometrik nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kekompakan, keterhubungan, dan pseudometrik nol secara presisi dan operasional sesuai ruang lingkup Bab 3: Topologi tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa setiap ruang indiskrit selalu kompak, terhubung, dan dapat diturunkan dari pseudometrik d(x, y) = 0.</p>
  <h4>Poin bahasan</h4>
  <p>Selalu kompak (subliput {X} berukuran 1!); Selalu terhubung (tak ada klopen non-trivial); Pseudometrik nol d(x, y) ≡ 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang indiskrit bersifat kompak (liputan terbuka apa pun harus memuat X), terhubung (tanpa klopen sejati), dan second-countable (basis {X} berukuran 1) (Munkres, 2000, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk kompak: liputan {U_α} dari X pasti memiliki anggota U_{α₀} = X bila X ≠ ∅. 2. Untuk pseudometrik: d(x, y) = 0 memenuhi simetri dan ketaksamaan segitiga, tetapi gagal syarat 'd(x, y) = 0 ⇒ x = y'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R indiskrit merupakan ruang tak berbatas (menurut jarak biasa) namun tetap kompak secara topologis dengan subliput tunggal {R}. Latihan: cek apakah setiap titik pada R indiskrit merupakan titik limit dari {0}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pseudometrik dibahas hanya sebagai catatan pembanding metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan batas definisi ruang metrik (Buku 01–05) vs ruang topologi (Buku 06–07) (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang kompak harus bersifat tertutup dan terbatas di Rⁿ (hanya berlaku di Rⁿ baku!).</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan sifat saat |X| = 1 vs |X| ≥ 2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbedaan sifat saat |x| = 1 vs |x| ≥ 2 secara presisi dan operasional sesuai ruang lingkup Bab 3: Topologi tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum titik belok kardinalitas |X| = 1 di mana sifat Hausdorff dan T₀ mendadak berlaku.</p>
  <h4>Poin bahasan</h4>
  <p>|X| = 1: diskrit = indiskrit, T₀, T₁, T₂, metrizabel; |X| ≥ 2: gagal T₀, gagal T₁, gagal T₂, tidak metrizabel; Pentingnya syarat |X| ≥ 2 pada pernyataan penyangkal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang indiskrit (X, {∅, X}) bersifat Hausdorff dan metrizabel tepat jika dan hanya jika |X| ≤ 1 (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kondisi vakum bila tidak ada dua titik berbeda x ≠ y. 2. Untuk |X| ≥ 2, ambil x ≠ y dan buktikan tidak ada dua lingkungan terbuka saling lepas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {0}, τ_ind = {∅, {0}} = τ_disc bersifat metrizabel dengan d(0, 0) = 0. Latihan: tuliskan kembali pernyataan 'ruang indiskrit tidak metrizabel' dengan hipotesis kardinalitas yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas logika kuantifikator 'untuk semua x ≠ y'.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin ketepatan hipotesis sebelum Bab 4–5 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat |X| ≥ 2 saat menyatakan ruang indiskrit gagal Hausdorff.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Topologi kolom</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan dan membedah topologi kolom (particular point topology τ_p = {∅} ∪ {U ⊆ X : p ∈ U}), basis minimalnya, dualitas dengan titik dikecualikan, serta hubungannya dengan topologi kofinit.</p>
  <details>
  <summary><h3>A. Definisi formal topologi kolom (particular point topology)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi formal topologi kolom (particular point topology) secara presisi dan operasional sesuai ruang lingkup Bab 4: Topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan τ_p pada himpunan X dengan titik khusus p ∈ X dan memverifikasi ketiga aksioma topologi.</p>
  <h4>Poin bahasan</h4>
  <p>Titik khusus tetap p ∈ X; τ_p = {∅} ∪ {U ⊆ X : p ∈ U}; Bukti (O1), (O2), dan (O3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X tak kosong dan titik p ∈ X, keluarga τ_p = {∅} ∪ {U ⊆ X : p ∈ U} adalah topologi sah: ∅, X ∈ τ_p; gabungan koleksi tak kosong memuat p; irisan hingga himpunan yang memuat p tetap memuat p (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu titik tetap p ∈ X. 2. Masukkan ∅. 3. Masukkan semua U ⊆ X yang mengandung p. 4. Cek bahwa semua U tak kosong selalu beririsan minimal di {p}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada N = {1, 2, 3, ...} dengan p = 1, himpunan {1}, {1, 5}, dan bilangan ganjil {1, 3, 5, ...} semuanya terbuka di τ₁; sedangkan bilangan genap {2, 4, 6, ...} tidak terbuka (tetapi TERTUTUP karena komplemennya memuat 1!). Latihan: sebutkan 3 himpunan terbuka dan 3 himpunan tertutup di (R, τ₀).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan X harus hingga ataupun tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti utama Bab 4–5 sebelum beralih ke topologi urutan Bab 6–9 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan tak kosong dari himpunan yang memuat p bisa kehilangan elemen p.</p>
  </details>
  <details>
  <summary><h3>B. Basis minimal dan ukuran topologi kolom</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas basis minimal dan ukuran topologi kolom secara presisi dan operasional sesuai ruang lingkup Bab 4: Topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan basis minimal paling ringkas bagi τ_p melalui lingkungan terbuka terkecil U_x.</p>
  <h4>Poin bahasan</h4>
  <p>U_p = {p}; U_x = {p, x} untuk x ≠ p; Ukuran |τ_p| = 1 + 2^{|X| − 1} untuk X hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (X, τ_p), koleksi B_p = {{p, x} : x ∈ X} (di mana {p, p} = {p}) merupakan basis minimal unik bagi τ_p (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk x = p, lingkungan terbuka terkecil adalah {p}. 2. Untuk x ≠ p, setiap himpunan terbuka yang memuat x wajib memuat p, jadi U_x = {p, x}. 3. Nyatakan setiap U ∈ τ_p sebagai ⋃_{x ∈ U} {p, x}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3} dengan p = 1, basis minimalnya adalah {{1}, {1, 2}, {1, 3}} dan total anggotanya 1 + 2² = 5. Pada X = {1, 2, 3, 4}, total anggotanya 1 + 2³ = 9. Latihan: tuliskan basis minimal τ₀ pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan lemma lingkungan terkecil U_x yang berlaku juga pada X tak hingga untuk τ_p!</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori basis Buku 06 Bab 5 dengan topologi kolom (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan {p} saja sudah cukup menjadi basis bagi τ_p.</p>
  </details>
  <details>
  <summary><h3>C. Himpunan tertutup dan penutup (closure) dalam τ_p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas himpunan tertutup dan penutup (closure) dalam τ_p secara presisi dan operasional sesuai ruang lingkup Bab 4: Topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkarakterisasi seluruh himpunan tertutup τ_pᶜ dan menghitung penutup dari sebarang A ⊆ X.</p>
  <h4>Poin bahasan</h4>
  <p>F tertutup ⇔ F = X atau p ∉ F; Jika p ∈ A tak kosong: closure(A) = X!; Jika p ∉ A: closure(A) = A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (X, τ_p), himpunan tertutup adalah X sendiri dan seluruh subset yang TIDAK memuat p; akibatnya titik p padat (dense) di seluruh X karena cl({p}) = X (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil komplemen dari definisi U ∈ τ_p: jika U = ∅ maka F = X; jika p ∈ U maka p ∉ F. 2. Cari himpunan tertutup terkecil yang memuat A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ₀): himpunan tertutup terkecil yang memuat {0} adalah R (karena tak ada F ≠ R yang memuat 0). Jadi {0} sekaligus terbuka DAN padat di R! Sebaliknya {1, 2, 3} tertutup dan tidak terbuka. Latihan: hitung interior dan penutup dari [1, 5] di (R, τ₀).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operasi batas (boundary) secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menjelaskan sifat keterhubungan dan T₀ pada Bab 5 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan tunggal {p} bersifat tertutup di τ_p.</p>
  </details>
  <details>
  <summary><h3>D. Dualitas: topologi titik dikecualikan (excluded point topology)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas dualitas: topologi titik dikecualikan (excluded point topology) secara presisi dan operasional sesuai ruang lingkup Bab 4: Topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan pasangan dual τ^p = {X} ∪ {U ⊆ X : p ∉ U} di mana semua anggota tertutup kecuali ∅ justru wajib memuat p.</p>
  <h4>Poin bahasan</h4>
  <p>τ^p = {X} ∪ {U ⊆ X : p ∉ U}; Komplemen anggota τ_p adalah anggota τ^p!; Ukuran identik 1 + 2^{|X| − 1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi titik dikecualikan τ^p pada X dengan titik p tepat merupakan keluarga himpunan tertutup dari topologi kolom τ_p: (τ_p)ᶜ = τ^p (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi ∅, X ∈ τ^p. 2. Gabungan sembarang himpunan tanpa p tetap tanpa p. 3. Irisan hingga himpunan tanpa p tetap tanpa p. 4. Bandingkan daftar anggota dengan τ_pᶜ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3} dengan p = 1: τ₁ = {∅, {1}, {1, 2}, {1, 3}, X} dan τ¹ = {∅, {2}, {3}, {2, 3}, X}. Keduanya berukuran 5 dan tidak saling homeomorfik! Latihan: cari lingkungan terbuka terkecil U₁, U₂, U₃ pada τ¹.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai cermin pembanding agar definisi τ_p tidak tertukar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari miskonsepsi di Bab 12 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka τ_p dan τ^p adalah ruang topologi yang homeomorfik pada |X| ≥ 3.</p>
  </details>
  <details>
  <summary><h3>E. Pasangan pembanding: topologi kofinit (τ_cf)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pasangan pembanding: topologi kofinit (τ_cf) secara presisi dan operasional sesuai ruang lingkup Bab 4: Topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan topologi kofinit τ_cf = {∅} ∪ {U ⊆ X : X \ U hingga} sebagai contoh klasik kedua yang bukan Hausdorff pada X tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>τ_cf = {∅} ∪ {U ⊆ X : X \ U hingga}; Himpunan tertutup: X dan seluruh himpunan hingga; Pada X hingga: τ_cf = τ_disc.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan tak hingga X, τ_cf adalah topologi T₁ yang bukan Hausdorff: setiap dua himpunan terbuka tak kosong U, V ∈ τ_cf selalu beririsan tak kosong karena X \ (U ∩ V) = (X \ U) ∪ (X \ V) hingga (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji (O1)–(O3) via hukum De Morgan pada komplemen hingga. 2. Bandingkan dengan τ_p: pada τ_cf tidak ada titik khusus p. 3. Cek bahwa setiap titik tunggal {x} tertutup tetapi tidak terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (N, τ_cf), barisan x_n = n konvergen ke SEMUA titik di N sekaligus (setiap U ∈ τ_cf hanya membuang hingga suku dari N!). Latihan: buktikan bahwa pada himpunan hingga X, τ_cf sama persis dengan τ_disc.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kedua konsep (kolom/particular-point dan kofinit) tetap jelas dan tidak tercampur.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan lengkap sifat Bab 5 dan Bab 10 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang T₁ seperti (N, τ_cf) otomatis memiliki limit barisan yang tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sifat topologi kolom</h2></summary>
<p><strong>Catatan:</strong> Menganalisis seluruh sifat topologis utama dari (X, τ_p) dan membandingkannya berdampingan dengan (X, τ_cf): separasi, kekompakan, keterhubungan, kekontinuan, dan metrizabilitas.</p>
  <details>
  <summary><h3>A. Sifat separasi: T₀ tetapi gagal T₁ dan gagal Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sifat separasi: t₀ tetapi gagal t₁ dan gagal hausdorff secara presisi dan operasional sesuai ruang lingkup Bab 5: Sifat topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk |X| ≥ 2, τ_p selalu T₀ namun gagal T₁ (dan otomatis gagal Hausdorff serta tidak metrizabel).</p>
  <h4>Poin bahasan</h4>
  <p>T₀: untuk x ≠ y, {p, x} memisahkan; Gagal T₁: {p} tidak tertutup; Gagal Hausdorff: U ∩ V ⊇ {p} ≠ ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk |X| ≥ 2, ruang kolom (X, τ_p) memenuhi T₀ (karena semua U_x berbeda), tetapi gagal T₁ karena cl({p}) = X ≠ {p} (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk uji T₀: ambil x ≠ y; jika x = p pilih U = {p}, jika keduanya ≠ p pilih U = {p, x}. 2. Untuk menyangkal Hausdorff: tunjukkan setiap U, V ∈ τ_p tak kosong sama-sama memuat p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ₀), titik 0 dan 5 dapat dipisahkan secara T₀ oleh {0} (memuat 0, bukan 5), tetapi tidak ada dua himpunan terbuka saling lepas yang memuat 0 dan 5. Latihan: bandingkan dengan (R, τ_cf) yang bersifat T₁ namun tetap gagal Hausdorff!</p>
  <h4>Batas Cakupan</h4>
  <p>Aksioma separasi lanjut (T₃, T₄) hanya dirujuk bila relevan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan contoh paling bersih pemisahan antara T₀ dan T₁ (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira T₀ otomatis cukup untuk membuat barisan memiliki limit tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Kekompakan: kompak tepat bila X hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kekompakan: kompak tepat bila x hingga secara presisi dan operasional sesuai ruang lingkup Bab 5: Sifat topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pada X tak hingga, liputan terbuka {{p, x} : x ∈ X} tidak memiliki subliput hingga.</p>
  <h4>Poin bahasan</h4>
  <p>X hingga ⇒ selalu kompak; X tak hingga ⇒ TIDAK kompak; Kontras tajam dengan τ_cf (selalu kompak!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang kolom (X, τ_p) kompak jika dan hanya jika X hingga; sebaliknya ruang kofinit (X, τ_cf) SELALU kompak untuk himpunan X sebarang (Munkres, 2000, Bab 3, §26).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk τ_p tak hingga: gunakan liputan terbuka C = {{p, x} : x ∈ X}; tiap anggota hanya menambah satu titik baru x, jadi tak mungkin ada subliput hingga. 2. Untuk τ_cf: ambil satu anggota U₀ ≠ ∅; sisanya X \ U₀ hingga sehingga cukup ditutupi hingga anggota lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (N, τ₁), liputan {{1, 2}, {1, 3}, {1, 4}, ...} menutupi N tetapi subliput mana pun yang berhingga akan meninggalkan tak hingga bilangan asli! Latihan: ulangi argumen serupa untuk (R, τ_cf) guna membuktikan ia kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti langsung memakai definisi liputan terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembeda utama antara τ_p dan τ_cf pada tabel Bab 11 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua ruang non-Hausdorff pasti kompak (dibantah oleh τ_p pada N!).</p>
  </details>
  <details>
  <summary><h3>C. Keterhubungan dan keterhubungan lintasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas keterhubungan dan keterhubungan lintasan secara presisi dan operasional sesuai ruang lingkup Bab 5: Sifat topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa (X, τ_p) selalu terhubung (bahkan terhubung lintasan!) karena tidak pernah memiliki himpunan klopen non-trivial.</p>
  <h4>Poin bahasan</h4>
  <p>Tak ada klopen selain ∅ dan X; Jika X = U ∪ V terbuka tak kosong, p ∈ U ∩ V; Terhubung lintasan lewat γ(t) = x (t < 1), p (t = 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang kolom (X, τ_p) selalu terhubung sekaligus terhubung lintasan (path-connected): lintasan γ : [0, 1] → (X, τ_p) dengan γ(t) = x untuk t ∈ [0, 1) dan γ(1) = p bersifat kontinu (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk terhubung: andaikan X = U ∪ V saling lepas terbuka tak kosong; keduanya harus memuat p, kontradiksi! 2. Untuk lintasan kontinu: prapeta setiap U ∈ τ_p yang memuat p selalu memuat 1 dan bersifat terbuka di [0, 1] (yaitu {1} atau seluruh [0, 1] bila x ∈ U!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai catatan penting: memilih γ(t) = x untuk t ∈ [0, 1) dan γ(1) = p gagal karena γ⁻¹({p}) = {1} tidak terbuka di [0, 1]; lintasan yang benar adalah γ(t) = p untuk t ∈ (0, 1) dengan γ(0) = x dan γ(1) = y. Cek: prapeta U berisi p memuat (0, 1) ditambah {0} jika x ∈ U ditambah {1} jika y ∈ U, yang SEMUANYA terbuka di [0, 1]! Latihan: cek keterbukaan prapeta dari U = {p, x} di bawah lintasan γ yang benar tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi prapeta lintasan dilakukan dengan teliti untuk menghindari kesalahan umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan fenomena menakjubkan: ruang hingga pun bisa terhubung lintasan! (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang hingga (selain |X| ≤ 1) tidak mungkin terhubung lintasan.</p>
  </details>
  <details>
  <summary><h3>D. Barisan konvergen dan kekontinuan pada τ_p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas barisan konvergen dan kekontinuan pada τ_p secara presisi dan operasional sesuai ruang lingkup Bab 5: Sifat topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kapan barisan konvergen ke p versus ke titik x ≠ p, serta syarat kekontinuan f : (X, τ_p) → (Y, τ_q).</p>
  <h4>Poin bahasan</h4>
  <p>x_n → p ⇔ x_n = p untuk semua n besar; x_n → x (x ≠ p) ⇔ x_n ∈ {p, x} untuk semua n besar; f : (X, τ_p) → (Y, τ_q) kontinu bila f(p) = q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (X, τ_p), barisan konstan x_n = p konvergen ke SEMUA titik di X sekaligus, sedangkan barisan x_n = x (x ≠ p) hanya konvergen ke x (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji barisan terhadap basis minimal {{p}} di p dan {{p, x}} di x ≠ p. 2. Untuk kekontinuan f : (X, τ_p) → (Y, τ_q), cek prapeta {q}: ia harus memuat p (atau kosong).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika f : (R, τ₀) → (R, τ₀) adalah f(x) = x², maka f(0) = 0; prapeta setiap U yang memuat 0 selalu memuat 0 (sehingga terbuka di τ₀). Jadi f kontinu! Sebaliknya g(x) = x + 1 tidak kontinu karena g⁻¹({0}) = {−1} tidak memuat 0. Latihan: uji kekontinuan h(x) = sin(x) pada (R, τ₀).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi ke jaring (net).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi ruang non-Hausdorff sebelum masuk ke topologi urutan (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap translasi sederhana g(x) = x + 1 selalu kontinu pada setiap topologi di R.</p>
  </details>
  <details>
  <summary><h3>E. Keterhitung-pertama dan keterhitung-kedua pada τ_p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas keterhitung-pertama dan keterhitung-kedua pada τ_p secara presisi dan operasional sesuai ruang lingkup Bab 5: Sifat topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa τ_p selalu first-countable untuk semua X, tetapi second-countable tepat bila X terhitung.</p>
  <h4>Poin bahasan</h4>
  <p>Basis lokal di p: {{p}}; Basis lokal di x ≠ p: {{p, x}}; Second-countable ⇔ |X| ≤ ℵ₀.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang kolom (X, τ_p) selalu first-countable (setiap titik memiliki basis lokal berukuran 1!), dan second-countable jika dan hanya jika X terhitung (Willard, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat basis lokal minimal tiap titik berukuran 1. 2. Untuk global, perhatikan setiap basis wajib memuat himpunan yang mengandung x tetapi bukan anggota lain selain p, sehingga |B| ≥ |X|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ₀), setiap titik memiliki tepat satu himpunan terbuka terkecil, namun tidak ada basis global terhitung karena |R| = c. Latihan: bandingkan sifat first-countable (R, τ₀) vs (R, τ_cf).</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan: (R, τ_cf) justru TIDAK first-countable!</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan sifat pada Bab 11 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran basis lokal 1 otomatis menjamin keberadaan basis global terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Topologi baku pada garis bilangan</h2></summary>
<p><strong>Catatan:</strong> Meninjau ulang topologi baku τ_R pada R dari sudut pandang topologi murni (bukan metrik): sinar terbuka sebagai subbasis, selang terbuka sebagai basis, serta sifat keterbukaan.</p>
  <details>
  <summary><h3>A. Sinar terbuka sebagai subbasis alami garis bilangan R</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sinar terbuka sebagai subbasis alami garis bilangan r secara presisi dan operasional sesuai ruang lingkup Bab 6: Topologi baku pada garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun topologi baku R langsung dari relasi urutan < menggunakan sinar (−∞, b) dan (a, ∞) tanpa menyebut nilai mutlak |x − y|.</p>
  <h4>Poin bahasan</h4>
  <p>Sinar bawah (−∞, b) = {x ∈ R : x &lt; b}; Sinar atas (a, ∞) = {x ∈ R : x &gt; a}; Irisan menghasilkan selang terbuka (a, b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subbasis S_R = {(−∞, b) : b ∈ R} ∪ {(a, ∞) : a ∈ R} menghasilkan basis B_R = {(a, b) : a &lt; b} yang tepat membangun topologi baku τ_R (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan sinar kiri dan kanan. 2. Bentuk irisan dua sinar berlawanan (−∞, b) ∩ (a, ∞) = (a, b). 3. Pastikan tak ada nilai mutlak yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selang (π, e+1) diperoleh sebagai irisan sinar (π, ∞) ∩ (−∞, e+1). Latihan: tunjukkan mengapa koleksi semua sinar atas saja {(a, ∞) : a ∈ R} tidak cukup membangun τ_R (melainkan membangun topologi urutan kanan).</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi via metrik Euclidean sudah tuntas di Buku 05 dan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus menuju topologi urutan umum pada Bab 7 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinar tertutup [a, ∞) membentuk subbasis yang sama dengan (a, ∞).</p>
  </details>
  <details>
  <summary><h3>B. Struktur himpunan terbuka pada R baku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas struktur himpunan terbuka pada r baku secara presisi dan operasional sesuai ruang lingkup Bab 6: Topologi baku pada garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengulas teorema struktur klasik: setiap himpunan terbuka tak kosong di R adalah gabungan terhitung dari selang terbuka saling lepas.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen selang terbuka maksimal; Keterhitungan karena kepadatan Q; Tidak berlaku sama di R².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap himpunan terbuka U ⊆ R dapat dinyatakan secara unik sebagai gabungan paling banyak terhitung dari selang terbuka saling lepas (a_i, b_i) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk tiap x ∈ U, definisikan I_x sebagai gabungan semua selang terbuka memuat x di dalam U. 2. Buktikan I_x selang terbuka. 3. Pilih satu bilangan rasional di tiap I_x yang berbeda untuk membuktikan jumlahnya terhitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan R \ {1/n : n ∈ N} \ {0} terbuka di R dan terurai menjadi (−∞, 0) ∪ (1, ∞) ∪ ⋃_{n=1}^∞ (1/(n+1), 1/n). Latihan: uraikan R \ Z menjadi gabungan selang terbuka saling lepas.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti ini spesifik untuk dimensi satu (R).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa selang terbuka memegang peran istimewa pada Bab 8 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap himpunan terbuka di R merupakan gabungan HINGGA selang terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Peran kepadatan Q dan basis terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peran kepadatan q dan basis terhitung secara presisi dan operasional sesuai ruang lingkup Bab 6: Topologi baku pada garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa basis selang berujung rasional {(p, q) : p, q ∈ Q, p &lt; q} membuktikan R second-countable sekaligus separable.</p>
  <h4>Poin bahasan</h4>
  <p>Kepadatan Q di R; Basis terhitung B_Q; Akibat: Lindelöf & separable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koleksi B_Q = {(p, q) : p, q ∈ Q, p &lt; q} adalah basis terhitung bagi topologi baku R (Willard, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sebarang selang (a, b) dan x ∈ (a, b). 2. Gunakan kepadatan Q untuk memilih p ∈ Q dengan a &lt; p &lt; x dan q ∈ Q dengan x &lt; q &lt; b. 3. Simpulkan x ∈ (p, q) ⊆ (a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selang (√2, √3) memuat (1.5, 1.7) dengan ujung rasional di sekitar x = 1.6. Latihan: tunjukkan apakah koleksi semua selang (p, q) dengan p, q ∈ Z (bilangan bulat) membentuk basis bagi R baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan dengan R_l (Sorgenfrey) yang tidak second-countable sudah dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan R baku dengan ruang terurut umum yang belum tentu separable pada Bab 7–8 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan Q sendiri terbuka di R baku (padahal interior Q kosong!).</p>
  </details>
  <details>
  <summary><h3>D. Sifat pemisahan, keterhubungan, dan kekompakan lokal pada R</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sifat pemisahan, keterhubungan, dan kekompakan lokal pada r secara presisi dan operasional sesuai ruang lingkup Bab 6: Topologi baku pada garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum profil lengkap R baku sebagai patokan utama pembanding pada tabel Bab 11.</p>
  <h4>Poin bahasan</h4>
  <p>Hausdorff, T₃, T₄, metrizabel; Terhubung dan terhubung lintasan; Tidak kompak, tetapi setiap [a, b] kompak (Heine–Borel).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang R baku bersifat Hausdorff, metrizabel, terhubung, tidak kompak, dan setiap selang tertutup berbatas [a, b] kompak (Munkres, 2000, Bab 3, §27).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat sifat global (tidak kompak, terhubung). 2. Catat sifat lokal (basis lokal terhitung, kompak lokal). 3. Jadikan baris acuan pada perbandingan Bab 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan [0, 1] kompak di R baku tetapi (0, 1) tidak kompak (liputan {(1/n, 1) : n ≥ 2} tidak punya subliput hingga). Latihan: berikan contoh liputan terbuka untuk [0, ∞) tanpa subliput hingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Heine–Borel merujuk ke Analisis Riil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar pembanding langsung bagi topologi urutan umum pada Bab 7–9 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selang setengah terbuka [0, 1) bersifat kompak karena berbatas.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan R baku dengan R_l dan R_cf</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan r baku dengan r_l dan r_cf secara presisi dan operasional sesuai ruang lingkup Bab 6: Topologi baku pada garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat posisi R baku secara jernih di tengah rantai inklusi τ_ind ⊂ τ_cf ⊂ τ_R ⊂ τ_l ⊂ τ_disc.</p>
  <h4>Poin bahasan</h4>
  <p>τ_cf ⊂ τ_R (ketat); τ_R ⊂ τ_l (ketat); Sifat yang berubah pada tiap langkah inklusi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di antara topologi utama pada R berlaku rantai inklusi ketat τ_ind ⊂ τ_cf ⊂ τ_R ⊂ τ_l ⊂ τ_disc (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buktikan setiap langkah inklusi dengan menunjukkan basis kiri termuat di topologi kanan. 2. Berikan satu himpunan saksi untuk membuktikan setiap inklusi bersifat ketat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saksi inklusi ketat: {0} ∈ τ_disc \ τ_l; [0, 1) ∈ τ_l \ τ_R; (0, 1) ∈ τ_R \ τ_cf; R \ {0} ∈ τ_cf \ τ_ind. Latihan: di manakah posisi τ₀ (topologi kolom di 0) relatif terhadap rantai inklusi ini?</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: τ₀ tidak sebanding dengan τ_cf, τ_R, maupun τ_l!</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 06 Bab 4 & 11 dengan Buku 07 Bab 2–6 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira τ_p selalu lebih kasar dari τ_R (salah, karena {0} ∈ τ₀ \ τ_R!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Topologi urutan pada himpunan terurut</h2></summary>
<p><strong>Catatan:</strong> Menggeneralisasi konstruksi sinar terbuka dari R ke sebarang himpunan terurut total (X, &lt;) sehingga mencakup Z, Q, bidang leksikografi R²_lex, dan ordinal kecil.</p>
  <details>
  <summary><h3>A. Definisi himpunan terurut total (linearly ordered set)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi himpunan terurut total (linearly ordered set) secara presisi dan operasional sesuai ruang lingkup Bab 7: Topologi urutan pada himpunan terurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengulas singkat empat sifat urutan total ketat (&lt;) yang diperlukan untuk membangun topologi urutan.</p>
  <h4>Poin bahasan</h4>
  <p>Irefleksif, transitif, trikotomi (x &lt; y, x = y, atau y &lt; x); Contoh: N, Z, Q, R, [0, 1], R² leksikografi; Tidak memakai urutan parsial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi urutan total &lt; pada X memicu definisi topologi urutan (order topology) tanpa memerlukan struktur aljabar maupun metrik (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan setiap dua elemen berbeda x, y ∈ X dapat dibandingkan (x &lt; y atau y &lt; x). 2. Periksa transitivitas. 3. Definisikan selang terbuka (a, b) = {x ∈ X : a &lt; x &lt; b}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R², urutan leksikografi (a, b) &lt;_lex (c, d) ⇔ a &lt; c, atau (a = c dan b &lt; d) adalah urutan total! Sebaliknya urutan titik-demi-titik (a ≤ c dan b ≤ d) hanya parsial sehingga bukan basis topologi urutan standar. Latihan: urutkan (1, 5), (2, −100), dan (1, 3) secara leksikografi.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori relasi dan urutan parsial lengkap adalah milik cabang Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan formal bagi selang basis Bab 8 dan titik ujung Bab 9 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membentuk topologi urutan dari relasi urutan parsial tanpa menyatakan perbedaan.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal topologi urutan melalui basis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi formal topologi urutan melalui basis secara presisi dan operasional sesuai ruang lingkup Bab 7: Topologi urutan pada himpunan terurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tiga jenis anggota basis B_ord untuk (X, &lt;) dengan |X| ≥ 2: selang terbuka, sinar atas dari minimum, dan sinar bawah dari maksimum.</p>
  <h4>Poin bahasan</h4>
  <p>(a, b) = {x : a &lt; x &lt; b}; [a₀, b) jika a₀ elemen terkecil X; (a, b₀] jika b₀ elemen terbesar X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi urutan τ_ord pada (X, &lt;) (|X| ≥ 2) adalah topologi yang dibangun oleh basis semua selang (a, b), semua [a₀, b) bila X punya minimum a₀, dan semua (a, b₀] bila X punya maksimum b₀ (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah X memiliki minimum a₀ atau maksimum b₀. 2. Masukkan seluruh (a, b) tak kosong. 3. Masukkan [a₀, b) jika a₀ ada, dan (a, b₀] jika b₀ ada. 4. Verifikasi (B1) dan (B2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1] dengan urutan baku: minimum a₀ = 0 dan maksimum b₀ = 1 ada! Jadi [0, 0.5) dan (0.7, 1] termasuk anggota basis topologi urutan pada [0, 1]. Latihan: tuliskan ketiga jenis anggota basis pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian penanganan titik ujung dibahas mendalam pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar konstruksi untuk semua contoh Bab 7–9 dan Bab 18 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan [a₀, b) dan (a, b₀] sehingga titik ujung gagal tercakup oleh basis (gagal B1!).</p>
  </details>
  <details>
  <summary><h3>C. Subbasis sinar terbuka pada topologi urutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas subbasis sinar terbuka pada topologi urutan secara presisi dan operasional sesuai ruang lingkup Bab 7: Topologi urutan pada himpunan terurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kesetaraan antara basis tiga-tipe di atas dengan subbasis seragam S_ord = {(−∞, b), (a, ∞) : a, b ∈ X}.</p>
  <h4>Poin bahasan</h4>
  <p>Sinar bawah {x : x &lt; b}; Sinar atas {x : x &gt; a}; Irisan otomatis menghasilkan [a₀, b) dan (a, b₀]!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subbasis S_ord = {{x ∈ X : x &lt; b} : b ∈ X} ∪ {{x ∈ X : x &gt; a} : a ∈ X} selalu membangun tepat topologi urutan τ_ord pada setiap (X, &lt;) dengan |X| ≥ 2 (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Irisan sinar kiri {x &lt; b} dengan irisan kosong X otomatis menghasilkan [a₀, b) bila a₀ elemen terkecil! 2. Irisan {x &gt; a} dan {x &lt; b} menghasilkan (a, b). 3. Simpulkan τ(S_ord) = τ(B_ord).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [0, 1], sinar {x ∈ [0, 1] : x &lt; 0.5} sudah persis sama dengan [0, 0.5) tanpa kasus khusus! Latihan: periksa apakah {x ∈ Z : x &gt; 0} ∩ {x ∈ Z : x &lt; 2} = {1} terbuka pada (Z, &lt;).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghasilkan rumus lebih bersih daripada daftar tiga kasus basis.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung konsep subbasis dari Buku 06 Bab 8–9 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinar {x &lt; b} pada [0, 1] tidak memuat titik 0.</p>
  </details>
  <details>
  <summary><h3>D. Topologi urutan pada N, Z, dan Q</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi urutan pada n, z, dan q secara presisi dan operasional sesuai ruang lingkup Bab 7: Topologi urutan pada himpunan terurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis hasil mengejutkan bahwa τ_ord pada N dan Z adalah topologi diskrit, sedangkan pada Q sama dengan topologi subruang dari R.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi urutan pada N bersifat diskrit; topologi urutan pada Z bersifat diskrit; topologi urutan pada Q sama dengan subruang R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (Z, &lt;), setiap titik tunggal {n} = (n − 1, n + 1) terbuka sehingga τ_ord(Z) = τ_disc; demikian pula {1} = [1, 2) terbuka pada N sehingga τ_ord(N) = τ_disc (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk setiap n ∈ Z, bentuk selang terbuka (n − 1, n + 1). 2. Periksa elemen bulat di antaranya (hanya n!). 3. Simpulkan {n} terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q, antara dua bilangan rasional selalu ada bilangan rasional lain (kepadatan Q), sehingga tidak ada titik tunggal yang menjadi selang terbuka (a, b) — tidak diskrit! Latihan: buktikan bahwa pada X = [0, 1) ∪ {2} dengan urutan baku, titik {2} bersifat terisolasi (terbuka!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum topologi subruang vs topologi urutan berada di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi untuk Bab 16 dan studi kasus himpunan hingga Bab 18 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua himpunan terurut tak hingga menghasilkan topologi non-diskrit.</p>
  </details>
  <details>
  <summary><h3>E. Bidang terurut leksikografi (R × R, &lt;_lex)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas bidang terurut leksikografi (r × r, &lt;_lex) secara presisi dan operasional sesuai ruang lingkup Bab 7: Topologi urutan pada himpunan terurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun salah satu contoh paling memukau dalam topologi: persegi/bidang dengan urutan kamus.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan leksikografi: (x₁, y₁) &lt; (x₂, y₂); Bentuk selang terbuka: segmen vertikal!; Tidak separable / tidak second-countable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang leksikografi (R², &lt;_lex), selang terbuka ((a, b), (a, c)) dengan b &lt; c adalah segmen vertikal {a} × (b, c), sehingga topologi urutan ini jauh lebih halus dari R² baku (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dua titik berbeda. 2. Jika absis sama (x₁ = x₂), selang di antaranya hanya segmen garis vertikal {x₁} × (y₁, y₂). 3. Jika absis berbeda, selang memuat ujung vertikal atas/bawah plus seluruh garis vertikal di antara x₁ dan x₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena setiap garis vertikal {x} × (0, 1) adalah himpunan terbuka saling lepas (tak terhitung banyaknya!), bidang leksikografi R²_lex TIDAK memiliki himpunan padat terhitung (bukan separable) dan TIDAK second-countable! Latihan: gambarkan selang terbuka ((0, 0), (1, 2)) pada bidang leksikografi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bujur sangkar terurut [0, 1] × [0, 1] secara panjang (cukup disinggung sebagai pembanding kekompakan).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan bahasa topologi urutan dalam menciptakan ruang tak biasa (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Membayangkan selang terbuka pada R²_lex berbentuk persegi panjang terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Selang sebagai basis urutan</h2></summary>
<p><strong>Catatan:</strong> Memverifikasi keabsahan (B1) dan (B2) untuk keluarga selang B_ord pada himpunan terurut total serta melihat peran elemen berurutan langsung (successor/predecessor).</p>
  <details>
  <summary><h3>A. Bukti lengkap bahwa B_ord memenuhi (B1) dan (B2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas bukti lengkap bahwa b_ord memenuhi (b1) dan (b2) secara presisi dan operasional sesuai ruang lingkup Bab 8: Selang sebagai basis urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa keluarga tiga-tipe selang pada (X, &lt;) selalu merupakan basis sah.</p>
  <h4>Poin bahasan</h4>
  <p>Uji (B1) memakai syarat |X| ≥ 2; Uji (B2): irisan dua selang selalu berupa selang sejenis; Trik titik minimum/maksimum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang dua selang terbuka I₁, I₂ ∈ B_ord pada himpunan terurut total (X, &lt;), irisan I₁ ∩ I₂ bila tak kosong kembali berbentuk selang (max ujung kiri, min ujung kanan) ∈ B_ord (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk (B1): ambil x ∈ X; karena |X| ≥ 2, ada y ≠ x; jika x &lt; y dan x minimum maka x ∈ [x, y), dll. 2. Untuk (B2): periksa semua 4 kombinasi ujung kiri/kanan (termasuk [a₀, b) dan (a, b₀]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1], [0, 0.6) ∩ (0.2, 1] = (0.2, 0.6) ∈ B_ord; [0, 0.6) ∩ [0, 0.4) = [0, 0.4) ∈ B_ord. Latihan: tuliskan bukti (B1) untuk kasus di mana x bukan elemen minimum dan bukan elemen maksimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku umum untuk setiap himpunan terurut total (termasuk himpunan tak terhitung).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konstruksi Bab 7 dengan bukti penuh sesuai standar Matematika (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat |X| ≥ 2 pada pembuktian (B1).</p>
  </details>
  <details>
  <summary><h3>B. Topologi urutan selalu bersifat Hausdorff (T₂)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi urutan selalu bersifat hausdorff (t₂) secara presisi dan operasional sesuai ruang lingkup Bab 8: Selang sebagai basis urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema penting bahwa setiap ruang terurut (X, τ_ord) otomatis memenuhi aksioma Hausdorff!</p>
  <h4>Poin bahasan</h4>
  <p>Dua kasus: ada titik c di antara x &lt; y, atau tidak ada; Kasus padat: (−∞, c) dan (c, ∞); Kasus berurutan langsung: (−∞, y) dan (x, ∞).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap topologi urutan (X, τ_ord) adalah ruang Hausdorff: jika x &lt; y dan terdapat c dengan x &lt; c &lt; y, maka {t : t &lt; c} dan {t : t &gt; c} memisahkan; jika tidak ada c di antara x dan y, maka {t : t &lt; y} dan {t : t &gt; x} saling lepas dan memisahkan x dari y (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanpa mengurangi keumuman, asumsikan x &lt; y. 2. Cek apakah selang (x, y) tak kosong. 3. Jika tak kosong, pilih c ∈ (x, y). 4. Jika kosong, pakai sinar terbuka yang dibatasi x dan y sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [0, 1] ∪ [2, 3], titik 1 dan 2 tidak memiliki titik di antaranya; namun {t : t &lt; 2} = [0, 1] dan {t : t &gt; 1} = [2, 3] keduanya terbuka dan saling lepas! Latihan: periksa pemisahan titik x = 1/3 dan y = 1/2 di (Q, &lt;).</p>
  <h4>Batas Cakupan</h4>
  <p>Lebih jauh lagi setiap ruang terurut bersifat normal (T₄), namun pembuktiannya di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa topologi kolom (non-Hausdorff) tak mungkin berupa topologi urutan! (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan kasus 'tidak ada titik c di antara x dan y' sehingga bukti gagal pada Z dan N.</p>
  </details>
  <details>
  <summary><h3>C. Kapan satu selang (a, b) menjadi titik tunggal atau kosong</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kapan satu selang (a, b) menjadi titik tunggal atau kosong secara presisi dan operasional sesuai ruang lingkup Bab 8: Selang sebagai basis urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis efek keberadaan pasangan loncatan (gap/successor) terhadap keterbukaan titik tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Selang kosong: tak ada elemen di antara a dan b; Selang tunggal {x}: x punya predecessor langsung a dan successor langsung b; Akibat pada kekontinuan dan keterhubungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik x ∈ X adalah titik terisolasi dalam (X, τ_ord) tepat bila x memiliki elemen langsung sebelumnya dan sesudahnya (atau merupakan min dengan successor langsung, atau max dengan predecessor langsung) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah selang (a, b) hanya memuat x. 2. Bila ya, {x} terbuka (titik terisolasi). 3. Bila tak ada pasangan demikian, x bukan titik terisolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {0, 1} × [0, 1] dengan urutan baku di R, titik (0, 1) tidak punya successor langsung (karena ia batas kiri dari loncatan ke (1, 0)!), jadi (0, 1) bukan titik terisolasi. Latihan: cari semua titik terisolasi pada X = {1, 2, 3} ∪ (4, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis khusus titik ujung dilakukan lebih dalam pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar klasifikasi himpunan hingga di Bab 18 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selang (a, b) dengan a &lt; b selalu tak kosong.</p>
  </details>
  <details>
  <summary><h3>D. Selang setengah terbuka [a, b) vs topologi urutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas selang setengah terbuka [a, b) vs topologi urutan secara presisi dan operasional sesuai ruang lingkup Bab 8: Selang sebagai basis urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan topologi batas bawah (Sorgenfrey R_l) dari topologi urutan τ_ord pada R maupun pada [0, 1].</p>
  <h4>Poin bahasan</h4>
  <p>R_l memakai SEMUA [a, b); τ_ord pada [0, 1] hanya memakai [0, b) di ujung kiri; R_l BUKAN topologi urutan pada urutan baku R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R, topologi Sorgenfrey R_l bukan topologi urutan dari (R, &lt;) karena {x : x &lt; 0} tidak klopen di R baku, sedangkan setiap [a, b) terbuka di R_l (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan mana titik yang boleh menjadi ujung kiri tertutup [a, b). 2. Di τ_ord, hanya elemen minimum global a₀ yang boleh. 3. Di R_l, SEMUA titik a ∈ R boleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ_ord), [0, 1) tidak terbuka. Pada (R, R_l), [0, 1) terbuka. Namun pada ([0, 1], τ_ord), [0, 1) terbuka karena 0 adalah elemen minimum global! Latihan: periksa apakah (0, 1] terbuka pada ([0, 1], τ_ord).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembedaan tegas mencegah kerancuan antara Buku 06 (Sorgenfrey) dan Buku 07 (Urutan).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung dengan kesalahan umum Bab 12 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan [a, b) selalu masuk basis topologi urutan hanya karena melihat [a₀, b).</p>
  </details>
  <details>
  <summary><h3>E. Topologi sinar (sinar bawah atau sinar atas saja)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi sinar (sinar bawah atau sinar atas saja) secara presisi dan operasional sesuai ruang lingkup Bab 8: Selang sebagai basis urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenal dua sub-keluarga sepihak: topologi sinar kanan {(a, ∞)} dan sinar kiri {(−∞, b)} sebagai versi kasar dari τ_ord.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi sinar kanan: τ_+ = {∅, R} ∪ {(a, ∞) : a ∈ R}; Topologi sinar kiri: τ_− = {∅, R} ∪ {(−∞, b) : b ∈ R}; Supremum τ_+ ∨ τ_− = τ_ord.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R, topologi sinar kanan τ_+ = {∅, R} ∪ {(a, ∞) : a ∈ R} memenuhi ketiga aksioma topologi (karena gabungan tak terbatas dapat menjadi R, sedangkan irisan hingga selalu sinar terbesar), bersifat T₀ tetapi gagal T₁ (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi (O1)–(O3) pada τ_+. 2. Periksa bahwa setiap x ≠ y dipisahkan secara T₀ oleh salah satu sinar. 3. Bentuk supremum τ_+ ∨ τ_− untuk memperoleh kembali τ_R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ_+), himpunan tertutup terkecil yang memuat {0} adalah (−∞, 0]. Jadi {0} tidak tertutup (gagal T₁!). Barisan x_n = 100 konvergen ke 0, −1, dan 50 sekaligus! Latihan: buktikan τ_+ tidak sebanding dengan τ_−.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sebarang himpunan terurut total.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana menggabungkan dua subbasis sederhana melahirkan ruang Hausdorff τ_ord (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan tak hingga ⋃_{n=1}^∞ (−n, ∞) menghasilkan sinar baru (padahal menghasilkan R!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Urutan dan titik ujung</h2></summary>
<p><strong>Catatan:</strong> Membedah perilaku khusus elemen minimum a₀ dan elemen maksimum b₀ — termasuk batas atas terkecil (supremum) — terhadap keterbukaan dan kekompakan.</p>
  <details>
  <summary><h3>A. Peran elemen terkecil a₀ dan elemen terbesar b₀</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peran elemen terkecil a₀ dan elemen terbesar b₀ secara presisi dan operasional sesuai ruang lingkup Bab 9: Urutan dan titik ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis himpunan basis khusus [a₀, b) dan (a, b₀] serta apa yang terjadi bila salah satu atau keduanya tidak ada.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak ada ujung: R dan (0, 1); Hanya ujung kiri: [0, ∞) dan N; Kedua ujung ada: [0, 1] dan {1, ..., n}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis topologi urutan pada (X, &lt;) memuat anggota [a₀, b) tepat jika a₀ = min(X) ada, dan memuat (a, b₀] tepat jika b₀ = max(X) ada (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari apakah ada a₀ ∈ X dengan a₀ ≤ x ∀x ∈ X. 2. Cari apakah ada b₀ ∈ X dengan x ≤ b₀ ∀x ∈ X. 3. Tambahkan keluarga selang setengah terbuka yang sesuai ke basis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [0, 1), hanya ujung kiri 0 yang ada (sehingga [0, b) masuk basis, namun tak ada (a, 1]). Pada X = (0, 1], hanya ujung kanan 1 yang ada (sehingga (a, 1] masuk basis). Latihan: tentukan semua jenis anggota basis pada X = (0, 1) ∪ {2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan X berbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung untuk analisis topologi himpunan hingga Bab 18 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira supremum himpunan yang tidak masuk X (seperti 1 pada [0, 1)) ikut membuat basis (a, 1].</p>
  </details>
  <details>
  <summary><h3>B. Celah (gap) dan sifat urutan kontinu (linear continuum)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas celah (gap) dan sifat urutan kontinu (linear continuum) secara presisi dan operasional sesuai ruang lingkup Bab 9: Urutan dan titik ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat syarat agar suatu himpunan terurut (X, τ_ord) menjadi terhubung: tidak boleh ada loncatan maupun celah.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat batas atas terkecil (LUB); Sifat kepadatan urutan (∀x &lt; y, ∃z : x &lt; z &lt; y); Contoh terhubung: R, [0, 1], R²_lex? Cek!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu himpunan terurut total L (|L| ≥ 2) adalah linear continuum bila memiliki sifat LUB dan kepadatan urutan; setiap linear continuum selalu terhubung pada τ_ord (Munkres, 2000, Bab 3, §24).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji sifat kepadatan: ambil x &lt; y, cari z di antaranya. 2. Uji sifat LUB: setiap subset tak kosong berbatas atas punya supremum di L. 3. Bila keduanya terpenuhi, simpulkan L terhubung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan Q padat tetapi gagal LUB (celah di √2), sehingga Q terputus. Himpunan Z memenuhi LUB tetapi gagal kepadatan (loncatan antar bulat), sehingga Z terputus. R memenuhi keduanya sehingga terhubung! Latihan: periksa apakah bujur sangkar leksikografi [0, 1] × [0, 1] merupakan linear continuum.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap teorema keterhubungan linear continuum dirujuk ke Munkres §24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tajam perbedaan antara (Q, &lt;), (Z, &lt;), dan (R, &lt;) (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat kepadatan urutan saja (seperti pada Q) sudah cukup menjamin ruang terhubung.</p>
  </details>
  <details>
  <summary><h3>C. Selang tertutup berbatas [a, b] sebagai calon ruang kompak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas selang tertutup berbatas [a, b] sebagai calon ruang kompak secara presisi dan operasional sesuai ruang lingkup Bab 9: Urutan dan titik ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis hubungan antara sifat LUB dan kekompakan setiap selang tertutup [a, b] dalam (X, τ_ord).</p>
  <h4>Poin bahasan</h4>
  <p>Sifat LUB ⇒ [a, b] kompak; Celah di Q menyebabkan [0, 2] ∩ Q tidak kompak; Contoh loncatan pada N tetap kompak di [1, n].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang terurut (X, τ_ord), setiap selang tertutup berbatas [a, b] kompak jika dan hanya jika [a, b] memiliki sifat batas atas terkecil (LUB) (Munkres, 2000, Bab 3, §27).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah setiap himpunan bagian tak kosong dari [a, b] memiliki supremum di dalam [a, b]. 2. Jika ada celah (misal √2 di Q), bangun liputan terbuka yang 'membidik' celah tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q, selang [0, 2] ∩ Q tidak kompak karena liputan terbuka {(−∞, √2 − 1/n) : n ≥ 1} ∪ {(√2 + 1/n, ∞) : n ≥ 1} menutupi seluruh [0, 2] ∩ Q namun tidak memiliki subliput hingga! Latihan: periksa apakah [0, 1] × [0, 1] leksikografi kompak (petunjuk: ya, ia linear continuum dengan min dan max!).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat karakterisasi, bukan bukti penuh panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan perilaku Q dan R secara tajam pada ruang terurut (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira [0, 2] ∩ Q kompak karena berada di dalam [0, 2] yang berbatas.</p>
  </details>
  <details>
  <summary><h3>D. Konvergensi barisan monoton menuju supremum atau infimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konvergensi barisan monoton menuju supremum atau infimum secara presisi dan operasional sesuai ruang lingkup Bab 9: Urutan dan titik ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana barisan naik berbatas atas di (X, τ_ord) konvergen ke supremumnya.</p>
  <h4>Poin bahasan</h4>
  <p>x₁ ≤ x₂ ≤ ... ≤ M; sup {x_n} = s ada ⇒ x_n → s di τ_ord; Contoh ketika s bukan titik batas dari bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (x_n) adalah barisan naik lemah dalam (X, τ_ord) dan s = sup{x_n : n ∈ N} ada di X, maka x_n → s dalam topologi urutan (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil lingkungan terbuka basis U memuat s. 2. Karena U memuat selang (a, s] atau (a, b) dengan a &lt; s, definisi supremum menjamin ada x_N &gt; a. 3. Karena (x_n) naik, semua x_n (n ≥ N) memenuhi a &lt; x_N ≤ x_n ≤ s, sehingga x_n ∈ U.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ_ord), x_n = 1 − 1/n naik dan sup = 1, jadi x_n → 1. Pada [0, 1) ∪ {2}, x_n = 1 − 1/n naik dan berbatas atas oleh 2, tetapi TIDAK punya supremum di dalam ruang tersebut (sup = 2? Bukan, 1.5 juga batas atas; tidak ada batas atas terkecil di dalam ruang!). Latihan: buktikan barisan turun x_n = 1/n konvergen ke min = 0 pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jaring monoton tak terhitung.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi kalkulus barisan monoton dengan bahasa topologi urutan (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap barisan naik yang memiliki batas atas pasti memiliki supremum di ruang terurut sebarang.</p>
  </details>
  <details>
  <summary><h3>E. Kasus titik ujung dalam topologi subruang vs topologi urutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kasus titik ujung dalam topologi subruang vs topologi urutan secara presisi dan operasional sesuai ruang lingkup Bab 9: Urutan dan titik ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh peringatan terkenal bahwa topologi subruang pada A ⊆ X kadang berbeda dari topologi urutan pada (A, &lt;).</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: A = [0, 1) ∪ {2} ⊆ R; Pada subruang R: {2} terbuka = (1.5, 2.5) ∩ A; Pada urutan A: {2} = (1.5, ∞)??? Cek: {2} = (0.5, 2] terbuka? Ya!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada A = [0, 1) ∪ {2} ⊆ R, topologi subruang dari R dan topologi urutan dari (A, &lt;) berbeda secara tegas di titik 2 (Munkres, 2000, Bab 2, §16).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil A = [0, 1) ∪ {2}; cek bahwa pada urutan A, untuk setiap a ∈ [0, 1), himpunan (a, 2] memuat (a, 1) ∪ {2} — titik 2 TIDAK terisolasi di urutan A! 2. Bandingkan dengan subruang R di mana {2} = (1.5, 2.5) ∩ A terbuka!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inilah contoh luar biasa pada A = [0, 1) ∪ {2} ⊆ R: di topologi SUBRUANG R, {2} terbuka (titik terisolasi). Di topologi URUTAN A sendiri, setiap lingkungan terbuka bagi 2 berbentuk (a, 2] untuk suatu a ∈ [0, 1), yang selalu memuat titik-titik dari (a, 1)! Jadi {2} TIDAK terbuka di urutan A! Latihan: periksa apakah {2} terbuka pada urutan A' = [0, 1] ∪ {2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi subruang secara penuh tetap dibahas di Buku 08; ini hanya catatan batas penting.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan besar saat berpindah dari Buku 07 ke Buku 08 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap topologi subruang dari himpunan terurut selalu identik dengan topologi urutannya sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Membandingkan tiga keluarga topologi</h2></summary>
<p><strong>Catatan:</strong> Sintesis komparatif langsung antara diskrit, kolom/kofinit, dan urutan berdasarkan aksioma separasi, kehalusan, kekompakan, dan kegunaan sebagai contoh penyangkal.</p>
  <details>
  <summary><h3>A. Perbandingan definisi dan struktur basis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan definisi dan struktur basis secara presisi dan operasional sesuai ruang lingkup Bab 10: Membandingkan tiga keluarga topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjajarkan aturan keanggotaan dan basis minimal ketiga keluarga topologi pada himpunan X yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Diskrit: P(X), basis {{x}}; Kolom: p ∈ U, basis {{p, x}} (dan kofinit: X \ U hingga); Urutan: selang (a, b), [a₀, b), (a, b₀].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga keluarga menunjukkan spektrum kontrol atas himpunan terbuka: penuh pada diskrit, berpusat pada satu titik p pada kolom (atau komplemen hingga pada kofinit), dan berbasis relasi urutan total pada urutan (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi generator paling ringkas tiap keluarga. 2. Bandingkan ukuran |τ| pada X hingga. 3. Amati kapan dua keluarga dapat berimpit (misal pada |X| = 1 atau urutan pada himpunan hingga).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}: diskrit berukuran 8, kolom τ₁ berukuran 5, indiskrit berukuran 2, kofinit berukuran 8 (= diskrit), dan urutan 1 &lt; 2 &lt; 3 berukuran 8 (= diskrit)! Latihan: pada himpunan tak hingga N, manakah dari keluarga tersebut yang saling berbeda satu sama lain?</p>
  <h4>Batas Cakupan</h4>
  <p>Semua perbandingan dilakukan pada himpunan dasar X yang jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel referensi lengkap di Bab 11 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira topologi kolom dan topologi urutan bisa identik pada |X| ≥ 3.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan aksioma separasi dan metrizabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan aksioma separasi dan metrizabilitas secara presisi dan operasional sesuai ruang lingkup Bab 10: Membandingkan tiga keluarga topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi ketiga keluarga pada tangga T₀ → T₁ → T₂ (Hausdorff) → metrizabel.</p>
  <h4>Poin bahasan</h4>
  <p>Diskrit: metrizabel (semua T); Urutan: selalu T₂ (Hausdorff), belum tentu metrizabel; Kolom: hanya T₀; Kofinit: hanya T₁ (bila X tak hingga).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki pemisahan memisahkan keempat contoh secara tegas: kolom (T₀, bukan T₁) &lt; kofinit tak hingga (T₁, bukan T₂) &lt; urutan (T₂) &lt; diskrit (metrizabel) (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek T₀ (membedakan titik). 2. Cek T₁ (titik tunggal tertutup). 3. Cek T₂ (lingkungan saling lepas). 4. Cek metrizabilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R: (R, τ₀) hanya T₀; (R, τ_cf) hanya T₁; (R², &lt;_lex) Hausdorff tetapi tidak metrizabel (karena setiap ruang metrik separable harus second-countable, namun cek kasus umum: R²_lex bahkan tidak metrizabel karena komponennya tak terhitung? — untuk kepastian gunakan argumen buku: R²_lex tidak second-countable); (R, τ_disc) metrizabel! Latihan: cari satu contoh ruang terurut yang tidak metrizabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma reguler/normal secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung kebutuhan pembuktian dengan contoh pembanding tepat (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua ruang Hausdorff seperti R²_lex otomatis metrizabel.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan kekompakan dan keterhubungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan kekompakan dan keterhubungan secara presisi dan operasional sesuai ruang lingkup Bab 10: Membandingkan tiga keluarga topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelaah kontras tajam sifat global di antara keluarga-keluarga baku pada X tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Diskrit: tak kompak, tak terhubung; Kolom: tak kompak, terhubung lintasan; Kofinit: kompak, terhubung; R baku: tak kompak, terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel silang (kompak, terhubung) pada himpunan tak hingga X terisi lengkap oleh contoh baku: (ya, ya) kofinit/indiskrit; (tidak, ya) kolom/R baku; (tidak, tidak) diskrit (Munkres, 2000, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan uji kekompakan (subliput hingga) dari uji keterhubungan (klopen non-trivial). 2. Verifikasi apakah tiap kuadran dapat diwujudkan oleh satu ruang baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kuadran (ya, tidak) — kompak tetapi tidak terhubung — cukup ambil ruang hingga diskrit {0, 1}, atau ruang [0, 1] ∪ [2, 3] pada topologi urutan! Latihan: lengkapilah keempat kuadran (kompak, terhubung) dengan masing-masing satu contoh konkret.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterisian keempat kombinasi sifat logis.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sifat kompak dan terhubung saling independen (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keterhubungan memengaruhi kekompakan atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kehalusan (inklusi antar-topologi) pada R</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan kehalusan (inklusi antar-topologi) pada r secara presisi dan operasional sesuai ruang lingkup Bab 10: Membandingkan tiga keluarga topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan seluruh contoh Buku 07 pada diagram Hasse kehalusan di himpunan R.</p>
  <h4>Poin bahasan</h4>
  <p>τ_ind ⊂ τ_cf ⊂ τ_R ⊂ τ_disc; τ_ind ⊂ τ₀ ⊂ τ_disc; τ₀ tidak sebanding dengan τ_cf dan τ_R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R, tidak ada hubungan inklusi antara topologi kolom τ₀ dengan τ_cf maupun τ_R: {0} ∈ τ₀ \ τ_R sedangkan (1, 2) ∈ τ_R \ τ₀ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih pasangan topologi pada R. 2. Gunakan saksi tunggal untuk membuktikan tidak inklusi. 3. Susun diagram Hasse dengan τ_ind di dasar dan τ_disc di puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa τ₀ vs τ_cf pada R: {0} ∈ τ₀ \ τ_cf (karena R \ {0} bukan hingga!), sedangkan R \ {0} ∈ τ_cf \ τ₀ (karena 0 ∉ R \ {0}!). Jadi τ₀ dan τ_cf tak sebanding! Latihan: periksa posisi τ_+ (sinar kanan) terhadap τ_R dan τ_cf.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram hanya memuat topologi yang telah didefinisikan pada Buku 06–07.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan relasi kisi Top(X) dari Buku 06 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira τ₀ lebih halus dari τ_cf karena τ₀ memuat titik tunggal {0}.</p>
  </details>
  <details>
  <summary><h3>E. Panduan memilih contoh penyangkal yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas panduan memilih contoh penyangkal yang tepat secara presisi dan operasional sesuai ruang lingkup Bab 10: Membandingkan tiga keluarga topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan pohon keputusan cepat: 'ingin menyangkal pernyataan P? pilih ruang baku ini!'.</p>
  <h4>Poin bahasan</h4>
  <p>Menyangkal limit tunggal → indiskrit / kofinit / kolom; Menyangkal T₁⇒T₂ → kofinit tak hingga; Menyangkal T₀⇒T₁ → kolom / Sierpiński / sinar kanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Memilih contoh penyangkal terkecil memperpendek bukti dan menghindari kerumitan perhitungan ruang berdimensi tinggi (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca premis dan kesimpulan pernyataan yang ingin disangkal. 2. Cari ruang paling sederhana di Bab 2–9 yang memenuhi premis. 3. Pastikan ia melanggar kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menyangkal 'setiap ruang T₁ adalah Hausdorff', langsung pakai (N, τ_cf). Untuk menyangkal 'setiap ruang kompak mempunyai titik limit tunggal', pakai (N, τ_cf) atau {a, b}_ind. Latihan: pilih ruang penyangkal paling sederhana untuk pernyataan 'setiap ruang terhubung lintasan adalah Hausdorff'.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: ruang kolom (X, τ_p) dengan |X| ≥ 2!</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 17 (topologi khusus dan contoh penyangkal) (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyangkal sifat T₁ ⇒ T₂ memakai ruang hingga (mustahil karena T₁ pada X hingga selalu diskrit!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel sifat topologi khusus</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh sifat terverifikasi dari enam ruang baku (diskrit, indiskrit, kolom, excluded-point, kofinit, dan urutan R/Z/R²_lex) ke dalam matriks referensi terpadu.</p>
  <details>
  <summary><h3>A. Matriks sifat separasi dan keterhitungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks sifat separasi dan keterhitungan secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel sifat topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel kolom T₀, T₁, T₂ (Hausdorff), first-countable, second-countable, dan metrizabel.</p>
  <h4>Poin bahasan</h4>
  <p>6 ruang baku pada X tak hingga; Tanda Ya / Tidak terverifikasi; Catatan syarat kardinalitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan tak terhitung seperti R: hanya R baku dan R_disc yang metrizabel; R_cf tidak first-countable; R₀ dan R_disc first-countable tetapi tidak second-countable (Willard, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca baris sesuai ruang yang ditanya. 2. Pastikan asumsi kardinalitas X (hingga vs terhitung vs tak terhitung) sesuai. 3. Periksa kolom pembuktian di bab terkait bila ragu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R_cf (kofinit di R tak terhitung) gagal first-countable karena irisan terhitung himpunan kofinit selalu hanya membuang terhitung titik, sehingga tak mungkin menyempit ke satu himpunan kofinit kecil tertentu. Latihan: mengapa N_cf justru first-countable?</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh sel tabel mengacu pada definisi formal Buku 06–07.</p>
  <h4>Keterkaitan</h4>
  <p>Alat rujukan utama saat mengerjakan soal Bab 13–15 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan beda N_cf (terhitung) vs R_cf (tak terhitung) saat membaca status first-countable.</p>
  </details>
  <details>
  <summary><h3>B. Matriks sifat kekompakan dan keterhubungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks sifat kekompakan dan keterhubungan secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel sifat topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel kolom kompak, terhubung, terhubung lintasan, dan status himpunan klopen non-trivial.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan hingga vs tak hingga; R baku vs Q vs Z; Peran τ_p dan τ_cf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di antara keenam ruang baku pada R: kompak = {τ_ind, τ_cf}; terhubung = {τ_ind, τ₀, τ^0, τ_cf, τ_R}; tidak terhubung = {τ_disc} (Munkres, 2000, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa syarat 'setiap liputan terbuka' untuk kompak. 2. Periksa keberadaan klopen sejati untuk terhubung. 3. Catat kontras tajam τ_disc vs lima lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang (R, τ_cf) kompak DAN terhubung sekaligus, meski sangat jauh dari sifat geometris R baku! Latihan: periksa apakah setiap himpunan bagian dari (R, τ_cf) juga kompak (ya: sifat superkompak!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kompak lokal sebagai syarat tabel inti.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi matriks separasi Bab 11A (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan himpunan bagian dari ruang kompak selalu harus tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Matriks himpunan terbuka, tertutup, dan titik terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks himpunan terbuka, tertutup, dan titik terisolasi secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel sifat topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum ciri khas elemen terbuka, elemen tertutup, dan keberadaan titik terisolasi untuk tiap ruang.</p>
  <h4>Poin bahasan</h4>
  <p>Titik tunggal {x} terbuka?; Titik tunggal {x} tertutup?; Berapa banyak titik terisolasi?.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (R, τ₀): {0} terbuka (1 titik terisolasi), dan {x} tertutup untuk semua x ≠ 0. Pada (R, τ_cf): 0 titik terisolasi dan semua {x} tertutup (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji {x} ∈ τ untuk tiap x. 2. Uji X \ {x} ∈ τ untuk tiap x. 3. Hitung banyaknya x dengan {x} ∈ τ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ^0) (excluded point), titik 0 BUKAN titik terisolasi (satu-satunya lingkungan terbukanya R!), sedangkan SEMUA titik x ≠ 0 justru merupakan titik terisolasi! Latihan: hitung jumlah titik terisolasi pada X = {1, 2, 3} dengan τ = {∅, {1}, {1, 2}, {1, 3}, X}.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: tepat 1 titik terisolasi (yaitu {1}).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung topik penaksiran titik terisolasi di Bab 16 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik khusus p pada τ_p tertutup karena ia terisolasi.</p>
  </details>
  <details>
  <summary><h3>D. Matriks perilaku barisan konvergen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks perilaku barisan konvergen secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel sifat topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan syarat tepat agar barisan (x_n) konvergen ke suatu titik x di tiap ruang baku.</p>
  <h4>Poin bahasan</h4>
  <p>Diskrit: akhirnya konstan; Indiskrit: semua barisan → semua titik; Kofinit: setiap nilai muncul hingga kali ⇒ → semua titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang kofinit (X, τ_cf), barisan (x_n) yang setiap nilainya hanya muncul hingga kali (misal barisan semua elemen berbeda) selalu konvergen ke SEMUA titik di X sekaligus (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sembarang lingkungan terbuka x. 2. Cek apakah hampir semua suku x_n jatuh ke dalamnya. 3. Catat apakah limit tunggal atau tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (N, τ_cf), barisan 1, 2, 3, 4, ... konvergen ke 1, 2, 3, dan 1.000.000 sekaligus! Sebaliknya barisan 1, 2, 1, 2, ... tidak konvergen ke mana pun karena baik {1} maupun {2} tidak terbuang oleh komplemen hingga N \ {1} dan N \ {2}. Latihan: cek apakah 1, 1, 2, 1, 2, 1, 1, ... konvergen ke 1 di (N, τ_cf).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya barisan (bukan net/filter).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa sifat Hausdorff sangat penting bagi kalkulus (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada τ_cf setiap barisan konvergen ke semua titik (salah: 1, 2, 1, 2, ... tidak konvergen!).</p>
  </details>
  <details>
  <summary><h3>E. Matriks topologi khusus pada himpunan hingga n = 3</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks topologi khusus pada himpunan hingga n = 3 secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel sifat topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekap bagaimana seluruh keluarga khusus mendarat ke salah satu dari 9 kelas homeomorfisme (Buku 06 Bab 18).</p>
  <h4>Poin bahasan</h4>
  <p>Diskrit = kelas |τ|=8; Indiskrit = kelas |τ|=2; Kolom & Excluded = kelas |τ|=5; Kofinit & Urutan = runtuh ke diskrit!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan hingga dengan n ≥ 3 elemen, baik topologi kofinit τ_cf maupun topologi urutan τ_ord selalu runtuh tepat menjadi topologi diskrit τ_disc (Munkres, 2000, Bab 2; Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan masing-masing definisi pada X = {1, 2, 3}. 2. Hitung |τ| dan basis minimalnya. 3. Tandai kelas homeomorfisme yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 3, τ_p dan τ^p adalah dua kelas BERBEDA yang sama-sama berukuran |τ| = 5! Latihan: periksa apakah ada himpunan hingga berukuran n ≥ 2 di mana τ_p = τ^p.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: tidak ada untuk n ≥ 2 (pada n = 2, τ_p dan τ^p homeomorfik sebagai ruang Sierpiński, namun tetap berbeda sebagai subkoleksi berlabel!).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan penuh Buku 06 Bab 18 ke Buku 07 Bab 18 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira τ_p dan τ^p sama pada n = 3 karena ukurannya sama-sama 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum topologi khusus</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan lima kesalahan konseptual yang paling sering menjebak mahasiswa saat berurusan dengan topologi diskrit, kolom, kofinit, dan urutan.</p>
  <details>
  <summary><h3>A. Mengira ruang T₁ sudah menjamin limit barisan tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mengira ruang t₁ sudah menjamin limit barisan tunggal secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meluruskan kekeliruan bahwa sifat 'setiap titik tunggal tertutup' cukup untuk menjamin ketunggalan limit.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat T₁ hanya menutup titik tunggal; Ketunggalan limit menuntut Hausdorff (T₂); Contoh penyangkal: (N, τ_cf).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di (N, τ_cf) setiap titik tunggal tertutup (T₁), tetapi barisan x_n = n konvergen ke semua titik N sekaligus (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah T₁ cukup memisahkan dua titik dengan dua lingkungan saling lepas. 2. Gunakan saksi (N, τ_cf) setiap kali melihat klaim T₁ ⇒ limit tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika N diberi τ_cf, x_n = n → 1 DAN x_n → 2 sekaligus; namun jika N diberi τ_disc (Hausdorff), x_n = n divergen! Latihan: sebutkan syarat aksioma separasi minimum agar setiap barisan konvergen memiliki limit tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab: Hausdorff (T₂) cukup (meski ada ruang lemah non-Hausdorff seperti KC/US yang juga menjamin limit tunggal barisan).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali hasil Bab 4 dan Bab 10 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan ketunggalan limit hanya memakai fakta {x} tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Mencampuradukkan particular point τ_p dengan excluded point τ^p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mencampuradukkan particular point τ_p dengan excluded point τ^p secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan dengan tegas aturan keanggotaan p ∈ U vs p ∉ U beserta perbedaan sifat keduanya.</p>
  <h4>Poin bahasan</h4>
  <p>τ_p: p ∈ U (titik p terbuka, bukan tertutup); τ^p: p ∉ U (titik p tertutup, bukan terbuka); Sifat tak simetris untuk |X| ≥ 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada X = {1, 2, 3}, τ₁ = {∅, {1}, {1, 2}, {1, 3}, X} memiliki tepat 1 titik terisolasi ({1}), sedangkan τ¹ = {∅, {2}, {3}, {2, 3}, X} memiliki 2 titik terisolasi ({2} dan {3}) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebelum menjawab soal, cek apakah {p} terbuka atau tertutup. 2. Jika {p} terbuka → particular point. 3. Jika {p} tertutup → excluded point.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ₀) tak ada himpunan tertutup tak kosong yang memuat 0 selain R. Sebaliknya pada (R, τ^0) tak ada himpunan terbuka sejati yang memuat 0 selain R! Latihan: bandingkan jumlah titik terisolasi keduanya pada himpunan 5 elemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembedaan sangat krusial untuk soal latihan Bab 13 dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dualitas yang diperkenalkan di Bab 4D (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua ruang sama saja karena ukuran |τ| = 1 + 2^{n-1} identik.</p>
  </details>
  <details>
  <summary><h3>C. Melupakan selang setengah terbuka [a₀, b) dan (a, b₀] di ujung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas melupakan selang setengah terbuka [a₀, b) dan (a, b₀] di ujung secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan klasik saat mendefinisikan basis topologi urutan pada himpunan ber-ujung.</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa [a₀, b): titik a₀ tak tercakup!; Gagal aksioma basis (B1); Alternatif aman: subbasis sinar terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada [0, 1] dengan urutan baku, koleksi {(a, b) : 0 ≤ a &lt; b ≤ 1} bukan basis karena 0 dan 1 tidak termuat dalam selang terbuka (a, b) mana pun (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu cek apakah himpunan terurut memiliki minimum atau maksimum. 2. Jika ragu, mulai dari subbasis sinar {x &lt; b} dan {x &gt; a} agar titik ujung otomatis tertangani.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada {1, 2, 3}, tanpa [1, b) dan (a, 3], kita hanya mendapatkan {2} sebagai selang terbuka (1, 3) sehingga 1 dan 3 hilang! Latihan: tuliskan semua anggota basis B_ord untuk X = {1, 2, 3, 4} lengkap dengan ujungnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah kegagalan fatal pada studi kasus Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan kembali materi Bab 7B dan Bab 9A (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis basis topologi urutan sebagai {(a, b) : a &lt; b} untuk semua himpunan terurut.</p>
  </details>
  <details>
  <summary><h3>D. Mengira topologi urutan pada himpunan bagian = topologi subruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mengira topologi urutan pada himpunan bagian = topologi subruang secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengingatkan kembali contoh penyangkal A = [0, 1) ∪ {2} ⊆ R dari Bab 9E.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang: U ∩ A; Urutan sendiri: selang di dalam A; Uji titik di tepi loncatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A = [0, 1) ∪ {2} ⊆ R, {2} terbuka di topologi subruang R tetapi TIDAK terbuka di topologi urutan (A, &lt;) (Munkres, 2000, Bab 2, §16).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah terdapat loncatan (a, b) yang kosong di dalam A di sekitar titik batas. 2. Bandingkan lingkungan terbuka terkecil di kedua topologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika A = [0, 1] ∪ {2}, barulah {2} terbuka di keduanya karena {2} = (1, 2] pada urutan A (sebab 1 ∈ A!). Latihan: bandingkan topologi subruang vs urutan pada B = {0} ∪ (1, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan singkat sebelum topik subruang formal di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 9E (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tanpa bukti bahwa τ_subruang(A) selalu sama dengan τ_ord(A).</p>
  </details>
  <details>
  <summary><h3>E. Salah menilai kekompakan dan metrizabilitas ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas salah menilai kekompakan dan metrizabilitas ruang diskrit secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum topologi khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meluruskan anggapan bahwa ruang diskrit tak hingga tetap kompak atau bahwa setiap ruang diskrit tak second-countable.</p>
  <h4>Poin bahasan</h4>
  <p>Diskrit tak hingga: TIDAK kompak; Diskrit terhitung: second-countable; Diskrit tak terhitung: tidak second-countable tetapi tetap metrizabel!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi diskrit pada R bersifat metrizabel (oleh metrik d_disc) namun TIDAK second-countable dan TIDAK kompak (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan liputan titik tunggal {{x}} untuk membuktikan diskrit tak hingga tidak kompak. 2. Gunakan kardinalitas |X| untuk menentukan status second-countable.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R diskrit, setiap basis wajib berukuran ≥ |R| = c, namun fungsi jarak d_disc(x, y) ∈ {0, 1} tetap valid memenuhi keempat aksioma metrik! Latihan: periksa apakah N diskrit metrizabel, second-countable, dan kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu membedakan sifat metrizabilitas dari keterhitung-kedua.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan Bab 2 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua ruang metrik harus separable / second-countable.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan diskrit dan tak diskrit</h2></summary>
<p><strong>Catatan:</strong> Latihan terfokus menguji kekontinuan, keterbukaan, konvergensi, serta perbandingan dengan topologi kolom dan kofinit.</p>
  <details>
  <summary><h3>A. Latihan kekontinuan dengan domain atau kodomain ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan kekontinuan dengan domain atau kodomain ekstrem secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan diskrit dan tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Paket soal menentukan kekontinuan f : (X, τ_X) → (Y, τ_Y) dengan kombinasi diskrit, indiskrit, dan kolom.</p>
  <h4>Poin bahasan</h4>
  <p>Uji f⁻¹(V) ∈ τ_X; Kasus f konstan vs f identitas; Kasus kodomain diskrit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip inti: f kontinu ⇔ ∀V ∈ τ_Y, f⁻¹(V) ∈ τ_X; ganti τ_X dan τ_Y sesuai definisi ekstrem masing-masing (Munkres, 2000, Bab 2, §18).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi himpunan terbuka pada kodomain Y. 2. Hitung prapeta f⁻¹(V). 3. Cek apakah hasilnya ada di τ_X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji f : (R, τ_R) → (R, τ_ind), g : (R, τ_disc) → (R, τ_R), dan h : (R, τ_ind) → (R, τ_disc) untuk f(x) = g(x) = h(x) = x. Hasil: f kontinu, g kontinu, h TIDAK kontinu (karena h⁻¹({0}) = {0} ∉ τ_ind)! Latihan: uji kekontinuan k(x) = |x| pada pasangan (R, τ₀) → (R, τ₀).</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan argumen prapeta eksplisit, bukan intuisi grafik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih langsung hasil Bab 2–4 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi identitas id : X → X selalu kontinu pada semua pasangan topologi.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menghitung interior, penutup, dan batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan menghitung interior, penutup, dan batas secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan diskrit dan tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan int(A), cl(A), dan ∂A = cl(A) \ int(A) pada diskrit, indiskrit, dan kolom untuk himpunan A yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Diskrit: int(A) = A, cl(A) = A, ∂A = ∅; Indiskrit (A ≠ ∅, X): int(A) = ∅, cl(A) = X, ∂A = X; Kolom τ_p: bergantung pada p ∈ A!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang diskrit setiap himpunan memiliki batas kosong (∂A = ∅), sedangkan pada ruang indiskrit setiap himpunan sejati tak kosong memiliki batas seluruh ruang (∂A = X) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung int(A) = gabungan semua U terbuka di dalam A. 2. Hitung cl(A) = irisan semua F tertutup yang memuat A. 3. Hitung ∂A = cl(A) \ int(A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3} dengan τ₁ (kolom di 1), ambil A = {1, 2}: karena A terbuka, int(A) = {1, 2}; karena 1 ∈ A, cl(A) = X; jadi ∂A = {3}! Latihan: hitung int(B), cl(B), dan ∂B untuk B = {2, 3} pada ruang yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Notasi baku: int(A), cl(A), ∂A.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan intuisi geometri abstrak ruang non-Hausdorff (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira batas dari himpunan terbuka selalu berada di luar himpunan itu.</p>
  </details>
  <details>
  <summary><h3>C. Latihan kekompakan dan keterhubungan pada ruang diskrit/kolom/kofinit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan kekompakan dan keterhubungan pada ruang diskrit/kolom/kofinit secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan diskrit dan tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan status kompak dan terhubung untuk himpunan bagian tertentu pada masing-masing ruang.</p>
  <h4>Poin bahasan</h4>
  <p>Subhimpunan hingga pada diskrit → kompak; Subhimpunan tak hingga pada kofinit → kompak; Subhimpunan memuat p pada kolom → terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap subhimpunan tak hingga pada (X, τ_cf) tetap kompak, sedangkan pada (X, τ_p) hanya subhimpunan hingga yang kompak (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil liputan terbuka dari subhimpunan A. 2. Periksa berapa banyak anggota liputan minimal yang diperlukan. 3. Untuk keterhubungan, cek partisi klopen pada A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ₀), himpunan A = {0, 1, 2, 3} kompak sekaligus terhubung; sedangkan B = {1, 2, 3} kompak namun TIDAK terhubung (karena tidak memuat 0, tiap titik {1}, {2}, {3} terbuka relatif terhadap B!). Latihan: buktikan bahwa pada (R, τ_cf), himpunan Z kompak dan terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan definisi liputan relatif pada A.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2–5 dengan latihan terukur (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira subhimpunan {1, 2, 3} pada (R, τ₀) tetap terhubung karena R terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menguji konvergensi barisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan menguji konvergensi barisan secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan diskrit dan tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan himpunan SEMUA limit dari beberapa barisan konkret pada τ_disc, τ_ind, τ₀, dan τ_cf.</p>
  <h4>Poin bahasan</h4>
  <p>x_n = 0 (konstan); y_n = 1/n; z_n = (−1)ⁿ; w_n = n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan limit L((x_n)) = {y ∈ X : x_n → y} dapat berukuran 0, 1, atau |X| bergantung pada topologi yang dipakai (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat lingkungan basis di titik calon y. 2. Tentukan apakah ada N sehingga semua n ≥ N berada di lingkungan tersebut. 3. Tuliskan himpunan lengkap semua y yang lolos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk y_n = 1/n di R: pada τ_disc, L = ∅; pada τ_ind, L = R; pada τ_cf, L = R; pada τ₀, L = ∅ (karena {0} tidak memuat 1/n dan {0, y} tidak memuat 1/n untuk n besar!). Latihan: hitung himpunan limit L(x_n) untuk x_n = 0 pada keempat topologi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan presisi dengan definisi kuantor ∀U ∃N ∀n ≥ N.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan pemahaman konvergensi sebelum latihan urutan Bab 14 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis y_n = 1/n → 0 pada (R, τ₀) karena terbiasa dengan R baku.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan kehalusan topologi kolom berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan membandingkan kehalusan topologi kolom berbeda secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan diskrit dan tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelidiki hubungan antara τ_p dan τ_q ketika p ≠ q pada himpunan X yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>τ_p dan τ_q tak sebanding (p ≠ q); Irisan τ_p ∩ τ_q = {∅} ∪ {U : p, q ∈ U}; Supremum τ_p ∨ τ_q memuat {p} dan {q}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p ≠ q pada X, topologi kolom τ_p dan τ_q selalu tidak sebanding, dan irisannya adalah topologi 'dua titik khusus' τ_{p,q} = {∅} ∪ {U ⊆ X : {p, q} ⊆ U} (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari saksi {p} ∈ τ_p \ τ_q dan {q} ∈ τ_q \ τ_p. 2. Hitung τ_p ∩ τ_q langsung dari definisi. 3. Hitung basis {U ∩ V : U ∈ τ_p, V ∈ τ_q} untuk τ_p ∨ τ_q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, τ₁ ∩ τ₂ = {∅, {1, 2}, {1, 2, 3}}; sedangkan τ₁ ∨ τ₂ memiliki basis memuat {1} ∩ {1, 2} = {1}, {2} ∩ {1, 2} = {2}, dan {1, 3} ∩ {2, 3} = {3}, sehingga τ₁ ∨ τ₂ = τ_disc! Latihan: hitung τ₁ ∩ τ₂ ∩ τ₃ pada X = {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Memanfaatkan hasil Buku 06 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan latihan dari Bab 13 ke Bab 14 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira τ₁ ∨ τ₂ hanya berisi gabungan anggota kedua topologi tanpa irisan {1, 3} ∩ {2, 3} = {3}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan topologi urutan</h2></summary>
<p><strong>Catatan:</strong> Latihan menentukan basis, himpunan terbuka, titik terisolasi, kekompakan, dan sifat keterpisahan pada berbagai ruang terurut total.</p>
  <details>
  <summary><h3>A. Latihan menuliskan basis urutan B_ord lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan menuliskan basis urutan b_ord lengkap secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan topologi urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Diberikan berbagai himpunan terurut (termasuk berujung dan berloncatan), tuliskan seluruh jenis anggota basis B_ord.</p>
  <h4>Poin bahasan</h4>
  <p>X = (0, 1]; X = {1, 2, 3} ∪ (4, 5); X = [0, 1] × {0, 1} leksikografi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan B_ord lengkap wajib memeriksa keberadaan min(X) dan max(X) (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah min(X) dan max(X) ada. 2. Daftarkan selang (a, b). 3. Tambahkan [min, b) dan (a, max] bila ada. 4. Cek kesamaan/ketidaksamaan dengan subruang R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = [0, 1] × {0, 1} (leksikografi), min = (0, 0) dan max = (1, 1); titik (0, 0) terbuka karena ada successor langsung (0, 1), yaitu {(0, 0)} = [(0, 0), (0, 1))! Latihan: apakah (x, 0) terbuka untuk setiap x ∈ [0, 1] pada ruang urutan tersebut?</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: ya, setiap (x, 0) punya predecessor? Tidak, (x, 0) adalah titik batas kiri dari semua (y, 1) dengan y &lt; x!</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kepekaan tajam terhadap urutan leksikografi (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua titik di [0, 1] × {0} pada urutan leksikografi bersifat terisolasi.</p>
  </details>
  <details>
  <summary><h3>B. Latihan uji sifat Hausdorff pada topologi urutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan uji sifat hausdorff pada topologi urutan secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan topologi urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pasangan lingkungan terbuka saling lepas (a, b) dan (c, d) untuk memisahkan dua titik berbeda x &lt; y.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus padat: pilih titik tengah; Kasus loncatan: pakai sinar terpotong di x dan y; Kasus bidang leksikografi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap ruang terurut (X, τ_ord), dua titik x &lt; y selalu dapat dipisahkan secara Hausdorff menggunakan bukti dua-kasus Bab 8B (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah selang (x, y) kosong atau tak kosong. 2. Tulis eksplisit dua selang terbuka basis yang memisahkan x dan y. 3. Pastikan irisannya kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bidang leksikografi R²_lex, pisahkan (0, 1) dan (0, 2) dengan memilih titik tengah (0, 1.5); pisahkan (0, 1) dan (1, −10) dengan memilih (0.5, 0) sehingga sinar kiri dan kanan saling lepas. Latihan: pisahkan (1, 0) dan (1, 1) pada Z × Z leksikografi.</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan lingkungan terbuka yang sah dalam τ_ord.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung teorema Hausdorff Bab 8B (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik tengah (0.5, 0) pada Z × Z leksikografi padahal (0.5, 0) bukan elemen Z × Z.</p>
  </details>
  <details>
  <summary><h3>C. Latihan kekompakan dan keterhubungan pada ruang terurut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan kekompakan dan keterhubungan pada ruang terurut secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan topologi urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah ruang terurut diberikan kompak, terhubung, atau keduanya.</p>
  <h4>Poin bahasan</h4>
  <p>Q (tak kompak, tak terhubung); [0, 1] (kompak, terhubung); R²_lex (tak kompak, terhubung!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bujur sangkar leksikografi [0, 1] × [0, 1], ruang tersebut kompak sekaligus terhubung (karena linear continuum dengan min dan max), meski tidak metrizabel (Munkres, 2000, Bab 3, §24 & §27).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa adanya celah atau loncatan untuk uji keterhubungan. 2. Periksa adanya min, max, dan sifat LUB untuk uji kekompakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa R²_lex tidak kompak (karena tanpa min dan max), tetapi terhubung (karena setiap garis vertikal terhubung dan R²_lex memenuhi kepadatan dan LUB!). Latihan: apakah himpunan [0, 1) × [0, 1] leksikografi kompak?</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: tidak, karena tidak punya elemen maksimum!</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan contoh penyangkal non-metrizabel pada Bab 17 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira [0, 1] × [0, 1] leksikografi tidak terhubung karena terlihat seperti 'tumpukan garis vertikal'.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membandingkan topologi sinar kanan τ_+ dan τ_ord</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan membandingkan topologi sinar kanan τ_+ dan τ_ord secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan topologi urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kekontinuan fungsi monoton pada topologi sinar kanan τ_+ = {∅, R} ∪ {(a, ∞) : a ∈ R}.</p>
  <h4>Poin bahasan</h4>
  <p>f naik ketat ⇒ kontinu pada τ_+; f turun ketat ⇒ gagal kontinu pada τ_+!; Sifat T₀ tetapi bukan T₁.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (R, τ_+), setiap fungsi naik kontinu (atau bahkan naik tanpa kontinu dalam arti biasa? Cek: f⁻¹((a, ∞)) = (c, ∞) atau [c, ∞)!): f(x) = 2x kontinu di τ_+, sedangkan f(x) = −x tidak kontinu di τ_+ (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil anggota basis (a, ∞) di kodomain. 2. Hitung prapeta f⁻¹((a, ∞)). 3. Periksa apakah berbentuk (c, ∞) atau R (terbuka) atau bukan (seperti (−∞, c) atau [c, ∞)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = −x pada (R, τ_+): f⁻¹((0, ∞)) = (−∞, 0) ∉ τ_+! Untuk fungsi tangga g(x) = 0 (x ≤ 0), 1 (x &gt; 0): g⁻¹((0.5, ∞)) = (0, ∞) ∈ τ_+, sehingga g kontinu di τ_+! Latihan: periksa kekontinuan h(x) = x² pada (R, τ_+).</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: tidak kontinu, karena h⁻¹((1, ∞)) = (−∞, −1) ∪ (1, ∞) ∉ τ_+!</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8E dengan uji kekontinuan (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi kontinu di R baku (seperti f(x) = x² dan −x) otomatis kontinu di τ_+.</p>
  </details>
  <details>
  <summary><h3>E. Latihan topologi urutan pada himpunan hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan topologi urutan pada himpunan hingga secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan topologi urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi langsung bahwa untuk sebarang urutan total pada X hingga, setiap titik terbuka (diskrit).</p>
  <h4>Poin bahasan</h4>
  <p>Uji untuk |X| = 2, 3, 4; Titik ujung: [a₁, a₂) dan (a_{n-1}, a_n]; Titik tengah: (a_{i-1}, a_{i+1}).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap himpunan terurut total hingga X = {a₁ &lt; a₂ &lt; ... &lt; a_n} (n ≥ 2), diperoleh {a₁} = [a₁, a₂), {a_i} = (a_{i-1}, a_{i+1}), dan {a_n} = (a_{n-1}, a_n], sehingga τ_ord(X) = τ_disc(X) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh elemen X sebagai a₁ &lt; a₂ &lt; ... &lt; a_n. 2. Tuliskan selang basis untuk tiap titik tunggal. 3. Simpulkan seluruh P(X) terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {−5 &lt; 0 &lt; 10 &lt; 100}: {−5} = [−5, 0), {0} = (−5, 10), {10} = (0, 100), dan {100} = (10, 100]. Latihan: periksa mengapa jarak numerik antar elemen (seperti 100 − 10 = 90) tidak memengaruhi sifat topologisnya sama sekali.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendahuluan langsung menuju studi kasus penuh Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 7D dan Bab 11E (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa kasus {a₁} = [a₁, a₂) sehingga hanya membuktikan titik tengah yang terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita peringkat dan keterbukaan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan konsep diskrit, kolom, dan urutan ke situasi konkret: sistem peringkat skor, akses pengguna utama (root), pemetaan kategori terpisah, dan batas ambang.</p>
  <details>
  <summary><h3>A. Sistem peringkat nilai dan ambang kelulusan sebagai topologi sinar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sistem peringkat nilai dan ambang kelulusan sebagai topologi sinar secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita peringkat dan keterbukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan aturan 'lulus bila nilai &gt; k' sebagai topologi sinar kanan τ_+ pada rentang nilai [0, 100].</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan dasar nilai X = [0, 100]; Predikat 'di atas ambang a' = (a, 100]; Tidak bisa memisahkan nilai tepat di bawah ambang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kumpulan himpunan bagian berupa 'skor ketat di atas ambang' membentuk topologi sinar kanan τ_+ = {∅, X} ∪ {(a, 100] : a ∈ [0, 100]} pada ruang nilai (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan tiap aturan kelulusan 'nilai &gt; a' sebagai himpunan terbuka. 2. Periksa irisan dua aturan 'nilai &gt; a AND nilai &gt; b' = 'nilai &gt; max(a, b)'. 3. Periksa gabungan dua aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika aturan A = 'skor &gt; 60' dan aturan B = 'skor &gt; 75', maka gabungan keduanya adalah 'skor &gt; 60' dan irisannya 'skor &gt; 75'. Latihan: apakah himpunan siswa dengan nilai tepat 75 ({75}) terbuka atau tertutup atau bukan keduanya dalam sistem ini?</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: tidak terbuka dan tidak tertutup!</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi nyata topologi sinar Bab 8E (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan dua aturan ambang bisa menghasilkan rentang tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Hak akses dengan akun super-pengguna (root) sebagai topologi kolom</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas hak akses dengan akun super-pengguna (root) sebagai topologi kolom secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita peringkat dan keterbukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan sistem izin di mana setiap grup pengguna yang sah wajib selalu menyertakan akun root p.</p>
  <h4>Poin bahasan</h4>
  <p>Akun p = root / superadmin; Setiap peran aktif memuat p; Analogi persis τ_p.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah sistem mengharuskan setiap grup akses tak kosong memuat administrator utama p, maka koleksi seluruh grup yang diizinkan tepat membentuk topologi kolom (X, τ_p) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan himpunan pengguna X dan administrator p ∈ X. 2. Cek bahwa gabungan maupun irisan dua grup tak kosong selalu tetap memuat p. 3. Tafsirkan makna 'tidak Hausdorff' (p selalu ikut dalam setiap irisan akses!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tim {root, ani, budi, citra}, grup {root, ani} dan {root, budi} sah, sedangkan {ani, budi} tidak sah. Irisan dua grup sah selalu minimal {root}. Latihan: apa makna operasional dari fakta bahwa '{root} terbuka namun tidak tertutup'?</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi struktural untuk melatih pemaknaan aksioma, bukan spesifikasi keamanan sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi konkret Bab 4–5 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap grup {ani, budi} masih valid dalam model topologi kolom.</p>
  </details>
  <details>
  <summary><h3>C. Daftar katalog kategori terpisah sebagai ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas daftar katalog kategori terpisah sebagai ruang diskrit secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita peringkat dan keterbukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan himpunan label kategori independen (misal {fisika, sastra, musik, hukum}) di mana tiap kategori dapat dipilih secara tunggal tanpa tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <p>Tiap elemen terisolasi; Semua subset kombinasi filter valid; Model tepat τ_disc.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sistem pencarian mengizinkan pemilihan sebarang subset kategori (termasuk satu kategori tunggal dan himpunan kosong), ruang filter membentuk topologi diskrit P(X) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi label independen X. 2. Pastikan setiap kategori tunggal {x} dapat dipilih sebagai query valid. 3. Verifikasi bahwa jumlah query berbeda adalah 2^|X|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 5 kategori berita independen, terdapat 2⁵ = 32 kombinasi filter berbeda (termasuk ∅ dan seluruh 5 kategori). Latihan: bagaimana struktur topologi berubah jika kategori 'berita utama' wajib selalu muncul (menjadi τ_p)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bobot relevansi atau skor pencarian.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung antara sistem diskrit dan sistem kolom Bab 15B (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung ∅ (tidak memilih filter) saat menghitung total 2^|X| kombinasi.</p>
  </details>
  <details>
  <summary><h3>D. Antrean layanan berurutan dan jendela posisi (i, j)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas antrean layanan berurutan dan jendela posisi (i, j) secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita peringkat dan keterbukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan daftar antrean pelanggan yang terurut total dengan konsep selang terbuka (di antara pelanggan i dan j).</p>
  <h4>Poin bahasan</h4>
  <p>Daftar berurutan hingga; Posisi ujung awal [1, k) dan akhir (m, n]; Keterbukaan setiap nomor antrean.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada antrean hingga berjumlah n orang (a₁ &lt; a₂ &lt; ... &lt; a_n), topologi urutan selalu diskrit sehingga setiap pelanggan secara topologis dapat diisolasi oleh tetangga langsungnya (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan relasi urutan berdasarkan waktu tiba. 2. Nyatakan jendela pengamatan di antara dua nomor. 3. Periksa posisi pertama dan terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada antrean 10 orang, pelanggan nomor 5 diisolasi oleh selang terbuka (4, 6); pelanggan nomor 1 oleh [1, 2); pelanggan nomor 10 oleh (9, 10]. Latihan: apa yang berubah bila waktu tiba dianggap kontinu di [0, T] alih-alih nomor urut diskrit?</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara intuitif perbedaan model diskrit vs kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 7 dan Bab 14E (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat ujung antrean nomor 1 dan nomor terakhir.</p>
  </details>
  <details>
  <summary><h3>E. Memodelkan daftar pengecualian terbatas (blacklist) sebagai kofinit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas memodelkan daftar pengecualian terbatas (blacklist) sebagai kofinit secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita peringkat dan keterbukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan aturan akses 'izinkan semua kecuali paling banyak hingga item yang diblokir' sebagai topologi kofinit τ_cf.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar blokir = himpunan hingga (tertutup!); Daftar izin = komplemennya (terbuka!); Irisan dua izin = gabungan dua daftar blokir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang alamat tak hingga X, koleksi himpunan izin berbentuk 'semua kecuali hingga alamat yang diblokir' tepat membentuk topologi kofinit τ_cf (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan setiap aturan blokir sebagai himpunan hingga F_i. 2. Nyatakan wilayah yang diizinkan sebagai U_i = X \ F_i. 3. Pastikan irisan hingga U₁ ∩ U₂ = X \ (F₁ ∪ F₂) tetap sesuai aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika aturan 1 memblokir {a, b} dan aturan 2 memblokir {b, c}, menerapkan keduanya bersamaan menghasilkan himpunan izin X \ {a, b, c} yang tetap kofinit! Latihan: mengapa aturan 'gabungan tak hingga daftar blokir' tetap valid di dalam himpunan tertutup τ_cfᶜ?</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: irisan sembarang himpunan hingga tetap hingga, sehingga gabungan tak hingga komplemennya tetap terbuka!</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lima studi aplikasi nyata di Bab 15 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar gabungan dengan irisan pada aturan blokir (komplemen).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir letak titik terisolasi</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kriteria dan teknik menaksir banyak serta letak titik terisolasi pada ruang diskrit, kolom, excluded-point, kofinit, dan ruang terurut.</p>
  <details>
  <summary><h3>A. Definisi dan cara cepat mendeteksi titik terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi dan cara cepat mendeteksi titik terisolasi secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir letak titik terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan uji {x} ∈ τ (atau keberadaan lingkungan terbuka U dengan U ∩ X = {x}) untuk mendeteksi titik terisolasi.</p>
  <h4>Poin bahasan</h4>
  <p>{x} ∈ τ ⇔ x terisolasi; Hubungan dengan basis minimal U_x = {x}; Pada ruang metrik: ∃r &gt; 0 sehingga B(x, r) = {x}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik x dalam ruang topologi (X, τ) adalah titik terisolasi jika dan hanya jika himpunan tunggal {x} bersifat terbuka ({x} ∈ τ) (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah {x} ∈ τ secara langsung. 2. Pada ruang berbasis basis B, cek apakah ada B ∈ B dengan B = {x}. 3. Pada ruang hingga, cek apakah lingkungan terkecil U_x = {x}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada himpunan X = {0} ∪ {1/n : n ∈ N} dengan topologi subruang R, setiap titik 1/n adalah titik terisolasi (karena bola di sekitarnya berukuran &lt; 1/(n(n+1)) hanya memuat 1/n), sedangkan 0 bukan titik terisolasi! Latihan: hitung banyak titik terisolasi pada {0} ∪ {1 − 1/n : n ∈ N}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas titik kondensasi tak terhitung.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan tabel sifat Bab 11C dengan fokus pada penaksiran letak (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik 0 pada {0} ∪ {1/n} ikut terisolasi karena ia anggota terpisah dari barisan.</p>
  </details>
  <details>
  <summary><h3>B. Letak titik terisolasi pada kolom, excluded-point, dan kofinit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas letak titik terisolasi pada kolom, excluded-point, dan kofinit secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir letak titik terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum pola pasti jumlah titik terisolasi: tepat 1 pada kolom, |X| − 1 pada excluded-point, dan 0 pada kofinit tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>τ_p: hanya p yang terisolasi (1 titik); τ^p: semua kecuali p (|X| − 1 titik); τ_cf tak hingga: 0 titik terisolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan X dengan |X| ≥ 2: banyak titik terisolasi pada τ_p adalah 1, pada τ^p adalah |X| − 1, dan pada τ_disc adalah |X| (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa anggota tunggal {x} ∈ τ. 2. Untuk τ_p, hanya {p} yang memuat p. 3. Untuk τ^p, semua {x} dengan x ≠ p memenuhi p ∉ {x}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, ..., 100}: τ₁ memiliki 1 titik terisolasi; τ¹ memiliki 99 titik terisolasi; τ_disc memiliki 100 titik terisolasi; τ_ind memiliki 0 titik terisolasi. Latihan: berapa banyak titik terisolasi pada (N, τ_cf)?</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: 0 titik terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Alat pembeda cepat untuk soal klasifikasi ruang hingga (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan τ_p dan τ^p memiliki jumlah titik terisolasi yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir titik terisolasi pada ruang terurut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas menaksir titik terisolasi pada ruang terurut secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir letak titik terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kriteria tetangga langsung (predecessor & successor) pada himpunan terurut total dengan loncatan dan celah.</p>
  <h4>Poin bahasan</h4>
  <p>Di tengah: ada predecessor dan successor langsung; Di ujung kiri: ada successor langsung; Di ujung kanan: ada predecessor langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang terurut total (X, τ_ord), titik x terisolasi tepat bila tidak ada barisan monoton ketat dari arah kiri maupun dari arah kanan yang menyatu ke x (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah himpunan {t ∈ X : t &lt; x} memiliki maksimum (bila tak kosong). 2. Cek apakah {t ∈ X : t &gt; x} memiliki minimum (bila tak kosong). 3. Bila keduanya terpenuhi, x terisolasi!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = [0, 1) ∪ {2} dengan topologi urutan sendiri, 2 tidak terisolasi karena {t : t &lt; 2} = [0, 1) tidak memiliki maksimum! Sebaliknya pada Y = [0, 1] ∪ {2} ∪ (3, 4), titik 2 terisolasi karena max{t &lt; 2} = 1 ada? Cek kanan: {t &gt; 2} = (3, 4) TIDAK memiliki minimum, jadi 2 tetap bukan titik terisolasi di Y! Agar 2 terisolasi, harus ada minimum di kanannya (misal [3, 4)). Latihan: periksa status titik 3 pada Y' = [0, 1] ∪ {2} ∪ [3, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh Y dan Y' sangat presisi untuk melatih ketelitian dua sisi (kiri & kanan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan contoh Bab 9E (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa loncatan di satu sisi kiri lalu menyimpulkan titik terisolasi.</p>
  </details>
  <details>
  <summary><h3>D. Titik terisolasi sebagai batas atas ukuran basis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas titik terisolasi sebagai batas atas ukuran basis secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir letak titik terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan fakta kuat: setiap titik terisolasi x wajib memiliki anggota basis tersendiri {x} dalam SETIAP basis B ruang tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>{x} ∈ τ ⇒ {x} ∈ B untuk semua basis B; |B| ≥ jumlah titik terisolasi; Konsekuensi bagi sifat second-countable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I(X) adalah himpunan semua titik terisolasi pada (X, τ), maka untuk setiap basis B berlaku {{x} : x ∈ I(X)} ⊆ B, sehingga |B| ≥ |I(X)| (Willard, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil x ∈ I(X) sehingga {x} ∈ τ. 2. Karena B basis, ada B ∈ B dengan x ∈ B ⊆ {x}. 3. Karena B tak kosong, otomatis B = {x} ∈ B!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ⁰) (excluded point), ada tak terhitung (c) titik terisolasi ({x} : x ≠ 0), sehingga setiap basisnya otomatis berukuran ≥ c (tidak second-countable!). Latihan: buktikan setiap himpunan titik terisolasi pada ruang second-countable wajib berjumlah terhitung!</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema tajam yang sering muncul pada ujian topologi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11A dengan teori titik terisolasi (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suatu basis dapat membentuk titik terisolasi {x} sebagai gabungan himpunan yang lebih besar.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan titik terisolasi dengan himpunan turunan (derived set)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas hubungan titik terisolasi dengan himpunan turunan (derived set) secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir letak titik terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan partisi bersih setiap ruang topologi menjadi titik terisolasi dan titik limit (himpunan turunan X').</p>
  <h4>Poin bahasan</h4>
  <p>X = I(X) ⊔ X' (saling lepas); x ∈ X' ⇔ setiap U memuat x juga memuat titik lain ≠ x; Ruang sempurna: I(X) = ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam setiap ruang topologi (X, τ), himpunan X terpartisi tepat menjadi titik terisolasi I(X) dan titik limit ruang X': x ∈ X' ⇔ {x} ∉ τ (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah x ∈ I(X) (cek {x} ∈ τ). 2. Jika tidak, maka setiap lingkungan terbuka x wajib memuat minimal satu titik y ≠ x, sehingga x ∈ X'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (R, τ_R) dan (R, τ_cf), I(X) = ∅ dan X' = R (ruang sempurna!). Pada (R, τ₀), I(X) = {0} dan X' = R \ {0}. Pada (R, τ_disc), I(X) = R dan X' = ∅. Latihan: tentukan I(X) dan X' untuk ruang Sierpiński {∅, {a}, {a, b}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: I(X) = {a}, X' = {b}.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup penaksiran kuantitatif sebelum sintesis contoh penyangkal Bab 17 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik limit dari X harus berupa batas selang terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Topologi khusus dan contoh penyangkal</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan fungsi strategis topologi diskrit, kolom, kofinit, dan urutan sebagai laboratorium contoh penyangkal (counterexample) terhadap dugaan keliru.</p>
  <details>
  <summary><h3>A. Lima dugaan keliru klasik dan ruang penyangkal tercepatnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas lima dugaan keliru klasik dan ruang penyangkal tercepatnya secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi khusus dan contoh penyangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun katalog mini lima pernyataan yang tampak benar di R baku namun runtuh pada topologi khusus.</p>
  <h4>Poin bahasan</h4>
  <p>Limit barisan selalu tunggal → τ_ind / τ_cf; T₁ ⇒ Hausdorff → τ_cf; T₀ ⇒ T₁ → τ_p; Metrizabel ⇒ second-countable → R_disc; Kompak ⇒ tertutup di ruang Hausdorff → subruang [0,1]?? Tidak: {0} di τ_ind!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap contoh penyangkal valid wajib memenuhi seluruh hipotesis pernyataan sekaligus melanggar kesimpulannya secara eksplisit (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca dugaan universal ∀(X, τ) : P(X) ⇒ Q(X). 2. Cari satu ruang dari Buku 07 yang memenuhi P tetapi gagal Q. 3. Buktikan P dan ¬Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dugaan 'setiap himpunan kompak bersifat tertutup' benar di ruang Hausdorff (seperti R baku), namun gagal di (N, τ_cf): {1} berhingga sehingga kompak, tetapi tidak tertutup di... tunggu, {1} tertutup di τ_cf! Gunakan (R, τ₀): himpunan {0} berhingga (kompak), tetapi TIDAK tertutup di (R, τ₀) karena 0 ∉ R \ {0} tidak terbuka! Latihan: cari penyangkal untuk 'setiap ruang yang terhubung memiliki tak hingga titik'.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: ruang Sierpiński (2 titik) atau indiskrit 2 titik!</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman tertinggi dari Bab 10–16 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan himpunan {1} pada τ_cf untuk menyangkal 'kompak ⇒ tertutup' (gagal karena semua hingga tertutup di τ_cf!).</p>
  </details>
  <details>
  <summary><h3>B. Pembanding ruang tak biasa: Sierpiński dan garis dua-asal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pembanding ruang tak biasa: sierpiński dan garis dua-asal secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi khusus dan contoh penyangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan contoh Buku 07 dalam tradisi terkenal 'Counterexamples in Topology' (Steen & Seebach) secara ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang Sierpiński = kolom pada 2 titik!; Kofinit & kokountabel; Peran ruang non-Hausdorff di geometri aljabar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi kolom pada dua titik ({a, b}, τ_a) tepat adalah ruang Sierpiński {∅, {a}, {a, b}}, yang menjadi prototipe ruang T₀ tidak T₁ paling kecil (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi hubungan struktural antara ruang terkenal dan keluarga Buku 07. 2. Gunakan sifat yang sudah terbukti untuk menganalisisnya secara cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada topologi Zariski di geometri aljabar (kasus kurva 1 dimensi A¹), seluruh himpunan tertutup sejati adalah himpunan hingga — artinya topologi Zariski di A¹ tepat adalah topologi kofinit τ_cf! Latihan: mengapa dua kurva/titik di A¹ dengan topologi Zariski tidak dapat dipisahkan secara Hausdorff?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyebut keterkaitan konseptual ke geometri aljabar tanpa memperluas ke skema.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan relevansi nyata topologi non-Hausdorff modern (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap topologi kolom dan kofinit hanya buatan buatan tanpa pemakaian di bidang lain.</p>
  </details>
  <details>
  <summary><h3>C. Topologi kokountabel sebagai penguji sifat barisan vs jaring</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi kokountabel sebagai penguji sifat barisan vs jaring secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi khusus dan contoh penyangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan τ_cf (komplemen hingga) dengan τ_cc (komplemen terhitung) pada R untuk menunjukkan kegagalan barisan.</p>
  <h4>Poin bahasan</h4>
  <p>τ_cc = {∅} ∪ {U ⊆ R : R \ U terhitung}; Barisan konvergen ⇔ akhirnya konstan!; Namun bukan topologi diskrit!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan tak terhitung R dengan topologi kokountabel τ_cc, sebuah barisan (x_n) konvergen ke x tepat bila akhirnya konstan (seperti di R_disc!), meskipun τ_cc ≠ τ_disc dan τ_cc bukan Hausdorff (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan x_n → x; bentuk U = R \ {x_n : x_n ≠ x}. 2. Karena himpunan nilai barisan terhitung, U ∈ τ_cc dan x ∈ U. 3. Maka x_n ∈ U untuk n ≥ N memaksa x_n = x!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akibat dahsyatnya: peta identitas id : (R, τ_cc) → (R, τ_R) mengawetkan SEMUA barisan konvergen (karena barisan konstan pasti konvergen di R!), namun id TIDAK kontinu karena (0, 1) tidak kokountabel! Latihan: buktikan bahwa (R, τ_cc) tidak first-countable.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan batas mutlak kekuatan barisan di luar ruang metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak pengamatan perbandingan barisan Buku 07 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi yang mengawetkan limit semua barisan selalu kontinu pada ruang topologi umum.</p>
  </details>
  <details>
  <summary><h3>D. Uji mandiri: apakah sifat topologis bertahan di semua keluarga?</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas uji mandiri: apakah sifat topologis bertahan di semua keluarga? secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi khusus dan contoh penyangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan matriks evaluasi cepat bagi pembaca untuk menilai klaim 'berlaku untuk semua ruang topologi'.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan checklist 5 ruang: Ind, Disc, Col, Cof, Ord; Bila lolos semua 5, coba buktikan umum; Bila gagal 1, selesai — klaim salah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 5-keluarga (indiskrit, diskrit, kolom, kofinit, urutan) menangkap sebagian besar kegagalan intuitif pada teori topologi umum dasar (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca pernyataan uji. 2. Substitusi secara berurutan ke {indiskrit, diskrit, kolom τ_p, kofinit τ_cf, urutan R/R²_lex}. 3. Catat pertama kali pernyataan gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pernyataan 'setiap ruang T₁ yang terhubung bersifat tak terhitung': cek indiskrit (bukan T₁), diskrit (tak terhubung), kolom (bukan T₁), kofinit N_cf (T₁, terhubung, TERHITUNG!). Gagal di N_cf! Latihan: uji pernyataan 'setiap ruang Hausdorff yang terhitung bersifat diskrit' (petunjuk: coba Q!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tentu checklist ini tidak menggantikan bukti formal, tetapi sangat efektif untuk saringan awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan mental analitis sebelum studi kasus akhir Bab 18 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada 1 contoh benar lalu mengklaim pernyataan umum terbukti.</p>
  </details>
  <details>
  <summary><h3>E. Transisi menuju konstruksi Buku 08</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas transisi menuju konstruksi buku 08 secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi khusus dan contoh penyangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum bagaimana seluruh ruang baku Buku 07 akan menjadi bahan dasar untuk membuat subruang, produk, dan kuosien di Buku 08.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang dari R dan R²_lex; Produk X × Y (misal Sorgenfrey²); Kuosien dan perekatan titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Buku 08, ruang baku Buku 07 digabungkan melalui operasi subruang, produk, dan kuosien untuk menghasilkan ruang topologi berdimensi lebih tinggi (Munkres, 2000, Bab 2, §15–22).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuasai seluruh sifat ruang tunggal (Buku 07). 2. Lanjut ke konstruksi ruang baru (Buku 08). 3. Bandingkan sifat yang awet dan yang hilang setelah konstruksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai bocoran: Sorgenfrey R_l bersifat normal (T₄), namun produknya R_l × R_l ternyata tidak normal! Latihan: tulis dua perbedaan antara sifat ruang asal dan ruang hasil konstruksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membahas teori produk/kuosien secara formal di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan resmi dari Buku 07 menuju Buku 08 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke Buku 08 tanpa menguasai topologi urutan dan kofinit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus topologi urutan pada himpunan hingga</h2></summary>
<p><strong>Catatan:</strong> Studi kasus penutup yang membuktikan dan memverifikasi secara langsung runtuhnya topologi urutan pada himpunan hingga ke topologi diskrit, sekaligus membandingkannya dengan seluruh keluarga topologi lain pada n = 1, 2, 3, dan 4.</p>
  <details>
  <summary><h3>A. Pengaturan masalah pada himpunan terurut hingga X_n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pengaturan masalah pada himpunan terurut hingga x_n secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus topologi urutan pada himpunan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan X_n = {a₁ &lt; a₂ &lt; ... &lt; a_n} dengan urutan total ketat untuk n = 1, 2, 3, 4.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen terurut ketat a₁ &lt; a₂ &lt; ... &lt; a_n; Minimum a₁ dan maksimum a_n selalu ada; Tidak ada celah kepadatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap himpunan hingga tak kosong dengan urutan total, setiap elemen bukan-terkecil memiliki predecessor langsung a_{i-1} dan setiap elemen bukan-terbesar memiliki successor langsung a_{i+1} (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri label elemen sesuai urutan naik a₁ &lt; a₂ &lt; ... &lt; a_n. 2. Identifikasi kasus n = 1 (diskrit trivial). 3. Analisis kasus n ≥ 2 menggunakan basis tiga-tipe.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4, X₄ = {a₁ &lt; a₂ &lt; a₃ &lt; a₄} memiliki total 2⁴ = 16 himpunan bagian dan 4! = 24 kemungkinan urutan total berbeda; semuanya menghasilkan topologi yang identik! Latihan: jelaskan mengapa urutan a₄ &lt; a₂ &lt; a₁ &lt; a₃ pada himpunan yang sama tetap menghasilkan topologi diskrit yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus urutan parsial (poset) tidak dibahas sebagai topologi urutan baku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus penuh Buku 07 dengan kasus paling konkret (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira permutasi urutan pada himpunan hingga dapat mengubah topologi urutan yang dihasilkan.</p>
  </details>
  <details>
  <summary><h3>B. Bukti konstruktif τ_ord(X_n) = τ_disc(X_n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas bukti konstruktif τ_ord(x_n) = τ_disc(x_n) secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus topologi urutan pada himpunan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan secara eksplisit anggota basis B_ord yang mengisolasi setiap titik tunggal a_i ∈ X_n.</p>
  <h4>Poin bahasan</h4>
  <p>{a₁} = [a₁, a₂); {a_i} = (a_{i-1}, a_{i+1}) untuk 1 &lt; i &lt; n; {a_n} = (a_{n-1}, a_n].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 2, setiap titik tunggal {a_i} pada (X_n, &lt;) adalah anggota langsung basis B_ord; oleh karena itu P(X_n) ⊆ τ_ord(X_n) ⊆ P(X_n) (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis basis untuk ujung kiri a₁. 2. Tulis basis untuk semua titik tengah a_i. 3. Tulis basis untuk ujung kanan a_n. 4. Ambil gabungan sebarang titik tunggal untuk membangun seluruh A ⊆ X_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 3 ({1 &lt; 2 &lt; 3}): [1, 2) = {1}, (1, 3) = {2}, dan (2, 3] = {3}. Gabungannya langsung menghasilkan semua 2³ = 8 anggota P({1, 2, 3})! Latihan: hitung seluruh 6 anggota basis non-kosong pada X₃ sebelum penggabungan (termasuk [1, 3) = {1, 2} dan (1, 3] = {2, 3}).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk n = 1, definisi langsung menetapkan τ = {∅, {a₁}} = τ_disc.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan bukti final tanpa celah bagi hasil Bab 7D dan Bab 14E (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa (1, 3] = {2, 3} dan [1, 3) = {1, 2} juga sah masuk basis (redundan tetapi tetap bagian dari B_ord).</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan subbasis sinar kanan dan kiri pada X_n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan subbasis sinar kanan dan kiri pada x_n secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus topologi urutan pada himpunan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa topologi yang muncul bila kita HANYA memakai sinar atas {(a_i, ∞)} (bukan keduanya!) pada X_n.</p>
  <h4>Poin bahasan</h4>
  <p>τ_+ pada X_n = topologi rantai bersarang!; τ_− pada X_n = topologi rantai terbalik!; Supremum τ_+ ∨ τ_− = τ_disc!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada X_n = {1 &lt; ... &lt; n}, topologi sinar atas τ_+ = {∅, {n}, {n−1, n}, ..., {1, ..., n}} adalah topologi rantai berukuran n + 1, bersifat T₀ tetapi gagal T₁ (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh sinar atas {x : x &gt; a_i}. 2. Daftarkan seluruh sinar bawah {x : x &lt; a_i}. 3. Iris setiap pasang sinar berlawanan untuk melihat munculnya seluruh titik tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X₃ = {1, 2, 3}: τ_+ = {∅, {3}, {2, 3}, {1, 2, 3}} (rantai ukuran 4!) dan τ_− = {∅, {1}, {1, 2}, {1, 2, 3}} (rantai ukuran 4!). Supremum keduanya τ_+ ∨ τ_− tepat menghasilkan seluruh τ_disc (ukuran 8)! Latihan: hitung τ_+ ∩ τ_− pada X₃.</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab latihan: τ_+ ∩ τ_− = {∅, {1, 2, 3}} = τ_ind!</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dengan dramatis bagaimana dua topologi rantai non-T₁ bergabung melahirkan ruang Hausdorff diskrit (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan τ_+ ∩ τ_− masih memuat satu titik tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan lengkap semua keluarga pada X₃ dan X₄</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan lengkap semua keluarga pada x₃ dan x₄ secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus topologi urutan pada himpunan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan seluruh keluarga Buku 07 (diskrit, indiskrit, kolom, excluded, kofinit, urutan, sinar) dalam satu tabel angka eksak untuk n = 3 dan n = 4.</p>
  <h4>Poin bahasan</h4>
  <p>Diskrit = Kofinit = Urutan: 8 (n=3), 16 (n=4); Kolom = Excluded: 5 (n=3), 9 (n=4); Sinar τ_+ dan τ_−: 4 (n=3), 5 (n=4); Indiskrit: 2 (n=3), 2 (n=4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran masing-masing topologi pada himpunan hingga n elemen (n ≥ 2): |τ_ind| = 2, |τ_+| = n + 1, |τ_p| = 1 + 2^{n−1}, dan |τ_disc| = 2^n (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi n = 3 dan n = 4 ke keempat rumus. 2. Bandingkan mana yang bersifat T₀, T₁, T₂, dan terhubung. 3. Pastikan semua nilai selaras dengan Buku 06 Bab 18.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 4: |τ_ind| = 2, |τ_+| = 5, |τ_p| = 9, |τ_disc| = 16! Perhatikan bahwa dari T(4) = 355 topologi berlabel pada 4 titik, hanya 1 yang Hausdorff (diskrit/urutan/kofinit). Latihan: hitung keempat nilai ukuran tersebut untuk n = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka 2, 6, 17, 32 untuk n = 5 dapat dicek langsung dari rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07 secara numerik tepat ke Buku 06 Bab 16 & 18 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira |τ_p| selalu lebih kecil dari |τ_+| untuk n besar (sebenarnya 1 + 2^{n-1} meledak eksponensial jauh melampaui n + 1!).</p>
  </details>
  <details>
  <summary><h3>E. Topologi urutan dari relasi preorder (rantai bertingkat) vs urutan total</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi urutan dari relasi preorder (rantai bertingkat) vs urutan total secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus topologi urutan pada himpunan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana melonggarkan urutan total menjadi preorder (membolehkan elemen imbang) memulihkan kembali topologi non-diskrit pada himpunan hingga!</p>
  <h4>Poin bahasan</h4>
  <p>Elemen setara a ~ b tidak terpisahkan; Contoh: skor sama pada X₃ = {1 ~ 2 &lt; 3}; Hasil: {∅, {1, 2}, {3}, {1, 2, 3}}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan hingga dengan urutan lemah (total preorder) yang memiliki kelas ekivalensi beranggotakan ≥ 2, topologi sinar kiri dan kanan membangun topologi partisi yang tidak diskrit dan bukan T₀ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan elemen imbang ke dalam kelas ekivalensi. 2. Bentuk selang terbuka berdasarkan urutan antar kelas. 3. Amati bahwa anggota dalam satu kelas memiliki lingkungan terbuka identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada peringkat X₃ = {ani = budi &lt; citra}, tidak ada selang yang dapat memisahkan ani dari budi; topologi yang terbentuk adalah {∅, {ani, budi}, {citra}, X₃} (non-T₀, terputus, dan tidak diskrit!). Latihan: cari topologi yang muncul pada peringkat 4 elemen dengan urutan {a = b &lt; c = d}.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan jembatan alami ke cabang Logika Matematika (relasi ekivalensi & preorder).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan pembaca mengenai alasan syarat ketat urutan total di Bab 7A (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengurutkan dua elemen imbang seolah keduanya berbeda dalam urutan total.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa penuntasan Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas daftar periksa penuntasan buku 07 secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus topologi urutan pada himpunan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup Buku 07 dengan evaluasi penguasaan seluruh tiga keluarga baku dan verifikasi kesiapan menuju Buku 08.</p>
  <h4>Poin bahasan</h4>
  <p>Menguasai definisi & basis diskrit, indiskrit, kolom, kofinit, urutan; Mampu menyajikan bukti atau penyangkal cepat; Siap masuk Buku 08 (subruang, produk, kuosien).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompetensi tuntas Buku 07 tercapai ketika pembaca dapat (a) menjelaskan sifat separasi/kompak/terhubung keenam ruang baku, (b) memilih penyangkal tepat bagi dugaan keliru, dan (c) membuktikan τ_ord(X_n) = τ_disc(X_n) untuk himpunan hingga (Munkres, 2000; Sutherland, 2009; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekonstruksi tabel sifat Bab 11 tanpa melihat buku. 2. Buktikan ulang satu teorema masing-masing dari Bab 4, 5, dan 8. 3. Lanjut ke Buku 08.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan penutup: buat satu himpunan beranggotakan tepat 4 elemen dan bangun dua topologi berbeda (satu T₀ non-T₁ dan satu non-T₀ terputus) menggunakan konstruksi Buku 07. Latihan: sebutkan nama resmi dan basis minimal masing-masing topologi buatan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas akhir Buku 07; seluruh topik subruang, produk, dan kuosien dilanjutkan pada Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan rangkaian Buku 07 secara utuh (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lanjut ke topologi kuosien Buku 08 tanpa menguasai contoh non-Hausdorff.</p>
  </details>
</details>
