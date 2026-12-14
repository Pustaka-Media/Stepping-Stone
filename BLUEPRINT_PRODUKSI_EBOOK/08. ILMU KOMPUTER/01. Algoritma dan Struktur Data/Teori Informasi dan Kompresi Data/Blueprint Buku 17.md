<h1>Entropi: Shannon dan Informasi</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Entropi Shannon (information, entropy, conditional entropy, chain rule, mutual information, KL divergence); aplikasi (kompresi, komunikasi). TIDAK membahas coding (dibahas di Buku 18)</p>

<details>
<summary><h2>Bab 1: Peta Konsep dan Fondasi Probabilitas Teori Informasi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan ruang lingkup teori informasi Shannon—dari pengukuran ketidakpastian hingga batas kompresi dan kapasitas kanal—serta menyegarkan fondasi probabilitas diskret yang menjadi tulang punggung seluruh buku.</p>
<details>
<summary><h3>A. Kelahiran Teori Informasi Shannon (1948) dan Pemisahan Makna vs Sinyal</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kelahiran Teori Informasi Shannon (1948) dan Pemisahan Makna vs Sinyal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan revolusi konseptual Claude Shannon yang memisahkan aspek semantik pesan dari problem rekayasa transmisi simbol serta memetakan alur buku ini.</p>
<h4>Poin bahasan</h4>
<ul><li>Makalah monumental A Mathematical Theory of Communication (1948) dan model sumber-kanal-penerima</li><li>Mengapa teori informasi sengaja mengabaikan arti (semantik) pesan dan fokus pada probabilitas kemunculan simbol</li><li>Dua masalah fundamental: kompresi sumber (batas entropi) dan komunikasi andal di kanal berderau (kapasitas kanal)</li><li>Posisi Buku 17 sebagai fondasi matematis sebelum merancang algoritma pengkodean di Buku 18</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Sumber Informasi</strong> memodelkan penghasil simbol acak `X` dari alfabet hingga `𝒳`; <strong>Laju Sumber</strong> mengukur rata-rata bit informasi yang dihasilkan per simbol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model sistem komunikasi Shannon terdiri atas 5 blok berurutan: `Sumber → Enkoder → Kanal (+ Derau) → Dekoder → Tujuan`. Fokus Buku 17 adalah mengukur batas matematis di blok Sumber dan Kanal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah stasiun cuaca mengirim 1 dari 4 status (`Cerah`, `Berawan`, `Hujan`, `Badai`). Meski kata `Badai` lebih genting bagi manusia daripada `Cerah`, secara teori informasi jika keduanya muncul dengan peluang masing-masing `0,05` dan `0,60`, maka `Badai` mengandung informasi lebih besar semata-mata karena lebih jarang terjadi (`-log₂ 0,05 ≈ 4,32 bit` vs `-log₂ 0,60 ≈ 0,74 bit`). Latihan: Sebutkan 2 kasus di mana pesan bernilai bisnis tinggi justru berentropi sangat rendah karena selalu sama setiap hari.</p>
<h4>Batas Cakupan</h4>
<p>Membahas model konseptual dan peta buku. Tidak membahas desain sirkuit modulasi fisik maupun konstruksi kode Huffman/LZ (Buku 18).</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta jalan seluruh Bab 2–18 dan jembatan menuju Buku 18; rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian I; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §1.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap entropi mengukur "kegunaan" atau "nilai kebenaran" isi pesan; teori informasi hanya mengukur ketidakpastian statistik kemunculan simbol.</p>
</details>
<details>
<summary><h3>B. Peubah Acak Diskret, Fungsi Massa Probabilitas (PMF), dan Dukungan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Peubah Acak Diskret, Fungsi Massa Probabilitas (PMF), dan Dukungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi aksioma distribusi probabilitas diskret dan mengidentifikasi himpunan dukungan (support) sebelum menghitung besaran informasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi peubah acak diskret `X` dengan alfabet `𝒳` dan fungsi massa probabilitas `p(x) = P(X = x)`</li><li>Syarat validitas PMF: `p(x) ≥ 0` untuk semua `x ∈ 𝒳` dan `Σ_{x ∈ 𝒳} p(x) = 1`</li><li>Konsep dukungan (support): `supp(X) = {x ∈ 𝒳 : p(x) &gt; 0}` dan perlakuan simbol berpeluang nol</li><li>Distribusi seragam (uniform), Bernoulli(`p`), dan Kategorikal sebagai blok penyusun contoh</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>PMF</strong> `p(x)` memetakan setiap simbol `x ∈ 𝒳` ke peluang `[0, 1]`; <strong>Dukungan</strong> `supp(X)` adalah himpunan bagian simbol yang benar-benar mungkin muncul (`p(x) &gt; 0`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji non-negativitas setiap elemen `p(x) ≥ 0`. 2) Uji normalisasi `Σ p(x) = 1`. 3) Saring elemen bernilai `0` ke luar himpunan dukungan saat mengevaluasi rasio atau logaritma.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui alfabet `𝒳 = {A, B, C, D}` dengan peluang `[0,5; 0,25; 0,25; 0]`. Total peluang `0,5 + 0,25 + 0,25 + 0 = 1,0` (valid), dengan `|𝒳| = 4` namun ukuran dukungan `|supp(X)| = 3` karena `D` tidak pernah muncul. Latihan: Periksa apakah distribusi `[0,4; 0,35; 0,30]` valid; jika tidak, normalisasikan agar berjumlah `1`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada ruang sampel diskret hingga/terbilang; peubah acak kontinu ditunda hingga Bab 16 (Entropi Diferensial).</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat mutlak untuk Bab 2–15; rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.1; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung batas maksimum entropi memakai `log₂ |𝒳|` padahal beberapa simbol memiliki `p(x) = 0`, atau lupa menormalisasi tabel frekuensi menjadi PMF.</p>
</details>
<details>
<summary><h3>C. Ekspektasi Matematis dan Hukum Logaritma Biner</h3></summary>
<p><strong>Catatan:</strong> Fokus: Ekspektasi Matematis dan Hukum Logaritma Biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung nilai harapan fungsi dari peubah acak serta mengonversi nilai logaritma basis `2`, `e`, dan `10` secara cepat dan tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus ekspektasi `E[g(X)] = Σ_{x ∈ 𝒳} p(x) g(x)` sebagai rata-rata tertimbang</li><li>Linearitas ekspektasi `E[aX + bY] = aE[X] + bE[Y]` (berlaku bahkan jika `X` dan `Y` bergantung)</li><li>Identitas logaritma biner: `log₂(a·b)`, `log₂(a/b)`, dan perubahan basis `log_b(x) = log₂(x) / log₂(b)`</li><li>Nilai patokan hafalan: `log₂(2) = 1`, `log₂(3) ≈ 1,585`, `log₂(5) ≈ 2,322`, `log₂(10) ≈ 3,322`, `ln(2) ≈ 0,693`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Ekspektasi</strong> `E[g(X)]` adalah rata-rata jangka panjang fungsi `g(X)` atas distribusi `p(x)`; dalam teori informasi, `g(x) = -log₂ p(x)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengubah basis dari logaritma natural `ln` ke basis `2`: `log₂(x) = ln(x) / ln(2) ≈ 1,4427 · ln(x)`. Untuk basis `10`: `log₂(x) ≈ 3,3219 · log₁₀(x)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung `E[g(X)]` untuk `p = [0,5; 0,25; 0,25]` dan `g(x) = -log₂ p(x)`: nilai `g` berturut-turut `1`, `2`, dan `2`, sehingga `E[g(X)] = 0,5(1) + 0,25(2) + 0,25(2) = 0,5 + 0,5 + 0,5 = 1,5`. Jika dihitung memakai `ln`, hasilnya `1,5 × 0,6931 ≈ 1,0397 nat`. Latihan: Hitung `log₂(12)` hanya dari `log₂(3) ≈ 1,585` dan sifat perkalian logaritma.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada manipulasi ekspektasi diskret dan logaritma; belum membahas ketaksamaan konveksitas Jensen (Bab 4).</p>
<h4>Keterkaitan</h4>
<p>Melayani seluruh perhitungan di Bab 2–17; rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.2; Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.1–§2.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `E[log₂ X] = log₂(E[X])` (keliru karena logaritma adalah fungsi cekung, bukan linear) atau mencampuradukkan `ln` dan `log₂` dalam satu rumus.</p>
</details>
<details>
<summary><h3>D. Distribusi Gabungan, Marginal, dan Bersyarat sebagai Dasar Relasi Informasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Distribusi Gabungan, Marginal, dan Bersyarat sebagai Dasar Relasi Informasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan distribusi marginal dan distribusi bersyarat dari tabel distribusi gabungan `p(x, y)` serta menguji independensi dua peubah.</p>
<h4>Poin bahasan</h4>
<ul><li>Tabel distribusi gabungan `p(x, y) = P(X = x, Y = y)` dan syarat jumlah total = 1</li><li>Marginalisasi: `p(x) = Σ_y p(x, y)` dan `p(y) = Σ_x p(x, y)`</li><li>Distribusi bersyarat: `p(y | x) = p(x, y) / p(x)` (terdefinisi bila `p(x) &gt; 0`)</li><li>Uji independensi: `X ⊥ Y` jika dan hanya jika `p(x, y) = p(x)p(y)` untuk semua `(x, y)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Distribusi Gabungan</strong> `p(x, y)` merekam peluang kemunculan serentak pasangan `(x, y)`; <strong>Distribusi Bersyarat</strong> `p(y | x)` memperbarui peluang `Y` setelah nilai `x` diamati.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jumlahkan baris untuk memperoleh `p(x)` dan kolom untuk `p(y)`. 2) Bagi sel `(x, y)` dengan `p(x)` untuk memperoleh `p(y | x)`. 3) Bandingkan `p(x, y)` dengan `p(x)p(y)` untuk menguji independensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan tabel `2×2` untuk `(X, Y)` memiliki `p(0,0) = 0,4`, `p(0,1) = 0,1`, `p(1,0) = 0,1`, `p(1,1) = 0,4`. Marginalnya `p(X=0) = 0,5`, `p(X=1) = 0,5`, `p(Y=0) = 0,5`, `p(Y=1) = 0,5`. Karena `p(0,0) = 0,4 ≠ p(X=0)p(Y=0) = 0,25`, `X` dan `Y` bergantung. Peluang bersyarat `p(Y=0 | X=0) = 0,4 / 0,5 = 0,8`. Latihan: Hitung `p(X=1 | Y=0)` dari tabel yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas dua peubah diskret; perluasan aturan rantai ke banyak peubah dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi langsung Bab 5 (Entropi Gabungan), Bab 6 (Entropi Bersyarat), dan Bab 8 (Mutual Information); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.2; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Membagi `p(x, y)` dengan `p(y)` saat hendak menghitung `p(y | x)` (terbalik penyebut) atau menyimpulkan independensi hanya dari satu sel tabel yang kebetulan cocok.</p>
</details>
<details>
<summary><h3>E. Pemisahan Tegas: Ukuran Informasi (Buku 17) vs Konstruksi Kode (Buku 18)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pemisahan Tegas: Ukuran Informasi (Buku 17) vs Konstruksi Kode (Buku 18).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan besaran batas teoretis (entropi, divergensi, kapasitas) dari algoritma konstruksi kode bit (Huffman, Arithmetic, LZ) agar cakupan belajar tidak tumpang tindih.</p>
<h4>Poin bahasan</h4>
<ul><li>Entropi `H(X)` menjawab "berapa bit rata-rata minimum secara teoretis?", bukan "apa string biner untuk simbol A?"</li><li>Kompresi nirkehilangan mustahil menembus batas bawah `H(X)` per simbol pada sumber i.i.d.</li><li>Peran buku ini: membangun intuisi, pembuktian ketaksamaan informasi, dan analisis batas kinerja</li><li>Peta sambungan ke Buku 18 (implementasi kode prefix optimal untuk mendekati batas entropi)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Batas Entropi</strong> adalah batas bawah teoretis panjang kode rata-rata per simbol; <strong>Kode Prefix</strong> (Buku 18) adalah mekanisme algoritmis untuk mencapai atau mendekati batas tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada evaluasi sistem kompresi, bandingkan selalu laju bit tercapai `L` (dari Buku 18) dengan entropi sumber `H(X)` (dari Buku 17): selisih `L - H(X) ≥ 0` disebut redundansi kode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sumber memiliki 3 simbol berpeluang `[0,7; 0,2; 0,1]`, entropi Shannon-nya adalah `H(X) = -(0,7 log₂ 0,7 + 0,2 log₂ 0,2 + 0,1 log₂ 0,1) ≈ 0,360 + 0,464 + 0,332 = 1,156 bit/simbol`. Angka `1,156` bukan panjang kode konkret melainkan batas bawah absolut rata-rata panjang kode per simbol. Latihan: Jika kompresor menghasilkan rata-rata `1,30 bit/simbol`, hitung persentase celah efisiensi di atas entropi.</p>
<h4>Batas Cakupan</h4>
<p>Menegaskan batas antara teori ukuran informasi (Buku 17) dan teknik pengkodean (Buku 18); tidak membahas pohon Huffman atau interval Arithmetic Coding.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 14 (Teorema Pengkodean Sumber) dan Bab 18 (Jembatan ke Buku 18); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.1–§5.4; Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira entropi `1,156 bit` berarti setiap simbol dikodekan menjadi `1,156` bit secara harfiah, padahal panjang kode simbol tunggal harus berupa bilangan bulat bit (kecuali pada stream/block coding).</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Ukuran Informasi Diri (Self-Information / Surprisal)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ukuran dasar informasi dari satu kejadian tunggal sebelum dirata-ratakan menjadi entropi, lengkap dengan aksioma logaritmik, satuan pengukuran, dan interpretasi keterkejutan.</p>
<details>
<summary><h3>A. Aksioma Ukuran Informasi Kejadian Tunggal</h3></summary>
<p><strong>Catatan:</strong> Fokus: Aksioma Ukuran Informasi Kejadian Tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan mengapa fungsi logaritma negatif menjadi satu-satunya fungsi kontinu yang memenuhi sifat aditif dan monotonik bagi ukuran informasi kejadian.</p>
<h4>Poin bahasan</h4>
<ul><li>Empat sifat wajib fungsi informasi `I(p)`: terdefinisi di `(0, 1]`, monoton turun terhadap `p`, kontinu, dan `I(1) = 0`</li><li>Aksioma aditivitas untuk dua kejadian independen: `I(p₁ · p₂) = I(p₁) + I(p₂)`</li><li>Penurunan unik: hanya `I(p) = -k log_b(p)` dengan `k &gt; 0` yang memenuhi persamaan fungsional Cauchy</li><li>Makna intuitif: kejadian pasti (`p = 1`) memberi `0` informasi; kejadian langka memberi keterkejutan tinggi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Self-Information (Surprisal)</strong> suatu kejadian `x` berpeluang `p(x) &gt; 0` didefinisikan sebagai `I(x) = -log_b p(x) = log_b(1 / p(x))`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan `p(x) &gt; 0`. 2) Ambil kebalikan peluang `1 / p(x)`. 3) Terapkan logaritma basis `b` sesuai satuan yang diinginkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengapa `I(p) = 1 - p` gagal? Uji dua koin adil independen (`p₁ = 0,5`, `p₂ = 0,5`, gabungan `p₁·p₂ = 0,25`). Dengan fungsi linear `1 - p`, `I(0,5) + I(0,5) = 0,5 + 0,5 = 1,0`, sedangkan `I(0,25) = 0,75 ≠ 1,0` (melanggar aditivitas). Dengan `-log₂ p`, `I(0,5) + I(0,5) = 1 + 1 = 2 bit` dan `I(0,25) = -log₂(0,25) = 2 bit` (konsisten). Latihan: Buktikan bahwa `I(p) = 1/p - 1` juga melanggar aditivitas pada `p₁ = p₂ = 0,5`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kejadian tunggal diskret; rata-rata atas seluruh distribusi dibahas di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Menjadi batu bata langsung bagi definisi Entropi Shannon (Bab 3.A); rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian I; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira informasi berbanding lurus dengan peluang, padahal semakin kecil peluang suatu kejadian, semakin besar informasi saat kejadian itu benar-benar muncul.</p>
</details>
<details>
<summary><h3>B. Satuan Informasi: Bit (Shannon), Nat, dan Hartley (Ban)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Satuan Informasi: Bit (Shannon), Nat, dan Hartley (Ban).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih dan mengonversi satuan ukuran informasi antara bit (basis 2), nat (basis e), dan hartley/ban (basis 10) sesuai konteks komputasi atau statistik.</p>
<h4>Poin bahasan</h4>
<ul><li>Basis `2` menghasilkan satuan <strong>bit</strong> (atau <em>shannon</em>): standar ilmu komputer dan komunikasi digital</li><li>Basis `e` menghasilkan satuan <strong>nat</strong> (natural unit): standar kalkulus, optimasi gradien, dan pembelajaran mesin</li><li>Basis `10` menghasilkan satuan <strong>hartley</strong> (atau <em>ban</em>/<em>dit</em>): 1 hartley = `log₂ 10 ≈ 3,3219 bit`</li><li>Faktor konversi eksak antar satuan melalui aturan perubahan basis logaritma</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>1 bit</strong> adalah informasi dari kejadian berpeluang `1/2`; <strong>1 nat</strong> adalah informasi dari kejadian berpeluang `1/e ≈ 0,3679`; <strong>1 hartley</strong> dari kejadian berpeluang `1/10`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>`I_bit = I_nat / ln(2) ≈ 1,4427 · I_nat`; sebaliknya `I_nat = I_bit · ln(2) ≈ 0,6931 · I_bit`. Untuk basis 10: `I_bit = I_hartley · log₂(10) ≈ 3,3219 · I_hartley`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah dadu 10 sisi yang adil digulirkan (`p = 0,1`). Informasi munculnya angka `7` adalah `-log₁₀(0,1) = 1 hartley`. Dalam satuan bit: `-log₂(0,1) ≈ 3,3219 bit`. Dalam satuan nat: `-ln(0,1) = ln(10) ≈ 2,3026 nat`. Perhatikan bahwa `2,3026 / 0,693147 ≈ 3,3219 bit`. Latihan: Konversikan nilai surprisal `4,5 nat` ke dalam satuan bit dan hartley.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas satuan skalar informasi; konversi pada laju bit per detik (bps) dibahas di Bab 15–16.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 1.C (hukum logaritma) dengan Bab 10 (entropi silang dalam nat pada library ML); rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.4; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan angka kerugian model dalam `nat` (misal dari PyTorch/TensorFlow) langsung dengan batas kapasitas biner dalam `bit` tanpa faktor konversi `ln(2)`.</p>
</details>
<details>
<summary><h3>C. Aditivitas Kejadian Independen vs Kejadian Bergantung</h3></summary>
<p><strong>Catatan:</strong> Fokus: Aditivitas Kejadian Independen vs Kejadian Bergantung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung informasi gabungan dua kejadian independen sebagai penjumlahan langsung dan menjelaskan mengapa penjumlahan itu gagal saat kedua kejadian berkorelasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika `P(X = x, Y = y) = p(x)p(y)`, maka `I(x, y) = I(x) + I(y)`</li><li>Jika `X` dan `Y` bergantung, `I(x, y) = I(x) + I(y | x)` dengan `I(y | x) = -log₂ p(y | x)`</li><li>Kasus korelasi positif (`p(y | x) &gt; p(y)`): melihat `x` mengurangi kejutan saat melihat `y`</li><li>Kasus inkonsistensi/kejutan bersyarat (`p(y | x) &lt; p(y)`): melihat `x` justru membuat `y` jauh lebih mengejutkan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Self-Information Gabungan</strong> adalah `I(x, y) = -log₂ p(x, y)`, sedangkan <strong>Self-Information Bersyarat</strong> adalah `I(y | x) = -log₂ p(y | x)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `p(x, y)` dari `p(x) · p(y | x)`. 2) Hitung `I(x, y) = I(x) + I(y | x)`. 3) Bandingkan `I(y | x)` dengan `I(y)` untuk melihat apakah informasi `x` mengurangi atau menambah kejutan `y`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Peluang hari hujan `p(H) = 0,2` (`I(H) ≈ 2,32 bit`) dan peluang macet total `p(M) = 0,1` (`I(M) ≈ 3,32 bit`). Jika independen, informasi `Hujan &amp; Macet` adalah `2,32 + 3,32 = 5,64 bit`. Namun di kota nyata `p(M | H) = 0,4` (`I(M | H) = -log₂ 0,4 ≈ 1,32 bit`), sehingga informasi gabungannya hanya `2,32 + 1,32 = 3,64 bit`. Sebaliknya, jika `p(Cerah &amp; Macet)` punya `p(M | Cerah) = 0,05`, maka `I(M | Cerah) = 4,32 bit &gt; I(M)`. Latihan: Hitung `I(x, y)` jika `p(x) = 0,25` dan `p(y | x) = 0,5`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada level realisasi `(x, y)` tunggal; versi rata-rata atas seluruh ruang sampel dibahas di Bab 5–7.</p>
<h4>Keterkaitan</h4>
<p>Menjadi intuisi awal sebelum Aturan Rantai Entropi (Bab 7.A) dan Pointwise Mutual Information (Bab 8); rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.4; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.2 &amp; §2.5.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan `I(x) + I(y)` secara membabi buta untuk dua peristiwa yang berkorelasi, sehingga melebih-lebihkan total informasi aktual.</p>
</details>
<details>
<summary><h3>D. Interpretasi Fisik: Jumlah Langkah Pencarian Biner dan Pertanyaan Ya/Tidak</h3></summary>
<p><strong>Catatan:</strong> Fokus: Interpretasi Fisik: Jumlah Langkah Pencarian Biner dan Pertanyaan Ya/Tidak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan nilai `I(x) = -log₂ p(x)` dengan kedalaman pohon keputusan biner optimal untuk menemukan kejadian `x`.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk `N` hasil seragam (`p = 1/N`), dibutuhkan `⌈log₂ N⌉` pertanyaan Ya/Tidak seimbang untuk menebak hasilnya</li><li>Pencarian biner membelah ruang peluang menjadi dua bagian sama besar (`0,5` dan `0,5`) pada tiap langkah</li><li>Untuk peluang diadik (`p(x) = 2⁻ᵏ`), `I(x) = k` tepat sama dengan panjang lintasan di pohon keputusan biner</li><li>Peran surprisal sebagai "anggaran bit ideal" per simbol sebelum pembulatan bilangan bulat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Peluang Diadik</strong> adalah peluang berbentuk `2⁻ᵏ` dengan `k` bilangan bulat non-negatif; pada kasus ini `I(x) = k` bit tepat tanpa pecahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan peluang atau kelompokkan himpunan agar setiap pertanyaan Ya/Tidak membagi total peluang sedekat mungkin ke `50% : 50%`, lalu hitung kedalaman daun masing-masing simbol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Terdapat 4 huruf `{A, B, C, D}` dengan peluang diadik `[1/2, 1/4, 1/8, 1/8]`. Pertanyaan 1: "Apakah huruf A?" (Ya = `1/2`, Tidak = `1/2`), butuh 1 bit untuk A (`I(A) = 1`). Jika Tidak, Pertanyaan 2: "Apakah huruf B?" (Ya = `1/4` dari total, Tidak = `1/4`), butuh 2 bit untuk B (`I(B) = 2`). Jika Tidak, Pertanyaan 3: "Apakah huruf C?" butuh 3 bit untuk C dan D (`I(C) = I(D) = 3`). Latihan: Rancang urutan pertanyaan Ya/Tidak untuk distribusi `[1/2, 1/4, 1/4]` dan cocokkan kedalamannya dengan `I(x)`.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan pohon pertanyaan hanya sebagai intuisi matematis `I(x)`; algoritma penyusunan pohon kode untuk peluang non-diadik dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani konsep surprisal menuju Teorema Pengkodean Sumber (Bab 14); rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §4.1–§4.2; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pertanyaan Ya/Tidak terbaik selalu membagi jumlah simbol 50:50 (seperti `2` huruf vs `2` huruf), padahal pembagian harus menyeimbangkan *total probabilitas* `0,5 : 0,5`.</p>
</details>
<details>
<summary><h3>E. Perilaku Batas dan Contoh Terhitung pada Distribusi Tak Seragam</h3></summary>
<p><strong>Catatan:</strong> Fokus: Perilaku Batas dan Contoh Terhitung pada Distribusi Tak Seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi surprisal pada distribusi ekstrem (hampir pasti vs sangat langka) dan menghindari kesalahan domain saat `p(x) → 0`.</p>
<h4>Poin bahasan</h4>
<ul><li>Perilaku asimtotik: saat `p(x) → 1`, `I(x) → 0`; saat `p(x) → 0⁺`, `I(x) → +∞`</li><li>Mengapa simbol berpeluang sangat kecil (`10⁻⁶`) memiliki `I ≈ 19,93 bit` namun kontribusinya ke rata-rata (`p · I`) mendekati `0`</li><li>Studi kasus log server: perbedaan informasi baris `HTTP 200 OK` vs `HTTP 500 Internal Error`</li><li>Pencegahan kesalahan numerik `log(0)` pada implementasi komputer (epsilon clipping vs penyaringan `p &gt; 0`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kontribusi Informasi</strong> suatu simbol terhadap rata-rata adalah hasil kali `p(x) · (-log₂ p(x))`, yang bernilai `0` baik di `p = 0` maupun `p = 1`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat menghitung tabel surprisal: 1) Saring hanya `p(x) &gt; 0`. 2) Hitung `I(x) = -log₂ p(x)`. 3) Kalikan `p(x) · I(x)` untuk melihat bobot kontribusinya terhadap rata-rata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Log server mencatat 10.000 permintaan: `9.900` berstatus `200 OK` (`p = 0,99`), `99` berstatus `404` (`p = 0,0099`), dan `1` berstatus `500` (`p = 0,0001`). Surprisal masing-masing: `I(200) = -log₂(0,99) ≈ 0,0145 bit`, `I(404) ≈ 6,658 bit`, dan `I(500) = -log₂(0,0001) ≈ 13,288 bit`. Meski `I(500)` sangat besar, kontribusinya ke rata-rata hanya `0,0001 × 13,288 ≈ 0,00133 bit`. Latihan: Hitung surprisal kejadian berpeluang `p = 1/1024` dan kontribusi `p · I(p)`-nya.</p>
<h4>Batas Cakupan</h4>
<p>Berhenti pada analisis per kejadian dan kontribusinya; penjumlahan seluruh kontribusi dibahas di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pengantar langsung definisi Entropi Shannon (Bab 3.A) dan analisis anomali data (Bab 17); rujukan: Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.2; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan `p(x) = 0` ke kalkulator `log₂(0)` sehingga menghasilkan `-∞` atau `NaN`, alih-alih mengecualikan kejadian mustahil dari dukungan.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Entropi Shannon H(X)</h2></summary>
<p><strong>Catatan:</strong> Bab inti ini mendefinisikan Entropi Shannon sebagai nilai harapan dari surprisal, membedah kurva entropi biner, batas atas dan bawah, konvensi nol, serta interpretasi operasionalnya.</p>
<details>
<summary><h3>A. Definisi Entropi Shannon sebagai Ekspektasi Surprisal</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Entropi Shannon sebagai Ekspektasi Surprisal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung Entropi Shannon `H(X)` dari distribusi probabilitas diskret secara akurat dan menafsirkan nilainya dalam bit per simbol.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus fundamental `H(X) = E[I(X)] = -Σ_{x ∈ 𝒳} p(x) log₂ p(x)`</li><li>Mengapa tanda minus diperlukan agar `H(X) ≥ 0` (mengingat `0 ≤ p(x) ≤ 1` membuat `log₂ p(x) ≤ 0`)</li><li>Perhatian notasi: `H(X)` hanya bergantung pada distribusi `p(x)`, bukan pada nilai atau label simbol `x`</li><li>Perbandingan entropi untuk alfabet berlabel angka vs alfabet berlabel huruf dengan PMF identik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Shannon</strong> `H(X)` adalah rata-rata jumlah informasi (ketidakpastian) per simbol yang dihasilkan oleh peubah acak diskret `X`, diukur dalam bit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftar seluruh `p(x) &gt; 0`. 2) Hitung `-log₂ p(x)` untuk tiap `x`. 3) Kalikan `p(x) · (-log₂ p(x))`. 4) Jumlahkan seluruh hasil perkalian tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung entropi cuaca dengan PMF `P = [0,5; 0,25; 0,125; 0,125]`. Langkah: `0,5×1 + 0,25×2 + 0,125×3 + 0,125×3 = 0,5 + 0,5 + 0,375 + 0,375 = 1,75 bit/simbol`. Jika labelnya diganti menjadi kode angka `{100, 200, 300, 400}` dengan PMF yang sama, `H(X)` tetap `1,75 bit/simbol`. Latihan: Hitung `H(X)` untuk distribusi `[0,4; 0,4; 0,2]` (gunakan `log₂ 0,4 ≈ -1,3219` dan `log₂ 0,2 ≈ -2,3219`).</p>
<h4>Batas Cakupan</h4>
<p>Membahas entropi satu peubah diskret; entropi dua peubah dibahas di Bab 5–6.</p>
<h4>Keterkaitan</h4>
<p>Merupakan titik pusat seluruh buku; dipakai di Bab 4–18; rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian I §6; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memberi tanda minus di depan penjumlahan sehingga menghasilkan entropi negatif, atau mengira `H(2X) = 2H(X)` (padahal penskalaan nilai tidak mengubah distribusi probabilitas).</p>
</details>
<details>
<summary><h3>B. Konvensi Limit 0 log 0 = 0 dan Dampak Simbol Berpeluang Nol</h3></summary>
<p><strong>Catatan:</strong> Fokus: Konvensi Limit 0 log 0 = 0 dan Dampak Simbol Berpeluang Nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan konvensi `0 log₂ 0 = 0` menggunakan limit kalkulus serta menjaga kestabilan komputasi entropi pada distribusi jarang (sparse).</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa `0 · log₂ 0` adalah bentuk tak tentu `0 · (-∞)` yang memerlukan analisis limit</li><li>Pembuktian via Aturan L'Hôpital: `lim_{p → 0⁺} p ln p = lim_{p → 0⁺} (ln p)/(1/p) = lim_{p → 0⁺} (1/p)/(-1/p²) = lim (-p) = 0`</li><li>Implikasi praktis: menambah simbol fiktif berpeluang `0` ke alfabet tidak mengubah entropi</li><li>Implementasi aman di kode: filter `p &gt; 0` atau `np.where(p &gt; 0, -p * np.log2(p), 0.0)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Konvensi <strong>`0 log₂ 0 = 0`</strong> berarti simbol yang tidak pernah muncul (`p(x) = 0`) memberi kontribusi nol terhadap ketidakpastian rata-rata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat mengevaluasi `Σ p(x) log₂ p(x)`: lewati setiap elemen dengan `p(x) = 0` sebelum menghitung logaritma, atau tetapkan suku tersebut bernilai `0`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `p = 0,001`, `-(0,001) log₂(0,001) ≈ 0,00997`. Untuk `p = 10⁻⁶`, `-(10⁻⁶) log₂(10⁻⁶) ≈ 0,0000199`. Saat `p` menyusut menuju `0`, laju penurunan `p` jauh lebih cepat daripada laju pertumbuhan `|log₂ p|`, sehingga hasil kalinya menuju `0`. Latihan: Hitung kontribusi `-(p) log₂(p)` untuk `p = 2⁻¹⁰` dan `p = 2⁻²⁰`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penanganan batas `p = 0` di entropi tunggal; kasus `p(x) log(p(x)/q(x))` saat `q(x) = 0` dibahas di Bab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 2.E dan mencegah bug pada Bab 9 &amp; 17; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.1; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan konstanta besar `ε` seperti `10⁻²` untuk menghindari `log(0)` yang merusak akurasi, atau membiarkan program melempar `NaN` karena `0 * (-inf) = NaN`.</p>
</details>
<details>
<summary><h3>C. Fungsi Entropi Biner H₂(p) dan Simetri Terhadap p = 0,5</h3></summary>
<p><strong>Catatan:</strong> Fokus: Fungsi Entropi Biner H₂(p) dan Simetri Terhadap p = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dan memetakan kurva fungsi entropi biner `H₂(p)` beserta sifat simetri dan kemiringan ekstremnya di dekat `0` dan `1`.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi `H₂(p) = -p log₂ p - (1 - p) log₂(1 - p)` untuk peubah Bernoulli(`p`)</li><li>Simetri cermin: `H₂(p) = H₂(1 - p)` dengan nilai minimum `0` di `p = 0, 1` dan maksimum `1 bit` di `p = 0,5`</li><li>Turunan `H₂'(p) = log₂((1 - p)/p)`: bernilai `+∞` di `p → 0⁺` dan `-∞` di `p → 1⁻` (kurva berbentuk kubah curam di tepi)</li><li>Dampak praktis: koin agak berat sebelah (`p = 0,4`) masih berentropi `0,971 bit` (hampir setinggi koin adil!)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Biner</strong> `H₂(p)` (sering ditulis `H(p)`) adalah fungsi khusus entropi bagi peubah acak dengan tepat 2 nilai berpeluang `p` dan `1 - p`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Masukkan `p` dan `1 - p` ke `-p log₂ p - (1 - p) log₂(1 - p)`. Untuk `p` kecil (`p ≪ 1`), gunakan pendekatan cepat `H₂(p) ≈ p log₂(e/p)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan tiga nilai `p`: 1) `p = 0,5` → `H₂(0,5) = 1,000 bit`. 2) `p = 0,4` → `-(0,4 log₂ 0,4 + 0,6 log₂ 0,6) ≈ 0,5288 + 0,4422 = 0,9710 bit`. 3) `p = 0,1` → `-(0,1 log₂ 0,1 + 0,9 log₂ 0,9) ≈ 0,3322 + 0,1368 = 0,4690 bit`. Terlihat penyimpangan `10%` dari `0,5` hanya menurunkan entropi sebesar `2,9%`. Latihan: Hitung `H₂(0,2)` dan verifikasi bahwa nilainya sama dengan `H₂(0,8)`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada sumber biner; fungsi ini kelak menjadi komponen rumus kapasitas BSC (Bab 15) dan Ketaksamaan Fano (Bab 11).</p>
<h4>Keterkaitan</h4>
<p>Dipakai berulang di Bab 6, 11, 15, dan 17; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.1; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `H₂(0,25) = 0,5 bit` karena menganggap entropi tumbuh linear dari `0` ke `1`, padahal `H₂(0,25) ≈ 0,811 bit` karena kurva sangat cekung.</p>
</details>
<details>
<summary><h3>D. Batas Bawah (0) dan Batas Atas (log₂ |𝒳|): Deterministik vs Seragam</h3></summary>
<p><strong>Catatan:</strong> Fokus: Batas Bawah (0) dan Batas Atas (log₂ |𝒳|): Deterministik vs Seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan rentang nilai wajar `0 ≤ H(X) ≤ log₂ |𝒳|` untuk mengaudit hasil perhitungan entropi secara cepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas bawah `H(X) = 0` dicapai jika dan hanya jika `X` deterministik (`∃ x₀` dengan `p(x₀) = 1`)</li><li>Batas atas `H(X) = log₂ |𝒳|` dicapai jika dan hanya jika `X` terdistribusi seragam (`p(x) = 1 / |𝒳|` untuk semua `x`)</li><li>Rasio efisiensi entropi ternormalisasi: `η = H(X) / log₂ |𝒳| ∈ [0, 1]`</li><li>Uji kewajaran (sanity check) cepat sebelum melanjutkan ke analisis lebih lanjut</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk sembarang peubah acak diskret `X` beralfabet hingga `𝒳`, berlaku ketaksamaan fundamental `0 ≤ H(X) ≤ log₂ |𝒳|`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap kali selesai menghitung `H(X)`: 1) Cek apakah hasilnya `≥ 0`. 2) Hitung `log₂ |supp(X)|`. 3) Pastikan `H(X) ≤ log₂ |supp(X)|`; jika lebih besar, pasti ada salah hitung atau `Σ p(x) ≠ 1`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem mendeteksi `8` kelas kesalahan (`|𝒳| = 8`), sehingga batas atas absolut entropi adalah `log₂ 8 = 3,0 bit`. Jika 2 kelas tak pernah muncul (`|supp(X)| = 6`), batas atas sebenarnya menyusut menjadi `log₂ 6 ≈ 2,585 bit`. Jika pengamat melaporkan `H(X) = 3,1 bit`, hasil tersebut pasti keliru. Latihan: Tentukan rentang entropi mungkin untuk alfabet 12 simbol jika diketahui 4 simbol memiliki peluang `0`.</p>
<h4>Batas Cakupan</h4>
<p>Di sini hanya digunakan sebagai sifat dan uji kewajaran; pembuktian formal batas atas via Ketaksamaan Jensen dibahas di Bab 4.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi aturan audit pertama di seluruh buku (terutama Bab 4 dan Bab 17); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.1 &amp; §2.6; Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap entropi maksimal dibatasi oleh `1 bit` (keliru: `1 bit` hanya berlaku untuk `|𝒳| = 2`, sedangkan untuk dadu 6 sisi batas atasnya `log₂ 6 ≈ 2,585 bit`).</p>
</details>
<details>
<summary><h3>E. Interpretasi Jumlah Pertanyaan Biner Rata-Rata dan Pohon Keputusan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Interpretasi Jumlah Pertanyaan Biner Rata-Rata dan Pohon Keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan `H(X)` sebagai batas bawah rata-rata jumlah pertanyaan Ya/Tidak untuk mengidentifikasi keluaran `X`.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan langsung dengan Bab 2.D: rata-rata kedalaman daun optimal `E[L]` selalu memenuhi `H(X) ≤ E[L] &lt; H(X) + 1`</li><li>Mengapa pertanyaan adaptif (bertanya simbol paling sering lebih dulu) mengalahkan pembagian naif `log₂ |𝒳|`</li><li>Contoh perbandingan skema tebak-tebakan pada distribusi miring (skewed)</li><li>Kapan selisih `E[L] - H(X)` bernilai `0` (distribusi diadik) vs mendekati `1`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Panjang Rata-Rata Pertanyaan</strong> `E[L] = Σ p(x) l(x)` adalah rata-rata jumlah jawaban biner yang diperlukan untuk mengenali `X` secara unik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `H(X)`. 2) Rancang pohon pertanyaan biner terurut dari peluang terbesar. 3) Hitung `E[L]` dan verifikasi `H(X) ≤ E[L] &lt; H(X) + 1`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `{A, B, C, D, E}` dengan peluang `[0,5; 0,125; 0,125; 0,125; 0,125]` (`H(X) = 2,00 bit`): tebak naif butuh `3` pertanyaan per simbol (`E[L] = 3`). Jika bertahap ("Apakah A?" → 1; jika Tidak, belah `{B, C}` vs `{D, E}` → 2, lalu pilih satu → 3), maka `E[L] = 0,5(1) + 4 × 0,125(3) = 2,00` pertanyaan—tepat sama dengan `H(X) = 2,00 bit`! Latihan: Untuk peluang `[0,7; 0,2; 0,1]`, hitung `E[L]` dengan pohon pertanyaan paling dangkal lalu bandingkan dengan `H(X) ≈ 1,156 bit`.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memakai pohon pertanyaan sebagai interpretasi konseptual `H(X)`; algoritma sistematis pengkodean prefix dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 2.D dengan Bab 14 (Teorema Pengkodean Sumber); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.3–§5.4; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §4.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `H(X)` selalu sama persis dengan rata-rata jumlah pertanyaan bulat; kesetaraan eksak hanya terjadi bila semua peluang berbentuk `2⁻ᵏ`.</p>
</details>
<details>
<summary><h3>F. Invariansi Pelabelan dan Perilaku Entropi pada Gabungan Simbol (Lumping)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Invariansi Pelabelan dan Perilaku Entropi pada Gabungan Simbol (Lumping).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung perubahan entropi ketika dua simbol digabungkan menjadi satu kategori (grouping property) dan membedakan label simbol dari distribusinya.</p>
<h4>Poin bahasan</h4>
<ul><li>Invariansi permutasi: menukar label atau nilai numerik simbol tidak mengubah `H(X)` sedikit pun</li><li>Sifat pengelompokan (grouping / recursion axiom): menggabungkan dua simbol berpeluang `p₁, p₂` menurunkan entropi sebesar `(p₁ + p₂) H₂(p₁ / (p₁ + p₂))`</li><li>Makna fisik: menggabungkan kategori (misal `Hujan Ringan` + `Hujan Deras` menjadi `Hujan`) menghilangkan informasi pembeda di antara keduanya</li><li>Penggunaan sifat pengelompokan untuk memecah perhitungan entropi berskala besar secara rekursif</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Sifat Pengelompokan (Grouping Property)</strong> menyatakan bahwa `H(p₁, p₂, p₃, ..., pₙ) = H(p₁ + p₂, p₃, ..., pₙ) + (p₁ + p₂) H₂(p₁ / (p₁ + p₂))`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung penurunan entropi akibat penggabungan dua kelas berpeluang `p₁` dan `p₂`, hitung langsung `ΔH = (p₁ + p₂) · H₂(p₁ / (p₁ + p₂))`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Distribusi `[0,5; 0,25; 0,125; 0,125]` memiliki `H = 1,75 bit`. Jika dua kategori terakhir digabung menjadi satu kelas berpeluang `0,125 + 0,125 = 0,25`, distribusinya menjadi `[0,5; 0,25; 0,25]` dengan `H = 1,50 bit`. Selisihnya `1,75 - 1,50 = 0,25 bit`, yang tepat cocok dengan rumus pengelompokan: `(0,25) · H₂(0,125 / 0,25) = 0,25 · H₂(0,5) = 0,25 bit`. Latihan: Hitung pengurangan entropi jika kelas `0,25` dan `0,125` pada `[0,5; 0,25; 0,125; 0,125]` digabungkan.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada penggabungan deterministik simbol dalam satu peubah; fungsi umum `Y = f(X)` dibahas juga di Bab 6.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi aksioma ketiga Shannon (1948) yang dibuktikan keunikannya di Bab 4.E; rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian I §6 &amp; Lampiran 2; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), Soal §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menggabungkan kategori dapat meningkatkan entropi, padahal pengelompokan selalu mengurangi atau paling tinggi mempertahankan entropi (`ΔH ≥ 0`).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Sifat Matematis, Kecekungan, dan Ketaksamaan Jensen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah geometri fungsi entropi—mengapa H(p) berbentuk cekung, bagaimana Ketaksamaan Jensen membuktikan batas atas entropi, serta mengapa pencampuran dua distribusi selalu memperbesar ketidakpastian.</p>
<details>
<summary><h3>A. Konveksitas dan Kecekungan Fungsi dalam Teori Informasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Konveksitas dan Kecekungan Fungsi dalam Teori Informasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan fungsi cembung (convex) dan fungsi cekung (concave) menggunakan uji garis tali busur dan turunan kedua.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi fungsi cembung: `f(λx₁ + (1 - λ)x₂) ≤ λf(x₁) + (1 - λ)f(x₂)` untuk `λ ∈ [0, 1]`</li><li>Fungsi cekung: ketaksamaan berbalik (`g(λx₁ + (1 - λ)x₂) ≥ λg(x₁) + (1 - λ)g(x₂)`)</li><li>Uji turunan kedua: `f''(x) ≥ 0` (cembung), `g''(x) ≤ 0` (cekung), misalnya `log₂ x` cekung ketat karena `(ln x)'' = -1/x² &lt; 0`</li><li>Contoh fungsi utama: `-p log₂ p` bersifat cekung ketat di `(0, 1]`, sedangkan `p log₂ p` bersifat cembung ketat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Fungsi Cekung (Concave)</strong> memiliki grafik melengkung ke bawah (tali busur berada di bawah kurva); penjumlahan fungsi cekung tetap cekung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji kecekungan fungsi satu peubah dua kali terdiferensialkan `g(p)`, hitung `g''(p)` dan pastikan `g''(p) ≤ 0` pada seluruh domain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `g(p) = -p ln p`, turunan pertamanya `g'(p) = -ln p - 1`, dan turunan keduanya `g''(p) = -1/p &lt; 0` untuk semua `p &gt; 0`. Karena negatif ketat, `-p log₂ p` cekung ketat, dan jumlahnya `H(p) = Σ -pᵢ log₂ pᵢ` juga cekung ketat terhadap vektor peluang `p`. Latihan: Uji apakah `f(p) = p log₂ p` cembung atau cekung di `(0, 1]` dengan menghitung turunan keduanya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas sifat analitik dasar pada domain skalar dan simpleks probabilitas; tidak membahas optimasi konveks tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi pembuktian Ketaksamaan Jensen (Subbab 4.B) dan Kecekungan Entropi (Subbab 4.D); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira fungsi `log₂ p` adalah fungsi cembung sehingga membalikkan arah ketaksamaan saat mengevaluasi `E[log₂ X]`.</p>
</details>
<details>
<summary><h3>B. Ketaksamaan Jensen untuk Fungsi Logaritma</h3></summary>
<p><strong>Catatan:</strong> Fokus: Ketaksamaan Jensen untuk Fungsi Logaritma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan Ketaksamaan Jensen `E[f(X)] ≥ f(E[X])` untuk fungsi cembung dan `E[g(X)] ≤ g(E[X])` untuk fungsi cekung secara tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Pernyataan Ketaksamaan Jensen untuk fungsi cekung `g`: `E[g(X)] ≤ g(E[X])`</li><li>Penerapan pada `g(t) = log₂ t`: `E[log₂ X] ≤ log₂(E[X])`</li><li>Syarat kesetaraan ketat: untuk fungsi cekung ketat, kesetaraan tercapai jika dan hanya jika `X` bernilai konstan</li><li>Interpretasi geometris melalui rata-rata titik pada tali busur vs nilai kurva pada titik pusat massa</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Ketaksamaan Jensen</strong> menyatakan bahwa untuk fungsi cekung `g`, nilai rata-rata dari hasil fungsi tidak pernah melampaui nilai fungsi pada rata-rata masukannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi apakah fungsi `g` cembung atau cekung. 2) Hitung `E[X]`. 3) Evaluasi `g(E[X])` dan bandingkan dengan `E[g(X)]`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `X` bernilai `2` (peluang `0,5`) dan `8` (peluang `0,5`). Maka `E[X] = 0,5(2) + 0,5(8) = 5`, sehingga `log₂(E[X]) = log₂ 5 ≈ 2,322`. Sementara `E[log₂ X] = 0,5 log₂ 2 + 0,5 log₂ 8 = 0,5(1) + 0,5(3) = 2,000`. Terlihat jelas `2,000 ≤ 2,322`. Latihan: Hitung `E[ln X]` dan `ln(E[X])` jika `X ∈ {1, e²}` masing-masing berpeluang `0,5`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Jensen bentuk diskret; perluasan integral kontinu dipakai di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Dipakai untuk membuktikan `H(X) ≤ log₂ |𝒳|` (Subbab 4.C) dan Ketaksamaan Gibbs `D_KL ≥ 0` (Bab 9.B); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.6; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai `E[log₂ X] ≥ log₂ E[X]` karena tertukar arah ketaksamaan antara fungsi cembung dan fungsi cekung.</p>
</details>
<details>
<summary><h3>C. Pembuktian Formal H(X) ≤ log₂ |𝒳| dan Kesetaraan Distribusi Seragam</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pembuktian Formal H(X) ≤ log₂ |𝒳| dan Kesetaraan Distribusi Seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan secara formal bahwa distribusi seragam memaksimalkan entropi pada alfabet hingga menggunakan Ketaksamaan Jensen.</p>
<h4>Poin bahasan</h4>
<ul><li>Menulis ulang `H(X) = Σ_{x ∈ supp(X)} p(x) log₂(1 / p(x)) = E[log₂(1 / p(X))]`</li><li>Menerapkan Jensen pada fungsi cekung ketat `log₂`: `E[log₂(1/p(X))] ≤ log₂(E[1/p(X)])`</li><li>Menghitung `E[1/p(X)] = Σ_{x ∈ supp(X)} p(x) · (1/p(x)) = |supp(X)| ≤ |𝒳|`</li><li>Kesimpulan: `H(X) ≤ log₂ |𝒳|`, dan kesetaraan hanya terjadi saat `1/p(x)` konstan, yakni `p(x) = 1/|𝒳|`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Prinsip Entropi Maksimum Tanpa Kendala</strong> menegaskan bahwa di antara semua distribusi pada `n` simbol, distribusi seragam `p(x) = 1/n` memiliki entropi terbesar `log₂ n`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Nyatakan `H(X)` sebagai `E[log₂(1/p(X))]`. 2) Terapkan Jensen untuk `log₂`. 3) Sederhanakan `Σ p(x)(1/p(x)) = |supp(X)|`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `|𝒳| = 3`: distribusi `[1/3, 1/3, 1/3]` memberi `H = log₂ 3 ≈ 1,5850 bit`. Distribusi lain seperti `[0,5; 0,3; 0,2]` memberi `0,5(1) + 0,3(1,7370) + 0,2(2,3219) ≈ 1,4855 bit &lt; 1,5850 bit`. Selisih `0,0995 bit` merupakan jarak ketidakseragaman distribusi. Latihan: Tunjukkan secara aljabar bahwa untuk `n = 4`, distribusi `[0,4; 0,2; 0,2; 0,2]` berentropi lebih kecil dari `2 bit`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas entropi maksimum tanpa kendala momen/energi; entropi maksimum berkendala variansi (Gaussian) dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menjawab pembuktian formal untuk batas atas Bab 3.D; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pembatasan penjumlahan ke `supp(X)` saat menulis `p(x) · (1/p(x)) = 1`, yang akan memunculkan bentuk `0/0` untuk simbol berpeluang nol.</p>
</details>
<details>
<summary><h3>D. Kecekungan H(p) terhadap Distribusi dan Efek Pencampuran (Mixing)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kecekungan H(p) terhadap Distribusi dan Efek Pencampuran (Mixing).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa mencampur dua distribusi probabilitas menghasilkan entropi yang sekurang-kurangnya sama dengan rata-rata tertimbang entropi masing-masing.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencampuran distribusi: `p_mix = λp₁ + (1 - λ)p₂` dengan `λ ∈ [0, 1]`</li><li>Kecekungan entropi: `H(λp₁ + (1 - λ)p₂) ≥ λH(p₁) + (1 - λ)H(p₂)`</li><li>Interpretasi fisik: mencampur dua sumber (misal dokumen Bahasa Indonesia dan Inggris) menambah ketidakpastian karena ada ketidakpastian tambahan tentang sumber mana yang aktif</li><li>Batas atas tambahan pencampuran: `H(p_mix) ≤ λH(p₁) + (1 - λ)H(p₂) + H₂(λ)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Pencampuran Distribusi</strong> `p_mix = λp₁ + (1 - λ)p₂` merepresentasikan proses memilih sumber 1 dengan peluang `λ` dan sumber 2 dengan peluang `1 - λ`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung distribusi campuran `p_mix(x) = λp₁(x) + (1 - λ)p₂(x)` per elemen. 2) Hitung `H(p_mix)`. 3) Bandingkan dengan `λH(p₁) + (1 - λ)H(p₂)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `p₁ = [1, 0]` (`H(p₁) = 0`) dan `p₂ = [0, 1]` (`H(p₂) = 0`), lalu dicampur dengan `λ = 0,5`. Rata-rata entropi komponen `0,5(0) + 0,5(0) = 0`, tetapi `p_mix = [0,5; 0,5]` memiliki `H(p_mix) = 1 bit ≥ 0`! Penambahan `1 bit` tepat berasal dari ketidakpastian memilih sumber `H₂(0,5) = 1`. Latihan: Hitung `H(p_mix)` untuk `p₁ = [0,8; 0,2]`, `p₂ = [0,2; 0,8]`, dan `λ = 0,5`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat kecekungan di simpleks probabilitas; penerapan divergensi Jensen-Shannon dibahas di Bab 9.F.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar definisi Jensen-Shannon Divergence (Bab 9.F) dan bukti kecekungan `I(X; Y)` terhadap `p(x)`; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira entropi campuran selalu sama dengan rata-rata entropi kedua komponennya (`H(0,5p₁ + 0,5p₂) = 0,5H(p₁) + 0,5H(p₂)`), padahal hampir selalu lebih besar.</p>
</details>
<details>
<summary><h3>E. Teorema Keunikan Aksiomatik Shannon-Khinchin</h3></summary>
<p><strong>Catatan:</strong> Fokus: Teorema Keunikan Aksiomatik Shannon-Khinchin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan tiga aksioma Shannon-Khinchin yang memastikan fungsi H(X) merupakan satu-satunya ukuran entropi yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul><li>Aksioma 1 (Kontinuitas): `H(p₁, ..., pₙ)` fungsi kontinu terhadap `pᵢ`</li><li>Aksioma 2 (Monotonisitas pada seragam): `H(1/n, ..., 1/n)` naik monoton terhadap `n`</li><li>Aksioma 3 (Pengelompokan / Komposisi): konsistensi pemecahan pilihan berurutan (Bab 3.F)</li><li>Kesimpulan Teorema Shannon-Khinchin: satu-satunya fungsi yang memenuhi ketiganya adalah `H = -K Σ pᵢ log pᵢ` (`K &gt; 0`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Teorema Keunikan Shannon-Khinchin</strong> membuktikan bahwa rumus entropi bukan sekadar definisi ad-hoc, melainkan konsekuensi logis tak terelakkan dari tiga syarat kewajaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengaudit usulan ukuran ketidakpastian alternatif `U(p)`, uji apakah `U` memenuhi kontinuitas, monotonisitas seragam, dan sifat pengelompokan rekursif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengapa entropi Gini (`G(p) = 1 - Σ pᵢ²`) bukan ukuran informasi Shannon? Pada distribusi seragam `n = 2`, `G(1/2, 1/2) = 0,5`; pada `n = 4`, `G(1/4,...,1/4) = 0,75`. Namun `G(1/2, 1/4, 1/4) = 1 - (0,25 + 0,0625 + 0,0625) = 0,625`, sedangkan rumus pengelompokan `G(1/2, 1/2) + 0,5·G(1/2, 1/2) = 0,5 + 0,25 = 0,75 ≠ 0,625` (gagal Aksioma 3). Latihan: Verifikasi bahwa `H(1/4, ..., 1/4)` lebih besar dari `H(1/3, 1/3, 1/3)`.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas entropi umum Rényi atau Tsallis yang melemahkan aksioma pengelompokan.</p>
<h4>Keterkaitan</h4>
<p>Menutup fondasi teoretis Bab 2–4 sebelum beralih ke dua peubah di Bab 5; rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Lampiran 2; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), Soal §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira faktor skala `K` bebas menghasilkan ukuran informasi berbeda secara esensial, padahal `K` hanya mengganti satuan (bit vs nat).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Entropi Gabungan (Joint Entropy) H(X, Y)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep entropi ke pasangan dua peubah acak (X, Y), membedah hubungan subaditivitas H(X, Y) ≤ H(X) + H(Y), serta menganalisis tabel distribusi gabungan.</p>
<details>
<summary><h3>A. Definisi Entropi Gabungan H(X, Y) untuk Pasangan Peubah Acak</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Entropi Gabungan H(X, Y) untuk Pasangan Peubah Acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung Entropi Gabungan `H(X, Y)` langsung dari tabel PMF gabungan `p(x, y)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus `H(X, Y) = -Σ_{x ∈ 𝒳} Σ_{y ∈ 𝒴} p(x, y) log₂ p(x, y)`</li><li>Memandang `(X, Y)` sebagai satu peubah acak tunggal beralfabet produk Kartesius `𝒳 × 𝒴`</li><li>Makna fisik: rata-rata bit minimum untuk mendeskripsikan pasangan `(X, Y)` secara bersamaan</li><li>Batas wajar: `max(H(X), H(Y)) ≤ H(X, Y) ≤ H(X) + H(Y)` (khusus peubah diskret)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Gabungan</strong> `H(X, Y)` adalah rata-rata ketidakpastian dari pasangan peubah acak diskret `(X, Y)` yang diamati serentak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Saring seluruh sel tabel dengan `p(x, y) &gt; 0`. 2) Hitung `-p(x, y) log₂ p(x, y)` tiap sel. 3) Jumlahkan seluruh sel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sensor mengirim pasangan `(Cuaca, Payung)` dengan peluang `p(Cerah, Tidak) = 0,5`, `p(Hujan, Ya) = 0,25`, `p(Cerah, Ya) = 0,125`, `p(Hujan, Tidak) = 0,125`. Entropi gabungannya: `H(X, Y) = 0,5(1) + 0,25(2) + 0,125(3) + 0,125(3) = 1,75 bit`. Perhatikan jumlahnya sama dengan `H(Z)` untuk 4 kondisi. Latihan: Hitung `H(X, Y)` jika keempat sel tabel `2×2` masing-masing berpeluang `0,25`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada peubah diskret; pada entropi diferensial kontinu (Bab 16), batas `H(X, Y) ≥ H(X)` tidak lagi berlaku.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 1.D dan menjadi dasar Bab 6–7; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.2; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung `H(X, Y)` dengan menjumlahkan `H(X) + H(Y)` tanpa memeriksa apakah `X` dan `Y` independen.</p>
</details>
<details>
<summary><h3>B. Subaditivitas: H(X, Y) ≤ H(X) + H(Y) dan Kasus Independen</h3></summary>
<p><strong>Catatan:</strong> Fokus: Subaditivitas: H(X, Y) ≤ H(X) + H(Y) dan Kasus Independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan dan membuktikan ketaksamaan subaditivitas serta menentukan kapan `H(X, Y)` tepat sama dengan `H(X) + H(Y)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Ketaksamaan subaditivitas: `H(X, Y) ≤ H(X) + H(Y)`</li><li>Kesetaraan `H(X, Y) = H(X) + H(Y)` tercapai jika dan hanya jika `X` dan `Y` saling bebas statistik (`p(x, y) = p(x)p(y)`)</li><li>Selisih `H(X) + H(Y) - H(X, Y)` kelak didefinisikan sebagai Informasi Timbal Balik `I(X; Y) ≥ 0`</li><li>Intuisi kompresi: mengodekan `X` dan `Y` secara terpisah saat keduanya berkorelasi membuang-buang bit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Subaditivitas Entropi</strong> menyatakan bahwa total ketidakpastian dua peubah bersama tidak pernah melebihi jumlah ketidakpastian masing-masing jika dipandang terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `H(X)` dan `H(Y)` dari distribusi marginal. 2) Hitung `H(X, Y)` dari tabel gabungan. 3) Cek apakah `H(X, Y) ≤ H(X) + H(Y)`; jika sama persis, `X ⊥ Y`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari contoh Subbab 5.A (`p(Cerah,Tidak)=0,5; p(Hujan,Ya)=0,25; p(Cerah,Ya)=0,125; p(Hujan,Tidak)=0,125`): marginal `X` (Cuaca) adalah `p(Cerah)=0,625, p(Hujan)=0,375` (`H(X) ≈ 0,9544 bit`), dan marginal `Y` (Payung) adalah `p(Tidak)=0,625, p(Ya)=0,375` (`H(Y) ≈ 0,9544 bit`). Jumlah terpisah `H(X) + H(Y) ≈ 1,9088 bit`, sedangkan `H(X, Y) = 1,7500 bit ≤ 1,9088 bit`. Latihan: Buktikan bahwa untuk dua pelemparan koin adil independen, `H(X, Y) = 2 bit = H(X) + H(Y)`.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menyatakan subaditivitas dan contohnya; analisis selisihnya (`I(X; Y)`) dibahas lengkap di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 5.A dengan Bab 6 (Entropi Bersyarat) dan Bab 8 (Mutual Information); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira korelasi antara `X` dan `Y` dapat membuat `H(X, Y) &gt; H(X) + H(Y)`; korelasi hanya bisa *mengurangi* ketidakpastian gabungan, tidak pernah menambahnya.</p>
</details>
<details>
<summary><h3>C. Batas Bawah H(X, Y) ≥ max(H(X), H(Y)) pada Peubah Diskret</h3></summary>
<p><strong>Catatan:</strong> Fokus: Batas Bawah H(X, Y) ≥ max(H(X), H(Y)) pada Peubah Diskret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan mengapa ketidakpastian pasangan `(X, Y)` pada peubah diskret minimal sebesar ketidakpastian komponennya yang paling acak.</p>
<h4>Poin bahasan</h4>
<ul><li>Bukti lewat aturan rantai: `H(X, Y) = H(X) + H(Y | X)` dan karena `H(Y | X) ≥ 0`, maka `H(X, Y) ≥ H(X)`</li><li>Dengan simetri, `H(X, Y) = H(Y) + H(X | Y) ≥ H(Y)`</li><li>Kesetaraan `H(X, Y) = H(X)` terjadi jika dan hanya jika `Y` merupakan fungsi deterministik dari `X` (`Y = f(X)`)</li><li>Peringatan domain: sifat ini khusus diskret dan tidak berlaku pada entropi diferensial kontinu</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada peubah diskret, menambah peubah baru `Y` tidak pernah mengurangi ketidakpastian sistem secara keseluruhan: `H(X, Y) ≥ max(H(X), H(Y))`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan `H(X, Y)` dengan `H(X)` dan `H(Y)`: jika `H(X, Y) = H(X)`, langsung simpulkan bahwa setiap nilai `x` secara pasti menentukan tepat satu nilai `y`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `X` adalah angka dadu 6 sisi adil (`H(X) = log₂ 6 ≈ 2,585 bit`), dan `Y = X mod 2` (genap/ganjil, `H(Y) = 1 bit`). Karena `Y` sepenuhnya ditentukan oleh `X`, setiap baris `x` hanya memiliki 1 sel tak-nol `(x, x mod 2)` berpeluang `1/6`, sehingga `H(X, Y) = 6 × (1/6) log₂ 6 = 2,585 bit = H(X)`. Latihan: Jika `H(X) = 2 bit` dan `H(Y) = 1,5 bit`, berapakah rentang nilai yang mungkin untuk `H(X, Y)`?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada peubah diskret; kontrasnya dengan peubah kontinu dijelaskan di Bab 16.B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi uji audit cepat bagi hasil perhitungan `H(X, Y)` di Bab 7–8; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan `H(X, Y) &lt; H(X)` akibat salah penjumlahan tabel gabungan diskret.</p>
</details>
<details>
<summary><h3>D. Analisis Tabel Kontingensi 2×2 dan 2×3: Korelasi Sempurna vs Parsial</h3></summary>
<p><strong>Catatan:</strong> Fokus: Analisis Tabel Kontingensi 2×2 dan 2×3: Korelasi Sempurna vs Parsial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung `H(X)`, `H(Y)`, dan `H(X, Y)` secara sistematis pada tabel kontingensi berbagai ukuran serta menafsirkan derajat ketergantungannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Korelasi sempurna (bijektif): matriks diagonal `p(x, y) = 1/n` pada diagonal utama memberi `H(X, Y) = H(X) = H(Y)`</li><li>Banyak-ke-satu (deterministik satu arah): `H(X, Y) = H(X) &gt; H(Y)`</li><li>Korelasi parsial pada tabel `2×3`: pengelompokan probabilitas menurunkan `H(X, Y)` di bawah `H(X) + H(Y)`</li><li>Langkah tabular terstruktur agar bebas salah hitung saat menghitung marginal dan gabungan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Matriks Distribusi Gabungan</strong> berukuran `|𝒳| × |𝒴|` merangkum seluruh struktur kebergantungan dua peubah dalam satu tabel angka.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Susun tabel `|𝒳| × |𝒴|`. 2) Tambahkan kolom jumlah baris (`p(x)`) dan baris jumlah kolom (`p(y)`). 3) Hitung `H(X)`, `H(Y)`, dan `H(X, Y)` dari masing-masing himpunan peluang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui tabel `2×3` (`X ∈ {0, 1}`, `Y ∈ {A, B, C}`): baris `X=0` berisi `[0,25; 0,25; 0]`, baris `X=1` berisi `[0; 0,25; 0,25]`. Marginal `p(X) = [0,5; 0,5]` (`H(X) = 1 bit`); marginal `p(Y) = [0,25; 0,5; 0,25]` (`H(Y) = 1,5 bit`). Terdapat 4 sel tak-nol masing-masing `0,25`, sehingga `H(X, Y) = 4 × 0,25 × 2 = 2,0 bit`. Perhatikan `1,5 ≤ 2,0 ≤ 1 + 1,5 = 2,5`. Latihan: Hitung `H(X, Y)` jika baris `X=0` adalah `[0,5; 0; 0]` dan `X=1` adalah `[0; 0,25; 0,25]`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas tabel dua dimensi berukuran kecil sebagai latihan dasar; perluasan ke tiga peubah dibahas di Bab 7–8.</p>
<h4>Keterkaitan</h4>
<p>Menjadi latihan kerja untuk Bab 6 (Entropi Bersyarat) dan Bab 8 (Mutual Information); rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan jumlah marginal ke dalam penjumlahan `H(X, Y)` sehingga total probabilitas yang dijumlahkan menjadi `2` atau `3`.</p>
</details>
<details>
<summary><h3>E. Aplikasi Entropi Gabungan pada Data Multivariat dan Pasangan Simbol (Bigram)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Aplikasi Entropi Gabungan pada Data Multivariat dan Pasangan Simbol (Bigram).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan `H(X, Y)` untuk mengukur redundansi pasangan kata/karakter berurutan (bigram) maupun pasangan fitur sensor.</p>
<h4>Poin bahasan</h4>
<ul><li>Model bigram karakter `(Xₜ, Xₜ₊₁)`: mengukur entropi dua huruf berurutan dalam teks</li><li>Mengapa `H(Xₜ, Xₜ₊₁) &lt; 2 H(Xₜ)` pada bahasa alami (misalnya huruf `q` hampir selalu diikuti `u`)</li><li>Penghematan kompresi bersama (joint coding) dibanding kompresi kolom-per-kolom pada data tabel</li><li>Contoh numerik sensor suhu-kelembapan yang berkorelasi kuat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Bigram</strong> `H(Xₜ, Xₜ₊₁)` mengukur ketidakpastian rata-rata pasangan simbol berurutan dalam aliran data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung distribusi unigram `p(x)` dan bigram `p(xₜ, xₜ₊₁)`. 2) Hitung `2H(X)` vs `H(Xₜ, Xₜ₊₁)`. 3) Selisihnya menunjukkan penghematan bit per pasangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam suatu aliran biner `X ∈ {0, 1}`, peluang unigramnya seimbang `p(0) = 0,5, p(1) = 0,5` (`H(X) = 1 bit`), sehingga dua simbol independen berentropi `2 bit`. Namun jika sumber cenderung mengulang simbol (`p(0,0) = 0,4; p(1,1) = 0,4; p(0,1) = 0,1; p(1,0) = 0,1`), maka `H(X₁, X₂) = 2(0,4×1,3219) + 2(0,1×3,3219) ≈ 1,0575 + 0,6644 = 1,7219 bit &lt; 2 bit`. Latihan: Hitung penghematan bit per simbol jika pasangan dikodekan bersama pada kasus di atas.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pasangan 2 simbol berurutan; generalisasi ke `n` simbol berurutan pada proses stokastik dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Bab 5 ke Bab 7 (Aturan Rantai) dan Bab 13 (Laju Entropi Markov); rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian I §3–§6; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §4.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira entropi unigram `H(X) = 1 bit` berarti aliran biner sepenuhnya acak tanpa pola; korelasi antar-simbol baru tampak pada entropi gabungan `H(Xₜ, Xₜ₊₁)`.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Entropi Bersyarat (Conditional Entropy) H(Y | X)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas ketidakpastian yang tersisa pada peubah Y setelah nilai peubah X diketahui, termasuk ketaksamaan 'pengkondisian mengurangi entropi' dan jebakan nilai tunggal x.</p>
<details>
<summary><h3>A. Definisi Entropi Bersyarat H(Y | X) sebagai Rata-Rata Tertimbang</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Entropi Bersyarat H(Y | X) sebagai Rata-Rata Tertimbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung `H(Y | X)` sebagai ekspektasi `H(Y | X = x)` terhadap distribusi marginal `p(x)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus dua tahap: `H(Y | X) = Σ_{x ∈ 𝒳} p(x) H(Y | X = x)`</li><li>Rumus gabungan langsung: `H(Y | X) = -Σ_{x, y} p(x, y) log₂ p(y | x)`</li><li>Kesetaraan aljabar keduanya: `H(Y | X = x) = -Σ_y p(y | x) log₂ p(y | x)`</li><li>Asimetri umum: `H(Y | X)` pada umumnya berbeda dengan `H(X | Y)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Bersyarat</strong> `H(Y | X)` adalah rata-rata ketidakpastian `Y` yang tersisa setelah hasil peubah `X` diamati.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk tiap `x` dengan `p(x) &gt; 0`, bentuk baris distribusi bersyarat `p(y | x) = p(x, y)/p(x)`. 2) Hitung entropi baris `H(Y | X = x)`. 3) Kalikan setiap `H(Y | X = x)` dengan `p(x)` lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari tabel Bab 5.D (`X=0`: `[0,25; 0,25; 0]`, `X=1`: `[0; 0,25; 0,25]`): pada `X=0`, `p(Y | 0) = [0,5; 0,5; 0]` sehingga `H(Y | X=0) = 1 bit`. Pada `X=1`, `p(Y | 1) = [0; 0,5; 0,5]` sehingga `H(Y | X=1) = 1 bit`. Rata-ratanya `H(Y | X) = 0,5(1) + 0,5(1) = 1,0 bit`. Sebaliknya, `H(X | Y=A) = 0`, `H(X | Y=B) = 1`, `H(X | Y=C) = 0`, sehingga `H(X | Y) = 0,25(0) + 0,5(1) + 0,25(0) = 0,5 bit ≠ H(Y | X)`. Latihan: Hitung `H(Y | X)` untuk tabel Bab 1.D (`p(0,0)=p(1,1)=0,4; p(0,1)=p(1,0)=0,1`).</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengupas `H(Y | X)` dari tabel dua peubah; hubungan `H(X, Y) - H(X)` dibahas lebih dalam di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 5 dan menjadi komponen utama Bab 7–8; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.2; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `H(Y | X) = H(X | Y)`, atau lupa membobot `H(Y | X = x)` dengan `p(x)` (hanya mengambil rata-rata aritmetika biasa).</p>
</details>
<details>
<summary><h3>B. Sifat H(Y | X) ≤ H(Y): Pengkondisian Mengurangi Entropi Rata-Rata</h3></summary>
<p><strong>Catatan:</strong> Fokus: Sifat H(Y | X) ≤ H(Y): Pengkondisian Mengurangi Entropi Rata-Rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan dan menafsirkan prinsip bahwa mengetahui informasi tambahan `X` secara rata-rata tidak pernah menambah ketidakpastian `Y`.</p>
<h4>Poin bahasan</h4>
<ul><li>Ketaksamaan fundamental: `0 ≤ H(Y | X) ≤ H(Y)`</li><li>Kesetaraan `H(Y | X) = H(Y)` berlaku jika dan hanya jika `X` dan `Y` independen</li><li>Kesetaraan `H(Y | X) = 0` berlaku jika dan hanya jika `Y` adalah fungsi deterministik dari `X`</li><li>Pembuktian singkat melalui `I(X; Y) = H(Y) - H(Y | X) ≥ 0`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip <strong>"Conditioning Reduces Entropy"</strong> menyatakan bahwa rata-rata ketidakpastian `Y` setelah mengetahui `X` selalu lebih kecil atau sama dengan ketidakpastian awal `H(Y)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu audit hasil perhitungan Anda: pastikan `0 ≤ H(Y | X) ≤ H(Y)`. Jika `H(Y | X) &gt; H(Y)`, pasti terjadi kesalahan perhitungan pada distribusi bersyarat atau pembobotan `p(x)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tabel Bab 6.A, `H(Y) = 1,5 bit` dan `H(Y | X) = 1,0 bit ≤ 1,5 bit` (mengetahui `X` memangkas ketidakpastian `Y` rata-rata `0,5 bit`). Sedangkan `H(X) = 1,0 bit` dan `H(X | Y) = 0,5 bit ≤ 1,0 bit` (mengetahui `Y` juga memangkas `0,5 bit` ketidakpastian `X`). Perhatikan besarnya pengurangan (`0,5 bit`) persis sama di kedua arah! Latihan: Jika `H(Y) = 2,1 bit` dan `X` independen terhadap `Y`, berapakah `H(Y | X)`?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada rata-rata `H(Y | X)`; pengecualian untuk satu nilai spesifik `X = x` dikupas di Subbab 6.C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 5.B dengan definisi `I(X; Y)` di Bab 8.A; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengeneralisasikan `H(Y | X) ≤ H(Y)` secara keliru menjadi `H(Y | X = x) ≤ H(Y)` untuk setiap nilai `x` secara individual.</p>
</details>
<details>
<summary><h3>C. Jebakan Klasik: H(Y | X = x) Bisa Lebih Besar dari H(Y) untuk Satu Nilai x</h3></summary>
<p><strong>Catatan:</strong> Fokus: Jebakan Klasik: H(Y | X = x) Bisa Lebih Besar dari H(Y) untuk Satu Nilai x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memberikan contoh tandingan konkret di mana pengamatan spesifik `X = x` justru meningkatkan ketidakpastian `Y`, sementara rata-ratanya tetap turun.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbedaan tajam antara `H(Y | X = x)` (entropi lokal pada satu nilai `x`) dan `H(Y | X)` (rata-rata semua `x`)</li><li>Mengapa ketaksamaan `H(Y | X = x) &gt; H(Y)` sangat mungkin terjadi saat `x` mengungkap kasus yang paling tidak pasti</li><li>Keseimbangan probabilitas: nilai `x` lain yang lebih sering muncul wajib memiliki `H(Y | X = x') &lt; H(Y)` agar rata-rata tetap `≤ H(Y)`</li><li>Contoh nyata dalam diagnosis medis dan keamanan siber</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Bersyarat Lokal</strong> `H(Y | X = x)` dapat melampaui `H(Y)` jika pengamatan `X = x` menggeser distribusi `Y` ke arah distribusi yang lebih seragam daripada priornya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji fenomena ini: cari distribusi `Y` awal yang miring (entropi kecil), lalu buat nilai langka `X = 1` membuat `Y | X=1` menjadi seragam `50:50` (`H = 1 bit`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `X` (uji darah: `0=Negatif, 1=Positif`) dan `Y` (penyakit: `0=Sehat, 1=Sakit`) memiliki `p(0,0) = 0,89`, `p(0,1) = 0,01`, `p(1,0) = 0,05`, `p(1,1) = 0,05`. Marginal `Y`: `p(Sakit) = 0,06`, sehingga `H(Y) = H₂(0,06) ≈ 0,327 bit`. Namun jika tes `X = 1` (Positif, peluang `0,10`), distribusi bersyaratnya `p(Y | X=1) = [0,5; 0,5]`, sehingga `H(Y | X=1) = 1,000 bit &gt; 0,327 bit`! Sementara saat `X = 0` (peluang `0,90`), `H(Y | X=0) = H₂(1/90) ≈ 0,088 bit`. Rata-ratanya `H(Y | X) = 0,90(0,088) + 0,10(1,000) ≈ 0,179 bit ≤ 0,327 bit`. Latihan: Hitung `H(Y | X=1)` bila `p(1,0)=0,02` dan `p(1,1)=0,08`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas entropi bersyarat lokal vs rata-rata; tidak membahas inferensi Bayesian penuh.</p>
<h4>Keterkaitan</h4>
<p>Meluruskan salah kaprah yang sangat sering muncul saat membaca Bab 6.B; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.2 &amp; Contoh §2.2.1; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka ada kesalahan hitung ketika menemukan `H(Y | X = x) &gt; H(Y)` pada satu baris tabel bersyarat.</p>
</details>
<details>
<summary><h3>D. Kasus Deterministik Y = f(X) dan Pemrosesan Fungsi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kasus Deterministik Y = f(X) dan Pemrosesan Fungsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menganalisis entropi bersyarat ketika `Y` merupakan fungsi deterministik dari `X`, termasuk perbedaan fungsi bijektif dan banyak-ke-satu.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika `Y = f(X)`, maka `H(Y | X) = 0` karena begitu `X` diketahui, nilai `Y` pasti 100%</li><li>Sebaliknya, `H(X | Y) = 0` hanya jika `f` bersifat satu-ke-satu (injektif)</li><li>Untuk fungsi banyak-ke-satu, `H(f(X)) ≤ H(X)` karena ada informasi yang terbuang (`H(X | f(X)) &gt; 0`)</li><li>Bukti singkat `H(f(X)) ≤ H(X)` lewat `H(X, f(X)) = H(X) + H(f(X)|X) = H(f(X)) + H(X|f(X))`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemrosesan deterministik `Y = f(X)` tidak pernah menciptakan informasi baru: `H(f(X)) = H(X) - H(X | f(X)) ≤ H(X)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah setiap nilai `x` memetakan ke satu `y` tunggal (`H(Y | X) = 0`). 2) Jika dua `x` berbeda memetakan ke `y` yang sama, hitung `H(X | Y) &gt; 0` sebagai informasi yang hilang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `X ∈ {-2, -1, 1, 2}` seragam (`p = 1/4`, `H(X) = 2 bit`) dan `Y = X² ∈ {1, 4}`. Karena `Y` fungsi deterministik `X`, `H(Y | X) = 0 bit`. Distribusi `Y` adalah `p(1) = 0,5, p(4) = 0,5` sehingga `H(Y) = 1 bit ≤ 2 bit`. Mengapa hilang 1 bit? Karena saat mengetahui `Y = 4`, kita masih ragu apakah `X = 2` atau `-2` (`H(X | Y = 4) = 1 bit`), sehingga `H(X | Y) = 1 bit`. Latihan: Hitung `H(Y)` dan `H(X | Y)` jika `Y = |X| + X` pada domain yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas fungsi deterministik tunggal; rantai Markov stokastik dibahas di Bab 11 (Data-Processing Inequality).</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan awal menuju Bab 7 (Aturan Rantai) dan Bab 11.A; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.2 &amp; §2.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira fungsi transformasi kompleks pada data (seperti hash atau kuadrat) dapat meningkatkan entropi melebihi entropi masukan `H(X)`.</p>
</details>
<details>
<summary><h3>E. Hubungan H(Y | X) dengan Ambiguitas Kanal (Equivocation) dan Error Decoding</h3></summary>
<p><strong>Catatan:</strong> Fokus: Hubungan H(Y | X) dengan Ambiguitas Kanal (Equivocation) dan Error Decoding.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan `H(X | Y)` sebagai ukuran ketidakpastian sinyal terkirim `X` setelah sinyal berderau `Y` diterima di ujung kanal.</p>
<h4>Poin bahasan</h4>
<ul><li>Dalam model komunikasi `X → Kanal → Y`, besaran `H(X | Y)` disebut <em>equivocation</em> (keraguan sisa penerima)</li><li>Sedangkan `H(Y | X)` mengukur derau yang ditambahkan oleh kanal itu sendiri</li><li>Jika kanal tanpa derau (`Y = X`), `H(X | Y) = 0` dan `H(Y | X) = 0`</li><li>Intuisi pemulihan sinyal: makin kecil `H(X | Y)`, makin sedikit bit koreksi tambahan yang dibutuhkan penerima</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Equivocation</strong> `H(X | Y)` adalah rata-rata informasi yang hilang selama transmisi dan harus dipulihkan untuk merekonstruksi pesan `X` dari keluaran kanal `Y`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada matriks kanal `p(y | x)` dan distribusi masukan `p(x)`: 1) Hitung `p(x, y) = p(x)p(y | x)` dan `p(y)`. 2) Hitung `H(X | Y) = H(X, Y) - H(Y)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah bit masukan `X ∈ {0, 1}` berpeluang sama (`H(X) = 1 bit`) dikirim lewat kanal yang membalik bit dengan peluang `p = 0,1` (BSC). Untuk tiap masukan `x`, keluaran `Y` salah dengan peluang `0,1` sehingga `H(Y | X) = H₂(0,1) ≈ 0,469 bit`. Karena masukan simetris, `H(Y) = 1 bit` dan dengan simetri `H(X | Y) = 0,469 bit`. Artinya masih tersisa keraguan `0,469 bit` per simbol mengenai pesan asli `X`. Latihan: Hitung `H(X | Y)` jika bit masukan dikirim lewat kanal ideal tanpa galat (`p = 0`).</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan konseptual `H(X | Y)` pada kanal; perhitungan kapasitas kanal lengkap dibahas di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 6 dengan Bab 11.E (Fano) dan Bab 15 (Kapasitas Kanal); rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian II §11–§12; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §7.1–§7.2.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara `H(Y | X)` (derau kanal yang masuk ke `Y`) dan `H(X | Y)` (keraguan tentang masukan asli `X` setelah melihat `Y`).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Aturan Rantai (Chain Rule) untuk Entropi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan aturan rantai untuk memecah entropi gabungan banyak peubah acak menjadi penjumlahan entropi bersyarat berurutan serta menerapkannya pada data berurutan.</p>
<details>
<summary><h3>A. Penurunan Aturan Rantai Dua Peubah: H(X, Y) = H(X) + H(Y | X)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penurunan Aturan Rantai Dua Peubah: H(X, Y) = H(X) + H(Y | X).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan dan memverifikasi identitas `H(X, Y) = H(X) + H(Y | X) = H(Y) + H(X | Y)` secara aljabar maupun numerik.</p>
<h4>Poin bahasan</h4>
<ul><li>Substitusi `p(x, y) = p(x) p(y | x)` ke dalam definisi `-Σ p(x, y) log₂ p(x, y)`</li><li>Pemisahan logaritma: `log₂ p(x, y) = log₂ p(x) + log₂ p(y | x)`</li><li>Penggunaan marginalisasi `Σ_y p(x, y) = p(x)` untuk memulihkan `H(X)`</li><li>Simetri urutan pengkondisian: hasil akhir sama baik menguraikan `X` dulu maupun `Y` dulu</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Aturan Rantai Dua Peubah</strong> menyatakan bahwa total informasi pasangan `(X, Y)` sama dengan informasi `X` ditambah sisa informasi `Y` setelah `X` diketahui.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `H(X)` dan `H(Y | X)`. 2) Jumlahkan keduanya untuk memperoleh `H(X, Y)`. 3) Uji silang dengan `H(Y) + H(X | Y)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari tabel Bab 6.A: `H(X) = 1,0 bit` dan `H(Y | X) = 1,0 bit`, sehingga `H(X, Y) = 1,0 + 1,0 = 2,0 bit`. Jika dibalik urutannya: `H(Y) = 1,5 bit` dan `H(X | Y) = 0,5 bit`, sehingga `H(X, Y) = 1,5 + 0,5 = 2,0 bit` (identik!). Aturan ini jauh lebih cepat daripada menghitung logaritma semua sel gabungan satu per satu. Latihan: Jika `H(X, Y) = 3,2 bit`, `H(X) = 1,8 bit`, dan `H(Y) = 2,1 bit`, hitung `H(Y | X)` dan `H(X | Y)`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada dua peubah; perluasan ke `n` peubah dibahas di Subbab 7.B.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 5 dan Bab 6 serta menjadi dasar Bab 8; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.5; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `H(X, Y) = H(X) + H(Y)` saat lupa suku bersyarat, atau menulis `H(X, Y) = H(X) + H(X | Y)` (peubah yang sama diulang).</p>
</details>
<details>
<summary><h3>B. Generalisasi Aturan Rantai ke n Peubah Acak</h3></summary>
<p><strong>Catatan:</strong> Fokus: Generalisasi Aturan Rantai ke n Peubah Acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjabarkan `H(X₁, X₂, ..., Xₙ)` menjadi deret penjumlahan `n` suku entropi bersyarat untuk sebarang urutan peubah.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus umum: `H(X₁, ..., Xₙ) = Σ_{i=1}^n H(Xᵢ | X₁, ..., Xᵢ₋₁)`</li><li>Bukti induksi matematika dari aturan rantai dua peubah</li><li>Kasus khusus i.i.d. (independen &amp; terdistribusi identik): `H(X₁, ..., Xₙ) = n H(X₁)`</li><li>Kebebasan memilih permutasi indeks peubah untuk menyederhanakan perhitungan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Aturan Rantai Umum</strong> memfaktorkan entropi gabungan `n` peubah menjadi penjumlahan ketidakpastian baru yang disumbangkan tiap peubah secara berurutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih urutan pengamatan `X₁, X₂, ..., Xₙ` yang paling memudahkan pencarian peluang bersyaratnya. 2) Hitung `H(X₁)`, lalu `H(X₂ | X₁)`, dan seterusnya. 3) Jumlahkan seluruh suku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga bit berurutan `(X₁, X₂, X₃)` dihasilkan demikian: `X₁` koin adil (`H(X₁) = 1 bit`), `X₂` menyalin `X₁` dengan peluang salah `0,1` (`H(X₂ | X₁) = H₂(0,1) ≈ 0,469 bit`), dan `X₃ = X₁ ⊕ X₂` (XOR deterministik, `H(X₃ | X₁, X₂) = 0 bit`). Total entropi gabungannya adalah `1 + 0,469 + 0 = 1,469 bit`—jauh di bawah `3 bit` jika dikira independen. Latihan: Berapakah `H(X₁, X₂, X₃)` jika `X₃` juga koin adil independen dari `X₁, X₂`?</p>
<h4>Batas Cakupan</h4>
<p>Membahas `n` peubah hingga; kasus limit `n → ∞` pada proses stokastik dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin hitung untuk Bab 12 (AEP) dan Bab 13 (Laju Entropi); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.5.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan `Xᵢ` yang sama ke sisi kiri dan kanan garis syarat (`H(X₂ | X₁, X₂)`), yang nilainya selalu `0`.</p>
</details>
<details>
<summary><h3>C. Aturan Rantai untuk Entropi Bersyarat H(X, Y | Z)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Aturan Rantai untuk Entropi Bersyarat H(X, Y | Z).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan aturan rantai ketika seluruh besaran masih dikondisikan oleh peubah ketiga `Z`.</p>
<h4>Poin bahasan</h4>
<ul><li>Identitas: `H(X, Y | Z) = H(X | Z) + H(Y | X, Z)`</li><li>Setiap identitas entropi tetap sah jika seluruh sukunya diberi syarat tambahan `| Z` yang sama</li><li>Subaditivitas bersyarat: `H(X, Y | Z) ≤ H(X | Z) + H(Y | Z)`</li><li>Makna independensi bersyarat (`X ⊥ Y | Z`): terjadi bila `H(Y | X, Z) = H(Y | Z)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Aturan Rantai Bersyarat</strong> menguraikan ketidakpastian sisa `(X, Y)` setelah `Z` diketahui menjadi `H(X | Z) + H(Y | X, Z)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan identitas bersyarat, cukup terapkan aturan rantai biasa untuk tiap nilai `Z = z`, lalu ambil rata-rata tertimbang terhadap `p(z)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `Z ∈ {0, 1}` berpeluang `0,5`. Saat `Z = 0`, `X` dan `Y` adalah dua koin adil independen (`H(X|Z=0) = 1, H(Y|X,Z=0) = 1`). Saat `Z = 1`, `X` koin adil (`H(X|Z=1) = 1`) dan `Y = X` (`H(Y|X,Z=1) = 0`). Maka `H(X | Z) = 1,0 bit`, `H(Y | X, Z) = 0,5(1) + 0,5(0) = 0,5 bit`, sehingga `H(X, Y | Z) = 1,0 + 0,5 = 1,5 bit`. Latihan: Hitung `H(Y | Z)` pada contoh ini dan bandingkan dengan `H(Y | X, Z)`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengkondisian tiga peubah; tidak membahas graf model probabilistik (Bayesian Network) secara luas.</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada aturan rantai Mutual Information (Bab 8.D) dan Data-Processing Inequality (Bab 11.A); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.5.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan `Z` dari salah satu suku secara tidak konsisten, misalnya menulis `H(X, Y | Z) = H(X) + H(Y | X, Z)`.</p>
</details>
<details>
<summary><h3>D. Aplikasi pada Urutan Biner Bergantung (Rantai Ketergantungan Sederhana)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Aplikasi pada Urutan Biner Bergantung (Rantai Ketergantungan Sederhana).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung entropi total pesan sekuensial di mana setiap simbol hanya bergantung pada simbol tepat sebelumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Reduksi rantai Markov orde-1: `H(Xᵢ | X₁, ..., Xᵢ₋₁) = H(Xᵢ | Xᵢ₋₁)`</li><li>Formula efisien panjang `n`: `H(X₁, ..., Xₙ) = H(X₁) + Σ_{i=2}^n H(Xᵢ | Xᵢ₋₁)`</li><li>Perbandingan biaya komputasi: menghitung `2ⁿ` sel gabungan vs `n - 1` matriks transisi `2×2`</li><li>Contoh deret bit sensor gerak yang jarang berubah keadaan (run-length tinggi)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada <strong>Urutan Bergantung Orde-1</strong>, sejarah sebelum `Xᵢ₋₁` menjadi redundan setelah `Xᵢ₋₁` diketahui, sehingga suku syarat pada aturan rantai menyusut drastis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `H(X₁)`. 2) Hitung `H(Xᵢ | Xᵢ₋₁)` dari matriks transisi. 3) Kalikan dengan `(n - 1)` jika transisinya stasioner.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sensor pintu mengirim 1 bit tiap menit selama 10 menit (`n = 10`). Awalnya `p(X₁=0) = p(X₁=1) = 0,5` (`H(X₁) = 1 bit`). Peluang pintu berubah keadaan pada menit berikutnya hanya `0,05` (`H(Xᵢ | Xᵢ₋₁) = H₂(0,05) ≈ 0,2864 bit`). Maka total entropi 10 menit adalah `1 + 9(0,2864) ≈ 3,578 bit` (jauh lebih hemat dari `10 bit`!). Latihan: Hitung entropi total untuk `n = 20` menit dengan peluang berubah keadaan `0,1`.</p>
<h4>Batas Cakupan</h4>
<p>Mengenalkan struktur Markov orde-1 secara terbatas pada panjang `n` hingga; teori proses stasioner dan laju limit dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 5.E dengan Bab 13.C; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §4.1–§4.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan `n · H(X₂ | X₁)` tanpa menyertakan `H(X₁)` sebagai suku awal (kehilangan entropi keadaan inisial).</p>
</details>
<details>
<summary><h3>E. Mengurutkan Peubah untuk Menyederhanakan Perhitungan Entropi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mengurutkan Peubah untuk Menyederhanakan Perhitungan Entropi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih urutan dekomposisi aturan rantai yang paling sederhana untuk menghindari perhitungan bersyarat yang rumit.</p>
<h4>Poin bahasan</h4>
<ul><li>Fleksibilitas aturan rantai: `H(X, Y) = H(X) + H(Y | X) = H(Y) + H(X | Y)`</li><li>Trik praktis: selalu tempatkan peubah penyebab / masukan di depan jika relasi `Y = f(X, N)` diketahui secara eksplisit</li><li>Contoh menghitung `H(X, X + Z)` di mana `X` dan `Z` independen</li><li>Mengapa menghitung `H(X + Z)` langsung sering sulit, sedangkan `H(X) + H(X + Z | X) = H(X) + H(Z)` sangat mudah</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Trik Pembalikan Rantai</strong> memanfaatkan kesetaraan `H(X) + H(Y | X) = H(Y) + H(X | Y)` untuk memilih sisi yang memiliki struktur probabilitas paling sederhana.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi peubah pembentuk `X` dan derau `Z`. 2) Dekomposisi `H(X, Y)` dimulai dari `X` sehingga `H(Y | X)` tereduksi menjadi `H(Z)`. 3) Jika butuh `H(X | Y)`, pakai `H(X, Y) - H(Y)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `X ∈ {0, 1}` koin adil dan `Z ∈ {0, 1}` independen dengan `p(Z=1) = 0,2`, lalu didefinisikan `Y = X + Z ∈ {0, 1, 2}`. Hitung `H(X, Y)`! Alih-alih menyusun tabel `2×3` dari nol, gunakan aturan rantai: `H(X, Y) = H(X) + H(Y | X)`. Jika `X` diketahui, satu-satunya ketidakpastian pada `Y = X + Z` hanyalah `Z`, sehingga `H(Y | X) = H(Z) = H₂(0,2) ≈ 0,7219 bit`. Maka `H(X, Y) = 1 + 0,7219 = 1,7219 bit` dalam 2 baris! Latihan: Jika `Y` berdistribusi `[0,4; 0,5; 0,1]`, hitung `H(X | Y)` dari `H(X, Y) - H(Y)`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada trik aljabar penjumlahan/fungsi dua peubah diskret.</p>
<h4>Keterkaitan</h4>
<p>Menjadi teknik pemecahan soal standar untuk Bab 8 dan Bab 15; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.5 &amp; Soal §2.14.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan diri menghitung distribusi marginal `p(y)` yang rumit lebih dahulu sebelum memeriksa apakah `H(Y | X)` sudah langsung diketahui.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Informasi Timbal Balik (Mutual Information) I(X; Y)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas besaran sentral komunikasi: Informasi Timbal Balik I(X; Y) yang mengukur seberapa banyak informasi tentang X yang dibawa oleh Y (dan sebaliknya), lengkap dengan simetri, diagram Venn, dan batasannya.</p>
<details>
<summary><h3>A. Definisi I(X; Y) dan Kesetaraan Empat Bentuk Rumus</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi I(X; Y) dan Kesetaraan Empat Bentuk Rumus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung `I(X; Y)` menggunakan keempat bentuk aljabar yang setara serta memverifikasi kekonsistenannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Bentuk pengurangan ketidakpastian: `I(X; Y) = H(X) - H(X | Y) = H(Y) - H(Y | X)`</li><li>Bentuk gabungan: `I(X; Y) = H(X) + H(Y) - H(X, Y)`</li><li>Bentuk divergensi langsung: `I(X; Y) = Σ_{x, y} p(x, y) log₂(p(x, y) / (p(x)p(y)))`</li><li>Makna fisik: jumlah bit informasi yang saling dibagikan antara `X` dan `Y`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Informasi Timbal Balik</strong> `I(X; Y)` adalah reduksi rata-rata ketidakpastian suatu peubah acak akibat mengetahui peubah acak lainnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih bentuk tercepat dari data yang tersedia (jika punya `H(X)` dan `H(X|Y)`, pakai pengurangan; jika punya tabel, pakai `H(X)+H(Y)-H(X,Y)`). 2) Pastikan hasilnya simetris.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari tabel Bab 1.D (`p(0,0)=p(1,1)=0,4; p(0,1)=p(1,0)=0,1`): marginal `p(X) = [0,5; 0,5]` (`H(X)=1`) dan `p(Y) = [0,5; 0,5]` (`H(Y)=1`). Untuk tiap `x`, `p(Y|X=x)` adalah `[0,8; 0,2]` sehingga `H(Y | X) = H₂(0,2) ≈ 0,7219 bit`. Maka `I(X; Y) = H(Y) - H(Y | X) = 1 - 0,7219 = 0,2781 bit`. Uji dengan rumus gabungan: `H(X, Y) = 2(0,4×1,3219) + 2(0,1×3,3219) = 1,7219 bit`, sehingga `1 + 1 - 1,7219 = 0,2781 bit` (cocok!). Latihan: Hitung `I(X; Y)` bila `p(0,0)=p(1,1)=0,5`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Mutual Information diskret dua peubah; hubungan dengan `D_KL` didalami di Bab 9.E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi kapasitas kanal (Bab 15) dan seleksi fitur; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.3–§2.4; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `I(X; Y)` sama dengan koefisien korelasi Pearson (korelasi Pearson `0` bisa tetap memiliki `I(X; Y) &gt; 0` jika hubungannya non-linear, misal `Y = X²` pada `X` simetris).</p>
</details>
<details>
<summary><h3>B. Simetri I(X; Y) = I(Y; X), Non-Negativitas, dan Batas Atas</h3></summary>
<p><strong>Catatan:</strong> Fokus: Simetri I(X; Y) = I(Y; X), Non-Negativitas, dan Batas Atas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa `I(X; Y)` simetris, selalu non-negatif, dan dibatasi oleh `min(H(X), H(Y))`, serta mengidentifikasi kasus `I(X; X) = H(X)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Simetri sempurna: `I(X; Y) = I(Y; X)` (berbeda dengan `H(X | Y) ≠ H(Y | X)`)</li><li>Non-negativitas `I(X; Y) ≥ 0`, dengan `I(X; Y) = 0` jika dan hanya jika `X` dan `Y` independen</li><li>Batas atas: `I(X; Y) ≤ min(H(X), H(Y))` karena `H(X | Y) ≥ 0` dan `H(Y | X) ≥ 0`</li><li>Informasi diri sebagai kasus khusus: `I(X; X) = H(X) - H(X | X) = H(X)` (sehingga entropi sering disebut <em>self-information</em> rata-rata)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Informasi Timbal Balik memenuhi `0 ≤ I(X; Y) ≤ min(H(X), H(Y))`, bersifat simetris, dan bernilai nol tepat saat `X` dan `Y` saling bebas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu cek hasil hitungan `I(X; Y)`: harus `≥ 0` dan tidak boleh melampaui `H(X)` maupun `H(Y)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika `X` melempar koin adil (`H(X) = 1 bit`) dan `Y` adalah hasil lemparan dadu 6 sisi (`H(Y) = 2,585 bit`) yang didefinisikan sebagai `Y = 1..3` jika `X=0` dan `Y = 4..6` jika `X=1`, maka `I(X; Y)` tidak mungkin melebihi `min(1; 2,585) = 1 bit`. Faktanya, mengetahui `Y` langsung menentukan `X` (`H(X | Y) = 0`), sehingga `I(X; Y) = 1 - 0 = 1 bit`. Latihan: Jika `H(X) = 2,5 bit`, `H(Y) = 1,2 bit`, dan `I(X; Y) = 1,4 bit`, jelaskan mengapa laporan tersebut pasti salah.</p>
<h4>Batas Cakupan</h4>
<p>Membahas sifat dasar dua peubah diskret; kecekungan/kecembungan `I(X; Y)` terhadap distribusi kanal dipakai di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 8.A dan mencegah kesalahan hasil di Bab 15; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.4 &amp; §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `I(X; Y)` bisa bernilai negatif pada dua peubah acak (padahal untuk 2 peubah, `I(X; Y) ≥ 0` selalu berlaku; yang bisa negatif adalah `I(X; Y; Z)` untuk 3 peubah).</p>
</details>
<details>
<summary><h3>C. Diagram Venn Entropi dan Jebakan Tiga Peubah I(X; Y; Z)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Diagram Venn Entropi dan Jebakan Tiga Peubah I(X; Y; Z).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan diagram Venn dua peubah untuk memvisualisasikan `H(X)`, `H(Y)`, `H(X|Y)`, `H(Y|X)`, `H(X,Y)`, dan `I(X;Y)`, serta menyadari batasnya pada 3 peubah.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan wilayah Venn 2 peubah: lingkaran kiri `H(X)`, kanan `H(Y)`, irisan `I(X; Y)`, sabit kiri `H(X|Y)`, sabit kanan `H(Y|X)`, gabungan `H(X, Y)`</li><li>Kegunaan diagram Venn 2 peubah untuk mengingat semua identitas penjumlahan secara visual</li><li>Jebakan 3 peubah: definisi interaksi `I(X; Y; Z) = I(X; Y) - I(X; Y | Z)` dapat bernilai negatif!</li><li>Contoh klasik XOR (`X, Y` koin adil independen, `Z = X ⊕ Y`): `I(X; Y) = 0`, tetapi `I(X; Y | Z) = 1`, sehingga `I(X; Y; Z) = -1 bit`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Diagram Venn Entropi</strong> adalah alat bantu visual yang valid untuk dua peubah, namun irisan pusat pada tiga peubah (`I(X; Y; Z)`) tidak lagi seperti luas himpunan karena bisa negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan diagram Venn hanya untuk memeriksa identitas 2 peubah (`H(X,Y) = H(X|Y) + I(X;Y) + H(Y|X)`). Untuk 3 peubah, selalu kembali ke aturan rantai aljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada gerbang XOR dengan `X, Y ~ Bernoulli(0,5)` independen dan `Z = X ⊕ Y`: `I(X; Y) = 0 bit` (saling bebas). Namun jika `Z` diketahui (misal `Z = 1`), maka `Y = 1 - X`, sehingga mengetahui `X` langsung menentukan `Y` (`I(X; Y | Z) = 1 bit`). Jadi `I(X; Y; Z) = 0 - 1 = -1 bit &lt; 0`. Latihan: Hitung `H(X, Y, Z)` dan cek apakah tiap pasangan `(X, Z)` dan `(Y, Z)` juga independen pada contoh XOR ini.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memperingatkan jebakan diagram Venn 3 peubah tanpa mendalami teori informasi multivariat (synergy/redundancy decomposition).</p>
<h4>Keterkaitan</h4>
<p>Menjaga akurasi intuisi visual sebelum masuk ke Bab 8.D dan Bab 11; rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §8.1 &amp; Soal §8.7.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar diagram Venn 3 lingkaran dan menyimpulkan bahwa semua wilayahnya pasti bernilai `≥ 0`.</p>
</details>
<details>
<summary><h3>D. Informasi Timbal Balik Bersyarat I(X; Y | Z) dan Aturan Rantai</h3></summary>
<p><strong>Catatan:</strong> Fokus: Informasi Timbal Balik Bersyarat I(X; Y | Z) dan Aturan Rantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung `I(X; Y | Z)` dan menerapkan aturan rantai informasi timbal balik `I(X, Y; Z) = I(X; Z) + I(Y; Z | X)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi `I(X; Y | Z) = H(X | Z) - H(X | Y, Z) ≥ 0`</li><li>Aturan rantai: `I(X₁, ..., Xₙ; Y) = Σ_{i=1}^n I(Xᵢ; Y | X₁, ..., Xᵢ₋₁)`</li><li>Fakta penting: `I(X; Y | Z)` bisa lebih besar maupun lebih kecil daripada `I(X; Y)`</li><li>Contoh kapan `I(X; Y | Z) &gt; I(X; Y)` (explaining away / kasus XOR Bab 8.C) vs `I(X; Y | Z) &lt; I(X; Y)` (rantai Markov)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Informasi Timbal Balik Bersyarat</strong> `I(X; Y | Z)` mengukur informasi yang masih dibagi oleh `X` dan `Y` setelah peubah ketiga `Z` diketahui.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `H(X | Z)` dan `H(X | Y, Z)` memakai aturan rantai bersyarat (Bab 7.C). 2) Kurangkan keduanya untuk mendapat `I(X; Y | Z) ≥ 0`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `Z` adalah koin adil, `X = Z ⊕ N₁`, dan `Y = Z ⊕ N₂` dengan derau independen kecil (`p = 0,1`). Tanpa tahu `Z`, `X` dan `Y` berkorelasi positif sehingga `I(X; Y) &gt; 0`. Namun begitu `Z` diketahui, sisa ketidakpastian `X` hanyalah `N₁` dan `Y` hanyalah `N₂` yang saling bebas, sehingga `I(X; Y | Z) = 0 &lt; I(X; Y)`. Latihan: Bandingkan `I(X; Y)` dan `I(X; Y | Z)` jika `X, Y` independen dan `Z = X + Y`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas 3 peubah sebagai dasar analisis rantai Markov di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alat pembuktian utama Data-Processing Inequality (Bab 11.A); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `I(X; Y | Z) ≤ I(X; Y)` selalu berlaku seperti `H(X | Z) ≤ H(X)` (keliru besar: pengkondisian dapat *memunculkan* ketergantungan baru seperti pada kasus XOR atau collider).</p>
</details>
<details>
<summary><h3>E. Pointwise Mutual Information (PMI) dan Aplikasi Seleksi Fitur</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pointwise Mutual Information (PMI) dan Aplikasi Seleksi Fitur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung PMI untuk pasangan simbol spesifik `(x, y)` dan menerapkan `I(X; Y)` untuk menyaring fitur informatif dalam data.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi `PMI(x; y) = log₂(p(x, y) / (p(x)p(y)))`: kontribusi individu sebelum dirata-ratakan menjadi `I(X; Y) = E[PMI(X; Y)]`</li><li>Berbeda dengan `I(X; Y) ≥ 0`, `PMI(x; y)` bisa bernilai negatif (pasangan muncul lebih jarang daripada kebetulan)</li><li>Aplikasi PMI pada kolokasi kata (misal "kuala" + "lumpur") dan seleksi fitur berbasis Mutual Information</li><li>Contoh numerik pemeringkatan dua kandidat fitur berdasarkan `I(Fitur; Label)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Pointwise Mutual Information (PMI)</strong> mengukur seberapa sering pasangan nilai spesifik `(x, y)` muncul bersama dibanding jika `X` dan `Y` saling bebas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `p(x, y)`, `p(x)`, dan `p(y)`. 2) Evaluasi `log₂(p(x,y) / (p(x)p(y)))` untuk PMI lokal. 3) Untuk seleksi fitur, hitung `I(Fᵢ; Y)` dan pilih fitur dengan nilai tertinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam korpus kata, `p("kuala") = 0,001`, `p("lumpur") = 0,002`, dan `p("kuala", "lumpur") = 0,0008`. Jika independen, peluang gabungannya hanya `0,001 × 0,002 = 2 × 10⁻⁶`. Maka `PMI("kuala"; "lumpur") = log₂(0,0008 / 0,000002) = log₂(400) ≈ 8,64 bit` (asosiasi sangat kuat!). Sebaliknya, jika `p(x, y) &lt; p(x)p(y)`, PMI bernilai negatif. Latihan: Hitung `PMI(0; 1)` dari tabel Bab 1.D (`p(0,1)=0,1; p(X=0)=0,5; p(Y=1)=0,5`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi PMI dan prinsip seleksi fitur; algoritma pemrosesan bahasa alami lanjutan di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8 dengan aplikasi sains data dan Bab 9 (KL Divergence); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka nilai PMI negatif berarti salah hitung, padahal PMI negatif wajar terjadi saat dua simbol saling menghindari (`p(x, y) &lt; p(x)p(y)`).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Divergensi Kullback-Leibler (Relative Entropy) D_KL(P || Q)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ukuran ketidakcocokan antara distribusi sejati P dan distribusi model Q, membuktikan non-negativitasnya lewat Ketaksamaan Gibbs, serta membedahnya terhadap jarak metrik dan Jensen-Shannon.</p>
<details>
<summary><h3>A. Definisi Divergensi KL dan Makna Penalti Bit Pemodelan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Divergensi KL dan Makna Penalti Bit Pemodelan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung `D_KL(P || Q)` dan menafsirkannya sebagai rata-rata bit ekstra yang terbuang akibat memakai model `Q` padahal distribusi sejatinya `P`.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus: `D_KL(P || Q) = Σ_{x ∈ 𝒳} p(x) log₂(p(x) / q(x))`</li><li>Interpretasi operasional: selisih panjang rata-rata ideal memakai kode yang disetel untuk `Q` (`-log₂ q(x)`) dibanding kode optimal untuk `P` (`-log₂ p(x)`)</li><li>Konvensi batas: `0 log(0 / q) = 0`, sedangkan `p log(p / 0) = +∞` untuk `p &gt; 0`</li><li>Peran sentral dalam statistik, pemodelan generatif, dan kompresi adaptif</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Divergensi Kullback-Leibler (Entropi Relatif)</strong> `D_KL(P || Q)` mengukur ketidakcocokan berarah dari distribusi model `Q` terhadap distribusi acuan `P`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan dukungan `P` tercakup di `Q`. 2) Untuk setiap `p(x) &gt; 0`, hitung `p(x) log₂(p(x) / q(x))`. 3) Jumlahkan seluruh suku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Distribusi sejati `P = [0,5; 0,5]` dimodelkan dengan `Q = [0,25; 0,75]`. Maka `D_KL(P || Q) = 0,5 log₂(0,5 / 0,25) + 0,5 log₂(0,5 / 0,75) = 0,5(1) + 0,5(-0,5850) ≈ 0,5 - 0,2925 = 0,2075 bit`. Artinya penggunaan model `Q` menyebabkan pemborosan `0,2075 bit` per simbol dibanding model sejati `P`. Latihan: Hitung `D_KL(Q || P)` untuk pasangan distribusi yang sama dan bandingkan hasilnya!</p>
<h4>Batas Cakupan</h4>
<p>Membahas divergensi KL diskret; versi kontinu disinggung singkat pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menjadi inti Bab 10 (Cross-Entropy) dan jembatan balik ke Bab 8 (`I(X; Y)`); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.3; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira suku negatif seperti `0,5 log₂(0,5 / 0,75) ≈ -0,2925` berarti hasil akhir bisa negatif; setelah seluruh suku dijumlahkan, total `D_KL(P || Q)` selalu `≥ 0`.</p>
</details>
<details>
<summary><h3>B. Ketaksamaan Informasi (Gibbs): D_KL(P || Q) ≥ 0 dan Syarat Kesetaraan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Ketaksamaan Informasi (Gibbs): D_KL(P || Q) ≥ 0 dan Syarat Kesetaraan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan `D_KL(P || Q) ≥ 0` dengan syarat kesetaraan `P = Q` menggunakan Ketaksamaan Jensen atau Log-Sum Inequality.</p>
<h4>Poin bahasan</h4>
<ul><li>Ketaksamaan Gibbs (Information Inequality): `D_KL(P || Q) ≥ 0` untuk semua PMF `P, Q`</li><li>Kesetaraan `D_KL(P || Q) = 0` tercapai jika dan hanya jika `p(x) = q(x)` untuk semua `x`</li><li>Bukti via Jensen: `-D_KL(P || Q) = Σ p(x) log₂(q(x)/p(x)) ≤ log₂(Σ p(x) · q(x)/p(x)) = log₂(Σ q(x)) ≤ log₂ 1 = 0`</li><li>Bukti alternatif lewat Log-Sum Inequality sebagai alat bantu serbaguna</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Ketaksamaan Gibbs</strong> menjamin bahwa tidak ada model `Q` yang dapat mengalahkan distribusi sejati `P` dalam hal efisiensi bit rata-rata (`D_KL(P || Q) ≥ 0`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan `-D_KL(P || Q) = E_P[log₂(Q(X)/P(X))]` lalu terapkan Jensen pada `log₂` untuk membuktikan `D_KL ≥ 0` secara ringkas dalam 3 baris.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengapa `D_KL(P || Q) = 0` hanya jika `P = Q`? Karena `log₂` cekung ketat, kesetaraan Jensen hanya terjadi jika `q(x)/p(x)` bernilai konstan `c` untuk semua `x ∈ supp(P)`. Karena `Σ q(x) = 1` dan `Σ p(x) = 1`, konstanta `c` wajib bernilai `1`, yakni `q(x) = p(x)`. Latihan: Buktikan `D_KL(P || U) = log₂ |𝒳| - H(P)` untuk distribusi seragam `U`, lalu simpulkan ulang batas atas `H(P) ≤ log₂ |𝒳|`!</p>
<h4>Batas Cakupan</h4>
<p>Membahas bukti untuk distribusi diskret; bukti integral kontinu analog memakai fungsi kerapatan.</p>
<h4>Keterkaitan</h4>
<p>Langsung membuktikan non-negativitas `I(X; Y)` di Bab 9.E; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.6–§2.7; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan `q(x)` di luar `supp(P)` dan mengira `Σ_{x ∈ supp(P)} q(x)` selalu sama dengan `1` (bisa `≤ 1`, yang tetap membuat `log₂(≤ 1) ≤ 0`).</p>
</details>
<details>
<summary><h3>C. Asimetri D_KL(P || Q) ≠ D_KL(Q || P) dan Alasan Bukan Metrik Jarak</h3></summary>
<p><strong>Catatan:</strong> Fokus: Asimetri D_KL(P || Q) ≠ D_KL(Q || P) dan Alasan Bukan Metrik Jarak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan secara numerik mengapa `D_KL` tidak simetris serta tidak memenuhi ketaksamaan segitiga sehingga bukan jarak metrik sejati.</p>
<h4>Poin bahasan</h4>
<ul><li>Dua pelanggaran aksioma metrik: tidak simetris (`D_KL(P || Q) ≠ D_KL(Q || P)`) dan gagal memenuhi ketaksamaan segitiga</li><li>Perbedaan perilaku optimasi: <em>forward KL</em> `D_KL(P || Q)` (mean-seeking / mode-covering) vs <em>reverse KL</em> `D_KL(Q || P)` (mode-seeking)</li><li>Contoh numerik asimetri pada distribusi yang sama</li><li>Mengapa istilah resminya "divergensi", bukan "jarak KL"</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Asimetri KL</strong> berarti menukar posisi acuan `P` dan aproksimasi `Q` menghasilkan nilai penalti dan perilaku aproksimasi yang berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu perjelas mana distribusi sejati/data (`P`) dan mana distribusi model (`Q`) sebelum menulis `D_KL(P || Q)` atau `D_KL(Q || P)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari latihan Subbab 9.A (`P = [0,5; 0,5]`, `Q = [0,25; 0,75]`): `D_KL(P || Q) ≈ 0,2075 bit`. Sekarang hitung kebalikannya: `D_KL(Q || P) = 0,25 log₂(0,25 / 0,5) + 0,75 log₂(0,75 / 0,5) = 0,25(-1) + 0,75(0,5850) ≈ -0,25 + 0,4387 = 0,1887 bit ≠ 0,2075 bit`. Terbukti tidak simetris! Latihan: Cari tiga distribusi `P, Q, R` sederhana untuk menunjukkan ketaksamaan segitiga `D_KL(P || R) ≤ D_KL(P || Q) + D_KL(Q || R)` juga dapat dilanggar.</p>
<h4>Batas Cakupan</h4>
<p>Membahas asimetri pada distribusi diskret; aplikasi lanjut pada Variational Inference hanya disinggung secara konseptual.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alasan lahirnya Jensen-Shannon Divergence di Subbab 9.F; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.3; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut `D_KL` sebagai "jarak" lalu mengasumsikan `D_KL(P || Q) = D_KL(Q || P)` atau menggunakannya pada algoritma klastering yang mensyaratkan ketaksamaan segitiga.</p>
</details>
<details>
<summary><h3>D. Kasus Tak Berhingga (q(x) = 0 saat p(x) &gt; 0) dan Teknik Smoothing</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kasus Tak Berhingga (q(x) = 0 saat p(x) &gt; 0) dan Teknik Smoothing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani kasus `supp(P) ⊄ supp(Q)` yang menyebabkan `D_KL(P || Q) = +∞` serta menjelaskan peran Laplace smoothing.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika ada `x` dengan `p(x) &gt; 0` namun `q(x) = 0`, maka `p(x) log₂(p(x)/0) = +∞`</li><li>Makna kompresi: model `Q` menganggap kejadian mustahil (`0` bit kode tidak tersedia), sehingga saat simbol itu muncul kode gagal total</li><li>Solusi praktis: <em>additive (Laplace) smoothing</em> `q'(x) = (count(x) + α) / (N + α|𝒳|)`</li><li>Mengapa `D_KL(P || Q) = +∞` sementara `D_KL(Q || P)` bisa tetap berhingga</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Divergensi Tak Berhingga</strong> muncul saat model `Q` menetapkan peluang nol mutlak pada peristiwa yang memiliki peluang positif di distribusi acuan `P`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji syarat `supp(P) ⊆ supp(Q)`. 2) Jika dilanggar pada distribusi empiris akibat sampel terbatas, terapkan smoothing atau pakai Jensen-Shannon Divergence.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `P = [0,5; 0,5]` dan `Q = [1,0; 0,0]`. Maka `D_KL(P || Q) = 0,5 log₂(0,5/1) + 0,5 log₂(0,5/0) = -0,5 + ∞ = +∞`. Sebaliknya, `D_KL(Q || P) = 1,0 log₂(1,0/0,5) + 0 = 1,0 bit` (berhingga!). Jika `Q` dihaluskan sedikit menjadi `[0,99; 0,01]`, `D_KL(P || Q) = 0,5 log₂(0,5 / 0,99) + 0,5 log₂(0,5 / 0,01) ≈ -0,493 + 2,822 = 2,329 bit` (berhingga). Latihan: Hitung `D_KL(P || Q)` setelah smoothing `Q = [0,9; 0,1]` terhadap `P = [0,5; 0,5]`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penanganan nol pada `D_KL`; estimasi entropi empiris dari sampel kecil dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 3.B (`0 log 0`) dengan Bab 10 (stabilitas numerik loss ML) dan Bab 17; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan suku dengan `q(x) = 0` seolah-olah nol seperti `0 log 0 = 0`, padahal `p(x) &gt; 0` dan `q(x) = 0` bernilai `+∞`.</p>
</details>
<details>
<summary><h3>E. Hubungan I(X; Y) = D_KL(P_{X,Y} || P_X ⊗ P_Y)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Hubungan I(X; Y) = D_KL(P_{X,Y} || P_X ⊗ P_Y).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan Informasi Timbal Balik sebagai Divergensi KL antara distribusi gabungan sejati dan produk marginalnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Identitas penyatu: `I(X; Y) = D_KL(p(x, y) || p(x)p(y))`</li><li>Makna geometris: `I(X; Y)` adalah penalti bit akibat berasumsi keliru bahwa `X` dan `Y` independen (`p(x)p(y)`) padahal sebenarnya bergantung (`p(x, y)`)</li><li>Bukti otomatis non-negativitas `I(X; Y) ≥ 0` dan syarat `I(X; Y) = 0 ⇔ X ⊥ Y` langsung dari Ketaksamaan Gibbs</li><li>Generalisasi ke banyak peubah (Total Correlation): `D_KL(p(x₁,...,xₙ) || Π p(xᵢ))`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kesatuan I(X; Y) dan D_KL</strong> menegaskan bahwa Informasi Timbal Balik tidak lain adalah Divergensi KL yang mengukur seberapa jauh `(X, Y)` menyimpang dari independensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan `I(X; Y) ≥ 0` dan `I(X; Y) = 0 ⇔ X ⊥ Y`, tulis `I(X; Y) = D_KL(p(x,y) || p(x)p(y))` lalu terapkan Ketaksamaan Gibbs (Subbab 9.B).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tabel Bab 1.D (`p(0,0)=p(1,1)=0,4; p(0,1)=p(1,0)=0,1`), produk marginal independennya seragam `p(x)p(y) = 0,25` di keempat sel. Menghitung `D_KL(P_{X,Y} || P_X P_Y)`: `2 × 0,4 log₂(0,4/0,25) + 2 × 0,1 log₂(0,1/0,25) ≈ 0,8(0,6781) + 0,2(-1,3219) ≈ 0,5425 - 0,2644 = 0,2781 bit`—sama persis dengan `I(X; Y)` di Bab 8.A! Latihan: Verifikasi hal yang sama bila tabel gabungan adalah `[0,5, 0; 0, 0,5]`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada dua peubah dan penyatuan konsep `I` dan `D_KL`.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 8 dan Bab 9 menjadi satu kerangka matematis; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.3 &amp; §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Membalik urutan argumen menjadi `D_KL(p(x)p(y) || p(x, y))` yang menghasilkan besaran berbeda (Lautum Information, bukan Mutual Information).</p>
</details>
<details>
<summary><h3>F. Divergensi Jensen-Shannon (JSD): Versi Simetris dan Berhingga</h3></summary>
<p><strong>Catatan:</strong> Fokus: Divergensi Jensen-Shannon (JSD): Versi Simetris dan Berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung Divergensi Jensen-Shannon `D_JS(P || Q)` dan menjelaskan mengapa `D_JS` selalu simetris, berhingga (`0 ≤ D_JS ≤ 1 bit`), dan akarnya menjadi metrik.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi: `D_JS(P || Q) = ½ D_KL(P || M) + ½ D_KL(Q || M)` dengan distribusi tengah `M = ½(P + Q)`</li><li>Bentuk setara berbasis entropi: `D_JS(P || Q) = H(½(P + Q)) - ½(H(P) + H(Q))`</li><li>Keunggulan mutlak: simetris (`D_JS(P || Q) = D_JS(Q || P)`), selalu berhingga bahkan saat `supp(P) ≠ supp(Q)`, dan `0 ≤ D_JS ≤ 1 bit`</li><li>Akar kuadratnya `√D_JS(P || Q)` memenuhi seluruh aksioma metrik jarak termasuk ketaksamaan segitiga</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Divergensi Jensen-Shannon (JSD)</strong> adalah perataan simetris divergensi KL terhadap campuran tengah `M = ½(P + Q)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `M = ½(P + Q)`. 2) Hitung `H(M)`, `H(P)`, dan `H(Q)`. 3) Evaluasi `D_JS = H(M) - ½(H(P) + H(Q))` (lebih cepat daripada dua kali `D_KL`!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `P = [1, 0]` dan `Q = [0, 1]` (dukungan terpisah total, di mana `D_KL(P || Q) = +∞`): `M = [0,5; 0,5]`, sehingga `H(M) = 1 bit`, `H(P) = 0`, `H(Q) = 0`. Maka `D_JS(P || Q) = 1 - ½(0 + 0) = 1,0 bit` (berhingga dan tepat mencapai batas maksimumnya!). Untuk `P = [0,5; 0,5]` dan `Q = [0,25; 0,75]`, `M = [0,375; 0,625]` (`H(M) ≈ 0,9544`), `H(P) = 1`, `H(Q) ≈ 0,8113`, sehingga `D_JS ≈ 0,9544 - 0,9056 = 0,0488 bit`. Latihan: Hitung `D_JS([0,8; 0,2] || [0,2; 0,8])`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada JSD berimbang `½, ½`; JSD berbobot umum `λ, 1-λ` cukup disebutkan sebagai perumuman kecekungan Bab 4.D.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 9 dengan menyambungkan Kecekungan Entropi (Bab 4.D) dan Asimetri KL (Bab 9.C); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), Soal §2.27.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `D_JS` bisa melebihi `1 bit` untuk dua distribusi sembarang (batas atasnya selalu `1 bit` untuk bobot `½, ½` karena entropi campuran paling tinggi bertambah `H₂(0,5) = 1 bit`).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Entropi Silang (Cross-Entropy) dan Pembelajaran Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan Entropi Silang H(P, Q) sebagai biaya bit total ketika distribusi P dimodelkan dengan Q, beserta perannya sebagai fungsi kerugian standar dalam klasifikasi modern.</p>
<details>
<summary><h3>A. Definisi Entropi Silang H(P, Q) dan Dekomposisi H(P) + D_KL(P || Q)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Entropi Silang H(P, Q) dan Dekomposisi H(P) + D_KL(P || Q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung `H(P, Q)` dan memecahnya menjadi entropi intrinsik `H(P)` ditambah penalti divergensi `D_KL(P || Q)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus: `H(P, Q) = -Σ_{x ∈ 𝒳} p(x) log₂ q(x)`</li><li>Identitas dekomposisi: `H(P, Q) = H(P) + D_KL(P || Q)`</li><li>Konsekuensi Ketaksamaan Gibbs: `H(P, Q) ≥ H(P)`, dengan minimum dicapai saat `Q = P`</li><li>Asimetri: `H(P, Q) ≠ H(Q, P)` karena `P` menentukan bobot ekspektasi dan `Q` menentukan panjang bit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Silang (Cross-Entropy)</strong> `H(P, Q)` adalah rata-rata panjang bit yang diperlukan untuk mengidentifikasi peristiwa dari distribusi `P` menggunakan skema panjang ideal bagi distribusi `Q`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `-log₂ q(x)` untuk setiap `p(x) &gt; 0`. 2) Kalikan dengan `p(x)` lalu jumlahkan. 3) Verifikasi `H(P, Q) = H(P) + D_KL(P || Q) ≥ H(P)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `P = [0,5; 0,5]` (`H(P) = 1 bit`) dan `Q = [0,25; 0,75]`: `H(P, Q) = -0,5 log₂(0,25) - 0,5 log₂(0,75) = 0,5(2) + 0,5(0,4150) = 1,2075 bit`. Cocok dengan `H(P) + D_KL(P || Q) = 1,0000 + 0,2075 = 1,2075 bit`. Latihan: Hitung `H(Q, P)` untuk pasangan yang sama dan buktikan `H(Q, P) ≥ H(Q)`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi dan dekomposisi diskret; implementasi optimasi gradien neural network di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 9.A–9.B ke aplikasi statistik/ML; rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.6; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.4.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara notasi `H(P, Q)` (Entropi Silang dua distribusi pada alfabet sama) dengan `H(X, Y)` (Entropi Gabungan dua peubah acak berbeda).</p>
</details>
<details>
<summary><h3>B. Binary Cross-Entropy (Log-Loss) pada Klasifikasi Biner</h3></summary>
<p><strong>Catatan:</strong> Fokus: Binary Cross-Entropy (Log-Loss) pada Klasifikasi Biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerugian Binary Cross-Entropy (BCE) dalam bit maupun nat untuk prediksi probabilistik tunggal maupun batch.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus BCE untuk label `y ∈ {0, 1}` dan prediksi `ŷ ∈ (0, 1)`: `L(y, ŷ) = -y log(ŷ) - (1 - y) log(1 - ŷ)`</li><li>Penggunaan basis `e` (nat) pada pustaka ML standar vs basis `2` (bit) dalam teori informasi</li><li>Penalti eksponensial atas keyakinan keliru: saat `y = 1` dan `ŷ = 0,01`, kerugian melonjak menjadi `-ln(0,01) ≈ 4,605 nat` (`6,644 bit`)</li><li>Mengapa prediksi konstan `ŷ = 0,5` menghasilkan kerugian baseline `ln 2 ≈ 0,693 nat` (`1 bit`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Binary Cross-Entropy (BCE)</strong> adalah kasus khusus `H(P, Q)` untuk distribusi Bernoulli sejati `P = [y, 1-y]` dan prediksi `Q = [ŷ, 1-ŷ]`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Substitusikan `y` dan `ŷ` ke `-y ln(ŷ) - (1 - y) ln(1 - ŷ)`. 2) Untuk rata-rata batch `N` sampel, jumlahkan seluruh kerugian lalu bagi `N`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua sampel uji: Sampel 1 (`y = 1`, `ŷ = 0,9`) → `L₁ = -ln(0,9) ≈ 0,1054 nat` (`0,1520 bit`). Sampel 2 (`y = 0`, `ŷ = 0,2`) → `L₂ = -ln(0,8) ≈ 0,2231 nat` (`0,3219 bit`). Rata-rata BCE = `(0,1054 + 0,2231)/2 ≈ 0,1643 nat`. Jika pada Sampel 1 model terlalu percaya diri salah (`ŷ = 0,05`), `L₁ = -ln(0,05) ≈ 2,9957 nat`. Latihan: Hitung rata-rata BCE dalam bit untuk 2 sampel `(y=1, ŷ=0,8)` dan `(y=0, ŷ=0,4)`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi teori informasi dari BCE; teknik regularisasi ML di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Bab 2.B (konversi nat/bit) dan Subbab 10.A; rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §39.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira nilai BCE `0,693` berarti "69,3% error", padahal `0,693 nat = 1 bit` adalah ketidakpastian tebakan koin adil `50:50`.</p>
</details>
<details>
<summary><h3>C. Categorical Cross-Entropy dan Perplexity pada Model Bahasa</h3></summary>
<p><strong>Catatan:</strong> Fokus: Categorical Cross-Entropy dan Perplexity pada Model Bahasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kerugian Categorical Cross-Entropy multi-kelas serta mengonversinya menjadi metrik Perplexity (`2^{H(P, Q)}` atau `e^{H_nat}`).</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus multi-kelas dengan label one-hot `y`: `H(y, ŷ) = -Σ_{k=1}^K y_k log ŷ_k = -log ŷ_{kelas_benar}`</li><li>Definisi <strong>Perplexity</strong>: `PP = 2^{H_bit(P, Q)} = e^{H_nat(P, Q)}`</li><li>Makna intuitif Perplexity: ukuran "faktor percabangan efektif" (model sama bingungnya dengan menebak seragam di antara `PP` pilihan)</li><li>Contoh numerik evaluasi model bahasa pada kosakata kecil</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Perplexity</strong> `PP = 2^{H(P, Q)}` mengubah rata-rata bit entropi silang menjadi jumlah pilihan efektif yang setara secara seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil probabilitas prediksi model pada token/kelas yang benar `ŷ_true`. 2) Hitung rata-rata `-log₂ ŷ_true` sebagai `H_bit`. 3) Hitung `2^{H_bit}` untuk memperoleh Perplexity.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah model bahasa memprediksi 3 kata berturut-turut dengan peluang pada kata sebenarnya masing-masing `[0,5; 0,25; 0,25]`. Entropi silang rata-ratanya `H_bit = (1 + 2 + 2) / 3 = 1,667 bit/kata`. Maka Perplexity-nya `PP = 2^{1,667} ≈ 3,175`. Artinya model setara dengan menebak acak dari sekitar `3,2` kandidat kata tiap langkah. Latihan: Jika sebuah model memiliki Perplexity `16`, berapakah rata-rata entropi silangnya dalam bit per token?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada metrik evaluasi berbasis teori informasi; arsitektur Transformer/LLM di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 10.A dengan evaluasi kompresi teks (Bab 13.E); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.4 &amp; §6.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung `2^{H_nat}` alih-alih `e^{H_nat}` saat kerugian dihitung memakai logaritma natural `ln`.</p>
</details>
<details>
<summary><h3>D. Mengapa Meminimalkan Cross-Entropy Ekuivalen dengan Meminimalkan D_KL</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mengapa Meminimalkan Cross-Entropy Ekuivalen dengan Meminimalkan D_KL.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan secara matematis bahwa optimasi parameter model `θ` pada fungsi kerugian `H(P_data, Q_θ)` menghasilkan solusi yang identik dengan meminimalkan `D_KL(P_data || Q_θ)` dan memaksimalkan Maximum Likelihood.</p>
<h4>Poin bahasan</h4>
<ul><li>Karena distribusi data sejati `P` tidak bergantung pada parameter `θ`, `∇_θ H(P) = 0`</li><li>Oleh karena itu `argmin_θ H(P, Q_θ) = argmin_θ [H(P) + D_KL(P || Q_θ)] = argmin_θ D_KL(P || Q_θ)`</li><li>Hubungan dengan Maximum Likelihood Estimation (MLE): `argmax_θ (1/N) Σ log Q_θ(xᵢ) = argmin_θ H(P_emp, Q_θ)`</li><li>Nilai kerugian minimum teoretis bukan `0` jika data memiliki derau label intrinsik (`H(P) &gt; 0`), melainkan `H(P)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Ekuivalensi Optimasi</strong> menyatakan bahwa karena `H(P)` konstan terhadap parameter model `θ`, meminimalkan `H(P, Q_θ)` otomatis meminimalkan `D_KL(P || Q_θ)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa apakah sebuah model masih bisa diperbaiki pada data berderau: bandingkan `loss` akhir dengan taksiran `H(P)`; selisih keduanya adalah `D_KL(P || Q)` yang tersisa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan pada titik fitur tertentu, label sejati bersifat stokastik: `70%` kelas `1` dan `30%` kelas `0`. Entropi sejatinya `H(P) = H₂(0,7) ≈ 0,8813 bit`. Model terbaik sekalipun (`Q = [0,7; 0,3]`) tetap memiliki `H(P, Q) = 0,8813 bit` (dengan `D_KL = 0`). Jika model memprediksi `[0,9; 0,1]`, maka `H(P, Q) = -0,7 log₂ 0,9 - 0,3 log₂ 0,1 ≈ 0,106 + 0,997 = 1,103 bit`, artinya ada `D_KL = 1,103 - 0,881 = 0,222 bit` yang masih bisa diperbaiki. Latihan: Hitung `H(P, Q)` jika model memprediksi `[0,5; 0,5]` pada kasus yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip optimasi informasi; detail algoritma SGD/Adam di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 9.A dengan pembelajaran mesin modern; rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.6 &amp; §39; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §11.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira nilai cross-entropy loss ideal selalu harus mencapai `0,000`; target `0` hanya mungkin jika label sepenuhnya deterministik (`H(P) = 0`).</p>
</details>
<details>
<summary><h3>E. Jebakan Kompresi Adaptif: Biaya Salah Estimasi Model Distribusi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Jebakan Kompresi Adaptif: Biaya Salah Estimasi Model Distribusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung penalti bit nyata dalam skema kompresi saat statistik pelatihan `Q` bergeser dari distribusi data uji `P` (distribution shift).</p>
<h4>Poin bahasan</h4>
<ul><li>Pada kompresi statistik, pembengkakan ukuran berkas langsung sebanding dengan `D_KL(P_uji || Q_latih)`</li><li>Contoh pergeseran domain: tabel frekuensi teks Bahasa Inggris dipakai untuk mengompres teks Bahasa Indonesia atau kode program</li><li>Risiko terbesar muncul pada simbol langka yang diberi peluang sangat kecil di `Q` namun sering muncul di `P`</li><li>Mengapa distribusi seragam `U` (`Q = 1/|𝒳|`) sering aman sebagai cadangan saat `D_KL(P || Q)` terlalu besar</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Penalti Pergeseran Distribusi</strong> dalam kompresi adalah tambahan bit rata-rata `D_KL(P_aktual || Q_model)` di atas entropi aktual `H(P_aktual)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `H(P_aktual)` dan `H(P_aktual, Q_model)`. 2) Hitung selisih `D_KL`. 3) Bandingkan `H(P_aktual, Q_model)` dengan pengkodean seragam `log₂ |𝒳|`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sistem mengompres 4 simbol `{A, B, C, D}` memakai model usang `Q = [0,7; 0,2; 0,05; 0,05]`, padahal data baru berdistribusi `P = [0,1; 0,1; 0,4; 0,4]`. Entropi sejati `H(P) ≈ 1,722 bit/simbol`. Namun `H(P, Q) = -0,1 log₂ 0,7 - 0,1 log₂ 0,2 - 0,4 log₂ 0,05 - 0,4 log₂ 0,05 ≈ 0,051 + 0,232 + 1,729 + 1,729 = 3,741 bit/simbol`! Akibatnya kompresi justru membengkak jauh melampaui kode tetap `2 bit/simbol` (`log₂ 4`). Latihan: Hitung `D_KL(P || Q)` dari hasil di atas.</p>
<h4>Batas Cakupan</h4>
<p>Mengukur penalti secara teoretis lewat `H(P, Q)`; mekanisme adaptasi kamus/pohon dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 10.A dengan Bab 14 (Kompresi Sumber) dan Buku 18; rujukan: Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.2–§2.3; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan model kompresi yang terlatih pada satu jenis berkas pasti tetap menghemat ruang pada jenis berkas lain (`D_KL` bisa membuat rasio kompresi lebih buruk dari tanpa kompresi).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Ketaksamaan Pemrosesan Data (Data-Processing Inequality) &amp; Fano</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dua batas ketaksamaan paling kuat dalam teori informasi: pemrosesan data tidak pernah menciptakan informasi baru, dan batas bawah peluang galat penebak lewat Ketaksamaan Fano.</p>
<details>
<summary><h3>A. Rantai Markov X → Y → Z dan Bukti Data-Processing Inequality (DPI)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Rantai Markov X → Y → Z dan Bukti Data-Processing Inequality (DPI).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendefinisikan rantai Markov `X → Y → Z` dan membuktikan bahwa `I(X; Z) ≤ I(X; Y)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat rantai Markov `X → Y → Z`: `p(z | x, y) = p(z | y)` (masa depan `Z` independen dari masa lalu `X` jika `Y` diketahui)</li><li>Pernyataan DPI: jika `X → Y → Z`, maka `I(X; Z) ≤ I(X; Y)` dan `I(X; Z) ≤ I(Y; Z)`</li><li>Bukti via aturan rantai (Bab 8.D): `I(X; Y, Z) = I(X; Z) + I(X; Y | Z) = I(X; Y) + I(X; Z | Y)`</li><li>Karena `I(X; Z | Y) = 0` dan `I(X; Y | Z) ≥ 0`, maka `I(X; Z) ≤ I(X; Y)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Data-Processing Inequality (DPI)</strong> menyatakan bahwa tidak ada algoritma pemrosesan atau transformasi (deterministik maupun acak) atas `Y` yang dapat menambah informasi tentang `X`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah `Z` hanya bergantung pada `Y` (membentuk `X → Y → Z`). 2) Jika ya, simpulkan `I(X; Z) ≤ I(X; Y)` dengan kesetaraan hanya bila `I(X; Y | Z) = 0`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah citra medis asli `X` (`H(X) = 8 bit`) direkam menjadi foto berderau `Y` dengan `I(X; Y) = 5 bit`. Peneliti menerapkan filter penajam gambar `Z = filter(Y)` untuk memulihkan detail. Meskipun `Z` tampak lebih jernih di mata manusia, karena `Z` hanya dihitung dari `Y` (`X → Y → Z`), DPI menjamin `I(X; Z) ≤ 5 bit`—filter tidak mungkin menciptakan informasi baru yang hilang saat pemotretan! Latihan: Jika `I(X; Y) = 3,2 bit` dan `I(X; Y | Z) = 0,7 bit` pada rantai `X → Y → Z`, berapakah `I(X; Z)`?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rantai 3 peubah; rantai panjang dan proses stokastik stasioner dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar Subbab 11.B–11.D dan memperluas Bab 6.D; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira teknik pembersihan derau (denoising) atau super-resolusi AI dapat menambah informasi sejati melebihi sinyal masukan mentah `Y`.</p>
</details>
<details>
<summary><h3>B. Statistik Cukup (Sufficient Statistics) dalam Perspektif Informasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Statistik Cukup (Sufficient Statistics) dalam Perspektif Informasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan apakah suatu ringkasan data `T(Y)` merupakan statistik cukup bagi parameter `θ` menggunakan kriteria kesetaraan `I(θ; T(Y)) = I(θ; Y)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada model `θ → Y → T(Y)`, DPI memberi `I(θ; T(Y)) ≤ I(θ; Y)`</li><li>Statistik `T(Y)` disebut <strong>statistik cukup</strong> (sufficient statistic) jika dan hanya jika `I(θ; T(Y)) = I(θ; Y)`</li><li>Kondisi ekuivalen: `θ → T(Y) → Y` juga membentuk rantai Markov (mengetahui `T(Y)` membuat distribusi `Y` tak lagi bergantung pada `θ`)</li><li>Contoh konkret: jumlah kemunculan kepala `S = Σ Yᵢ` pada `n` lemparan koin Bernoulli(`θ`)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Statistik Cukup</strong> `T(Y)` adalah ringkasan data yang mempertahankan seluruh `100%` informasi yang dimiliki sampel `Y` mengenai parameter `θ`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bentuk `T(Y)` dari sampel `Y`. 2) Uji apakah peluang bersyarat `P(Y | T(Y), θ)` bebas dari `θ`. 3) Jika bebas, maka `I(θ; T(Y)) = I(θ; Y)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `Y = (Y₁, Y₂, Y₃)` adalah 3 lemparan koin dengan peluang kepala `θ`, dan `T(Y) = Y₁ + Y₂ + Y₃` (jumlah kepala). Jika diketahui `T(Y) = 1`, ketiga urutan `(1,0,0), (0,1,0), (0,0,1)` masing-masing berpeluang `θ(1-θ)²`, sehingga peluang bersyarat tiap urutan di antara ketiganya adalah tepat `1/3`—tidak bergantung pada `θ`! Jadi `I(θ; T(Y)) = I(θ; Y)`, tidak ada informasi tentang `θ` yang hilang saat membuang urutan lemparan. Latihan: Apakah `T'(Y) = Y₁` saja merupakan statistik cukup untuk `θ`? Jelaskan lewat DPI.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mengupas konsep statistik cukup lewat `I(θ; T(Y))`; teorema faktorisasi Fisher-Neyman lengkap dibahas di buku statistika.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan DPI (Subbab 11.A) dengan inferensi statistik; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ukuran dimensi yang lebih kecil pasti membuang informasi, padahal statistik cukup memangkas ukuran data tanpa mengurangi `I(θ; Y)` sedikit pun.</p>
</details>
<details>
<summary><h3>C. Aplikasi DPI pada Arsitektur Pipeline Data dan Pembelajaran Representasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Aplikasi DPI pada Arsitektur Pipeline Data dan Pembelajaran Representasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan penyusutan informasi bertahap pada pipeline bertingkat `X → Y₁ → Y₂ → ... → Yₖ` dan menjelaskan prinsip Information Bottleneck secara konseptual.</p>
<h4>Poin bahasan</h4>
<ul><li>Rantai panjang: `I(X; Y₁) ≥ I(X; Y₂) ≥ ... ≥ I(X; Yₖ)` (informasi terhadap sumber awal selalu monoton turun)</li><li>Implikasi praktis: prapemrosesan yang terlalu agresif (kuantisasi kasar, pemotongan fitur) di awal pipeline membuang informasi yang tak bisa dipulihkan di tahap akhir</li><li>Keseimbangan <em>Information Bottleneck</em>: memampatkan masukan `X` menjadi representasi `T` (`I(X; T)` sekecil mungkin) sambil menjaga `I(Y_label; T)` sebesar mungkin</li><li>Contoh numerik kehilangan informasi akibat kuantisasi bertingkat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada <strong>Pipeline Bertingkat</strong> `X → Y₁ → Y₂`, setiap tahap hanya bisa mempertahankan atau mengurangi informasi timbal balik terhadap masukan asli `X`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit setiap tahap pipeline: ukur apakah tahap tersebut memangkas hanya derau yang tak relevan atau justru memangkas sinyal target.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan suhu sejati `X ∈ {0, 1, 2, 3}` seragam (`H(X) = 2 bit`). Tahap 1 membulatkan `Y₁ = ⌊X / 2⌋ ∈ {0, 1}` (`I(X; Y₁) = H(Y₁) = 1 bit` — hilang 1 bit). Tahap 2 mencoba memprediksi ulang suhu dari `Y₁` melalui `Y₂ = 2 · Y₁ ∈ {0, 2}`. Berapakah `I(X; Y₂)`? Karena `Y₂` fungsi bijektif dari `Y₁`, `I(X; Y₂) = 1 bit` tetap tidak pernah kembali ke `2 bit`! Latihan: Jika Tahap 2 selanjutnya memetakan `Y₂` ke konstanta `0`, berapakah `I(X; Y₃)`?</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip pipeline dan konsep dasar Information Bottleneck tanpa menurunkan algoritma iteratif Tishby.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Subbab 11.A ke rekayasa sistem; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menambah lapisan jaringan saraf atau tahap pemrosesan di hilir dapat memulihkan detail yang sudah dibuang oleh kuantisasi atau pooling di hulu.</p>
</details>
<details>
<summary><h3>D. Ketaksamaan Fano: Mengaitkan H(X | X̂) dengan Peluang Galat Pₑ</h3></summary>
<p><strong>Catatan:</strong> Fokus: Ketaksamaan Fano: Mengaitkan H(X | X̂) dengan Peluang Galat Pₑ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan dan menghitung batas atas entropi bersyarat `H(X | X̂)` menggunakan Ketaksamaan Fano dari peluang galat penebak `Pₑ`.</p>
<h4>Poin bahasan</h4>
<ul><li>Misalkan `X̂ = g(Y)` menebak `X ∈ 𝒳` dengan peluang galat `Pₑ = P(X̂ ≠ X)`</li><li>Ketaksamaan Fano: `H(X | Y) ≤ H(X | X̂) ≤ H₂(Pₑ) + Pₑ log₂(|𝒳| - 1)`</li><li>Versi lebih longgar namun sering dipakai: `H(X | Y) ≤ 1 + Pₑ log₂ |𝒳|`</li><li>Kasus `|𝒳| = 2` (biner): `log₂(2 - 1) = 0`, sehingga `H(X | X̂) ≤ H₂(Pₑ)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Ketaksamaan Fano</strong> membatasi ketidakpastian sisa tentang `X` berdasarkan peluang salah tebak `Pₑ` dan ukuran alfabet `|𝒳|`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan `|𝒳|` dan peluang galat `Pₑ` (atau batas atas `H(X | Y)`). 2) Substitusikan ke `H₂(Pₑ) + Pₑ log₂(|𝒳| - 1)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah penebak memprediksi huruf dari alfabet `|𝒳| = 9` dengan peluang galat `Pₑ = 0,1`. Ketaksamaan Fano membatasi `H(X | X̂) ≤ H₂(0,1) + 0,1 log₂(9 - 1) = 0,4690 + 0,1(3) = 0,7690 bit`. Artinya jika sebelumnya diketahui `H(X | Y) = 1,2 bit`, mustahil ada penebak `X̂ = g(Y)` yang mencapai `Pₑ = 0,1`! Latihan: Untuk `|𝒳| = 5` dan `Pₑ = 0,25`, hitung batas atas Fano `H₂(0,25) + 0,25 log₂ 4`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pernyataan dan perhitungan Ketaksamaan Fano; pembuktian lengkap konverse kapasitas kanal dirujuk di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 6.E (`H(X | Y)`) dengan Subbab 11.E dan Bab 15; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.10.</p>
<h4>Kesalahan umum</h4>
<p>Memakai `log₂ |𝒳|` alih-alih `log₂(|𝒳| - 1)` di depan `Pₑ` pada rumus ketat Fano, sehingga untuk `|𝒳| = 2` salah mendapat `H₂(Pₑ) + Pₑ` padahal seharusnya `H₂(Pₑ)` saja.</p>
</details>
<details>
<summary><h3>E. Menggunakan Ketaksamaan Fano untuk Membuktikan Batas Bawah Peluang Galat</h3></summary>
<p><strong>Catatan:</strong> Fokus: Menggunakan Ketaksamaan Fano untuk Membuktikan Batas Bawah Peluang Galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membalik Ketaksamaan Fano untuk membuktikan kapan suatu tugas klasifikasi atau transmisi secara matematis mustahil mencapai galat rendah.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembalikan Fano: `Pₑ ≥ (H(X | Y) - 1) / log₂ |𝒳|` (atau `Pₑ ≥ (H(X | Y) - H₂(Pₑ)) / log₂(|𝒳| - 1)`)</li><li>Uji mustahil (impossibility bound): jika `H(X | Y) &gt; 0`, maka `Pₑ` tidak mungkin nol</li><li>Penerapan pada kapasitas kanal: jika laju transmisi `R &gt; C`, maka `H(X | Y) &gt; 0` yang memaksa `Pₑ &gt; 0`</li><li>Contoh numerik menentukan batas bawah minimal tingkat kesalahan penebak</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Batas Bawah Galat Fano</strong> menyatakan bahwa selama masih ada keraguan sisa `H(X | Y) &gt; 0`, setiap penebak wajib mengalami peluang galat positif yang dibatasi dari bawah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `H(X | Y)` dari model data/kanal. 2) Substitusikan ke `Pₑ ≥ (H(X | Y) - 1) / log₂(|𝒳| - 1)` (atau uji numerik `H₂(Pₑ) + Pₑ log₂(|𝒳|-1) ≥ H(X | Y)`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sensor mengirim 1 dari `17` simbol (`|𝒳| = 17`, sehingga `log₂(|𝒳| - 1) = log₂ 16 = 4`). Diketahui dari pengukuran kanal bahwa keraguan sisa `H(X | Y) = 2,2 bit`. Dengan bentuk `Pₑ ≥ (H(X | Y) - 1) / log₂(|𝒳| - 1)` (karena `H₂(Pₑ) ≤ 1`), kita peroleh `Pₑ ≥ (2,2 - 1) / 4 = 0,30` (`30%`!). Tidak peduli secanggih apa model ML yang dipakai di hilir `Y`, peluang kesalahannya pasti minimal `30%`. Latihan: Hitung batas bawah `Pₑ` jika `|𝒳| = 65` dan `H(X | Y) = 3,4 bit`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada perhitungan batas bawah `Pₑ` dari `H(X | Y)`; bukti penuh konverse Teorema Pengkodean Kanal dibahas ringkas di Bab 15.E.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 11.D dan menjadi jembatan menuju Bab 15.E; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.10 &amp; §7.9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira batas bawah `(H(X | Y) - 1) / log₂ |𝒳|` selalu negatif atau tak berguna ketika `H(X | Y) &lt; 1`; pada kasus `H(X | Y) &lt; 1`, tetap bisa dicari akar `Pₑ &gt; 0` langsung dari `H₂(Pₑ) + Pₑ log₂(|𝒳|-1) = H(X | Y)`.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Sifat Ekuipartisi Asimtotik (AEP) dan Himpunan Tipikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teorema jembatan antara probabilitas dan teori informasi: Sifat Ekuipartisi Asimtotik (AEP), yang menjelaskan mengapa hampir seluruh peluang berkumpul pada himpunan kecil bernama himpunan tipikal.</p>
<details>
<summary><h3>A. Hukum Bilangan Besar Lemah untuk -1/n log₂ p(X₁, ..., Xₙ) → H(X)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Hukum Bilangan Besar Lemah untuk -1/n log₂ p(X₁, ..., Xₙ) → H(X).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan dan menjelaskan pernyataan utama AEP bahwa rata-rata log-peluang sampel i.i.d. konvergen dalam probabilitas menuju Entropi Shannon `H(X)`.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk peubah acak i.i.d. `X₁, ..., Xₙ ~ p(x)`, peubah `Yᵢ = -log₂ p(Xᵢ)` juga i.i.d. dengan ekspektasi `E[Yᵢ] = H(X)`</li><li>Oleh Hukum Bilangan Besar Lemah (WLLN): `-(1/n) log₂ p(X₁, ..., Xₙ) = (1/n) Σ Yᵢ → H(X)` dalam probabilitas</li><li>Implikasi mengejutkan: untuk `n` besar, `p(X₁, ..., Xₙ) ≈ 2^{-n H(X)}` untuk hampir semua urutan yang muncul</li><li>Contoh numerik konvergensi rata-rata surprisal pada `n = 10` dan `n = 100`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Sifat Ekuipartisi Asimtotik (AEP)</strong> menyatakan bahwa untuk barisan i.i.d. panjang `n`, nilai `-(1/n) log₂ p(X₁, ..., Xₙ)` mendekati `H(X)` dengan peluang mendekati `1`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `p(x₁, ..., xₙ) = Π p(xᵢ)` untuk barisan i.i.d. 2) Hitung `-(1/n) log₂ p(x₁, ..., xₙ)`. 3) Bandingkan dengan `H(X)` untuk menguji apakah barisan itu "tipikal".</p>
<h4>Contoh &amp; latihan</h4>
<p>Koin berat sebelah punya `p(1) = 0,8`, `p(0) = 0,2`, sehingga `H(X) = H₂(0,8) ≈ 0,7219 bit`. Untuk `n = 100`, urutan paling sering muncul (sekitar `80` angka `1` dan `20` angka `0`) memiliki `p(x₁..x₁₀₀) = 0,8⁸⁰ · 0,2²⁰`, sehingga `-(1/100) log₂ p = -0,8 log₂ 0,8 - 0,2 log₂ 0,2 = 0,7219 bit`! Sedangkan urutan paling tinggi peluangnya (`100` angka `1` semua) justru hampir tak pernah muncul (`0,8¹⁰⁰ ≈ 2 × 10⁻¹⁰`). Latihan: Hitung `-(1/10) log₂ p` untuk urutan dengan `7` angka `1` dan `3` angka `0` pada koin yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas AEP untuk sumber i.i.d.; perluasan ke proses ergodik (Teorema Shannon-McMillan-Breiman) disinggung singkat di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan Himpunan Tipikal (Subbab 12.B–12.E) dan Bab 14; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §3.1; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira barisan berpeluang tertinggi secara individu (misalnya `111...1` pada `p(1)=0,8`) adalah barisan yang paling mungkin kita temui; pada `n` besar, bobot peluang dimiliki oleh himpunan barisan dengan proporsi sekitar `80%` angka `1`.</p>
</details>
<details>
<summary><h3>B. Definisi Himpunan Tipikal A_ε^(n) dan Tiga Sifat Fundamentalnya</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Himpunan Tipikal A_ε^(n) dan Tiga Sifat Fundamentalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan definisi himpunan tipikal `A_ε^(n)` dan menjelaskan tiga sifat batasnya (probabilitas total, batas peluang tiap elemen, dan batas ukuran himpunan).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi: `A_ε^(n) = { (x₁,...,xₙ) ∈ 𝒳ⁿ : 2^{-n(H(X)+ε)} ≤ p(x₁,...,xₙ) ≤ 2^{-n(H(X)-ε)} }`</li><li>Sifat 1 (Probabilitas total): untuk `n` cukup besar, `P((X₁,...,Xₙ) ∈ A_ε^(n)) &gt; 1 - ε`</li><li>Sifat 2 (Batas atas ukuran): `|A_ε^(n)| ≤ 2^{n(H(X) + ε)}` (dari `1 ≥ Σ_{x ∈ A_ε^(n)} p(x) ≥ |A_ε^(n)| · 2^{-n(H(X)+ε)}`)</li><li>Sifat 3 (Batas bawah ukuran): untuk `n` cukup besar, `|A_ε^(n)| ≥ (1 - ε) 2^{n(H(X) - ε)}`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Himpunan Tipikal</strong> `A_ε^(n)` adalah himpunan bagian kecil dari `𝒳ⁿ` yang berisi barisan-barisan berentropi sampel di dalam pita `[H(X) - ε, H(X) + ε]`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `H(X)` dan tentukan toleransi `ε`. 2) Uji apakah `-1/n log₂ p(xⁿ)` berada di `[H - ε, H + ε]`. 3) Taksir jumlah elemennya via `2^{n H(X)}`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `X ~ Bernoulli(0,2)` (`H(X) ≈ 0,7219 bit`) dengan `n = 1000`, total seluruh barisan biner yang mungkin adalah `2¹⁰⁰⁰ ≈ 10³⁰¹`. Namun ukuran himpunan tipikalnya hanya sekitar `2^{1000 × 0,7219} = 2^{721,9} ≈ 10²¹⁷`—sebagian amat kecil (`10⁻⁸⁴`) dari ruang total, tetapi menampung hampir `100%` peluang kemunculan! Latihan: Taksir perbandingan `|A_ε^(n)| / |𝒳ⁿ|` jika `n = 100` dan `H(X) = 0,5 bit` pada sumber biner.</p>
<h4>Batas Cakupan</h4>
<p>Membahas himpunan tipikal tanpa perluasan ke <em>jointly typical sequences</em> secara teknis penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjawab langsung batas kompresi di Subbab 12.D dan Bab 14; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §3.1–§3.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira elemen dengan peluang terbesar (`p(xⁿ)` paling tinggi) otomatis termasuk dalam himpunan tipikal `A_ε^(n)`.</p>
</details>
<details>
<summary><h3>C. Paradoks Himpunan Tipikal vs Himpunan Berpeluang Tertinggi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Paradoks Himpunan Tipikal vs Himpunan Berpeluang Tertinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan perbedaan antara himpunan tipikal `A_ε^(n)` dan himpunan barisan paling mungkin (high-probability set) pada dimensi tinggi.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada `Bernoulli(0,8)` panjang `n = 100`, barisan tunggal paling mungkin `1¹⁰⁰` memiliki `p ≈ 2 × 10⁻¹⁰` namun jumlahnya hanya `1`</li><li>Barisan tipikal (~80 angka `1`, ~20 angka `0`) masing-masing punya peluang lebih kecil (`2⁻⁷² ≈ 2 × 10⁻²²`), namun jumlah kombinasinya `C(100, 80) ≈ 5,36 × 10²⁰`!</li><li>Perkalian `jumlah kombinasi × peluang tiap barisan` membuat himpunan tipikal menguasai total probabilitas `≈ 1`</li><li>Analogi geometri dimensi tinggi: massa bola dimensi tinggi berkumpul di cangkang tipis, bukan di pusat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Konsentrasi Ukuran Tipikal</strong> terjadi karena pertumbuhan kombinatorial jumlah barisan di sekitar nilai rata-rata jauh melampaui keunggulan peluang barisan ekstrem tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan bobot dua kelompok barisan berjumlah `k` angka `1`: kalikan `C(n, k)` dengan `pᵏ (1 - p)^{n-k}`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `n = 10`, `p = 0,8`: 1) Barisan `k = 10` (semua `1`): `C(10,10) = 1`, peluang total `1 × 0,8¹⁰ ≈ 0,1074`. 2) Barisan `k = 8` (tipikal): `C(10,8) = 45`, peluang masing-masing `0,8⁸·0,2² ≈ 0,00671`, sehingga peluang totalnya `45 × 0,00671 ≈ 0,3020` (hampir 3× lebih besar!). Untuk `n = 1000`, dominasi `k ≈ 800` menjadi nyaris mutlak (`&gt; 99,9%`). Latihan: Hitung total peluang untuk `k = 9` pada contoh `n = 10, p = 0,8` di atas.</p>
<h4>Batas Cakupan</h4>
<p>Membahas intuisi kombinatorial pada Bernoulli; tidak membahas metode tipe (method of types) secara formal.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat Subbab 12.A–12.B dan Bab 14; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §3.3; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §4.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan "barisan paling mungkin" (most probable sequence) dengan "barisan tipikal" (typical sequence).</p>
</details>
<details>
<summary><h3>D. Implikasi Langsung AEP untuk Kompresi Blok Tanpa Kode Prefix</h3></summary>
<p><strong>Catatan:</strong> Fokus: Implikasi Langsung AEP untuk Kompresi Blok Tanpa Kode Prefix.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mekanisme teoretis mengapa `n` simbol i.i.d. dapat dikompresi menjadi rata-rata `H(X) + ε` bit per simbol dengan galat mendekati nol.</p>
<h4>Poin bahasan</h4>
<ul><li>Strategi pengindeksan dua bagian: beri indeks `⌈n(H(X) + ε)⌉` bit + 1 bit penanda untuk anggota `A_ε^(n)`</li><li>Untuk anggota di luar `A_ε^(n)` (peluang `&lt; ε`), beri 1 bit penanda + `⌈n log₂ |𝒳|⌉` bit mentah</li><li>Panjang rata-rata per simbol: `(1 - ε)(H(X) + ε) + ε(log₂ |𝒳|) + 2/n → H(X)` saat `n → ∞, ε → 0`</li><li>Catatan batas cakupan: ini adalah bukti eksistensi batas kompresi (bukan algoritma Huffman/LZ praktis)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Skema Kompresi Himpunan Tipikal</strong> membuktikan secara konstruktif bahwa batas laju `H(X)` bit/simbol dapat didekati sedekat mungkin untuk blok cukup panjang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung anggaran bit rata-rata blok `E[Lₙ] ≤ n(H(X) + ε) + ε · n log₂ |𝒳| + 2`. 2) Bagi dengan `n` untuk memperoleh laju per simbol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika sumber biner `H(X) = 0,5 bit/simbol` dikodekan dalam blok `n = 1000` dengan `ε = 0,01`: barisan di dalam `A_ε^(1000)` (peluang `&gt; 0,99`) cukup diindeks dengan `1 + 1000(0,5 + 0,01) = 511 bit`. Barisan non-tipikal (`&lt; 0,01`) memakai `1 + 1000 = 1001 bit`. Rata-rata panjangnya `0,99(511) + 0,01(1001) ≈ 515,9 bit`, atau `0,516 bit/simbol`! Latihan: Hitung laju rata-rata per simbol jika `ε` diperkecil menjadi `0,002` dengan asumsi `n = 10.000`.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjelaskan argumen teoretis AEP untuk batas kompresi; implementasi pengkodean blok dan prefix dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bukti langsung separuh arah Teorema Pengkodean Sumber (Bab 14.A); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap skema pengindeksan himpunan tipikal dipakai langsung di perangkat lunak seperti ZIP (praktiknya terlalu mahal untuk `n` besar, sehingga Buku 18 memakai Huffman/Arithmetic/LZ).</p>
</details>
<details>
<summary><h3>E. Batasan AEP: Sampel Kecil, Sumber Non-Stasioner, dan Ketergantungan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Batasan AEP: Sampel Kecil, Sumber Non-Stasioner, dan Ketergantungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali kondisi kapan asumsi AEP i.i.d. tidak berlaku (sampel pendek `n` kecil atau simbol berkorelasi kuat) dan mengantisipasinya.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk `n` kecil (misal `n = 5`), simpangan `-(1/n) log₂ p(Xⁿ)` dari `H(X)` masih sangat lebar sehingga `A_ε^(n)` mencakup hampir semua ruang</li><li>Jika simbol tidak i.i.d. (berkorelasi seperti teks atau piksel gambar), batas bukan `H(X₁)` melainkan laju entropi `H(χ) ≤ H(X₁)`</li><li>Jika distribusi berubah seiring waktu (non-stasioner), tidak ada satu `H(X)` tunggal yang konstan</li><li>Kebutuhan memperluas AEP ke proses Markov dan ergodik (Bab 13)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Batas Keabsahan AEP Klasik</strong> mensyaratkan jumlah sampel `n` besar dan sifat i.i.d.; pelanggaran asumsi ini menggeser batas kompresi dari `H(X₁)` ke laju entropi atau membuat variansi tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum memakai perkiraan `2^{n H(X)}`: 1) Periksa apakah simbol saling bebas. 2) Periksa apakah `n` cukup besar agar simpangan baku `(σ / √n)` lebih kecil dari `ε`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan `X` adalah koin dengan `p(1) = 0,8` (`H = 0,7219 bit`). Nilai `I(X) = -log₂ p(X)` bernilai `0,3219` (peluang `0,8`) dan `2,3219` (peluang `0,2`), dengan simpangan baku `σ = 0,8` bit. Untuk `n = 4`, galat standar `σ/√4 = 0,4` bit (terlalu lebar, lebih dari setengah nilai `H`!). Baru pada `n = 100` galat standarnya menyusut ke `0,08` bit. Latihan: Berapa `n` minimal agar galat standar `σ / √n ≤ 0,02` bit pada sumber dengan `σ = 0,8`?</p>
<h4>Batas Cakupan</h4>
<p>Membatasi bahasan pada syarat berlakunya AEP i.i.d. sebagai transisi ke Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 dan mengantarkan Bab 13 (Proses Stokastik &amp; Rantai Markov); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §3.1 &amp; §4.2.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan taksiran `|A_ε^(n)| ≈ 2^{n H(X₁)}` pada teks bahasa alami dengan `H(X₁)` unigram, yang akan menghasilkan ukuran himpunan tipikal jauh terlalu besar.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Sumber Stokastik, Rantai Markov, dan Laju Entropi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas entropi dari peubah independen ke proses stokastik bermemori, mendefinisikan laju entropi H(χ), menghitungnya pada Rantai Markov stasioner, serta membahas entropi bahasa alami.</p>
<details>
<summary><h3>A. Definisi Laju Entropi (Entropy Rate) H(χ) untuk Proses Stokastik</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Laju Entropi (Entropy Rate) H(χ) untuk Proses Stokastik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan dua definisi laju entropi (`lim (1/n) H(X₁,...,Xₙ)` vs `lim H(Xₙ | X₁,...,Xₙ₋₁)`) dan menjelaskan kapan keduanya bernilai sama.</p>
<h4>Poin bahasan</h4>
<ul><li>Laju entropi rata-rata per simbol: `H(χ) = lim_{n → ∞} (1/n) H(X₁, X₂, ..., Xₙ)` (jika limit ada)</li><li>Laju entropi bersyarat: `H'(χ) = lim_{n → ∞} H(Xₙ | X₁, X₂, ..., Xₙ₋₁)`</li><li>Teorema proses stasioner: untuk setiap proses stokastik stasioner, kedua limit selalu ada dan `H(χ) = H'(χ)`</li><li>Selalu berlaku `H(χ) ≤ H(X₁)` karena pengkondisian masa lalu mengurangi entropi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Laju Entropi</strong> `H(χ)` adalah laju pertumbuhan ketidakpastian per simbol seiring bertambahnya panjang barisan pada suatu proses stokastik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uji apakah proses bersifat stasioner. 2) Hitung `H(Xₙ | X₁,...,Xₙ₋₁)` yang monoton turun terhadap `n`. 3) Ambil limitnya untuk `H(χ)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proses deterministik bergantian `0, 1, 0, 1, ...` dimulai dari `X₁ ~ Bernoulli(0,5)`: `H(X₁) = 1 bit`, namun untuk semua `n ≥ 2`, `Xₙ` pasti `1 - Xₙ₋₁`, sehingga `H(X₁, ..., Xₙ) = 1 bit` konstan. Laju entropinya `H(χ) = lim_{n→∞} (1/n)(1) = 0 bit/simbol`, dan `H'(χ) = lim H(Xₙ | Xₙ₋₁) = 0 bit/simbol`. Latihan: Jika suatu proses i.i.d. memiliki `H(X₁) = 1,5 bit`, berapakah `H(χ)`-nya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada proses diskret waktu diskret; teori ergodik tingkat lanjut tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Bab 7.B &amp; 12.E; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §4.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `H(X₁) = 1 bit` menandakan laju entropi proses juga `1 bit/simbol` (padahal ketergantungan temporal bisa menurunkannya hingga `0`).</p>
</details>
<details>
<summary><h3>B. Rantai Markov Stasioner dan Distribusi Stasioner μ</h3></summary>
<p><strong>Catatan:</strong> Fokus: Rantai Markov Stasioner dan Distribusi Stasioner μ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung distribusi stasioner `μ` dari matriks transisi Rantai Markov 2-keadaan atau 3-keadaan sebagai syarat menghitung laju entropinya.</p>
<h4>Poin bahasan</h4>
<ul><li>Sifat Markov orde-1: `P(Xₙ | X₁,...,Xₙ₋₁) = P(Xₙ | Xₙ₋₁)` dengan matriks transisi `P_{ij} = P(Xₙ = j | Xₙ₋₁ = i)`</li><li>Persamaan distribusi stasioner: `μ P = μ` dengan `Σ_i μ_i = 1`</li><li>Untuk rantai 2-keadaan (`P₀₁ = α`, `P₁₀ = β`): `μ₀ = β / (α + β)` dan `μ₁ = α / (α + β)`</li><li>Syarat eksistensi distribusi stasioner unik: rantai tak-terreduksi (irreducible) dan aperiodik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Distribusi Stasioner</strong> `μ` adalah vektor peluang keadaan yang tidak berubah lagi setelah satu langkah transisi rantai Markov (`μ P = μ`).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Susun matriks transisi `P` (jumlah tiap baris = `1`). 2) Pecahkan sistem persamaan `μ P = μ` dan `Σ μ_i = 1`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Rantai cuaca 2-keadaan `{Cerah (0), Hujan (1)}` memiliki `P(Hujan | Cerah) = α = 0,2` dan `P(Cerah | Hujan) = β = 0,6`. Maka `μ_Cerah = 0,6 / (0,2 + 0,6) = 0,75` dan `μ_Hujan = 0,2 / 0,8 = 0,25`. Uji kembali: `0,75(0,8) + 0,25(0,6) = 0,60 + 0,15 = 0,75` (cocok!). Latihan: Cari distribusi stasioner jika `α = 0,1` dan `β = 0,4`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada rantai Markov hingga waktu diskret berkapasitas kecil.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat langsung Subbab 13.C; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyusun `P_{ij}` terbalik (kolom dijumlahkan = `1` padahal rumus `μ P = μ` mensyaratkan baris berjumlah = `1`).</p>
</details>
<details>
<summary><h3>C. Rumus Laju Entropi Rantai Markov: H(χ) = -Σᵢ μᵢ Σⱼ Pᵢⱼ log₂ Pᵢⱼ</h3></summary>
<p><strong>Catatan:</strong> Fokus: Rumus Laju Entropi Rantai Markov: H(χ) = -Σᵢ μᵢ Σⱼ Pᵢⱼ log₂ Pᵢⱼ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung laju entropi eksak dari Rantai Markov stasioner menggunakan distribusi stasioner `μ` dan entropi tiap baris transisi.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk Rantai Markov stasioner, `H(χ) = H(X₂ | X₁) = Σ_i μ_i H(baris ke-i dari P)`</li><li>Penulisan eksplisit: `H(χ) = -Σ_i μ_i Σ_j P_{ij} log₂ P_{ij}`</li><li>Perbandingan `H(χ)` dengan entropi marginal `H(μ)` untuk mengukur keuntungan kompresi berbasis konteks</li><li>Kasus jalan acak pada graf berbobot (random walk on weighted graph)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Laju Entropi Markov</strong> adalah rata-rata tertimbang entropi distribusi langkah berikutnya di setiap keadaan, diboboti oleh peluang stasioner `μ_i`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `μ` (Subbab 13.B). 2) Hitung entropi tiap baris `H(P_i·)`. 3) Hitung `Σ μ_i H(P_i·)` dan bandingkan dengan `H(μ)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan cuaca Subbab 13.B (`μ = [0,75; 0,25]`, baris Cerah `[0,8; 0,2]`, baris Hujan `[0,6; 0,4]`): `H(baris Cerah) = H₂(0,2) ≈ 0,7219 bit` dan `H(baris Hujan) = H₂(0,4) ≈ 0,9710 bit`. Maka `H(χ) = 0,75(0,7219) + 0,25(0,9710) ≈ 0,5414 + 0,2428 = 0,7842 bit/hari`. Bandingkan dengan entropi marginal tanpa memori `H(μ) = H₂(0,25) ≈ 0,8113 bit/hari`—memori 1 hari menghemat `0,0271 bit/hari`. Latihan: Hitung `H(χ)` untuk `α = 0,1, β = 0,4`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada rantai Markov orde-1; rantai orde-k cukup dirujuk sebagai perluasan keadaan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.B dan Bab 7.D; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §4.2–§4.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan distribusi awal seragam alih-alih distribusi stasioner `μ` saat memboboti entropi baris, atau menghitung `H(μ)` dan menyebutnya sebagai laju entropi.</p>
</details>
<details>
<summary><h3>D. Jalan Acak pada Graf Berbobot dan Prinsip Maksimum Laju Lokal</h3></summary>
<p><strong>Catatan:</strong> Fokus: Jalan Acak pada Graf Berbobot dan Prinsip Maksimum Laju Lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung laju entropi jalan acak (random walk) pada graf tak-berarah menggunakan rumus bobot sisi total.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada graf tak-berarah berbobot `W_{ij} = W_{ji}`, distribusi stasioner node `i` sebanding dengan derajat bobotnya: `μ_i = W_i / (2W)`</li><li>Dengan `W_i = Σ_j W_{ij}` dan `W = ½ Σ_{i,j} W_{ij}` (atau total bobot semua sisi tak-berarah)</li><li>Rumus cepat laju entropi: `H(χ) = H({W_{ij} / (2W)}) - H({W_i / (2W)})`</li><li>Pada graf tak-berbobot beraturan berderajat `d` dan `|V|` simpul: `H(χ) = log₂ d` (independen dari `|V|`!)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada <strong>Jalan Acak Graf Tak-Berarah</strong>, distribusi stasioner proporsional terhadap jumlah bobot sisi di tiap simpul, sehingga laju entropi bergantung lokal pada derajat sisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung bobot tiap simpul `W_i` dan total `2W = Σ W_i`. 2) Hitung `μ_i = W_i / (2W)` dan transisi `P_{ij} = W_{ij} / W_i`. 3) Terapkan rumus laju entropi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf segitiga (3 simpul saling terhubung, tak-berbobot, `d = 2` di tiap simpul): setiap simpul punya `μ_i = 1/3` dan `2` tetangga berpeluang `0,5`, sehingga `H(χ) = 3 × (1/3) H₂(0,5) = 1,0 bit/langkah = log₂ 2`. Meski jumlah simpul diperbesar menjadi graf cincin `1.000` simpul (`d = 2`), laju entropinya tetap `1,0 bit/langkah`! Latihan: Berapakah laju entropi jalan acak pada graf lengkap `K₅` (5 simpul, tiap simpul terhubung ke 4 simpul lain)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas graf tak-berarah terhubung sebagai aplikasi elegan rantai Markov.</p>
<h4>Keterkaitan</h4>
<p>Mengonkretkan Subbab 13.C; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menambah jumlah simpul graf beraturan berderajat tetap `d` akan menaikkan laju entropi per langkah.</p>
</details>
<details>
<summary><h3>E. Laju Entropi Bahasa Alami dan Eksperimen Prediksi Shannon (1951)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Laju Entropi Bahasa Alami dan Eksperimen Prediksi Shannon (1951).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa entropi per huruf bahasa Inggris/Indonesia turun dari ~4,7 bit (seragam) ke ~1,0–1,5 bit saat konteks panjang diperhitungkan.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas seragam 27 simbol (26 huruf + spasi): `log₂ 27 ≈ 4,75 bit/huruf`</li><li>Model unigram (frekuensi huruf): turun ke `≈ 4,1 bit/huruf`; model bigram/trigram turun ke `≈ 3,3–3,6 bit/huruf`</li><li>Eksperimen tebak huruf Shannon (1951) pada manusia dengan konteks hingga 100 huruf: laju entropi sejati bahasa Inggris sekitar `1,0–1,3 bit/huruf`</li><li>Implikasi: sekitar `70%–75%` huruf dalam teks bahasa alami merupakan redundansi struktural (yang memungkinkan pembaca tetap paham meski ada salah ketik)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Redundansi Bahasa Alami</strong> `R = 1 - H(χ) / log₂ |𝒳|` mengukur porsi struktur berulang dalam bahasa yang timbul dari aturan ejaan, tata bahasa, dan semantik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung entropi nol-konteks `log₂ |𝒳|`. 2) Bandingkan dengan taksiran laju entropi berurutan `H(χ)`. 3) Hitung redundansi `(log₂ |𝒳| - H(χ)) / log₂ |𝒳|`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika teks 27 karakter memiliki laju entropi sejati `H(χ) ≈ 1,3 bit/huruf` sedangkan pengkodean seragam butuh `log₂ 27 ≈ 4,75 bit/huruf`, maka redundansinya `1 - (1,3 / 4,75) ≈ 72,6%`. Inilah batas teoretis mengapa berkas teks biasa dapat dimampatkan hingga ~25–30% ukuran aslinya. Latihan: Jika kompresor teks mencapai `1,6 bit/karakter` pada alfabet 32 simbol, berapakah rasio pemampatannya dibanding ASCII 8-bit dan dibanding `log₂ 32`?</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep laju entropi bahasa sebagai studi kasus; tidak membahas algoritma kompresi teks BWT/PPM/LZ (Buku 18).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Subbab 13.A, Bab 10.C (Perplexity), dan Bab 14; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §4.2 &amp; §6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira entropi unigram (~4,1 bit/huruf) adalah batas kompresi teks bahasa alami, padahal korelasi antar-kata menurunkan laju entropi jauh di bawah `2 bit/huruf`.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Teorema Pengkodean Sumber Shannon (Batas Kompresi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan Teorema Pengkodean Sumber sebagai batas fundamental kompresi nirkehilangan—membuktikan batas bawah L ≥ H(X) dan cara pengelompokan blok mendekatinya tanpa membahas konstruksi kode konkret.</p>
<details>
<summary><h3>A. Pernyataan Teorema Pengkodean Sumber (Lossless Source Coding Theorem)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pernyataan Teorema Pengkodean Sumber (Lossless Source Coding Theorem).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan batas fundamental Shannon `H(X) ≤ L* &lt; H(X) + 1` untuk kode simbol tunggal dan `H(X) ≤ L_n* &lt; H(X) + 1/n` untuk blok `n` simbol.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk sumber diskret i.i.d. `X`, panjang rata-rata `L` dari setiap skema kompresi nirkehilangan yang dapat didekodekan secara unik wajib memenuhi `L ≥ H(X)`</li><li>Terdapat kode simbol tunggal dengan panjang rata-rata `L &lt; H(X) + 1`</li><li>Untuk sumber stasioner umum dengan laju entropi `H(χ)`, batas bawah rata-rata per simbol adalah `H(χ)`</li><li>Makna historis: batas `H(X)` bersifat mutlak seperti hukum termodinamika bagi kompresi data</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Teorema Pengkodean Sumber Shannon</strong> menetapkan bahwa entropi `H(X)` adalah batas bawah absolut rata-rata bit per simbol untuk kompresi nirkehilangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit klaim kompresor nirkehilangan: 1) Hitung atau taksir `H(X)` sumber. 2) Jika ada skema mengklaim rata-rata `L &lt; H(X)` untuk semua data dari distribusi itu, klaim tersebut mustahil secara matematis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumber `X` dengan 3 simbol berpeluang `[0,8; 0,1; 0,1]` memiliki `H(X) = -0,8 log₂ 0,8 - 0,2 log₂ 0,1 ≈ 0,2575 + 0,6644 = 0,9219 bit/simbol`. Teorema menjamin: tidak ada kode nirkehilangan unik yang rata-ratanya `&lt; 0,9219 bit/simbol`, dan terdapat kode simbol tunggal berata-rata `&lt; 1,9219 bit/simbol` (dalam praktik, panjang paling hemat di sini sekitar `1,2 bit/simbol`). Latihan: Jika suatu algoritma diklaim memampatkan data `Bernoulli(0,5)` i.i.d. hingga `0,8 bit/simbol` tanpa kehilangan data, tunjukkan mengapa klaim itu pasti keliru.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas fundamental `L ≥ H(X)`; algoritma pembangun kode (Huffman, Arithmetic) dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 3.E &amp; Bab 12.D dengan Buku 18; rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian I §9; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.3–§5.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `L &lt; H(X)` bisa terjadi pada satu berkas tertentu saja lalu menyimpulkan teorema dilanggar—teorema berlaku untuk *nilai harapan* atas seluruh distribusi (prinsip sarang merpati mencegah semua berkas mengecil).</p>
</details>
<details>
<summary><h3>B. Ketaksamaan Kraft-McMillan sebagai Prasyarat Batas Kompresi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Ketaksamaan Kraft-McMillan sebagai Prasyarat Batas Kompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan Ketaksamaan Kraft `Σ 2^{-lᵢ} ≤ 1` untuk menguji kelayakan panjang bit suatu skema kompresi serta membuktikan `L ≥ H(X)` secara singkat.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap kode biner yang dapat didekodekan secara unik (uniquely decodable) wajib memenuhi `Σ_{i} 2^{-lᵢ} ≤ 1`</li><li>Bukti `L ≥ H(X)` dalam 3 baris via `D_KL`: tulis `q(x) = 2^{-l(x)} / Z` dengan `Z = Σ 2^{-l(x)} ≤ 1`</li><li>Maka `L - H(X) = Σ p(x) l(x) - H(X) = D_KL(P || Q) + log₂(1/Z) ≥ 0`</li><li>Penalti pembulatan muncul karena panjang kata kode simbol tunggal `l(x)` harus bilangan bulat `⌈-log₂ p(x)⌉`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Ketaksamaan Kraft-McMillan</strong> adalah jembatan aljabar yang membuktikan mengapa tidak mungkin membuat seluruh simbol berpeluang sedang menjadi sangat pendek secara bersamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Diberikan daftar panjang kode `[l₁, ..., lₘ]`, hitung `Σ 2^{-lᵢ}`. 2) Jika `&gt; 1`, skema mustahil didekodekan tanpa ambiguitas. 3) Jika `≤ 1`, hitung `L = Σ pᵢ lᵢ` dan bandingkan dengan `H(X)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji dua usulan panjang bit untuk 4 simbol `[0,5; 0,25; 0,125; 0,125]`: Usulan A `[1, 2, 2, 2]` memberi `2⁻¹ + 2⁻² + 2⁻² + 2⁻² = 0,5 + 0,25 + 0,25 + 0,25 = 1,25 &gt; 1` (gagal, pasti ada tabrakan dekoding!). Usulan B `[1, 2, 3, 3]` memberi `0,5 + 0,25 + 0,125 + 0,125 = 1,0 ≤ 1` (sah secara Kraft!). Latihan: Periksa kelayakan Kraft untuk panjang bit `[1, 2, 3, 4, 4]`.</p>
<h4>Batas Cakupan</h4>
<p>Memakai Ketaksamaan Kraft hanya untuk membuktikan batas `L ≥ H(X)`; teknik konstruksi pohon kode dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 9.B (`D_KL ≥ 0`) dengan Subbab 14.A; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.2 &amp; §5.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira panjang kode simbol `l(x)` boleh dibuat sependek mungkin secara bebas selama unik per simbol; batasan unik untuk rangkaian gabungan memaksa `Σ 2^{-lᵢ} ≤ 1`.</p>
</details>
<details>
<summary><h3>C. Redam Penalti Pembulatan Lewat Pengelompokan Blok (Block Coding)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Redam Penalti Pembulatan Lewat Pengelompokan Blok (Block Coding).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung penyusutan penalti batas atas `+1 bit` menjadi `+1/n bit` saat `n` simbol dikelompokkan bersama.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk simbol tunggal (`n = 1`), batas atas penalti pembulatan `1 bit` terasa besar jika `H(X)` kecil (misal `H(X) = 0,2 bit` → `L` bisa `1 bit`, boros 5×!)</li><li>Jika `n` simbol i.i.d. dikelompokkan menjadi satu supersimbol berentropi `n H(X)`, batas atasnya menjadi `n H(X) ≤ Lₙ &lt; n H(X) + 1`</li><li>Dibagi `n`: `H(X) ≤ Lₙ / n &lt; H(X) + 1/n`</li><li>Trade-off ukuran kamus: jumlah supersimbol tumbuh eksponensial `|𝒳|ⁿ` (alasan praktis mengapa stream coding di Buku 18 memakai Arithmetic Coding)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Pengelompokan Blok</strong> berorde `n` mengamortisasi penalti pembulatan maksimal `1 bit` ke `n` simbol sekaligus, sehingga celah terhadap `H(X)` menyusut ke `&lt; 1/n bit/simbol`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan toleransi celah `δ` per simbol di atas `H(X)`. 2) Pilih ukuran blok `n ≥ ⌈1 / δ⌉`. 3) Hitung ukuran alfabet baru `|𝒳|ⁿ` untuk mengevaluasi kelayakannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumber biner `p(0) = 0,9, p(1) = 0,1` memiliki `H(X) = H₂(0,1) ≈ 0,4690 bit`. Untuk `n = 1`, setiap simbol minimal butuh `1 bit` (`L₁ = 1 bit`, boros `0,531 bit/simbol`!). Untuk `n = 2` (4 pasangan `00, 01, 10, 11` berpeluang `[0,81; 0,09; 0,09; 0,01]`), panjang rata-rata per pasangan terbaik `[1, 2, 3, 3]` memberi `L₂ = 0,81(1) + 0,09(2) + 0,09(3) + 0,01(3) = 1,29 bit`, atau `0,645 bit/simbol`! Pada `n = 10`, celah turun ke `&lt; 0,1 bit/simbol`. Latihan: Hitung `L₃ / 3` minimum teoritis (batas `H(X) + 1/3`) untuk sumber yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menganalisis batas blok `1/n` dan ledakan `|𝒳|ⁿ`; implementasi kode blok/stream dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 14.A dan Bab 12.D dengan motivasi Arithmetic Coding di Buku 18; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.4; Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.3 &amp; §4.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pengelompokan blok tidak memiliki biaya komputasi, padahal tabel `|𝒳|ⁿ` membengkak eksponensial begitu `n` membesar.</p>
</details>
<details>
<summary><h3>D. Mengukur Efisiensi dan Redundansi Sistem Kompresi Nyata</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mengukur Efisiensi dan Redundansi Sistem Kompresi Nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rasio kompresi maksimum teoretis, efisiensi kode `η = H(X)/L`, serta membedakan redundansi sumber dari redundansi kode.</p>
<h4>Poin bahasan</h4>
<ul><li><strong>Redundansi total</strong> per simbol dibanding kode tetap `⌈log₂ |𝒳|⌉`: terbagi menjadi redundansi sumber (`⌈log₂ |𝒳|⌉ - H(X)`) dan redundansi kode (`L - H(X)`)</li><li><strong>Efisiensi kode</strong> `η = H(X) / L ∈ (0, 1]`</li><li>Batas rasio kompresi nirkehilangan maksimum: `R_max = B_awal / H(X)` (di mana `B_awal` adalah bit per simbol sebelum kompresi)</li><li>Studi kasus berkas log atau sensor biner berentropi rendah</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Efisiensi Kompresi</strong> `η = H(X) / L` mengukur seberapa dekat panjang rata-rata algoritma kompresi `L` mencapai batas absolut Shannon `H(X)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung bit mentah awal `B_awal`. 2) Hitung `H(X)` (atau `H(χ)`). 3) Hitung rasio kompresi teoretis `B_awal / H(X)` dan bandingkan dengan rasio aktual `B_awal / L`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Data log ASCII (8 bit/karakter) hanya memakai 8 jenis karakter dengan entropi unigram `H(X) = 2,0 bit/karakter`. Rasio kompresi teoretis tanpa memori adalah `8 / 2,0 = 4,0×` (hemat 75%). Jika kompresor nyata mencapai rata-rata `2,2 bit/karakter`, maka efisiensi kodenya `η = 2,0 / 2,2 ≈ 90,9%`, dan redundansi kodenya `2,2 - 2,0 = 0,2 bit/karakter`. Latihan: Hitung `η` dan redundansi kode bila `H(X) = 1,5 bit` dan `L = 1,6 bit`.</p>
<h4>Batas Cakupan</h4>
<p>Mengevaluasi kinerja kompresor lewat metrik entropi; optimasi struktur data kompresor dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 3.D dan Bab 14.A dengan Bab 17; rujukan: Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.2–§2.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim kompresor "buruk" karena hanya hemat 10% pada data berentropi `7,2 bit/byte`—padahal batas maksimal teoretisnya `8 / 7,2` memang hanya hemat `10%`!</p>
</details>
<details>
<summary><h3>E. Mengapa Data Acak / Terenkripsi Tidak Dapat Dikompresi Lebih Lanjut</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mengapa Data Acak / Terenkripsi Tidak Dapat Dikompresi Lebih Lanjut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan menggunakan Teorema Sumber Shannon dan argumen pencacahan bahwa berkas acak seragam atau terenkripsi AES memiliki `H ≈ 8 bit/byte` sehingga mustahil dimampatkan.</p>
<h4>Poin bahasan</h4>
<ul><li>Enkripsi yang baik (misal AES-256) atau kompresi optimal menghasilkan keluaran yang hampir seragam (`p(byte) ≈ 1/256`, `H ≈ 8 bit/byte`)</li><li>Karena `L ≥ H(X) ≈ 8 bit/byte`, kompresi ulang tidak memberi ruang hemat dan justru menambah header metadata</li><li>Argumen pencacahan (pigeonhole principle): jumlah berkas panjang `≤ N - 1` bit adalah `2^N - 1 &lt; 2^N` jumlah berkas panjang `N` bit</li><li>Pesan praktis: selalu kompres dulu, baru enkripsi (compress-then-encrypt), bukan sebaliknya!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Inkompresibilitas Data Berentropi Penuh</strong> menyatakan bahwa jika setiap pola byte sama mungkinnya (`H = 8 bit/byte`), tidak ada algoritma nirkehilangan yang dapat memperkecil rata-rata ukuran berkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung entropi empiris byte berkas (Bab 17). 2) Jika `H ≈ 7,9–8,0 bit/byte`, lewati tahap kompresi agar tidak membuang CPU dan menambah ukuran header.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan kita ingin memampatkan semua `2¹⁰⁰⁰` berkas biner acak berukuran `1000 bit` minimal `1 bit` saja (menjadi `≤ 999 bit`). Jumlah total string biner berbeda dengan panjang `0..999` bit hanyalah `1 + 2 + 4 + ... + 2⁹⁹⁹ = 2¹⁰⁰⁰ - 1`, kurang dari `2¹⁰⁰⁰`! Secara rata-rata untuk distribusi seragam (`H = 1 bit/bit`), mustahil ada penghematan. Jika `gzip` dipaksa berjalan pada berkas AES 1 MB, ukurannya justru membengkak beberapa puluh byte karena header. Latihan: Mengapa `encrypt-then-compress` hampir selalu gagal menghemat ruang dibanding `compress-then-encrypt`?</p>
<h4>Batas Cakupan</h4>
<p>Membahas inkompresibilitas dari sudut entropi dan pencacahan; kompleksitas Kolmogorov hanya disinggung selintas.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dengan praktik rekayasa sistem dan menghubungkan ke Bab 17.D; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.3 &amp; §14.1; Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Percaya iklan perangkat lunak yang mengklaim dapat "mengompres semua jenis berkas berulang-ulang tanpa batas" (impossible lossless recompression).</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Kanal Komunikasi Diskret dan Kapasitas Kanal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan transmisi data melewati kanal berderau sebagai masalah optimasi Informasi Timbal Balik, mendefinisikan Kapasitas Kanal C, menghitungnya pada BSC dan BEC, serta menjelaskan Teorema Pengkodean Kanal Berderau.</p>
<details>
<summary><h3>A. Model Kanal Tanpa Memori Diskret (DMC) dan Matriks Transisi p(y | x)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Model Kanal Tanpa Memori Diskret (DMC) dan Matriks Transisi p(y | x).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merepresentasikan kanal komunikasi diskret melalui matriks transisi `p(y | x)` dan membedakan sifat tanpa memori dari kanal berkorelasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Komponen DMC: alfabet masukan `𝒳`, alfabet keluaran `𝒴`, dan matriks peluang transisi `p(y | x)` dengan setiap baris berjumlah `1`</li><li>Sifat tanpa memori (memoryless): `p(y₁,...,yₙ | x₁,...,xₙ) = Π_{i=1}^n p(yᵢ | xᵢ)`</li><li>Contoh DMC klasik: Kanal Tanpa Derau (`p(y|x) = δ_{xy}`), Kanal Biner Simetris (BSC), dan Kanal Penghapusan Biner (BEC)</li><li>Alur perhitungan: masukan `p(x)` → gabungan `p(x, y) = p(x)p(y | x)` → keluaran `p(y)` → `I(X; Y)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kanal Tanpa Memori Diskret (DMC)</strong> memetakan setiap simbol masukan `x ∈ 𝒳` secara independen ke simbol keluaran `y ∈ 𝒴` menurut distribusi bersyarat tetap `p(y | x)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan tiap baris matriks kanal berjumlah `1`. 2) Pilih distribusi masukan `p(x)`. 3) Hitung `p(y) = Σ_x p(x)p(y | x)` lalu `I(X; Y)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kanal biner asimetris (Z-channel) mengirim `0 → 0` dengan pasti (`p(0|0) = 1, p(1|0) = 0`), namun `1` bisa meleset ke `0` dengan peluang `0,5` (`p(0|1) = 0,5, p(1|1) = 0,5`). Jika masukan seragam `p(0)=p(1)=0,5`, maka `p(Y=0) = 0,5(1) + 0,5(0,5) = 0,75` dan `p(Y=1) = 0,25` (`H(Y) = H₂(0,25) ≈ 0,8113 bit`). Sedangkan `H(Y | X) = 0,5(0) + 0,5 H₂(0,5) = 0,5 bit`. Maka `I(X; Y) = 0,8113 - 0,5 = 0,3113 bit/penggunaan`. Latihan: Hitung `I(X; Y)` pada Z-channel yang sama jika `p(X=1) = 0,4`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kanal diskret tanpa memori; kanal Gaussian kontinu dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 6.E &amp; Bab 8 ke optimasi kapasitas di Subbab 15.B–15.D; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §7.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `I(X; Y)` hanya bergantung pada matriks kanal `p(y | x)` saja tanpa bergantung pada pemilihan distribusi masukan `p(x)`.</p>
</details>
<details>
<summary><h3>B. Definisi Kapasitas Kanal Informasi C = max_{p(x)} I(X; Y)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Kapasitas Kanal Informasi C = max_{p(x)} I(X; Y).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendefinisikan kapasitas kanal informasi `C`, sifat kecekungannya terhadap `p(x)`, serta menghitung kapasitas untuk kanal tanpa derau dan kanal bersyarat simetris sederhana.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi: `C = max_{p(x)} I(X; Y)` bit per penggunaan kanal</li><li>Mengapa maksimum selalu ada dan dapat dicapai: `I(X; Y)` fungsi cekung terhadap `p(x)` pada himpunan kompak simpleks probabilitas</li><li>Batas wajar: `0 ≤ C ≤ min(log₂ |𝒳|, log₂ |𝒴|)`</li><li>Untuk kanal ideal tanpa derau (`|𝒳| = |𝒴| = M`): `C = log₂ M` dicapai pada `p(x) = 1/M`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kapasitas Kanal Informasi</strong> `C` adalah nilai maksimum Informasi Timbal Balik antara masukan dan keluaran kanal atas seluruh kemungkinan distribusi probabilitas masukan `p(x)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa simetri kanal: untuk kanal simetris, masukan seragam `p(x) = 1/|𝒳|` memaksimalkan `I(X; Y)`. 2) Untuk kanal tak-simetris, maksimalkan `H(Y) - H(Y | X)` terhadap variabel `p(x)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kanal tanpa derau dengan 4 simbol masukan `{A, B, C, D}` namun simbol `C` dan `D` selalu dipetakan ke keluaran yang sama (`Y ∈ {1, 2, 3}`), masukan optimal cukup memakai `3` simbol unik `{A, B, C}` berpeluang `1/3` dan `p(D) = 0`. Dengan begitu `H(Y) = log₂ 3 ≈ 1,585 bit` dan `H(Y | X) = 0`, menghasilkan `C = 1,585 bit/penggunaan`. Latihan: Berapakah kapasitas kanal konstan di mana semua masukan `x` selalu menghasilkan `y = 0`?</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi dan kasus simetris/sederhana; optimasi numerik Arimoto-Blahut untuk kanal asimetris umum di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi konsep inti untuk Subbab 15.C–15.E; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §7.1–§7.2; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kapasitas Z-channel dicapai tepat di `p(1) = 0,5` seperti BSC (pada Z-channel dengan `p(0|1)=0,5`, maksimum `I` sebenarnya sedikit di bawah `p(1)=0,5`, yaitu `C ≈ 0,3219 bit` pada `p(1) = 0,4`).</p>
</details>
<details>
<summary><h3>C. Binary Symmetric Channel (BSC): Rumus C = 1 - H₂(p)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Binary Symmetric Channel (BSC): Rumus C = 1 - H₂(p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan dan menghitung kapasitas Kanal Biner Simetris (BSC) dengan peluang bit terbalik `p`.</p>
<h4>Poin bahasan</h4>
<ul><li>Model BSC(`p`): masukan &amp; keluaran `{0, 1}`; bit benar dengan peluang `1 - p` dan terbalik dengan peluang `p`</li><li>Penurunan: `I(X; Y) = H(Y) - H(Y | X) = H(Y) - H₂(p) ≤ 1 - H₂(p)`</li><li>Kesetaraan `H(Y) = 1 bit` dicapai saat masukan seragam `p(X=0) = p(X=1) = 0,5`, sehingga `C_BSC = 1 - H₂(p)`</li><li>Kasus ekstrem: `p = 0` atau `p = 1` memberi `C = 1 bit`; `p = 0,5` memberi `C = 0 bit` (keluaran independen total dari masukan)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kapasitas BSC</strong> bernilai `C = 1 - H₂(p)` bit per transmisi bit; menariknya, kanal yang membalik bit dengan peluang `p = 0,9` sama bergunanya dengan `p = 0,1` (tinggal membalik semua bit di penerima!).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Substitusikan `p` ke `H₂(p)` (Bab 3.C). 2) Hitung `C = 1 - H₂(p)`. 3) Kalikan dengan laju simbol per detik untuk batas bps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tautan radio mengalami bit-flip `p = 0,1`. Kapasitasnya adalah `C = 1 - H₂(0,1) ≈ 1 - 0,4690 = 0,5310 bit/transmisi`. Artinya untuk mengirim `1.000` bit informasi secara andal lewat kanal ini, dibutuhkan minimal `1.000 / 0,5310 ≈ 1.884` pengiriman bit fisik (sisanya adalah redundansi koreksi galat). Jika `p = 0,5`, `C = 1 - 1 = 0 bit`. Latihan: Hitung kapasitas BSC untuk `p = 0,01` (gunakan `H₂(0,01) ≈ 0,0808 bit`) dan `p = 0,25`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada penurunan dan perhitungan kapasitas BSC; konstruksi kode koreksi galat (LDPC/Hamming) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung Bab 3.C &amp; Bab 8.A; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §7.1.4; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira BSC dengan `p = 0,1` memiliki kapasitas `1 - 0,1 = 0,9 bit` (keliru besar: kapasitas `0,531 bit`, karena ketidaktahuan di mana letak bit yang salah juga memakan informasi!).</p>
</details>
<details>
<summary><h3>D. Binary Erasure Channel (BEC): Rumus C = 1 - ε dan Perbandingan dengan BSC</h3></summary>
<p><strong>Catatan:</strong> Fokus: Binary Erasure Channel (BEC): Rumus C = 1 - ε dan Perbandingan dengan BSC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan kapasitas Kanal Penghapusan Biner (BEC) `C = 1 - ε` dan menjelaskan mengapa penghapusan (erasure) jauh lebih ringan daripada pembalikan bit (error).</p>
<h4>Poin bahasan</h4>
<ul><li>Model BEC(`ε`): masukan `{0, 1}`, keluaran `{0, 1, e}` (tanda tanya/hilang dengan peluang `ε`)</li><li>Penurunan: saat `Y ≠ e` (`1 - ε`), `X` diketahui pasti (`H(X | Y ≠ e) = 0`); saat `Y = e` (`ε`), `H(X | Y = e) = H(X)`</li><li>Maka `I(X; Y) = H(X) - ε H(X) = (1 - ε) H(X)`, maksimum di `H(X) = 1 bit`, sehingga `C_BEC = 1 - ε`</li><li>Perbandingan tajam: pada `p = ε = 0,1`, `C_BEC = 0,90 bit` sedangkan `C_BSC = 0,531 bit` karena BEC *tahu di mana* bit yang hilang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kapasitas BEC</strong> adalah `C = 1 - ε` bit per transmisi; berbeda dari BSC, pada BEC penerima tidak pernah menerima bit bohong—ia hanya tahu bit mana yang terhapus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan rumus langsung `C_BEC = 1 - ε`. 2) Bandingkan `1 - ε` dengan `1 - H₂(p)` bila membandingkan kanal penghapusan vs kanal pembalikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada protokol jaringan paket (TCP/UDP), paket yang korup CRC-nya dibuang oleh penerima—ini mengubah kanal menjadi model penghapusan (BEC). Jika `15%` paket hilang (`ε = 0,15`), kapasitas masih `1 - 0,15 = 0,85` dari laju penuh! Bandingkan jika `15%` bit dibalik diam-diam tanpa deteksi (BSC): `H₂(0,15) ≈ 0,6098`, sehingga kapasitas anjlok menjadi `1 - 0,6098 = 0,3902`! Latihan: Hitung selisih kapasitas antara BEC dan BSC pada tingkat gangguan `0,20`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada model BEC dan perbandingannya dengan BSC.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 15.C dengan kanal penting di jaringan internet; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §7.1.5; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan tingkat hilangnya paket `ε = 0,1` dengan kapasitas BSC `1 - H₂(0,1)` padahal penghapusan yang lokasinya diketahui hanya memotong kapasitas sebesar `ε`.</p>
</details>
<details>
<summary><h3>E. Teorema Pengkodean Kanal Berderau dan Pemisahan Sumber-Kanal</h3></summary>
<p><strong>Catatan:</strong> Fokus: Teorema Pengkodean Kanal Berderau dan Pemisahan Sumber-Kanal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan makna Teorema Pengkodean Kanal Berderau Shannon (R &lt; C memungkinkan galat → 0) serta syarat berlakunya Teorema Pemisahan Sumber-Kanal.</p>
<h4>Poin bahasan</h4>
<ul><li><strong>Teorema Pengkodean Kanal Berderau (Shannon 1948):</strong> untuk setiap laju `R &lt; C`, terdapat kode blok panjang `n` yang mencapai peluang galat blok `Pₑ^(n) → 0` saat `n → ∞`</li><li>Konverse (via Fano, Bab 11.E): jika `R &gt; C`, maka `Pₑ` tidak dapat menuju `0`</li><li><strong>Teorema Pemisahan Sumber-Kanal:</strong> sumber dengan laju entropi `H(χ)` dapat dikirim andal lewat kanal berkapasitas `C` jika dan hanya jika `H(χ) &lt; C`</li><li>Konsekuensi arsitektural: kompresi sumber (Buku 17–18) dan pengkodean kanal dapat dirancang secara terpisah tanpa kehilangan optimalitas asimtotik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Teorema Kapasitas Kanal</strong> menjamin komunikasi hampir bebas galat pada kanal berderau asalkan laju informasi di bawah kapasitas `C`—tanpa perlu menaikkan daya hingga tak terhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji kelayakan transmisi andal: 1) Hitung entropi sumber `H` (dalam bit/simbol). 2) Hitung kapasitas kanal `C` (dalam bit/simbol atau bit/detik). 3) Pastikan `R_sumber &lt; C`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sensor menghasilkan simbol 4 keadaan berpeluang `[0,5; 0,25; 0,125; 0,125]` (`H(X) = 1,75 bit/simbol`) sebanyak `100` simbol/detik (`R_data = 175 bit/detik`). Sinyal dikirim lewat BSC(`p = 0,1`, `C = 0,531 bit/penggunaan`) berkecepatan `400` penggunaan/detik (`C_total = 400 × 0,531 = 212,4 bit/detik`). Karena `175 &lt; 212,4`, transmisi bebas galat mungkin! Tanpa kompresi (`200 bit/detik`), tetap masih cukup, namun jika `p = 0,15` (`C_total = 156,1 bit/detik`), komunikasi andal menjadi mustahil (`175 &gt; 156,1`). Latihan: Berapa laju simbol maksimum sensor di atas agar tetap andal pada `C_total = 212,4 bit/detik`?</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan makna teoretis teorema kedua Shannon tanpa menurunkan bukti pengkodean acak (random coding) lengkap maupun desain kode ECC.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 11.E (Fano), Bab 14 (Kompresi), dan Bab 15; rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian II §13; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §7.7 &amp; §7.13.</p>
<h4>Kesalahan umum</h4>
<p>Mengira komunikasi bebas galat di kanal berderau mensyaratkan laju pengiriman turun ke `0`, padahal laju tetap bisa positif selama `&lt; C` (melalui pengkodean blok panjang).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Entropi Diferensial dan Kanal Gaussian (AWGN)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep entropi ke peubah acak kontinu (entropi diferensial), menyoroti perangkap nilai negatif dan ketergantungan skala, serta menurunkan Hukum Shannon-Hartley untuk kanal Gaussian.</p>
<details>
<summary><h3>A. Definisi Entropi Diferensial h(X) untuk Peubah Acak Kontinu</h3></summary>
<p><strong>Catatan:</strong> Fokus: Definisi Entropi Diferensial h(X) untuk Peubah Acak Kontinu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung entropi diferensial `h(X)` untuk distribusi seragam kontinu dan distribusi eksponensial.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi: `h(X) = -∫_{supp(f)} f(x) log₂ f(x) dx` (atau `ln f(x)` dalam nat)</li><li>Hubungan diskretisasi lebar `Δ`: `H(X^Δ) ≈ h(X) - log₂ Δ` saat `Δ → 0`</li><li>Untuk distribusi Seragam `[a, b]`: `f(x) = 1/(b - a)`, sehingga `h(X) = log₂(b - a)`</li><li>Untuk distribusi Eksponensial(`λ`): `f(x) = λ e^{-λx}` (`x ≥ 0`), sehingga `h(X) = log₂(e / λ)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Diferensial</strong> `h(X)` mengukur volume efektif dukungan distribusi kontinu pada skala logaritmik, yang dalam satuan bit tidak lagi berupa jumlah bit absolut karena presisi tak terhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan fungsi kerapatan peluang `f(x)` dan batas dukungannya. 2) Evaluasi integral `-∫ f(x) log₂ f(x) dx`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `X ~ Uniform(0, 4)`: `f(x) = 1/4`, sehingga `h(X) = log₂ 4 = +2,0 bit`. Jika lebar interval dipersempit menjadi `Uniform(0, 0,25)`: `f(x) = 4`, sehingga `h(X) = log₂(0,25) = -2,0 bit`! Nilai negatif muncul wajar karena kepadatan peluang `&gt; 1` pada interval sempit. Latihan: Hitung `h(X)` dalam nat untuk `X ~ Eksponensial(λ = 2)`.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada distribusi kontinu satu dimensi dasar.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Bab 3 ke domain kontinu dan menjadi dasar Subbab 16.B–16.E; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap `h(X) &lt; 0` sebagai kesalahan hitung atau kontradiksi terhadap `H(X) ≥ 0` pada peubah diskret.</p>
</details>
<details>
<summary><h3>B. Perbedaan Krusial h(X) vs H(X): Nilai Negatif dan Ketergantungan Skala</h3></summary>
<p><strong>Catatan:</strong> Fokus: Perbedaan Krusial h(X) vs H(X): Nilai Negatif dan Ketergantungan Skala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa `h(aX) = h(X) + log₂ |a|` dan mengapa hanya selisih entropi diferensial (seperti `I(X; Y) = h(X) - h(X | Y)`) yang invarian terhadap perubahan satuan.</p>
<h4>Poin bahasan</h4>
<ul><li>Invariansi translasi: `h(X + c) = h(X)` (menggeser pusat tidak mengubah lebar)</li><li>Pergeseran skala: `h(aX) = h(X) + log₂ |a|` (mengubah meter ke sentimeter `a = 100` menambah `h` sebesar `log₂ 100 ≈ 6,64 bit`!)</li><li>Mengapa `I(X; Y) = h(X) - h(X | Y)` dan `D_KL(f || g)` tetap non-negatif dan invarian terhadap skala (`log₂ |a|` saling meniadakan)</li><li>Makna fisik: `H(X^Δ)` butuh tambahan `-log₂ Δ` bit untuk menentukan ketelitian pengukuran `Δ`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Sensitivitas Skala</strong> `h(aX) = h(X) + log₂ |a|` berarti nilai tunggal `h(X)` bergantung pada satuan pengukuran, sedangkan selisih `h(X) - h(X | Y)` bebas satuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu gunakan `h(X) - h(X | Y)` atau `D_KL` saat membandingkan besaran informasi kontinu agar efek satuan (`log₂ |a|`) saling hapus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika tegangan `X ~ Uniform(0, 1 V)` (`h(X) = 0 bit`) dinyatakan dalam milivolt `Y = 1000 X ~ Uniform(0, 1000 mV)`, maka `h(Y) = 0 + log₂(1000) ≈ 9,966 bit`. Namun jika ada derau `Z ~ Uniform(0, 0,1 V)` (`h(Z) ≈ -3,322 bit`, atau dalam mV `h(1000Z) ≈ 6,644 bit`), maka `I = h(Y) - h(Y|X)` tetap sama persis pada kedua satuan! Latihan: Jika `h(X) = 3,5 bit`, berapakah `h(4X + 10)`?</p>
<h4>Batas Cakupan</h4>
<p>Membahas transformasi linear skalar sebagai pengaman pemakaian `h(X)`.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 16.A dan mencegah salah tafsir di Subbab 16.C–16.E; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §8.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `h(aX) = h(X)` seperti pada entropi diskret (di mana `H(2X) = H(X)`).</p>
</details>
<details>
<summary><h3>C. Entropi Diferensial Distribusi Normal dan Sifat Entropi Maksimum</h3></summary>
<p><strong>Catatan:</strong> Fokus: Entropi Diferensial Distribusi Normal dan Sifat Entropi Maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung entropi diferensial distribusi Gaussian `𝓝(μ, σ²)` dan menjelaskan mengapa Gaussian memaksimalkan entropi untuk variansi `σ²` tetap.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus eksak: untuk `X ~ 𝓝(μ, σ²)`, `h(X) = ½ log₂(2πeσ²)` bit (atau `½ ln(2πeσ²)` nat)</li><li>Tidak bergantung pada rata-rata `μ` (karena `h(X + μ) = h(X)`)</li><li>Teorema Entropi Maksimum Kontinu: di antara semua distribusi kontinu dengan variansi `≤ σ²`, distribusi Normal memiliki `h(X)` terbesar</li><li>Konsekuensi praktis: derau Gaussian adalah skenario "derau terburuk" bagi komunikasi berdaya terbatas</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Entropi Diferensial Gaussian</strong> bernilai `½ log₂(2πeσ²)` bit dan menjadi batas atas entropi bagi sebarang distribusi kontinu bervariansi `σ²`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan `σ²` ke `½ log₂(2πeσ²)` (dengan `2πe ≈ 17,0795`, `½ log₂(2πe) ≈ 2,0471 bit`). Maka `h(X) ≈ 2,0471 + log₂ σ` bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `X ~ 𝓝(0, 1)` (`σ = 1`), `h(X) = ½ log₂(2πe) ≈ 2,0471 bit`. Bandingkan dengan distribusi seragam yang memiliki variansi sama `σ² = 1` (yakni `Uniform(-√3, √3)` berlebar `2√3 ≈ 3,4641`): `h(Uniform) = log₂(2√3) ≈ 1,7925 bit &lt; 2,0471 bit`! Latihan: Hitung `h(X)` dalam bit untuk `X ~ 𝓝(10, 4)` (`σ = 2`).</p>
<h4>Batas Cakupan</h4>
<p>Membahas distribusi Normal 1 dimensi; kasus multivariat `½ log₂((2πe)ⁿ det Σ)` cukup dirujuk.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan bakar langsung penurunan kapasitas kanal AWGN di Subbab 16.D; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §8.1 &amp; §12.1.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan `σ` alih-alih `σ²` ke dalam `½ log₂(2πeσ²)` (atau lupa faktor `½` di depan `log₂`).</p>
</details>
<details>
<summary><h3>D. Kanal Gaussian (AWGN) dan Kapasitas per Penggunaan C = ½ log₂(1 + P/N)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kanal Gaussian (AWGN) dan Kapasitas per Penggunaan C = ½ log₂(1 + P/N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan kapasitas kanal Additive White Gaussian Noise (AWGN) dengan batas daya sinyal `P` dan variansi derau `N`.</p>
<h4>Poin bahasan</h4>
<ul><li>Model kanal: `Y = X + Z` dengan kendala daya rata-rata `E[X²] ≤ P` dan derau `Z ~ 𝓝(0, N)` independen dari `X`</li><li>Karena `E[Y²] = E[X²] + E[Z²] ≤ P + N`, entropi keluaran dibatasi oleh distribusi Normal: `h(Y) ≤ ½ log₂(2πe(P + N))`</li><li>Sementara `h(Y | X) = h(Z) = ½ log₂(2πeN)`</li><li>Maka `I(X; Y) = h(Y) - h(Z) ≤ ½ log₂(1 + P/N)` bit per penggunaan, dicapai tepat saat `X ~ 𝓝(0, P)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kapasitas Kanal AWGN</strong> per transmisi diskret adalah `C = ½ log₂(1 + SNR)` bit/penggunaan, dengan `SNR = P / N` sebagai rasio daya sinyal terhadap derau.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung rasio `SNR = P / N` (dalam skala linear, bukan dB!). 2) Substitusikan ke `½ log₂(1 + SNR)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kanal AWGN memiliki daya sinyal `P = 15 mW` dan daya derau `N = 5 mW` (`SNR = 15 / 5 = 3`). Kapasitas per penggunaannya adalah `C = ½ log₂(1 + 3) = ½ log₂ 4 = 1,0 bit/penggunaan`. Artinya maksimal 1 bit informasi bebas galat per sampel waktu dapat dikirim, dan untuk mencapainya sinyal masukan harus berdistribusi menyerupai Gaussian `𝓝(0, 15)`. Latihan: Hitung kapasitas per penggunaan jika `SNR = 7`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kanal AWGN waktu diskret; konversi ke lebar pita kontinu `B` Hz dibahas di Subbab 16.E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 16.C dengan Hukum Shannon-Hartley (Subbab 16.E); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §9.1.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan nilai `SNR` dalam satuan desibel (`dB`) langsung ke `1 + SNR` tanpa mengonversinya lebih dulu via `SNR_linear = 10^{SNR_dB / 10}`.</p>
</details>
<details>
<summary><h3>E. Hukum Shannon-Hartley: C = B log₂(1 + SNR) dalam Bit per Detik</h3></summary>
<p><strong>Catatan:</strong> Fokus: Hukum Shannon-Hartley: C = B log₂(1 + SNR) dalam Bit per Detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kapasitas kanal kontinu berlebar pita `B` Hz menggunakan Hukum Shannon-Hartley dan menganalisis trade-off bandwidth vs daya.</p>
<h4>Poin bahasan</h4>
<ul><li>Teorema sampling Nyquist-Shannon: kanal selebar `B` Hz mendukung `2B` sampel independen per detik</li><li>Mengalikan `2B` sampel/detik dengan `½ log₂(1 + SNR)` menghasilkan <strong>Hukum Shannon-Hartley</strong>: `C = B log₂(1 + S / N)` bit/detik</li><li>Dengan daya derau total `N = N₀ B` (spektrum derau putih `N₀` W/Hz), saat `B → ∞`, kapasitas konvergen ke batas daya `C_∞ ≈ 1,4427 · (S / N₀)` bps!</li><li>Batas fundamental komunikasi ruang angkasa: menaikkan bandwidth tak berhingga tidak membuat kapasitas tak berhingga jika daya `S` tetap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Hukum Shannon-Hartley</strong> `C = B log₂(1 + S / N)` menyatakan kapasitas maksimum (bps) kanal kontinu berlebar pita `B` Hz di bawah derau Gaussian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan `B` dalam Hz dan `S / N` dalam rasio daya linear. 2) Hitung `C = B log₂(1 + S/N)` bps. 3) Untuk kasus `N = N₀ B`, uji efek perubahan `B` pada `S / (N₀ B)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kanal suara telepon memiliki lebar pita `B = 3.000 Hz` dan `SNR = 30 dB` (`SNR_linear = 10^{30/10} = 1.000`). Kapasitas maksimumnya `C = 3.000 × log₂(1 + 1.000) ≈ 3.000 × 9,967 ≈ 29.900 bps` (~30 kbps). Inilah alasan teoretis mengapa modem dial-up analog mentok di sekitar 33,6–56 kbps! Latihan: Hitung kapasitas kanal Wi-Fi `B = 20 MHz` jika `SNR = 20 dB` (`SNR_linear = 100`).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas Shannon-Hartley; detail modulasi QAM/OFDM di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dan melengkapi Bab 15 untuk kanal kontinu; rujukan: Claude E. Shannon, A Mathematical Theory of Communication (1948), Bagian IV §24; Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §9.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kapasitas tumbuh tak terbatas saat `B → ∞` dengan mengabaikan bahwa daya derau `N = N₀ B` ikut naik membesar seiring pelebaran pita.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Estimasi Entropi Empiris dan Pengukuran Data Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transisi dari distribusi teoretis yang diketahui ke data mentah nyata: menghitung estimator entropi plug-in, memahami bias sampel kecil, koreksi Miller-Madow, serta membaca entropi file untuk deteksi enkripsi.</p>
<details>
<summary><h3>A. Estimator Plug-In (Maximum Likelihood) dari Frekuensi Sampel</h3></summary>
<p><strong>Catatan:</strong> Fokus: Estimator Plug-In (Maximum Likelihood) dari Frekuensi Sampel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung estimasi entropi empiris `Ĥ_ML` langsung dari vektor frekuensi kemunculan simbol dalam sampel berukuran `N`.</p>
<h4>Poin bahasan</h4>
<ul><li>Estimasi peluang empiris: `p̂(x) = count(x) / N`</li><li>Estimator plug-in: `Ĥ_ML(X) = -Σ_{x : count(x) &gt; 0} p̂(x) log₂ p̂(x)`</li><li>Rumus ekuivalen bebas pembagian berulang: `Ĥ_ML = log₂ N - (1/N) Σ c(x) log₂ c(x)`</li><li>Kapan estimator plug-in akurat: ketika jumlah sampel `N ≫ |𝒳|` (misal puluhan hingga ratusan kali ukuran alfabet)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Estimator Plug-In</strong> `Ĥ_ML` mengganti peluang sejati `p(x)` yang tidak diketahui dengan frekuensi relatif sampel `count(x) / N`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung jumlah kemunculan `c(x)` tiap simbol unik dan total `N`. 2) Hitung `p̂(x) = c(x)/N`. 3) Hitung `-Σ p̂(x) log₂ p̂(x)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari `N = 20` paket jaringan tercatat status `{OK: 12, WARN: 5, ERR: 3}`. Peluang empirisnya `p̂ = [0,60; 0,25; 0,15]`. Maka `Ĥ_ML = -(0,60 log₂ 0,60 + 0,25 log₂ 0,25 + 0,15 log₂ 0,15) ≈ 0,4422 + 0,5000 + 0,4105 = 1,3527 bit/paket`. Latihan: Hitung `Ĥ_ML` dari string 8 karakter `"ABACABAD"`.</p>
<h4>Batas Cakupan</h4>
<p>Membahas estimasi plug-in frekuensi tunggal; estimasi proses berkorelasi dibahas pada konteks laju entropi Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani teori Bab 3 ke data nyata; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §11.1; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `Ĥ_ML` pada sampel kecil merupakan taksiran tak-bias (unbiased) bagi `H(X)` sejati.</p>
</details>
<details>
<summary><h3>B. Bias ke Bawah (Underestimation Bias) pada Sampel Kecil</h3></summary>
<p><strong>Catatan:</strong> Fokus: Bias ke Bawah (Underestimation Bias) pada Sampel Kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa `E[Ĥ_ML] &lt; H(X)` dan mengidentifikasi rezim berbahaya di mana `N` sebanding dengan ukuran alfabet `|𝒳|`.</p>
<h4>Poin bahasan</h4>
<ul><li>Karena fungsi `H(p)` cekung ketat, Ketaksamaan Jensen (Bab 4.B) memastikan `E[H(p̂)] ≤ H(E[p̂]) = H(p)`</li><li>Artinya estimator plug-in **selalu bias ke bawah** (rata-rata menaksir entropi terlalu rendah)</li><li>Contoh ekstrem: sumber seragam 256 byte (`H = 8 bit`) namun baru disampel `N = 16` byte → `Ĥ_ML ≤ log₂ 16 = 4 bit` (anjlok 50%!)</li><li>Simbol langka yang belum sempat muncul di sampel seolah-olah dianggap berpeluang `0`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Bias ke Bawah Entropi Empiris</strong> adalah fenomena sistematis di mana `E[Ĥ_ML] &lt; H(X)` akibat kecekungan entropi dan simbol langka yang terlewat pada `N` terbatas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum mempercayai `Ĥ_ML`, bandingkan `N` dengan `|𝒳|`: jika `N &lt; 5 · |𝒳|` atau banyak simbol hanya muncul 1 kali, laporkan adanya bias ke bawah dan gunakan koreksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan koin adil (`H(X) = 1,0 bit`) dilempar hanya `N = 2` kali. Ruang hasil: `(HH)` peluang `0,25` (`Ĥ = 0`), `(TT)` peluang `0,25` (`Ĥ = 0`), `(HT)` atau `(TH)` peluang `0,50` (`Ĥ = 1`). Nilai harapan estimatornya `E[Ĥ_ML] = 0,25(0) + 0,25(0) + 0,50(1) = 0,50 bit`—melenceng `50%` di bawah nilai sejati `1,0 bit`! Latihan: Hitung `E[Ĥ_ML]` untuk koin adil yang dilempar `N = 3` kali.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada bukti kecekungan dan contoh diskret kecil.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan Ketaksamaan Jensen (Bab 4.B) pada statistik sampel (Subbab 17.A); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.6–§2.7.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan entropi dua korpus dengan ukuran sampel `N` berbeda jauh (misal `N₁ = 100` vs `N₂ = 100.000`) menggunakan `Ĥ_ML` mentah tanpa koreksi atau subsampling.</p>
</details>
<details>
<summary><h3>C. Koreksi Bias Miller-Madow dan Kapan Harus Berhati-Hati</h3></summary>
<p><strong>Catatan:</strong> Fokus: Koreksi Bias Miller-Madow dan Kapan Harus Berhati-Hati.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung estimator terkoreksi Miller-Madow `Ĥ_MM` serta mengetahui batas kapan koreksi asimtotik itu mulai gagal.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus Miller-Madow: `Ĥ_MM = Ĥ_ML + (m̂ - 1) / (2 N ln 2)` (dalam bit, atau `(m̂ - 1)/(2N)` dalam nat)</li><li>Di sini `m̂` adalah jumlah simbol unik yang benar-benar teramati minimal sekali dalam sampel (`count(x) &gt; 0`)</li><li>Asal suku koreksi: ekspansi Taylor orde kedua dari `H(p̂)` di sekitar `p`</li><li>Batas keabsahan: akurat bila `N &gt; m̂`; jika `N ≪ |𝒳|` (rezim undersampled parah), koreksi Miller-Madow tetap kurang cukup</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Koreksi Miller-Madow</strong> menambahkan kompensasi `(m̂ - 1) / (2 N ln 2)` bit ke `Ĥ_ML` untuk meredam bias orde pertama `O(1/N)`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `Ĥ_ML` dan `m̂` (jumlah kategori teramati). 2) Hitung koreksi `(m̂ - 1) / (2 · N · 0,69315)`. 3) Tambahkan ke `Ĥ_ML` (dan pastikan tidak melampaui `log₂ |𝒳|`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sampel `N = 20` di Subbab 17.A (`Ĥ_ML = 1,3527 bit`, `m̂ = 3` kategori teramati): suku koreksinya adalah `(3 - 1) / (2 × 20 × 0,69315) = 2 / 27,726 ≈ 0,0721 bit`. Maka taksiran terkoreksinya `Ĥ_MM = 1,3527 + 0,0721 = 1,4248 bit` (tetap di bawah batas `log₂ 3 ≈ 1,585 bit`). Latihan: Hitung `Ĥ_MM` jika `N = 50`, `m̂ = 5`, dan `Ĥ_ML = 1,90 bit`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada koreksi Miller-Madow klasik; estimator Bayesian tingkat lanjut (NSB/Chao-Shen) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi perbaikan langsung atas Subbab 17.B; rujukan: George A. Miller, "Note on the bias of information estimates" dalam Information Theory in Psychology (1955); Liam Paninski, "Estimation of entropy and mutual information", Neural Computation (2003), §2–§3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `m̂` dalam rumus Miller-Madow adalah ukuran alfabet teoretis `|𝒳|` saat tidak semua simbol muncul; yang dimasukkan adalah jumlah kelas *yang teramati* `m̂` (meski beberapa pustaka memakai `|𝒳|` bila semua kelas sering muncul).</p>
</details>
<details>
<summary><h3>D. Audit Entropi Berkas Byte (0..255) untuk Deteksi Kompresi dan Enkripsi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Audit Entropi Berkas Byte (0..255) untuk Deteksi Kompresi dan Enkripsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan profil entropi tingkat-byte (`0` hingga `8 bit/byte`) untuk membedakan teks polos, kode program, data terkompresi, dan data terenkripsi atau ransomware.</p>
<h4>Poin bahasan</h4>
<ul><li>Skala entropi byte: `0 bit/byte` (konstan, misal blok nol), `~3,5–5,0 bit/byte` (teks ASCII/kode sumber), `~7,5–7,9 bit/byte` (kompresi ZIP/JPEG), `~7,98–8,00 bit/byte` (enkripsi kuat / PRNG)</li><li>Penerapan pada keamanan siber: pemindaian blok berkas (sliding window) untuk mendeteksi payload terselubung atau aktivitas enkripsi ransomware</li><li>Jebakan ukuran jendela terlalu kecil (misal blok 64 byte memberi `Ĥ_ML ≤ 6 bit` meski terenkripsi, akibat bias Bab 17.B!)</li><li>Mengapa entropi tinggi merupakan syarat perlu, tetapi bukan syarat cukup, untuk membuktikan enkripsi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Profil Entropi Byte</strong> mengukur `Ĥ_ML` atas histogram 256 nilai byte (`0x00–0xFF`) sebagai indikator cepat struktur atau keacakan isi berkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih ukuran jendela cukup besar (misal `N ≥ 4.096` byte agar bias `&lt; 0,05 bit`). 2) Hitung histogram 256 byte dan `Ĥ_ML`. 3) Klasifikasikan berdasar pita `0–8 bit/byte`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah berkas 10 KB memiliki `Ĥ_ML = 4,62 bit/byte` di separuh awal, lalu melonjak ke `7,992 bit/byte` di separuh akhir—pola khas arsip pengeksekusi atau skrip dengan payload terkompresi/terenkripsi tertanam di ekor berkas. Sebaliknya, jika jendela hanya `N = 64` byte, data acak murni sekalipun rata-rata terbaca `~5,8 bit/byte` (bias sampel kecil!). Latihan: Jelaskan mengapa file PNG berukuran 1 MB memiliki entropi byte mendekati `7,9 bit/byte` padahal tidak dienkripsi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi entropi tingkat-byte; teknik forensik dan kriptanalisis mendalam di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 14.E dan Subbab 17.A–17.B ke aplikasi sistem nyata; rujukan: Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan sebuah blok berentropi `7,99 bit/byte` *pasti* terenkripsi berbahaya, padahal berkas terkompresi modern (Zstd/ZIP/AVIF) juga mendekati `8 bit/byte`.</p>
</details>
<details>
<summary><h3>E. Uji Kewajaran Data Acak dan Batas Entropi Terhadap Urutan Terstruktur</h3></summary>
<p><strong>Catatan:</strong> Fokus: Uji Kewajaran Data Acak dan Batas Entropi Terhadap Urutan Terstruktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi kelemahan entropi unigram dengan menguji urutan berulang sederhana dan memverifikasi keacakan memakai entropi blok/n-gram.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelemahan fatal histogram 1-byte: deret `0, 1, 2, ..., 255, 0, 1, 2, ...` memiliki `Ĥ_ML(unigram) = 8,000 bit/byte` sempurna, padahal deterministik sepenuhnya!</li><li>Cara mendeteksi struktur tersembunyi: ukur entropi bersyarat `Ĥ(Xₜ | Xₜ₋₁)` atau entropi perbedaan `Ĥ(Xₜ - Xₜ₋₁)`</li><li>Pada deret naik `0, 1, 2, ..., 255`: `Ĥ(Xₜ - Xₜ₋₁) = 0 bit` karena selisihnya selalu `+1`!</li><li>Koneksi balik ke Bab 13: hanya sumber dengan laju entropi `H(χ) ≈ 8 bit/byte` yang benar-benar acak</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Uji Keacakan Bertingkat</strong> mengevaluasi entropi pada selisih atau pasangan berurutan (`n`-gram) untuk mengungkap pola yang lolos dari histogram unigram.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `Ĥ(Xₜ)`. 2) Hitung `Ĥ(Xₜ - Xₜ₋₁ mod 256)` atau `Ĥ(Xₜ, Xₜ₋₁)`. 3) Jika turun drastis di bawah `8 bit` atau `2 × Ĥ(Xₜ)`, data mengandung pola berurutan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Deret 256 byte berulang `0x00, 0x01, ..., 0xFF` selama 10 siklus (`N = 2.560` byte): setiap byte muncul tepat 10 kali (`p̂ = 1/256`), sehingga `Ĥ_ML(unigram) = 8,000 bit/byte`. Namun saat dihitung selisih bersebelahan `Dₜ = (Xₜ - Xₜ₋₁) mod 256`, seluruh 2.559 selisih bernilai `1`, sehingga `Ĥ_ML(D) = 0,000 bit`! Latihan: Jika suatu PRNG rusak selalu mengulang tiap byte dua kali (`a, a, b, b, ...`), berapakah `Ĥ_ML(unigram)` dan `Ĥ_ML(Xₜ | Xₜ₋₁)`?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemeriksaan entropi orde rendah sebagai filter awal; suite uji statistik PRNG lengkap (NIST SP 800-22) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 5.E, Bab 13, dan Subbab 17.D; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §4.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap `Ĥ_ML(unigram) = 8,000 bit/byte` sudah cukup membuktikan keacakan suatu generator angka acak.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Audit Kewajaran, dan Jembatan ke Buku 18</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum jaring relasi seluruh besaran informasi Shannon, menyajikan studi kasus terpadu sumber-kanal, menyediakan daftar periksa audit matematis, serta menyiapkan pijakan langsung menuju konstruksi Kode Prefix di Buku 18.</p>
<details>
<summary><h3>A. Peta Relasi Terpadu: H(X), H(X|Y), H(X,Y), I(X;Y), D_KL, dan C</h3></summary>
<p><strong>Catatan:</strong> Fokus: Peta Relasi Terpadu: H(X), H(X|Y), H(X,Y), I(X;Y), D_KL, dan C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merekonstruksi seluruh besaran informasi lainnya hanya dari himpunan minimal besaran yang diketahui serta memverifikasi identitasnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Pusat jaring identitas: `H(X, Y) = H(X) + H(Y | X) = H(X) + H(Y) - I(X; Y)`</li><li>Payung divergensi: `I(X; Y) = D_KL(P_{X,Y} || P_X P_Y)` dan `H(P, Q) = H(P) + D_KL(P || Q)`</li><li>Payung batas: `H(X) = log₂ |𝒳| - D_KL(P || U)` dan `C = max_{p(x)} I(X; Y)`</li><li>Tabel ringkasan rentang nilai sah dan syarat kesetaraan tiap besaran</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Jaring Identitas Informasi</strong> menghubungkan seluruh 6 besaran inti dalam satu sistem persamaan aljabar yang saling mengunci dan dapat diaudit silang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat diberi soal sebagian besaran (misal `H(X)`, `H(Y)`, `H(X, Y)`), turunkan seluruh besaran sisanya lewat identitas `I = H(X) + H(Y) - H(X, Y)`, `H(X|Y) = H(X) - I`, dan `H(Y|X) = H(Y) - I`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui `H(X) = 2,0 bit`, `H(Y) = 1,5 bit`, dan `H(X, Y) = 2,8 bit`. Seketika diperoleh: `I(X; Y) = 2,0 + 1,5 - 2,8 = 0,7 bit`; `H(X | Y) = 2,0 - 0,7 = 1,3 bit`; dan `H(Y | X) = 1,5 - 0,7 = 0,8 bit`. Audit batas: `0 ≤ 0,7 ≤ min(2,0; 1,5)` (sah!). Latihan: Jika `H(X) = 1,8 bit`, `H(X | Y) = 0,6 bit`, dan `H(Y | X) = 1,1 bit`, hitung `I(X; Y)`, `H(Y)`, dan `H(X, Y)`.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum seluruh besaran diskret Bab 3–15 sebagai peta referensi cepat.</p>
<h4>Keterkaitan</h4>
<p>Menyintesis Bab 3, 5, 6, 7, 8, 9, 10, dan 15; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.1–§2.5 &amp; §7.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghafal puluhan rumus secara terpisah tanpa menyadari semuanya berawal dari `p(x, y) = p(x) p(y | x)` dan `D_KL(P || Q)`.</p>
</details>
<details>
<summary><h3>B. Studi Kasus Terpadu: Evaluasi Rantai Kompresi dan Kanal Berderau</h3></summary>
<p><strong>Catatan:</strong> Fokus: Studi Kasus Terpadu: Evaluasi Rantai Kompresi dan Kanal Berderau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi anggaran bit end-to-end dari sumber Markov ke kanal BSC/AWGN menggunakan teori Shannon secara menyeluruh.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1 (Sumber): hitung laju entropi `H(χ)` untuk menentukan batas kompresi sumber minimal</li><li>Langkah 2 (Model): hitung penalti `D_KL(P || Q)` jika enkoder memakai model aproksimasi `Q`</li><li>Langkah 3 (Kanal): hitung kapasitas kanal `C` (BSC `1 - H₂(p)` atau AWGN `B log₂(1 + SNR)`)</li><li>Langkah 4 (Kelayakan): pastikan laju bit pasca-kompresi `R_sumber &lt; C` agar komunikasi bebas galat tercapai</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Audit End-to-End Sumber-Kanal</strong> memadukan batas kompresi sumber (`H(χ) + D_KL`) dan batas kapasitas kanal (`C`) dalam satu neraca bit yang utuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung `L_ideal = H(χ)`. 2) Tambahkan penalti model `D_KL` (jika ada). 3) Hitung `C_total`. 4) Uji apakah `R_sumber · L_aktual &lt; C_total`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kamera satelit menghasilkan `1.000` simbol/detik dari sumber 4-keadaan dengan `H(χ) = 1,5 bit/simbol`, namun kompresor memakai tabel usang sehingga `D_KL(P || Q) = 0,3 bit/simbol` (laju aktual `1,8 bit/simbol` → `1.800 bps`). Tautan radio BSC(`p = 0,1`, `C = 0,531 bit/penggunaan`) bekerja di `4.000` penggunaan/detik (`C_total = 4.000 × 0,531 = 2.124 bps`). Karena `1.800 &lt; 2.124`, pengiriman andal berhasil! Jika laju penggunaan turun ke `3.000/detik` (`C_total = 1.593 bps`), maka `1.800 &gt; 1.593` (gagal!), sehingga wajib memperbaiki model `Q` agar `D_KL → 0` (`1.500 &lt; 1.593`). Latihan: Hitung laju penggunaan kanal minimum untuk `1.500 bps` pada BSC(`p = 0,1`).</p>
<h4>Batas Cakupan</h4>
<p>Mengevaluasi kelayakan matematis end-to-end tanpa merancang algoritma kode sumber (Buku 18) atau kode kanal.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 9, 13, 14, 15, dan 16; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §7.13; David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §11.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan penalti `D_KL(P || Q)` dalam anggaran laju sumber saat mengevaluasi kelayakan kapasitas kanal.</p>
</details>
<details>
<summary><h3>C. Daftar Periksa Audit Kewajaran Angka dan Ketaksamaan Informasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Daftar Periksa Audit Kewajaran Angka dan Ketaksamaan Informasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi kekeliruan perhitungan atau klaim palsu menggunakan tujuh hukum ketidakmungkinan teori informasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Uji 1: `0 ≤ H(X) ≤ log₂ |supp(X)|` (khusus diskret; untuk kontinu `h(X)` boleh negatif)</li><li>Uji 2: `0 ≤ H(Y | X) ≤ H(Y)` dan `max(H(X), H(Y)) ≤ H(X, Y) ≤ H(X) + H(Y)`</li><li>Uji 3: `0 ≤ I(X; Y) ≤ min(H(X), H(Y))` serta `I(X; Y) = I(Y; X)`</li><li>Uji 4: `D_KL(P || Q) ≥ 0`, `H(P, Q) ≥ H(P)`, `0 ≤ D_JS ≤ 1 bit`, dan `L_kompresi ≥ H(χ)`</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Audit Kewajaran Informasi</strong> adalah verifikasi sistematis terhadap tanda, rentang batas, dan simetri setiap besaran sebelum menerima hasil perhitungan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan ke-4 kelompok uji secara berurutan pada setiap tabel hasil perhitungan atau laporan kinerja model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Seorang analis melaporkan dari data diskret: `H(X) = 1,4 bit`, `H(Y) = 1,2 bit`, `H(X | Y) = 1,3 bit`, dan `I(X; Y) = 0,2 bit`. Audit langsung menemukan 2 kontradiksi fatal: 1) `H(X | Y) = 1,3` memang `≤ H(X) = 1,4`, namun `H(X) - H(X | Y) = 1,4 - 1,3 = 0,1 ≠ 0,2` (tidak konsisten!). 2) Jika `I = 0,2`, seharusnya `H(X | Y) = 1,2` dan `H(Y | X) = 1,0`. Latihan: Temukan kesalahan pada laporan `H(X) = 2,0`, `H(Y) = 1,5`, `H(X, Y) = 1,8`.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada audit konsistensi internal besaran informasi diskret.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alat verifikasi akhir bagi seluruh Bab 3–17; rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §2.6.</p>
<h4>Kesalahan umum</h4>
<p>Menerima keluaran program secara mentah tanpa memeriksa identitas dasar `I(X; Y) = H(X) - H(X | Y) = H(Y) - H(Y | X)`.</p>
</details>
<details>
<summary><h3>D. Rangkuman Jebakan Konseptual Terbesar Sepanjang Buku 17</h3></summary>
<p><strong>Catatan:</strong> Fokus: Rangkuman Jebakan Konseptual Terbesar Sepanjang Buku 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali dan menghindari enam miskonsepsi paling umum dalam penggunaan entropi, divergensi, dan kapasitas kanal.</p>
<h4>Poin bahasan</h4>
<ul><li>Jebakan 1: Mencampur `bit` (log₂) dan `nat` (ln) tanpa faktor konversi `ln(2) ≈ 0,693`</li><li>Jebakan 2: Mengira `H(Y | X = x) ≤ H(Y)` berlaku untuk satu nilai `x` spesifik (hanya rata-rata `H(Y | X)` yang pasti `≤ H(Y)`)</li><li>Jebakan 3: Memperlakukan `D_KL(P || Q)` sebagai metrik jarak simetris</li><li>Jebakan 4: Mengira `I(X; Y; Z) ≥ 0` untuk 3 peubah atau menyamakan `h(X)` kontinu dengan `H(X)` diskret</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Peta Jebakan Konseptual</strong> merangkum batas berlakunya setiap teorema agar pembaca tidak menerapkannya di luar asumsi yang sah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap kali mengutip suatu ketaksamaan, sebutkan syaratnya: apakah berlaku rata-rata atau per titik, diskret atau kontinu, dua peubah atau banyak peubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kasus nyata jebakan gabungan: seorang pengembang melatih klasifier biner dalam PyTorch (`CrossEntropyLoss` memakai `ln` → hasil `0,60 nat`) lalu membandingkannya langsung dengan entropi label `H₂(0,3) = 0,881 bit`, dan menyimpulkan `loss &lt; H(P)` (`0,60 &lt; 0,881`, mustahil!). Setelah dikonversi, `0,60 / ln(2) = 0,866 bit` (masih salah jika bukan entropi bersyarat per sampel, atau bila dibanding pada dataset berbeda). Latihan: Sebutkan 2 jebakan ketika memakai `Ĥ_ML` pada berkas sangat kecil (`N = 32` byte).</p>
<h4>Batas Cakupan</h4>
<p>Menutup rekapitulasi konseptual sebelum melangkah ke Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Merangkum peringatan dari Bab 2.B, 6.C, 8.C, 9.C, 16.B, dan 17.B; rujukan: David J. C. MacKay, Information Theory, Inference, and Learning Algorithms (2003), §2 &amp; §8.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh sifat entropi diskret dua peubah otomatis terbawa ke kasus kontinu maupun multivariat tiga peubah.</p>
</details>
<details>
<summary><h3>E. Jembatan ke Buku 18: Dari Batas Entropi Menuju Kode Prefix Nyata</h3></summary>
<p><strong>Catatan:</strong> Fokus: Jembatan ke Buku 18: Dari Batas Entropi Menuju Kode Prefix Nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan bagaimana batas teoretis Buku 17 (`H(X)`, `H(χ)`, `D_KL`, `1/n`) diwujudkan oleh algoritma pengkodean praktis di Buku 18 (Huffman, Arithmetic Coding, LZ77, dan LZW).</p>
<h4>Poin bahasan</h4>
<ul><li>Buku 17 menetapkan *batas bawah* `H(X)` dan *penalti pemodelan* `D_KL(P || Q)`; Buku 18 membangun *algoritma* yang mencapainya</li><li><strong>Kode Huffman</strong>: mencapai panjang optimal di antara semua kode prefix simbol tunggal (`H(X) ≤ L_Huffman &lt; H(X) + 1`)</li><li><strong>Arithmetic Coding</strong>: memetakan seluruh aliran pesan ke sub-interval `[0, 1)`, meniadakan penalti pembulatan simbol tunggal sehingga mendekati `H(X)`</li><li><strong>Lempel-Ziv (LZ77, LZW)</strong>: kompresi universal tanpa perlu mengetahui distribusi `p(x)` sebelumnya, konvergen menuju laju entropi `H(χ)` untuk sumber stasioner ergodik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Transisi Teori ke Algoritma</strong> memindahkan fokus dari pertanyaan "berapa bit minimum teoretis?" (Buku 17) ke "bagaimana menyusun string bit unik yang mencapainya secara cepat?" (Buku 18).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum mempelajari Buku 18: pastikan Anda mahir menghitung `H(X)`, memahami `Σ 2^{-lᵢ} ≤ 1` (Kraft), dan memahami mengapa `H(X)` kecil pada blok pendek memicu perlunya Arithmetic Coding atau LZ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sumber `[0,9; 0,1]` dengan `H(X) = 0,469 bit/simbol`: Buku 17 memprediksi kode simbol tunggal terbaik sekalipun (Huffman `n = 1`) mentok di `L = 1,0 bit/simbol` (efisiensi hanya `46,9%`). Untuk menembus batas `1 bit/simbol` menuju `0,469 bit/simbol`, Buku 18 akan memperkenalkan pengkodean blok Huffman dan Arithmetic Coding yang mengodekan ribuan simbol dalam satu aliran kontinu, serta LZ77/LZW yang memampatkan sumber Markov tanpa kamus peluang awal! Latihan: Untuk sumber `[0,5; 0,25; 0,125; 0,125]`, berapakah selisih antara `H(X)` dan panjang rata-rata kode simbol tunggal optimalnya?</p>
<h4>Batas Cakupan</h4>
<p>Menutup Buku 17 secara tuntas dan memperkenalkan motivasi algoritma yang akan dibahas lengkap di Buku 18 (tidak membahas langkah algoritma Huffman/Arithmetic/LZ).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 14 dengan Buku 18 (Kode Prefix: Huffman dan Arithmetic Coding); rujukan: Thomas M. Cover &amp; Joy A. Thomas, Elements of Information Theory, Ed. 2 (2006), §5.6 &amp; §13; Khalid Sayood, Introduction to Data Compression, Ed. 5 (2017), §3–§5.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba menguasai algoritma Huffman atau Arithmetic Coding tanpa memahami `H(X)` dan `D_KL`, sehingga tidak tahu seberapa dekat hasil kompresornya terhadap batas optimal teoretis.</p>
</details>
</details>
