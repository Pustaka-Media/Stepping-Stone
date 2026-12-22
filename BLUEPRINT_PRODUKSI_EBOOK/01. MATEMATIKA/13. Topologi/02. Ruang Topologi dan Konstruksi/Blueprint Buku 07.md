<h1>Topologi Diskrit, Kolom, dan Topologi Urutan</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 13. Topologi — Kelompok 02. Ruang Topologi dan Konstruksi — Blueprint Buku 07 (18 bab, 91 subbab).</p>

<p><strong>Batas Cakupan:</strong> tiga keluarga topologi baku — diskrit, kolom (titik tertentu / <em>particular point topology</em>), dan topologi urutan — beserta basis, sifat keterbukaan, pemisahan, keterhubungan, kekompakan, dan titik terisolasi; teori relasi serta urutan parsial menjadi milik cabang Logika Matematika Buku 26–28, dan konstruksi subruang, produk, serta kuotient menjadi milik Buku 08.</p>

<p><strong>Catatan Istilah:</strong> Dalam seri ini, <em>topologi kolom</em> merujuk pada <em>particular point topology</em> (topologi inklusi titik), yaitu τ<sub>p</sub> = {∅} ∪ {U ⊆ X : p ∈ U} untuk titik khusus p ∈ X.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Armstrong, M. A. (1983). <em>Basic Topology</em>. Springer.</li>
<li>Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall.</li>
<li>Steen, L. A., &amp; Seebach, J. A. (1995). <em>Counterexamples in Topology</em>. Dover Publications.</li>
<li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (Ed. 2). Oxford University Press.</li>
<li>Willard, S. (2004). <em>General Topology</em>. Dover Publications.</li>
</ul>

<h2>Daftar Bab Buku 07</h2>

