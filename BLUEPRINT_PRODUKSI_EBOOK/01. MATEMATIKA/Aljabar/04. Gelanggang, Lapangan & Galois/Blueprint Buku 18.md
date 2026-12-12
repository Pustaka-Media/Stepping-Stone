<h1>Ideal, Kernel, dan Gelanggang Hasil Bagi: Teorema Isomorfisme</h1>
<h2>Daftar Bab Buku 18</h2>
<details>
<summary><h2>Bab 1: Homomorfisme dua operasi dan konvensi satuan</h2></summary>
  <p><strong>Catatan:</strong> Homomorfisme umum melestarikan penjumlahan serta perkalian; pelestarian satuan merupakan syarat tambahan yang selalu dinyatakan secara eksplisit.</p>
  <details>
  <summary><h3>A. Dua persamaan pelestarian</h3></summary>
  <p><strong>Catatan:</strong> Pelestarian satu operasi saja tidak cukup untuk menjadikan suatu pemetaan sebagai homomorfisme gelanggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji suatu peta terhadap penjumlahan dan perkalian secara terpisah sebelum menyatakannya sebagai homomorfisme gelanggang.</p>
  <h4>Poin bahasan</h4><p>Suatu pemetaan antar-gelanggang harus mempertahankan struktur aditif sekaligus struktur multiplikatif. Uji aditif dan uji multiplikatif dilakukan secara terpisah pada pasangan unsur sebarang dari domain. Kegagalan pada salah satu operasi sudah menggugurkan status homomorfisme gelanggang.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan R dan S gelanggang. Peta φ : R → S disebut homomorfisme gelanggang (umum) jika untuk semua a, b ∈ R berlaku φ(a + b) = φ(a) + φ(b) dan φ(ab) = φ(a)φ(b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan domain R dan kodomain S secara jelas. Ambil dua unsur umum a, b ∈ R, hitung φ(a + b) dan bandingkan dengan φ(a) + φ(b), lalu hitung φ(ab) dan bandingkan dengan φ(a)φ(b). Jika salah satu gagal untuk satu pasangan konkret, berikan contoh penyangkal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Peta proyeksi φ : ℤ → ℤ₆ dengan φ(k) = [k]₆ memenuhi φ(a + b) = [a + b]₆ = [a]₆ + [b]₆ dan φ(ab) = [ab]₆ = [a]₆[b]₆. Sebaliknya, ψ : ℤ → ℤ dengan ψ(k) = 2k melestarikan penjumlahan (ψ(a + b) = 2a + 2b), tetapi ψ(1·1) = 2 ≠ 4 = ψ(1)ψ(1). Verifikasi: untuk a = 3, b = 4 di ℤ₆, φ(3 + 4) = [7]₆ = [1]₆ = [3]₆ + [4]₆ dan φ(12) = [0]₆ = [3]₆[4]₆. Latihan: Periksa apakah η : ℤ → ℤ₁₀ dengan η(k) = [5k]₁₀ merupakan homomorfisme gelanggang.</p>
  <h4>Batas Cakupan</h4><p>Gelanggang R dan S tidak disyaratkan memiliki satuan; konvensi φ(1) = 1 tidak dimasukkan ke definisi umum di sini.</p>
  <h4>Keterkaitan</h4><p>Memakai aksioma gelanggang dan menjadi fondasi bagi definisi kernel serta citra pada bab berikutnya. Sumber: Judson (2024), §16.3; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>B. Nol dan negatif ditentukan oleh penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Kernel mencari prapeta unsur nol, bukan prapeta unsur satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan sifat φ(0) = 0 dan φ(−a) = −φ(a) dari aksioma aditif tanpa menjadikannya syarat tambahan.</p>
  <h4>Poin bahasan</h4><p>Karena setiap gelanggang merupakan grup abelian terhadap penjumlahan, bagian aditif suatu homomorfisme gelanggang adalah homomorfisme grup. Oleh sebab itu, unsur nol dan lawan aditif otomatis terpetakan ke unsur nol dan lawan aditif di target. Sifat pengurangan φ(a − b) = φ(a) − φ(b) juga langsung mengikuti.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap homomorfisme gelanggang φ : R → S dan semua a, b ∈ R, berlaku φ(0_R) = 0_S, φ(−a) = −φ(a), serta φ(a − b) = φ(a) − φ(b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan φ(0_R) = 0_S, tulis φ(0_R) = φ(0_R + 0_R) = φ(0_R) + φ(0_R), lalu tambahkan −φ(0_R) pada kedua ruas. Untuk lawan aditif, terapkan φ pada a + (−a) = 0_R sehingga φ(a) + φ(−a) = 0_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada proyeksi φ : ℤ → ℤ₇, φ(0) = [0]₇ dan φ(−3) = [−3]₇ = [4]₇ = −[3]₇. Verifikasi: [3]₇ + [4]₇ = [7]₇ = [0]₇, sehingga φ(−3) tepat menjadi lawan aditif φ(3). Latihan: Untuk φ : ℤ → ℤ₉, hitung φ(−5) dan φ(2 − 7) dengan dua cara.</p>
  <h4>Batas Cakupan</h4><p>Penurunan ini hanya memakai struktur grup aditif dan tidak memerlukan sifat perkalian ataupun identitas perkalian.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sifat dasar pembuktian kernel sebagai subgrup aditif pada Bab 2. Sumber: Judson (2024), §16.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Satuan citra tidak selalu sama dengan satuan target</h3></summary>
  <p><strong>Catatan:</strong> Identitas perkalian subgelanggang citra dapat berbeda dari identitas perkalian gelanggang target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan antara φ(1_R) dan 1_S pada gelanggang yang sama-sama memiliki satuan.</p>
  <h4>Poin bahasan</h4><p>Apabila R dan S masing-masing memiliki unsur satu, homomorfisme umum tetap menjamin φ(1_R) menjadi identitas di dalam citra φ(R). Namun, φ(1_R) tidak otomatis sama dengan 1_S, sebab unsur di luar φ(R) tidak wajib dilestarikan oleh perkalian dengan φ(1_R). Fenomena ini sering muncul pada penyisipan ke produk langsung atau matriks.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan R dan S gelanggang dengan satuan 1_R dan 1_S. Homomorfisme umum φ : R → S selalu memenuhi φ(1_R)φ(a) = φ(a) = φ(a)φ(1_R) untuk setiap a ∈ R, tetapi belum tentu φ(1_R) = 1_S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung φ(1_R) secara eksplisit dan bandingkan langsung dengan 1_S. Periksa pula apakah φ(1_R) merupakan idempoten (e² = e) di S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tinjau ι : ℤ → ℤ × ℤ dengan ι(k) = (k, 0). Peta ini melestarikan penjumlahan dan perkalian, tetapi ι(1) = (1, 0) ≠ (1, 1) = 1_{ℤ×ℤ}. Verifikasi: pada citra ℤ × {0}, (1, 0)(5, 0) = (5, 0), sedangkan di ℤ × ℤ berlaku (1, 0)(0, 1) = (0, 0) ≠ (0, 1). Latihan: Periksa ι : ℤ₃ → ℤ₃ × ℤ₅, [k]₃ ↦ ([k]₃, [0]₅) dan tentukan ι([1]₃).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada gelanggang dengan satuan; kasus gelanggang tanpa satuan dibahas melalui definisi umum.</p>
  <h4>Keterkaitan</h4><p>Memotivasi pembedaan homomorfisme bersatuan pada subbab berikutnya dan kajian citra pada Bab 3. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Homomorfisme bersatuan</h3></summary>
  <p><strong>Catatan:</strong> Konvensi pelestarian satuan harus dinyatakan terpisah agar tidak tertukar dengan homomorfisme umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali syarat tambahan φ(1_R) = 1_S dan kapan sifat itu otomatis muncul.</p>
  <h4>Poin bahasan</h4><p>Banyak penulis mewajibkan homomorfisme antar-gelanggang bersatuan untuk memetakan 1_R ke 1_S. Jika kodomain adalah daerah integral dan φ tidak nol, sifat φ(1_R)² = φ(1_R) langsung memaksa φ(1_R) = 1_S melalui pembatalan. Sebaliknya, pada kodomain dengan pembagi nol atau matriks, syarat tersebut harus diuji tersendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta φ : R → S antar-gelanggang bersatuan disebut homomorfisme bersatuan jika φ homomorfisme gelanggang dan φ(1_R) = 1_S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua aksioma homomorfisme umum terlebih dahulu, lalu evaluasi φ(1_R) dan cocokkan dengan 1_S. Jika S daerah integral dan φ ≠ 0, gunakan φ(1_R)(φ(1_R) − 1_S) = 0_S untuk menyimpulkan φ(1_R) = 1_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Evaluasi φ : ℤ[x] → ℤ dengan φ(f) = f(2) memetakan polinomial konstanta 1 ke 1 ∈ ℤ, sehingga bersatuan. Sebaliknya, ψ : ℤ → M₂(ℤ) dengan ψ(k) = [[k, 0], [0, 0]] memenuhi ψ(ab) = ψ(a)ψ(b), tetapi ψ(1) = [[1, 0], [0, 0]] ≠ I₂, sehingga bukan homomorfisme bersatuan. Verifikasi: ψ(3)·ψ(4) = [[12, 0], [0, 0]] = ψ(12). Latihan: Tunjukkan bahwa setiap homomorfisme tak nol dari ℚ ke ℝ pasti memetakan 1 ke 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aljabar atas medan tertentu; fokus hanya pada peran identitas perkalian.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi syarat satuan pada teorema isomorfisme dan korespondensi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>E. Peta aditif yang gagal melestarikan perkalian</h3></summary>
  <p><strong>Catatan:</strong> Sifat linear aditif tidak menjamin kompatibilitas dengan perkalian gelanggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun dan menguji contoh penyangkal berupa peta aditif yang gagal pada perkalian.</p>
  <h4>Poin bahasan</h4><p>Kesalahan umum pemula adalah menganggap peta yang memelihara penjumlahan dan kelipatan bilangan bulat otomatis menjadi homomorfisme gelanggang. Operasi perkalian bersifat kuadratik terhadap skala, sehingga penskalaan dan turunan umumnya merusak struktur perkalian. Satu pasangan penyangkal sudah cukup untuk menolak status homomorfisme.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta f : R → S disebut aditif jika f(a + b) = f(a) + f(b) untuk semua a, b ∈ R. Peta aditif gagal menjadi homomorfisme gelanggang apabila terdapat a, b ∈ R sehingga f(ab) ≠ f(a)f(b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sifat aditif terlebih dahulu, kemudian pilih dua unsur sederhana (sering kali 1 dan 1, atau x dan x) untuk menghitung f(ab) dan f(a)f(b) secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Operator turunan D : ℚ[x] → ℚ[x] dengan D(f) = f' bersifat aditif karena (f + g)' = f' + g'. Namun untuk f = x dan g = x, diperoleh D(x·x) = D(x²) = 2x, sedangkan D(x)D(x) = 1·1 = 1 ≠ 2x. Verifikasi: nilai pada x = 1 memberikan 2 ≠ 1. Latihan: Periksa apakah peta S : ℤ₁₂ → ℤ₁₂ dengan S([k]₁₂) = [4k]₁₂ melestarikan penjumlahan dan apakah ia melestarikan perkalian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi secara umum; operator turunan dipakai semata sebagai contoh penyangkal homomorfisme.</p>
  <h4>Keterkaitan</h4><p>Mempertegas perlunya pengujian dua operasi sebelum membentuk kernel atau hasil bagi. Sumber: Judson (2024), §16.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Kernel sebagai ideal dua sisi</h2></summary>
  <p><strong>Catatan:</strong> Kernel selalu dihitung sebagai prapeta unsur nol di kodomain dan otomatis menyerap perkalian dari kiri maupun kanan di domain.</p>
  <details>
  <summary><h3>A. Definisi dan ruang sekitar kernel</h3></summary>
  <p><strong>Catatan:</strong> Kernel merupakan himpunan bagian dari domain, bukan dari kodomain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan himpunan kernel suatu homomorfisme gelanggang dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap homomorfisme gelanggang φ : R → S, unsur-unsur di R yang dipetakan ke 0_S membentuk kernel. Karena definisinya bergantung pada ruang sekitar R, anggota kernel harus diperiksa keanggotaannya di R. Kernel tidak pernah kosong karena selalu memuat 0_R.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel dari homomorfisme gelanggang φ : R → S didefinisikan sebagai ker(φ) = {r ∈ R : φ(r) = 0_S}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis syarat φ(r) = 0_S dalam bentuk persamaan pada S, lalu selesaikan untuk r ∈ R. Pastikan himpunan hasil dinyatakan sebagai subset dari R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk φ : ℤ₁₂ → ℤ₄ dengan φ([k]₁₂) = [k]₄, syarat [k]₄ = [0]₄ berarti 4 membagi k. Dalam ℤ₁₂, unsur yang memenuhi adalah {[0]₁₂, [4]₁₂, [8]₁₂}. Verifikasi: φ([4]₁₂) = [4]₄ = [0]₄ dan φ([8]₁₂) = [8]₄ = [0]₄, sedangkan φ([6]₁₂) = [2]₄ ≠ [0]₄. Latihan: Tentukan kernel dari ψ : ℤ₁₅ → ℤ₅ dengan ψ([k]₁₅) = [k]₅.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas struktur ideal secara umum; fokus pada identifikasi himpunan anggota kernel.</p>
  <h4>Keterkaitan</h4><p>Menggunakan Bab 1B (φ(0)=0) dan langsung mengarah ke sifat subgrup aditif serta penyerapan. Sumber: Judson (2024), §16.3; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>B. Kernel adalah subgrup aditif</h3></summary>
  <p><strong>Catatan:</strong> Uji ketertutupan terhadap pengurangan sudah cukup untuk membuktikan ker(φ) merupakan subgrup aditif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ker(φ) membentuk subgrup aditif dari R menggunakan uji satu langkah.</p>
  <h4>Poin bahasan</h4><p>Karena φ(0_R) = 0_S, himpunan ker(φ) tidak kosong. Apabila a dan b berada di ker(φ), maka φ(a − b) = φ(a) − φ(b) = 0_S − 0_S = 0_S, sehingga a − b juga berada di ker(φ). Sifat ini memastikan keberadaan nol, lawan aditif, dan ketertutupan penjumlahan sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan ker(φ) ≤ (R, +) memenuhi tiga syarat: 0_R ∈ ker(φ), dan untuk setiap a, b ∈ ker(φ) berlaku a − b ∈ ker(φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan 0_R ∈ ker(φ) dengan Bab 1B, lalu ambil sembarang a, b ∈ ker(φ) dan hitung φ(a − b) menggunakan sifat homomorfisme aditif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk peta evaluasi ev₀ : ℚ[x] → ℚ dengan ev₀(f) = f(0), diperoleh ker(ev₀) = {f ∈ ℚ[x] : f(0) = 0}. Ambil f = 3x² − x dan g = x² + 2x di ker(ev₀); selisihnya f − g = 2x² − 3x memenuhi (f − g)(0) = 0. Verifikasi: konstanta bebas dari f − g adalah 0 − 0 = 0. Latihan: Buktikan ketertutupan terhadap pengurangan bagi kernel φ : ℝ × ℝ → ℝ, (x, y) ↦ x.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada struktur aditif; sifat perkalian dengan unsur luar dibahas pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menyediakan syarat pertama untuk membuktikan bahwa kernel adalah ideal dua sisi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Penyerapan kiri dan kanan pada kernel</h3></summary>
  <p><strong>Catatan:</strong> Kernel menyerap perkalian dari sebarang unsur domain, baik dari sisi kiri maupun sisi kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat absorpsi dua sisi ker(φ) terhadap perkalian oleh unsur R.</p>
  <h4>Poin bahasan</h4><p>Ketertutupan perkalian di dalam subgelanggang hanya menguji dua unsur di dalam himpunan bagian tersebut. Untuk kernel, pengali r boleh diambil dari seluruh domain R, bukan hanya dari ker(φ). Karena φ(ra) = φ(r)φ(a) = φ(r)·0_S = 0_S dan φ(ar) = φ(a)φ(r) = 0_S·φ(r) = 0_S, keduanya tetap jatuh ke kernel.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap r ∈ R dan a ∈ ker(φ), berlaku ra ∈ ker(φ) dan ar ∈ ker(φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil r ∈ R sebarang dan a ∈ ker(φ). Hitung φ(ra) dan φ(ar) memakai pelestarian perkalian serta fakta φ(a) = 0_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tinjau reduksi modulo 3, π : M₂(ℤ) → M₂(ℤ₃), dengan ker(π) = M₂(3ℤ). Ambil A = [[3, 0], [6, −3]] ∈ ker(π) dan R = [[1, 2], [0, 1]] ∈ M₂(ℤ). Hasil kalinya RA = [[15, −6], [6, −3]] dan AR = [[3, 6], [6, 9]]; semua entrinya habis dibagi 3. Verifikasi: π(RA) = [[0, 0], [0, 0]] dan π(AR) = [[0, 0], [0, 0]] di M₂(ℤ₃). Latihan: Uji apakah kernel φ : ℤ[x] → ℤ, f ↦ f(1) menyerap perkalian oleh x² + 3.</p>
  <h4>Batas Cakupan</h4><p>Sifat absorpsi di sini berlaku untuk kernel homomorfisme; definisi ideal abstrak tanpa homomorfisme dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti bahwa setiap kernel homomorfisme gelanggang adalah ideal dua sisi. Sumber: Judson (2024), §16.3; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>D. Kernel trivial dan sifat injektif</h3></summary>
  <p><strong>Catatan:</strong> Homomorfisme gelanggang bersifat injektif jika dan hanya jika kernelnya hanya memuat unsur nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ke-injektif-an homomorfisme gelanggang cukup dengan menghitung ker(φ).</p>
  <h4>Poin bahasan</h4><p>Pada peta umum antarhimpunan, ke-injektif-an harus diuji pada semua pasangan φ(a) = φ(b). Karena φ melestarikan pengurangan, persamaan φ(a) = φ(b) setara dengan φ(a − b) = 0_S, yakni a − b ∈ ker(φ). Akibatnya, φ injektif tepat ketika ker(φ) = {0_R}.</p>
  <h4>Definisi &amp; notasi</h4><p>Homomorfisme gelanggang φ : R → S bersifat injektif jika dan hanya jika ker(φ) = {0_R}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan φ injektif, selesaikan φ(r) = 0_S dan tunjukkan r = 0_R sebagai satu-satunya solusi. Untuk menolak ke-injektif-an, cukup tampilkan satu unsur r ≠ 0_R dengan φ(r) = 0_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Peta diagonal φ : ℤ → ℤ × ℤ dengan φ(k) = (k, k) memiliki ker(φ) = {k ∈ ℤ : (k, k) = (0, 0)} = {0}, sehingga φ injektif. Sebaliknya, proyeksi pertama π₁ : ℤ × ℤ → ℤ, (a, b) ↦ a memiliki ker(π₁) = {(0, b) : b ∈ ℤ} ≠ {(0, 0)}, sehingga π₁ tidak injektif. Verifikasi: π₁(0, 5) = 0 = π₁(0, 0) walaupun (0, 5) ≠ (0, 0). Latihan: Tentukan apakah ψ : ℚ[x] → ℚ[x], f(x) ↦ f(x²) bersifat injektif melalui kernelnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji kriteria ke-injektif-an; sifat surjektif tidak dapat dideteksi dari kernel saja.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen utama pembuktian Teorema Isomorfisme Pertama pada Bab 11. Sumber: Gallian (ed. 10, 2021), Bab 15; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>E. Serat peta sebagai koset aditif</h3></summary>
  <p><strong>Catatan:</strong> Setiap serat homomorfisme merupakan pergeseran aditif dari kernel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan seluruh prapeta suatu unsur citra menggunakan satu wakil dan kernel.</p>
  <h4>Poin bahasan</h4><p>Jika φ(a) = φ(b), maka a − b ∈ ker(φ), sehingga b berada di dalam koset a + ker(φ). Sebaliknya, setiap unsur berbentuk a + k dengan k ∈ ker(φ) dipetakan ke φ(a) + 0_S = φ(a). Dengan demikian, setiap serat memiliki ukuran yang sama dengan ukuran kernel.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk y ∈ im(φ) dan satu wakil a ∈ R dengan φ(a) = y, serat φ⁻¹({y}) sama dengan koset aditif a + ker(φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari satu unsur a ∈ R yang memenuhi φ(a) = y, tentukan ker(φ), lalu tuliskan semua solusi φ(x) = y sebagai {a + k : k ∈ ker(φ)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada φ : ℤ₁₀ → ℤ₅ dengan φ([k]₁₀) = [k]₅, kernelnya adalah ker(φ) = {[0]₁₀, [5]₁₀}. Serat atas y = [2]₅ memiliki satu wakil a = [2]₁₀, sehingga φ⁻¹({[2]₅}) = [2]₁₀ + {[0]₁₀, [5]₁₀} = {[2]₁₀, [7]₁₀}. Verifikasi: φ([2]₁₀) = [2]₅ dan φ([7]₁₀) = [7]₅ = [2]₅. Latihan: Tentukan serat atas [3]₆ bagi proyeksi ℤ₁₈ → ℤ₆.</p>
  <h4>Batas Cakupan</h4><p>Struktur perkalian pada himpunan koset belum didefinisikan di sini; hal tersebut dibahas di Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kernel dengan partisi domain menjadi kelas ekuivalensi pada gelanggang hasil bagi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Citra dan prapeta substruktur</h2></summary>
  <p><strong>Catatan:</strong> Citra homomorfisme selalu membentuk subgelanggang di kodomain, sedangkan citra ideal baru terjamin menjadi ideal apabila pemetaannya surjektif.</p>
  <details>
  <summary><h3>A. Citra sebagai subgelanggang</h3></summary>
  <p><strong>Catatan:</strong> Himpunan semua keluaran homomorfisme gelanggang selalu tertutup terhadap pengurangan dan perkalian di kodomain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan im(φ) merupakan subgelanggang dari S menggunakan uji subgelanggang.</p>
  <h4>Poin bahasan</h4><p>Citra φ(R) tidak kosong karena memuat φ(0_R) = 0_S. Untuk sembarang dua unsur y₁ = φ(a) dan y₂ = φ(b) di im(φ), selisihnya y₁ − y₂ = φ(a − b) dan hasil kalinya y₁y₂ = φ(ab) tetap berada di im(φ). Namun, im(φ) tidak selalu menjadi ideal di S.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan homomorfisme gelanggang φ : R → S, himpunan citra im(φ) = {φ(r) : r ∈ R} adalah subgelanggang dari S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil y₁, y₂ ∈ im(φ), tuliskan sebagai φ(a) dan φ(b) untuk suatu a, b ∈ R, lalu tunjukkan y₁ − y₂ = φ(a − b) ∈ im(φ) dan y₁y₂ = φ(ab) ∈ im(φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada φ : ℤ → ℤ × ℤ₄ dengan φ(k) = (k, [k]₄), citranya adalah H = {(k, [k]₄) : k ∈ ℤ}. Ambil (3, [3]₄) dan (5, [1]₄) di H; selisihnya (−2, [2]₄) = φ(−2) ∈ H dan hasil kalinya (15, [3]₄) = φ(15) ∈ H. Verifikasi: 15 ≡ 3 (mod 4) dan −2 ≡ 2 (mod 4). Latihan: Tunjukkan bahwa citra ψ : ℚ → M₂(ℚ), q ↦ [[q, 0], [0, q]] membentuk subgelanggang.</p>
  <h4>Batas Cakupan</h4><p>Uji subgelanggang di sini tidak mensyaratkan im(φ) memuat satuan milik S.</p>
  <h4>Keterkaitan</h4><p>Menjadi target isomorfisme pada Teorema Isomorfisme Pertama di Bab 11. Sumber: Gallian (ed. 10, 2021), Bab 15; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>B. Prapeta subgelanggang</h3></summary>
  <p><strong>Catatan:</strong> Prapeta suatu subgelanggang di kodomain selalu membentuk subgelanggang di domain tanpa syarat surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika T subgelanggang S, maka φ⁻¹(T) subgelanggang R.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan citra yang bergantung pada unsur yang benar-benar dicapai, prapeta φ⁻¹(T) bekerja dengan menarik mundur syarat keanggotaan di T. Karena 0_R dipetakan ke 0_S ∈ T, prapeta tidak pernah kosong. Ketertutupan pengurangan dan perkalian di T langsung diwariskan kembali ke R melalui persamaan φ(a − b) = φ(a) − φ(b) dan φ(ab) = φ(a)φ(b).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika φ : R → S homomorfisme gelanggang dan T ⊆ S subgelanggang, maka φ⁻¹(T) = {r ∈ R : φ(r) ∈ T} adalah subgelanggang dari R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi φ(0_R) = 0_S ∈ T, lalu ambil a, b ∈ φ⁻¹(T) dan periksa bahwa φ(a − b) ∈ T serta φ(ab) ∈ T berdasarkan ketertutupan T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk proyeksi φ : ℤ → ℤ₈, k ↦ [k]₈ dan subgelanggang T = {[0]₈, [4]₈} ⊆ ℤ₈, diperoleh φ⁻¹(T) = 4ℤ. Ambil 12, −4 ∈ 4ℤ; maka 12 − (−4) = 16 ∈ 4ℤ dan 12·(−4) = −48 ∈ 4ℤ. Verifikasi: φ(16) = [0]₈ ∈ T dan φ(−48) = [0]₈ ∈ T. Latihan: Tentukan φ⁻¹(T) jika φ : ℤ[x] → ℤ, f ↦ f(0) dan T = 3ℤ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan T sebagai ideal ataupun φ sebagai peta surjektif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi korespondensi substruktur antara domain dan kodomain sebelum dibatasi ke hasil bagi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Citra gelanggang bersatuan</h3></summary>
  <p><strong>Catatan:</strong> Citra gelanggang bersatuan selalu memiliki satuan internal φ(1_R), meskipun belum tentu sama dengan satuan kodomain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan satuan pada subgelanggang citra im(φ) ketika domain memiliki satuan.</p>
  <h4>Poin bahasan</h4><p>Apabila R memiliki unsur satu 1_R, setiap unsur di im(φ) berbentuk φ(r). Oleh karena itu, φ(1_R)φ(r) = φ(1_R·r) = φ(r) dan φ(r)φ(1_R) = φ(r) berlaku bagi seluruh im(φ). Namun, apabila φ tidak surjektif, satuan internal φ(1_R) ini dapat berupa unsur idempoten taktrivial di S yang bukan 1_S.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika R gelanggang dengan satuan 1_R dan φ : R → S homomorfisme, maka φ(1_R) adalah unsur satu bagi subgelanggang im(φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung e = φ(1_R), lalu uji ey = y = ye hanya untuk unsur y ∈ im(φ) dan bandingkan e dengan 1_S jika S bersatuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada φ : ℚ → M₂(ℚ) dengan φ(q) = [[q, 0], [0, 0]], citranya adalah {[[q, 0], [0, 0]] : q ∈ ℚ} dengan satuan internal e = φ(1) = [[1, 0], [0, 0]]. Untuk sebarang [[q, 0], [0, 0]] ∈ im(φ), perkalian dengan e tetap menghasilkan [[q, 0], [0, 0]], namun e ≠ I₂. Verifikasi: [[1, 0], [0, 0]][[5, 0], [0, 0]] = [[5, 0], [0, 0]]. Latihan: Tentukan satuan internal pada citra ψ : ℤ₅ → ℤ₅ × ℤ₅, [a]₅ ↦ ([0]₅, [a]₅).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus citra nol ketika R merupakan gelanggang nol atau φ peta nol.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konvensi satuan pada Bab 1C–1D dengan struktur subgelanggang citra. Sumber: Gallian (ed. 10, 2021), Bab 15; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>D. Citra ideal memerlukan sifat surjektif</h3></summary>
  <p><strong>Catatan:</strong> Citra suatu ideal belum tentu menjadi ideal di kodomain kecuali homomorfismenya surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan citra ideal tetap ideal saat φ surjektif dan menunjukkan kegagalannya saat φ tidak surjektif.</p>
  <h4>Poin bahasan</h4><p>Agar φ(I) menyerap perkalian dari sebarang s ∈ S, kita perlu menuliskan s = φ(r) untuk suatu r ∈ R agar s·φ(a) = φ(ra) ∈ φ(I). Langkah penulisan s = φ(r) tepat membutuhkan sifat surjektif. Tanpa sifat surjektif, pengali dari luar im(φ) dapat melempar hasil kali keluar dari φ(I).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika φ : R → S homomorfisme gelanggang surjektif dan I ⊆ R ideal, maka φ(I) adalah ideal dari S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bukti positif, ambil s ∈ S, pilih r ∈ R dengan φ(r) = s, lalu tunjukkan s·φ(a) = φ(ra) ∈ φ(I) dan φ(a)·s = φ(ar) ∈ φ(I). Untuk penyangkal tanpa surjektif, pilih penyisipan tidak surjektif dan kalikan unsur citra dengan unsur di luar citra.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Penyisipan ι : ℤ → ℚ bukan surjektif. Ideal I = 2ℤ di ℤ memiliki citra ι(2ℤ) = 2ℤ, yang bukan ideal di ℚ karena 1/3 ∈ ℚ dan 2 ∈ 2ℤ memberikan (1/3)·2 = 2/3 ∉ 2ℤ. Sebaliknya, proyeksi surjektif π : ℤ → ℤ₁₂ memetakan ideal 4ℤ menjadi {[0]₁₂, [4]₁₂, [8]₁₂}, yang merupakan ideal di ℤ₁₂. Verifikasi: di ℤ₁₂, [5]₁₂·[4]₁₂ = [20]₁₂ = [8]₁₂ ∈ π(4ℤ). Latihan: Uji apakah citra 2ℤ di bawah penyisipan ℤ → ℤ[x] merupakan ideal di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada ideal dua sisi; hal serupa untuk ideal satu sisi juga menuntut surjektivitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan langsung mengapa korespondensi ideal pada Bab 14 bekerja pada proyeksi surjektif. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Prapeta ideal berlaku tanpa sifat surjektif</h3></summary>
  <p><strong>Catatan:</strong> Prapeta suatu ideal di kodomain selalu menjadi ideal di domain, meskipun homomorfisme tidak surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan φ⁻¹(J) merupakan ideal dari R untuk setiap ideal J ⊆ S tanpa syarat surjektif.</p>
  <h4>Poin bahasan</h4><p>Ketika menguji r·a dengan r ∈ R dan a ∈ φ⁻¹(J), kita hanya perlu menghitung φ(ra) = φ(r)φ(a). Karena φ(r) berada di S dan φ(a) berada di J, sifat absorpsi J di dalam S langsung menjamin φ(r)φ(a) ∈ J. Tidak dibutuhkan prapeta untuk unsur luar S, sehingga surjektivitas sama sekali tidak diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap homomorfisme gelanggang φ : R → S dan setiap ideal J ⊆ S, himpunan φ⁻¹(J) adalah ideal dua sisi dari R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan φ⁻¹(J) subgrup aditif seperti pada Bab 3B. Kemudian ambil r ∈ R dan a ∈ φ⁻¹(J), lalu periksa φ(ra) = φ(r)φ(a) ∈ J dan φ(ar) = φ(a)φ(r) ∈ J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada penyisipan tak surjektif ι : ℤ → ℤ[i] dengan ι(k) = k, ambil ideal J = ⟨1 + i⟩ ⊆ ℤ[i]. Karena (1 + i)(1 − i) = 2, diperoleh 2 ∈ J ∩ ℤ, sedangkan 1 ∉ J (sebab 1/(1 + i) = (1 − i)/2 ∉ ℤ[i]). Jadi ι⁻¹(J) = 2ℤ, yang merupakan ideal di ℤ. Verifikasi: untuk k = 3 ∈ ℤ dan 4 ∈ 2ℤ, ι(3·4) = 12 = 6(1 + i)(1 − i) ∈ J. Latihan: Tentukan prapeta ideal J = ⟨x² + 1⟩ ⊆ ℚ[x] di bawah penyisipan ι : ℚ → ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prapeta ideal prima secara khusus di sini; hal tersebut dikaji pada Bab 17E.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik penurunan dan penarikan ideal untuk Bab 14 dan Bab 17. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Judson (2024), §16.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Ideal dan penyerapan pengali ruang sekitar</h2></summary>
  <p><strong>Catatan:</strong> Ideal dua sisi didefinisikan secara intrinsik oleh subgrup aditif dan penyerapan pengali dari seluruh gelanggang, tanpa perlu mengacu pada homomorfisme terlebih dahulu.</p>
  <details>
  <summary><h3>A. Definisi ideal dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Syarat ideal lebih kuat daripada syarat subgelanggang karena pengali diambil dari seluruh gelanggang, bukan hanya dari himpunan bagiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah suatu himpunan bagian I ⊆ R memenuhi seluruh aksioma ideal dua sisi.</p>
  <h4>Poin bahasan</h4><p>Suatu ideal I harus berupa subgrup aditif tidak kosong yang tertutup terhadap pengurangan. Selain itu, setiap hasil kali antara unsur I dengan sebarang unsur R dari sisi kiri maupun kanan wajib kembali ke I. Jika gelanggang R komutatif, pengujian satu sisi sudah otomatis menjamin sisi lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan bagian I ⊆ R disebut ideal dua sisi (ditulis I ◁ R) jika (1) I ≠ ∅ dan a − b ∈ I untuk semua a, b ∈ I, serta (2) ra ∈ I dan ar ∈ I untuk semua r ∈ R dan a ∈ I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa 0 ∈ I, ambil a, b ∈ I dan buktikan a − b ∈ I, lalu ambil r ∈ R sebarang dan a ∈ I untuk memastikan ra ∈ I dan ar ∈ I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam R = ℤ[x], ambil I = ⟨x⟩ = {x·g(x) : g(x) ∈ ℤ[x]}. Ambil a = 2x, b = x² − 3x ∈ I; maka a − b = −x² + 5x = x(−x + 5) ∈ I. Untuk r = x² + 3 ∈ ℤ[x], diperoleh r·a = (x² + 3)(2x) = x(2x² + 6) ∈ I. Verifikasi: suku konstanta dari setiap unsur di I bernilai 0. Latihan: Buktikan bahwa I = 5ℤ adalah ideal dari ℤ dengan memeriksa pengurangan dan penyerapan.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas ideal satu sisi di gelanggang tak komutatif (lihat Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi sifat kernel pada Bab 2 menjadi objek struktural mandiri untuk membangun hasil bagi. Sumber: Judson (2024), §16.3; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>B. Subgelanggang yang bukan ideal</h3></summary>
  <p><strong>Catatan:</strong> Setiap ideal adalah subgelanggang, tetapi banyak subgelanggang gagal menyerap perkalian dari luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan subgelanggang dari ideal dengan menampilkan pengali luar yang memecah ketertutupan.</p>
  <h4>Poin bahasan</h4><p>Ketertutupan perkalian di dalam subgelanggang S hanya menguji pasangan unsur di S. Untuk membuktikan S bukan ideal di R, cukup temukan satu unsur a ∈ S dan satu pengali r ∈ R \ S sehingga ra ∉ S atau ar ∉ S. Pengecualian ini menegaskan ketergantungan sifat ideal pada ruang sekitar R.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan bagian S ⊆ R yang merupakan subgelanggang gagal menjadi ideal di R apabila terdapat r ∈ R dan a ∈ S dengan ra ∉ S atau ar ∉ S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertama pastikan S memang subgelanggang R (tertutup terhadap − dan ×). Lalu pilih pengali r ∈ R \ S dan anggota tak nol a ∈ S, hitung ra, dan tunjukkan ra ∉ S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Himpunan ℤ adalah subgelanggang dari ℚ, namun bukan ideal di ℚ karena untuk r = 1/2 ∈ ℚ dan a = 3 ∈ ℤ, hasil kalinya (1/2)·3 = 3/2 ∉ ℤ. Demikian pula, S = ℤ[x²] (polinomial berpangkat genap) adalah subgelanggang dari ℤ[x], namun x ∈ ℤ[x] dan x² ∈ S memberi x·x² = x³ ∉ ℤ[x²]. Verifikasi: x³ memiliki derajat ganjil sehingga bukan kombinasi pangkat genap. Latihan: Tunjukkan bahwa matriks diagonal dalam M₂(ℚ) merupakan subgelanggang tetapi bukan ideal.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kegagalan absorpsi; klasifikasi ideal satu sisi dilakukan di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan peringatan pada Bab 9F bahwa hasil bagi tidak dapat dibangun memakai subgelanggang sembarang. Sumber: Gallian (ed. 10, 2021), Bab 14; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>C. Ideal yang memuat satuan</h3></summary>
  <p><strong>Catatan:</strong> Pada gelanggang bersatuan, begitu sebuah ideal memuat satu unit saja, ideal tersebut langsung melebar menjadi seluruh gelanggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika ideal I ◁ R memuat suatu unit u ∈ R×, maka I = R.</p>
  <h4>Poin bahasan</h4><p>Misalkan I memuat unsur unit u yang memiliki invers u⁻¹ ∈ R. Dengan sifat penyerapan ideal, u⁻¹u = 1_R masuk ke dalam I. Selanjutnya, untuk sebarang r ∈ R, perkalian r·1_R = r juga masuk ke dalam I, sehingga I = R.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika R gelanggang dengan satuan 1_R dan ideal I ◁ R memuat suatu unsur u dengan u⁻¹ ∈ R, maka 1_R ∈ I dan akibatnya I = R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menunjukkan suatu ideal I sama dengan seluruh gelanggang R, cukup tampilkan satu anggota u ∈ I yang dapat dibalik di R, lalu tulis r = (r u⁻¹)u ∈ I untuk setiap r ∈ R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam R = ℤ₇, misalkan suatu ideal I memuat [3]₇. Karena [3]₇[5]₇ = [15]₇ = [1]₇, unsur [1]₇ = [5]₇[3]₇ ∈ I. Akibatnya, untuk sebarang [a]₇ ∈ ℤ₇, berlaku [a]₇ = [a]₇[1]₇ ∈ I, sehingga I = ℤ₇. Verifikasi: [2]₇ = [2]₇·[5]₇·[3]₇ = [30]₇ = [2]₇ ∈ I. Latihan: Tunjukkan bahwa ideal I ◁ ℤ[x] yang memuat 2x + 1 dan x tidak memuat unit, sedangkan jika memuat −1 maka I = ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Asumsi R memiliki satuan sangat penting; dalam gelanggang tanpa satuan tidak ada konsep unit.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama untuk membuktikan kriteria medan dan ideal maksimal pada Bab 4D dan Bab 18. Sumber: Gallian (ed. 10, 2021), Bab 14; Judson (2024), §16.4.</p>
  </details>
  <details>
  <summary><h3>D. Ideal dalam medan</h3></summary>
  <p><strong>Catatan:</strong> Setiap medan hanya memiliki tepat dua ideal, yaitu ideal nol dan seluruh medan itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa medan hanya mempunyai ideal trivial dan menggunakan sifat ini untuk mengidentifikasi medan.</p>
  <h4>Poin bahasan</h4><p>Dalam medan F, setiap unsur tak nol merupakan unit karena memiliki invers perkalian. Oleh karena itu, apabila suatu ideal I ◁ F memuat sekurang-kurangnya satu unsur tak nol, ideal tersebut langsung memuat unit dan runtuh menjadi seluruh F. Akibatnya, satu-satunya pilihan ideal di F hanyalah {0} dan F.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika F adalah medan dan I ◁ F, maka I = {0} atau I = F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil ideal I ◁ F. Kasus 1: I = {0}. Kasus 2: terdapat a ∈ I dengan a ≠ 0; gunakan a⁻¹ ∈ F untuk memperoleh 1 = a⁻¹a ∈ I, lalu simpulkan I = F.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam medan rasional ℚ, misalkan ideal I memuat 3/5 ≠ 0. Karena 5/3 ∈ ℚ, diperoleh (5/3)(3/5) = 1 ∈ I, sehingga untuk sembarang p/q ∈ ℚ berlaku (p/q)·1 = p/q ∈ I dan I = ℚ. Dalam medan berhingga 𝔽₁₁, ideal yang memuat [4]₁₁ langsung memuat [3]₁₁[4]₁₁ = [1]₁₁, sehingga I = 𝔽₁₁. Verifikasi: 3·4 = 12 ≡ 1 (mod 11). Latihan: Buktikan bahwa setiap homomorfisme gelanggang tak nol dari medan F ke sebarang gelanggang S pasti injektif.</p>
  <h4>Batas Cakupan</h4><p>Konvers bahwa setiap gelanggang komutatif bersatuan dengan hanya dua ideal adalah medan memerlukan 1 ≠ 0 dan dibahas pada Bab 18B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan struktur ideal dengan karakterisasi medan dan sifat injektif peta dari medan. Sumber: Judson (2024), §16.4; Dummit &amp; Foote (ed. 3, 2004), §7.4.</p>
  </details>
  <details>
  <summary><h3>E. Ideal nol dan ideal seluruh gelanggang</h3></summary>
  <p><strong>Catatan:</strong> Setiap gelanggang selalu memiliki ideal nol dan dirinya sendiri; keduanya disebut ideal trivial dan bukan ideal sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ideal sejati dari ideal taksejati pada gelanggang komutatif maupun tak komutatif.</p>
  <h4>Poin bahasan</h4><p>Himpunan {0} selalu tertutup terhadap pengurangan dan menyerap setiap unsur r ∈ R karena r·0 = 0 = 0·r. Demikian pula R sendiri tertutup terhadap operasi gelanggang. Istilah ideal sejati merujuk secara khusus pada ideal I yang memenuhi I ≠ R.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap gelanggang R, {0} ◁ R dan R ◁ R. Ideal I ◁ R disebut ideal sejati apabila I ⊊ R (yaitu I ≠ R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah 1_R ∈ I (pada gelanggang bersatuan): jika 1_R ∉ I, maka I adalah ideal sejati. Untuk gelanggang tak nol R, {0} adalah ideal sejati karena 1_R ≠ 0_R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ₁₁, satu-satunya ideal sejati adalah {[0]₁₁}; dalam M₂(ℚ), ideal sejati satu-satunya juga {O₂}. Sebaliknya, dalam ℤ₉, selain {[0]₉}, himpunan {[0]₉, [3]₉, [6]₉} merupakan ideal sejati tak nol karena [1]₉ ∉ ⟨[3]₉⟩. Verifikasi: 3 + 3 = 6 dan 5·3 = 15 ≡ 6 (mod 9), tetap di dalam ⟨[3]₉⟩. Latihan: Daftarkan seluruh ideal sejati dari gelanggang ℤ₁₂.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji gelanggang sederhana tak komutatif secara menyeluruh selain contoh matriks.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat definisi ideal prima sejati dan ideal maksimal pada Bab 17 dan Bab 18. Sumber: Gallian (ed. 10, 2021), Bab 14; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>F. Semua ideal bilangan bulat berbentuk nℤ</h3></summary>
  <p><strong>Catatan:</strong> Setiap ideal di dalam ℤ dihasilkan oleh satu bilangan bulat tunggal nonnegatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa semua ideal di ℤ merupakan ideal utama berbentuk nℤ menggunakan algoritma pembagian.</p>
  <h4>Poin bahasan</h4><p>Jika I = {0}, maka I = 0ℤ. Jika I ≠ {0}, I memuat bilangan bulat positif karena tertutup terhadap lawan aditif; berdasarkan prinsip terurut rapi, pilih unsur positif terkecil n ∈ I. Untuk sebarang m ∈ I, pembagian m = qn + r dengan 0 ≤ r &lt; n memaksa r = m − qn ∈ I, sehingga r = 0 dan m ∈ nℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap ideal I ◁ ℤ, terdapat bilangan bulat tunggal n ≥ 0 sehingga I = nℤ = {nk : k ∈ ℤ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan pembangkit tunggal suatu ideal jumlah aℤ + bℤ di ℤ, hitung d = fpb(a, b) menggunakan algoritma Euklides; maka aℤ + bℤ = dℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tinjau I = 12ℤ + 18ℤ = {12x + 18y : x, y ∈ ℤ}. Algoritma Euklides memberi fpb(12, 18) = 6, dengan kombinasi (−1)·12 + 1·18 = 6 ∈ I. Karena 12 = 2·6 dan 18 = 3·6, setiap kombinasi 12x + 18y = 6(2x + 3y) ∈ 6ℤ, sehingga I = 6ℤ. Verifikasi: 12·2 + 18·(−1) = 6 ∈ 6ℤ. Latihan: Tentukan bilangan n ≥ 0 sehingga 15ℤ + 25ℤ = nℤ.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian terbatas pada ℤ; struktur Daerah Ideal Utama umum dipelajari pada buku selanjutnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar konkret bagi contoh hasil bagi ℤ/nℤ dan struktur ideal utama di Bab 6A. Sumber: Judson (2024), §16.3; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Ideal satu sisi pada gelanggang tak komutatif</h2></summary>
  <p><strong>Catatan:</strong> Pada gelanggang tak komutatif, penyerapan kiri tidak menjamin penyerapan kanan; kedua arah harus diuji terpisah.</p>
  <details>
  <summary><h3>A. Ideal kiri</h3></summary>
  <p><strong>Catatan:</strong> Ideal kiri hanya menuntut ketertutupan perkalian ketika pengali dari gelanggang berada di sebelah kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji sifat ideal kiri pada matriks dan menunjukkan kegagalan absorpsi dari sisi kanan.</p>
  <h4>Poin bahasan</h4><p>Dalam gelanggang tak komutatif R, himpunan bagian L yang menjadi subgrup aditif disebut ideal kiri apabila R·L ⊆ L. Contoh baku muncul pada matriks dengan mengosongkan kolom tertentu, sebab perkalian dari kiri menggabungkan baris-baris yang mempertahankan kolom nol. Sebaliknya, perkalian dari kanan dapat memindahkan entri tak nol ke kolom lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgrup aditif L ⊆ R disebut ideal kiri jika untuk setiap r ∈ R dan a ∈ L berlaku ra ∈ L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa a − b ∈ L untuk semua a, b ∈ L, lalu uji ra ∈ L untuk sebarang r ∈ R. Untuk menunjukkan L bukan ideal dua sisi, tampilkan satu r ∈ R dan a ∈ L dengan ar ∉ L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam M₂(ℚ), ambil L = {[[a, 0], [b, 0]] : a, b ∈ ℚ}. Untuk R = [[1, 2], [3, 4]] dan A = [[5, 0], [6, 0]] ∈ L, diperoleh RA = [[17, 0], [39, 0]] ∈ L. Namun untuk R' = [[0, 1], [0, 0]] dan E₁₁ = [[1, 0], [0, 0]] ∈ L, hasil kalinya E₁₁R' = [[0, 1], [0, 0]] ∉ L. Verifikasi: kolom kedua E₁₁R' memuat entri 1 ≠ 0. Latihan: Periksa apakah himpunan matriks dengan kolom pertama nol di M₂(ℚ) merupakan ideal kiri.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi dan uji ideal kiri di gelanggang matriks; teori modul kiri tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perlunya syarat dua sisi sebelum mendefinisikan perkalian koset pada Bab 9. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>B. Ideal kanan</h3></summary>
  <p><strong>Catatan:</strong> Ideal kanan hanya mempertahankan penyerapan apabila pengali dari gelanggang berada di sebelah kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji sifat ideal kanan pada matriks dan membandingkannya dengan ideal kiri.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan ideal kiri yang menjaga pola kolom, pengosongan baris tertentu pada matriks dipertahankan oleh perkalian dari sebelah kanan. Jika K adalah subgrup aditif dengan K·R ⊆ K, setiap baris nol di K tetap menjadi baris nol setelah dikalikan dari kanan oleh matriks apa pun. Perkalian dari kiri akan mencampur baris-baris tersebut sehingga biasanya keluar dari K.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgrup aditif K ⊆ R disebut ideal kanan jika untuk setiap a ∈ K dan r ∈ R berlaku ar ∈ K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketertutupan aditif, kemudian kalikan unsur umum a ∈ K dengan r ∈ R di sebelah kanan dan pastikan hasilnya tetap di K. Uji pula contoh penyangkal perkalian dari kiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam M₂(ℚ), ambil K = {[[a, b], [0, 0]] : a, b ∈ ℚ}. Untuk A = [[2, −1], [0, 0]] ∈ K dan R = [[3, 1], [4, 5]] ∈ M₂(ℚ), hasil kalinya AR = [[2, −3], [0, 0]] ∈ K. Sebaliknya, dengan R' = [[0, 0], [1, 0]] dan E₁₁ = [[1, 0], [0, 0]] ∈ K, diperoleh R'E₁₁ = [[0, 0], [1, 0]] ∉ K. Verifikasi: baris kedua R'E₁₁ memuat entri 1 ≠ 0. Latihan: Uji apakah himpunan matriks baris pertama nol di M₂(ℚ) membentuk ideal kanan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada matriks ukuran dua; prinsip yang sama berlaku untuk ukuran lebih besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan simetris bagi ideal kiri dalam menguji kegagalan hasil bagi satu sisi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan perkalian koset pada ideal satu sisi</h3></summary>
  <p><strong>Catatan:</strong> Himpunan koset dari ideal satu sisi tidak dapat dijadikan gelanggang hasil bagi karena perkalian koset bergantung pada pemilihan wakil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan contoh konkret bahwa perkalian koset (A + L)(B + L) tidak terdefinisi baik jika L hanya ideal kiri.</p>
  <h4>Poin bahasan</h4><p>Agar operasi (a + L)(b + L) = ab + L bebas wakil, perubahan wakil a menjadi a' = a + l₁ dan b menjadi b' = b + l₂ harus menghasilkan ab − a'b' ∈ L. Namun selisihnya adalah −a l₂ − l₁ b − l₁ l₂, dan suku l₁ b hanya masuk ke L apabila L menyerap b dari kanan. Ketika L hanya ideal kiri, pilihan wakil berbeda memberi hasil kali pada koset yang berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika L ⊆ R hanya ideal kiri (bukan ideal kanan), terdapat a' − a ∈ L dan b ∈ R sehingga a'b − ab ∉ L, sehingga operasi koset tidak terdefinisi baik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua wakil berbeda dari koset nol, yaitu 0 dan suatu l ∈ L, lalu kalikan dari kanan dengan matriks b ∈ R yang merusak keanggotaan L (lb ∉ L).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Gunakan ideal kiri L = {[[a, 0], [b, 0]] : a, b ∈ ℚ} di M₂(ℚ). Ambil wakil A = O₂ dan A' = E₁₁ = [[1, 0], [0, 0]] yang keduanya berada di koset O₂ + L, serta B = E₁₂ = [[0, 1], [0, 0]]. Perkalian wakil pertama memberi AB = O₂ ∈ L, tetapi A'B = E₁₁E₁₂ = E₁₂ = [[0, 1], [0, 0]] ∉ L. Verifikasi: A' − A = E₁₁ ∈ L, namun A'B − AB = E₁₂ ∉ L. Latihan: Susun contoh kegagalan serupa untuk ideal kanan K = {[[a, b], [0, 0]]} dengan memilih wakil di kanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aljabar hasil bagi sebagai modul; fokus pada kegagalan aksioma perkalian gelanggang.</p>
  <h4>Keterkaitan</h4><p>Menjawab secara langsung mengapa Teorema Bab 9A mewajibkan ideal dua sisi untuk hasil bagi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Irisan ideal kiri dan ideal kanan belum tentu ideal dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan syarat keanggotaan L dan K melalui irisan hanya menghasilkan subgelanggang, bukan ideal dua sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji irisan L ∩ K pada gelanggang matriks untuk menunjukkan bahwa ia dapat gagal menyerap baik dari kiri maupun kanan.</p>
  <h4>Poin bahasan</h4><p>Apabila L ideal kiri dan K ideal kanan, irisan L ∩ K selalu tertutup terhadap pengurangan dan perkalian internal sehingga membentuk subgelanggang. Akan tetapi, untuk r ∈ R dan x ∈ L ∩ K, kita hanya tahu rx ∈ L (belum tentu di K) dan xr ∈ K (belum tentu di L). Dengan demikian, irisan ini sering gagal menjadi ideal satu sisi sekalipun.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika L ideal kiri dan K ideal kanan di R, maka L ∩ K adalah subgelanggang dari R, tetapi tidak otomatis merupakan ideal kiri, ideal kanan, atau ideal dua sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan bentuk eksplisit unsur di L ∩ K, lalu uji perkalian kiri rx dan perkalian kanan xr terhadap r ∈ R untuk melihat apakah keduanya keluar dari L ∩ K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada M₂(ℚ), ambil ideal kiri L = {[[a, 0], [b, 0]]} dan ideal kanan K = {[[a, c], [0, 0]]}. Irisannya adalah L ∩ K = {[[a, 0], [0, 0]] : a ∈ ℚ}. Ambil X = E₁₁ ∈ L ∩ K; untuk R₁ = E₂₁ = [[0, 0], [1, 0]] diperoleh R₁X = [[0, 0], [1, 0]] ∉ L ∩ K, dan untuk R₂ = E₁₂ = [[0, 1], [0, 0]] diperoleh XR₂ = [[0, 1], [0, 0]] ∉ L ∩ K. Verifikasi: entri (2,1) pada R₁X adalah 1 ≠ 0, sedangkan entri (1,2) pada XR₂ adalah 1 ≠ 0. Latihan: Periksa apakah jumlah L + K pada contoh ini sama dengan seluruh M₂(ℚ).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari irisan dua ideal dua sisi (Bab 7A) yang selalu menghasilkan ideal dua sisi.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan struktural antara subgelanggang irisan dan ideal dua sisi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>E. Ideal dua sisi pada M₂(ℚ)</h3></summary>
  <p><strong>Catatan:</strong> Gelanggang matriks di atas medan hanya memiliki dua ideal dua sisi, meskipun kaya akan ideal satu sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa M₂(ℚ) bersifat sederhana (hanya memiliki ideal dua sisi {O₂} dan M₂(ℚ)).</p>
  <h4>Poin bahasan</h4><p>Jika I adalah ideal dua sisi tak nol di M₂(ℚ), terdapat matriks A ∈ I dengan sekurang-kurangnya satu entri tak nol aᵢⱼ ≠ 0. Dengan mengalikan A dari kiri oleh E₁ᵢ dan dari kanan oleh Eⱼ₁, seluruh entri selain posisi (1,1) terhapus dan tersisa aᵢⱼE₁₁ ∈ I. Pembagian oleh aᵢⱼ dan penerapan satuan matriks lain menghasilkan E₁₁, E₂₂ ∈ I, sehingga I₂ = E₁₁ + E₂₂ ∈ I dan I = M₂(ℚ).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu-satunya ideal dua sisi dari M₂(ℚ) adalah {O₂} dan M₂(ℚ) sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil A ∈ I dengan entri aᵢⱼ ≠ 0. Hitung Eₖᵢ A Eⱼₗ = aᵢⱼ Eₖₗ ∈ I, kalikan dengan aᵢⱼ⁻¹ I₂ untuk memperoleh semua satuan matriks Eₖₗ, lalu jumlahkan E₁₁ + E₂₂ = I₂ ∈ I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Misalkan ideal dua sisi I memuat A = [[0, 3], [0, 0]]. Karena entri (1,2) bernilai 3 ≠ 0 (i = 1, j = 2), hitung E₁₁ A E₂₁ = 3E₁₁ = [[3, 0], [0, 0]] ∈ I, lalu kalikan dengan (1/3)I₂ sehingga E₁₁ ∈ I. Demikian pula E₂₁ A E₂₂ = 3E₂₂ ∈ I memberi E₂₂ ∈ I, sehingga I₂ = E₁₁ + E₂₂ ∈ I. Verifikasi: [[0, 0], [1, 0]][[0, 3], [0, 0]][[0, 0], [0, 1]] = [[0, 0], [0, 3]] = 3E₂₂. Latihan: Ulangi prosedur untuk memperoleh I₂ ∈ I jika diketahui A = [[0, 0], [−5, 2]] ∈ I.</p>
  <h4>Batas Cakupan</h4><p>Bukti dibatasi pada M₂(ℚ); generalisasi Mₙ(F) atas medan F mengikuti pola indeks yang persis sama.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh gelanggang sederhana tak komutatif serta dasar bagi Bab 11E tentang hasil bagi matriks. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Ideal yang dibangkitkan dan kombinasi berhingga</h2></summary>
  <p><strong>Catatan:</strong> Ideal yang dibangun oleh suatu himpunan bagian memuat seluruh kombinasi berhingga pengali dari ruang sekitar.</p>
  <details>
  <summary><h3>A. Ideal utama pada gelanggang komutatif</h3></summary>
  <p><strong>Catatan:</strong> Pada gelanggang komutatif bersatuan, ideal yang dibangkitkan satu unsur terdiri atas semua kelipatan unsur tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan himpunan unsur ideal utama ⟨a⟩ dan menguji keanggotaan unsur di dalamnya.</p>
  <h4>Poin bahasan</h4><p>Jika R komutatif bersatuan dan a ∈ R, ideal terkecil yang memuat a adalah Ra = {ra : r ∈ R}. Himpunan ini tertutup terhadap pengurangan karena r₁a − r₂a = (r₁ − r₂)a dan menyerap s ∈ R melalui s(ra) = (sr)a. Pengujian keanggotaan b ∈ ⟨a⟩ setara dengan mencari r ∈ R sehingga b = ra.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk R komutatif bersatuan dan a ∈ R, ideal utama yang dibangkitkan oleh a adalah ⟨a⟩ = (a) = {ra : r ∈ R}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan calon anggota b dalam bentuk r·a dengan mencari hasil bagi di R (misalnya melalui pembagian bilangan bulat atau pembagian polinomial). Jika ada sisa tak nol yang tak dapat dibagi a, maka b ∉ ⟨a⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℚ[x], tinjau ideal utama I = ⟨x − 2⟩. Polinomial x² − 4 = (x + 2)(x − 2) berada di I, sedangkan x² − 5 = (x + 2)(x − 2) − 1 tidak berada di I karena sisa pembagiannya oleh x − 2 adalah −1 ≠ 0. Verifikasi: substitusi x = 2 ke x² − 4 memberi 0, sedangkan ke x² − 5 memberi −1. Latihan: Periksa apakah x³ − 8 dan x³ + 8 termasuk dalam ⟨x − 2⟩ ◁ ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ideal utama pada gelanggang tanpa satuan (yang memerlukan tambahan suku n·a).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konstruksi gelanggang hasil bagi polinomial kuadratik dan linear pada Bab 12 dan Bab 13. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Ideal dengan beberapa pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Pada gelanggang komutatif bersatuan, ideal yang dibangkitkan himpunan berhingga memuat semua kombinasi linear dengan koefisien di R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan bentuk umum anggota ⟨a₁, …, aₖ⟩ dan menguji apakah ideal tersebut dapat disederhanakan atau tidak.</p>
  <h4>Poin bahasan</h4><p>Jika S = {a₁, …, aₖ} ⊆ R pada gelanggang komutatif bersatuan, ideal ⟨S⟩ adalah himpunan semua jumlah r₁a₁ + … + rₖaₖ dengan rᵢ ∈ R. Berbeda dari ℤ, pada ℤ[x] suatu ideal berdua pembangkit tidak selalu dapat diringkas menjadi satu pembangkit. Contoh klasik ⟨2, x⟩ memperlihatkan hal tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk R komutatif bersatuan, ⟨a₁, …, aₖ⟩ = {r₁a₁ + … + rₖaₖ : rᵢ ∈ R}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji b ∈ ⟨a₁, …, aₖ⟩, cari koefisien polinomial atau unsur rᵢ ∈ R yang memenuhi b = ∑ rᵢaᵢ, atau temukan sifat invarian (seperti paritas suku konstanta) yang dilanggar b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ[x], ideal I = ⟨2, x⟩ = {2f(x) + xg(x) : f, g ∈ ℤ[x]} tepat terdiri atas semua polinomial berkoefisien konstanta genap. Polinomial 4 + 3x = 2·2 + x·3 berada di I, sedangkan 3 + x ∉ I karena suku konstantanya 3 ganjil. Verifikasi: evaluasi pada x = 0 memberi 2f(0) + 0·g(0) = 2f(0) ∈ 2ℤ. Latihan: Tunjukkan bahwa I = ⟨2, x⟩ bukan ideal utama di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pembangkit berhingga pada gelanggang komutatif bersatuan; kasus tak berhingga memakai penjumlahan berhingga sebarang.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh dasar ideal maksimal yang bukan utama pada Bab 18. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkit dua sisi pada gelanggang tak komutatif</h3></summary>
  <p><strong>Catatan:</strong> Pada gelanggang tak komutatif, satu pengali saja tidak cukup; setiap suku harus dikali dari kiri dan kanan sekaligus sebagai jumlah berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan bentuk umum ⟨a⟩ dalam gelanggang tak komutatif dan menghitungnya pada gelanggang matriks.</p>
  <h4>Poin bahasan</h4><p>Karena ra dan ar belum tentu sama di gelanggang tak komutatif R, ideal dua sisi terkecil yang memuat a harus memuat semua jumlah berhingga ∑ rᵢ a sᵢ dengan rᵢ, sᵢ ∈ R. Satu suku r a s saja belum tentu tertutup terhadap penjumlahan. Pada matriks, jumlah berhingga kombinasi kiri-kanan ini dapat menghasilkan seluruh subgelanggang matriks kelipatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam gelanggang tak komutatif bersatuan R, ideal dua sisi yang dibangkitkan oleh a ∈ R adalah ⟨a⟩ = {∑ᵢ₌₁ⁿ rᵢ a sᵢ : n ≥ 1, rᵢ, sᵢ ∈ R}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satuan matriks atau unsur basis untuk menghitung rᵢ a sᵢ, lalu ambil jumlah berhingga guna melihat semua pola entri yang dapat dibentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam M₂(ℤ), tinjau A = [[2, 0], [0, 0]] = 2E₁₁. Untuk setiap i, j ∈ {1, 2}, hasil kali Eᵢ₁ A E₁ⱼ = 2Eᵢⱼ ∈ ⟨A⟩. Dengan menjumlahkan kelipatan bulat dari keempat matriks 2Eᵢⱼ, diperoleh ⟨A⟩ = M₂(2ℤ), yaitu semua matriks 2×2 berentri genap. Verifikasi: [[2, 4], [−6, 0]] = E₁₁AE₁₁ + 2E₁₁AE₁₂ − 3E₂₁AE₁₁ ∈ ⟨A⟩. Latihan: Tentukan ideal dua sisi ⟨E₁₂⟩ dalam gelanggang matriks segitiga atas T₂(ℚ).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada pembangkit tunggal tak komutatif bersatuan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 5E tentang struktur ideal dua sisi pada matriks. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>D. Ideal polinomial dengan evaluasi nol</h3></summary>
  <p><strong>Catatan:</strong> Himpunan polinomial yang bernilai nol di suatu titik c membentuk ideal utama ⟨x − c⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ideal evaluasi nol I_c = {f ∈ F[x] : f(c) = 0} dengan pembangkit tunggal x − c.</p>
  <h4>Poin bahasan</h4><p>Peta evaluasi ev_c : F[x] → F adalah homomorfisme gelanggang, sehingga kernelnya I_c merupakan ideal. Berdasarkan algoritma pembagian di F[x], setiap polinomial f dapat ditulis f(x) = q(x)(x − c) + f(c). Oleh karena itu, f(c) = 0 terjadi jika dan hanya jika f(x) adalah kelipatan x − c.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk medan F dan c ∈ F, ideal ker(ev_c) = {f ∈ F[x] : f(c) = 0} sama dengan ideal utama ⟨x − c⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji f ∈ ⟨x − c⟩, cukup hitung f(c); jika f(c) = 0, bagi f(x) dengan x − c untuk memperoleh faktor hasil bagi q(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℝ[x], ambil c = 3 dan f(x) = x² − 5x + 6. Evaluasi memberi f(3) = 9 − 15 + 6 = 0, dan pemfaktoran menghasilkan f(x) = (x − 2)(x − 3) ∈ ⟨x − 3⟩. Sebaliknya, g(x) = x² − 5 memberi g(3) = 4 ≠ 0, sehingga g ∉ ⟨x − 3⟩. Verifikasi: (x − 2)(x − 3) = x² − 5x + 6. Latihan: Tentukan faktor q(x) sehingga x³ − 27 = q(x)(x − 3) di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji evaluasi satu titik atas medan; evaluasi banyak titik dan titik berimpit dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kernel evaluasi Bab 2 dengan teori hasil bagi polinomial Bab 12 dan Bab 13. Sumber: Judson (2024), §17.1; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Pembangkitan ideal tidak sama dengan pembangkitan subgelanggang</h3></summary>
  <p><strong>Catatan:</strong> Ideal yang dibangkitkan oleh S umumnya jauh lebih besar daripada subgelanggang yang dibangkitkan oleh S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ⟨S⟩ sebagai subgelanggang dan ⟨S⟩ sebagai ideal pada himpunan pembangkit yang sama.</p>
  <h4>Poin bahasan</h4><p>Subgelanggang terkecil yang memuat S hanya menggabungkan unsur-unsur S melalui penjumlahan, pengurangan, dan perkalian sesama anggota S. Sebaliknya, ideal terkecil yang memuat S mengizinkan perkalian oleh seluruh unsur gelanggang luar R. Perbedaan ini tampak jelas ketika S berada di dalam gelanggang polinomial atau matriks.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk S ⊆ R, subgelanggang ⟨S⟩_sub ⊆ ⟨S⟩_ideal, dan inklusi tersebut sering kali sejati karena R·S ⊆ ⟨S⟩_ideal tidak selalu termuat di ⟨S⟩_sub.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung anggota ⟨S⟩_sub dengan menutup S terhadap − dan × saja, lalu bandingkan dengan unsur berbentuk r·s (r ∈ R, s ∈ S) yang wajib ada di ⟨S⟩_ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di R = ℤ[x], ambil S = {2}. Subgelanggang yang dibangkitkan oleh {2} adalah 2ℤ (hanya konstanta genap), karena penjumlahan dan perkalian sesama bilangan genap tidak pernah memunculkan variabel x. Sebaliknya, ideal yang dibangkitkan oleh {2} adalah 2ℤ[x] = {2f(x) : f ∈ ℤ[x]}, yang memuat 2x = x·2. Verifikasi: 2x ∈ 2ℤ[x] namun 2x ∉ 2ℤ. Latihan: Bandingkan subgelanggang dan ideal yang dibangkitkan oleh {x²} di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan modul atau aljabar; fokus hanya pada perbedaan subgelanggang dan ideal.</p>
  <h4>Keterkaitan</h4><p>Mempertegas batas antara Bab 4B (subgelanggang bukan ideal) dan konstruksi ideal di Bab 6. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Irisan, jumlah, dan produk ideal</h2></summary>
  <p><strong>Catatan:</strong> Operasi himpunan dan aljabar pada ideal menghasilkan ideal baru dengan relasi inklusi yang teratur, tetapi gabungan dua ideal umumnya gagal menjadi ideal.</p>
  <details>
  <summary><h3>A. Irisan ideal dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Irisan sembarang keluarga ideal dua sisi selalu merupakan ideal dua sisi lagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan I ∩ J ◁ R (dan irisan keluarga sebarang) serta menghitung irisan dua ideal konkret.</p>
  <h4>Poin bahasan</h4><p>Jika a, b ∈ I ∩ J, maka keduanya berada di I dan di J sekaligus, sehingga a − b ∈ I dan a − b ∈ J, yakni a − b ∈ I ∩ J. Demikian pula untuk r ∈ R, sifat absorpsi I dan J memaksa ra, ar ∈ I ∩ J. Sifat ini tetap berlaku untuk irisan tak berhingga banyak ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk keluarga ideal {I_α}_{α∈Λ} di R, irisannya ⋂_{α∈Λ} I_α adalah ideal dua sisi terbesar yang termuat dalam setiap I_α.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung I ∩ J pada ℤ atau F[x], cari kelipatan persekutuan terkecil (kpk) dari para pembangkitnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ, ambil I = 4ℤ dan J = 6ℤ. Unsur n berada di 4ℤ ∩ 6ℤ jika dan hanya jika 4 | n dan 6 | n, yakni kpk(4, 6) = 12 membagi n, sehingga 4ℤ ∩ 6ℤ = 12ℤ. Verifikasi: 24 ∈ 4ℤ ∩ 6ℤ dan 24 ∈ 12ℤ, sedangkan 8 ∈ 4ℤ tetapi 8 ∉ 6ℤ sehingga 8 ∉ 12ℤ. Latihan: Tentukan I ∩ J untuk I = ⟨x² − 1⟩ dan J = ⟨x − 1⟩ dalam ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas irisan tak berhingga yang menjadi nol (seperti ⋂_{n≥1} pⁿℤ = {0}) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi kernel peta reduksi ganda pada Teorema Sisa Cina (Bab 19B). Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah dua ideal</h3></summary>
  <p><strong>Catatan:</strong> Gabungan I ∪ J jarang menjadi ideal, sehingga ideal terkecil yang memuat I dan J adalah jumlahnya I + J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan I + J = {a + b : a ∈ I, b ∈ J} adalah ideal dan menghitungnya pada contoh bilangan bulat serta polinomial.</p>
  <h4>Poin bahasan</h4><p>Karena penjumlahan dua unsur I ∪ J dapat keluar dari I ∪ J, kita perlu menutupnya dengan membentuk I + J. Himpunan ini tertutup terhadap pengurangan melalui (a₁ + b₁) − (a₂ + b₂) = (a₁ − a₂) + (b₁ − b₂) dan menyerap r ∈ R melalui r(a + b) = ra + rb. Dalam ℤ, jumlah aℤ + bℤ sama dengan fpb(a, b)ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk I, J ◁ R, jumlah ideal didefinisikan sebagai I + J = {a + b : a ∈ I, b ∈ J} = ⟨I ∪ J⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyederhanakan I + J, nyatakan kombinasi linear dari pembangkit I dan J; dalam ℤ atau F[x], gunakan algoritma Euklides untuk mencari pembagi bersama terbesarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℚ[x], ambil I = ⟨x²⟩ dan J = ⟨x + 1⟩. Karena (1 − x)(x + 1) + x² = 1 − x² + x² = 1 ∈ I + J, ideal I + J memuat satuan 1, sehingga I + J = ℚ[x]. Verifikasi: untuk sebarang f ∈ ℚ[x], f = f·x² + f·(1 − x)(x + 1) ∈ I + J. Latihan: Hitung penjumlahan ideal 10ℤ + 15ℤ dalam ℤ dan nyatakan dalam bentuk dℤ.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas jumlah dua ideal; jumlah berhingga ideal mengikuti secara induktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat utama koprimalitas ideal (I + J = R) pada Teorema Sisa Cina di Bab 19A. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>C. Gabungan ideal berantai</h3></summary>
  <p><strong>Catatan:</strong> Gabungan dua ideal gagal menjadi ideal kecuali salah satunya termuat dalam yang lain, namun gabungan rantai ideal selalu menjadi ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gabungan ideal tak bersarang dari gabungan rantai menaik ideal.</p>
  <h4>Poin bahasan</h4><p>Jika a ∈ I \ J dan b ∈ J \ I, maka a + b tidak mungkin berada di I (karena akan memaksa b ∈ I) maupun di J (akan memaksa a ∈ J), sehingga I ∪ J bukan subgrup aditif. Sebaliknya, pada rantai menaik I₁ ⊆ I₂ ⊆ I₃ ⊆ …, setiap dua unsur x, y ∈ ⋃ Iₖ selalu berada bersama dalam satu Iₘ dengan m maksimum dari indeksnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan rantai menaik ideal I₁ ⊆ I₂ ⊆ … adalah ideal ⋃_{k≥1} Iₖ ◁ R; sebaliknya I ∪ J adalah ideal jika dan hanya jika I ⊆ J atau J ⊆ I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah gabungan dua ideal gagal menjadi ideal, ambil satu anggota murni dari masing-masing ideal lalu jumlahkan. Untuk rantai, bawa setiap pasangan unsur ke indeks ideal yang lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rantai 16ℤ ⊆ 8ℤ ⊆ 4ℤ ⊆ 2ℤ memiliki gabungan 2ℤ yang merupakan ideal. Sebaliknya, gabungan 2ℤ ∪ 3ℤ bukan ideal karena 2 ∈ 2ℤ dan 3 ∈ 3ℤ, namun 2 + 3 = 5 ∉ 2ℤ ∪ 3ℤ. Verifikasi: 5 tidak habis dibagi 2 maupun 3. Latihan: Uji apakah ⟨x⟩ ∪ ⟨y⟩ adalah ideal dalam ℚ[x, y].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan Lemma Zorn untuk membuktikan keberadaan ideal maksimal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara konseptual mengapa penjumlahan I + J menggantikan gabungan I ∪ J dalam aljabar ideal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Produk ideal</h3></summary>
  <p><strong>Catatan:</strong> Produk dua ideal harus didefinisikan sebagai semua jumlah berhingga hasil kali aᵢbᵢ, bukan sekadar himpunan hasil kali tunggal ab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan produk ideal IJ dengan benar dan menghitung pembangkitnya pada contoh polinomial.</p>
  <h4>Poin bahasan</h4><p>Himpunan semua hasil kali tunggal {ab : a ∈ I, b ∈ J} belum tentu tertutup terhadap penjumlahan, sebab a₁b₁ + a₂b₂ tidak selalu dapat difaktorkan menjadi satu suku ab. Oleh karena itu, IJ diambil sebagai semua jumlah berhingga ∑ aᵢbᵢ. Pada ideal yang dibangkitkan himpunan berhingga di gelanggang komutatif, pembangkit IJ cukup berupa semua pasangan hasil kali pembangkit I dan J.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk I, J ◁ R, produk ideal didefinisikan sebagai IJ = {∑ᵢ₌₁ⁿ aᵢbᵢ : n ≥ 1, aᵢ ∈ I, bᵢ ∈ J}. Jika I = ⟨u₁, …, uₘ⟩ dan J = ⟨v₁, …, vₙ⟩ pada R komutatif, maka IJ = ⟨uᵢvⱼ⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan setiap pembangkit I dengan setiap pembangkit J untuk memperoleh himpunan pembangkit IJ, lalu sederhanakan bila ada kombinasi yang menghasilkan pembangkit lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ[x], ambil I = ⟨2, x⟩ dan J = ⟨3, x⟩. Produknya dibangkitkan oleh {2·3, 2·x, x·3, x·x} = {6, 2x, 3x, x²}. Karena 3x − 2x = x ∈ IJ, maka x ∈ IJ dan x² = x·x ikut terserap, sehingga IJ = ⟨6, x⟩. Verifikasi: 6 = 2·3 ∈ IJ dan x = 1·(3x) − 1·(2x) ∈ IJ. Latihan: Tentukan produk ideal (4ℤ)(6ℤ) dalam ℤ.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada ideal dua sisi dengan jumlah pembangkit berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan antara IJ dan I ∩ J pada subbab berikutnya dan Bab 19. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>E. Produk selalu termuat dalam irisan</h3></summary>
  <p><strong>Catatan:</strong> Produk ideal IJ selalu merupakan himpunan bagian dari irisan I ∩ J, tetapi kesamaannya tidak berlaku secara umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan IJ ⊆ I ∩ J dan memberi contoh konkret ketika IJ ⊊ I ∩ J.</p>
  <h4>Poin bahasan</h4><p>Setiap suku aᵢbᵢ berada di I karena bᵢ ∈ R dan I menyerap dari kanan, sekaligus berada di J karena aᵢ ∈ R dan J menyerap dari kiri. Karena I ∩ J tertutup terhadap penjumlahan, setiap jumlah berhingga ∑ aᵢbᵢ masuk ke I ∩ J. Inklusi ini bisa menjadi inklusi sejati apabila I dan J tidak koprimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua I, J ◁ R, berlaku IJ ⊆ I ∩ J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan setiap generator a·b berada di I dan di J secara terpisah. Untuk membuktikan inklusi sejati, cari unsur di I ∩ J yang tidak dapat ditulis sebagai jumlah hasil kali unsur I dan J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ[x], ambil I = J = ⟨2, x⟩. Maka I ∩ J = ⟨2, x⟩ yang memuat 2. Akan tetapi, I² = ⟨4, 2x, x²⟩ hanya memuat polinomial dengan suku konstanta kelipatan 4, sehingga 2 ∉ I². Dengan demikian I² ⊊ I ∩ I. Verifikasi: pada 4f(x) + 2xg(x) + x²h(x), evaluasi di x = 0 adalah 4f(0) ∈ 4ℤ, sedangkan 2 ∉ 4ℤ. Latihan: Bandingkan I·J dan I ∩ J dalam ℤ untuk I = 6ℤ dan J = 10ℤ.</p>
  <h4>Batas Cakupan</h4><p>Syarat cukup agar IJ = I ∩ J (koprimalitas I + J = R) dibahas pada Bab 19A–19D.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting antara sifat aljabar produk ideal dan Teorema Sisa Cina. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Judson (2024), §16.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Koset aditif dan himpunan hasil bagi</h2></summary>
  <p><strong>Catatan:</strong> Sebelum mendefinisikan perkalian, himpunan hasil bagi R/I dibangun sebagai partisi grup aditif R atas subgrup normal I.</p>
  <details>
  <summary><h3>A. Kesamaan kelas melalui selisih</h3></summary>
  <p><strong>Catatan:</strong> Dua unsur menentukan koset yang sama jika dan hanya jika selisihnya berada di dalam ideal I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesamaan dua koset a + I = b + I dengan memeriksa a − b ∈ I.</p>
  <h4>Poin bahasan</h4><p>Relasi a ≡ b (mod I) yang didefinisikan oleh a − b ∈ I adalah relasi ekuivalensi pada R karena I subgrup aditif. Refleksivitas berasal dari 0 ∈ I, simetri dari −(a − b) ∈ I, dan transitivitas dari penjumlahan selisih. Pengujian kesamaan kelas selalu dapat direduksi menjadi satu pengecekan keanggotaan selisih di I.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam R/I, berlaku a + I = b + I jika dan hanya jika a − b ∈ I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih wakil a − b dan periksa apakah selisih tersebut habis dibagi pembangkit I (atau memenuhi syarat keanggotaan I).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ[x]/⟨x² + 1⟩, periksa apakah 3x² + 2x + 5 dan 2x + 2 mewakili koset yang sama. Selisihnya adalah (3x² + 2x + 5) − (2x + 2) = 3x² + 3 = 3(x² + 1) ∈ ⟨x² + 1⟩, sehingga [3x² + 2x + 5] = [2x + 2]. Verifikasi: penggantian x² dengan −1 pada 3x² + 2x + 5 memberi 3(−1) + 2x + 5 = 2x + 2. Latihan: Tunjukkan bahwa x³ + 2x dan x mewakili koset yang sama di ℝ[x]/⟨x² + 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup struktur kesetaraan aditif; perkalian koset dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat dasar penyederhanaan wakil pada seluruh perhitungan di gelanggang hasil bagi. Sumber: Gallian (ed. 10, 2021), Bab 14; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>B. Nol hasil bagi dan serat proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Unsur nol pada R/I adalah ideal I itu sendiri, bukan bilangan nol tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kelas nol 0 + I = I serta seluruh wakil yang jatuh ke kelas nol.</p>
  <h4>Poin bahasan</h4><p>Setiap anggota x ∈ I memenuhi x − 0 = x ∈ I, sehingga kelas x + I sama persis dengan 0 + I = I. Oleh karena itu, di gelanggang hasil bagi, ideal I berperan sebagai unsur nol baru. Semua anggota I runtuh menjadi satu titik tunggal di R/I.</p>
  <h4>Definisi &amp; notasi</h4><p>Unsur nol di R/I adalah koset I = 0 + I, dan a + I = I jika dan hanya jika a ∈ I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah suatu kelas bernilai nol di R/I, uji apakah wakilnya termasuk anggota I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ₁₅ / I dengan I = ⟨[5]₁₅⟩ = {[0]₁₅, [5]₁₅, [10]₁₅}, kelas nolnya adalah I yang beranggotakan 3 unsur dari ℤ₁₅. Setiap kelipatan 5 di ℤ₁₅ (yaitu [0]₁₅, [5]₁₅, dan [10]₁₅) mewakili kelas nol yang sama di hasil bagi. Verifikasi: ([7]₁₅ + I) + ([5]₁₅ + I) = [12]₁₅ + I = [7]₁₅ + I, karena 12 − 7 = 5 ∈ I. Latihan: Tentukan kelas nol pada ℤ[x]/⟨x − 1, 3⟩ dan beri tiga contoh wakilnya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi kelas nol; struktur kernel proyeksi dibahas pada Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan serat proyeksi Bab 2E dengan struktur grup aditif R/I. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>C. Penjumlahan kelas bebas dari pemilihan wakil</h3></summary>
  <p><strong>Catatan:</strong> Penjumlahan koset (a + I) + (b + I) = (a + b) + I selalu terdefinisi baik karena I adalah subgrup aditif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kebebasan wakil pada penjumlahan koset dan menghitung penjumlahan pada contoh konkret.</p>
  <h4>Poin bahasan</h4><p>Jika a' ∈ a + I dan b' ∈ b + I, maka a' = a + i₁ dan b' = b + i₂ untuk suatu i₁, i₂ ∈ I. Penjumlahannya memberi a' + b' = (a + b) + (i₁ + i₂), dan karena I tertutup terhadap penjumlahan, selisihnya terhadap a + b berada di I. Jadi hasil penjumlahan koset tidak bergantung pada wakil yang dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi (a + I) + (b + I) = (a + b) + I terdefinisi baik pada R/I dan menjadikan (R/I, +) grup abelian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menjumlahkan dua koset, pilih wakil paling sederhana dari masing-masing koset, jumlahkan sebagai unsur R, lalu reduksi kembali modulo I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ/7ℤ, jumlahkan [9]₇ + [12]₇. Dengan wakil awal diperoleh [9 + 12]₇ = [21]₇ = [0]₇. Dengan wakil tereduksi [2]₇ = [9]₇ dan [5]₇ = [12]₇ diperoleh [2 + 5]₇ = [7]₇ = [0]₇; kedua hasil cocok. Verifikasi: 21 − 7 = 14 ∈ 7ℤ. Latihan: Hitung ([2x + 5] + [x² − 3]) di ℚ[x]/⟨x² − 2⟩ dengan dua pasangan wakil berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan sifat penyerapan perkalian; bagian aditif cukup memakai fakta bahwa I subgrup dari grup abelian (R, +).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan setengah bagian pertama dari struktur gelanggang hasil bagi sebelum perkalian di Bab 9. Sumber: Gallian (ed. 10, 2021), Bab 14; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>D. Ukuran himpunan hasil bagi berhingga</h3></summary>
  <p><strong>Catatan:</strong> Jika gelanggang R berhingga, jumlah koset dalam R/I sama dengan indeks |R : I| = |R| / |I|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kardinalitas gelanggang hasil bagi berhingga memakai Teorema Lagrange pada grup aditif.</p>
  <h4>Poin bahasan</h4><p>Setiap koset a + I memiliki ukuran yang persis sama dengan |I| melalui bijeksi i ↦ a + i. Karena koset-koset tersebut memartisi R menjadi himpunan saling lepas, diperoleh |R| = |R/I| · |I|. Untuk gelanggang tak berhingga seperti ℤ[i], ukuran hasil bagi tetap dapat berhingga apabila norma pembangkit idealnya berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika R berhingga dan I ◁ R, maka |R/I| = |R| / |I|. Untuk ℤ[i]/⟨a + bi⟩ dengan a + bi ≠ 0, ukurannya adalah a² + b².</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ukuran R dan ukuran ideal I terlebih dahulu, lalu bagi |R| dengan |I|; pada ℤ/nℤ, ukuran ⟨[d]ₙ⟩ adalah n / fpb(n, d).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ₂₀ dengan ideal I = ⟨[4]₂₀⟩ = {[0], [4], [8], [12], [16]}, diperoleh |I| = 5, sehingga |ℤ₂₀ / I| = 20 / 5 = 4 koset (diwakili oleh [0], [1], [2], [3]). Pada ℤ[i]/⟨2 + i⟩, karena (2 + i)(2 − i) = 5, setiap unsur dapat direduksi menjadi {0, 1, 2, 3, 4} sehingga ukurannya 5. Verifikasi: 5 = 0 mod (2 + i) di ℤ[i] sebab 5 = (2 + i)(2 − i). Latihan: Tentukan banyaknya unsur dalam ℤ₂₄ / ⟨[6]₂₄⟩.</p>
  <h4>Batas Cakupan</h4><p>Penghitungan ukuran hasil bagi polinomial atas medan berhingga dibahas lebih lanjut pada Bab 13C.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi cepat bagi ukuran target pada Teorema Isomorfisme Pertama dan Ketiga. Sumber: Gallian (ed. 10, 2021), Bab 14; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>E. Dua hasil bagi ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Membagi oleh ideal nol mempertahankan struktur R sepenuhnya, sedangkan membagi oleh R meruntuhkan seluruh gelanggang ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dua kasus batas R/{0} dan R/R secara struktural.</p>
  <h4>Poin bahasan</h4><p>Jika I = {0}, setiap koset a + {0} = {a} hanya berisi satu unsur, sehingga R/{0} identik (isomorfik) dengan R. Sebaliknya, jika I = R, setiap dua unsur a dan b memenuhi a − b ∈ R, sehingga hanya ada satu koset tunggal, yakni R/R = {R} ≅ {0}. Kedua ekstrem ini menjadi tolok ukur ukuran hasil bagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap gelanggang R berlaku R/{0} ≅ R dan R/R ≅ {0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ukuran koset pada kedua ekstrem: koset berukuran 1 untuk {0} dan satu koset berukuran |R| untuk R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada R = ℤ₄, koset di ℤ₄/{[0]₄} adalah {{[0]₄}, {[1]₄}, {[2]₄}, {[3]₄}} yang berjumlah 4 dan berkorespondensi satu-satu dengan ℤ₄. Sebaliknya, di ℤ₄/ℤ₄, karena [1]₄ − [0]₄ ∈ ℤ₄, seluruh empat unsur runtuh ke satu kelas tunggal {[0]₄ + ℤ₄} yang berperan sebagai 0. Verifikasi: |ℤ₄/{0}| = 4/1 = 4 dan |ℤ₄/ℤ₄| = 4/4 = 1. Latihan: Tentukan semua unsur pada ℚ[x]/⟨1⟩ dan jelaskan mengapa hasilnya gelanggang nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau dua kasus trivial; kriteria hasil bagi tak nol dibahas pada Bab 9E.</p>
  <h4>Keterkaitan</h4><p>Menutup konstruksi himpunan koset aditif sebelum mendefinisikan perkalian koset pada Bab 9. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Perkalian kelas dan aksioma gelanggang hasil bagi</h2></summary>
  <p><strong>Catatan:</strong> Syarat absorpsi dua sisi pada ideal menjamin perkalian koset terdefinisi baik sehingga seluruh aksioma gelanggang diwarisi secara alami.</p>
  <details>
  <summary><h3>A. Mengapa ideal dua sisi diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Perkalian koset bebas wakil menuntut pengali dari R diserap baik dari sebelah kiri maupun sebelah kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar bahwa (a + I)(b + I) = ab + I terdefinisi baik tepat ketika I ideal dua sisi.</p>
  <h4>Poin bahasan</h4><p>Misalkan a' = a + i₁ dan b' = b + i₂ dengan i₁, i₂ ∈ I. Hasil kali wakil baru memberi a'b' = ab + a i₂ + i₁ b + i₁ i₂. Agar selisih a'b' − ab berada di I untuk semua pilihan a, b ∈ R dan i₁, i₂ ∈ I, suku a i₂ harus berada di I (absorpsi kiri) dan suku i₁ b harus berada di I (absorpsi kanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I ◁ R (ideal dua sisi) dan a' − a ∈ I serta b' − b ∈ I, maka a'b' − ab = a(b' − b) + (a' − a)b' ∈ I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan a'b' − ab menjadi a(b' − b) + (a' − a)b', lalu terapkan absorpsi kiri pada suku pertama dan absorpsi kanan pada suku kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ℤ dengan I = 6ℤ, ambil a = 2, a' = 8 (selisih 6 ∈ 6ℤ) dan b = 3, b' = −9 (selisih −12 ∈ 6ℤ). Selisih hasil kalinya a'b' − ab = 8(−9) − 2(3) = −72 − 6 = −78 = 6(−13) ∈ 6ℤ. Sebagaimana rumus bukti, 2(−12) + 6(−9) = −24 − 54 = −78 ∈ 6ℤ. Verifikasi: [8]₆[−9]₆ = [2]₆[3]₆ = [0]₆. Latihan: Tunjukkan secara aljabar suku mana yang gagal jika I hanya ideal kanan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada bukti kebebasan wakil; contoh penyangkal ideal satu sisi telah dibahas pada Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Menjembatani struktur koset aditif Bab 8 menuju definisi operasi perkalian gelanggang di Bab 9B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Operasi perkalian pada gelanggang hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Perkalian dua kelas dilakukan dengan mengalikan wakilnya di R lalu mereduksinya kembali modulo I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkalian kelas di gelanggang hasil bagi menggunakan hubungan kesetaraan pembangkit ideal.</p>
  <h4>Poin bahasan</h4><p>Setelah kebebasan wakil terjamin oleh Bab 9A, operasi (a + I)(b + I) = ab + I menjadi operasi biner yang sah pada R/I. Dalam praktik pada gelanggang polinomial R[x]/⟨p(x)⟩, hasil kali dua wakil dapat langsung disederhanakan memakai relasi p(x) ≡ 0 (mod ⟨p(x)⟩). Cara ini menghindari pembagian panjang yang tidak perlu pada derajat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada R/I, perkalian kelas didefinisikan oleh (a + I)·(b + I) = ab + I untuk semua a, b ∈ R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan dua wakil secara biasa di R, lalu ganti kemunculan pembangkit I dengan 0 (atau ambil sisa pembagian oleh pembangkit I).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℚ[x]/⟨x² − 3⟩, hitung [x + 2]·[x − 1]. Perkalian polinomial memberi (x + 2)(x − 1) = x² + x − 2. Karena x² ≡ 3 (mod ⟨x² − 3⟩), diperoleh [x² + x − 2] = [3 + x − 2] = [x + 1]. Verifikasi: (x² + x − 2) − (x + 1) = x² − 3 ∈ ⟨x² − 3⟩. Latihan: Hitung [2x + 1]·[x − 3] dalam ℚ[x]/⟨x² + 2⟩.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas prosedur perkalian dasar; struktur pembagi nol dan invers kelas dikaji pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan hitung inti untuk seluruh bab tentang Teorema Isomorfisme dan hasil bagi polinomial. Sumber: Gallian (ed. 10, 2021), Bab 14; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>C. Hukum asosiatif dan distributif diwarisi</h3></summary>
  <p><strong>Catatan:</strong> Seluruh aksioma perkalian pada R/I otomatis berlaku karena dihitung melalui wakil di R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan asosiatif perkalian serta distributif kiri dan kanan pada gelanggang hasil bagi R/I.</p>
  <h4>Poin bahasan</h4><p>Karena operasi pada R/I didefinisikan langsung melalui operasi wakil di R, setiap identitas persamaan yang berlaku di R otomatis turun ke R/I. Misalnya, ((a + I)(b + I))(c + I) = (ab)c + I = a(bc) + I = (a + I)((b + I)(c + I)). Pola yang persis sama menjamin hukum distributif kiri dan kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap a, b, c ∈ R, pada R/I berlaku ((a+I)(b+I))(c+I) = (a+I)((b+I)(c+I)), (a+I)((b+I)+(c+I)) = (a+I)(b+I)+(a+I)(c+I), serta distributif kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang setiap operasi koset ke operasi wakil di dalam kurung, terapkan aksioma R pada wakil tersebut, lalu kembalikan ke notasi koset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ/5ℤ, verifikasi distributif kiri untuk [2], [4], [3]: ruas kiri [2]·([4] + [3]) = [2]·[7] = [2]·[2] = [4]. Ruas kanan [2]·[4] + [2]·[3] = [8] + [6] = [3] + [1] = [4]. Kedua ruas sama-sama menghasilkan [4]₅. Verifikasi: 2·7 − (8 + 6) = 0 ∈ 5ℤ. Latihan: Periksa asosiatif ([x]·[x + 1])·[x − 1] = [x]·([x + 1]·[x − 1]) dalam ℚ[x]/⟨x² − 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aksioma tambahan seperti komutativitas atau keberadaan satuan (dibahas pada Bab 9D).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembuktian bahwa (R/I, +, ·) memenuhi seluruh aksioma gelanggang. Sumber: Judson (2024), §16.3; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>D. Satuan dan komutativitas pada hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Jika R memiliki satuan atau bersifat komutatif, sifat tersebut diwarisi oleh R/I, namun konversnya tidak selalu berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa pelestarian satuan dan komutativitas ke R/I serta memberi contoh hasil bagi komutatif dari gelanggang tak komutatif.</p>
  <h4>Poin bahasan</h4><p>Apabila R memiliki unsur satu 1_R, maka (1_R + I)(a + I) = a + I = (a + I)(1_R + I) sehingga 1_R + I menjadi satuan di R/I. Apabila R komutatif, maka (a + I)(b + I) = ab + I = ba + I = (b + I)(a + I). Menariknya, gelanggang tak komutatif R dapat memiliki hasil bagi R/I yang komutatif bila ab − ba ∈ I.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika R bersatuan, maka 1_R + I adalah satuan R/I. Jika R komutatif, maka R/I komutatif. Sifat R/I komutatif berlaku jika dan hanya jika ab − ba ∈ I untuk semua a, b ∈ R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji identitas perkalian dengan 1_R + I. Untuk memeriksa komutativitas hasil bagi dari gelanggang tak komutatif, hitung ab − ba dan periksa apakah selisihnya selalu masuk ke I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam gelanggang matriks segitiga atas T₂(ℚ) yang tak komutatif, ambil ideal I = ⟨E₁₂⟩ = {[[0, c], [0, 0]] : c ∈ ℚ}. Untuk A = [[1, 2], [0, 3]] dan B = [[4, 5], [0, 6]], diperoleh AB = [[4, 17], [0, 18]] dan BA = [[4, 23], [0, 18]], sehingga AB − BA = [[0, −6], [0, 0]] ∈ I. Jadi T₂(ℚ)/I bersifat komutatif walaupun T₂(ℚ) tidak komutatif. Verifikasi: kedua produk di T₂(ℚ)/I sama dengan kelas [[[4, 0], [0, 18]]]. Latihan: Periksa apakah ℤ[x]/⟨x² + 2⟩ memiliki satuan dan bersifat komutatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ideal komutator secara umum; cukup melalui contoh segitiga atas 2×2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan contoh isomorfisme Bab 11E tentang hasil bagi matriks segitiga menjadi matriks diagonal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Hasil bagi tak nol jika dan hanya jika ideal sejati</h3></summary>
  <p><strong>Catatan:</strong> Gelanggang hasil bagi R/I adalah gelanggang nol jika dan hanya jika I = R (atau 1_R ∈ I pada gelanggang bersatuan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan hasil bagi R/I bersifat tak nol dengan memeriksa keanggotaan satuan di I.</p>
  <h4>Poin bahasan</h4><p>Pada R/I, kelas nol adalah I dan kelas satuan adalah 1_R + I. Gelanggang R/I runtuh menjadi gelanggang nol tepat ketika semua koset sama dengan I, yang berarti 1_R + I = I atau 1_R ∈ I. Jika R tidak memiliki satuan, syaratnya tetap I = R.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gelanggang bersatuan R dan I ◁ R, berlaku R/I ≠ {0} jika dan hanya jika I ≠ R, yang setara dengan 1_R ∉ I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah 1_R dapat dinyatakan sebagai anggota I (misalnya sebagai kombinasi linear pembangkit I). Jika 1_R ∈ I, maka R/I = {0}; jika 1_R ∉ I, maka R/I ≠ {0}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ, ideal I = ⟨6, 10⟩ = 2ℤ tidak memuat 1, sehingga ℤ/⟨6, 10⟩ ≅ ℤ/2ℤ ≠ {0}. Sebaliknya, ideal J = ⟨6, 9, 10⟩ memuat 10 − 9 = 1 ∈ J, sehingga J = ℤ dan ℤ/J = {0}. Verifikasi: 1 = 1·10 − 1·9 ∈ J langsung meruntuhkan setiap k = k·1 ∈ J. Latihan: Tentukan apakah ℚ[x]/⟨x² − 1, x − 2⟩ merupakan gelanggang nol.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada gelanggang bersatuan; untuk gelanggang tanpa satuan, cek langsung apakah R \ I tidak kosong.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat awal sebelum menguji sifat daerah integral atau medan pada hasil bagi di Bab 17 dan Bab 18. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>F. Subgelanggang bukan modulus gelanggang yang sah</h3></summary>
  <p><strong>Catatan:</strong> Membentuk himpunan koset R/S terhadap subgelanggang S yang bukan ideal selalu gagal mendefinisikan perkalian koset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dengan contoh eksplisit bahwa R/S tidak dapat diberi perkalian koset apabila S bukan ideal.</p>
  <h4>Poin bahasan</h4><p>Meskipun (R, +) grup abelian sehingga S subgrup normal aditif dan R/S terdefinisi sebagai grup aditif, perkalian wakil di R/S akan bergantung pada wakil. Karena ada s ∈ S dan r ∈ R dengan rs ∉ S (atau sr ∉ S), pemilihan wakil 0 dan s dari koset nol akan menghasilkan perkalian 0·r = 0 dan s·r ∉ S. Akibatnya perkalian koset hancur.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika S subgelanggang R tetapi bukan ideal di R, operasi (a + S)(b + S) = ab + S tidak terdefinisi baik pada R/S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua wakil 0 dan s ∈ S untuk koset nol, lalu kalikan dengan unsur pengali r ∈ R yang memecah absorpsi S (sr ∉ S atau rs ∉ S).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil S = ℤ di dalam R = ℚ (Bab 4B menunjukkan ℤ bukan ideal di ℚ). Perhatikan bahwa 1/3 dan 4/3 berada dalam koset yang sama di ℚ/ℤ karena 4/3 − 1/3 = 1 ∈ ℤ. Jika kita kalikan dengan 1/2 + ℤ, wakil pertama memberi (1/3)(1/2) = 1/6, sedangkan wakil kedua memberi (4/3)(1/2) = 2/3. Selisihnya 2/3 − 1/6 = 1/2 ∉ ℤ. Verifikasi: 1/6 + ℤ ≠ 2/3 + ℤ. Latihan: Buat contoh kegagalan perkalian serupa pada ℤ[x]/ℤ[x²].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang vektor hasil bagi atas subruang; kegagalan khusus menyangkut perkalian dua koset.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dengan memperjelas perbedaan antara grup hasil bagi aditif dan gelanggang hasil bagi. Sumber: Gallian (ed. 10, 2021), Bab 14; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Proyeksi alami dan peta yang turun</h2></summary>
  <p><strong>Catatan:</strong> Setiap ideal mendefinisikan proyeksi surjektif ke hasil baginya, dan setiap homomorfisme yang mematikan ideal tersebut turun secara tunggal melalui proyeksi itu.</p>
  <details>
  <summary><h3>A. Proyeksi ke kelas</h3></summary>
  <p><strong>Catatan:</strong> Proyeksi alami π : R → R/I adalah homomorfisme surjektif yang mengirim setiap unsur ke kosetnya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa peta proyeksi alami π(r) = r + I merupakan homomorfisme gelanggang surjektif.</p>
  <h4>Poin bahasan</h4><p>Dengan definisi operasi di Bab 8C dan Bab 9B, π(a + b) = (a + b) + I = (a + I) + (b + I) = π(a) + π(b) dan π(ab) = ab + I = (a + I)(b + I) = π(a)π(b). Setiap kelas y ∈ R/I berbentuk r + I untuk suatu r ∈ R, sehingga π selalu surjektif. Apabila R bersatuan, π(1_R) = 1_R + I sehingga π juga bersatuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta proyeksi alami π : R → R/I didefinisikan oleh π(r) = r + I dan selalu merupakan homomorfisme surjektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan rumus π(r) = r + I, verifikasi kedua aksioma homomorfisme dari definisi operasi R/I, lalu nyatakan pra-petanya untuk sebarang kelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada proyeksi π : ℤ[x] → ℤ[x]/⟨x − 4⟩, hitung π(x² + 1). Karena x² + 1 = (x + 4)(x − 4) + 17, diperoleh π(x² + 1) = (x² + 1) + ⟨x − 4⟩ = 17 + ⟨x − 4⟩. Verifikasi: π(x − 4) = 0 + ⟨x − 4⟩, dan π(x)·π(x) + π(1) = 4·4 + 1 = 17 dalam hasil bagi. Latihan: Hitung π(2x² − 3x + 5) di bawah proyeksi ℚ[x] → ℚ[x]/⟨x − 2⟩.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas proyeksi baku dari R ke R/I; proyeksi berantai antar hasil bagi dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa setiap ideal dua sisi sekaligus merupakan kernel suatu homomorfisme (Bab 10B). Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>B. Kernel proyeksi tepat sama dengan ideal pembagi</h3></summary>
  <p><strong>Catatan:</strong> Setiap ideal dua sisi I merupakan kernel dari proyeksi alami π : R → R/I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ker(π) = I sehingga konsep ideal dua sisi dan kernel homomorfisme saling bersesuaian penuh.</p>
  <h4>Poin bahasan</h4><p>Unsur r ∈ R berada di ker(π) jika dan hanya jika π(r) = 0_{R/I}, yaitu r + I = I. Berdasarkan Bab 8B, kesamaan koset tersebut terjadi tepat ketika r ∈ I. Oleh sebab itu, tidak ada ideal dua sisi yang gagal menjadi kernel suatu homomorfisme.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proyeksi alami π : R → R/I, berlaku ker(π) = I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis r ∈ ker(π) ⇔ r + I = 0 + I ⇔ r − 0 ∈ I ⇔ r ∈ I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk π : ℤ → ℤ/9ℤ, syarat r ∈ ker(π) berarti [r]₉ = [0]₉, yakni r habis dibagi 9, sehingga ker(π) = 9ℤ. Demikian pula untuk π : ℤ[x] → ℤ[x]/⟨x² + 1⟩, ker(π) tepat terdiri atas seluruh kelipatan x² + 1. Verifikasi: π(9·(−3)) = [−27]₉ = [0]₉ dan π(4) = [4]₉ ≠ [0]₉. Latihan: Tentukan kernel proyeksi π : ℤ × ℤ → (ℤ × ℤ)/(3ℤ × 2ℤ).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus ideal satu sisi karena hasil baginya bukan gelanggang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ekuivalensi antara Bab 2 (setiap kernel adalah ideal dua sisi) dan Bab 10 (setiap ideal dua sisi adalah kernel). Sumber: Judson (2024), §16.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Syarat suatu peta turun ke hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Homomorfisme φ : R → S dapat diturunkan menjadi peta pada R/I jika dan hanya jika I termuat dalam ker(φ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji syarat I ⊆ ker(φ) agar rumus φ̄(r + I) = φ(r) terdefinisi baik.</p>
  <h4>Poin bahasan</h4><p>Agar nilai φ̄(r + I) tidak bergantung pada wakil, setiap r' = r + i (dengan i ∈ I) wajib memberi φ(r') = φ(r). Karena φ(r + i) = φ(r) + φ(i), kesamaan ini setara dengan φ(i) = 0_S untuk semua i ∈ I, yakni I ⊆ ker(φ). Jika ada satu unsur i ∈ I dengan φ(i) ≠ 0_S, peta gagal turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus φ̄(r + I) = φ(r) mendefinisikan peta terdefinisi baik φ̄ : R/I → S jika dan hanya jika I ⊆ ker(φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari ker(φ) terlebih dahulu, lalu periksa apakah setiap pembangkit I berada di dalam ker(φ). Jika gagal, tampilkan satu pembangkit i ∈ I dengan φ(i) ≠ 0_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tinjau φ : ℤ₁₂ → ℤ₄ dengan φ([k]₁₂) = [k]₄, yang memiliki ker(φ) = {[0]₁₂, [4]₁₂, [8]₁₂}. Untuk I₁ = ⟨[8]₁₂⟩ = {[0]₁₂, [4]₁₂, [8]₁₂}, syarat I₁ ⊆ ker(φ) terpenuhi sehingga φ turun ke ℤ₁₂/I₁ → ℤ₄. Sebaliknya, untuk I₂ = ⟨[2]₁₂⟩, karena [2]₁₂ ∈ I₂ tetapi φ([2]₁₂) = [2]₄ ≠ [0]₄, peta φ gagal turun ke ℤ₁₂/I₂. Verifikasi: [0]₁₂ + I₂ = [2]₁₂ + I₂ tetapi φ([0]₁₂) = [0]₄ ≠ [2]₄ = φ([2]₁₂). Latihan: Tentukan apakah evaluasi φ : ℤ[x] → ℤ, f ↦ f(3) turun ke ℤ[x]/⟨x² − 9⟩.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas turunnya peta sebagai fungsi yang terdefinisi baik; sifat homomorfisme dan keunikan dibahas di Bab 10D.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar formal sifat semesta gelanggang hasil bagi dan Teorema Isomorfisme Pertama–Ketiga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>D. Pelestarian operasi dan keunikan peta faktor</h3></summary>
  <p><strong>Catatan:</strong> Begitu syarat I ⊆ ker(φ) terpenuhi, peta faktor φ̄ otomatis menjadi satu-satunya homomorfisme yang memenuhi φ̄ ∘ π = φ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan φ̄ adalah homomorfisme gelanggang dan bersifat tunggal (unik).</p>
  <h4>Poin bahasan</h4><p>Sifat homomorfisme φ̄ langsung turun dari φ melalui wakil: φ̄((a + I) + (b + I)) = φ(a + b) = φ(a) + φ(b) = φ̄(a + I) + φ̄(b + I), dan hal serupa untuk perkalian. Keunikan terjamin karena π surjektif: setiap homomorfisme g : R/I → S yang memenuhi g(π(r)) = φ(r) wajib memenuhi g(r + I) = φ(r) = φ̄(r + I).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I ⊆ ker(φ), terdapat tepat satu homomorfisme gelanggang φ̄ : R/I → S sehingga φ̄ ∘ π = φ, yakni φ̄(r + I) = φ(r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi I ⊆ ker(φ), definisikan φ̄(r + I) = φ(r), periksa kedua aksioma homomorfisme memakai wakil, dan tunjukkan ketunggalan lewat g(r + I) = g(π(r)) = φ(r).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk φ : ℤ → ℤ/3ℤ dengan φ(k) = [k]₃ dan I = 12ℤ ⊆ 3ℤ = ker(φ), peta faktor tunggal φ̄ : ℤ/12ℤ → ℤ/3ℤ diberikan oleh φ̄([k]₁₂) = [k]₃. Pada [5]₁₂ dan [7]₁₂, φ̄([5]₁₂·[7]₁₂) = φ̄([35]₁₂) = [2]₃ = [2]₃·[1]₃ = φ̄([5]₁₂)φ̄([7]₁₂). Verifikasi: sebarang g dengan g([k]₁₂) = g(π(k)) = φ(k) harus sama dengan φ̄. Latihan: Tuliskan peta faktor tunggal dari ev₂ : ℚ[x] → ℚ yang turun ke ℚ[x]/⟨(x − 2)²⟩.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas kapan φ̄ menjadi injektif atau isomorfisme (dibahas di Bab 10E dan Bab 11).</p>
  <h4>Keterkaitan</h4><p>Memberikan sifat semesta hasil bagi yang dipakai berulang pada Teorema Isomorfisme. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>E. Kapan peta faktor bersifat injektif</h3></summary>
  <p><strong>Catatan:</strong> Peta faktor φ̄ : R/I → S bersifat injektif jika dan hanya jika I sama persis dengan ker(φ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kernel dari peta faktor ker(φ̄) = ker(φ)/I dan menguji syarat injektifnya.</p>
  <h4>Poin bahasan</h4><p>Suatu koset r + I dipetakan ke 0_S oleh φ̄ jika dan hanya jika φ(r) = 0_S, yakni r ∈ ker(φ). Dengan demikian, ker(φ̄) = {r + I : r ∈ ker(φ)} = ker(φ)/I. Berdasarkan Bab 2D, φ̄ injektif tepat ketika ker(φ̄) hanya berisi kelas nol I, yang berarti ker(φ) ⊆ I, sehingga ker(φ) = I.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I ⊆ ker(φ), maka ker(φ̄) = ker(φ)/I, sehingga φ̄ injektif jika dan hanya jika I = ker(φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan I dengan ker(φ). Jika I ⊊ ker(φ), pilih unsur r ∈ ker(φ) \ I sehingga r + I ≠ I menjadi unsur tak nol di ker(φ̄).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tinjau φ : ℤ → ℤ/6ℤ dengan ker(φ) = 6ℤ. Jika I = 12ℤ ⊊ 6ℤ, peta faktor φ̄ : ℤ/12ℤ → ℤ/6ℤ memiliki kernel ker(φ̄) = {[0]₁₂, [6]₁₂} ≠ {[0]₁₂}, sehingga tidak injektif. Sebaliknya, jika I = 6ℤ = ker(φ), maka ker(φ̄) = {[0]₆} sehingga φ̄ injektif. Verifikasi: untuk I = 12ℤ, φ̄([6]₁₂) = [6]₆ = [0]₆ padahal [6]₁₂ ≠ [0]₁₂. Latihan: Tentukan kernel peta faktor φ̄ : ℚ[x]/⟨x² − 1⟩ → ℚ dari φ(f) = f(1).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada ke-injektif-an; pencapaian bijeksi ke citra dirangkum dalam Teorema Isomorfisme Pertama (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah akhir persiapan sebelum menyatakan Teorema Isomorfisme Pertama secara utuh. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Teorema Isomorfisme Pertama</h2></summary>
  <p><strong>Catatan:</strong> Setiap homomorfisme gelanggang memfaktor melalui hasil bagi terhadap kernelnya menjadi suatu isomorfisme ke citranya.</p>
  <details>
  <summary><h3>A. Merumuskan domain hasil bagi dan citra</h3></summary>
  <p><strong>Catatan:</strong> Target isomorfisme pada Teorema Isomorfisme Pertama adalah im(φ), bukan seluruh kodomain S kecuali φ surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan Teorema Isomorfisme Pertama dan mengidentifikasi domain hasil bagi serta citra dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap homomorfisme gelanggang φ : R → S, kernel K = ker(φ) adalah ideal dua sisi di R dan im(φ) adalah subgelanggang di S. Dengan membagi R oleh K, seluruh serat yang memetakan ke unsur sama diruntuhkan menjadi satu titik. Akibatnya R/ker(φ) ≅ im(φ).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika φ : R → S homomorfisme gelanggang, maka R/ker(φ) ≅ im(φ) melalui φ̄(r + ker(φ)) = φ(r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan rumus φ, hitung ker(φ) dan im(φ) secara terpisah, pastikan apakah φ surjektif (im(φ) = S), lalu tulis kesimpulan isomorfisme.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tinjau φ : ℤ[x] → ℤ[i] dengan φ(f(x)) = f(i). Peta ini surjektif karena setiap a + bi = φ(a + bx), dan ker(φ) = ⟨x² + 1⟩ karena polinomial bulat bernilai nol di i tepat merupakan kelipatan x² + 1. Dengan Teorema Isomorfisme Pertama, ℤ[x]/⟨x² + 1⟩ ≅ ℤ[i]. Verifikasi: φ(x² + 1) = i² + 1 = 0, dan sebarang f ∈ ker(φ) dibagi x² + 1 di ℤ[x] bersisa r₀ + r₁x dengan r₀ + r₁i = 0 ⇒ r₀ = r₁ = 0. Latihan: Gunakan Teorema Isomorfisme Pertama pada φ : ℚ[x] → ℝ, f ↦ f(√2) untuk mengidentifikasi hasil baginya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Teorema Isomorfisme Kedua dan Ketiga (dibahas di Bab 15 dan Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan sifat kernel (Bab 2), citra (Bab 3A), dan peta faktor (Bab 10) menjadi satu teorema utama. Sumber: Judson (2024), §16.3; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>B. Kebebasan wakil pada peta isomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Peta φ̄(r + ker(φ)) = φ(r) tidak bergantung pada wakil karena dua wakil berada pada selisih di kernel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kebebasan wakil dari φ̄ sebagai langkah wajib sebelum membuktikan sifat bijektif.</p>
  <h4>Poin bahasan</h4><p>Misalkan r₁ + ker(φ) = r₂ + ker(φ). Maka r₁ − r₂ ∈ ker(φ), yang berarti φ(r₁ − r₂) = 0_S. Karena φ melestarikan pengurangan, diperoleh φ(r₁) = φ(r₂), sehingga φ̄(r₁ + ker(φ)) = φ̄(r₂ + ker(φ)).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk r₁ − r₂ ∈ ker(φ), berlaku φ(r₁) = φ(r₂) sehingga φ̄ : R/ker(φ) → im(φ) terdefinisi baik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua wakil berbeda dalam koset yang sama di R/ker(φ), hitung selisihnya, buktikan selisihnya dipetakan ke nol oleh φ, lalu simpulkan kedua nilai citranya sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada φ : ℝ[x] → ℂ dengan φ(f) = f(i) dan ker(φ) = ⟨x² + 1⟩, ambil dua wakil x² + 2x + 3 dan 2x + 2. Selisihnya x² + 1 ∈ ker(φ). Evaluasi di i memberi φ(x² + 2x + 3) = −1 + 2i + 3 = 2 + 2i, dan φ(2x + 2) = 2i + 2. Verifikasi: kedua wakil memberi hasil sama persis di ℂ. Latihan: Verifikasi kebebasan wakil untuk φ̄ : ℤ/15ℤ → ℤ/5ℤ pada wakil 17 dan 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya memverifikasi status fungsi terdefinisi baik; sifat homomorfisme dan bijeksi dibahas di Bab 11C–11D.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung Bab 10C untuk kasus I = ker(φ). Sumber: Gallian (ed. 10, 2021), Bab 15; Dummit &amp; Foote (ed. 3, 2004), §7.3.</p>
  </details>
  <details>
  <summary><h3>C. Dua operasi dijaga oleh peta kelas</h3></summary>
  <p><strong>Catatan:</strong> Peta φ̄ mempertahankan penjumlahan dan perkalian sekaligus sehingga merupakan homomorfisme gelanggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan φ̄ melestarikan kedua operasi menggunakan definisi operasi pada R/ker(φ).</p>
  <h4>Poin bahasan</h4><p>Jika K = ker(φ), maka φ̄((a + K) + (b + K)) = φ̄((a + b) + K) = φ(a + b) = φ(a) + φ(b) = φ̄(a + K) + φ̄(b + K). Dengan cara yang sama untuk perkalian, φ̄((a + K)(b + K)) = φ̄(ab + K) = φ(ab) = φ(a)φ(b) = φ̄(a + K)φ̄(b + K).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta φ̄ : R/ker(φ) → im(φ) memenuhi φ̄(x + y) = φ̄(x) + φ̄(y) dan φ̄(xy) = φ̄(x)φ̄(y) untuk semua x, y ∈ R/ker(φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi operasi di dalam domain hasil bagi, terapkan φ̄, pecah dengan sifat homomorfisme φ, lalu kembalikan ke φ̄.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada φ̄ : ℝ[x]/⟨x² + 1⟩ → ℂ, uji perkalian [x + 1]·[x − 2]. Di hasil bagi, (x + 1)(x − 2) = x² − x − 2 ≡ −x − 3 (mod x² + 1), sehingga φ̄([x + 1][x − 2]) = −i − 3. Di sisi lain, φ̄([x + 1])·φ̄([x − 2]) = (i + 1)(i − 2) = i² − i − 2 = −3 − i. Verifikasi: kedua sisi sama dengan −3 − i. Latihan: Periksa pelestarian perkalian untuk φ̄ : ℤ/8ℤ → ℤ/4ℤ pada pasangan [3]₈ dan [5]₈.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelestarian satuan tambahan secara terpisah kecuali saat R bersatuan dan φ surjektif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bagian homomorfisme sebelum pembuktian bijeksi pada Bab 11D. Sumber: Gallian (ed. 10, 2021), Bab 15; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>D. Bijeksi ke citra</h3></summary>
  <p><strong>Catatan:</strong> Dengan membatasi kodomain ke im(φ) dan membagi oleh ker(φ), peta faktor φ̄ menjadi injektif sekaligus surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat injektif dan surjektif dari φ̄ : R/ker(φ) → im(φ).</p>
  <h4>Poin bahasan</h4><p>Ke-injektif-an diperoleh dari ker(φ̄) = {r + K : φ(r) = 0_S} = {0 + K} karena φ(r) = 0_S berarti r ∈ K. Ke-surjektif-an langsung berlaku sebab setiap unsur y ∈ im(φ) berbentuk y = φ(r) untuk suatu r ∈ R, sehingga y = φ̄(r + K). Kombinasi keduanya memberi bijeksi homomorfisme, yaitu isomorfisme.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta φ̄ : R/ker(φ) → im(φ) memiliki ker(φ̄) = {0_{R/K}} (injektif) dan im(φ̄) = im(φ) (surjektif), sehingga φ̄ isomorfisme gelanggang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan φ̄(r + K) = 0_S ⇒ r ∈ K ⇒ r + K = K untuk injektif, dan untuk sebarang φ(r) ∈ im(φ) tunjuk r + K sebagai prapetanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tinjau φ : ℤ → ℤ₂ × ℤ₃ dengan φ(k) = ([k]₂, [k]₃). Kernelnya ker(φ) = 2ℤ ∩ 3ℤ = 6ℤ. Citranya adalah seluruh ℤ₂ × ℤ₃ karena pasangan ([0]₂, [0]₃), ([1]₂, [1]₃), ([0]₂, [2]₃), ([1]₂, [0]₃), ([0]₂, [1]₃), ([1]₂, [2]₃) tercapai oleh k = 0, 1, 2, 3, 4, 5. Maka φ̄ : ℤ/6ℤ → ℤ₂ × ℤ₃ adalah isomorfisme. Verifikasi: |ℤ/6ℤ| = 6 = 2·3 = |ℤ₂ × ℤ₃|. Latihan: Buktikan bahwa ψ : ℂ → M₂(ℝ), a + bi ↦ [[a, −b], [b, a]] adalah isomorfisme ke citranya.</p>
  <h4>Batas Cakupan</h4><p>Isomorfisme hasil bagi ke produk untuk modulus koprimal umum dibahas pada Teorema Sisa Cina (Bab 19).</p>
  <h4>Keterkaitan</h4><p>Menutup pembuktian utuh Teorema Isomorfisme Pertama sebelum diterapkan ke kasus matriks dan polinomial. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>E. Hasil bagi matriks segitiga menjadi matriks diagonal</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan entri di atas diagonal pada matriks segitiga atas melalui hasil bagi memberi gelanggang matriks diagonal yang komutatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Teorema Isomorfisme Pertama pada gelanggang matriks segitiga atas T₂(ℚ).</p>
  <h4>Poin bahasan</h4><p>Dalam T₂(ℚ) = {[[a, c], [0, d]] : a, c, d ∈ ℚ}, entri c tidak memengaruhi entri diagonal hasil kali karena [[a₁, c₁], [0, d₁]][[a₂, c₂], [0, d₂]] = [[a₁a₂, a₁c₂ + c₁d₂], [0, d₁d₂]]. Oleh karena itu, peta φ([[a, c], [0, d]]) = (a, d) ke ℚ × ℚ adalah homomorfisme surjektif dengan kernel ideal matriks segitiga atas sejati N = {[[0, c], [0, 0]]}.</p>
  <h4>Definisi &amp; notasi</h4><p>T₂(ℚ) / N ≅ ℚ × ℚ, dengan N = {[[0, c], [0, 0]] : c ∈ ℚ} = ker(φ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan φ : T₂(ℚ) → ℚ × ℚ dengan mengambil entri diagonal, buktikan φ homomorfisme surjektif, tentukan ker(φ) = N, lalu terapkan Teorema Isomorfisme Pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk A = [[2, 7], [0, 5]] dan B = [[−1, 4], [0, 3]], hasil kali AB = [[−2, 29], [0, 15]]. Di sisi lain, φ(A) = (2, 5) dan φ(B) = (−1, 3), sehingga φ(A)φ(B) = (−2, 15) = φ(AB). Kernel φ adalah matriks dengan a = 0 dan d = 0, tepat sama dengan N. Verifikasi: φ([[2, 7], [0, 5]] − [[2, 0], [0, 5]]) = φ([[0, 7], [0, 0]]) = (0, 0). Latihan: Generalisasikan hasil bagi T₃(ℚ)/N₃ ke ℚ × ℚ × ℚ.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas matriks segitiga atas 2×2; struktur umum ideal radikal Jacobson berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi nonkomutatif utama dari Teorema Isomorfisme Pertama dan Bab 9D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Evaluasi polinomial dan kernel linear</h2></summary>
  <p><strong>Catatan:</strong> Evaluasi di satu titik menurunkan gelanggang polinomial ke koefisiennya dengan kernel utama linear, sedangkan evaluasi di dua titik berbeda membelahnya menjadi produk langsung.</p>
  <details>
  <summary><h3>A. Evaluasi ke gelanggang koefisien</h3></summary>
  <p><strong>Catatan:</strong> Substitusi variabel x oleh konstanta c ∈ R pada gelanggang komutatif bersatuan adalah homomorfisme gelanggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan peta evaluasi ev_c : R[x] → R adalah homomorfisme surjektif.</p>
  <h4>Poin bahasan</h4><p>Untuk sebarang polinomial f(x) = ∑ aₖxᵏ dan g(x) = ∑ bₖxᵏ, sifat komutatif dan distributif di R menjamin (f + g)(c) = f(c) + g(c) dan (fg)(c) = f(c)g(c). Peta ini selalu surjektif karena setiap r ∈ R adalah bayangan dari polinomial konstanta r. Sifat komutatif R sangat penting agar c dapat bertukar tempat dengan koefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gelanggang komutatif bersatuan R dan c ∈ R, peta ev_c : R[x] → R dengan ev_c(f) = f(c) adalah homomorfisme bersatuan yang surjektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f(c) dengan substitusi langsung, lalu periksa bahwa ev_c(1) = 1 dan setiap unsur r ∈ R dicapai oleh polinomial konstanta r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ev_{−2} : ℚ[x] → ℚ, hitung ev_{−2}(x³ + 3x + 1) = (−2)³ + 3(−2) + 1 = −8 − 6 + 1 = −13. Untuk f = x + 1 dan g = x² − 2, diperoleh ev_{−2}(fg) = ev_{−2}(x³ + x² − 2x − 2) = −8 + 4 + 4 − 2 = −2, sama dengan f(−2)g(−2) = (−1)(2) = −2. Verifikasi: (−1)·2 = −2. Latihan: Periksa apakah ev_c : M₂(ℚ)[x] → M₂(ℚ) tetap homomorfisme jika C bukan matriks pusat.</p>
  <h4>Batas Cakupan</h4><p>Asumsi R komutatif diperlukan; pada koefisien tak komutatif evaluasi di C tidak selalu homomorfisme.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama untuk menghitung hasil bagi polinomial oleh faktor linear pada subbab berikutnya. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §17.1.</p>
  </details>
  <details>
  <summary><h3>B. Kernel evaluasi satu titik</h3></summary>
  <p><strong>Catatan:</strong> Polinomial yang hilang di c tepat adalah kelipatan x − c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ker(ev_c) = ⟨x − c⟩ pada F[x] atas medan F menggunakan Teorema Sisa.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan algoritma pembagian di F[x], setiap f(x) dapat ditulis f(x) = q(x)(x − c) + r dengan r ∈ F adalah konstanta. Substitusi x = c memberi f(c) = r. Akibatnya, f ∈ ker(ev_c) jika dan hanya jika r = 0, yakni x − c membagi f(x).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk medan F dan c ∈ F, kernel peta evaluasi ev_c : F[x] → F adalah ker(ev_c) = ⟨x − c⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah f ∈ ker(ev_c), hitung f(c). Jika f(c) = 0, faktorkan x − c keluar dari f(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ev₅ : ℚ[x] → ℚ, polinomial f(x) = x² − 25 memenuhi f(5) = 0 dan x² − 25 = (x + 5)(x − 5) ∈ ⟨x − 5⟩. Sebaliknya, g(x) = x² − 20 memberi g(5) = 5 ≠ 0, sehingga g(x) = (x + 5)(x − 5) + 5 ∉ ker(ev₅). Verifikasi: sisa pembagian x² − 20 oleh x − 5 adalah 5. Latihan: Tentukan sisa pembagian x⁴ − 3x + 2 oleh x − 2 dan periksa keanggotaannya dalam ker(ev₂).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pula pada R[x] atas gelanggang komutatif bersatuan R karena x − c monik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penerapan Teorema Isomorfisme Pertama pada Bab 12C. Sumber: Judson (2024), §17.1; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Hasil bagi evaluasi menjadi medan</h3></summary>
  <p><strong>Catatan:</strong> Membagi F[x] oleh ideal linear ⟨x − c⟩ selalu menghasilkan gelanggang yang isomorfik dengan medan F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan F[x]/⟨x − c⟩ ≅ F dan menggunakannya untuk menyederhanakan perhitungan kelas polinomial.</p>
  <h4>Poin bahasan</h4><p>Karena ev_c : F[x] → F surjektif dan ker(ev_c) = ⟨x − c⟩, Teorema Isomorfisme Pertama langsung menyatakan F[x]/⟨x − c⟩ ≅ F. Setiap kelas polinomial [f(x)] dalam hasil bagi cukup diwakili oleh satu konstanta tunggal f(c) ∈ F. Oleh karena F adalah medan, hasil bagi oleh ideal linear otomatis menjadi medan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap medan F dan c ∈ F, berlaku F[x]/⟨x − c⟩ ≅ F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Teorema Isomorfisme Pertama pada ev_c, lalu identifikasi setiap kelas [f(x)] dengan konstanta f(c).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℚ[x]/⟨x − 5⟩, hitung invers dari kelas [x² − 21]. Karena ev₅(x² − 21) = 25 − 21 = 4, kelasnya sama dengan [4], dan inversnya adalah [1/4]. Verifikasi: (x² − 21)·(1/4) − 1 = (x² − 25)/4 = ((x + 5)/4)(x − 5) ∈ ⟨x − 5⟩. Latihan: Sederhanakan [(2x − 1)³ + 5] di ℝ[x]/⟨x − 1⟩ dan nyatakan isomorfismenya dengan ℝ.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pembagi berderajat satu; pembagi kuadratik dan lebih tinggi dikaji pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh paling sederhana dari ideal maksimal pada gelanggang polinomial. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §17.1.</p>
  </details>
  <details>
  <summary><h3>D. Dua titik berbeda dan kernel irisan</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi serentak pada dua titik berbeda c₁ ≠ c₂ menguraikan F[x]/⟨(x − c₁)(x − c₂)⟩ menjadi produk langsung F × F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kernel serta citra peta evaluasi dua titik Φ(f) = (f(c₁), f(c₂)) ketika c₁ ≠ c₂.</p>
  <h4>Poin bahasan</h4><p>Polinomial f ∈ ker(Φ) harus memenuhi f(c₁) = 0 dan f(c₂) = 0 sekaligus, sehingga f ∈ ⟨x − c₁⟩ ∩ ⟨x − c₂⟩. Karena c₁ ≠ c₂, faktor x − c₁ dan x − c₂ koprimal, sehingga irisannya adalah ⟨(x − c₁)(x − c₂)⟩. Peta Φ surjektif melalui interpolasi linear Lagrange: pasangan (a, b) dicapai oleh a·(x − c₂)/(c₁ − c₂) + b·(x − c₁)/(c₂ − c₁).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk c₁ ≠ c₂ di medan F, peta Φ : F[x] → F × F dengan Φ(f) = (f(c₁), f(c₂)) surjektif dan ker(Φ) = ⟨(x − c₁)(x − c₂)⟩, sehingga F[x]/⟨(x − c₁)(x − c₂)⟩ ≅ F × F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ker(Φ) sebagai irisan dua ideal linear, bangun polinomial linear penentu nilai (a, b), lalu terapkan Teorema Isomorfisme Pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ℚ[x] dengan c₁ = 1 dan c₂ = −1, Φ(f) = (f(1), f(−1)) memiliki kernel ⟨(x − 1)(x + 1)⟩ = ⟨x² − 1⟩. Untuk target (5, −1), pilih polinomial linear f(x) = 3x + 2, yang memenuhi f(1) = 5 dan f(−1) = −1. Jadi ℚ[x]/⟨x² − 1⟩ ≅ ℚ × ℚ. Verifikasi: Φ(x − 1) = (0, −2) dan Φ(x + 1) = (2, 0), hasil kalinya (0, 0) = Φ(x² − 1). Latihan: Tentukan polinomial berderajat ≤ 1 yang dipetakan ke (4, 7) oleh Φ(f) = (f(0), f(3)).</p>
  <h4>Batas Cakupan</h4><p>Syarat c₁ ≠ c₂ mutlak agar pembagi c₁ − c₂ ≠ 0; kasus berimpit dibahas pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Memberikan pratinjau konkret Teorema Sisa Cina (Bab 19) pada gelanggang polinomial. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.6; Judson (2024), §17.1.</p>
  </details>
  <details>
  <summary><h3>E. Ketika dua titik evaluasi berimpit</h3></summary>
  <p><strong>Catatan:</strong> Apabila dua titik evaluasi berimpit (c₁ = c₂), hasil baginya memuat unsur nilpoten dan tidak isomorfik dengan F × F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan struktur F[x]/⟨(x − c)²⟩ dari F × F menggunakan unsur nilpoten.</p>
  <h4>Poin bahasan</h4><p>Jika c₁ = c₂ = c, polinomial x − c bukan lagi nol di dua titik terpisah, melainkan memiliki akar ganda di c. Dalam F[x]/⟨(x − c)²⟩, kelas [x − c] tidak nol (berderajat 1 &lt; 2), namun kuadratnya [(x − c)²] = [0]. Sebaliknya, dalam F × F tidak ada unsur tak nol yang kuadratnya nol, sehingga kedua gelanggang tersebut tidak mungkin isomorfik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap c ∈ F, F[x]/⟨(x − c)²⟩ memuat unsur nilpoten tak nol [x − c] dengan [x − c]² = 0, sehingga F[x]/⟨(x − c)²⟩ ≇ F × F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah atau keberadaan unsur nilpoten tak nol: tampilkan unsur tak nol α dengan α² = 0 di satu gelanggang dan buktikan tidak ada yang seperti itu di gelanggang lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bandingkan ℚ[x]/⟨x²⟩ dengan ℚ × ℚ. Dalam ℚ[x]/⟨x²⟩, unsur [x] ≠ [0] tetapi [x]² = [x²] = [0]. Dalam ℚ × ℚ, jika (a, b)² = (0, 0), maka a² = 0 dan b² = 0 di ℚ sehingga a = 0 dan b = 0. Jadi kedua gelanggang tidak isomorfik. Verifikasi: pada ℚ[x]/⟨x²⟩, setiap unsur berbentuk a + bε dengan ε² = 0 (bilangan dual). Latihan: Tentukan semua unsur nilpoten pada ℝ[x]/⟨(x − 2)²⟩.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji gelanggang jet derajat lebih tinggi ⟨(x − c)ⁿ⟩ secara umum.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis modulus kuadratik dan unsur nilpoten pada Bab 13E dan Bab 19E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §17.1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Hasil bagi polinomial dan contoh struktural</h2></summary>
  <p><strong>Catatan:</strong> Gelanggang hasil bagi F[x]/⟨p(x)⟩ diwakili secara unik oleh polinomial berderajat lebih kecil dari derajat p(x), dan sifat strukturnya ditentukan oleh pemfaktoran p(x).</p>
  <details>
  <summary><h3>A. Wakil berderajat terbatas</h3></summary>
  <p><strong>Catatan:</strong> Setiap kelas dalam F[x]/⟨p(x)⟩ memiliki tepat satu wakil berderajat lebih kecil dari deg(p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan wakil kanonik suatu kelas di F[x]/⟨p(x)⟩ menggunakan algoritma pembagian polinomial.</p>
  <h4>Poin bahasan</h4><p>Jika deg(p) = n ≥ 1, algoritma pembagian di F[x] membagi setiap f(x) menjadi f(x) = q(x)p(x) + r(x) dengan r(x) = 0 atau deg(r) &lt; n. Oleh karena f(x) − r(x) ∈ ⟨p(x)⟩, berlaku [f(x)] = [r(x)]. Ketunggalan r(x) dijamin karena selisih dua wakil berderajat &lt; n akan berderajat &lt; n dan sekaligus kelipatan p(x), sehingga harus nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam F[x]/⟨p(x)⟩ dengan deg(p) = n ≥ 1, setiap kelas ditulis secara tunggal sebagai [a₀ + a₁x + … + a_{n−1}x^{n−1}] dengan aᵢ ∈ F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi f(x) dengan p(x) memakai pembagian bersusun (atau substitusi pangkat tertinggi) sampai tersisa polinomial berderajat kurang dari n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℚ[x]/⟨x³ − 2⟩, tentukan wakil kanonik dari f(x) = x⁴ + 3x³ − x + 5. Pembagian memberi x⁴ + 3x³ − x + 5 = (x + 3)(x³ − 2) + (x + 11). Karena derajat x + 11 adalah 1 &lt; 3, wakil tunggalnya adalah x + 11. Verifikasi: substitusi x³ = 2 pada x·x³ + 3x³ − x + 5 menghasilkan 2x + 6 − x + 5 = x + 11. Latihan: Tentukan wakil kanonik dari x⁴ + x² + 1 dalam 𝔽₂[x]/⟨x³ + x + 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku apabila pembagi p(x) berkoefisien utama satuan (selalu benar atas medan F).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan ukuran hasil bagi berhingga dan aritmetika kelas pada subbab berikutnya. Sumber: Judson (2024), §17.1; Dummit &amp; Foote (ed. 3, 2004), §9.1.</p>
  </details>
  <details>
  <summary><h3>B. Relasi modulus untuk perkalian</h3></summary>
  <p><strong>Catatan:</strong> Perkalian kelas polinomial disederhanakan dengan mengganti pangkat tertinggi p(x) menggunakan suku-suku berderajat lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hasil kali di F[x]/⟨p(x)⟩ secara efisien melalui aturan reduksi modulus.</p>
  <h4>Poin bahasan</h4><p>Alih-alih membagi ulang seluruh hasil kali secara penuh setiap kali, relasi p(x) ≡ 0 (mod ⟨p(x)⟩) memungkinkan pangkat xⁿ diganti langsung oleh kombinasi pangkat lebih rendah. Pada karakteristik 2 seperti 𝔽₂, tanda tambah dan kurang identik sehingga koefisien cukup direduksi modulo 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p(x) = xⁿ + c_{n−1}x^{n−1} + … + c₀, maka dalam F[x]/⟨p(x)⟩ berlaku [xⁿ] = [−c_{n−1}x^{n−1} − … − c₀].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan dua wakil kanonik seperti biasa, lalu ganti setiap kemunculan xⁿ, x^{n+1}, … dengan padanan berderajat &lt; n secara berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam 𝔽₂[x]/⟨x³ + x + 1⟩, relasi modulusnya adalah x³ ≡ x + 1 (karena −1 ≡ 1 di 𝔽₂). Hitung [x² + 1]·[x + 1] = [x³ + x² + x + 1]. Ganti x³ dengan x + 1 sehingga diperoleh [(x + 1) + x² + x + 1] = [x² + 2x + 2] = [x²]. Verifikasi: (x² + 1)(x + 1) − x² = x³ + x + 1 ∈ ⟨x³ + x + 1⟩. Latihan: Hitung [x² + x]·[x² + 1] dalam 𝔽₂[x]/⟨x³ + x + 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aritmetika perkalian kelas; pencarian invers kelas dibahas pada Bab 13F.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pembangunan tabel perkalian dan pengujian pembagi nol di Bab 13C–13E. Sumber: Judson (2024), §17.1; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung ukuran hasil bagi berhingga</h3></summary>
  <p><strong>Catatan:</strong> Apabila medan koefisien F berhingga dengan q unsur dan deg(p) = n, hasil bagi F[x]/⟨p(x)⟩ memiliki tepat qⁿ unsur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kardinalitas 𝔽_p[x]/⟨p(x)⟩ dari banyaknya koefisien bebas pada wakil kanonik.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan Bab 13A, setiap kelas di 𝔽_p[x]/⟨p(x)⟩ berkorespondensi satu-satu dengan polinomial a₀ + a₁x + … + a_{n−1}x^{n−1}. Masing-masing dari n koefisien dapat dipilih secara bebas dari p unsur di 𝔽_p. Dengan kaidah perkalian kombinatorika, total kelas yang terbentuk tepat pⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk medan berhingga 𝔽_q dengan |𝔽_q| = q dan p(x) ∈ 𝔽_q[x] berderajat n ≥ 1, berlaku |𝔽_q[x]/⟨p(x)⟩| = qⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi ukuran medan dasar q dan derajat pembagi n, lalu hitung qⁿ serta daftar bentuk umum wakil kanoniknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada 𝔽₃[x]/⟨x² + 1⟩, ukuran medan koefisiennya q = 3 dan derajat pembaginya n = 2. Oleh karena itu, banyaknya unsur dalam hasil bagi adalah 3² = 9, yaitu {a₀ + a₁x : a₀, a₁ ∈ {0, 1, 2}}. Verifikasi: tiga pilihan untuk a₀ dan tiga pilihan untuk a₁ memberi 3 × 3 = 9 wakil berbeda. Latihan: Tentukan ukuran 𝔽₅[x]/⟨x³ + 2x + 1⟩ dan 𝔽₂[x]/⟨x⁴ + x + 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Penentuan apakah hasil bagi berhingga tersebut merupakan medan bergantung pada ketaktereduksian p(x) (Bab 13G).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori hasil bagi polinomial dengan konstruksi medan berhingga berukuran pⁿ. Sumber: Gallian (ed. 10, 2021), Bab 16; Dummit &amp; Foote (ed. 3, 2004), §9.1.</p>
  </details>
  <details>
  <summary><h3>D. Modulus tereduksi menghasilkan pembagi nol</h3></summary>
  <p><strong>Catatan:</strong> Jika p(x) = g(x)h(x) tereduksi menjadi dua faktor tak konstan, kelas [g(x)] dan [h(x)] otomatis menjadi pembagi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa F[x]/⟨p(x)⟩ bukan daerah integral apabila p(x) tereduksi atas F.</p>
  <h4>Poin bahasan</h4><p>Misalkan p(x) = g(x)h(x) dengan 1 ≤ deg(g), deg(h) &lt; deg(p). Karena derajat g dan h lebih kecil dari deg(p), tidak satu pun dari keduanya yang merupakan kelipatan p(x), sehingga [g(x)] ≠ [0] dan [h(x)] ≠ [0]. Namun hasil kalinya [g(x)][h(x)] = [p(x)] = [0].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p(x) = g(x)h(x) di F[x] dengan 0 &lt; deg(g), deg(h) &lt; deg(p), maka [g(x)] ≠ [0] dan [h(x)] ≠ [0] memenuhi [g(x)][h(x)] = [0] di F[x]/⟨p(x)⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan p(x) menjadi dua faktor berderajat lebih kecil di F[x], pastikan derajat masing-masing positif, lalu tunjukkan produknya nol di hasil bagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℚ[x]/⟨x² − 4⟩, polinomial p(x) = x² − 4 tereduksi menjadi (x − 2)(x + 2). Karena deg(x − 2) = 1 &lt; 2 dan deg(x + 2) = 1 &lt; 2, kelas [x − 2] ≠ [0] dan [x + 2] ≠ [0], tetapi [x − 2][x + 2] = [x² − 4] = [0]. Verifikasi: kedua kelas ini adalah pembagi nol sehingga ℚ[x]/⟨x² − 4⟩ bukan daerah integral maupun medan. Latihan: Temukan pasangan pembagi nol dalam 𝔽₃[x]/⟨x² − 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma pemfaktoran polinomial atas medan berhingga.</p>
  <h4>Keterkaitan</h4><p>Menjadi separuh bukti dari kriteria medan pada Bab 13G. Sumber: Judson (2024), §17.1; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Modulus kuadrat dan unsur nilpoten</h3></summary>
  <p><strong>Catatan:</strong> Apabila pembagi memiliki faktor kuadrat berulang q(x)², hasil baginya memuat unsur nilpoten tak nol [q(x)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi unsur nilpoten pada hasil bagi bermodulus kuadrat dan membedakannya dari hasil bagi berfaktor berbeda.</p>
  <h4>Poin bahasan</h4><p>Misalkan p(x) = q(x)²·r(x) dengan deg(q) ≥ 1. Maka f(x) = q(x)·r(x) memiliki derajat &lt; deg(p) sehingga [f(x)] ≠ [0], namun f(x)² = p(x)·r(x) ∈ ⟨p(x)⟩ menyebabkan [f(x)]² = [0]. Keberadaan unsur nilpoten tak nol menjadi penghalang mutlak bagi status daerah integral maupun produk medan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam F[x]/⟨q(x)²⟩ dengan deg(q) ≥ 1, kelas [q(x)] ≠ [0] bersifat nilpoten karena [q(x)]² = [0].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah p(x) memiliki faktor berulang q(x)²; jika ya, ambil kelas wakil berderajat &lt; deg(p) yang pangkatnya menjadi kelipatan p(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℚ[x]/⟨(x − 1)²⟩, ambil unsur [x − 1]. Karena deg(x − 1) = 1 &lt; 2, jelas [x − 1] ≠ [0]. Namun [x − 1]² = [x² − 2x + 1] = [(x − 1)²] = [0]. Selain itu, hitung [x]² = [2x − 1] karena x² − (2x − 1) = (x − 1)². Verifikasi: di hasil bagi ini [x − 1] nilpoten berindeks 2. Latihan: Tunjukkan bahwa [x² + 1] adalah unsur nilpoten tak nol dalam ℝ[x]/⟨(x² + 1)²⟩.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada pangkat kuadrat sederhana; kasus rantai faktor berulang lebih tinggi mengikuti pola yang sama.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara struktural perbedaan faktor berulang dari Bab 12E dan menyiapkan Bab 17C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Judson (2024), §17.1.</p>
  </details>
  <details>
  <summary><h3>F. Lema kombinasi untuk invers kelas</h3></summary>
  <p><strong>Catatan:</strong> Jika p(x) tak tereduksi dan [f(x)] ≠ [0], identitas Bézout f(x)u(x) + p(x)v(x) = 1 langsung memberi invers [u(x)] = [f(x)]⁻¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung invers perkalian suatu kelas polinomial menggunakan algoritma Euklides diperluas.</p>
  <h4>Poin bahasan</h4><p>Karena F[x] memiliki algoritma pembagian, setiap dua polinomial f(x) dan p(x) yang koprimal memiliki kombinasi linear f(x)u(x) + p(x)v(x) = 1. Bila direduksi modulo ⟨p(x)⟩, suku p(x)v(x) lenyap dan tersisa [f(x)][u(x)] = [1]. Prosedur ini bersifat konstruktif dan selalu berhasil saat p(x) tak tereduksi dan p(x) ∤ f(x).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika fpb(f(x), p(x)) = 1 di F[x], terdapat u(x), v(x) ∈ F[x] sehingga f(x)u(x) + p(x)v(x) = 1, dan akibatnya [f(x)]⁻¹ = [u(x)] di F[x]/⟨p(x)⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan algoritma Euklides pada p(x) dan f(x) hingga sisa konstanta tak nol c, balikkan persamaannya untuk menyatakan 1 sebagai kombinasi f(x) dan p(x), lalu ambil koefisien f(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℚ[x]/⟨x² + x + 1⟩, cari invers dari [x + 2]. Bagi x² + x + 1 dengan x + 2: diperoleh x² + x + 1 = (x − 1)(x + 2) + 3. Susun ulang menjadi 3 = (x² + x + 1) − (x − 1)(x + 2), lalu bagi 3: 1 = (1/3)(x² + x + 1) + ((1 − x)/3)(x + 2). Jadi [x + 2]⁻¹ = [(1 − x)/3]. Verifikasi: (x + 2)(1 − x)/3 = (−x² − x + 2)/3 = (−(x² + x + 1) + 3)/3 ≡ 1 (mod x² + x + 1). Latihan: Hitung invers [x + 1] dalam 𝔽₂[x]/⟨x³ + x + 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji pencarian invers atas medan F; atas ℤ[x] algoritma pembagian tidak selalu bersisa konstanta.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti konstruktif untuk arah kecukupan pada kriteria medan Bab 13G. Sumber: Judson (2024), §17.1; Dummit &amp; Foote (ed. 3, 2004), §9.1.</p>
  </details>
  <details>
  <summary><h3>G. Kriteria medan dari ketaktereduksian</h3></summary>
  <p><strong>Catatan:</strong> Gelanggang hasil bagi F[x]/⟨p(x)⟩ adalah medan jika dan hanya jika p(x) tak tereduksi di F[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ekuivalensi antara ketaktereduksian p(x) dan status medan bagi F[x]/⟨p(x)⟩.</p>
  <h4>Poin bahasan</h4><p>Jika p(x) tereduksi, Bab 13D menjamin adanya pembagi nol sehingga hasil baginya bukan medan. Sebaliknya, jika p(x) tak tereduksi di F[x], maka untuk setiap wakil tak nol f(x) dengan deg(f) &lt; deg(p), pembagi bersama terbesarnya dengan p(x) harus 1; Bab 13F menjamin f(x) memiliki invers. Ketergantungan pada medan dasar F krusial karena polinomial tak tereduksi di ℚ dapat tereduksi di ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk medan F dan polinomial tak nol p(x) ∈ F[x], F[x]/⟨p(x)⟩ adalah medan jika dan hanya jika p(x) tak tereduksi atas F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah F[x]/⟨p(x)⟩ medan, periksa apakah p(x) dapat difaktorkan menjadi polinomial berderajat lebih kecil di F[x] (untuk derajat 2 atau 3, cukup periksa ada tidaknya akar di F).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Polinomial x² − 2 tidak memiliki akar di ℚ, sehingga tak tereduksi di ℚ[x] dan ℚ[x]/⟨x² − 2⟩ adalah medan (isomorfik ke ℚ(√2)). Sebaliknya, di ℝ[x], x² − 2 = (x − √2)(x + √2) tereduksi, sehingga ℝ[x]/⟨x² − 2⟩ bukan medan. Sementara itu, x² + 1 tak tereduksi di ℝ[x], sehingga ℝ[x]/⟨x² + 1⟩ ≅ ℂ adalah medan. Verifikasi: pada ℚ[x]/⟨x² − 2⟩, [x]⁻¹ = [x/2] karena x·(x/2) = x²/2 ≡ 1. Latihan: Tentukan mana di antara 𝔽₃[x]/⟨x² + 1⟩ dan 𝔽₃[x]/⟨x² + 2⟩ yang merupakan medan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas polinomial satu variabel atas medan; uji ketaktereduksian lanjutan seperti kriteria Eisenstein berada di buku selanjutnya.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh hasil Bab 13 sekaligus menjadi contoh konkret paling kaya untuk Bab 18D. Sumber: Judson (2024), §17.1; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Korespondensi substruktur melalui hasil bagi</h2></summary>
  <p><strong>Catatan:</strong> Terdapat bijeksi yang melestarikan inklusi antara ideal-ideal di R yang memuat I dan seluruh ideal di gelanggang hasil bagi R/I.</p>
  <details>
  <summary><h3>A. Mengangkat ideal dari hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Setiap ideal J̄ di dalam R/I dapat ditarik kembali melalui π⁻¹(J̄) menjadi ideal di R yang pasti memuat I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa prapeta π⁻¹(J̄) adalah ideal di R yang memuat I dan menghitungnya pada contoh konkret.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan Bab 3E, prapeta ideal J̄ ◁ R/I di bawah proyeksi alami π : R → R/I selalu membentuk ideal di R. Karena 0_{R/I} = I ∈ J̄, seluruh anggota I dipetakan ke nol hasil bagi sehingga I ⊆ π⁻¹(J̄). Secara konkret, π⁻¹(J̄) adalah gabungan semua koset yang menjadi anggota J̄.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk proyeksi alami π : R → R/I dan ideal J̄ ◁ R/I, himpunan π⁻¹(J̄) = {r ∈ R : r + I ∈ J̄} adalah ideal di R yang memenuhi I ⊆ π⁻¹(J̄).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan wakil-wakil anggota J̄ di R/I, lalu kumpulkan seluruh unsur R yang berada di dalam koset-koset tersebut (atau tentukan pembangkitnya di R bersama pembangkit I).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ/12ℤ, ambil ideal J̄ = {[0]₁₂, [6]₁₂}. Prapeta di bawah π : ℤ → ℤ/12ℤ adalah himpunan bilangan bulat yang kongruen dengan 0 atau 6 modulo 12, yakni 6ℤ. Jelas 12ℤ ⊆ 6ℤ ◁ ℤ. Verifikasi: π(6·3) = [18]₁₂ = [6]₁₂ ∈ J̄ dan π(12) = [0]₁₂ ∈ J̄. Latihan: Angkat ideal J̄ = ⟨[x + 1]⟩ dalam ℚ[x]/⟨x² − 1⟩ menjadi ideal di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arah penarikan dari hasil bagi ke domain; arah sebaliknya dibahas di Bab 14B.</p>
  <h4>Keterkaitan</h4><p>Menjadi separuh pertama dari Teorema Korespondensi (Teorema Isomorfisme Keempat). Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan ideal pemuat I</h3></summary>
  <p><strong>Catatan:</strong> Setiap ideal K di R yang memuat I dipetakan oleh proyeksi surjektif π menjadi ideal K/I di R/I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika I ⊆ K ◁ R, maka π(K) = K/I adalah ideal di R/I, dan menjelaskan perlunya syarat I ⊆ K.</p>
  <h4>Poin bahasan</h4><p>Karena proyeksi alami π : R → R/I bersifat surjektif, Bab 3D menjamin citra π(K) = {k + I : k ∈ K} = K/I adalah ideal di R/I. Syarat I ⊆ K penting agar tidak ada unsur di luar K yang berada di koset yang sama dengan anggota K, sehingga korespondensi tetap satu-satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I ⊆ K ◁ R, maka K/I = {k + I : k ∈ K} adalah ideal dua sisi dari R/I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menurunkan K ke R/I, pastikan terlebih dahulu I ⊆ K, lalu reduksi setiap pembangkit K modulo I untuk memperoleh pembangkit K/I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ dengan I = 18ℤ, ideal K = 6ℤ memenuhi 18ℤ ⊆ 6ℤ karena 6 membagi 18. Penurunannya ke ℤ/18ℤ adalah K/I = {[0]₁₈, [6]₁₈, [12]₁₈} = ⟨[6]₁₈⟩. Sebaliknya, ideal L = 4ℤ tidak memuat 18ℤ (karena 18 ∉ 4ℤ); jika tetap diproyeksikan, π(4ℤ) = ⟨[2]₁₈⟩ yang sama dengan proyeksi 2ℤ. Verifikasi: [2]₁₈ = [20]₁₈ ∈ π(4ℤ) sebab 20 ∈ 4ℤ. Latihan: Turunkan ideal K = ⟨x − 1⟩ ke hasil bagi ℚ[x]/⟨x² − 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada ideal yang memuat I; penurunan ideal yang tidak memuat I merusak ke-injektif-an korespondensi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan peta pengangkatan dan penurunan pada Bab 14C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Dua operasi saling invers</h3></summary>
  <p><strong>Catatan:</strong> Operasi penarikan J̄ ↦ π⁻¹(J̄) dan penurunan K ↦ K/I saling membatalkan secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan π(π⁻¹(J̄)) = J̄ dan π⁻¹(K/I) = K apabila I ⊆ K.</p>
  <h4>Poin bahasan</h4><p>Karena π surjektif, setiap peta selalu memenuhi π(π⁻¹(J̄)) = J̄. Untuk arah sebaliknya, setiap k ∈ K jelas memenuhi k + I ∈ K/I sehingga K ⊆ π⁻¹(K/I). Sebaliknya, jika r ∈ π⁻¹(K/I), maka r + I = k + I untuk suatu k ∈ K, sehingga r − k ∈ I ⊆ K, dan ketertutupan K memaksa r ∈ K.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bijeksi antara {K ◁ R : I ⊆ K} dan {J̄ ◁ R/I}, berlaku π(π⁻¹(J̄)) = J̄ dan π⁻¹(K/I) = K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa kesamaan pada contoh konkret, turunkan K ke K/I lalu kumpulkan kembali semua wakil di R; pastikan hasilnya kembali tepat sama dengan K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil R = ℤ, I = 15ℤ, dan K = 5ℤ ⊇ 15ℤ. Penurunan memberi K/I = {[0]₁₅, [5]₁₅, [10]₁₅}. Pengangkatan kembali π⁻¹(K/I) mengumpulkan semua bilangan bulat dengan sisa 0, 5, atau 10 modulo 15, yang tepat sama dengan 5ℤ = K. Verifikasi: sebarang x = 15q + 5 = 5(3q + 1) ∈ 5ℤ. Latihan: Verifikasi kedua arah invers untuk R = ℤ[x], I = ⟨4, x⟩, dan K = ⟨2, x⟩.</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan balikan untuk K menuntut syarat I ⊆ K; tanpa itu π⁻¹(π(K)) = K + I.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan Teorema Korespondensi Ideal sebelum menganalisis inklusi dan ideal maksimal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>D. Inklusi dan ideal maksimal di atas kernel</h3></summary>
  <p><strong>Catatan:</strong> Korespondensi hasil bagi mempertahankan urutan inklusi sehingga ideal maksimal yang memuat I berkorespondensi satu-satu dengan ideal maksimal di R/I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Teorema Korespondensi untuk mendaftar seluruh ideal dan ideal maksimal dari R/I.</p>
  <h4>Poin bahasan</h4><p>Untuk dua ideal K₁, K₂ ⊇ I, jelas K₁ ⊆ K₂ jika dan hanya jika K₁/I ⊆ K₂/I. Oleh karena sifat maksimal berarti tidak ada ideal sejati yang lebih besar di antaranya, ideal M pemuat I bersifat maksimal di R tepat ketika M/I bersifat maksimal di R/I. Sifat ini sangat berguna untuk membaca struktur ideal R/I langsung dari pembagi I di R.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk K₁, K₂ ◁ R pemuat I, berlaku K₁ ⊆ K₂ ⇔ K₁/I ⊆ K₂/I. Khususnya, M maksimal di R dengan I ⊆ M jika dan hanya jika M/I maksimal di R/I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari semua ideal atau ideal maksimal di R/I, cari seluruh ideal K di R yang memuat I (misalnya semua pembagi d | n untuk ℤ/nℤ), lalu proyeksikan ke R/I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tentukan seluruh ideal maksimal di ℤ/30ℤ. Ideal di ℤ yang memuat 30ℤ adalah dℤ dengan d | 30. Ideal maksimal di atas 30ℤ bersesuaian dengan pembagi prima dari 30, yaitu 2ℤ, 3ℤ, dan 5ℤ. Maka ideal maksimal di ℤ/30ℤ adalah ⟨[2]₃₀⟩, ⟨[3]₃₀⟩, dan ⟨[5]₃₀⟩. Verifikasi: tidak ada ideal di antara 2ℤ dan ℤ, sehingga tidak ada ideal sejati di antara ⟨[2]₃₀⟩ dan ℤ/30ℤ. Latihan: Daftarkan seluruh ideal dan ideal maksimal dalam ℤ/24ℤ menggunakan korespondensi dengan pembagi 24.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ideal maksimal dan inklusi; perilaku ideal prima dibahas khusus pada Bab 17E.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat langsung untuk Bab 16 (Teorema Isomorfisme Ketiga) dan Bab 18. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Subgelanggang pemuat ideal</h3></summary>
  <p><strong>Catatan:</strong> Teorema Korespondensi juga berlaku utuh bagi subgelanggang R yang memuat I dan subgelanggang R/I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan korespondensi pada subgelanggang pemuat I tanpa mensyaratkan subgelanggang tersebut menjadi ideal.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan Bab 3A dan 3B, citra subgelanggang di bawah proyeksi surjektif π adalah subgelanggang R/I, dan prapeta subgelanggang di R/I adalah subgelanggang R yang memuat I. Bukti bahwa keduanya saling invers tidak memerlukan sifat absorpsi ideal pada S, melainkan hanya fakta bahwa I ⊆ S.</p>
  <h4>Definisi &amp; notasi</h4><p>Terdapat bijeksi pelestari inklusi antara {S subgelanggang R : I ⊆ S} dan {S̄ subgelanggang R/I} melalui S ↦ S/I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membangun subgelanggang R yang memuat I dari subgelanggang S̄ ⊆ R/I, kumpulkan seluruh unsur R yang proyeksinya jatuh ke S̄.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam R = ℚ[x] dengan ideal I = ⟨x²⟩, tinjau subgelanggang konstanta ℚ̄ = {[c] : c ∈ ℚ} ⊆ ℚ[x]/⟨x²⟩. Pengangkatannya ke ℚ[x] adalah S = {c + x²g(x) : c ∈ ℚ, g ∈ ℚ[x]} = ℚ + x²ℚ[x], yaitu himpunan polinomial tanpa suku x. Jelas S adalah subgelanggang (bukan ideal) yang memuat ⟨x²⟩, dan S/⟨x²⟩ ≅ ℚ. Verifikasi: (2 + x²)(3 − x²) = 6 + x² − x⁴ ∈ S (koefisien x tetap 0). Latihan: Tentukan pengangkatan subgelanggang diagonal {(a, a)} dari (ℚ × ℚ) ke ℚ[x] melalui ℚ[x]/⟨x² − 1⟩ ≅ ℚ × ℚ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas syarat satuan pada subgelanggang jika S tidak memuat 1_R.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konstruksi subgelanggang S + I pada Teorema Isomorfisme Kedua (Bab 15). Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Teorema Isomorfisme Kedua</h2></summary>
  <p><strong>Catatan:</strong> Jika S subgelanggang dan I ideal di R, maka S + I menjadi subgelanggang penampung, S ∩ I menjadi ideal di S, dan kedua hasil baginya isomorfik.</p>
  <details>
  <summary><h3>A. Membangun subgelanggang S + I</h3></summary>
  <p><strong>Catatan:</strong> Penjumlahan subgelanggang S dengan ideal I selalu menghasilkan subgelanggang di R, meski S bukan ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan S + I adalah subgelanggang terkecil yang memuat S dan I.</p>
  <h4>Poin bahasan</h4><p>Agar S + I tertutup terhadap perkalian, hasil kali (s₁ + i₁)(s₂ + i₂) = s₁s₂ + (s₁i₂ + i₁s₂ + i₁i₂) harus tetap jatuh di S + I. Suku s₁s₂ berada di S karena S subgelanggang, sedangkan ketiga suku silang masuk ke I karena I adalah ideal dua sisi yang menyerap pengali s₁, s₂ ∈ R.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika S subgelanggang R dan I ◁ R, maka S + I = {s + i : s ∈ S, i ∈ I} adalah subgelanggang R dan I ◁ (S + I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketertutupan terhadap pengurangan dan perkalian memakai fakta I menyerap unsur S dari kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada R = ℚ[x], ambil subgelanggang S = ℚ dan ideal I = ⟨x²⟩. Maka S + I = {c + x²g(x) : c ∈ ℚ, g ∈ ℚ[x]}. Perkalian (2 + x²)(3 − 5x²) = 6 − 7x² − 5x⁴ = 6 + x²(−7 − 5x²) ∈ S + I. Verifikasi: suku konstanta tetap di ℚ dan sisa kelipatan x² tetap di I. Latihan: Tunjukkan bahwa untuk S = 4ℤ dan I = 6ℤ di ℤ, berlaku S + I = 2ℤ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus dua subgelanggang tanpa syarat salah satunya menjadi ideal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan gelanggang domain kiri (S + I)/I pada Teorema Isomorfisme Kedua. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>B. Irisan S dengan I sebagai ideal dari S</h3></summary>
  <p><strong>Catatan:</strong> Walaupun I tidak selalu termuat di S, irisannya S ∩ I selalu menjadi ideal dua sisi di dalam S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan S ∩ I ◁ S ketika S subgelanggang R dan I ◁ R.</p>
  <h4>Poin bahasan</h4><p>Himpunan S ∩ I tertutup terhadap pengurangan karena S dan I sama-sama subgrup aditif. Untuk sebarang s ∈ S dan x ∈ S ∩ I, hasil kali sx dan xs berada di S karena S subgelanggang, sekaligus berada di I karena s ∈ R dan I menyerap pengali dari seluruh R. Jadi S ∩ I ◁ S.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk subgelanggang S ⊆ R dan ideal I ◁ R, berlaku (S ∩ I) ◁ S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil s ∈ S dan x ∈ S ∩ I, lalu tunjukkan sx ∈ S (ketertutupan S) dan sx ∈ I (absorpsi I) secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam R = ℚ[x], ambil subgelanggang S = ℤ[x] dan ideal I = ⟨x⟩ = xℚ[x]. Irisannya adalah S ∩ I = xℤ[x], yakni himpunan polinomial berkoefisien bulat dengan suku konstanta nol. Untuk s = 2x + 3 ∈ ℤ[x] dan a = 5x ∈ S ∩ I, hasil kalinya sa = 10x² + 15x ∈ xℤ[x]. Verifikasi: semua koefisiennya bulat dan suku konstantanya 0. Latihan: Tentukan S ∩ I dalam ℤ[i] untuk S = ℤ dan I = ⟨2 + i⟩.</p>
  <h4>Batas Cakupan</h4><p>S ∩ I adalah ideal di S, bukan selalu ideal di R apabila S sendiri bukan ideal di R.</p>
  <h4>Keterkaitan</h4><p>Menentukan kernel peta pembatasan pada Bab 15C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>C. Peta pembatasan proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Membatasi proyeksi alami π : R → R/I ke subgelanggang S menghasilkan homomorfisme surjektif ke (S + I)/I dengan kernel S ∩ I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun peta φ : S → (S + I)/I, menentukan citra, dan menghitung kernelnya.</p>
  <h4>Poin bahasan</h4><p>Definisikan φ(s) = s + I untuk s ∈ S. Karena setiap unsur di S + I berbentuk s + i, kosetnya (s + i) + I sama dengan s + I = φ(s), sehingga φ surjektif ke (S + I)/I. Unsur s ∈ S berada di ker(φ) jika dan hanya jika s + I = I, yakni s ∈ I, sehingga ker(φ) = S ∩ I.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta φ : S → (S + I)/I dengan φ(s) = s + I adalah homomorfisme surjektif dengan ker(φ) = S ∩ I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan φ(s) = s + I, buktikan surjektivitas dengan menulis (s + i) + I = s + I, dan cocokkan s ∈ ker(φ) ⇔ s ∈ S ∩ I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam R = ℤ, ambil S = 4ℤ dan I = 6ℤ, sehingga S + I = 2ℤ dan S ∩ I = 12ℤ. Peta φ : 4ℤ → 2ℤ/6ℤ mengirim 4k ↦ [4k]₆. Nilai φ(0) = [0]₆, φ(4) = [4]₆, dan φ(8) = [2]₆ mencakup seluruh 2ℤ/6ℤ = {[0]₆, [2]₆, [4]₆}. Kernelnya adalah {4k : 6 | 4k} = 12ℤ = S ∩ I. Verifikasi: φ(12) = [12]₆ = [0]₆. Latihan: Tentukan citra dan kernel pembatasan π : ℤ[x] → ℤ[x]/⟨x⟩ ke subgelanggang S = 2ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konstruksi peta pembatasan; pernyataan isomorfisme diselesaikan pada Bab 15D.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penerapan langsung Teorema Isomorfisme Pertama. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>D. Isomorfisme hasil bagi pembatasan</h3></summary>
  <p><strong>Catatan:</strong> Teorema Isomorfisme Kedua menyatakan (S + I)/I ≅ S/(S ∩ I).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Teorema Isomorfisme Kedua dan menggunakannya untuk menghitung struktur hasil bagi.</p>
  <h4>Poin bahasan</h4><p>Dengan menerapkan Teorema Isomorfisme Pertama pada peta surjektif φ : S → (S + I)/I dari Bab 15C yang memiliki kernel S ∩ I, kita langsung memperoleh S/(S ∩ I) ≅ (S + I)/I. Teorema ini memindahkan pembagian oleh ideal luar I menjadi pembagian oleh ideal dalam S ∩ I.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika S subgelanggang R dan I ◁ R, maka (S + I)/I ≅ S/(S ∩ I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi S, I, hitung S + I dan S ∩ I, lalu nyatakan isomorfisme antara kedua hasil bagi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Melanjutkan R = ℤ, S = 4ℤ, dan I = 6ℤ, diperoleh (4ℤ + 6ℤ)/6ℤ = 2ℤ/6ℤ dan 4ℤ/(4ℤ ∩ 6ℤ) = 4ℤ/12ℤ. Kedua gelanggang sama-sama berunsur 3: di 4ℤ/12ℤ unsurnya {[0], [4], [8]} dengan [4]·[4] = [16] ≡ [4] (mod 12), dan di 2ℤ/6ℤ unsurnya {[0], [4], [2]} dengan [4]·[4] = [16] ≡ [4] (mod 6). Verifikasi: φ̄([4]₁₂) = [4]₆ dan φ̄([8]₁₂) = [2]₆. Latihan: Terapkan Teorema Isomorfisme Kedua untuk R = ℤ, S = 6ℤ, I = 10ℤ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus ketika S bukan subgelanggang.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan pelengkap Teorema Isomorfisme Pertama dan Ketiga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Contoh bersatuan tanpa mengasumsikan S ideal</h3></summary>
  <p><strong>Catatan:</strong> Teorema Isomorfisme Kedua tetap berlaku utuh walaupun S subgelanggang bersatuan yang bukan ideal di R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Teorema Isomorfisme Kedua pada pasangan S ⊆ R di mana S jelas bukan ideal di R.</p>
  <h4>Poin bahasan</h4><p>Kekuatan utama Teorema Isomorfisme Kedua terletak pada tidak dibutuhkannya sifat ideal bagi S. Selama I adalah ideal di R, S + I menjadi subgelanggang dan S ∩ I menjadi ideal di S. Contoh penyisipan ℤ ke bilangan bulat Gauss ℤ[i] menunjukkan cara menghitung hasil bagi ℤ[i]/⟨2 + i⟩ lewat ℤ/5ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk subgelanggang bersatuan S ⊆ R yang bukan ideal dan I ◁ R, tetap berlaku S/(S ∩ I) ≅ (S + I)/I.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi S bukan ideal di R sebagai pengingat, hitung S + I dan S ∩ I, lalu hubungkan keduanya melalui isomorfisme.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil R = ℤ[i], subgelanggang S = ℤ (bukan ideal di ℤ[i] karena i·1 = i ∉ ℤ), dan I = ⟨2 + i⟩ ◁ ℤ[i]. Karena i = (2 + i) − 2 ∈ S + I, diperoleh S + I = ℤ[i]. Selanjutnya, x ∈ ℤ ∩ ⟨2 + i⟩ berarti x = (2 + i)(a + bi) = (2a − b) + (a + 2b)i dengan a + 2b = 0 ⇒ a = −2b ⇒ x = −5b ∈ 5ℤ, sehingga S ∩ I = 5ℤ. Maka ℤ[i]/⟨2 + i⟩ ≅ ℤ/5ℤ. Verifikasi: |ℤ[i]/⟨2 + i⟩| = 2² + 1² = 5 = |ℤ/5ℤ|. Latihan: Tunjukkan bahwa ℤ[i]/⟨3 + 2i⟩ ≅ ℤ/13ℤ.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada bilangan bulat Gauss; generalisasi ke medan kuadratik berada di buku teori bilangan aljabar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran hasil bagi bilangan bulat Gauss (Bab 8D) dengan Teorema Isomorfisme Kedua. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Teorema Isomorfisme Ketiga</h2></summary>
  <p><strong>Catatan:</strong> Jika I ⊆ J adalah rantai dua ideal di R, hasil bagi berantai (R/I)/(J/I) dapat disederhanakan langsung menjadi R/J.</p>
  <details>
  <summary><h3>A. Rantai ideal dan peta target</h3></summary>
  <p><strong>Catatan:</strong> Syarat inklusi I ⊆ J menjamin peta reduksi lanjutan r + I ↦ r + J terdefinisi baik dari R/I ke R/J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun peta proyeksi antar hasil bagi R/I → R/J ketika I ⊆ J ◁ R.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan Bab 10C, proyeksi alami π_J : R → R/J memiliki kernel J. Karena I ⊆ J = ker(π_J), peta π_J turun secara tunggal menjadi homomorfisme surjektif φ : R/I → R/J dengan φ(r + I) = r + J. Syarat inklusi I ⊆ J mutlak diperlukan agar wakil berbeda dari kelas mod I tetap sama mod J.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I ⊆ J ◁ R, terdapat homomorfisme surjektif φ : R/I → R/J yang diberikan oleh φ(r + I) = r + J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa I ⊆ J terlebih dahulu, definisikan φ(r + I) = r + J, dan verifikasi bahwa setiap kelas r + J di R/J dicapai oleh r + I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk rantai ideal 24ℤ ⊆ 6ℤ ◁ ℤ, peta φ : ℤ/24ℤ → ℤ/6ℤ mengirim [k]₂₄ ↦ [k]₆. Ambil dua wakil sama di ℤ/24ℤ, misalnya 5 dan 29 (selisih 24 ∈ 24ℤ); di ℤ/6ℤ keduanya memberi [5]₆ = [29]₆. Verifikasi: [29]₆ − [5]₆ = [24]₆ = [0]₆. Latihan: Bangun peta surjektif φ : ℚ[x]/⟨x³ − x⟩ → ℚ[x]/⟨x − 1⟩ dan periksa apakah ⟨x³ − x⟩ ⊆ ⟨x − 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konstruksi dan surjektivitas peta; kernelnya dihitung pada Bab 16B.</p>
  <h4>Keterkaitan</h4><p>Menggunakan sifat universal Bab 10C–10D untuk membentuk peta Teorema Isomorfisme Ketiga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>B. Kernel peta hasil bagi ke hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Kernel dari peta reduksi φ : R/I → R/J adalah ideal J/I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ker(φ) = J/I dan memastikan J/I memang merupakan ideal di R/I.</p>
  <h4>Poin bahasan</h4><p>Suatu kelas r + I masuk ke ker(φ) jika dan hanya jika φ(r + I) = 0_{R/J}, yaitu r + J = J. Kesamaan itu terjadi tepat ketika r ∈ J, yang berarti r + I ∈ J/I. Menurut Teorema Korespondensi (Bab 14B), karena I ⊆ J ◁ R, himpunan J/I memang merupakan ideal dua sisi di R/I.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk φ : R/I → R/J dengan φ(r + I) = r + J, berlaku ker(φ) = J/I = {j + I : j ∈ J}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis r + I ∈ ker(φ) ⇔ r + J = J ⇔ r ∈ J ⇔ r + I ∈ J/I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada peta φ : ℤ/24ℤ → ℤ/6ℤ dengan φ([k]₂₄) = [k]₆, syarat [k]₆ = [0]₆ berarti k ∈ 6ℤ. Jadi ker(φ) = 6ℤ/24ℤ = {[0]₂₄, [6]₂₄, [12]₂₄, [18]₂₄}. Verifikasi: keempat kelas tersebut dipetakan ke [0]₆, sedangkan [12]₂₄ + [12]₂₄ = [0]₂₄ dan [5]₂₄·[6]₂₄ = [6]₂₄ ∈ ker(φ). Latihan: Tentukan kernel peta reduksi ℤ/30ℤ → ℤ/5ℤ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korespondensi ideal lebih tinggi di atas J (lihat Bab 14D).</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen kernel sebelum menerapkan Teorema Isomorfisme Pertama pada Bab 16C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>C. Isomorfisme hasil bagi dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Teorema Isomorfisme Ketiga meruntuhkan hasil bagi bertingkat (R/I)/(J/I) menjadi hasil bagi tunggal R/J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Teorema Isomorfisme Ketiga dan menggunakannya untuk menyederhanakan hasil bagi bertingkat.</p>
  <h4>Poin bahasan</h4><p>Peta φ : R/I → R/J dari Bab 16A bersifat surjektif dan memiliki kernel ker(φ) = J/I (Bab 16B). Penerapan Teorema Isomorfisme Pertama secara langsung menghasilkan (R/I)/(J/I) ≅ R/J. Secara intuitif, membagi R oleh I lalu membagi sisanya oleh J/I sama saja dengan membagi R langsung oleh J.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I ⊆ J ◁ R, maka (R/I) / (J/I) ≅ R/J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun rantai I ⊆ J, tentukan pembangkit ideal J/I di R/I, lalu nyatakan penyederhanaan (R/I)/(J/I) menjadi R/J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam R = ℤ[x], ambil I = ⟨x² − 1⟩ dan J = ⟨x − 1⟩. Karena x² − 1 = (x + 1)(x − 1), berlaku I ⊆ J. Dalam R/I = ℤ[x]/⟨x² − 1⟩, ideal J/I dibangkitkan oleh [x − 1]. Menurut Teorema Isomorfisme Ketiga, (ℤ[x]/⟨x² − 1⟩) / ⟨[x − 1]⟩ ≅ ℤ[x]/⟨x − 1⟩ ≅ ℤ. Verifikasi: kelas [x + 3] di ℤ[x]/⟨x² − 1⟩ setelah dibagi oleh ⟨[x − 1]⟩ dipetakan ke 1 + 3 = 4 ∈ ℤ. Latihan: Sederhanakan (ℚ[x]/⟨x³ − x⟩) / (⟨x² − 1⟩/⟨x³ − x⟩).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada dua tahap; rantai lebih panjang disederhanakan secara bertahap.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap penuh dari tiga teorema isomorfisme dasar gelanggang. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Sertifikat ukuran hasil bagi dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Pada gelanggang hasil bagi berhingga, kesamaan |(R/I)/(J/I)| = |R/I| / |J/I| = |R/J| memverifikasi konsistensi Teorema Isomorfisme Ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa ukuran hasil bagi dua tahap untuk memvalidasi hubungan pembagi dan indeks.</p>
  <h4>Poin bahasan</h4><p>Apabila R/I berhingga, Teorema Lagrange (Bab 8D) menyatakan |(R/I)/(J/I)| = |R/I| / |J/I|. Pada sisi lain, ukuran hasil bagi harus sama dengan |R/J|. Pencocokan angka ini menjadi alat pemeriksaan cepat untuk mendeteksi kesalahan penulisan ideal J/I.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk hasil bagi berhingga dengan I ⊆ J ◁ R, berlaku |R/I| = |R/J| · |J/I|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing dari tiga kardinalitas |R/I|, |J/I|, dan |R/J|, lalu verifikasi bahwa |R/I| / |J/I| = |R/J|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk R = ℤ, I = 36ℤ, dan J = 9ℤ (dengan 36ℤ ⊆ 9ℤ), diperoleh |ℤ/36ℤ| = 36, |9ℤ/36ℤ| = 4 (yaitu {[0], [9], [18], [27]}), dan |ℤ/9ℤ| = 9. Perhitungan memberi 36 / 4 = 9 = |ℤ/9ℤ|. Verifikasi: (ℤ/36ℤ)/(9ℤ/36ℤ) ≅ ℤ/9ℤ tepat memiliki 9 koset. Latihan: Hitung ketiga ukuran tersebut untuk R = 𝔽₂[x], I = ⟨x³ − x⟩, dan J = ⟨x² − x⟩.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila hasil bagi R/I berhingga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan ukuran Bab 8D dengan Teorema Isomorfisme Ketiga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan pembalikan rantai ideal</h3></summary>
  <p><strong>Catatan:</strong> Apabila I ⊈ J, peta r + I ↦ r + J tidak terdefinisi baik dan Teorema Isomorfisme Ketiga tidak berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dengan contoh penyangkal bahwa pembalikan urutan inklusi menggagalkan peta R/I → R/J.</p>
  <h4>Poin bahasan</h4><p>Kesalahan yang sering terjadi adalah mencoba memetakan R/I → R/J ketika J ⊊ I, bukan I ⊆ J. Jika ada unsur i ∈ I \ J, maka i + I = 0 + I di R/I, tetapi i + J ≠ 0 + J di R/J. Akibatnya, satu unsur di R/I dipaksa memiliki dua citra berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta r + I ↦ r + J gagal terdefinisi baik jika dan hanya jika I ⊈ J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil unsur saksi i ∈ I \ J, lalu tunjukkan i + I = 0 + I sementara i + J ≠ J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Mencoba memetakan ℤ/6ℤ → ℤ/24ℤ lewat [k]₆ ↦ [k]₂₄ gagal karena 6ℤ ⊈ 24ℤ. Ambil i = 6 ∈ 6ℤ \ 24ℤ: di ℤ/6ℤ berlaku [6]₆ = [0]₆, namun di ℤ/24ℤ diperoleh [6]₂₄ ≠ [0]₂₄. Verifikasi: 6 − 0 = 6 ∈ 6ℤ tetapi 6 ∉ 24ℤ. Latihan: Jelaskan mengapa tidak ada homomorfisme bersatuan dari ℤ/6ℤ ke ℤ/24ℤ.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji peta proyeksi kanonik r + I ↦ r + J; keberadaan homomorfisme tak bersatuan lain tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat syarat I ⊆ J pada Bab 16A agar tidak tertukar arah dalam pembuktian. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.3; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Ideal prima dan hasil bagi daerah integral</h2></summary>
  <p><strong>Catatan:</strong> Pada gelanggang komutatif bersatuan, suatu ideal sejati bersifat prima jika dan hanya jika gelanggang hasil baginya merupakan daerah integral.</p>
  <details>
  <summary><h3>A. Definisi ideal prima sejati</h3></summary>
  <p><strong>Catatan:</strong> Ideal prima mensyaratkan ideal tersebut sejati (P ≠ R) dan setiap hasil kali di P berasal dari sekurang-kurangnya satu faktor di P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji sifat keprimaan suatu ideal pada bilangan bulat dan polinomial menggunakan definisi langsung.</p>
  <h4>Poin bahasan</h4><p>Syarat ab ∈ P ⇒ (a ∈ P atau b ∈ P) meniru definisi bilangan prima Euklides (p | ab ⇒ p | a atau p | b). Syarat tambahan P ≠ R penting agar seluruh gelanggang R tidak dianggap sebagai ideal prima, sama seperti 1 bukan bilangan prima. Jika P gagal prima, cukup tampilkan satu pasangan a, b ∉ P dengan ab ∈ P.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gelanggang komutatif R, ideal sejati P ⊊ R disebut ideal prima jika untuk semua a, b ∈ R, ab ∈ P mengakibatkan a ∈ P atau b ∈ P.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan P prima, asumsikan ab ∈ P dan a ∉ P, lalu buktikan b ∈ P. Untuk menolak keprimaan, temukan dua unsur a, b ∈ R \ P yang hasil kalinya masuk ke P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ, ideal P = 5ℤ adalah ideal prima karena 5ℤ ≠ ℤ dan jika 5 | ab maka 5 | a atau 5 | b. Sebaliknya, I = 6ℤ bukan ideal prima karena 2 ∉ 6ℤ dan 3 ∉ 6ℤ, tetapi 2·3 = 6 ∈ 6ℤ. Verifikasi: 2 dan 3 bukan kelipatan 6, sedangkan hasil kalinya kelipatan 6. Latihan: Periksa apakah ideal ⟨x² − 9⟩ di ℚ[x] merupakan ideal prima.</p>
  <h4>Batas Cakupan</h4><p>Definisi di sini untuk gelanggang komutatif; ideal prima pada gelanggang tak komutatif memerlukan definisi perkalian ideal AB ⊆ P.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan karakterisasi melalui hasil bagi pada Bab 17B. Sumber: Judson (2024), §16.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Prima jika dan hanya jika hasil bagi daerah integral</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah R/P merupakan daerah integral sering jauh lebih cepat daripada menguji ab ∈ P secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pada gelanggang komutatif bersatuan R, P ideal prima jika dan hanya jika R/P daerah integral.</p>
  <h4>Poin bahasan</h4><p>Karena R komutatif bersatuan, R/P juga komutatif bersatuan dengan satuan 1 + P. Syarat P ≠ R setara dengan 1 + P ≠ 0 + P (Bab 9E). Syarat (a + P)(b + P) = 0 + P ⇒ (a + P = 0 + P atau b + P = 0 + P) tepat berarti ab ∈ P ⇒ (a ∈ P atau b ∈ P). Jadi ketiadaan pembagi nol di R/P identik dengan keprimaan P.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gelanggang komutatif bersatuan R dan ideal P ◁ R, P adalah ideal prima jika dan hanya jika R/P adalah daerah integral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R/P (sering memakai Teorema Isomorfisme Pertama), lalu periksa apakah R/P merupakan daerah integral (tak nol dan tanpa pembagi nol).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk ℤ/5ℤ, setiap unsur tak nol tidak dapat menghasilkan [0]₅ saat dikalikan sesamanya sehingga ℤ/5ℤ daerah integral (bahkan medan), maka 5ℤ ideal prima. Sebaliknya, ℤ/6ℤ bukan daerah integral karena [2]₆ ≠ [0]₆ dan [3]₆ ≠ [0]₆ tetapi [2]₆[3]₆ = [0]₆, sehingga 6ℤ bukan ideal prima. Verifikasi: di ℤ[x], ℤ[x]/⟨x² + 1⟩ ≅ ℤ[i] ⊆ ℂ merupakan daerah integral, sehingga ⟨x² + 1⟩ prima di ℤ[x]. Latihan: Gunakan hasil bagi untuk membuktikan bahwa ⟨x − y⟩ adalah ideal prima dalam ℚ[x, y].</p>
  <h4>Batas Cakupan</h4><p>Memerlukan R komutatif bersatuan dengan 1 ≠ 0 pada hasil bagi.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat uji keprimaan paling efektif dan dasar perbandingan dengan ideal maksimal di Bab 18. Sumber: Judson (2024), §16.4; Dummit &amp; Foote (ed. 3, 2004), §7.4.</p>
  </details>
  <details>
  <summary><h3>C. Ideal nol dan unsur nilpoten pada hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Ideal {0} adalah ideal prima jika dan hanya jika R daerah integral, dan ideal prima melarang adanya unsur nilpoten tak nol di R/P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan keprimaan {0} dengan sifat daerah integral serta ketiadaan unsur nilpoten pada R/P.</p>
  <h4>Poin bahasan</h4><p>Karena R/{0} ≅ R (Bab 8E), kriteria Bab 17B langsung memberi: {0} adalah ideal prima tepat ketika R adalah daerah integral. Lebih jauh, apabila P ideal prima dan [a]ⁿ = [0] di R/P untuk suatu n ≥ 1, maka aⁿ ∈ P memaksa a ∈ P berulang kali sehingga [a] = [0]. Akibatnya, R/P tidak pernah memuat unsur nilpoten tak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gelanggang komutatif bersatuan R, {0} adalah ideal prima ⇔ R daerah integral. Jika P prima, maka aⁿ ∈ P ⇒ a ∈ P.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika R/I memuat unsur tak nol α dengan αⁿ = 0, langsung simpulkan I bukan ideal prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ[x], {0} adalah ideal prima karena ℤ[x] daerah integral. Sebaliknya, dalam ℚ[x], ideal I = ⟨x²⟩ bukan ideal prima karena x ∉ ⟨x²⟩ namun x² ∈ ⟨x²⟩; di hasil bagi ℚ[x]/⟨x²⟩, unsur [x] ≠ [0] memenuhi [x]² = [0]. Verifikasi: jika [x]² = [0] di suatu daerah integral, tentu [x] = [0], kontradiksi. Latihan: Periksa apakah ⟨12⟩ memuat akar kuadrat nol di ℤ/12ℤ dan simpulkan apakah 12ℤ prima.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mengkaji radikal prima (nilradikal) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan unsur nilpoten Bab 12E dan 13E dengan kegagalan sifat prima. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Ideal prima tidak selalu maksimal</h3></summary>
  <p><strong>Catatan:</strong> Setiap ideal maksimal adalah prima, tetapi pada gelanggang yang bukan medan atau bukan PID, ideal prima dapat gagal menjadi maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan contoh ideal prima yang bukan ideal maksimal menggunakan hasil bagi yang merupakan daerah integral bukan medan.</p>
  <h4>Poin bahasan</h4><p>Menurut Bab 17B dan Bab 18B, P prima tetapi tidak maksimal tepat ketika R/P adalah daerah integral yang bukan medan. Dalam ℤ[x], kita dapat membagi oleh ⟨x⟩ sehingga tersisa ℤ, yang merupakan daerah integral namun bukan medan (2 tidak memiliki invers di ℤ). Oleh karena itu, ⟨x⟩ berada tepat di bawah ideal lebih besar seperti ⟨2, x⟩.</p>
  <h4>Definisi &amp; notasi</h4><p>Terdapat ideal prima P ◁ R yang bukan ideal maksimal apabila R/P daerah integral tetapi bukan medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih ideal P dengan R/P isomorfik ke ℤ (atau daerah integral bukan medan lainnya), lalu tampilkan ideal sejati yang lebih besar di antara P dan R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam R = ℤ[x], peta evaluasi ev₀ : ℤ[x] → ℤ memberi ℤ[x]/⟨x⟩ ≅ ℤ. Karena ℤ adalah daerah integral, ⟨x⟩ adalah ideal prima. Namun ℤ bukan medan (2 tidak dapat dibalik), sehingga ⟨x⟩ bukan ideal maksimal. Secara eksplisit, ⟨x⟩ ⊊ ⟨2, x⟩ ⊊ ℤ[x]. Verifikasi: 2 ∈ ⟨2, x⟩ \ ⟨x⟩ dan 1 ∉ ⟨2, x⟩. Latihan: Tunjukkan bahwa {0} di ℤ adalah ideal prima yang bukan ideal maksimal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dimensi Krull secara umum; cukup melalui contoh klasik ℤ[x] dan ℤ.</p>
  <h4>Keterkaitan</h4><p>Memperjelas perbedaan tajam antara Bab 17 (daerah integral) dan Bab 18 (medan). Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>E. Mengangkat dan menurunkan ideal prima</h3></summary>
  <p><strong>Catatan:</strong> Prapeta ideal prima di bawah sebarang homomorfisme bersatuan selalu berupa ideal prima, tidak seperti ideal maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan φ⁻¹(Q) prima untuk setiap ideal prima Q ◁ S dan membandingkannya dengan kegagalan pada ideal maksimal.</p>
  <h4>Poin bahasan</h4><p>Misalkan φ : R → S homomorfisme bersatuan dan Q ◁ S ideal prima. Jika ab ∈ φ⁻¹(Q), maka φ(a)φ(b) = φ(ab) ∈ Q; karena Q prima, φ(a) ∈ Q atau φ(b) ∈ Q, yang berarti a ∈ φ⁻¹(Q) atau b ∈ φ⁻¹(Q). Syarat φ(1_R) = 1_S memastikan 1_R ∉ φ⁻¹(Q). Menariknya, sifat ini gagal untuk ideal maksimal ketika φ tidak surjektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika φ : R → S homomorfisme bersatuan antar-gelanggang komutatif dan Q ◁ S ideal prima, maka φ⁻¹(Q) adalah ideal prima di R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil ab ∈ φ⁻¹(Q), terapkan φ, gunakan keprimaan Q, dan tarik kembali. Untuk membandingkan dengan ideal maksimal, uji penyisipan ℤ ↪ ℚ pada Q = {0}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada penyisipan bersatuan ι : ℤ → ℤ[i], ideal Q = ⟨2 + i⟩ adalah ideal prima (karena ℤ[i]/⟨2 + i⟩ ≅ ℤ/5ℤ). Prapetanya adalah ι⁻¹(Q) = 5ℤ, yang merupakan ideal prima di ℤ. Sebaliknya, pada penyisipan ι : ℤ → ℚ, ideal Q = {0} adalah ideal maksimal di ℚ, tetapi prapetanya ι⁻¹({0}) = {0} bukan ideal maksimal di ℤ (melainkan hanya prima). Verifikasi: {0} ⊊ 2ℤ ⊊ ℤ. Latihan: Tentukan prapeta ideal prima ⟨x − 3⟩ ◁ ℚ[x] di bawah penyisipan ℤ[x] ↪ ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Membatasi diri pada homomorfisme bersatuan; korespondensi prima pada hasil bagi tetap berlaku seperti Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3E (prapeta ideal) dan Bab 14 (korespondensi) dengan teori ideal prima. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Judson (2024), §16.4.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Ideal maksimal dan hasil bagi medan</h2></summary>
  <p><strong>Catatan:</strong> Pada gelanggang komutatif bersatuan, suatu ideal bersifat maksimal jika dan hanya jika gelanggang hasil baginya merupakan medan.</p>
  <details>
  <summary><h3>A. Definisi ideal maksimal dan ideal antara</h3></summary>
  <p><strong>Catatan:</strong> Ideal maksimal adalah ideal sejati yang tidak memiliki ideal sejati lain di atasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ke-maksimal-an suatu ideal dengan memeriksa ada tidaknya ideal antara M ⊊ J ⊊ R.</p>
  <h4>Poin bahasan</h4><p>Suatu ideal sejati M ⊊ R disebut maksimal apabila satu-satunya ideal R yang memuat M hanyalah M sendiri dan R. Untuk membuktikan suatu ideal tidak maksimal, cukup tampilkan satu ideal J dengan M ⊊ J ⊊ R. Di dalam ℤ, ideal nℤ maksimal jika dan hanya jika n adalah bilangan prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Ideal sejati M ⊊ R disebut ideal maksimal jika untuk setiap ideal J ◁ R yang memenuhi M ⊆ J ⊆ R, berlaku J = M atau J = R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah M ≠ R. Untuk menolak ke-maksimal-an, cari pembagi sejati atau pembangkit tambahan agar terbentuk ideal J dengan M ⊊ J ⊊ R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ, ideal 7ℤ maksimal karena jika 7ℤ ⊆ dℤ ⊆ ℤ maka d | 7, sehingga d = 7 atau d = 1. Sebaliknya, 14ℤ bukan ideal maksimal karena terdapat ideal antara 14ℤ ⊊ 7ℤ ⊊ ℤ (dan 14ℤ ⊊ 2ℤ ⊊ ℤ). Verifikasi: 7 ∈ 7ℤ \ 14ℤ dan 1 ∉ 7ℤ. Latihan: Tentukan apakah ⟨4, x⟩ merupakan ideal maksimal dalam ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pengujian konstruktif pada contoh konkret; bukti eksistensi lewat Lemma Zorn tidak dikaji di sini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan karakterisasi medan pada Bab 18B dan perbandingan dengan Bab 17. Sumber: Judson (2024), §16.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Maksimal jika dan hanya jika hasil bagi medan</h3></summary>
  <p><strong>Catatan:</strong> Ideal M di gelanggang komutatif bersatuan R bersifat maksimal tepat ketika R/M adalah medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan M maksimal ⇔ R/M medan menggunakan Teorema Korespondensi dan sifat ideal dalam medan.</p>
  <h4>Poin bahasan</h4><p>Menurut Bab 4D, suatu gelanggang komutatif bersatuan R/M dengan 1 ≠ 0 adalah medan jika dan hanya jika R/M tidak memiliki ideal selain {0} dan R/M. Berdasarkan Teorema Korespondensi (Bab 14D), tidak adanya ideal sejati tak nol di R/M tepat setara dengan tidak adanya ideal J di R yang memenuhi M ⊊ J ⊊ R.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gelanggang komutatif bersatuan R, M ideal maksimal jika dan hanya jika R/M adalah medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan M maksimal, identifikasi R/M dengan medan yang dikenal melalui Teorema Isomorfisme Pertama; untuk menolak ke-maksimal-an, tampilkan unsur tak nol di R/M tanpa invers.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Karena ℤ/7ℤ adalah medan (setiap [a]₇ ≠ [0]₇ punya invers, misalnya [3]₇⁻¹ = [5]₇), maka 7ℤ ideal maksimal di ℤ. Sebaliknya, di ℤ/14ℤ unsur [2]₁₄ ≠ [0]₁₄ tidak memiliki invers karena fpb(2, 14) = 2 ≠ 1, sehingga ℤ/14ℤ bukan medan dan 14ℤ bukan maksimal. Verifikasi: 3·5 = 15 ≡ 1 (mod 7), sedangkan 2k tidak pernah ≡ 1 (mod 14). Latihan: Buktikan bahwa ⟨2, x⟩ adalah ideal maksimal di ℤ[x] dengan menentukan hasil baginya.</p>
  <h4>Batas Cakupan</h4><p>Syarat R komutatif bersatuan penting; pada gelanggang tak komutatif hasil baginya bisa menjadi gelanggang pembagian.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Teorema Korespondensi (Bab 14) dengan konstruksi medan pada Bab 13G. Sumber: Judson (2024), §16.4; Dummit &amp; Foote (ed. 3, 2004), §7.4.</p>
  </details>
  <details>
  <summary><h3>C. Ideal maksimal selalu ideal prima</h3></summary>
  <p><strong>Catatan:</strong> Setiap ideal maksimal pada gelanggang komutatif bersatuan otomatis merupakan ideal prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan setiap ideal maksimal adalah prima baik lewat hasil bagi maupun secara langsung.</p>
  <h4>Poin bahasan</h4><p>Bukti terpendek memakai hasil bagi: jika M maksimal, maka R/M adalah medan (Bab 18B). Karena setiap medan tidak memiliki pembagi nol, R/M otomatis merupakan daerah integral, sehingga Bab 17B menyimpulkan M adalah ideal prima. Secara langsung, jika ab ∈ M dan a ∉ M, maka M + ⟨a⟩ = R memuat 1 = m + ra, sehingga b = bm + r(ab) ∈ M.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam gelanggang komutatif bersatuan R, setiap ideal maksimal M adalah ideal prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan alur M maksimal ⇒ R/M medan ⇒ R/M daerah integral ⇒ M prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ideal M = ⟨x, 3⟩ di ℤ[x] memiliki hasil bagi ℤ[x]/⟨x, 3⟩ ≅ ℤ/3ℤ yang merupakan medan. Oleh karena itu M maksimal, dan langsung pula prima: jika f(x)g(x) ∈ ⟨x, 3⟩ maka f(0)g(0) ≡ 0 (mod 3), sehingga 3 | f(0) atau 3 | g(0), yakni f ∈ M atau g ∈ M. Verifikasi: untuk f = 3x + 2 dan g = x + 3, fg = 3x² + 11x + 6 ∈ ⟨x, 3⟩ dan g = x + 3 ∈ ⟨x, 3⟩. Latihan: Tunjukkan secara langsung bahwa M = 11ℤ prima memakai 11ℤ + 4ℤ = ℤ.</p>
  <h4>Batas Cakupan</h4><p>Konversnya salah secara umum (lihat Bab 17D), kecuali pada kelas gelanggang khusus seperti PID untuk ideal tak nol.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hubungan Bab 17 dan Bab 18 dalam hierarki ideal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Ideal polinomial dari modulus tak tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Dalam F[x] atas medan F, ideal ⟨p(x)⟩ maksimal jika dan hanya jika p(x) tak tereduksi atas F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan ideal maksimal di F[x] dan membangun medan perluasan sederhana F[x]/⟨p(x)⟩.</p>
  <h4>Poin bahasan</h4><p>Gabungan Bab 13G (F[x]/⟨p(x)⟩ medan ⇔ p(x) tak tereduksi) dan Bab 18B (M maksimal ⇔ R/M medan) langsung menetapkan bahwa ideal maksimal tak nol di F[x] tepat adalah ⟨p(x)⟩ dengan p(x) tak tereduksi. Konstruksi ini menghasilkan medan baru seperti ℂ dari ℝ[x] dan medan berhingga 𝔽_{pⁿ} dari 𝔽_p[x].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk medan F dan p(x) ∈ F[x] tak nol, ideal ⟨p(x)⟩ maksimal di F[x] jika dan hanya jika p(x) tak tereduksi atas F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ketaktereduksian p(x) atas F; jika p(x) tak tereduksi, nyatakan ⟨p(x)⟩ maksimal dan F[x]/⟨p(x)⟩ medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di 𝔽₂[x], polinomial p(x) = x² + x + 1 tidak memiliki akar di 𝔽₂ karena p(0) = 1 dan p(1) = 1 + 1 + 1 = 1. Karena berderajat 2, p(x) tak tereduksi, sehingga ⟨x² + x + 1⟩ maksimal di 𝔽₂[x] dan 𝔽₂[x]/⟨x² + x + 1⟩ adalah medan berunsur 2² = 4. Verifikasi: unsur [x] dan [x + 1] saling invers karena x(x + 1) = x² + x ≡ 1 (mod x² + x + 1). Latihan: Periksa apakah ⟨x³ + x + 1⟩ maksimal di 𝔽₂[x].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keunikan medan berhingga hingga isomorfisme; fokus pada konstruksi ideal maksimalnya.</p>
  <h4>Keterkaitan</h4><p>Menutup benang merah Bab 13 dan Bab 18 sebelum masuk ke Teorema Sisa Cina. Sumber: Judson (2024), §17.1; Dummit &amp; Foote (ed. 3, 2004), §9.1.</p>
  </details>
  <details>
  <summary><h3>E. Maksimal sebagai ideal bukan sekadar subgelanggang maksimal</h3></summary>
  <p><strong>Catatan:</strong> Syarat ke-maksimal-an ideal selalu diukur di antara sesama ideal dua sisi, bukan di antara semua subgelanggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ideal maksimal dari subgelanggang maksimal agar tidak keliru dalam pengujian.</p>
  <h4>Poin bahasan</h4><p>Suatu himpunan bagian bisa menjadi ideal maksimal sekaligus memiliki subgelanggang yang bukan ideal di luar atau di dalamnya, ataupun sebaliknya sebuah subgelanggang maksimal belum tentu menjadi ideal. Selain itu, saat menguji ke-maksimal-an suatu ideal I, kita hanya memeriksa apakah ada ideal sejati lain yang memuat I, bukan apakah ada subgelanggang yang memuat I.</p>
  <h4>Definisi &amp; notasi</h4><p>Ideal maksimal M ◁ R bersifat maksimal dalam himpunan ideal sejati R, sedangkan subgelanggang tanpa sifat absorpsi tidak ikut bersaing dalam pengujian ideal maksimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan objek pembanding J dengan M ⊊ J ⊊ R benar-benar memenuhi aksioma ideal dua sisi, bukan sekadar subgelanggang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam gelanggang ℤ/8ℤ, ideal M = ⟨[2]₈⟩ = {[0], [2], [4], [6]} adalah ideal maksimal karena (ℤ/8ℤ)/M ≅ ℤ/2ℤ adalah medan. Di dalamnya terdapat subgelanggang (sekaligus ideal) S = {[0], [4]} ⊊ M, yang tentu bukan ideal maksimal. Sebaliknya, pada R = ℚ × ℚ, subgelanggang diagonal D = {(a, a) : a ∈ ℚ} tidak memiliki subgelanggang antara lain di ℚ × ℚ, tetapi D bukan ideal di ℚ × ℚ (karena (1, 0)(1, 1) = (1, 0) ∉ D). Verifikasi: ideal sejati di ℚ × ℚ hanyalah {(0,0)}, ℚ × {0}, dan {0} × ℚ. Latihan: Tentukan semua ideal maksimal di ℚ × ℚ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori subgelanggang maksimal secara umum.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas yang sama seperti Bab 4B dan Bab 9F pada konteks ideal maksimal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.4; Gallian (ed. 10, 2021), Bab 14.</p>
  </details>
</details>
<details>
<summary><h2>Bab 19: Teorema Sisa Cina sebagai isomorfisme gelanggang</h2></summary>
  <p><strong>Catatan:</strong> Dua ideal yang saling maksimal (koprimal) memecah hasil bagi irisannya menjadi produk langsung dua gelanggang hasil bagi.</p>
  <details>
  <summary><h3>A. Saling maksimal melalui kombinasi satuan</h3></summary>
  <p><strong>Catatan:</strong> Dua ideal I dan J disebut saling maksimal (koprimal) apabila jumlahnya I + J = R, yakni terdapat i ∈ I dan j ∈ J dengan i + j = 1_R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji koprimalitas dua ideal dengan menemukan kombinasi i + j = 1_R.</p>
  <h4>Poin bahasan</h4><p>Pada gelanggang komutatif bersatuan R, syarat I + J = R setara dengan 1_R ∈ I + J, karena jika 1_R = i + j maka setiap r ∈ R dapat ditulis r = ri + rj ∈ I + J. Pada ℤ, ideal aℤ dan bℤ saling maksimal jika dan hanya jika fpb(a, b) = 1. Pada F[x], ⟨f⟩ dan ⟨g⟩ saling maksimal jika dan hanya jika fpb(f, g) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Ideal I, J ◁ R pada gelanggang bersatuan R disebut saling maksimal (koprimal) jika I + J = R, yakni ada i ∈ I dan j ∈ J sehingga i + j = 1_R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan algoritma Euklides (atau identifikasi koefisien) untuk mencari saksi i ∈ I dan j ∈ J yang berjumlah 1_R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ, ideal I = 5ℤ dan J = 7ℤ saling maksimal karena 3·5 + (−2)·7 = 15 − 14 = 1. Di sini saksi koprimalitasnya adalah i = 15 ∈ 5ℤ dan j = −14 ∈ 7ℤ dengan i + j = 1. Verifikasi: 5 | 15, 7 | (−14), dan 15 + (−14) = 1. Latihan: Cari saksi i ∈ ⟨x² + 1⟩ dan j ∈ ⟨x − 1⟩ dalam ℚ[x] sehingga i + j = 1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua ideal di gelanggang komutatif bersatuan; perluasan banyak ideal dibahas di Bab 19G.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bukti ke-surjektif-an Teorema Sisa Cina pada Bab 19C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.6; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>B. Peta dua reduksi dan kernelnya</h3></summary>
  <p><strong>Catatan:</strong> Peta reduksi ganda Φ : R → R/I × R/J, r ↦ (r + I, r + J) selalu memiliki kernel tepat I ∩ J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun homomorfisme reduksi ganda dan membuktikan ker(Φ) = I ∩ J.</p>
  <h4>Poin bahasan</h4><p>Karena proyeksi ke masing-masing koordinat adalah homomorfisme gelanggang, peta pasangan Φ(r) = (r + I, r + J) juga merupakan homomorfisme gelanggang bersatuan. Suatu unsur r ∈ R masuk ke ker(Φ) jika dan hanya jika r + I = I dan r + J = J sekaligus, yaitu r ∈ I dan r ∈ J, sehingga ker(Φ) = I ∩ J.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta Φ : R → R/I × R/J dengan Φ(r) = (r + I, r + J) adalah homomorfisme dengan ker(Φ) = I ∩ J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi Φ(a + b) dan Φ(ab) per komponen, lalu tulis r ∈ ker(Φ) ⇔ r ∈ I dan r ∈ J ⇔ r ∈ I ∩ J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk I = 5ℤ dan J = 7ℤ di ℤ, peta Φ : ℤ → ℤ/5ℤ × ℤ/7ℤ diberikan oleh Φ(k) = ([k]₅, [k]₇). Unsur k ∈ ker(Φ) memenuhi 5 | k dan 7 | k, sehingga ker(Φ) = 5ℤ ∩ 7ℤ = 35ℤ. Verifikasi: Φ(70) = ([0]₅, [0]₇), sedangkan Φ(10) = ([0]₅, [3]₇) ≠ ([0]₅, [0]₇). Latihan: Tentukan kernel Φ : ℚ[x] → ℚ[x]/⟨x² − 1⟩ × ℚ[x]/⟨x − 2⟩.</p>
  <h4>Batas Cakupan</h4><p>Ke-surjektif-an Φ belum dijamin tanpa syarat I + J = R (dibahas di Bab 19C dan 19E).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bagian injektif R/(I ∩ J) ↪ R/I × R/J sebelum surjektivitas. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.6; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Ke-surjektif-an dari saksi saling maksimal</h3></summary>
  <p><strong>Catatan:</strong> Saksi i + j = 1_R memungkinkan kita membangun unsur x = bi + aj yang serentak kongruen dengan a mod I dan b mod J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Φ surjektif apabila I + J = R dan menghitung solusi sistem kekongruenan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Diberikan i ∈ I dan j ∈ J dengan i + j = 1_R, maka i ≡ 0 (mod I) dan j = 1_R − i ≡ 1_R (mod I). Secara simetris, j ≡ 0 (mod J) dan i ≡ 1_R (mod J). Untuk sebarang target (a + I, b + J), pilih x = bi + aj. Modulo I diperoleh x ≡ b·0 + a·1 = a (mod I), dan modulo J diperoleh x ≡ b·1 + a·0 = b (mod J).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika i ∈ I dan j ∈ J memenuhi i + j = 1_R, maka Φ(bi + aj) = (a + I, b + J), sehingga Φ surjektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari i ∈ I, j ∈ J dengan i + j = 1_R, lalu hitung x = b·i + a·j dan reduksi hasilnya modulo I ∩ J.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ℤ/5ℤ × ℤ/7ℤ dengan saksi i = 15 ∈ 5ℤ dan j = −14 ∈ 7ℤ, cari x ∈ ℤ sehingga Φ(x) = ([3]₅, [2]₇). Rumus memberi x = 2·15 + 3·(−14) = 30 − 42 = −12 ≡ 23 (mod 35). Verifikasi: 23 = 4·5 + 3 ≡ 3 (mod 5) dan 23 = 3·7 + 2 ≡ 2 (mod 7). Latihan: Gunakan saksi pada Bab 19A untuk mencari f(x) ∈ ℚ[x] dengan f ≡ 1 (mod x² + 1) dan f ≡ 5 (mod x − 1).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada dua ideal; rumus bertahap untuk k ideal dibahas di Bab 19G.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat surjektif bagi Teorema Sisa Cina di Bab 19D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.6; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>D. Isomorfisme hasil bagi ke produk</h3></summary>
  <p><strong>Catatan:</strong> Jika I dan J saling maksimal di gelanggang komutatif bersatuan R, maka IJ = I ∩ J dan R/(I ∩ J) ≅ R/I × R/J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Teorema Sisa Cina versi gelanggang serta kesamaan IJ = I ∩ J.</p>
  <h4>Poin bahasan</h4><p>Dengan menggabungkan Bab 19B (ker(Φ) = I ∩ J) dan Bab 19C (Φ surjektif), Teorema Isomorfisme Pertama memberi R/(I ∩ J) ≅ R/I × R/J. Selain itu, untuk sebarang x ∈ I ∩ J, penulisan x = x·1_R = x(i + j) = xi + xj ∈ JI + IJ = IJ membuktikan I ∩ J ⊆ IJ; bersama Bab 7E diperoleh IJ = I ∩ J.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I + J = R pada R komutatif bersatuan, maka IJ = I ∩ J dan R/IJ = R/(I ∩ J) ≅ R/I × R/J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa I + J = R, nyatakan IJ = I ∩ J, lalu tulis isomorfisme hasil bagi terhadap irisan ke produk langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Karena 5ℤ + 7ℤ = ℤ, berlaku (5ℤ)(7ℤ) = 35ℤ = 5ℤ ∩ 7ℤ, dan ℤ/35ℤ ≅ ℤ/5ℤ × ℤ/7ℤ. Setiap kelas [k]₃₅ berkorespondensi tunggal dengan pasangan ([k]₅, [k]₇). Verifikasi: |ℤ/35ℤ| = 35 = 5·7 = |ℤ/5ℤ × ℤ/7ℤ|, dan [23]₃₅ bersesuaian dengan ([3]₅, [2]₇). Latihan: Tunjukkan bahwa ℚ[x]/⟨x³ − x⟩ ≅ ℚ × ℚ × ℚ.</p>
  <h4>Batas Cakupan</h4><p>Syarat komutatif diperlukan untuk menyamakan JI = IJ; pada gelanggang tak komutatif digunakan I ∩ J.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak Teorema Sisa Cina untuk dua ideal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.6; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Jika saling maksimal gagal</h3></summary>
  <p><strong>Catatan:</strong> Apabila I + J ≠ R, peta reduksi ganda gagal surjektif dan produk IJ dapat berbeda dari I ∩ J.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dengan contoh konkret kegagalan Teorema Sisa Cina saat dua ideal tidak koprimal.</p>
  <h4>Poin bahasan</h4><p>Jika I + J = D ⊊ R, setiap unsur x yang memenuhi x ≡ a (mod I) dan x ≡ b (mod J) memaksa a − x ∈ I ⊆ D dan x − b ∈ J ⊆ D, sehingga a − b ∈ D. Akibatnya, pasangan (a + I, b + J) dengan a − b ∉ D tidak pernah memiliki solusi di R, sehingga Φ gagal surjektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika I + J ≠ R, maka Φ : R → R/I × R/J tidak surjektif dan R/(I ∩ J) ≇ R/I × R/J (pada hasil bagi berhingga ukurannya pun berbeda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung I + J; jika I + J ≠ R, pilih a, b dengan a − b ∉ I + J untuk menunjukkan (a + I, b + J) ∉ im(Φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil I = 4ℤ dan J = 6ℤ di ℤ. Di sini I + J = 2ℤ ≠ ℤ, I ∩ J = 12ℤ, sedangkan IJ = 24ℤ ≠ 12ℤ. Peta Φ : ℤ → ℤ/4ℤ × ℤ/6ℤ memiliki kernel 12ℤ sehingga ℤ/12ℤ ≅ im(Φ) berunsur 12, padahal |ℤ/4ℤ × ℤ/6ℤ| = 24. Pasangan ([1]₄, [0]₆) tidak tercapai karena x ≡ 1 (mod 4) berarti x ganjil, sedangkan x ≡ 0 (mod 6) berarti x genap. Verifikasi: 1 − 0 = 1 ∉ 2ℤ. Latihan: Tunjukkan bahwa ℚ[x]/⟨x² − 1⟩ tidak isomorfik dengan ℚ[x]/⟨(x − 1)²⟩.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kegagalan peta reduksi; klasifikasi umum gelanggang berhingga tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 7E (IJ ⊊ I ∩ J) dengan syarat mutlak Bab 19A. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.6; Judson (2024), §16.3.</p>
  </details>
  <details>
  <summary><h3>F. Idempoten koordinat dari Teorema Sisa Cina</h3></summary>
  <p><strong>Catatan:</strong> Prapeta unsur (1, 0) dan (0, 1) di R/I × R/J membentuk pasangan idempoten ortogonal di R/(I ∩ J).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung idempoten e₁ dan e₂ dari saksi koprimalitas serta memverifikasi sifat e₁² = e₁, e₂² = e₂, e₁e₂ = 0, e₁ + e₂ = 1.</p>
  <h4>Poin bahasan</h4><p>Dari saksi i ∈ I dan j ∈ J dengan i + j = 1_R, ambil e₁ = j + (I ∩ J) dan e₂ = i + (I ∩ J). Di bawah isomorfisme Φ̄ : R/(I ∩ J) → R/I × R/J, diperoleh Φ̄(e₁) = (1 + I, 0 + J) dan Φ̄(e₂) = (0 + I, 1 + J). Karena sifat idempoten dan ortogonal berlaku di R/I × R/J, sifat yang sama berlaku di R/(I ∩ J).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam R/(I ∩ J), e₁ = [j] dan e₂ = [i] memenuhi e₁² = e₁, e₂² = e₂, e₁e₂ = 0, dan e₁ + e₂ = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung [j] dan [i] modulo I ∩ J, kuadratkan masing-masing, kalikan keduanya, dan jumlahkan untuk verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ℤ/35ℤ dengan saksi i = 15 ∈ 5ℤ dan j = −14 ∈ 7ℤ, diperoleh idempoten koordinat e₁ = [−14]₃₅ = [21]₃₅ dan e₂ = [15]₃₅. Perhitungan memberi 21² = 441 = 12·35 + 21 ≡ 21 (mod 35), 15² = 225 = 6·35 + 15 ≡ 15 (mod 35), 21·15 = 315 = 9·35 ≡ 0 (mod 35), dan 21 + 15 = 36 ≡ 1 (mod 35). Verifikasi: Φ̄([21]₃₅) = ([1]₅, [0]₇) dan Φ̄([15]₃₅) = ([0]₅, [1]₇). Latihan: Temukan idempoten koordinat dalam ℤ/21ℤ ≅ ℤ/3ℤ × ℤ/7ℤ.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji dekomposisi menjadi dua faktor; kasus k faktor memakai k idempoten ortogonal.</p>
  <h4>Keterkaitan</h4><p>Memberi makna struktural bagi rumus solusi CRT x = b·i + a·j = a·e₁ + b·e₂. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.6; Gallian (ed. 10, 2021), Bab 15.</p>
  </details>
  <details>
  <summary><h3>G. Banyak faktor dan titik evaluasi berbeda</h3></summary>
  <p><strong>Catatan:</strong> Teorema Sisa Cina meluas secara langsung ke k ideal yang saling maksimal berpasangan Iᵢ + Iⱼ = R (i ≠ j).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Teorema Sisa Cina berfaktor banyak pada bilangan bulat serta polinomial atas banyak titik evaluasi.</p>
  <h4>Poin bahasan</h4><p>Jika I₁, …, Iₖ adalah ideal di R yang saling maksimal berpasangan (Iᵢ + Iⱼ = R untuk setiap i ≠ j), maka masing-masing Iᵢ juga saling maksimal terhadap irisan ideal lainnya ⋂_{j≠i} Iⱼ. Dengan induksi atas k, peta r ↦ (r + I₁, …, r + Iₖ) menginduksi isomorfisme R/(I₁ ∩ … ∩ Iₖ) ≅ R/I₁ × … × R/Iₖ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Iᵢ + Iⱼ = R untuk semua i ≠ j, maka ⋂ᵢ₌₁ᵏ Iᵢ = I₁⋯Iₖ dan R/(I₁⋯Iₖ) ≅ ∏ᵢ₌₁ᵏ R/Iᵢ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa koprimalitas setiap pasangan (Iᵢ, Iⱼ) untuk i ≠ j, kalikan atau iriskan semua idealnya, lalu tulis produk hasil baginya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pertama, pada ℤ dengan I₁ = 2ℤ, I₂ = 3ℤ, I₃ = 5ℤ (saling koprimal berpasangan), diperoleh ℤ/30ℤ ≅ ℤ/2ℤ × ℤ/3ℤ × ℤ/5ℤ. Kedua, pada ℚ[x] dengan titik c₁ = 1, c₂ = 2, c₃ = 3, ideal ⟨x − 1⟩, ⟨x − 2⟩, ⟨x − 3⟩ saling koprimal berpasangan sehingga ℚ[x]/⟨(x − 1)(x − 2)(x − 3)⟩ ≅ ℚ × ℚ × ℚ. Verifikasi: evaluasi f(x) = x² pada (1, 2, 3) memberi (1, 4, 9) ∈ ℚ × ℚ × ℚ. Latihan: Tentukan dekomposisi produk untuk ℤ/60ℤ dan hitung kelas yang berkorespondensi dengan ([1]₃, [2]₄, [3]₅).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada jumlah faktor berhingga; produk tak berhingga tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 18 dengan menyatukan evaluasi banyak titik (Bab 12), hasil bagi polinomial (Bab 13), dan Teorema Isomorfisme. Sumber: Dummit &amp; Foote (ed. 3, 2004), §7.6; Judson (2024), §16.3.</p>
  </details>
</details>
