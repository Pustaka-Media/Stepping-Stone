<h1>Ruang Topologi: Definisi, Basis, dan Subbasis</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> definisi ruang topologi lewat aksioma terbuka, pembangunan basis dan subbasis, perbandingan kehalusan, serta keterbatasan bangun hasil-basis; teori himpunan pendukung menjadi milik cabang Logika Matematika Buku 19–25, contoh topologi khusus termasuk kolom dan urutan menjadi milik Buku 07, dan konstruksi subruang, produk, serta kuosien menjadi milik Buku 08.</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall / Pearson. ISBN 978-0-13-181629-9. https://eu.pearson.com/products/9781292036786</li>
<li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (2nd ed.). Oxford University Press. ISBN 978-0-19-956308-1. https://global.oup.com/academic/product/introduction-to-metric-and-topological-spaces-9780199563081</li>
<li>Willard, S. (2004). <em>General Topology</em> (reprint of 1970 ed.). Dover Publications. ISBN 978-0-486-43479-7. https://store.doverpublications.com/products/9780486434797</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan ruang topologi</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan pergeseran dari jarak (metrik) menuju keluarga himpunan terbuka abstrak τ yang hanya menuntut syarat inklusi, gabungan, dan irisan.</p>
  <details>
  <summary><h3>A. Motivasi menggeneralisasi ruang metrik ke ruang topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas motivasi menggeneralisasi ruang metrik ke ruang topologi secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kekontinuan, kekompakan, dan keterhubungan tidak sebenarnya membutuhkan nilai numerik jarak, melainkan cukup struktur himpunan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang metrik (X, d) sebagai sumber inspirasi; Keluarga himpunan terbuka τ ⊆ P(X); Pasangan terurut (X, τ).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu peta f : (X, d₁) → (Y, d₂) kontinu jika dan hanya jika untuk setiap himpunan terbuka V ⊆ Y, prapeta f⁻¹(V) terbuka di X (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sifat yang bergantung pada nilai numerik jarak (seperti barisan Cauchy). 2. Pisahkan sifat yang hanya bergantung pada koleksi terbuka (seperti kekontinuan). 3. Abstraksikan koleksi terbuka tersebut menjadi τ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f : R → R, f(x) = x² kontinu karena prapeta setiap selang terbuka (a, b) adalah gabungan selang terbuka di R, tanpa perlu menyebut rumus jarak pada output. Latihan: tuliskan prapeta f⁻¹((1, 4)) dan f⁻¹((−2, 1)) untuk f(x) = x².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi metrik atau bola terbuka secara rinci (milik Buku 01–05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari ruang metrik (Buku 05) menuju aksioma topologi pada Bab 2 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang topologi pasti berasal dari suatu fungsi jarak d.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga himpunan terbuka yang diakui</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas keluarga himpunan terbuka yang diakui secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memaknai τ sebagai subkoleksi himpunan kuasa P(X) yang anggotanya ditetapkan secara aksiomatis sebagai himpunan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan kuasa P(X) = {A : A ⊆ X}; Keluarga τ ⊆ P(X); Anggota U ∈ τ disebut himpunan terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penetapan status 'terbuka' bersifat relatif terhadap pasangan (X, τ): himpunan A ⊆ X terbuka pada (X, τ₁) belum tentu terbuka pada (X, τ₂) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan himpunan dasar X. 2. Daftarkan seluruh himpunan bagian P(X). 3. Pilih subkoleksi τ ⊆ P(X) yang memenuhi aksioma keterbukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a, b}, P(X) = {∅, {a}, {b}, {a, b}}. Himpunan {a} terbuka pada τ₁ = {∅, {a}, {a, b}}, tetapi tidak terbuka pada τ₂ = {∅, {a, b}}. Latihan: sebutkan semua 4 anggota P(X) dan tandai mana yang merupakan himpunan terbuka di τ₁.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas himpunan tertutup sebagai komplemen (dibahas sekilas sebagai akibat langsung).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan notasi τ ⊆ P(X) untuk uji aksioma Bab 2–3 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan himpunan A bersifat 'terbuka secara mutlak' tanpa menyebut topologi τ yang digunakan.</p>
  </details>
  <details>
  <summary><h3>C. Peran ruang topologi dalam analisis modern</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peran ruang topologi dalam analisis modern secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bagaimana konsep lingkungan (neighborhood), limit, dan kekontinuan dirumuskan ulang hanya memakai τ.</p>
  <h4>Poin bahasan</h4>
  <p>Lingkungan terbuka dari x: U ∈ τ dengan x ∈ U; Kekontinuan topologis: f⁻¹(V) ∈ τ_X untuk setiap V ∈ τ_Y; Konvergensi topologis ke x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) konvergen ke x dalam (X, τ) bila untuk setiap U ∈ τ yang memuat x, terdapat N sehingga x_n ∈ U untuk semua n ≥ N (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti bola terbuka B(x, ε) dengan himpunan terbuka sembarang U ∈ τ yang memuat x. 2. Formulasi ulang definisi titik limit dan kekontinuan. 3. Periksa perbedaan perilaku pada ruang non-Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada topologi indiskrit τ = {∅, X} dengan X = {a, b}, barisan konstan x_n = a konvergen ke a DAN sekaligus konvergen ke b, karena satu-satunya lingkungan terbuka b adalah X yang memuat a. Latihan: periksa ke mana barisan x_n = a konvergen pada ruang Sierpiński τ = {∅, {a}, {a, b}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep net dan filter pada ruang umum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi motivasi mengapa aksioma keterbukaan harus presisi (Bab 2) dan mengapa ruang kecil penting (Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap limit barisan dalam ruang topologi umum selalu tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Dari intuisi geometris ke abstraksi himpunan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas dari intuisi geometris ke abstraksi himpunan secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjembatani intuisi 'daerah tanpa batas' di R² dengan sifat himpunan abstrak yang dapat diterapkan pada graf, spektrum gelanggang, atau himpunan hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Analogi selang terbuka (a, b) di R; Abstraksi tanpa konsep sudut atau panjang; Keluarga terbuka pada himpunan hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua ruang topologi dianggap setara (homeomorfik) bila terdapat bijeksi f : X → Y sehingga U ∈ τ_X ⇔ f(U) ∈ τ_Y (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari sifat selang terbuka di R (gabungan sembarang tetap terbuka, irisan hingga tetap terbuka). 2. Buang semua syarat koordinat dan jarak. 3. Simpan hanya struktur aljabar dari gabungan dan irisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Irisan tak hingga ⋂_{n=1}^∞ (−1/n, 1/n) = {0} di R bukanlah selang terbuka; inilah alasan aksioma irisan hanya disyaratkan untuk koleksi HINGGA. Latihan: cari contoh irisan tak hingga himpunan terbuka di R yang hasilnya [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan homeomorfisme secara mendalam ditunda ke buku konstruksi dan pemetaan berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa aksioma T2 pada Bab 2 dibatasi pada irisan hingga (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan tak hingga himpunan terbuka bisa gagal terbuka seperti halnya irisan tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan buku dan keterbatasan cakupan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peta jalan buku dan keterbatasan cakupan secara presisi dan operasional sesuai ruang lingkup Bab 1: Gagasan ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan struktur 18 bab buku dari definisi ruang topologi, perbandingan kehalusan, basis, subbasis, hingga studi kasus pada tiga titik.</p>
  <h4>Poin bahasan</h4>
  <p>Bab 1–4: aksioma, contoh kecil, kehalusan; Bab 5–9: basis dan subbasis; Bab 10–18: hubungan metrik, tabel, latihan, studi kasus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap konstruksi topologi pada buku ini bermuara pada tiga pertanyaan: (1) apakah τ suatu topologi? (2) apa basis terkecilnya? (3) bagaimana ia dibandingkan dengan topologi lain pada X? (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pelajari aksioma (Bab 1–2). 2. Latih enumerasi pada himpunan kecil (Bab 3–4). 3. Kuasai pembangun basis dan subbasis (Bab 5–9). 4. Uji pemahaman lewat kesalahan umum dan studi kasus (Bab 12–18).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah keluarga B = {(a, b) : a &lt; b} di R tidak membentuk topologi (karena (0, 2) ∪ (3, 5) bukan satu selang), tetapi ia membentuk basis yang membangun topologi baku R. Latihan: bedakan peran keluarga terbuka τ, basis B, dan subbasis S.</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi khusus (diskrit, kolom/particular-point, kofinit, urutan) dibahas penuh di Buku 07; subruang/produk/kuosien di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan seluruh bab di Buku 06 dengan Buku 05 (ruang metrik) dan Buku 07 (topologi baku).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan istilah 'basis topologi' dengan 'basis ruang vektor'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Aksioma topologi</h2></summary>
<p><strong>Catatan:</strong> Menetapkan secara formal tiga aksioma ruang topologi (T1: ∅ dan X, T2: gabungan sembarang, T3: irisan hingga), variasi penulisan setara, serta akibat awalnya pada himpunan tertutup.</p>
  <details>
  <summary><h3>A. Aksioma pertama: himpunan kosong dan himpunan semesta</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas aksioma pertama: himpunan kosong dan himpunan semesta secara presisi dan operasional sesuai ruang lingkup Bab 2: Aksioma topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa syarat wajib ∅ ∈ τ dan X ∈ τ serta makna logisnya bagi setiap ruang topologi.</p>
  <h4>Poin bahasan</h4>
  <p>∅ ∈ τ (himpunan kosong terbuka); X ∈ τ (seluruh ruang terbuka); Konsekuensi saat X = ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksioma (O1): ∅ ∈ τ dan X ∈ τ (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lihat daftar anggota τ. 2. Pastikan ∅ tercantum. 3. Pastikan X sendiri tercantum. 4. Bila salah satu tidak ada, hentikan uji: τ bukan topologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2}, keluarga K = {∅, {1}} gagal menjadi topologi karena X = {1, 2} ∉ K. Pada X = ∅, satu-satunya topologi adalah τ = {∅}. Latihan: periksa apakah K = {{1}, {2}, {1, 2}} memenuhi (O1).</p>
  <h4>Batas Cakupan</h4>
  <p>Aksioma (O1) kadang dapat diturunkan dari gabungan kosong (⋃∅ = ∅) dan irisan kosong (⋂∅ = X), namun tetap ditulis eksplisit untuk kejelasan pedagogis.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat pertama dalam setiap protokol uji Bab 3 dan Bab 13 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan kosong 'tidak punya elemen jadi tidak perlu dimasukkan ke τ'.</p>
  </details>
  <details>
  <summary><h3>B. Aksioma kedua: tertutup terhadap gabungan sembarang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas aksioma kedua: tertutup terhadap gabungan sembarang secara presisi dan operasional sesuai ruang lingkup Bab 2: Aksioma topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa syarat bahwa gabungan koleksi indeks sembarang (hingga, terhitung, atau tak terhitung) dari anggota τ tetap berada di τ.</p>
  <h4>Poin bahasan</h4>
  <p>Keluarga terindeks {U_α}_{α ∈ I} ⊆ τ; ⋃_{α ∈ I} U_α ∈ τ; Perbedaan gabungan hingga vs tak terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksioma (O2): untuk setiap subkoleksi {U_α}_{α ∈ I} ⊆ τ, berlaku ⋃_{α ∈ I} U_α ∈ τ (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk X hingga, cukup periksa U ∪ V ∈ τ bagi setiap pasang U, V ∈ τ. 2. Untuk X tak hingga, periksa pula gabungan terhitung dan tak terhitung. 3. Catat segera jika ada gabungan yang keluar dari τ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, K = {∅, {1}, {2}, {1, 2, 3}} gagal (O2) karena {1} ∪ {2} = {1, 2} ∉ K. Pada R, koleksi semua himpunan berbatas gagal (O2) karena ⋃_{n=1}^∞ (−n, n) = R tidak berbatas. Latihan: cari satu pasangan gagal (O2) pada K = {∅, {1}, {2, 3}, {1, 2}, {1, 2, 3}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan X hingga ketika merumuskan aksioma umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembeda utama antara basis (yang tidak wajib tertutup gabungan) dan topologi pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji gabungan dua himpunan pada ruang tak hingga padahal dibutuhkan gabungan koleksi sembarang.</p>
  </details>
  <details>
  <summary><h3>C. Aksioma ketiga: tertutup terhadap irisan hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas aksioma ketiga: tertutup terhadap irisan hingga secara presisi dan operasional sesuai ruang lingkup Bab 2: Aksioma topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa syarat bahwa irisan berhingga anggota τ selalu berada di τ, beserta bukti induksi dari kasus biner.</p>
  <h4>Poin bahasan</h4>
  <p>U₁, U₂ ∈ τ ⇒ U₁ ∩ U₂ ∈ τ; Induksi ke ⋂_{i=1}^n U_i ∈ τ; Mengapa irisan tak hingga tidak disyaratkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksioma (O3): jika U₁, ..., U_n ∈ τ (n ≥ 1), maka ⋂_{i=1}^n U_i ∈ τ (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sebarang U, V ∈ τ yang tidak saling memuat (bila U ⊆ V, maka U ∩ V = U ∈ τ otomatis). 2. Hitung U ∩ V. 3. Pastikan hasilnya tercantum di τ. 4. Pada himpunan tak hingga, periksa juga apakah irisan hingga tetap di dalam kelas yang didefinisikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, K = {∅, {1, 2}, {2, 3}, {1, 2, 3}} gagal (O3) karena {1, 2} ∩ {2, 3} = {2} ∉ K. Di R, ⋂_{n=1}^∞ (0, 1 + 1/n) = (0, 1] bukan himpunan terbuka. Latihan: tentukan himpunan minimal yang harus ditambahkan agar K menjadi topologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti tidak-terbukanya ⋂_{n=1}^∞ (−1/n, 1/n) = {0} digunakan hanya sebagai motivasi pembatasan (O3).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan syarat kedua basis pada Bab 6 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan dua himpunan selalu menghasilkan himpunan kosong atau himpunan yang lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Formulasi setara lewat himpunan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas formulasi setara lewat himpunan tertutup secara presisi dan operasional sesuai ruang lingkup Bab 2: Aksioma topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan dualitas hukum De Morgan antara aksioma himpunan terbuka dan aksioma himpunan tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>F tertutup ⇔ X \ F ∈ τ; Dualitas gabungan sembarang ↔ irisan sembarang; Dualitas irisan hingga ↔ gabungan hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F_α tertutup ⇔ X \ F_α terbuka; oleh hukum De Morgan, X \ (⋂ F_α) = ⋃ (X \ F_α) ∈ τ dan X \ (⋃_{i=1}^n F_i) = ⋂_{i=1}^n (X \ F_i) ∈ τ (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan τᶜ = {X \ U : U ∈ τ}. 2. Periksa ∅, X ∈ τᶜ. 3. Pastikan τᶜ tertutup terhadap irisan sembarang dan gabungan hingga. 4. Gunakan dualitas saat membuktikan pernyataan komplemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R, koleksi semua himpunan hingga plus R sendiri membentuk keluarga tertutup (topologi kofinit): irisan sembarang himpunan hingga tetap hingga, dan gabungan hingga himpunan hingga tetap hingga. Latihan: ubah τ = {∅, {1}, {1, 2}} menjadi daftar semua himpunan tertutupnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi penutup (closure) dan interior secara lengkap dibahas pada bab topologi lanjutan di luar Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah verifikasi topologi kofinit (Buku 07) dan pemeriksaan contoh penyangkal Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar syarat irisan hingga dan gabungan sembarang ketika berpindah ke himpunan tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Himpunan klopen (terbuka sekaligus tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas himpunan klopen (terbuka sekaligus tertutup) secara presisi dan operasional sesuai ruang lingkup Bab 2: Aksioma topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keberadaan himpunan yang anggota τ sekaligus komplemennya juga anggota τ, mulai dari ∅ dan X hingga contoh non-trivial.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi himpunan klopen: A ∈ τ dan X \ A ∈ τ; Klopen trivial: ∅ dan X; Klopen non-trivial pada ruang terputus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu ruang topologi (X, τ) memiliki himpunan klopen non-trivial tepat ketika X dapat dipartisi menjadi dua himpunan terbuka tak kosong saling lepas X = U ∪ V (Sutherland, 2009, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan τ dan τᶜ. 2. Hitung irisan τ ∩ τᶜ. 3. Tandai anggota selain ∅ dan X sebagai klopen non-trivial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3} dengan τ = {∅, {1}, {2, 3}, {1, 2, 3}}, himpunan {1} dan {2, 3} keduanya klopen non-trivial. Sebaliknya pada R baku, hanya ∅ dan R yang klopen. Latihan: cari semua himpunan klopen pada τ = {∅, {1}, {1, 2}, {1, 2, 3}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema keterhubungan penuh bukan fokus utama Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagnostik cepat pada klasifikasi ruang kecil Bab 3 dan studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Berpikir 'terbuka' dan 'tertutup' adalah sifat yang saling meniadakan seperti bilangan ganjil dan genap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Contoh topologi pada himpunan kecil</h2></summary>
<p><strong>Catatan:</strong> Membangun intuisi konkret dengan mencacah dan mengklasifikasikan seluruh topologi pada himpunan 1, 2, dan 3 titik beserta bentuk graf/relasinya.</p>
  <details>
  <summary><h3>A. Topologi pada himpunan satu titik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi pada himpunan satu titik secara presisi dan operasional sesuai ruang lingkup Bab 3: Contoh topologi pada himpunan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi secara lengkap himpunan X = {a} yang hanya memiliki tepat satu topologi.</p>
  <h4>Poin bahasan</h4>
  <p>X = {a}, P(X) = {∅, {a}}; Satu-satunya topologi: τ = {∅, {a}}; Sifat diskrit = indiskrit pada |X| = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk |X| = 1, jumlah topologi T(1) = 1 (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis P(X). 2. Terapkan aksioma (O1). 3. Karena hanya ada 2 anggota P(X), keduanya wajib masuk τ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a}, τ = {∅, {a}} sekaligus diskrit dan indiskrit. Latihan: jelaskan mengapa himpunan kosong X = ∅ juga memiliki tepat 1 topologi, yakni τ = {∅}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai kasus dasar induksi pencacahan.</p>
  <h4>Keterkaitan</h4>
  <p>Titik awal barisan jumlah topologi T(n): T(0)=1, T(1)=1, T(2)=4, T(3)=29 (OEIS A000798).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira T(1) = 2 karena |P({a})| = 2.</p>
  </details>
  <details>
  <summary><h3>B. Keempat topologi pada himpunan dua titik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas keempat topologi pada himpunan dua titik secara presisi dan operasional sesuai ruang lingkup Bab 3: Contoh topologi pada himpunan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendaftar dan membedakan seluruh 4 topologi pada X = {a, b}, termasuk ruang Sierpiński.</p>
  <h4>Poin bahasan</h4>
  <p>Indiskrit: {∅, X}; Diskrit: {∅, {a}, {b}, X}; Dua ruang Sierpiński: {∅, {a}, X} dan {∅, {b}, X}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk |X| = 2, P(X) memiliki 4 anggota; 2 anggota wajib (∅, X) dan 2 anggota opsional ({a}, {b}) menghasilkan 2² = 4 kandidat, dan keempatnya adalah topologi sah: T(2) = 4 (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari {∅, X}. 2. Pilih subhimpunan dari {{a}, {b}}. 3. Uji (O2) dan (O3) pada keempat hasil. 4. Identifikasi pasangan yang homeomorfik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua ruang Sierpiński {∅, {a}, {a, b}} dan {∅, {b}, {a, b}} adalah dua topologi BERBEDA (sebagai himpunan berlabel), tetapi keduanya homeomorfik melalui penukaran a ↔ b. Jadi ada 4 topologi berlabel dan 3 kelas homeomorfisme. Latihan: gambarkan diagram inklusi (Hasse) untuk keempat topologi pada {a, b}.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan jumlah topologi berlabel vs tidak berlabel dicatat agar tidak membingungkan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan terus sebagai contoh penyangkal cepat pada Bab 4 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jumlah topologi pada n titik selalu 2^{2^n − 2} (gagal mulai n = 3!).</p>
  </details>
  <details>
  <summary><h3>C. Membangun contoh pada himpunan tiga titik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas membangun contoh pada himpunan tiga titik secara presisi dan operasional sesuai ruang lingkup Bab 3: Contoh topologi pada himpunan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis mengapa tidak semua subkoleksi P({a, b, c}) lolos menjadi topologi dan menunjukkan keluarga khas seperti rantai dan bintang.</p>
  <h4>Poin bahasan</h4>
  <p>|P({a, b, c})| = 8, kandidat mengandung ∅ dan X berjumlah 2⁶ = 64; Jumlah topologi sah: T(3) = 29; Keluarga gagal karena (O2) atau (O3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari 64 subkoleksi P({a, b, c}) yang memuat ∅ dan X, tepat 29 merupakan topologi sah dan 35 gagal memenuhi (O2) atau (O3) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan kandidat berdasarkan banyaknya anggota |τ|. 2. Contoh |τ|=3: 6 topologi (selalu sah!). 3. Contoh |τ|=4: periksa irisan dan gabungan dua himpunan tengah. 4. Buang 35 kandidat gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk |τ| = 3 pada X = {a, b, c}, menambahkan satu himpunan bagian sejati tak kosong mana pun (6 pilihan: {a}, {b}, {c}, {a, b}, {a, c}, {b, c}) selalu menghasilkan topologi sah! Sebaliknya untuk |τ| = 4, pasangan {{a}, {b}} gagal (O2) karena {a} ∪ {b} = {a, b} hilang. Latihan: beri 2 contoh kandidat |τ| = 4 yang sah dan 2 yang gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel lengkap ke-29 topologi dirangkum menjadi studi kasus di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kombinatorika himpunan hingga dengan aksioma Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 2⁶ = 64 kandidat semuanya adalah topologi sah.</p>
  </details>
  <details>
  <summary><h3>D. Keluarga yang tampak seperti topologi tetapi gagal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas keluarga yang tampak seperti topologi tetapi gagal secara presisi dan operasional sesuai ruang lingkup Bab 3: Contoh topologi pada himpunan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa koleksi himpunan yang tampak 'rapi' pada himpunan kecil maupun R namun melanggar satu aksioma tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <p>Keluarga semua himpunan ber-kardinalitas genap; Keluarga himpunan bagian dengan ukuran ≥ k; Keluarga selang terbuka tunggal di R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga semua himpunan ber-kardinalitas genap pada X = {1, 2, 3, 4} gagal (O2) dan (O3) karena {1, 2} ∪ {2, 3} = {1, 2, 3} dan {1, 2} ∩ {2, 3} = {2} keduanya ber-kardinalitas ganjil (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa (O1): apakah ∅ dan X memenuhi syarat ukuran? 2. Ambil dua himpunan tumpang tindih. 3. Uji ukuran gabungan dan irisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3, 4}, keluarga {∅} ∪ {A ⊆ X : |A| ≥ 3} gagal (O3) karena {1, 2, 3} ∩ {1, 2, 4} = {1, 2} berukuran 2. Latihan: tentukan syarat nilai k agar {∅} ∪ {A ⊆ X : |A| ≥ k} menjadi topologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola kegagalan struktural, bukan menghafal satu daftar.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kepekaan untuk soal kesalahan umum Bab 12 dan latihan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji pasangan himpunan yang saling lepas sehingga kegagalan irisan terlewat.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung ukuran topologi dan topologi berantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas menghitung ukuran topologi dan topologi berantai secara presisi dan operasional sesuai ruang lingkup Bab 3: Contoh topologi pada himpunan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali topologi rantai (nested/Alexandroff) di mana setiap dua himpunan terbuka selalu dapat dibandingkan melalui inklusi.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi rantai: U ⊆ V atau V ⊆ U untuk semua U, V ∈ τ; Contoh: ∅ ⊂ {1} ⊂ {1, 2} ⊂ {1, 2, 3}; Semua topologi rantai pasti memenuhi (O2) dan (O3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rantai inklusi himpunan bagian yang memuat ∅ dan X otomatis membentuk topologi karena U ∪ V = max(U, V) dan U ∩ V = min(U, V) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan himpunan bagian menurut inklusi ⊆. 2. Pastikan ∅ di awal dan X di akhir. 3. Verifikasi tak ada loncatan yang memerlukan irisan/gabungan baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, terdapat 6 rantai maksimal sepanjang 4 (sesuai 3! permutasi elemen), misalnya {∅, {2}, {2, 3}, {1, 2, 3}}. Latihan: berapa banyak himpunan terbuka dalam rantai maksimal pada himpunan n elemen?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum topologi urutan pada himpunan tak hingga ditunda ke Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan kelas contoh termudah yang selalu benar untuk uji aksioma dan perbandingan kehalusan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rantai harus menambah tepat satu elemen di setiap langkah agar sah (padahal loncatan ukuran tetap sah!).</p>
  </details>
  <details>
  <summary><h3>F. Topologi hasil gabungan dan irisan pada tiga titik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi hasil gabungan dan irisan pada tiga titik secara presisi dan operasional sesuai ruang lingkup Bab 3: Contoh topologi pada himpunan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji secara langsung kapan dua topologi pada X = {a, b, c} memiliki irisan atau gabungan yang masih berbentuk topologi.</p>
  <h4>Poin bahasan</h4>
  <p>Irisan dua topologi pada {a, b, c}; Gabungan gagal bila tak sebanding; Contoh pasangan sebanding dan tak sebanding.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada X = {a, b, c}, irisan τ₁ ∩ τ₂ dari dua topologi sebarang selalu sah sebagai topologi, sedangkan τ₁ ∪ τ₂ sah tepat bila τ₁ ⊆ τ₂ atau τ₂ ⊆ τ₁ (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih τ₁, τ₂ dari koleksi 29 topologi pada {a, b, c}. 2. Hitung τ₁ ∩ τ₂ dan verifikasi ketiga aksioma. 3. Hitung τ₁ ∪ τ₂ dan cari saksi gagal jika keduanya tak sebanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil τ₁ = {∅, {a}, {a, b, c}} dan τ₂ = {∅, {a, b}, {a, b, c}}; keduanya sebanding (τ₁ ⊂ τ₂) sehingga τ₁ ∪ τ₂ = τ₂ sah. Sebaliknya τ₁ = {∅, {a}, X} dan τ₃ = {∅, {b}, X} menghasilkan gabungan tanpa {a, b}. Latihan: hitung irisan τ₁ ∩ τ₃ dan τ₂ ∩ τ₃.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep kisi lengkap Top(X) dirangkum di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh kecil Bab 3 langsung ke perbandingan kehalusan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan dua topologi pada {a, b, c} hanya gagal bila salah satunya berisi dua titik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Membandingkan topologi</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan relasi kehalusan (lebih halus / lebih kasar), kekasaran relatif terhadap kisi topologi, serta situasi dua topologi yang tidak sebanding.</p>
  <details>
  <summary><h3>A. Definisi lebih halus dan lebih kasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi lebih halus dan lebih kasar secara presisi dan operasional sesuai ruang lingkup Bab 4: Membandingkan topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan perbandingan inklusi τ₁ ⊆ τ₂ antara dua topologi pada himpunan X yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>τ₁ ⊆ τ₂: τ₂ lebih halus (finer/stronger) daripada τ₁; τ₁ lebih kasar (coarser/weaker) daripada τ₂; Istilah ketat: τ₁ ⊂ τ₂.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan X yang sama, τ₂ lebih halus daripada τ₁ ⇔ τ₁ ⊆ τ₂ ⇔ peta identitas id : (X, τ₂) → (X, τ₁) kontinu (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan himpunan dasar X identik. 2. Periksa apakah setiap U ∈ τ₁ juga ada di τ₂. 3. Bila ya, simpulkan τ₂ lebih halus dari τ₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a, b}, τ_ind = {∅, X} adalah yang paling kasar, τ_Sierp = {∅, {a}, X} ada di tengah, dan τ_disc = P(X) adalah yang paling halus: τ_ind ⊂ τ_Sierp ⊂ τ_disc. Latihan: periksa apakah topologi metrik diskrit di R lebih halus dari topologi baku R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan dua topologi pada himpunan dasar berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membandingkan basis berbeda (Bab 6) dan sifat kekontinuan di seluruh topologi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah kekontinuan peta identitas (mengira id : τ_kasar → τ_halus yang kontinu).</p>
  </details>
  <details>
  <summary><h3>B. Topologi tak sebanding (incomparable)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi tak sebanding (incomparable) secara presisi dan operasional sesuai ruang lingkup Bab 4: Membandingkan topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa urutan inklusi ⊆ pada himpunan semua topologi di X bersifat parsial, bukan total.</p>
  <h4>Poin bahasan</h4>
  <p>τ₁ ⊈ τ₂ dan τ₂ ⊈ τ₁; Contoh paling sederhana pada |X| = 2; Representasi diagram Hasse.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua topologi τ₁, τ₂ disebut tidak sebanding bila terdapat U ∈ τ₁ \ τ₂ dan V ∈ τ₂ \ τ₁ (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari satu himpunan U yang ada di τ₁ tetapi tidak di τ₂. 2. Cari satu himpunan V yang ada di τ₂ tetapi tidak di τ₁. 3. Jika keduanya ditemukan, simpulkan tak sebanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua ruang Sierpiński τ₁ = {∅, {a}, {a, b}} dan τ₂ = {∅, {b}, {a, b}} pada X = {a, b} tidak sebanding: {a} ∈ τ₁ \ τ₂ dan {b} ∈ τ₂ \ τ₁. Latihan: cari dua topologi tak sebanding pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori urutan parsial secara umum merupakan materi cabang Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun intuisi struktur kisi (lattice) seluruh topologi pada X.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan salah satu dari dua topologi selalu lebih halus hanya karena salah satunya memiliki lebih banyak anggota.</p>
  </details>
  <details>
  <summary><h3>C. Irisan topologi dan topologi paling halus di bawah dua topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas irisan topologi dan topologi paling halus di bawah dua topologi secara presisi dan operasional sesuai ruang lingkup Bab 4: Membandingkan topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa irisan sebarang koleksi topologi pada X selalu merupakan topologi (batas bawah terbesar).</p>
  <h4>Poin bahasan</h4>
  <p>⋂_{α ∈ I} τ_α selalu topologi; Tidak berlaku untuk gabungan τ₁ ∪ τ₂!; Konsep topologi hasil bangun (generate).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika {τ_α}_{α ∈ I} adalah koleksi tak kosong topologi pada X, maka τ = ⋂_{α ∈ I} τ_α adalah topologi terbesar yang lebih kasar dari setiap τ_α (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ∅ dan X ada di setiap τ_α ⇒ ada di ⋂ τ_α. 2. Jika U_j ∈ ⋂ τ_α, maka U_j ∈ τ_α ∀α ⇒ ⋃ U_j ∈ τ_α ∀α. 3. Lakukan hal serupa untuk irisan hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Irisan dua ruang Sierpiński pada {a, b} adalah {∅, {a, b}} (indiskrit), yang merupakan topologi sah. Sebaliknya, GABUNGAN keduanya adalah {∅, {a}, {b}, {a, b}} (kebetulan sah di |X|=2), namun pada {a, b, c}, gabungan {∅, {a}, X} ∪ {∅, {b}, X} = {∅, {a}, {b}, X} GAGAL (O2) karena {a, b} hilang! Latihan: cari topologi terkecil yang memuat τ₁ = {∅, {a}, X} dan τ₂ = {∅, {b}, X} pada {a, b, c}.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema kisi lengkap hanya diperkenalkan secara operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi konstruksi topologi hasil bangun subbasis di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan dua topologi τ₁ ∪ τ₂ selalu menjadi topologi.</p>
  </details>
  <details>
  <summary><h3>D. Topologi terkecil yang memuat dua topologi (supremum)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi terkecil yang memuat dua topologi (supremum) secara presisi dan operasional sesuai ruang lingkup Bab 4: Membandingkan topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun topologi terbesar bersama dengan mengambil gabungan τ₁ ∪ τ₂ sebagai subbasis, lalu menutup terhadap irisan hingga dan gabungan sembarang.</p>
  <h4>Poin bahasan</h4>
  <p>τ₁ ∨ τ₂ = topologi terkecil yang memuat τ₁ dan τ₂; Isi basisnya: {U ∩ V : U ∈ τ₁, V ∈ τ₂}; Dual dari τ₁ ∧ τ₂ = τ₁ ∩ τ₂.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan B = {U ∩ V : U ∈ τ₁, V ∈ τ₂} adalah basis bagi topologi supremum τ₁ ∨ τ₂ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk semua irisan pasangan U ∩ V dengan U ∈ τ₁ dan V ∈ τ₂. 2. Ambil semua gabungan dari himpunan hasil irisan tersebut. 3. Pastikan hasilnya memuat τ₁ dan τ₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a, b, c}, untuk τ₁ = {∅, {a}, X} dan τ₂ = {∅, {b}, X}, hasil irisan adalah {∅, {a}, {b}, X}, lalu gabungannya menambah {a, b}, sehingga τ₁ ∨ τ₂ = {∅, {a}, {b}, {a, b}, X}. Latihan: hitung τ₁ ∨ τ₂ untuk τ₁ = {∅, {a, b}, X} dan τ₂ = {∅, {b, c}, X}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggeneralisasi ke produk tak hingga pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami ke konsep basis (Bab 5) dan subbasis (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil gabungan setelah melakukan irisan pasangan U ∩ V.</p>
  </details>
  <details>
  <summary><h3>E. Efek kehalusan terhadap kekontinuan dan keterbukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas efek kehalusan terhadap kekontinuan dan keterbukaan secara presisi dan operasional sesuai ruang lingkup Bab 4: Membandingkan topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana memperhalus atau memperkasar topologi domain/kodomain memengaruhi kekontinuan fungsi f : (X, τ_X) → (Y, τ_Y).</p>
  <h4>Poin bahasan</h4>
  <p>Memperhalus domain τ_X: lebih mudah kontinu; Memperkasar kodomain τ_Y: lebih mudah kontinu; Kasus ekstrem: domain diskrit atau kodomain indiskrit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi f : (X, τ_disc) → (Y, τ_Y) dan setiap fungsi f : (X, τ_X) → (Y, τ_ind) selalu kontinu (Munkres, 2000, Bab 2, §18).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat f⁻¹(V) ∈ τ_X ∀V ∈ τ_Y. 2. Jika τ_X diperbesar (diperhalus), lebih banyak prapeta otomatis masuk τ_X. 3. Jika τ_Y diperkecil (diperkasar), lebih sedikit V yang perlu diuji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi tangga Heaviside H(x) = 0 (x &lt; 0), 1 (x ≥ 0) tidak kontinu dari R baku ke R baku, tetapi menjadi kontinu bila domain R diberi topologi diskrit atau kodomain R diberi topologi indiskrit. Latihan: apakah H tetap kontinu bila domainnya diberi topologi batas bawah (Sorgenfrey)?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menyeluruh ruang fungsi kontinu bukan cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan manfaat praktis relasi kehalusan sebelum memasuki Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperhalus kodomain membuat fungsi lebih mudah kontinu (padahal justru lebih sulit!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Basis topologi</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan basis B sebagai keluarga kecil himpunan terbuka yang cukup untuk menghasilkan seluruh τ melalui operasi gabungan sembarang.</p>
  <details>
  <summary><h3>A. Mengapa kita membutuhkan basis topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mengapa kita membutuhkan basis topologi secara presisi dan operasional sesuai ruang lingkup Bab 5: Basis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana menulis seluruh anggota τ pada ruang tak hingga seperti R hampir mustahil, sehingga kita bekerja lewat keluarga pembangun B.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan mendaftar τ pada R; B sebagai 'batu bata' pembangun τ; Contoh selang terbuka (a, b) di R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu subkoleksi B ⊆ τ adalah basis untuk τ bila setiap U ∈ τ dapat ditulis sebagai gabungan anggota-anggota B (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi himpunan terbuka paling sederhana (misal selang (a, b) atau bola terbuka). 2. Nyatakan setiap U ∈ τ sebagai gabungan mereka. 3. Gunakan B untuk menyederhanakan bukti kekontinuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R, setiap himpunan terbuka tak kosong adalah gabungan selang terbuka (a, b) dengan ujung rasional a, b ∈ Q. Jadi basis Q terhitung cukup membangun seluruh τ_R yang tak terhitung! Latihan: nyatakan R \ {0} sebagai gabungan dua selang terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas pembangun subbasis (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi bagi seluruh bab konstruksi (Bab 6–10) dan buku ruang produk (Buku 08).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira basis B harus tertutup terhadap operasi gabungan.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal basis untuk suatu ruang topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi formal basis untuk suatu ruang topologi secara presisi dan operasional sesuai ruang lingkup Bab 5: Basis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan dua syarat aksiomatis B terhadap X tanpa harus mengetahui τ terlebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <p>(B1) Menutup X: ∀x ∈ X, ∃B ∈ B sehingga x ∈ B; (B2) Irisan lokal: ∀B₁, B₂ ∈ B, ∀x ∈ B₁ ∩ B₂, ∃B₃ ∈ B sehingga x ∈ B₃ ⊆ B₁ ∩ B₂; Kesetaraan dengan definisi lewat τ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koleksi B ⊆ P(X) merupakan basis suatu topologi pada X tepat bila memenuhi (B1) dan (B2) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ⋃ B = X untuk (B1). 2. Untuk setiap pasang B₁, B₂ ∈ B dan setiap x ∈ B₁ ∩ B₂, cari B₃ ∈ B dengan x ∈ B₃ ⊆ B₁ ∩ B₂. 3. Jika B₁ ∩ B₂ = ∅, syarat (B2) terpenuhi secara vakum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koleksi bola terbuka Euclidean di R² adalah basis karena irisan dua cakram terbuka yang memuat titik x berbentuk lensa, di mana kita selalu bisa menggambar cakram kecil B₃ berpusat di x yang muat di dalamnya. Latihan: periksa mengapa koleksi semua garis lurus di R² bukan basis untuk R².</p>
  <h4>Batas Cakupan</h4>
  <p>Uji praktis kasus gagal dibahas mendalam pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Standar kerja pembuktian basis pada Bab 6, 7, dan 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut B₁ ∩ B₂ sendiri harus berupa satu anggota B (syarat terlalu kuat; cukup memuat B₃ di sekitar setiap x!).</p>
  </details>
  <details>
  <summary><h3>C. Kriteria lingkungan terbuka bagi basis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kriteria lingkungan terbuka bagi basis secara presisi dan operasional sesuai ruang lingkup Bab 5: Basis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ekuivalensi antara 'U gabungan anggota B' dengan kriteria titik-demi-titik '∀x ∈ U, ∃B ∈ B : x ∈ B ⊆ U'.</p>
  <h4>Poin bahasan</h4>
  <p>Karakterisasi lokal anggota τ_B; Alur bukti dua arah (⇒ dan ⇐); Penyederhanaan uji keterbukaan himpunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U ∈ τ_B ⇔ ∀x ∈ U, ∃B ∈ B sehingga x ∈ B ⊆ U (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk menunjukkan U ∈ τ_B, ambil x ∈ U sebarang. 2. Temukan B_x ∈ B dengan x ∈ B_x ⊆ U. 3. Simpulkan U = ⋃_{x ∈ U} B_x ∈ τ_B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan himpunan {(x, y) ∈ R² : x > 0} terbuka pada R², ambil (x, y) dengan x > 0 lalu pilih persegi terbuka (0, 2x) × (y − 1, y + 1) yang memuat (x, y) dan termuat seluruhnya di separuh bidang kanan. Latihan: gunakan kriteria lokal ini untuk membuktikan {(x, y) : x² + y² > 1} terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sifat global irisan pada (B2).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cara tercepat membuktikan keterbukaan himpunan pada Bab 7 dan 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih B_x yang sama untuk semua x padahal B_x boleh bergantung pada x.</p>
  </details>
  <details>
  <summary><h3>D. Basis yang berbeda dapat membangun topologi yang sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas basis yang berbeda dapat membangun topologi yang sama secara presisi dan operasional sesuai ruang lingkup Bab 5: Basis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dua basis B₁ dan B₂ yang menghasilkan τ(B₁) = τ(B₂) melalui uji kehalusan timbal balik.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria B₁ ⪯ B₂: ∀B₁ ∈ B₁, ∀x ∈ B₁, ∃B₂ ∈ B₂ : x ∈ B₂ ⊆ B₁; Kesetaraan τ(B₁) = τ(B₂) ⇔ B₁ ⪯ B₂ dan B₂ ⪯ B₁; Contoh cakram terbuka vs persegi terbuka di R².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lemma perbandingan basis: τ(B₁) ⊆ τ(B₂) ⇔ untuk setiap x ∈ X dan setiap B₁ ∈ B₁ yang memuat x, terdapat B₂ ∈ B₂ sehingga x ∈ B₂ ⊆ B₁ (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil B₁ ∈ B₁ dan titik x ∈ B₁. 2. Cari B₂ ∈ B₂ sehingga x ∈ B₂ ⊆ B₁. 3. Bila berhasil, τ(B₁) ⊆ τ(B₂). 4. Tukar peran untuk membuktikan kesamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R², basis cakram terbuka B_c dan basis persegi terbuka B_p membangun topologi baku yang sama: di dalam setiap cakram ada persegi, dan di dalam setiap persegi ada cakram. Latihan: tunjukkan basis selang (a, b) dengan ujung rasional membangun topologi sama dengan semua selang terbuka di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan ukuran/jari-jari seragam seperti pada ekuivalensi Lipschitz di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan perbandingan metrik (Buku 05) dengan perbandingan topologi (Bab 4 & 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua basis yang himpunannya berbeda pasti menghasilkan topologi berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Basis terkecil dan basis beranggotakan terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas basis terkecil dan basis beranggotakan terhitung secara presisi dan operasional sesuai ruang lingkup Bab 5: Basis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali gagasan basis paling hemat (minimal) dan menyinggung sekilas konsep ruang dapat-dihitung-kedua (second-countable).</p>
  <h4>Poin bahasan</h4>
  <p>Basis minimal pada himpunan hingga; Basis terhitung Q pada R dan Qⁿ pada Rⁿ; Pengertian awal bobot topologi w(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang topologi (X, τ) memiliki basis terhitung (second-countable) bila terdapat basis B dengan |B| ≤ ℵ₀; contoh utamanya adalah Rⁿ dengan bola berpusat di Qⁿ dan jari-jari di Q⁺ (Willard, 2004, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari basis besar (seperti seluruh τ). 2. Buang anggota yang dapat ditulis sebagai gabungan anggota lain yang lebih kecil. 3. Berhenti saat tak ada lagi anggota redundan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3} dengan τ = {∅, {1}, {2}, {1, 2}, {1, 2, 3}}, basis minimalnya adalah {{1}, {2}, {1, 2, 3}} karena {1, 2} = {1} ∪ {2} redundan. Latihan: tentukan basis minimal untuk topologi diskrit pada himpunan n elemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kardinalitas tak hingga dan lemma Lindelöf berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel perbandingan basis pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang {1, 2, 3} dari basis contoh di atas sehingga melanggar syarat penutup (B1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Uji keluarga sebagai basis</h2></summary>
<p><strong>Catatan:</strong> Menyediakan protokol uji ketat untuk memverifikasi atau menyangkal apakah suatu subkoleksi B ⊆ P(X) memenuhi kedua syarat basis.</p>
  <details>
  <summary><h3>A. Protokol langkah demi langkah uji basis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas protokol langkah demi langkah uji basis secara presisi dan operasional sesuai ruang lingkup Bab 6: Uji keluarga sebagai basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengemas (B1) dan (B2) ke dalam algoritma audit sistematis bagi himpunan hingga maupun tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah 1: cek ⋃ B = X; Langkah 2: cek irisan pasangan B₁ ∩ B₂; Langkah 3: verifikasi penyertaan titik x ∈ B₃ ⊆ B₁ ∩ B₂.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji gagal tepat ketika ditemukan x ∈ X \ ⋃B (gagal B1), atau ditemukan B₁, B₂ ∈ B dan x ∈ B₁ ∩ B₂ tanpa B₃ ∈ B dengan x ∈ B₃ ⊆ B₁ ∩ B₂ (gagal B2) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan syarat keanggotaan B. 2. Uji titik ekstrem atau titik batas untuk (B1). 3. Pilih dua anggota yang saling beririsan secara tidak trivial untuk (B2). 4. Catat contoh penyangkal eksplisit bila gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, B = {{1, 2}, {2, 3}} lolos (B1) karena 1, 2, 3 tertutup, tetapi gagal (B2) karena x = 2 ∈ {1, 2} ∩ {2, 3} = {2} tidak memiliki B₃ ∈ B dengan 2 ∈ B₃ ⊆ {2}. Latihan: uji B = {{1}, {1, 2}, {2, 3}, {3}} pada X = {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila B sudah diketahui memenuhi (B1) dan (B2), tidak perlu menguji ulang apakah ∅ ∈ B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar penilaian latihan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan B gagal hanya karena ∅ tidak tercantum di B (padahal ∅ adalah gabungan kosong!).</p>
  </details>
  <details>
  <summary><h3>B. Menguji keluarga selang di garis bilangan R</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas menguji keluarga selang di garis bilangan r secara presisi dan operasional sesuai ruang lingkup Bab 6: Uji keluarga sebagai basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan berbagai varian selang — (a, b), [a, b), (a, b], [a, b], dan sinar (a, ∞) — terhadap syarat (B1) dan (B2).</p>
  <h4>Poin bahasan</h4>
  <p>Selang terbuka (a, b): basis topologi baku; Selang setengah terbuka [a, b): basis topologi Sorgenfrey; Selang tertutup [a, b]: GAGAL (B2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koleksi B_k = {[a, b] : a &lt; b} pada R gagal (B2) karena [0, 1] ∩ [1, 2] = {1}, dan tidak ada selang tertutup non-degenerat [a, b] (a &lt; b) yang termuat di {1} (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah setiap x ∈ R berada di dalam suatu selang anggota keluarga. 2. Hitung irisan dua selang yang bersentuhan di satu titik atau bertumpang tindih. 3. Periksa apakah titik irisan tercakup oleh anggota keluarga lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koleksi B_l = {[a, b) : a &lt; b} lolos (B2) karena irisan [a, b) ∩ [c, d) selalu berbentuk [max(a, c), min(b, d)), yang bila tak kosong kembali berbentuk [p, q) ∈ B_l! Latihan: periksa apakah koleksi semua sinar (a, ∞) di R membentuk basis.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sifat separasi ruang Sorgenfrey (seperti bukan metrizabel) ditunda ke buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan basis pada Bab 10–11 dan topologi urutan di Buku 07 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan dua selang [a, b] hanya berupa selang terbuka atau kosong, lupa titik tunggal {1}.</p>
  </details>
  <details>
  <summary><h3>C. Menguji keluarga geometri di bidang R²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas menguji keluarga geometri di bidang r² secara presisi dan operasional sesuai ruang lingkup Bab 6: Uji keluarga sebagai basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah garis, lingkaran, cakram, persegi panjang, dan segitiga dapat menjadi basis di R².</p>
  <h4>Poin bahasan</h4>
  <p>Cakram terbuka & persegi panjang terbuka: basis baku; Garis lurus & lingkaran (keliling saja): gagal (B2); Persegi panjang tertutup: gagal (B2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koleksi semua garis lurus L di R² gagal (B2) karena irisan dua garis tak sejajar adalah satu titik {p}, yang tidak memuat garis lurus utuh mana pun (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan bentuk umum irisan dua objek geometri tersebut. 2. Cek apakah irisan dapat merosot menjadi titik atau segmen garis berdimensi lebih rendah. 3. Cari apakah objek dalam koleksi dapat termuat di irisan merosot tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koleksi semua segmen garis vertikal {a} × (b, c) lolos (B1) dan (B2) sebagai basis! Ia membangun topologi yang lebih halus dari R² baku (setiap garis vertikal terbuka). Latihan: uji apakah koleksi semua segitiga sama sisi terbuka di R² membentuk basis.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya geometri Euclidean dasar R².</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan intuisi keliru bahwa hanya objek 'bulat' yang bisa menjadi basis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan keluarga garis vertikal gagal karena tidak terbuka di R² baku (padahal soal hanya meminta apakah ia basis bagi SUATU topologi!).</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan halus pada irisan tiga atau lebih anggota</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kegagalan halus pada irisan tiga atau lebih anggota secara presisi dan operasional sesuai ruang lingkup Bab 6: Uji keluarga sebagai basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa memeriksa irisan dua anggota B₁ ∩ B₂ sudah secara induktif menjamin irisan sebarang n anggota.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti induksi n = 2 ⇒ n ≥ 3; Langkah induktif dengan memilih titik x; Kasus ketika B₁ ∩ B₂ adalah gabungan tak berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika B memenuhi (B2) untuk pasangan B₁, B₂, maka dengan induksi matematika, untuk setiap x ∈ ⋂_{i=1}^n B_i terdapat B' ∈ B sehingga x ∈ B' ⊆ ⋂_{i=1}^n B_i (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis induksi n = 2 adalah syarat (B2). 2. Hipotesis induksi: x ∈ B* ⊆ ⋂_{i=1}^{n-1} B_i. 3. Terapkan (B2) pada B* dan B_n di titik x untuk memperoleh B' ∈ B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika B = {(a, b) : a &lt; b}, maka irisan (0, 5) ∩ (1, 4) ∩ (2, 3) = (2, 3) kembali berada di B melalui dua langkah penerapan (B2). Latihan: tuliskan langkah induksi eksplisit untuk n = 3 pada basis persegi terbuka di R².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk irisan tak hingga (sebab basis tetap membangun topologi, bukan σ-aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi bahwa protokol dua-himpunan Bab 6 cukup lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari syarat terpisah untuk irisan tiga himpunan yang sebenarnya redundan.</p>
  </details>
  <details>
  <summary><h3>E. Memperbaiki keluarga gagal menjadi basis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas memperbaiki keluarga gagal menjadi basis secara presisi dan operasional sesuai ruang lingkup Bab 6: Uji keluarga sebagai basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih teknik melengkapi subkoleksi yang gagal (B1) atau (B2) dengan menambahkan himpunan minimal yang hilang.</p>
  <h4>Poin bahasan</h4>
  <p>Melengkapi (B1) dengan menambah X atau titik sisa; Melengkapi (B2) dengan menambah irisan yang hilang; Hubungan ke penutup irisan hingga (subbasis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proses menutup sembarang keluarga S terhadap irisan hingga menghasilkan keluarga B_S = {⋂_{i=1}^n S_i : S_i ∈ S} yang otomatis memenuhi (B2) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung semua irisan hingga antar-anggota keluarga gagal. 2. Tambahkan hasil irisan yang belum terliputi. 3. Tambahkan X bila ⋃ B ≠ X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keluarga gagal B = {{1, 2}, {2, 3}} pada X = {1, 2, 3} diperbaiki menjadi basis {{1, 2}, {2, 3}, {2}} dengan menambahkan irisan {2}. Latihan: perbaiki keluarga semua selang tertutup [a, b] di R agar memenuhi (B2) (petunjuk: tambahkan titik tunggal {x} — topologi apa yang dihasilkan?).</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi formal dari perbaikan ini ke konsep subbasis dibahas lengkap di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung kegagalan Bab 6 ke motivasi subbasis Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan semua himpunan bagian P(X) secara berlebihan (menghasilkan topologi diskrit) alih-alih hanya menambahkan irisan yang diperlukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Membangun topologi dari basis</h2></summary>
<p><strong>Catatan:</strong> Menguraikan pembuktian bahwa keluarga τ_B hasil gabungan anggota basis selalu memenuhi ketiga aksioma ruang topologi, beserta identifikasi sifat-sifat awalnya.</p>
  <details>
  <summary><h3>A. Konstruksi τ_B dari basis yang sah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konstruksi τ_b dari basis yang sah secara presisi dan operasional sesuai ruang lingkup Bab 7: Membangun topologi dari basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan τ_B sebagai koleksi semua gabungan (termasuk gabungan kosong) dari anggota-anggota B.</p>
  <h4>Poin bahasan</h4>
  <p>τ_B = {⋃ C : C ⊆ B}; Gabungan kosong = ∅; Setiap anggota B otomatis ada di τ_B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika B adalah basis pada X, maka τ_B = {U ⊆ X : ∀x ∈ U, ∃B ∈ B dengan x ∈ B ⊆ U} adalah satu-satunya topologi pada X yang memuat B sebagai basisnya (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan ∅ (gabungan kosong). 2. Masukkan seluruh anggota tunggal B ∈ B. 3. Tambahkan semua gabungan pasangan, tripel, dst. dari anggota B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari basis B = {{1, 2}, {2, 3}, {2}} pada X = {1, 2, 3}, kita peroleh τ_B = {∅, {2}, {1, 2}, {2, 3}, {1, 2, 3}} (tepat 5 himpunan terbuka). Latihan: bangun seluruh τ_B dari basis B = {{1}, {2, 3}} pada X = {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat (B1) dan (B2) diasumsikan sudah lulus sebelum konstruksi.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung hasil uji Bab 6 untuk membangun topologi baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan ∅ ketika menghitung anggota τ_B pada himpunan hingga.</p>
  </details>
  <details>
  <summary><h3>B. Bukti lengkap bahwa τ_B memenuhi (O1), (O2), dan (O3)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas bukti lengkap bahwa τ_b memenuhi (o1), (o2), dan (o3) secara presisi dan operasional sesuai ruang lingkup Bab 7: Membangun topologi dari basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan pembuktian tiga bagian yang rapi agar tidak ada celah logika dalam menurunkan aksioma topologi dari (B1) dan (B2).</p>
  <h4>Poin bahasan</h4>
  <p>(O1) ∅ ∈ τ_B (vakum), X ∈ τ_B (dari B1); (O2) gabungan dari gabungan = gabungan; (O3) irisan B₁ ∩ B₂ dari B2 ⇒ irisan U ∩ V ∈ τ_B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U, V ∈ τ_B dan x ∈ U ∩ V: terdapat B₁, B₂ ∈ B dengan x ∈ B₁ ⊆ U dan x ∈ B₂ ⊆ V; menurut (B2) terdapat B₃ ∈ B dengan x ∈ B₃ ⊆ B₁ ∩ B₂ ⊆ U ∩ V (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buktikan (O1) menggunakan sifat vakum untuk ∅ dan (B1) untuk X. 2. Buktikan (O2) dengan mengambil x ∈ ⋃ U_α, cari U_{α₀} yang memuat x, lalu cari B ∈ B di dalamnya. 3. Buktikan (O3) untuk dua himpunan U ∩ V lalu perpanjang ke n himpunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3 pada X = R, irisan (−1, 5) ∩ (0, 4) ∩ (1, 3) dibuktikan terbuka dengan menerapkan (B2) dua kali pada titik sebarang x ∈ (1, 3). Latihan: isi langkah-langkah bukti (O2) secara formal dengan kuantifikator ∀ dan ∃.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti bersifat abstrak dan berlaku sama untuk X hingga maupun tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus teori Bab 2, 5, dan 6 sebelum memasuki subbasis Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira (O3) dapat dibuktikan hanya dari (B1) tanpa menggunakan (B2).</p>
  </details>
  <details>
  <summary><h3>C. Ketunggalan topologi yang dibangun oleh sebuah basis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ketunggalan topologi yang dibangun oleh sebuah basis secara presisi dan operasional sesuai ruang lingkup Bab 7: Membangun topologi dari basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tidak ada dua topologi berbeda yang dapat memiliki basis B yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>τ₁ dan τ₂ sama-sama berbasis B ⇒ τ₁ = τ₂; Perbedaan 'basis bagi τ' vs 'termuat di τ'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ_B adalah topologi terkecil (paling kasar) yang memuat koleksi B sekaligus satu-satunya topologi yang memiliki B sebagai basis (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan τ' adalah topologi lain yang memiliki B sebagai basis. 2. Setiap U ∈ τ' adalah gabungan anggota B, sehingga U ∈ τ_B. 3. Sebaliknya setiap U ∈ τ_B adalah gabungan anggota B, sehingga U ∈ τ'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, basis B = {{1}, {2}, {3}} hanya dapat membangun satu topologi, yaitu τ_disc = P(X). Namun B juga termuat di topologi lain? Tidak, karena τ yang memuat {1}, {2}, {3} wajib memuat semua gabungannya sehingga τ = τ_disc! Latihan: cari koleksi B bukan basis yang termuat di dua topologi berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketunggalan hasil bangun τ_B.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa menyebutkan basis saja sudah cukup menentukan satu ruang topologi secara lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan himpunan terbuka baru ke τ tanpa mengubah B tetap mempertahankan B sebagai basis.</p>
  </details>
  <details>
  <summary><h3>D. Topologi Sorgenfrey (garis batas bawah) sebagai contoh pembangunan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi sorgenfrey (garis batas bawah) sebagai contoh pembangunan secara presisi dan operasional sesuai ruang lingkup Bab 7: Membangun topologi dari basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun topologi R_l dari basis B_l = {[a, b) : a &lt; b} dan melihat perbedaan drastisnya dengan R baku.</p>
  <h4>Poin bahasan</h4>
  <p>Basis B_l = {[a, b) : a &lt; b}; Setiap [a, b) bersifat klopen di R_l!; R_l secara ketat lebih halus dari R baku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap selang terbuka (a, b) = ⋃_{n ≥ 1} [a + 1/n, b) berada di τ_l, sehingga τ_R ⊂ τ_l (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi (B1) dan (B2) untuk B_l. 2. Buktikan τ_R ⊆ τ_l dengan menyatakan (a, b) sebagai gabungan [a + 1/n, b). 3. Buktikan [0, 1) ∈ τ_l \ τ_R untuk menunjukkan inklusi ketat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komplemen dari [0, 1) adalah (−∞, 0) ∪ [1, ∞) = (⋃_{n=1}^∞ [−n, 0)) ∪ (⋃_{n=1}^∞ [1, n)), yang keduanya terbuka di R_l! Jadi [0, 1) terbuka sekaligus tertutup (klopen). Latihan: buktikan barisan x_n = −1/n tidak konvergen ke 0 di R_l.</p>
  <h4>Batas Cakupan</h4>
  <p>Produk bidang Sorgenfrey R_l × R_l berada di luar Buku 06 (dibahas pada topik produk/normalitas).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh penyangkal favorit di Buku 06 dan Buku 07 (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira x_n = 1/n gagal konvergen ke 0 di R_l (padahal x_n = 1/n JUSTRU konvergen ke 0 karena [0, ε) memuat 1/n untuk n besar!).</p>
  </details>
  <details>
  <summary><h3>E. Membangun topologi dari himpunan semua bola terbuka metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas membangun topologi dari himpunan semua bola terbuka metrik secara presisi dan operasional sesuai ruang lingkup Bab 7: Membangun topologi dari basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kembali bahwa seluruh himpunan bola terbuka {B_d(x, r) : x ∈ X, r > 0} dari ruang metrik (X, d) selalu membentuk basis.</p>
  <h4>Poin bahasan</h4>
  <p>Penutup (B1): x ∈ B_d(x, 1); Irisan (B2): r' = min(r₁ − d(x, x₁), r₂ − d(x, x₂)); Keselarasan dengan τ(d) di Buku 05.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang ruang metrik (X, d), koleksi B_d = {B_d(x, r) : x ∈ X, r > 0} adalah basis yang membangun topologi metrik τ(d) (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk x ∈ X, B_d(x, 1) memuat x. 2. Jika x ∈ B_d(x₁, r₁) ∩ B_d(x₂, r₂), definisikan δ = min(r₁ − d(x, x₁), r₂ − d(x, x₂)) > 0. 3. Buktikan dengan ketaksamaan segitiga bahwa B_d(x, δ) ⊆ B_d(x₁, r₁) ∩ B_d(x₂, r₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika x = (1, 0) berada di irisan B((0,0), 2) dan B((2,0), 2) pada R², maka δ = min(2 − 1, 2 − 1) = 1, sehingga B((1,0), 1) termuat di dalam irisan kedua cakram tersebut. Latihan: hitung δ untuk titik x = (1.5, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan lanjut hubungan metrik dan topologi dirangkum di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan penuh Buku 01–05 dengan bahasa basis Buku 06.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih δ = min(r₁, r₂) tanpa mengurangi jarak d(x, x₁) dan d(x, x₂).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Subbasis topologi</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan subbasis S sebagai keluarga pembangun yang lebih longgar lagi daripada basis (tanpa syarat irisan B2), lalu melihat bagaimana irisan hingga membentuk basis.</p>
  <details>
  <summary><h3>A. Motivasi melonggarkan syarat basis menjadi subbasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas motivasi melonggarkan syarat basis menjadi subbasis secara presisi dan operasional sesuai ruang lingkup Bab 8: Subbasis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dalam banyak konstruksi (seperti topologi produk atau topologi urutan), kita hanya memiliki keluarga awal yang tidak memenuhi (B2).</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan (B2) pada konstruksi awal; S sebagai koleksi generator paling sederhana; Contoh sinar (−∞, b) dan (a, ∞) di R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subbasis S bagi suatu topologi τ pada X adalah subkoleksi S ⊆ τ yang koleksi semua irisan hingga dari anggota-anggotanya membentuk suatu basis bagi τ (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan himpunan paling dasar yang wajib terbuka (misal sinar terbuka). 2. Bentuk semua irisan hingga dari elemen S. 3. Pastikan hasilnya berupa basis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sinar tak terbatas S = {(−∞, b) : b ∈ R} ∪ {(a, ∞) : a ∈ R} bukan basis (karena irisan (−∞, 2) ∩ (0, ∞) = (0, 2) tidak berisi sinar), namun ia adalah subbasis topologi baku R! Latihan: tulis selang (−3, 7) sebagai irisan dua anggota S.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat umum subbasis pada ruang kompak (Teorema Subbasis Alexander) tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka alami menuju konstruksi produk di Buku 08 dan urutan di Buku 07.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan anggota subbasis langsung membentuk seluruh topologi τ.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal subbasis dan konvensi irisan kosong</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas definisi formal subbasis dan konvensi irisan kosong secara presisi dan operasional sesuai ruang lingkup Bab 8: Subbasis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana konvensi irisan kosong ⋂∅ = X membuat SEMUA subkoleksi S ⊆ P(X) (bahkan yang belum menutup X!) dapat bertindak sebagai subbasis.</p>
  <h4>Poin bahasan</h4>
  <p>B_S = {⋂_{i=1}^n S_i : S_i ∈ S, n ≥ 0}; Konvensi n = 0: irisan kosong = X; S ≠ ∅ maupun ⋃S ≠ X tetap sah bila konvensi X dipakai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian buku mensyaratkan ⋃S = X (seperti Munkres, 2000, §13), sementara buku lain memakai konvensi ⋂∅ = X sehingga setiap S ⊆ P(X) menghasilkan topologi (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek definisi konvensi buku yang dipakai. 2. Bila X diminta dimasukkan eksplisit, tambahkan X pada irisan hingga. 3. Verifikasi apakah irisan hingga B_S sudah tertutup terhadap irisan pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, jika S = {{1}}, maka dengan konvensi ⋂∅ = X kita dapat basis B_S = {{1}, {1, 2, 3}} yang membangun τ = {∅, {1}, {1, 2, 3}}. Latihan: bandingkan hasil bila S = ∅ pada kedua konvensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Nyatakan konvensi yang dipakai secara konsisten pada setiap soal.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kebingungan saat membaca dua buku teks topologi berbeda (Munkres vs Willard).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan konvensi ⋃S = X sehingga menganggap soal Munkres salah atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>C. Membentuk basis B_S dari irisan hingga subbasis S</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas membentuk basis b_s dari irisan hingga subbasis s secara presisi dan operasional sesuai ruang lingkup Bab 8: Subbasis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan sistematis seluruh irisan hingga (n = 0, 1, 2, ...) dari S untuk memperoleh basis B_S.</p>
  <h4>Poin bahasan</h4>
  <p>n = 0: X; n = 1: anggota S sendiri; n = 2: semua irisan S_i ∩ S_j; Hapus duplikat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_S = {X} ∪ {S₁ ∩ S₂ ∩ ... ∩ S_k : k ≥ 1, S_i ∈ S} (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis anggota S. 2. Hitung semua irisan pasangan S_i ∩ S_j. 3. Ulangi sampai tak ada himpunan baru yang muncul (titik tetap untuk X hingga). 4. Masukkan X bila belum ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3, 4} dengan S = {{1, 2, 3}, {2, 3, 4}, {1, 4}}: irisan pasangan menghasilkan {2, 3}, {1}, {4}; irisan tripel menghasilkan ∅. Basis B_S = {X, {1, 2, 3}, {2, 3, 4}, {1, 4}, {2, 3}, {1}, {4}, ∅}. Latihan: hitung gabungan untuk melihat apakah {1, 2} atau {2} terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komputasi transparan irisan hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung untuk Bab 9 (topologi hasil bangun subbasis).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan irisan tripel (tiga anggota) padahal bisa memunculkan himpunan baru yang tidak muncul pada pasangan.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kekuatan antara basis dan subbasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan kekuatan antara basis dan subbasis secara presisi dan operasional sesuai ruang lingkup Bab 8: Subbasis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan inklusi: setiap basis otomatis adalah subbasis, tetapi tidak sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap basis B adalah subbasis; Subbasis bisa jauh lebih kecil dari basis; Contoh R²: pita vertikal dan horizontal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R², koleksi S = {(a, b) × R : a &lt; b} ∪ {R × (c, d) : c &lt; d} adalah subbasis (bukan basis!), dan irisan hingga anggotanya tepat membentuk basis persegi panjang terbuka (a, b) × (c, d) (Munkres, 2000, Bab 2, §15).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah keluarga awal sudah memenuhi (B2). 2. Bila sudah, ia basis (sekaligus subbasis). 3. Bila belum, ia hanya subbasis dan harus diiriskan secara hingga terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, S = {{1, 2}, {2, 3}} bukan basis (kurang {2}), tetapi ia adalah subbasis bagi τ = {∅, {2}, {1, 2}, {2, 3}, {1, 2, 3}}. Latihan: sebutkan satu subbasis dengan hanya 2 anggota untuk R baku? (Tidak mungkin, karena setiap basis atau subbasis bagi R baku wajib berukuran tak terhitung atau minimal terhitung; 2 himpunan hanya menghasilkan paling banyak 4 irisan hingga!).</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi produk umum R^I dirujuk ke Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan efisiensi konseptual subbasis untuk ruang berdimensi tinggi (Munkres, 2000, Bab 2, §15).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan dua pita {(a, b) × R} dan {R × (c, d)} tidak cukup untuk membentuk persegi panjang.</p>
  </details>
  <details>
  <summary><h3>E. Menguji kekontinuan cukup pada subbasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas menguji kekontinuan cukup pada subbasis secara presisi dan operasional sesuai ruang lingkup Bab 8: Subbasis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema praktis: f : X → (Y, τ_Y) kontinu jika dan hanya jika f⁻¹(S) terbuka di X untuk setiap anggota subbasis S ∈ S_Y.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat f⁻¹(⋂ S_i) = ⋂ f⁻¹(S_i); Sifat f⁻¹(⋃ B_j) = ⋃ f⁻¹(B_j); Menghemat langkah bukti kekontinuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika S_Y adalah subbasis bagi τ_Y, maka f : X → Y kontinu ⇔ ∀S ∈ S_Y, f⁻¹(S) ∈ τ_X (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil S ∈ S_Y. 2. Pastikan f⁻¹(S) ∈ τ_X. 3. Karena prapeta mengawetkan irisan hingga, f⁻¹(B) ∈ τ_X untuk semua B ∈ B_Y. 4. Karena prapeta mengawetkan gabungan sembarang, f⁻¹(V) ∈ τ_X untuk semua V ∈ τ_Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan fungsi f : R → R kontinu pada topologi baku, kita cukup memeriksa bahwa f⁻¹((a, ∞)) dan f⁻¹((−∞, b)) keduanya terbuka di R untuk setiap a, b ∈ R! Latihan: gunakan kriteria ini untuk membuktikan f(x) = 3x − 5 kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika 'prapeta' diganti 'peta langsung' f(S).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi paling berharga dari subbasis dalam kalkulus dan topologi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan kekontinuan menggunakan citra langsung f(S) alih-alih prapeta f⁻¹(S).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Topologi hasil bangun subbasis</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan dua sudut pandang identik: membangun τ(S) dari bawah (irisan hingga lalu gabungan sembarang) dan dari atas (irisan semua topologi yang memuat S).</p>
  <details>
  <summary><h3>A. Konstruksi bottom-up: dari S ke B_S ke τ(S)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konstruksi bottom-up: dari s ke b_s ke τ(s) secara presisi dan operasional sesuai ruang lingkup Bab 9: Topologi hasil bangun subbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkai alur lengkap S → B_S (irisan hingga) → τ(S) (gabungan sembarang) dan membuktikan τ(S) selalu topologi.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah 1: B_S = irisan hingga S; Langkah 2: τ(S) = gabungan sembarang B_S; Bukti B_S memenuhi (B1) dan (B2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena irisan dua irisan hingga tetap merupakan irisan hingga, koleksi B_S selalu tertutup terhadap irisan pasangan dan karenanya memenuhi (B2) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan B_S sebagai koleksi irisan hingga anggota S (dengan ⋂∅ = X). 2. Buktikan B₁, B₂ ∈ B_S ⇒ B₁ ∩ B₂ ∈ B_S. 3. Terapkan konstruksi Bab 7 untuk memperoleh τ(S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3, 4}, subbasis S = {{1, 2}, {2, 3}, {3, 4}} menghasilkan irisan {2}, {3}, ∅ sehingga B_S memuat {1, 2}, {2, 3}, {3, 4}, {2}, {3}, ∅, X. Gabungannya lalu menambahkan {1, 2, 3}, {2, 3, 4}, {2, 3} dll. Latihan: hitung jumlah tepat himpunan terbuka dalam τ(S).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada mekanisme dua langkah yang selalu berhenti pada langkah kedua.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatu dengan hasil Bab 7 tanpa perlu mengulang bukti aksioma dari nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan menjadi 'gabungan dulu baru irisan' (tidak menghasilkan topologi!).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi top-down: irisan semua topologi yang memuat S</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas konstruksi top-down: irisan semua topologi yang memuat s secara presisi dan operasional sesuai ruang lingkup Bab 9: Topologi hasil bangun subbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa τ(S) sama persis dengan topologi terkecil (paling kasar) pada X yang memuat seluruh anggota S.</p>
  <h4>Poin bahasan</h4>
  <p>Koleksi T_S = {τ topologi pada X : S ⊆ τ}; τ_top = ⋂_{τ ∈ T_S} τ; Kesetaraan τ_bottom = τ_top.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ(S) = ⋂ {τ : τ topologi pada X dan S ⊆ τ} (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan T_S tak kosong karena τ_disc ∈ T_S. 2. Tunjukkan τ_top adalah topologi yang memuat S. 3. Tunjukkan τ_top ⊆ τ_bottom (karena τ_bottom ∈ T_S) dan τ_bottom ⊆ τ_top (karena setiap τ ∈ T_S memuat irisan hingga dan gabungan sembarang S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S = {{1, 2}} pada X = {1, 2, 3}, ada beberapa topologi yang memuat {1, 2} (seperti {∅, {1, 2}, X}, {∅, {1, 2}, {3}, X}, hingga τ_disc). Irisan semuanya tepat {∅, {1, 2}, X} = τ_bottom(S). Latihan: verifikasi hal serupa untuk S = {{1}, {2}} pada X = {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat minimalitas ini berlaku sama untuk himpunan tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 (irisan topologi) dengan Bab 8 (subbasis).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan semua topologi yang memuat S bisa menjadi kosong (mustahil karena τ_disc selalu memuat S!).</p>
  </details>
  <details>
  <summary><h3>C. Dua subbasis berbeda dengan hasil bangun yang sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas dua subbasis berbeda dengan hasil bangun yang sama secara presisi dan operasional sesuai ruang lingkup Bab 9: Topologi hasil bangun subbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana dua koleksi generator berbeda dapat menghasilkan topologi identik.</p>
  <h4>Poin bahasan</h4>
  <p>Uji S₁ ⊆ τ(S₂) dan S₂ ⊆ τ(S₁); Efisiensi pembuktian memakai sifat minimalitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ(S₁) = τ(S₂) ⇔ S₁ ⊆ τ(S₂) dan S₂ ⊆ τ(S₁) (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buktikan setiap anggota S₁ terbuka pada τ(S₂). 2. Karena τ(S₁) terkecil yang memuat S₁, otomatis τ(S₁) ⊆ τ(S₂). 3. Lakukan arah sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, subbasis sinar irasional S_Q = {(−∞, q), (p, ∞) : p, q ∈ Q} membangun topologi baku yang sama dengan S_R = {(−∞, b), (a, ∞) : a, b ∈ R}, karena setiap (a, ∞) = ⋃_{q > a, q ∈ Q} (q, ∞). Latihan: tunjukkan S₁ = {{1}, {2}} dan S₂ = {{1}, {2}, {1, 2}} membangun topologi sama pada {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membutuhkan uji penyertaan irisan panjang bila sifat minimalitas digunakan.</p>
  <h4>Keterkaitan</h4>
  <p>Alat pembuktian standar dalam seluruh buku lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha membuktikan S₁ = S₂ padahal yang dibutuhkan hanya kesamaan hasil bangun τ(S₁) = τ(S₂).</p>
  </details>
  <details>
  <summary><h3>D. Subbasis paling sederhana untuk topologi tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas subbasis paling sederhana untuk topologi tertentu secara presisi dan operasional sesuai ruang lingkup Bab 9: Topologi hasil bangun subbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis cara memangkas himpunan redundan dari sebuah topologi τ atau basis B untuk memperoleh subbasis yang ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Membuang himpunan yang merupakan irisan atau gabungan anggota lain; Subbasis minimal pada ruang kecil; Penerapan pada topologi produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subbasis dari τ diperoleh dengan menghapus setiap anggota yang dapat dinyatakan sebagai gabungan dari irisan-irisan hingga anggota sisanya (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa anggota terbesar (selain X) yang dapat ditulis sebagai gabungan. 2. Periksa anggota terkecil yang merupakan irisan dua anggota lain. 3. Hapus anggota redundan secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3}, topologi diskrit τ_disc memiliki 8 anggota, basis minimalnya {{1}, {2}, {3}} (3 anggota), dan subbasis minimalnya adalah {{1, 2}, {2, 3}, {1, 3}} (juga 3 anggota; tidak ada subbasis berukuran 2 yang membangun τ_disc!). Latihan: buktikan bahwa 2 himpunan bagian dari {1, 2, 3} tidak pernah cukup membangun τ_disc.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada ruang tak hingga, subbasis minimal tidak selalu tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan basis minimal Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan dua himpunan selalu mampu menghasilkan ketiga titik tunggal pada {1, 2, 3}.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan urutan operasi: gabungan-lalu-irisan vs irisan-lalu-gabungan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi serta ekuivalensi dua urutan pembangkitan topologi dari subbasis S beserta bukti mengapa satu operasi saja gagal memenuhi aksioma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa meskipun gabungan sembarang diikuti irisan hingga juga tertutup terhadap gabungan hingga melalui hukum distributif, urutan standar S → B_S (irisan hingga) → τ(S) (gabungan sembarang) langsung menghasilkan basis B_S dan menjamin penutupan gabungan sembarang.</p>
  <h4>Poin bahasan</h4>
  <p>Satu langkah saja gagal: hanya gabungan melanggar (O3), hanya irisan melanggar (O2); Hukum distributif (⋂ U_i) ∪ (⋂ V_j) = ⋂ (U_i ∪ V_j); Keunggulan komputasi B_S dari irisan hingga terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan hukum distributif himpunan, untuk sebarang keluarga koleksi terindeks berlaku ⋂_{i=1}^n ⋃_{α ∈ I_i} S_{i,α} = ⋃_{f ∈ ∏ I_i} ⋂_{i=1}^n S_{i,f(i)}, sehingga penutupan irisan hingga dari gabungan sembarang S setara dengan τ(S) tetapi jauh lebih boros karena tidak langsung memunculkan basis minimal (Munkres, 2000, Bab 2, §13; Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika hanya dilakukan gabungan dari S, uji irisan dua anggota S₁ ∩ S₂ untuk menemukan pelanggaran (O3). 2. Jika hanya dilakukan irisan hingga dari S, uji gabungan dua anggota S₁ ∪ S₂ untuk menemukan pelanggaran (O2). 3. Gunakan urutan baku dua tahap: B_S = {irisan hingga S}, lalu τ(S) = {gabungan sembarang B_S}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3, 4} dengan S = {{1, 2}, {3, 4}, {1, 3}}: hanya gabungan tidak memuat {1, 2} ∩ {1, 3} = {1} (gagal O3); hanya irisan hingga tidak memuat {1, 2} ∪ {3, 4} = X bila konvensi tidak ditambah (dan tidak memuat {1, 2, 3} sehingga gagal O2). Dengan urutan baku B_S = {X, {1, 2}, {3, 4}, {1, 3}, {1}, {3}, ∅}, gabungan sembarang langsung membentuk τ(S). Latihan: verifikasi melalui hukum distributif bahwa irisan hingga dari U_S pada contoh S ini tetap menghasilkan topologi τ(S) yang sama persis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kegagalan irisan tak hingga (yang menghasilkan himpunan Borel di luar topologi).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan struktural di balik definisi subbasis Bab 8 dan sifat minimalitas topologi hasil bangun pada Bab 9 (Munkres, 2000, Bab 2, §13).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penutupan gabungan lalu irisan hingga tidak menghasilkan topologi padahal keduanya ekuivalen oleh hukum distributif, atau sebaliknya mengira cukup satu langkah gabungan saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Topologi dan metrik</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan secara jernih dunia ruang metrik (Buku 01–05) dengan dunia ruang topologi umum (Buku 06), termasuk sifat metrizabilitas.</p>
  <details>
  <summary><h3>A. Topologi yang diinduksi oleh metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi yang diinduksi oleh metrik secara presisi dan operasional sesuai ruang lingkup Bab 10: Topologi dan metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum bagaimana setiap metrik d pada X menurunkan topologi τ(d) melalui basis bola terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Bola terbuka B_d(x, r); τ(d) = τ(B_d); Dua metrik ekuivalen ⇔ τ(d₁) = τ(d₂).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang metrik (X, d) adalah ruang topologi (X, τ(d)) dengan basis B_d = {B_d(x, r) : x ∈ X, r > 0} (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan metrik d. 2. Definisikan U terbuka bila ∀x ∈ U, ∃r > 0 : B_d(x, r) ⊆ U. 3. Hubungkan kembali dengan ekuivalensi metrik Buku 05.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Metrik taksi d₁, Euclidean d₂, dan sup d_∞ di R² semuanya menghasilkan τ(d₁) = τ(d₂) = τ(d_∞) = topologi baku R². Latihan: tuliskan basis bola terbuka untuk metrik diskrit d_disc pada X dan identifikasi topologi yang dihasilkannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti ketaksamaan segitiga atau Lipschitz dari Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum benang merah Buku 05 ke dalam bahasa topologi umum Buku 06.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira topologi hanya bisa diperoleh dari metrik.</p>
  </details>
  <details>
  <summary><h3>B. Ciri wajib ruang topologi yang berasal dari metrik (Hausdorff)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ciri wajib ruang topologi yang berasal dari metrik (hausdorff) secara presisi dan operasional sesuai ruang lingkup Bab 10: Topologi dan metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat pemisahan titik Hausdorff (T₂) sebagai filter cepat untuk menyangkal metrizabilitas suatu ruang topologi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Hausdorff: ∀x ≠ y, ∃U, V ∈ τ : x ∈ U, y ∈ V, U ∩ V = ∅; Bukti setiap ruang metrik adalah Hausdorff; Fungsi filter negatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang metrizabel adalah Hausdorff: untuk x ≠ y, pilih r = d(x, y)/2 > 0, maka B_d(x, r) ∩ B_d(y, r) = ∅ (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk membuktikan (X, τ) tidak metrizabel, cek apakah ada dua titik berbeda x ≠ y yang setiap pasangan lingkungan terbukanya selalu beririsan. 2. Jika ada, langsung simpulkan tidak metrizabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang Sierpiński X = {a, b}, τ = {∅, {a}, {a, b}} bukan Hausdorff karena satu-satunya lingkungan terbuka bagi b adalah {a, b}, yang pasti memuat a. Maka ia tidak mungkin berasal dari metrik mana pun! Latihan: periksa apakah topologi indiskrit pada |X| ≥ 2 metrizabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Aksioma separasi penuh (T₀, T₁, T₃, T₄) bukan pokok bahasan utama Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai uji cepat pada klasifikasi ruang kecil Bab 3 dan topologi khusus Buku 07.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang Hausdorff pasti metrizabel (tidak benar; contoh penyangkalnya ada pada ruang produk tak terhitung atau Sorgenfrey).</p>
  </details>
  <details>
  <summary><h3>C. Ruang topologi non-metrizabel pada himpunan hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ruang topologi non-metrizabel pada himpunan hingga secara presisi dan operasional sesuai ruang lingkup Bab 10: Topologi dan metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema tajam: pada himpunan hingga X, satu-satunya topologi yang metrizabel adalah topologi diskrit!</p>
  <h4>Poin bahasan</h4>
  <p>Setiap ruang metrik hingga bersifat diskrit; Pilih r = min{d(x, y) : y ≠ x} > 0; Akibat: T(3) = 29, hanya 1 yang metrizabel!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X hingga dan (X, d) ruang metrik, maka untuk setiap x ∈ X, titik tunggal {x} = B_d(x, r) dengan r = min_{y ≠ x} d(x, y) > 0 adalah terbuka, sehingga τ(d) = P(X) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan |X| &lt; ∞ dan x ∈ X. 2. Hitung himpunan jarak positif {d(x, y) : y ≠ x}. 3. Karena hingga, minimum r > 0 ada. 4. Simpulkan {x} terbuka untuk semua x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 29 topologi pada X = {a, b, c}, tepat 1 topologi (diskrit) yang berasal dari metrik, sedangkan 28 lainnya tidak mungkin diwakili oleh fungsi jarak mana pun! Latihan: beri alasan mengapa pada X = {a, b}, 3 dari 4 topologi tidak metrizabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas teorema: khusus untuk |X| hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan nilai tambah luar biasa teori topologi dibanding teori metrik semata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendefinisikan metrik untuk ruang Sierpiński {∅, {a}, {a, b}}.</p>
  </details>
  <details>
  <summary><h3>D. Basis lokal (sistem lingkungan) di titik x</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas basis lokal (sistem lingkungan) di titik x secara presisi dan operasional sesuai ruang lingkup Bab 10: Topologi dan metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan bola terbuka B_d(x, 1/n) yang terhitung pada ruang metrik dengan konsep basis lokal pada ruang topologi umum.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi basis lokal B_x di titik x; First-countable: setiap x punya basis lokal terhitung; Setiap ruang metrik adalah first-countable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga {B_d(x, 1/n) : n ∈ N} adalah basis lokal terhitung bagi setiap titik x dalam ruang metrik (X, d) (Munkres, 2000, Bab 2, §21).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sembarang lingkungan terbuka U dari x. 2. Cari anggota basis lokal B ∈ B_x dengan x ∈ B ⊆ U. 3. Gunakan sifat terhitungnya untuk membangun barisan konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R baku, {(x − 1/n, x + 1/n) : n ≥ 1} adalah basis lokal terhitung di x. Pada R_l (Sorgenfrey), {[x, x + 1/n) : n ≥ 1} juga basis lokal terhitung di x. Latihan: cari basis lokal terkecil di titik a dan titik b pada ruang Sierpiński τ = {∅, {a}, {a, b}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema metrizabilitas penuh (Urysohn / Nagata-Smirnov) hanya disebut sebagai batas cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa barisan cukup di ruang metrik (Buku 05) tetapi belum tentu cukup di ruang topologi umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan first-countable (basis lokal terhitung) dengan second-countable (basis global terhitung).</p>
  </details>
  <details>
  <summary><h3>E. Kekontinuan topologis vs definisi ε–δ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kekontinuan topologis vs definisi ε–δ secara presisi dan operasional sesuai ruang lingkup Bab 10: Topologi dan metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kesetaraan tepat antara definisi ε–δ pada ruang metrik dan definisi prapeta terbuka f⁻¹(V) ∈ τ_X.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti ε–δ ⇒ f⁻¹(V) terbuka; Bukti f⁻¹(V) terbuka ⇒ ε–δ; Keuntungan abstraksi prapeta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f : (X, d_X) → (Y, d_Y), f kontinu pada seluruh X (dalam arti ε–δ) ⇔ ∀V ∈ τ(d_Y), f⁻¹(V) ∈ τ(d_X) (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. (⇒) Ambil V terbuka di Y dan x ∈ f⁻¹(V); ada ε > 0 sehingga B(f(x), ε) ⊆ V; pakai δ agar B(x, δ) ⊆ f⁻¹(V). 2. (⇐) Pilih V = B(f(x), ε), maka f⁻¹(V) terbuka dan memuat x sehingga ada δ > 0 dengan B(x, δ) ⊆ f⁻¹(V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Komposisi dua fungsi kontinu f : X → Y dan g : Y → Z terbukti kontinu dalam satu baris: (g ∘ f)⁻¹(W) = f⁻¹(g⁻¹(W)) ∈ τ_X! Latihan: bandingkan panjang bukti kekontinuan komposisi menggunakan ε–δ vs prapeta terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Kekontinuan seragam tetap merupakan konsep metrik (tidak dapat dinyatakan hanya memakai τ).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan Buku 05–06 sebelum rangkuman tabel Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira definisi ε–δ masih berlaku untuk ruang topologi non-metrizabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel basis pada beberapa topologi</h2></summary>
<p><strong>Catatan:</strong> Menyusun matriks referensi terstruktur yang membandingkan himpunan dasar, basis, subbasis, sifat metrizabel, dan sifat kehalusan dari topologi-topologi utama.</p>
  <details>
  <summary><h3>A. Matriks topologi pada garis bilangan R</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks topologi pada garis bilangan r secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel basis pada beberapa topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan topologi baku, Sorgenfrey R_l, diskrit, indiskrit, dan sinar atas pada R dalam satu tabel komparasi.</p>
  <h4>Poin bahasan</h4>
  <p>Basis masing-masing topologi; Status Hausdorff dan metrizabilitas; Relasi kehalusan antar-kolom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai kehalusan pada R: τ_ind ⊂ τ_R ⊂ τ_l ⊂ τ_disc; selain itu τ_R ⊂ τ_K (topologi K) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca basis pada kolom kedua. 2. Bandingkan apakah setiap anggota basis kiri merupakan gabungan anggota basis kanan. 3. Tandai status Hausdorff dan metrizabilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R, τ_K memiliki basis selang (a, b) ditambah (a, b) \ K dengan K = {1/n : n ∈ N}. Himpunan K tertutup di τ_K sehingga R \ K terbuka di τ_K namun tidak di τ_R. Latihan: tambahkan baris topologi kofinit τ_cf pada R ke dalam perbandingan kehalusan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh topologi kofinit dan kolom ditunda ke Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat saat mengerjakan latihan Bab 13–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan τ_K dan τ_l dalam hubungan inklusi padahal keduanya tidak sebanding.</p>
  </details>
  <details>
  <summary><h3>B. Matriks topologi pada bidang R²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks topologi pada bidang r² secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel basis pada beberapa topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan cakram terbuka, persegi terbuka, garis vertikal terbuka, dan bidang Sorgenfrey R_l × R_l.</p>
  <h4>Poin bahasan</h4>
  <p>B_cakram vs B_persegi (topologi sama); Pita vertikal dan horizontal (subbasis); Sorgenfrey R_l²: basis [a, b) × [c, d).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R², B_cakram = {B₂(x, r)} dan B_persegi = {(a, b) × (c, d)} membangun τ_R² yang identik, sedangkan B_vert = {{a} × (b, c)} membangun topologi yang lebih halus dari τ_R² (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa penyertaan satu bentuk di dalam bentuk lain. 2. Hitung irisan dua anggota bentuk tersebut. 3. Tentukan apakah bentuk itu basis atau hanya subbasis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koleksi semua cakram yang TIDAK memuat titik asal tetap bukan basis (gagal B1 di (0, 0)), namun menambahkan {(0, 0)} menjadikannya basis. Latihan: bandingkan topologi yang dibangun oleh B_vert dengan topologi produk R_disc × R_baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori topologi produk lengkap dipelajari di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kerancuan antara basis dan subbasis pada dimensi lebih tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira garis vertikal terbuka menghasilkan topologi yang lebih kasar daripada R² baku.</p>
  </details>
  <details>
  <summary><h3>C. Matriks topologi pada himpunan hingga kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas matriks topologi pada himpunan hingga kecil secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel basis pada beberapa topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum keluarga topologi penting pada X = {1, 2, 3} beserta ukuran |τ|, basis minimal, dan subbasis minimal.</p>
  <h4>Poin bahasan</h4>
  <p>Indiskrit (|τ|=2); Sierpiński diperluas (|τ|=3); Rantai penuh (|τ|=4); Diskrit (|τ|=8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap topologi pada himpunan hingga X, setiap titik x ∈ X memiliki lingkungan terbuka terkecil U_x = ⋂{U ∈ τ : x ∈ U}, dan koleksi {U_x : x ∈ X} selalu membentuk basis (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk setiap x ∈ X, iriskan semua U ∈ τ yang memuat x. 2. Kumpulkan seluruh U_x tanpa duplikat. 3. Hasilnya adalah basis minimal unik bagi τ pada X hingga!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada τ = {∅, {2}, {1, 2}, {2, 3}, {1, 2, 3}}, diperoleh U₁ = {1, 2}, U₂ = {2}, U₃ = {2, 3}, sehingga basis minimalnya adalah {{1, 2}, {2}, {2, 3}}. Latihan: hitung {U_x} untuk τ = {∅, {1}, {2, 3}, {1, 2, 3}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Eksistensi U_x sebagai himpunan terbuka tidak dijamin pada ruang tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan alat praktis tercepat untuk studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap irisan tak hingga himpunan terbuka selalu terbuka seperti pada himpunan hingga.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan basis vs subbasis untuk konstruksi utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas perbandingan basis vs subbasis untuk konstruksi utama secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel basis pada beberapa topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan pasangan (subbasis, basis hasil irisan hingga) di lima konstruksi klasik topologi.</p>
  <h4>Poin bahasan</h4>
  <p>R baku: sinar → selang terbuka; R² baku: pita → persegi panjang terbuka; Topologi supremum: τ₁ ∪ τ₂ → {U ∩ V}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pasangan (S, B_S) memenuhi τ(S) = τ(B_S) dengan B_S tertutup terhadap irisan hingga (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca kolom subbasis. 2. Ambil irisan 2 atau lebih anggota subbasis untuk memperoleh kolom basis. 3. Verifikasi tak ada himpunan baru saat mengiriskan lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk topologi supremum τ₁ ∨ τ₂ di {1, 2, 3}, subbasisnya τ₁ ∪ τ₂ dan basisnya {U ∩ V : U ∈ τ₁, V ∈ τ₂}. Latihan: buat baris serupa untuk topologi hasil gabungan tiga topologi τ₁, τ₂, τ₃.</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi lemah pada analisis fungsional hanya disebutkan sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 8–9 menuju aplikasi lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan elemen gabungan pada kolom subbasis alih-alih irisan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan status keterhitung-kedua (second-countable)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ringkasan status keterhitung-kedua (second-countable) secara presisi dan operasional sesuai ruang lingkup Bab 11: Tabel basis pada beberapa topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menandai mana topologi pada tabel di atas yang memiliki basis terhitung dan mana yang tidak.</p>
  <h4>Poin bahasan</h4>
  <p>R baku dan Rⁿ: second-countable; R_l (Sorgenfrey): TIDAK second-countable; R_disc: TIDAK second-countable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi Sorgenfrey R_l tidak memiliki basis terhitung: setiap basis B bagi R_l wajib memuat himpunan dengan titik minimum x untuk setiap x ∈ R, sehingga |B| ≥ |R| = c (Munkres, 2000, Bab 4, §30).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah kita dapat membangun basis dari titik-titik Q. 2. Jika setiap x ∈ R menuntut anggota basis berbeda yang berawal di x, simpulkan basis tak terhitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Basis selang rasional {(p, q) : p, q ∈ Q, p &lt; q} untuk R baku berukuran terhitung (ℵ₀). Sebaliknya setiap basis R_l wajib tak terhitung. Latihan: jelaskan mengapa setiap topologi pada himpunan hingga selalu second-countable.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti kardinalitas lengkap menggunakan argumen injeksi dari R ke B.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa sifat global lebih halus daripada sifat lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira basis {[p, q) : p, q ∈ Q} membangun seluruh topologi Sorgenfrey R_l.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum ruang topologi</h2></summary>
<p><strong>Catatan:</strong> Menganalisis lima jenis miskonsepsi paling sering terjadi saat bekerja dengan aksioma topologi, perbandingan kehalusan, basis, dan subbasis.</p>
  <details>
  <summary><h3>A. Salah kaprah antara terbuka dan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas salah kaprah antara terbuka dan tertutup secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membongkar mitos bahwa setiap himpunan bagian harus bersifat terbuka atau tertutup, dan tidak boleh keduanya.</p>
  <h4>Poin bahasan</h4>
  <p>Klopen: terbuka sekaligus tertutup; Tidak terbuka dan tidak tertutup sekaligus: misal [0, 1) di R baku; Uji dua kali: cek A ∈ τ dan X \ A ∈ τ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang topologi (X, τ), status terbuka dan tertutup tidak saling meniadakan dan tidak saling melengkapi secara partisi (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk mengetahui apakah A terbuka, cek A ∈ τ. 2. Untuk mengetahui apakah A tertutup, cek X \ A ∈ τ. 3. Terima keempat kemungkinan: (ya, ya), (ya, tidak), (tidak, ya), (tidak, tidak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R baku: ∅ dan R klopen; (0, 1) hanya terbuka; [0, 1] hanya tertutup; [0, 1) maupun Q tidak terbuka dan tidak tertutup! Latihan: klasifikasikan setiap anggota P({1, 2}) pada ruang Sierpiński {∅, {1}, {1, 2}} ke dalam empat kategori ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada sifat terhubung tanpa memeriksa klopen non-trivial.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan dasar di seluruh bab latihan (Bab 13–15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'A tidak terbuka berarti A tertutup'.</p>
  </details>
  <details>
  <summary><h3>B. Mengira gabungan dua topologi selalu topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mengira gabungan dua topologi selalu topologi secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara konkret mengapa τ₁ ∪ τ₂ biasanya gagal memenuhi (O2) atau (O3) meskipun masing-masing sah.</p>
  <h4>Poin bahasan</h4>
  <p>Irisan τ₁ ∩ τ₂ selalu topologi; Gabungan τ₁ ∪ τ₂ sering gagal; Perbaikan: bangun τ₁ ∨ τ₂.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada X = {a, b, c}, τ₁ = {∅, {a}, X} dan τ₂ = {∅, {b}, X} adalah topologi, tetapi τ₁ ∪ τ₂ = {∅, {a}, {b}, X} gagal (O2) karena {a} ∪ {b} = {a, b} ∉ τ₁ ∪ τ₂ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk himpunan τ₁ ∪ τ₂. 2. Pilih U ∈ τ₁ dan V ∈ τ₂ yang bukan subhimpunan satu sama lain. 3. Uji apakah U ∪ V dan U ∩ V ada di τ₁ ∪ τ₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh gagal lain pada X = {a, b, c}: τ₁ = {∅, {a, b}, X} dan τ₂ = {∅, {b, c}, X}; gabungannya gagal (O3) karena {a, b} ∩ {b, c} = {b} hilang. Latihan: sebutkan syarat kapan τ₁ ∪ τ₂ kebetulan menjadi topologi (petunjuk: sebanding!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya jika τ₁ ⊆ τ₂ atau τ₂ ⊆ τ₁ maka τ₁ ∪ τ₂ otomatis topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali hasil Bab 4 sebelum soal latihan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan τ₁ ∪ τ₂ selalu sah berdasarkan bukti pada |X| = 2.</p>
  </details>
  <details>
  <summary><h3>C. Mengira irisan dua anggota basis harus satu anggota basis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mengira irisan dua anggota basis harus satu anggota basis secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meluruskan rumusan (B2) agar tidak tertukar dengan syarat penutupan irisan aljabar yang terlalu ketat.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat benar: ∀x ∈ B₁ ∩ B₂, ∃B₃ ∈ B : x ∈ B₃ ⊆ B₁ ∩ B₂; Syarat salah: B₁ ∩ B₂ ∈ B; Contoh cakram terbuka di R².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Irisan dua cakram terbuka di R² yang saling berpotongan berbentuk lensa (bukan cakram!), tetapi koleksi semua cakram terbuka tetap merupakan basis sah (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung B₁ ∩ B₂. 2. Bila B₁ ∩ B₂ ∈ B, (B2) otomatis lulus. 3. Bila B₁ ∩ B₂ ∉ B, jangan langsung tolak! Cek apakah setiap titik x ∈ B₁ ∩ B₂ dapat dibungkus B₃ ∈ B di dalam irisan itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bola terbuka pada metrik Euclidean tidak tertutup terhadap irisan, sedangkan persegi panjang terbuka {(a, b) × (c, d)} kebetulan tertutup terhadap irisan. Keduanya membangun topologi baku R² yang sama. Latihan: beri contoh basis di R yang tidak tertutup terhadap irisan dua anggotanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika B tertutup terhadap irisan, maka syarat (B2) terpenuhi dengan memilih B₃ = B₁ ∩ B₂.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kesalahan paling sering saat mengerjakan Bab 6 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak koleksi bola terbuka Euclidean sebagai basis hanya karena irisan dua bola bukan bola.</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan basis topologi dengan subbasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas menyamakan basis topologi dengan subbasis secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan akibat keliru bila seseorang langsung mengambil gabungan dari anggota subbasis tanpa langkah irisan hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Subbasis butuh 2 langkah: ⋂ hingga lalu ⋃ sembarang; Basis cukup 1 langkah: ⋃ sembarang; Contoh sinar di R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kita langsung mengambil gabungan dari sinar S = {(−∞, b), (a, ∞)} di R tanpa mengiriskannya terlebih dahulu, kita tidak pernah memperoleh selang berbatas (0, 1) (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanyakan: apakah keluarga ini sudah memenuhi (B2)? 2. Jika belum, wajib lakukan irisan hingga terlebih dahulu. 3. Baru lakukan gabungan sembarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, gabungan dua sinar (0, ∞) ∪ (−∞, 2) = R, bukan (0, 2); untuk mendapatkan (0, 2) wajib digunakan irisan (0, ∞) ∩ (−∞, 2). Latihan: lakukan pemeriksaan serupa untuk S = {{1, 2}, {2, 3}} pada X = {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah fakta bahwa setiap basis juga merupakan subbasis.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemisahan peran Bab 5–7 dengan Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinar (−∞, b) dan (a, ∞) membentuk basis bagi R baku.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan membaca arah kehalusan dan kekontinuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kesalahan membaca arah kehalusan dan kekontinuan secara presisi dan operasional sesuai ruang lingkup Bab 12: Kesalahan umum ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki kebingungan istilah 'lebih kuat/lebih halus' vs 'lebih lemah/lebih kasar' dalam kaitannya dengan kekontinuan.</p>
  <h4>Poin bahasan</h4>
  <p>Halus = lebih banyak himpunan terbuka; Domain halus ⇒ lebih mudah kontinu; Kodomain halus ⇒ lebih sulit kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk τ₁ ⊂ τ₂ pada X, identitas id : (X, τ₂) → (X, τ₁) kontinu, sedangkan id : (X, τ₁) → (X, τ₂) tidak kontinu (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan substitusi mental 'lebih halus = lebih banyak terbuka'. 2. Cek definisi prapeta f⁻¹(V) ∈ τ_X. 3. Pastikan τ_X cukup besar atau τ_Y cukup kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi konstan selalu kontinu pada semua pasangan topologi, sedangkan fungsi identitas id : (R, τ_R) → (R, τ_l) gagal kontinu karena id⁻¹([0, 1)) = [0, 1) ∉ τ_R. Latihan: periksa kekontinuan id : (R, τ_l) → (R, τ_R).</p>
  <h4>Batas Cakupan</h4>
  <p>Perlu dicatat bahwa sebagian buku analisis fungsional memakai istilah 'lebih kuat' dengan konsistensi sama: lebih banyak terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan tanda inklusi di seluruh latihan Bab 13–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis τ_ind lebih halus dari τ_disc karena 'lebih sedikit hambatan'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan aksioma</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan terstruktur untuk menguji ketepatan penerapan aksioma (O1), (O2), dan (O3), dualitas tertutup, serta perbandingan kehalusan.</p>
  <details>
  <summary><h3>A. Latihan identifikasi topologi pada himpunan hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan identifikasi topologi pada himpunan hingga secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan aksioma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Paket soal menentukan mana keluarga subhimpunan pada X = {a, b, c, d} yang sah dan mana yang gagal beserta aksioma pelanggarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Uji (O1), (O2), (O3); Sebutkan saksi kegagalan eksplisit; Perbaiki keluarga yang gagal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah klaim 'bukan topologi' sah hanya bila disertai saksi konkret (misal A, B ∈ K tetapi A ∩ B ∉ K) (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ∅ dan X. 2. Cek seluruh gabungan pasangan yang saling tak inklusif. 3. Cek seluruh irisan pasangan yang saling tak inklusif. 4. Tuliskan kesimpulan dan saksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal: uji K₁ = {∅, {a}, {b, c}, {a, b, c}, {a, b, c, d}} dan K₂ = {∅, {a, b}, {b, c}, {a, b, c}, {a, b, c, d}} pada X = {a, b, c, d}. K₁ sah; K₂ gagal (O3) karena {a, b} ∩ {b, c} = {b} ∉ K₂. Latihan: tambahkan {b} ke K₂ dan uji ulang apakah sudah menjadi topologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan daftar anggota eksplisit untuk menjaga keterbacaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung protokol Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'gagal aksioma' tanpa menyebutkan aksioma mana dan himpunan saksi mana.</p>
  </details>
  <details>
  <summary><h3>B. Latihan topologi pada himpunan tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan topologi pada himpunan tak hingga secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan aksioma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Paket soal menguji apakah koleksi berbasis kardinalitas, keterbatasan, atau syarat titik tertentu di Z atau R membentuk topologi.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi kofinit (komplemen hingga) + ∅; Keluarga komplemen terhitung (kokountabel) + ∅; Keluarga semua himpunan hingga + X (gagal O2!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan tak hingga X, koleksi τ_cf = {∅} ∪ {U ⊆ X : X \ U hingga} adalah topologi sah (kofinit), sedangkan {X} ∪ {U ⊆ X : U hingga} gagal (O2) karena gabungan tak hingga himpunan hingga bisa tak hingga (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek ∅ dan X. 2. Gunakan hukum De Morgan X \ (⋃ U_α) = ⋂ (X \ U_α) untuk menguji (O2). 3. Gunakan X \ (⋂_{i=1}^n U_i) = ⋃_{i=1}^n (X \ U_i) untuk menguji (O3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, U = ⋃_{n=1}^∞ {n} = N tidak hingga dan bukan R, sehingga koleksi {R} ∪ {A hingga} gagal (O2). Latihan: buktikan bahwa keluarga τ_cc = {∅} ∪ {U ⊆ R : R \ U terhitung} adalah topologi pada R (topologi kokountabel).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat lanjut kofinit dan kolom dibahas menyeluruh di Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih transisi pembuktian dari kasus hingga ke kasus tak hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan dua himpunan berkardinalitas hingga bisa menjadi tak hingga.</p>
  </details>
  <details>
  <summary><h3>C. Latihan dualitas himpunan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan dualitas himpunan tertutup secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan aksioma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah keluarga terbuka menjadi keluarga tertutup dan membuktikan keabsahan langsung melalui aksioma tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung τᶜ; Menguji irisan sembarang tertutup; Menguji gabungan hingga tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga C = {∅, R} ∪ {[a, b] : a ≤ b} gagal menjadi keluarga tertutup di R karena ⋃_{n=1}^∞ [0, 1] masih tertutup, tetapi [0, 1] ∪ [2, 3] bukan satu selang tertutup! (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek ∅, X ∈ C. 2. Uji gabungan dua himpunan tertutup A ∪ B ∈ C. 3. Uji irisan koleksi sembarang ⋂ F_α ∈ C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan τ = {∅, {1}, {2, 3}, {1, 2, 3}}, maka τᶜ = {{1, 2, 3}, {2, 3}, {1}, ∅} = τ (setiap anggota klopen!). Latihan: cari τᶜ untuk τ = {∅, {1}, {1, 2}, {1, 2, 3}} dan tandai anggota klopennya.</p>
  <h4>Batas Cakupan</h4>
  <p>Komplemen selalu dihitung terhadap himpunan dasar X.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan topologi khusus di Buku 07.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa himpunan klopen muncul di kedua daftar τ dan τᶜ.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membandingkan kehalusan tiga topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan membandingkan kehalusan tiga topologi secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan aksioma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun diagram Hasse untuk beberapa topologi pada X dan mengidentifikasi mana yang sebanding serta mana yang tak sebanding.</p>
  <h4>Poin bahasan</h4>
  <p>Uji inklusi dua arah; Cari supremum dan infimum; Sajikan diagram inklusi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga topologi τ₁, τ₂, τ₃ pada X, terdapat maksimal 3 pasangan uji inklusi: (τ₁, τ₂), (τ₁, τ₃), dan (τ₂, τ₃) (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan ukuran |τ| terlebih dahulu (bila |τ₁| > |τ₂|, maka τ₁ tidak mungkin subset τ₂). 2. Cek keanggotaan tiap himpunan τ kecil di τ besar. 3. Hitung τ_i ∩ τ_j dan τ_i ∨ τ_j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, bandingkan τ_cf (kofinit), τ_R (baku), dan τ_l (Sorgenfrey). Hasil: τ_cf ⊂ τ_R ⊂ τ_l! Mengapa τ_cf ⊂ τ_R? Karena setiap himpunan hingga tertutup di R baku, sehingga komplemennya terbuka di R baku. Latihan: di manakah posisi τ_cc (kokountabel) relatif terhadap τ_cf dan τ_R?</p>
  <h4>Batas Cakupan</h4>
  <p>Jawab: τ_cf ⊂ τ_cc, namun τ_cc dan τ_R tidak sebanding!</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dengan keluarga topologi tak hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira τ_cc ⊂ τ_R karena terhitung 'kecil' (padahal R \ Q tidak terbuka di R baku!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan melengkapi kandidat gagal menjadi topologi terkecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan melengkapi kandidat gagal menjadi topologi terkecil secara presisi dan operasional sesuai ruang lingkup Bab 13: Latihan aksioma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Diberikan K ⊆ P(X) yang gagal aksioma, hitung topologi terkecil τ(K) yang memuat K.</p>
  <h4>Poin bahasan</h4>
  <p>Tambahkan ∅ dan X; Tutup terhadap irisan pasangan; Tutup terhadap gabungan sembarang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi terkecil yang memuat K adalah tepat topologi hasil bangun subbasis τ(K) dari Bab 9 (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan ∅ dan X. 2. Hitung seluruh irisan hingga. 3. Hitung seluruh gabungan hingga (untuk X hingga). 4. Verifikasi ketiga aksioma pada hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari K = {{1, 2}, {2, 3}} pada X = {1, 2, 3}, tambahkan ∅, X, irisan {2}, menghasilkan τ(K) = {∅, {2}, {1, 2}, {2, 3}, {1, 2, 3}}. Latihan: tentukan topologi terkecil pada X = {1, 2, 3, 4} yang memuat {{1, 2}, {2, 3}, {3, 4}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat berguna untuk melatih intuisi subbasis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan jembatan dari Bab 13 ke Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti sebelum menutup terhadap gabungan setelah menambahkan irisan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan basis</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan khusus menguji syarat basis (B1)–(B2), membandingkan kesetaraan dua basis, membangun basis dari subbasis, dan menguji kekontinuan lewat subbasis.</p>
  <details>
  <summary><h3>A. Latihan uji (B1) dan (B2) pada keluarga geometri dan selang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan uji (b1) dan (b2) pada keluarga geometri dan selang secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah keluarga diberikan memenuhi kedua syarat basis dan menyusun bukti atau contoh penyangkalnya.</p>
  <h4>Poin bahasan</h4>
  <p>Selang terbuka dengan ujung rasional; Cakram berpusat di titik rasional; Selang (a, b) dengan panjang ≥ 1 (gagal!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga B = {(a, b) ⊆ R : b − a ≥ 1} gagal (B2) karena (0, 2) ∩ (1.5, 3.5) = (1.5, 2) berpanjang 0.5 &lt; 1, tidak memuat anggota B mana pun (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji cakupan seluruh ruang. 2. Buat dua anggota saling tumpang tindih dengan irisan sekecil mungkin. 3. Cek apakah masih ada anggota B yang muat di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keluarga persegi panjang terbuka dengan keempat sudut berkoordinat rasional adalah basis bagi R² baku karena Q padat di R. Latihan: periksa apakah koleksi semua selang (a, b) dengan panjang tepat 1 membentuk basis di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Semua contoh menggunakan ruang Euklidean standar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengasah kepekaan terhadap syarat batas '≥ c' pada konstruksi basis (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat b − a ≥ 1 masih lolos karena selang dapat digeser.</p>
  </details>
  <details>
  <summary><h3>B. Latihan membuktikan dua basis menghasilkan topologi sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan membuktikan dua basis menghasilkan topologi sama secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Lemma Perbandingan Basis Bab 5 pada pasangan basis berbeda di R dan R².</p>
  <h4>Poin bahasan</h4>
  <p>τ(B₁) ⊆ τ(B₂) dan τ(B₂) ⊆ τ(B₁); Pemilihan jari-jari eksplisit; Kasus tidak sama (inklusi ketat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R², basis belah ketupat terbuka (bola metrik taksi d₁) dan basis persegi terbuka (bola d_∞) menghasilkan topologi baku sama karena setiap belah ketupat memuat persegi dan sebaliknya (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih titik x di dalam anggota B₁. 2. Hitung jarak minimum x ke batas B₁. 3. Gunakan nilai itu untuk menentukan ukuran B₂ yang termuat di B₁. 4. Balik arah pembuktian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk R, buktikan basis B₁ = {(a, b) : a &lt; b} dan B₂ = {(x − 1/n, x + 1/n) : x ∈ R, n ∈ N} membangun topologi sama. Di setiap x ∈ (a, b), pilih n > 1/min(x − a, b − x). Latihan: lakukan hal serupa untuk basis cakram terbuka vs persegi terbuka di R².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian harus memuat rumus ukuran eksplisit, bukan hanya gambar sketsa.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan erat dengan pembuktian ekuivalensi metrik Buku 05.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menunjukkan B₂ ⊆ B₁ untuk membuktikan kesamaan (padahal kedua basis bisa tidak ada yang menjadi subset lainnya!).</p>
  </details>
  <details>
  <summary><h3>C. Latihan menghitung basis dari subbasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan menghitung basis dari subbasis secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan algoritma irisan hingga pada himpunan hingga maupun ruang R².</p>
  <h4>Poin bahasan</h4>
  <p>Subbasis himpunan hingga; Subbasis garis/pita pada R²; Subbasis sinar terbuka pada R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika S adalah koleksi semua himpunan berunsur dua {{x, y} : x ≠ y} pada X = {1, 2, 3, 4}, maka irisan pasangan seperti {1, 2} ∩ {1, 3} = {1} menghasilkan seluruh titik tunggal, sehingga τ(S) = τ_disc (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan S. 2. Hitung semua irisan 2 elemen. 3. Cek apakah irisan 3 elemen memunculkan elemen baru. 4. Ambil gabungan seluruhnya bila ditanya τ(S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2, 3, 4}, jika S = {{1, 2, 3}, {2, 3, 4}}, maka irisan pasangan adalah {2, 3}. Basis B_S = {X, {1, 2, 3}, {2, 3, 4}, {2, 3}}. Gabungannya tidak menambah elemen baru, sehingga τ(S) memiliki tepat 5 anggota (termasuk ∅). Latihan: hitung B_S dan τ(S) jika S ditambah {1, 4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan notasi himpunan yang konsisten dan terurut.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan operasional langsung dari Bab 8 dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan X (irisan kosong) atau ∅ (gabungan kosong).</p>
  </details>
  <details>
  <summary><h3>D. Latihan menggunakan subbasis untuk uji kekontinuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan menggunakan subbasis untuk uji kekontinuan secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kekontinuan atau ketidakontinuan fungsi f : (X, τ_X) → (Y, τ_Y) hanya dengan menghitung prapeta anggota subbasis.</p>
  <h4>Poin bahasan</h4>
  <p>f⁻¹(S) ∈ τ_X untuk S ∈ S_Y; Kasus gagal pada satu anggota S; Efisiensi untuk fungsi potong-sambung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x) = x + c dari R ke R, prapeta sinar f⁻¹((a, ∞)) = (a − c, ∞) dan f⁻¹((−∞, b)) = (−∞, b − c) keduanya terbuka di R baku maupun di R_l (Munkres, 2000, Bab 2, §18).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih subbasis paling sederhana bagi kodomain Y. 2. Hitung f⁻¹(S) untuk setiap jenis anggota S ∈ S_Y. 3. Periksa keterbukaannya di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji f(x) = −x dari R_l (Sorgenfrey) ke R_l: ambil anggota basis [0, 1); prapetanya f⁻¹([0, 1)) = (−1, 0], yang BUKAN himpunan terbuka di R_l (titik 0 tidak punya lingkungan [0, ε) ⊆ (−1, 0])! Jadi f(x) = −x TIDAK kontinu di R_l! Latihan: periksa kekontinuan f(x) = −x dari R_l ke R baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan definisi prapeta murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan praktis subbasis dan topologi Sorgenfrey.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi linear f(x) = −x selalu kontinu pada semua topologi di R.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mencari basis minimal dari topologi yang diketahui</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas latihan mencari basis minimal dari topologi yang diketahui secara presisi dan operasional sesuai ruang lingkup Bab 14: Latihan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan lemma lingkungan terbuka terkecil U_x pada himpunan hingga untuk menemukan basis minimal secara unik.</p>
  <h4>Poin bahasan</h4>
  <p>U_x = ⋂ {U ∈ τ : x ∈ U}; Koleksi B_min = {U_x : x ∈ X}; Pengecekan non-redundansi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap topologi pada himpunan hingga X, koleksi {U_x : x ∈ X} adalah basis minimal sekaligus irisan dari seluruh basis yang ada bagi τ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk tiap elemen x ∈ X, daftar semua U ∈ τ yang mengandung x. 2. Hitung irisannya → U_x. 3. Kumpulkan himpunan unik {U_x}. 4. Verifikasi setiap U ∈ τ adalah gabungan dari beberapa U_x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan X = {a, b, c, d} dan τ = {∅, {a}, {a, b}, {a, c}, {a, b, c}, X}: diperoleh U_a = {a}, U_b = {a, b}, U_c = {a, c}, U_d = X. Jadi B_min = {{a}, {a, b}, {a, c}, X}. Latihan: buktikan bahwa {a, b, c} tidak masuk B_min karena {a, b, c} = U_b ∪ U_c.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pasti untuk X hingga; ruang tak hingga memerlukan analisis terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Peralatan hitung langsung untuk studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung U_x tanpa memeriksa irisan semua himpunan yang memuat x.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita memilih keluarga terbuka</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan persoalan nyata — hak akses, kategori hierarkis, rentang waktu, dan sensor wilayah — menjadi struktur keluarga terbuka, basis, atau subbasis.</p>
  <details>
  <summary><h3>A. Sistem izin akses bertingkat sebagai topologi rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas sistem izin akses bertingkat sebagai topologi rantai secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita memilih keluarga terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan himpunan modul yang dapat diakses oleh peran pengguna bertingkat (tamu ⊂ anggota ⊂ editor ⊂ admin) sebagai topologi rantai.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan modul X; Peran sebagai himpunan terbuka; Gabungan hak akses tetap sah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kumpulan izin akses berjenjang L₀ = ∅ ⊂ L₁ ⊂ L₂ ⊂ ... ⊂ L_k = X selalu membentuk topologi rantai pada X (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi himpunan dasar modul X. 2. Tetapkan paket izin tiap peran sebagai subset X. 3. Cek apakah gabungan atau irisan dua paket izin selalu menghasilkan paket yang valid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misal X = {baca, komentar, tulis, hapus}. Peran tamu = {baca}, penulis = {baca, komentar, tulis}, admin = X. Jika ditambahkan peran moderator = {baca, komentar, hapus}, maka gabungan penulis ∪ moderator = X (valid), namun irisan keduanya = {baca, komentar} harus ditambahkan sebagai peran terbuka baru agar membentuk topologi! Latihan: cari peran minimal yang harus ditambahkan pada contoh ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan ini merupakan analogi struktural untuk melatih pemahaman aksioma, bukan sistem keamanan komputer penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aksioma Bab 2 dengan masalah desain sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan kombinasi peran baru tanpa memeriksa apakah irisannya terdefinisi.</p>
  </details>
  <details>
  <summary><h3>B. Rentang jadwal waktu dan toleransi sebagai basis selang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas rentang jadwal waktu dan toleransi sebagai basis selang secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita memilih keluarga terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan sensor batas keterlambatan atau rentang suhu mesin menggunakan basis selang (a, b) atau [a, b).</p>
  <h4>Poin bahasan</h4>
  <p>Sensor toleransi terbuka (a, b); Interval mulai-inklusif [a, b); Konsistensi irisan dua jendela waktu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua aturan jendela waktu [t₁, t₂) dan [t₃, t₄) berlaku bersamaan, daerah irisan yang memenuhi keduanya tetap berformat [max(t₁, t₃), min(t₂, t₄)) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan setiap aturan rentang sebagai selang pada R. 2. Periksa apakah ujung tertutup atau terbuka sesuai logika aturan. 3. Uji apakah gabungan/irisan dua aturan masih masuk dalam sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin mencatat status normal pada jam buka [08.00, 12.00) dan sesi siang [11.00, 17.00). Irisannya [11.00, 12.00) kembali bertipe [a, b), sesuai basis Sorgenfrey! Latihan: jelaskan masalah desain jika aturan menggunakan [08.00, 12.00] dan [12.00, 17.00] yang beririsan tepat di titik 12.00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan seluruh analisis deret waktu tercakup di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi konkret basis Sorgenfrey vs selang tertutup Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi titik batas saat menggabungkan dua jendela operasional.</p>
  </details>
  <details>
  <summary><h3>C. Cakupan wilayah pemancar sinyal sebagai basis lingkaran terbuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas cakupan wilayah pemancar sinyal sebagai basis lingkaran terbuka secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita memilih keluarga terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan daerah penerimaan sinyal dari stasiun radio/Wi-Fi sebagai bola terbuka B_d(p, r) pada R².</p>
  <h4>Poin bahasan</h4>
  <p>Daerah aktif di dalam radius ketat d(x, p) &lt; r; Titik di luar batas vs tepat di batas; Daerah tumpang tindih dua pemancar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan wilayah jangkauan beberapa pemancar B(p_i, r_i) selalu berupa himpunan terbuka pada R² baku (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan titik p dan jari-jari efektif r. 2. Nyatakan jangkauan total sebagai gabungan cakram terbuka. 3. Periksa titik x di daerah tumpang tindih untuk memastikan ia punya radius aman positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua menara Wi-Fi berada di (0, 0) dan (4, 0) dengan radius efektif masing-masing 3 meter. Titik penerima (2, 0) berada di irisan kedua jangkauan dengan jarak aman minimum 3 − 2 = 1 meter. Latihan: hitung apakah titik (2, 2.5) masih tercakup oleh salah satu menara.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengabaikan redaman sinyal atau halangan fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang metrik (Buku 05) ke sifat terbuka dan basis (Bab 5–7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap irisan dua cakram jangkauan wajib berbentuk lingkaran.</p>
  </details>
  <details>
  <summary><h3>D. Filter pencarian produk multi-atribut sebagai subbasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas filter pencarian produk multi-atribut sebagai subbasis secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita memilih keluarga terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan filter satu-atribut (misal 'harga &lt; 100 ribu' atau 'warna = biru') sebagai subbasis S, dan query AND sebagai basis irisan hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Satu filter atribut = anggota subbasis S; Operator AND = irisan hingga S₁ ∩ S₂; Operator OR = gabungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap query kombinasi logika DNF (gabungan dari irisan hingga filter dasar) tepat berada di dalam topologi τ(S) yang dibangun oleh subbasis filter S (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan seluruh filter atomik sebagai S. 2. Terjemahkan filter AND sebagai irisan untuk memperoleh basis B_S. 3. Terjemahkan filter OR sebagai gabungan untuk memperoleh seluruh τ(S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada katalog 4 barang X = {1, 2, 3, 4}, misal filter 'murah' = {1, 2}, filter 'lokal' = {2, 3}, dan filter 'baru' = {3, 4}. Filter 'murah AND lokal' = {2} ada di basis; query '(murah AND lokal) OR baru' = {2, 3, 4} ada di τ(S). Latihan: bisakah kita memisahkan barang {1} hanya dengan menggunakan query AND/OR dari tiga filter ini?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup operasi NOT (komplemen), karena komplemen akan membentuk aljabar Boolean/σ-aljabar, bukan sekadar topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan intuitif antara topologi (gabungan + irisan hingga) dan aljabar himpunan (ditambah komplemen).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira negasi 'BUKAN murah' otomatis tetap berada di dalam τ(S).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria memilih model keluarga terbuka yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kriteria memilih model keluarga terbuka yang tepat secara presisi dan operasional sesuai ruang lingkup Bab 15: Soal cerita memilih keluarga terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum panduan keputusan saat menerjemahkan masalah nyata ke pilihan: topologi langsung, basis, atau subbasis.</p>
  <h4>Poin bahasan</h4>
  <p>Data sudah tertutup gabungan & irisan → langsung τ; Data berupa selang/bola atomik → basis B; Data berupa kendala terpisah yang di-AND-kan → subbasis S.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan representasi paling ringkas mengurangi beban verifikasi aksioma dari 2^|X| menjadi sekadar parameter generator (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi himpunan objek X. 2. Periksa apa 'aturan atomik' yang paling mudah dideskripsikan. 3. Gunakan uji (B1)–(B2) bila ingin langsung menyebutnya basis; bila gagal, turunkan menjadi subbasis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat memodelkan suhu dan kelembapan bersamaan (ruang R²), aturan 'suhu ∈ (20, 26)' dan 'kelembapan ∈ (40, 60)' paling bersih ditulis sebagai subbasis pita vertikal & horizontal, yang otomatis menghasilkan basis kotak kontrol. Latihan: tentukan representasi terbaik (τ, B, atau S) untuk sistem kategori folder bersarang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan kualitatif tanpa mengklaim topologi selalu menjadi satu-satunya model.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca sebelum masuk ke aspek penaksiran kuantitatif di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan mendaftar seluruh τ pada masalah berdimensi kontinu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir banyak topologi</h2></summary>
<p><strong>Catatan:</strong> Membahas pertumbuhan sangat cepat dari jumlah topologi T(n) pada himpunan n elemen, batas atas/bawah sederhana, serta perbandingan jumlah berlabel vs tidak berlabel.</p>
  <details>
  <summary><h3>A. Barisan jumlah topologi berlabel T(n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas barisan jumlah topologi berlabel t(n) secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir banyak topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan nilai eksak yang diketahui untuk n kecil dan menelaah mengapa tidak ada rumus tertutup sederhana bagi T(n).</p>
  <h4>Poin bahasan</h4>
  <p>T(0)=1, T(1)=1, T(2)=4, T(3)=29, T(4)=355; T(5)=6.942, T(6)=209.527; Rujukan katalog OEIS A000798.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap topologi pada himpunan hingga n elemen berada dalam korespondensi 1-ke-1 dengan relasi preorder (refleksif dan transitif) pada X (Willard, 2004, Bab 2; OEIS A000798).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kandidat awal 2^{2^n − 2}. 2. Bandingkan dengan nilai eksak T(n). 3. Amati betapa cepat rasio T(n) / 2^{2^n − 2} jatuh mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3: kandidat awal 2⁶ = 64, namun T(3) = 29 (45,3%). Untuk n = 4: kandidat awal 2¹⁴ = 16.384, namun T(4) = 355 (hanya 2,17%!). Latihan: hitung persentase topologi sah untuk n = 2 (4/4 = 100%) dan bandingkan dengan n = 3 dan n = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan fokus menurunkan teorema asimptotik Erné-Stege secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan mengapa enumerasi manual hanya realistis sampai n = 3 (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira T(n) dapat dihitung dengan rumus sederhana seperti n! atau 2^n.</p>
  </details>
  <details>
  <summary><h3>B. Batas atas sederhana dan batas bawah eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas batas atas sederhana dan batas bawah eksponensial secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir banyak topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan batas atas dari relasi preorder (2^{n(n-1)}) dan batas bawah dari topologi dengan satu himpunan terbuka sejati (2^n − 1).</p>
  <h4>Poin bahasan</h4>
  <p>Batas atas preorder: T(n) ≤ 2^{n(n−1)}; Batas atas P(X): T(n) ≤ 2^{2^n − 2}; Batas bawah rantai: T(n) ≥ n!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap topologi pada X berkorespondensi dengan preorder (relasi biner refleksif dan transitif), banyaknya topologi tidak dapat melebihi jumlah relasi refleksif yaitu 2^{n(n−1)} (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk batas atas, hitung pilihan ada/tidaknya pasangan (x, y) dengan x ≠ y (ada n(n−1) pasangan). 2. Untuk batas bawah, hitung jumlah rantai maksimal (n!) atau jumlah topologi 3-anggota (2^n − 2) ditambah τ_ind.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4: batas atas P(X) = 16.384; batas atas preorder 2^{4·3} = 4.096 (4x lebih ketat!); nilai eksak = 355. Batas bawah rantai 4! = 24. Latihan: hitung ketiga angka tersebut untuk n = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas atas 2^{n(n−1)} jauh lebih mudah dihitung daripada batas asimptotik modern.</p>
  <h4>Keterkaitan</h4>
  <p>Mengasah intuisi skala kombinatorial bagi himpunan hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas 2^{n²} tanpa mengurangkan n pasangan diagonal (x, x) yang selalu bernilai benar.</p>
  </details>
  <details>
  <summary><h3>C. Topologi berlabel vs kelas homeomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi berlabel vs kelas homeomorfisme secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir banyak topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan jumlah topologi berbeda sebagai subkoleksi P(X) dengan jumlah ruang yang tidak homeomorfik satu sama lain.</p>
  <h4>Poin bahasan</h4>
  <p>Berlabel: T(1)=1, T(2)=4, T(3)=29, T(4)=355; Tak berlabel (homeomorfisme): U(1)=1, U(2)=3, U(3)=9, U(4)=33; Peran permutasi S_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua topologi τ₁ dan τ₂ pada X = {1, ..., n} homeomorfik tepat ketika terdapat permutasi π ∈ S_n yang memetakan τ₁ tepat ke τ₂; oleh sebab itu T(n)/n! ≤ U(n) ≤ T(n) (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran orbit satu kelas di bawah permutasi S_n. 2. Gunakan fakta ukuran orbit selalu membagi n!. 3. Jumlahkan seluruh kelas berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 3, dari T(3) = 29 topologi berlabel hanya terdapat U(3) = 9 kelas homeomorfisme! Contoh: keenam topologi |τ| = 3 terbagi menjadi 2 kelas (ukuran 3: satu titik terbuka {a}; ukuran 3: dua titik terbuka {a, b}). Latihan: periksa batas 29/6 ≤ 9 ≤ 29.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian lengkap ke-9 kelas pada n = 3 dirangkum sebagai studi kasus di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa ruang Sierpiński 'hanya ada satu' meskipun muncul dua kali pada n = 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira U(n) = T(n) / n! secara persis (salah karena simetri, misal τ_disc dan τ_ind punya orbit berukuran 1!).</p>
  </details>
  <details>
  <summary><h3>D. Topologi T₀ pada himpunan hingga dan urutan parsial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi t₀ pada himpunan hingga dan urutan parsial secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir banyak topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan hubungan erat antara topologi T₀ (Kolmogorov) pada X hingga dengan himpunan terurut parsial (poset).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi T₀: ∀x ≠ y, ∃U ∈ τ memuat tepat salah satunya; T₀ pada X hingga ⇔ preorder antisimetris (poset); Jumlah berlabel T₀(3) = 19 dari 29.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan hingga X, topologi yang memenuhi aksioma T₀ berkorespondensi satu-satu dengan relasi urutan parsial (refleksif, antisimetris, transitif) pada X (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk setiap pasangan x ≠ y, cek apakah U_x ≠ U_y. 2. Jika semua U_x berbeda, maka topologi bersifat T₀. 3. Jika ada x ≠ y dengan U_x = U_y, maka bukan T₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 2: dari 4 topologi, 3 bersifat T₀ (diskrit dan dua Sierpiński) dan 1 bukan T₀ (indiskrit). Pada n = 3: dari 29 topologi, 19 bersifat T₀ dan 10 bukan T₀. Latihan: cek apakah τ = {∅, {1}, {2, 3}, {1, 2, 3}} bersifat T₀.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori poset secara penuh dirujuk ke cabang Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan alat klasifikasi utama untuk studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan sifat T₀ dengan T₁ atau Hausdorff (T₂) pada himpunan hingga.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa brute-force enumerasi cepat gagal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas mengapa brute-force enumerasi cepat gagal secara presisi dan operasional sesuai ruang lingkup Bab 16: Menaksir banyak topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung beban komputasi menguji 2^{2^n − 2} kandidat untuk n = 5 dan n = 6, lalu memotivasi pemangkasan berbasis simetri dan basis.</p>
  <h4>Poin bahasan</h4>
  <p>Pertumbuhan ganda-eksponensial 2^{2^n}; Kebutuhan algoritma backtracking / poset; Kapan pendekatan taksiran lebih berguna.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah subkoleksi P(X) yang memuat ∅ dan X untuk n = 5 adalah 2^{32 − 2} = 2³⁰ ≈ 1,07 miliar, sehingga uji naif per kandidat sudah tidak praktis secara manual (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah himpunan bagian sejati tak kosong: 2^n − 2. 2. Pangkatkan dua untuk ruang pencarian naif. 3. Pilih strategi pemangkasan (seperti hanya menguji basis atau preorder) untuk n lebih besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3: 2⁶ = 64 kandidat (mudah dicek komputer/manual). Untuk n = 4: 2¹⁴ = 16.384 (masih cepat bagi komputer). Untuk n = 5: 2³⁰ = 1.073.741.824 kandidat! Latihan: hitung jumlah kandidat naif untuk n = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi bahasa pemrograman spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek kuantitatif sebelum sintesis kehalusan di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penambahan 1 titik hanya melipatgandakan jumlah kandidat dua kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Topologi dan kehalusan</h2></summary>
<p><strong>Catatan:</strong> Menyatukan tema kehalusan (Bab 4), basis (Bab 5–7), subbasis (Bab 8–9), dan metrik (Bab 10) sebagai satu kerangka utuh sebelum studi kasus Bab 18.</p>
  <details>
  <summary><h3>A. Struktur kisi lengkap seluruh topologi pada X</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas struktur kisi lengkap seluruh topologi pada x secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi dan kehalusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum bagaimana himpunan Top(X) yang diurutkan oleh ⊆ membentuk kisi lengkap dengan τ_ind di dasar dan τ_disc di puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen terkecil: τ_ind = {∅, X}; Elemen terbesar: τ_disc = P(X); Infimum ⋂ τ_α dan supremum τ(⋃ τ_α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang himpunan X, (Top(X), ⊆) adalah kisi lengkap dengan infimum ∧_α τ_α = ⋂_α τ_α dan supremum ∨_α τ_α = τ(⋃_α τ_α) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi τ_ind dan τ_disc. 2. Gunakan irisan untuk mencari batas bawah terbesar beberapa topologi. 3. Gunakan hasil bangun subbasis untuk mencari batas atas terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {1, 2}, kisi Top(X) berbentuk wajik (diamond): τ_ind di bawah, dua Sierpiński di tengah (tak sebanding), dan τ_disc di atas. Latihan: gambarkan posisi τ₁ = {∅, {1}, X}, τ₂ = {∅, {1, 2}, X}, dan τ₁ ∨ τ₂ di dalam Top({1, 2, 3}).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema komplementasi kisi Top(X) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh alat Bab 4, 8, dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap supremum dua topologi adalah gabungan himpunan biasa τ₁ ∪ τ₂.</p>
  </details>
  <details>
  <summary><h3>B. Topologi awal (initial) dan akhir (final) sebagai prinsip pemersatu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas topologi awal (initial) dan akhir (final) sebagai prinsip pemersatu secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi dan kehalusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan sekilas bagaimana kehalusan mengatur konstruksi topologi 'paling kasar yang membuat f kontinu' dan 'paling halus yang membuat f kontinu'.</p>
  <h4>Poin bahasan</h4>
  <p>Initial: paling kasar agar keluarga peta f_α : X → Y_α kontinu; Final: paling halus agar keluarga peta g_α : Z_α → X kontinu; Subbasis prapeta ⋃ f_α⁻¹(τ_{Y_α}).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi awal pada X akibat peta f : X → (Y, τ_Y) adalah τ_init = {f⁻¹(V) : V ∈ τ_Y}, yang selalu berupa topologi sah paling kasar agar f kontinu (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk topologi awal, kumpulkan seluruh prapeta himpunan terbuka sebagai subbasis. 2. Untuk topologi akhir, tetapkan U terbuka di X ⇔ g⁻¹(U) terbuka di domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Topologi subruang pada A ⊆ X (yang akan dipelajari di Buku 08) tidak lain adalah topologi awal dari peta inklusi i : A → X! Latihan: periksa apakah {f⁻¹(V) : V ∈ τ_Y} otomatis memenuhi ketiga aksioma topologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh subruang, produk, dan kuosien tetap menjadi milik Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi jembatan konseptual terbaik menuju Buku 08.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar 'paling kasar' dengan 'paling halus' pada definisi topologi awal.</p>
  </details>
  <details>
  <summary><h3>C. Bagaimana perubahan kehalusan mengubah sifat topologis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas bagaimana perubahan kehalusan mengubah sifat topologis secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi dan kehalusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan sifat mana yang awet saat diperhalus (misal Hausdorff) dan mana yang awet saat diperkasar (misal kompak dan terhubung).</p>
  <h4>Poin bahasan</h4>
  <p>Memperhalus (τ₁ ⊆ τ₂): Hausdorff, T₁, T₀ tetap awet; Memperkasar (τ₁ ⊆ τ₂): kompak, terhubung tetap awet; Mengapa keseimbangan diperlukan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (X, τ₁) Hausdorff dan τ₁ ⊆ τ₂, maka (X, τ₂) otomatis Hausdorff (karena lingkungan pemisah U, V masih ada di τ₂!). Sebaliknya jika (X, τ₂) terhubung, maka (X, τ₁) otomatis terhubung (Munkres, 2000, Bab 2–3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanyakan: apakah definisi sifat memakai kuantifikator 'terdapat terbuka' (∃U) atau 'untuk semua terbuka' (∀U)? 2. Sifat ∃U awet saat diperhalus. 3. Sifat ∀U awet saat diperkasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Topologi Sorgenfrey R_l lebih halus dari R baku; karena R baku Hausdorff, R_l pasti Hausdorff! Namun karena [0, 1) klopen di R_l, R_l kehilangan sifat keterhubungan R baku. Latihan: buktikan bahwa jika τ₂ kompak dan τ₁ ⊆ τ₂, maka τ₁ pasti kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti kompak/terhubung lengkap merujuk ke bab lanjut di cabang Topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan aturan emas intuitif dalam analisis kehalusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperhalus topologi membuat ruang semakin 'mudah kompak'.</p>
  </details>
  <details>
  <summary><h3>D. Peran kehalusan dalam uji kekontinuan dengan basis dan subbasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peran kehalusan dalam uji kekontinuan dengan basis dan subbasis secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi dan kehalusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan kriteria 'id kontinu' menjadi inklusi basis/subbasis tanpa harus menulis ulang seluruh τ.</p>
  <h4>Poin bahasan</h4>
  <p>τ(B₁) ⊆ τ(B₂) ⇔ setiap B ∈ B₁ adalah gabungan anggota B₂; τ(S₁) ⊆ τ(S₂) ⇔ S₁ ⊆ τ(S₂).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memverifikasi f : (X, τ(B_X)) → (Y, τ(S_Y)) kontinu, cukup periksa bahwa untuk setiap S ∈ S_Y dan setiap x ∈ f⁻¹(S), terdapat B ∈ B_X dengan x ∈ B ⊆ f⁻¹(S) (Munkres, 2000, Bab 2, §18).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti τ_X dengan basis B_X. 2. Ganti τ_Y dengan subbasis S_Y. 3. Uji kondisi lokal titik-demi-titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk fungsi f(x) = 2x + 1 dari R baku ke R baku, ambil sinar S = (a, ∞); prapetanya f⁻¹(S) = ((a − 1)/2, ∞). Di setiap titik x di dalamnya, terdapat selang terbuka (x − δ, x + δ) ∈ B_X yang termuat di sana. Latihan: tuliskan versi kriteria ini untuk f : (R, τ_l) → (R, τ_R).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterpaduan semua teorema utama Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4, 5, 8, dan 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan subbasis di domain X alih-alih basis (tidak sah untuk bukti lokal!).</p>
  </details>
  <details>
  <summary><h3>E. Peta pengantar menuju Buku 07 dan Buku 08</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas peta pengantar menuju buku 07 dan buku 08 secara presisi dan operasional sesuai ruang lingkup Bab 17: Topologi dan kehalusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana konsep dasar Buku 06 langsung menjadi prasyarat untuk tiga topologi baku (Buku 07) dan konstruksi baru (Buku 08).</p>
  <h4>Poin bahasan</h4>
  <p>Buku 07: diskrit, kolom/particular-point, kofinit, urutan; Buku 08: subruang, produk, kuosien; Keterkaitan konseptual utuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh contoh pada Buku 07 dibangun dengan menentukan basis atau sifat keanggotaan τ, sedangkan seluruh konstruksi Buku 08 bekerja lewat topologi awal/akhir berbasis subbasis (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pemahaman aksioma (Bab 2) dan uji basis/subbasis (Bab 6–9) mantap. 2. Lanjut ke studi kasus penutup Bab 18. 3. Gunakan kerangka yang sama saat mempelajari Buku 07.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Topologi urutan pada R menggunakan subbasis sinar {(−∞, b), (a, ∞)} persis seperti yang dipelajari pada Bab 8. Latihan: tulis satu kalimat perbedaan antara fokus Buku 06 dan Buku 07.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang uraian rinci buku berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian teori Buku 06 secara utuh sebelum studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lompat ke topologi produk di Buku 08 sebelum menguasai konsep subbasis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus keluarga terbuka pada tiga titik</h2></summary>
<p><strong>Catatan:</strong> Studi kasus terpadu yang mengklasifikasikan seluruh 29 topologi berlabel pada X = {1, 2, 3} menjadi 9 kelas homeomorfisme, lengkap dengan basis minimal, sifat T₀/klopen, dan diagram keterhubungan.</p>
  <details>
  <summary><h3>A. Pengaturan ruang sampel X = {1, 2, 3}</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas pengaturan ruang sampel x = {1, 2, 3} secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus keluarga terbuka pada tiga titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan notasi himpunan dasar, seluruh 8 anggota P(X), dan 64 kandidat yang memuat ∅ dan X.</p>
  <h4>Poin bahasan</h4>
  <p>X = {1, 2, 3}, |P(X)| = 8; 64 kandidat memuat ∅ dan X; Verifikasi terprogram: 29 sah, 35 gagal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kandidat sah dikelompokkan berdasarkan ukuran |τ| ∈ {2, 3, 4, 5, 6, 7, 8} dengan total tepat 1 + 6 + 9 + 6 + 6 + 0 + 1 = 29 (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek satu per satu berdasarkan nilai |τ|. 2. Catat tidak adanya topologi berukuran |τ| = 7! 3. Kelompokkan topologi yang sama bentuknya (homeomorfik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa |τ| = 7 mustahil pada X = {1, 2, 3}? Jika 5 dari 6 himpunan bagian sejati masuk τ, maka satu yang hilang — misal {1} atau {1, 2} — pasti bisa dibentuk ulang dari irisan ({1, 2} ∩ {1, 3} = {1}) atau gabungan ({1} ∪ {2} = {1, 2}) himpunan lainnya! Latihan: buktikan kasus ketika yang hilang adalah {3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap perhitungan pada Bab 18 dapat direproduksi secara manual dalam 15 menit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak penerapan seluruh alat Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pasti ada topologi berukuran |τ| = 7 karena 7 berada di antara 6 dan 8.</p>
  </details>
  <details>
  <summary><h3>B. Kelas berukuran kecil: |τ| = 2, 3, dan 4</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kelas berukuran kecil: |τ| = 2, 3, dan 4 secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus keluarga terbuka pada tiga titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan seluruh 1 + 6 + 9 = 16 topologi pertama menjadi kelas homeomorfisme beserta basis minimalnya.</p>
  <h4>Poin bahasan</h4>
  <p>|τ|=2: 1 topologi indiskrit (1 kelas); |τ|=3: 6 topologi (2 kelas: {a} dan {a, b}); |τ|=4: 9 topologi (3 kelas: rantai, dua titik terpisah, {a, b} & {c}).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh 9 topologi berukuran |τ| = 4 terbagi atas: 6 topologi rantai {∅, {a}, {a, b}, X}, 3 topologi berpasangan komplementer {∅, {a}, {b, c}, X}, dan 0 pasangan titik tunggal saja (karena {a} ∪ {b} = {a, b} menuntut |τ| = 5) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung orbit permutasi S₃ pada tiap tipe. 2. Pastikan jumlah orbit = 1 + (3 + 3) + (6 + 3) = 16. 3. Tuliskan basis minimal {U_x} untuk tiap wakil kelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Wakil kelas {∅, {1}, {2, 3}, X} memiliki dua himpunan klopen non-trivial ({1} dan {2, 3}) dan tidak T₀ (karena U₂ = U₃ = {2, 3}). Sebaliknya wakil rantai {∅, {1}, {1, 2}, X} terhubung dan T₀! Latihan: tuliskan keenam topologi rantai pada {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Cek ganda menggunakan U_x untuk memastikan semua 16 benar.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 3 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung {∅, {1}, {2}, X} sebagai topologi berukuran 4 padahal melanggar (O2).</p>
  </details>
  <details>
  <summary><h3>C. Kelas berukuran besar: |τ| = 5, 6, dan 8</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas kelas berukuran besar: |τ| = 5, 6, dan 8 secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus keluarga terbuka pada tiga titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan seluruh 6 + 6 + 1 = 13 topologi sisa dan memeriksa mengapa |τ| = 5 dan |τ| = 6 masing-masing tepat berisi 6 topologi.</p>
  <h4>Poin bahasan</h4>
  <p>|τ|=5: 6 topologi (2 kelas ukuran 3: V-shape dan inverted-V); |τ|=6: 6 topologi (1 kelas ukuran 6: satu titik terisolasi + Sierpiński); |τ|=8: 1 topologi diskrit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi |τ| = 5 berbentuk {∅, {a}, {b}, {a, b}, X} (3 buah) atau {∅, {a}, {a, b}, {a, c}, X} (3 buah). Topologi |τ| = 6 berbentuk {∅, {a}, {b}, {a, b}, {a, c}, X} (6 buah, semuanya homeomorfik sebagai jumlah terpisah {b} ⊔ Sierpiński({a, c})) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kedua kelas |τ|=5 bersifat T₀ (karena semua U_x berbeda). 2. Verifikasi |τ|=6 terputus (memiliki klopen {b} dan {a, c}). 3. Pastikan total seluruh kelas = 1 + 2 + 2 + 2 + 1 + 1 = 9 kelas!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunggu — periksa jumlah: |τ|=2 (1 kelas), |τ|=3 (2 kelas), |τ|=4 (2 kelas: 6 rantai + 3 klopen), |τ|=5 (2 kelas: 3 tipe {a},{b},{a,b} + 3 tipe {a},{a,b},{a,c}), |τ|=6 (1 kelas: 6 buah), |τ|=8 (1 kelas: 1 buah). Total = 1 + 2 + 2 + 2 + 1 + 1 = 9 kelas homeomorfisme; jumlah berlabel = 1 + 6 + 9 + 6 + 6 + 1 = 29! Latihan: cari wakil kelas |τ| = 6 yang memiliki {1} sebagai titik terisolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Semua angka 1+6+9+6+6+1=29 dan 1+2+2+2+1+1=9 telah diverifikasi langsung oleh Python.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan keutuhan metode klasifikasi poset Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira |τ| = 5 hanya memiliki satu kelas homeomorfisme.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan sifat T₀, klopen, dan metrizabilitas ke-9 kelas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas membandingkan sifat t₀, klopen, dan metrizabilitas ke-9 kelas secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus keluarga terbuka pada tiga titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum profil setiap wakil kelas dari 9 kelas homeomorfisme dalam satu tabel perbandingan akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat T₀: tepat 5 dari 9 kelas (19/29 berlabel); Sifat terhubung vs klopen non-trivial; Metrizabilitas: hanya 1 dari 9 kelas (diskrit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di antara 9 kelas homeomorfisme pada X = {1, 2, 3}: 1 diskrit (Hausdorff & metrizabel), 4 non-Hausdorff tetapi T₀ (rantai, V, Λ, dan |τ|=6), dan 4 non-T₀ (indiskrit, {a}, {a,b}, serta {a} ⊔ indiskrit({b,c})) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil satu wakil dari masing-masing 9 kelas. 2. Cek apakah U₁, U₂, U₃ semuanya berbeda (uji T₀). 3. Cek apakah terdapat A ∈ τ ∩ τᶜ selain ∅ dan X (uji terputus). 4. Catat hanya diskrit yang Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa kelas {∅, {1}, {2, 3}, X} bersifat terputus namun BUKAN T₀; sedangkan kelas rantai {∅, {1}, {1, 2}, X} bersifat T₀ namun terhubung! Ini membuktikan sifat T₀ dan keterhubungan saling independen. Latihan: identifikasi seluruh kelas yang terhubung di antara ke-9 kelas tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis homotopi ruang hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis tertinggi Buku 06 sebelum pembaca melangkah ke Buku 07.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua topologi T₀ pasti tidak terhubung atau pasti metrizabel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan evaluasi akhir dan transisi ke Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas ringkasan evaluasi akhir dan transisi ke buku 07 secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus keluarga terbuka pada tiga titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup studi kasus dengan daftar periksa penguasaan materi serta peta jalan konkret menuju topologi diskrit, kolom, dan urutan.</p>
  <h4>Poin bahasan</h4>
  <p>Rekap kompetensi aksioma, basis, subbasis; Penegasan kembali batas cakupan Buku 06; Kesiapan membaca Buku 07 dan 08.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seorang pembaca menguasai Buku 06 bila mampu (a) memverifikasi aksioma (O1)–(O3) dan (B1)–(B2) dengan bukti atau saksi gagal, (b) membangun τ(B) dan τ(S), (c) membandingkan kehalusan dua topologi, dan (d) menjelaskan mengapa ruang hingga non-diskrit tidak metrizabel (Munkres, 2000; Sutherland, 2009; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kerjakan ulang satu soal dari masing-masing Bab 13, 14, dan 15 tanpa melihat pembahasan. 2. Pastikan seluruh 9 kelas pada Bab 18 dapat dituliskan kembali. 3. Lanjut ke Buku 07.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji cepat akhir: pada X = {1, 2, 3}, topologi kolom (particular point) di titik 1 adalah τ₁ = {∅, {1}, {1, 2}, {1, 3}, X} — temukan di kelas ukuran berapa ia muncul pada Bab 18 (Jawab: kelas |τ| = 5 tipe kedua!). Latihan: bandingkan τ₁ tersebut dengan topologi diskrit dan indiskrit pada {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas akhir Buku 06; pembahasan sifat lengkap topologi kolom dan urutan dimulai pada Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan secara mulus bagian akhir Buku 06 ke awal Buku 07.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap studi kasus tiga titik hanya permainan kombinatorika tanpa relevansi ke topologi khusus.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa verifikasi otomatis untuk himpunan hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas daftar periksa verifikasi otomatis untuk himpunan hingga secara presisi dan operasional sesuai ruang lingkup Bab 18: Kajian kasus keluarga terbuka pada tiga titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum langkah audit sistematis untuk mengklasifikasi ulang seluruh topologi pada |X| ≤ 3 maupun menguji kandidat baru pada |X| = 4.</p>
  <h4>Poin bahasan</h4>
  <p>Uji (O1)–(O3) pada seluruh subset; Hitung U_x sebagai basis minimal; Deteksi kelas homeomorfisme via invarian (|τ|, jumlah klopen, T₀).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga invarian topologis (|τ|, |{U_x : x ∈ X}|, dan status T₀) sudah memisahkan hampir seluruh kelas homeomorfisme pada himpunan hingga kecil (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi (O1), (O2), dan (O3) pada kandidat τ. 2. Hitung lingkungan terkecil U_x untuk setiap x ∈ X. 3. Hitung ukuran |τ| dan banyaknya himpunan klopen untuk mengenali kelasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua topologi pada X = {1, 2, 3} yaitu τ₁ = {∅, {1}, {1, 2}, X} dan τ₂ = {∅, {2}, {2, 3}, X} memiliki |τ| = 4, tepat 2 klopen (∅ dan X), dan sama-sama T₀; permutasi 1 → 2 → 3 → 1 memetakan τ₁ tepat ke τ₂ sehingga keduanya homeomorfik. Latihan: tuliskan permutasi yang memetakan {∅, {1}, {2, 3}, X} ke {∅, {3}, {1, 2}, X}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim ketiga invarian ini cukup membedakan semua topologi pada n ≥ 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus Bab 18 dengan protokol praktis yang dapat diterapkan ulang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kesamaan ukuran |τ| saja sudah menjamin dua ruang topologi saling homeomorfik.</p>
  </details>
</details>