<details>
<summary><h2>Bab 1: Gagasan topologi baku</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan tiga keluarga topologi baku — diskrit, tak diskrit/kolom, dan topologi urutan — sebagai ruang uji utama dalam topologi umum.</p>
  <details>
  <summary><h3>A. Contoh yang selalu dipakai sebagai pembanding</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — A. Contoh yang selalu dipakai sebagai pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan topologi diskrit, tak diskrit, kolom (titik tertentu), dan urutan sebagai alat uji cepat bagi setiap definisi baru.</p>
  <h4>Poin bahasan</h4><p>Peran contoh ekstrem τ_d dan τ_i; peran topologi titik tertentu τ_p; peran topologi urutan ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga ruang baku dipakai untuk menguji apakah suatu sifat topologi benar secara umum atau hanya kebetulan berlaku pada ℝ (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap definisi sifat baru P, uji berturut-turut pada (X, τ_i), (X, τ_d), (X, τ_p), dan (ℝ, τ_urutan) guna melihat batas keberlakuan P.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan sifat P adalah &#x27;setiap singleton tertutup&#x27;: lulus di τ_d dan ℝ_urutan, gagal di τ_i (|X| ≥ 2) dan gagal di τ_p untuk titik p sendiri. Latihan: Uji sifat &#x27;setiap himpunan tak kosong memuat titik dalam tak kosong&#x27; pada keempat keluarga tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tiga keluarga baku; teori relasi dan urutan parsial mendalam berada di Logika Matematika Buku 26–28.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konstruksi abstrak ruang topologi dari Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Menguji klaim topologi hanya pada ℝ lalu menganggapnya berlaku di semua ruang topologi.</p>
  </details>
  <details>
  <summary><h3>B. Mengenal istilah topologi kolom (titik tertentu)</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — B. Mengenal istilah topologi kolom (titik tertentu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan istilah &#x27;topologi kolom&#x27; dalam seri ini dengan istilah baku particular point topology.</p>
  <h4>Poin bahasan</h4><p>Definisi τ_p = {∅} ∪ {U ⊆ X : p ∈ U}; kesamaan dengan inklusi titik; perbedaan terhadap topologi kofinit.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan X dengan titik khusus p ∈ X, topologi titik tertentu didefinisikan sebagai τ_p = {∅} ∪ {U ⊆ X : p ∈ U} (Steen dan Seebach, 1995, Bagian II, Contoh 8–10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan satu titik pusat p ∈ X, masukkan ∅, lalu masukkan seluruh subhimpunan X yang memuat p sebagai anggota τ_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b, c} dengan p = a: τ_a = {∅, {a}, {a, b}, {a, c}, X}, sehingga |τ_a| = 5 = 1 + 2². Latihan: Tuliskan seluruh anggota τ_p untuk X = {1, 2, 3, 4} dengan p = 1 dan verifikasi |τ_p| = 9.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dasar dan perbedaan istilah; belum membahas titik tertutup ekstrem di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan definisi utama bagi Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira &#x27;topologi kolom&#x27; berarti kisi matriks atau himpunan terbatas pada kolom tabel.</p>
  </details>
  <details>
  <summary><h3>C. Meninjau urutan linear sebagai sumber selang terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — C. Meninjau urutan linear sebagai sumber selang terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan relasi urutan total (kurang dari) pada suatu himpunan dengan gagasan selang terbuka sebagai pembangkit topologi.</p>
  <h4>Poin bahasan</h4><p>Syarat urutan total (trikotomi, transitif, irrefleksif); selang terbuka (a, b); ekstensi garis bilangan ke himpunan terurut lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan total ketat pada X memungkinkan pendefinisian selang terbuka (a, b) = {x ∈ X : a lebih awal dari x lebih awal dari b} sebagai pembangun basis (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga syarat urutan total ketat pada pasangan elemen, lalu definisikan keluarga selang terbuka di antara pasangan a, b ∈ X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {1, 2, 3, 4} dengan urutan biasa, selang (1, 4) = {2, 3} dan (1, 2) = ∅. Latihan: Daftarkan seluruh selang terbuka tak kosong pada X = {1, 2, 3, 4, 5}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aksioma Zorn atau teori himpunan terurut baik (ada di Buku 26–28).</p>
  <h4>Keterkaitan</h4><p>Mengantar konstruksi basis urutan lengkap di Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membentuk topologi urutan dari urutan parsial yang tidak memenuhi hukum trikotomi.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan ketajaman atau kehalusan antar topologi</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — D. Membandingkan ketajaman atau kehalusan antar topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan inklusi τ_i ⊆ τ_p ⊆ τ_d pada himpunan X yang sama untuk membaca seberapa banyak himpunan terbuka yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Definisi lebih halus (finer) dan lebih kasar (coarser); ekstrem paling kasar τ_i dan paling halus τ_d.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi τ₂ disebut lebih halus dari τ₁ bila τ₁ ⊆ τ₂; untuk setiap himpunan X berlaku τ_i ⊆ τ ⊆ τ_d (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji inklusi dua arah τ₁ ⊆ τ₂ dan τ₂ ⊆ τ₁ dengan memeriksa apakah ada satu himpunan saksi U ∈ τ₁ \ τ₂ atau V ∈ τ₂ \ τ₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b, c}, τ_i = {∅, X} ⊂ τ_a = {∅, {a}, {a, b}, {a, c}, X} ⊂ τ_d = P(X), sedangkan τ_a dan τ_b tak dapat dibandingkan karena {a} ∉ τ_b dan {b} ∉ τ_a. Latihan: Cek keterbandingan antara τ_urutan dan τ_d pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada inklusi himpunan terbuka; belum membahas kekompakan atau keterhubungan.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali dalam perbandingan tiga keluarga pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua pasangan topologi pada X pasti dapat dibandingkan satu sama lain.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengenali keluarga dari satu contoh terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — E. Latihan mengenali keluarga dari satu contoh terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi keluarga topologi yang mungkin atau mustahil berdasarkan informasi satu himpunan terbuka atau tertutup yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Eliminasi kandidat memakai satu saksi terbuka; membaca konsekuensi keterbukaan singleton.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika suatu singleton {x} tidak terbuka, maka ruang bukan topologi diskrit; jika ada U tak trivial terbuka, ruang bukan tak diskrit (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan himpunan saksi U yang diketahui terhadap ciri wajib masing-masing keluarga: semua terbuka (diskrit), hanya ∅ dan X (tak diskrit), semua memuat p (kolom), atau selang (urutan).</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui {b} terbuka pada X = {a, b, c} dan {b} bukan titik khusus yang ditentukan: hal ini langsung menggugurkan τ_i serta τ_a (karena a ∉ {b}). Latihan: Tentukan keluarga mana dari {τ_d, τ_i, τ_a} yang masih mungkin jika {a, b} terbuka namun {a} tidak terbuka.</p>
  <h4>Batas Cakupan</h4><p>Latihan klasifikasi kualitatif tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan terstruktur di Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memastikan sebuah ruang adalah diskrit hanya karena satu singleton kebetulan terbuka.</p>
  </details>
  <details>
  <summary><h3>F. Menyiapkan peta perbandingan ke Buku 08</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — F. Menyiapkan peta perbandingan ke Buku 08.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui batas peran Buku 07 sebelum beralih ke konstruksi subruang, produk, dan kuotient pada Buku 08.</p>
  <h4>Poin bahasan</h4><p>Tiga keluarga baku sebagai bahan mentah; jembatan ke topologi subruang; catatan cakupan.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi baku seperti ℝ dan diskrit menjadi blok pembangun utama saat membentuk ruang produk X × Y dan subruang A ⊆ X (Armstrong, 1983, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat pasangan (X, τ) yang akan diwariskan ke Buku 08 beserta satu ciri pembeda utamanya (keterbukaan titik, pemisahan, atau basis selang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh jembatan: produk dua garis ℝ_urutan × ℝ_urutan menghasilkan bidang Euclidean ℝ²; sedangkan subruang {0} ∪ {1/n : n ≥ 1} memperlihatkan titik terisolasi. Latihan: Sebutkan apakah ruang τ_d × τ_d menghasilkan topologi diskrit pada X × Y.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi orientasi lintas buku; pembuktian ruang produk dan kuotient berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 1 yang menautkan alur Buku 06 → 07 → 08.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari detail topologi produk dan kuotient secara penuh sebelum menuntaskan tiga keluarga dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Topologi diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas topologi diskrit τ_d = P(X) di mana setiap subhimpunan terbuka, basisnya adalah singleton, dan setiap fungsi keluar darinya selalu kontinu.</p>
  <details>
  <summary><h3>A. Semua himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — A. Semua himpunan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa himpunan kuasa P(X) selalu memenuhi ketiga aksioma topologi pada sembarang himpunan X.</p>
  <h4>Poin bahasan</h4><p>Definisi τ_d = P(X); verifikasi ∅, X, gabungan, irisan; setiap himpunan sekaligus terbuka dan tertutup (clopen).</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi diskrit pada X adalah τ_d = P(X), yaitu seluruh subhimpunan X, sehingga komplemen setiap U ∈ P(X) juga berada di P(X) (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis U ⊆ X sembarang; tunjukkan ∅, X ∈ P(X), gabungan koleksi subhimpunan tetap subhimpunan X, dan irisan berhingga subhimpunan tetap subhimpunan X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {1, 2, 3}, τ_d memiliki 2³ = 8 anggota, dan himpunan {1, 3} sekaligus terbuka dan tertutup karena komplemennya {2} ∈ τ_d. Latihan: Hitung |τ_d| untuk X ber-5 elemen dan tunjukkan mengapa {2, 4} bersifat clopen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cardinal tak terhitung lanjut (ranah Logika Matematika).</p>
  <h4>Keterkaitan</h4><p>Menjadi kutub paling halus pada seluruh perbandingan Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira topologi diskrit hanya bisa didefinisikan pada himpunan berhingga.</p>
  </details>
  <details>
  <summary><h3>B. Basis singleton dan sifat lokalnya</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — B. Basis singleton dan sifat lokalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa koleksi seluruh singleton ℬ = {{x} : x ∈ X} membentuk basis minimal tunggal untuk topologi diskrit.</p>
  <h4>Poin bahasan</h4><p>Verifikasi aksioma (B1) dan (B2); gabungan singleton membentuk semua U; sifat ketunggalan basis minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang diskrit (X, τ_d), koleksi singleton {{x} : x ∈ X} merupakan basis terkecil yang menghasilkan P(X) (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji (B1): ⋃_{x∈X} {x} = X; uji (B2): untuk {x} ∩ {y}, jika x = y maka irisannya {x} ∈ ℬ, dan jika x ≠ y maka irisannya ∅ (vacuous); terakhir nyatakan setiap U = ⋃_{x∈U} {x}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b, c}, ℬ = {{a}, {b}, {c}} membangkitkan {a, c} = {a} ∪ {c}. Menghapus {c} langsung merusak (B1) karena c tak tercakup. Latihan: Buktikan tidak ada basis untuk (ℕ, τ_d) yang lebih kecil secara inklusi daripada {{n} : n ∈ ℕ}.</p>
  <h4>Batas Cakupan</h4><p>Basis yang diuji khusus pada ruang diskrit; perbandingan umum basis berada di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam Bab 16 untuk menjelaskan titik terisolasi.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan ∅ atau pasangan dua titik {a, b} ketika diminta menuliskan basis minimal diskrit.</p>
  </details>
  <details>
  <summary><h3>C. Metrik diskrit sebagai pembangkit τ_d</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — C. Metrik diskrit sebagai pembangkit τ_d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan topologi diskrit kembali ke metrik diskrit d_d(x, y) dari Buku 05 guna memperlihatkan sifat metrisabelnya.</p>
  <h4>Poin bahasan</h4><p>Rumus metrik diskrit d_d; bola terbuka B(x, 1/2) = {x}; bukti τ(d_d) = P(X).</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik diskrit d_d(x, y) = 0 jika x = y dan 1 jika x ≠ y selalu menginduksi topologi diskrit pada sembarang himpunan X (Willard, 2004, Bab 2, §3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sembarang x ∈ X dan pilih jari-jari r = 1/2; periksa himpunan {y ∈ X : d_d(x, y) kurang dari 1/2} = {x}, lalu simpulkan setiap singleton terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ dengan metrik diskrit, bola terbuka B(3,14; 0,8) hanya berisi {3,14}, sedangkan B(3,14; 1,5) berisi seluruh ℝ. Latihan: Buktikan bahwa bola terbuka B(x, r) untuk 0 kurang dari r ≤ 1 selalu tepat sama dengan {x}.</p>
  <h4>Batas Cakupan</h4><p>Hanya memverifikasi penginduksian topologi; kesetaraan metrik telah dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 05 (metrik) dengan Buku 07 (topologi abstrak).</p>
  <h4>Kesalahan umum</h4><p>Memilih jari-jari r = 2 saat ingin mengisolasi titik tunggal {x} pada metrik diskrit.</p>
  </details>
  <details>
  <summary><h3>D. Kontinuitas setiap fungsi dari ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — D. Kontinuitas setiap fungsi dari ruang diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap fungsi f: (X, τ_d) → (Y, τ_Y) otomatis kontinu tanpa bergantung pada bentuk τ_Y.</p>
  <h4>Poin bahasan</h4><p>Definisi kontinuitas via prapeta; bukti f⁻¹(V) ∈ P(X); catatan arah sebaliknya tidak selalu kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu fungsi f: X → Y kontinu bila prapeta f⁻¹(V) terbuka di X untuk setiap V terbuka di Y; bila domainnya diskrit, syarat ini selalu terpenuhi (Munkres, 2000, Bab 2, §18).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sembarang V ∈ τ_Y, tulis prapeta f⁻¹(V) ⊆ X, lalu gunakan fakta P(X) = τ_d untuk menyimpulkan f⁻¹(V) terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi tangga f: (ℝ, τ_d) → (ℝ, τ_baku) dengan f(x) = 0 untuk x ≤ 0 dan f(x) = 1 untuk x positif menjadi kontinu! Prapeta (−0,5; 0,5) adalah (−∞, 0] ∈ P(ℝ). Latihan: Berikan contoh fungsi g: (ℝ, τ_baku) → (ℝ, τ_d) yang tidak kontinu.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat fungsi keluar dari ruang diskrit; sifat kontinu lanjutan dipelajari setelah Buku 08.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada tabel sifat topologi khusus Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi dari ruang diskrit ke ruang lain kontinu hanya bila rumusnya tidak meloncat.</p>
  </details>
  <details>
  <summary><h3>E. Konvergensi barisan yang akhirnya konstan</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — E. Konvergensi barisan yang akhirnya konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa barisan pada ruang diskrit hanya konvergen jika suku-sukunya akhirnya tetap di titik limit.</p>
  <h4>Poin bahasan</h4><p>Lingkungan terbuka {L}; definisi konvergensi barisan; ketunggalan limit (Hausdorff).</p>
  <h4>Definisi &amp; notasi</h4><p>Di ruang diskrit (X, τ_d), barisan (x_n) konvergen ke L jika dan hanya jika ada N sehingga x_n = L untuk semua n ≥ N (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih lingkungan terbuka paling sempit U = {L} sekitar titik limit L; terapkan definisi konvergensi untuk memperoleh N sedemikian sehingga x_n ∈ {L} bagi semua n ≥ N.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan x_n = 1/n pada (ℝ, τ_d) tidak konvergen ke 0 sebab untuk setiap n ≥ 1, x_n ≠ 0 sehingga x_n ∉ {0}. Latihan: Tentukan apakah barisan y_n = ⌊1/n⌋ konvergen ke 0 pada (ℝ, τ_d).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas barisan biasa; jaring (net) dan filter bukan cakupan Buku 07.</p>
  <h4>Keterkaitan</h4><p>Berlawanan tajam dengan konvergensi pada ruang tak diskrit di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap barisan 1/n tetap konvergen ke 0 di setiap topologi pada ℝ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Topologi tak diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kutub paling kasar τ_i = {∅, X} (topologi trivial/indiskrit), di mana tidak ada dua titik berbeda yang dapat dipisahkan oleh himpunan terbuka.</p>
  <details>
  <summary><h3>A. Hanya kosong dan seluruh ruang</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — A. Hanya kosong dan seluruh ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan keluarga dua anggota τ_i = {∅, X} selalu sah sebagai topologi terkecil pada sembarang himpunan X.</p>
  <h4>Poin bahasan</h4><p>Definisi τ_i = {∅, X}; bukti memenuhi 3 aksioma; batas |τ_i| = 1 jika X = ∅ dan 2 jika |X| ≥ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi tak diskrit (indiskrit/trivial) pada X adalah τ_i = {∅, X} dan merupakan subhimpunan dari setiap topologi lain pada X (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan ∅ ∈ τ_i dan X ∈ τ_i; lalu periksa bahwa hasil gabungan dan irisan dari anggota {∅, X} hanya dapat bernilai ∅ atau X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b, c}, himpunan tertutupnya juga hanya ∅ dan X; subhimpunan {a, b} tidak terbuka maupun tertutup. Latihan: Tentukan berapa banyak anggota τ_i bila X = ∅ (hati-hati: ∅ = X).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan Kolmogorov lanjut di luar dasar T₀/T₁/Hausdorff.</p>
  <h4>Keterkaitan</h4><p>Kutub pembanding langsung bagi topologi diskrit di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyebut {a, b} tertutup pada (X, τ_i) hanya karena tidak terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Basis tunggal dan sifat tak metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — B. Basis tunggal dan sifat tak metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan basis minimal τ_i adalah {X} serta menunjukkan mengapa ruang tak diskrit dengan |X| ≥ 2 tak pernah berasal dari metrik.</p>
  <h4>Poin bahasan</h4><p>Basis tunggal ℬ = {X}; kegagalan sifat T₀ dan Hausdorff; akibat tak metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang metrik memisahkan titik berbeda dengan bola terbuka saling lepas, sehingga (X, τ_i) dengan |X| ≥ 2 tidak metrisabel (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua titik berbeda x ≠ y di X; catat satu-satunya lingkungan terbuka yang memuat x adalah X, dan perhatikan y ∈ X sehingga pemisahan mustahil dilakukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {1, 2} dengan τ_i = {∅, {1, 2}}, tidak ada metrik d dengan d(1, 2) positif yang dapat membuat bola B(1, r) terpisah dari {2} sekaligus terbuka. Latihan: Jelaskan apakah fungsi pseudo-metrik ρ(x, y) = 0 bisa menginduksi τ_i.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi bukti negatif metrisabilitas dasar; teorema Urysohn berada jauh di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam Bab 12 untuk mematahkan miskonsepsi &#x27;setiap topologi punya metrik&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengira topologi tak diskrit dapat diperoleh dari metrik dengan membuat jarak semua titik sangat kecil.</p>
  </details>
  <details>
  <summary><h3>C. Kontinuitas setiap fungsi menuju ruang tak diskrit</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — C. Kontinuitas setiap fungsi menuju ruang tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan sifat dual terhadap Bab 2.D: setiap fungsi f: (X, τ_X) → (Y, τ_i) selalu kontinu ke mana pun asalnya.</p>
  <h4>Poin bahasan</h4><p>Prapeta hanya ∅ atau X; dualitas dengan ruang diskrit sebagai domain; contoh fungsi loncat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kodomain ruang bertopologi tak diskrit τ_i, maka f⁻¹(∅) = ∅ dan f⁻¹(Y) = X keduanya pasti terbuka di domain mana pun (Munkres, 2000, Bab 2, §18).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh V ∈ τ_i (yakni ∅ dan Y), hitung f⁻¹(∅) = ∅ dan f⁻¹(Y) = X, lalu simpulkan keduanya pasti termasuk di τ_X.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi g: (ℝ, τ_baku) → (ℝ, τ_i) dengan g(x) = 1 untuk x rasional dan g(x) = 0 untuk x irasional (fungsi Dirichlet) menjadi kontinu! Latihan: Cek kontinuitas fungsi identitas id: (ℝ, τ_i) → (ℝ, τ_baku).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arah kodomain tak diskrit; homeomorfisma penuh bukan target utama bab ini.</p>
  <h4>Keterkaitan</h4><p>Dipasangkan secara simetris dengan Bab 2.D dalam tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan aturan &#x27;domain diskrit selalu kontinu&#x27; dengan &#x27;kodomain diskrit selalu kontinu&#x27;.</p>
  </details>
  <details>
  <summary><h3>D. Konvergensi barisan menuju setiap titik ruang</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — D. Konvergensi barisan menuju setiap titik ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati fenomena ekstrem di mana setiap barisan pada (X, τ_i) konvergen ke seluruh titik di dalam X sekaligus.</p>
  <h4>Poin bahasan</h4><p>Satu-satunya lingkungan terbuka titik L adalah X; non-ketunggalan limit; kontras dengan Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4><p>Di ruang tak diskrit (X, τ_i), untuk setiap barisan (x_n) dan setiap L ∈ X berlaku x_n ∈ X untuk semua n ≥ 1, sehingga limit tidak tunggal bila |X| ≥ 2 (Willard, 2004, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sembarang titik L ∈ X, ambil satu-satunya lingkungan terbuka U = X yang memuat L, lalu tunjukkan N = 1 sudah memenuhi x_n ∈ U untuk semua n ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {merah, biru} dengan τ_i, barisan konstan x_n = merah konvergen ke merah sekaligus konvergen ke biru! Latihan: Berikan contoh barisan pada (ℕ, τ_i) dan daftar tiga titik limit berbeda baginya.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan pentingnya sifat Hausdorff bagi ketunggalan limit.</p>
  <h4>Keterkaitan</h4><p>Berkebalikan penuh dengan Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan limit barisan yang konvergen pasti selalu tunggal di semua ruang topologi.</p>
  </details>
  <details>
  <summary><h3>E. Penutup himpunan dan keterhubungan trivial</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — E. Penutup himpunan dan keterhubungan trivial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penutup (closure) himpunan tak kosong di τ_i sebagai seluruh X dan melihat sifat padatnya (dense).</p>
  <h4>Poin bahasan</h4><p>Penutup cl(A) = X untuk semua A ≠ ∅; himpunan interior int(A) = ∅ untuk semua A ≠ X; selalu terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam topologi tak diskrit, setiap subhimpunan tak kosong A ⊆ X padat karena satu-satunya himpunan tertutup yang memuat A adalah X (Steen dan Seebach, 1995, Bagian II, Contoh 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk A ⊆ X tak kosong, kumpulkan semua himpunan tertutup F ⊇ A (hanya X) dan ambil irisannya untuk memperoleh cl(A) = X; untuk A ≠ X ambil gabungan semua U ⊆ A (hanya ∅) untuk memperoleh int(A) = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b, c} dengan τ_i, A = {a} memiliki int({a}) = ∅, cl({a}) = X, dan batas ∂({a}) = X. Latihan: Tentukan mengapa (X, τ_i) tidak mungkin dipecah menjadi dua himpunan terbuka tak kosong yang saling lepas.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas interior, penutup, dan batas dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh penyangkal favorit di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik a harus menjadi bagian dari interior {a} atau batas himpunan selalu &#x27;tipis&#x27;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Topologi kolom</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun topologi kolom (particular point topology / inklusi titik) τ_p = {∅} ∪ {U ⊆ X : p ∈ U} dan menguji seluruh aksioma serta basis minimalnya.</p>
  <details>
  <summary><h3>A. Himpunan yang memuat titik tertentu</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — A. Himpunan yang memuat titik tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara formal bahwa τ_p = {∅} ∪ {U ⊆ X : p ∈ U} memenuhi ketiga aksioma topologi pada sembarang himpunan X tak kosong.</p>
  <h4>Poin bahasan</h4><p>Titik khusus p ∈ X; bukti ∅, X ∈ τ_p; ketertutupan gabungan dan irisan berhingga melalui keanggotaan p.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi titik tertentu (particular point topology) pada X terhadap p ∈ X adalah τ_p = {∅} ∪ {U ⊆ X : p ∈ U} (Steen dan Seebach, 1995, Bagian II, Contoh 8–10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji 3 langkah: (1) ∅ ∈ τ_p secara definisi dan X ∈ τ_p sebab p ∈ X; (2) jika ⋃U_α ≠ ∅ maka ada satu U_β ≠ ∅ sehingga p ∈ U_β ⊆ ⋃U_α; (3) jika U₁ ∩ U₂ ≠ ∅ maka keduanya memuat p sehingga p ∈ U₁ ∩ U₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {p, q, r}, τ_p = {∅, {p}, {p, q}, {p, r}, X}. Cek {p, q} ∩ {p, r} = {p} ∈ τ_p dan {p, q} ∪ {p, r} = X ∈ τ_p. Latihan: Tunjukkan apakah keluarga {U ⊆ X : p ∉ U} ∪ {X} (excluded point topology) juga sah sebagai topologi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada particular point topology; topologi kofinit hanya disebut sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pengenalan istilah dari Bab 1.B menuju analisis sifat Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan himpunan kosong ∅ ketika menuliskan daftar anggota τ_p.</p>
  </details>
  <details>
  <summary><h3>B. Basis pasangan dua titik {p, x}</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — B. Basis pasangan dua titik {p, x}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan basis minimal tunggal bagi topologi kolom τ_p dengan memanfaatkan himpunan terbuka terkecil yang memuat setiap titik.</p>
  <h4>Poin bahasan</h4><p>U_p = {p} dan U_x = {p, x} untuk x ≠ p; bukti ℬ_p memenuhi (B1) dan (B2); jumlah anggota basis |X|.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x ∈ X di (X, τ_p), himpunan terbuka terkecil yang memuat x adalah {p, x} sehingga ℬ_p = {{p, x} : x ∈ X} membentuk basis minimal (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis U_p = {p} dan U_x = {p, x} untuk tiap x ≠ p; periksa irisan dua anggota berbeda selalu bernilai {p} ∈ ℬ_p, dan setiap U ∈ τ_p tak kosong sama dengan ⋃_{x∈U} {p, x}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {0, 1, 2, 3} dengan p = 0, basis minimalnya adalah {{0}, {0, 1}, {0, 2}, {0, 3}}. Himpunan {0, 1, 3} dibentuk dari {0, 1} ∪ {0, 3}. Latihan: Tuliskan basis minimal bagi τ_p pada X = ℝ dengan p = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas basis pada τ_p; belum membahas basis produk.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterbukaan dan keterisolasian titik pada Bab 5 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan {x} (tanpa p) ke dalam basis topologi kolom τ_p.</p>
  </details>
  <details>
  <summary><h3>C. Daftar himpunan tertutup (komplemen yang tak memuat p)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — C. Daftar himpunan tertutup (komplemen yang tak memuat p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencirikan seluruh himpunan tertutup di (X, τ_p) sebagai X itu sendiri bersama semua subhimpunan yang tidak memuat p.</p>
  <h4>Poin bahasan</h4><p>Dualisme F = X \ U; {x} tertutup untuk x ≠ p; sifat titik khusus p tidak tertutup bila |X| ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan F ⊆ X tertutup dalam τ_p jika dan hanya jika F = X atau p ∉ F (Steen dan Seebach, 1995, Bagian II, Contoh 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil komplemen dari setiap U ∈ τ_p: jika U = ∅ maka F = X; jika p ∈ U maka p ∉ X \ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {p, q, r}, himpunan tertutupnya adalah {X, ∅, {q}, {r}, {q, r}}. Perhatikan {p} terbuka tapi tidak tertutup, sedangkan {q} tertutup tapi tidak terbuka! Latihan: Hitung penutup cl({p}) dan cl({q}) pada X = {p, q, r}.</p>
  <h4>Batas Cakupan</h4><p>Langsung digunakan untuk menghitung interior dan closure di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Berbeda tajam dari ruang diskrit tempat setiap himpunan clopen.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap singleton {x} sama-sama terbuka atau sama-sama tertutup di τ_p.</p>
  </details>
  <details>
  <summary><h3>D. Kasus khusus pada dua titik (ruang Sierpiński)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — D. Kasus khusus pada dua titik (ruang Sierpiński).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa pada X = {a, b} dengan p = a, topologi kolom tepat sama dengan ruang Sierpiński dari Buku 06.</p>
  <h4>Poin bahasan</h4><p>τ_a = {∅, {a}, {a, b}}; hubungan dengan contoh minimal non-trivial; titik terbuka vs titik tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi titik tertentu pada himpunan dua elemen menghasilkan ruang Sierpiński, ruang topologi tak diskrit paling sederhana yang memenuhi aksioma T₀ (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi X = {a, b} dan p = a ke definisi τ_p, lalu daftarkan semua subhimpunan yang memuat a bersama ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X = {0, 1} dan p = 1, τ₁ = {∅, {1}, {0, 1}} isomorfik/homeomorfik dengan τ_a pada {a, b}. Latihan: Bandingkan jumlah anggota τ_p untuk |X| = 2, 3, 4 memakai rumus 1 + 2^{n−1}.</p>
  <h4>Batas Cakupan</h4><p>Menjadi contoh minimal yang dipakai berulang di Buku 06–07.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 06 Bab 1.A dengan kajian khusus Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang Sierpiński berbeda dari topologi titik tertentu pada dua titik.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membangun dan menguji τ_p pada himpunan berhingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — E. Latihan membangun dan menguji τ_p pada himpunan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar anggota τ_p, basis minimal, dan himpunan tertutup untuk titik khusus yang berbeda pada X yang sama.</p>
  <h4>Poin bahasan</h4><p>Efek mengganti p menjadi q; jumlah anggota |τ_p| = 1 + 2^{n−1}; ketidakbandingannya τ_p vs τ_q.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p ≠ q pada X, τ_p dan τ_q homeomorfik melalui permutasi penukar p ↔ q, namun tidak dapat dibandingkan secara inklusi himpunan (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk τ_p dan τ_q pada X yang sama; cari saksi {p} ∈ τ_p \ τ_q dan {q} ∈ τ_q \ τ_p untuk menolak inklusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b, c}, |τ_a| = |τ_b| = 5; irisan τ_a ∩ τ_b = {∅, {a, b}, X} masih merupakan topologi sah! Latihan: Tentukan apakah gabungan τ_a ∪ τ_b merupakan topologi pada X = {a, b, c}.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada himpunan berhingga kecil.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan perbandingan pada Bab 10 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira gabungan dua topologi kolom τ_a ∪ τ_b otomatis membentuk topologi baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sifat topologi kolom</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi sifat pemisahan, interior, penutup, keterhubungan, dan konvergensi barisan yang cukup mengejutkan pada topologi kolom τ_p.</p>
  <details>
  <summary><h3>A. Contoh kasus interior dan penutup</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — A. Contoh kasus interior dan penutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung interior dan penutup untuk subhimpunan yang memuat p dibandingkan dengan subhimpunan yang tidak memuat p.</p>
  <h4>Poin bahasan</h4><p>int(A) = A bila p ∈ A dan ∅ bila p ∉ A; cl(A) = X bila p ∈ A dan A bila p ∉ A.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ruang titik tertentu (X, τ_p), penutup himpunan tak kosong A adalah X bila p ∈ A dan A sendiri bila p ∉ A (Steen dan Seebach, 1995, Bagian II, Contoh 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek satu syarat tunggal &#x27;apakah p ∈ A?&#x27;: jika ya, tulis int(A) = A dan cl(A) = X; jika tidak, tulis int(A) = ∅ dan cl(A) = A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {p, q, r}, A = {p, q} memiliki int(A) = {p, q} dan cl(A) = X, sehingga batas ∂(A) = cl(A) \ int(A) = {r}. Latihan: Hitung int(B), cl(B), dan ∂(B) untuk B = {q, r}.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sembarang X berhingga maupun tak hingga.</p>
  <h4>Keterkaitan</h4><p>Mengantar pemahaman titik terisolasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan rumus int dan cl untuk kasus p ∈ A vs p ∉ A.</p>
  </details>
  <details>
  <summary><h3>B. Sifat pemisahan: T₀ ya, T₁ dan Hausdorff tidak</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — B. Sifat pemisahan: T₀ ya, T₁ dan Hausdorff tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji pemisahan dua titik berbeda di (X, τ_p) untuk mengklasifikasikan ruang ini tepat di tingkat T₀.</p>
  <h4>Poin bahasan</h4><p>Bukti T₀ via {p} atau {p, x}; kegagalan T₁ sebab {p} tidak tertutup; kegagalan Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang (X, τ_p) selalu T₀ (Kolmogorov), namun gagal menjadi T₁ dan gagal Hausdorff untuk |X| ≥ 2 (Willard, 2004, Bab 5, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk T₀, jika x = p ambil U = {p} (tidak memuat y); jika x ≠ p dan y ≠ p ambil U = {p, x} (tidak memuat y). Untuk menggagalkan T₁, perlihatkan setiap U terbuka yang memuat y ≠ p pasti memuat p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {p, q, r}, pasangan (p, q) dipisahkan T₀ oleh {p} (memuat p, tanpa q), tetapi tak ada U ∈ τ_p yang memuat q tanpa memuat p, sehingga T₁ dan T₂ gagal. Latihan: Jelaskan apakah ada ruang metrik yang homeomorfik dengan (ℝ, τ₀).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pemisahan dasar T₀, T₁, dan T₂ (Hausdorff).</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh penyangkal penting di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ruang yang memenuhi T₀ pasti memiliki setiap singleton tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Keterhubungan penuh (connected)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — C. Keterhubungan penuh (connected).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa topologi kolom selalu terhubung karena tidak mungkin ada dua himpunan terbuka tak kosong yang saling lepas.</p>
  <h4>Poin bahasan</h4><p>Sifat dua terbuka tak kosong selalu beririsan di p; akibat tak ada pemisahan clopen non-trivial; hyperconnected.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua himpunan terbuka tak kosong U₁, U₂ ∈ τ_p pasti memuat p sehingga U₁ ∩ U₂ ≠ ∅; akibatnya (X, τ_p) selalu terhubung (Steen dan Seebach, 1995, Bagian II, Contoh 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan X = U₁ ∪ U₂ dengan U₁, U₂ ∈ τ_p tak kosong; maka p ∈ U₁ dan p ∈ U₂ sehingga p ∈ U₁ ∩ U₂, kontradiksi dengan syarat saling lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun (ℝ, τ₀) memiliki sangat banyak himpunan terbuka (tak terhitung), ia tetap tidak bisa dipecah menjadi dua potongan terbuka saling lepas! Latihan: Tunjukkan apakah (ℝ, τ₀) juga memiliki sifat bahwa setiap subhimpunan terbuka tak kosong bersifat padat.</p>
  <h4>Batas Cakupan</h4><p>Sifat terhubung diperkenalkan sebatas definisi pemisahan dua terbuka; keterhubungan lintasan lanjut di Buku 09–10.</p>
  <h4>Keterkaitan</h4><p>Membandingkan keterhubungan τ_p terhadap ruang diskrit di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin banyak himpunan terbuka pasti membuat sebuah ruang menjadi tidak terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Kekompakan bergantung pada ukuran X</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — D. Kekompakan bergantung pada ukuran X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelidiki kapan ruang (X, τ_p) bersifat kompak dengan menguji liputan terbuka {{p, x} : x ∈ X}.</p>
  <h4>Poin bahasan</h4><p>Berhingga pasti kompak; tak hingga gagal kompak via liputan {p, x}; tidak bisa diambil subliputan berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang titik tertentu (X, τ_p) kompak jika dan hanya jika X berhingga (Steen dan Seebach, 1995, Bagian II, Contoh 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk X tak hingga, bentuk liputan terbuka 𝒰 = {{p, x} : x ∈ X}; tunjukkan setiap subkeluarga berhingga hanya menutup berhingga banyak titik X \ {p}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (ℕ, τ₀), liputan {{0, n} : n ≥ 1} menutupi seluruh ℕ, tetapi gabungan berhingga dari {0, n_1}, ..., {0, n_k} selalu kehilangan semua bilangan asli di luar {0, n_1, ..., n_k}. Latihan: Cek apakah subhimpunan {0, 2, 4, 6} kompak di (ℕ, τ₀).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan definisi liputan terbuka sederhana tanpa teorema Tychonoff.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kolom sifat di tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua ruang yang terhubung atau padat otomatis kompak.</p>
  </details>
  <details>
  <summary><h3>E. Konvergensi barisan di ruang kolom</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — E. Konvergensi barisan di ruang kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku konvergensi barisan menuju titik p dibandingkan menuju titik x ≠ p.</p>
  <h4>Poin bahasan</h4><p>Barisan konstan x_n = p konvergen ke seluruh titik di X; barisan konstan x_n = q (q ≠ p) hanya konvergen ke q.</p>
  <h4>Definisi &amp; notasi</h4><p>Di (X, τ_p), barisan (x_n) konvergen ke p bila x_n akhirnya bernilai p, sedangkan konvergen ke x ≠ p bila akhirnya x_n ∈ {p, x} (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk limit L = p gunakan lingkungan terkecil {p}; untuk limit L = x ≠ p gunakan lingkungan terkecil {p, x} dan cek kapan x_n berada di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan konstan x_n = p pada (X, τ_p) selalu berada di {p, y} untuk setiap y ∈ X, sehingga konvergen ke seluruh titik X! Sebaliknya x_n = q (q ≠ p) hanya konvergen ke q dan gagal ke p. Latihan: Tentukan himpunan semua titik limit bagi barisan berselang-seling p, q, p, q, ...</p>
  <h4>Batas Cakupan</h4><p>Fokus pada barisan berindeks ℕ.</p>
  <h4>Keterkaitan</h4><p>Memperkaya perbandingan limit pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira barisan konstan x_n = p hanya dapat memiliki titik limit p.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Topologi baku pada garis bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memposisikan topologi baku ℝ sebagai jembatan konkret antara metrik Euclidean Buku 05 dengan topologi urutan umum pada Bab 7.</p>
  <details>
  <summary><h3>A. Contoh kasus selang terbuka (a, b)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — A. Contoh kasus selang terbuka (a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan koleksi selang terbuka ℬ = {(a, b) : a kurang dari b} membangkitkan topologi baku yang identik dengan topologi metrik d(x, y) = |x − y|.</p>
  <h4>Poin bahasan</h4><p>Selang (a, b) = B(c, r); c = (a+b)/2, r = (b−a)/2; identitas τ_baku = τ(|x−y|).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℝ, setiap bola terbuka B(x, ε) tepat sama dengan selang terbuka (x − ε, x + ε), sehingga topologi metrik baku dan topologi urutan baku berimpit (Munkres, 2000, Bab 2, §13–§14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi dua arah: ubah (a, b) menjadi B((a+b)/2, (b−a)/2), dan ubah B(x, ε) menjadi (x − ε, x + ε).</p>
  <h4>Contoh &amp; latihan</h4><p>Selang (2, 8) tepat sama dengan bola terbuka B(5, 3); sebaliknya B(−1, 0,5) = (−1,5; −0,5). Latihan: Tuliskan titik pusat dan jari-jari untuk selang (−3, 11).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada garis real ℝ; ruang Euclidean ℝⁿ dibahas sebagai produk di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 05 dengan konsep topologi urutan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik pusat selang (a, b) adalah (b − a)/2 bukan (a + b)/2.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa basis selang rasional yang terhitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — B. Memeriksa basis selang rasional yang terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa topologi baku ℝ dapat dibangkitkan oleh basis yang lebih ramping, yakni selang (p, q) dengan ujung rasional.</p>
  <h4>Poin bahasan</h4><p>Kepadatan ℚ di ℝ; sifat second-countable; ℬ_ℚ terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena ℚ padat dalam ℝ, keluarga ℬ_ℚ = {(p, q) : p, q ∈ ℚ, p kurang dari q} merupakan basis terhitung bagi topologi baku ℝ (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sembarang selang (a, b) dan x ∈ (a, b); gunakan kepadatan ℚ untuk memilih p ∈ ℚ di antara (a, x) dan q ∈ ℚ di antara (x, b) sehingga x ∈ (p, q) ⊆ (a, b).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = √2 ∈ (1, 2), kita dapat memilih p = 1,4 dan q = 1,5 (keduanya rasional) sehingga √2 ∈ (1,4; 1,5) ⊆ (1, 2). Latihan: Carilah selang berujung rasional yang memuat π dan termuat di (3,14; 3,15).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian kardinalitas ℝ (di Logika Matematika).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap ruang Sorgenfrey ℝ_l yang tidak punya basis terhitung.</p>
  <h4>Kesalahan umum</h4><p>Mengira basis untuk ℝ wajib memuat semua selang berujung bilangan real.</p>
  </details>
  <details>
  <summary><h3>C. Keterbukaan sinar tak hingga (−∞, a) dan (b, ∞)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — C. Keterbukaan sinar tak hingga (−∞, a) dan (b, ∞).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa sinar terbuka merupakan gabungan selang terbuka dan dapat dipakai sebagai subbasis garis real.</p>
  <h4>Poin bahasan</h4><p>Representasi (b, ∞) = ⋃_{n≥1} (b, b+n); irisan dua sinar membentuk (a, b); subbasis 𝒮.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga semua sinar terbuka {(−∞, b) : b ∈ ℝ} ∪ {(a, ∞) : a ∈ ℝ} merupakan subbasis baku bagi topologi urutan ℝ (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis (a, b) = (a, ∞) ∩ (−∞, b) untuk menunjukkan irisan berhingga anggota subbasis membentuk basis selang terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang (−2, 5) diperoleh sebagai irisan sinar (−2, ∞) dan (−∞, 5), sedangkan (−∞, 0) = ⋃_{n=1}^∞ (−n, 0). Latihan: Nyatakan himpunan ℝ \ {3} sebagai gabungan dua anggota subbasis sinar.</p>
  <h4>Batas Cakupan</h4><p>Persiapan langsung bagi definisi subbasis topologi urutan umum di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep subbasis Buku 06 ke topologi urutan Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mengira sinar tertutup [a, ∞) otomatis terbuka karena tak terbatas.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan sifat T₂ dan ketunggalan limit pada ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — D. Menyimpulkan sifat T₂ dan ketunggalan limit pada ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap dua titik real berbeda dapat dipisahkan oleh dua selang terbuka saling lepas.</p>
  <h4>Poin bahasan</h4><p>Pilihan r = |x − y|/2; bukti (x−r, x+r) ∩ (y−r, y+r) = ∅; akibat singleton tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis real dengan topologi baku bersifat Hausdorff (T₂) sebab dua titik berbeda x ≠ y terpisah oleh bola berjari-jari |x − y|/2 (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r = |x − y|/2, bentuk selang U = (x − r, x + r) dan V = (y − r, y + r), lalu buktikan dengan ketaksamaan segitiga bahwa U ∩ V = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = 1 dan y = 1,04, r = 0,02 memberi U = (0,98; 1,02) dan V = (1,02; 1,06) yang saling lepas. Latihan: Tentukan sepasang selang terbuka saling lepas yang memisahkan √2 dan 1,41.</p>
  <h4>Batas Cakupan</h4><p>Hanya memverifikasi T₂; aksioma pemisahan normal/regular dibahas pada tingkat lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan kontras terhadap ruang tak-Hausdorff τ_i dan τ_p.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari r = |x − y| penuh sehingga dua selang masih bersentuhan atau beririsan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji himpunan terbuka vs tak terbuka di ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — E. Latihan menguji himpunan terbuka vs tak terbuka di ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah gabungan, irisan tak hingga, atau selang setengah terbuka tetap terbuka di topologi baku ℝ.</p>
  <h4>Poin bahasan</h4><p>Irisan tak hingga (−1/n, 1/n) = {0}; [0, 1) gagal memuat selang di sekitar 0; {1, 2} tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℝ baku, selang setengah terbuka [a, b) dan irisan tak hingga ⋂_{n=1}^∞ (−1/n, 1/n) = {0} tidak terbuka (Willard, 2004, Bab 2, §3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap titik x ∈ A memiliki ε positif sedemikian sehingga (x − ε, x + ε) ⊆ A; jika ada satu titik gagal, nyatakan A tidak terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A = [0, 1), titik x = 0 gagal sebab setiap (−ε, ε) memuat −ε/2 ∉ [0, 1). Untuk B = ⋂_{n≥1} (−1/n, 1 + 1/n) = [0, 1], titik 0 dan 1 gagal sehingga B tertutup bukan terbuka. Latihan: Uji keterbukaan C = ℝ \ ℤ dan D = ℚ di ℝ baku.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada himpunan real standar.</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian sebelum masuk ke selang urutan abstrak Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira irisan tak hingga dari selang terbuka harus tetap berupa himpunan terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Topologi urutan pada himpunan terurut</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konstruksi garis bilangan ke sembarang himpunan terurut total (X, kurang dari) menggunakan basis selang terbuka serta sinar di titik ujung.</p>
  <details>
  <summary><h3>A. Contoh kasus definisi basis topologi urutan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — A. Contoh kasus definisi basis topologi urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan secara presisi tiga jenis anggota pembentuk basis topologi urutan pada sembarang himpunan terurut total X.</p>
  <h4>Poin bahasan</h4><p>Tiga tipe anggota basis: (a, b), [a₀, b) jika ada min a₀, (a, b₀] jika ada max b₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X himpunan terurut total dengan |X| ≥ 2, basis topologi urutan ℬ terdiri dari (a) semua (a, b), (b) semua [a₀, b) bila a₀ terkecil ada, dan (c) semua (a, b₀] bila b₀ terbesar ada (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Cek apakah X punya elemen terkecil a₀ dan/atau terbesar b₀. Langkah 2: Bentuk semua selang (a, b). Langkah 3: Tambahkan sinar setengah tertutup yang berujung di a₀ atau b₀ bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = [0, 1] ⊂ ℝ, a₀ = 0 dan b₀ = 1 ada; sehingga [0; 0,3) dan (0,8; 1] termasuk anggota basis terbuka! Sebaliknya pada ℝ tak ada a₀ atau b₀ sehingga hanya tipe (a) yang muncul. Latihan: Tuliskan ketiga tipe anggota basis untuk X = ℕ = {1, 2, 3, ...}.</p>
  <h4>Batas Cakupan</h4><p>Teori aksioma urutan parsial tidak diulang (merujuk Logika Matematika Buku 26–28).</p>
  <h4>Keterkaitan</h4><p>Menjadi definisi induk bagi Bab 8, Bab 9, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan himpunan [a₀, b) dan (a, b₀] ketika X mempunyai elemen terkecil atau terbesar.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa setiap topologi urutan bersifat Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — B. Mengapa setiap topologi urutan bersifat Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara umum bahwa sembarang ruang bertopologi urutan (X, kurang dari) selalu memisahkan dua titik berbeda.</p>
  <h4>Poin bahasan</h4><p>Dua kasus: ada titik perantara c antara x dan y, atau tak ada titik perantara (loncatan langsung).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang dengan topologi urutan selalu Hausdorff (T₂) karena titik berbeda selalu terpisah oleh dua sinar atau dua selang terbuka (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Asumsikan x lebih awal dari y. Kasus 1: jika ada c dengan x lebih awal dari c lebih awal dari y, ambil (−∞, c) dan (c, ∞). Kasus 2: jika (x, y) = ∅, ambil (−∞, y) dan (x, ∞).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℤ dengan urutan biasa, 2 dan 3 tidak punya titik perantara, sehingga (−∞, 3) dan (2, ∞) memisahkan keduanya! Pada ℝ, 2 dan 3 dipisahkan (−∞; 2,5) dan (2,5; ∞). Latihan: Pisahkan pasangan (0, 1) dan (0, 2) pada ℝ × ℝ berurutan leksikografis.</p>
  <h4>Batas Cakupan</h4><p>Hanya memverifikasi T₂; sifat order-normal dibahas di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada tabel perbandingan Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan selalu ada titik tengah c di antara dua elemen x lebih awal dari y pada himpunan terurut umum.</p>
  </details>
  <details>
  <summary><h3>C. Contoh urutan leksikografis pada bidang ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — C. Contoh urutan leksikografis pada bidang ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan bentuk selang terbuka dan basis pada persegi atau bidang dengan urutan kamus (dictionary order).</p>
  <h4>Poin bahasan</h4><p>Definisi (x₁, y₁) lebih awal dari (x₂, y₂); bentuk garis vertikal terbuka; persegi satuan I × I.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan leksikografis pada ℝ² membandingkan koordinat pertama lalu koordinat kedua; selang terbuka antara dua titik dengan x₁ = x₂ berupa segmen vertikal terbuka (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan x₁ vs x₂ lebih dulu; jika sama barulah bandingkan y₁ vs y₂; lalu gambar himpunan titik di antara kedua ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ² leksikografis, selang ((1, 0), (1, 5)) adalah segmen vertikal {1} × (0, 5), sedangkan ((1, 0), (2, 0)) meliputi {1} × (0, ∞), seluruh garis vertikal dengan 1 lebih awal dari x lebih awal dari 2, dan {2} × (−∞, 0). Latihan: Gambarkan selang ((0, 1), (0, 4)) pada [0, 1] × [0, 1] leksikografis.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengenalkan bentuk selang dasar; tidak mengkaji sifat metrisabilitas ℝ² leksikografis.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh penyangkal klasik keterhubungan/separabilitas di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan leksikografis menghasilkan bola bundar seperti metrik Euclidean.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan urutan biasa pada ℤ dan ℕ</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — D. Membandingkan urutan biasa pada ℤ dan ℕ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hasil mengejutkan bahwa topologi urutan pada ℤ dan ℕ tepat menghasilkan topologi diskrit.</p>
  <h4>Poin bahasan</h4><p>Singleton {n} = (n−1, n+1); ujung {0} = [0, 1) pada ℕ₀; akibat diskrit.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap himpunan terurut total di mana setiap titik punya pendahulu dan penerus langsung (kecuali titik ujung) memiliki topologi urutan sama dengan topologi diskrit (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n interior, tulis {n} = (n − 1, n + 1) sebagai selang terbuka tunggal; untuk titik terkecil a₀ = 0 pada ℕ₀, tulis {0} = [0, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℕ = {1, 2, 3, ...}, {1} = [1, 2) terbuka dan {5} = (4, 6) terbuka; karena semua singleton terbuka, τ_urutan(ℕ) = P(ℕ). Latihan: Jelaskan mengapa pada {0} ∪ {1/n : n ≥ 1} dengan urutan biasa, {0} tidak terbuka meski 0 titik terkecil!</p>
  <h4>Batas Cakupan</h4><p>Contoh jembatan antara topologi urutan dan diskrit.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam Bab 10 dan Bab 12 untuk mematahkan mitos &#x27;topologi urutan tak pernah diskrit&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan dengan titik terkecil otomatis mengisolasi titik terkecil tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji himpunan terurut ℚ dan ℝ \ {0}</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — E. Latihan menguji himpunan terurut ℚ dan ℝ \ {0}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis selang terbuka pada himpunan terurut yang berlubang seperti bilangan rasional ℚ atau ℝ \ {0}.</p>
  <h4>Poin bahasan</h4><p>Lubang pada urutan; selang tanpa titik irasional; sifat subbasis sinar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℚ dengan urutan biasa, topologi urutannya berimpit dengan topologi subruang dari ℝ karena ℚ padat (Munkres, 2000, Bab 2, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk selang (a, b)_ℚ = {q ∈ ℚ : a lebih awal dari q lebih awal dari b} dan periksa apakah setiap x ∈ (a, b)_ℚ termuat di suatu selang berujung rasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = ℝ \ {0}, selang (−1, 1)_X = (−1, 0) ∪ (0, 1) tidak memuat 0, sehingga (−∞, 0) dan (0, ∞) keduanya terbuka dan memisahkan X menjadi dua bagian terputus! Latihan: Tentukan apakah selang (√2, 2)_ℚ terbuka di topologi urutan ℚ.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan urutan intrinsik terhadap garis real.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 14 dan transisi ke subruang Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan selang terbuka (a, b) pada ruang berlubang pasti bersifat terhubung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Selang sebagai basis urutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memverifikasi aksioma basis (B1) dan (B2) secara ketat bagi koleksi selang urutan, termasuk peran penting subbasis sinar terbuka.</p>
  <details>
  <summary><h3>A. Contoh kasus bukti aksioma basis (B1) dan (B2)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — A. Contoh kasus bukti aksioma basis (B1) dan (B2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan langkah aljabar urutan bahwa koleksi selang ℬ pada himpunan terurut total selalu memenuhi (B1) dan (B2).</p>
  <h4>Poin bahasan</h4><p>Liputan X oleh selang; irisan dua selang selalu berupa selang atau kosong; penanganan titik ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan dua selang terbuka (a, b) ∩ (c, d) pada himpunan terurut total selalu bernilai (max(a, c), min(b, d)) atau ∅ (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk (B1), pilih titik tetangga kiri/kanan (atau gunakan ujung a₀/b₀) bagi setiap x ∈ X. Untuk (B2), hitung L = max(ujung kiri) dan R = min(ujung kanan) lalu periksa x ∈ (L, R).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = [0, 5], irisan [0, 3) ∩ (1, 5] tepat sama dengan (1, 3) ∈ ℬ! Jika diganti [0, 2) ∩ (2, 5], irisannya ∅. Latihan: Tentukan hasil irisan (−∞, 4) ∩ (1, 7) dan [0, 2) ∩ [0, 5) pada [0, 10].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bukti aksioma basis urutan; teori umum basis ada di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam pemeriksaan tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan irisan dua selang terbuka di himpunan terurut bisa menghasilkan dua selang terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Peran subbasis sinar terbuka (a, ∞) dan (−∞, b)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — B. Peran subbasis sinar terbuka (a, ∞) dan (−∞, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa topologi urutan dapat dibangkitkan secara ringkas hanya dari sinar-sinar terbuka.</p>
  <h4>Poin bahasan</h4><p>Sinar kiri dan kanan; pembangkitan (a, b) sebagai irisan; pembangkitan [a₀, b) sebagai sinar kiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Subbasis 𝒮 = {{x : x lebih awal dari b} : b ∈ X} ∪ {{x : a lebih awal dari x} : a ∈ X} selalu membangkitkan topologi urutan pada X dengan |X| ≥ 2 (Willard, 2004, Bab 2, §3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk irisan pasangan sinar kanan dan kiri: jika keduanya ada diperoleh (a, b); jika hanya sinar kiri dari b pada ruang berujung minimum a₀ diperoleh [a₀, b); jika hanya sinar kanan dari a pada ruang berujung maksimum b₀ diperoleh (a, b₀].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = [1, 10], sinar kiri dari 4 tepat sama dengan [1, 4), dan irisan sinar kanan dari 2 dengan sinar kiri dari 7 tepat sama dengan (2, 7). Latihan: Daftarkan sinar-sinar yang membentuk selang (5, 10] pada [1, 10].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan topologi sinar (lower limit topology) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Memperluas ide subbasis Bab 6.C ke sembarang himpunan terurut.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa pada ruang berujung minimum a₀, sinar {x : x kurang dari b} sudah memuat a₀ secara otomatis.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa basis pada himpunan terurut berhingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — C. Memeriksa basis pada himpunan terurut berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bentuk basis urutan saat X = {1, 2, ..., n} dan memastikan hasilnya selalu berujung diskrit.</p>
  <h4>Poin bahasan</h4><p>Penulisan basis minimal singleton; selang kosong saat bersebelahan; ukuran basis n.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap himpunan terurut total berhingga dengan n elemen mempunyai topologi urutan yang tepat identik dengan topologi diskrit (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis {1} = [1, 2), {n} = (n−1, n], dan {k} = (k−1, k+1) untuk 1 lebih awal dari k lebih awal dari n, lalu simpulkan seluruh singleton termasuk dalam basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a lebih awal dari b lebih awal dari c lebih awal dari d}, {a} = [a, b), {b} = (a, c), {c} = (b, d), dan {d} = (c, d]. Latihan: Cek mengapa untuk n = 1, definisi selang membutuhkan konvensi tersendiri agar τ = {∅, X}.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kasus berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kajian kasus akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan {a, b, c} memiliki titik batas tak terisolasi pada urutan standar.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan topologi urutan vs topologi sinar setengah terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — D. Perbandingan topologi urutan vs topologi sinar setengah terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan topologi urutan baku ℝ dengan garis Sorgenfrey ℝ_l yang berbasis [a, b).</p>
  <h4>Poin bahasan</h4><p>Basis [a, b) bukan dari urutan; perbandingan τ_urutan ⊂ τ_l; titik a terisolasi dari kiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi batas bawah (Sorgenfrey) ℝ_l berbasis {[a, b) : a kurang dari b} lebih halus dari topologi urutan ℝ dan bukan topologi urutan (Steen dan Seebach, 1995, Bagian II, Contoh 51).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan (a, b) = ⋃_{n≥1} [a + 1/n, b) ∈ τ_l untuk inklusi τ_urutan ⊆ τ_l, lalu tunjukkan [0, 1) tak memuat selang terbuka (−ε, ε) di sekitar 0 untuk menolak inklusi balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan [0, 1) sekaligus terbuka dan tertutup (clopen) di ℝ_l sebab komplemennya (−∞, 0) ∪ [1, ∞) merupakan gabungan anggota basis [a, b)! Latihan: Periksa apakah (0, 1] terbuka di ℝ_l.</p>
  <h4>Batas Cakupan</h4><p>Sekadar pembanding tegas agar tidak tertukar dengan basis [a₀, b) di titik ujung.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah kaprah pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap basis berbentuk [a, b) merupakan topologi urutan biasa.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mereduksi basis urutan menjadi basis lebih kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — E. Latihan mereduksi basis urutan menjadi basis lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek apakah suatu subkeluarga selang masih cukup untuk membangkitkan topologi urutan yang sama.</p>
  <h4>Poin bahasan</h4><p>Kriteria kesetaraan basis; menguji titik x dan selang B; contoh selang panjang ≤ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua basis ℬ₁ dan ℬ₂ menghasilkan topologi sama jika setiap anggota ℬ₁ di sekitar x memuat anggota ℬ₂ di sekitar x, dan sebaliknya (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sembarang selang dasar (a, b) dan x ∈ (a, b), lalu perkecil jari-jari δ sehingga (x − δ, x + δ) memiliki panjang kurang dari 1 dan termuat di (a, b).</p>
  <h4>Contoh &amp; latihan</h4><p>Selang (a, b) pada ℝ dengan syarat b − a kurang dari 0,1 tetap membangkitkan topologi baku ℝ karena untuk setiap x ∈ (a, b) kita dapat mengambil δ = min(x−a, b−x, 0,04). Latihan: Apakah selang (a, b) dengan syarat b − a lebih besar dari 1 membangkitkan topologi baku ℝ?</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan ℝ dan himpunan terurut sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan verifikasi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira membuang selang besar merusak topologi, padahal membuang selang kecil yang merusaknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Urutan dan titik ujung</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku khusus titik terkecil, titik terbesar, titik loncatan (gap), dan keterbatasan topologi urutan pada ruang seperti [0, 1) dan {0} ∪ {1/n}.</p>
  <details>
  <summary><h3>A. Contoh kasus titik terkecil dan terbesar</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — A. Contoh kasus titik terkecil dan terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati perbedaan perilaku keterbukaan lingkungan pada titik ujung a₀ dan b₀ dibandingkan titik interior.</p>
  <h4>Poin bahasan</h4><p>Lingkungan [a₀, b) dan (a, b₀]; perbandingan dengan selang [0, 1] vs (0, 1); sifat ujung tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila a₀ adalah elemen terkecil X, maka sinar terbuka ke kiri yang memuat a₀ berbentuk [a₀, b) sehingga ikut terbuka dalam topologi urutan (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah elemen terkecil a₀ dan terbesar b₀ ada di dalam X; jika ya, tuliskan basis lingkungan di sekitar mereka memakai tanda siku di sisi ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = [0, 1], himpunan [0; 0,2) adalah himpunan terbuka di dalam X meskipun di ℝ tidak terbuka! Sebaliknya pada X = [0, 1), hanya 0 yang menjadi titik ujung. Latihan: Tentukan apakah himpunan (0,9; 1] terbuka pada X = [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada himpunan terurut intrinsik; sifat subruang penuh dilanjutkan di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan identifikasi titik terisolasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menolak [0; 0,5) sebagai himpunan terbuka di dalam ruang X = [0, 1].</p>
  </details>
  <details>
  <summary><h3>B. Ruang berurutan dengan titik limit di ujung</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — B. Ruang berurutan dengan titik limit di ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelidiki ruang K₀ = {0} ∪ {1/n : n ∈ ℕ} dengan urutan biasa di mana 0 menjadi titik ujung sekaligus titik limit.</p>
  <h4>Poin bahasan</h4><p>Titik terkecil 0 tidak terisolasi; setiap 1/n terisolasi; selang [0, 1/k).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik terkecil a₀ bersifat terisolasi jika dan hanya jika a₀ mempunyai penerus langsung (immediate successor) b sehingga {a₀} = [a₀, b) (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah selang (a₀, b) kosong untuk suatu b lebih awal dari tak hingga; jika untuk setiap b lebih awal dari x selalu ada c di antara a₀ dan b, maka a₀ bukan titik terisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada K₀ = {0} ∪ {1/n : n ≥ 1}, setiap 1/n (n ≥ 2) terbuka karena {1/n} = (1/(n+1), 1/(n−1)), namun setiap [0, b) memuat 1/n untuk n cukup besar sehingga {0} tidak terbuka! Latihan: Tunjukkan apakah titik 1 pada K₀ bersifat terbuka.</p>
  <h4>Batas Cakupan</h4><p>Contoh kunci untuk membedakan titik ujung terisolasi vs titik limit.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan utama Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik terkecil suatu himpunan selalu terisolasi seperti pada ℕ.</p>
  </details>
  <details>
  <summary><h3>C. Ruang dengan urutan padat vs urutan berloncatan</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — C. Ruang dengan urutan padat vs urutan berloncatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ruang tanpa celah lokal (urutan padat seperti ℚ, ℝ) dengan ruang yang memiliki pasangan berurutan langsung.</p>
  <h4>Poin bahasan</h4><p>Definisi order-dense; contoh loncatan di ℤ; efek terhadap keterbukaan singleton.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu himpunan terurut total disebut padat urutan bila untuk setiap a lebih awal dari b selalu ada c dengan a lebih awal dari c lebih awal dari b (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sembarang pasangan a lebih awal dari b; cari rumus elemen tengah c ∈ X atau buktikan selang (a, b) = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan ℚ padat urutan (ambil c = (a+b)/2), sehingga tak ada singleton di ℚ yang terbuka; sebaliknya ℤ memiliki banyak loncatan (n, n+1) = ∅ sehingga semua singleton terbuka. Latihan: Tunjukkan apakah himpunan [0, 1] ∪ [2, 3] dengan urutan biasa padat urutan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas urutan padat (order-dense), bukan padat topologis (dense subset).</p>
  <h4>Keterkaitan</h4><p>Membantu memahami mengapa {1} dan {2} terbuka di [0, 1] ∪ [2, 3].</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah &#x27;urutan padat&#x27; dengan &#x27;subhimpunan padat di ℝ&#x27;.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan keterbukaan titik ujung pada dua selang terpisah</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — D. Menyimpulkan keterbukaan titik ujung pada dua selang terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis ruang X = [0, 1] ∪ [2, 3] dengan urutan biasa untuk melihat efek loncatan terhadap keterbukaan 1 dan 2.</p>
  <h4>Poin bahasan</h4><p>Selang terbuka (0,5; 2) = (0,5; 1] ⊂ X; [0, 1] dan [2, 3] keduanya clopen; kegagalan keterhubungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada X = [0, 1] ∪ [2, 3] dengan urutan biasa, [0, 1] = [0, 2) dan [2, 3] = (1, 3] keduanya terbuka sekaligus tertutup sehingga X tak terhubung (Munkres, 2000, Bab 2, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan elemen 2 sebagai batas atas untuk menulis [0, 1] = [0, 2) dan elemen 1 sebagai batas bawah untuk menulis [2, 3] = (1, 3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = [0, 1] ∪ [2, 3], himpunan (0, 2) = (0, 1] terbuka, sehingga 1 memiliki lingkungan setengah terbuka yang tak melewati 2! Latihan: Tentukan apakah X = [0, 1) ∪ [2, 3] memiliki titik ujung 1 yang bermasalah (ingat 1 ∉ X).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada topologi urutan intrinsik di X.</p>
  <h4>Keterkaitan</h4><p>Mengantar pemahaman keterhubungan pada Buku 09.</p>
  <h4>Kesalahan umum</h4><p>Mengira [0, 1] gagal terbuka pada [0, 1] ∪ [2, 3] karena ujung kanannya tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menganalisis [0, 1) × {0, 1} dan urutan leksikografis</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — E. Latihan menganalisis [0, 1) × {0, 1} dan urutan leksikografis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih identifikasi titik ujung dan loncatan pada produk sederhana dengan urutan kamus.</p>
  <h4>Poin bahasan</h4><p>Titik terkecil (0, 0); titik loncatan ((x, 0), (x, 1)) = ∅; ketiadaan titik terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada urutan leksikografis [0, 1] × {0, 1}, pasangan (x, 0) dan (x, 1) berurutan langsung karena tidak ada elemen di antara keduanya (Steen dan Seebach, 1995, Bagian II, Contoh 48).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selang ((x, 0), (x, 1)) = ∅ untuk tiap x ∈ [0, 1]; gunakan pasangan tetangga untuk mengecek apakah {(x, 0)} atau {(x, 1)} terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = [0, 1] × {0, 1} leksikografis, sinar kanan dari (0,5; 0) adalah ({0,5} × {1}) ∪ ((0,5; 1] × {0, 1}); titik terkecil (0, 0) terbuka karena [(0, 0), (0, 1)) = {(0, 0)}! Latihan: Cek apakah titik terbesar (1, 1) juga terbuka pada [0, 1] × {0, 1} leksikografis.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan singkat contoh titik ujung pada urutan leksikografis.</p>
  <h4>Keterkaitan</h4><p>Menjadi variasi soal menantang bagi Bab 14 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap titik pada [0, 1] × {0, 1} leksikografis berperilaku sama seperti garis real.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Membandingkan tiga keluarga topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyandingkan topologi diskrit, tak diskrit/kolom, dan topologi urutan dari sisi kehalusan, keterbukaan titik, pemisahan, keterhubungan, dan kekompakan.</p>
  <details>
  <summary><h3>A. Contoh pembanding pada himpunan sama</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — A. Contoh pembanding pada himpunan sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meletakkan τ_i, τ_p, τ_urutan, dan τ_d berdampingan pada himpunan yang sama seperti ℕ atau ℝ.</p>
  <h4>Poin bahasan</h4><p>Urutan inklusi τ_i ⊂ τ_p ⊂ τ_d; posisi τ_urutan di ℕ (= τ_d) vs di ℝ (antara τ_i dan τ_d).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℝ, berlaku rantai inklusi tegas τ_i ⊂ τ_urutan ⊂ τ_d, sedangkan τ₀ (kolom) dan τ_urutan tidak dapat dibandingkan satu sama lain (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan dua topologi τ₁ dan τ₂ pada ℝ, cari satu himpunan saksi di masing-masing selisih τ₁ \ τ₂ dan τ₂ \ τ₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ: saksi τ₀ \ τ_urutan adalah {0} (terbuka di τ₀, tidak di τ_urutan); saksi τ_urutan \ τ₀ adalah (1, 2) (terbuka di τ_urutan, tidak memuat 0 sehingga tidak di τ₀). Latihan: Bandingkan τ_urutan dan τ₀ pada ℕ.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan keluarga yang dibahas dalam Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi pondasi langsung bagi tabel sifat Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira topologi urutan pada ℝ pasti lebih halus dari topologi kolom τ₀.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan keterbukaan dan ketertutupan singleton</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — B. Perbandingan keterbukaan dan ketertutupan singleton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat nasib himpunan satu titik {x} pada masing-masing keluarga topologi.</p>
  <h4>Poin bahasan</h4><p>Diskrit: semua clopen; tak diskrit: tak terbuka tak tertutup; kolom: {p} terbuka, lain tertutup; urutan: tergantung loncatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat ketertutupan seluruh singleton ekuivalen dengan aksioma pemisahan T₁; di antara keluarga non-diskrit pada |X| ≥ 2, τ_urutan selalu T₁ (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua pernyataan terpisah untuk tiap keluarga: (1) apakah {x} terbuka? (2) apakah X \ {x} terbuka?</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ: di τ_d, {0} clopen; di τ_i, {0} bukan keduanya; di τ₀, {0} terbuka saja dan {1} tertutup saja; di τ_urutan, {0} tertutup saja. Latihan: Cari titik pada ℕ_urutan yang singleton-nya tertutup tapi tidak terbuka (apakah ada?).</p>
  <h4>Batas Cakupan</h4><p>Membantu membedakan sifat lokal tiap titik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan titik terisolasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan status titik {p} dengan status titik lain {q} pada topologi kolom.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan sifat pemisahan T₀, T₁, dan Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — C. Perbandingan sifat pemisahan T₀, T₁, dan Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jenjang pemisahan dari yang terlemah (gagal T₀) sampai terkuat (Hausdorff/metrisabel).</p>
  <h4>Poin bahasan</h4><p>τ_i gagal T₀; τ_p tepat T₀ (bukan T₁); τ_urutan dan τ_d selalu Hausdorff (T₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga keluarga topologi ini memisahkan tingkat-tingkat pemisahan dasar: tak diskrit tidak T₀, titik tertentu tepat T₀, sedangkan urutan dan diskrit selalu Hausdorff (Willard, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rantai implikasi T₂ ⇒ T₁ ⇒ T₀: uji mulai dari tingkat tertinggi (T₂) dan catat contoh titik gagal bila turun tingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {1, 2, 3}: τ_i gagal T₀ (tak ada U yang memuat 1 saja tanpa 2); τ₁ lulus T₀ tapi gagal T₁ (tak ada U memuat 2 tanpa 1); τ_urutan = τ_d lulus T₂. Latihan: Jelaskan mengapa pada |X| = 1 keempat keluarga sama-sama lulus T₂ secara vakuos.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas regular (T₃) dan normal (T₄).</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan umum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira lulus T₀ otomatis cukup untuk menjamin ketunggalan limit barisan.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan keterhubungan dan kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — D. Perbandingan keterhubungan dan kekompakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat kontras antara ruang yang selalu terhubung (τ_i, τ_p) dengan ruang yang bisa diskret total (τ_d).</p>
  <h4>Poin bahasan</h4><p>τ_i selalu terhubung dan kompak; τ_p selalu terhubung, kompak iff berhingga; τ_d tak terhubung jika |X| ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterhubungan dan kekompakan keduanya bergantung pada seberapa sedikit himpunan terbuka yang ada: semakin kasar topologinya, semakin mudah ruang menjadi terhubung dan kompak (Armstrong, 1983, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika τ₁ ⊆ τ₂, sifat kompak dan terhubung turun dari τ₂ ke τ₁ (ruang lebih kasar mewarisi kekompakan dan keterhubungan dari yang lebih halus).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ: (ℝ, τ_i) kompak dan terhubung; (ℝ, τ₀) tak kompak tapi terhubung; (ℝ, τ_urutan) tak kompak tapi terhubung; (ℝ, τ_d) tak kompak dan diskret total. Latihan: Tentukan pasangan (keterhubungan, kekompakan) untuk (ℤ, τ_urutan).</p>
  <h4>Batas Cakupan</h4><p>Keterhubungan dan kekompakan disajikan sebagai ringkasan sifat komparatif.</p>
  <h4>Keterkaitan</h4><p>Dirangkum lengkap pada tabel sifat Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah himpunan terbuka membantu menjaga kekompakan sebuah ruang.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mencocokkan ciri dengan keluarga topologi</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — E. Latihan mencocokkan ciri dengan keluarga topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali keluarga topologi yang cocok dari daftar dua atau tiga petunjuk sifat global.</p>
  <h4>Poin bahasan</h4><p>Daftar petunjuk sifat; eliminasi berurutan; kemungkinan lebih dari satu jawaban.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi sifat &#x27;T₂ dan tak ada singleton terbuka&#x27; menyingkirkan τ_i, τ_p, dan τ_d sekaligus, menyisakan ruang urutan padat seperti ℝ atau ℚ (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi keluarga satu per satu memakai tiap petunjuk sifat sebagai filter, lalu cek apakah ada keluarga tersisa yang memenuhi semua syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Petunjuk: &#x27;Ruang tak hingga, terhubung, tetapi bukan Hausdorff, dan memiliki tepat satu titik terbuka&#x27;. Hanya topologi kolom τ_p yang cocok! Latihan: Tentukan keluarga yang cocok untuk &#x27;Hausdorff, setiap barisan konvergen akhirnya konstan, dan kompak pada himpunan berhingga&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis bab sebelum masuk tabel resmi Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mengantar tabel rujukan cepat Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjawab secara terburu-buru dari satu petunjuk pertama tanpa menguji petunjuk sisanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel sifat topologi khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun satu tabel rujukan ringkas yang merangkum aksioma, basis, pemisahan, keterhubungan, kekompakan, dan metrisabilitas seluruh keluarga Buku 07.</p>
  <details>
  <summary><h3>A. Kolom topologi dan definisi basis baku</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — A. Kolom topologi dan definisi basis baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kerangka lima kolom tabel: Keluarga, Definisi τ/Basis, Pemisahan, Keterhubungan/Kompak, dan Metrisabilitas.</p>
  <h4>Poin bahasan</h4><p>Struktur 5 kolom; konsistensi label Ya/Tidak/Tergantung |X|; syarat menyertakan pembeda utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyajian komparatif sifat topologi secara tabular memudahkan deteksi contoh penyangkal secara langsung (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis lima judul kolom baku dan wajibkan setiap baris mengisi kondisi ukuran himpunan |X| bila nilai sifat berubah antara berhingga dan tak hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: Diskrit | τ = P(X), ℬ = {{x}} | T₂ | Terhubung hanya jika |X| ≤ 1; Kompak iff |X| berhingga | Ya (metrik diskrit). Latihan: Susun skema baris serupa untuk topologi kofinit sebagai pembanding tambahan.</p>
  <h4>Batas Cakupan</h4><p>Tabel dikhususkan pada empat struktur inti Buku 07.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke pengisian seluruh baris pada 11.B–11.C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sel sifat kosong atau menulis &#x27;Tergantung&#x27; tanpa menyebut syaratnya.</p>
  </details>
  <details>
  <summary><h3>B. Mengisi baris diskrit, tak diskrit, dan kolom</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — B. Mengisi baris diskrit, tak diskrit, dan kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi tiga baris utama dengan nilai kebenaran eksak serta syarat |X| ≥ 2 bila relevan.</p>
  <h4>Poin bahasan</h4><p>Pengisian baris τ_d, τ_i, τ_p; pengecualian kasus trivial |X| = 1; status metrisabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan dengan |X| ≥ 2, τ_d metrisabel, sedangkan τ_i dan τ_p gagal T₂ sehingga tidak mungkin metrisabel (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi setiap sel memakai hasil bukti dari Bab 2–5 dan tuliskan catatan &#x27;(asumsi |X| ≥ 2)&#x27; di samping label Tidak pada sifat T₀/T₁/T₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris τ_p (|X| ≥ 2): τ = {∅} ∪ {U : p ∈ U} | T₀ saja (bukan T₁/T₂) | Terhubung: Ya; Kompak: iff |X| berhingga | Tidak metrisabel. Latihan: Koreksi baris τ_i bila ukuran himpunan diperkecil menjadi |X| = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya tiga keluarga dasar tanpa urutan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan baris urutan pada 11.C.</p>
  <h4>Kesalahan umum</h4><p>Mencatat &#x27;τ_i tidak Hausdorff&#x27; tanpa mengecualikan kasus trivial satu titik.</p>
  </details>
  <details>
  <summary><h3>C. Mengisi baris urutan (ℝ, ℚ, ℤ, dan leksikografis)</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — C. Mengisi baris urutan (ℝ, ℚ, ℤ, dan leksikografis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku sifat topologi urutan pada empat himpunan terurut standar yang sering diuji.</p>
  <h4>Poin bahasan</h4><p>ℝ terhubung lokal; ℚ tak terhubung total; ℤ diskrit; [0, 1]² leksikografis kompak tak terhubung lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi urutan pada ℤ menghasilkan ruang diskrit, pada ℝ terhubung dan tak kompak, sedangkan pada [0, 1]² leksikografis kompak tetapi gagal terhubung lintasan (Munkres, 2000, Bab 3, §24–§27).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan baris urutan ke dalam empat kasus spesifik agar perbedaan keterhubungan dan kekompakan terlihat jelas tanpa menyamaratakan semua ruang urutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris ℚ_urutan: T₂ = Ya, Terhubung = Tidak (terpotong titik irasional √2), Kompak = Tidak, Metrisabel = Ya. Latihan: Tambahkan baris ke-5 untuk [0, 1] dengan urutan biasa.</p>
  <h4>Batas Cakupan</h4><p>Status metrisabel ruang urutan umum tidak dibuktikan di sini; cukup kasus klasik.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat saat mengerjakan Bab 14 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis satu baris umum &#x27;Topologi urutan → Terhubung&#x27; padahal ℤ dan ℚ tidak terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi konsistensi baris dengan implikasi umum</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — D. Verifikasi konsistensi baris dengan implikasi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji setiap baris tabel agar tidak melanggar teorema dasar seperti T₂ ⇒ T₁ ⇒ T₀ dan Metrisabel ⇒ T₂.</p>
  <h4>Poin bahasan</h4><p>Daftar cek implikasi logis; mendeteksi sel kontradiktif; audit akhir tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris valid wajib mematuhi rantai Metrisabel ⇒ T₂ ⇒ T₁ ⇒ T₀ serta Kompak (di ruang metrik) ⇒ Terbatas (Sutherland, 2009, Bab 3–5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap baris dari kanan ke kiri: jika kolom Metrisabel = Ya, pastikan T₂, T₁, dan T₀ semuanya Ya; jika Terhubung = Tidak, pastikan bukan τ_i atau τ_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila ada baris menulis &#x27;Metrisabel = Ya, T₁ = Tidak&#x27;, uji konsistensi langsung menandainya cacat karena setiap ruang metrik wajib T₁ dan T₂. Latihan: Rancang satu kombinasi label sifat mustahil lainnya menggunakan implikasi T₂ ⇒ limit tunggal.</p>
  <h4>Batas Cakupan</h4><p>Memverifikasi konsistensi logis tabel tanpa menambah pembuktian baru.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan tabel rujukan Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Menyalin label sifat antar kolom tanpa mengecek implikasi logis antar kolom.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca dan memakai tabel untuk menolak klaim</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — E. Latihan membaca dan memakai tabel untuk menolak klaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan baris tabel Bab 11 sebagai sumber contoh penyangkal instan bagi pernyataan topologi umum.</p>
  <h4>Poin bahasan</h4><p>Ubah klaim menjadi pasangan (hipotesis, kesimpulan); cari baris tabel dengan hipotesis Ya dan kesimpulan Tidak.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode pencarian contoh penyangkal paling efisien adalah memindai tabel sifat untuk baris yang memenuhi premis tetapi menggagalkan konklusi (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandaskan premis P dan konklusi Q dari klaim &#x27;jika P maka Q&#x27;, lalu pindai kolom P untuk nilai Ya yang berpasangan dengan kolom Q bernilai Tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim: &#x27;Setiap ruang T₀ bersifat T₁&#x27;. Premis T₀ = Ya, konklusi T₁ = Tidak langsung tertangkap oleh baris τ_p (|X| ≥ 2)! Latihan: Gunakan tabel untuk menolak klaim &#x27;Setiap ruang Hausdorff terhubung&#x27; dan &#x27;Setiap ruang kompak bersifat metrisabel&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Melatih pembaca menggunakan tabel sebagai alat kerja nyata.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 12 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan pernyataan salah berlama-lama alih-alih mencari satu baris penyangkal di tabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum topologi khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan miskonsepsi paling sering terjadi saat membandingkan topologi diskrit, tak diskrit, kolom, dan urutan beserta saksi penyangkal singkatnya.</p>
  <details>
  <summary><h3>A. Menganggap topologi kolom sama dengan urutan</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — A. Menganggap topologi kolom sama dengan urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kekeliruan yang menyamakan topologi titik tertentu τ_p dengan topologi urutan pada himpunan yang sama.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pemisahan T₀ vs T₂; ada titik terbuka khusus di τ_p; ketiadaan perbandingan inklusi di ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi titik tertentu τ_p gagal Hausdorff (|X| ≥ 2) sehingga mustahil berupa topologi urutan karena setiap topologi urutan selalu Hausdorff (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji satu sifat pembeda cepat: pada kandidat topologi urutan, periksa apakah dua titik berbeda mana pun terpisah oleh dua terbuka saling lepas; di τ_p hal ini selalu gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {1, 2, 3}, τ₁ = {∅, {1}, {1, 2}, {1, 3}, X} tidak bisa diperoleh dari urutan total mana pun karena setiap urutan total pada 3 titik selalu menghasilkan topologi diskrit ber-8 anggota! Latihan: Tunjukkan saksi himpunan terbuka yang membuktikan τ_p ≠ τ_urutan pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Mengklarifikasi miskonsepsi inti judul buku.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4, Bab 7, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap topologi pada himpunan terurut berasal dari relasi urutan.</p>
  </details>
  <details>
  <summary><h3>B. Mengira setiap ruang topologi pasti metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — B. Mengira setiap ruang topologi pasti metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan τ_i dan τ_p untuk mematahkan kebiasaan berpikir berbasis jarak ε–δ dari Buku 05.</p>
  <h4>Poin bahasan</h4><p>Syarat perlu Hausdorff; contoh penyangkal dua titik Sierpiński; peran aksioma umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap ruang metrik memenuhi sifat Hausdorff, ruang dua titik Sierpiński dan ruang tak diskrit (|X| ≥ 2) membuktikan bahwa topologi lebih umum dari ruang metrik (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan mustahil ada metrik d dengan meninjau dua titik x ≠ y, mengambil ε = d(x, y)/2, dan memperlihatkan bola terbuka gagal muncul dalam koleksi τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b} dengan τ_i, seandainya ada metrik d maka d(a, b) = c positif dan bola B(a, c/2) = {a} harus terbuka — kontradiksi karena {a} ∉ τ_i. Latihan: Ulangi pembuktian kontradiksi ini untuk τ_a pada {a, b}.</p>
  <h4>Batas Cakupan</h4><p>Cukup syarat perlu T₂; tidak masuk teorema metrisasi Nagata-Smirnov.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali tujuan abstraksi Buku 06–07.</p>
  <h4>Kesalahan umum</h4><p>Mencoba selalu menggambar bola bundar untuk semua ruang topologi abstrak.</p>
  </details>
  <details>
  <summary><h3>C. Mengira topologi urutan tidak pernah diskrit</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — C. Mengira topologi urutan tidak pernah diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membongkar anggapan bahwa topologi urutan selalu &#x27;mulus&#x27; seperti ℝ padahal ℤ dan setiap himpunan berhingga menjadi diskrit.</p>
  <h4>Poin bahasan</h4><p>Contoh ℤ dan ℕ; loncatan (n, n+1) = ∅; titik ujung {a₀} = [a₀, b).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam topologi urutan pada ℤ, setiap singleton {n} = (n − 1, n + 1) terbuka sehingga topologinya persis diskrit (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menolak klaim &#x27;urutan tak pernah diskrit&#x27;, cukup tuliskan satu singleton sembarang {k} sebagai selang terbuka (k − 1, k + 1) pada ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada himpunan terurut X = {1, 2, 3, 4}, tak ada satu pun himpunan bagian yang gagal terbuka; jadi τ_urutan(X) = P(X) dengan 16 anggota. Latihan: Jelaskan mengapa pada {0} ∪ {1/n} topologi urutannya bukan diskrit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kekeliruan umum tentang ruang urutan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan hasil Bab 7.D dan Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sifat semua ruang urutan dengan sifat garis real ℝ.</p>
  </details>
  <details>
  <summary><h3>D. Menganggap &#x27;tidak terbuka&#x27; berarti &#x27;tertutup&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — D. Menganggap &#x27;tidak terbuka&#x27; berarti &#x27;tertutup&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan logika biner dengan menunjukkan himpunan yang sekaligus clopen dan himpunan yang bukan keduanya.</p>
  <h4>Poin bahasan</h4><p>Empat kategori subhimpunan: terbuka saja, tertutup saja, clopen, bukan keduanya; contoh di ℝ, τ_d, τ_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam sembarang ruang topologi, terbuka dan tertutup bukanlah negasi langsung; suatu himpunan bisa bersifat keduanya (clopen) atau bukan keduanya sama sekali (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keterbukaan U dan keterbukaan komplemen X \ U secara terpisah sebelum memberi salah satu dari empat label.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ baku: [0, 1) tidak terbuka dan juga tidak tertutup (sebab komplemennya memuat ujung 1 tanpa selang terbuka). Pada τ_d: {1} terbuka sekaligus tertutup. Latihan: Berikan satu contoh himpunan &#x27;bukan keduanya&#x27; pada (X, τ_p) untuk |X| ≥ 3.</p>
  <h4>Batas Cakupan</h4><p>Menekankan ketepatan terminologi topologi dasar.</p>
  <h4>Keterkaitan</h4><p>Sering diuji kembali dalam latihan Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;karena A tidak terbuka maka A tertutup&#x27; dalam pembuktian.</p>
  </details>
  <details>
  <summary><h3>E. Mengira limit barisan yang ada pasti tunggal</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — E. Mengira limit barisan yang ada pasti tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus asumsi kalkulus tentang ketunggalan limit dengan memakai contoh ruang tak diskrit dan ruang kolom.</p>
  <h4>Poin bahasan</h4><p>Saksi τ_i: x_n konvergen ke semua titik; saksi τ_p: x_n = p konvergen ke semua titik; peran Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketunggalan limit barisan hanya dijamin pada ruang yang bersifat Hausdorff (T₂) (Willard, 2004, Bab 4, §10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan suatu barisan memiliki dua titik limit berbeda L₁ ≠ L₂ dengan memperlihatkan setiap lingkungan terbuka L₁ maupun L₂ selalu memuat ekor barisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b} dengan τ_a = {∅, {a}, X}, barisan konstan x_n = a masuk ke semua lingkungan terbuka a (yaitu {a}, X) sekaligus semua lingkungan terbuka b (yaitu X); jadi limitnya adalah {a, b}. Latihan: Cek apakah barisan x_n = b pada ruang Sierpiński tersebut juga punya dua limit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada barisan berindeks bilangan asli.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 2.E, 3.D, dan 5.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan L₁ = L₂ begitu mengetahui x_n → L₁ dan x_n → L₂ tanpa memeriksa syarat T₂.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan diskrit dan tak diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertingkat untuk memantapkan konstruksi, aksioma, basis, kontinuitas, dan konvergensi pada topologi diskrit, tak diskrit, dan kolom.</p>
  <details>
  <summary><h3>A. Soal himpunan kecil |X| = 2 dan |X| = 3</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — A. Soal himpunan kecil |X| = 2 dan |X| = 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji keterampilan menuliskan seluruh anggota τ_d, τ_i, dan τ_p beserta basis minimal dan himpunan tertutupnya.</p>
  <h4>Poin bahasan</h4><p>Daftar lengkap anggota; hitung kardinalitas 2ⁿ vs 2 vs 1 + 2^{n−1}; klasifikasi 4 label clopen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan ber-n elemen, jumlah himpunan terbuka memenuhi |τ_d| = 2ⁿ, |τ_i| = 2 (untuk n ≥ 1), dan |τ_p| = 1 + 2^{n−1} (Steen dan Seebach, 1995, Bagian II, Contoh 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menuliskan ∅ dan X, tambahkan subhimpunan wajib sesuai rumus keluarga, lalu hitung komplemen masing-masing untuk mendaftar himpunan tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Pada X = {x, y, z}, daftarkan semua anggota τ_y, basis minimalnya, dan tentukan status clopen tiap singleton. Kunci ringkas: |τ_y| = 5, ℬ_y = {{y}, {x, y}, {y, z}}, {y} terbuka saja, {x} dan {z} tertutup saja. Latihan: Ulangi untuk X = {1, 2, 3, 4} dengan p = 4.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada himpunan berhingga kecil agar bebas kesalahan hitung.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman langsung Bab 2–4.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung rumus ukuran topologi kolom menjadi 2^{n−1} karena lupa menambah ∅.</p>
  </details>
  <details>
  <summary><h3>B. Soal kontinuitas fungsi antar tiga keluarga</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — B. Soal kontinuitas fungsi antar tiga keluarga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah fungsi f: X → Y kontinu untuk kombinasi domain dan kodomain dari {τ_d, τ_i, τ_p}.</p>
  <h4>Poin bahasan</h4><p>Prapeta himpunan terbuka; domain diskrit; kodomain tak diskrit; kasus antar dua topologi kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f: (X, τ_p) → (Y, τ_q) kontinu jika dan hanya jika untuk setiap V ∈ τ_q, f⁻¹(V) = ∅ atau p ∈ f⁻¹(V), yaitu ekuivalen dengan f(p) = q atau f konstan (Munkres, 2000, Bab 2, §18).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil V ∈ τ_Y minimal dari basis ℬ_Y, hitung f⁻¹(V), lalu periksa apakah hasilnya selalu berada dalam τ_X.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Misal f: ({1, 2, 3}, τ₁) → ({a, b}, τ_a) dengan f(1) = b, f(2) = a, f(3) = b. Cek prapeta {a}: f⁻¹({a}) = {2} ∉ τ₁ (tidak memuat 1), jadi f TIDAK kontinu! Latihan: Tentukan semua fungsi kontinu f: ({1, 2}, τ₁) → ({a, b}, τ_a).</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji fungsi eksplisit sederhana.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2.D, 3.C, dan 4.A dalam satu paket soal.</p>
  <h4>Kesalahan umum</h4><p>Mengecek f(U) terbuka di kodomain alih-alih mengecek prapeta f⁻¹(V) terbuka di domain.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran konvergensi barisan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — C. Soal campuran konvergensi barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan seluruh titik limit untuk barisan-barisan uji pada ruang diskrit, tak diskrit, dan kolom.</p>
  <h4>Poin bahasan</h4><p>Barisan konstan; barisan periodik; barisan tanpa pengulangan; himpunan semua limit.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan titik limit barisan (x_n) bergantung penuh pada lingkungan terbuka terkecil tiap calon titik limit L (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap calon limit L ∈ X, ambil himpunan terbuka terkecil U_L yang memuat L, lalu periksa apakah ada N sedemikian sehingga x_n ∈ U_L untuk semua n ≥ N.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Pada X = {p, q, r} dengan τ_p, tentukan semua limit dari barisan x_n = p (n genap), q (n ganjil). Untuk p: {p} gagal memuat suku ganjil; untuk q: {p, q} memuat seluruh suku! Jadi himpunan limitnya tepat {q}. Latihan: Tentukan himpunan limit barisan y_n = p (n kelipatan 3), q (lainnya) pada ruang yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada barisan berindeks bilangan asli.</p>
  <h4>Keterkaitan</h4><p>Menguji ketepatan konsep non-ketunggalan limit Bab 5.E dan 12.E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan barisan yang memuat p dan q bergantian tidak bisa konvergen sama sekali di τ_p.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan dan kunci verifikasi aksioma</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — D. Pembahasan dan kunci verifikasi aksioma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan format pembuktian singkat dan tegas agar jawaban latihan tidak melewatkan saksi gagal atau syarat basis.</p>
  <h4>Poin bahasan</h4><p>Format 3 baris verifikasi; mencantumkan saksi konkret; cek kelengkapan himpunan terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim kegagalan aksioma atau ketidakkontinuitasan cukup dibuktikan oleh satu contoh penyangkal konkret yang memenuhi premis dan melanggar definisi (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kunci jawaban dalam tiga langkah: (1) tulis putusan Ya/Tidak; (2) bila Ya, rujuk aksioma/basis yang dipenuhi; (3) bila Tidak, tulis tepat satu saksi konkret seperti f⁻¹({a}) = {2} ∉ τ₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kunci baik: &#x27;g: (ℝ, τ_i) → (ℝ, τ_d) dengan g(x) = x² tidak kontinu sebab {1} ∈ τ_d namun g⁻¹({1}) = {−1, 1} ∉ τ_i&#x27;. Latihan: Tuliskan kunci 3 baris serupa untuk menolak &#x27;id: (ℝ, τ_urutan) → (ℝ, τ_d) kontinu&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Standar format jawaban mandiri bagi pembaca.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan verifikasi untuk Bab 14 juga.</p>
  <h4>Kesalahan umum</h4><p>Menjawab &#x27;tidak kontinu&#x27; tanpa menyebutkan himpunan terbuka mana yang prapetanya gagal.</p>
  </details>
  <details>
  <summary><h3>E. Latihan melengkapi koleksi menjadi topologi terkecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — E. Latihan melengkapi koleksi menjadi topologi terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan topologi terkecil yang memuat satu koleksi kecil pada X = {a, b, c, d} lalu mengidentifikasi apakah hasilnya diskrit atau kolom.</p>
  <h4>Poin bahasan</h4><p>Penutupan terhadap irisan berhingga; penutupan terhadap gabungan; pengenalan struktur hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi terkecil yang memuat keluarga 𝒞 diperoleh dengan mengambil semua gabungan dari irisan berhingga anggota 𝒞 beserta ∅ dan X (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tambahkan ∅ dan X. Langkah 2: Bentuk semua irisan pasangan (termasuk irisan kosong = X). Langkah 3: Bentuk semua gabungan yang mungkin hingga koleksi tak bertambah lagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Lengkapi 𝒞 = {{1, 2}, {1, 3}, {1, 4}} pada X = {1, 2, 3, 4}. Irisannya menghasilkan {1}; gabungannya menghasilkan {1, 2, 3}, {1, 2, 4}, {1, 3, 4}, dan X. Hasilnya tepat sama dengan topologi kolom τ₁ (9 anggota)! Latihan: Lengkapi 𝒟 = {{1, 2}, {2, 3}, {3, 4}} pada X yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada himpunan hingga kecil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 06 (subbasis) dengan identifikasi keluarga Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Hanya menutup koleksi terhadap gabungan lalu lupa menutup terhadap irisan berhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan topologi urutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan latihan pada himpunan terurut biasa, berlubang, berujung, dan urutan leksikografis beserta verifikasi basis dan sifat pemisahan.</p>
  <details>
  <summary><h3>A. Soal urutan biasa pada ℤ, ℚ, dan ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — A. Soal urutan biasa pada ℤ, ℚ, dan ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji keterampilan membedakan sifat terbuka, tertutup, dan basis selang pada tiga himpunan angka terpenting.</p>
  <h4>Poin bahasan</h4><p>Keterbukaan {n} di ℤ; kegagalan {q} terbuka di ℚ; selang terbuka berujung irasional di ℚ.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam topologi urutan pada ℚ, selang (√2, √3)_ℚ = {q ∈ ℚ : √2 lebih awal dari q lebih awal dari √3} tetap terbuka meski √2, √3 ∉ ℚ karena merupakan gabungan selang (a, b)_ℚ berujung rasional (Munkres, 2000, Bab 2, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji A terbuka di X, ambil sembarang x ∈ A lalu konstruksikan satu selang basis urutan di dalam X yang memuat x dan termuat penuh di dalam A.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Pada ℚ, buktikan A = {q ∈ ℚ : q² lebih besar dari 2} terbuka. Ambil q ∈ A (misal q positif), maka q lebih besar dari √2; pilih r ∈ ℚ dengan √2 lebih awal dari r lebih awal dari q, lalu selang (r, q + 1)_ℚ termuat di A! Latihan: Buktikan bahwa {q ∈ ℚ : q² kurang dari 2} juga terbuka dan simpulkan ℚ tak terhubung.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat urutan intrinsik ℤ, ℚ, dan ℝ.</p>
  <h4>Keterkaitan</h4><p>Meneruskan materi Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menolak selang {q ∈ ℚ : q² kurang dari 2} sebagai terbuka hanya karena batasnya √2 tidak ada di ℚ.</p>
  </details>
  <details>
  <summary><h3>B. Soal urutan pada himpunan berujung [0, 1] dan [0, 1) ∪ {2}</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — B. Soal urutan pada himpunan berujung [0, 1] dan [0, 1) ∪ {2}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penanganan basis sinar setengah tertutup di titik terkecil, terbesar, dan titik terisolasi.</p>
  <h4>Poin bahasan</h4><p>Lingkungan [0, ε) dan (1−ε, 1]; sifat clopen {2}; pemisahan ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada X = [0, 1) ∪ {2} dengan urutan biasa, titik {2} terbuka sebab {2} = (1/2, 2] merupakan anggota basis tipe ketiga (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi titik ujung minimum dan maksimum, lalu uji keterbukaan titik terpisah memakai selang yang melewati celah antar komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Pada X = [0, 1) ∪ {2}, tunjukkan apakah [0, 1) terbuka sekaligus tertutup. Jawab: [0, 1) = [0, 2) terbuka, dan komplemennya {2} = (0, 2] terbuka, sehingga keduanya clopen! Latihan: Cek apakah (0, 1] terbuka pada X = [0, 1] ∪ [2, 3].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu dimensi terurut.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 9.A–9.D.</p>
  <h4>Kesalahan umum</h4><p>Mencari selang terbuka dua sisi (2 − ε, 2 + ε) di dalam X yang sebenarnya tidak memuat titik di kiri 2.</p>
  </details>
  <details>
  <summary><h3>C. Soal urutan leksikografis pada [0, 1] × [0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — C. Soal urutan leksikografis pada [0, 1] × [0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan perhitungan selang terbuka dan pemisahan dua titik pada persegi satuan dengan urutan kamus.</p>
  <h4>Poin bahasan</h4><p>Dua titik pada garis vertikal sama; dua titik berbeda x; ketiadaan titik interior pada garis vertikal tanpa segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam urutan leksikografis pada persegi satuan I², setiap himpunan {x} × (a, b) adalah himpunan terbuka, sedangkan segmen {x} × [0, 1] tidak terbuka karena ujung bawahnya tak memuat titik kiri dekat (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dua titik ujung (x₁, y₁) dan (x₂, y₂): jika x₁ = x₂ gambar segmen vertikal di antaranya; jika x₁ lebih awal dari x₂ masukkan bagian atas x₁, seluruh x di antara, dan bagian bawah x₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Pada I² leksikografis, tentukan apakah U = {0,5} × (0,2; 0,8) terbuka. Ya, karena tepat sama dengan selang terbuka ((0,5; 0,2), (0,5; 0,8)). Latihan: Jelaskan mengapa titik (0,5; 0) tidak berada di dalam interior himpunan {0,5} × [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas keterbukaan selang dan titik dasar di I².</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menggambar U = {0,5} × (0,2; 0,8) sebagai himpunan tertutup bervolume nol seperti pada ℝ² Euclidean.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi dua arah dan saksi pemisahan Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — D. Verifikasi dua arah dan saksi pemisahan Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti Hausdorff lengkap pada dua titik acak dari himpunan terurut berloncatan maupun rapat.</p>
  <h4>Poin bahasan</h4><p>Dua kasus (ada titik tengah vs selang kosong); penulisan eksplisit dua selang lepas; cek keanggotaan masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti Hausdorff pada ruang urutan selalu terbagi atas apakah selang terbuka (x, y) tak kosong atau kosong (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan x lebih awal dari y: periksa apakah (x, y) memuat elemen c; bila ya pakai (−∞, c) dan (c, ∞); bila kosong pakai (−∞, y) dan (x, ∞).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Pisahkan titik x = (0,5; 1) dan y = (0,6; 0) pada [0, 1] × {0, 1} leksikografis. Pilih titik antara c = (0,55; 0); maka U = [(0, 0), (0,55; 0)) memuat x, V = ((0,55; 0), (1, 1)] memuat y, dan U ∩ V = ∅. Latihan: Pisahkan (0,5; 0) dan (0,5; 1) pada ruang yang sama.</p>
  <h4>Batas Cakupan</h4><p>Menjaga disiplin bukti dua kasus.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kasus (x, y) = ∅ saat menulis bukti Hausdorff untuk ruang urutan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membedakan ℝ_urutan vs ℝ_l vs ℝ_d</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — E. Latihan membedakan ℝ_urutan vs ℝ_l vs ℝ_d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketelitian dalam menempatkan selang setengah terbuka [a, b) dan singleton {a} pada tiga topologi garis real.</p>
  <h4>Poin bahasan</h4><p>Inklusi tegas τ_urutan ⊂ τ_l ⊂ τ_d; uji keterbukaan [0, 1), (0, 1), {0}, dan ℚ.</p>
  <h4>Definisi &amp; notasi</h4><p>Di garis real berlaku rantai inklusi tegas τ_urutan ⊂ τ_l ⊂ τ_d karena [0, 1) ∈ τ_l \ τ_urutan dan {0} ∈ τ_d \ τ_l (Steen dan Seebach, 1995, Bagian II, Contoh 51).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel 4 baris ({0}, (0, 1), [0, 1), ℚ) × 3 kolom (τ_urutan, τ_l, τ_d) lalu isi Ya/Tidak memakai definisi basis masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil kunci cepat: {0} hanya Ya di τ_d; (0, 1) Ya di ketiganya; [0, 1) Ya di τ_l dan τ_d; ℚ hanya Ya di τ_d. Latihan: Tambahkan baris ke-5 untuk himpunan (0, 1] dan baris ke-6 untuk [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Hanya tiga topologi pada himpunan dasar ℝ.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 8.D dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira [0, 1) dan (0, 1] sama-sama terbuka di topologi batas bawah ℝ_l.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita peringkat dan keterbukaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario nyata peringkat, akses sistem, dan toleransi urutan menjadi model topologi diskrit, kolom, atau urutan yang sesuai.</p>
  <details>
  <summary><h3>A. Membaca data aturan peringkat atau hierarki</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — A. Membaca data aturan peringkat atau hierarki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi elemen dasar X dan menentukan aturan himpunan terbuka yang paling alami dari teks soal cerita.</p>
  <h4>Poin bahasan</h4><p>Pemetaan aktor → X; aturan &#x27;minimal peringkat k&#x27; → sinar urutan; aturan &#x27;selalu sertakan admin&#x27; → topologi kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemodelan kualitatif menggunakan ruang topologi berhingga mengaitkan himpunan terbuka dengan keadaan yang dapat diamati atau diverifikasi secara lokal (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca teks soal lalu cari kata kunci: (1) &#x27;hanya kelompok yang memuat admin&#x27; → τ_admin; (2) &#x27;semua di atas skor k&#x27; → sinar urutan; (3) &#x27;setiap pilihan berdiri sendiri&#x27; → τ_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario: Pada tim {Admin, Staf1, Staf2}, setiap ruang rapat digital yang sah wajib memuat Admin (atau kosong). Model yang tepat adalah topologi kolom τ_Admin dengan 5 konfigurasi sah. Latihan: Tentukan model topologi untuk daftar kelas nilai {A, B, C, D} bila aturan akses selalu berbentuk &#x27;lebih tinggi dari batas x&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi struktural tanpa statistik inferensial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 07 dengan pemikiran pemodelan.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai jarak angka Euclidean padahal data soal hanya berupa peringkat kualitatif.</p>
  </details>
  <details>
  <summary><h3>B. Memodelkan papan peringkat dengan sistem seri</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — B. Memodelkan papan peringkat dengan sistem seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan model urutan ketat vs urutan yang memiliki nilai sama (seri) dan akibatnya terhadap basis terbuka.</p>
  <h4>Poin bahasan</h4><p>Aturan urutan total untuk pemecah seri; penggunaan urutan leksikografis (skor, waktu); selang terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika dua peserta memiliki skor sama, penambahan tie-breaker kedua membentuk urutan leksikografis total sehingga topologi urutan sah dibangun (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pasangan (skor, negasi waktu_selesai), terapkan urutan kamus dari kiri ke kanan, lalu bentuk himpunan peserta dalam rentang terbuka antara dua peringkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data {(80, −12), (80, −10), (90, −15)}, urutan menaik menempatkan (80, −12) lebih awal dari (80, −10) lebih awal dari (90, −15), sehingga semua tiga peserta terpisah secara Hausdorff. Latihan: Jelaskan apakah tanpa tie-breaker dua peserta berskor 80 masih dapat dipisahkan oleh topologi urutan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas urutan leksikografis berdimensi dua.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 7.C pada konteks pemeringkatan.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan parsial dengan nilai seri langsung memenuhi sifat Hausdorff.</p>
  </details>
  <details>
  <summary><h3>C. Menafsirkan keterbukaan pada rentang ambang batas</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — C. Menafsirkan keterbukaan pada rentang ambang batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek apakah keputusan &#x27;lolos bila skor di atas ambang s&#x27; atau &#x27;minimal s&#x27; menghasilkan himpunan terbuka pada ℝ.</p>
  <h4>Poin bahasan</h4><p>Perbedaan lebih dari vs ≥; ambang ketat (s, ∞) terbuka; ambang inklusif [s, ∞) tertutup bukan terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam topologi urutan baku ℝ, kondisi batas ketat x lebih besar dari s menghasilkan himpunan terbuka (s, ∞), sedangkan kondisi inklusif x ≥ s menghasilkan himpunan tertutup [s, ∞) (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah kalimat syarat menjadi pertidaksamaan aljabar; periksa apakah tanda batas berupa ketat (terbuka) atau inklusif (tertutup).</p>
  <h4>Contoh &amp; latihan</h4><p>Aturan &#x27;lulus bila nilai ≥ 70&#x27; pada ℝ membentuk [70, ∞) yang tertutup namun tidak terbuka (titik batas 70 rentan terhadap gangguan negatif sekecil apa pun!). Sebaliknya aturan &#x27;skor diskrit {0, 1, ..., 100}&#x27; membuat [70, 100] tetap terbuka sebab ruangnya diskrit. Latihan: Tafsirkan mengapa aturan &#x27;70 kurang dari nilai kurang dari 90&#x27; terbuka di ℝ.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan stabilitas terhadap gangguan kecil dengan keterbukaan.</p>
  <h4>Keterkaitan</h4><p>Jembatan intuitif ke konsep kontinuitas dan ketahanan keputusan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat ≥ 70 pada data kontinu berperilaku sama dengan syarat ≥ 70 pada skor bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa kewajaran dengan kasus ekstrem kosong dan penuh</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — D. Memeriksa kewajaran dengan kasus ekstrem kosong dan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah aturan skenario tetap konsisten saat tidak ada peserta (∅) dan saat semua peserta masuk (X).</p>
  <h4>Poin bahasan</h4><p>Cek ∅ dan X; cek irisan dua aturan akses; cek gabungan banyak kelompok.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi model topologi mensyaratkan aturan gabungan dan irisan tetap menghasilkan konfigurasi yang diakui sebagai sah (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji 3 kasus batas: kondisi tak ada yang lolos (∅), kondisi semua lolos (X), dan kondisi memenuhi aturan A sekaligus aturan B (irisan A ∩ B).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila aturan menyatakan &#x27;minimal 1 staf aktif&#x27;, maka irisan {Admin, Staf1} ∩ {Admin, Staf2} = {Admin} tetap sah, namun ∅ wajib tetap ditambahkan secara formal agar aksioma topologi lengkap. Latihan: Uji apakah aturan &#x27;minimal 2 anggota dalam rapat pada tim 3 orang&#x27; membentuk topologi jika ditambah ∅.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi aksioma pada kasus cerita.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan disiplin pengujian di Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan kasus kosong ∅ sehingga struktur gagal memenuhi aksioma pertama.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat keputusan pemilihan model dalam satu ringkasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — E. Mencatat keputusan pemilihan model dalam satu ringkasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum alasan mengapa suatu skenario memilih topologi diskrit, kolom, atau urutan beserta satu keterbatasannya.</p>
  <h4>Poin bahasan</h4><p>Format 4 baris: X, keluarga terpilih, alasan aksioma/sifat, dan keterbatasan model.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi model ringkas menjaga keterlacakan antara asumsi urutan atau izin akses dengan sifat ruang seperti Hausdorff atau keterhubungan (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ringkasan empat butir: (1) definisikan X; (2) sebut keluarga τ; (3) cantumkan satu sifat kunci yang relevan dengan cerita; (4) sebut satu asumsi yang bila diubah mengganti model.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan contoh: X = tim 3 orang | τ_Admin (kolom) | sifat: setiap rapat tak kosong terhubung via Admin | batasan: tak memenuhi Hausdorff sehingga staf tak bisa diisolasi tanpa Admin. Latihan: Susun ringkasan 4 butir serupa untuk peringkat nilai ujian berbasis bilangan bulat 0–100.</p>
  <h4>Batas Cakupan</h4><p>Melatih komunikasi matematis yang ringkas dan jelas.</p>
  <h4>Keterkaitan</h4><p>Penutup bagian pemodelan cerita sebelum masuk Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memilih model tanpa menyebutkan batasan asumsi seperti kontinu vs diskrit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir letak titik terisolasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara mengenali dan menaksir titik terisolasi pada ruang diskrit, kolom, dan urutan tanpa harus memvisualisasikan seluruh himpunan secara rinci.</p>
  <details>
  <summary><h3>A. Definisi formal titik terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — A. Definisi formal titik terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat tepat kapan sebuah titik x ∈ X disebut titik terisolasi di dalam ruang (X, τ).</p>
  <h4>Poin bahasan</h4><p>Syarat {x} ∈ τ; ekuivalen bukan titik limit X; perbandingan terhadap himpunan padat.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik x ∈ X disebut titik terisolasi dari (X, τ) jika dan hanya jika singleton {x} merupakan himpunan terbuka di dalam τ (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah terdapat minimal satu himpunan terbuka U ∈ τ sedemikian sehingga U = {x} (atau U ∩ X = {x} di dalam subruang).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = [0, 1] ∪ {2} dengan urutan biasa, 2 terisolasi karena (1/2, 2] = {2} ∈ τ; sebaliknya 1 tidak terisolasi karena setiap selang (a, 1] memuat titik antara a dan 1. Latihan: Tentukan himpunan semua titik terisolasi pada X = (0, 1) ∪ {3, 5}.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dasar titik terisolasi vs titik limit.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membedakan ruang diskrit, kolom, dan urutan.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik ujung terpisah seperti 1 pada [0, 1] otomatis menjadi titik terisolasi.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa titik terisolasi di ruang diskrit, tak diskrit, dan kolom</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — B. Memeriksa titik terisolasi di ruang diskrit, tak diskrit, dan kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tepat himpunan titik terisolasi Iso(X) pada ketiga keluarga non-urutan Buku 07.</p>
  <h4>Poin bahasan</h4><p>Iso(X, τ_d) = X; Iso(X, τ_i) = ∅ (|X| ≥ 2); Iso(X, τ_p) = {p}.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam topologi titik tertentu (X, τ_p), hanya titik khusus p yang bersifat terisolasi sebab setiap U terbuka tak kosong wajib memuat p (Steen dan Seebach, 1995, Bagian II, Contoh 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi langsung definisi terbuka tiap keluarga: periksa untuk tiap x ∈ X apakah {x} memenuhi syarat keanggotaan τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {1, 2, 3, 4}: di τ_d, Iso = {1, 2, 3, 4}; di τ_i, Iso = ∅; di τ₃, Iso = {3} saja! Latihan: Hitung Iso(X) untuk ruang Sierpiński X = {a, b}, τ = {∅, {a}, X}.</p>
  <h4>Batas Cakupan</h4><p>Hasil berlaku bagi sembarang ukuran X ≥ 2.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 2, 3, dan 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik q ≠ p pada topologi kolom ikut terisolasi karena {q} bersifat tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir titik terisolasi lewat celah pada ruang urutan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — C. Menaksir titik terisolasi lewat celah pada ruang urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali titik terisolasi di ruang urutan melalui syarat keberadaan pendahulu dan penerus langsung.</p>
  <h4>Poin bahasan</h4><p>Titik interior: punya pendahulu dan penerus langsung; titik min/max: punya penerus/pendahulu langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang urutan total X (|X| ≥ 2), titik interior x terisolasi bila ia memiliki pendahulu langsung a dan penerus langsung b sehingga {x} = (a, b) (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sisi kiri dan kanan x: (1) bila x ada di tengah, cek apakah selang kiri (a, x) = ∅ dan kanan (x, b) = ∅; (2) bila x elemen terkecil, cukup cek ada b dengan (x, b) = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {0} ∪ {1/n : n ≥ 1}, titik 1/3 memiliki pendahulu 1/4 dan penerus 1/2 sehingga {1/3} = (1/4, 1/2) terbuka (terisolasi). Titik 0 tidak punya penerus langsung sehingga bukan titik terisolasi! Latihan: Tentukan apakah titik 1/2 terisolasi pada X = [0, 1/3] ∪ {1/2} ∪ [2/3, 1].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas ruang terurut total.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa sisi kiri atau sisi kanan saat menguji keterisolasian titik interior.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan titik terisolasi dan titik batas</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — D. Perbedaan titik terisolasi dan titik batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca tidak mencampuradukkan titik terisolasi (selalu dalam A) dengan titik batas yang belum tentu terisolasi.</p>
  <h4>Poin bahasan</h4><p>Titik terisolasi x ∈ int({x}); titik 0 pada {0} ∪ {1/n} adalah titik limit bukan terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik terisolasi selalu merupakan titik interior dari singletonnya sendiri dan sekaligus bukan titik limit dari X \ {x} (Willard, 2004, Bab 2, §4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua uji: uji {x} ∈ τ (terisolasi) dan uji apakah setiap lingkungan terbuka U memuat titik lain selain x (titik limit).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada K₀ = {0} ∪ {1/n}, titik 0 bukan terisolasi sebab setiap lingkungan [0, ε) selalu memuat tak hingga banyak suku 1/n; jadi 0 adalah titik limit dari {1/n}. Latihan: Tentukan semua titik limit dari ℕ di dalam ruang (ℕ, τ₀) (topologi kolom di 0).</p>
  <h4>Batas Cakupan</h4><p>Menekankan presisi istilah dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan ke kajian penyangkal Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap titik terpisah yang tertulis sendirian di luar selang seperti {0} di {0} ∪ {1/n} pasti terisolasi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan Iso(X) pada lima contoh campuran</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — E. Latihan membandingkan Iso(X) pada lima contoh campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kecepatan dan ketepatan menentukan Iso(X) untuk lima ruang campuran dari seluruh bab sebelumnya.</p>
  <h4>Poin bahasan</h4><p>Lima contoh uji; klasifikasi tepat ∅, {p}, seluruh X, atau himpunan bagian sejati; verifikasi satu baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah ruang disebut diskrit jika dan hanya jika Iso(X) = X (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk masing-masing dari 5 ruang uji, tuliskan himpunan Iso(X) lalu tambahkan tepat satu saksi terbuka untuk tiap tipe titik terisolasi yang ditemukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji: (1) (ℝ, τ_urutan) → ∅; (2) (ℤ, τ_urutan) → ℤ; (3) (ℝ, τ₀) → {0}; (4) (ℝ, τ_i) → ∅; (5) [0, 1] × {0, 1} leksikografis → {(0, 0), (1, 1)}. Latihan: Hitung Iso(X) untuk X = {1/n : n ∈ ℕ} dengan urutan biasa dan bandingkan dengan K₀ = {0} ∪ {1/n : n ∈ ℕ}.</p>
  <h4>Batas Cakupan</h4><p>Latihan pengayaan terintegrasi sebelum Bab 17.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis penyangkal di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis Iso([0, 1] × {0, 1} leksikografis) = ∅ karena lupa mengecek titik ujung terkecil dan terbesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Topologi khusus dan contoh penyangkal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara memilih tepat satu ruang dari Buku 07 untuk mematahkan berbagai dugaan umum tentang pemisahan, keterhubungan, kekompakan, dan limit.</p>
  <details>
  <summary><h3>A. Contoh kasus dugaan yang runtuh oleh ruang tak diskrit</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — A. Contoh kasus dugaan yang runtuh oleh ruang tak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mematahkan dugaan tentang ketunggalan limit dan keterpisahan titik memakai ruang tak diskrit dua titik.</p>
  <h4>Poin bahasan</h4><p>Dugaan &#x27;barisan konstan hanya punya 1 limit&#x27;; dugaan &#x27;setiap ruang topologi T₀&#x27;; kesederhanaan penyangkal.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang tak diskrit dua titik adalah contoh penyangkal minimal bagi sifat T₀, T₁, T₂, metrisabilitas, dan ketunggalan limit (Steen dan Seebach, 1995, Bagian II, Contoh 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan X = {0, 1} dengan τ_i = {∅, X}: perlihatkan premis terpenuhi tanpa pengecualian, lalu tunjukkan konklusi langsung runtuh pada pasangan titik 0 dan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dugaan: &#x27;Setiap ruang kompak pasti Hausdorff&#x27;. Ruang ({0, 1}, τ_i) berhingga sehingga kompak, tetapi gagal Hausdorff sebab satu-satunya terbuka yang memuat 0 adalah X yang juga memuat 1! Latihan: Gunakan ruang sama untuk menolak dugaan &#x27;Setiap ruang terhubung tak memiliki lebih dari satu titik limit untuk barisan konstan&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan contoh penyangkal dari Buku 07.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan tabel Bab 11 secara strategis.</p>
  <h4>Kesalahan umum</h4><p>Memakai contoh penyangkal rumit berdimensi tinggi padahal ruang dua titik sudah cukup.</p>
  </details>
  <details>
  <summary><h3>B. Dugaan yang runtuh oleh topologi kolom</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — B. Dugaan yang runtuh oleh topologi kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan (X, τ_p) untuk memisahkan tingkat T₀ dari T₁ serta keterhubungan dari Hausdorff.</p>
  <h4>Poin bahasan</h4><p>T₀ tak menjamin T₁; himpunan padat tak menjamin tak terhitungnya titik terisolasi; non-kompak terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang titik tertentu pada himpunan tak hingga bersifat T₀, terhubung, memiliki titik terisolasi p, tetapi gagal T₁ dan gagal kompak (Steen dan Seebach, 1995, Bagian II, Contoh 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih (X, τ_p) sesuai kebutuhan: X = {a, b} (Sierpiński) untuk menolak T₀ ⇒ T₁, atau X = ℕ untuk menolak &#x27;T₀ dan terhubung ⇒ kompak&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Dugaan: &#x27;Ruang dengan sebuah titik terisolasi selalu tidak terhubung&#x27;. Pada ({0, 1}, τ₀), titik 0 terisolasi ({0} terbuka), tetapi ruang tetap terhubung karena komplemennya {1} tidak terbuka! Latihan: Patahkan dugaan &#x27;Setiap ruang berhingga yang terhubung harus tak diskrit&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada particular point topology.</p>
  <h4>Keterkaitan</h4><p>Menjawab secara tegas mengapa τ_p penting dalam topologi umum.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik terisolasi {0} otomatis memecah ruang menjadi dua terbuka saling lepas.</p>
  </details>
  <details>
  <summary><h3>C. Dugaan yang runtuh oleh ruang diskrit dan urutan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — C. Dugaan yang runtuh oleh ruang diskrit dan urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menolak dugaan bahwa setiap ruang Hausdorff pasti terhubung atau bahwa setiap ruang kompak berurutan adalah selang.</p>
  <h4>Poin bahasan</h4><p>Diskrit tak hingga: T₂ tak kompak; ℤ_urutan: urutan diskrit; K₀: kompak tak terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang K₀ = {0} ∪ {1/n} dengan urutan biasa bersifat kompak dan Hausdorff namun tidak terhubung serta memuat titik limit 0 (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan dugaan dengan katalog tiga ruang: (ℕ, τ_d) untuk T₂ tak kompak, (ℤ, τ_urutan) untuk urutan diskrit, dan K₀ untuk kompak tak terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Dugaan: &#x27;Setiap ruang terurut yang terpisah menjadi banyak singleton pasti tidak memiliki titik limit&#x27;. Patahkan di K₀ = {0} ∪ {1/n} (setiap 1/n terisolasi, tapi 0 titik limit!). Latihan: Gunakan (ℕ, τ_d) untuk menolak dugaan &#x27;Setiap ruang metrik lengkap bersifat kompak&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan awal menuju contoh penyangkal ruang kompak lanjut.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 10 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang yang bersifat Hausdorff tidak mungkin berupa himpunan terpisah-pisah.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun kartu contoh penyangkal pribadi</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — D. Menyusun kartu contoh penyangkal pribadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum empat penyangkal favorit Buku 07 dalam satu format kartu 3 baris yang mudah diingat saat ujian atau riset.</p>
  <h4>Poin bahasan</h4><p>Nama ruang; sifat yang dipenuhi (Ya); sifat utama yang gagal (Tidak).</p>
  <h4>Definisi &amp; notasi</h4><p>Menguasai koleksi kecil 4–5 ruang penyangkal standar jauh lebih efektif daripada menghafal puluhan ruang khusus secara terpisah (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat kartu 3 baris untuk tiap ruang: baris 1 (Ruang &amp; definisi), baris 2 (Sifat kuat yang terpenuhi), baris 3 (Dugaan umum yang langsung runtuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kartu: [Sierpiński] X={a,b}, τ={∅,{a},X} | Ya: T₀, kompak, terhubung, punya titik terisolasi | Menolak: T₀⇒T₁, terisolasi⇒tak terhubung, limit tunggal. Latihan: Lengkapi kartu 3 baris serupa untuk (ℝ, τ₀) dan K₀ = {0} ∪ {1/n}.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan kerja untuk pembaca.</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung menuju kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghafal nama ruang tanpa mencatat sifat Ya/Tidak yang menjadi inti kegunaannya.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan kajian kasus himpunan hingga Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — E. Menyiapkan kajian kasus himpunan hingga Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ruang uji X = {1, 2, 3, 4} serta daftar pertanyaan audit yang akan dijawab tuntas pada bab penutup.</p>
  <h4>Poin bahasan</h4><p>Empat struktur pada X = {1, 2, 3, 4}: τ_d, τ_i, τ₁, dan τ_urutan; checklist 5 aspek perbandingan.</p>
  <h4>Definisi &amp; notasi</h4><p>Studi banding menyeluruh pada satu himpunan berhingga n = 4 memperlihatkan secara transparan bagaimana struktur τ saja mengubah seluruh sifat ruang (Munkres, 2000, Bab 2, §12–§14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan X = {1, 2, 3, 4} dengan urutan 1 lebih awal dari 2 lebih awal dari 3 lebih awal dari 4, lalu siapkan lima indikator uji: |τ|, basis minimal ℬ, Iso(X), pemisahan (T₀/T₁/T₂), dan keterhubungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji awal cepat: pada X = {1, 2, 3, 4}, ukuran |τ| berbeda tajam: |τ_i| = 2, |τ₁| = 9, dan |τ_d| = |τ_urutan| = 16. Latihan: Prediksikan apakah pada X = {1, 2, 3, 4} terdapat topologi kolom yang bersifat Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Transisi langsung ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan agenda kerja terukur.</p>
  <h4>Kesalahan umum</h4><p>Mengubah-ubah himpunan X saat membandingkan metrik atau topologi di kajian kasus akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus topologi urutan pada himpunan hingga</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh teknik Buku 07 dalam satu kajian kasus menyeluruh pada X = {1, 2, 3, 4} yang membandingkan τ_i, τ₁, τ_urutan, dan τ_d.</p>
  <details>
  <summary><h3>A. Membaca data empat topologi pada X = {1, 2, 3, 4}</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — A. Membaca data empat topologi pada X = {1, 2, 3, 4}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendaftarkan definisi eksplisit, jumlah himpunan terbuka, dan basis minimal bagi keempat struktur pada himpunan 4 titik.</p>
  <h4>Poin bahasan</h4><p>|τ_i| = 2, |τ₁| = 9, |τ_urutan| = 16, |τ_d| = 16; basis minimal masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan terurut berhingga X = {1, 2, 3, 4}, topologi urutan dan topologi diskrit menghasilkan keluarga terbuka yang tepat sama besar (|τ| = 2⁴ = 16) (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan basis minimal tiap keluarga secara eksplisit lalu verifikasi kardinalitas τ menggunakan rumus 2, 1 + 2³, dan 2⁴.</p>
  <h4>Contoh &amp; latihan</h4><p>Data terhitung: τ_i → ℬ = {X} (|τ| = 2); τ₁ → ℬ = {{1}, {1,2}, {1,3}, {1,4}} (|τ| = 9); τ_urutan → ℬ = {[1,2), (1,3), (2,4), (3,4]} = {{1}, {2}, {3}, {4}} (|τ| = 16). Latihan: Verifikasi anggota terbesar dan terkecil di luar ∅ dan X bagi τ₁.</p>
  <h4>Batas Cakupan</h4><p>Fokus penuh pada himpunan X = {1, 2, 3, 4}.</p>
  <h4>Keterkaitan</h4><p>Penerapan terpadu Bab 2, 3, 4, 7, dan 8.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira τ_urutan pada {1, 2, 3, 4} hanya memuat selang tanpa menghasilkan semua singleton.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan inklusi, Iso(X), dan keterbukaan titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — B. Membandingkan inklusi, Iso(X), dan keterbukaan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa rantai inklusi τ_i ⊂ τ₁ ⊂ τ_urutan = τ_d serta mencatat nasib setiap titik 1, 2, 3, 4.</p>
  <h4>Poin bahasan</h4><p>Inklusi tegas; Iso(τ_i)=∅, Iso(τ₁)={1}, Iso(τ_urutan)={1,2,3,4}; status clopen.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai inklusi τ_i ⊂ τ₁ ⊂ τ_urutan = τ_d memperlihatkan secara nyata bagaimana penambahan himpunan terbuka mengubah himpunan titik terisolasi dan status clopen (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan saksi di tiap loncatan inklusi ({1} ∈ τ₁ \ τ_i dan {2} ∈ τ_urutan \ τ₁), lalu daftarkan Iso(X) dan pasangan tertutupnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada τ₁: {1} terbuka tak tertutup, sedangkan {2}, {3}, {4} tertutup tak terbuka. Pada τ_urutan = τ_d: keempat singleton terbuka sekaligus tertutup! Latihan: Hitung jumlah himpunan yang bersifat clopen pada τ₁ (hanya ∅ dan X = 2).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada himpunan berhingga 4 elemen.</p>
  <h4>Keterkaitan</h4><p>Merangkum hasil perbandingan Bab 10 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan {1, 2} terbuka di τ₁ namun lupa bahwa komplemennya {3, 4} bukan anggota τ₁.</p>
  </details>
  <details>
  <summary><h3>C. Menilai pemisahan, keterhubungan, kekompakan, dan limit</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — C. Menilai pemisahan, keterhubungan, kekompakan, dan limit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan uji empat sifat global untuk keempat struktur sekaligus pada X = {1, 2, 3, 4}.</p>
  <h4>Poin bahasan</h4><p>Kompak semua (berhingga); terhubung hanya τ_i dan τ₁; T₂ hanya τ_urutan = τ_d; uji barisan konstan 1,1,1,...</p>
  <h4>Definisi &amp; notasi</h4><p>Karena X berhingga, keempat ruang otomatis kompak, sehingga pembeda utamanya terletak pada tingkat pemisahan, keterhubungan, dan ketunggalan limit barisan (Willard, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemisahan pada pasangan (1, 2) dan (2, 3); uji pemisahan terbuka X = U ∪ V untuk keterhubungan; uji himpunan titik limit bagi barisan konstan x_n = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil uji x_n = 1: di τ_i limit = {1, 2, 3, 4}; di τ₁ limit = {1, 2, 3, 4} (sebab tiap {1, k} memuat 1!); di τ_urutan = τ_d limit = {1} tunggal. Latihan: Tentukan himpunan limit bagi barisan konstan x_n = 2 pada keempat struktur.</p>
  <h4>Batas Cakupan</h4><p>Analisis tuntas satu himpunan berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh sifat Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira barisan x_n = 2 di τ₁ juga konvergen ke titik 1 (padahal {1} terbuka tak memuat 2!).</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan perbandingan akhir satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — D. Menyusun laporan perbandingan akhir satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh hasil perhitungan 18.A–18.C menjadi satu tabel ringkas siap baca untuk seluruh Buku 07.</p>
  <h4>Poin bahasan</h4><p>Tabel 4 baris × 6 kolom (Keluarga, |τ|, ℬ minimal, Iso(X), Pemisahan, Terhubung/Limit x_n=1).</p>
  <h4>Definisi &amp; notasi</h4><p>Sintesis tabular menyatukan definisi abstrak, angka hitung konkret, dan sifat global dalam satu pandangan utuh (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi keenam kolom menggunakan angka pasti dari subbab 18.A–18.C lalu verifikasi kembali tiap sel terhadap implikasi T₂ ⇒ T₁ ⇒ T₀ dan Hausdorff ⇒ limit tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris τ₁: |τ|=9 | ℬ={{1},{1,2},{1,3},{1,4}} | Iso={1} | T₀ saja | Terhubung=Ya; lim(1)=X. Baris τ_urutan=τ_d: |τ|=16 | ℬ={{1},{2},{3},{4}} | Iso=X | T₂ | Terhubung=Tidak; lim(1)={1}. Latihan: Tambahkan baris pembanding untuk τ₂ (titik khusus p=2) dan periksa perbedaannya dengan τ₁.</p>
  <h4>Batas Cakupan</h4><p>Laporan penutup satu halaman kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Mengulangi disiplin tabel Bab 11 dalam versi terukur.</p>
  <h4>Kesalahan umum</h4><p>Mencampur hasil X = {1, 2, 3, 4} dengan hasil himpunan tak hingga ℝ tanpa memberi catatan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat verifikasi akhir dan jembatan ke Buku 08</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — E. Mencatat verifikasi akhir dan jembatan ke Buku 08.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh tujuan Buku 07 tercapai dan menyiapkan transisi konseptual ke konstruksi subruang, produk, dan kuotient pada Buku 08.</p>
  <h4>Poin bahasan</h4><p>Checklist 3 butir akhir; daftar tiga keluarga tuntas; pratinjau subruang, produk, kuotient.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan topologi diskrit, tak diskrit, titik tertentu, dan urutan merupakan prasyarat langsung untuk membangun ruang subruang, produk, dan kuotient (Munkres, 2000, Bab 2, §15–§22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa penutup tiga butir: (1) definisi dan basis ketiga keluarga baku terverifikasi; (2) perbedaan istilah kolom/titik tertentu vs urutan jelas; (3) minimal tiga contoh penyangkal standar dikuasai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh jembatan akhir: saat memasuki Buku 08, ruang produk X × Y dengan X = ℝ_urutan dan Y = ℝ_urutan menghasilkan bidang ℝ², sementara ruang kuotient [0, 1] / {0, 1} membentuk lingkaran S¹. Latihan: Prediksikan apakah ruang produk dari dua ruang diskrit berhingga selalu menghasilkan ruang diskrit.</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 07 langsung ke Buku 08 (Subruang, Produk, dan Kuotient).</p>
  <h4>Kesalahan umum</h4><p>Langsung mempelajari topologi kuotient tanpa menguasai perilaku basis serta titik ujung ruang urutan.</p>
  </details>
</details>
