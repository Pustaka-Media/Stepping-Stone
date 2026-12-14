<h1>Medan Konservatif dan Potensial Skalar</h1>
<p><strong>Catatan:</strong> Batas: medan konservatif - definisi bebas lintasan, uji turunan silang dan curl nol, domain simpel terhubung, pencarian potensial, selisih potensial, serta penerapan fisika; integral garis medan vektor sendiri dibangun pada Buku 24, sedangkan teorema Green dan Stokes yang memakai sifat ini menjadi isi Buku 26 dan Buku 27.</p>
<h2>Daftar Bab Buku 25</h2>
<p><strong>Batas Cakupan:</strong> Buku ini merampungkan gagasan jalan pintas yang disinggung pada Buku 24. Rangkaiannya meliputi pengantar medan konservatif, bentuk gradien F = ∇φ, uji turunan silang dua dimensi, uji curl nol tiga dimensi, domain simpel terhubung, prosedur pencarian potensial, tetapan dan acuan energi, selisih potensial, penerapan gravitasi dan listrik, medan nonkonservatif, kasus curl nol tanpa potensial, latihan potensial, kekeliruan umum, potensial bidang, peta keputusan metode, latihan terpadu, persiapan teorema vektor, serta studi kasus model gaya.</p>
<details>
<summary><h2>Bab 1: Pengantar Medan Konservatif: Kerja yang Tidak Bergantung Lintasan</h2></summary>
<p><strong>Batas bab:</strong> Bab ini mengenalkan medan konservatif melalui kerja bebas lintasan dan kerja pada lintasan tertutup. Uji turunan silang dan curl dibahas pada Bab 3 dan Bab 4.</p>
<p><strong>Catatan:</strong> Sifat konservatif bergantung pada domain medan. Kesamaan kerja pada beberapa lintasan belum membuktikan kerja bebas lintasan untuk semua lintasan.</p>
<details>
<summary><h3>A. Definisi melalui kerja yang tidak bergantung lintasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan definisi medan konservatif pada lintasan bertitik ujung sama dan membedakan pengujian terbatas dari pembuktian universal.</p>
<h4>Poin bahasan</h4><ul><li>Kerja sebagai integral garis medan vektor.</li><li>Ketergantungan kerja pada titik ujung, bukan lintasan.</li><li>Bukti umum dan perbandingan dua lintasan.</li><li>Contoh medan pegas dan medan berputar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² atau ℝ³ terbuka dan F kontinu pada D. Medan F konservatif pada D jika untuk setiap dua lintasan sepotong-sepotong C¹ di D dengan titik awal a dan akhir b yang sama, ∫_{C₁} F · dr = ∫_{C₂} F · dr. Jadi, kerja hanya bergantung pada a dan b. Jika ada φ ∈ C¹(D) dengan F = ∇φ, sifat ini berlaku. Kesamaan pada dua lintasan uji belum membuktikan definisi universal.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada parametrik r(t), a ≤ t ≤ b, kerja W = ∫_a^b F(r(t)) · r′(t) dt. Untuk menguji ketergantungan lintasan: (1) pilih dua lintasan dalam D dengan titik ujung sama; (2) parametrisasikan dan hitung integral kerja; (3) bandingkan hasilnya. Hasil berbeda menggugurkan sifat konservatif, sedangkan hasil sama hanya mendukung, belum membuktikannya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2x, 2y⟩ dari (0,0) ke (1,2). Pada lintasan lurus r(t) = ⟨t,2t⟩, 0 ≤ t ≤ 1, F(r(t)) · r′(t) = 2t + 8t = 10t, sehingga W = ∫₀¹ 10t dt = 5. Pada lintasan bertahap, dari (0,0) ke (1,0), lalu ke (1,2), kerjanya ∫₀¹ 2x dx + ∫₀² 2y dy = 1 + 4 = 5. Latihan: hitung kerja F = ⟨−y,x⟩ dari (1,0) ke (0,1) pada lintasan garis lurus dan seperempat lingkaran satuan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan keberadaan potensial atau memakai uji turunan silang dan curl. Hubungan sifat kerja dengan potensial dibahas pada Bab 2.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan integral garis Buku 24 Bab 2 dan gagasan bebas lintasan Buku 24 Bab 5. Landasan dan contoh medan konservatif dirujuk pada Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan medan konservatif karena dua lintasan menghasilkan kerja sama. Definisi menuntut kesamaan untuk setiap pasangan lintasan yang memenuhi syarat di domain.</p>
</details>
<details>
<summary><h3>B. Kerja nol pada setiap lintasan tertutup</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan kerja bebas lintasan dengan kerja nol pada lintasan tertutup dan menjaga konsistensi arah penelusuran.</p>
<h4>Poin bahasan</h4><ul><li>Lintasan tertutup: titik awal dan akhir berimpit.</li><li>Ekuivalensi kerja bebas lintasan dan kerja tertutup nol.</li><li>Satu pengujian tertutup versus semua lintasan tertutup.</li><li>Kerja pada lingkaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D ⊆ ℝ² atau ℝ³ terbuka dan F ∈ C⁰(D). Lintasan tertutup memiliki titik awal sama dengan titik akhirnya. Pada domain tempat lintasan yang dibandingkan berada di D, kerja bebas lintasan ekuivalen dengan ∮_C F · dr = 0 untuk setiap lintasan tertutup C di D. Menggabungkan lintasan dari a ke b dengan lintasan balik dari b ke a membentuk lintasan tertutup. Sebaliknya, kerja nol pada semua lintasan tertutup menyamakan kerja dua lintasan bertitik ujung sama. Satu nilai nol tidak cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika C diparameterkan r(t), 0 ≤ t ≤ T, dengan r(0) = r(T), maka ∮_C F · dr = ∫₀ᵀ F(r(t)) · r′(t) dt. (1) Pastikan kurva seluruhnya berada dalam domain; (2) tentukan orientasi dan parametrisasinya; (3) integralkan hasil kali titik. Nilai nol menjadi ciri hanya jika berlaku untuk setiap lintasan tertutup yang dimaksud.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨−y,x⟩ pada lingkaran satuan berorientasi berlawanan arah jarum jam, r(t) = ⟨cos t,sin t⟩, 0 ≤ t ≤ 2π. Karena F(r(t)) = ⟨−sin t,cos t⟩ = r′(t), maka ∮_C F · dr = ∫₀²π 1 dt = 2π. Nilai bukan nol menunjukkan F tidak konservatif pada domain yang memuat lingkaran tersebut. Latihan: untuk F = ⟨2x,2y⟩, hitung kerja pada lingkaran berjari-jari 3 berpusat di titik asal, r(t) = ⟨3 cos t,3 sin t⟩.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas kurva yang melewati titik singular atau pengaruh lubang domain terhadap integral. Domain berlubang diperkenalkan terbatas pada Subbab E dan dianalisis lebih lanjut pada bab terkait.</p>
<h4>Keterkaitan</h4><p>Subbab ini mengikuti definisi Subbab A dan memakai integral garis tertutup Buku 24 Bab 5. Uraian bebas lintasan dan sirkulasi sejalan dengan Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap kerja nol pada satu lingkaran membuktikan kerja nol pada semua kurva tertutup. Membalik arah lintasan mengubah tanda integral, tetapi tidak mengubah apakah nilainya nol.</p>
</details>
<details>
<summary><h3>C. Medan konservatif dan medan nonkonservatif berdampingan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kerja dua medan pada lintasan sama dan menjelaskan perbedaan sifat konservatifnya.</p>
<h4>Poin bahasan</h4><ul><li>Kerja untuk titik ujung sama.</li><li>Kerja tertutup sebagai pembeda.</li><li>Medan radial dan tangensial.</li><li>Batas uji pada lintasan tertentu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada domain terbuka D ⊆ ℝ² atau ℝ³, medan F ∈ C¹(D) konservatif jika kerja pada semua lintasan sepotong-sepotong C¹ antara dua titik di D hanya bergantung pada titik ujung. Jika F = ∇φ untuk φ ∈ C²(D), sifat ini berlaku. Medan yang tidak memenuhi definisi disebut nonkonservatif pada D. Notasi F = ⟨P,Q⟩ atau F = ⟨P,Q,R⟩ menyatakan komponen medan; uji ∂P/∂y = ∂Q/∂x dan ∇ × F = 0 belum digunakan di bab ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan W = ∫_C F · dr dan, bila F = ∇φ, rumus kerja ∫_C F · dr = φ(r(b)) - φ(r(a)). (1) Tetapkan domain dan lintasan sama bagi kedua medan; (2) parametrisasikan dan hitung integralnya; (3) jika satu medan memberi dua kerja berbeda untuk titik ujung sama, medan itu nonkonservatif. Hasil sama pada lintasan terbatas bukan bukti umum.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dari (0,0) ke (1,2), bandingkan F₁ = ⟨2x,2y⟩ dan F₂ = ⟨−y,x⟩ pada lintasan lurus r(t) = ⟨t,2t⟩. Untuk F₁, integrannya 10t dan kerjanya ∫₀¹ 10t dt = 5. Untuk F₂, F₂(r(t)) = ⟨−2t,t⟩ dan F₂ · r′ = −2t + 2t = 0, sehingga kerjanya 0. F₁ memiliki potensial x² + y²; hasil pada lintasan ini saja belum menetapkan sifat F₂. Lintasan alternatif atau kurva tertutup dapat mengujinya. Latihan: bandingkan kerja kedua medan pada lintasan bertahap (0,0) ke (1,0) ke (1,2).</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengklasifikasikan medan campuran, yakni penjumlahan medan konservatif dan nonkonservatif. Analisisnya tersedia pada Bab 15.</p>
<h4>Keterkaitan</h4><p>Perbandingan ini menerapkan integral garis Buku 24 Bab 2 dan mengantar ke potensial Buku 26 Bab 2 serta uji Buku 27 Bab 3 dan Bab 4. Untuk kerja dan potensial, lihat Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap komponen yang tampak serupa memastikan sifat medan sama. Kerja ditentukan oleh kedua komponen, arah lintasan, dan domain, bukan kemiripan aljabar saja.</p>
</details>
<details>
<summary><h3>D. Arti nama konservatif pada energi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menafsirkan kerja bebas lintasan sebagai kemungkinan menyimpan kerja dalam energi potensial, tanpa menganggap setiap proses fisik mengembalikan energi.</p>
<h4>Poin bahasan</h4><ul><li>Kerja medan konservatif dan perubahan potensial.</li><li>Kerja nol pada lintasan tertutup.</li><li>Gaya pegas satu dimensi.</li><li>Kerja gaya gesek dan gaya konservatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² atau ℝ³ terbuka dan medan gaya F ∈ C¹(D) memiliki potensial φ ∈ C²(D), sehingga F = ∇φ. Dalam konvensi energi potensial U, biasanya F = −∇U; maka kerja W_{a→b} = U(a) − U(b), bergantung pada titik ujung. Pada lintasan tertutup, keadaan awal dan akhir berimpit sehingga kerja medan konservatif nol. Ini tidak menyatakan energi kinetik tetap selama gerak.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = −∇U, W_{a→b} = ∫_C F · dr = U(a) − U(b), sehingga ΔU = U(b) − U(a) = −W_{a→b}. (1) Tentukan konvensi tanda gaya terhadap U; (2) hitung U di kedua ujung; (3) hitung U(a) − U(b) sebagai kerja gaya konservatif dan cocokkan dengan integral jika diminta.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: gaya pegas F(x) = −4x N memiliki energi potensial U(x) = 2x² J, sebab −dU/dx = −4x. Dari x = 1 m ke x = 3 m, kerja gaya adalah U(1) − U(3) = 2(1)² − 2(3)² = 2 − 18 = −16 J. Tanda negatif menunjukkan gaya pegas berlawanan dengan perpindahan bersih ke arah x positif. Latihan: untuk F(x) = −6x N dan U(0) = 0, hitung kerja dari x = 2 m ke x = 5 m.</p>
<h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup hubungan kerja dan energi potensial. Hukum kekekalan energi untuk sistem dinamis, disipasi, dan perubahan bentuk energi tidak diturunkan.</p>
<h4>Keterkaitan</h4><p>Penafsiran energi melanjutkan kerja tertutup Subbab B dan menghubungkan kerja Buku 24 Bab 6 dengan potensial Buku 26. Potensial listrik terkait juga dibahas dalam Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan tanda ΔU = W tanpa memeriksa konvensi. Untuk F = −∇U, perubahan energi potensial sama dengan negatif kerja gaya.</p>
</details>
<details>
<summary><h3>E. Kasus batas: medan yang konservatif hanya pada sebagian domain</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebut domain saat menyatakan sifat konservatif dan menjelaskan bagaimana lubang dapat mengubah hasil uji kerja tertutup.</p>
<h4>Poin bahasan</h4><ul><li>Domain terbuka dan berlubang.</li><li>Kerja tertutup pada setengah bidang dan bidang berlubang.</li><li>Potensial sudut lokal dan kegagalannya pada satu putaran penuh.</li><li>Sifat medan dan keterhubungan domain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Medan diuji pada domain tertentu. Ambil D₁ = {(x,y) ∈ ℝ² : x &gt; 0} dan D₂ = ℝ² \ {(0,0)}. Keduanya terbuka; D₁ terhubung sederhana, sedangkan D₂ berlubang. Medan F = ⟨−y/r²,x/r²⟩, dengan r² = x² + y², termasuk C¹ pada kedua domain. Pada D₁, F = ∇φ dengan φ(x,y) = arctan(y/x). Pada D₂ tidak ada potensial bernilai tunggal yang membuat kerja bebas lintasan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk medan tersebut, ∂φ/∂x = −y/(x²+y²) dan ∂φ/∂y = x/(x²+y²) pada D₁, sehingga F = ∇φ di sana. Pada lingkaran satuan r(t) = ⟨cos t,sin t⟩, integralnya ∮_C F · dr = ∫₀²π 1 dt = 2π. (1) Periksa apakah titik singular termasuk domain; (2) pastikan lintasan tertutup yang diuji berada di domain; (3) hitung kerja atau gunakan potensial hanya di wilayah tempat φ terdefinisi tunggal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada D₁, ambil A = (1,0) dan B = (1,1). Potensial φ = arctan(y/x) memberi kerja ∫_C F · dr = φ(B) − φ(A) = arctan(1) − arctan(0) = π/4 untuk setiap lintasan di D₁ yang menghubungkan kedua titik. Lingkaran satuan berada di D₂ dan memberi kerja 2π, bukan nol, sehingga medan tidak konservatif pada D₂. Latihan: untuk F yang sama pada setengah bidang x &lt; 0, tentukan fungsi sudut yang menjadi potensial dan hitung kerja dari (−1,0) ke (−1,1).</p>
<h4>Batas Cakupan</h4><p>Contoh ini menunjukkan satu domain sederhana, bukan klasifikasi semua domain atau pembuktian teorema umum tentang keterhubungan. Uji curl dan topologi domain dibahas lebih lanjut pada Buku 27.</p>
<h4>Keterkaitan</h4><p>Contoh ini merangkum Subbab A sampai D dan menyiapkan potensial Buku 26 serta uji domain Buku 27 Bab 4. Hubungan medan konservatif dan potensial dibahas dalam Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Menyebut medan konservatif tanpa menentukan domain atau menganggap potensial lokal selalu dapat diperluas menjadi potensial tunggal pada domain berlubang. Periksa juga bahwa medan tidak terdefinisi di titik asal.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Menulis Medan sebagai Gradien Fungsi Skalar</h2></summary>
<p><strong>Batas bab:</strong> Membahas arti dan konsekuensi penulisan medan sebagai gradien, pembacaan medan dari kontur, serta keterkaitan komponen. Prosedur umum mencari potensial dibahas pada Bab 6.</p>
<p><strong>Catatan:</strong> Potensial skalar tidak tunggal. Pada domain terhubung, dua potensial bagi medan yang sama berbeda paling banyak sebesar konstanta.</p>
<details>
<summary><h3>A. Bentuk F = ∇φ</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan medan gradien melalui turunan parsial potensial dan memeriksa kecocokan medan dengan fungsi skalar yang diberikan.</p>
<h4>Poin bahasan</h4><ul><li>Definisi medan gradien dan potensial skalar.</li><li>Komponen medan sebagai turunan parsial potensial.</li><li>Gradien fungsi polinomial di bidang dan ruang.</li><li>Perbedaan menyatakan potensial dan mencari potensial yang belum diketahui.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, φ ∈ C¹(D), serta F = ⟨P,Q⟩ berkomponen kontinu. F disebut medan gradien jika F = ∇φ = ⟨∂φ/∂x, ∂φ/∂y⟩ di seluruh D. Di ℝ³, ∇φ = ⟨∂φ/∂x, ∂φ/∂y, ∂φ/∂z⟩. Fungsi φ disebut potensial skalar F.</p>
<h4>Rumus &amp; prosedur</h4><p>Komponen medan ialah F = ∇φ = ⟨φₓ, φᵧ⟩. Untuk memeriksa kandidat φ: (1) tentukan domain tempat φ terdiferensialkan; (2) hitung φₓ dan φᵧ; (3) susun ∇φ dan bandingkan dengan setiap komponen F. Kecocokan harus berlaku di seluruh domain, bukan hanya di satu titik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk φ(x,y) = x² + y² pada D = ℝ², φₓ = 2x dan φᵧ = 2y, sehingga ∇φ = ⟨2x,2y⟩. Jadi φ adalah potensial medan itu. Latihan: hitung gradien φ(x,y) = xy + 3x, lalu tentukan medan yang dihasilkannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa gradien saat potensial tersedia. Pencarian sistematis φ dari F dibahas pada Bab 6. Potensial vektor dan operator curl dalam konteks potensial vektor tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Materi ini menggunakan pengertian gradien dari Buku 22 Bab 12 dan menjadi landasan Subbab B. Dalam Buku 24, kerja integral garis memberi alasan praktis untuk mengenali medan gradien. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Jangan menukar urutan komponen, menghilangkan turunan parsial, atau menganggap setiap medan memiliki potensial. Uji semua komponen pada domain yang relevan.</p>
</details>
<details>
<summary><h3>B. Kesetaraan medan konservatif dan medan gradien</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan keberadaan potensial dengan sifat konservatif dan menghitung kerja dari nilai potensial di titik awal dan akhir.</p>
<h4>Poin bahasan</h4><ul><li>Medan gradien sebagai medan konservatif.</li><li>Kerja yang tidak bergantung pada lintasan.</li><li>Teorema dasar integral garis untuk medan gradien.</li><li>Potensial energi pada contoh gaya pegas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada domain D ⊆ ℝⁿ terbuka dan terhubung, medan kontinu F disebut konservatif jika integral garis antara dua titik tidak bergantung pada lintasan dalam D. Jika F = ∇φ untuk φ ∈ C¹(D), teorema dasar integral garis menjamin sifat bebas lintasan. Sebaliknya, pada domain terhubung oleh lintasan dengan integral garis bebas lintasan, potensial dapat didefinisikan melalui integral dari titik acuan. Dalam kerangka ini, konservatif dan gradien menyatakan sifat setara.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk lintasan r(t), a ≤ t ≤ b, berlaku ∫_C F · dr = φ(r(b)) - φ(r(a)). Langkah penggunaan: (1) pastikan F = ∇φ pada lintasan; (2) identifikasi titik awal r(a) dan akhir r(b); (3) hitung φ di kedua titik, lalu kurangi nilai awal dari nilai akhir. Rumus ini menghitung kerja oleh F, bukan perubahan negatif potensial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: gaya pegas F(x) = -4x memiliki potensial φ(x) = -2x² karena φ′(x) = -4x. Kerja dari x = 1 ke x = 3 ialah φ(3) - φ(1) = -2(9) - [-2(1)] = -18 + 2 = -16. Latihan: untuk F(y) = -6y, gunakan φ(y) = -3y² untuk menghitung kerja dari y = 1 ke y = 2.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menggunakan kesetaraan tersebut tanpa membuktikan teorema atau membahas kriteria turunan silang. Bukti dan pengujian lokal dibahas pada Bab 4 dan Bab 5. Konvensi tanda energi potensial fisika dapat berbeda dari konvensi φ untuk kerja.</p>
<h4>Keterkaitan</h4><p>Subbab A memperkenalkan F = ∇φ; Buku 24 membahas integral garis dalam rumus kerja. Buku 26 mengembangkan konsekuensi medan konservatif, sedangkan Buku 27 menghubungkannya dengan aplikasi. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Jangan gunakan selisih potensial sebelum medan terbukti konservatif atau jika fungsi yang dipakai bukan potensialnya. Kerja oleh medan ialah φ(akhir) - φ(awal), sedangkan perubahan energi potensial dalam konvensi gaya konservatif sering berlawanan tanda.</p>
</details>
<details>
<summary><h3>C. Membaca medan gradien dari peta kontur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyimpulkan arah medan gradien dari peta kontur potensial dan menjelaskan perubahan besar medan berdasarkan jarak antarkontur.</p>
<h4>Poin bahasan</h4><ul><li>Kontur sebagai himpunan titik dengan potensial tetap.</li><li>Gradien tegak lurus kontur jika gradien tidak nol.</li><li>Arah gradien menuju kenaikan potensial tercepat.</li><li>Kerapatan kontur dan besar gradien.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan φ ∈ C¹(D). Kontur pada aras c ialah himpunan φ(x,y) = c. Pada kurva kontur mulus dengan ∇φ ≠ 0, vektor singgung u memenuhi ∇φ · u = 0, sehingga ∇φ tegak lurus kontur. Arah ∇φ menunjukkan kenaikan φ tercepat, sedangkan |∇φ| mengukur laju kenaikan maksimum per satuan jarak. Jika ∇φ = 0, arah gradien nonnol tidak terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Perubahan arah dinyatakan Dᵤφ = ∇φ · u, dengan u vektor satuan. Untuk membaca peta: (1) tandai urutan nilai kontur yang meningkat; (2) di titik pilihan, tarik arah normal menuju nilai lebih besar; (3) tafsirkan arah itu sebagai medan dan gunakan jarak antarkontur untuk membandingkan besar relatifnya. Kontur rapat menunjukkan perubahan potensial lebih cepat jika selisih arasnya sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: φ(x,y) = x + y memiliki kontur x + y = c dan gradien ∇φ = ⟨1,1⟩. Vektor singgung kontur u = ⟨1,-1⟩ memenuhi ⟨1,1⟩ · ⟨1,-1⟩ = 0. Jadi medan tegak lurus kontur dan mengarah ke nilai φ yang meningkat. Latihan: untuk φ(x,y) = x - y, tentukan gradien dan satu vektor singgung kontur.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada peta kontur dua dimensi dan titik dengan gradien tidak nol. Peta hanya memberi informasi kualitatif kecuali nilai aras dan skala jarak diketahui. Kontur di ruang tiga dimensi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan Subbab A pada representasi visual. Hubungannya dengan integral garis dibahas dalam Buku 24; tafsir medan potensial pada aplikasi dapat dilanjutkan di Buku 27. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Jangan menggambar medan sejajar kontur: gradien tegak lurus kontur jika tidak nol. Jangan menyimpulkan besar medan dari kerapatan gambar tanpa mempertimbangkan beda aras dan skala peta.</p>
</details>
<details>
<summary><h3>D. Medan gradien yang komponennya saling terkait</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bahwa komponen medan gradien berasal dari satu fungsi dan memakai kesamaan turunan silang sebagai pemeriksaan yang diperlukan.</p>
<h4>Poin bahasan</h4><ul><li>Komponen medan gradien tidak dapat dipilih terpisah.</li><li>Kesamaan turunan parsial campuran untuk fungsi berketeraturan memadai.</li><li>Perbedaan syarat perlu dan cukup.</li><li>Contoh medan yang lolos dan gagal dalam pemeriksaan lokal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, F = ⟨P,Q⟩, serta P,Q ∈ C¹(D). Jika terdapat φ ∈ C²(D) dengan F = ∇φ, maka P = φₓ dan Q = φᵧ. Kesamaan turunan campuran memberi ∂P/∂y = ∂Q/∂x, syarat perlu bagi medan gradien. Syarat ini cukup pada domain terbuka terhubung sederhana dengan hipotesis keteraturan tersebut, tetapi tidak pada setiap domain.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan lokal memakai ∂P/∂y = ∂Q/∂x. Langkahnya: (1) tulis P dan Q sesuai urutan F = ⟨P,Q⟩; (2) hitung ∂P/∂y dan ∂Q/∂x tanpa menukar variabel; (3) bandingkan hasilnya sebagai fungsi pada domain. Jika berbeda di suatu titik, F bukan gradien di seluruh domain itu. Jika sama, keberadaan potensial belum terjamin tanpa informasi topologi domain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨y,x⟩ memiliki Pᵧ = 1 dan Qₓ = 1. Potensial φ = xy memenuhi φₓ = y dan φᵧ = x. Sebaliknya, G = ⟨y,-x⟩ memiliki Pᵧ = 1 dan Qₓ = -1, sehingga G bukan gradien pada ℝ². Latihan: uji H = ⟨2xy,x²⟩ dengan membandingkan kedua turunan silang.</p>
<h4>Batas Cakupan</h4><p>Kesamaan turunan silang digunakan sebagai pemeriksaan, bukan dibuktikan mendalam. Keterbatasan kriteria pada domain berlubang dan syarat topologinya dibahas pada bab tentang uji curl dan domain.</p>
<h4>Keterkaitan</h4><p>Subbab A menjelaskan asal komponen dari potensial, sedangkan Bab 3 mengembangkan uji turunan silang. Integral garis di Buku 24 melengkapi interpretasi konservatif. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Kesamaan turunan silang bukan bukti otomatis pada sembarang domain. Jangan membandingkan ∂P/∂x dengan ∂Q/∂y; pasangan yang tepat di bidang ialah ∂P/∂y dan ∂Q/∂x.</p>
</details>
<details>
<summary><h3>E. Kasus batas: potensial yang tidak dapat ditulis dalam bentuk dasar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bahwa potensial tidak harus berupa polinomial dan memeriksa medan dari fungsi logaritma atau akar pada domain yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Potensial logaritmik dan aturan rantai.</li><li>Potensial berupa jarak dari titik asal.</li><li>Domain fungsi dan titik tempat turunan tidak terdefinisi.</li><li>Memeriksa hasil dengan menghitung kembali gradien.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, φ ∈ C¹(D) dapat menjadi potensial meski berbentuk logaritma atau akar. Syarat F = ∇φ berlaku hanya di titik D tempat φ terdiferensialkan. Jika φ = ln r dengan r = √(x²+y²), domain alaminya mengecualikan titik asal. Notasi ∇φ = ⟨φₓ,φᵧ⟩ tetap berlaku di domain tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan rantai memberi ∇ln g = (1/g)∇g untuk g &gt; 0. Untuk memeriksa bentuk ini: (1) tentukan syarat domain logaritma atau akar; (2) turunkan fungsi dalam dengan aturan rantai; (3) sederhanakan komponen, bandingkan dengan medan, dan pastikan titik singular tidak masuk domain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada D = ℝ² \ {(0,0)}, ambil φ = ½ln(x²+y²). Karena x²+y² &gt; 0, φ terdefinisi dan terdiferensialkan di D. Turunannya φₓ = ½ · 2x/(x²+y²) = x/(x²+y²) dan φᵧ = y/(x²+y²). Jadi ∇φ = ⟨x,y⟩/(x²+y²). Latihan: hitung gradien φ = √(x²+y²) pada D = ℝ² \ {(0,0)}.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa turunan pada domain yang mengecualikan titik singular. Sirkulasi pada lintasan yang mengelilingi singularitas dan dampak topologi domain ditunda ke Bab 11. Pemilihan cabang fungsi kompleks tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab ini memperluas bentuk potensial pada Subbab A dengan aturan rantai dan menekankan pentingnya domain seperti pada Subbab D. Aplikasi potensial logaritmik dapat dikaitkan dengan Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Jangan memasukkan titik asal ke domain potensial logaritmik karena fungsi dan medan hasilnya tidak terdefinisi di sana. Jangan menghilangkan faktor aturan rantai atau menganggap potensial harus polinomial agar gradiennya sah.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Uji Konservatif pada Dua Dimensi</h2></summary>
<p><strong>Batas bab:</strong> Bab ini menguji medan bidang melalui turunan silang, membedakan syarat perlu dari kesimpulan yang bergantung pada domain, dan mengaitkan hasil uji dengan pencarian potensial. Topologi domain dan kriteria kecukupan dibahas pada Bab 5 dan Bab 11.</p>
<p><strong>Catatan:</strong> Untuk F = ⟨P, Q⟩ dengan P dan Q berketerdiferensialan kontinu, P_y = Q_x merupakan syarat perlu kekonservatifan. Kesamaan ini cukup jika domain terbuka dan terhubung sederhana. Tafsirkan hasil uji dengan memperhatikan domain.</p>
<details>
<summary><h3>A. Rumus uji P_y = Q_x</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan turunan silang medan bidang serta menyatakan kesimpulan uji secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Notasi F = ⟨P, Q⟩ serta arti P_y dan Q_x.</li><li>Kesamaan turunan silang sebagai syarat perlu.</li><li>Perbedaan gagal uji dan lolos uji.</li><li>Pengaruh domain terhadap kesimpulan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, serta P, Q ∈ C¹(D). Medan F = ⟨P, Q⟩ konservatif jika ada φ ∈ C²(D) sehingga F = ∇φ = ⟨φ_x, φ_y⟩. Teorema turunan campuran memberi syarat perlu P_y = Q_x. Jika D juga terhubung sederhana, kesamaan ini cukup. Tanpa syarat domain tersebut, kesamaan saja tidak menjamin satu potensial pada seluruh D.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji: P_y = Q_x. Langkahnya: (1) identifikasi P dan Q sebagai komponen pertama dan kedua; (2) turunkan P terhadap y dan Q terhadap x; (3) bandingkan sebagai fungsi pada domain, bukan hanya di satu titik; (4) jika berbeda, simpulkan F tidak konservatif. Jika sama, nyatakan medan lolos uji lokal dan periksa syarat domain sebelum menyimpulkan konservatif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨x² − xy, y² − xy⟩, dengan P = x² − xy dan Q = y² − xy. Diperoleh P_y = −x dan Q_x = −y. Karena −x ≠ −y sebagai fungsi pada ℝ², medan gagal uji. Di (1, 0), nilainya −1 dan 0. Jadi F tidak konservatif pada ℝ². Latihan: untuk F = ⟨2xy, x²⟩ pada ℝ², hitung P_y dan Q_x, lalu simpulkan hasil dan alasannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan teorema turunan campuran atau menguraikan konstruksi potensial. Kecukupan uji pada domain berlubang dibahas di Bab 5 dan Bab 11.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai notasi medan dari Bab 2 dan mengantar pencarian potensial pada Bab 6. Bandingkan dengan Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Jangan menghitung P_x atau Q_y: pasangan yang diuji ialah P_y dan Q_x. Kesalahan lain ialah menganggap kesamaan di satu titik membuktikan kesamaan fungsi, atau menganggap turunan silang yang sama selalu menjamin potensial tanpa memeriksa domain.</p>
</details>
<details>
<summary><h3>B. Uji pada medan yang lolos</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji medan dengan turunan silang sama, menyimpulkan sesuai syarat domain, dan menyiapkan pencarian potensial.</p>
<h4>Poin bahasan</h4><ul><li>Kesamaan turunan silang sebagai hasil uji.</li><li>Syarat domain untuk menyimpulkan kekonservatifan.</li><li>Hubungan uji dengan pencarian φ.</li><li>Konstanta integrasi yang mungkin bergantung pada variabel lain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, serta F = ⟨P, Q⟩ dengan P, Q ∈ C¹(D). Jika P_y = Q_x di seluruh D dan D terhubung sederhana, terdapat potensial φ ∈ C²(D) dengan F = ∇φ. Jika keterhubungan sederhana belum dipastikan, medan baru lolos uji turunan silang, belum tentu memiliki potensial global.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa P_y = Q_x; potensial memenuhi φ_x = P dan φ_y = Q. Langkahnya: (1) hitung dan sederhanakan kedua turunan silang hingga identik; (2) nyatakan domain dan periksa syarat kecukupan; (3) jika syarat berlaku, integralkan P terhadap x untuk memperoleh calon φ(x, y) beserta fungsi tambahan g(y); (4) turunkan calon terhadap y, samakan dengan Q, lalu tentukan g(y).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2x e^(xy) + x²y e^(xy), x³e^(xy) + 2y⟩ pada ℝ². P_y = 2x²e^(xy) + x³y e^(xy) + x²e^(xy) = x²e^(xy)(xy + 3). Q_x = 3x²e^(xy) + x³y e^(xy) = x²e^(xy)(xy + 3). Karena keduanya sama dan ℝ² terbuka serta terhubung sederhana, F konservatif. Potensialnya φ = x²e^(xy) + y², sebab φ_x = P dan φ_y = Q. Latihan: uji F = ⟨y², 2xy⟩ pada ℝ². Jika lolos, tentukan langkah pertama mencari potensial.</p>
<h4>Batas Cakupan</h4><p>Contoh memverifikasi potensial untuk memperjelas hasil uji, tetapi teknik integrasi dengan fungsi tambahan dibahas sistematis pada Bab 6. Domain berlubang dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4><p>Subbab ini melanjutkan Subbab A dan menjembatani pencarian potensial di Bab 6, Buku 26. Lihat Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Kesamaan turunan silang tidak menggantikan pemeriksaan domain. Saat mengintegralkan P terhadap x, jangan hilangkan g(y), agar seluruh kemungkinan solusi terwakili.</p>
</details>
<details>
<summary><h3>C. Uji pada medan tetap dan medan radial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji medan tetap dan medan radial sederhana, menghitung turunan silang, serta menafsirkan hasil nol tanpa menganggap semua medan radial konservatif di setiap domain.</p>
<h4>Poin bahasan</h4><ul><li>Komponen konstan dan turunan parsial nol.</li><li>Medan posisi F = ⟨x, y⟩.</li><li>Perbandingan hasil uji dengan syarat domain.</li><li>Perbedaan medan radial sederhana dan bentuk radial bersingularitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D ⊆ ℝ² terbuka dan terhubung, dengan F = ⟨P, Q⟩ dan P, Q ∈ C¹(D). Medan tetap F = ⟨a, b⟩, dengan a dan b konstanta, memenuhi P_y = Q_x = 0. Medan F = ⟨x, y⟩ juga memenuhi kesamaan ini. Jika D terhubung sederhana, uji memastikan adanya φ dengan F = ∇φ. Bentuk radial lain harus diperiksa langsung, terutama bila komponennya tidak terdefinisi di suatu titik.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = ⟨P, Q⟩, gunakan P_y = Q_x. Langkahnya: (1) tulis komponen sebagai fungsi koordinat dan parameter; (2) hitung P_y dan Q_x, termasuk turunan konstanta yang bernilai nol; (3) bandingkan pada domain; (4) jika domain terhubung sederhana dan hasilnya sama, simpulkan konservatif serta, bila diminta, verifikasi dengan φ. Untuk medan posisi, ∇((x² + y²)/2) = ⟨x, y⟩.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨3, −2⟩ pada ℝ². P_y = ∂(3)/∂y = 0 dan Q_x = ∂(−2)/∂x = 0, sehingga medan lolos uji. Potensialnya φ = 3x − 2y, sebab ∇φ = ⟨3, −2⟩. Perubahan potensial dari (0, 0) ke (1, 2) ialah 3 − 4 = −1. Latihan: uji F = ⟨x + y, x + y⟩ pada ℝ² dengan menghitung kedua turunan silang dan tentukan apakah uji menjamin konservatif.</p>
<h4>Batas Cakupan</h4><p>Contoh medan radial dibatasi pada medan posisi yang terdefinisi di seluruh ℝ². Medan radial dengan penyebut yang dapat nol, atau domain yang mengecualikan titik tertentu, perlu pemeriksaan domain lebih lanjut.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan aturan turunan dari Buku 23 dan mengaitkan hasil uji dengan potensial pada Bab 6. Bandingkan medan gradien dengan Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §4.4.</p>
<h4>Kesalahan umum</h4><p>Medan tetap tetap dapat diturunkan terhadap koordinat; turunannya hanya nol. Sebaliknya, turunan silang nol tidak membenarkan pengabaian titik tempat medan tidak terdefinisi.</p>
</details>
<details>
<summary><h3>D. Membedakan medan yang mirip melalui uji</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan medan dengan komponen mirip, mengenali pengaruh tanda, dan menentukan medan yang lolos uji pada domain yang dinyatakan.</p>
<h4>Poin bahasan</h4><ul><li>Pasangan medan dengan perubahan tanda.</li><li>Turunan silang yang sama atau berlawanan.</li><li>Pemeriksaan identitas pada seluruh domain.</li><li>Kesimpulan konservatif dengan syarat domain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, serta F = ⟨P, Q⟩ dengan P, Q ∈ C¹(D). Kekonservatifan mensyaratkan F = ∇φ, sehingga P_y = Q_x. Jika D terhubung sederhana, persamaan itu juga cukup. Perubahan tanda pada medan dengan komponen serupa dapat mengubah turunan silang dan menggagalkan persamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji setiap medan secara terpisah dengan P_y = Q_x. Langkahnya: (1) beri nama komponen pertama dan kedua setiap medan; (2) turunkan komponen pertama terhadap y dan kedua terhadap x; (3) tulis hasil berdampingan agar tanda terlihat; (4) medan yang gagal tidak konservatif. Untuk medan yang lolos, periksa syarat domain sebelum menyatakan konservatif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada ℝ², F₁ = ⟨y, x⟩ memberi P_y = 1 dan Q_x = 1, sehingga lolos. Potensialnya φ = xy, sebab φ_x = y dan φ_y = x. Sebaliknya, F₂ = ⟨y, −x⟩ memberi P_y = 1 dan Q_x = −1, sehingga gagal; kedua fungsi turunan berbeda di setiap titik. Latihan: uji F₁ = ⟨2xy, x²⟩ dan F₂ = ⟨2xy, −x²⟩ pada ℝ². Hitung P_y dan Q_x masing-masing, lalu nyatakan hasilnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membandingkan hasil uji, bukan mengembangkan teori bentuk diferensial atau integral sepanjang lintasan tertutup. Pembuktian ketiadaan potensial melalui lintasan tertutup ditempatkan pada bab terkait di Buku 26.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan rumus Subbab A dan menyiapkan penghitungan integral garis pada Buku 26. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Jangan memilih medan dari kemiripan komponen atau jumlah tanda positif. Bandingkan turunan silang yang tepat. Kesalahan tanda pada Q_x, khususnya saat Q memuat −x, dapat membalikkan kesimpulan.</p>
</details>
<details>
<summary><h3>E. Kasus batas: uji yang lolos pada medan tanpa potensial global</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa lolos uji turunan silang belum tentu memberi potensial global, memeriksa domain, dan membedakan domain berlubang dari setengah bidang.</p>
<h4>Poin bahasan</h4><ul><li>Medan sudut pada bidang tanpa titik asal.</li><li>Perhitungan P_y dan Q_x pada domain yang sah.</li><li>Hambatan potensial global pada domain berlubang.</li><li>Perubahan kesimpulan pada setengah bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, F = ⟨P, Q⟩ dengan P, Q ∈ C¹(D) konservatif jika F = ∇φ. Kesamaan P_y = Q_x perlu, tetapi belum cukup jika domain tidak terhubung sederhana. Contohnya D = ℝ² \ {(0, 0)}, domain terbuka dan terhubung tetapi berlubang. Medan sudut F = ⟨−y/(x² + y²), x/(x² + y²)⟩ terdefinisi dan lolos uji di D.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk medan itu, P_y = (y² − x²)/(x² + y²)² dan Q_x = (y² − x²)/(x² + y²)². Langkahnya: (1) tentukan titik yang dikecualikan dan pastikan medan terdefinisi; (2) hitung P_y dan Q_x pada domain; (3) untuk menguji potensial global, evaluasi integral pada lingkaran satuan, r(t) = ⟨cos t, sin t⟩, 0 ≤ t ≤ 2π; (4) jika integral tertutup tidak nol, medan tidak konservatif. Di setengah bidang x &gt; 0, sudut dapat dipilih kontinu dan medan memiliki potensial φ = arctan(y/x).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada lingkaran satuan, F(r(t)) = ⟨−sin t, cos t⟩ dan r′(t) = ⟨−sin t, cos t⟩. Maka F · r′ = sin²t + cos²t = 1, sehingga ∮ F · dr = ∫₀²π 1 dt = 2π. Integral tertutup tidak nol, jadi tidak ada potensial global di ℝ² tanpa titik asal, walaupun P_y = Q_x. Latihan: batasi medan yang sama pada x &gt; 0. Tentukan potensial φ = arctan(y/x) dengan menghitung φ_x dan φ_y, lalu jelaskan mengapa domain mengubah kesimpulan.</p>
<h4>Batas Cakupan</h4><p>Contoh ini menunjukkan peran topologi domain, tetapi tidak mengembangkan klasifikasi domain atau pembuktian umum kriteria integral tertutup. Materi sistematis tentang domain berlubang dilanjutkan di Bab 11.</p>
<h4>Keterkaitan</h4><p>Subbab ini melengkapi Subbab A sampai D dan mengantar pembahasan domain pada Bab 5. Hubungan medan konservatif dan integral garis dibahas pada Buku 26 dan Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan adanya potensial global hanya dari P_y = Q_x. Turunan dihitung pada domain tanpa titik asal, bukan di titik asal tempat medan tidak terdefinisi. Jangan abaikan integral pada lintasan tertutup saat menguji hambatan global.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Uji Curl Nol sebagai Syarat Konservatif</h2></summary>
<p><strong>Batas bab:</strong> Bab ini menguji curl F = 0 sebagai syarat perlu medan konservatif di ℝ³. Kesimpulan dibatasi pada domain yang belum memenuhi syarat kecukupan. Bukti kecukupan pada domain tertentu dibahas di Bab 5.</p>
<p><strong>Catatan:</strong> Untuk F = ⟨P, Q, R⟩ berkelas C¹ pada domain terbuka, curl F dihitung dari turunan silang komponennya. Curl nol perlu bagi konservativitas, tetapi belum cukup tanpa informasi domain.</p>
<details>
<summary><h3>A. Uji curl F = 0 pada ruang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung tiga komponen curl, memeriksa apakah semuanya nol, dan menyatakannya sebagai syarat perlu konservativitas.</p>
<h4>Poin bahasan</h4><ul><li>Definisi curl F = ⟨P, Q, R⟩ dan arah komponennya.</li><li>Selisih turunan parsial silang pada setiap komponen.</li><li>Perlunya memeriksa ketiga komponen.</li><li>Contoh gradien potensial φ(x,y,z) = xyz.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ³ terbuka dan F = ⟨P,Q,R⟩ ∈ C¹(D). Curl F didefinisikan sebagai ∇ × F = ⟨Rᵧ − Q𝓏, P𝓏 − Rₓ, Qₓ − Pᵧ⟩. Jika F = ∇φ dan φ memiliki turunan kedua kontinu, maka ∇ × F = 0 pada D. Ini syarat perlu; kebalikannya memerlukan syarat tambahan pada D.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ∇ × F = ⟨∂R/∂y − ∂Q/∂z, ∂P/∂z − ∂R/∂x, ∂Q/∂x − ∂P/∂y⟩. Prosedur: (1) Tetapkan P, Q, R dan domain tempat turunannya terdefinisi. (2) Hitung enam turunan silang dan susun tiga selisih sesuai urutan komponen. (3) Periksa ketiganya. Jika satu tidak nol, F bukan gradien pada domain itu. Jika semuanya nol, simpulkan hanya bahwa syarat perlu terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨yz,xz,xy⟩ pada D = ℝ³. Pᵧ = z, P𝓏 = y, Qₓ = z, Q𝓏 = x, Rₓ = y, dan Rᵧ = x. Maka ∇ × F = ⟨x − x, y − y, z − z⟩ = ⟨0,0,0⟩. Ketiga komponennya nol. Latihan: hitung curl G untuk G = ⟨x²y, yz², xz⟩ pada ℝ³ dan nyatakan komponen yang tidak nol.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan kecukupan uji curl nol atau menyatakan setiap domain memiliki potensial global. Fokusnya perhitungan turunan silang dan kesimpulan yang sah. Rumus curl dan tafsir awalnya telah diperkenalkan pada Buku 23 Bab 6.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai konsep curl dari Buku 23 Bab 6 dan menghubungkan syarat perlu konservativitas dengan potensial skalar pada Bab 3. Kecukupan uji pada domain yang sesuai dibahas di Bab 5; penerapan fisiknya terkait Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.5.</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan curl nol setelah memeriksa hanya satu atau dua komponen. Ketiganya harus diperiksa. Curl nol juga tidak otomatis berarti medan konservatif; domain dan syarat tambahan perlu disebutkan.</p>
</details>
<details>
<summary><h3>B. Hubungan uji curl dengan uji dua dimensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis medan bidang sebagai medan tiga komponen dengan komponen z nol, menghitung curl, dan mengenali kesamaan turunan silang dalam uji dua dimensi.</p>
<h4>Poin bahasan</h4><ul><li>Medan bidang F(x,y) = ⟨P(x,y),Q(x,y)⟩ sebagai ⟨P,Q,0⟩.</li><li>Komponen z curl dan tanda selisih turunannya.</li><li>Kesetaraan ∂P/∂y = ∂Q/∂x dengan curl nol.</li><li>Perbedaan uji bidang dan uji medan ruang penuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan F = ⟨P,Q⟩ dengan P,Q ∈ C¹(D). Tuliskan di ℝ³ sebagai F̃ = ⟨P(x,y),Q(x,y),0⟩. Curl-nya ialah ⟨0,0,∂Q/∂x − ∂P/∂y⟩. Jadi curl F̃ = 0 tepat ketika ∂P/∂y = ∂Q/∂x pada D. Kesamaan ini syarat perlu konservativitas; kecukupannya bergantung pada topologi D.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ∇ × F̃ = ⟨0,0,Qₓ − Pᵧ⟩, sehingga curl nol berarti Pᵧ = Qₓ. Prosedur: (1) Tulis medan sebagai ⟨P,Q,0⟩ agar komponen tidak tertukar. (2) Hitung Pᵧ dan Qₓ secara terpisah. (3) Hitung Qₓ − Pᵧ sebagai komponen z curl dan nyatakan apakah syarat perlu terpenuhi pada domain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2xy,x²⟩ pada ℝ². Untuk P = 2xy dan Q = x², Pᵧ = 2x dan Qₓ = 2x. Maka ∇ × F̃ = ⟨0,0,2x − 2x⟩ = ⟨0,0,0⟩. Medan memenuhi syarat perlu curl nol. Latihan: uji H = ⟨x + y,x − y⟩ pada ℝ² dengan menghitung H₁ᵧ dan H₂ₓ, lalu tulis curl tiga dimensinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas medan bidang ⟨P,Q,0⟩. Medan dengan komponen z bukan nol adalah medan ruang dan memerlukan pemeriksaan ketiga komponen curl. Kesamaan turunan silang ini bukan bukti kecukupan pada semua domain.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan uji bidang pada Bab 3 dengan uji ruang pada Subbab A. Syarat kecukupan untuk domain terhubung sederhana dibahas di Bab 5. Konservativitas dan kerja lintasan dikembangkan dalam Buku 26, sedangkan sirkulasi terkait Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Jangan membandingkan Pₓ dengan Qᵧ; yang dibandingkan ialah Pᵧ dan Qₓ. Komponen z curl nol karena P dan Q tidak bergantung pada z dan komponen ketiga medan nol. Untuk medan ruang penuh, uji dua dimensi tidak cukup.</p>
</details>
<details>
<summary><h3>C. Medan irrotasional yang gagal konservatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji medan bercurl tidak nol, menunjukkan komponen yang gagal, dan menyimpulkan medan tidak mungkin menjadi gradien potensial pada domainnya.</p>
<h4>Poin bahasan</h4><ul><li>Irrotasional berarti curl F = 0.</li><li>Kontraposisinya: curl tidak nol meniadakan konservativitas.</li><li>Komponen curl yang menunjukkan kegagalan.</li><li>Tafsiran komponen curl sebagai arah sumbu rotasi lokal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk domain terbuka D ⊆ ℝ³ dan F = ⟨P,Q,R⟩ ∈ C¹(D), irrotasional berarti ∇ × F = 0 di setiap titik D. Jika curl tidak nol pada setidaknya satu titik, F tidak mungkin sama dengan ∇φ pada D untuk potensial φ dengan turunan kedua kontinu. Komponen curl yang tidak nol berarti medan bukan irrotasional. Kesimpulan ini tidak mensyaratkan domain terhubung sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ∇ × F = ⟨Rᵧ − Q𝓏, P𝓏 − Rₓ, Qₓ − Pᵧ⟩. Prosedur: (1) Tentukan domain dan pastikan komponen medan terdiferensialkan di sana. (2) Hitung tiga selisih turunan dan substitusikan titik uji jika komponen bergantung posisi. (3) Jika suatu komponen tidak nol pada titik domain, simpulkan F tidak konservatif pada domain itu; komponen tersebut menunjukkan arah sumbu lokal curl.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨0,x,0⟩ pada ℝ³, dengan P = 0, Q = x, R = 0. Maka Rᵧ − Q𝓏 = 0, P𝓏 − Rₓ = 0, dan Qₓ − Pᵧ = 1 − 0 = 1. Jadi ∇ × F = ⟨0,0,1⟩, bukan nol, sehingga F tidak konservatif pada ℝ³. Latihan: hitung curl G untuk G = ⟨−y,0,0⟩ pada ℝ³ dan tentukan apakah G konservatif.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menurunkan hubungan kuantitatif curl dengan sirkulasi pada kurva tertutup. Fokusnya memakai curl sebagai uji perlu dan menemukan kegagalan konservativitas. Sirkulasi dan teorema terkait dibahas pada Buku 27.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai rumus Subbab A sebagai uji penolakan dan menjadi pembanding bagi medan bercurl nol pada Subbab D dan E. Hubungan lokal curl dengan sirkulasi dikembangkan dalam Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Medan tidak konservatif jika dua komponen curl nol tetapi komponen ketiga tidak. Curl nol menuntut semua komponen nol di seluruh domain. Komponen curl tak nol menunjukkan kegagalan konservativitas, bukan sekadar kegagalan suatu metode mencari potensial.</p>
</details>
<details>
<summary><h3>D. Menyusun medan konservatif tiga dimensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membentuk medan dari potensial skalar dengan menghitung gradien, lalu memverifikasi hasil memakai curl untuk mendeteksi kesalahan diferensiasi atau urutan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Potensial skalar φ sebagai fungsi pada domain ruang.</li><li>Perhitungan gradien untuk setiap komponen.</li><li>Verifikasi ∇ × (∇φ) = 0 untuk potensial yang cukup mulus.</li><li>Contoh potensial berbentuk hasil kali xyz.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ³ terbuka dan φ ∈ C²(D). Medan F adalah medan gradien dari φ jika F = ∇φ = ⟨φₓ,φᵧ,φ𝓏⟩. Kesamaan turunan parsial campuran memberi ∂P/∂y = ∂Q/∂x, ∂P/∂z = ∂R/∂x, dan ∂Q/∂z = ∂R/∂y. Karena itu ∇ × F = 0. Medan yang dibentuk demikian konservatif pada setiap domain tempat φ terdefinisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ∇φ = ⟨∂φ/∂x,∂φ/∂y,∂φ/∂z⟩ dan ∇ × (∇φ) = 0. Prosedur: (1) Pilih fungsi skalar φ yang terdiferensialkan dua kali pada domain. (2) Turunkan φ terhadap x, y, dan z untuk memperoleh P, Q, dan R. (3) Substitusikan hasil ke rumus curl dan sederhanakan ketiga selisih untuk memastikan semuanya nol.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: ambil φ(x,y,z) = xyz pada ℝ³. Maka ∇φ = ⟨∂(xyz)/∂x, ∂(xyz)/∂y, ∂(xyz)/∂z⟩ = ⟨yz,xz,xy⟩. Curl-nya ialah ⟨∂(xy)/∂y − ∂(xz)/∂z, ∂(yz)/∂z − ∂(xy)/∂x, ∂(xz)/∂x − ∂(yz)/∂y⟩ = ⟨x − x,y − y,z − z⟩ = ⟨0,0,0⟩. Latihan: untuk φ = x²y + z, hitung ∇φ dan verifikasi curl hasilnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membentuk medan ketika potensial telah diberikan. Cara menemukan potensial dari komponen medan, termasuk konstanta integrasi dan konsistensi antarkomponen, dibahas pada bab berikutnya.</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan gradien dari Buku 22 Bab 12 dengan uji curl Subbab A. Pencarian potensial dan kecukupan uji pada domain yang sesuai dilanjutkan di Bab 5; tafsir kerja potensial terkait Buku 26. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Jangan menghilangkan variabel saat menurunkan hasil kali, misalnya menulis ∂(xyz)/∂x = xz. Turunan yang benar ialah yz karena y dan z diperlakukan sebagai konstanta. Jangan menukar urutan komponen gradien atau curl.</p>
</details>
<details>
<summary><h3>E. Kasus batas: curl nol pada medan dengan singularitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa curl pada domain tanpa singularitas, membatasi kesimpulan lokal, dan membedakan potensial lokal dari potensial tunggal pada seluruh domain.</p>
<h4>Poin bahasan</h4><ul><li>Domain medan yang mengecualikan titik atau sumbu singular.</li><li>Perhitungan curl hanya pada titik tempat medan terdefinisi.</li><li>Potensial lokal dan kegagalan potensial global pada domain berlubang.</li><li>Perlunya menyebutkan domain sebelum memakai uji curl.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D = {(x,y,z) ∈ ℝ³ : x² + y² &gt; 0}, yaitu ruang tanpa sumbu z. Medan F = ⟨−y/r²,x/r²,0⟩, dengan r² = x² + y², berkelas C¹ pada D, tetapi tidak terdefinisi pada sumbu yang dikeluarkan. Di D berlaku ∇ × F = 0. Setiap titik memiliki lingkungan kecil yang tidak mengelilingi sumbu dan memungkinkan potensial lokal. Namun, D tidak terhubung sederhana, sehingga curl nol tidak menjamin potensial global.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = ⟨P,Q,0⟩, gunakan curl F = ⟨0,0,Qₓ − Pᵧ⟩. Prosedur: (1) Tentukan tempat penyebut tidak nol dan jadikan himpunan itu domain. (2) Hitung Qₓ − Pᵧ hanya pada domain, bukan di titik singular. (3) Nyatakan curl nol sebagai syarat perlu dan potensial lokal, lalu periksa topologi sebelum menyimpulkan adanya potensial global. Sirkulasi pada kurva tertutup dapat menguji globalitas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada D di atas, P = −y/(x²+y²) dan Q = x/(x²+y²). Diperoleh Qₓ = (y² − x²)/(x²+y²)² dan Pᵧ = (y² − x²)/(x²+y²)². Jadi curl F = ⟨0,0,0⟩ pada D. Namun, pada lingkaran C(t) = ⟨cos t,sin t,0⟩, 0 ≤ t ≤ 2π, F(C(t)) = ⟨−sin t,cos t,0⟩ dan C′(t) = ⟨−sin t,cos t,0⟩. Maka ∮_C F · dr = ∫₀²π 1 dt = 2π, bukan nol, sehingga tidak ada potensial global pada D. Latihan: untuk G = ⟨−y/(x²+y²),x/(x²+y²),0⟩, tentukan domainnya dan hitung sirkulasinya pada lingkaran berjari-jari 2 di bidang z = 0.</p>
<h4>Batas Cakupan</h4><p>Contoh ini membedakan potensial lokal dan global, tetapi tidak mengklasifikasikan semua domain yang membuat uji curl cukup. Bukti kriteria kecukupan dan prosedur sistematis mencari potensial dibahas pada Bab 5. Sirkulasi di sini hanya menguji klaim global pada contoh.</p>
<h4>Keterkaitan</h4><p>Subbab ini membatasi simpulan Subbab A dan menyiapkan pembahasan domain pada Bab 5. Integral garis dan sirkulasi untuk menguji potensial global berkaitan dengan Buku 26 serta teorema sirkulasi pada Buku 27. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Jangan menghitung curl seolah-olah medan terdefinisi pada sumbu z, karena penyebutnya nol di sana. Curl nol juga tidak membuktikan adanya potensial global. Nyatakan domain dan periksa keterhubungannya; pada contoh ini sirkulasi tak nol membuktikan potensial tunggal global tidak ada.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Domain Simpel Terhubung dan Kelengkungan Jalur</h2></summary>
<p><strong>Batas bab:</strong> Domain terbuka di ℝ² dan ℝ³ dengan lubang sederhana. Topologi formal, homotopi, dan klasifikasi lubang umum tidak dibahas.</p>
<p><strong>Catatan:</strong> Bentuk domain menentukan apakah curl nol menjamin potensial global. Kesimpulan berlaku pada domain efektif tempat medan terdefinisi.</p>
<details>
<summary><h3>A. Arti simpel terhubung secara intuitif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji bentuk domain secara intuitif dan membedakan syarat cukup potensial global dari informasi lokal.</p>
<h4>Poin bahasan</h4><ul><li>Domain terbuka dan terhubung.</li><li>Kurva tertutup dapat menyusut ke satu titik tanpa keluar domain.</li><li>Bidang penuh, setengah bidang, bidang berlubang, dan ruang berlubang.</li><li>Hubungan topologi, curl nol, dan integral kurva tertutup.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Domain D ⊆ ℝ² atau ℝ³ disebut simpel terhubung secara intuitif jika terbuka, terhubung, dan setiap kurva tertutup di D dapat menyusut ke satu titik di dalam D. Jika F ∈ C¹(D), ∇ × F = 0 cukup untuk menyimpulkan F = ∇φ pada domain simpel terhubung. Di ℝ², untuk F = ⟨P,Q⟩, curl nol berarti ∂P/∂y = ∂Q/∂x. Tanpa syarat domain, curl nol belum menjamin potensial global.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F ∈ C¹(D): (1) Nyatakan D dan tandai titik atau garis yang dikeluarkan. (2) Periksa apakah setiap kurva tertutup dapat menyusut di D, bukan hanya bentuk luarnya. (3) Hitung ∇ × F, atau ∂P/∂y dan ∂Q/∂x di bidang. Jika D simpel terhubung dan curl nol, simpulkan F = ∇φ. Maka ∮_C F · dr = 0 untuk setiap kurva tertutup C di D.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> D = ℝ² dan F = ⟨2x,2y⟩. D simpel terhubung dan ∂P/∂y = 0 = ∂Q/∂x. Integrasi P terhadap x memberi φ = x² + g(y). Dari φ_y = g′(y) = 2y, diperoleh g(y) = y²; jadi F = ∇(x² + y²). Untuk lintasan (0,0) ke (1,2), integralnya φ(1,2) − φ(0,0) = 5. <strong>Latihan:</strong> Tentukan apakah D = {(x,y): y &gt; 0} simpel terhubung, uji F = ⟨3x²,4y⟩, lalu hitung potensialnya.</p>
<h4>Batas Cakupan</h4><p>Penyusutan kurva dijelaskan intuitif, bukan sebagai definisi homotopi atau bukti teorema. Uji curl nol berlaku untuk medan C¹ pada domain terbuka terhubung; domain berlubang dibahas berikutnya.</p>
<h4>Keterkaitan</h4><p>Menggunakan medan dan turunan parsial Buku 24, serta menyiapkan uji konservatif Buku 26 dan sirkulasi Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Domain yang luas atau tampak tidak terhalang belum tentu simpel terhubung; lubang kecil dapat menghalangi penyusutan. Jangan menyimpulkan konservatif dari curl nol tanpa memeriksa singularitas dan keterhubungan domain.</p>
</details>
<details>
<summary><h3>B. Bidang berlubang satu titik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa bidang tanpa titik asal tidak simpel terhubung dan membedakan potensial pada potongan domain dari potensial global.</p>
<h4>Poin bahasan</h4><ul><li>D = ℝ² \ {(0,0)} dan kurva yang mengelilingi lubang.</li><li>Medan bercurl nol di setiap titik domain.</li><li>Sirkulasi tak nol menghalangi potensial global.</li><li>Potensial sudut pada domain yang dipotong sepanjang sinar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>D = ℝ² \ {(0,0)} terbuka dan terhubung, tetapi tidak simpel terhubung. Medan F = ⟨−y/r²,x/r²⟩, dengan r² = x² + y², dapat memenuhi ∂P/∂y = ∂Q/∂x tanpa potensial tunggal di seluruh D. Pada bidang yang dipotong sepanjang sinar, sudut θ dapat dipilih kontinu sebagai potensial.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Tentukan domain efektif dan pastikan r² ≠ 0. (2) Hitung ∂P/∂y = (y² − x²)/r⁴ dan ∂Q/∂x = (y² − x²)/r⁴; curl nol di D. (3) Untuk lingkaran satuan r(t) = ⟨cos t,sin t⟩, 0 ≤ t ≤ 2π, ∮_C F · dr = ∫₀²π 1 dt = 2π. Integral tak nol menolak potensial global. Pada potongan yang sesuai, φ = θ.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada C tersebut, F(r(t)) = ⟨−sin t,cos t⟩ dan r′(t) = ⟨−sin t,cos t⟩. Maka F · r′ = sin²t + cos²t = 1, sehingga ∫₀²π 1 dt = 2π. Jadi curl nol tidak menjamin potensial global pada bidang berlubang. <strong>Latihan:</strong> Untuk lingkaran berjari-jari 3, r(t) = ⟨3 cos t,3 sin t⟩, hitung sirkulasi medan yang sama dan tentukan apakah bergantung pada jari-jari.</p>
<h4>Batas Cakupan</h4><p>Potensial sudut hanya digunakan pada potongan tempat cabang sudut kontinu. Pemilihan cabang pada domain rumit dan bilangan lilit tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menerapkan uji curl dan integral garis Buku 24, menyiapkan potensial Buku 26, serta berkaitan dengan sirkulasi Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Curl nol di setiap titik tidak berarti konservatif global karena asal tidak termasuk domain. Jangan memakai θ sebagai fungsi bernilai tunggal di seluruh bidang berlubang tanpa potongan.</p>
</details>
<details>
<summary><h3>C. Ruang tanpa satu garis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji domain ruang tanpa satu garis dan memakai integral pada lingkaran pengeliling untuk menilai potensial global.</p>
<h4>Poin bahasan</h4><ul><li>Domain ℝ³ tanpa sumbu z.</li><li>Lingkaran pengeliling yang tak dapat menyusut di domain.</li><li>Medan azimut bercurl nol di luar sumbu.</li><li>Perbedaan bebas singularitas dan bersirkulasi tak nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>D = {(x,y,z) ∈ ℝ³: x² + y² &gt; 0} adalah ruang tanpa sumbu z. D terbuka dan terhubung, tetapi tidak simpel terhubung. Untuk ρ² = x² + y², medan F = ⟨−y/ρ²,x/ρ²,0⟩ berada di C¹(D) dan ∇ × F = 0. Kurva tertutup yang mengelilingi sumbu z dapat memiliki sirkulasi tak nol, sehingga F tak memiliki potensial global di D.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Catat ρ² &gt; 0 di D, sehingga komponen medan terdiferensialkan kontinu. (2) Hitung curl: ketiga komponennya nol karena turunan terhadap x dan y saling meniadakan, sedangkan komponen z nol dan tak bergantung pada z. (3) Parametrisasikan C(t) = ⟨a cos t,a sin t,z₀⟩, 0 ≤ t ≤ 2π. Karena F(C(t)) · C′(t) = 1, ∮_C F · dr = 2π.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ambil a = 2 dan z₀ = 1. C(t) = ⟨2 cos t,2 sin t,1⟩, F(C(t)) = ⟨−sin t/2,cos t/2,0⟩, dan C′(t) = ⟨−2 sin t,2 cos t,0⟩. Hasil kali titiknya 1, sehingga ∫₀²π 1 dt = 2π. Jadi F tidak konservatif global di D. <strong>Latihan:</strong> Hitung sirkulasi pada lingkaran berjari-jari 5 di bidang z = −2 untuk medan tersebut.</p>
<h4>Batas Cakupan</h4><p>Hanya dibahas lubang berupa satu garis dan kurva lingkaran. Singularitas pada garis lain, geometri umum, dan klasifikasi topologis ruang tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Memperluas contoh bidang berlubang Subbab B ke ruang tiga dimensi. Curl terkait Buku 24, integral garis Buku 26 dan Buku 27. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Jangan mengira curl nol menjamin potensial karena domain berada di ℝ³. Dimensi saja tidak menentukan kesimpulan; garis yang dikeluarkan dapat menghalangi penyusutan kurva pengeliling.</p>
</details>
<details>
<summary><h3>D. Uji potongan domain sebagai pemeriksaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih potongan agar sudut kontinu, menghitung potensial di sana, dan membatasi kesimpulan pada domain tepat.</p>
<h4>Poin bahasan</h4><ul><li>Bidang berlubang dipotong sepanjang sinar.</li><li>Sudut sebagai potensial pada daerah sesuai.</li><li>Rentang sudut bergantung pada potongan.</li><li>Konstanta integrasi dan potensial pada setiap komponen domain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil domain terbuka D* dari D = ℝ² \ {(0,0)} dengan mengeluarkan satu sinar, sehingga θ dapat dipilih kontinu. Medan F = ⟨−y/r²,x/r²⟩ berada di C¹(D*), memenuhi ∂P/∂y = ∂Q/∂x, dan F = ∇θ. Jika domain potongan terhubung, dua potensial bagi medan sama hanya berbeda konstanta. Rentang θ bergantung pada sinar yang dikeluarkan.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Nyatakan sinar yang dikeluarkan dan tetapkan rentang θ, misalnya 0 &lt; θ &lt; 2π untuk potongan sepanjang sumbu x positif. (2) Periksa ∇θ = ⟨−y/r²,x/r²⟩ di D*. (3) Untuk lintasan di D* dari A ke B, gunakan ∫_C F · dr = θ(B) − θ(A). Jika potongan terdiri atas beberapa komponen, tentukan konstanta tiap komponen terpisah.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada potongan 0 &lt; θ &lt; 2π, ambil A = (1,0) dan B = (0,1), dengan lintasan seperempat lingkaran satuan di kuadran pertama. θ(A) = 0 dan θ(B) = π/2. Karena F = ∇θ, integralnya θ(B) − θ(A) = π/2. Rentang ini tidak mencakup titik pada sinar positif yang dikeluarkan. <strong>Latihan:</strong> Untuk potongan −π/2 &lt; θ &lt; 3π/2, hitung perubahan potensial dari A = (1,0) ke B = (0,−1) melalui kuadran keempat.</p>
<h4>Batas Cakupan</h4><p>Potongan dipakai untuk memperoleh potensial lokal bernilai tunggal. Cara menyambungkan potongan menjadi potensial global pada domain berlubang tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menerapkan potensial Buku 26 dan integral garis Buku 24; perbandingan lintasan mengantar ke Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.5.</p>
<h4>Kesalahan umum</h4><p>Jangan gunakan rentang sudut yang melewati sinar potongan karena θ melompat sebesar 2π. Potensial pada satu potongan juga tidak membuktikan potensial global.</p>
</details>
<details>
<summary><h3>E. Kasus batas: domain simpel terhubung yang dipotong titik singular</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan daerah geometris dari domain efektif medan dan memeriksa apakah singularitas berada di dalam daerah.</p>
<h4>Poin bahasan</h4><ul><li>Domain ditentukan oleh tempat komponen medan terdefinisi dan terdiferensialkan.</li><li>Satu titik singular dapat menjadikan domain efektif berlubang.</li><li>Perbandingan curl nol dan integral kurva tertutup.</li><li>Kesimpulan konservatif dibatasi pada domain efektif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Domain efektif D adalah titik tempat F terdefinisi dengan regularitas yang diperlukan. Jika daerah soal U ⊆ ℝ² terbuka dan simpel terhubung, tetapi F singular di p ∈ U, medan hanya terdefinisi di D = U \ {p}. Untuk F ∈ C¹(D), ∂P/∂y = ∂Q/∂x di D belum menjamin F = ∇φ global, sebab D mungkin tidak simpel terhubung. Uji dilakukan pada D, bukan U.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Cari penyebut nol atau titik tempat medan tidak terdefinisi, lalu keluarkan dari U. (2) Hitung curl hanya di D, tempat F ∈ C¹(D). (3) Cari kurva tertutup di D dan hitung ∮_C F · dr; nilai tak nol membuktikan tidak ada potensial global. Jika domain efektif terpecah, uji tiap bagiannya.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada cakram satuan tanpa asal, ambil F = ⟨−y/(x²+y²),x/(x²+y²)⟩. Untuk C(t) = ⟨cos t,sin t⟩, F(C(t)) = ⟨−sin t,cos t⟩ dan C′(t) = ⟨−sin t,cos t⟩. Maka F · C′ = 1 dan ∮_C F · dr = ∫₀²π 1 dt = 2π. Curl nol di domain, tetapi F tidak konservatif global. <strong>Latihan:</strong> Ulangi uji pada cakram berjari-jari 2 tanpa asal dengan kurva lingkaran berjari-jari 1.</p>
<h4>Batas Cakupan</h4><p>Contoh hanya melibatkan satu singularitas titik dan medan di bidang. Klasifikasi singularitas, perilaku batas, dan banyak titik singular tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menggunakan pemeriksaan domain Subbab A sampai D, uji konservatif Buku 24 dan Buku 26, serta sirkulasi Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Jangan menguji curl pada daerah yang mencakup titik singular. Curl nol di semua titik selain singularitas juga tidak menjadikan medan konservatif pada cakram penuh.</p>
</details>
<details>
<summary><h3>F. Membandingkan domain bidang dan ruang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan akibat lubang titik di bidang dan ruang serta menilai apakah kurva tertutup dapat menyusut di dalam domain.</p>
<h4>Poin bahasan</h4><ul><li>Bidang tanpa satu titik dan lingkaran pengelilingnya.</li><li>Ruang tanpa satu garis dan lingkaran pengelilingnya.</li><li>Ruang tanpa satu titik berbeda dari ruang tanpa garis.</li><li>Hubungan geometri domain dan uji curl nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Domain terbuka D ⊆ ℝ² atau ℝ³ disebut simpel terhubung jika terhubung dan setiap kurva tertutup di dalamnya dapat menyusut ke satu titik. ℝ² tanpa satu titik dan ℝ³ tanpa satu garis tidak simpel terhubung. Sebaliknya, ℝ³ tanpa satu titik tetap simpel terhubung karena kurva dapat menghindari titik saat menyusut. Untuk F ∈ C¹(D), ∇ × F = 0 menjamin potensial pada domain simpel terhubung; di bidang, syaratnya ∂P/∂y = ∂Q/∂x.</p>
<h4>Rumus &amp; prosedur</h4><p>(1) Nyatakan himpunan yang dikeluarkan, misalnya ℝ² \ {(0,0)}, ℝ³ \ {(0,0,0)}, atau ℝ³ tanpa sumbu z. (2) Pilih kurva untuk menguji lubang, seperti lingkaran berpusat di asal atau mengelilingi sumbu. (3) Periksa apakah kurva dapat menyusut dalam domain, lalu gunakan curl nol hanya setelah syarat domain diperiksa. Integral tak nol ∮_C F · dr menolak potensial global.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk medan sudut F = ⟨−y/(x²+y²),x/(x²+y²)⟩ pada bidang berlubang, integral di lingkaran satuan 2π, sehingga tidak ada potensial global. Pada ruang tanpa titik, medan radial G = ⟨x,y,z⟩/r³, dengan r² = x²+y²+z², memiliki potensial φ = −1/r karena ∇(−1/r) = G. Ini berlaku di ℝ³ tanpa asal, domain simpel terhubung. <strong>Latihan:</strong> Jelaskan mengapa lingkaran satuan pada bidang z = 0 tidak dapat menyusut di ℝ³ tanpa sumbu z, lalu hitung integral medan azimut pada lingkaran itu.</p>
<h4>Batas Cakupan</h4><p>Perbandingan mencakup satu titik yang dikeluarkan di bidang atau ruang, serta satu garis yang dikeluarkan di ruang. Lubang berupa kurva atau permukaan lain tidak diklasifikasikan.</p>
<h4>Keterkaitan</h4><p>Merangkum Subbab A sampai E dan menghubungkan pemeriksaan domain Buku 24, potensial Buku 26, serta sirkulasi Buku 27. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §4.4.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap lubang titik di ℝ³ berdampak sama dengan lubang titik di ℝ², atau menyamakan ruang tanpa titik dengan ruang tanpa garis. Perilaku penyusutan kurvanya berbeda.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Langkah Menemukan Potensial Skalar</h2></summary>
<p><strong>Batas bab:</strong> Bab ini mencari potensial skalar dengan mengintegralkan komponen medan terhadap satu peubah dan menentukan fungsi sisa. Integral garis dari titik acuan sebagai cara mencari potensial dibahas di Bab 14.</p>
<p><strong>Catatan:</strong> Integrasi komponen harus disertai pemeriksaan konsistensi antarkomponen. Kesamaan turunan silang merupakan syarat perlu; pada domain terbuka terhubung sederhana dengan komponen medan C¹, syarat itu juga menjamin potensial.</p>
<details>
<summary><h3>A. Integrasi komponen pertama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh bentuk sementara potensial dengan mengintegralkan komponen pertama terhadap x dan mempertahankan fungsi sisa yang bergantung pada y.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan P = ∂φ/∂x untuk F = ⟨P,Q⟩.</li><li>Integrasi terhadap x dengan y dianggap konstan.</li><li>Alasan fungsi sisa ditulis h(y), bukan langsung sebagai tetapan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, F = ⟨P,Q⟩ memiliki komponen C¹, dan φ ∈ C² memenuhi F = ∇φ = ⟨∂φ/∂x, ∂φ/∂y⟩. Integrasi P terhadap x memberi φ(x,y) = ∫P(x,y) dx + h(y), sebab turunan terhadap x tidak menentukan bagian yang hanya bergantung pada y. Syarat perlu agar potensial mungkin ada ialah ∂P/∂y = ∂Q/∂x; untuk medan C¹ pada domain terhubung sederhana, syarat ini juga cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus utama: φ(x,y) = ∫P(x,y) dx + h(y), dengan ∂φ/∂x = P. Langkah: (1) Identifikasi P dari F = ⟨P,Q⟩, lalu integralkan terhadap x dengan y konstan. (2) Tambahkan h(y); jangan menetapkannya sebagai konstanta sebelum memakai komponen kedua. (3) Turunkan bentuk sementara terhadap y untuk menentukan h′(y) pada Subbab B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk F = ⟨2xy,x²⟩, integrasi komponen pertama memberi φ = ∫2xy dx = x²y + h(y). Turunannya terhadap x ialah 2xy, sesuai P, tetapi h belum ditentukan. Latihan: untuk F = ⟨3x²,2y⟩, integralkan komponen pertama dan tulis bentuk sementara φ(x,y), termasuk fungsi sisanya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya membentuk hasil awal dari komponen pertama. Penentuan h(y), verifikasi, dan pilihan urutan lain dibahas kemudian; metode integral garis tidak digunakan.</p>
<h4>Keterkaitan</h4><p>Langkah ini memakai turunan parsial dan antiturunan dari Buku 04, serta menjadi dasar Subbab B. Uji konservatif dibahas di Buku 24, sedangkan penerapan potensial pada integral garis mengarah ke Buku 26 dan Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menulis φ = ∫P dx tanpa h(y) adalah keliru: hasil itu hanya kandidat dan mungkin tidak memenuhi ∂φ/∂y = Q. Kesalahan lain ialah menganggap y sebagai fungsi x saat mengintegralkan terhadap x, padahal peubah lain dipertahankan konstan dalam turunan parsial.</p>
</details>
<details>
<summary><h3>B. Menentukan fungsi sisa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan h(y) dengan komponen kedua, mengenali syarat konsistensi, dan menyatakan potensial hingga konstanta aditif.</p>
<h4>Poin bahasan</h4><ul><li>Turunkan hasil sementara terhadap y dan samakan dengan Q.</li><li>Integralkan persamaan h′(y) = fungsi y.</li><li>Periksa bahwa hasil h′ benar-benar bebas dari x.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, medan F = ⟨P,Q⟩ dengan P,Q ∈ C¹ memiliki potensial φ ∈ C² jika F = ∇φ. Dari φ = ∫P dx + h(y), komponen kedua mensyaratkan ∂φ/∂y = Q, sehingga h′(y) = Q − ∂/∂y(∫P dx). Ruas kanan harus hanya bergantung pada y. Konsistensi ini terkait dengan ∂P/∂y = ∂Q/∂x; pada domain terhubung sederhana, kesamaan turunan silang menjamin potensial.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ∂φ/∂y = Q dan h′(y) = Q − ∂/∂y(∫P dx). Langkah: (1) Turunkan φ sementara terhadap y, termasuk h′(y). (2) Samakan hasilnya dengan Q dan susun persamaan h′(y). (3) Pastikan ruas kanan bebas x, lalu integralkan terhadap y dan masukkan tetapan integrasi ke konstanta potensial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2xy,x²⟩ memberi φ = x²y + h(y). Turunan terhadap y ialah x² + h′(y). Menyamakan dengan Q = x² menghasilkan h′(y) = 0 dan h(y) = C. Jadi φ = x²y + C; ambil C = 0, gradiennya ⟨2xy,x²⟩. Latihan: untuk F = ⟨2x,2y⟩, mulai dari komponen pertama, tentukan h(y) dan tulis potensial.</p>
<h4>Batas Cakupan</h4><p>Metode ini menguji satu fungsi sisa pada medan dua dimensi. Jika persamaan h′ masih bergantung pada x, jangan menghapus x atau memasukkannya ke h′(y); hal itu menunjukkan tidak ada potensial yang memenuhi kedua komponen pada wilayah yang diuji.</p>
<h4>Keterkaitan</h4><p>Subbab ini melanjutkan Subbab A dan memakai turunan parsial dari Buku 23. Kesamaan turunan silang terkait dengan Buku 24; potensial yang ditemukan digunakan dalam Buku 26 dan Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Setelah menetapkan h = h(y), jangan mengubahnya menjadi fungsi x atau mengintegralkan h′ terhadap x. Mengabaikan x yang tersisa dalam persamaan h′ juga menyamarkan kegagalan uji konservatif.</p>
</details>
<details>
<summary><h3>C. Verifikasi potensial hasil pencarian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji calon potensial dengan menghitung semua komponennya, bukan hanya komponen yang dipakai saat integrasi.</p>
<h4>Poin bahasan</h4><ul><li>Gradien sebagai pemeriksaan langsung terhadap medan.</li><li>Pencocokan setiap komponen secara terpisah.</li><li>Perbedaan calon potensial dan potensial terverifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung serta φ ∈ C²(D), F = ⟨P,Q⟩ merupakan gradien φ tepat jika F = ∇φ = ⟨∂φ/∂x,∂φ/∂y⟩, yakni ∂φ/∂x = P dan ∂φ/∂y = Q. Jika P,Q ∈ C¹, syarat perlu ialah ∂P/∂y = ∂Q/∂x. Pada domain terhubung sederhana, syarat itu menjamin potensial, tetapi hasil pencarian tetap perlu diuji dengan menghitung gradiennya.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus verifikasi: ∇φ = ⟨φₓ,φᵧ⟩ = F. Langkah: (1) Hitung φₓ dan cocokkan dengan P. (2) Hitung φᵧ secara terpisah, termasuk turunan fungsi sisa, lalu cocokkan dengan Q. (3) Jika keduanya cocok di seluruh D, simpulkan F = ∇φ; jika salah satu tidak cocok, tolak calon itu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: ambil φ = x²y untuk F = ⟨2xy,x²⟩. Turunannya φₓ = 2xy dan φᵧ = x², sehingga ∇φ = ⟨2xy,x²⟩ = F. Potensial terverifikasi untuk setiap (x,y) pada D = ℝ². Latihan: verifikasi φ = x² + y² sebagai potensial F = ⟨2x,2y⟩ dengan menuliskan kedua turunan parsialnya.</p>
<h4>Batas Cakupan</h4><p>Verifikasi dilakukan melalui identitas fungsi dan turunan, bukan dengan membandingkan nilai di beberapa titik. Pemeriksaan titik tertentu tidak membuktikan kesamaan medan di seluruh domain.</p>
<h4>Keterkaitan</h4><p>Subbab ini menutup proses pada Subbab A dan B. Medan konservatif dibahas dalam Buku 24, sementara teorema dasar integral garis diulas di Buku 26 dan Buku 27. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Memeriksa hanya φₓ dapat membuat kesalahan fungsi sisa luput. Kesalahan lain ialah menukar komponen saat mencocokkan turunan, atau menyatakan potensial terverifikasi hanya karena turunan silang medan sama.</p>
</details>
<details>
<summary><h3>D. Urutan integrasi yang berbeda</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memulai dari komponen kedua, memilih urutan yang lebih sederhana, dan menjelaskan mengapa dua hasil paling banyak berbeda sebesar konstanta.</p>
<h4>Poin bahasan</h4><ul><li>Integrasi Q terhadap y dan fungsi sisa k(x).</li><li>Penentuan k(x) dengan komponen pertama.</li><li>Keunikan potensial hingga konstanta pada domain terhubung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, F = ⟨P,Q⟩ dengan P,Q ∈ C¹, dan φ ∈ C² memenuhi F = ∇φ. Karena Q = ∂φ/∂y, integrasi terhadap y memberi φ = ∫Q dy + k(x). Komponen pertama menentukan k′(x). Jika φ₁ dan φ₂ adalah dua potensial pada domain terhubung yang sama, ∇(φ₁ − φ₂) = 0, sehingga φ₁ − φ₂ = C. Syarat silang yang relevan ialah ∂P/∂y = ∂Q/∂x.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan φ(x,y) = ∫Q(x,y) dy + k(x) dan k′(x) = P − ∂/∂x(∫Q dy). Langkah: (1) Bandingkan kemudahan mengintegralkan P terhadap x dan Q terhadap y. (2) Integralkan komponen yang lebih sederhana, lalu tambahkan fungsi sisa dari peubah yang tidak diintegralkan. (3) Gunakan komponen lain untuk menentukan fungsi sisa, lalu verifikasi kedua turunan parsial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨y²,2xy⟩. Dari Q, φ = ∫2xy dy = xy² + k(x). Turunan terhadap x memberi y² + k′(x) = P = y², sehingga k′(x) = 0. Maka φ = xy² + C; pemeriksaan memberi φₓ = y² dan φᵧ = 2xy. Dari P juga diperoleh ∫y² dx = xy² + h(y), lalu φᵧ = 2xy + h′(y), sehingga h′(y) = 0. Latihan: cari potensial F = ⟨2xy²,2x²y⟩ dengan memulai dari Q, lalu verifikasi.</p>
<h4>Batas Cakupan</h4><p>Perbandingan urutan dibatasi pada medan dua dimensi. Untuk medan dengan tiga komponen, fungsi sisa bergantung pada dua peubah dan berada di luar cakupan subbab ini.</p>
<h4>Keterkaitan</h4><p>Subbab ini membandingkan prosedur Subbab A dan B. Kesamaan potensial hingga konstanta terkait dengan Buku 24; penggunaan potensial pada integral garis diteruskan dalam Buku 26 dan Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Setelah integrasi terhadap y, fungsi sisa harus k(x), bukan k(y). Hasil dari dua urutan yang tampak berbeda tidak otomatis bertentangan; bandingkan gradien dan periksa apakah selisihnya konstanta.</p>
</details>
<details>
<summary><h3>E. Kasus batas: medan yang gagal pada langkah fungsi sisa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi ketergantungan peubah yang tidak semestinya pada fungsi sisa, menghubungkannya dengan turunan silang, dan menolak klaim potensial yang tidak konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan h′(y) yang masih mengandung x.</li><li>Ketidaksamaan ∂P/∂y dan ∂Q/∂x sebagai tanda kegagalan.</li><li>Perbedaan antara gagal menemukan bentuk potensial dan gagal dalam uji konsistensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk F = ⟨P,Q⟩ dengan P,Q ∈ C¹ pada D ⊆ ℝ² terbuka, potensial φ ∈ C² harus memenuhi F = ∇φ dan, akibat kesamaan turunan campuran, ∂P/∂y = ∂Q/∂x. Jika integrasi P terhadap x memberi φ = ∫P dx + h(y), persamaan h′(y) = Q − ∂/∂y(∫P dx) hanya berlaku jika ruas kanannya bebas x. Ketergantungan x yang tidak dapat dihilangkan membuktikan ketidakcocokan; pada domain terhubung sederhana, kegagalan syarat silang juga meniadakan potensial.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji silang: ∂P/∂y = ∂Q/∂x. Langkah pemeriksaan: (1) Integralkan P terhadap x dan tulis h(y) pada hasil sementara. (2) Hitung h′(y) = Q − ∂/∂y(∫P dx), lalu periksa apakah ruas kanan memuat x. (3) Bandingkan turunan silang; jika berbeda di suatu titik dalam D, simpulkan tidak ada potensial pada D.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨x² − xy,y² − xy⟩ pada ℝ². Integrasi P terhadap x memberi φ = x³/3 − x²y/2 + h(y). Maka φᵧ = −x²/2 + h′(y), yang harus sama dengan Q = y² − xy. Jadi h′(y) = y² − xy + x²/2, yang masih memuat x. Konfirmasi: Pᵧ = −x, sedangkan Qₓ = −y; keduanya tidak sama di seluruh ℝ², sehingga medan tidak konservatif. Latihan: untuk F = ⟨xy,xy⟩ pada ℝ², hitung Pᵧ dan Qₓ, lalu putuskan apakah metode fungsi sisa dapat menghasilkan potensial.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan bahwa potensial tidak ada berlaku untuk seluruh domain yang dinyatakan, bukan berdasarkan satu titik yang kebetulan memenuhi atau tidak memenuhi persamaan. Topologi domain berlubang dan medan lokal pada domain tak terhubung sederhana dibahas di tempat lain.</p>
<h4>Keterkaitan</h4><p>Kasus ini melengkapi prosedur Subbab A sampai D dan menghubungkan pencarian potensial dengan uji konservatif di Buku 24. Konsekuensi konservativitas bagi integral garis dibahas di Buku 26 dan Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Jangan menerima h′(y) yang masih memuat x sebagai fungsi satu peubah. Jangan menyatakan medan konservatif hanya karena calon potensial mencocokkan satu komponen. Pada contoh, perbedaan turunan silang menunjukkan tidak ada fungsi yang gradiennya sama dengan kedua komponen medan di seluruh domain.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Potensial hingga Konstanta dan Energi Potensial</h2></summary>
<p><strong>Batas bab:</strong> Bab ini membahas kebebasan konstanta pada potensial, pemilihan titik acuan, serta hubungan potensial dengan kerja dan energi. Acuan energi dipilih sesuai sistem dan soal, bukan ditetapkan secara universal.</p>
<p><strong>Catatan:</strong> φ menyatakan potensial matematis dengan F = ∇φ, sedangkan U menyatakan energi potensial fisika. Tanda hubungan U dan φ bergantung pada konvensi yang dinyatakan.</p>
<details>
<summary><h3>A. Penambahan konstanta pada potensial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa φ dan φ + C menghasilkan medan sama serta menjelaskan ketetapan selisih potensial antara dua titik.</p>
<h4>Poin bahasan</h4><ul><li>Turunan konstanta dan gradien</li><li>Potensial berbeda dengan medan identik</li><li>Selisih potensial dan kerja sepanjang lintasan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F ∈ C¹(D), serta F = ∇φ untuk φ ∈ C²(D). Jika D terhubung sederhana, syarat ∂P/∂y = ∂Q/∂x di ℝ² atau ∇ × F = 0 di ℝ³ cukup untuk kekonservatifan. Untuk setiap konstanta C, ∇(φ + C) = ∇φ. Pada domain terhubung, dua potensial bagi medan sama hanya berbeda sebesar konstanta.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus utama: ∇(φ + C) = ∇φ dan φ(B) − φ(A) = ∫<sub>A</sub><sup>B</sup> F · dr. Langkah: (1) hitung turunan parsial φ + C terhadap tiap koordinat; (2) bandingkan komponennya dengan F; (3) kurangkan potensial di A dari potensial di B untuk memastikan C saling menghapus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: φ = x²y pada ℝ² memberi F = (2xy, x²). Untuk ψ = x²y + 5, ∇ψ = (2xy, x²) juga. Dari A = (0,0) ke B = (1,2), selisih φ adalah 2, demikian pula selisih ψ, yaitu 7 − 5 = 2. Kerja sepanjang lintasan mana pun antara kedua titik bernilai 2. Latihan: hitung gradien xy + 10 dan tentukan kerja potensial dari (1,1) ke (3,2).</p>
<h4>Batas Cakupan</h4><p>Konstanta di sini bersifat aditif. Pembahasan tidak mencakup penentuan potensial dari syarat batas atau domain tak terhubung, yang dapat memiliki konstanta berbeda pada tiap komponen.</p>
<h4>Keterkaitan</h4><p>Hasil ini memakai kekonservatifan pada Bab 6 dan menjadi alat untuk subbab B. Untuk kriteria medan konservatif, lihat Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengira nilai potensial harus sama agar medannya sama, atau kerja berubah saat potensial bergeser. Medan ditentukan gradien, sedangkan kerja ditentukan selisih potensial.</p>
</details>
<details>
<summary><h3>B. Memilih titik acuan energi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memilih titik acuan di dalam domain, menghitung potensial di sana, lalu menyesuaikan konstanta tanpa mengubah medan.</p>
<h4>Poin bahasan</h4><ul><li>Potensial nol sebagai pilihan acuan</li><li>Konstanta dari kondisi φ(r₀) = 0</li><li>Potensial pegas dan acuan bukan nol</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F ∈ C¹(D), serta F = ∇φ, φ ∈ C²(D). Pada domain terhubung sederhana, syarat ∂P/∂y = ∂Q/∂x di ℝ² atau ∇ × F = 0 di ℝ³ menjamin adanya potensial. Untuk titik acuan r₀ ∈ D, potensial ternormalisasi ialah φ₀(r) = φ(r) − φ(r₀), sehingga φ₀(r₀) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan φ₀(r) = φ(r) + C, dengan C = −φ(r₀). Langkah: (1) pastikan r₀ ∈ D dan φ(r₀) berhingga; (2) substitusikan koordinat r₀ ke φ; (3) tambahkan konstanta negatif nilai tersebut dan verifikasi φ₀(r₀) = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk pegas, φ(x) = kx²/2 dengan k = 8 J/m². Jika acuan di x = 1 m, φ(1) = 4 J dan φ₀(x) = 4x² − 4 J. Nilainya nol di x = 1, sedangkan gaya F = −dφ₀/dx = −8x N tidak berubah. Latihan: untuk φ(x) = 3x² + 2x, tentukan konstanta agar potensial nol di x = 2.</p>
<h4>Batas Cakupan</h4><p>Acuan harus berada dalam domain potensial. Bab ini tidak membahas penetapan acuan melalui kondisi batas sistem atau konvensi baku bidang fisika tertentu.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan kebebasan konstanta dari subbab A dan kerja pegas dalam Buku 24 Bab 6. Lihat Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Memilih titik di luar domain, menghilangkan konstanta tanpa mengevaluasi potensial di acuan, atau mengubah tanda gaya saat hanya konstanta potensial yang berubah.</p>
</details>
<details>
<summary><h3>C. Energi potensial sebagai fungsi negatif kerja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan kerja medan dari perubahan energi potensial dan membedakan energi U dari potensial matematis φ.</p>
<h4>Poin bahasan</h4><ul><li>Kerja medan konservatif</li><li>Penurunan energi potensial</li><li>Medan gravitasi seragam</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F ∈ C¹(D), serta F = ∇φ dengan φ ∈ C²(D). Pada domain terhubung sederhana, syarat ∂P/∂y = ∂Q/∂x di ℝ² atau ∇ × F = 0 di ℝ³ merupakan kriteria konservatif. Untuk gaya fisika F = −∇U, kerja medan dari A ke B ialah W = −[U(B) − U(A)]. Jika F = ∇φ, maka U = −φ hingga konstanta.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan W = ∫<sub>A</sub><sup>B</sup> F · dr = φ(B) − φ(A) = −ΔU. Langkah: (1) tetapkan gaya dan konvensi F = −∇U; (2) hitung ΔU = U(B) − U(A); (3) ambil negatif ΔU untuk memperoleh kerja oleh medan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dekat permukaan bumi, U(y) = mgy. Untuk mg = 20 N dan kenaikan dari y = 1 m ke y = 5 m, ΔU = 20(5 − 1) = 80 J, sehingga kerja gravitasi W = −80 J. Tanda negatif menunjukkan medan berlawanan arah dengan perpindahan. Latihan: hitung kerja gravitasi ketika benda dengan mg = 15 N turun 3 m.</p>
<h4>Batas Cakupan</h4><p>Konvensi energi potensial dapat berbeda dari tanda potensial matematis. Rincian energi potensial listrik tidak dibahas dan dirujuk pada Bab 9.</p>
<h4>Keterkaitan</h4><p>Subbab ini mengembangkan integral garis pada Buku 24 Bab 6 dan menyiapkan penerapan medan pada Buku 26. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menukar kerja medan dengan perubahan energi potensial. Jika energi bertambah, kerja oleh medan negatif, bukan positif.</p>
</details>
<details>
<summary><h3>D. Potensial dengan acuan di tak hingga</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menguji apakah potensial berlimit nol saat jarak menuju tak hingga dan menggunakan kondisi itu untuk memperoleh konstanta.</p>
<h4>Poin bahasan</h4><ul><li>Limit potensial pada jarak besar</li><li>Acuan nol di tak hingga</li><li>Potensial gravitasi Newton dan tanda negatif</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, anggap F ∈ C¹(D) serta F = ∇φ, φ ∈ C²(D). Jika D terhubung sederhana, syarat ∂P/∂y = ∂Q/∂x di ℝ² atau ∇ × F = 0 di ℝ³ mendukung keberadaan potensial. Acuan di tak hingga berarti memilih konstanta agar lim<sub>r→∞</sub> φ(r) = 0, jika limit ada dan berhingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk medan radial F = −GMm r̂/r², potensial energi yang memenuhi F = −∇U ialah U(r) = −GMm/r, dengan lim<sub>r→∞</sub> U(r) = 0. Langkah: (1) integralkan gaya radial untuk memperoleh U hingga konstanta; (2) hitung limit saat r → ∞; (3) tentukan konstanta agar limit nol dan periksa tanda pada r berhingga.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: ambil GMm = 12 J·m. Untuk r = 3 m, U(r) = −12/3 = −4 J; saat r → ∞, U → 0. Nilai negatif menunjukkan energi lebih rendah daripada acuan tak hingga. Latihan: untuk U(r) = −30/r joule dengan r dalam meter, tentukan U pada r = 5 m dan limitnya di tak hingga.</p>
<h4>Batas Cakupan</h4><p>Pilihan ini sah hanya jika limit potensial berhingga. Medan seragam, misalnya, menghasilkan potensial yang tidak memiliki limit nol di tak hingga.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan penetapan acuan pada subbab B dan mengantar model potensial di Buku 26 serta Buku 27. Lihat Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua potensial dapat dinormalisasi di tak hingga, atau mengira potensial harus positif karena energi diukur dalam joule.</p>
</details>
<details>
<summary><h3>E. Kasus batas: acuan yang membuat potensial tak terdefinisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan acuan sah dari singularitas dan memilih titik lain yang menghasilkan konstanta berhingga.</p>
<h4>Poin bahasan</h4><ul><li>Domain potensial dan titik singular</li><li>Konstanta berhingga untuk normalisasi</li><li>Potensial −1/r dan ln r</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, dengan F ∈ C¹(D) serta F = ∇φ pada D. Jika D terhubung sederhana, syarat ∂P/∂y = ∂Q/∂x di ℝ² atau ∇ × F = 0 di ℝ³ merupakan kriteria kekonservatifan yang relevan. Potensial dan acuan harus terdefinisi serta berhingga di r₀ ∈ D; titik singular yang dikeluarkan dari D tidak dapat menjadi acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Normalisasi yang sah ialah φ₀(r) = φ(r) − φ(r₀), dengan |φ(r₀)| &lt; ∞. Langkah: (1) tentukan domain dan singkirkan singularitas; (2) uji apakah r₀ berada di domain dan memberi nilai berhingga; (3) jika tidak, pilih titik sah r₁ lalu gunakan C = −φ(r₁).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: φ(r) = −1/r pada r &gt; 0 tidak terdefinisi di r = 0, sehingga acuan r = 0 tidak sah. Pilih r = 1 m, maka φ₀(r) = −1/r + 1 dan φ₀(1) = 0. Untuk φ(r) = ln r, acuan r = 1 juga sah dan menghasilkan φ₀(r) = ln r. Latihan: tentukan domain dan pilih acuan berhingga untuk φ(x) = ln x.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kelayakan acuan, bukan klasifikasi lengkap singularitas atau perilaku integral di sekitarnya. Perubahan acuan yang sah hanya menambahkan konstanta pada tiap komponen domain terhubung.</p>
<h4>Keterkaitan</h4><p>Kasus ini menggabungkan subbab A dan B dengan perhatian pada domain, yang juga digunakan dalam Buku 26 dan Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Mengganti nilai tak berhingga di singularitas dengan konstanta hingga. Penambahan konstanta berhingga tidak membuat potensial yang tak terdefinisi menjadi terdefinisi di titik itu.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Perbedaan Potensial dan Kerja antara Dua Titik</h2></summary>
<p><strong>Batas bab:</strong> Bab ini memakai teorema dasar integral garis melalui aturan rantai, tanpa bukti formal. Pembahasan berlaku untuk medan konservatif pada domain yang memenuhi syarat.</p>
<p><strong>Catatan:</strong> Dengan konvensi W = ∫<sub>C</sub> F · dr dan F = ∇φ, kerja dari A ke B ialah φ(B) − φ(A). Dalam fisika, perubahan energi potensial dapat bertanda berlawanan dengan kerja medan.</p>
<details>
<summary><h3>A. Rumus kerja melalui selisih potensial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kerja dari A ke B tanpa mengintegralkan medan sepanjang lintasan, serta membedakan potensial di titik awal dan akhir.</p>
<h4>Poin bahasan</h4><ul><li>Teorema dasar integral garis dan aturan rantai.</li><li>Konvensi W = φ(B) − φ(A).</li><li>Verifikasi gradien potensial terhadap medan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F medan C¹, dan F = ∇φ pada D. Untuk lintasan C yang mulus sepotong-sepotong dari A ke B di D, berlaku ∫<sub>C</sub> F · dr = φ(B) − φ(A). Di ℝ², jika F = ⟨P,Q⟩, syarat perlu ialah ∂P/∂y = ∂Q/∂x; di ℝ³, ∇ × F = 0. Syarat turunan saja tidak menjamin potensial global pada domain berlubang.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus kerja: W<sub>A→B</sub> = ∫<sub>C</sub> F · dr = φ(B) − φ(A).</p>
<ol>
<li>Cocokkan semua komponen ∇φ dengan F.</li><li>Substitusikan koordinat B dan A ke φ secara terpisah.</li><li>Kurangkan nilai awal dari nilai akhir, lalu sertakan satuan bila tersedia.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2x, 2y⟩ memiliki φ(x,y) = x² + y². Dari A = (0,0) ke B = (1,2), W = φ(1,2) − φ(0,0) = (1 + 4) − 0 = 5. Latihan: untuk medan yang sama, tentukan kerja dari (1,1) ke (2,3) menggunakan potensial.</p>
<h4>Batas Cakupan</h4><p>Gunakan rumus setelah potensial terverifikasi pada domain yang memuat lintasan. Medan tanpa potensial tidak dapat dihitung dengan cara ini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan potensial dari Buku 24 Bab 2 dan menjadi dasar Subbab B. Rujukan: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung φ(A) − φ(B), menerima fungsi yang gradiennya bukan F, atau mengabaikan konstanta pada salah satu evaluasi. Konstanta yang sama pada φ saling meniadakan.</p>
</details>
<details>
<summary><h3>B. Ketidakbergantungan pada lintasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan kesamaan kerja pada dua lintasan berujung sama untuk medan konservatif dan memilih cara hitung ringkas.</p>
<h4>Poin bahasan</h4><ul><li>Integral sama untuk semua lintasan dengan ujung sama.</li><li>Penggantian lintasan setelah konservativitas dipastikan.</li><li>Potensial sebagai cara hitung langsung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, medan F kelas C¹ disebut konservatif jika ada φ sehingga F = ∇φ di seluruh D. Maka integral sepanjang lintasan C₁ dan C₂ dari A ke B sama dengan φ(B) − φ(A). Di ℝ², ∂P/∂y = ∂Q/∂x merupakan syarat perlu; di ℝ³, ∇ × F = 0 juga syarat perlu. Pada domain terhubung sederhana, dengan regularitas yang sesuai, rotasi nol memberi konservativitas. Pada domain berlubang, kondisi lokal itu saja belum cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika C₁ dan C₂ berujung A dan B, maka ∫<sub>C₁</sub> F · dr = ∫<sub>C₂</sub> F · dr = φ(B) − φ(A).</p>
<ol>
<li>Tentukan domain dan pastikan kedua lintasan berada di dalamnya.</li><li>Periksa potensial global atau gunakan kriteria konservatif yang sah pada domain tersebut.</li><li>Pilih lintasan atau evaluasi potensial yang meringkas perhitungan tanpa mengubah ujung.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2x, 2y⟩ pada ℝ² memiliki φ = x² + y². Dari A = (0,0) ke B = (1,2), lintasan lurus maupun dua ruas melalui (1,0) memberi W = 5. Pada lintasan dua ruas, kontribusinya ∫₀¹2x dx = 1 dan ∫₀²2y dy = 4, sehingga jumlahnya 5. Latihan: hitung kerja dari (0,1) ke (2,2) dengan memilih lintasan termudah.</p>
<h4>Batas Cakupan</h4><p>Jangan simpulkan ketidakbergantungan lintasan hanya dari turunan silang atau rotasi nol tanpa memeriksa bentuk domain.</p>
<h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab A dan menghubungkan kerja garis Buku 24 dengan pemeriksaan domain pada Bab 11. Rujukan: Strang &amp; Herman, <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengganti lintasan sebelum memastikan medan konservatif atau mengabaikan lubang domain yang menghalangi potensial global.</p>
</details>
<details>
<summary><h3>C. Kerja pada lintasan tertutup sebagai pemeriksaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa kerja medan konservatif pada kurva tertutup nol dan memakai integral tertutup untuk mendeteksi ketidakcocokan.</p>
<h4>Poin bahasan</h4><ul><li>Lintasan tertutup berawal dan berakhir di titik yang sama.</li><li>Integral tertutup nol jika medan memiliki potensial global.</li><li>Nilai tidak nol menolak konservativitas pada domain yang memuat kurva.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F kelas C¹ dengan F = ∇φ pada D memenuhi ∮<sub>C</sub> F · dr = 0 bagi setiap kurva tertutup C di D. Jika F = ⟨P,Q⟩ di ℝ², syarat perlu ialah ∂P/∂y = ∂Q/∂x; di ℝ³, ∇ × F = 0. Pada domain terhubung sederhana, kondisi turunan nol menjadi kriteria konservativitas dengan regularitas yang sesuai. Pada domain berlubang, integral tertutup juga perlu diperiksa.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk C yang berawal dan berakhir di A, ∮<sub>C</sub> F · dr = φ(A) − φ(A) = 0.</p>
<ol>
<li>Pastikan kurva tertutup dan seluruhnya berada dalam domain medan.</li><li>Jika potensial diketahui, evaluasi pada kedua ujung yang sama.</li><li>Jika menguji konservativitas, hitung integral tertutup dan tafsirkan sesuai domain.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2x, 2y⟩ dan φ = x² + y². Untuk segitiga bertitik (0,0), (1,0), (1,2), lalu kembali ke (0,0), kerja total ialah φ(0,0) − φ(0,0) = 0. Latihan: verifikasi integral kerja medan F = ⟨3x², 3y²⟩ pada persegi bersudut (0,0), (1,0), (1,1), (0,1), dengan arah berurutan.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan mensyaratkan potensial pada domain yang mencakup kurva. Kurva yang melingkari singularitas atau lubang perlu diperiksa tersendiri.</p>
<h4>Keterkaitan</h4><p>Subbab ini merupakan konsekuensi Subbab A dan mengantar pembahasan domain berlubang pada Buku 26 Bab 11. Rujukan: Marsden &amp; Tromba, <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap integral pada satu kurva tertutup yang nol membuktikan konservativitas untuk semua kurva, atau mengabaikan orientasi saat menjumlahkan kontribusi ruas.</p>
</details>
<details>
<summary><h3>D. Beda potensial dan beda energi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung beda potensial dan perubahan energi untuk muatan tertentu tanpa menyamakan keduanya.</p>
<h4>Poin bahasan</h4><ul><li>Potensial sebagai fungsi skalar yang gradiennya menghasilkan medan menurut konvensi bab.</li><li>Energi potensial muatan dalam potensial listrik.</li><li>Satuan joule, coulomb, dan volt.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Secara matematis, pada D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F kelas C¹ konservatif jika ada φ dengan F = ∇φ. Kerja medan dari A ke B ialah φ(B) − φ(A). Di ℝ² syarat perlu adalah ∂P/∂y = ∂Q/∂x, sedangkan di ℝ³ ∇ × F = 0; pada domain terhubung sederhana, kondisi ini memberi kriteria konservativitas dengan regularitas yang sesuai. Untuk medan listrik E dan muatan uji q, energi potensial U = qV, sehingga ΔU = qΔV dan kerja medan listrik W = −ΔU.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔV = V(B) − V(A), ΔU = qΔV, dan W<sub>medan</sub> = −qΔV.</p>
<ol>
<li>Tentukan apakah yang dicari beda potensial, perubahan energi, atau kerja medan.</li><li>Gunakan tanda muatan q dan beda potensial sesuai urutan titik.</li><li>Periksa satuan: volt = joule per coulomb dan qΔV bersatuan joule.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: muatan q = 2 C berpindah dari V(A) = 1 V ke V(B) = 6 V. Maka ΔV = 5 V, ΔU = (2 C)(5 V) = 10 J, dan kerja medan listrik W = −10 J. Latihan: hitung ΔU dan kerja medan untuk q = 3 C jika ΔV = −4 V.</p>
<h4>Batas Cakupan</h4><p>Hubungan U = qV berlaku di sini untuk muatan dalam potensial listrik yang ditentukan. Bab ini tidak membahas energi sistem banyak muatan atau potensial bergantung waktu.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan rumus Subbab A dan menghubungkan kalkulus vektor dengan energi listrik pada Buku 24 Bab 18. Rujukan: Griffiths, <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menyamakan volt dengan joule, menghilangkan tanda muatan negatif, atau menyamakan kerja medan dengan perubahan energi potensial.</p>
</details>
<details>
<summary><h3>E. Kasus batas: kerja yang tampak bergantung lintasan karena salah potensial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membetulkan potensial yang tidak lengkap dan membedakan kesalahan aljabar dari kegagalan konservativitas akibat domain.</p>
<h4>Poin bahasan</h4><ul><li>Fungsi bebas dari variabel yang tidak diintegralkan.</li><li>Verifikasi semua komponen gradien.</li><li>Pemeriksaan turunan silang dan domain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F kelas C¹ konservatif jika terdapat φ sehingga F = ∇φ. Untuk F = ⟨P,Q⟩ di ℝ², syarat perlu ialah ∂P/∂y = ∂Q/∂x; di ℝ³, ∇ × F = 0. Pada domain terhubung sederhana, kondisi turunan nol memberi kriteria konservativitas dengan regularitas yang sesuai, tetapi belum cukup pada domain berlubang. Calon φ harus memenuhi setiap persamaan turunan parsial, bukan hanya persamaan yang dipakai untuk menemukannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika φ<sub>x</sub> = P dan φ<sub>y</sub> = Q, maka ∫<sub>C</sub> F · dr = φ(B) − φ(A).</p>
<ol>
<li>Integralkan P terhadap x dan tulis φ(x,y) = ∫P dx + g(y).</li><li>Turunkan hasil terhadap y, samakan dengan Q, lalu tentukan g(y).</li><li>Verifikasi φ<sub>x</sub> = P dan φ<sub>y</sub> = Q sebelum menghitung beda potensial.</li>
</ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2xy, x² + 2y⟩. Integrasi komponen pertama memberi φ = x²y + g(y). Dari φ<sub>y</sub> = x² + g′(y) = x² + 2y, diperoleh g(y) = y² + C. Jadi φ = x²y + y² + C; gradiennya tepat F. Dari A = (0,0) ke B = (1,2), kerja = φ(1,2) − φ(0,0) = (2 + 4) − 0 = 6. Latihan: temukan potensial medan ⟨2x, 2y⟩ dengan menentukan fungsi bebas, lalu hitung kerja dari (1,0) ke (2,1).</p>
<h4>Batas Cakupan</h4><p>Contoh menelusuri kesalahan penentuan potensial, bukan analisis galat numerik. Periksa ketidakcocokan medan atau domain sebelum menyimpulkan lintasan menyebabkan hasil berbeda.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum prosedur potensial pada Subbab A sampai D dan menyiapkan uji konservativitas pada Bab 9. Rujukan: Strang &amp; Herman, <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan g(y) saat mengintegralkan terhadap x, tidak memverifikasi komponen kedua, atau memakai potensial yang hanya berlaku pada sebagian domain.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Aplikasi: Gravitasi, Pegas, dan Potensial Listrik</h2></summary>
<p><strong>Batas bab:</strong> Bentuk medan menjadi titik tolak, tanpa menurunkan hukum fisika dari prinsip pertama. Gravitasi dekat permukaan memakai g tetap; pegas dianggap linear; potensial listrik dibatasi pada sumber titik.</p>
<p><strong>Catatan:</strong> Potensial ditentukan hingga konstanta aditif. Pilih acuan nol agar selisih potensial dan kerja konsisten.</p>
<details>
<summary><h3>A. Potensial gravitasi dekat permukaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memperoleh fungsi potensial dari medan ⟨0, −mg⟩, menetapkan acuan nol, dan membedakan perubahan energi potensial dari kerja medan.</p>
<h4>Poin bahasan</h4><ul><li>Medan gravitasi seragam dekat permukaan, F = ⟨0, −mg⟩.</li><li>Energi potensial U = mgy dengan acuan U(0) = 0.</li><li>Kerja angkat oleh gaya luar dan kerja gravitasi bertanda berlawanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D = ℝ², domain terbuka, terhubung, dan terhubung sederhana, dengan koordinat (x,y). Untuk medan C¹, F = ⟨P,Q⟩ konservatif jika F = ∇U; pada domain tersebut syaratnya ∂P/∂y = ∂Q/∂x. Dalam tiga dimensi padanannya ∇ × F = 0. Di sini P = 0, Q = −mg, sehingga U = mgy memenuhi ∇U = ⟨0,mg⟩, bukan F. F adalah gaya dan U energi potensial, dengan F = −∇U. Maka potensial skalar gaya dalam konvensi kerja ∫F·dr ialah φ = −mgy + C.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔU = mg(y₂ − y₁), W<sub>gravitasi</sub> = −ΔU, dan W<sub>luar</sub> = ΔU untuk pengangkatan kuasistatik. 1. Tetapkan sumbu y positif ke atas dan pilih y₁ sebagai acuan. 2. Hitung ΔU dari perubahan ketinggian, bukan jarak lintasan. 3. Beri tanda kerja sesuai pelakunya.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Massa 2 kg diangkat dari y = 0 ke y = 3 m dengan g = 10 m/s². ΔU = (2)(10)(3) = 60 J. Kerja gravitasi −60 J, sedangkan kerja luar kuasistatik 60 J. <strong>Latihan.</strong> Hitung ΔU dan kerja gravitasi saat massa 1,5 kg turun dari 8 m ke 3 m, dengan g = 9,8 m/s².</p>
<h4>Batas Cakupan</h4><p>g dianggap konstan dan permukaan bumi datar. Perubahan gravitasi terhadap ketinggian serta gerak dengan perubahan energi kinetik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Subbab A Bab 8 tentang medan konservatif dan Buku 24 Bab 6 tentang kerja. Gaya, gradien, dan kerja juga dibahas dalam Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menyamakan gaya gravitasi dengan gradien energi potensial tanpa tanda minus; memakai jarak lintasan, bukan perubahan ketinggian; atau memberi kerja gravitasi tanda positif saat benda diangkat.</p>
</details>
<details>
<summary><h3>B. Potensial pegas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghubungkan hukum Hooke dengan potensial kuadrat, menetapkan titik setimbang sebagai acuan, dan menghitung energi tersimpan serta kerja pegas.</p>
<h4>Poin bahasan</h4><ul><li>Gaya pegas satu dimensi F(x) = −kx dengan k &gt; 0.</li><li>Energi potensial U(x) = ½kx² dengan U(0) = 0.</li><li>Energi bergantung pada kuadrat simpangan, bukan tandanya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk formulasi satu dimensi, medan berada pada D = ℝ, terbuka, terhubung, dan terhubung sederhana. Untuk mengaitkannya dengan kriteria medan, perluas ke D = ℝ² dengan F = ⟨−kx,0⟩. Jika F medan C¹ pada domain terbuka dan terhubung sederhana, F = ∇φ apabila ∂P/∂y = ∂Q/∂x dalam dua dimensi; dalam tiga dimensi kriterianya ∇ × F = 0. Gaya pegas memenuhi F = −∇U, sehingga potensial kerja φ = −U = −½kx², sedangkan energi tersimpan U = ½kx².</p>
<h4>Rumus &amp; prosedur</h4><p>U(x) = ½kx², ΔU = ½k(x₂² − x₁²), dan W<sub>pegas</sub> = −ΔU. 1. Nyatakan simpangan bertanda x dari titik setimbang dan gunakan k dalam N/m. 2. Masukkan posisi awal dan akhir ke U(x). 3. Kurangkan U akhir dari U awal untuk memperoleh kerja pegas.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Pegas dengan konstanta k = 2 N/m ditarik ke x = 3 m dari titik setimbang. U = ½(2)(3²) = 9 J. Saat dilepas kuasistatik menuju x = 0, perubahan energi pegas −9 J dan kerja pegas 9 J. <strong>Latihan.</strong> Untuk k = 3 N/m, hitung energi pada x = −4 m dan kerja pegas saat bergerak ke x = 2 m.</p>
<h4>Batas Cakupan</h4><p>Model mencakup pegas linear ideal dengan satu koordinat simpangan. Redaman, massa pegas, dan gaya pemulih tak linear tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai gagasan medan konservatif Bab 7 dan integral kerja Buku 24 Bab 6; penerapan potensial fisika terkait Buku 26. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Memberi energi tersimpan tanda negatif karena gaya pegas bertanda negatif; melupakan faktor ½; atau mengira simpangan negatif menghasilkan energi potensial negatif.</p>
</details>
<details>
<summary><h3>C. Potensial listrik satu muatan titik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memakai potensial kₑq/r, menentukan tanda dari muatan sumber, dan membedakan potensial dari energi potensial muatan uji.</p>
<h4>Poin bahasan</h4><ul><li>Potensial listrik V(r) = kₑq/r untuk r &gt; 0.</li><li>Konstanta Coulomb kₑ dan acuan V(∞) = 0.</li><li>Energi potensial muatan uji q₀ adalah U = q₀V.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D = ℝ³ \ {0}, terbuka, terhubung, dan terhubung sederhana sebagai domain medan radial di sekitar muatan titik. Untuk medan C¹, F = ∇φ pada domain terbuka terhubung sederhana jika ∇ × F = 0; syarat padanannya dalam dua dimensi ialah ∂P/∂y = ∂Q/∂x. Medan listrik E = −∇V, sehingga untuk muatan q di asal V = kₑq/r dan E = kₑq r̂/r². V menyatakan potensial listrik, sedangkan φ dapat menyatakan potensial kerja umum dengan konvensi medan = ∇φ.</p>
<h4>Rumus &amp; prosedur</h4><p>V(r) = kₑq/r, U = q₀V, ΔU = q₀ΔV; kₑ ≈ 8,99 × 10⁹ N·m²/C². 1. Catat q dalam coulomb dan r dalam meter, dengan r &gt; 0. 2. Substitusikan nilai dan pertahankan tanda q. 3. Kalikan dengan q₀ hanya jika yang diminta energi potensial.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Untuk q = 2 × 10⁻⁹ C pada r = 2 m, V = (8,99 × 10⁹)(2 × 10⁻⁹)/2 = 8,99 V. Jika q = −2 × 10⁻⁹ C pada jarak sama, V = −8,99 V. <strong>Latihan.</strong> Hitung V pada r = 0,5 m untuk q = −3 × 10⁻⁹ C, lalu tentukan U bagi q₀ = 2 × 10⁻⁶ C.</p>
<h4>Batas Cakupan</h4><p>Muatan dianggap titik dan potensial nol ditetapkan di tak hingga. Superposisi banyak muatan dibahas terpisah; r = 0 dikecualikan karena potensial tidak terdefinisi di sana.</p>
<h4>Keterkaitan</h4><p>Melanjutkan medan konservatif Bab 7 dan mengantar superposisi pada Subbab E; medan listrik berhubungan dengan Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan tanda muatan, memakai jarak bertanda alih-alih r = |r⃗|, atau menyamakan potensial V dengan energi U tanpa mengalikan muatan uji.</p>
</details>
<details>
<summary><h3>D. Medan gravitasi Newton dan potensialnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memakai potensial −GMm/r, menetapkan nol di tak hingga, dan menentukan kerja gravitasi untuk perpindahan radial.</p>
<h4>Poin bahasan</h4><ul><li>Medan gravitasi sumber bermassa M, g = −GM r̂/r².</li><li>Energi potensial benda bermassa m, U = −GMm/r.</li><li>Potensial gravitasi per satuan massa Φ = −GM/r.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Domain D = ℝ³ \ {0} terbuka, terhubung, dan terhubung sederhana. Untuk medan C¹, F = ∇φ berlaku pada domain terbuka terhubung sederhana jika ∇ × F = 0; dalam dua dimensi padanannya ∂P/∂y = ∂Q/∂x. Dengan konvensi gaya gravitasi F = −∇U, medan g = −∇Φ dan Φ = −GM/r. Untuk massa m, U = mΦ. r adalah jarak dari pusat massa, bukan koordinat bertanda.</p>
<h4>Rumus &amp; prosedur</h4><p>Φ(r) = −GM/r, U(r) = −GMm/r, ΔU = GMm(1/r₁ − 1/r₂), dan W<sub>gravitasi</sub> = −ΔU. 1. Tetapkan r₁ sebagai jarak awal dan r₂ sebagai jarak akhir, keduanya positif. 2. Hitung U pada kedua posisi dengan acuan tak hingga. 3. Kurangkan nilai akhir dan ubah tanda untuk memperoleh kerja medan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Untuk M = 6 × 10²⁴ kg, m = 1 kg, perpindahan dari r₁ = 2R ke r₂ = R, R = 6 × 10⁶ m, dan G = 6,67 × 10⁻¹¹, ΔU = GMm(1/(2R) − 1/R) = −3,335 × 10⁷ J. Maka kerja gravitasi = 3,335 × 10⁷ J. <strong>Latihan.</strong> Nyatakan ΔU dan kerja gravitasi bagi massa m yang bergerak dari 3R ke 2R di sekitar massa M.</p>
<h4>Batas Cakupan</h4><p>Model menganggap M sebagai sumber sferis atau titik di luar sumber. Orbit, distribusi massa kompleks, dan perubahan energi kinetik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menerapkan kriteria konservatif Bab 7 dan kerja Buku 24 Bab 6; potensial listrik radial pada Subbab C memiliki struktur serupa. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan tanda negatif pada U, menyatakan kerja gravitasi sama dengan ΔU, atau memakai r = 0 sebagai acuan potensial terhingga.</p>
</details>
<details>
<summary><h3>E. Kasus batas: potensial gabungan beberapa sumber</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menjumlahkan kontribusi sumber secara aljabar, mempertahankan tanda sumber, dan membedakan titik V = 0 dari titik medan listrik nol.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip superposisi potensial skalar.</li><li>Potensial beberapa muatan titik di titik pengamatan.</li><li>Potensial nol tidak otomatis berarti medan nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk muatan qᵢ di posisi aᵢ, V(r) = Σᵢ kₑqᵢ/|r − aᵢ|, dengan titik sumber dikecualikan. Pada domain terbuka, terhubung, dan terhubung sederhana D ⊆ ℝ³ yang tidak memuat sumber, medan C¹ memenuhi E = ∇φ jika ∇ × E = 0; dalam dua dimensi syaratnya ∂P/∂y = ∂Q/∂x. Untuk listrik E = −∇V. Secara umum, medan C¹ dengan F = ∇φ konservatif memenuhi ∂P/∂y = ∂Q/∂x di ℝ² dan ∇ × F = 0 di ℝ³ pada domain tersebut. Potensial dijumlahkan sebagai skalar, bukan vektor.</p>
<h4>Rumus &amp; prosedur</h4><p>V(r) = kₑΣᵢ qᵢ/|r − aᵢ| dan U = q₀V. 1. Tentukan jarak tiap sumber ke titik pengamatan. 2. Hitung kₑqᵢ/rᵢ dengan tanda masing-masing. 3. Jumlahkan nilai bertanda dan, bila diminta, selesaikan V(r) = 0 dengan memperhatikan domain.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Dua muatan +2 μC dan −2 μC berada pada x = −1 m dan x = 1 m. Pada titik tengah x = 0, V = kₑ(2 × 10⁻⁶/1 − 2 × 10⁻⁶/1) = 0 V. Medan di titik itu tidak nol, sebab kedua kontribusi medan mengarah dari muatan positif menuju muatan negatif. <strong>Latihan.</strong> Untuk dua muatan +3 μC di x = 0 dan +1 μC di x = 2 m, hitung potensial pada x = 1 m.</p>
<h4>Batas Cakupan</h4><p>Jumlah sumber berhingga dan semua sumber berupa muatan titik. Distribusi kontinu serta penentuan medan resultan secara rinci tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan potensial titik pada Subbab C dengan integral garis Bab 8, serta mengantar pembahasan medan dan potensial lanjutan pada Buku 26 dan Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan potensial sebagai vektor, mengabaikan tanda muatan, atau menyimpulkan V = 0 berarti ∇V = 0 dan medan nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Medan Nonkonservatif: Contoh dan Kriteria Penolakannya</h2></summary>
<p><strong>Batas bab:</strong> Bab ini menolak kekonservatifan melalui kegagalan syarat diferensial atau kerja pada lintasan tertutup. Medan yang gagal hanya karena domain berlubang dibahas pada Bab 11.</p>
<p><strong>Catatan:</strong> Kegagalan syarat perlu berbeda dari keberhasilannya. Pada domain terbuka dan terhubung sederhana, medan C¹ dengan curl nol konservatif. Di luar asumsi ini, kesimpulan tersebut tidak berlaku begitu saja.</p>
<details>
<summary><h3>A. Kegagalan uji turunan silang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung ∂P/∂y dan ∂Q/∂x, menemukan tempat keduanya berbeda, lalu menyimpulkan sesuai domain.</p>
<h4>Poin bahasan</h4><ul><li>Syarat perlu turunan silang untuk medan konservatif C¹.</li><li>Ketergantungan lintasan akibat tidak adanya potensial.</li><li>Perbedaan uji di satu titik dan kesimpulan pada seluruh domain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk F = ⟨P,Q⟩ pada domain terbuka dan terhubung D ⊆ ℝ², jika P,Q ∈ C¹(D) dan F = ∇φ, maka ∂P/∂y = ∂Q/∂x di setiap titik D. Ketidakcocokan di satu titik menolak φ pada seluruh D. Di ℝ³, syarat padanannya ∇ × F = 0; medan C¹ dengan curl nol konservatif bila domain terbuka dan terhubung sederhana. Kesamaan turunan silang bukan syarat cukup tanpa asumsi domain yang tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Δ(x,y) = ∂P/∂y − ∂Q/∂x. Untuk F = ⟨x² − xy, y² − xy⟩, Pᵧ = −x dan Qₓ = −y, sehingga Δ = y − x.</p>
<ol><li>Identifikasi P dan Q dari komponen medan.</li><li>Turunkan P terhadap y dan Q terhadap x, lalu sederhanakan selisihnya.</li><li>Jika Δ ≠ 0 di suatu titik D, tolak potensial pada D. Jika Δ = 0 saja, periksa domain dan syarat lain.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Untuk F di atas, di (1,0), Pᵧ = −1 dan Qₓ = 0. Jadi F tidak konservatif pada ℝ². Karena Δ = y − x, kedua turunan hanya sama pada garis y = x, bukan pada lingkungan terbuka. <strong>Latihan.</strong> Uji F = ⟨xy,xy⟩ pada ℝ²: hitung turunan silang dan tentukan himpunan tempat keduanya sama.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengukur curl secara kuantitatif atau menyimpulkan kekonservatifan hanya dari kesamaan turunan silang.</p>
<h4>Keterkaitan</h4><p>Uji ini menerapkan turunan parsial dan mengantar ke kriteria curl pada Subbab B. Terkait Buku 23 tentang curl dan Buku 26 tentang teorema Green. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap kesamaan turunan silang di satu titik membuktikan kekonservatifan, atau keliru menurunkan P terhadap y dan Q terhadap x.</p>
</details>
<details>
<summary><h3>B. Kegagalan uji curl pada medan ruang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung curl dengan urutan komponen benar, menemukan komponen bukan nol, dan menolak potensial pada domain yang memuat titik kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Komponen curl sebagai selisih turunan parsial.</li><li>Arah komponen bukan nol menunjukkan arah sumbu rotasi lokal.</li><li>Curl bukan nol menolak gradien; curl nol perlu asumsi domain agar menjamin potensial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan F = ⟨P,Q,R⟩ medan C¹ pada domain terbuka dan terhubung D ⊆ ℝ³. Jika F = ∇φ, maka ∇ × F = 0. Jadi curl bukan nol di suatu titik D menolak kekonservatifan pada D. Sebaliknya, medan C¹ dengan curl nol konservatif jika D terbuka dan terhubung sederhana. Untuk medan bidang F = ⟨P,Q⟩ pada domain terbuka dan terhubung D ⊆ ℝ², syarat perlu padanannya ialah ∂P/∂y = ∂Q/∂x.</p>
<h4>Rumus &amp; prosedur</h4><p>∇ × F = ⟨Rᵧ − Q𝓏, P𝓏 − Rₓ, Qₓ − Pᵧ⟩. Ambil F = ⟨0,x,0⟩, sehingga curl F = ⟨0,0,1⟩.</p>
<ol><li>Tulis komponen P,Q,R berurutan menurut x,y,z.</li><li>Hitung tiga selisih turunan sesuai rumus, tanpa menukar urutan pengurangan.</li><li>Jika satu komponen bukan nol, nyatakan tidak adanya potensial pada domain yang memuat titik itu; arah ditunjukkan komponen curl tersebut.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Untuk F = ⟨0,x,0⟩, curl F = ⟨0 − 0, 0 − 0, ∂x/∂x − 0⟩ = ⟨0,0,1⟩. Curl bukan nol di seluruh ℝ³, sehingga F bukan gradien di ℝ³; komponen z menunjukkan arah sumbu rotasi lokal. <strong>Latihan.</strong> Hitung ∇ × ⟨z,0,0⟩ dan putuskan apakah medan memiliki potensial pada ℝ³.</p>
<h4>Batas Cakupan</h4><p>Hubungan integral curl dan sirkulasi melalui teorema Stokes dibahas terpisah. Arah curl tidak menentukan kerja pada lintasan tertentu.</p>
<h4>Keterkaitan</h4><p>Subbab ini meneruskan uji bidang pada Subbab A dan menjadi prasyarat teorema Stokes di Buku 27 serta integral lintasan di Buku 24. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menyatakan curl nol karena komponen pertama nol. Periksa ketiganya dan pertahankan urutan pengurangan.</p>
</details>
<details>
<summary><h3>C. Kriteria penolakan potensial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan kapan pencarian φ harus dihentikan dan menjelaskan dasar matematisnya.</p>
<h4>Poin bahasan</h4><ul><li>Turunan silang tidak sama menolak potensial di ℝ².</li><li>Curl bukan nol menolak potensial di ℝ³.</li><li>Kontradiksi pencocokan komponen ∇φ sebagai pemeriksaan langsung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk medan bidang F = ⟨P,Q⟩, P,Q ∈ C¹ pada domain terbuka dan terhubung D ⊆ ℝ², F = ∇φ mengharuskan ∂P/∂y = ∂Q/∂x. Untuk medan ruang C¹ pada domain terbuka dan terhubung D ⊆ ℝ³, F = ∇φ mengharuskan ∇ × F = 0. Kegagalan syarat perlu menolak potensial di D. Kelolosan uji belum tentu cukup; pada domain terbuka dan terhubung sederhana, kondisi itu menjadi kriteria cukup yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = ⟨y,−x⟩, Pᵧ = 1 sedangkan Qₓ = −1. Jika dicari φ, φₓ = y memberi φ = xy + g(y), tetapi φᵧ = x + g′(y) tidak mungkin sama dengan −x untuk semua (x,y).</p>
<ol><li>Pastikan domain dan dimensi medan sebelum memilih uji.</li><li>Hitung syarat perlu atau cocokkan komponen turunan parsial dengan komponen medan.</li><li>Begitu ditemukan nilai atau identitas yang bertentangan, hentikan pencarian dan catat titik atau wilayah kegagalannya.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Di ℝ², F = ⟨y,−x⟩ memberi Pᵧ = 1 dan Qₓ = −1. Karena berbeda, tidak ada φ dengan ∇φ = F di ℝ². Perhitungan φ juga memberi g′(y) = −2x, mustahil dipenuhi fungsi y saja. <strong>Latihan.</strong> Untuk F = ⟨xy,x²⟩ di ℝ², hitung Pᵧ dan Qₓ, lalu putuskan apakah pencarian potensial harus dihentikan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mencari potensial lokal pada domain terpotong atau berlubang. Topologi domain dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4><p>Kriteria ini merangkum Subbab A dan B serta mendukung pencarian potensial pada Bab 9. Hubungan potensial dan kerja lintasan dikembangkan di Buku 24 dan Buku 26. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Terus mengintegralkan satu komponen setelah syarat perlu gagal, atau menganggap lolos uji cukup tanpa memeriksa asumsi domain.</p>
</details>
<details>
<summary><h3>D. Pengaruh medan nonkonservatif pada kerja tertutup</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memparametrisasi kurva tertutup, menghitung F · dr, dan menjelaskan mengapa kerja bukan nol membantah kekonservatifan.</p>
<h4>Poin bahasan</h4><ul><li>Integral garis menyatakan kerja sepanjang lintasan berarah.</li><li>Kerja gradien pada kurva tertutup selalu nol.</li><li>Orientasi kurva memengaruhi tanda integral.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk medan C¹ F pada domain terbuka dan terhubung D ⊆ ℝ², jika F = ∇φ, maka ∮C F · dr = 0 untuk setiap kurva tertutup C di D. Syarat perlu medan konservatif bidang juga ∂P/∂y = ∂Q/∂x. Di ruang, medan C¹ pada domain terbuka dan terhubung D ⊆ ℝ³ dengan F = ∇φ harus memenuhi ∇ × F = 0 dan kerja tertutup nol. Kerja tertutup bukan nol membuktikan medan bukan gradien.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk C(t) = ⟨cos t,sin t⟩, 0 ≤ t ≤ 2π, dan F = ⟨−y,x⟩, dr = ⟨−sin t,cos t⟩dt serta F(C(t)) = ⟨−sin t,cos t⟩.</p>
<ol><li>Tetapkan parameter, arah lintasan, dan batas parameter.</li><li>Substitusikan kurva ke F dan hitung dr/dt.</li><li>Integralkan F(C(t)) · C′(t) pada seluruh interval; hasil bukan nol menolak potensial.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Untuk medan dan lingkaran satuan di atas, F(C(t)) · C′(t) = sin²t + cos²t = 1. Jadi ∮C F · dr = ∫₀²π 1 dt = 2π, bukan nol, sehingga medan tidak konservatif di ℝ². Orientasi terbalik memberi −2π. <strong>Latihan.</strong> Hitung kerja ⟨−2y,2x⟩ pada lingkaran satuan berorientasi berlawanan arah jarum jam, lalu tentukan tanda untuk orientasi sebaliknya.</p>
<h4>Batas Cakupan</h4><p>Nilai kerja tidak menguraikan perubahan energi menjadi panas atau bentuk lain. Bahasan terbatas pada integral garis dan konsekuensi matematisnya.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai parameterisasi dan kerja lintasan dari Buku 24, serta memberi contoh hubungan curl dan sirkulasi di Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan orientasi kurva atau menyimpulkan kerja tertutup nol hanya karena lintasannya lingkaran sederhana.</p>
</details>
<details>
<summary><h3>E. Kasus batas: medan yang gagal hanya pada sebagian wilayah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan tempat syarat lokal gagal dan membedakan titik, kurva, serta wilayah terbuka saat menyatakan hasil uji.</p>
<h4>Poin bahasan</h4><ul><li>Selisih turunan bergantung pada posisi.</li><li>Penolakan pada domain yang memuat titik dengan selisih bukan nol.</li><li>Kesamaan pada kurva tidak membuktikan kekonservatifan di wilayah bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk F = ⟨P,Q⟩ medan C¹ pada domain terbuka dan terhubung D ⊆ ℝ², F = ∇φ mengharuskan ∂P/∂y = ∂Q/∂x di setiap titik D. Jika selisih bukan nol pada sebagian D, potensial pada seluruh D tertolak. Kegagalan hanya pada titik tertentu tidak membuktikan adanya domain terbuka tempat medan konservatif. Untuk medan C¹ pada domain terbuka dan terhubung sederhana D ⊆ ℝ³, syarat cukup padanannya ∇ × F = 0. Di kedua dimensi, periksa domain dan identitas F = ∇φ, jangan mengasumsikannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil F = ⟨0,xy⟩ pada ℝ². Selisih turunan silang Pᵧ − Qₓ = 0 − y = −y, sehingga syarat gagal saat y ≠ 0 dan hanya lolos pada garis y = 0.</p>
<ol><li>Tulis selisih turunan sebagai fungsi koordinat, bukan hanya uji satu titik.</li><li>Tentukan himpunan nol dan bukan nolnya.</li><li>Nyatakan potensial tertolak pada domain yang memuat titik gagal; jangan menyebut kurva lolos sebagai wilayah konservatif.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Untuk F = ⟨0,xy⟩, Pᵧ = 0 dan Qₓ = y. Di (1,1), nilainya 0 dan 1, maka F bukan konservatif di ℝ². Pada garis y = 0 keduanya sama, tetapi garis itu bukan domain terbuka di ℝ²; kesamaan di sana tidak memberi potensial pada lingkungan bidang. <strong>Latihan.</strong> Untuk Δ(x,y) = y − 2x, tentukan garis Δ = 0 dan jelaskan mengapa garis itu tidak membuktikan adanya wilayah konservatif.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemecahan domain menjadi komponen atau penggabungan potensial pada wilayah berbeda. Domain berlubang dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4><p>Subbab ini memperhalus kriteria penolakan pada Subbab A sampai C dan menyiapkan pembahasan domain di Bab 11. Integral garis terkait Buku 24, sedangkan curl dan sirkulasi terkait Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap persamaan turunan pada sebuah garis membuktikan kekonservatifan di wilayah sekitarnya, atau menggeneralisasi kegagalan satu titik ke domain yang tidak memuatnya.</p>
</details>
<details>
<summary><h3>F. Membandingkan medan hambat dan medan putar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membandingkan tanda kerja dua medan dan menjelaskan pengaruh orientasi pada medan putar.</p>
<h4>Poin bahasan</h4><ul><li>Medan hambat berlawanan arah dengan perpindahan.</li><li>Medan putar dapat memberi kerja positif atau negatif saat orientasi dibalik.</li><li>Perbandingan memerlukan lintasan dan orientasi yang jelas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Medan konservatif F = ∇φ pada domain terbuka dan terhubung D ⊆ ℝ², dengan F ∈ C¹(D), memenuhi ∂P/∂y = ∂Q/∂x dan kerja tertutup nol. Di domain terbuka dan terhubung sederhana D ⊆ ℝ³, medan C¹ dengan F = ∇φ memiliki ∇ × F = 0. Medan hambat sederhana F(r) = −k r, k &gt; 0, konservatif di ℝ² karena F = ∇(−k|r|²/2). Jadi hambatan tidak otomatis nonkonservatif. Sebaliknya, medan putar ⟨−y,x⟩ memiliki curl bidang bukan nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada lingkaran satuan C(t) = ⟨cos t,sin t⟩, ambil F₁ = −k⟨x,y⟩ dan F₂ = ⟨−y,x⟩. Untuk F₁, F₁ · C′(t) = 0; untuk F₂, F₂ · C′(t) = 1.</p>
<ol><li>Tetapkan lintasan, arah parameter, dan medan yang dibandingkan.</li><li>Substitusikan posisi lintasan ke tiap medan, lalu hitung hasil kali titik dengan C′(t).</li><li>Integralkan tiap hasil dan balik orientasi untuk memeriksa perubahan tanda.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Pada lingkaran satuan, F₁ = −k⟨x,y⟩ memberi F₁(C(t)) = −k⟨cos t,sin t⟩. Hasil kali titik dengan C′(t) = ⟨−sin t,cos t⟩ adalah 0, sehingga kerja satu putaran nol. F₂ = ⟨−y,x⟩ memberi hasil kali titik 1 dan kerja 2π. Orientasi terbalik memberi kerja −2π. <strong>Latihan.</strong> Untuk F₁ = −2⟨x,y⟩ dan F₂ = ⟨−2y,2x⟩, hitung kerja masing-masing pada lingkaran satuan berorientasi positif dan negatif.</p>
<h4>Batas Cakupan</h4><p>Model hambat ini bergantung pada posisi, bukan laju atau sejarah gerak. Subbab ini membandingkan integral medan, bukan mengembangkan model disipasi fisik.</p>
<h4>Keterkaitan</h4><p>Perbandingan ini memakai kerja lintasan dari Buku 24 dan membedakan gradien dari curl di Buku 27. Terkait pula dengan kriteria potensial di Buku 26. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua medan hambat nonkonservatif, atau semua medan nonkonservatif selalu melakukan kerja negatif tanpa memperhatikan lintasan dan orientasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Curl Nol tetapi Tidak Konservatif pada Domain Tak Simpel</h2></summary>
<p><strong>Batas bab:</strong> Membahas medan pada bidang berlubang, sirkulasi satu lingkaran pengeliling, dan potensial pada potongan domain. Bilangan lilit formal dan pembuktian topologis dikecualikan.</p>
<p><strong>Catatan:</strong> Curl nol perlu bagi medan konservatif pada domain yang sesuai, tetapi belum tentu cukup. Sirkulasi kurva tertutup dan geometri domain membantu menguji kesimpulan.</p>
<details>
<summary><h3>A. Medan kebalikan jarak sebagai contoh utama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung curl di domain tanpa asal, mengevaluasi integral garis pada lingkaran, dan menjelaskan mengapa hasilnya menolak kekonservatifan.</p>
<h4>Poin bahasan</h4><ul><li>Medan F(x,y)=⟨−y/(x²+y²), x/(x²+y²)⟩.</li><li>Medan tak terdefinisi di asal; domain D=ℝ²∖{(0,0)}.</li><li>Curl nol di D, tetapi sirkulasi positif pada lingkaran berorientasi berlawanan arah jarum jam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D=ℝ²∖{(0,0)}, terbuka dan terhubung tetapi tidak terhubung sederhana. Untuk medan C¹, F=⟨P,Q⟩, konservatif berarti ada φ dengan F=∇φ. Syarat ∂P/∂y=∂Q/∂x ekuivalen dengan (∇×F)ₖ=0 di D, tetapi tidak cukup untuk memastikan φ global.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada lingkaran C_R(t)=⟨R cos t,R sin t⟩, 0≤t≤2π, berlaku ∮C F·dr=∫₀²π F(C_R(t))·C′_R(t)dt=2π.</p>
<ol><li>Tentukan P dan Q, lalu hitung Qₓ−Pᵧ saat x²+y²&gt;0.</li><li>Parametrisasikan lingkaran dan hitung F(C_R(t))·C′_R(t).</li><li>Integrasikan terhadap t; nilai tak nol menolak kekonservatifan global.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk P=−y/(x²+y²), Q=x/(x²+y²), diperoleh Pᵧ=Qₓ=(y²−x²)/(x²+y²)², sehingga curl nol. Pada C₁, F(C₁(t))=⟨−sin t, cos t⟩ dan C′₁(t)=⟨−sin t, cos t⟩. Jadi F·C′₁=1 dan ∮C₁F·dr=∫₀²π1dt=2π.</p>
<p><strong>Latihan:</strong> Hitung integral garis medan yang sama pada lingkaran berjari-jari 3 berorientasi positif, dengan menuliskan parametrisasinya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas bilangan lilit atau potensial sudut secara terperinci. Sirkulasi menjadi bukti langsung bahwa potensial global tidak ada.</p>
<h4>Keterkaitan</h4><p>Melanjutkan uji curl Buku 24 dan domain berlubang Buku 26, serta menyiapkan potensial setempat pada Subbab C. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung curl di luar asal lalu menyatakan medan konservatif tanpa memeriksa sirkulasi. Asal bukan bagian domain, jadi keteraturan medan di sana tidak boleh diasumsikan.</p>
</details>
<details>
<summary><h3>B. Sebab kegagalan: lubang di dalam kurva</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali kurva pengeliling asal, membandingkan integral garis pada lingkaran, dan memahami bahwa tidak semua kurva tertutup memberi hasil sama.</p>
<h4>Poin bahasan</h4><ul><li>Asal dikeluarkan dari domain medan pada Subbab A.</li><li>Kurva yang mengelilingi lubang tak dapat disusutkan ke satu titik tanpa menyentuhnya.</li><li>Perbedaan lingkaran sepusat dan lingkaran yang seluruhnya jauh dari asal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D=ℝ²∖{(0,0)}, domain terbuka dan terhubung tetapi tidak terhubung sederhana. Jika F=⟨P,Q⟩ berkategori C¹ dan F=∇φ, maka ∂P/∂y=∂Q/∂x, atau ∇×F=0. Syarat ini tak menjamin potensial global di D; kurva tertutup dengan integral tak nol membuktikan kegagalannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk medan Subbab A, lingkaran berjari-jari R berpusat di asal memiliki ∮C_R F·dr=2π. Sebaliknya, bila lingkaran dan cakram yang dibatasinya berada di daerah tanpa singularitas, Teorema Green memberi ∮C F·dr=∬D₀(Qₓ−Pᵧ)dA.</p>
<ol><li>Gambar domain dan tandai titik yang dikeluarkan sebelum memilih kurva.</li><li>Periksa apakah singularitas berada di dalam kurva dan lintasannya berada di domain.</li><li>Hitung integral langsung atau gunakan Teorema Green hanya jika cakram memenuhi syarat.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lingkaran berpusat di (5,0) berjari-jari 1 tidak mengelilingi asal. Seluruh cakramnya menghindari asal, sehingga curl medan Subbab A kontinu dan bernilai nol di sana. Teorema Green memberi ∮C F·dr=∬D₀0dA=0. Sebaliknya, lingkaran berpusat di asal berjari-jari 1 memberi 2π.</p>
<p><strong>Latihan:</strong> Untuk lingkaran berpusat di (a,0) berjari-jari ρ dengan a&gt;ρ&gt;0, tentukan apakah asal berada di dalamnya dan jelaskan metode sah untuk menghitung sirkulasinya.</p>
<h4>Batas Cakupan</h4><p>Penjelasan memakai gambar dan Teorema Green pada cakram tanpa singularitas. Klasifikasi umum semua kurva dan pembuktian topologi formal tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Merujuk Subbab A serta pembahasan kurva tertutup Buku 24 dan domain Buku 26. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menerapkan Teorema Green pada cakram yang memuat asal, padahal medan tak terdefinisi di titik itu. Pastikan daerah integrasi memenuhi syarat.</p>
</details>
<details>
<summary><h3>C. Potensial setempat dan batasnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh potensial sudut pada potongan domain, memeriksa gradiennya, dan menjelaskan perlunya pilihan cabang sudut.</p>
<h4>Poin bahasan</h4><ul><li>Koordinat polar dan medan sudut.</li><li>Pemilihan garis potong agar sudut bernilai tunggal.</li><li>Perbedaan potensial setempat dan global.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D=ℝ²∖{(0,0)}, terbuka dan terhubung tetapi tidak terhubung sederhana. Untuk F=⟨P,Q⟩ kelas C¹, F=∇φ mengharuskan ∂P/∂y=∂Q/∂x, setara dengan ∇×F=0. Medan Subbab A memenuhi syarat turunan itu, tetapi tak memiliki potensial global di D karena sirkulasi pada lingkaran asal tidak nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika sudut θ dipilih kontinu pada potongan bidang, maka ∇θ=⟨−y/(x²+y²),x/(x²+y²)⟩=F. Contohnya, pada D′=ℝ²∖{(x,0):x≥0}, θ dapat dipilih pada 0&lt;θ&lt;2π.</p>
<ol><li>Pilih satu sinar dari asal sebagai garis potong agar D′ tidak memuatnya.</li><li>Tetapkan interval sudut terbuka yang konsisten pada D′.</li><li>Turunkan θ terhadap x dan y, lalu cocokkan dengan komponen F.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada D′ di atas, θ=atan2(y,x) dengan cabang 0&lt;θ&lt;2π. Turunannya ialah θₓ=−y/(x²+y²) dan θᵧ=x/(x²+y²), sehingga ∇θ=F. Saat melewati garis potong, sudut berubah sebesar 2π; jadi θ bukan fungsi potensial bernilai tunggal pada seluruh D.</p>
<p><strong>Latihan:</strong> Pilih garis potong berupa sinar negatif sumbu x, tentukan interval sudut yang sesuai, lalu verifikasi gradien potensial sudut pada potongan tersebut.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada satu pilihan cabang sudut; teori fungsi multivalued dan penyambungan antarpotongan tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab A dan B dengan potensial skalar Buku 27, serta memakai gradien dari Buku 24. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan θ sebagai fungsi tunggal kontinu di seluruh bidang berlubang. Sudut memerlukan pilihan cabang, dan perubahan cabang tak boleh diabaikan.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan praktis sebelum menyimpulkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan uji pada medan baru, membedakan kesimpulan lokal dan global, serta memberi alasan matematis.</p>
<h4>Poin bahasan</h4><ul><li>Daerah definisi dan singularitas medan.</li><li>Perhitungan curl di seluruh domain.</li><li>Integral garis kurva tertutup yang mengelilingi lubang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D⊆ℝ² terbuka dan terhubung, serta F=⟨P,Q⟩ kelas C¹. Jika F=∇φ, maka ∂P/∂y=∂Q/∂x, ekuivalen dengan ∇×F=0. Bila D juga terhubung sederhana, curl nol cukup menjamin potensial; tanpa sifat itu, kekonservatifan perlu diperiksa lebih lanjut.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji konservatif pada bidang menggunakan Qₓ−Pᵧ=0 dan, untuk kurva tertutup C yang dipilih, ∮C F·dr. Satu kurva dengan integral tak nol cukup membuktikan F tidak konservatif.</p>
<ol><li>Tentukan D dengan mengeluarkan titik atau kurva tempat komponen medan tak terdefinisi.</li><li>Hitung Qₓ−Pᵧ di D dan catat apakah uji curl terpenuhi.</li><li>Periksa sifat domain; bila tidak terhubung sederhana, hitung integral pada kurva pengeliling lubang.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F=⟨−y/(x²+y²),x/(x²+y²)⟩ pada D=ℝ²∖{0}, Qₓ−Pᵧ=0. Namun pada C(t)=⟨cos t,sin t⟩, 0≤t≤2π, F(C(t))·C′(t)=1. Jadi ∮C F·dr=2π≠0 dan F tidak konservatif.</p>
<p><strong>Latihan:</strong> Terapkan tiga langkah di atas pada G=⟨−2y/(x²+y²),2x/(x²+y²)⟩. Nyatakan domain, curl, dan sirkulasi pada lingkaran satuan.</p>
<h4>Batas Cakupan</h4><p>Prosedur memakai contoh singularitas titik dan satu kurva tertutup. Algoritme umum untuk domain dengan banyak lubang atau batas tak mulus tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Merangkum Subbab A sampai C, memperkuat uji diferensial Buku 24, dan mengantar kriteria potensial Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap curl nol membuktikan kekonservatifan pada setiap domain. Periksa syarat domain, lalu gunakan sirkulasi untuk menguji hambatan global.</p>
</details>
<details>
<summary><h3>E. Kasus batas: medan berlubang yang tetap konservatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan potensial medan radial, memeriksa curl dan sirkulasinya, serta membedakan geometri domain dari sifat medan.</p>
<h4>Poin bahasan</h4><ul><li>Contoh H=⟨x,y⟩ pada bidang tanpa asal.</li><li>Potensial skalar eksplisit dan uji gradien.</li><li>Sirkulasi nol pada lingkaran pengeliling.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D=ℝ²∖{0}, terbuka dan terhubung tetapi tidak terhubung sederhana. Untuk H=⟨P,Q⟩=⟨x,y⟩, komponen berkelas C¹ dan φ(x,y)=(x²+y²)/2 memenuhi H=∇φ. Karena Pᵧ=0=Qₓ, ∂P/∂y=∂Q/∂x dan ∇×H=0. Keberadaan φ langsung membuktikan H konservatif di D.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap lintasan tertutup C di D, ∮C H·dr=∮C ∇φ·dr=0. Pada lingkaran berjari-jari R, H(C_R(t))·C′_R(t)=0.</p>
<ol><li>Bandingkan komponen medan dengan turunan parsial fungsi kandidat φ.</li><li>Verifikasi ∇φ=H dan hitung curl sebagai pemeriksaan tambahan.</li><li>Gunakan teorema integral gradien atau parametrisasikan kurva untuk memeriksa sirkulasi.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada C₃(t)=⟨3 cos t,3 sin t⟩, H(C₃(t))=⟨3 cos t,3 sin t⟩ dan C′₃(t)=⟨−3 sin t,3 cos t⟩. H·C′₃=−9 cos t sin t+9 sin t cos t=0, sehingga ∮C₃H·dr=0. Potensialnya φ=(x²+y²)/2.</p>
<p><strong>Latihan:</strong> Untuk H₂=⟨2x,2y⟩ pada D, temukan potensial skalar dan hitung integral garis pada lingkaran berjari-jari 2 berorientasi positif.</p>
<h4>Batas Cakupan</h4><p>Contoh terbatas pada satu titik yang dikeluarkan dari bidang dan medan radial sederhana. Klasifikasi semua medan konservatif pada domain berlubang tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup perbandingan Subbab A sampai D dan mengaitkan integral gradien Buku 24 dengan potensial skalar Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap medan pada domain berlubang tidak konservatif. Uji gradien potensial langsung; domain berlubang tidak menghalangi semua medan memiliki potensial global.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Latihan Menemukan Potensial Langkah demi Langkah</h2></summary>
<p><strong>Batas bab:</strong> Bab ini melatih pencarian potensial dan perhitungan kerja menggunakan potensial. Medan bersingularitas tidak dibahas karena telah diuji pada Bab 11.</p>
<p><strong>Catatan:</strong> Setiap pencarian diawali dengan uji konservatif pada domain yang sesuai, dilanjutkan integrasi komponen dan verifikasi gradien.</p>
<details>
<summary><h3>A. Latihan potensial polinomial dua peubah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji syarat konservatif, mencari potensial hingga konstanta aditif, dan memverifikasinya melalui gradien.</p>
<h4>Poin bahasan</h4><ul><li>Kesamaan turunan silang untuk F = ⟨P,Q⟩.</li><li>Integrasi P terhadap x dengan fungsi sisa bergantung pada y.</li><li>Penentuan fungsi sisa dari ∂φ/∂y = Q.</li><li>Verifikasi kedua komponen medan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, serta F = ⟨P,Q⟩ berkelaianan C¹ dengan ∂P/∂y = ∂Q/∂x. Pada domain terhubung sederhana, syarat ini menjamin F konservatif, yakni ada φ sehingga F = ∇φ. Notasi ∇ × F = 0 menyatakan rotasi nol; rotasi skalar di dua dimensi ialah ∂Q/∂x − ∂P/∂y.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari φₓ = P dan φᵧ = Q, integrasi pertama memberi φ(x,y) = ∫P(x,y) dx + g(y).</p>
<ol><li>Hitung ∂P/∂y dan ∂Q/∂x; pastikan sama pada D.</li><li>Integralkan P terhadap x dengan y dianggap konstan, lalu tambahkan g(y).</li><li>Turunkan hasil terhadap y, samakan dengan Q, tentukan g′(y), lalu verifikasi ∇φ = F.</li></ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2x + y, x + 2y⟩ pada ℝ². Turunan silang sama-sama 1. Integrasi komponen pertama memberi φ = x² + xy + g(y). Karena φᵧ = x + g′(y) = x + 2y, maka g(y) = y² + C. Jadi φ = x² + xy + y² + C dan gradiennya tepat F.</p>
<p>Latihan operasional: untuk F = ⟨3x², 2y⟩, uji turunan silang, cari φ dengan mengintegralkan komponen pertama, lalu verifikasi kedua komponennya.</p>
<h4>Batas Cakupan</h4><p>Latihan terbatas pada polinom sederhana dua peubah; domain berlubang dan keterhubungan global tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Gunakan prosedur potensial Bab 6 dan uji konservatif Bab 3. Buku 24 memberi konteks teorema gradien, sedangkan Buku 26 dan 27 mengembangkan aplikasinya. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap konstanta integrasi tidak bergantung pada y, atau menyimpulkan medan konservatif dari satu komponen gradien tanpa memeriksa komponen lainnya.</p>
</details>
<details>
<summary><h3>B. Latihan potensial dengan fungsi trigonometri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan potensial medan trigonometri pada domain yang sesuai dan membuktikannya dengan diferensiasi.</p>
<h4>Poin bahasan</h4><ul><li>Integrasi sinus dan kosinus terhadap peubah yang tepat.</li><li>Uji turunan silang sebelum integrasi.</li><li>Penentuan fungsi sisa dari komponen kedua.</li><li>Verifikasi tanda turunan potensial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, serta F = ⟨P,Q⟩ berkelaianan C¹, syarat ∂P/∂y = ∂Q/∂x pada domain terhubung sederhana menjamin F = ∇φ. Rotasi ditulis ∇ × F = 0, yakni ∂Q/∂x − ∂P/∂y = 0. Uji ini mendahului pencarian φ, tetapi tidak menggantikan verifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ∫cos x dx = sin x dan ∫−sin x dx = cos x.</p>
<ol><li>Uji ∂P/∂y = ∂Q/∂x dan catat domain medan.</li><li>Integralkan P terhadap x, lalu tambahkan fungsi sisa g(y).</li><li>Hitung φᵧ, cocokkan dengan Q, dan periksa kembali φₓ = P.</li></ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨cos x, cos y⟩ pada ℝ². Kedua turunan silang bernilai 0. Integrasi P memberi φ = sin x + g(y). Dari φᵧ = g′(y) = cos y diperoleh g(y) = sin y + C. Maka φ = sin x + sin y + C dan ∇φ = ⟨cos x, cos y⟩.</p>
<p>Latihan operasional: cari potensial F = ⟨−sin x, −sin y⟩ pada ℝ². Tunjukkan uji turunan silang, integrasi, dan verifikasi gradien.</p>
<h4>Batas Cakupan</h4><p>Latihan memakai fungsi trigonometri dengan peubah terpisah. Identitas trigonometri untuk medan campuran bukan sasaran utama.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan prosedur Subbab A dan turunan trigonometri Buku 09 Bab 3. Buku 24 menghubungkan potensial dengan integral garis; Buku 26 dan 27 memperluas penerapannya. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan tanda negatif saat mengintegralkan −sin x, atau mengintegralkan komponen terhadap peubah yang keliru.</p>
</details>
<details>
<summary><h3>C. Latihan potensial dengan fungsi eksponensial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji syarat konservatif, mengintegralkan eksponensial, dan memverifikasi komponen campuran dengan aturan rantai.</p>
<h4>Poin bahasan</h4><ul><li>Integral eˣ dan pemisahan fungsi sisa.</li><li>Turunan eˣʸ dengan aturan rantai.</li><li>Pemeriksaan pasangan komponen medan.</li><li>Verifikasi potensial melalui gradien.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, serta F = ⟨P,Q⟩ berkelaianan C¹. Jika ∂P/∂y = ∂Q/∂x pada D terhubung sederhana, F konservatif dan ada φ dengan F = ∇φ. Rotasi nol ditulis ∇ × F = 0. Turunan fungsi eksponensial komposit menggunakan aturan rantai.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ∂ₓeˣʸ = y eˣʸ dan ∂ᵧeˣʸ = x eˣʸ.</p>
<ol><li>Turunkan komponen silang dan pastikan keduanya sama pada domain.</li><li>Integralkan P terhadap x dengan y konstan, lalu tambahkan g(y).</li><li>Samakan turunan terhadap y dengan Q, tentukan g, lalu periksa kedua komponen gradien.</li></ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨y eˣʸ, x eˣʸ⟩ pada ℝ². Turunan silang ∂P/∂y = eˣʸ + xy eˣʸ dan ∂Q/∂x = eˣʸ + xy eˣʸ. Integrasi P terhadap x memberi φ = eˣʸ + g(y), sebab ∂ₓeˣʸ = y eˣʸ. Dari φᵧ = x eˣʸ + g′(y) = Q, diperoleh g′ = 0. Jadi φ = eˣʸ + C.</p>
<p>Latihan operasional: tentukan potensial F = ⟨eˣ, eʸ⟩ pada ℝ² dengan menguji turunan silang dan memverifikasi gradien.</p>
<h4>Batas Cakupan</h4><p>Contoh terbatas pada eksponensial sederhana dan hasil kali xy. Transformasi logaritmik serta domain dengan singularitas tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai teknik Subbab A dan aturan rantai Buku 09 Bab 2. Buku 24 memberi dasar kerja dan potensial; Buku 26 dan 27 menyajikan konteks aplikasi. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan faktor y atau x saat menurunkan eˣʸ, lalu menganggap pasangan komponen konservatif tanpa pemeriksaan.</p>
</details>
<details>
<summary><h3>D. Latihan potensial tiga peubah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari potensial tiga peubah, menguji kesetaraan turunan silang, dan memeriksa seluruh komponen medan.</p>
<h4>Poin bahasan</h4><ul><li>Integrasi komponen pertama terhadap x.</li><li>Fungsi sisa yang bergantung pada y dan z.</li><li>Pemisahan fungsi sisa tahap kedua.</li><li>Verifikasi turunan terhadap x, y, dan z.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ³ terbuka dan terhubung, F = ⟨P,Q,R⟩ berkelaianan C¹ memenuhi syarat konservatif jika ∂P/∂y = ∂Q/∂x, ∂P/∂z = ∂R/∂x, dan ∂Q/∂z = ∂R/∂y. Pada domain terhubung sederhana, kondisi setara dengan ∇ × F = 0 dan menjamin adanya φ sehingga F = ∇φ.</p>
<h4>Rumus &amp; prosedur</h4><p>Identitas pokoknya ialah ∇φ = ⟨φₓ, φᵧ, φ_z⟩.</p>
<ol><li>Periksa ketiga pasangan turunan silang pada domain.</li><li>Integralkan P terhadap x, lalu tulis φ = ∫P dx + g(y,z).</li><li>Cocokkan φᵧ dengan Q untuk menentukan bagian y dari g; gunakan φ_z = R untuk menentukan sisanya, lalu verifikasi tiga komponen.</li></ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2x, 2y, 2z⟩ pada ℝ³. Semua pasangan turunan silang sama-sama 0. Integrasi komponen pertama memberi φ = x² + g(y,z). Dari φᵧ = 2y diperoleh g = y² + h(z); dari φ_z = 2z diperoleh h = z² + C. Jadi φ = x² + y² + z² + C.</p>
<p>Latihan operasional: cari potensial F = ⟨yz, xz, xy⟩ pada ℝ³. Uji tiga pasangan turunan silang dan verifikasi hasil dengan gradien.</p>
<h4>Batas Cakupan</h4><p>Latihan menekankan polinom sederhana pada domain terhubung sederhana; klasifikasi topologi domain tiga dimensi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Prosedur ini memperluas Subbab A dan Bab 6 dari dua ke tiga peubah. Buku 24 mengulas integral garis, sedangkan Buku 26 dan 27 mengaitkan medan tiga dimensi dengan aplikasi. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan ketergantungan g pada dua peubah, atau hanya mencocokkan dua komponen sehingga komponen ketiga belum terjamin.</p>
</details>
<details>
<summary><h3>E. Latihan potensial dan hitung kerja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah metode potensial dapat digunakan, menemukan potensial, dan menghitung kerja sepanjang lintasan antara dua titik.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan medan konservatif dan potensial.</li><li>Teorema gradien untuk integral garis.</li><li>Evaluasi potensial di titik ujung.</li><li>Arah lintasan dan tanda kerja.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, F = ⟨P,Q⟩ berkelaianan C¹, syarat ∂P/∂y = ∂Q/∂x pada D terhubung sederhana menjamin F = ∇φ dan ∇ × F = 0. Jika lintasan C berawal di A dan berakhir di B, kerja medan ialah integral garis F · dr = φ(B) − φ(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema gradien menyatakan ∫꜀ F · dr = ∫꜀ ∇φ · dr = φ(B) − φ(A).</p>
<ol><li>Periksa syarat konservatif dan pastikan lintasan berada pada domain yang sesuai.</li><li>Temukan φ dengan integrasi komponen, lalu verifikasi F = ∇φ.</li><li>Substitusikan titik akhir dan awal ke φ, kemudian hitung φ(B) − φ(A) sesuai arah lintasan.</li></ol>
<h4>Contoh &amp; latihan</h4><p>Contoh: F = ⟨2x + y, x + 2y⟩ pada ℝ² memiliki φ = x² + xy + y². Dari A = (1,0) ke B = (2,1), φ(B) = 4 + 2 + 1 = 7 dan φ(A) = 1. Jadi kerja W = 7 − 1 = 6.</p>
<p>Latihan operasional: untuk medan yang sama, hitung kerja dari (0,0) ke (1,1) dengan mencari potensial terlebih dahulu, lalu nyatakan selisih nilai potensial.</p>
<h4>Batas Cakupan</h4><p>Metode berlaku untuk medan konservatif dengan potensial terverifikasi. Kerja pada medan nonkonservatif dan lintasan yang keluar dari domain tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum Subbab A sampai D dan menghubungkan potensial dengan integral garis pada Buku 24. Buku 26 dan 27 memperluas penggunaan medan dalam konteks lain. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Membalik urutan titik sehingga tanda kerja berubah, atau menghitung φ(A) − φ(B) meskipun arah lintasan dari A ke B.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kekeliruan Umum dalam Uji dan Penulisan Potensial</h2></summary>
<p><strong>Batas bab:</strong> Membahas kesalahan menentukan dan memverifikasi potensial skalar. Kekeliruan khusus penerapan Teorema Green dan Stokes dibahas dalam Buku 26 dan Buku 27.</p>
<p><strong>Catatan:</strong> Uji turunan silang atau curl harus mempertimbangkan keteraturan dan topologi domain. Lolos uji lokal tidak otomatis menjamin potensial global.</p>
<details>
<summary><h3>A. Lupa menambahkan fungsi sisa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun calon potensial dari satu komponen, menentukan fungsi sisa dari komponen lain, lalu memeriksanya dengan gradien.</p>
<h4>Poin bahasan</h4><ul><li>Integrasi terhadap satu peubah.</li><li>Fungsi sisa bergantung pada peubah yang belum diintegralkan.</li><li>Mencocokkan calon potensial dengan seluruh komponen medan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, F = ⟨P,Q⟩ dengan P,Q ∈ C¹(D), dan dicari φ sehingga F = ∇φ. Syarat perlu bagi potensial C² ialah ∂P/∂y = ∂Q/∂x. Pada domain terbuka dan terhubung simpel, kesamaan ini menjamin konservativitas. Di ℝ³, padanannya ialah ∇ × F = 0 pada domain terbuka dan terhubung simpel. Jika ∂φ/∂x = P, integrasi memberi φ(x,y) = ∫P(x,y) dx + g(y), bukan hanya integral pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh: ∫2x dx = x² + g(y). Langkah kerja:
(1) Integralkan P terhadap x dengan y tetap.
(2) Tuliskan g(y), hitung ∂φ/∂y, lalu samakan dengan Q.
(3) Integralkan persamaan g′(y), kemudian verifikasi ∇φ = F.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = ⟨2x, 2y + 3⟩ pada ℝ², integrasi komponen pertama memberi φ = x² + g(y). Dari φᵧ = 2y + 3, diperoleh g′(y) = 2y + 3 dan g(y) = y² + 3y + C. Jadi φ = x² + y² + 3y + C, dengan ∇φ = ⟨2x, 2y + 3⟩.<br><strong>Latihan:</strong> Tentukan semua potensial F = ⟨3x², 2y + 1⟩ pada ℝ² dan verifikasi dengan gradien.</p>
<h4>Batas Cakupan</h4><p>Fungsi sisa di sini bergantung pada satu peubah. Jika persamaannya bertentangan, medan tidak memiliki potensial pada domain tersebut.</p>
<h4>Keterkaitan</h4><p>Prosedur ini menerapkan konstruksi potensial Buku 24 dan membantu pemeriksaan di Subbab C. Lintasan dan kerja dibahas di Buku 26, curl di Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap konstanta integrasi selalu konstan terhadap semua peubah. Setelah integrasi terhadap x, suku tambahannya dapat berupa fungsi y.</p>
</details>
<details>
<summary><h3>B. Menguji pada domain yang tidak simpel terhubung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa bentuk domain sebelum menyimpulkan medan konservatif atau memiliki potensial di seluruh domain.</p>
<h4>Poin bahasan</h4><ul><li>Domain simpel terhubung dan domain berlubang.</li><li>Curl nol sebagai syarat lokal.</li><li>Integral lintasan tertutup sebagai pemeriksaan global.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk F = ⟨P,Q⟩ ∈ C¹(D), dengan D ⊆ ℝ² terbuka dan terhubung, ∂P/∂y = ∂Q/∂x merupakan syarat perlu bagi F = ∇φ. Jika D juga simpel terhubung, syarat itu cukup. Di ℝ³, ∇ × F = 0 menjamin potensial global untuk F ∈ C¹ pada D yang terbuka, terhubung, dan simpel terhubung. Tanpa syarat topologis itu, curl nol belum cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = ⟨−y/(x²+y²), x/(x²+y²)⟩, curl skalar ∂Q/∂x − ∂P/∂y = 0 saat (x,y) ≠ (0,0). Langkah pemeriksaan:
(1) Nyatakan domain dan titik yang dikeluarkan.
(2) Hitung turunan silang atau curl hanya pada domain itu.
(3) Periksa lintasan tertutup yang mengitari lubang sebelum menyimpulkan ada potensial global.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada D = ℝ² \ {(0,0)}, ambil lingkaran satuan r(t) = ⟨cos t, sin t⟩, 0 ≤ t ≤ 2π. Sepanjang lintasan, medan dan r′(t) sama-sama ⟨−sin t, cos t⟩. Maka ∮F·dr = ∫₀²π 1 dt = 2π. Integral tertutup tak nol, jadi medan tidak memiliki potensial global di D meskipun curl-nya nol.<br><strong>Latihan:</strong> Pada setengah bidang y &gt; 0, tentukan potensial medan yang sama dan verifikasi gradiennya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada lubang yang dapat dideteksi lewat lintasan tertutup. Klasifikasi lengkap topologi domain dan teorema korespondensi lintasan tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Topologi domain melengkapi uji potensial Buku 24. Integral lintasan tertutup dibahas di Buku 26, curl dan Stokes di Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan curl nol menjamin potensial global tanpa menyebut domain. Nyatakan domain, titik singular, dan apakah domain simpel terhubung.</p>
</details>
<details>
<summary><h3>C. Menukar pasangan turunan silang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan turunan silang dari turunan komponen terhadap peubahnya sendiri serta memakai konvensi konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Medan F = ⟨P,Q⟩ dan syarat konservatif.</li><li>Perhitungan ∂P/∂y dan ∂Q/∂x.</li><li>Hubungannya dengan komponen curl dalam dua dimensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, F = ⟨P,Q⟩ dengan P,Q ∈ C¹(D), syarat perlu bagi F = ∇φ ialah ∂P/∂y = ∂Q/∂x. Pada D simpel terhubung, kesamaan ini juga cukup. Komponen curl tegak lurus bidang ialah ∂Q/∂x − ∂P/∂y; curl nol menyatakan kesamaan tersebut. Di ℝ³, uji yang bersesuaian ialah ∇ × F = 0 untuk F ∈ C¹ pada D terbuka, terhubung, dan simpel terhubung.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = ⟨y,x⟩, ∂P/∂y = 1 dan ∂Q/∂x = 1. Langkah pemeriksaan:
(1) Namai komponen pertama P dan kedua Q.
(2) Turunkan P terhadap y, lalu Q terhadap x.
(3) Bandingkan hasil, catat domain, dan simpulkan sesuai syarat topologi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = ⟨y,x⟩ pada ℝ² memenuhi ∂P/∂y = 1 = ∂Q/∂x. Dari φₓ = y, diperoleh φ = xy + g(y). Persamaan φᵧ = x + g′(y) = x memberi g′ = 0, sehingga φ = xy + C dan ∇φ = ⟨y,x⟩.<br><strong>Latihan:</strong> Untuk F = ⟨2xy,x²⟩ pada ℝ², hitung kedua turunan silang dan tentukan potensial dengan mengintegralkan komponen pertama.</p>
<h4>Batas Cakupan</h4><p>Uji berlaku jika komponen cukup mulus pada domain yang ditetapkan. Perbedaan konvensi tanda curl tidak mengubah kesamaan turunan silang.</p>
<h4>Keterkaitan</h4><p>Uji ini digunakan saat membangun potensial di Buku 24. Integral garis dibahas di Buku 26 dan curl tiga dimensi di Buku 27. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Membandingkan ∂P/∂x dengan ∂Q/∂y. Keduanya bukan pasangan uji konservativitas, melainkan turunan komponen terhadap peubah senama.</p>
</details>
<details>
<summary><h3>D. Menganggap potensial berlaku pada medan nonkonservatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghentikan penggunaan teorema fundamental integral garis saat uji konservativitas gagal dan menghitung kerja lewat integral langsung.</p>
<h4>Poin bahasan</h4><ul><li>Integral garis pada lintasan berbeda.</li><li>Uji curl atau turunan silang yang gagal.</li><li>Parameterisasi lintasan dan tanda orientasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika F = ⟨P,Q⟩ ∈ C¹(D), dengan D ⊆ ℝ² terbuka dan terhubung, potensial φ harus memenuhi F = ∇φ dan ∂P/∂y = ∂Q/∂x. Pada domain simpel terhubung, kegagalan kesamaan meniadakan potensial. Di ℝ³, F ∈ C¹ pada D terbuka, terhubung, dan simpel terhubung harus memenuhi ∇ × F = 0 untuk memiliki potensial. Jika syarat gagal, ∫C F·dr tidak dapat langsung diganti dengan φ(B) − φ(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk r(t) = ⟨x(t),y(t)⟩, ∫C F·dr = ∫ₐᵇ[P(r(t))x′(t) + Q(r(t))y′(t)]dt. Langkah kerja:
(1) Uji turunan silang sebelum mencari potensial.
(2) Jika uji gagal, parameterisasikan lintasan berorientasi dan hitung r′(t).
(3) Substitusikan ke integral dan evaluasi dengan batas parameter yang benar.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = ⟨y,−x⟩ memiliki ∂P/∂y = 1 dan ∂Q/∂x = −1, jadi tidak konservatif pada ℝ². Pada lingkaran satuan berorientasi berlawanan arah jarum jam, r(t) = ⟨cos t,sin t⟩. Maka F(r(t)) = ⟨sin t,−cos t⟩ dan F·r′ = −1. Kerjanya ∫₀²π −1 dt = −2π.<br><strong>Latihan:</strong> Hitung langsung kerja medan ⟨y,−x⟩ pada lingkaran berjari-jari 2 berorientasi berlawanan arah jarum jam.</p>
<h4>Batas Cakupan</h4><p>Contoh menunjukkan kegagalan konservativitas global pada domain yang memuat asal. Potensial setempat atau analisis pada domain lebih kecil dibahas di materi lain.</p>
<h4>Keterkaitan</h4><p>Uji konservativitas merujuk Buku 24; perhitungan lintasan terkait Buku 26 dan curl Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Mengintegralkan komponen pertama, menyebut hasilnya potensial, lalu memakai selisih nilai ujung tanpa memeriksa komponen kedua.</p>
</details>
<details>
<summary><h3>E. Kasus batas: dua kekeliruan yang saling menutupi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaudit calon potensial dengan menurunkan setiap komponennya dan membandingkannya langsung dengan medan.</p>
<h4>Poin bahasan</h4><ul><li>Kesalahan tanda pada suku x atau y.</li><li>Konstanta aditif tidak mengubah gradien.</li><li>Memeriksa semua komponen, bukan satu nilai fungsi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, calon φ harus memenuhi F = ∇φ di setiap titik D, dengan F = ⟨P,Q⟩ dan ∂P/∂y = ∂Q/∂x sebagai syarat perlu bagi P,Q ∈ C¹(D). Jika D simpel terhubung, kesamaan turunan silang menjamin potensial. Di ℝ³, syarat bagi medan C¹ pada domain terbuka, terhubung, dan simpel terhubung ialah ∇ × F = 0. Verifikasi gradien memastikan ekspresi benar-benar potensial, bukan hanya cocok di satu titik.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika φ = −x² + y², maka ∇φ = ⟨−2x,2y⟩. Langkah audit:
(1) Turunkan φ terhadap setiap peubah secara terpisah.
(2) Susun hasil sebagai vektor dan cocokkan urutannya dengan F.
(3) Jika tanda atau koefisien berbeda, koreksi φ dan ulangi pemeriksaan identitas.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = ⟨2x,2y⟩ pada ℝ², calon φ = −x² − y² menghasilkan ∇φ = ⟨−2x,−2y⟩, bukan F. Dari φₓ = 2x diperoleh φ = x² + g(y); φᵧ = 2y memberi g′(y) = 2y, sehingga φ = x² + y² + C. Gradiennya tepat ⟨2x,2y⟩.<br><strong>Latihan:</strong> Perbaiki calon φ = −x² + y² untuk F = ⟨2x,2y⟩, lalu hitung ∇φ dari jawaban Anda.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan simbolik gradien memverifikasi identitas pada domain, bukan beberapa titik. Kecocokan di titik tertentu tidak membuktikan kesamaan fungsi.</p>
<h4>Keterkaitan</h4><p>Audit gradien menutup prosedur potensial Buku 24. Teorema integral garis dibahas di Buku 26, sedangkan bentuk tiga dimensi terkait curl di Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap konstanta aditif dapat memperbaiki tanda yang salah. Konstanta hilang saat diturunkan dan tidak mengubah komponen gradien.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Potensial Skalar pada Bidang: Analoga Dua Dimensi</h2></summary>
<p><strong>Batas bab:</strong> Membahas medan bidang dan potensial skalar. Potensial vektor dua dimensi, teori fungsi arus mendalam, dan persoalan batas tidak dibahas.</p>
<p><strong>Catatan:</strong> Pada domain terbuka dan terhubung sederhana, rotasi nol menguji keberadaan potensial bagi medan C¹. Periksa domain dan kehalusan medan sebelum menerapkan uji.</p>
<details>
<summary><h3>A. Penulisan potensial bidang dan gradiennya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ∇φ(x,y), menulis medan dengan dua komponen, dan membedakan potensial dari medan yang dihasilkannya.</p>
<h4>Poin bahasan</h4><ul><li>Turunan parsial x dan y</li><li>Notasi F = ⟨P,Q⟩</li><li>Potensial kuadratik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, serta φ ∈ C²(D). Potensial φ menghasilkan F = ∇φ = ⟨∂φ/∂x, ∂φ/∂y⟩ = ⟨P,Q⟩. Jika P,Q ∈ C¹(D), maka ∂P/∂y = ∂Q/∂x dan ∇ × F = 0, dengan rotasi bidang ∂Q/∂x − ∂P/∂y. Kesamaan turunan ini syarat perlu; kebalikannya cukup jika domain terbuka dan terhubung sederhana serta kehalusan sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus utama: ∇φ = ⟨φₓ,φᵧ⟩. Untuk φ = x² − y², F = ⟨2x,−2y⟩.</p>
<ol><li>Tentukan domain dan pastikan φ terdiferensialkan.</li><li>Hitung φₓ dengan y tetap, lalu φᵧ dengan x tetap.</li><li>Susun hasil sebagai komponen F dan, bila perlu, periksa turunan silang.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk φ(x,y)=x²−y², φₓ=2x dan φᵧ=−2y, jadi F=⟨2x,−2y⟩. Pada D=ℝ², ∂P/∂y=0 dan ∂Q/∂x=0, sehingga ∇×F=0. <strong>Latihan:</strong> Tentukan F dari φ=xy+x, lalu hitung ∂P/∂y dan ∂Q/∂x.</p>
<h4>Batas Cakupan</h4><p>Potensial dibahas dalam bentuk eksplisit dan terdiferensialkan. Komponen medan ruang dan potensial implisit tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menggunakan gradien dan turunan parsial Buku 22 Bab 12, serta menyiapkan uji konservatif subbab berikutnya dan Buku 26. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menukar urutan komponen gradien atau menambahkan komponen z pada medan di ℝ².</p>
</details>
<details>
<summary><h3>B. Tafsir geometris medan potensial bidang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan arah medan relatif terhadap kontur dan menafsirkan perubahan potensial sepanjang arah medan.</p>
<h4>Poin bahasan</h4><ul><li>Kontur φ(x,y)=c</li><li>Gradien tegak lurus kontur reguler</li><li>Titik kritis dan contoh pelana</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D ⊆ ℝ² terbuka dan terhubung, φ ∈ C²(D), serta F=∇φ=⟨P,Q⟩. Pada titik reguler kontur φ=c, ∇φ ≠ 0 dan gradien tegak lurus vektor singgung. Jika P,Q ∈ C¹(D), maka ∂P/∂y=∂Q/∂x dan ∇×F=0. Untuk medan C¹ pada domain terbuka dan terhubung sederhana, rotasi nol juga cukup untuk memiliki potensial. Jika ∇φ=0, ortogonalitas pada titik reguler tidak menentukan arah gradien.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika r(t) berada pada kontur φ=c, ∇φ·r′(t)=0. Laju perubahan ke arah satuan u ialah Dᵤφ=∇φ·u.</p>
<ol><li>Tetapkan c dan sketsakan φ(x,y)=c.</li><li>Di titik reguler, gunakan ∇φ sebagai vektor normal kontur.</li><li>Periksa tanda Dᵤφ untuk mengetahui apakah φ naik atau turun ke arah u.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk φ=x²−y², kontur melalui (1,0) bernilai 1 dan gradiennya di titik itu ⟨2,0⟩. Vektor singgung memenuhi 2x dx−2y dy=0; di (1,0), dx=0. Jadi garis singgung vertikal dan gradien horizontal. <strong>Latihan:</strong> Untuk φ=xy, cari ∇φ dan arah normal kontur di (1,2).</p>
<h4>Batas Cakupan</h4><p>Kontur digunakan untuk tafsir lokal. Klasifikasi lengkap titik kritis dan topologi himpunan level tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menerapkan gradien Subbab A dan kontur Buku 22 Bab 12, serta menyiapkan tafsir energi potensial Buku 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menggambar medan sejajar kontur. Pada kontur reguler, medan gradien normal; jika ∇φ=0, arah itu tidak dapat disimpulkan.</p>
</details>
<details>
<summary><h3>C. Aliran potensial dan fungsi arus pendahuluan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung medan kecepatan dari potensial dan membedakan peran kontur potensial dari kontur fungsi arus.</p>
<h4>Poin bahasan</h4><ul><li>Potensial kecepatan φ</li><li>Medan kecepatan sebagai gradien</li><li>Aliran seragam dan kontur</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada D ⊆ ℝ² terbuka dan terhubung, potensial kecepatan φ ∈ C²(D) menghasilkan v=∇φ=⟨u,v₂⟩, dengan u=φₓ dan v₂=φᵧ. Untuk F=⟨P,Q⟩ kelas C¹, syarat perlu adanya potensial ialah ∂P/∂y=∂Q/∂x, setara dengan ∇×F=0. Pada D terbuka dan terhubung sederhana, syarat ini cukup. Fungsi arus ψ bukan potensial: menurut konvensi ini, kontur ψ konstan menyinggung medan kecepatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk v=∇φ, kecepatan normal terhadap kontur φ=c yang reguler. Pada aliran seragam φ=U x, v=⟨U,0⟩ dan kontur ψ=Uy adalah garis y konstan.</p>
<ol><li>Kenali apakah fungsi yang diberikan φ atau ψ.</li><li>Jika diberikan φ, hitung (φₓ,φᵧ) untuk memperoleh kecepatan.</li><li>Uji orientasi kontur: kontur φ normal terhadap v, sedangkan kontur ψ sejajar dengannya.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk φ=3x, v=⟨3,0⟩, dengan laju 3 ke arah sumbu x positif. Dengan konvensi ψ=3y, kontur ψ=c memenuhi y=c/3, garis horizontal sejajar v. <strong>Latihan:</strong> Dari φ=2y, hitung medan kecepatan dan orientasi garis kontur ψ=2x.</p>
<h4>Batas Cakupan</h4><p>Fungsi arus hanya diperkenalkan lewat orientasi kontur. Persamaan aliran, syarat batas, dan konstruksi pasangan harmonik tidak dikembangkan.</p>
<h4>Keterkaitan</h4><p>Menggunakan gradien Subbab A dan menyiapkan integral garis Subbab D. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap fungsi arus sebagai potensial dan menghitung kecepatan dengan ∇ψ tanpa memperhatikan konvensi serta perannya.</p>
</details>
<details>
<summary><h3>D. Potensial bidang dari integral garis titik acuan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung integral garis dari titik acuan, menjelaskan kebebasan lintasan, dan menguji potensial yang diperoleh.</p>
<h4>Poin bahasan</h4><ul><li>Integral garis medan bidang</li><li>Kebebasan lintasan medan konservatif</li><li>Konstanta potensial</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka dan terhubung, F=⟨P,Q⟩ medan C¹, dan a titik acuan di D. Jika F=∇φ, maka ∫ₐˣ F·dr=φ(x)−φ(a). Pada domain terhubung sederhana, ∂P/∂y=∂Q/∂x, atau ∇×F=0, menjamin potensial. Kesamaan turunan silang saja tidak menjaminnya pada domain berlubang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk lintasan r(t)=(x(t),y(t)), ∫F·dr=∫[P(x(t),y(t))x′(t)+Q(x(t),y(t))y′(t)]dt.</p>
<ol><li>Periksa domain dan turunan silang sebelum menyimpulkan kebebasan lintasan.</li><li>Pilih titik acuan a dan lintasan yang seluruhnya berada dalam D.</li><li>Hitung integral, tetapkan φ(a) bila perlu, lalu verifikasi ∇φ=F.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F=⟨2x,2y⟩ di ℝ², ambil r(t)=(ta,tb), 0≤t≤1. Maka F(r(t))·r′(t)=2t(a²+b²), sehingga ∫₀¹2t(a²+b²)dt=a²+b². Jadi φ=x²+y² dengan φ(0,0)=0; gradiennya tepat F. <strong>Latihan:</strong> Untuk F=⟨3x²,3y²⟩, hitung integral dari (0,0) ke (a,b) dan verifikasi potensialnya.</p>
<h4>Batas Cakupan</h4><p>Lintasan harus berada dalam domain medan. Lintasan melalui titik singular atau keluar dari domain tidak dibenarkan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan potensial Subbab A dengan integral garis Buku 24 dan uji konservatif Buku 26. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu perhitungan lintasan membuktikan kebebasan lintasan tanpa memeriksa domain dan medan.</p>
</details>
<details>
<summary><h3>E. Kasus batas: potensial bidang yang tidak dapat dinyatakan sederhana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan medan dari fungsi sudut pada domain yang sesuai dan mengenali mengapa satu rumus potensial tidak berlaku global di seluruh bidang berlubang.</p>
<h4>Poin bahasan</h4><ul><li>Fungsi arctan dan cabangnya</li><li>Medan sudut pada bidang tanpa titik asal</li><li>Konservatif lokal dan global</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, φ ∈ C²(D) memberi F=∇φ=⟨P,Q⟩. Jika F C¹, ∂P/∂y=∂Q/∂x dan ∇×F=0. Pada domain terhubung sederhana, syarat itu cukup bagi potensial global; pada domain berlubang, medan berotasi nol dapat gagal memiliki potensial global. Fungsi sudut memerlukan cabang mulus pada domain yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada daerah dengan cabang mulus φ=arctan(y/x), ∇φ=⟨−y/(x²+y²),x/(x²+y²)⟩. Rumus medan ini juga terdefinisi pada ℝ² tanpa (0,0), tetapi potensial sudut tunggal tidak mulus di seluruh domain tersebut.</p>
<ol><li>Tentukan potongan domain agar fungsi sudut memiliki cabang mulus.</li><li>Turunkan fungsi secara parsial dan sederhanakan penyebut.</li><li>Uji rotasi medan dan bedakan potensial lokal dari global.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada D={x&gt;0}, φ=arctan(y/x). Turunannya φₓ=−y/(x²+y²) dan φᵧ=x/(x²+y²), sehingga F=⟨−y/r²,x/r²⟩. Di D, ∂P/∂y=∂Q/∂x=(y²−x²)/r⁴, jadi rotasi nol. <strong>Latihan:</strong> Pada D={y&gt;0}, turunkan φ=arctan(x/y), tuliskan domainnya, lalu periksa kesamaan turunan silang.</p>
<h4>Batas Cakupan</h4><p>Cabang fungsi sudut dibahas secukupnya untuk menentukan domain. Integral mengelilingi titik asal dan teori bilangan lilit tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup konstruksi potensial Subbab D dan memperjelas batas uji konservatif Buku 26; medan ini juga muncul dalam model medan Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap arctan(y/x) potensial global tanpa memilih cabang, atau mengabaikan titik asal saat menuliskan medan.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Peta Keputusan: Uji Konservatif atau Hitung Lintasan Langsung</h2></summary>
<p><strong>Batas bab:</strong> Bab ini memilih metode untuk integral garis medan vektor. Peta keputusan integral permukaan ada di Buku 28 Bab 3.</p>
<p><strong>Catatan:</strong> Gunakan potensial hanya setelah uji medan dan domain terpenuhi, bukan hanya karena aljabarnya mudah. Jika syarat teorema gagal atau belum terbukti, hitung integral langsung.</p>
<details>
<summary><h3>A. Peta keputusan empat langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurutkan pemeriksaan medan, domain, dan lintasan sebelum memilih teorema fundamental integral garis atau parameterisasi langsung.</p>
<h4>Poin bahasan</h4><ul><li>Turunan silang di dua dimensi atau curl di tiga dimensi.</li><li>Kehalusan medan dan bentuk domain.</li><li>Pemilihan metode menurut hasil uji dan bentuk soal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D terbuka dan terhubung di ℝ², medan F = (P,Q) kelas C¹ dengan ∂P/∂y = ∂Q/∂x konservatif pada D jika F = ∇φ. Kesamaan turunan cukup menjamin konservativitas bila D terhubung sederhana. Di ℝ³, F kelas C¹ pada D terbuka dan terhubung sederhana dengan ∇ × F = 0 memiliki potensial. Jika syarat domain gagal, uji nol saja tidak cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema fundamental: ∫<sub>C</sub> F · dr = φ(B) − φ(A), dengan A dan B titik awal dan akhir. Ikuti langkah berikut.</p>
<ol><li>Tentukan komponen F, titik ujung, dan kurva C; pastikan medan terdefinisi sepanjang C.</li><li>Hitung ∂P/∂y − ∂Q/∂x atau semua komponen ∇ × F, sesuai dimensi.</li><li>Periksa domain dan keterhubungannya. Setelah konservativitas terjamin, bandingkan beban mencari potensial dengan integral langsung.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = (2x, 2y) pada ℝ² memenuhi ∂P/∂y = 0 = ∂Q/∂x dan memiliki potensial φ = x² + y². Untuk lintasan apa pun dari A = (0,0) ke B = (1,2), integralnya φ(B) − φ(A) = 1 + 4 = 5. <strong>Latihan:</strong> Untuk F = (−y,x) pada ℝ², hitung ∂P/∂y dan ∂Q/∂x, lalu tentukan apakah uji konservatif mengizinkan potensial.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuktian teorema fundamental integral garis atau konstruksi terperinci potensial pada domain berlubang.</p>
<h4>Keterkaitan</h4><p>Merangkum uji konservatif Buku 24 dan menyiapkan pemilihan metode di Buku 26 serta Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap curl nol selalu cukup tanpa memeriksa domain, atau hanya menguji satu turunan silang di medan tiga dimensi.</p>
</details>
<details>
<summary><h3>B. Kapan integral langsung lebih cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kapan parameterisasi sederhana membuat integral langsung praktis, terutama jika konservativitas gagal atau tak diperlukan.</p>
<h4>Poin bahasan</h4><ul><li>Lintasan berupa ruas garis atau kurva dengan parameterisasi singkat.</li><li>Medan gagal uji konservatif.</li><li>Integral lintasan tertentu tanpa mencari potensial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D terbuka dan terhubung di ℝ², F = (P,Q) kelas C¹ konservatif bila F = ∇φ; syarat perlu ialah ∂P/∂y = ∂Q/∂x, dan cukup pula jika D terhubung sederhana. Di ℝ³, F kelas C¹ pada D terbuka dan terhubung sederhana dengan ∇ × F = 0 memiliki potensial. Jika syarat gagal, integral kurva tertentu tetap dapat dihitung langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika r(t) = (x(t),y(t)), a ≤ t ≤ b, maka ∫<sub>C</sub> F · dr = ∫<sub>a</sub><sup>b</sup>[P(x(t),y(t))x′(t) + Q(x(t),y(t))y′(t)]dt.</p>
<ol><li>Pilih parameter t yang menelusuri kurva dari awal ke akhir dengan orientasi benar.</li><li>Substitusikan x(t), y(t), x′(t), dan y′(t) ke F · r′(t).</li><li>Integralkan pada batas parameter dan periksa tanda menurut arah lintasan.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = (−y,x) dan ruas dari (0,0) ke (1,1), ambil r(t) = (t,t), 0 ≤ t ≤ 1. Maka F(r(t)) = (−t,t), r′(t) = (1,1), sehingga F · r′ = 0 dan integralnya 0. Medan bukan konservatif di ℝ² karena ∂P/∂y = −1 sedangkan ∂Q/∂x = 1. <strong>Latihan:</strong> Dengan medan yang sama, hitung integral pada ruas tegak dari (1,0) ke (1,1) memakai r(t) = (1,t).</p>
<h4>Batas Cakupan</h4><p>“Lebih cepat” bergantung pada bentuk lintasan; subbab ini tidak membandingkan waktu hitung secara kuantitatif.</p>
<h4>Keterkaitan</h4><p>Menerapkan parameterisasi integral garis Buku 24 dan menjadi pembanding teorema potensial di Buku 26 dan 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Mencari potensial setelah turunan silang berbeda, atau melupakan faktor r′(t) dalam hasil kali titik.</p>
</details>
<details>
<summary><h3>C. Kapan potensial lebih cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengganti integral lintasan panjang atau bersegmen banyak dengan selisih potensial setelah memastikan teorema berlaku.</p>
<h4>Poin bahasan</h4><ul><li>Medan konservatif pada domain yang sesuai.</li><li>Lintasan majemuk dengan titik ujung diketahui.</li><li>Potensial tanpa parameterisasi tiap segmen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada D terbuka dan terhubung sederhana di ℝ², medan F = (P,Q) kelas C¹ dengan ∂P/∂y = ∂Q/∂x memiliki potensial φ, sehingga F = ∇φ. Hal serupa berlaku di ℝ³ bila F kelas C¹ dan ∇ × F = 0. Integral kurva sepotong-sepotong mulus hanya bergantung pada titik ujung.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika F = ∇φ dan C menghubungkan A ke B, maka ∫<sub>C</sub> F · dr = φ(B) − φ(A).</p>
<ol><li>Verifikasi turunan silang atau curl, serta syarat domain.</li><li>Tentukan φ dengan mengintegralkan komponen medan dan mencocokkan fungsi yang bergantung pada variabel lain.</li><li>Hitung φ di titik akhir dikurangi φ di titik awal.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = (2x,2y) memiliki potensial φ = x² + y². Untuk lintasan lima segmen apa pun dari (0,0) ke (1,2) di ℝ², integralnya φ(1,2) − φ(0,0) = 5 − 0 = 5; bentuk segmen tidak berpengaruh. <strong>Latihan:</strong> Tentukan integral F = (3x²,3y²) dari (0,0) ke (1,1) melalui potensial, setelah memeriksa syarat konservatif.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas metode numerik mencari potensial atau domain berlubang yang menghalangi potensial global.</p>
<h4>Keterkaitan</h4><p>Menggunakan teorema fundamental integral garis Buku 24 dan mendukung penerapan potensial di Buku 26 serta Buku 27. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung φ(A) − φ(B), atau memakai selisih potensial sebelum memastikan medan memiliki potensial pada domain yang memuat lintasan.</p>
</details>
<details>
<summary><h3>D. Peta keputusan pada medan dengan singularitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali singularitas, membatasi domain, dan menghindari kesimpulan konservatif yang keliru pada domain berlubang.</p>
<h4>Poin bahasan</h4><ul><li>Titik tempat medan tidak terdefinisi.</li><li>Perbedaan curl nol dan konservativitas pada domain tak terhubung sederhana.</li><li>Integral lingkaran yang mengelilingi singularitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D = ℝ² \ {(0,0)}, terbuka dan terhubung tetapi tidak terhubung sederhana. Medan F = (−y/(x²+y²), x/(x²+y²)) kelas C¹ pada D memenuhi ∂P/∂y = ∂Q/∂x. F = ∇θ hanya secara lokal, pada lingkungan tempat cabang sudut tunggal dapat dipilih. Secara lokal ∇ × F = 0, tetapi D tidak memiliki potensial global. Kesimpulan potensial dari curl nol mensyaratkan domain terbuka dan terhubung sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada lingkaran satuan r(t) = (cos t,sin t), 0 ≤ t ≤ 2π, F(r(t)) = (−sin t,cos t) dan r′(t) = (−sin t,cos t), sehingga ∫<sub>C</sub> F · dr = ∫₀²ᵖ 1 dt = 2π.</p>
<ol><li>Tentukan tempat penyebut nol atau medan tidak terdefinisi.</li><li>Periksa apakah domain kurva dan daerah sekitarnya memuat lubang atau titik singular.</li><li>Jika lintasan mengelilingi singularitas, hitung integral langsung atau pecah lintasan pada bagian tempat medan terdefinisi; jangan gunakan potensial global yang tidak ada.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Integral medan pada lingkaran satuan yang mengelilingi asal adalah 2π, dari parameterisasi. Nilai tak nol ini membuktikan bahwa medan bukan gradien global di D. <strong>Latihan:</strong> Hitung integral medan yang sama pada lingkaran berpusat di (2,0) berjari-jari 1, berorientasi berlawanan arah jarum jam; tentukan dahulu apakah lingkaran mengelilingi asal.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori indeks lilitan atau integral pada lintasan yang melewati singularitas. Lintasan demikian tidak memenuhi syarat integral garis biasa.</p>
<h4>Keterkaitan</h4><p>Memperdalam pemeriksaan domain Buku 24 dan mengingatkan batas penerapan potensial di Buku 26 serta Buku 27. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap curl nol pada domain berlubang otomatis memberi potensial global, atau memakai fungsi sudut yang berubah sebesar 2π setelah satu putaran.</p>
</details>
<details>
<summary><h3>E. Kasus batas: peta keputusan yang keliru karena uji cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan pengamatan pada beberapa lintasan dari uji analitis yang membuktikan konservativitas.</p>
<h4>Poin bahasan</h4><ul><li>Hasil sama pada beberapa lintasan tidak membuktikan independensi lintasan.</li><li>Turunan silang dan curl sebagai uji lokal.</li><li>Syarat domain sebagai bagian kesimpulan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D terbuka dan terhubung sederhana di ℝ², medan F = (P,Q) kelas C¹ konservatif jika F = ∇φ; syarat perlu dan cukupnya ∂P/∂y = ∂Q/∂x. Pada domain terbuka dan terhubung tetapi tidak terhubung sederhana, kesamaan itu hanya syarat perlu. Di ℝ³, F kelas C¹ pada D terbuka dan terhubung sederhana dengan ∇ × F = 0 memiliki potensial. Perbandingan beberapa lintasan tidak menggantikan syarat ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = (P,Q), selisih uji ialah Δ = ∂P/∂y − ∂Q/∂x. Jika Δ ≠ 0 di suatu titik, medan tidak konservatif pada lingkungan titik itu.</p>
<ol><li>Jika dua lintasan memberi hasil sama, catat sebagai pengamatan, bukan pembuktian.</li><li>Hitung Δ simbolik atau ∇ × F dan periksa nilainya di seluruh domain.</li><li>Periksa keterhubungan sederhana sebelum menyimpulkan adanya potensial; jika syarat gagal, cari integral tertutup yang menguji hambatan topologis.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = (x + 0,01y, y) pada ℝ² memiliki ∂P/∂y = 0,01 dan ∂Q/∂x = 0. Karena tidak sama, F bukan konservatif. Dua lintasan tertentu yang kebetulan memberi nilai berdekatan tidak mengubah kesimpulan. <strong>Latihan:</strong> Untuk medan tersebut, hitung integral pada ruas dari (0,0) ke (1,1) dan pada lintasan dua ruas melalui (1,0); bandingkan hasilnya dengan uji turunan silang.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan toleransi numerik untuk pengujian komputasional. Kesimpulan teoretis memakai turunan eksak dan asumsi kehalusan yang dinyatakan.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian uji metode Bab 15 dan menghubungkan kriteria diferensial Buku 24 dengan penerapan di Buku 26 dan 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap hasil sama pada dua lintasan sebagai bukti, atau menguji turunan di satu titik lalu menyimpulkan kesamaan di seluruh domain.</p>
</details>
<details>
<summary><h3>F. Peta keputusan untuk medan tiga dimensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan curl tiga komponen, memeriksa domain ruang, dan memilih integral langsung atau potensial untuk kurva di ℝ³.</p>
<h4>Poin bahasan</h4><ul><li>Komponen curl F = (P,Q,R).</li><li>Syarat domain bagi kriteria curl nol.</li><li>Potensial atau integral sepanjang kurva ruang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D terbuka dan terhubung sederhana di ℝ³, medan F = (P,Q,R) kelas C¹ memenuhi ∇ × F = 0 jika ∂R/∂y = ∂Q/∂z, ∂P/∂z = ∂R/∂x, dan ∂Q/∂x = ∂P/∂y. Dalam keadaan itu ada φ dengan F = ∇φ. Keterhubungan sederhana diperlukan untuk menyimpulkan konservativitas global dari curl nol.</p>
<h4>Rumus &amp; prosedur</h4><p>∇ × F = (R<sub>y</sub> − Q<sub>z</sub>, P<sub>z</sub> − R<sub>x</sub>, Q<sub>x</sub> − P<sub>y</sub>). Jika F = ∇φ, maka ∫<sub>C</sub> F · dr = φ(B) − φ(A).</p>
<ol><li>Hitung ketiga komponen curl, termasuk turunan terkait z.</li><li>Pastikan D terbuka, terhubung sederhana, dan memuat lintasan tanpa singularitas.</li><li>Jika curl nol dan syarat domain terpenuhi, cari φ; jika tidak, parameterisasikan r(t) dan integralkan F(r(t)) · r′(t).</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = (yz,xz,xy) memiliki curl (x − x, y − y, z − z) = (0,0,0) pada ℝ³. Potensialnya φ = xyz karena ∇φ = (yz,xz,xy). Dari A = (0,0,0) ke B = (1,2,3), integral pada kurva mana pun ialah φ(B) − φ(A) = 6 − 0 = 6. <strong>Latihan:</strong> Untuk F = (z,0,0) pada ℝ³, hitung curl dan putuskan apakah potensial dapat digunakan pada seluruh ℝ³.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas medan bersingularitas garis atau permukaan maupun integral permukaan.</p>
<h4>Keterkaitan</h4><p>Memperluas keputusan dua dimensi Buku 24 dan menyiapkan penerapan medan ruang di Buku 26 serta Buku 27. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan hanya satu persamaan turunan silang, mengabaikan komponen z, atau menyatakan medan konservatif dari curl nol tanpa memeriksa domain.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Latihan Terpadu Medan Konservatif</h2></summary>
<p><strong>Batas bab:</strong> Bab ini menggabungkan pengujian medan, pencarian potensial, dan penghitungan kerja. Medan dengan potensial trigonometri invers dibahas di Bab 14.</p>
<p><strong>Catatan:</strong> Uji turunan parsial dan curl harus dibaca bersama syarat domain. Pada domain terbuka terhubung sederhana, medan C¹ dengan curl nol konservatif. Tanpa syarat domain itu, kesimpulan tersebut tidak otomatis berlaku.</p>
<details>
<summary><h3>A. Latihan uji cepat tiga medan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji medan dua dan tiga dimensi, membedakan uji lokal dari kesimpulan konservatif, dan memberi alasan matematis.</p>
<h4>Poin bahasan</h4><ul><li>Uji ∂P/∂y = ∂Q/∂x pada medan dua dimensi.</li><li>Uji ∇ × F = 0 pada medan tiga dimensi.</li><li>Peran domain terbuka terhubung sederhana dan batas kesimpulan uji.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² atau ℝ³ terbuka, terhubung, dan terhubung sederhana, serta F berkelas C¹. F konservatif jika ada φ sehingga F = ∇φ. Untuk F = ⟨P,Q⟩, syarat perlu ialah ∂P/∂y = ∂Q/∂x; di tiga dimensi, syarat perlu ialah ∇ × F = 0. Pada domain tersebut, syarat ini juga cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Di ℝ², uji ∂P/∂y − ∂Q/∂x = 0; di ℝ³, hitung ∇ × F.</p>
<ol><li>Catat domain dan komponen medan sebelum mendiferensialkan.</li><li>Hitung turunan silang atau semua komponen curl, lalu bandingkan dengan nol.</li><li>Nyatakan lolos atau gagal. Simpulkan konservatif hanya jika syarat domain dan kehalusan terpenuhi.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Untuk F₁ = ⟨2x,2y⟩, ∂P/∂y = 0 dan ∂Q/∂x = 0, sehingga lolos. Untuk F₂ = ⟨cos x,cos y⟩, kedua turunan silang juga nol. Untuk F₃ = ⟨−y,x⟩, hasilnya −1 dan 1, sehingga gagal. Pada ℝ², F₁ dan F₂ konservatif, sedangkan F₃ tidak. <strong>Latihan.</strong> Uji F = ⟨y²,2xy⟩ pada ℝ² dan tentukan apakah memenuhi syarat konservatif.</p>
<h4>Batas Cakupan</h4><p>Latihan mencakup medan C¹ tanpa singularitas di dalam domain. Topologi domain berlubang dan contoh medan bercurl nol yang tidak konservatif ditunda ke bab terkait.</p>
<h4>Keterkaitan</h4><p>Melanjutkan uji Bab 3 dan Bab 4, serta menjadi dasar Subbab B dan C. Bandingkan kriteria potensial pada <em>Strang &amp; Herman, Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menguji hanya satu turunan silang, mengabaikan domain, atau menyatakan medan konservatif dari curl nol tanpa memeriksa hipotesis teorema.</p>
</details>
<details>
<summary><h3>B. Latihan potensial dan kerja pada lintasan berliku</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun potensial dari komponen medan, memeriksanya melalui gradien, dan menghitung kerja tanpa mengintegralkan tiap ruas.</p>
<h4>Poin bahasan</h4><ul><li>Integrasi satu komponen dengan fungsi tambahan variabel lain.</li><li>Teorema fundamental integral garis.</li><li>Pemeriksaan hasil pada lintasan beberapa ruas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka, terhubung, dan terhubung sederhana, medan F = ⟨P,Q⟩ berkelas C¹ dengan ∂P/∂y = ∂Q/∂x memiliki potensial φ, sehingga F = ∇φ. Setara, ∇ × F = 0. Kerja sepanjang C dari A ke B ialah ∫C F · dr = φ(B) − φ(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = ⟨P,Q⟩, cari φ dengan φₓ = P dan φᵧ = Q.</p>
<ol><li>Integralkan P terhadap x dan tulis φ = ∫P dx + g(y).</li><li>Turunkan terhadap y, samakan dengan Q, lalu tentukan g(y).</li><li>Verifikasi ∇φ = F dan hitung φ(B) − φ(A), bukan jumlah integral tiap ruas.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Untuk F = ⟨2x,2y⟩, potensialnya φ = x² + y². Pada lintasan tiga ruas dari (0,0) ke (2,1), kerja ialah φ(2,1) − φ(0,0) = 5. Pemeriksaan pada ruas pertama, dari (0,0) ke (2,0), memberi ∫₀² 2x dx = 4; dua ruas sisanya memberi 1. <strong>Latihan.</strong> Tentukan potensial F = ⟨3x²,3y²⟩ dan hitung kerja dari (0,0) ke (1,2) pada lintasan tiga ruas melalui (1,0) dan (1,2).</p>
<h4>Batas Cakupan</h4><p>Selisih potensial berlaku untuk medan konservatif dan titik ujung dalam domain yang sama. Setelah teorema digunakan, latihan tidak meminta parameterisasi lengkap lintasan.</p>
<h4>Keterkaitan</h4><p>Menggunakan uji Subbab A, mengembangkan materi kerja Bab 8, dan mendukung Subbab C. Rujukan: <em>Stewart, Clegg, &amp; Watson, Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan g(y) setelah mengintegralkan P terhadap x, atau membalik urutan pengurangan nilai potensial.</p>
</details>
<details>
<summary><h3>C. Latihan medan yang gagal uji</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan medan nonkonservatif dari medan konservatif, menjelaskan penolakan potensial, dan menghitung integral garis dengan parameterisasi.</p>
<h4>Poin bahasan</h4><ul><li>Ketaksamaan turunan silang sebagai bukti nonkonservatif.</li><li>Parameterisasi ruas garis dan penggunaan dr.</li><li>Perbedaan kegagalan uji dengan tidak terpenuhinya hipotesis teorema.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, medan F = ⟨P,Q⟩ berkelas C¹ dan konservatif, F = ∇φ, harus memenuhi ∂P/∂y = ∂Q/∂x. Karena itu, pada D terbuka terhubung sederhana, ∂P/∂y ≠ ∂Q/∂x atau ∇ × F ≠ 0 menolak konservativitas. Jika syarat domain tidak terpenuhi, uji nol tidak cukup memastikan potensial.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk ruas dari A ke B, gunakan r(t) = A + t(B − A), 0 ≤ t ≤ 1, dan W = ∫₀¹ F(r(t)) · r′(t) dt.</p>
<ol><li>Periksa turunan silang dan nyatakan apakah medan gagal uji.</li><li>Parameterisasikan ruas dengan titik awal dan arah yang tepat.</li><li>Substitusikan r(t) ke F, hitung hasil kali titik dengan r′(t), lalu integralkan pada [0,1].</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> F = ⟨−y,x⟩ memiliki ∂P/∂y = −1 dan ∂Q/∂x = 1, sehingga tidak konservatif pada ℝ². Pada ruas dari (0,0) ke (1,0), r(t) = ⟨t,0⟩, r′(t) = ⟨1,0⟩, dan F(r(t)) = ⟨0,t⟩. Maka W = ∫₀¹ ⟨0,t⟩ · ⟨1,0⟩ dt = 0. <strong>Latihan.</strong> Hitung kerja F = ⟨x² − y,y² − x⟩ pada ruas dari (0,0) ke (1,0), lalu periksa turunan silangnya.</p>
<h4>Batas Cakupan</h4><p>Contoh menggunakan medan halus pada seluruh ℝ². Domain berlubang, singularitas, dan ketergantungan kerja pada lintasan dibahas pada bab tersendiri.</p>
<h4>Keterkaitan</h4><p>Menggunakan uji Subbab A dan menjadi pembanding Subbab B. Hubungan curl dengan sifat konservatif dibahas dalam <em>Marsden &amp; Tromba, Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap kerja nol pada satu ruas berarti medan konservatif. Satu nilai kerja pada satu lintasan tidak menggantikan pengujian medan atau pemeriksaan semua lintasan tertutup.</p>
</details>
<details>
<summary><h3>D. Latihan potensial tiga peubah dan verifikasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencari φ(x,y,z), menentukan fungsi tambahan dari variabel tersisa, dan membedakan uji curl dari verifikasi langsung.</p>
<h4>Poin bahasan</h4><ul><li>Integrasi komponen pertama terhadap x.</li><li>Penentuan fungsi tambahan dengan komponen y dan z.</li><li>Verifikasi tiga turunan parsial dan kondisi curl.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ³ terbuka, terhubung, dan terhubung sederhana, medan F = ⟨P,Q,R⟩ berkelas C¹ konservatif jika F = ∇φ. Syarat perlu ialah ∇ × F = 0, yakni ∂R/∂y = ∂Q/∂z, ∂P/∂z = ∂R/∂x, dan ∂Q/∂x = ∂P/∂y. Pada domain tersebut, kondisi ini juga cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Gradien potensial ialah ∇φ = ⟨φₓ,φᵧ,φ_z⟩ = ⟨P,Q,R⟩.</p>
<ol><li>Integralkan P terhadap x; tulis φ = ∫P dx + g(y,z).</li><li>Samakan φᵧ dengan Q untuk menentukan bagian g yang bergantung pada y.</li><li>Gunakan φ_z = R untuk menentukan bagian tersisa, lalu cocokkan ketiga komponen.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Ambil F = ⟨yz,xz,xy⟩ pada ℝ³. Integrasi komponen pertama memberi φ = xyz + g(y,z). Dari φᵧ = xz + gᵧ = xz, diperoleh gᵧ = 0; dari φ_z = xy + g_z = xy, diperoleh g_z = 0. Jadi φ = xyz + C dan ∇φ = ⟨yz,xz,xy⟩. <strong>Latihan.</strong> Cari potensial F = ⟨2xyz,x²z,x²y⟩ pada ℝ³ dan verifikasi dengan menghitung seluruh komponen gradiennya.</p>
<h4>Batas Cakupan</h4><p>Contoh dan latihan memakai polinom pada ℝ³. Metode ini tidak otomatis berlaku pada domain yang tidak terhubung sederhana atau medan yang bukan C¹.</p>
<h4>Keterkaitan</h4><p>Melanjutkan uji curl Subbab A dan metode potensial Bab 12, serta menyiapkan verifikasi laporan pada Subbab E. Rujukan: <em>Griffiths, Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap konstanta integrasi terhadap x hanya bilangan. Fungsi tambahan dapat bergantung pada y dan z, sehingga kedua komponen lain tetap harus digunakan.</p>
</details>
<details>
<summary><h3>E. Latihan gabungan uji, potensial, dan laporan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan kriteria konservatif, pencarian potensial, dan teorema kerja dalam laporan ringkas yang menyebut hipotesis domain serta perhitungan pendukung.</p>
<h4>Poin bahasan</h4><ul><li>Pemeriksaan domain dan curl.</li><li>Penentuan dan verifikasi potensial.</li><li>Perhitungan kerja dari titik awal ke titik akhir dan batas kesimpulan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D ⊆ ℝ³ terbuka, terhubung, dan terhubung sederhana, dengan F = ⟨P,Q,R⟩ berkelas C¹. Jika F = ∇φ, maka ∇ × F = 0; untuk medan dua dimensi, syarat silang ialah ∂P/∂y = ∂Q/∂x. Pada D tersebut, curl nol menjamin potensial dan kerja dari A ke B adalah φ(B) − φ(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan W = ∫C F · dr = φ(B) − φ(A) dan verifikasi dengan ∇φ = F.</p>
<ol><li>Tulis domain, kehalusan, dan hasil curl sebelum menguji konservativitas.</li><li>Jika medan lolos dan hipotesis terpenuhi, cari φ dan cocokkan tiap turunan parsial dengan komponen F.</li><li>Evaluasi potensial di kedua titik ujung; simpulkan nilai kerja dan alasan berlakunya teorema.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh.</strong> Pada ℝ³, F = ⟨2x,2y,2z⟩ memiliki curl nol dan potensial φ = x² + y² + z². Verifikasi memberi ∇φ = F. Dari A = (0,0,0) ke B = (1,1,1), kerja ialah φ(B) − φ(A) = 3 − 0 = 3. Laporan mencatat domain terbuka terhubung sederhana, uji lolos, potensial terverifikasi, dan kerja 3. <strong>Latihan.</strong> Susun laporan untuk F = ⟨2xy, x² + 2y, 0⟩ pada ℝ³ dari (0,0,0) ke (1,1,0); hitung curl, potensial, verifikasi, dan kerja.</p>
<h4>Batas Cakupan</h4><p>Format laporan mencakup pemeriksaan matematis dan kesimpulan integral garis. Galat numerik dan penyajian laporan ilmiah tidak termasuk.</p>
<h4>Keterkaitan</h4><p>Menyatukan Subbab A sampai D dan menghubungkan uji medan dengan aplikasi potensial pada Buku 24 serta kerja pada Buku 26 dan Buku 27. Rujukan: <em>Stewart, Clegg, &amp; Watson, Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.5.</p>
<h4>Kesalahan umum</h4><p>Menuliskan potensial dan kerja tanpa menunjukkan uji serta verifikasi. Kesimpulan juga tidak sah jika domain atau kehalusan medan tidak mendukung teorema yang digunakan.</p>
</details>
</details>
<details><summary><h2>Bab 17: Persiapan Teorema Vektor melalui Medan Konservatif</h2></summary>
<p><strong>Batas bab:</strong> Bab ini menghubungkan medan konservatif, integral lintasan, serta teorema Green dan Stokes. Pernyataan dan pembuktiannya ada di Buku 26 dan 27.</p>
<p><strong>Catatan:</strong> Periksa domain sebelum menyimpulkan curl nol menghasilkan potensial global. Pada domain berlubang, curl dapat nol tanpa medan menjadi konservatif.</p>
<details><summary><h3>A. Sifat konservatif sebagai kasus khusus teorema</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa potensial membuat integral garis bergantung hanya pada titik awal dan akhir, serta mengenali peran curl.</p>
<h4>Poin bahasan</h4><ul><li>Medan gradien dan integral garis</li><li>Curl nol sebagai kondisi lokal</li><li>Stokes pada permukaan bertepi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ³ terbuka dan terhubung, serta F = (P,Q,R) ∈ C¹(D). F konservatif jika F = ∇φ untuk suatu φ ∈ C²(D). Maka ∇ × F = 0; sebaliknya, curl nol menjamin potensial global pada domain terhubung sederhana. Di ℝ², F = (P,Q) konservatif mengharuskan ∂P/∂y = ∂Q/∂x. Kesamaan ini cukup jika domain terbuka dan terhubung sederhana serta F ∈ C¹. Untuk lintasan C dari A ke B, teorema gradien memberi ∫C F · dr = φ(B) − φ(A). Stokes menghubungkan sirkulasi di tepi permukaan dengan integral curl pada permukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus: ∫C F · dr = φ(B) − φ(A) dan ∮∂S F · dr = ∬S (∇ × F) · n dS. Langkah: (1) Pastikan lintasan dan permukaan berada dalam domain. (2) Hitung ∇ × F dan periksa ketersediaan potensial global. (3) Untuk medan konservatif, gunakan selisih potensial; untuk Stokes, cocokkan orientasi tepi dan normal.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> F = (yz,xz,xy) = ∇(xyz). Setiap lintasan dari (0,0,0) ke (1,1,1) memberi ∫C F · dr = 1 − 0 = 1. Curl-nya nol, sehingga integral pada lintasan tertutup nol. <strong>Latihan:</strong> Tentukan potensial F = (2x,2y,2z), lalu hitung integral garis dari (0,0,0) ke (1,1,1).</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan Stokes atau menguraikan orientasi permukaan secara umum. Pernyataan teorema ada di Buku 27 Bab 1.</p>
<h4>Keterkaitan</h4><p>Gunakan uji curl Bab 4 dan pembahasan potensial Bab 8. Jembatan teorema dikembangkan di Buku 27. Rujukan: Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap Stokes hanya berlaku bagi medan konservatif. Dengan keteraturan medan dan permukaan yang sesuai, Stokes berlaku umum; curl nol hanya membuat integral permukaan curl bernilai nol.</p>
</details>
<details><summary><h3>B. Potensial dan integral lintasan tertutup</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menyimpulkan integral tertutup medan konservatif bernilai nol dan memahami mengapa curl nol belum cukup pada domain yang tidak terhubung sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Integral garis pada lintasan tertutup</li><li>Hubungan Green antara sirkulasi dan curl</li><li>Pengaruh singularitas di dalam lintasan</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka dan terhubung, misalkan F = (P,Q) ∈ C¹(D). Jika F = ∇φ, maka ∂P/∂y = ∂Q/∂x dan ∇ × F = 0 dalam notasi tiga dimensi, dengan komponen tegak lurus bidang nol. Pada domain terbuka dan terhubung sederhana, kesamaan turunan itu menjamin potensial global. Pada domain berlubang, kesamaan lokal belum cukup. Jika lintasan tertutup C membatasi daerah S yang seluruhnya berada dalam domain, Green memberi ∮C P dx + Q dy = ∬S (∂Q/∂x − ∂P/∂y) dA.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus: F = ∇φ ⟹ ∮C F · dr = 0; Green: ∮∂S P dx + Q dy = ∬S (∂Q/∂x − ∂P/∂y) dA. Langkah: (1) Periksa apakah daerah yang dibatasi C memuat titik singular. (2) Hitung ∂Q/∂x − ∂P/∂y pada daerah yang sah. (3) Gunakan potensial atau Green hanya jika domain dan batas memenuhi syarat.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = (2x,2y) pada lingkaran satuan, ∂Q/∂x − ∂P/∂y = 0, sehingga Green memberi ∮C F · dr = 0. Potensial φ = x² + y² juga bernilai 1 di kedua ujung lintasan tertutup. <strong>Latihan:</strong> Hitung ∮C (−y/(x²+y²), x/(x²+y²)) · dr untuk C lingkaran satuan berorientasi berlawanan arah jarum jam, lalu jelaskan letak singularitasnya.</p>
<h4>Batas Cakupan</h4><p>Bentuk Green untuk daerah berlubang tidak dibahas terperinci; lihat Buku 26 Bab 6.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan Subbab A dan mengantar ke Green di Buku 26. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Green pada daerah yang memuat singularitas. Titik singular di dalam kurva menggagalkan syarat keteraturan di seluruh daerah, meskipun curl nol di setiap titik domain medan.</p>
</details>
<details><summary><h3>C. Peta pemakaian potensial pada buku berikutnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memilih metode sesuai soal: selisih potensial untuk kerja, pemeriksaan domain untuk sirkulasi, atau teorema integral untuk hubungan garis dan permukaan.</p>
<h4>Poin bahasan</h4><ul><li>Perhitungan kerja melalui potensial</li><li>Pengujian sirkulasi dan domain</li><li>Pemilihan Green atau Stokes</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F ∈ C¹(D) konservatif jika F = ∇φ. Di ℝ², ∂P/∂y = ∂Q/∂x cukup jika D terhubung sederhana; di ℝ³, ∇ × F = 0 cukup pada domain terhubung sederhana. Jika potensial global tersedia, kerja sepanjang C dari A ke B ialah φ(B) − φ(A). Untuk soal yang melibatkan batas daerah atau permukaan, Green atau Stokes menghubungkan integral batas dengan integral di bagian dalam.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus: W = ∫C F · dr = φ(B) − φ(A); Green: ∮∂S F · dr = ∬S curl₂(F) dA; Stokes: ∮∂S F · dr = ∬S (∇ × F) · n dS. Langkah: (1) Kenali apakah yang diminta kerja terbuka, sirkulasi tertutup, atau fluks batas. (2) Untuk kerja, uji potensial dan catat kedua titik ujung. (3) Untuk integral batas, pilih teorema yang sesuai serta periksa domain dan orientasi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = (2x,2y), A = (0,0), B = (1,2), dan φ = x² + y², kerja pada lintasan apa pun ialah φ(B) − φ(A) = 1 + 4 = 5. <strong>Latihan:</strong> Untuk F = (−y,x,0), tentukan apakah integral pada lingkaran satuan di bidang xy lebih tepat diuji dengan potensial atau dihitung sebagai sirkulasi, lalu hitung nilainya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya memetakan metode. Potensial vektor, teorema divergensi, dan pembuktian teorema integral tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Hubungkan metode potensial pada Buku 25 dengan Green di Buku 26 dan Stokes di Buku 27. Buku 24 menyediakan prasyarat integral garis. Rujukan: Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Memilih metode hanya karena integral tampak rumit. Periksa jenis objek, domain, dan syarat teorema; potensial menyederhanakan kerja, tetapi tidak menghilangkan pemeriksaan singularitas.</p>
</details>
<details><summary><h3>D. Kesalahan yang harus dihindari saat melanjutkan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan kondisi lokal dari potensial global serta menguji klaim integral tertutup dengan memeriksa domain dan singularitas.</p>
<h4>Poin bahasan</h4><ul><li>Peran keterhubungan sederhana</li><li>Potensial lokal dan global</li><li>Sirkulasi medan pada bidang berlubang</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk F ∈ C¹(D), D ⊆ ℝ² atau ℝ³ terbuka dan terhubung, F = ∇φ mengakibatkan ∂P/∂y = ∂Q/∂x di dua dimensi dan ∇ × F = 0 di tiga dimensi. Kebalikannya perlu diperiksa: curl nol menjamin potensial global pada domain terhubung sederhana, bukan setiap domain terhubung. Pada domain berlubang, potensial dapat gagal menjadi fungsi bernilai tunggal meskipun syarat curl lokal terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh kunci: F = (−y/(x²+y²), x/(x²+y²)) memiliki curl₂(F) = ∂Q/∂x − ∂P/∂y = 0 untuk (x,y) ≠ (0,0), tetapi ∮C F · dr = 2π pada lingkaran satuan berorientasi positif. Langkah: (1) Tandai titik yang tidak termasuk domain. (2) Periksa apakah kurva mengelilingi lubang atau singularitas. (3) Hitung integral langsung atau gunakan teorema hanya pada daerah yang memenuhi syarat.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Parametrisasikan C(t) = (cos t,sin t), 0 ≤ t ≤ 2π. Sepanjang C, F(C(t)) = (−sin t,cos t) dan C′(t) = (−sin t,cos t), sehingga F · C′ = 1. Maka ∮C F · dr = ∫₀²π 1 dt = 2π. Tidak ada potensial global pada bidang berlubang tersebut. <strong>Latihan:</strong> Hitung sirkulasi medan yang sama pada lingkaran berjari-jari 3 dan jelaskan mengapa hasilnya tidak nol.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemilihan potongan domain untuk membangun potensial lokal atau penyambungan beberapa potensial.</p>
<h4>Keterkaitan</h4><p>Gunakan Subbab B dan uji konservatif Bab 11 sebelum menerapkan Green pada Buku 26. Rujukan: Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan potensial global dari curl nol tanpa memeriksa topologi domain. Lingkaran yang mengelilingi singularitas tidak membatasi daerah bebas singularitas.</p>
</details>
<details><summary><h3>E. Kasus batas: teorema yang tetap berlaku tanpa potensial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan bahwa teorema vektor tertentu berlaku tanpa asumsi medan konservatif dan menentukan kapan potensial hanya menyederhanakan perhitungan.</p>
<h4>Poin bahasan</h4><ul><li>Syarat keteraturan medan pada teorema integral</li><li>Potensial bukan prasyarat umum</li><li>Contoh fluks melalui permukaan tertutup</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ³ terbuka dan terhubung serta F ∈ C¹(D), F konservatif jika F = ∇φ, sehingga ∇ × F = 0. Di dua dimensi, F = (P,Q) konservatif mengakibatkan ∂P/∂y = ∂Q/∂x. Syarat cukup bagi kedua kebalikan memerlukan domain terhubung sederhana. Teorema divergensi tidak mensyaratkan F = ∇φ, melainkan keteraturan yang sesuai pada daerah dan batasnya. Divergensi ∇ · F mengendalikan fluks, sedangkan curl menguji sifat konservatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus divergensi: ∬∂V F · n dS = ∭V ∇ · F dV. Langkah: (1) Tentukan apakah yang dicari fluks, sirkulasi, atau kerja. (2) Periksa batas dan keteraturan medan sesuai teorema, tanpa menambahkan syarat konservatif yang tidak diperlukan. (3) Gunakan potensial hanya jika F = ∇φ terbukti dan menyederhanakan integral.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = (x,y,z) pada bola satuan, ∇ · F = 3. Teorema divergensi memberi fluks keluar = ∭V 3 dV = 3 · 4π/3 = 4π. Medan ini kebetulan konservatif, tetapi teorema divergensi tidak mensyaratkannya. <strong>Latihan:</strong> Untuk F = (−y,x,0) pada cakram satuan di bidang xy, hitung sirkulasi batas dan gunakan Green untuk memeriksa hasilnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menyatakan atau membuktikan teorema divergensi; lihat Buku 28 Bab 1. Fokusnya membedakan syarat teorema dari syarat konservatif.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum A sampai D dan menyiapkan peralihan ke teorema integral di Buku 26 dan 27. Rujukan: Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Menuntut curl nol atau potensial skalar sebelum memakai teorema fluks. Periksa syarat sesuai objek yang dihitung; fluks dan sirkulasi melibatkan operator serta hipotesis berbeda.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Studi Kasus: Menghitung Potensial dan Kerja pada Model Fisika</h2></summary>
<p><strong>Batas bab:</strong> Membahas medan gaya bidang berkomponen polinomial, uji konservatif, potensial, kerja sepanjang lintasan, dan energi potensial dengan acuan tertentu. Konvensi: kerja gaya = perubahan potensial gaya; energi potensial U = −φ + C.</p>
<p><strong>Catatan:</strong> Tiap kasus menyatakan model dan domain. Kesamaan turunan silang adalah uji lokal; untuk menyimpulkan konservativitas, domain harus terhubung sederhana. Verifikasi hasil dengan menghitung ulang gradien potensial.</p>
<details>
<summary><h3>A. Membaca model gaya kasus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah soal menjadi data matematis lengkap: titik awal dan akhir, acuan energi, serta konvensi tanda.</p>
<h4>Poin bahasan</h4><ul><li>Medan F = ⟨P,Q⟩ dan domain D.</li><li>Titik acuan r₀ dan nilai U(r₀).</li><li>Perbedaan potensial gaya φ dan energi potensial U.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil D ⊆ ℝ² terbuka, terhubung, dan terhubung sederhana, serta F = ⟨P,Q⟩ ∈ C¹(D). F konservatif jika F = ∇φ. Uji perlu: ∂P/∂y = ∂Q/∂x; padanannya di tiga dimensi ialah ∇ × F = 0. Jika syarat domain dan uji mencukupi, φ ada pada D. Energi potensial didefinisikan U = −φ + C.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Wₐ→ᵦ = ∫ᵣₐᵣᵦ F · dr = φ(B) − φ(A) dan U(B) − U(A) = −Wₐ→ᵦ.</p>
<ol><li>Catat P(x,y), Q(x,y), dan D.</li><li>Catat A, B, serta nilai U di titik acuan.</li><li>Tentukan apakah yang diminta φ, W, U, atau beberapa besaran.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = ⟨3x², 2y⟩ pada ℝ², A = (0,0), B = (1,2), dan U(A) = 0, catat P = 3x², Q = 2y, domain ℝ², serta permintaan kerja dan energi potensial di B.</p>
<p><strong>Latihan:</strong> Untuk F = ⟨2x,4y⟩ pada ℝ², A = (0,0), B = (2,1), dan U(A) = 3, tuliskan P, Q, domain, besaran yang diminta, serta konvensi tanda kerja dan energi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menata data model tetap; gaya bergantung waktu dan kondisi awal gerak tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan uji medan pada Subbab B dan mengingatkan hubungan kerja pada Buku 24. Lihat Stewart, Clegg, &amp; Watson <em>Calculus: Early Transcendentals</em> ed. 9 Cengage Learning (2021) §16.3.</p>
<h4>Kesalahan umum</h4><p>Menyamakan φ dan U tanpa memperhatikan tanda. Untuk gaya konservatif, W = Δφ, sedangkan ΔU = −W.</p>
</details>
<details>
<summary><h3>B. Menguji sifat konservatif gaya kasus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung turunan parsial, memeriksa domain, dan menentukan apakah pencarian potensial dapat dilanjutkan.</p>
<h4>Poin bahasan</h4><ul><li>Kesamaan turunan silang untuk F = ⟨P,Q⟩.</li><li>Peran domain terhubung sederhana.</li><li>Syarat perlu dan kesimpulan cukup.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan D ⊆ ℝ² terbuka, terhubung, dan terhubung sederhana, serta F = ⟨P,Q⟩ ∈ C¹(D). Jika F = ∇φ, maka ∂P/∂y = ∂Q/∂x. Sebaliknya, kesamaan ini menjamin potensial pada domain terhubung sederhana. Di ℝ³, padanannya untuk medan C¹ pada domain yang sesuai ialah ∇ × F = 0; syarat domain tetap harus diperiksa.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk F = ⟨P,Q⟩, hitung Pᵧ dan Qₓ, lalu bandingkan Pᵧ = Qₓ.</p>
<ol><li>Turunkan P terhadap y dan Q terhadap x secara terpisah.</li><li>Bandingkan sebagai fungsi pada seluruh D, bukan hanya satu titik.</li><li>Jika tidak sama, F bukan gradien. Jika sama, periksa topologi D sebelum menyimpulkan konservatif.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = ⟨3x², 2y⟩ pada ℝ², Pᵧ = 0 dan Qₓ = 0. Karena ℝ² terbuka, terhubung, dan terhubung sederhana, medan konservatif.</p>
<p><strong>Latihan:</strong> Uji F = ⟨3x², 2y + x⟩ pada ℝ². Hitung kedua turunan silang dan nyatakan apakah potensial dapat ada.</p>
<h4>Batas Cakupan</h4><p>Contoh memakai medan bidang pada domain sederhana. Uji turunan silang tidak boleh mengabaikan lubang atau singularitas domain.</p>
<h4>Keterkaitan</h4><p>Hasil uji menjadi prasyarat Subbab C dan melanjutkan kajian medan pada Buku 26. Lihat Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.3.</p>
<h4>Kesalahan umum</h4><p>Menyatakan medan konservatif dari kesamaan turunan silang tanpa memeriksa domain, atau membandingkan turunan hanya di satu titik.</p>
</details>
<details>
<summary><h3>C. Mencari potensial kasus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengintegralkan komponen medan, menentukan fungsi variabel tersisa, dan memeriksa hasil dengan gradien.</p>
<h4>Poin bahasan</h4><ul><li>Integrasi P terhadap x.</li><li>Fungsi tambahan h(y) dari Q.</li><li>Konstanta potensial dan acuan energi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada D ⊆ ℝ² terbuka, terhubung, dan terhubung sederhana, misalkan F = ⟨P,Q⟩ ∈ C¹(D). Medan konservatif memenuhi F = ∇φ = ⟨φₓ,φᵧ⟩. Kesamaan ∂P/∂y = ∂Q/∂x menjamin potensial pada domain tersebut; notasi curl di tiga dimensi ialah ∇ × F = 0. Potensial unik hingga konstanta aditif, sedangkan U = −φ + C.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika φₓ = P, maka φ(x,y) = ∫P(x,y) dx + h(y); cocokkan kemudian φᵧ = Q.</p>
<ol><li>Integralkan P terhadap x dengan y konstan, lalu tambahkan h(y).</li><li>Turunkan hasil terhadap y dan samakan dengan Q untuk memperoleh h′(y).</li><li>Integralkan h′, lalu verifikasi φₓ = P dan φᵧ = Q.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk F = ⟨3x²,2y⟩, φ = ∫3x² dx + h(y) = x³ + h(y). Karena φᵧ = h′(y) = 2y, diperoleh h(y) = y² + C. Pilih φ(0,0) = 0, sehingga φ = x³ + y².</p>
<p><strong>Latihan:</strong> Cari φ untuk F = ⟨2x,4y⟩ dengan φ(1,0) = 0. Verifikasi dengan menghitung kedua turunan parsial.</p>
<h4>Batas Cakupan</h4><p>Integrasi komponen ditujukan pada medan bidang polinomial yang lulus uji konservatif di domain terkait.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai hasil Subbab B dan menjadi dasar Subbab D. Lihat Marsden &amp; Tromba <em>Vector Calculus</em> ed. 6 W.H. Freeman (2012) §8.3.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan h(y) setelah mengintegralkan P terhadap x. Ini dapat menghapus bagian potensial yang turunannya terhadap x nol.</p>
</details>
<details>
<summary><h3>D. Menghitung kerja dan energi potensial kasus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kerja tanpa parametrik lintasan, menentukan konstanta energi dari acuan, dan membedakan perubahan kerja dari perubahan energi potensial.</p>
<h4>Poin bahasan</h4><ul><li>Kerja sebagai perubahan potensial gaya.</li><li>Energi U = −φ + C.</li><li>Kerja medan konservatif tidak bergantung lintasan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk D ⊆ ℝ² terbuka, terhubung, dan terhubung sederhana, F = ⟨P,Q⟩ ∈ C¹(D) konservatif jika F = ∇φ. Uji bidang ialah ∂P/∂y = ∂Q/∂x; di ℝ³ kondisi curl ditulis ∇ × F = 0 dengan syarat domain memadai. Untuk lintasan A ke B, W = φ(B) − φ(A), sedangkan U(B) − U(A) = −W.</p>
<h4>Rumus &amp; prosedur</h4><p>Wₐ→ᵦ = φ(B) − φ(A), dan U(r) = U(r₀) − [φ(r) − φ(r₀)].</p>
<ol><li>Evaluasi φ di A dan B, lalu hitung φ(B) − φ(A).</li><li>Gunakan U(r₀) untuk menentukan konstanta energi.</li><li>Periksa tanda: kerja positif berarti energi potensial berkurang sebesar kerja itu.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk φ = x³ + y², A = (0,0), B = (1,2), W = φ(1,2) − φ(0,0) = (1 + 4) − 0 = 5. Jika U(A) = 0, maka U(B) = U(A) − W = −5.</p>
<p><strong>Latihan:</strong> Gunakan φ = x³ + y² untuk menghitung kerja dari (0,0) ke (2,1), lalu tentukan U(2,1) jika U(0,0) = 7.</p>
<h4>Batas Cakupan</h4><p>Perhitungan terbatas pada kerja medan konservatif dan energi potensial relatif terhadap satu acuan; perubahan energi kinetik tidak dihitung.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai φ dari Subbab C dan menghubungkan integral garis dengan kerja pada Buku 24. Lihat Griffiths <em>Introduction to Electrodynamics</em> ed. 4 Pearson (2013) §2.3.</p>
<h4>Kesalahan umum</h4><p>Menulis W = U(B) − U(A). Dengan U = −φ + C, hubungan yang benar ialah W = −ΔU.</p>
</details>
<details>
<summary><h3>E. Laporan analisis kasus gaya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun laporan ringkas dengan domain eksplisit, hasil konsisten, dan verifikasi gradien.</p>
<h4>Poin bahasan</h4><ul><li>Data medan, domain, dan acuan.</li><li>Uji turunan silang dan batas kesimpulannya.</li><li>Potensial, kerja, energi, dan verifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nyatakan D ⊆ ℝ² terbuka, terhubung, dan terhubung sederhana serta F = ⟨P,Q⟩ ∈ C¹(D). Potensial φ memenuhi F = ∇φ. Catat uji ∂P/∂y = ∂Q/∂x; untuk medan ℝ³, tulis ∇ × F = 0 dan jelaskan syarat domain. Energi U = −φ + C dan kerja Wₐ→ᵦ = φ(B) − φ(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Laporan minimal memuat F, D, Pᵧ dan Qₓ, φ, W = φ(B) − φ(A), serta U(B) = U(A) − W.</p>
<ol><li>Tulis model, domain, titik, dan nilai energi acuan.</li><li>Sajikan uji turunan silang dan alasan domain mendukung kesimpulan.</li><li>Laporkan φ, kerja, dan energi, lalu buktikan ∇φ = F.</li></ol>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ambil F = ⟨3x²,2y⟩ pada D = ℝ², A = (0,0), B = (1,2), dan U(A) = 0. Uji memberi Pᵧ = Qₓ = 0; φ = x³ + y², sebab ∇φ = ⟨3x²,2y⟩. Maka W = φ(B) − φ(A) = 5 dan U(B) = −5.</p>
<p><strong>Latihan:</strong> Susun laporan tiga langkah untuk F = ⟨2x,4y⟩ pada ℝ², dari A = (0,0) ke B = (2,1), dengan U(A) = 3. Sertakan uji, φ yang memenuhi φ(A) = 0, kerja, U(B), dan verifikasi gradien.</p>
<h4>Batas Cakupan</h4><p>Format ini merangkum kasus medan bidang polinomial; pemodelan eksperimental dan galat pengukuran tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Merangkum Subbab A sampai D dan mengantar penerapan lebih lanjut pada Buku 27. Lihat Strang &amp; Herman <em>Calculus Volume 3</em> OpenStax (2016) §6.5.</p>
<h4>Kesalahan umum</h4><p>Mencantumkan kerja tanpa titik awal, acuan energi, atau verifikasi gradien. Tanpa ketiganya, hasil sulit diperiksa dan tanda energi mudah tertukar.</p>
</details>
</details>
