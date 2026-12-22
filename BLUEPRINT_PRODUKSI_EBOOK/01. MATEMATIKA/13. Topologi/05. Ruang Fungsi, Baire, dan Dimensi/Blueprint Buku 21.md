<h1>Ruang Baire dan Teorema Kategori</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> ruang Baire, teorema kategori Baire, dan konsekuensinya bagi himpunan tak-hingga serta fungsi kontinu; teori dimensi lanjutan menjadi milik Buku 23, dan aksioma keterbilangan yang dipakai menjadi milik Buku 17.</p>

<details>
<summary><h2>Bab 1: Gagasan Ruang Baire dan Motivasi Kategori</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan ukuran topologis Baire untuk membedakan himpunan tipis dan tebal tanpa ukuran Lebesgue, serta menegaskan batas cakupan terhadap Buku 17 dan Buku 23.</p>

  <details>
  <summary><h3>A. Intuisi 'kecil' dan 'besar' secara topologis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ukuran topologis dari kardinalitas dan ukuran Lebesgue. (Baire, 1899; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa ℚ kecil secara topologis padahal rapat di ℝ</li>
    <li>Himpunan Cantor: tak terhitung tetapi tipis secara topologis (Baire, 1899)</li>
    <li>Perbedaan intuisi kategori vs panjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam topologi, himpunan dinilai tipis bila dapat ditutupi gabungan terhitung potongan berinterior kosong (cl(A) tanpa interior). Komplemen himpunan tipis menjadi besar secara topologis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur awal: (1) Hitung penutupan cl(A); (2) Uji int(cl(A)); (3) Bila kosong, A tipis; (4) Uji apakah gabungan terhitung potongan tipis menutupi himpunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, titik {5} memenuhi cl({5}) = {5} dan int({5}) = ∅. Karena ℚ = ⋃_{q∈ℚ} {q} terhitung, ℚ tergolong tipis (kategori pertama) meski rapat di ℝ. Jawaban: ℚ tipis secara Baire. Latihan: Tentukan int(cl(A)) untuk A = {1/n : n ∈ ℕ} di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum merumuskan ukuran Lebesgue; murni struktur terbuka-tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka Bab 1; mengarah ke definisi formal nowhere dense di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan rapat otomatis besar menurut kategori Baire.</p>

  </details>

  <details>
  <summary><h3>B. Definisi formal ruang Baire melalui irisan terbuka rapat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat ruang topologis disebut ruang Baire. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi irisan terhitung himpunan terbuka rapat (Munkres, 2000)</li>
    <li>Konvensi ruang Baire tak kosong</li>
    <li>Sifat lokal-global</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang topologis X disebut ruang Baire bila untuk setiap barisan {Uₙ}_{n=1}^∞ himpunan terbuka rapat di X, perpotongan ⋂_{n=1}^∞ Uₙ tetap rapat di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji definisi: (1) Ambil {Uₙ} terbuka rapat; (2) Ambil sembarang terbuka tak kosong V ⊂ X; (3) Buktikan V ∩ (⋂ Uₙ) ≠ ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang diskrit X = {a, b, c}, satu-satunya terbuka rapat adalah X sendiri sehingga irisan terhitungnya tetap X. Jawaban: setiap ruang diskrit adalah ruang Baire. Latihan: Uji ruang {a, b} bertopologi indiscrete.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian bahwa ruang metrik lengkap dan ruang lokal kompak Hausdorff memenuhi definisi ruang Baire disajikan pada Bab 4.B–C.</p>

  <h4>Keterkaitan</h4>
  <p>Poros seluruh definisi ekuivalen di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti kesimpulan 'rapat' dengan sekadar 'tak kosong'.</p>

  </details>

  <details>
  <summary><h3>C. Karakterisasi dual melalui gabungan tertutup berinterior kosong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan bentuk dual definisi ruang Baire memakai hukum De Morgan. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi terbuka rapat ↔ tertutup berinterior kosong (Willard, 1970)</li>
    <li>Bentuk dual: int(⋃ Fₙ) = ∅</li>
    <li>Efektivitas untuk bukti kontradiksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan U terbuka rapat ⇔ F = X \ U tertutup dengan int(F) = ∅. Dengan De Morgan, ⋂ Uₙ rapat ⇔ int(⋃ Fₙ) = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: jika X = ⋃_{n=1}^∞ Fₙ dengan Fₙ tertutup, cari satu F_N yang memuat terbuka tak kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, Fₙ = {n} tertutup dengan int({n}) = ∅, dan ℤ = ⋃ {n} memiliki int(ℤ) = ∅. Sebaliknya, Fₙ = [n, n+1] punya int(Fₙ) = (n, n+1) ≠ ∅. Jawaban: ℤ tidak memuat interval terbuka. Latihan: Buktikan U terbuka rapat ⇔ int(X \ U) = ∅.</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi nowhere dense sembarang di Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Teorema Baire Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira int(⋃ Fₙ) = ∅ sama dengan ⋃ Fₙ = ∅.</p>

  </details>

  <details>
  <summary><h3>D. Kontras ruang Baire dengan ruang bukan Baire (ℚ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa sifat Baire tidak berlaku otomatis pada semua ruang. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saksi klasik ℚ bertopologi Euclidean (Steen &amp; Seebach, 1978)</li>
    <li>Koleksi Uₙ = ℚ \ {qₙ} dengan irisan kosong</li>
    <li>Subruang rapat ruang Baire belum tentu Baire</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftarkan ℚ = {q₁, q₂, …} dan tetapkan Uₙ = ℚ \ {qₙ}. Tiap Uₙ terbuka dan rapat di ℚ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Enumerasi terhitung ℚ; (2) Verifikasi tiap Uₙ terbuka rapat; (3) Hitung ⋂ Uₙ = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tetapkan enumerasi dengan q₁ = 1/2 sehingga U₁ = ℚ \ {1/2}. Pada bola B(1/2, 0,01) ∩ ℚ terdapat titik 1/2 + 1/1000 ∈ U₁, namun ⋂_{n=1}^∞ Uₙ = ∅ tidak rapat. Jawaban: ℚ bukan ruang Baire. Latihan: Buktikan ℚ ∩ [0, 1] bukan ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog penuh bukan Baire di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan ruang metrik tak lengkap bisa gagal Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap subruang rapat di ℝ mewarisi sifat Baire.</p>

  </details>

  <details>
  <summary><h3>E. Peta cakupan buku dan hubungan dengan Buku 17 dan Buku 23</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan 20 bab dan menegaskan batas terhadap buku tetangga. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok 1 (Bab 1–6): teori &amp; katalog</li>
    <li>Blok 2 (Bab 7–12): aplikasi, tabel &amp; kesalahan</li>
    <li>Blok 3 (Bab 13–20): latihan, permainan &amp; kasus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku: int(A), cl(A), ∂A, Cat₁ (meager), Cat₂ (non-meager), comeager (residual).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas cakupan: aksioma keterbilangan milik Buku 17; teori dimensi milik Buku 23.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ℝ \ ℚ adalah komplemen dari ℚ ∈ Cat₁ sehingga comeager di ℝ. Jawaban: titik irasional bersifat generik di ℝ. Latihan: Sebutkan satu ruang Baire yang tidak lengkap pada metrik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema titik tetap kontraktif Banach dibahas penuh pada Buku 20 dan aksioma keterbilangan terperinci pada Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 menuju Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan meager dengan terhitung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Himpunan Tak Pernah Rapat (Nowhere Dense)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji blok penyusun paling dasar teori Baire yakni himpunan tak pernah rapat beserta sifat kestabilan dan contoh klasiknya.</p>

  <details>
  <summary><h3>A. Definisi formal dan karakterisasi ekuivalen nowhere dense</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan nowhere dense melalui int(cl(A)) = ∅ dan kriteria bola. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>A nowhere dense ⇔ int(cl(A)) = ∅</li>
    <li>Karakterisasi: X \ cl(A) terbuka rapat (Willard, 1970)</li>
    <li>Kriteria: ∀V terbuka ≠ ∅, ∃W ⊂ V terbuka ≠ ∅ lepas dari A</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A ⊂ X disebut nowhere dense jika int(cl(A)) = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji positif: (1) Hitung cl(A); (2) Ambil terbuka tak kosong V; (3) Cari x ∈ V \ cl(A); (4) Pilih terbuka W ⊂ V \ cl(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, A = {1/n : n ∈ ℕ} memiliki cl(A) = A ∪ {0}. Setiap interval (a, b) memuat titik irasional di luar cl(A). Jawaban: A nowhere dense. Latihan: Buktikan ℤ × ℝ nowhere dense di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Gabungan terhitung dibahas di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi pendefinisian himpunan kategori pertama (gabungan terhitung himpunan nowhere dense) pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis int(A) = ∅ saja tanpa mengambil cl(A).</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan tajam: int(A) = ∅ versus int(cl(A)) = ∅</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa penutupan cl(A) mutlak diperlukan. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saksi ℚ dan ℝ \ ℚ</li>
    <li>Implikasi satu arah int(cl(A)) = ∅ ⇒ int(A) = ∅</li>
    <li>Berhimpun ketika A tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena A ⊂ cl(A), int(A) ⊂ int(cl(A)), sehingga kebalikan implikasi gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung cl(A) terlebih dulu sebelum menguji interior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = ℚ ∩ [0, 1] memenuhi int(A) = ∅, namun cl(A) = [0, 1] dan int(cl(A)) = (0, 1) ≠ ∅. Jawaban: A tidak nowhere dense. Latihan: Uji ℚ² di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas himpunan di Subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan fatal Bab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan dua himpunan berinterior kosong selalu berinterior kosong.</p>

  </details>

  <details>
  <summary><h3>C. Batas himpunan terbuka dan tertutup sebagai sumber nowhere dense</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ∂U selalu nowhere dense untuk U terbuka maupun tertutup. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ∂U = cl(U) \ int(U)</li>
    <li>Bukti ∂U tertutup dan berinterior kosong</li>
    <li>Contoh lingkaran S¹ di ℝ² (Munkres, 2000)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U terbuka, ∂U = cl(U) \ U tertutup; terbuka V ⊂ ∂U memaksa V ∩ U ≠ ∅ (kontradiksi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Trik cepat: nyatakan kurva tipis sebagai batas ∂U himpunan terbuka U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S¹ = {(x, y) : x² + y² = 1} = ∂B((0, 0), 1) di ℝ². Jawaban: S¹ tertutup dan nowhere dense. Latihan: Beri contoh A sembarang dengan ∂A = ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk himpunan sembarang (gagal pada ℚ).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas topologis ke kategori.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ∂A selalu nowhere dense untuk sembarang A.</p>

  </details>

  <details>
  <summary><h3>D. Kestabilan terhadap subset, penutupan, dan gabungan berhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan nowhere dense tertutup terhadap subset, closure, dan gabungan berhingga. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>B ⊂ A ⇒ B nowhere dense</li>
    <li>A nowhere dense ⇔ cl(A) nowhere dense</li>
    <li>A ∪ B nowhere dense (Willard, 1970)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan berhingga: untuk terbuka V, pilih W₁ ⊂ V \ cl(A), lalu W₂ ⊂ W₁ \ cl(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas cl(A ∪ B) = cl(A) ∪ cl(B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ℝ, {1, 2, 3} ∪ {1/n : n ∈ ℕ} penutupannya {0, 1, 2, 3} ∪ {1/n} tetap berinterior kosong. Jawaban: gabungan tetap nowhere dense. Latihan: Beri saksi gabungan terhitung yang gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Gabungan terhitung masuk kelas meager Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun struktur menuju σ-ideal Cat₁.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan terhitung nowhere dense tetap nowhere dense.</p>

  </details>

  <details>
  <summary><h3>E. Himpunan Cantor tengah-pertiga sebagai contoh tak terhitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan himpunan Cantor C tertutup, nowhere dense, namun tak terhitung. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi C = ⋂_{n=0}^∞ Cₙ</li>
    <li>Panjang terhapus ∑ 2ⁿ/3ⁿ⁺¹ = 1</li>
    <li>Bukti int(C) = ∅ (Carothers, 2000)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cₙ adalah gabungan 2ⁿ interval tertutup masing-masing berpanjang 3⁻ⁿ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan (a, b) ⊂ C; pilih n dengan 3⁻ⁿ kurang dari b − a, kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 3, C₃ memuat 8 interval tertutup sepanjang 1/27 ≈ 0,03704 (total panjang 8/27 ≈ 0,29630). Jawaban: C tertutup dan nowhere dense meski |C| = |ℝ|. Latihan: Jelaskan mengapa himpunan Cantor gemuk tetap nowhere dense.</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi Hausdorff dibahas di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Memisahkan nowhere dense dari terhitung dan ukuran nol.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nowhere dense selalu berukuran Lebesgue 0.</p>

  </details>

  <details>
  <summary><h3>F. Relativitas sifat nowhere dense di subruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan status nowhere dense bergantung pada ruang induk X. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>{0} nowhere dense di ℝ tapi terbuka di ℤ</li>
    <li>Pewarisan dua arah untuk subruang terbuka U ⊂ X</li>
    <li>Kasus bidang ℝ² × {0} di ℝ³</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila Y terbuka di X, maka int_Y(cl_Y(A)) = int_X(cl_X(A)) ∩ Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebutkan ruang induk ketika menguji nowhere dense.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A = {1/n : n ∈ ℕ} nowhere dense di ℝ, tetapi di ruang induk A sendiri ia diskrit sehingga int_A(A) = A ≠ ∅. Jawaban: A tidak nowhere dense di dirinya sendiri. Latihan: Bandingkan {(x, 0) : x ∈ [0, 1]} di sumbu-x vs di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada relativitas subruang terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai nowhere dense secara mutlak tanpa ruang induk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Himpunan Kategori Pertama (Meager) dan σ-Ideal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengangkat himpunan nowhere dense menjadi kategori pertama (meager), membuktikan struktur σ-ideal, dan menampilkan contoh mengejutkan.</p>

  <details>
  <summary><h3>A. Definisi formal himpunan kategori pertama (meager)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan meager sebagai gabungan terhitung himpunan nowhere dense. (Baire, 1899; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meager = Cat₁ = ⋃_{n=1}^∞ Aₙ (Aₙ nowhere dense) (Baire, 1899)</li>
    <li>Dapat diganti himpunan tertutup Fₙ = cl(Aₙ)</li>
    <li>Contoh dasar ℚ dan translasi Cantor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M ⊂ X disebut meager jika ∃{Aₙ} nowhere dense dengan M = ⋃_{n=1}^∞ Aₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah M ke gabungan terhitung dan buktikan int(cl(Aₙ)) = ∅ untuk tiap n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: M = ℚ ∪ (C + 5) adalah gabungan terhitung titik tunggal dan satu translasi Cantor. Jawaban: M meager di ℝ. Latihan: Buktikan garis horizontal y = q (q ∈ ℚ) meager di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Kategori kedua dibahas Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar Teorema Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan meager tidak boleh rapat.</p>

  </details>

  <details>
  <summary><h3>B. Sifat σ-ideal himpunan kategori pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keluarga M(X) membentuk σ-ideal. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memuat ∅, tertutup subset, dan tertutup gabungan terhitung (Willard, 1970)</li>
    <li>Analogi ukuran nol</li>
    <li>Stabilitas saat membuang himpunan meager</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M(X) memenuhi: ∅ ∈ M(X); B ⊂ A ∈ M(X) ⇒ B ∈ M(X); A_k ∈ M(X) ⇒ ⋃_{k=1}^∞ A_k ∈ M(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungan terhitung dari gabungan terhitung tetap terhitung (ℕ × ℕ terhitung).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ℚ ∪ {√2 + q : q ∈ ℚ} adalah gabungan dua himpunan meager sehingga tetap meager di ℝ. Jawaban: berada di M(ℝ). Latihan: Buktikan A ∩ B ∈ M(X) bila B ∈ M(X).</p>

  <h4>Batas Cakupan</h4>
  <p>Aljabar σ BP dibahas Bab 10.D dan 18.B.</p>

  <h4>Keterkaitan</h4>
  <p>Tulang punggung argumen eksistensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan tak terhitung meager masih meager.</p>

  </details>

  <details>
  <summary><h3>C. Himpunan residual (comeager) sebagai komplemen meager</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan comeager dan sifat irisan terhitungnya. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R comeager ⇔ X \ R meager</li>
    <li>Memuat G_δ rapat</li>
    <li>Bahasa titik generik (Carothers, 2000)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R comeager di X jika terdapat barisan terbuka rapat {Uₙ} sehingga ⋂_{n=1}^∞ Uₙ ⊂ R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan komplemen X \ R dapat ditutup gabungan terhitung tertutup berinterior kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ℝ \ ℚ = ⋂_{q∈ℚ} (ℝ \ {q}) adalah G_δ rapat sehingga comeager di ℝ. Jawaban: ℝ \ ℚ comeager. Latihan: Buktikan irisan terhitung himpunan comeager tetap comeager.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibedakan dari hampir di mana-mana Lebesgue di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Bahasa utama Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira comeager harus terbuka.</p>

  </details>

  <details>
  <summary><h3>D. Contoh himpunan meager tak terhitung: grafik fungsi kontinu dan hiperbidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa himpunan kategori pertama di ℝⁿ dapat berkardinalitas kontinum namun tetap tipis secara topologis. (Oxtoby, 1980)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Grafik G(f) = {(x, f(x)) : x ∈ ℝ} untuk fungsi kontinu f : ℝ → ℝ (Oxtoby, 1980)</li>
    <li>Hiperbidang sejati di ℝⁿ sebagai himpunan tertutup nowhere dense</li>
    <li>Kontras kardinalitas kontinum vs kategori pertama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik fungsi kontinu G(f) = {(x, f(x))} selalu tertutup di ℝ² (karena ℝ Hausdorff) dan memiliki interior kosong karena untuk setiap ε lebih dari 0, titik (x, f(x) + ε/2) tidak berada pada G(f).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nowhere dense di ℝ²: (1) Buktikan G(f) tertutup memakai kontinuitas f; (2) Ambil sembarang bola terbuka B((x, f(x)), ε); (3) Pilih titik (x, f(x) + ε/2) ∈ B \ G(f) untuk memastikan int(G(f)) = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis lurus y = 2x + 1 di ℝ² berkardinalitas kontinum tetapi tertutup dengan interior kosong, sehingga termasuk nowhere dense dan meager di ℝ². Jawaban: gabungan terhitung garis sejajar y = 2x + q (q ∈ ℚ) tetap meager di ℝ². Latihan: Buktikan bahwa lingkaran satuan S¹ = {(x, y) : x² + y² = 1} nowhere dense di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan formal antara kategori pertama dan ukuran Lebesgue disajikan khusus pada Bab 12.D.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep kategori pertama Bab 3.B dengan contoh geometris berdimensi lebih tinggi sebelum masuk ke aplikasi fungsi Bab 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan kategori pertama wajib terhitung atau berhingga.</p>

  </details>

  <details>
  <summary><h3>E. Himpunan kategori pertama pada ruang fungsi kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan polinom P([0, 1]) meager di (C([0, 1]), d∞). (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P([0, 1]) = ⋃ Pₙ([0, 1])</li>
    <li>Tiap Pₙ tertutup berdimensi hingga sehingga nowhere dense</li>
    <li>Kontras rapat (Weierstrass) vs meager (Kreyszig, 1978)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pₙ([0, 1]) ruang polinom berderajat ≤ n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk p ∈ Pₙ dan ε lebih dari 0, q(t) = p(t) + (ε/2)t^{n+1} berjarak ε/2 dari p dan di luar Pₙ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 2, p(t) = t², ε = 0,1, ambil q(t) = t² + 0,05t³ dengan d∞(p, q) = 0,05 tetapi q ∉ P₂. Jawaban: P([0, 1]) meager di C([0, 1]). Latihan: Buktikan P₁([0, 1]) nowhere dense di C([0, 1]).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus fungsi terdiferensialkan dibahas Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ruang fungsi sebelum Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rapat Weierstrass berarti kategori kedua.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Himpunan Kategori Kedua dan Teorema Kategori Baire</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan kategori kedua dan membuktikan Teorema Kategori Baire I (ruang metrik lengkap) dan II (ruang Hausdorff kompak lokal) beserta bentuk ekuivalennya.</p>

  <details>
  <summary><h3>A. Definisi himpunan kategori kedua (non-meager)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan Cat₂ dan membedakannya dari comeager. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>A ∈ Cat₂ ⇔ A ∉ M(X) (Munkres, 2000)</li>
    <li>Comeager ⇒ Cat₂ di ruang Baire</li>
    <li>Sifat pewarisan superset</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A disebut kategori kedua bila tidak dapat ditulis sebagai gabungan terhitung himpunan nowhere dense.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda: cek juga komplemennya untuk membedakan Cat₂ biasa dan comeager.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ℝ, [0, 1] kategori kedua (memuat interval terbuka), bukan comeager karena komplemennya juga Cat₂. Jawaban: comeager lebih kuat daripada Cat₂. Latihan: Apakah ℚ kategori kedua di ℝ?</p>

  <h4>Batas Cakupan</h4>
  <p>Pada ruang non-Baire seperti ℚ, seluruh ruang bisa meager.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kamus Bab 2–3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan Cat₂ dengan comeager.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Kategori Baire I: Ruang Metrik Lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan setiap ruang metrik lengkap adalah ruang Baire. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bola tertutup bersarang Dₙ ⊂ B(x_{n−1}, r_{n−1}) ∩ Uₙ dengan rₙ kurang dari 1/n</li>
    <li>Aplikasi Teorema Cantor (Kreyszig, 1978)</li>
    <li>Titik limit x* ∈ V ∩ ⋂ Uₙ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika (X, d) lengkap dan {Uₙ} terbuka rapat, maka ⋂_{n=1}^∞ Uₙ rapat di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi induktif bola tertutup Dₙ berjari-jari kurang dari 1/n di dalam B(x_{n−1}, r_{n−1}) ∩ Uₙ lalu terapkan Cantor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ℝ, V = (1, 2) dan Uₙ = ℝ \ {qₙ} menghasilkan x* ∈ (1, 2) \ ℚ. Jawaban: (1, 2) ∩ (ℝ \ ℚ) ≠ ∅. Latihan: Mengapa Dₙ harus termuat di bola terbuka B(x_{n−1}, r_{n−1})?</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti Cantor sendiri milik Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema pusat seluruh Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengontrol rₙ → 0 saat memilih Dₙ.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Kategori Baire II: Ruang Hausdorff Kompak Lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan versi topologis murni Teorema Baire. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi LCH (Munkres, 2000)</li>
    <li>Penggantian Cantor oleh sifat perpotongan berhingga kompak (FIP)</li>
    <li>Penutupan kompak bersarang cl(Vₙ) ⊂ V_{n−1} ∩ Uₙ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang Hausdorff kompak lokal X adalah ruang Baire.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih induktif terbuka tak kosong Vₙ dengan cl(Vₙ) kompak dan cl(Vₙ) ⊂ V_{n−1} ∩ Uₙ lalu pakai FIP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ℝⁿ, S¹, torus T², dan manifold Hausdorff kompak lokal otomatis ruang Baire tanpa memilih metrik. Jawaban: bahkan [0, 1]^ℝ tetap Baire. Latihan: Mengapa setiap ruang kompak Hausdorff otomatis LCH?</p>

  <h4>Batas Cakupan</h4>
  <p>Čech-complete di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan ke luar ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat Hausdorff saat mencari penutupan kompak di dalam terbuka.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk-bentuk ekuivalen Teorema Kategori Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat formulasi ekuivalen sifat Baire. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Irisan terbuka rapat rapat</li>
    <li>Gabungan tertutup berinterior kosong berinterior kosong</li>
    <li>Terbuka tak kosong adalah Cat₂</li>
    <li>Komplemen meager rapat (Willard, 1970)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat pernyataan saling ekuivalen melalui hukum De Morgan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih formulasi paling ringkas sesuai bentuk masalah (kontradiksi vs eksistensi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di C([0, 1]), bola B(f, 0,001) tidak mungkin termuat dalam P([0, 1]) yang meager. Jawaban: tiap bola memuat fungsi non-polinom. Latihan: Buktikan (D) ⇒ (A).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi X ≠ ∅.</p>

  <h4>Keterkaitan</h4>
  <p>Alat utama Bab 7–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira (A) hanya menjamin irisan tak kosong.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Baire pada subruang terbuka tak kosong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap subruang terbuka tak kosong dari ruang Baire tetap merupakan ruang Baire. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi terbuka rapat di subruang terbuka U (Munkres, 2000)</li>
    <li>Penggabungan dengan komplemen tertutup V_n = W_n ∪ (X \ cl(U))</li>
    <li>Pewarisan lokal sifat Baire</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan X ruang Baire, U ⊂ X terbuka tak kosong, dan {W_n}_{n=1}^∞ himpunan terbuka rapat relatif di U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Tetapkan V_n = W_n ∪ (X \ cl(U)) yang terbuka dan rapat di X; (2) Menurut sifat Baire X, ⋂_{n=1}^∞ V_n rapat di X; (3) Karena U terbuka, (⋂ V_n) ∩ U = ⋂ W_n rapat di U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Interval terbuka (0, 1) sebagai subruang terbuka dari ruang Baire ℝ pasti merupakan ruang Baire tanpa perlu memakai metrisasi ulang. Jawaban: setiap interval terbuka (a, b) adalah ruang Baire. Latihan: Tunjukkan bahwa himpunan terbuka tak kosong W ⊂ ℝ² selalu merupakan ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus subruang G_δ rapat (seperti ℝ \ ℚ) serta ruang Čech-complete dibahas tersendiri pada Bab 7.A dan Bab 7.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan langsung bagi karakterisasi ruang Baire lokal di Bab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan X \ cl(U) ke W_n sehingga V_n gagal rapat di luar U.</p>

  </details>

  <details>
  <summary><h3>F. Invariansi sifat Baire di bawah homeomorfisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sifat ruang Baire adalah invariansi topologis murni yang tahan terhadap homeomorfisme. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Citra terbuka rapat di bawah homeomorfisme tetap terbuka rapat (Willard, 1970)</li>
    <li>Komutasi fungsi bijektif dengan irisan terhitung</li>
    <li>Contoh penerapan: (0, 1) ≅ ℝ dan S¹ \ {p} ≅ ℝ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika h : X → Y merupakan homeomorfisme, maka U terbuka rapat di Y jika dan hanya jika h⁻¹(U) terbuka rapat di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Ambil {U_n} terbuka rapat di Y; (2) Setiap h⁻¹(U_n) terbuka rapat di X; (3) Bila X ruang Baire, ⋂ h⁻¹(U_n) = h⁻¹(⋂ U_n) rapat di X; (4) Karena h homeomorfisme, ⋂ U_n rapat di Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi h(x) = tan(π(x − 1/2)) adalah homeomorfisme dari (0, 1) ke ℝ, sehingga sifat Baire ℝ langsung diturunkan ke (0, 1) dan sebaliknya. Jawaban: sifat Baire tidak bergantung pada metrik tertentu melainkan murni topologi. Latihan: Gunakan proyeksi stereografik untuk menunjukkan S¹ \ {N} adalah ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan aksiomatik mengenai Aksioma Pilihan Bergantung (DC) dan ZF ditempatkan utuh pada Bab 19.A.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa metrisasi ulang pada Bab 14 tetap mempertahankan sifat Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bijeksi kontinu saja (tanpa keterbukaan/invers kontinu) sudah cukup menjaga sifat Baire.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Katalog Contoh Ruang Baire</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan contoh utama ruang Baire dari ruang metrik lengkap, ruang fungsi, diskrit, kofinit tak terhitung, hingga kubus Tychonoff.</p>

  <details>
  <summary><h3>A. Ruang Euclidean ℝⁿ, ℂⁿ, dan himpunan irasional ℝ \ ℚ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfirmasi sifat Baire pada ruang bilangan standar dan irasional. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ℝⁿ dan ℂⁿ lengkap sekaligus LCH</li>
    <li>ℝ \ ℚ sebagai G_δ rapat di ℝ</li>
    <li>ℝ \ ℚ homeomorfik ℕ^ℕ (Munkres, 2000)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ℝ \ ℚ = ⋂_{q∈ℚ} (ℝ \ {q}) adalah G_δ rapat di ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Baire I untuk ℝⁿ dan sifat G_δ rapat untuk ℝ \ ℚ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ℝ \ ℚ, irisan Uₙ = (ℝ \ ℚ) \ {√2 + n} (n ∈ ℤ) tetap rapat (memuat π − 3 ≈ 0,14159 di (0, 1)). Jawaban: ℝ \ ℚ ruang Baire. Latihan: Uji bilangan transendental ℝ \ 𝔸.</p>

  <h4>Batas Cakupan</h4>
  <p>Homeomorfisme pecahan kontinu hanya diringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai berulang di Bab 7 dan 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ℝ \ ℚ bukan Baire karena tak lengkap di metrik biasa.</p>

  </details>

  <details>
  <summary><h3>B. Ruang fungsi lengkap: C([a, b]), C_b(X), ℓ^p, dan L^p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan seluruh ruang Banach klasik adalah ruang Baire. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baire I langsung berlaku pada ruang Banach (Kreyszig, 1978)</li>
    <li>Dasar bagi prinsip keterbatasan seragam</li>
    <li>Beda dengan ruang tak lengkap P([0, 1]) dan c₀₀</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang bernorma lengkap otomatis memenuhi hipotesis Teorema Baire I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk bukti kelengkapan dari Buku 04 lalu terapkan Baire I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C([0, 1]) dengan d∞ lengkap sehingga seluruh ruangnya merupakan ruang Baire. Jawaban: C([0, 1]) adalah ruang Baire. Latihan: Mengapa (C([0, 1]), d₁) belum tentu langsung lolos Baire I?</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan terbuka/grafik tertutup di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari Buku 04 ke Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira c₀₀ atau P([0, 1]) adalah ruang Baire.</p>

  </details>

  <details>
  <summary><h3>C. Ruang diskrit dan ruang topologi kofinit tak terhitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan ruang Baire non-metris/non-Hausdorff. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang diskrit: terbuka rapat hanya X</li>
    <li>Topologi kofinit tak terhitung (ℝ, τ_cf) (Steen &amp; Seebach, 1978)</li>
    <li>Kontras: (ℕ, τ_cf) bukan Baire</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada τ_cf, U ≠ ∅ terbuka ⇔ X \ U berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Irisan terhitung terbuka rapat punya komplemen terhitung, sehingga bila X tak terhitung ia tetap memotong tiap himpunan kofinit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di (ℝ, τ_cf), ⋂_{n∈ℕ} (ℝ \ {n}) = ℝ \ ℕ tak terhitung dan memotong setiap terbuka tak kosong. Jawaban: (ℝ, τ_cf) ruang Baire. Latihan: Buktikan (ℕ, τ_cf) bukan Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Topologi ko-terhitung hanya disebut singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan Baire adalah sifat topologis murni.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang Baire harus Hausdorff.</p>

  </details>

  <details>
  <summary><h3>D. Himpunan Cantor dan hasil kali terhitung ruang diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonfirmasi sifat Baire pada {0, 1}^ℕ dan ℕ^ℕ. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>{0, 1}^ℕ kompak Hausdorff dan lengkap</li>
    <li>ℕ^ℕ ultrametrik lengkap (Munkres, 2000)</li>
    <li>Ruang nol-dimensi sebagai Baire</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ℕ^ℕ diberi metrik D(a, b) = 2^{−min{k : a_k ≠ b_k}}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan Baire I karena kedua ruang lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada {0, 1}^ℕ, Uₙ = {a : ∃k ≥ n, a_k = 1} terbuka rapat; irisannya memuat barisan dengan tak hingga angka 1 dan tetap rapat. Jawaban: {0, 1}^ℕ ruang Baire. Latihan: Tunjukkan barisan akhirnya 0 meager di {0, 1}^ℕ.</p>

  <h4>Batas Cakupan</h4>
  <p>Himpunan analitik di ℕ^ℕ di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menambah contoh ruang nol-dimensi lengkap yang kelak dipakai kembali sebagai model ruang bilangan irasional 𝕀 di Bab 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang tak terhubung total bukan Baire.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Baire pada ruang kompak Hausdorff tak metris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan [0, 1]^I sebagai contoh Baire non-metris. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tychonoff ⇒ [0, 1]^I kompak Hausdorff</li>
    <li>Baire II langsung berlaku (Willard, 1970)</li>
    <li>Tak metrisabel bila I tak terhitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kubus Tychonoff [0, 1]^ℝ kompak Hausdorff tanpa metrik kompatibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan Baire II (Bab 4.C) tanpa memerlukan metrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada [0, 1]^ℝ, Uₙ = {f : f(1/n) lebih dari 0} terbuka rapat; irisannya memuat f ≡ 1/2 dan rapat. Jawaban: [0, 1]^ℝ ruang Baire. Latihan: Mengapa Baire I gagal dipakai di sini?</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti Tychonoff di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua ruang Baire metrisabel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Katalog Ruang Bukan Baire dan Kegagalan Kategori</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi contoh klasik ruang yang gagal memenuhi sifat Baire agar pembaca mengenali batas keberlakuan teorema kategori tanpa terjebak asumsi kelengkapan semu.</p>

  <details>
  <summary><h3>A. Bilangan rasional dan subruang terhitung tanpa titik terisolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pola umum ruang terhitung T1 tanpa titik terisolasi sebagai bukan ruang Baire. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap titik tunggal {x} tertutup berinterior kosong</li>
    <li>Gabungan terhitung menutup seluruh ruang (Steen &amp; Seebach, 1978)</li>
    <li>Aplikasi langsung pada ℚ dan ℚⁿ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang T1 terhitung X tanpa titik terisolasi memenuhi X = ⋃_{x∈X} {x} dengan setiap {x} tertutup dan int({x}) = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Enumerasi X = {x₁, x₂, …}; (2) Verifikasi {xₙ} tertutup lewat aksioma T1; (3) Pastikan int({xₙ}) = ∅ karena xₙ bukan titik terisolasi; (4) Simpulkan X kategori pertama dan bukan ruang Baire.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℚ², himpunan {(q₁, q₂)} tertutup dan tidak memuat bola terbuka. Karena ℚ² terhitung, ℚ² merupakan gabungan terhitung himpunan nowhere dense. Jawaban: ℚ² bukan ruang Baire. Latihan: Buktikan setiap ruang metrik terhitung tanpa titik terisolasi bukan ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang terhitung dengan titik terisolasi rapat (seperti ℕ atau ruang diskrit) tetap ruang Baire.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas saksi ℚ dari Bab 1.D menjadi kelas ruang umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua ruang terhitung pasti bukan ruang Baire tanpa memeriksa titik terisolasi.</p>

  </details>

  <details>
  <summary><h3>B. Ruang fungsi kontinu dengan metrik integral L¹</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa C([0, 1]) bermetrik L¹ tidak lengkap dan gagal menjadi ruang Baire. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik d₁(f, g) = ∫₀¹ |f(x) − g(x)| dx (Carothers, 2000)</li>
    <li>Himpunan Fₙ = {f : max |f(x)| ≤ n} tertutup dan nowhere dense</li>
    <li>Kontras dengan metrik seragam d_∞</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada (C([0, 1]), d₁), definisikan Fₙ = {f ∈ C([0, 1]) : ||f||_∞ ≤ n}. Maka C([0, 1]) = ⋃_{n=1}^∞ Fₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji gagal Baire: (1) Tunjukkan Fₙ tertutup di d₁ melalui kekontinuan limit hampir di mana-mana atau subbarisan; (2) Untuk setiap f ∈ Fₙ dan ε lebih dari 0, tambahkan paku segitiga sempit tinggi n + 1 berluas kurang dari ε sehingga g ∉ Fₙ dan d₁(f, g) kurang dari ε; (3) Simpulkan int(Fₙ) = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f ≡ 0 dan ε = 0,05, buat fungsi paku segitiga g setinggi 10 dengan alas 0,004 di [0, 0,004]. Luasnya 0,02 kurang dari 0,05, tetapi ||g||_∞ = 10 sehingga g ∉ F₅. Jawaban: (C([0, 1]), d₁) bukan ruang Baire. Latihan: Modifikasi paku tersebut agar berluas kurang dari 1/1000 dengan tinggi lebih dari n.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyempurnaan L¹([0, 1]) yang lengkap bersifat ruang Baire dan menjadi bagian analisis fungsional.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan peran kelengkapan metrik dari Bab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan tertutup dalam d_∞ otomatis memiliki interior yang sama dalam d₁.</p>

  </details>

  <details>
  <summary><h3>C. Ruang polinomial dan barisan berdukungan hingga c₀₀</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kegagalan sifat Baire pada ruang vektor berdimensi aljabar terhitung dengan norma apa pun. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang polinomial ℝ[x] dengan norma supremum di [0, 1] (Kreyszig, 1978)</li>
    <li>Ruang barisan c₀₀ di dalam ℓ^p atau ℓ^∞</li>
    <li>Hubungan dengan basis Hamel tak terhitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan Vₙ = {p ∈ ℝ[x] : deg(p) ≤ n}. Maka ℝ[x] = ⋃_{n=1}^∞ Vₙ dengan setiap Vₙ subruang berdimensi hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Verifikasi Vₙ tertutup karena berdimensi hingga; (2) Tunjukkan int(Vₙ) = ∅ dengan menambahkan suku εx^{n+1}; (3) Terapkan definisi dual ruang Baire.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang barisan berdukungan hingga (c₀₀, ||·||_∞), definisikan Fₙ = {x ∈ c₀₀ : x_k = 0 untuk semua k lebih dari n}. Untuk x = (1, 1/2, 0, 0, …) ∈ F₂ dan ε = 0,02, barisan y = x + 0,01 e₃ = (1, 1/2, 0,01, 0, …) memenuhi ||x − y||_∞ = 0,01 kurang dari ε namun y ∉ F₂. Jawaban: int(F₂) = ∅ dan (c₀₀, ||·||_∞) bukan ruang Baire. Latihan: Tunjukkan bahwa Fₙ tertutup pada (c₀₀, ||·||_∞) untuk setiap n ∈ ℕ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema dimensi Hamel penuh pada ruang Banach (dirinci di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan argumen bahwa ruang Banach tak berhingga tidak dapat memiliki basis Hamel terhitung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang bernorma selalu lengkap bila ruang pendasarnya terasa sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan bebas dan kegagalan sifat Baire lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis ruang campuran antara bagian Baire dan bagian bukan Baire. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungan terpisah ℚ ⊔ [0, 1] (Willard, 1970)</li>
    <li>Himpunan titik Baire vs titik kategori pertama</li>
    <li>Dekomposisi ruang menjadi terbuka Baire dan terbuka meager</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu ruang X disebut ruang Baire di titik x bila setiap lingkungan terbuka V dari x bukan himpunan kategori pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis: (1) Identifikasi himpunan terbuka maksimal M yang merupakan kategori pertama; (2) Verifikasi X \ cl(M) adalah ruang Baire; (3) Terapkan pada ℚ ⊔ [0, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℚ ⊔ [0, 1], komponen terbuka ℚ adalah kategori pertama sehingga X gagal menjadi ruang Baire meskipun memuat subruang terbuka kompak [0, 1]. Jawaban: X bukan ruang Baire global. Latihan: Tentukan himpunan titik kategori pertama pada ruang {0} ∪ (ℚ ∩ (0, 1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema dekomposisi Banach lengkap akan diperdalam pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani contoh lokal dengan klasifikasi ruang global.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memuat satu terbuka kompak sudah cukup menjamin seluruh ruang bersifat Baire.</p>

  </details>

  <details>
  <summary><h3>E. Contoh ruang Hausdorff bukan Baire yang tak terhitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan contoh bukan Baire melampaui ruang terhitung. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Produk ℚ × ℝ (Steen &amp; Seebach, 1978)</li>
    <li>Ruang irasional ditambah satu titik atau subruang padat meager</li>
    <li>Kegagalan sifat Baire pada grup topologis tak lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada X = ℚ × ℝ, irisannya dengan proyeksi ke ℚ memaksa X = ⋃_{q∈ℚ} ({q} × ℝ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) Setiap irisan {q} × ℝ tertutup di ℚ × ℝ; (2) Setiap bola terbuka memuat banyak q berbeda sehingga int({q} × ℝ) = ∅; (3) Simpulkan X kategori pertama meski berkardinalitas kontinum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ℚ × ℝ, untuk titik (0, 0) dan lingkungan terbuka ((−ε, ε) ∩ ℚ) × (−ε, ε), selalu terdapat rasional q ≠ 0 di dalamnya sehingga lingkungan tidak termuat di {0} × ℝ. Jawaban: ℚ × ℝ bukan ruang Baire. Latihan: Buktikan bahwa X × Y bukan ruang Baire apabila X bukan ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sifat Baire pada hasil kali ruang Baire penuh berada di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa kardinalitas kontinum tidak menjamin status Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan himpunan tak terhitung dengan himpunan kategori kedua.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Struktur Komponen Baire dan Teorema Kategori Baire Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan bentuk umum teorema kategori pada ruang yang secara topologis lengkap (G_δ rapat dan ruang Čech-complete) serta menelaah kelestarian sifat Baire di bawah transformasi terbuka.</p>

  <details>
  <summary><h3>A. Subruang G_δ rapat dalam ruang Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sifat Baire diwariskan kepada setiap subruang G_δ yang rapat di dalam ruang Baire. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakterisasi G = ⋂_{n=1}^∞ Wₙ dengan Wₙ terbuka rapat (Munkres, 2000)</li>
    <li>Pengangkatan terbuka rapat relatif Uₙ = Vₙ ∩ G ke ruang induk X</li>
    <li>Kontras dengan subruang tertutup umum yang belum tentu mewarisi sifat Baire</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan X ruang Baire dan G = ⋂_{n=1}^∞ Wₙ dengan setiap Wₙ terbuka rapat di X. Ambil barisan {Uₙ} himpunan terbuka rapat relatif di G; maka Uₙ = Vₙ ∩ G untuk Vₙ terbuka di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Tunjukkan Vₙ ∩ Wₙ terbuka rapat di X (karena bila O terbuka tak kosong di X, O ∩ G ≠ ∅ memotong Uₙ); (2) Terapkan definisi ruang Baire pada X untuk memperoleh ⋂ (Vₙ ∩ Wₙ) rapat di X; (3) Karena irisan itu termuat di G, simpulkan ⋂ Uₙ rapat di G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan bilangan irasional 𝕀 = ℝ \ ℚ adalah irisan terhitung W_q = ℝ \ {q} yang terbuka rapat di ℝ. Jawaban: 𝕀 mewarisi sifat Baire dari ℝ (dan nantinya dimetrisasi lengkap pada Bab 14). Latihan: Buktikan bahwa ℝ \ 𝔸 (komplemen bilangan aljabar) juga merupakan ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus subruang terbuka tak kosong sudah dibuktikan tuntas pada Bab 4.E; subruang tertutup sembarang dari ruang Baire belum tentu Baire (Steen &amp; Seebach, 1978).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju ruang Čech-complete di Bab 7.E dan karakterisasi ruang Polish di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap subruang G_δ (termasuk yang tidak rapat) dari ruang Baire sembarang selalu mewarisi sifat Baire.</p>

  </details>

  <details>
  <summary><h3>B. Subruang F_σ dan kegagalan pewarisan pada subruang rapat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa ℚ (himpunan F_σ rapat di ℝ) gagal mewarisi sifat Baire. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontras G_δ rapat vs F_σ rapat (Carothers, 2000)</li>
    <li>Dualitas komplementasi antara Baire dan meager</li>
    <li>Implikasi bagi analisis himpunan titik kontinu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan F_σ berbentuk ⋃_{n=1}^∞ Fₙ dengan Fₙ tertutup; bila setiap Fₙ tanpa interior dalam subruang, subruang tersebut otomatis kategori pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Nyatakan ℚ = ⋃_{q∈ℚ} {q} sebagai F_σ di ℝ; (2) Periksa interior relatif setiap {q} di ℚ; (3) Bandingkan dengan 𝕀 yang G_δ di ℝ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ℝ, ℚ adalah F_σ rapat yang bukan Baire, sedangkan ℝ \ ℚ adalah G_δ rapat yang merupakan ruang Baire. Jawaban: jenis Borel (G_δ vs F_σ) menentukan pewarisan sifat Baire. Latihan: Tentukan apakah himpunan bilangan diadik D = {k/2ⁿ : k ∈ ℤ, n ∈ ℕ} merupakan ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi penuh himpunan Borel di luar cakupan (Bab 14 hanya membahas G_δ lengkap).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan motivasi pembedaan tipe F_σ dan G_δ di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap subruang rapat dari ℝ mewarisi sifat Baire.</p>

  </details>

  <details>
  <summary><h3>C. Pemetaan terbuka kontinu dan citra ruang Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kelestarian sifat Baire di bawah fungsi surjektif kontinu dan terbuka. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema citra kontinu terbuka dari ruang Baire (Willard, 1970)</li>
    <li>Peran sifat surjektif dan keterbukaan pra-citra rapat</li>
    <li>Saksi kegagalan untuk fungsi kontinu tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f : X → Y kontinu, terbuka, dan surjektif, serta U ⊂ Y terbuka rapat, maka f⁻¹(U) terbuka rapat di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Ambil terbuka tak kosong V ⊂ X; (2) Karena f terbuka, f(V) terbuka tak kosong di Y; (3) Karena U rapat, f(V) ∩ U ≠ ∅ sehingga V ∩ f⁻¹(U) ≠ ∅; (4) Dengan sifat Baire X, ⋂ f⁻¹(Uₙ) = f⁻¹(⋂ Uₙ) rapat di X; (5) Karena f kontinu surjektif, ⋂ Uₙ rapat di Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyeksi π₁ : ℝ × ℝ → ℝ kontinu, terbuka, dan surjektif sehingga memetakan ruang Baire ℝ² ke ruang Baire ℝ. Jawaban: citra proyeksi selalu Baire. Latihan: Berikan contoh pemetaan kontinu surjektif dari ruang diskrit ℕ ke ℚ dan jelaskan mengapa sifat Baire tidak lestari.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan kuosien umum tidak selalu menjaga sifat Baire.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna untuk proyeksi ruang produk di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus syarat 'terbuka' pada teorema citra ruang Baire.</p>

  </details>

  <details>
  <summary><h3>D. Ruang Baire lokal dan karakterisasi melalui lingkungan terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sifat Baire merupakan sifat lokal topologis. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ruang Baire lokal (Munkres, 2000)</li>
    <li>Ekuivalensi Baire lokal dan Baire global</li>
    <li>Aplikasi pada manifold topologis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X adalah ruang Baire jika dan hanya jika setiap titik x ∈ X memiliki lingkungan terbuka V yang merupakan ruang Baire.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Arah maju jelas dengan memilih V = X; (2) Arah balik: misalkan {Uₙ} terbuka rapat di X dan W terbuka tak kosong; (3) Pilih x ∈ W dan lingkungan terbuka Baire V dari x; (4) Maka W ∩ V terbuka tak kosong di V, dan Uₙ ∩ V terbuka rapat di V; (5) Irisan (W ∩ V) ∩ ⋂ Uₙ tak kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap manifold topologis berdimensi n secara lokal homeomorfik dengan ℝⁿ yang merupakan ruang Baire lengkap. Jawaban: setiap manifold topologis adalah ruang Baire. Latihan: Buktikan pernyataan yang sama untuk ruang yang merupakan gabungan terbuka ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat lokal ini tidak otomatis berlaku untuk kelengkapan metrik tanpa metrisasi ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penerapan Baire ke geometri diferensial dan manifold.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sifat Baire hanya bisa dibuktikan secara global tanpa menutupi dengan lingkungan terbuka.</p>

  </details>

  <details>
  <summary><h3>E. Ruang Čech-complete sebagai payung umum metrik lengkap dan LCH</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep Čech-complete untuk menyatukan Baire I dan Baire II. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Čech-complete lewat penyematan G_δ dalam kompaktifikasi Stone–Čech atau kompak Hausdorff (Willard, 1970)</li>
    <li>Menyatukan ruang metrik lengkap dan ruang LCH</li>
    <li>Status sebagai ruang Baire kuat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang Tychonoff X disebut Čech-complete bila X merupakan subruang G_δ dalam beberapa (setara: setiap) kompaktifikasi Hausdorff βX.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur: (1) Karena βX kompak Hausdorff, βX ruang Baire (Baire II); (2) Karena X rapat dan G_δ di βX, gunakan teorema subruang G_δ rapat (subbab A); (3) Simpulkan X ruang Baire.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap ruang LCH terbuka di dalam kompaktifikasi satu titiknya X*, sehingga termasuk G_δ rapat di X*. Jawaban: setiap LCH adalah Čech-complete dan karenanya ruang Baire. Latihan: Verifikasi bahwa ℝ adalah G_δ rapat dalam ℝ* ≅ S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh kompaktifikasi Stone–Čech βX berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh cabang teorema kategori Baire dalam satu struktur besar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan Čech-complete dengan ruang kompak Hausdorff.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema Kategori Banach dan Dekomposisi Ruang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teorema kategori Banach yang memisahkan bagian kategori pertama dan bagian ruang Baire secara kanonik pada setiap ruang topologis.</p>

  <details>
  <summary><h3>A. Himpunan terbuka kategori pertama dan lema penggabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa gabungan sembarang himpunan terbuka kategori pertama tetap kategori pertama. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Kategori Banach 1930 (Steen &amp; Seebach, 1978)</li>
    <li>Berbeda dari gabungan tak terhitung nowhere dense biasa</li>
    <li>Peran sifat keterbukaan dan aksioma pilihan lewat koleksi saling lepas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika {U_α}_{α∈A} adalah keluarga sembarang himpunan terbuka di X yang masing-masing kategori pertama, maka W = ⋃_{α∈A} U_α juga kategori pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Garis besar bukti: (1) Gunakan Lemma Zorn untuk memilih koleksi maksimal {V_β} himpunan terbuka tak kosong saling lepas di dalam W yang masing-masing termuat di salah satu U_α; (2) Gabungan G = ⋃ V_β rapat di W sehingga W \ G nowhere dense; (3) Setiap V_β = ⋃_{n=1}^∞ F_{β,n} dengan F_{β,n} nowhere dense; (4) Karena V_β saling lepas dan terbuka, Hₙ = ⋃_β F_{β,n} nowhere dense untuk tiap n; (5) W = (W \ G) ∪ ⋃ Hₙ kategori pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam ruang tak terhitung diskrit yang digabung dengan salinan tak terhitung dari ℚ, gabungan seluruh terbuka salinan ℚ tetap kategori pertama meskipun indeksnya tak terhitung. Jawaban: teorema Banach berlaku untuk indeks tak terhitung. Latihan: Jelaskan di mana keterlepasan himpunan terbuka V_β dipakai agar ⋃_β F_{β,n} tetap nowhere dense.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila U_α bukan terbuka (contoh: ℝ = ⋃_{x∈ℝ} {x}).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi dekomposisi ruang di subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan tak terhitung himpunan kategori pertama selalu kategori kedua.</p>

  </details>

  <details>
  <summary><h3>B. Dekomposisi kanonik ruang topologis X = M ∪ B</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan setiap ruang topologis menjadi terbuka meager terbesar dan tertutup Baire. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi M(X) = gabungan semua terbuka kategori pertama (Willard, 1970)</li>
    <li>Sifat B(X) = X \ M(X) sebagai ruang Baire di setiap terbuka relatif</li>
    <li>Keunikan batas cl(M) \ M</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetapkan M(X) = ⋃{U terbuka di X : U kategori pertama} dan B(X) = X \ M(X). Maka M(X) terbuka kategori pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Bangun M(X) dari Teorema Kategori Banach; (2) Ambil W terbuka di X dengan W ∩ B(X) ≠ ∅; (3) Pastikan W ∩ B(X) bukan kategori pertama di B(X); (4) Simpulkan B(X) ruang Baire.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℚ ⊔ [0, 1], M(X) = ℚ merupakan terbuka meager terbesar dan B(X) = [0, 1] adalah bagian ruang Bairenya. Jawaban: dekomposisi menghasilkan ℚ ⊔ [0, 1] tepat pada batas komponen. Latihan: Tentukan M(X) dan B(X) untuk X = ((−∞, 0) ∪ (0, ∞)) ⊔ (ℚ ∩ [−1, 1]).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada ruang Baire murni, M(X) = ∅ dan B(X) = X.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan titik Baire di Bab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap B(X) selalu terbuka; kenyataannya B(X) selalu tertutup.</p>

  </details>

  <details>
  <summary><h3>C. Karakterisasi ruang Baire melalui ketidakadaan terbuka meager</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan uji ekuivalen ruang Baire berbasis bagian terbuka tak kosong. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>X Baire ⇔ M(X) = ∅ (Munkres, 2000)</li>
    <li>Kegunaan dalam membuktikan teorema alternatif</li>
    <li>Hubungan langsung dengan kategori kedua</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X adalah ruang Baire jika dan hanya jika tidak ada himpunan terbuka tak kosong U ⊂ X yang merupakan himpunan kategori pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Jika X Baire, setiap terbuka tak kosong U adalah ruang Baire (Bab 7.A) sehingga tak mungkin kategori pertama; (2) Sebaliknya, jika ada terbuka tak kosong V disjoint dari ⋂ Uₙ rapat, maka V = ⋃ (V \ Uₙ) adalah terbuka kategori pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam ℝ, setiap terbuka tak kosong memuat interval (a, b) yang menurut Baire tidak dapat ditulis sebagai gabungan terhitung tertutup tanpa interior. Jawaban: M(ℝ) = ∅ sehingga ℝ ruang Baire. Latihan: Buktikan bahwa ruang bukan Baire pasti memuat minimal satu lingkungan terbuka kategori pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah fakta bahwa X sendiri bisa kategori kedua tanpa menjadi ruang Baire (contoh: ℚ ⊔ [0, 1]).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan tajam kategori kedua vs ruang Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'X kategori kedua' dengan 'X adalah ruang Baire'.</p>

  </details>

  <details>
  <summary><h3>D. Ruang kategori kedua yang bukan ruang Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan secara tegas sifat kategori kedua global dari sifat ruang Baire. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis ℚ ⊔ [0, 1] sebagai kategori kedua non-Baire (Steen &amp; Seebach, 1978)</li>
    <li>Tabel perbandingan Baire vs kategori kedua vs residual</li>
    <li>Kesalahan umum pada buku teks pengantar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>X kategori kedua berarti X bukan gabungan terhitung nowhere dense di X; X ruang Baire berarti setiap terbuka tak kosong di X kategori kedua.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda: (1) Uji apakah X kategori kedua secara global; (2) Cari apakah ada satu terbuka tak kosong U ⊂ X yang kategori pertama; (3) Bila ada, X kategori kedua tetapi bukan ruang Baire.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℚ ⊔ [0, 1], X kategori kedua karena [0, 1] kategori kedua di X, tetapi U = ℚ terbuka dan kategori pertama sehingga X bukan ruang Baire. Jawaban: semua ruang Baire tak kosong kategori kedua, tetapi kebalikannya salah. Latihan: Buat ruang terhubung yang kategori kedua tetapi bukan ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang homogen topologis (seperti grup topologis) memang memenuhi kesetaraan kedua sifat ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah miskonsepsi kategori dari Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membuktikan satu terbuka tak kosong kategori kedua sudah cukup membuat ruang menjadi Baire.</p>

  </details>

  <details>
  <summary><h3>E. Grup topologis dan dikotomi kategori kedua vs Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pada grup topologis sifat homogenitas menyamakan ruang Baire dan kategori kedua. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Translasi g·U sebagai homeomorfisme (Willard, 1970)</li>
    <li>Bila X kategori kedua, tidak mungkin ada terbuka meager</li>
    <li>Dampak pada teorema homomorfisme terbuka</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam grup topologis G, setiap translasi kiri L_g(x) = gx merupakan homeomorfisme sehingga memetakan himpunan kategori pertama ke kategori pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Misalkan G memiliki satu terbuka tak kosong U yang kategori pertama; (2) Untuk sembarang x ∈ G, xU juga terbuka kategori pertama; (3) Dengan Teorema Kategori Banach, G = ⋃_{x∈G} xU menjadi kategori pertama; (4) Kontradiksi jika G kategori kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grup (ℚ, +) kategori pertama, sedangkan (ℝ, +) kategori kedua sekaligus ruang Baire. Jawaban: grup topologis kategori kedua pasti ruang Baire. Latihan: Jelaskan mengapa grup (ℤ, +) diskrit bersifat ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Pettis di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung ke teorema pemetaan terbuka Banach pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan dikotomi ini pada ruang tanpa struktur translasi homogen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Kontinu Nowhere Differentiable (Weierstrass–Banach)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teorema kategori Baire secara dramatis untuk membuktikan bahwa fungsi kontinu yang tidak terdiferensialkan di mana pun bukan anomali langka, melainkan generik di C([0, 1]).</p>

  <details>
  <summary><h3>A. Pengaturan ruang fungsi C([0, 1]) dan norma supremum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan ruang Banach C([0, 1]) sebagai tempat teorema kategori Baire bekerja. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan (C([0, 1]), d_∞) (Carothers, 2000)</li>
    <li>Karakteristik fungsi Lipschitz dan diferensiabilitas</li>
    <li>Arti istilah 'generik' atau 'tipikal' secara Baire</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang C([0, 1]) dilengkapi norma ||f||_∞ = sup_{x∈[0, 1]} |f(x)| merupakan ruang metrik lengkap sehingga ruang Baire.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip eksistensi Baire: Untuk membuktikan keberadaan objek dengan sifat P tanpa konstruksi eksplisit, cukup buktikan himpunan komplemen {f : ¬P(f)} adalah kategori pertama (meager).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Eₙ tertutup nowhere dense dan memuat semua fungsi yang terdiferensialkan di minimal satu titik, maka C([0, 1]) \ ⋃ Eₙ residual dan tak kosong. Jawaban: fungsi tipikal di C([0, 1]) berstatus nowhere differentiable. Latihan: Sebutkan mengapa C([0, 1]) harus memakai metrik d_∞ dan bukan d₁ di sini.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk kontinuitas pada interval tertutup [0, 1]; perluasan ke ℝ menggunakan metrik kompak-terbuka (Bab 19).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi perdana Baire untuk bukti eksistensi non-konstruktif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan 'hampir semua' dalam kategori Baire sebagai 'peluang 1 menurut ukuran Wiener'.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi himpunan tertutup Eₙ dari hasil bagi beda terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang barisan himpunan tertutup Eₙ yang menampung seluruh fungsi terdiferensialkan di suatu titik. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Eₙ = {f ∈ C([0, 1]) : ∃x ∈ [0, 1−1/n], ∀h ∈ (0, 1−x], |f(x+h) − f(x)| ≤ nh} (Munkres, 2000)</li>
    <li>Memastikan fungsi terdiferensialkan di x pasti masuk suatu Eₙ</li>
    <li>Bukti kekompakan [0, 1−1/n] untuk menutup Eₙ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f terdiferensialkan di x₀ ∈ [0, 1). Maka hasil bagi beda (f(x₀+h) − f(x₀))/h terbatas pada (0, 1−x₀] oleh suatu konstanta n ∈ ℕ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti Eₙ tertutup: (1) Ambil f_k ∈ Eₙ dengan f_k → f seragam; (2) Tiap f_k memiliki saksi x_k ∈ [0, 1−1/n]; (3) Karena [0, 1−1/n] kompak, ekstrak subbarisan x_{k_j} → x ∈ [0, 1−1/n]; (4) Lakukan limit j → ∞ pada |f_{k_j}(x_{k_j}+h) − f_{k_j}(x_{k_j})| ≤ nh menggunakan kekontinuan seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f(x) = x² memenuhi |(x+h)² − x²| = |2x + h|h ≤ 3h untuk x, x+h ∈ [0, 1], sehingga f ∈ E₃. Jawaban: setiap fungsi C¹ masuk dalam suatu Eₙ. Latihan: Tunjukkan f(x) = √x termasuk dalam Eₙ untuk x = 1/4 dengan batas n eksplisit.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menguji diferensiabilitas satu sisi (kanan), yang sudah cukup karena diferensiabilitas dua sisi lebih kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Tahap pertama bukti Banach–Mazurkiewicz.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membatasi domain x ∈ [0, 1−1/n] sehingga titik x = 1 mengganggu definisi h lebih dari 0.</p>

  </details>

  <details>
  <summary><h3>C. Aproksimasi poligonal dan fungsi gigi gergaji bergradien tajam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap Eₙ memiliki interior kosong melalui perturbasi gigi gergaji. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema aproksimasi poligonal pada C([0, 1]) (Carothers, 2000)</li>
    <li>Penambahan fungsi gigi gergaji ψ_{M} beramplitudo ε/2 dan kemiringan lebih dari n + M</li>
    <li>Menjaga jarak seragam kurang dari ε sambil menghancurkan batas hasil bagi beda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan f ∈ C([0, 1]) dan ε lebih dari 0, pilih poligonal p dengan ||f − p||_∞ kurang dari ε/2 dan kemiringan maksimum M. Tambahkan gigi gergaji s(x) dengan ||s||_∞ = ε/2 dan |s'(x)| = K lebih dari n + M + 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Set g = p + s; (2) Hitung ||f − g||_∞ ≤ ||f − p||_∞ + ||s||_∞ kurang dari ε; (3) Pada setiap titik x ∈ [0, 1−1/n], pilih langkah h kecil pada segmen linear gigi gergaji yang memuat x; (4) Dengan ketaksamaan segitiga terbalik, |(g(x+h) − g(x))/h| ≥ K − M lebih dari n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f ≡ 0, n = 5, ε = 0,2, pilih gigi gergaji beramplitudo 0,1 dan periode 0,02 sehingga kemiringan bernilai ±20 lebih dari 5. Maka ||g||_∞ = 0,1 kurang dari 0,2 dan g ∉ E₅. Jawaban: int(Eₙ) = ∅ untuk semua n ∈ ℕ. Latihan: Hitung periode gigi gergaji agar kemiringannya melebihi 100 saat amplitudo 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada titik sudut gigi gergaji sendiri, cukup pilih langkah h ke kanan yang berada pada segmen berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konstruksi Weierstrass dengan metode kategori Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gradien besar saja cukup tanpa menjamin bahwa gradien kanan lebih dari n berlaku pada setiap x ∈ [0, 1−1/n].</p>

  </details>

  <details>
  <summary><h3>D. Kesimpulan Banach–Mazurkiewicz dan sifat generik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan ketertutupan dan interior kosong Eₙ melalui Teorema Kategori Baire. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungan terhitung E = ⋃_{n=1}^∞ Eₙ adalah kategori pertama (Kreyszig, 1978)</li>
    <li>Komplemen C([0, 1]) \ E adalah residual dan rapat di C([0, 1])</li>
    <li>Kontras dengan fungsi terdiferensialkan yang sangat 'langka'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Teorema Baire I pada C([0, 1]), E = ⋃ Eₙ memiliki interior kosong dan komplemennya rapat di C([0, 1]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kesimpulan: (1) Himpunan ND = {f ∈ C([0, 1]) : f tidak punya turunan hingga di mana pun di [0, 1)} memuat C([0, 1]) \ E; (2) Setiap fungsi kontinu f dapat didekati seragam sedekat mungkin oleh fungsi nowhere differentiable.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = sin(x) dan ε = 10⁻⁶, terdapat g ∈ ND dengan sup_{x∈[0,1]} |sin(x) − g(x)| kurang dari 10⁻⁶. Jawaban: fungsi yang mulus sangat langka secara topologis di C([0, 1]). Latihan: Jelaskan mengapa bukti ini tidak menghasilkan satu rumus eksplisit g(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi kontinu yang tak punya turunan satu sisi tak hingga (memerlukan penguatan Mazurkiewicz).</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu puncak aplikasi Baire pada analisis real.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 'rapat' berarti tidak ada lagi fungsi poligonal di dekat g.</p>

  </details>

  <details>
  <summary><h3>E. Perluasan ke fungsi tak monoton pada setiap subinterval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat bagaimana metode kategori yang sama membuktikan kegagalan kemonotonan lokal. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan Mₙ = {f : f monoton pada suatu interval tertutup panjang ≥ 1/n} (Carothers, 2000)</li>
    <li>Menunjukkan Mₙ tertutup dan nowhere dense</li>
    <li>Fungsi tipikal di C([0, 1]) gagal monoton di setiap interval terbuka</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetapkan M_{a,b} = {f ∈ C([0, 1]) : f monoton naik atau turun pada [a, b]} untuk pasangan rasional a kurang dari b di [0, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Verifikasi M_{a,b} tertutup di bawah konvergensi seragam; (2) Tambahkan osilasi kecil beramplitudo ε/2 di dalam (a, b) agar f tidak lagi monoton; (3) Ambil gabungan terhitung atas semua (a, b) ∈ ℚ² dengan a kurang dari b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada [0, 1/2], tambahkan sin(200πx) dikali ε/2 pada fungsi f(x) = x. Nilai naik-turun di sekitar x = 0,0025 dan 0,0075 mematahkan kemonotonan. Jawaban: himpunan fungsi monoton pada suatu interval terbuka adalah meager. Latihan: Buktikan M_{a,b} tertutup di (C([0, 1]), d_∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan ke variasi terbatas (bounded variation) mengikuti pola serupa melalui batas total variasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas skema kategori pada analisis real.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sifat tidak monoton sudah otomatis mengikuti nowhere differentiable tanpa pembuktian tambahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Keterbatasan Titik Kontinuitas dan Teorema Baire tentang Fungsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teorema asli Baire (1899) tentang struktur himpunan titik kontinuitas dari fungsi batas barisan fungsi kontinu dan implikasinya bagi ketidakmungkinan fungsi karakteristik ℚ sebagai fungsi kelas Baire 1.</p>

  <details>
  <summary><h3>A. Osilasi fungsi dan himpunan titik kontinuitas bertipe G_δ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa himpunan titik kontinuitas setiap fungsi f : X → Y (dengan Y metrik) wajib bertipe G_δ. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi osilasi ω_f(x) (Munkres, 2000)</li>
    <li>Ekuivalensi f kontinu di x ⇔ ω_f(x) = 0</li>
    <li>Bentuk G_δ dari {x : ω_f(x) kurang dari 1/n}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f : X → (Y, d), osilasi pada himpunan A adalah diam(f(A)), dan osilasi di titik x adalah ω_f(x) = inf{diam(f(U)) : U terbuka, x ∈ U}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti G_δ: (1) Definisikan Uₙ = {x ∈ X : ω_f(x) kurang dari 1/n}; (2) Buktikan Uₙ terbuka karena bila ω_f(x) kurang dari 1/n, terdapat terbuka V ∋ x dengan diam(f(V)) kurang dari 1/n sehingga seluruh V ⊂ Uₙ; (3) Perhatikan Cont(f) = ⋂_{n=1}^∞ Uₙ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi Thomae f(p/q) = 1/q pada ℚ dan 0 pada irasional memiliki Uₙ = ℝ \ {p/q : q ≤ n} (terbuka rapat). Irisannya Cont(f) = 𝕀 bertipe G_δ. Jawaban: himpunan titik kontinuitas fungsi Thomae adalah irasional. Latihan: Hitung ω_f(x) untuk fungsi tangga f(x) = ⌊x⌋ pada x ∈ ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi Y metrik dipakai untuk menjamin definisi diameter diam(f(U)) bermakna.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar klasifikasi fungsi batas titik demi titik di subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan titik diskontinuitas selalu bertipe G_δ (padahal selalu F_σ).</p>

  </details>

  <details>
  <summary><h3>B. Ketidakmungkinan fungsi Dirichlet sebagai limit titik demi titik fungsi kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara langsung bahwa fungsi karakteristik ℚ tidak pernah merupakan limit titik demi titik dari barisan fungsi kontinu. (Baire, 1899; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Dirichlet χ_ℚ (Baire, 1899)</li>
    <li>Argumen G_δ vs F_σ pada ℝ</li>
    <li>Aplikasi Teorema Kategori Baire pada Cont(f)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan χ_ℚ(x) = 1 untuk x ∈ ℚ dan 0 untuk x ∈ 𝕀. Jika χ_ℚ = lim fₙ dengan fₙ kontinu, maka himpunan titik kontinuitasnya harus rapat (subbab C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontradiksi cepat: (1) Jika Cont(χ_ℚ) harus memuat G_δ rapat, sedangkan kenyataannya Cont(χ_ℚ) = ∅, terjadi kontradiksi; (2) Atau andaikan ℚ bertipe G_δ; karena ℚ rapat di ℝ, maka ℚ ∩ (ℝ \ ℚ) = ∅ merupakan irisan dua himpunan G_δ rapat, bertentangan dengan sifat Baire ℝ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak ada barisan fungsi kontinu fₙ : ℝ → ℝ yang memenuhi lim_{n→∞} fₙ(x) = 1 untuk semua x rasional dan 0 untuk semua x irasional. Jawaban: χ_ℚ bukan fungsi kelas Baire 1. Latihan: Buktikan bahwa ℚ bukan himpunan G_δ di ℝ memakai Teorema Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>χ_ℚ tetap merupakan limit berulang dua kali (fungsi kelas Baire 2): lim_m lim_n (cos(m!πx))^{2n}.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas kelas limit kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira χ_ℚ gagal hanya karena ia tidak terbatas (padahal nilainya hanya 0 dan 1).</p>

  </details>

  <details>
  <summary><h3>C. Teorema Besar Baire: titik kontinuitas fungsi kelas Baire 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa batas titik demi titik barisan fungsi kontinu pada ruang Baire memiliki titik kontinuitas rapat. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi kelas Baire 1 (Baire, 1899; Carothers, 2000)</li>
    <li>Himpunan F_{n,k} tertutup dan perannya untuk mencari titik berosilasi kurang dari ε</li>
    <li>Kesimpulan Cont(f) bertipe G_δ rapat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika fₙ : X → (Y, d) kontinu dan f(x) = lim_{n→∞} fₙ(x) untuk semua x ∈ X (dengan X ruang Baire), maka untuk setiap ε lebih dari 0 himpunan {x : ω_f(x) ≤ ε} memiliki interior rapat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Garis besar bukti: (1) Untuk ε lebih dari 0, set F_N = {x : ∀m, n ≥ N, d(fₙ(x), f_m(x)) ≤ ε/3}; (2) Tiap F_N tertutup dan X = ⋃ F_N; (3) Pada setiap terbuka tak kosong W, menurut sifat Baire terdapat N dengan int(W ∩ F_N) ≠ ∅; (4) Ambil x₀ di interior V tersebut; untuk N tetap dan y ∈ V, d(f(y), f(x₀)) ≤ d(f(y), f_N(y)) + d(f_N(y), f_N(x₀)) + d(f_N(x₀), f(x₀)) ≤ ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi turunan f'(x) dari sembarang fungsi terdiferensialkan f : ℝ → ℝ merupakan limit dari fₙ(x) = n(f(x+1/n) − f(x)), sehingga f' termasuk kelas Baire 1. Jawaban: setiap turunan fungsi real pasti kontinu di himpunan G_δ rapat. Latihan: Terapkan teorema ini pada fungsi tangga f(x) = ⌊x⌋ dengan aproksimasi linear kontinu.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila f : ℝ → ℝ tidak kontinu di mana pun pada suatu interval, f tidak mungkin merupakan turunan suatu fungsi di interval itu.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu hasil terdalam dari disertasi Baire (1899).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan titik kontinuitas fungsi kelas Baire 1 harus berukuran penuh Lebesgue.</p>

  </details>

  <details>
  <summary><h3>D. Konsekuensi bagi fungsi dengan himpunan titik diskontinuitas tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan himpunan yang dapat atau tidak dapat menjadi titik diskontinuitas fungsi real. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan titik diskontinuitas selalu bertipe F_σ (Munkres, 2000)</li>
    <li>Contoh: fungsi Thomae diskontinu tepat di ℚ (bertipe F_σ)</li>
    <li>Ketidakmungkinan fungsi kontinu tepat di ℚ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang fungsi f : ℝ → ℝ, Disc(f) = ℝ \ Cont(f) adalah gabungan terhitung himpunan tertutup (F_σ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji realisasi: (1) Apakah himpunan S bertipe F_σ di ℝ? (2) Bila tidak (misalnya S = 𝕀), tidak ada fungsi f : ℝ → ℝ dengan Disc(f) = S; (3) Bila S = ℚ, fungsi Thomae menjadi saksinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak ada fungsi f : ℝ → ℝ yang kontinu tepat di ℚ dan diskontinu di seluruh 𝕀, karena jika ada maka ℚ harus bertipe G_δ. Jawaban: ℚ mustahil menjadi Cont(f). Latihan: Buat fungsi f : ℝ → ℝ yang diskontinu tepat pada himpunan {1/n : n ∈ ℕ} ∪ {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan untuk mengonstruksi fungsi dengan Disc(f) = S untuk sembarang F_σ memerlukan penguraian tertutup terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan klasik keterbalikan struktur Cont(f).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi dengan himpunan diskontinuitas terhitung pasti tak terintegralkan Riemann.</p>

  </details>

  <details>
  <summary><h3>E. Himpunan kontinu serempak dan prinsip kondensasi singularitas lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat bentuk sederhana teorema osilasi untuk limit ganda dan kontinuitas terpisah. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Baire tentang fungsi kontinu terpisah f(x, y) (Willard, 1970)</li>
    <li>Reduksi dari kontinuitas terpisah ke kelas Baire 1</li>
    <li>Eksistensi titik kontinuitas gabungan rapat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f : X × Y → ℝ kontinu pada setiap variabel secara terpisah (X ruang Baire, Y metrik separabel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Aproksimasi fungsi pada variabel y melalui interpolasi/tetangga terdekat di subhimpunan rapat terhitung; (2) Nyatakan sifat osilasi pada bola terbuka di X × Y; (3) Terapkan kategori Baire pada X untuk menjamin titik kontinuitas gabungan rapat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f(x, y) = 2xy/(x² + y²) dengan f(0, 0) = 0 kontinu terpisah di semua titik, tetapi gagal kontinu gabungan di (0, 0). Namun titik kontinuitas gabungannya tetap rapat di ℝ². Jawaban: kegagalan kontinuitas gabungan hanya dapat terjadi pada himpunan tipis. Latihan: Tentukan himpunan titik kontinuitas gabungan untuk fungsi di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema penuh Namioka untuk ruang kompak umum tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis dua variabel dengan teorema fungsi Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kontinuitas terpisah menjamin kontinuitas gabungan di setiap titik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pilar Analisis Fungsional: Tiga Teorema Besar Berbasis Baire</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana teorema kategori Baire menopang seluruh pilar analisis fungsional linear: Prinsip Keterbatasan Seragam, Teorema Pemetaan Terbuka, dan Teorema Grafik Tertutup.</p>

  <details>
  <summary><h3>A. Prinsip Keterbatasan Seragam (Banach–Steinhaus)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa keluarga operator linear kontinu yang terbatas titik demi titik pada ruang Banach pasti terbatas seragam. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis kelengkapan domain X (Kreyszig, 1978)</li>
    <li>Dekomposisi X = ⋃_{n=1}^∞ Fₙ dengan Fₙ = {x : sup ||T_α(x)|| ≤ n}</li>
    <li>Eksistensi bola tertutup B(x₀, r) ⊂ F_N dan pemakaian linearitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan X ruang Banach, Y ruang bernorma, dan {T_α}_{α∈A} keluarga operator linear kontinu T_α : X → Y. Jika sup_α ||T_α(x)|| terhingga untuk setiap x ∈ X, maka sup_α ||T_α|| terhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Tetapkan Fₙ = ⋂_α {x ∈ X : ||T_α(x)|| ≤ n}; (2) Karena tiap T_α kontinu, Fₙ tertutup; (3) Menurut hipotesis, X = ⋃ Fₙ; (4) Dengan Baire I pada X, terdapat N dan bola tertutup B(x₀, r) ⊂ F_N; (5) Untuk ||u|| ≤ 1, tulis r·u = (x₀ + r·u) − x₀ sehingga ||T_α(u)|| ≤ 2N/r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang ℓ², fungsional T_n(x) = ∑_{k=1}^n x_k memiliki norma operator ||T_n|| = √n → ∞. Untuk barisan x = (1/k) ∈ ℓ², nilai T_n(x) divergen ke ∞ sehingga hipotesis keterbatasan titik demi titik tidak terpenuhi. Jawaban: ketidakberbatasan seragam ||T_n|| memaksa adanya x ∈ ℓ² dengan sup_n |T_n(x)| = ∞. Latihan: Buktikan tidak ada konstanta M yang membatasi ||T_n|| jika T_n(x) = n·x_n di c₀₀, lalu jelaskan mengapa c₀₀ bukan ruang Banach.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan kelengkapan ruang kodomain Y.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung utama antara kategori Baire dan analisis fungsional.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kelengkapan ruang domain X saat memakai Banach–Steinhaus.</p>

  </details>

  <details>
  <summary><h3>B. Akibat: batas lemah dan divergennya deret Fourier kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan Banach–Steinhaus untuk membuktikan keberadaan fungsi kontinu yang deret Fouriernya divergen di suatu titik. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan terbatas lemah dalam ruang bernorma pasti terbatas kuat (Kreyszig, 1978)</li>
    <li>Operator jumlah parsial Fourier Sₙ(f)(0) = (1/π) ∫_{-π}^π f(t) Dₙ(t) dt</li>
    <li>Pertumbuhan logaritmik norma ||Sₙ|| ~ (4/π²) ln n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f ∈ C([−π, π]) periodik, fungsional evaluasi di 0 adalah Λₙ(f) = Sₙ(f)(0) dengan norma operator ||Λₙ|| = (1/π) ∫_{-π}^π |Dₙ(t)| dt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tunjukkan konstanta Lebesgue Lₙ = ||Λₙ|| → ∞ saat n → ∞; (2) Terapkan kontrapositif Banach–Steinhaus pada ruang Banach C_{per}([−π, π]); (3) Simpulkan terdapat f kontinu dengan sup_n |Sₙ(f)(0)| = ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konstanta Lebesgue tumbuh sekitar (4/π²) ln n + O(1), sehingga ||Λₙ|| tidak terbatas. Menurut Baire, bahkan himpunan fungsi kontinu dengan deret Fourier divergen di 0 bersifat residual. Jawaban: keberadaan contoh du Bois-Reymond menjadi konsekuensi cepat dari Baire. Latihan: Tunjukkan bahwa himpunan {f : sup_n |Sₙ(f)(0)| ≤ M} tertutup dan nowhere dense.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung secara eksplisit koefisien deret Fourier dari fungsi divergen tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi pada deret Fourier klasik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Banach–Steinhaus langsung menghasilkan rumus eksplisit fungsi divergen.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Pemetaan Terbuka (Banach–Schauder)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa operator linear kontinu surjektif antar-ruang Banach selalu memetakan himpunan terbuka menjadi terbuka. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis kelengkapan X dan Y (Kreyszig, 1978)</li>
    <li>Lema citra penutupan bola cl(T(B(0, 1))) memuat bola terbuka B(0, δ)</li>
    <li>Teknik aproksimasi deret konvergen mutlak di X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika T : X → Y operator linear kontinu dan surjektif antara dua ruang Banach, maka T adalah pemetaan terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti: (1) Y = ⋃_{n=1}^∞ cl(T(B(0, n))); (2) Dengan Baire I pada Y, terdapat n dan bola di cl(T(B(0, n))); (3) Dengan linearitas dan translasi, diperoleh δ lebih dari 0 sehingga B_Y(0, δ) ⊂ cl(T(B_X(0, 1))); (4) Iterasikan aproksimasi ||y − T(x₁ + … + x_k)|| kurang dari δ/2^k menggunakan kelengkapan X untuk memperoleh B_Y(0, δ) ⊂ T(B_X(0, 2)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tinjau operator identitas T : (ℓ¹, ||·||₁) → (ℓ¹, ||·||_∞). T linear, kontinu (||x||_∞ ≤ ||x||₁), dan surjektif. Untuk n ∈ ℕ, vektor x^(n) = (1/n, …, 1/n, 0, …) yang memiliki n² suku pertama bernilai 1/n memenuhi ||x^(n)||_∞ = 1/n → 0 sedangkan ||x^(n)||₁ = n → ∞, sehingga T⁻¹ tidak kontinu dan T bukan pemetaan terbuka. Jawaban: kelengkapan kodomain mutlak diperlukan. Latihan: Jelaskan di mana kelengkapan X dipakai saat menjumlahkan ∑_{k=1}^∞ x_k dalam bukti Banach–Schauder.</p>

  <h4>Batas Cakupan</h4>
  <p>Gagal untuk operator non-linear sembarang atau ruang tidak lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan bagi Teorema Invers Terbatas dan ekuivalensi norma.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sifat terbuka T mengikuti semata-mata dari kontinuitas dan surjektivitas.</p>

  </details>

  <details>
  <summary><h3>D. Teorema Invers Terbatas dan ekuivalensi norma Banach</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil akibat langsung Teorema Pemetaan Terbuka untuk operator bijektif. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinuitas T⁻¹ jika T linear kontinu bijektif antar-ruang Banach (Kreyszig, 1978)</li>
    <li>Prinsip dua norma sebanding pada satu ruang Banach</li>
    <li>Aplikasi pada kestabilan solusi persamaan linear</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ||x||₁ dan ||x||₂ keduanya menjadikan X ruang Banach dan terdapat C lebih dari 0 sehingga ||x||₁ ≤ C||x||₂, maka terdapat c lebih dari 0 sehingga ||x||₂ ≤ c||x||₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Tinjau operator identitas I : (X, ||·||₂) → (X, ||·||₁); (2) Ketaksamaan ||x||₁ ≤ C||x||₂ menjamin I kontinu; (3) I jelas bijektif antar-ruang Banach; (4) Dengan Teorema Invers Terbatas, I⁻¹ kontinu sehingga ada c dengan ||x||₂ ≤ c||x||₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang Banach C([0, 1]) dengan bobot positif kontinu w(x) = 1 + x, dua norma ||f||_∞ dan ||f||_w = sup_{x∈[0,1]} w(x)|f(x)| keduanya lengkap dan memenuhi ||f||_∞ ≤ ||f||_w, sehingga Teorema Invers Terbatas menjamin adanya c lebih dari 0 dengan ||f||_w ≤ c||f||_∞ (secara eksplisit c = 2). Jawaban: kelengkapan kedua norma menjamin ekuivalensi keduanya. Latihan: Terapkan pada dua norma sebanding di ruang Banach L¹([0, 1]) dengan bobot positif kontinu.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk norma yang keduanya lengkap pada himpunan yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Sering dipakai dalam verifikasi keunikan topologi ruang Banach.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai teorema dua norma padahal salah satu normanya gagal lengkap.</p>

  </details>

  <details>
  <summary><h3>E. Teorema Grafik Tertutup dan kriteria kontinuitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan pembuktian kontinuitas operator dengan hanya memeriksa sifat tertutup grafiknya. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi grafik G(T) = {(x, Tx) : x ∈ X} ⊂ X × Y (Kreyszig, 1978)</li>
    <li>Ruang grafik Banach jika G(T) tertutup</li>
    <li>Aplikasi pada operator perkalian dan integral</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X dan Y ruang Banach dan T : X → Y operator linear, maka T kontinu jika dan hanya jika untuk setiap barisan xₙ → x dengan Txₙ → y berlaku Tx = y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Lengkapi X × Y dengan norma ||(x, y)|| = ||x||_X + ||y||_Y (Banach); (2) Karena G(T) tertutup di X × Y, G(T) adalah ruang Banach; (3) Proyeksi π₁ : G(T) → X kontinu, linear, dan bijektif; (4) Dengan Teorema Invers Terbatas, π₁⁻¹(x) = (x, Tx) kontinu sehingga T kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator turunan D : (C¹([0, 1]), ||·||_∞) → (C([0, 1]), ||·||_∞) memiliki grafik tertutup (limit seragam fungsi dan turunannya menghasilkan turunan limit), namun D tidak kontinu karena domain (C¹([0, 1]), ||·||_∞) bukan ruang Banach. Jawaban: grafik tertutup tanpa kelengkapan domain tidak menjamin kontinuitas. Latihan: Buktikan bahwa D memiliki grafik tertutup memakai teorema diferensiasi barisan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk operator terdefinisi di seluruh ruang Banach X.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup trio teorema klasik analisis fungsional berbasis Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan grafik tertutup dengan operator yang memiliki domain tertutup.</p>

  </details>

  <details>
  <summary><h3>F. Dimensi Hamel ruang Banach tak berhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dengan kategori Baire bahwa ruang Banach berdimensi tak hingga tidak dapat memiliki basis aljabar (Hamel) terhitung. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Subruang berdimensi hingga selalu tertutup dan nowhere dense (Kreyszig, 1978)</li>
    <li>Pemisahan ruang Banach X = ⋃_{n=1}^∞ span{e₁, …, eₙ}</li>
    <li>Konsekuensi bahwa basis Hamel wajib tak terhitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan {e₁, e₂, …} adalah basis Hamel terhitung bagi ruang Banach X. Tetapkan Vₙ = span{e₁, …, eₙ}; maka X = ⋃_{n=1}^∞ Vₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Setiap Vₙ subruang berdimensi hingga sehingga tertutup di X; (2) Karena Vₙ ≠ X, setiap Vₙ tidak memuat bola terbuka (int(Vₙ) = ∅); (3) Kontradiksi dengan Teorema Baire I pada X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang Hilbert ℓ², subruang berdimensi dua V₂ = span{e₁, e₂} tidak memuat bola terbuka mana pun di sekitar x = (1, 0, 0, …), karena untuk setiap ε lebih dari 0 vektor u_ε = (1, 0, ε/2, 0, …) berjarak ε/2 dari x namun u_ε ∉ V₂. Pola yang sama berlaku untuk semua Vₙ sehingga ℓ², c₀, dan C([0, 1]) tidak dapat memiliki basis Hamel terhitung. Jawaban: dimensi Hamel ruang Banach tak berhingga wajib tak terhitung. Latihan: Mengapa basis Schauder {eₙ} di ℓ² tidak melanggar teorema ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menentukan nilai kardinalitas persis (kontinum) tanpa tambahan argumen kardinalitas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 6.C (c₀₀) langsung dengan struktur ruang Banach.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan basis Hamel (kombinasi linear hingga) dengan basis Schauder (deret konvergen).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sifat Baire pada Himpunan (Baire Property) dan Aljabar-σ</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji himpunan yang 'hampir terbuka' hingga himpunan kategori pertama, membentuk σ-aljabar yang sangat sejajar dengan himpunan terukur Lebesgue.</p>

  <details>
  <summary><h3>A. Definisi himpunan bersifat Baire (almost open)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan padanan topologis dari keterukuran Lebesgue melalui beda simetris. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>A bersifat Baire ⇔ ∃U terbuka sehingga A Δ U kategori pertama (Carothers, 2000; Willard, 1970)</li>
    <li>Ekuivalensi melalui himpunan tertutup dan tipe G_δ/F_σ</li>
    <li>Makna intuitif 'terbuka mod meager'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beda simetris didefinisikan A Δ B = (A \ B) ∪ (B \ A). Himpunan A ⊂ X memiliki sifat Baire (properti BP) bila terdapat terbuka U ⊂ X sehingga A Δ U kategori pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: (1) Cari himpunan terbuka kandidat U; (2) Hitung A \ U dan U \ A; (3) Pastikan keduanya merupakan gabungan terhitung himpunan nowhere dense.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan rasional ℚ memiliki sifat Baire karena ℚ Δ ∅ = ℚ kategori pertama. Interval setengah terbuka [0, 1) juga bersifat Baire karena [0, 1) Δ (0, 1) = {0} kategori pertama. Jawaban: kedua himpunan memiliki sifat Baire. Latihan: Buktikan setiap himpunan tertutup F memiliki sifat Baire dengan memilih U = int(F).</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dari istilah 'ruang Baire'; 'sifat Baire' adalah atribut subhimpunan di dalam suatu ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pembangunan σ-aljabar Baire pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengacaukan 'himpunan bersifat Baire' dengan 'ruang Baire'.</p>

  </details>

  <details>
  <summary><h3>B. Pembentukan σ-aljabar himpunan bersifat Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa keluarga BP(X) membentuk σ-aljabar yang memuat seluruh himpunan Borel. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penutupan terhadap gabungan terhitung (Willard, 1970)</li>
    <li>Penutupan terhadap komplemen memakai identitas Aᶜ Δ (X \ cl(U)) ⊂ (A Δ U) ∪ ∂U</li>
    <li>Inklusi Bor(X) ⊂ BP(X)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga BP(X) memuat ∅, semua himpunan terbuka, dan semua himpunan kategori pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti penutupan komplemen: (1) Misalkan A Δ U meager; (2) Set V = X \ cl(U) yang terbuka; (3) Perhatikan ∂U = cl(U) \ U selalu tertutup dan nowhere dense; (4) Verifikasi Aᶜ Δ V ⊂ (A Δ U) ∪ ∂U sehingga meager.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan Borel F_σ dan G_δ selalu berada di dalam BP(X) karena terbuka ∈ BP(X) dan BP(X) tertutup terhadap komplemen serta gabungan terhitung. Jawaban: setiap himpunan Borel memiliki sifat Baire. Latihan: Tunjukkan bahwa jika Aₙ Δ Uₙ meager, maka (⋃ Aₙ) Δ (⋃ Uₙ) ⊂ ⋃ (Aₙ Δ Uₙ) juga meager.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas himpunan analitik yang juga memiliki sifat Baire (memerlukan argumen Suslin).</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar langsung dengan teori ukuran Lebesgue (analogi null vs meager).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan batas ∂U = cl(U) \ U ketika mengambil komplemen dari himpunan terbuka U.</p>

  </details>

  <details>
  <summary><h3>C. Himpunan tanpa sifat Baire (analogi himpunan Vitali)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan subhimpunan ℝ yang tidak memiliki sifat Baire menggunakan aksioma pilihan. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi Vitali V ⊂ [0, 1] sebagai himpunan tak bersifat Baire (Carothers, 2000)</li>
    <li>Bukti memakai sifat lokal sifat Baire pada interval terbuka</li>
    <li>Peran translasi rasional yang mempertahankan kategori</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan Vitali V memilih tepat satu wakil dari setiap kelas ekuivalensi x ~ y ⇔ x − y ∈ ℚ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti V ∉ BP(ℝ): (1) Jika V meager, maka ℝ = ⋃_{q∈ℚ} (V + q) menjadi meager (kontradiksi); (2) Jika V Δ U meager dengan U terbuka tak kosong, ambil interval terbuka I ⊂ U; (3) Pilih q ∈ ℚ \ {0} cukup kecil sehingga I ∩ (I + q) ≠ ∅; (4) Karena V dan V + q saling lepas, I ∩ (I + q) termuat di gabungan dua himpunan meager, kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam relasi ekuivalensi Vitali x ~ y ⇔ x − y ∈ ℚ, titik √2 dan √2 + 3/5 berada dalam satu kelas ekuivalensi karena selisihnya 3/5 ∈ ℚ, sedangkan √2 dan √3 berada di kelas berbeda karena √3 − √2 ∉ ℚ. Himpunan Vitali V yang memilih tepat satu wakil dari setiap kelas di [0, 1] gagal terukur Lebesgue sekaligus gagal memiliki sifat Baire di ℝ. Jawaban: aksioma pilihan menghasilkan himpunan patologis baik dalam ukuran maupun kategori. Latihan: Mengapa translasi x ↦ x + q menjaga status kategori pertama?</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan Aksioma Pilihan; dalam model ZF tertentu (Solovay) semua himpunan real memiliki sifat Baire.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesimetrian antara teori ukuran dan kategori Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan Vitali hanya gagal terukur Lebesgue namun masih bersifat Baire.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan tajam: kategori Baire vs ukuran Lebesgue pada ℝ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dekomposisi mengejutkan ℝ = M ∪ N dengan M kategori pertama dan N berukuran Lebesgue nol. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi terbuka rapat W_k berukuran kurang dari 1/k yang memuat ℚ (Carothers, 2000)</li>
    <li>N = ⋂_{k=1}^∞ W_k berstatus G_δ rapat berukuran 0</li>
    <li>M = ℝ \ N berstatus F_σ kategori pertama berukuran penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Enumerasi ℚ = {q₁, q₂, …} dan tetapkan W_k = ⋃_{n=1}^∞ (qₙ − 1/(k·2^{n+1}), qₙ + 1/(k·2^{n+1})).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung ukuran Lebesgue m(W_k) ≤ ∑_{n=1}^∞ 1/(k·2ⁿ) = 1/k; (2) Setiap W_k terbuka dan rapat karena memuat ℚ; (3) Set N = ⋂ W_k sehingga N bertipe G_δ rapat (residual) dan m(N) = 0; (4) Set M = ℝ \ N sehingga M kategori pertama tetapi komplemennya berukuran 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik-titik pada M bersifat 'sangat besar' menurut ukuran Lebesgue (berukuran penuh pada setiap interval) namun 'sangat kecil' menurut kategori Baire (kategori pertama). Jawaban: ukuran nol dan kategori pertama adalah dua gagasan kekecilan yang berbeda. Latihan: Tunjukkan bahwa himpunan Cantor C sekaligus berukuran 0 dan kategori pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Erdős–Sierpiński yang menukar peran ukuran dan kategori di bawah Hipotesis Kontinum.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahpahaman terbesar antara probabilitas/ukuran dan kategori Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'residual' dengan 'berukuran penuh Lebesgue'.</p>

  </details>

  <details>
  <summary><h3>E. Himpunan Cantor dan contoh perbandingan ukuran vs kategori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan daftar empat kombinasi ukuran Lebesgue dan kategori Baire pada subhimpunan ℝ. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel 2×2: kecil/besar menurut ukuran vs kecil/besar menurut kategori (Steen &amp; Seebach, 1978)</li>
    <li>Himpunan Cantor gemuk (fat Cantor set) yang berukuran positif tapi nowhere dense</li>
    <li>Kontras dengan bilangan Liouville</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan Cantor gemuk menghapus interval tengah berukuran 1/4, 1/16, … sehingga menyisakan ukuran positif 1/2 tanpa memuat satu pun interval terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis tabel 2×2: (1) Ukuran 0 &amp; meager: ℚ atau himpunan Cantor klasik; (2) Ukuran positif &amp; meager: himpunan Cantor gemuk (atau M di subbab D); (3) Ukuran 0 &amp; residual: N = ⋂ W_k di subbab D; (4) Ukuran positif &amp; residual: ℝ \ ℚ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan Cantor Smith–Volterra–Cantor di [0, 1] memiliki ukuran Lebesgue 1/2 namun tertutup dengan interior kosong. Jawaban: himpunan berukuran positif tetap dapat berupa nowhere dense. Latihan: Verifikasi total panjang interval yang dihapus pada konstruksi Smith–Volterra–Cantor adalah 1/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memakai ukuran Lebesgue standar pada ℝ.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab komparasi ukuran vs kategori dengan contoh konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan nowhere dense pasti berukuran Lebesgue nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Permainan Banach–Mazur dan Interpretasi Strategis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan sudut pandang permainan topologis dua pemain terhadap kategori Baire dan membuktikan bahwa kemenangan pemain dalam permainan Banach–Mazur setara penuh dengan sifat Baire.</p>

  <details>
  <summary><h3>A. Aturan permainan Banach–Mazur BM(X, A)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan permainan dua pemain pada ruang topologis memakai barisan terbuka bersarang. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemain I dan Pemain II bergantian memilih terbuka tak kosong U₁ ⊃ V₁ ⊃ U₂ ⊃ V₂ ⊃ … (Willard, 1970)</li>
    <li>Syarat menang Pemain I vs Pemain II berdasarkan irisan (⋂ Uₙ) ∩ A</li>
    <li>Versi khusus berbasis interval tertutup di ℝ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan ruang topologis X dan himpunan sasaran A ⊂ X, Pemain I memilih terbuka tak kosong U₁; Pemain II membalas terbuka tak kosong V₁ ⊂ U₁; dan seterusnya. Pemain II menang bila ⋂_{n=1}^∞ Uₙ ⊂ A (atau dalam varian lain, ⋂ Uₙ ∩ A = ∅).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan konvensi: Kita tetapkan konvensi standar bahwa Pemain II menang bila ⋂_{n=1}^∞ Vₙ ⊂ A. Strategi adalah fungsi yang memetakan riwayat langkah lawan ke langkah terbuka sah berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℝ dan A = ℝ \ ℚ, setiap kali Pemain I memilih interval terbuka Uₙ, Pemain II cukup memilih subinterval Vₙ dengan cl(Vₙ) ⊂ Uₙ yang menghindari rasional ke-n qₙ. Maka ⋂ Vₙ ⊂ ℝ \ ℚ sehingga Pemain II menang. Jawaban: strategi ini menjamin kemenangan Pemain II atas ℚ. Latihan: Tuliskan langkah eksplisit untuk menghindari q₁ = 0 dan q₂ = 1 saat U₁ = (−2, 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau permainan klasik berpanjang ω (tidak membahas permainan panjang tak terhitung).</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan definisi statis kategori Baire menjadi proses dinamis dua pemain.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar definisi pemenang antara Pemain I dan Pemain II ketika berpindah referensi buku.</p>

  </details>

  <details>
  <summary><h3>B. Strategi menang Pemain I dan karakterisasi himpunan meager</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa Pemain II memiliki strategi menang pada A = X \ S jika dan hanya jika S himpunan kategori pertama. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Banach–Mazur (Steen &amp; Seebach, 1978)</li>
    <li>Pembuatan strategi dari penguraian S = ⋃ Fₙ nowhere dense</li>
    <li>Arah balik: membangun pohon terbuka tak kosong dari strategi menang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan S ⊂ X kategori pertama jika dan hanya jika Pemain II memiliki strategi menang agar ⋂_{n=1}^∞ Vₙ ∩ S = ∅ (dalam konvensi target X \ S).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah maju: (1) Tulis S = ⋃ Fₙ dengan Fₙ nowhere dense; (2) Pada giliran n, Pemain II menerima Uₙ dan memilih terbuka tak kosong Vₙ ⊂ Uₙ \ cl(Fₙ); (3) Jelas Vₙ ∩ Fₙ = ∅ sehingga ⋂ Vₙ disjoint dari S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk X = ℝ dan S = ℚ = {q₁, q₂, …}, strategi menghindari qₙ di langkah n memberi ⋂ Vₙ ⊂ 𝕀. Jawaban: himpunan rasional selalu dapat dihindari oleh Pemain II. Latihan: Verifikasi bahwa langkah Uₙ \ cl(Fₙ) selalu terbuka dan tak kosong.</p>

  <h4>Batas Cakupan</h4>
  <p>Arah balik (dari strategi menang ke penguraian meager) memerlukan lemma keluarga maksimal terbuka saling lepas (mirip Teorema Banach Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi karakterisasi alternatif bagi ruang Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Pemain II harus mengetahui terlebih dahulu seluruh langkah masa depan Pemain I.</p>

  </details>

  <details>
  <summary><h3>C. Karakterisasi ruang Baire melalui permainan Choquet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan bahwa ruang X bersifat Baire tepat ketika Pemain I tidak memiliki strategi menang dalam permainan Choquet. (Kechris, 1995)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Permainan Choquet G(X): Pemain II menang bila ⋂ Vₙ ≠ ∅ (Kechris, 1995)</li>
    <li>X ruang Baire ⇔ Pemain I tak punya strategi menang di G(X)</li>
    <li>Hubungan dengan kelengkapan kuat (strong Choquet)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam permainan Choquet pada X, Pemain I dan II memilih terbuka tak kosong bersarang U₁ ⊃ V₁ ⊃ U₂ ⊃ V₂ ⊃ …. Pemain I menang bila ⋂ Uₙ = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: (1) Bila X ruang Baire, tidak ada strategi menang bagi Pemain I; (2) Pada X = ℚ, Pemain I punya strategi menang: di langkah n pilih Uₙ yang tidak memuat rasional qₙ sehingga ⋂ Uₙ = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℚ, strategi sederhana Pemain I 'buang qₙ' menjamin irisan kosong sehingga ℚ gagal Baire. Sebaliknya, pada ℝ, Pemain II menang mudah dengan memilih cl(Vₙ) kompak berdiameter kurang dari 1/n. Jawaban: permainan Choquet membedakan ℝ dan ℚ secara operasional. Latihan: Tuliskan strategi menang Pemain II pada ruang metrik lengkap sembarang.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang Baire tertentu tetap tidak memberi strategi menang bagi Pemain II (perlu sifat strong Choquet/metrik lengkap).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membuktikan hasil kali ruang Baire pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiadaan strategi menang Pemain I otomatis berarti Pemain II memiliki strategi menang.</p>

  </details>

  <details>
  <summary><h3>D. Ruang α-favorable dan kestabilan terhadap hasil kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan strategi menang Pemain II untuk membangun ruang Baire yang tahan terhadap produk sebarang. (Kechris, 1995)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ruang α-favorable (strategi menang Pemain II di permainan Choquet) (Kechris, 1995)</li>
    <li>Setiap ruang metrik lengkap dan setiap LCH bersifat α-favorable</li>
    <li>Kelestarian α-favorable di bawah produk Kartesius sembarang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X disebut α-favorable bila Pemain II memiliki strategi menang dalam permainan Choquet pada X (⋂ Vₙ ≠ ∅).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skema bukti produk: (1) Diberikan terbuka dasar Uₙ di ∏_i X_i yang hanya membatasi hingga banyak koordinat Fₙ; (2) Pemain II menjalankan strategi menangnya secara paralel pada setiap koordinat di Fₙ; (3) Pada koordinat lain cukup biarkan X_i penuh; (4) Dengan aksioma pilihan, ⋂ Vₙ ≠ ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil kali tak terhitung [0, 1]^ℝ dan ℝ^ℝ bersifat α-favorable sehingga pasti ruang Baire meski tak metrisabel. Jawaban: α-favorability melewati kegagalan teorema produk Baire umum. Latihan: Jelaskan mengapa koordinat yang tidak dibatasi Uₙ tidak mengganggu ketak-kosongan irisan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua ruang Baire bersifat α-favorable.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat utama bagi Bab 15 tentang hasil kali ruang Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan sifat Baire dengan sifat α-favorable.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi permainan pada eksistensi bilangan transendental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bukti bergaya permainan bahwa himpunan bilangan real transendental adalah residual. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan bilangan aljabar 𝔸 terhitung (Carothers, 2000)</li>
    <li>Pemain II menghindari akar polinomial ke-n dengan subinterval tertutup</li>
    <li>Kekuatan metode topologis untuk bilangan tak terhitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena bilangan aljabar 𝔸 dapat didaftar sebagai 𝔸 = {a₁, a₂, …}, setiap titik {aₙ} tertutup nowhere dense.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi Pemain II: (1) Di giliran n, terima interval terbuka Uₙ; (2) Pilih subinterval tertutup Iₙ ⊂ Uₙ yang tidak memuat aₙ dengan panjang kurang dari 1/n; (3) Titik tunggal x ∈ ⋂ Iₙ pasti transendental.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika U₁ = (0, 2) dan a₁ = 1, Pemain II memilih I₁ = [0,1, 0,6] yang tidak memuat 1. Jawaban: dalam setiap interval terbuka tak kosong terdapat bilangan transendental (bahkan tak terhitung banyaknya). Latihan: Modifikasi argumen ini untuk menunjukkan himpunan bilangan irasional juga residual.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan rumus konstruktif bilangan transendental tertentu seperti bilangan Liouville.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi rekreatif namun tajam dari permainan Banach–Mazur.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bukti ini membedakan bilangan e atau π sebagai transendental secara individual.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Ruang Polish dan Topologis Lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah ruang yang secara topologis lengkap sekaligus separabel (ruang Polish), dengan Teorema Alexandrov sebagai jembatan utama menuju G_δ dalam ruang metrik lengkap.</p>

  <details>
  <summary><h3>A. Definisi ruang Polish dan sifat keterpisahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan ruang Polish sebagai setting kanonik analisis deskriptif dan teori probabilitas modern. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: separabel dan dapat dimetrisasi lengkap (completely metrizable) (Carothers, 2000; Munkres, 2000)</li>
    <li>Contoh klasik: ℝⁿ, ℓ^p (1 ≤ p kurang dari ∞), C([0, 1]), Cantor {0, 1}^ℕ, dan Baire ℕ^ℕ</li>
    <li>Bukan Polish: ℚ dan ℓ^∞</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang topologis X adalah ruang Polish bila X separabel dan memiliki minimal satu metrik kompatibel d yang menjadikan (X, d) lengkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi Polish: (1) Tunjukkan keberadaan subhimpunan rapat terhitung; (2) Temukan atau bangun metrik kompatibel yang lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang bilangan irasional 𝕀 = ℝ \ ℚ adalah ruang Polish karena separabel (memuat ℚ + √2) dan homeomorfik dengan ℕ^ℕ yang lengkap. Jawaban: 𝕀 dapat dimetrisasi lengkap meski tak lengkap dalam metrik Euclidean biasa. Latihan: Jelaskan mengapa ℓ^∞ bukan ruang Polish.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori himpunan Borel standar dan teorema isomorfisme Kuratowski berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan ruang Baire metris dari Bab 4 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 𝕀 bukan ruang Polish hanya karena tidak lengkap dalam metrik |x − y|.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Alexandrov: subruang G_δ dalam ruang metrik lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap subruang G_δ dari ruang metrik lengkap dapat dimetrisasi kembali secara lengkap. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi metrik Alexandrov D(x, y) = d(x, y) + ∑ 2⁻ⁿ min{1, |fₙ(x) − fₙ(y)|} (Carothers, 2000)</li>
    <li>Fungsi pembatas fₙ(x) = 1/d(x, X \ Uₙ) yang meledak di batas</li>
    <li>Bukti ekuivalensi topologi dan kelengkapan D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan (X, d) ruang metrik lengkap dan G = ⋂_{n=1}^∞ Uₙ dengan Uₙ terbuka di X. Definisikan fₙ(x) = 1/d(x, X \ Uₙ) dan D(x, y) = d(x, y) + ∑_{n=1}^∞ 2⁻ⁿ min{1, |fₙ(x) − fₙ(y)|}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Topologi D lebih halus atau sama dengan d karena d ≤ D; (2) Jika d(x_k, x) → 0 di G, maka fₙ(x_k) → fₙ(x) sehingga D(x_k, x) → 0 (ekuivalen topologi); (3) Jika {x_k} Cauchy di D, maka Cauchy di d sehingga x_k → x ∈ X; (4) Untuk tiap n, {fₙ(x_k)} terbatas sehingga d(x_k, X \ Uₙ) terjauh dari 0, memaksa x ∈ Uₙ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 𝕀 = ⋂_{q∈ℚ} (ℝ \ {q}), fungsi fₙ(x) = 1/|x − qₙ| mencegah barisan Cauchy di D untuk konvergen menuju bilangan rasional qₙ. Jawaban: 𝕀 lengkap di bawah metrik D. Latihan: Tunjukkan bahwa pada G = (0, 1) ⊂ ℝ, barisan x_k = 1/k tidak Cauchy dalam metrik baru D(x, y) = |x − y| + |1/x − 1/y|.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk subruang G_δ; subruang F_σ (seperti ℚ) tidak dapat dimetrisasi lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak teknis karakterisasi ruang topologis lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis rumus fₙ(x) = 1/d(x, X \ Uₙ) tanpa memeriksa kasus X \ Uₙ = ∅.</p>

  </details>

  <details>
  <summary><h3>C. Konvers Teorema Alexandrov (Lavrentiev–Alexandrov)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa ruang yang dapat dimetrisasi lengkap selalu bertipe G_δ di dalam setiap penyematan metriknya. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap ruang metrik lengkap adalah G_δ dalam penyelesaiannya maupun ruang metrik pembungkus (Willard, 1970)</li>
    <li>Himpunan titik konvergensi lokal dan bola diameter kurang dari 1/n</li>
    <li>Kesetaraan: completely metrizable ⇔ G_δ dalam ruang metrik lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika A ⊂ (X, d) dapat dimetrisasi lengkap dengan metrik ρ yang kompatibel, maka A adalah G_δ di dalam cl_X(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ide bukti: (1) Untuk tiap n, buat Uₙ sebagai gabungan semua terbuka V di cl_X(A) sehingga diam_ρ(V ∩ A) kurang dari 1/n; (2) Jelas A ⊂ ⋂ Uₙ dan tiap Uₙ terbuka di cl_X(A); (3) Ambil x ∈ ⋂ Uₙ; pilih barisan titik aₙ ∈ A yang konvergen ke x di d dan masuk lingkungan diameter ρ kurang dari 1/n; (4) Maka {aₙ} Cauchy di ρ sehingga konvergen ke a ∈ A; dengan Hausdorff x = a ∈ A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teorema ini membuktikan seketika bahwa ℚ tidak dapat diberi metrik lengkap apa pun yang kompatibel dengan topologi Euclidean, karena bila ada maka ℚ harus bertipe G_δ di ℝ (kontradiksi Bab 10.B). Jawaban: tidak ada metrik lengkap kompatibel untuk ℚ. Latihan: Terapkan teorema ini untuk membuktikan {q ∈ ℚ : q ≥ 0} juga bukan topologis lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teorema perpanjangan homeomorfisme penuh Lavrentiev.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup ekuivalensi dua arah karakterisasi completely metrizable.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan satu metrik lengkap sudah cukup membuktikan ruang tidak bisa dimetrisasi lengkap.</p>

  </details>

  <details>
  <summary><h3>D. Ruang Baire ℕ^ℕ dan penyematan universal nol-dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa ℕ^ℕ disebut ruang Baire dalam analisis deskriptif dan perannya sebagai model bagi 𝕀. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Homeomorfisme 𝕀 ≅ ℕ^ℕ melalui pecahan berlanjut (Steen &amp; Seebach, 1978)</li>
    <li>Ultrametrik lengkap pada ℕ^ℕ</li>
    <li>Citra kontinu dari ℕ^ℕ atas ruang Polish tak kosong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bilangan irasional x ∈ 𝕀 memiliki ekspansi pecahan berlanjut tak hingga yang unik x = a₀ + 1/(a₁ + 1/(a₂ + …)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sketsa: (1) Peta x ↦ (a₀, a₁, a₂, …) merupakan bijeksi antara 𝕀 dan ℤ × ℕ^ℕ ≅ ℕ^ℕ; (2) Topologi silinder pada ℕ^ℕ bersesuaian tepat dengan topologi Euclidean pada 𝕀.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rasio emas φ = (1 + √5)/2 bersesuaian dengan barisan konstan (1, 1, 1, …) ∈ ℕ^ℕ. Jawaban: 𝕀 dan ℕ^ℕ identik secara topologis. Latihan: Hitung tiga suku pertama pecahan berlanjut dari √2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa setiap ruang Polish tak kosong adalah citra kontinu dari ℕ^ℕ secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal-usul sebutan 'Baire space' untuk ℕ^ℕ di literatur modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengacaukan ruang Baire umum (definisi irisan terbuka rapat) dengan ruang ℕ^ℕ spesifik.</p>

  </details>

  <details>
  <summary><h3>E. Contoh ruang Baire metris yang bukan topologis lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa sifat Baire lebih lemah daripada sifat completely metrizable. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan Bernstein di ℝ (Carothers, 2000)</li>
    <li>Himpunan yang memotong setiap tertutup tak terhitung tanpa memuatnya</li>
    <li>Mengapa himpunan Bernstein adalah ruang Baire namun gagal G_δ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan Bernstein B ⊂ ℝ memotong setiap himpunan tertutup tak terhitung F di ℝ, dan komplemennya ℝ \ B juga memotong setiap F tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) Jika B memuat terbuka kategori pertama, komplemennya memuat G_δ tak terhitung yang memuat himpunan Cantor C (tertutup tak terhitung), kontradiksi dengan B memotong C; (2) Maka B ruang Baire; (3) Bila B bertipe G_δ, maka ℝ \ B akan kategori pertama di dalam suatu interval atau F_σ, bertentangan dengan sifat Bernstein.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan Bernstein B di ℝ menjadi saksi nyata bahwa kelas ruang metrik Baire jauh lebih luas dari kelas ruang metrik yang dapat dimetrisasi lengkap. Jawaban: tidak semua ruang Baire metris bersifat topologis lengkap. Latihan: Sebutkan mengapa himpunan Bernstein tidak memiliki sifat Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan Aksioma Pilihan (enumerasi keluarga himpunan Cantor berukuran kontinum).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup spektrum antara ruang Baire dan ruang metrik lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua ruang metrik Baire pasti dapat dimetrisasi ulang menjadi lengkap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Hasil Kali Ruang Baire dan Paradoks Oxtoby</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji pertanyaan halus: apakah hasil kali dua ruang Baire selalu merupakan ruang Baire? Jawabannya ternyata negatif (Oxtoby, 1961), dan kita mempelajari syarat cukup agar hasil kali tetap Baire.</p>

  <details>
  <summary><h3>A. Hasil kali terhitung ruang metrik lengkap dan LCH</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kasus positif di mana hasil kali tak terhitung tetap merupakan ruang Baire. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali terhitung ruang metrik lengkap tetap lengkap (Munkres, 2000)</li>
    <li>Hasil kali sebarang ruang kompak Hausdorff tetap kompak Hausdorff (Tychonoff)</li>
    <li>Kasus hasil kali LCH melalui permainan α-favorable (Bab 13.D)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan ruang metrik lengkap (Xₙ, dₙ) dengan metrik terbatas dₙ ≤ 1, metrik produk D(x, y) = ∑_{n=1}^∞ 2⁻ⁿ dₙ(xₙ, yₙ) menjadikan ∏_{n=1}^∞ Xₙ lengkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Barisan Cauchy di D memaksa setiap koordinat Cauchy di dₙ; (2) Kelengkapan Xₙ menghasilkan titik limit koordinat demi koordinat; (3) Konvergensi deret ekor ∑_{n>N} 2⁻ⁿ ≤ 2⁻ᴺ menjamin konvergensi di D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang Hilbert ℓ² bukan bertopologi produk, namun ℝ^ℕ bertopologi produk lengkap di bawah metrik ∑ 2⁻ⁿ min{1, |xₙ − yₙ|}. Jawaban: ℝ^ℕ adalah ruang Baire lengkap. Latihan: Verifikasi ketaksamaan segitiga bagi metrik produk D.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk hasil kali tak terhitung ruang metrik lengkap, sifat metrisabel hilang tetapi sifat α-favorable (Bab 13.D) tetap bertahan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan teori produk dari Bab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ℝ^ℕ tidak dapat dimetrisasi lengkap.</p>

  </details>

  <details>
  <summary><h3>B. Hasil kali ruang Baire dengan ruang berbasis terhitung (second-countable)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema klasik Oxtoby tentang syarat cukup agar X × Y menjadi ruang Baire. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema produk Oxtoby (Willard, 1970)</li>
    <li>Hipotesis Y memiliki basis terhitung lokal (pseudo-basis terhitung)</li>
    <li>Aplikasi Kuratowski–Ulam untuk irisan vertikal terbuka rapat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ruang Baire dan Y ruang Baire yang memiliki basis terbuka terhitung (second-countable), maka X × Y adalah ruang Baire.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ide bukti: (1) Ambil terbuka rapat {Wₙ} di X × Y dan basis terhitung {B_k} bagi Y; (2) Untuk tiap n dan k, definisikan U_{n,k} = π_X(Wₙ ∩ (X × B_k)); (3) Setiap U_{n,k} terbuka dan rapat di X; (4) Dengan sifat Baire X, irisan G = ⋂_{n,k} U_{n,k} rapat di X; (5) Untuk tiap x ∈ G, irisan vertikal {y ∈ Y : (x, y) ∈ Wₙ} terbuka rapat di Y; (6) Dengan sifat Baire Y, irisan vertikal tersebut tak kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika B adalah ruang Baire sembarang (bahkan non-metris), maka B × ℝ dan B × 𝕀 selalu merupakan ruang Baire karena ℝ dan 𝕀 memiliki basis terhitung. Jawaban: produk dengan ruang Baire second-countable selalu aman. Latihan: Sebutkan mengapa proyeksi π_X(Wₙ ∩ (X × B_k)) selalu terbuka di X.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup syarat lebih lemah seperti σ-disjoint base.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kapan kita boleh menukar kuantor 'untuk semua terbuka rapat' pada ruang produk.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bukti sederhana memakai produk proyeksi langsung selalu sah tanpa basis terhitung.</p>

  </details>

  <details>
  <summary><h3>C. Fenomena kegagalan: hasil kali dua ruang Baire bisa bukan Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memaparkan keberadaan dua ruang Baire X dan Y sehingga X × Y kategori pertama (paradoks Oxtoby). (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh Oxtoby (1961) di bawah Hipotesis Kontinum (Steen &amp; Seebach, 1978)</li>
    <li>Konstruksi Fleissner–Kunen (1978) tanpa Hipotesis Kontinum</li>
    <li>Pelajaran struktural: sifat Baire tidak bersifat produktif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat ruang topologis Baire X dan Y sehingga ruang produk X × Y merupakan himpunan kategori pertama di dirinya sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catatan sejarah dan inti argumen: (1) Oxtoby memakai CH untuk membangun subruang terhubung/tak-metris dari fungsi pada kontinum; (2) Fleissner dan Kunen kemudian membangun ruang metrik Baire X sehingga X × X bukan Baire tanpa CH.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berbeda dari sifat Hausdorff atau keterhubungan yang selalu lestari terhadap produk sebarang, sifat Baire gagal diwariskan bahkan pada kuadrat Kartesius X × X dari ruang metrik tertentu. Jawaban: X Baire tidak menjamin X × X Baire. Latihan: Bandingkan sifat produktif dari sifat (a) kompak, (b) terhubung, (c) metrik lengkap terhitung, dan (d) ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap konstruksi Fleissner–Kunen berada di luar cakupan buku teks ini; hanya garis besar dan implikasinya yang dicatat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian agar pembaca tidak mengasumsikan X × Y Baire secara bebas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan 'hasil kali dua ruang Baire adalah ruang Baire' sebagai teorema umum.</p>

  </details>

  <details>
  <summary><h3>D. Ruang Baire kuat dan keterbatasan produk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ruang Baire biasa, ruang α-favorable, dan ruang Čech-complete dalam hal kelestarian produk. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel komparasi ketahanan produk hingga, terhitung, dan tak terhitung (Willard, 1970)</li>
    <li>Čech-complete tahan terhadap produk terhitung tetapi tidak tak terhitung</li>
    <li>α-favorable tahan terhadap produk sembarang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi kestabilan produk: (1) Baire biasa: gagal pada produk 2 faktor umum; (2) Čech-complete: lestari pada produk terhitung; (3) α-favorable: lestari pada produk tak terhitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan memilih hipotesis: (1) Untuk X × Y dengan Y second-countable, cukup Baire; (2) Untuk ∏_{n=1}^∞ Xₙ metris, pakai kelengkapan metrik; (3) Untuk ∏_{i∈I} X_i tak terhitung, pakai α-favorability atau kekompakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kubus ℝ^ℝ tidak Čech-complete (karena ℝ tidak kompak dan I tak terhitung), namun tetap α-favorable dan ruang Baire. Jawaban: memilih sifat kuat seperti α-favorable menyelesaikan kasus tak terhitung. Latihan: Tentukan sifat terkuat yang berlaku pada [0, 1]^ℕ, ℝ^ℕ, dan ℝ^ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas game determinacy di luar permainan Choquet standar.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis strategis dari Bab 7, 13, 14, dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Čech-complete lestari pada hasil kali tak terhitung ruang tak kompak.</p>

  </details>

  <details>
  <summary><h3>E. Teorema Kuratowski–Ulam sebagai analogi Fubini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan versi kategori dari teorema Fubini pada ruang produk dengan basis terhitung. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika A ⊂ X × Y memiliki sifat Baire dan Y second-countable (Carothers, 2000)</li>
    <li>A kategori pertama ⇔ himpunan x dengan irisan vertikal A_x kategori pertama bersifat residual di X</li>
    <li>Penerapan praktis untuk membuktikan sifat generik pasangan (x, y)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊂ X × Y, irisan vertikal adalah A_x = {y ∈ Y : (x, y) ∈ A}. Jika A bersifat Baire dan Y second-countable, maka A kategori pertama jika dan hanya jika {x ∈ X : A_x kategori pertama} residual di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Bila A = ⋃ Fₙ nowhere dense, buktikan setiap Fₙ memiliki irisan vertikal nowhere dense untuk x di suatu G_δ rapat; (2) Gabungan terhitung G_δ rapat tetap residual; (3) Pada arah balik, manfaatkan sifat Baire A Δ U meager.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ², diagonal Δ = {(x, x) : x ∈ ℝ} memiliki setiap irisan vertikal Δ_x = {x} yang nowhere dense di ℝ. Menurut Kuratowski–Ulam, Δ adalah himpunan kategori pertama di ℝ². Jawaban: garis diagonal bersifat meager di ℝ². Latihan: Periksa apakah teorema Kuratowski–Ulam berlaku pada himpunan Vitali (tanpa sifat Baire).</p>

  <h4>Batas Cakupan</h4>
  <p>Hipotesis sifat Baire pada A mutlak diperlukan (tanpa itu ada contoh tandingan di ℝ²).</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 15 yang mengaitkan Bab 12 (sifat Baire) dengan ruang produk.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Kuratowski–Ulam pada himpunan yang belum dibuktikan memiliki sifat Baire.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi pada Geometri, Dimensi Topologis Awal, dan Ruang Fungsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan kategori Baire dengan himpunan kompak dalam ruang metrik, metrik Hausdorff, serta pengantar batas dimensi topologis tanpa melampaui domain Buku 23.</p>

  <details>
  <summary><h3>A. Himpunan kompak non-empty dan ruang hyperspace Hausdorff</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan ruang metrik lengkap K(X) dari himpunan kompak tak kosong dengan metrik Hausdorff. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jarak Hausdorff d_H(A, B) (Munkres, 2000)</li>
    <li>Kelengkapan K(X) bila (X, d) lengkap</li>
    <li>Aplikasi kategori Baire pada bentuk geometri 'tipikal'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A, B ∈ K(X), jarak Hausdorff didefinisikan d_H(A, B) = max{sup_{a∈A} d(a, B), sup_{b∈B} d(b, A)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Verifikasi d_H merupakan metrik pada himpunan kompak tak kosong; (2) Jika X lengkap, gunakan deret Cauchy kompak untuk membuktikan K(X) lengkap; (3) Terapkan Baire I pada K([0, 1]ⁿ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A = {0} dan B = [0, 1] di ℝ, d_H(A, B) = 1. Untuk B_k = [0, 1/k], d_H(A, B_k) = 1/k → 0. Jawaban: barisan interval mengecil konvergen ke {0} di K(ℝ). Latihan: Hitung d_H([0, 2], [1, 3]) di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi lanjutan pada fraktal dan dimensi Hausdorff penuh menjadi milik Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan ruang Baire dengan geometri metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan definisi d_H pada himpunan tidak tertutup tanpa mengambil penutupan.</p>

  </details>

  <details>
  <summary><h3>B. Ketunggalan dimensi aljabar dan ketiadaan penutup terhitung oleh subruang sejati</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa ruang Euclidean ℝⁿ tidak dapat ditutupi gabungan terhitung subruang afin sejati. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap bidang/garis di ℝⁿ tertutup dan nowhere dense (Willard, 1970)</li>
    <li>Perluasan ke ruang nol-dimensi terhitung</li>
    <li>Saksi sederhana dengan Baire I</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subruang afin sejati H ⊂ ℝⁿ memiliki dimensi kurang dari n sehingga tertutup dan tidak memuat bola terbuka berdimensi n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Tulis ℝⁿ = ⋃_{k=1}^∞ H_k sebagai asumsi kontradiksi; (2) Verifikasi setiap H_k tertutup dan int(H_k) = ∅; (3) Bertentangan dengan sifat Baire ℝⁿ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak ada barisan terhitung garis lurus L₁, L₂, … yang dapat menutupi seluruh bidang ℝ², karena setiap garis memiliki interior kosong. Jawaban: ℝ² bukan gabungan terhitung garis lurus. Latihan: Buktikan hal yang sama untuk gabungan terhitung lingkaran di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dimensi induktif atau dimensi penutup Lebesgue (ranah Buku 23).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi intuitif Baire I dalam geometri Euclidean.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bidang tak terhitung harus memakai teori ukuran Lebesgue untuk membuktikan tidak tertutup oleh garis terhitung.</p>

  </details>

  <details>
  <summary><h3>C. Teorema penyematan umum sebagai motivasi dari kategori Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan ide dasar bagaimana sifat 'hampir semua pemetaan adalah injektif' di ruang C(X, ℝ^{2d+1}) memakai Baire. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengantar himpunan pemetaan berpasangan terpisah (Munkres, 2000)</li>
    <li>Pemakaian C(X, ℝ^m) sebagai ruang Baire lengkap</li>
    <li>Peran penutup terbuka berdiameter kurang dari 1/n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetapkan Uₙ = {f ∈ C(X, ℝ^m) : bila d(x, y) ≥ 1/n maka f(x) ≠ f(y)}. Bila Uₙ terbuka dan rapat untuk semua n, maka ⋂ Uₙ rapat dan terdiri dari pemetaan injektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur konseptual: (1) X kompak metrik sehingga f injektif kontinu adalah penyematan (embedding); (2) Uₙ terbuka karena daerah {d(x, y) ≥ 1/n} kompak; (3) Kerapatan Uₙ (untuk m = 2d+1) membuktikan keberadaan penyematan via Baire.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk X = S¹ (dimensi d = 1), kita membutuhkan m = 2(1)+1 = 3. Pemetaan f ∈ C(S¹, ℝ³) tipikal merupakan simpul (embedding) tanpa perpotongan diri. Jawaban: penyematan injektif rapat di C(S¹, ℝ³). Latihan: Mengapa Uₙ = {f : d(x, y) ≥ 1/n ⇒ f(x) ≠ f(y)} selalu terbuka saat X kompak?</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti kerapatan Uₙ yang memakai teori dimensi penutup Lebesgue penuh diserahkan kepada Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Buku 23 tentang teori dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat kekompakan X sehingga injektivitas kontinu belum menjamin homeomorfisme pada citra.</p>

  </details>

  <details>
  <summary><h3>D. Ruang fungsi kontinu pada ruang lokal kompak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelaah kelengkapan dan sifat Baire pada C(X, ℝ) bertopologi kompak-terbuka ketika X σ-kompak. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi kompak-terbuka pada C(ℝ, ℝ) (Willard, 1970)</li>
    <li>Metrisasi lengkap lewat barisan kompak Kₙ = [−n, n]</li>
    <li>Hubungan dengan konvergensi seragam pada himpunan kompak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada C(ℝ, ℝ), definisikan d(f, g) = ∑_{n=1}^∞ 2⁻ⁿ min{1, sup_{|x|≤n} |f(x) − g(x)|}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) Barisan Cauchy di d konvergen seragam pada setiap [−n, n]; (2) Limitnya kontinu di seluruh ℝ karena kontinuitas bersifat lokal; (3) Simpulkan (C(ℝ, ℝ), d) ruang metrik lengkap sehingga ruang Baire.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan polinomial Taylor sin(x) konvergen seragam di setiap [−n, n] sehingga Cauchy dalam metrik d di C(ℝ, ℝ), walaupun tidak konvergen seragam di seluruh ℝ. Jawaban: (C(ℝ, ℝ), d) adalah ruang Baire lengkap. Latihan: Tunjukkan bahwa pada C(ℝ, ℝ) konvergensi seragam pada kompak tidak setara dengan konvergensi seragam global.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan rinci topologi kompak-terbuka dan Ascoli–Arzelà dibahas pada Buku 19 dan Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan seluruh rumpun 05 Ruang Fungsi, Baire, dan Dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap C(ℝ, ℝ) bertopologi kompak-terbuka adalah ruang Banach (sebenarnya ruang Fréchet).</p>

  </details>

  <details>
  <summary><h3>E. Sifat Baire pada himpunan nol dan batas dimensi awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat mengapa himpunan tanpa interior tidak mampu menaikkan dimensi topologis. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungan terhitung tertutup berinterior kosong di ℝⁿ (Carothers, 2000)</li>
    <li>Keterbatasan penutup tertutup pada ruang Baire</li>
    <li>Batas cakupan ketat menuju Buku 23</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ruang Baire dan X = ⋃_{n=1}^∞ Fₙ dengan Fₙ tertutup, maka minimal satu F_N memuat himpunan terbuka tak kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Implikasi: (1) Ruang Baire tidak dapat dipecah menjadi potongan tertutup terhitung yang semuanya 'lebih kecil secara topologis'; (2) Pada ℝⁿ, minimal satu F_N harus memuat bola terbuka sehingga memiliki dimensi minimal n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Interval [0, 1] tidak dapat ditulis sebagai gabungan terhitung himpunan Cantor Cₙ karena setiap Cₙ tertutup dengan interior kosong. Jawaban: [0, 1] tidak dapat ditutupi gabungan terhitung himpunan nol-dimensi yang tertutup. Latihan: Jelaskan mengapa gabungan dua himpunan nowhere dense di ℝ tidak pernah memuat interval terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema penjumlahan dimensi penuh (Countable Sum Theorem) menjadi bagian Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi kategori untuk studi dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan dua himpunan nowhere dense dapat memiliki interior tak kosong.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teorema Kategori Baire dalam Sistem Dinamika dan Titik Tetap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana sifat Baire dipakai untuk menelaah kepadatan orbit, transitivitas topologis, serta eksistensi titik tetap atau ketidakstabilan pada ruang metrik lengkap.</p>

  <details>
  <summary><h3>A. Transitivitas topologis dan keberadaan orbit rapat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika setiap terbuka tak kosong akhirnya memotong terbuka tak kosong lain di bawah iterasi f, maka himpunan titik berorbit rapat adalah G_δ rapat. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sistem dinamika diskrit (X, f) pada ruang metrik lengkap separabel (Munkres, 2000)</li>
    <li>Himpunan U_k = ⋃_{n≥0} f⁻ⁿ(B_k) yang terbuka dan rapat</li>
    <li>Kesimpulan ⋂_k U_k residual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan X ruang Polish dan f : X → X kontinu. Misalkan {B_k}_{k=1}^∞ basis terbuka terhitung tak kosong di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Suatu titik x memiliki orbit maju {fⁿ(x) : n ≥ 0} rapat ⇔ ∀k, ∃n ≥ 0 dengan fⁿ(x) ∈ B_k; (2) Tetapkan U_k = ⋃_{n≥0} f⁻ⁿ(B_k); (3) Bila untuk tiap pasangan terbuka tak kosong V, W terdapat n ≥ 0 dengan fⁿ(V) ∩ W ≠ ∅, maka tiap U_k terbuka dan rapat; (4) Dengan Baire I, ⋂ U_k residual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta penggandaan sudut f(θ) = 2θ (mod 1) pada S¹ memenuhi sifat pencampuran terbuka sehingga hampir semua (secara Baire) titik θ ∈ S¹ memiliki orbit maju yang rapat di S¹. Jawaban: himpunan orbit rapat bersifat residual di S¹. Latihan: Tunjukkan bahwa himpunan titik periodik pada f(θ) = 2θ (mod 1) terhitung (kategori pertama).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau transitivitas topologis; teori ergodik dan ukuran invarian berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi elegan Baire I pada sistem dinamika topologis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan orbit rapat secara kategori dengan distribusi merata (ergodik).</p>

  </details>

  <details>
  <summary><h3>B. Eksistensi titik tetap non-konstruktif dan keterbatasan iterasi pada ruang Baire</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan argumen kategori Baire dari metode iterasi kontraktif yang dibahas penuh di Buku 20. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat generik pemetaan yang gagal atau berhasil memiliki titik tetap di ruang fungsi (Kreyszig, 1978)</li>
    <li>Peran irisan tertutup bersarang Cantor sebagai akar bersama Baire I dan metode iterasi</li>
    <li>Batas tegas: bukti Prinsip Pemetaan Kontraksi Banach diserahkan ke Buku 20</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik lengkap (X, d) dan barisan himpunan tertutup bersarang F₁ ⊃ F₂ ⊃ … dengan diam(Fₙ) → 0, irisan ⋂_{n=1}^∞ Fₙ terdiri dari tepat satu titik x*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan metodologis: (1) Argumen iteratif (Buku 20) membangun barisan Cauchy eksplisit untuk menemukan titik tetap x*; (2) Argumen kategori Baire memakai irisan bola bersarang untuk membuktikan keberadaan himpunan residual tanpa memilih satu titik tunggal secara algoritmik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan pemetaan kontinu f ∈ C([0, 1], [0, 1]) yang memiliki titik tetap unik vs banyak titik tetap dapat diuji stabilitasnya melalui himpunan terbuka rapat {f : terdapat x dengan |f(x) − x| kurang dari 1/n}. Jawaban: kerapatan titik mendekati tetap muncul langsung dari struktur lengkap ruang fungsi. Latihan: Jelaskan perbedaan antara bukti eksistensi konstruktif dan bukti eksistensi berbasis kategori Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Prinsip Pemetaan Kontraksi Banach beserta contoh iterasi d(f(x), f(y)) ≤ L d(x, y) menjadi milik Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas posisi teorema Cantor di Bab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira argumen kategori Baire menghasilkan laju konvergensi numerik eksplisit seperti halnya pemetaan kontraksi.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Kategori dalam ketaksamaan dan titik periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat bagaimana kategori Baire menyingkap himpunan titik periodik yang rapat namun meager pada sistem chaos topologis. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan Per(f) = ⋃_{n=1}^∞ {x : fⁿ(x) = x} sebagai F_σ (Carothers, 2000)</li>
    <li>Jika tidak memuat terbuka tak kosong, Per(f) kategori pertama</li>
    <li>Kontras Per(f) yang rapat tapi tipis vs orbit rapat yang residual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pemetaan kontinu f : X → X pada ruang Hausdorff, himpunan titik periodik ke-n Fix(fⁿ) = {x ∈ X : fⁿ(x) = x} selalu tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) Pastikan apakah int(Fix(fⁿ)) = ∅ untuk semua n ≥ 1; (2) Bila ya, Per(f) = ⋃ Fix(fⁿ) merupakan himpunan kategori pertama; (3) Pada ruang Baire, komplemennya (titik aperiodik) bersifat residual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada peta logistik penuh f(x) = 4x(1 − x) di [0, 1], setiap Fix(fⁿ) berhingga (sehingga tertutup tanpa interior). Maka himpunan titik periodik rapat di [0, 1] namun kategori pertama. Jawaban: hampir semua (secara Baire) titik di [0, 1] bersifat aperiodik. Latihan: Jelaskan mengapa Fix(fⁿ) tertutup untuk fungsi kontinu f pada ruang Hausdorff.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis bifurkasi atau eksponen Lyapunov.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab A dengan kontras antara himpunan rapat F_σ dan G_δ.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan yang rapat (seperti titik periodik) otomatis berukuran besar secara topologis.</p>

  </details>

  <details>
  <summary><h3>D. Konvergensi barisan operator dan kegagalan titik demi titik pada domain tak lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau bagaimana teorema Banach–Steinhaus versi lemah gagal tanpa kelengkapan ruang domain. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pada fungsi iterasi polinomial (Kreyszig, 1978)</li>
    <li>Pemisahan antara domain Banach dan pra-Hilbert/polinomial</li>
    <li>Diagnosis cepat sebelum memakai argumen Baire</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa diagnostik sebelum menerapkan kategori Baire dalam analisis: (1) Apakah ruang domain X ruang Baire? (2) Apakah himpunan pengecualian Fₙ benar-benar tertutup? (3) Apakah setiap Fₙ memiliki interior kosong?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kegagalan: Bila satu dari tiga syarat di atas gugur, carilah saksi eksplisit yang mematahkan kesimpulan (seperti c₀₀ atau polinomial).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang tak lengkap X = ℝ[x] di [0, 1] bermetrik ||·||_∞, fungsional evaluasi turunan T(p) = p'(0) terdefinisi di seluruh X namun tidak kontinu: barisan polinomial pₙ(x) = (1/n)(1 − x)ⁿ memenuhi ||pₙ||_∞ = 1/n → 0, sedangkan |pₙ'(0)| = 1 tidak konvergen ke 0. Jawaban: selalu periksa kelengkapan atau sifat Baire domain sebelum menerapkan teorema Banach–Steinhaus. Latihan: Tentukan syarat mana yang gagal ketika mengaplikasikan Baire pada ℚ = ⋃_{q∈ℚ} {q}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti formal; ini merupakan kerangka verifikasi cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dan Bab 11 dengan praktik pemodelan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan argumen kategori pada himpunan yang belum dibuktikan tertutup.</p>

  </details>

  <details>
  <summary><h3>E. Stabilitas struktural dan sifat generik dalam ruang metrik lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum pola umum pembuktian 'sifat P adalah generik di ruang metrik lengkap M'. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resep baku: ekspresikan {x ∈ M : P(x)} sebagai irisan terhitung terbuka rapat (Carothers, 2000)</li>
    <li>Keuntungan: sifat generik tetap generik di bawah irisan terhitung</li>
    <li>Contoh gabungan sifat generik di C([0, 1])</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena irisan terhitung himpunan residual tetap residual, jika sifat P₁ dan P₂ masing-masing generik di ruang Baire M, maka sifat gabungan 'P₁ dan P₂' juga generik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Rumuskan kondisi P₁ sebagai G_δ rapat; (2) Rumuskan kondisi P₂ sebagai G_δ rapat; (3) Ambil irisan untuk memperoleh eksistensi objek yang memenuhi keduanya secara serentak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di C([0, 1]), sifat 'nowhere differentiable' (Bab 9.D) dan sifat 'tidak monoton di setiap interval terbuka' (Bab 9.E) keduanya residual. Irisannya tetap residual dan tak kosong. Jawaban: fungsi tipikal di C([0, 1]) gagal terdiferensialkan sekaligus gagal monoton di mana-mana. Latihan: Tambahkan sifat ketiga 'deret Fourier divergen di 0' dan simpulkan status gabungan ketiganya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berarti setiap fungsi konkret (seperti polinomial atau trigonometri) memiliki sifat tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak metodologis dari penggunaan teorema kategori Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua sifat generik bisa saling meniadakan dalam ruang Baire (padahal irisannya selalu rapat).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Ruang Baire dalam Teori Ukuran, Probabilitas, dan Himpunan Tipis Lainnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan kategori Baire dengan konsep 'kecil' lainnya di matematika: ukuran nol Lebesgue, himpunan terhitung, dan himpunan σ-porous, sehingga pembaca memahami kekuatan dan batas masing-masing.</p>

  <details>
  <summary><h3>A. Tabel perbandingan menyeluruh: terhitung vs meager vs measure zero</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sifat aljabar dan topologis tiga pengertian himpunan 'kecil' utama di ℝ. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penutupan terhadap subhimpunan dan gabungan terhitung (Carothers, 2000)</li>
    <li>Invariansi terhadap translasi dan homeomorfisme</li>
    <li>Ketahanan terhadap perubahan skala atau metrik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga keluarga himpunan (terhitung, meager, measure zero) membentuk σ-ideal pada ℝ: tertutup terhadap subhimpunan dan gabungan terhitung, serta tidak memuat seluruh ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pembeda: (1) Terhitung: invarian bijeksi sembarang; (2) Meager: invarian homeomorfisme (murni topologis); (3) Measure zero: invarian isometri/translasi namun dapat rusak di bawah homeomorfisme (contoh Cantor klasik → Cantor gemuk).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terdapat homeomorfisme h : [0, 1] → [0, 1] yang memetakan himpunan Cantor klasik (ukuran 0, nowhere dense) ke himpunan Cantor gemuk (ukuran 1/2, nowhere dense). Status nowhere dense bertahan, tetapi ukuran nol berubah drastis. Jawaban: hanya kategori Baire yang invarian terhadap homeomorfisme. Latihan: Jelaskan mengapa setiap himpunan terhitung di ℝ adalah meager sekaligus measure zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas ukuran Lebesgue standar pada ℝ.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan Bab 12.D–E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran nol invarian di bawah semua homeomorfisme.</p>

  </details>

  <details>
  <summary><h3>B. Konsep σ-ideal abstrak dan dualitas filter residual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformalkan struktur aljabar dari himpunan kecil dan himpunan besar. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi σ-ideal I ⊂ P(X) (Willard, 1970)</li>
    <li>Dual filter F = {X \ A : A ∈ I}</li>
    <li>Kesamaan struktural antara 'hampir semua' ukuran dan 'residual' kategori</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga I ⊂ P(X) disebut σ-ideal bila ∅ ∈ I, A ⊂ B ∈ I ⇒ A ∈ I, dan {Aₙ} ⊂ I ⇒ ⋃ Aₙ ∈ I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji σ-ideal: (1) Periksa ∅ ∈ I dan X ∉ I (proper); (2) Periksa pewarisan ke bawah; (3) Periksa penutupan gabungan terhitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ terdapat tiga σ-ideal sejati yang berbeda: (1) keluarga himpunan terhitung I_cnt (memuat ℚ dan ℤ, tidak memuat ℝ); (2) keluarga himpunan berukuran Lebesgue nol N_L (memuat himpunan Cantor klasik C dan ℚ, tidak memuat [0, 1]); dan (3) keluarga himpunan kategori pertama M(ℝ) (memuat ℚ dan himpunan Cantor gemuk, tidak memuat ℝ). Jawaban: dualitas σ-ideal menjelaskan mengapa irisan terhitung sifat residual tetap residual. Latihan: Buktikan bahwa pada ℚ, keluarga himpunan kategori pertama bukanlah σ-ideal sejati.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori forcing atau aljabar Boolean lengkap di luar definisi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengabstraksikan pola Bab 3 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gabungan tak terhitung elemen σ-ideal selalu tetap berada di dalam σ-ideal.</p>

  </details>

  <details>
  <summary><h3>C. Himpunan porous dan σ-porous sebagai penguatan nowhere dense</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan himpunan yang lebih kecil lagi daripada gabungan terhitung nowhere dense dan measure zero. (Oxtoby, 1980)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Intuisi lubang proporsional di sekitar setiap titik (Oxtoby, 1980)</li>
    <li>Setiap himpunan σ-porous bersifat meager dan measure zero</li>
    <li>Aplikasi ringkas pada diferensiasi fungsi Lipschitz</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan E ⊂ ℝ disebut porous di titik x bila terdapat c lebih dari 0 dan barisan rₙ → 0⁺ sehingga di setiap bola B(x, rₙ) terdapat bola terbuka B(yₙ, c·rₙ) yang disjoint dari E.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Implikasi: (1) Jika E porous di semua titiknya, E jelas bersifat nowhere dense; (2) Dengan teorema titik densitas Lebesgue, E juga berukuran nol; (3) Gabungan terhitung E disebut σ-porous.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan Cantor tengah-sepertiga C bersifat porous di setiap titiknya dengan konstanta c = 1/6, sehingga C merupakan himpunan σ-porous. Jawaban: C kecil dalam ketiga pengertian sekaligus (meager, measure zero, σ-porous). Latihan: Mengapa himpunan Cantor gemuk (Smith–Volterra–Cantor) tidak porous?</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Preiss dan diferensiasi Rademacher penuh berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan perkembangan modern konsep 'tipis' pasca-Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nowhere dense dengan porous tanpa memeriksa rasio lubang c.</p>

  </details>

  <details>
  <summary><h3>D. Dualitas aksioma dan ringkasan peta invarian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan memilih alat (kategori vs ukuran) berdasarkan jenis masalah matematika. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila masalah murni topologis/homeomorfisme → pakai Baire (Munkres, 2000)</li>
    <li>Bila masalah melibatkan integral/peluang/rata-rata → pakai ukuran</li>
    <li>Kapan kedua alat saling melengkapi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip pemilihan alat: identifikasi apakah transformasi alami masalah menjaga topologi (kontinu/homeomorfisme) atau menjaga struktur metrik/volume.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan: (1) Gunakan Baire untuk membuktikan eksistensi objek patologis di ruang fungsi lengkap; (2) Gunakan ukuran bila yang dibutuhkan adalah frekuensi statistik atau integral Lebesgue.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan eksistensi fungsi kontinu nowhere differentiable, Baire jauh lebih cepat daripada ukuran Wiener. Namun untuk menyatakan bahwa gerak Brown hampir pasti nowhere differentiable, ukuran Wiener wajib dipakai. Jawaban: kedua perspektif saling melengkapi dan tidak saling menggantikan. Latihan: Tentukan alat mana yang tepat untuk menganalisis (a) bilangan normal, (b) bilangan Liouville.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori probabilitas lanjut di luar analogi konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab komparatif lintas disiplin analisis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata 'hampir semua' tanpa menyatakan apakah menurut kategori Baire atau ukuran Lebesgue.</p>

  </details>

  <details>
  <summary><h3>E. Bilangan Liouville sebagai saksi residual berukuran nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menampilkan contoh konkret yang paling terkenal di teori bilangan yang besar secara Baire tapi nol secara Lebesgue. (Carothers, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bilangan Liouville: ∀n ∈ ℕ, ∃p, q ∈ ℤ (q ≥ 2) sehingga 0 kurang dari |x − p/q| kurang dari 1/qⁿ (Carothers, 2000)</li>
    <li>Bentuk G_δ rapat L = ⋂_{n=1}^∞ Uₙ</li>
    <li>Ukuran Lebesgue m(L) = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetapkan Uₙ = ⋃_{q=2}^∞ ⋃_{p∈ℤ} (p/q − 1/qⁿ, p/q + 1/qⁿ) \ {p/q}. Maka himpunan bilangan Liouville adalah L = ⋂_{n=1}^∞ Uₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: (1) Tiap Uₙ terbuka dan rapat karena memuat lingkungan berlubang di sekitar semua rasional; (2) Menurut Baire I, L bersifat G_δ rapat (residual); (3) Pada setiap [−M, M], ukuran Uₙ ∩ [−M, M] ≤ 2∑_{q=2}^∞ (2Mq)/qⁿ → 0 saat n → ∞, sehingga m(L) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konstanta Liouville ∑_{k=1}^∞ 10^{−k!} = 0,110001000… berada di dalam L. Meski bilangan Liouville 'tipikal' menurut kategori Baire, peluang memilihnya secara acak di [0, 1] adalah nol. Jawaban: L residual di ℝ dan berukuran Lebesgue nol. Latihan: Tunjukkan bahwa setiap bilangan Liouville pasti irasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti ketransendentalan bilangan Liouville (ketaksamaan Liouville) hanya disinggung sebagai catatan sampingan.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh puncak dari Bab 12.D dengan objek aritmetika eksplisit.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan Liouville langka karena definisinya terlihat sangat ketat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Batas Teori Baire, Varian Aksiomatik, dan Ruang Non-Metris</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninjau batas ruang Baire dalam topologi umum: kegagalan di ruang bukan Hausdorff, peran aksioma pilihan, serta pengantar singkat aksioma Martin sebagai perluasan kategori Baire untuk keluarga tak terhitung.</p>

  <details>
  <summary><h3>A. Peran Aksioma Pilihan (DC) dalam bukti Teorema Baire I</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami aksioma himpunan mana yang sebenarnya dibutuhkan dalam pembuktian Teorema Kategori Baire. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksioma Pilihan Bergantung (Dependent Choice, DC) (Steen &amp; Seebach, 1978)</li>
    <li>Pemilihan bola bersarang xₙ ∈ Vₙ tanpa AC penuh</li>
    <li>Status khusus ruang Polish yang separabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pembuktian Baire I, kita membangun barisan bola bersarang B₁ ⊃ cl(B₂) ⊃ B₂ ⊃ … secara rekursif tak hingga terhitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis ketergantungan: (1) Untuk ruang metrik lengkap umum, dibutuhkan DC untuk memilih titik xₙ dan jari-jari rₙ di setiap langkah; (2) Bila X separabel, kita dapat mengenumerasi basis bola terhitung dan memilih indeks terkecil sehingga tidak memerlukan DC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ dengan basis interval terbuka berujung rasional {I_k}, di setiap langkah cukup pilih indeks k terkecil sehingga cl(I_k) ⊂ I_{k_{n-1}} ∩ Uₙ. Jawaban: Teorema Baire untuk ℝ dapat dibuktikan murni di ZF tanpa Aksioma Pilihan. Latihan: Jelaskan mengapa enumerasi tersebut gagal pada ruang metrik lengkap non-separabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar fondasi logika; detail model set theory di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam kesadaran aksiomatik terhadap Bab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua versi Teorema Baire memerlukan Lemma Zorn penuh.</p>

  </details>

  <details>
  <summary><h3>B. Ruang Baire non-Hausdorff: topologi particular point dan excluded point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji sifat Baire pada ruang topologis non-Hausdorff selain topologi kofinit. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi particular point τ_p pada himpunan tak kosong X (Steen &amp; Seebach, 1978)</li>
    <li>Topologi excluded point τ_{¬p} pada himpunan tak terhitung X</li>
    <li>Bukti bahwa keduanya ruang Baire tanpa aksioma Hausdorff</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada topologi particular point τ_p, himpunan U ≠ ∅ terbuka ⇔ p ∈ U. Setiap terbuka tak kosong otomatis memotong semua terbuka tak kosong lainnya di titik p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji Baire: (1) Untuk sembarang barisan {U_n} terbuka rapat di (X, τ_p), setiap U_n wajib memuat p; (2) Oleh karena itu p ∈ ⋂_{n=1}^∞ U_n; (3) Untuk setiap terbuka tak kosong V, p ∈ V sehingga V ∩ (⋂ U_n) memuat p ≠ ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (ℝ, τ_0) (topologi particular point dengan titik khusus 0), satu-satunya titik yang wajib ada di setiap terbuka tak kosong adalah 0, sehingga setiap irisan terbuka rapat memuat 0 dan rapat. Jawaban: (ℝ, τ_0) adalah ruang Baire non-Hausdorff. Latihan: Buktikan bahwa topologi excluded point pada ℝ (U terbuka ⇔ U = ℝ atau 0 ∉ U) juga merupakan ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Topologi kofinit (ℝ, τ_cf) telah dibahas di Bab 5.C sehingga tidak diulang di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas variasi contoh ruang Baire di luar ranah Hausdorff dan metris.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang Baire harus memenuhi aksioma pemisahan T₂ (Hausdorff).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa irisan tak terhitung terbuka rapat dapat gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan batas kardinalitas ℵ₀ pada Teorema Kategori Baire di ℝ. (Oxtoby, 1980; Kechris, 1995)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ℝ = ⋃_{x∈ℝ} {x} sebagai irisan tak terhitung U_x = ℝ \ {x} yang kosong (Oxtoby, 1980; Kechris, 1995)</li>
    <li>Peran kondisi rantai terhitung (ccc) dalam generalisasi</li>
    <li>Pengantar konseptual Aksioma Martin (MA)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di ℝ, keluarga {U_x = ℝ \ {x} : x ∈ ℝ} adalah keluarga berkardinalitas kontinum dari himpunan terbuka rapat, namun ⋂_{x∈ℝ} U_x = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Amati bahwa batas terhitung ℵ₀ tajam pada ZFC; (2) Untuk kardinalitas κ kurang dari kontinum, apakah irisan κ terbuka rapat di ruang LCH tetap rapat? (Ini dijawab oleh Aksioma Martin).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kita hanya menghapus ℵ₁ titik dari ℝ di bawah negasi Hipotesis Kontinum, himpunan sisanya tetap dapat kosong bila kontinum = ℵ₁. Jawaban: Teorema Baire klasik tidak dapat diperluas ke irisan tak terhitung tanpa aksioma tambahan. Latihan: Tunjukkan bahwa pada ruang diskrit tak terhitung, irisan tak terhitung terbuka rapat tetap tak kosong.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan teknis forcing untuk konsistensi MA berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan ketajaman batas 'terhitung' dalam seluruh buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Baire pada irisan yang berindeks seluruh ℝ.</p>

  </details>

  <details>
  <summary><h3>D. Ruang Baire dalam topologi terurut dan garis Sorgenfrey</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa status Baire pada ruang non-metris klasik seperti garis Sorgenfrey dan bidang Sorgenfrey. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis Sorgenfrey ℝ_ℓ bertopologi [a, b) (Steen &amp; Seebach, 1978)</li>
    <li>Bukti bahwa ℝ_ℓ adalah ruang Baire</li>
    <li>Kontras dengan bidang Sorgenfrey ℝ_ℓ × ℝ_ℓ (juga Baire namun tidak normal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℝ_ℓ, basis terbuka terdiri atas interval setengah terbuka [a, b). Setiap [a, b) memuat interval terbuka Euclidean (a, b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti Baire: (1) Jika Uₙ terbuka rapat di ℝ_ℓ, maka untuk sembarang [a, b), irisan Uₙ ∩ [a, b) memuat suatu [c, d) yang memuat terbuka Euclidean (c, d); (2) Ulangi konstruksi interval tertutup Euclidean bersarang [aₙ, bₙ] ⊂ Uₙ dengan [aₙ, bₙ) ⊂ [a_{n-1}, b_{n-1}); (3) Dengan sifat Cantor di ℝ, diperoleh x ∈ ⋂ [aₙ, bₙ] ⊂ ⋂ Uₙ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan rasional ℚ di ℝ_ℓ tetap kategori pertama karena {q} tertutup nowhere dense di ℝ_ℓ. Namun ℝ_ℓ sendiri tetap ruang Baire. Jawaban: ℝ_ℓ adalah ruang Baire non-metrisabel. Latihan: Jelaskan mengapa garis Sorgenfrey tidak dapat dimetrisasi lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat normalitas dan metrisabilitas garis Sorgenfrey dibahas lebih lengkap di Buku 17 dan Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh klasik Steen &amp; Seebach dengan teori Baire.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang Baire harus memiliki basis terhitung (padahal ℝ_ℓ tidak second-countable).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan batas ruang Baire terhadap aksioma keterbilangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan hubungan antara ruang Baire dengan sifat separabel, second-countable, dan Lindelöf. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh Baire tak separabel (ruang diskrit tak terhitung) (Willard, 1970)</li>
    <li>Contoh Baire non-second-countable (ℝ_ℓ dan [0, 1]^ℝ)</li>
    <li>Batas cakupan ketat kembali ke Buku 17</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterpisahan (separability), basis terhitung (second-countability), dan sifat Lindelöf semuanya independen dari sifat Baire secara umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji matriks sifat: (1) Diskrit tak terhitung: Baire, tak separabel; (2) ℚ: bukan Baire, second-countable &amp; separabel; (3) ℝ_ℓ: Baire, separabel, bukan second-countable; (4) ℝ: Baire dan second-countable.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan ℚ dan ruang diskrit ℝ mematahkan anggapan bahwa 'ruang lebih kecil/terhitung lebih mungkin Baire'. Jawaban: sifat Baire tidak diimplikasikan oleh aksioma keterbilangan mana pun. Latihan: Lengkapi tabel dengan contoh untuk ruang metrik lengkap tak separabel (ℓ^∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail klasifikasi aksioma keterbilangan sepenuhnya berada di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci batas cakupan buku sesuai rencana awal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ruang separable dengan ruang Polish.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis, Peta Konsep, dan Masalah Evaluasi Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh struktur ruang Baire dan teorema kategori dalam satu peta keputusan, menyajikan daftar periksa pembuktian, dan menutup dengan soal sintesis lintas bab.</p>

  <details>
  <summary><h3>A. Peta keputusan: memilih versi Teorema Kategori Baire yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur keputusan cepat untuk mengenali apakah suatu ruang bersifat Baire dan alat mana yang cocok. (Willard, 1970)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur metrik lengkap → Baire I (Bab 4.B)</li>
    <li>Jalur LCH / kompak Hausdorff → Baire II (Bab 4.C)</li>
    <li>Jalur G_δ rapat / Čech-complete / α-favorable (Bab 7 &amp; 13–14)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma klasifikasi: (1) Periksa apakah X lokal kompak Hausdorff; (2) Bila tidak, periksa kelengkapan metrik atau metrisasi ulang (G_δ dalam ruang metrik lengkap); (3) Bila tak metris, periksa sifat α-favorable atau dekomposisi Banach.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penerapan pada produk: (1) Jika X = ∏ X_i terhitung dan tiap X_i metrik lengkap → lengkap; (2) Jika X × Y dengan Y second-countable → teorema Oxtoby; (3) Jika produk tak terhitung ruang LCH/kompak → α-favorable.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ℝ^ℝ, jalur (1) dan (2) gagal, tetapi jalur (3) (α-favorable via permainan Choquet) segera memastikan ℝ^ℝ ruang Baire. Jawaban: gunakan α-favorability untuk produk tak terhitung ruang tak kompak. Latihan: Tentukan jalur tercepat untuk membuktikan bahwa (a) 𝕀, (b) S¹, (c) C([0, 1]), dan (d) ℝ_ℓ adalah ruang Baire.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ruang topologis eksotik di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis strategis dari Bab 4, 7, 13, 14, dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan bukti metrik lengkap pada ruang tak metrisabel seperti [0, 1]^ℝ.</p>

  </details>

  <details>
  <summary><h3>B. Daftar periksa pembuktian kategori Baire anti-galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan 6 titik pemeriksaan wajib sebelum menyelesaikan bukti berbasis kategori. (Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi X ruang Baire (bukan sekadar kategori kedua)</li>
    <li>Verifikasi ketertutupan Fₙ dan keterbukaan Uₙ</li>
    <li>Verifikasi interior kosong atau kerapatan sebelum menyimpulkan (Munkres, 2000)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Enam pertanyaan uji: (1) Apakah himpunan yang digabung benar-benar terhitung? (2) Apakah setiap Fₙ tertutup di topologi X (bukan subruang lain)? (3) Apakah int(Fₙ) = ∅ terbukti untuk setiap n? (4) Apakah X ruang Baire? (5) Apakah kesimpulan menyebut 'rapat' atau 'int tak kosong' sesuai bentuk Baire? (6) Apakah 'residual' tidak tertukar dengan 'ukuran penuh'?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa ini sebagai tahap akhir sebelum menulis bukti pada Bab 9, 10, 11, dan 17.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika membuktikan ℝ[x] bukan ruang Banach dengan basis Hamel, periksa apakah Vₙ = span{1, x, …, xⁿ} tertutup (ya, dimensi hingga) dan int(Vₙ) = ∅ (ya, tambah εx^{n+1}). Jawaban: seluruh syarat terpenuhi untuk menyimpulkan ℝ[x] gagal lengkap. Latihan: Temukan galat pada argumen palsu 'ℝ = ⋃_{x∈ℝ} {x}, tiap {x} nowhere dense, maka ℝ bukan ruang Baire'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan ketelitian simbolik pada setiap baris bukti.</p>

  <h4>Keterkaitan</h4>
  <p>Peralatan praktis bagi pembaca untuk memeriksa bukti mandiri.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan indeks terhitung ketika menggunakan bentuk gabungan tertutup.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus sintesis: sifat Baire pada ruang ℓ^p dan inklusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan konsep kategori Baire, Teorema Grafik Tertutup, dan pemetaan inklusi pada barisan ℓ^p. (Kreyszig, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inklusi ℓ^p ⊂ ℓ^q untuk 1 ≤ p kurang dari q ≤ ∞ (Kreyszig, 1978)</li>
    <li>Membuktikan ℓ^p kategori pertama di dalam ℓ^q</li>
    <li>Pemakaian bola tertutup Banach yang kompak lemah atau norma terbatas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetapkan Fₙ = {x ∈ ℓ^p : ||x||_p ≤ n} ⊂ ℓ^q. Jelas ℓ^p = ⋃_{n=1}^∞ Fₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Verifikasi Fₙ tertutup di norma ||·||_q memakai Lemma Fatou atau limit koordinat; (2) Tunjukkan int_{ℓ^q}(Fₙ) = ∅ dengan menambahkan ekor kecil yang memiliki norma ||·||_q kurang dari ε namun norma ||·||_p tak hingga (misalnya x_k = k^{−1/p}); (3) Simpulkan ℓ^p adalah F_σ kategori pertama di ℓ^q.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p = 1 dan q = 2, barisan ekor z_k = ε/k (untuk k ≥ N) memiliki ||z||₂ → 0 saat N besar, namun ||z||₁ = ∞ sehingga x + z ∉ Fₙ. Jawaban: ℓ¹ adalah himpunan kategori pertama di dalam ℓ². Latihan: Buktikan bahwa ℓ¹ juga bukan subruang tertutup di ℓ².</p>

  <h4>Batas Cakupan</h4>
  <p>Teori dualitas (ℓ^p)* = ℓ^q berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6, 11, dan 12 dalam satu masalah analisis fungsional.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ℓ^p tertutup di ℓ^q karena ℓ^p sendiri lengkap terhadap normanya sendiri.</p>

  </details>

  <details>
  <summary><h3>D. Jembatan konseptual menuju Buku 22 dan Buku 23</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterkaitan langsung hasil Buku 21 dengan dua buku terakhir dalam rumpun 05. (Baire, 1899; Munkres, 2000)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kategori Baire dengan ruang fungsi lanjut &amp; kompak-terbuka (Buku 19–20)</li>
    <li>Hubungan dengan tema spesifik Buku 22 dalam rumpun 05</li>
    <li>Transisi ke teori dimensi topologis (Buku 23)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumpun 05 mencakup tiga pilar: ruang fungsi (Buku 19–20), ruang Baire dan kategori (Buku 21–22), serta teori dimensi topologis (Buku 23).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan baca lanjutan: (1) Gunakan hasil kelengkapan C([0, 1]) dan C(ℝ, ℝ) sebagai prasyarat; (2) Pahami batas cakupan sifat Baire sebelum masuk ke karakterisasi lanjutan dan dimensi penutup Lebesgue di Buku 23.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Bab 16.C, kita melihat bagaimana sifat rapat penyematan di C(X, ℝ^{2d+1}) membutuhkan definisi tepat dimensi penutup Lebesgue yang akan dibangun tuntas di Buku 23. Jawaban: teori kategori dan teori dimensi saling terhubung lewat ruang fungsi. Latihan: Identifikasi tiga subbab dalam Buku 21 yang paling langsung menjadi prasyarat Buku 23.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan teorema inti Buku 22 atau Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kesinambungan rumpun 05. Ruang Fungsi, Baire, dan Dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang materi teori dimensi yang seharusnya berada di Buku 23.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi terpadu dan latihan lintas bab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan paket soal sintesis yang menguji seluruh kemampuan pembuktian dan contoh tandingan dari Bab 1 sampai Bab 19. (Steen &amp; Seebach, 1978)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi ruang: Baire vs bukan Baire vs Polish vs Čech-complete (Steen &amp; Seebach, 1978)</li>
    <li>Konstruksi bukti eksistensi generik baru berbasis G_δ rapat</li>
    <li>Analisis contoh tandingan kategori vs ukuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format evaluasi terdiri dari empat tingkat: (1) Identifikasi definisi &amp; contoh dasar; (2) Pembuktian langsung dengan Baire I/II; (3) Aplikasi fungsi &amp; analisis fungsional; (4) Masalah tandingan &amp; permainan Banach–Mazur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rubrik penilaian mandiri: periksa keutuhan asumsi, ketepatan notasi (cl, int, Δ, G_δ, F_σ), keabsahan langkah limit, dan kehadiran batas cakupan pada setiap jawaban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal puncak: Buktikan bahwa himpunan fungsi terdiferensialkan kontinu C¹([0, 1]) merupakan himpunan kategori pertama (meager) di dalam ruang Banach (C([0, 1]), ||·||_∞). Jawaban: tulis C¹([0, 1]) ⊂ ⋃_{n=1}^∞ L_n dengan L_n = {f ∈ C([0, 1]) : ∀x, y ∈ [0, 1], |f(x) − f(y)| ≤ n|x − y|} adalah himpunan fungsi n-Lipschitz. Setiap L_n tertutup di bawah konvergensi seragam dan memiliki interior kosong (tambahkan fungsi gigi gergaji kecil beramplitudo ε/2 dengan kemiringan lebih dari n); maka C¹([0, 1]) adalah subhimpunan dari himpunan kategori pertama sehingga meager. Latihan: Tunjukkan bahwa himpunan semua fungsi Lipschitz di [0, 1] juga kategori pertama di C([0, 1]).</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci jawaban ringkas disediakan untuk verifikasi mandiri tanpa memperpanjang naskah menjadi buku solusi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup resmi seluruh isi Blueprint Buku 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab soal sintesis hanya dengan intuisi tanpa mengutip syarat ketertutupan dan interior kosong.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Baire, R. (1899). Sur les fonctions de variables réelles. <em>Annali di Matematica Pura ed Applicata</em>, 3(1), 1–123. DOI: 10.1007/BF02419243.</li>
  <li>Carothers, N. L. (2000). <em>Real Analysis</em>. Cambridge University Press. ISBN 978-0-521-49756-5.</li>
  <li>Kechris, A. S. (1995). <em>Classical Descriptive Set Theory</em>. Springer-Verlag. ISBN 978-0-387-94374-9.</li>
  <li>Oxtoby, J. C. (1980). <em>Measure and Category: A Survey of the Analogies between Topological and Measure Spaces</em> (2nd ed.). Springer-Verlag. ISBN 978-0-387-90508-2.</li>
  <li>Kreyszig, E. (1978). <em>Introductory Functional Analysis with Applications</em>. John Wiley &amp; Sons. ISBN 978-0-471-50731-8.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall. ISBN 978-0-13-181629-9.</li>
  <li>Steen, L. A., &amp; Seebach, J. A., Jr. (1978). <em>Counterexamples in Topology</em> (2nd ed.). Springer-Verlag. ISBN 978-0-387-90312-5.</li>
  <li>Willard, S. (1970). <em>General Topology</em>. Addison-Wesley. (Cetak ulang Dover Publications, 2004, ISBN 978-0-486-43479-6.)</li>
</ul>
