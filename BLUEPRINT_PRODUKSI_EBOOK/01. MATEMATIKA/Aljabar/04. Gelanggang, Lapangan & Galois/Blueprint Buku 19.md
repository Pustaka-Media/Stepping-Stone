<h1>Daerah Integral dan Faktorisasi Tunggal: Daerah Euklides, Daerah Ideal Utama, dan Teorema Bézout</h1>
<h2>Daftar Bab Buku 19</h2>
<details>
<summary><h2>Bab 1: Daerah integral dan keterbagian internal</h2></summary>
  <p><strong>Catatan:</strong> Bab ini menetapkan sifat ketiadaan pembagi nol sebagai dasar hukum pencoretan dan relasi keterbagian internal di dalam daerah integral, tanpa mengasumsikan keberadaan invers perkalian maupun membahas teori bilangan lanjutan.</p>
  <details>
  <summary><h3>A. Pencoretan oleh unsur tak nol</h3></summary>
  <p><strong>Catatan:</strong> Hukum pencoretan dalam daerah integral bertumpu pada ketiadaan pembagi nol, bukan pada keberadaan invers perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hukum pencoretan ab = ac ⇒ b = c untuk a ≠ 0 di dalam daerah integral tanpa membagi kedua ruas.</p>
  <h4>Poin bahasan</h4><p>Dalam gelanggang komutatif bersatuan D dengan 1 ≠ 0, persamaan ab = ac ditulis ulang menjadi a(b − c) = 0. Karena D tidak memiliki pembagi nol dan a ≠ 0, faktor kedua wajib bernilai b − c = 0 sehingga b = c. Argumen ini tetap sah sekalipun a bukan unsur satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu gelanggang komutatif bersatuan D dengan 1_D ≠ 0 disebut daerah integral apabila untuk setiap x, y ∈ D, xy = 0 berakibat x = 0 atau y = 0. Keterbagian a | b berarti terdapat c ∈ D sehingga b = ac.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindahkan semua suku ke satu ruas menjadi ab − ac = 0, faktorkan menjadi a(b − c) = 0 menggunakan sifat distributif, lalu terapkan definisi daerah integral pada a ≠ 0 untuk menyimpulkan b − c = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, dari 6x = 6y diperoleh 6(x − y) = 0; karena ℤ daerah integral dan 6 ≠ 0, maka x − y = 0 sehingga x = y meskipun 6 tidak memiliki invers di ℤ. Sebaliknya, di ℤ/6ℤ berlaku 2·1 ≡ 2·4 (mod 6) padahal 1 ≢ 4 (mod 6). Verifikasi: 2·(1 − 4) = −6 ≡ 0 (mod 6) dengan [2]₆ ≠ [0]₆ dan [3]₆ ≠ [0]₆. Latihan: Buktikan bahwa di ℤ[x], jika (x + 1)f(x) = (x + 1)g(x) maka f(x) = g(x).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pencoretan aditif-distributif di daerah integral; klasifikasi gelanggang berpembagi nol dibahas di Buku 17 dan teori bilangan di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sifat dasar daerah integral dari Buku 17–18 dan menjadi landasan bagi Bab 1B. Sumber: Gallian (ed. 10, 2021), Bab 13; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Pembagi nol merusak pencoretan</h3></summary>
  <p><strong>Catatan:</strong> Kehadiran satu pasangan pembagi nol saja sudah cukup untuk menggagalkan hukum pencoretan secara umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik kegagalan hukum pencoretan di dalam gelanggang hasil bagi dan produk langsung yang bukan daerah integral.</p>
  <h4>Poin bahasan</h4><p>Jika terdapat unsur tak nol a, d dengan ad = 0, maka untuk sebarang b berlaku a(b + d) = ab + ad = ab, walaupun b + d ≠ b. Dalam gelanggang hasil bagi ℤ/nℤ dengan n komposit, faktorisasi n = rs (1 &lt; r, s &lt; n) langsung memproduksi pembagi nol [r]ₙ[s]ₙ = [0]ₙ.</p>
  <h4>Definisi &amp; notasi</h4><p>Unsur tak nol a ∈ R disebut pembagi nol jika terdapat unsur tak nol d ∈ R sehingga ad = 0 atau da = 0. Pada ℤ/nℤ, [a]ₙ adalah pembagi nol jika dan hanya jika 1 &lt; fpb(a, n) &lt; n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan R bukan daerah integral, faktorkan unsur nol secara tak trivial (cari a ≠ 0 dan d ≠ 0 dengan ad = 0), lalu bentuk pasangan b dan c = b + d agar ab = ac tetapi b ≠ c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ/10ℤ, ambil a = [2]₁₀ dan d = [5]₁₀, keduanya tak nol tetapi [2]₁₀[5]₁₀ = [10]₁₀ = [0]₁₀. Akibatnya [2]₁₀·[1]₁₀ = [2]₁₀ dan [2]₁₀·[6]₁₀ = [12]₁₀ = [2]₁₀, namun [1]₁₀ ≠ [6]₁₀. Verifikasi: 2(6 − 1) = 10 ≡ 0 (mod 10). Latihan: Tunjukkan bahwa pencoretan gagal di ℤ/12ℤ untuk faktor pengali [4]₁₂.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada konstruksi penyangkal pencoretan; karakterisasi ideal prima yang menghasilkan hasil bagi daerah integral dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1A dengan batas kegagalan dan mengantar ke relasi keterbagian pada Bab 1C. Sumber: Gallian (ed. 10, 2021), Bab 13; Dummit &amp; Foote (ed. 3, 2004), §8.1.</p>
  </details>
  <details>
  <summary><h3>C. Relasi keterbagian internal</h3></summary>
  <p><strong>Catatan:</strong> Relasi keterbagian a | b adalah relasi reflektif dan transitif pada daerah integral yang menjadi dasar seluruh teori faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan sifat reflektif, transitif, serta kombinasi linear dari relasi keterbagian a | b di dalam daerah integral D.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap a ∈ D berlaku a = a·1 sehingga a | a, 1 | a, dan a | 0. Jika a | b dan b | c, penulisan b = ar dan c = bs menghasilkan c = a(rs), sehingga a | c. Jika a | b dan a | c, maka a | (xb + yc) untuk semua x, y ∈ D.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b ∈ D, ditulis a | b (dibaca a membagi b) apabila terdapat c ∈ D sehingga b = ac. Jika a ≠ 0 dan b = ac, maka c tunggal menurut Bab 1A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap pernyataan keterbagian d | x dengan persamaan eksistensial x = dk untuk suatu k ∈ D, lakukan substitusi atau penjumlahan aljabar, lalu faktorkan d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[i], periksa apakah (1 + i) | (3 + i). Cari k = u + vi ∈ ℤ[i] dengan (1 + i)(u + vi) = 3 + i. Pembagian di ℂ memberi (3 + i)/(1 + i) = (3 + i)(1 − i)/2 = (4 − 2i)/2 = 2 − i ∈ ℤ[i]. Verifikasi: (1 + i)(2 − i) = 2 − i + 2i − i² = 3 + i. Sebaliknya, di ℤ tidak berlaku 0 | 5 karena 0·c = 0 ≠ 5 untuk semua c ∈ ℤ. Latihan: Tunjukkan bahwa di ℤ, jika a | b dan a | c maka a | (5b − 3c).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas ketunggalan faktor maupun FPB; kedua arah keterbagian a | b dan b | a dikaji di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Memperluas penggunaan hukum pencoretan Bab 1A menjadi sifat aljabar keterbagian dan menyiapkan Bab 1D. Sumber: Judson (2024), §18.2; Dummit &amp; Foote (ed. 3, 2004), §8.1.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan hasil kali nol dan batas akar</h3></summary>
  <p><strong>Catatan:</strong> Dalam daerah integral, suatu hasil kali bernilai nol hanya jika salah satu faktornya nol, yang langsung membatasi banyak akar polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan hasil kali faktor nol di daerah integral dan membuktikan polinomial derajat n memiliki paling banyak n akar.</p>
  <h4>Poin bahasan</h4><p>Dari (x − a)(x − b) = 0 di daerah integral D, diperoleh x = a atau x = b. Dengan induksi terhadap derajat n, polinomial tak nol f(x) ∈ D[x] berderajat n mempunyai paling banyak n akar di D karena setiap akar r memfaktorkan f(x) = (x − r)q(x) dengan deg(q) = n − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f(x) ∈ D[x] tak nol dengan deg(f) = n ≥ 0 atas daerah integral D, maka himpunan {r ∈ D : f(r) = 0} memiliki kardinalitas paling banyak n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan persamaan menjadi hasil kali faktor-faktor di D, samakan tiap faktor dengan nol secara terpisah, dan uji setiap kandidat solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, persamaan x² − 1 = 0 difaktorkan menjadi (x − 1)(x + 1) = 0, sehingga akarnya tepat x = 1 dan x = −1 (sebanyak 2 akar). Sebaliknya, di ℤ/8ℤ yang bukan daerah integral, x² − [1]₈ = [0]₈ memiliki empat akar: [1]₈, [3]₈, [5]₈, dan [7]₈. Verifikasi: 3² = 9 ≡ 1 (mod 8), 5² = 25 ≡ 1 (mod 8), 7² = 49 ≡ 1 (mod 8). Latihan: Tentukan semua akar x² − x = 0 di ℤ dan di ℤ/6ℤ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas jumlah akar di daerah integral; eksistensi akar di medan perluasan dibahas di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi pencoretan Bab 1A–1B ke persamaan polinomial dan menyiapkan Bab 1E. Sumber: Gallian (ed. 10, 2021), Bab 13; Judson (2024), §17.2.</p>
  </details>
  <details>
  <summary><h3>E. Terjemahan keterbagian ke inklusi ideal utama</h3></summary>
  <p><strong>Catatan:</strong> Keterbagian antar-unsur berkorespondensi secara terbalik dengan inklusi ideal utama yang dibangkitkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan relasi a | b menjadi inklusi terbalik ⟨b⟩ ⊆ ⟨a⟩ sehingga argumen keterbagian dapat dilakukan lewat teori ideal.</p>
  <h4>Poin bahasan</h4><p>Ideal utama ⟨a⟩ = {ar : r ∈ D} memuat seluruh kelipatan a. Pernyataan a | b berarti b ∈ ⟨a⟩, yang setara dengan seluruh kelipatan b juga berada di dalam ⟨a⟩, yakni ⟨b⟩ ⊆ ⟨a⟩. Dengan demikian pembagi lebih kecil menghasilkan ideal yang lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Ideal utama yang dibangkitkan oleh a ∈ D ditulis ⟨a⟩ = aD = {ar : r ∈ D}. Hubungan dasarnya adalah a | b ⇔ b ∈ ⟨a⟩ ⇔ ⟨b⟩ ⊆ ⟨a⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan a | b lewat ideal, tunjukkan b ∈ ⟨a⟩ atau ⟨b⟩ ⊆ ⟨a⟩; sebaliknya untuk menolak a | b, tunjukkan b ∉ ⟨a⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, 6 | 18 karena 18 = 6·3 ∈ 6ℤ, dan memang 18ℤ = {…, −18, 0, 18, 36, …} ⊆ {…, −6, 0, 6, 12, 18, …} = 6ℤ. Sebaliknya, 4 ∤ 18 karena 18 ∉ 4ℤ, sehingga 18ℤ ⊈ 4ℤ. Verifikasi: 18 = 4·4 + 2 dengan sisa 2 ≠ 0. Latihan: Terjemahkan relasi (x − 1) | (x² − 1) di ℚ[x] ke dalam bahasa inklusi ideal utama.</p>
  <h4>Batas Cakupan</h4><p>Belum mengasumsikan bahwa semua ideal di D bersifat utama; pembahasan daerah ideal utama dimulai di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ideal utama dari Buku 18 ke teori keterbagian dan menjadi dasar bagi Bab 2A. Sumber: Judson (2024), §18.2; Dummit &amp; Foote (ed. 3, 2004), §8.2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Unsur satuan dan sekawan (asosiat)</h2></summary>
  <p><strong>Catatan:</strong> Bab ini merumuskan unsur satuan dan relasi sekawan agar ketunggalan pembagi dan faktorisasi dinyatakan secara tepat hingga perkalian unsur satuan, sebelum mendefinisikan FPB pada Bab 3.</p>
  <details>
  <summary><h3>A. Unsur satuan dan pembagi satu</h3></summary>
  <p><strong>Catatan:</strong> Unsur satuan adalah unsur yang memiliki invers perkalian di dalam D, yang tepat setara dengan membagi 1_D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi himpunan unsur satuan D× di berbagai daerah integral menggunakan syarat u | 1_D dan persamaan normanya.</p>
  <h4>Poin bahasan</h4><p>Unsur u ∈ D adalah unsur satuan jika ada v ∈ D dengan uv = 1_D, yang berarti u | 1_D. Himpunan semua unsur satuan D× membentuk grup terhadap perkalian. Dalam bahasa ideal, u ∈ D× jika dan hanya jika ⟨u⟩ = D.</p>
  <h4>Definisi &amp; notasi</h4><p>Grup unsur satuan dari daerah integral D dilambangkan D× = {u ∈ D : ∃v ∈ D, uv = 1_D}. Invers perkalian u⁻¹ bersifat tunggal berdasarkan hukum pencoretan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari D×, selesaikan persamaan uv = 1_D di dalam D (atau terapkan fungsi ukuran/norma multiplikatif untuk membatasi kandidat u).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, uv = 1 memaksa u = ±1, sehingga ℤ× = {1, −1}. Di ℤ[x], karena deg(fg) = deg(f) + deg(g), syarat f(x)g(x) = 1 menuntut deg(f) = deg(g) = 0 dan konstanta f₀g₀ = 1 di ℤ, sehingga (ℤ[x])× = {1, −1}, sedangkan di ℚ[x] diperoleh (ℚ[x])× = ℚ \ {0}. Verifikasi: 3 ∈ (ℚ[x])× karena 3·(1/3) = 1, tetapi 3 ∉ (ℤ[x])× karena 1/3 ∉ ℤ[x]. Latihan: Tentukan seluruh unsur satuan dalam ℤ[√2] yang berbentuk a + b√2 dengan a² − 2b² = ±1 untuk |a|, |b| ≤ 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklasifikasi grup unsur satuan lapangan bilangan aljabar secara umum (misalnya Teorema Satuan Dirichlet).</p>
  <h4>Keterkaitan</h4><p>Mempersempit keterbagian Bab 1E pada kasus ⟨u⟩ = D dan menyiapkan relasi sekawan pada Bab 2B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Sekawan sebagai relasi ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Dua unsur yang berbeda hanya oleh faktor unsur satuan berperilaku identik dalam seluruh sifat keterbagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan relasi sekawan (a ~ b) adalah relasi ekuivalensi pada D dan mempertahankan keterbagian.</p>
  <h4>Poin bahasan</h4><p>Unsur a dan b disebut sekawan (asosiat) jika b = ua untuk suatu u ∈ D×. Sifat reflektif memakai u = 1, simetris memakai u⁻¹, dan transitif memakai hasil kali u₁u₂ ∈ D×. Jika a ~ b, maka a | c ⇔ b | c dan c | a ⇔ c | b.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi sekawan ditulis a ~ b, yang berarti terdapat u ∈ D× sehingga b = ua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan a ~ b, cari u ∈ D× dan verifikasi b = ua; untuk membuktikan a ≁ b, periksa hasil bagi b/a di medan pecahan dan tunjukkan nilainya bukan unsur satuan di D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[i] dengan (ℤ[i])× = {±1, ±i}, unsur 2 + 3i sekawan dengan −3 + 2i karena i(2 + 3i) = −3 + 2i, dengan −2 − 3i = (−1)(2 + 3i), dan dengan 3 − 2i = (−i)(2 + 3i). Sebaliknya, 2 + 3i dan 2 − 3i tidak sekawan di ℤ[i] karena (2 − 3i)/(2 + 3i) = (−5 − 12i)/13 ∉ ℤ[i]. Verifikasi: (−i)(2 + 3i) = −2i − 3i² = 3 − 2i. Latihan: Tentukan semua unsur yang sekawan dengan 2x − 4 di ℚ[x] dan di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada daerah integral komutatif; kasus tak komutatif dibedakan menjadi sekawan kiri dan kanan.</p>
  <h4>Keterkaitan</h4><p>Memakai grup D× dari Bab 2A untuk mendefinisikan kesamaan hingga satuan dan menyiapkan Bab 2C. Sumber: Judson (2024), §18.2; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>C. Keterbagian dua arah dan persamaan ideal</h3></summary>
  <p><strong>Catatan:</strong> Di dalam daerah integral, dua unsur saling membagi jika dan hanya jika keduanya sekawan atau membangkitkan ideal utama yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ekuivalensi antara a | b dan b | a, a ~ b, serta ⟨a⟩ = ⟨b⟩ di daerah integral D.</p>
  <h4>Poin bahasan</h4><p>Jika a | b dan b | a, maka b = ua dan a = vb, sehingga a = (uv)a. Bila a = 0 maka b = 0 dan a ~ b dengan u = 1; bila a ≠ 0 maka pencoretan Bab 1A memberi uv = 1, sehingga u ∈ D× dan a ~ b. Sebaliknya, b = ua langsung memberi ⟨b⟩ = ⟨a⟩.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b ∈ D berlaku tiga pernyataan ekuivalen: (1) a | b dan b | a; (2) a ~ b; (3) ⟨a⟩ = ⟨b⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pencoretan Bab 1A pada a = uva untuk membuktikan uv = 1; jika berada di gelanggang berpembagi nol, waspadai bahwa ⟨a⟩ = ⟨b⟩ belum tentu memaksa a ~ b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], ambil f(x) = 2x + 6 dan g(x) = x + 3. Karena g = (1/2)f dan f = 2g dengan 2, 1/2 ∈ (ℚ[x])×, maka f | g, g | f, f ~ g, dan ⟨2x + 6⟩ = ⟨x + 3⟩. Sebaliknya, di ℤ[x] di mana 1/2 bukan unsur satuan, f = 2x + 6 tidak membagi g = x + 3 sehingga ⟨2x + 6⟩ ⊊ ⟨x + 3⟩. Verifikasi: jika (2x + 6)h(x) = x + 3 di ℤ[x], koefisien utama memberi 2h₀ = 1 yang mustahil di ℤ. Latihan: Periksa apakah ⟨4 + 4i⟩ = ⟨4 − 4i⟩ di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Syarat ketiadaan pembagi nol esensial; pada gelanggang umum seperti ℤ/6ℤ, ⟨2⟩ = ⟨4⟩ meskipun 2 tidak sekawan dengan 4.</p>
  <h4>Keterkaitan</h4><p>Menyatukan inklusi ideal Bab 1E dan sekawan Bab 2B, serta menjadi dasar ketunggalan FPB di Bab 3B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi wakil kelas sekawan</h3></summary>
  <p><strong>Catatan:</strong> Memilih satu wakil baku dari tiap kelas sekawan menghilangkan ambiguitas tanda atau faktor konstanta saat menuliskan FPB dan faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan konvensi pemilihan wakil kanonik pada kelas sekawan di ℤ, F[x], dan ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Setiap kelas sekawan memiliki banyak anggota sebanyak |D×|. Di ℤ (satuan ±1), kita memilih wakil tak negatif; di F[x] (satuan F×), kita memilih polinomial monik (koefisien utama 1) untuk unsur tak nol; di ℤ[i] (satuan ±1, ±i), kita memilih unsur di kuadran pertama (Re &gt; 0, Im ≥ 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Wakil kanonik dari kelas sekawan [a]~ adalah unsur baku yang dipilih secara tunggal menurut aturan domain: a ≥ 0 di ℤ, koefisien utama 1 (monik) di F[x], dan Re(z) &gt; 0, Im(z) ≥ 0 di ℤ[i].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi faktor satuan u ∈ D× pada unsur a ≠ 0, kalikan a dengan u⁻¹ agar memenuhi syarat kanonik domain tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], kelas sekawan dari f(x) = 3x² − 6x + 12 dinormalisasi dengan mengalikan invers koefisien utama 1/3 ∈ ℚ× menjadi polinomial monik x² − 2x + 4. Di ℤ[i], unsur −2 + 5i berada di kuadran kedua; kalikan dengan −i ∈ (ℤ[i])× untuk memindahkannya ke kuadran pertama: (−i)(−2 + 5i) = 5 + 2i (Re = 5 &gt; 0, Im = 2 ≥ 0). Verifikasi: (5 + 2i)·i = −2 + 5i. Latihan: Tentukan wakil kanonik kuadran pertama bagi −3 − 4i di ℤ[i] dan wakil monik bagi −(1/2)x³ + 3x − 1 di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Normalisasi hanya memudahkan penulisan; dalam daerah integral abstrak tidak selalu tersedia aturan tanda alami.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kelas sekawan Bab 2B untuk standarisasi jawaban pada Bab 3 dan Bab 6D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Unsur satuan dan derajat polinomial</h3></summary>
  <p><strong>Catatan:</strong> Pada gelanggang polinomial atas daerah integral D, derajat bersifat aditif terhadap perkalian sehingga seluruh unsur satuan berada pada derajat nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aditivitas derajat di D[x] untuk menentukan unsur satuan dan membatasi kemungkinan faktorisasi polinomial.</p>
  <h4>Poin bahasan</h4><p>Karena D tidak memiliki pembagi nol, hasil kali koefisien utama dua polinomial tak nol aₙxⁿ dan bₘxᵐ selalu tak nol, sehingga deg(fg) = deg(f) + deg(g). Akibatnya, jika fg = 1, maka deg(f) + deg(g) = 0 sehingga deg(f) = deg(g) = 0 dan f, g ∈ D×.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f, g ∈ D[x] tak nol atas daerah integral D berlaku deg(fg) = deg(f) + deg(g) dan (D[x])× = D×.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan suatu polinomial f ∈ D[x] tak tereduksi atau tidak sekawan dengan g, bandingkan deg(f) dan deg(g) serta gunakan rumus aditivitas derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di (ℤ/4ℤ)[x] yang koefisiennya bukan daerah integral, (2x + 1)(2x + 1) = 4x² + 4x + 1 = 1, sehingga 2x + 1 berderajat 1 merupakan unsur satuan! Sebaliknya, di ℤ[x] atau 𝔽₂[x], derajat hasil kali selalu jumlah derajat, sehingga (ℤ[x])× = {±1} dan (𝔽₂[x])× = {1}. Verifikasi: di ℤ/4ℤ, 2·2 = 4 ≡ 0 dan 2 + 2 = 4 ≡ 0, sehingga (2x + 1)² = 1. Latihan: Tentukan apakah 3x + 2 merupakan unsur satuan di (ℤ/9ℤ)[x] dan jelaskan mengapa hal itu mustahil di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas polinomial berkoefisien gelanggang tak komutatif atau deret pangkat formal.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian unsur satuan Bab 2 dan menyiapkan struktur derajat untuk Bab 8 serta Bab 14–16. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.1; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: FPB dan KPK sebagai sifat semesta</h2></summary>
  <p><strong>Catatan:</strong> Bab ini mendefinisikan faktor persekutuan terbesar (FPB) dan kelipatan persekutuan terkecil (KPK) secara abstrak lewat dua syarat keterbagian, tanpa bergantung pada algoritma Euklides maupun faktorisasi prima.</p>
  <details>
  <summary><h3>A. Dua syarat definisi FPB</h3></summary>
  <p><strong>Catatan:</strong> FPB tidak didefinisikan lewat besar bilangan, melainkan lewat syarat pembagi bersama dan sifat universal terhadap semua pembagi bersama lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah suatu unsur d adalah FPB dari a dan b dalam daerah integral D menggunakan dua aksioma keterbagian.</p>
  <h4>Poin bahasan</h4><p>Unsur d ∈ D disebut FPB dari a dan b jika: (1) d | a dan d | b (pembagi persekutuan); (2) untuk setiap c ∈ D yang memenuhi c | a dan c | b, berlaku c | d (terbesar dalam urutan keterbagian). Syarat kedua menggantikan urutan '&lt;' di ℤ yang tidak tersedia di gelanggang umum.</p>
  <h4>Definisi &amp; notasi</h4><p>FPB(a, b) = d berarti d | a, d | b, dan (∀c ∈ D, c | a ∧ c | b ⇒ c | d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa syarat (1) dengan menuliskan a = dq₁ dan b = dq₂; lalu periksa syarat (2) dengan mengambil pembagi persekutuan sembarang c dan membuktikan c | d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, uji d = −6 sebagai FPB dari 12 dan 18. Syarat (1): −6 | 12 (12 = (−6)(−2)) dan −6 | 18 (18 = (−6)(−3)). Syarat (2): jika c | 12 dan c | 18, maka c membagi kombinasi linear 18(1) + 12(−1) = 6, sehingga c | −6. Jadi −6 maupun 6 sama-sama memenuhi definisi FPB(12, 18). Verifikasi: pembagi persekutuan positif {1, 2, 3, 6} seluruhnya membagi −6. Latihan: Tunjukkan bahwa d = 2 bukan FPB dari 12 dan 18 dengan menampilkan pembagi persekutuan c yang gagal membagi 2.</p>
  <h4>Batas Cakupan</h4><p>Definisi ini belum menjamin eksistensi FPB di sembarang daerah integral (dibahas di Bab 4E dan Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menggunakan relasi keterbagian Bab 1C untuk mendefinisikan FPB dan menyiapkan pembuktian ketunggalan pada Bab 3B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>B. Ketunggalan FPB hingga unsur satuan</h3></summary>
  <p><strong>Catatan:</strong> Jika FPB dari dua unsur ada di dalam daerah integral, maka semua kandidat FPB saling sekawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketunggalan FPB hingga perkalian unsur satuan langsung dari dua syarat definisi.</p>
  <h4>Poin bahasan</h4><p>Misalkan d₁ dan d₂ keduanya memenuhi definisi FPB(a, b). Karena d₁ adalah pembagi persekutuan dan d₂ terbesar, berlaku d₁ | d₂. Secara simetris, karena d₂ pembagi persekutuan dan d₁ terbesar, berlaku d₂ | d₁. Berdasarkan Bab 2C, keterbagian dua arah memaksa d₁ ~ d₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d₁ dan d₂ adalah FPB dari a dan b di daerah integral D, maka d₁ ~ d₂ (yakni d₂ = ud₁ untuk suatu u ∈ D×).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan syarat (2) definisi FPB secara bergantian pada d₁ dan d₂ untuk memperoleh d₁ | d₂ dan d₂ | d₁, lalu simpulkan d₁ ~ d₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], f(x) = x² − 1 dan g(x) = x² − 2x + 1 memiliki pembagi persekutuan d₁ = x − 1 dan d₂ = 3x − 3. Keduanya membagi f dan g, dan setiap pembagi persekutuan c membagi (f − g) = 2x − 2 = 2(x − 1), sehingga c | d₁ dan c | d₂. Akibatnya d₁ | d₂ (3x − 3 = 3(x − 1)) dan d₂ | d₁ (x − 1 = (1/3)(3x − 3)), sehingga d₁ ~ d₂. Verifikasi: 3 ∈ (ℚ[x])×. Latihan: Buktikan ketunggalan FPB(a, b) di ℤ[i] bila ada dua kandidat d₁ dan d₂.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan ketunggalan jika ada; tidak membuktikan bahwa FPB selalu eksis.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2C dan Bab 3A, serta melandasi konvensi penulisan FPB pada Bab 3C–3D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>C. Definisi dan ketunggalan KPK</h3></summary>
  <p><strong>Catatan:</strong> Kelipatan persekutuan terkecil (KPK) adalah versi dual dari FPB dengan membalik arah seluruh panah keterbagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dan menguji KPK(a, b) di daerah integral menggunakan dua syarat keterbagian.</p>
  <h4>Poin bahasan</h4><p>Unsur m ∈ D disebut KPK dari a dan b apabila: (1) a | m dan b | m (kelipatan persekutuan); (2) untuk setiap k ∈ D yang memenuhi a | k dan b | k, berlaku m | k. Dengan argumen dual terhadap Bab 3B, jika m₁ dan m₂ sama-sama KPK(a, b), maka m₁ | m₂ dan m₂ | m₁ sehingga m₁ ~ m₂.</p>
  <h4>Definisi &amp; notasi</h4><p>KPK(a, b) = m berarti a | m, b | m, dan (∀k ∈ D, a | k ∧ b | k ⇒ m | k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan m adalah KPK(a, b), verifikasi a | m dan b | m, lalu tunjukkan sembarang kelipatan persekutuan k pasti habis dibagi m (atau hubungkan dengan ⟨a⟩ ∩ ⟨b⟩ = ⟨m⟩).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, untuk a = 12 dan b = 18, m = 36 memenuhi 12 | 36 (36 = 12·3) dan 18 | 36 (36 = 18·2). Jika 12 | k dan 18 | k, maka k ∈ 12ℤ ∩ 18ℤ = 36ℤ, sehingga 36 | k. Wakil sekawan lainnya adalah −36. Verifikasi: 12ℤ ∩ 18ℤ berisi {…, −36, 0, 36, 72, …} = 36ℤ. Latihan: Tentukan KPK monik dari x² − 1 dan (x − 1)² di ℚ[x] dan verifikasi syarat kedua untuk kelipatan x³ − x² − x + 1.</p>
  <h4>Batas Cakupan</h4><p>Relasi hasil kali FPB(a, b)·KPK(a, b) ~ ab yang bergantung pada faktorisasi tunggal ditunda hingga Bab 13D.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan dual bagi Bab 3A–3B dan menyiapkan penerjemahan ideal pada Bab 3D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; §8.3.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan FPB dan KPK dengan ideal</h3></summary>
  <p><strong>Catatan:</strong> Keberadaan FPB dan KPK dalam ideal utama berkaitan langsung dengan penjumlahan dan irisan ideal ⟨a⟩ + ⟨b⟩ dan ⟨a⟩ ∩ ⟨b⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan syarat FPB dan KPK ke dalam bahasa ideal utama ⟨a⟩ + ⟨b⟩ = ⟨d⟩ dan ⟨a⟩ ∩ ⟨b⟩ = ⟨m⟩.</p>
  <h4>Poin bahasan</h4><p>Jika ideal jumlah ⟨a⟩ + ⟨b⟩ merupakan ideal utama ⟨d⟩, maka a, b ∈ ⟨d⟩ memberi d | a dan d | b; lebih jauh, d = ax + by ∈ ⟨a⟩ + ⟨b⟩ berarti setiap c yang membagi a dan b pasti membagi d, sehingga d = FPB(a, b). Secara dual, ⟨a⟩ ∩ ⟨b⟩ = ⟨m⟩ tepat menyatakan m = KPK(a, b).</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila ⟨a⟩ + ⟨b⟩ = ⟨d⟩, maka d = FPB(a, b). Apabila ⟨a⟩ ∩ ⟨b⟩ = ⟨m⟩, maka m = KPK(a, b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan FPB atau KPK lewat ideal, periksa apakah ⟨a⟩ + ⟨b⟩ atau ⟨a⟩ ∩ ⟨b⟩ dapat disederhanakan menjadi satu pembangkit ⟨d⟩ atau ⟨m⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, ⟨12⟩ + ⟨18⟩ = {12x + 18y : x, y ∈ ℤ} = 6ℤ = ⟨6⟩ karena 6 = 18(1) + 12(−1) dan 6 membagi 12 maupun 18; jadi FPB(12, 18) = 6. Sementara itu ⟨12⟩ ∩ ⟨18⟩ = 36ℤ = ⟨36⟩ memberi KPK(12, 18) = 36. Verifikasi: 12·(−1) + 18·(1) = 6 ∈ ⟨12⟩ + ⟨18⟩. Latihan: Tunjukkan bahwa di ℤ[x], ⟨2, x⟩ tidak bisa ditulis sebagai ⟨d⟩, dan simpulkan bagaimana implikasinya terhadap kombinasi Bézout bagi 2 dan x.</p>
  <h4>Batas Cakupan</h4><p>Hati-hati: FPB(a, b) bisa saja ada di UFD meskipun ⟨a⟩ + ⟨b⟩ bukan ideal utama (lihat Bab 4E dan Bab 13E).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1E dan Bab 3A–3C sebagai jembatan langsung menuju kombinasi Bézout pada Bab 4. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1–§8.2.</p>
  </details>
  <details>
  <summary><h3>E. Kasus salah satu atau kedua unsur bernilai nol</h3></summary>
  <p><strong>Catatan:</strong> Kasus batas yang melibatkan unsur nol tetap terdefinisi konsisten oleh dua aksioma keterbagian, kecuali FPB(0, 0) = 0 yang perlu diperhatikan secara khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan FPB(a, 0), FPB(0, 0), dan KPK(a, 0) secara tepat langsung dari definisi.</p>
  <h4>Poin bahasan</h4><p>Karena setiap c ∈ D membagi 0 (0 = c·0), pembagi persekutuan dari a dan 0 hanyalah pembagi dari a. Pembagi terbesar dari a adalah a sendiri, sehingga FPB(a, 0) ~ a. Khusus untuk a = b = 0, setiap c membagi 0, dan 0 adalah satu-satunya unsur yang habis dibagi oleh semua c, sehingga FPB(0, 0) = 0. Untuk KPK(a, 0), satu-satunya kelipatan 0 adalah 0, sehingga KPK(a, 0) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam setiap daerah integral D: FPB(a, 0) ~ a untuk semua a ∈ D, FPB(0, 0) = 0, dan KPK(a, 0) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pisahkan kasus nol sebelum menjalankan algoritma pembagian atau menuliskan FPB dalam penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, FPB(−7, 0) = 7 (karena pembagi bersama −7 dan 0 adalah {±1, ±7} dan 7 | −7 maupun −7 | 7), sedangkan KPK(−7, 0) = 0. Di ℚ[x], FPB(2x + 4, 0) = x + 2 (setelah dinormalisasi monik) dan ⟨2x + 4⟩ + ⟨0⟩ = ⟨x + 2⟩. Verifikasi: 0 = 0·(x + 2) dan setiap c | (2x + 4) memenuhi c | (x + 2). Latihan: Periksa kesahihan syarat (1) dan (2) definisi FPB untuk pasangan (0, 0) di ℤ.</p>
  <h4>Batas Cakupan</h4><p>Menghindari pembagian oleh FPB(0, 0) = 0 dalam rumus pembagian bersisa atau normalisasi.</p>
  <h4>Keterkaitan</h4><p>Menutup kasus batas Bab 3 dan mencegah galat pembagian nol pada Bab 5 dan Bab 6. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Kombinasi Bézout dan ideal berpembangkit dua unsur</h2></summary>
  <p><strong>Catatan:</strong> Bab ini mengkaji kapan FPB(a, b) dapat dinyatakan sebagai kombinasi linear ax + by (identitas Bézout), beserta keterbatasannya pada daerah integral yang bukan PID.</p>
  <details>
  <summary><h3>A. Ideal kombinasi linear dua unsur</h3></summary>
  <p><strong>Catatan:</strong> Himpunan semua kombinasi linear ax + by di D membentuk ideal dua sisi ⟨a, b⟩ yang memuat baik a maupun b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan I = {ax + by : x, y ∈ D} merupakan ideal terkecil di D yang memuat a dan b.</p>
  <h4>Poin bahasan</h4><p>Untuk sebarang dua unsur I = ax₁ + by₁ dan ax₂ + by₂, selisihnya adalah a(x₁ − x₂) + b(y₁ − y₂) ∈ I, dan perkalian dengan r ∈ D memberi r(ax₁ + by₁) = a(rx₁) + b(ry₁) ∈ I. Karena a = a·1 + b·0 ∈ I dan b = a·0 + b·1 ∈ I, maka I = ⟨a, b⟩ = ⟨a⟩ + ⟨b⟩.</p>
  <h4>Definisi &amp; notasi</h4><p>Ideal berpembangkit dua unsur adalah ⟨a, b⟩ = {ax + by : x, y ∈ D} = ⟨a⟩ + ⟨b⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan suatu unsur d berada dalam ⟨a, b⟩, cukup tampilkan sepasang pengali x, y ∈ D dengan d = ax + by.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, ambil a = 15 dan b = 21. Ideal ⟨15, 21⟩ memuat 15(3) + 21(−2) = 45 − 42 = 3. Karena 3 membagi 15 (15 = 3·5) dan 21 (21 = 3·7), setiap kombinasi 15x + 21y habis dibagi 3, sehingga ⟨15, 21⟩ = ⟨3⟩. Verifikasi: 15·3 + 21·(−2) = 45 − 42 = 3. Latihan: Tunjukkan bahwa di ℚ[x], polinomial 1 berada di dalam ideal ⟨x² + 1, x − 1⟩ dengan menuliskan kombinasi linearnya secara eksplisit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan bahwa setiap ⟨a, b⟩ selalu dapat direduksi menjadi satu pembangkit ⟨d⟩ (lihat Bab 4E).</p>
  <h4>Keterkaitan</h4><p>Memperdalam kaitan ideal Bab 3D dan menyiapkan syarat identitas Bézout pada Bab 4B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1–§8.2; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>B. Pembangkit ideal utama menghasilkan FPB</h3></summary>
  <p><strong>Catatan:</strong> Jika ideal ⟨a, b⟩ berupa ideal utama ⟨d⟩, maka pembangkit d otomatis merupakan FPB(a, b) dan memenuhi identitas Bézout d = ax + by.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema kombinasi Bézout apabila ⟨a, b⟩ = ⟨d⟩ di daerah integral D.</p>
  <h4>Poin bahasan</h4><p>Dari ⟨a, b⟩ = ⟨d⟩ diperoleh dua arah informasi: (1) a, b ∈ ⟨d⟩ memberi d | a dan d | b; (2) d ∈ ⟨a, b⟩ memberi d = ax + by untuk suatu x, y ∈ D. Jika c | a dan c | b, maka c membagi kombinasi linear ax + by = d, sehingga d memenuhi kedua syarat FPB(a, b).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ⟨a, b⟩ = ⟨d⟩, maka d = FPB(a, b) dan terdapat x, y ∈ D sehingga ax + by = d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari pembangkit tunggal d dari ⟨a, b⟩, baca persamaan d = ax + by dari keanggotaan d ∈ ⟨a, b⟩, lalu simpulkan d = FPB(a, b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], misalkan a = x² − 1 dan b = x² − x − 2. Karena b = (x − 2)(x + 1) dan a = (x − 1)(x + 1), kita peroleh a − b = (x² − 1) − (x² − x − 2) = x + 1 ∈ ⟨a, b⟩. Selanjutnya a = (x − 1)(x + 1) ∈ ⟨x + 1⟩ dan b = (x − 2)(x + 1) ∈ ⟨x + 1⟩, sehingga ⟨a, b⟩ = ⟨x + 1⟩. Jadi FPB(a, b) = x + 1 dengan koefisien Bézout x₀ = 1, y₀ = −1. Verifikasi: 1·(x² − 1) + (−1)·(x² − x − 2) = x + 1. Latihan: Tentukan FPB dan koefisien Bézout dari 35 dan 49 di ℤ.</p>
  <h4>Batas Cakupan</h4><p>Teorema ini memberi syarat cukup: ⟨a, b⟩ = ⟨d⟩ cukup untuk FPB dan Bézout, tetapi konversnya tidak berlaku bila ⟨a, b⟩ bukan utama.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4A untuk menghasilkan identitas Bézout yang dipakai di Bab 4C dan Bab 6. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1–§8.2.</p>
  </details>
  <details>
  <summary><h3>C. Saling prima dan persamaan satuan</h3></summary>
  <p><strong>Catatan:</strong> Dalam domain Bézout (termasuk ED dan PID), dua unsur saling prima jika dan hanya jika kombinasi linear keduanya menghasilkan 1_D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesalingprimaan (FPB(a, b) ~ 1) menggunakan persamaan ax + by = 1_D dan menurunkan Lema Euklides untuk domain Bézout.</p>
  <h4>Poin bahasan</h4><p>Jika ax + by = 1_D, setiap pembagi persekutuan c dari a dan b wajib membagi 1_D sehingga c ∈ D×; jadi FPB(a, b) ~ 1_D di sebarang daerah integral. Selain itu, jika ax + by = 1 dan a | bc, maka c = c(ax + by) = a(cx) + (bc)y habis dibagi a (Lema Euklides). Namun pada daerah integral non-Bézout seperti ℤ[x], FPB(2, x) = 1 tidak menghasilkan 2f + xg = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan ax + by = 1_D selalu menyiratkan FPB(a, b) ~ 1_D, sedangkan kebalikannya berlaku apabila ⟨a, b⟩ = ⟨1_D⟩ (yakni a dan b saling maksimal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan FPB(a, b) = 1 di sebarang domain, cukup temukan x, y ∈ D dengan ax + by = 1. Untuk membuktikan a | bc dari ax + by = 1 dan a | bc, kalikan c dengan ax + by.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, karena 14(−2) + 9(3) = −28 + 27 = −1, kalikan −1 menjadi 14(2) + 9(−3) = 1, sehingga FPB(14, 9) = 1. Jika diketahui 14 | 9c, maka c = c(14·2 + 9·(−3)) = 14(2c) + (9c)(−3) langsung habis dibagi 14. Verifikasi: untuk c = 28, 14 | 9·28 = 252 dan 252 = 14·18. Latihan: Gunakan identitas Bézout untuk membuktikan bahwa jika FPB(a, b) = 1 di ED maka FPB(a, b²) = 1.</p>
  <h4>Batas Cakupan</h4><p>Memisahkan saling prima (FPB = 1) dari saling maksimal (⟨a, b⟩ = D); perbedaan keduanya dikaji lebih lanjut di Bab 4E dan Bab 13E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4B dengan teori ideal maksimal Buku 18 dan membekali pembuktian Bab 6F dan Bab 10C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>D. Koefisien Bézout tidak tunggal</h3></summary>
  <p><strong>Catatan:</strong> Meskipun FPB tunggal hingga unsur satuan, pasangan pengali (x, y) dalam ax + by = d memiliki tak hingga banyaknya solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan seluruh keluarga pasangan koefisien Bézout dari satu solusi khusus (x₀, y₀) dan mengenali hubungan parametriknya.</p>
  <h4>Poin bahasan</h4><p>Jika ax₀ + by₀ = d dengan a, b ≠ 0 dan d = FPB(a, b), maka untuk setiap t ∈ D, pasangan x = x₀ + t(b/d) dan y = y₀ − t(a/d) juga memenuhi ax + by = ax₀ + by₀ + t(ab/d − ab/d) = d. Di dalam daerah Euklides seperti F[x], hanya terdapat satu pasangan koefisien berderajat minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga solusi Bézout dari ax₀ + by₀ = d adalah x(t) = x₀ + t(b/d), y(t) = y₀ − t(a/d) untuk sebarang t ∈ D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Temukan satu solusi (x₀, y₀), hitung a' = a/d dan b' = b/d, lalu geser (x₀, y₀) dengan kelipatan (b', −a') untuk mendapatkan perwakilan terkecil atau positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk 15x + 21y = 3 di ℤ (dengan d = 3, a/d = 5, b/d = 7), satu solusi adalah (x₀, y₀) = (3, −2). Dengan parameter t ∈ ℤ, semua solusi berbentuk x = 3 + 7t, y = −2 − 5t. Untuk t = −1 diperoleh solusi lain (x, y) = (−4, 3). Verifikasi: 15(−4) + 21(3) = −60 + 63 = 3. Latihan: Dari 14·2 + 9·(−3) = 1, tentukan pasangan (x, y) lain sehingga x berada di rentang −10 ≤ x ≤ 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi bilangan bulat linear secara umum; fokus pada ketidaktunggalan pengali Bézout.</p>
  <h4>Keterkaitan</h4><p>Mencegah anggapan keliru bahwa algoritma Euklides diperluas (Bab 6) hanya punya satu jawaban benar. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1.</p>
  </details>
  <details>
  <summary><h3>E. Batas FPB tanpa identitas Bézout</h3></summary>
  <p><strong>Catatan:</strong> Keberadaan FPB(a, b) tidak menjamin adanya kombinasi Bézout ax + by = FPB(a, b) di luar kelas PID dan domain Bézout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan contoh konkret di mana FPB(a, b) = 1 tetapi persamaan ax + by = 1 tidak mempunyai solusi di dalam domain.</p>
  <h4>Poin bahasan</h4><p>Di gelanggang polinomial koefisien bulat ℤ[x], unsur 2 dan x tidak memiliki pembagi bersama non-unit (karena 2 hanya terbagi oleh ±1, ±2 dan x hanya terbagi oleh ±1, ±x), sehingga FPB(2, x) = 1. Namun setiap kombinasi 2f(x) + xg(x) memiliki suku konstanta genap 2f(0), sehingga tidak pernah sama dengan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Di ℤ[x], FPB(2, x) = 1 tetapi 1 ∉ ⟨2, x⟩, sehingga ⟨2, x⟩ bukan ideal utama dan identitas Bézout gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan identitas Bézout gagal bagi pasangan (a, b) yang ber-FPB 1, evaluasi ⟨a, b⟩ di titik atau homomorfisme hasil bagi tertentu dan tunjukkan 1 tidak terjangkau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil a = 2 dan b = x di ℤ[x]. Pembagi 2 di ℤ[x] adalah {±1, ±2} dan pembagi x adalah {±1, ±x}, jadi FPB(2, x) = 1. Andai ada f, g ∈ ℤ[x] sehingga 2f(x) + xg(x) = 1, substitusi x = 0 menghasilkan 2f(0) = 1 di ℤ, yang mustahil. Verifikasi: ⟨2, x⟩ adalah ideal sejati karena (ℤ[x])/⟨2, x⟩ ≅ ℤ/2ℤ ≠ {0}. Latihan: Tunjukkan bahwa di ℤ[x], FPB(3, x² + 1) = 1 tetapi identitas Bézout juga gagal.</p>
  <h4>Batas Cakupan</h4><p>Contoh di atas sekaligus membuktikan ℤ[x] bukan PID (dikaji tuntas di Bab 18B); belum membahas UFD di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan batas tegas sebelum masuk ke daerah Euklides pada Bab 5. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.2; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Daerah Euklides dan penurunan ukuran</h2></summary>
  <p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi norma Euklides sebagai ukuran keterbagian yang menjamin algoritma pembagian bersisa selalu berakhir dan mempertahankan FPB.</p>
  <details>
  <summary><h3>A. Aksioma pembagian Euklides</h3></summary>
  <p><strong>Catatan:</strong> Daerah Euklides adalah daerah integral yang dilengkapi fungsi ukuran bernilai bilangan bulat tak negatif untuk melakukan pembagian bersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah suatu fungsi ukuran N : D \ {0} → ℤ≥0 memenuhi aksioma pembagian bersisa di daerah integral D.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap a, b ∈ D dengan b ≠ 0, harus terdapat hasil bagi q dan sisa r di D sehingga a = bq + r, dengan r = 0 atau N(r) &lt; N(b). Perhatikan bahwa Dummit &amp; Foote mendefinisikan N : D → ℤ≥0 dengan N(0) = 0 dan tidak selalu mensyaratkan N(a) ≤ N(ab) pada aksioma awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah integral D adalah daerah Euklides (ED) jika ada fungsi N : D \ {0} → ℤ≥0 sehingga ∀a, b ∈ D (b ≠ 0), ∃q, r ∈ D dengan a = bq + r dan (r = 0 atau N(r) &lt; N(b)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih fungsi norma kandidat N, tulis a = bq + r, lalu buktikan secara eksplisit bahwa pilihan q menjamin N(r) &lt; N(b) bila r ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ dengan N(n) = |n|, bagi a = −23 oleh b = 5. Kita dapat memilih q = −5 sehingga −23 = 5(−5) + 2 dengan r = 2 dan N(2) = 2 &lt; 5 = N(5), atau memilih q = −4 sehingga −23 = 5(−4) + (−3) dengan N(−3) = 3 &lt; 5. Keduanya sah menurut aksioma Euklides! Verifikasi: 5(−5) + 2 = −23 dan 5(−4) − 3 = −23. Latihan: Tentukan dua pasangan (q, r) yang sah untuk pembagian a = 17 oleh b = −6 di ℤ.</p>
  <h4>Batas Cakupan</h4><p>Ketidaktunggalan (q, r) di ℤ dan ℤ[i] diperbolehkan; keunikan khusus di F[x] dibahas pada Bab 8C.</p>
  <h4>Keterkaitan</h4><p>Mengawali konstruksi daerah Euklides dan menjadi fondasi bagi kasus medan (Bab 5B) serta algoritma sisa (Bab 5C). Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Setiap medan adalah daerah Euklides trivial</h3></summary>
  <p><strong>Catatan:</strong> Setiap medan otomatis menjadi daerah Euklides dengan norma konstan karena pembagian selalu memberi sisa nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa sebarang medan F memenuhi definisi daerah Euklides dengan fungsi ukuran konstan.</p>
  <h4>Poin bahasan</h4><p>Jika F adalah medan dan b ∈ F \ {0}, maka b⁻¹ ∈ F ada. Untuk sebarang a ∈ F, kita cukup memilih q = ab⁻¹ dan r = 0 sehingga a = b(ab⁻¹) + 0. Karena sisa r selalu nol, kondisi r = 0 atau N(r) &lt; N(b) terpenuhi oleh fungsi konstan N(x) = 1 (untuk x ≠ 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap medan F, fungsi N(x) = 1 (x ≠ 0) menjadikan F daerah Euklides dengan q = ab⁻¹ dan r = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi eksistensi b⁻¹ untuk b ≠ 0, tetapkan q = ab⁻¹, dan nyatakan r = 0 sehingga syarat penurunan ukuran tidak pernah terlanggar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di medan 𝔽₅ = ℤ/5ℤ dengan norma konstan N([x]₅) = 1, bagi a = [3]₅ oleh b = [2]₅. Karena [2]₅⁻¹ = [3]₅ di 𝔽₅, pilih q = [3]₅·[3]₅ = [9]₅ = [4]₅ dan r = [0]₅. Verifikasi: [2]₅·[4]₅ + [0]₅ = [8]₅ = [3]₅. Latihan: Lakukan pembagian yang sama untuk a = 1 + i oleh b = 2 − i di medan ℚ(i) dengan norma konstan 1.</p>
  <h4>Batas Cakupan</h4><p>Membatasi diri pada medan sebagai daerah Euklides trivial; kasus tak trivial dimulai dari ℤ, ℤ[i], dan F[x].</p>
  <h4>Keterkaitan</h4><p>Menempatkan medan di posisi puncak hierarki ED pada Bab 18A dan melengkapi Bab 5A. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma sisa berulang dan terminasi</h3></summary>
  <p><strong>Catatan:</strong> Penurunan ketat ukuran sisa N(rₖ₊₁) &lt; N(rₖ) di dalam bilangan bulat tak negatif menjamin algoritma Euklides selalu berhenti dalam langkah berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan rantai pembagian bersisa r₀ = a, r₁ = b, rₖ₋₁ = rₖqₖ + rₖ₊₁ dan membuktikan terminasinya lewat prinsip terurut baik ℤ≥0.</p>
  <h4>Poin bahasan</h4><p>Selama sisa rₖ ≠ 0, pembagian berikutnya menghasilkan rₖ₊₁ dengan rₖ₊₁ = 0 atau N(rₖ₊₁) &lt; N(rₖ). Barisan bilangan bulat tak negatif N(r₁) &gt; N(r₂) &gt; … tidak mungkin menurun tanpa henti (Prinsip Terurut Baik pada ℕ), sehingga pasti ada indeks n di mana rₙ₊₁ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai sisa: a = bq₁ + r₂, b = r₂q₂ + r₃, …, rₙ₋₁ = rₙqₙ + 0, dengan N(b) &gt; N(r₂) &gt; … &gt; N(rₙ) ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pembagian berulang dari (a, b), periksa penurunan nilai N(rₖ) di setiap langkah, dan berhenti tepat ketika sisa bernilai 0; sisa tak nol terakhir rₙ adalah FPB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Hitung FPB(252, 105) di ℤ dengan N(n) = |n|: langkah 1: 252 = 105·2 + 42 (N = 42 &lt; 105); langkah 2: 105 = 42·2 + 21 (N = 21 &lt; 42); langkah 3: 42 = 21·2 + 0. Sisa tak nol terakhir adalah 21, dan barisan ukuran menurun ketat 105 &gt; 42 &gt; 21. Verifikasi: 252 = 21·12 dan 105 = 21·5, dengan fpb(12, 5) = 1. Latihan: Jalankan algoritma sisa berulang untuk pasangan (391, 253) di ℤ dan catat barisan normanya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proses terminasi rantai pembagian; bukti bahwa sisa terakhir benar-benar FPB dikaji di Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aksioma tunggal Bab 5A menjadi prosedur algoritmik yang terbukti berhenti bagi Bab 5D dan Bab 6. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>D. Invarian FPB sepanjang langkah pembagian</h3></summary>
  <p><strong>Catatan:</strong> Pembagian a = bq + r tidak mengubah himpunan pembagi persekutuan dari pasangan (a, b) dan (b, r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kesamaan pembagi persekutuan serta FPB(a, b) ~ FPB(b, r) untuk membenarkan keluaran algoritma Euklides.</p>
  <h4>Poin bahasan</h4><p>Jika c | a dan c | b, maka r = a − bq memberi c | r, sehingga c pembagi persekutuan (b, r). Sebaliknya, jika c | b dan c | r, maka a = bq + r memberi c | a, sehingga c pembagi persekutuan (a, b). Karena himpunan pembagi persekutuan identik, sepanjang rantai pembagian berlaku FPB(a, b) ~ FPB(b, r₂) ~ … ~ FPB(rₙ, 0) ~ rₙ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a = bq + r berlaku HimpunanPembagi(a, b) = HimpunanPembagi(b, r), sehingga FPB(a, b) ~ FPB(b, r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan rₙ = FPB(a, b), rantai kesamaan pembagi persekutuan dari (a, b) ke (rₙ, 0) langsung menyimpulkan rₙ adalah FPB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada pasangan (252, 105) di ℤ: 252 = 105·2 + 42 memberi FPB(252, 105) = FPB(105, 42); langkah 105 = 42·2 + 21 memberi FPB(105, 42) = FPB(42, 21); langkah 42 = 21·2 + 0 memberi FPB(42, 21) = FPB(21, 0) = 21. Verifikasi: himpunan pembagi positif (252, 105) dan (105, 42) sama-sama {1, 3, 7, 21}. Latihan: Buktikan bahwa di ℚ[x], FPB(x³ − 1, x² − 1) = FPB(x² − 1, x − 1) = x − 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan syarat N(a) ≤ N(ab); cukup memakai definisi FPB dan kesamaan pembagi bersama.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi keluaran algoritma Bab 5C dan membuka jalan menuju algoritma Euklides diperluas pada Bab 6. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan keterbagian ukuran dan norma tak memadai</h3></summary>
  <p><strong>Catatan:</strong> Tidak setiap fungsi norma bernilai bilangan bulat dapat menjadikan daerah integral sebagai daerah Euklides.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kegagalan aksioma Euklides pada domain tertentu ketika setiap calon sisa melanggar syarat N(r) &lt; N(b).</p>
  <h4>Poin bahasan</h4><p>Pada ℤ[√−5] dengan norma kuadrat N(a + b√−5) = a² + 5b², unsur tak nol bukan satuan memiliki norma paling kecil 4 (yaitu ±2), sedangkan 1 + √−5 memiliki norma 6. Pembagian 1 + √−5 oleh 2 tidak menghasilkan sisa dengan N(r) &lt; 4 karena hasil baginya di ℂ adalah (1 + √−5)/2 yang berjarak kuadrat 1/4 + 5/4 = 3/2 ≥ 1 dari setiap titik kisi ℤ[√−5].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi ukuran N gagal menjadikan D sebagai ED jika ada a, b ∈ D (b ≠ 0) sedemikian sehingga ∀q ∈ D, a − bq ≠ 0 dan N(a − bq) ≥ N(b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio a/b di medan pecahan, cari titik kisi q ∈ D terdekat terhadap a/b, lalu hitung N(a − bq) dan tunjukkan nilainya ≥ N(b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di D = ℤ[√−5] dengan N(u + v√−5) = u² + 5v², ambil a = 1 + √−5 dan b = 2 (N(2) = 4). Untuk sebarang q = m + n√−5 ∈ ℤ[√−5], sisanya adalah r = (1 − 2m) + (1 − 2n)√−5. Karena 1 − 2m ganjil dan 1 − 2n ganjil, maka (1 − 2m)² ≥ 1 dan (1 − 2n)² ≥ 1, sehingga N(r) = (1 − 2m)² + 5(1 − 2n)² ≥ 1 + 5 = 6 &gt; 4 = N(2). Verifikasi: pilihan terdekat m = 0, n = 0 memberi r = 1 + √−5 dengan N(r) = 6 ≥ 4. Latihan: Uji pembagian 1 + √−3 oleh 2 di ℤ[√−3] menggunakan norma u² + 3v².</p>
  <h4>Batas Cakupan</h4><p>Membuktikan kegagalan satu fungsi norma tidak otomatis membuktikan domain tersebut bukan ED untuk norma lain; pemisahan kelas dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan batas kegagalan sebelum mempelajari algoritma Euklides diperluas pada Bab 6. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Algoritma Euklides diperluas</h2></summary>
  <p><strong>Catatan:</strong> Bab ini menyusun algoritma Euklides diperluas untuk menghitung FPB(a, b) sekaligus koefisien Bézout (x, y) secara maju maupun mundur, termasuk penerapannya mencari invers di gelanggang hasil bagi.</p>
  <details>
  <summary><h3>A. Inisialisasi pasangan koefisien awal</h3></summary>
  <p><strong>Catatan:</strong> Algoritma Euklides diperluas melacak setiap sisa rₖ sebagai kombinasi linear rₖ = a·xₖ + b·yₖ mulai dari baris awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan dua baris awal tabel Euklides diperluas untuk masukan (a, b) di daerah Euklides.</p>
  <h4>Poin bahasan</h4><p>Pada awal algoritma, dua sisa awal adalah r₀ = a dan r₁ = b. Penulisan r₀ = a·1 + b·0 dan r₁ = a·0 + b·1 menetapkan vektor koefisien awal (x₀, y₀) = (1, 0) dan (x₁, y₁) = (0, 1). Invarian rₖ = axₖ + byₖ langsung terpenuhi untuk k = 0 dan k = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris awal tabel: (r₀, x₀, y₀) = (a, 1, 0) dan (r₁, x₁, y₁) = (b, 0, 1), dengan invarian rₖ = axₖ + byₖ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan a dan b pada dua baris teratas, lengkapi kolom koefisien dengan matriks identitas 2×2, dan periksa a = a·1 + b·0 serta b = a·0 + b·1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk menghitung FPB dan koefisien Bézout dari (a, b) = (252, 105) di ℤ, inisialisasi tabel adalah Baris 0: (r₀ = 252, x₀ = 1, y₀ = 0) dan Baris 1: (r₁ = 105, x₁ = 0, y₁ = 1). Di ℚ[x] untuk (x² + 1, x − 1), inisialisasinya adalah Baris 0: (x² + 1, 1, 0) dan Baris 1: (x − 1, 0, 1). Verifikasi: 252 = 252(1) + 105(0) dan 105 = 252(0) + 105(1). Latihan: Tuliskan dua baris inisialisasi untuk pasangan (42x + 7, 14x − 7) di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Khusus menyiapkan keadaan awal; rumus pembaruan tiap iterasi dijelaskan di Bab 6B.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan algoritma sisa Bab 5C ke pelacakan koefisien Bézout dan mengawali Bab 6B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Pembaruan pasangan koefisien secara maju</h3></summary>
  <p><strong>Catatan:</strong> Setiap langkah pembagian rₖ₋₁ = rₖqₖ + rₖ₊₁ memperbarui pasangan (xₖ₊₁, yₖ₊₁) dengan rumus linear yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien Bézout secara langsung tanpa menyimpan langkah substitusi mundur melalui pembaruan maju.</p>
  <h4>Poin bahasan</h4><p>Karena rₖ₊₁ = rₖ₋₁ − qₖrₖ serta rₖ₋₁ = axₖ₋₁ + byₖ₋₁ dan rₖ = axₖ + byₖ, substitusi memberi rₖ₊₁ = a(xₖ₋₁ − qₖxₖ) + b(yₖ₋₁ − qₖyₖ). Jadi aturan pembaruan xₖ₊₁ = xₖ₋₁ − qₖxₖ dan yₖ₊₁ = yₖ₋₁ − qₖyₖ menjaga invarian rₖ₊₁ = axₖ₊₁ + byₖ₊₁ di setiap baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus pembaruan maju: xₖ₊₁ = xₖ₋₁ − qₖxₖ, yₖ₊₁ = yₖ₋₁ − qₖyₖ, dengan rₖ₊₁ = rₖ₋₁ − qₖrₖ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi rₖ₋₁ oleh rₖ untuk memperoleh hasil bagi qₖ dan sisa rₖ₊₁, lalu kurangi baris (k−1) dengan qₖ kali baris k untuk seluruh tiga kolom (r, x, y).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Lanjutkan tabel (252, 105) dari Bab 6A: Baris 0: (252, 1, 0); Baris 1: (105, 0, 1). Langkah 1 (q₁ = 2): r₂ = 252 − 2(105) = 42, x₂ = 1 − 2(0) = 1, y₂ = 0 − 2(1) = −2. Langkah 2 (q₂ = 2): r₃ = 105 − 2(42) = 21, x₃ = 0 − 2(1) = −2, y₃ = 1 − 2(−2) = 5. Langkah 3 (q₃ = 2): r₄ = 0, berhenti! Keluaran: 21 = 252(−2) + 105(5). Verifikasi: −504 + 525 = 21. Latihan: Jalankan tabel maju untuk (89, 55) di ℤ dan periksa hasil pada setiap baris.</p>
  <h4>Batas Cakupan</h4><p>Dapat dijalankan dengan memori konstan (hanya dua baris terakhir); tidak memerlukan pencatatan seluruh riwayat pembagian.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan inisialisasi Bab 6A dan menjadi alternatif yang lebih ringkas dibanding substitusi mundur Bab 6C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1.</p>
  </details>
  <details>
  <summary><h3>C. Substitusi mundur dari persamaan sisa</h3></summary>
  <p><strong>Catatan:</strong> Metode substitusi mundur mengekspresikan sisa terakhir rₙ secara bertahap dari bawah ke atas dengan mengganti sisa sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung identitas Bézout melalui substitusi mundur dari persamaan pembagian berulang dan mencocokkannya dengan hasil tabel maju.</p>
  <h4>Poin bahasan</h4><p>Dari persamaan kedua terakhir rₙ₋₂ = rₙ₋₁qₙ₋₁ + rₙ, kita tulis rₙ = rₙ₋₂ − qₙ₋₁rₙ₋₁. Selanjutnya sisa rₙ₋₁ digantikan oleh rₙ₋₃ − qₙ₋₂rₙ₋₂, dan koefisiennya dikelompokkan kembali terhadap rₙ₋₂ dan rₙ₋₃ hingga akhirnya hanya tersisa kombinasi linear dari a dan b.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi mundur: nyatakan rₙ = rₙ₋₂ − qₙ₋₁rₙ₋₁, lalu substitusi rₖ = rₖ₋₂ − qₖ₋₁rₖ₋₁ secara berulang sambil mengumpulkan koefisien suku sejenis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang semua persamaan pembagian kecuali persamaan terakhir (bersisa 0) dalam bentuk rₖ₊₁ = rₖ₋₁ − qₖrₖ, lalu substitusikan dari bawah ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], cari kombinasi Bézout untuk a = x² + 1 dan b = x − 1. Pembagian 1: x² + 1 = (x − 1)(x + 1) + 2 (sisa r₂ = 2); pembagian 2: x − 1 = 2·((1/2)x − 1/2) + 0. Substitusi mundur langsung dari pembagian 1 memberi 2 = 1·(x² + 1) − (x + 1)(x − 1). Untuk memperoleh 1, kalikan 1/2: 1 = (1/2)(x² + 1) + (−1/2 x − 1/2)(x − 1). Verifikasi: (1/2)x² + 1/2 − (1/2 x² − 1/2) = 1. Latihan: Gunakan substitusi mundur untuk 119 = 35·3 + 14, 35 = 14·2 + 7, 14 = 7·2 + 0.</p>
  <h4>Batas Cakupan</h4><p>Lebih rawan salah hitung tanda pada rantai panjang dibanding metode tabel Bab 6B, tetapi sangat transparan untuk rantai pendek.</p>
  <h4>Keterkaitan</h4><p>Menyajikan cara kedua bagi Bab 6B dan menyiapkan langkah normalisasi koefisien pada Bab 6D. Sumber: Judson (2024), §18.2; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi hasil akhir oleh unsur satuan</h3></summary>
  <p><strong>Catatan:</strong> Sisa tak nol terakhir rₙ dari algoritma Euklides mungkin masih memuat faktor unsur satuan u ∈ D× sehingga perlu dinormalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan tanda atau koefisien utama FPB bersama kedua koefisien Bézout secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Apabila algoritma Euklides berhenti pada rₙ = ax + by dengan rₙ bukan wakil kanonik (misalnya negatif di ℤ, koefisien utama c ≠ 1 di F[x], atau bukan di kuadran pertama di ℤ[i]), kalikan ketiga ruas dengan invers satuan u⁻¹ ∈ D×. Maka d = u⁻¹rₙ = a(u⁻¹x) + b(u⁻¹y) menjadi FPB kanonik beserta koefisien Bézout yang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika rₙ = ax + by dan d = u⁻¹rₙ untuk u ∈ D×, maka koefisien Bézout ternormalisasi adalah x' = u⁻¹x dan y' = u⁻¹y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan u ∈ D× agar u⁻¹rₙ kanonik (Bab 2D), lalu kalikan rₙ, x, dan y dengan u⁻¹ secara serentak (jangan hanya mengalikan rₙ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[i], misalkan algoritma memberi sisa akhir rₙ = −1 + i = a(2 − i) + b(1 + 3i). Untuk menormalisasi rₙ ke kuadran pertama (Re &gt; 0, Im ≥ 0), kalikan dengan −i ∈ (ℤ[i])× karena (−i)(−1 + i) = 1 + i. Maka koefisien Bézout juga harus dikalikan −i: x' = (−i)(2 − i) = −1 − 2i dan y' = (−i)(1 + 3i) = 3 − i. Verifikasi: di contoh sederhana rₙ = −3 = 15(−2) + 21(1) di ℤ, kalikan u⁻¹ = −1 menghasilkan 3 = 15(2) + 21(−1). Latihan: Normalisasi persamaan (1/2)x + 1 = (2x² + 1)f(x) + (x − 3)g(x) di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Hanya mengoreksi faktor satuan di akhir; kesalahan koefisien akibat salah hitung di tengah tabel harus diperiksa lewat Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Menyatukan normalisasi Bab 2D dengan hasil Bab 6B–6C sebelum pengujian sertifikat pada Bab 6E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1.</p>
  </details>
  <details>
  <summary><h3>E. Menguji sertifikat hasil akhir</h3></summary>
  <p><strong>Catatan:</strong> Pasangan (d, x, y) hanya sah sebagai sertifikat FPB apabila memenuhi tiga syarat sekaligus: d | a, d | b, dan ax + by = d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kebenaran keluaran algoritma Euklides diperluas tanpa harus mengulang seluruh langkah tabel.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan ax + by = d saja membuktikan setiap pembagi persekutuan membagi d, tetapi belum membuktikan d membagi a dan b (misalnya 35(1) + 49(−1) = −14, padahal −14 ∤ 35). Sebaliknya, menunjukkan d | a dan d | b saja belum membuktikan d adalah pembagi terbesar. Gabungan ketiganya menjadi sertifikat lengkap di segala daerah integral.</p>
  <h4>Definisi &amp; notasi</h4><p>Sertifikat lengkap (d, x, y) untuk FPB(a, b) terdiri dari tiga pemeriksaan: (1) d | a; (2) d | b; (3) ax + by = d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung langsung ax + by dan cocokkan dengan d, lalu lakukan dua pembagian eksak a/d ∈ D dan b/d ∈ D untuk memastikan tidak ada sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Uji kandidat sertifikat (d, x, y) = (7, −4, 3) untuk (a, b) = (35, 49) di ℤ. Uji (1): 35 = 7·5 (habis dibagi). Uji (2): 49 = 7·7 (habis dibagi). Uji (3): 35(−4) + 49(3) = −140 + 147 = 7. Ketiga syarat lolos, sehingga sertifikat sah. Sebaliknya, untuk (14, −1, 1), meski 35(−1) + 49(1) = 14, uji (1) gagal karena 14 ∤ 35. Verifikasi: 35 = 14·2 + 7 ≠ 0. Latihan: Verifikasi sertifikat (x + 1, 1, −x) bagi (x³ + 1, x² − 1) di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Prosedur verifikasi ini dapat dilakukan pada akhir setiap perhitungan tanpa perlu mempercayai langkah antara.</p>
  <h4>Keterkaitan</h4><p>Memastikan keandalan hasil Bab 6B–6D sebelum digunakan mencari invers hasil bagi pada Bab 6F. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1.</p>
  </details>
  <details>
  <summary><h3>F. Identitas Bézout menghasilkan invers di hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Jika FPB(a, m) = 1 dalam daerah Euklides D, maka koefisien Bézout x dari ax + my = 1 langsung menjadi invers kelas [a] di D/⟨m⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung invers perkalian di ℤ/mℤ dan F[x]/⟨p(x)⟩ menggunakan algoritma Euklides diperluas.</p>
  <h4>Poin bahasan</h4><p>Dari persamaan ax + my = 1 di D, proyeksi ke gelanggang hasil bagi D/⟨m⟩ menghapus kelipatan m sehingga diperoleh (a + ⟨m⟩)(x + ⟨m⟩) = ax + ⟨m⟩ = 1 + ⟨m⟩. Dengan demikian x + ⟨m⟩ adalah invers dari a + ⟨m⟩, tanpa perlu mencoba-coba seluruh unsur hasil bagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam daerah Euklides D, jika ax + my = 1_D, maka [a]⁻¹ = [x] di gelanggang hasil bagi D/⟨m⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan algoritma Euklides diperluas pada (a, m); jika FPB = 1, ambil koefisien x pengali a dan reduksi modulo m; jika FPB ≠ 1 (bukan unit), nyatakan [a] bukan unsur satuan di D/⟨m⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Cari invers [x + 1] di medan ℚ[x]/⟨x² + 1⟩. Dari Bab 6C kita peroleh (1/2)(x² + 1) + (−1/2 x − 1/2)(x − 1) = 1? Mari hitung untuk (x + 1, x² + 1): x² + 1 = (x + 1)(x − 1) + 2, sehingga (1/2)(x² + 1) + (−1/2 x + 1/2)(x + 1) = 1. Jadi [x + 1]⁻¹ = [−1/2 x + 1/2]. Verifikasi: (x + 1)(−1/2 x + 1/2) = −1/2 x² + 1/2 = −1/2(x² + 1) + 1 ≡ 1 (mod x² + 1). Latihan: Hitung invers [17] di ℤ/43ℤ menggunakan algoritma Euklides diperluas.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila D adalah daerah Euklides (atau domain Bézout) di mana FPB(a, m) = 1 menghasilkan kombinasi 1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komputasi Buku 19 dengan konstruksi medan hasil bagi pada Buku 18 dan persiapan teori perluasan medan di Buku 20. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §17.1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Bilangan bulat Gauss sebagai daerah Euklides</h2></summary>
  <p><strong>Catatan:</strong> Bab ini membuktikan bahwa gelanggang bilangan bulat Gauss ℤ[i] merupakan daerah Euklides terhadap fungsi norma kuadrat, beserta implikasinya terhadap unsur satuan dan FPB.</p>
  <details>
  <summary><h3>A. Norma multiplikatif bilangan bulat Gauss</h3></summary>
  <p><strong>Catatan:</strong> Fungsi norma kuadrat N(a + bi) = a² + b² bersifat multiplikatif sehingga mengubah persoalan keterbagian di ℤ[i] menjadi keterbagian bilangan bulat di ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat multiplikatif N(zw) = N(z)N(w) di ℤ[i] dan menggunakannya sebagai syarat perlu keterbagian.</p>
  <h4>Poin bahasan</h4><p>Dengan konjugasi kompleks z̄ = a − bi, norma memenuhi N(z) = z·z̄ = a² + b² ∈ ℤ≥0. Karena konjugasi melestarikan perkalian, N(zw) = (zw)(z̄w̄) = (zz̄)(ww̄) = N(z)N(w). Akibatnya, jika z | w di ℤ[i], maka N(z) | N(w) di ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk z = a + bi ∈ ℤ[i] (a, b ∈ ℤ), normanya adalah N(z) = a² + b² dan memenuhi N(zw) = N(z)N(w).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung N(z) = a² + b² dan N(w) = c² + d². Untuk menguji apakah z | w mungkin terjadi, periksa lebih dulu apakah N(z) membagi N(w) di ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil z = 2 + 3i (N(z) = 4 + 9 = 13) dan w = 1 − i (N(w) = 1 + 1 = 2). Hasil kalinya zw = (2 + 3i)(1 − i) = 5 + i, dengan N(zw) = 5² + 1² = 26 = 13·2 = N(z)N(w). Sebaliknya, z ∤ (4 + 2i) karena N(4 + 2i) = 20 dan 13 ∤ 20. Verifikasi: 5² + 1² = 26 = N(z)N(w). Latihan: Gunakan norma untuk membuktikan bahwa 2 + i tidak membagi 3 + 4i di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Syarat N(z) | N(w) hanyalah syarat perlu, bukan syarat cukup (misalnya N(1 + 2i) = N(1 − 2i) = 5, tetapi (1 + 2i) ∤ (1 − 2i)).</p>
  <h4>Keterkaitan</h4><p>Membekali pembuktian batas norma sisa pada Bab 7B–7C serta pencarian unsur satuan pada Bab 7D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>B. Pembulatan dua koordinat untuk hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Pembagian a oleh b ≠ 0 di ℤ[i] dilakukan dengan membagi di ℂ lalu membulatkan bagian riil dan bagian imajinernya ke bilangan bulat terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan hasil bagi q ∈ ℤ[i] dari rasio kompleks a/b = x + yi sehingga |x − m| ≤ 1/2 dan |y − n| ≤ 1/2.</p>
  <h4>Poin bahasan</h4><p>Rasio a/b = (ab̄)/N(b) = x + yi ∈ ℚ(i) merupakan bilangan kompleks dengan koordinat rasional. Pilih bilangan bulat m terdekat dengan x dan bilangan bulat n terdekat dengan y, sehingga jaraknya masing-masing memenuhi |x − m| ≤ 1/2 dan |y − n| ≤ 1/2, lalu tetapkan q = m + ni ∈ ℤ[i].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a/b = x + yi ∈ ℚ(i), pilih q = m + ni ∈ ℤ[i] dengan |x − m| ≤ 1/2 dan |y − n| ≤ 1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan pembilang dan penyebut a/b dengan konjugat b̄, pisahkan bagian riil x dan imajiner y, bulatkan keduanya ke integer terdekat untuk membentuk q = m + ni, lalu hitung sisa r = a − bq.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bagi a = 11 + 3i oleh b = 1 + 2i (N(b) = 5). Rasio a/b = (11 + 3i)(1 − 2i)/5 = (17 − 19i)/5 = 3,4 − 3,8i. Pembulatan terdekat memberi m = 3 dan n = −4, sehingga q = 3 − 4i. Maka bq = (1 + 2i)(3 − 4i) = 11 + 2i, dan r = (11 + 3i) − (11 + 2i) = i. Verifikasi: |3,4 − 3| = 0,4 ≤ 0,5 dan |−3,8 − (−4)| = 0,2 ≤ 0,5. Latihan: Tentukan q dan r untuk pembagian a = 7 + 5i oleh b = 2 − i di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Apabila bagian pecahan tepat 1/2 (misalnya 2,5), pembulatan ke atas maupun ke bawah sama-sama sah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan norma Bab 7A pada konstruksi pembagian yang batas sisanya dibuktikan di Bab 7C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>C. Batas norma sisa menjamin aksioma Euklides</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan pembulatan maksimum 1/2 pada tiap koordinat menjamin N(r) ≤ (1/2)N(b) &lt; N(b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketaksamaan N(r) ≤ (1/2)N(b) &lt; N(b) dan menetapkan bahwa ℤ[i] adalah daerah Euklides.</p>
  <h4>Poin bahasan</h4><p>Tulis a/b = q + (ε₁ + ε₂i) dengan |ε₁| ≤ 1/2 dan |ε₂| ≤ 1/2. Sisa pembagian adalah r = a − bq = b(ε₁ + ε₂i). Dengan sifat multiplikatif norma di ℂ, N(r) = N(b)(ε₁² + ε₂²) ≤ N(b)(1/4 + 1/4) = (1/2)N(b) &lt; N(b) karena b ≠ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa pembagian r = a − bq hasil pembulatan terdekat selalu memenuhi N(r) ≤ (1/2)N(b) &lt; N(b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan selisih pembulatan ε₁ = x − m dan ε₂ = y − n ke rumus N(r) = N(b)(ε₁² + ε₂²), lalu periksa N(r) &lt; N(b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada contoh Bab 7B dengan a = 11 + 3i, b = 1 + 2i (N(b) = 5), dan q = 3 − 4i, diperoleh r = i sehingga N(r) = 0² + 1² = 1 ≤ 2,5 = (1/2)N(b) &lt; 5. Secara teoretis dari ε₁ = 0,4 dan ε₂ = 0,2 juga cocok: 5(0,4² + 0,2²) = 5(0,16 + 0,04) = 1. Verifikasi: 1 &lt; 5 terpenuhi. Latihan: Tunjukkan bahwa untuk a = 5 + 2i dan b = 2 + 2i, terdapat lebih dari satu pilihan q yang memenuhi N(r) &lt; N(b).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas norma pada gelanggang kuadratik lain seperti ℤ[ω] atau ℤ[√2] (lihat Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menuntaskan bukti bahwa ℤ[i] adalah daerah Euklides dan menyiapkan analisis unit pada Bab 7D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>D. Unsur satuan di bilangan bulat Gauss</h3></summary>
  <p><strong>Catatan:</strong> Unsur satuan di ℤ[i] tepat adalah unsur-unsur bernorma 1, yakni grup siklik berorde empat {1, −1, i, −i}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan seluruh unsur satuan di ℤ[i] dengan menyelesaikan persamaan Diophantus N(z) = 1.</p>
  <h4>Poin bahasan</h4><p>Jika uv = 1 di ℤ[i], sifat multiplikatif memberi N(u)N(v) = N(1) = 1 di ℤ≥0, sehingga N(u) = a² + b² = 1. Pasangan bilangan bulat yang memenuhi a² + b² = 1 hanyalah (±1, 0) dan (0, ±1), menghasilkan tepat empat unsur {1, −1, i, −i} yang masing-masing memang punya invers di ℤ[i].</p>
  <h4>Definisi &amp; notasi</h4><p>(ℤ[i])× = {z ∈ ℤ[i] : N(z) = 1} = {1, −1, i, −i}, dengan invers 1⁻¹ = 1, (−1)⁻¹ = −1, i⁻¹ = −i, dan (−i)⁻¹ = i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah z ∈ ℤ[i] merupakan unsur satuan, cukup hitung N(z) = a² + b² dan periksa apakah nilainya sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Unsur z = 1 + i bukan unsur satuan karena N(1 + i) = 1² + 1² = 2 ≠ 1 (inversnya di ℂ adalah (1 − i)/2 ∉ ℤ[i]). Sebaliknya, z = −i memberi N(−i) = 0² + (−1)² = 1 dan (−i)·i = 1. Empat sekawan dari 2 + i adalah 2 + i, −1 + 2i, −2 − i, dan 1 − 2i. Verifikasi: seluruh empat sekawan memiliki norma 5. Latihan: Tentukan keempat sekawan dari 3 − 2i dan tandai mana yang menjadi wakil kuadran pertama.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk ℤ[i]; pada gelanggang kuadratik riil seperti ℤ[√2] grup unsurnya tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7A pada Bab 2A dan mendasari normalisasi FPB Gauss pada Bab 7E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. FPB bilangan bulat Gauss hingga unsur satuan</h3></summary>
  <p><strong>Catatan:</strong> Algoritma Euklides pada ℤ[i] menghasilkan FPB(a, b) secara konstruktif, yang kemudian dinormalisasi ke kuadran pertama menggunakan {±1, ±i}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung FPB dan kombinasi Bézout di ℤ[i] menggunakan algoritma Euklides diperluas dan menormalisasi hasilnya.</p>
  <h4>Poin bahasan</h4><p>Karena ℤ[i] adalah daerah Euklides (Bab 7C), algoritma sisa berulang pasti berhenti karena N(rₖ) menurun ketat di ℤ≥0. Sisa tak nol terakhir rₙ merupakan FPB(a, b) yang dapat dikalikan dengan unsur satuan u⁻¹ ∈ {±1, ±i} agar berada di kuadran pertama (Re &gt; 0, Im ≥ 0).</p>
  <h4>Definisi &amp; notasi</h4><p>FPB kanonik di ℤ[i] adalah unsur sekawan dari rₙ yang terletak pada kuadran pertama {a + bi : a &gt; 0, b ≥ 0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pembagian bersisa Bab 7B berulang kali hingga sisa 0, lacak koefisien Bézout, lalu kalikan FPB dan koefisien dengan ±1 atau ±i bila perlu untuk menempatkan FPB di kuadran pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Hitung FPB(8 + 6i, 5 + 5i) di ℤ[i]. Langkah 1: (8 + 6i)/(5 + 5i) = (70 − 10i)/50 = 1,4 − 0,2i, dibulatkan q₁ = 1, sisa r₂ = (8 + 6i) − (5 + 5i) = 3 + i (N(r₂) = 10 &lt; 50). Langkah 2: (5 + 5i)/(3 + i) = (20 + 10i)/10 = 2 + i tepat bersisa 0. Jadi FPB(8 + 6i, 5 + 5i) = 3 + i (sudah di kuadran pertama), dengan kombinasi Bézout (8 + 6i)·1 + (5 + 5i)·(−1) = 3 + i. Verifikasi: (3 + i)² = 8 + 6i dan (3 + i)(2 + i) = 5 + 5i. Latihan: Hitung FPB(11 + 3i, 1 + 2i) di ℤ[i] beserta koefisien Bézout-nya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas faktorisasi prima Gauss maupun karakterisasi jumlah dua kuadrat p = a² + b² secara mendalam (milik Teori Bilangan).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus daerah Euklides ℤ[i] dan menjadi pembanding geometris bagi polinomial F[x] di Bab 8. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1; Judson (2024), §18.2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Polinomial atas medan sebagai daerah Euklides</h2></summary>
  <p><strong>Catatan:</strong> Bab ini membahas gelanggang polinomial F[x] atas medan F sebagai daerah Euklides terhadap fungsi derajat, lengkap dengan ketunggalan hasil bagi-sisa dan ketidakbergantungan terhadap perluasan medan.</p>
  <details>
  <summary><h3>A. Penghapusan suku utama saat pembagian</h3></summary>
  <p><strong>Catatan:</strong> Pembagian panjang polinomial di F[x] bekerja dengan menghapus suku berderajat tertinggi dari sisa menggunakan invers koefisien utama pembagi di medan F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan satu langkah reduksi derajat pada pembagian f(x) oleh g(x) ≠ 0 di dalam F[x].</p>
  <h4>Poin bahasan</h4><p>Misalkan suku utama f(x) adalah aₙxⁿ (aₙ ≠ 0) dan suku utama g(x) adalah bₘxᵐ (bₘ ≠ 0) dengan n ≥ m. Karena F adalah medan, bₘ⁻¹ ∈ F selalu ada, sehingga suku pengurang q₁(x) = (aₙbₘ⁻¹)xⁿ⁻ᵐ berada di F[x]. Selisih f(x) − q₁(x)g(x) membatalkan suku xⁿ sehingga derajatnya turun ketat menjadi ≤ n − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu langkah reduksi untuk n ≥ m: q₁(x) = (aₙbₘ⁻¹)xⁿ⁻ᵐ ∈ F[x] dan deg(f − q₁g) &lt; deg(f) (atau f − q₁g = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan derajat f dan g; selama deg(r) ≥ deg(g), bagi suku utama r dengan suku utama g di F, kalikan dengan g, dan kurangkan dari r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], bagi f(x) = 2x³ − x + 5 oleh g(x) = 3x + 1. Langkah 1: (2/3)x²·(3x + 1) = 2x³ + (2/3)x², sehingga r₁(x) = −(2/3)x² − x + 5 (derajat turun dari 3 ke 2). Langkah 2: (−2/9)x·(3x + 1) = −(2/3)x² − (2/9)x, sehingga r₂(x) = −(7/9)x + 5 (derajat 1). Langkah 3: (−7/27)·(3x + 1) = −(7/9)x − 7/27, sehingga r₃ = 142/27. Verifikasi: (3x + 1)((2/3)x² − (2/9)x − 7/27) + 142/27 = 2x³ − x + 5. Latihan: Bagi x⁴ + x + 1 oleh x² + x + 1 di 𝔽₂[x].</p>
  <h4>Batas Cakupan</h4><p>Syarat koefisien berasal dari medan F penting; jika koefisien dari ℤ, pembagian hanya terjamin bila g(x) monik.</p>
  <h4>Keterkaitan</h4><p>Mengawali analisis F[x] sebagai daerah Euklides dan menjadi mekanisme bukti terminasi pada Bab 8B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.2; Judson (2024), §17.2.</p>
  </details>
  <details>
  <summary><h3>B. Terminasi algoritma pembagian oleh derajat</h3></summary>
  <p><strong>Catatan:</strong> Penurunan ketat derajat pada setiap langkah penghapusan suku utama menjamin pembagian polinomial berakhir dengan r(x) = 0 atau deg(r) &lt; deg(g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan eksistensi hasil bagi q(x) dan sisa r(x) di F[x] menggunakan induksi pada derajat f(x).</p>
  <h4>Poin bahasan</h4><p>Jika f = 0 atau deg(f) &lt; deg(g), ambil q = 0 dan r = f. Jika deg(f) ≥ deg(g), satu langkah penghapusan suku utama (Bab 8A) menghasilkan f₁ = f − q₁g yang memenuhi f₁ = 0 atau deg(f₁) &lt; deg(f). Menurut hipotesis induksi, f₁ = gq₂ + r dengan r = 0 atau deg(r) &lt; deg(g), sehingga f = g(q₁ + q₂) + r. Jadi F[x] adalah daerah Euklides dengan N(f) = deg(f) (dan deg(0) dianggap −∞).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap f, g ∈ F[x] dengan g ≠ 0, terdapat q, r ∈ F[x] sehingga f = gq + r dengan r = 0 atau deg(r) &lt; deg(g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan induksi kuat terhadap deg(f) untuk membuktikan eksistensi, dan catat bahwa konvensi deg(0) = −∞ (atau memisahkan kasus r = 0) menjaga syarat ukuran tetap konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di 𝔽₃[x], bagi f(x) = x³ + 2x + 1 oleh g(x) = x² + 1. Langkah 1: x(x² + 1) = x³ + x, sisa r₁ = (x³ + 2x + 1) − (x³ + x) = x + 1. Karena deg(r₁) = 1 &lt; 2 = deg(g), algoritma langsung berhenti dengan q(x) = x dan r(x) = x + 1. Verifikasi: (x² + 1)x + (x + 1) = x³ + 2x + 1 di 𝔽₃[x]. Latihan: Buktikan dengan induksi bahwa pembagian oleh polinomial monik g(x) juga selalu berakhir di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Membuktikan eksistensi (q, r); bukti ketunggalannya dikaji terpisah pada Bab 8C.</p>
  <h4>Keterkaitan</h4><p>Menetapkan F[x] sebagai daerah Euklides melalui Bab 8A dan menyiapkan sifat ketunggalan pada Bab 8C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.2; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Ketunggalan hasil bagi dan sisa di F[x]</h3></summary>
  <p><strong>Catatan:</strong> Berbeda dengan ℤ dan ℤ[i], pasangan hasil bagi dan sisa (q, r) di F[x] bersifat tunggal mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika f = gq₁ + r₁ = gq₂ + r₂ di F[x] dengan syarat derajat sisa, maka q₁ = q₂ dan r₁ = r₂.</p>
  <h4>Poin bahasan</h4><p>Kurangkan kedua representasi menjadi g(q₁ − q₂) = r₂ − r₁. Andai q₁ ≠ q₂, maka sisi kiri memiliki derajat deg(g) + deg(q₁ − q₂) ≥ deg(g), sedangkan sisi kanan bernilai 0 atau berderajat ≤ maks(deg(r₁), deg(r₂)) &lt; deg(g). Kontradiksi derajat ini memaksa q₁ − q₂ = 0, sehingga r₂ − r₁ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Di F[x], pasangan (q, r) yang memenuhi f = gq + r dengan (r = 0 atau deg(r) &lt; deg(g)) adalah tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kontradiksi dengan membandingkan derajat kedua ruas dari persamaan g(q₁ − q₂) = r₂ − r₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bandingkan ℤ dan ℚ[x]: di ℤ, 7 = 3·2 + 1 dan 7 = 3·3 + (−2) keduanya sah karena |1| &lt; 3 dan |−2| &lt; 3. Sebaliknya, di ℚ[x], jika x² + 1 = (x − 1)q₁ + r₁ dengan deg(r₁) &lt; 1 (yakni konstanta), maka substitusi x = 1 langsung memaksa r₁ = 1² + 1 = 2 secara tunggal, dan q₁ = (x² − 1)/(x − 1) = x + 1 juga tunggal. Verifikasi: (x − 1)(x + 1) + 2 = x² + 1. Latihan: Jelaskan mengapa ketunggalan (q, r) juga berlaku pada gelanggang polinomial berkoefisien di medan berhingga 𝔽_p[x].</p>
  <h4>Batas Cakupan</h4><p>Sifat khas F[x] yang berasal dari kesamaan deg(r₁ − r₂) ≤ maks(deg(r₁), deg(r₂)); sifat ultrametrik ini tidak dimiliki |·| di ℤ.</p>
  <h4>Keterkaitan</h4><p>Membedakan F[x] dari ℤ dan ℤ[i] (Bab 5A, 7C) dan menjadi dasar normalisasi FPB monik pada Bab 8D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.2; Judson (2024), §17.2.</p>
  </details>
  <details>
  <summary><h3>D. FPB polinomial monik yang tunggal</h3></summary>
  <p><strong>Catatan:</strong> Setiap pasangan polinomial f, g ∈ F[x] yang tidak keduanya nol memiliki FPB monik yang tunggal, sekaligus memenuhi identitas Bézout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung FPB monik dari dua polinomial di F[x] serta koefisien Bézout-nya lewat algoritma Euklides.</p>
  <h4>Poin bahasan</h4><p>Karena F[x] adalah daerah Euklides, algoritma Euklides menghasilkan FPB(f, g) dalam langkah berhingga. Dengan membagi sisa tak nol terakhir oleh koefisien utamanya c ∈ F×, diperoleh satu-satunya wakil monik d(x) dan pasangan polinomial u(x), v(x) ∈ F[x] dengan f u + g v = d.</p>
  <h4>Definisi &amp; notasi</h4><p>FPB monik d(x) = FPB(f, g) ∈ F[x] adalah pembagi persekutuan berkoefisien utama 1 yang memenuhi d = fu + gv.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pembagian polinomial berulang (Bab 8A) sampai sisa 0, ambil sisa tak nol terakhir, lalu bagi seluruh koefisien sisa tersebut (serta u, v) dengan koefisien utamanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], cari FPB monik dari f = x³ − 1 dan g = x² + x − 2. Langkah 1: x³ − 1 = (x² + x − 2)(x − 1) + (3x − 3). Langkah 2: x² + x − 2 = (3x − 3)((1/3)x + 2/3) + 0. Sisa tak nol terakhir adalah 3x − 3. Normalisasi monik (kali 1/3) memberi FPB(f, g) = x − 1, dan identitas Bézout: (1/3)f + (−1/3 x + 1/3)g = x − 1. Verifikasi: (x³ − 1)/3 − (x − 1)(x² + x − 2)/3 = (x − 1)((x² + x + 1) − (x² + x − 2))/3 = x − 1. Latihan: Hitung FPB monik dari x⁴ − 1 dan x³ + x² + x + 1 di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada polinomial satu variabel atas medan; FPB banyak variabel atas UFD bukan selalu menghasilkan identitas Bézout (Bab 18B).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6D dan Bab 8B–8C, serta menyiapkan perbandingan lintas perluasan medan pada Bab 8E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.2; Gallian (ed. 10, 2021), Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Invariansi FPB terhadap perluasan medan</h3></summary>
  <p><strong>Catatan:</strong> FPB dua polinomial di F[x] tidak berubah ketika polinomial tersebut dipandang sebagai unsur di K[x] untuk sebarang medan perluasan K ⊇ F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa FPB(f, g) di F[x] tetap menjadi FPB(f, g) di K[x] meskipun f dan g mungkin terpecah menjadi faktor linear di K[x].</p>
  <h4>Poin bahasan</h4><p>Misalkan F ⊆ K adalah perluasan medan. Seluruh langkah pembagian algoritma Euklides untuk f, g ∈ F[x] tetap menghasilkan hasil bagi dan sisa yang sama di K[x] karena operasi penjumlahan dan perkalian di F konsisten di K. Secara alternatif, jika d = fu + gv di F[x], maka d juga kombinasi linear di K[x], sehingga pembagi persekutuan di K[x] wajib membagi d.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika F ⊆ K adalah perluasan medan dan f, g ∈ F[x], maka FPB_{F[x]}(f, g) = FPB_{K[x]}(f, g) (untuk wakil monik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah dua polinomial di F[x] memiliki akar persekutuan di medan penutup aljabar K (misalnya ℂ), cukup hitung FPB(f, g) langsung di F[x] tanpa mencari akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil f(x) = x² + 1 dan g(x) = x⁴ − 1 di ℚ[x]. Di ℚ[x], x⁴ − 1 = (x² + 1)(x² − 1) + 0, sehingga FPB_{ℚ[x]}(f, g) = x² + 1. Ketika dipandang di ℂ[x], keduanya terfaktor menjadi (x − i)(x + i) dan (x − i)(x + i)(x − 1)(x + 1), tetapi FPB_{ℂ[x]}(f, g) tetap (x − i)(x + i) = x² + 1. Verifikasi: x² + 1 | (x⁴ − 1) di kedua medan. Latihan: Periksa tanpa mencari akar kompleks apakah f = x³ − 2 dan f' = 3x² saling prima di ℂ[x] dengan menghitung FPB-nya di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Invariansi berlaku untuk FPB, bukan untuk ketaktereduksian (x² + 1 tak tereduksi di ℝ[x] tetapi tereduksi di ℂ[x]).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan aplikasi kuat bagi keterpisahan polinomial di Buku 20 dan melanjutkan struktur ideal di Bab 9. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Ideal utama dan implikasi daerah Euklides ke PID</h2></summary>
  <p><strong>Catatan:</strong> Bab ini membuktikan secara langkah demi langkah bahwa setiap daerah Euklides adalah Daerah Ideal Utama (PID), sekaligus menunjukkan sifat ideal berpembangkit dua unsur di PID.</p>
  <details>
  <summary><h3>A. Kasus ideal nol sebagai ideal utama</h3></summary>
  <p><strong>Catatan:</strong> Ideal nol {0} di setiap gelanggang otomatis merupakan ideal utama ⟨0⟩ sebelum menganalisis ideal tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan penanganan ideal {0} dalam bukti bahwa setiap ideal di daerah Euklides bersifat utama.</p>
  <h4>Poin bahasan</h4><p>Di dalam pembuktian ED ⇒ PID, kita ingin mengambil unsur tak nol dengan nilai norma N terkecil di dalam ideal I. Langkah tersebut hanya sah apabila I ≠ {0}. Oleh karena itu kasus I = {0} selalu dipisahkan terlebih dahulu: {0} = {0·r : r ∈ D} = ⟨0⟩ sudah jelas merupakan ideal utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Ideal {0} = ⟨0⟩ adalah ideal utama di sebarang gelanggang, sedangkan unsur minimal terhadap N hanya dicari di himpunan I \ {0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada awal pembuktian tentang sebarang ideal I ◁ D, tuliskan: 'Jika I = {0}, maka I = ⟨0⟩ adalah ideal utama. Asumsikan sekarang I ≠ {0}, sehingga I \ {0} ≠ ∅.'</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, ideal nol ⟨0⟩ = {0} adalah ideal utama yang dibangkitkan oleh 0, sedangkan ideal tak nol 6ℤ mempunyai unsur tak nol bernorma terkecil 6 (dan −6). Jika I = {0}, himpunan {N(x) : x ∈ I \ {0}} kosong sehingga tidak memiliki unsur terkecil. Verifikasi: 0·r = 0 untuk semua r ∈ ℤ, sehingga ⟨0⟩ = {0}. Latihan: Tuliskan kalimat pembuka bukti untuk membuktikan F[x] adalah PID.</p>
  <h4>Batas Cakupan</h4><p>Khusus menangani kasus batas I = {0}; pemilihan unsur minimal untuk I ≠ {0} dikaji di Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Mengawali rangkaian pembuktian formal ED ⇒ PID pada Bab 9A–9D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.2; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Unsur bernorma minimum dalam ideal tak nol</h3></summary>
  <p><strong>Catatan:</strong> Pada ideal tak nol I di daerah Euklides D, himpunan nilai norma {N(x) : x ∈ I \ {0}} selalu memiliki unsur terkecil berdasarkan Prinsip Terurut Baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pembangkit kandidat d ∈ I \ {0} dengan nilai N(d) minimum sebagai langkah kedua bukti ED ⇒ PID.</p>
  <h4>Poin bahasan</h4><p>Karena I ≠ {0}, himpunan S = {N(x) : x ∈ I \ {0}} adalah himpunan bagian tak kosong dari ℤ≥0. Berdasarkan Prinsip Terurut Baik bilangan bulat tak negatif, S mempunyai elemen terkecil m₀. Pilih unsur d ∈ I \ {0} yang mencapai N(d) = m₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk I ≠ {0} di daerah Euklides D, terdapat d ∈ I \ {0} sehingga N(d) ≤ N(x) untuk setiap x ∈ I \ {0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan S = {N(x) : x ∈ I \ {0}} ⊆ ℤ≥0, nyatakan S ≠ ∅, terapkan Prinsip Terurut Baik untuk memperoleh minimum, dan pilih satu saksi d ∈ I \ {0}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, ambil ideal I = ⟨12, 18⟩ = {12a + 18b : a, b ∈ ℤ}. Unsur tak nol di I antara lain ±6, ±12, ±18, ±24, … Himpunan normanya adalah {6, 12, 18, 24, …} dengan nilai minimum 6, yang dicapai oleh d = 6 = 18(1) + 12(−1) ∈ I. Di ℤ[i], untuk I = ⟨2 + i, 1 + 3i⟩, 1 + 3i − (2 + i) = −1 + 2i = i(2 + i), dan ternyata N(2 + i) = 5 minimal di I \ {0}. Verifikasi: 6 ≤ 12, 18, 24, … Latihan: Temukan unsur tak nol berderajat minimum dalam ideal ⟨x² − 1, x² − 3x + 2⟩ di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Unsur minimal d tidak harus tunggal (bisa ada sekawan lain dengan norma sama), tetapi salah satu cukup untuk membangkitkan I.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 9A dan menyediakan calon pembangkit d untuk diuji di Bab 9C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.2; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>C. Keterbagian semua anggota ideal oleh unsur minimum</h3></summary>
  <p><strong>Catatan:</strong> Setiap anggota a ∈ I wajib habis dibagi oleh unsur bernorma minimum d karena sisa pembagiannya berada di I dan tidak boleh lebih kecil dari N(d) kecuali nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika d ∈ I \ {0} bernorma minimum maka a ∈ ⟨d⟩ untuk setiap a ∈ I.</p>
  <h4>Poin bahasan</h4><p>Ambil sebarang a ∈ I. Dengan aksioma Euklides (Bab 5A), tulis a = dq + r dengan r = 0 atau N(r) &lt; N(d). Karena a ∈ I dan d ∈ I serta I tertutup terhadap perkalian oleh q dan pengurangan, maka r = a − dq ∈ I. Jika r ≠ 0, maka r ∈ I \ {0} dengan N(r) &lt; N(d), bertentangan dengan keminimalan N(d). Jadi wajib r = 0, artinya a = dq ∈ ⟨d⟩.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d ∈ I \ {0} meminimumkan N pada I \ {0}, maka ∀a ∈ I berlaku a = dq untuk suatu q ∈ D, yakni I ⊆ ⟨d⟩.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pembagian Euklides a = dq + r, tunjukkan r = a − dq ∈ I memakai sifat ideal, lalu gunakan keminimalan N(d) untuk memaksa r = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], misalkan I = ⟨x² − 1, x² − 3x + 2⟩. Di Bab 9B, jika calon pembangkit diambil d = x − 1 ∈ I (derajat 1), uji pembagian anggota I seperti a = x² − 1: x² − 1 = (x − 1)(x + 1) + 0. Andai ada calon lain g = x² − 1 berderajat 2, ia bukan minimal karena (x² − 1) − (x² − 3x + 2) = 3x − 3 ∈ I berderajat 1 &lt; 2, dan sisa pembagian (x² − 3x + 2) oleh (x² − 1) adalah −3x + 3 ∈ I \ {0}. Verifikasi: x² − 3x + 2 = (x − 1)(x − 2) habis dibagi x − 1. Latihan: Gunakan argumen r = a − dq ∈ I untuk membuktikan d | 18 bila d ∈ 12ℤ + 18ℤ meminimumkan |x|.</p>
  <h4>Batas Cakupan</h4><p>Di sinilah sifat absorpsi ideal (dq ∈ I) dan penutupan aditif (a − dq ∈ I) bekerja bersama aksioma Euklides.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan inklusi I ⊆ ⟨d⟩ dan mengantar ke kesimpulan ED ⇒ PID pada Bab 9D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.2; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>D. Dua inklusi dan kesimpulan setiap daerah Euklides adalah PID</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan ⟨d⟩ ⊆ I (dari d ∈ I) dan I ⊆ ⟨d⟩ (dari Bab 9C) membuktikan I = ⟨d⟩, sehingga setiap daerah Euklides adalah PID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan pembuktian lengkap bahwa setiap ideal dalam daerah Euklides merupakan ideal utama.</p>
  <h4>Poin bahasan</h4><p>Karena d ∈ I dan I adalah ideal, seluruh kelipatan rd berada di I, sehingga ⟨d⟩ ⊆ I. Sebaliknya, Bab 9C membuktikan setiap a ∈ I memenuhi a = dq ∈ ⟨d⟩, sehingga I ⊆ ⟨d⟩. Kedua inklusi tersebut memberi I = ⟨d⟩. Karena I sebarang, D adalah Daerah Ideal Utama (PID).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap daerah Euklides D merupakan Daerah Ideal Utama (ED ⇒ PID).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkum bukti dalam empat langkah: (1) I = {0} ⇒ I = ⟨0⟩; (2) pilih d ∈ I \ {0} bernorma minimum; (3) r = a − dq ∈ I memaksa r = 0 sehingga I ⊆ ⟨d⟩; (4) d ∈ I memberi ⟨d⟩ ⊆ I, jadi I = ⟨d⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Terapkan teorema pada ℤ, ℤ[i], dan ℚ[x]: ketiganya adalah daerah Euklides, sehingga ketiganya otomatis PID. Misalnya di ℚ[x], ideal I = ⟨x² − 1, x² + x − 2, x³ − 1⟩ pasti utama, dan pembangkitnya adalah FPB ketiga polinomial tersebut, yakni d = x − 1, sehingga I = ⟨x − 1⟩. Verifikasi: x² − 1 = (x − 1)(x + 1), x² + x − 2 = (x − 1)(x + 2), dan x³ − 1 = (x − 1)(x² + x + 1). Latihan: Tentukan pembangkit tunggal bagi ideal I = ⟨3 + 3i, 4 + 2i⟩ di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Konversnya salah: ada PID yang bukan daerah Euklides (contoh klasik ℤ[(1 + √−19)/2] dibahas di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menutup rantai bukti Bab 9A–9C dan menetapkan properti ideal utama pada Bab 9E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.2; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>E. Ideal berpembangkit dua unsur dan identitas Bézout di PID</h3></summary>
  <p><strong>Catatan:</strong> Di dalam setiap PID (meski tanpa algoritma pembagian), setiap pasangan (a, b) tetap memiliki FPB dan memenuhi identitas Bézout d = ax + by.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan eksistensi FPB dan identitas Bézout dalam sebarang PID tanpa menggunakan algoritma Euklides.</p>
  <h4>Poin bahasan</h4><p>Misalkan D adalah PID dan a, b ∈ D. Karena I = ⟨a, b⟩ = {ax + by : x, y ∈ D} adalah ideal di D, definisi PID menjamin ada d ∈ D sehingga ⟨a, b⟩ = ⟨d⟩. Berdasarkan Bab 4B, d otomatis menjadi FPB(a, b) dan karena d ∈ ⟨a, b⟩ maka terdapat x, y ∈ D dengan d = ax + by.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam setiap PID, ⟨a, b⟩ = ⟨d⟩ menyiratkan eksistensi FPB(a, b) = d dan berlakunya identitas Bézout d = ax + by.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun ideal I = ⟨a, b⟩, gunakan aksioma PID untuk menulis I = ⟨d⟩, lalu simpulkan sifat FPB dan kombinasi linear tanpa merujuk ke fungsi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada PID non-Euklides D = ℤ[ω] dengan ω = (1 + √−19)/2 (yang dibahas pada Bab 18), kita tetap dapat menyimpulkan bahwa setiap pasangan a, b ∈ D mempunyai FPB yang dapat ditulis sebagai ax + by meskipun tidak ada algoritma Euklides. Di PID konkret ℤ, ⟨14, 35⟩ = ⟨7⟩ memberi 7 = FPB(14, 35) = 14(−2) + 35(1). Verifikasi: −28 + 35 = 7. Latihan: Buktikan bahwa dalam PID, jika ⟨a⟩ + ⟨b⟩ = D dan a | bc, maka a | c.</p>
  <h4>Batas Cakupan</h4><p>Memberi bukti eksistensi murni; tidak menyediakan algoritma untuk menghitung (x, y) bila D bukan daerah Euklides.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4B dan Bab 9D, serta menjadi senjata utama membuktikan unsur tak tereduksi adalah prima pada Bab 10C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Unsur tak tereduksi dan unsur prima</h2></summary>
  <p><strong>Catatan:</strong> Bab ini membedakan secara tajam antara unsur tak tereduksi (definisi melalui faktorisasi) dan unsur prima (definisi melalui keterbagian hasil kali), serta membuktikan kapan keduanya berimpit atau terpisah.</p>
  <details>
  <summary><h3>A. Unsur prima selalu tak tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Di dalam setiap daerah integral, setiap unsur prima otomatis tak tereduksi melalui hukum pencoretan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan implikasi p prima ⇒ p tak tereduksi pada sebarang daerah integral D tanpa memerlukan PID maupun UFD.</p>
  <h4>Poin bahasan</h4><p>Misalkan p ∈ D adalah unsur prima (p ≠ 0, p ∉ D×, dan p | ab ⇒ p | a atau p | b). Andaikan p = ab. Karena p | ab dan p prima, maka p | a atau p | b. Tanpa mengurangi keumuman, misalkan p | a sehingga a = pc. Substitusi memberi p = pcb, atau p(1 − cb) = 0. Karena p ≠ 0 dan D daerah integral, diperoleh cb = 1 sehingga b ∈ D×. Jadi p tak tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Unsur p ∈ D \ ({0} ∪ D×) disebut tak tereduksi jika p = ab ⇒ a ∈ D× atau b ∈ D×; disebut prima jika p | ab ⇒ p | a atau p | b. Di setiap daerah integral berlaku: prima ⇒ tak tereduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan p prima ⇒ tak tereduksi, tulis p = ab, terapkan keprimaan p pada p | ab, lalu gunakan pencoretan p = pcb untuk menyimpulkan salah satu faktor adalah unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, bilangan 7 adalah prima (7 | ab ⇒ 7 | a atau 7 | b). Jika 7 = ab di ℤ, maka 7 | a atau 7 | b; jika 7 | a maka a = 7c sehingga 7 = 7cb ⇒ cb = 1 ⇒ b = ±1 ∈ ℤ×. Di ℚ[x], x − 2 prima karena ℚ[x]/⟨x − 2⟩ ≅ ℚ adalah daerah integral, sehingga x − 2 pasti tak tereduksi. Verifikasi: ⟨7⟩ adalah ideal prima di ℤ. Latihan: Tunjukkan secara langsung bahwa jika ⟨p⟩ adalah ideal prima tak nol di daerah integral D, maka p tak tereduksi.</p>
  <h4>Batas Cakupan</h4><p>Arah kebalikannya (tak tereduksi ⇒ prima) tidak berlaku secara umum; contoh penyangkal dikaji di Bab 10D.</p>
  <h4>Keterkaitan</h4><p>Menetapkan implikasi satu arah pada hierarki faktorisasi dan mengawali perbandingan dengan PID pada Bab 10B–10C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Ideal dari unsur tak tereduksi dalam PID</h3></summary>
  <p><strong>Catatan:</strong> Dalam sebuah PID, ideal ⟨p⟩ yang dibangkitkan oleh unsur tak tereduksi p langsung merupakan ideal maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pada PID, unsur p tak tereduksi mengakibatkan ⟨p⟩ adalah ideal maksimal (dan karenanya ideal prima).</p>
  <h4>Poin bahasan</h4><p>Misalkan D adalah PID dan p tak tereduksi. Ambil sebarang ideal J dengan ⟨p⟩ ⊆ J ⊆ D. Karena D adalah PID, ada m ∈ D sehingga J = ⟨m⟩. Dari p ∈ ⟨m⟩ diperoleh p = mr untuk suatu r ∈ D. Karena p tak tereduksi, m ∈ D× (yang memberi J = D) atau r ∈ D× (yang memberi m ~ p sehingga J = ⟨p⟩). Jadi ⟨p⟩ maksimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam PID D: p tak tereduksi ⇒ ⟨p⟩ ideal maksimal ⇒ ⟨p⟩ ideal prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan ⟨p⟩ maksimal di PID, misalkan ⟨p⟩ ⊆ ⟨m⟩ ⊆ D, tuliskan p = mr, lalu gunakan ketaktereduksian p untuk memaksa ⟨m⟩ = D atau ⟨m⟩ = ⟨p⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x] (yang merupakan PID), p(x) = x² + 1 tak tereduksi karena tidak memiliki akar di ℚ. Oleh karena itu ⟨x² + 1⟩ maksimal di ℚ[x], dan hasil baginya ℚ[x]/⟨x² + 1⟩ ≅ ℚ(i) adalah medan. Di ℤ[i], p = 1 + i tak tereduksi karena N(1 + i) = 2 prima di ℤ, sehingga ⟨1 + i⟩ maksimal dan ℤ[i]/⟨1 + i⟩ ≅ 𝔽₂. Verifikasi: |ℤ[i]/⟨1 + i⟩| = N(1 + i) = 2. Latihan: Buktikan bahwa ⟨x² + x + 1⟩ maksimal di 𝔽₂[x] dengan memeriksa ketaktereduksiannya.</p>
  <h4>Batas Cakupan</h4><p>Bergantung mutlak pada sifat PID agar ideal antara J dapat ditulis sebagai ⟨m⟩; gagal di ℤ[x] di mana ⟨x⟩ prima tetapi tidak maksimal.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori ideal maksimal (Buku 18) dengan kesamaan tak tereduksi dan prima di Bab 10C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.2; §8.3.</p>
  </details>
  <details>
  <summary><h3>C. Di dalam PID setiap unsur tak tereduksi adalah prima</h3></summary>
  <p><strong>Catatan:</strong> Dalam PID, sifat tak tereduksi berimpit penuh dengan sifat prima, baik lewat bukti ideal maksimal maupun lewat identitas Bézout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan p tak tereduksi ⇒ p prima di dalam PID menggunakan dua jalur (ideal maksimal dan identitas Bézout).</p>
  <h4>Poin bahasan</h4><p>Jalur 1 (Ideal): Dari Bab 10B, ⟨p⟩ maksimal sehingga ⟨p⟩ prima; maka p | ab ⇔ ab ∈ ⟨p⟩ ⇒ a ∈ ⟨p⟩ atau b ∈ ⟨p⟩ ⇔ p | a atau p | b. Jalur 2 (Bézout): Jika p | ab dan p ∤ a, maka FPB(p, a) = 1 (karena satu-satunya pembagi p hanyalah unit dan sekawan p), sehingga px + ay = 1 (Bab 9E), lalu b = b(px + ay) = p(bx) + (ab)y habis dibagi p.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam PID (khususnya dalam setiap daerah Euklides), unsur p tak tereduksi jika dan hanya jika p prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan jalur ideal maksimal untuk bukti konseptual ringkas, atau jalur Bézout px + ay = 1 untuk bukti elementer Lema Euklides.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, karena 5 tak tereduksi dan 5 ∤ 12, FPB(5, 12) = 1 memberi 5(5) + 12(−2) = 1. Bila 5 | 12b, maka b = 5(5b) + (12b)(−2) habis dibagi 5. Di ℚ[x], x² + 1 tak tereduksi sehingga jika (x² + 1) | f(x)g(x), maka (x² + 1) | f(x) atau (x² + 1) | g(x). Verifikasi: untuk f = x² − 1 dan g = x⁴ − 1, (x² + 1) | fg dan memang (x² + 1) | (x⁴ − 1). Latihan: Terapkan jalur Bézout pada p = 2 + i di ℤ[i] jika (2 + i) | (3 + i)b.</p>
  <h4>Batas Cakupan</h4><p>Persamaan tak tereduksi = prima berlaku di setiap UFD (Bab 13A), tetapi pembuktiannya di PID paling cepat lewat Bab 10B atau Bézout.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pembuktian ketunggalan faktorisasi di PID pada Bab 12. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>D. Penyangkal di daerah integral bukan UFD</h3></summary>
  <p><strong>Catatan:</strong> Di luar UFD, dapat muncul unsur yang tak tereduksi namun bukan prima, sehingga merusak ketunggalan faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan contoh eksplisit unsur tak tereduksi yang gagal menjadi unsur prima pada ℤ[√−5].</p>
  <h4>Poin bahasan</h4><p>Di dalam D = ℤ[√−5], unsur 2 memenuhi 2 | 6 = (1 + √−5)(1 − √−5), tetapi 2 ∤ (1 + √−5) dan 2 ∤ (1 − √−5) karena (1 ± √−5)/2 ∉ ℤ[√−5], sehingga 2 bukan unsur prima. Namun bila 2 = ab, norma memberi 4 = N(a)N(b); karena persamaan x² + 5y² = 2 tidak punya solusi bulat, tidak ada unsur bernorma 2, memaksa N(a) = 1 atau N(b) = 1 (unsur satuan), sehingga 2 tak tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Di ℤ[√−5] dengan norma N(x + y√−5) = x² + 5y², persamaan 2·3 = (1 + √−5)(1 − √−5) menghasilkan unsur tak tereduksi yang bukan prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan p = ab memaksa N(a) = 1 atau N(b) = 1 (tak ada unsur bernorma pembagi sejati), lalu tampilkan hasil kali xy yang habis dibagi p sementara p ∤ x dan p ∤ y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[√−5], uji p = 1 + √−5 dengan N(1 + √−5) = 1 + 5 = 6. Andaikan 1 + √−5 = ab, maka N(a)N(b) = 6 sehingga {N(a), N(b)} = {1, 6} atau {2, 3}. Persamaan x² + 5y² = 2 dan x² + 5y² = 3 tidak punya solusi integer (karena y ≠ 0 memberi x² + 5y² ≥ 5, sedangkan y = 0 memberi x² = 2 atau 3 yang tak mungkin). Jadi 1 + √−5 tak tereduksi. Tetapi (1 + √−5) | 6 = 2·3, padahal N(1 + √−5) = 6 tidak membagi N(2) = 4 maupun N(3) = 9, sehingga 1 + √−5 bukan prima! Verifikasi: (1 + √−5)(1 − √−5) = 1 − (−5) = 6. Latihan: Tunjukkan bahwa 3 juga tak tereduksi tetapi bukan prima di ℤ[√−5].</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan secara konkret mengapa ℤ[√−5] gagal menjadi UFD maupun PID (dibahas lagi di Bab 18C).</p>
  <h4>Keterkaitan</h4><p>Memisahkan secara tegas definisi tak tereduksi dan prima setelah Bab 10C, dan memanfaatkan teknik norma menuju Bab 10E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Norma bilangan prima sebagai saksi ketaktereduksian</h3></summary>
  <p><strong>Catatan:</strong> Pada domain bernorma kuadratik atau ℤ[i], jika N(z) adalah bilangan prima di ℤ, maka z pasti tak tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan keprimaan N(z) di ℤ untuk membuktikan ketaktereduksian z secara instan tanpa menguji semua faktor.</p>
  <h4>Poin bahasan</h4><p>Misalkan N : D → ℤ≥0 bersifat multiplikatif dengan sifat N(u) = 1 ⇔ u ∈ D×. Jika N(z) = p adalah bilangan prima di ℤ dan z = ab, maka p = N(a)N(b) di ℤ. Karena p prima di ℤ, salah satu faktor wajib N(a) = 1 atau N(b) = 1, sehingga a ∈ D× atau b ∈ D×. Dengan demikian z tak tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika N multiplikatif dengan N(u) = 1 ⇔ u ∈ D× dan N(z) prima di ℤ, maka z tak tereduksi di D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung N(z); jika N(z) bilangan prima di ℤ, langsung simpulkan z tak tereduksi. Jika N(z) komposit, periksa apakah ada unsur bernorma pembagi sejati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[i], unsur z = 3 + 2i memiliki N(3 + 2i) = 3² + 2² = 13 yang merupakan bilangan prima di ℤ. Jika 3 + 2i = ab, maka N(a)N(b) = 13 memaksa N(a) = 1 atau N(b) = 1, jadi a ∈ {±1, ±i} atau b ∈ {±1, ±i}; kesimpulannya 3 + 2i tak tereduksi (dan karena ℤ[i] PID, 3 + 2i juga prima Gauss). Sebaliknya, z = 3 memiliki N(3) = 9 (komposit), namun 3 tetap tak tereduksi di ℤ[i] karena x² + y² = 3 tidak punya solusi bulat! Verifikasi: 3² + 2² = 13 prima. Latihan: Tentukan apakah 4 + i dan 2 + 2i tak tereduksi di ℤ[i] menggunakan normanya.</p>
  <h4>Batas Cakupan</h4><p>Konversnya salah: z bisa tak tereduksi meskipun N(z) = p² (seperti z = 3 di ℤ[i] atau z = 2 di ℤ[√−5]).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan alat praktis uji ketaktereduksian dan menyiapkan faktorisasi pada Bab 11–12. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Keberadaan faktorisasi dalam daerah ideal utama</h2></summary>
  <p><strong>Catatan:</strong> Bab ini membuktikan bahwa setiap unsur tak nol bukan satuan dalam PID dapat difaktorkan menjadi hasil kali berhingga unsur tak tereduksi melalui kondisi rantai naik pada ideal (ACCP).</p>
  <details>
  <summary><h3>A. Gabungan rantai naik ideal adalah ideal</h3></summary>
  <p><strong>Catatan:</strong> Gabungan dari rantai naik berurutan ideal-ideal I₁ ⊆ I₂ ⊆ I₃ ⊆ … di sebarang gelanggang tetap membentuk sebuah ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa I = ⋃ₙ₌₁^∞ Iₙ merupakan ideal apabila I₁ ⊆ I₂ ⊆ … adalah rantai menanjak.</p>
  <h4>Poin bahasan</h4><p>Sifat inklusi berurutan memastikan setiap dua unsur x, y ∈ I pasti pernah muncul bersama di suatu tahap yang sama: jika x ∈ Iₘ dan y ∈ Iₖ, ambil M = maks(m, k) sehingga x, y ∈ I_M. Karena I_M adalah ideal, x − y ∈ I_M ⊆ I, dan untuk sebarang r ∈ D berlaku rx ∈ I_M ⊆ I. Jadi I adalah ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk rantai ideal I₁ ⊆ I₂ ⊆ ⋯ di gelanggang komutatif R, gabungannya I = ⋃ₙ₌₁^∞ Iₙ adalah sebuah ideal di R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua unsur x ∈ Iₘ dan y ∈ Iₖ, pindah ke indeks maksimum M = maks(m, k) dengan Iₘ, Iₖ ⊆ I_M, lalu gunakan sifat ideal pada I_M.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, ambil rantai menanjak ⟨24⟩ ⊆ ⟨12⟩ ⊆ ⟨4⟩ ⊆ ⟨2⟩ ⊆ ⟨2⟩ ⊆ …. Gabungan seluruh himpunan dalam rantai ini sama dengan ⟨2⟩, yang merupakan ideal di ℤ. Bandingkan dengan gabungan dua ideal yang tidak membentuk rantai, seperti 2ℤ ∪ 3ℤ: 2 ∈ 2ℤ dan 3 ∈ 3ℤ, tetapi 2 + 3 = 5 ∉ 2ℤ ∪ 3ℤ (bukan ideal). Verifikasi: ⟨24⟩ = {24k} ⊆ ⟨12⟩ = {12k} ⊆ ⟨4⟩ = {4k} ⊆ ⟨2⟩. Latihan: Tunjukkan bahwa gabungan rantai ideal ⟨x³⟩ ⊆ ⟨x²⟩ ⊆ ⟨x⟩ ⊆ ⟨x⟩ ⊆ … di ℚ[x] adalah ideal utama.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini berlaku di sebarang gelanggang komutatif; sifat PID baru dipakai pada Bab 11B untuk menstabilkan rantai.</p>
  <h4>Keterkaitan</h4><p>Mengawali bukti kondisi rantai naik ideal utama (ACCP) dan menjadi bahan langsung bagi Bab 11B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Stabilisasi rantai naik ideal dalam PID</h3></summary>
  <p><strong>Catatan:</strong> Dalam sebuah PID, setiap rantai naik ideal I₁ ⊆ I₂ ⊆ … wajib berhenti (stabil) pada suatu indeks berhingga N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat Kondisi Rantai Naik (ACC) pada PID dengan memanfaatkan pembangkit tunggal dari gabungan rantai.</p>
  <h4>Poin bahasan</h4><p>Dari Bab 11A, gabungan I = ⋃ₙ₌₁^∞ Iₙ adalah ideal. Karena D adalah PID, I bersifat utama, yakni I = ⟨a⟩ untuk suatu unsur tunggal a ∈ I. Karena a berada di dalam gabungan, pasti terdapat indeks N sehingga a ∈ I_N. Akibatnya ⟨a⟩ = I ⊆ I_N ⊆ Iₙ ⊆ I untuk semua n ≥ N, memaksa Iₙ = I_N.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam PID D, setiap rantai naik ideal I₁ ⊆ I₂ ⊆ ⋯ menstabil pada suatu indeks N (yakni Iₙ = I_N untuk semua n ≥ N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk I = ⋃ Iₙ, tulis I = ⟨a⟩ memakai definisi PID, cari indeks N di mana a ∈ I_N, lalu simpulkan I_N = I sehingga rantai berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, ambil rantai yang dimulai dari ⟨60⟩ dan selalu diperbesar secara ketat: ⟨60⟩ ⊊ ⟨30⟩ ⊊ ⟨15⟩ ⊊ ⟨5⟩ ⊊ ⟨1⟩ = ℤ. Panjang rantai ketat maksimalnya hanya 4 langkah karena gabungan ideal berada dalam PID. Dalam ℚ[x], rantai ⟨x⁴ − 1⟩ ⊊ ⟨x² − 1⟩ ⊊ ⟨x − 1⟩ juga berhenti pada langkah ke-3 (atau ke-4 di ⟨1⟩). Verifikasi: pembangkit gabungan I = ⟨1⟩ muncul sejak langkah ke-4 (1 ∈ ⟨1⟩). Latihan: Buatlah rantai menanjak sejati terpanjang dari ideal yang memuat 36 di ℤ.</p>
  <h4>Batas Cakupan</h4><p>Sifat ACC ini juga berlaku pada gelanggang Noether seperti ℤ[x] meski bukan PID, tetapi di sini dibuktikan khusus untuk PID.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11A untuk membatasi pemfaktoran tak hingga dan langsung dipakai pada Bab 11C–11D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>C. Pemecahan unsur tereduksi memunculkan rantai naik ketat</h3></summary>
  <p><strong>Catatan:</strong> Setiap kali suatu unsur a difaktorkan secara tak trivial a = bc (b, c bukan unsur satuan), ideal ⟨a⟩ membesar secara ketat menjadi ⟨a⟩ ⊊ ⟨b⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan inklusi ketat ⟨a⟩ ⊊ ⟨b⟩ ketika a = bc dengan b, c ∉ D× untuk membangun rantai naik tak terbatas dalam bukti kontradiksi.</p>
  <h4>Poin bahasan</h4><p>Dari a = bc, berlaku b | a sehingga ⟨a⟩ ⊆ ⟨b⟩ (Bab 1E). Andai ⟨a⟩ = ⟨b⟩, maka Bab 2C menyatakan b | a dan a | b, sehingga b = au = bcu untuk suatu u ∈ D×, yang menurut pencoretan (Bab 1A) memberi cu = 1 dan memaksa c ∈ D× (kontradiksi). Jadi ⟨a⟩ ⊊ ⟨b⟩ secara ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a = bc dengan c ∉ D× (a ≠ 0), maka ⟨a⟩ ⊊ ⟨b⟩ secara ketat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan inklusi ketat ⟨a⟩ ⊊ ⟨b⟩, tunjukkan a ∈ ⟨b⟩ lalu buktikan b ∉ ⟨a⟩ dengan mengandaikan b = ar dan menurunkan cr = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, ambil a = 12 = 4·3. Karena 3 ∉ ℤ×, berlaku ⟨12⟩ ⊊ ⟨4⟩ (sebab 4 ∈ ⟨4⟩ \ ⟨12⟩). Jika dipecah lagi 4 = 2·2, maka ⟨4⟩ ⊊ ⟨2⟩, membentuk rantai ketat ⟨12⟩ ⊊ ⟨4⟩ ⊊ ⟨2⟩. Sebaliknya, jika faktor keduanya unit seperti 12 = (−12)(−1), maka ⟨12⟩ = ⟨−12⟩ (tidak membesar). Verifikasi: 4 ∈ 4ℤ tetapi 4 ∉ 12ℤ. Latihan: Tunjukkan bahwa di ℚ[x], pemfaktoran x³ − x = (x² − 1)x menghasilkan inklusi ketat ⟨x³ − x⟩ ⊊ ⟨x² − 1⟩.</p>
  <h4>Batas Cakupan</h4><p>Berlaku di sebarang daerah integral; tidak tergantung pada PID.</p>
  <h4>Keterkaitan</h4><p>Mengubah pemfaktoran berulang menjadi rantai naik ketat agar bertabrakan dengan stabilisasi Bab 11B pada Bab 11D. Sumber: Judson (2024), §18.2; Dummit &amp; Foote (ed. 3, 2004), §8.3.</p>
  </details>
  <details>
  <summary><h3>D. Bukti kontradiksi keberadaan faktorisasi di PID</h3></summary>
  <p><strong>Catatan:</strong> Andai ada unsur tak nol bukan satuan di PID yang gagal memiliki faktorisasi tak tereduksi, pemecahan terus-menerus akan membentuk rantai naik ketat tak terhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan pembuktian bahwa setiap unsur tak nol bukan satuan dalam PID dapat ditulis sebagai hasil kali berhingga unsur tak tereduksi.</p>
  <h4>Poin bahasan</h4><p>Andaikan himpunan unsur tak nol bukan satuan yang tidak dapat difaktorkan menjadi unsur tak tereduksi tidak kosong; atau secara langsung: jika a₀ gagal difaktorkan, maka a₀ tidak tak tereduksi sehingga a₀ = a₁b₁ (bukan satuan). Setidaknya salah satu faktor, katakan a₁, pasti juga gagal difaktorkan (jika keduanya bisa difaktorkan, hasil kalinya juga bisa). Pengulangan menghasilkan rantai ketat ⟨a₀⟩ ⊊ ⟨a₁⟩ ⊊ ⟨a₂⟩ ⊊ … yang melanggar Bab 11B.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam PID D, setiap unsur a ∈ D \ ({0} ∪ D×) adalah hasil kali berhingga unsur tak tereduksi: a = p₁p₂⋯pᵣ (r ≥ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan argumen pembelahan biner: jika a tidak punya faktorisasi tak tereduksi, pecah a = bc dan pilih salah satu faktor yang juga gagal difaktorkan, menghasilkan rantai naik ketat tak berujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di PID ℤ[i], pecahkan a₀ = 6 + 6i menjadi unsur tak tereduksi: 6 + 6i = 6(1 + i) = 2·3·(1 + i) = (1 + i)(1 − i)·3·(1 + i) = (−i)(1 + i)²·3·(1 + i) = −i(1 + i)³·3. Setiap faktor (1 + i) bernorma 2 (prima) dan 3 bernorma 9 tak tereduksi di ℤ[i], sedangkan −i ∈ (ℤ[i])×. Rantai ideal pembentuknya berhenti dalam langkah berhingga! Verifikasi: (−i)(1 + i)³·3 = (−i)(−2 + 2i)·3 = (2 + 2i)·3 = 6 + 6i. Latihan: Faktorkan 10 di ℤ[i] menjadi hasil kali unsur satuan dan unsur tak tereduksi di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Membuktikan keberadaan faktorisasi di PID; belum membuktikan ketunggalannya (dibahas di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 11A–11C untuk menuntaskan bagian eksistensi UFD sebelum membuktikan ketunggalan di Bab 12. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan khusus unsur satuan dan unsur nol</h3></summary>
  <p><strong>Catatan:</strong> Teorema faktorisasi tunggal hanya berlaku untuk unsur tak nol bukan satuan; unsur satuan adalah hasil kali kosong (0 faktor), sedangkan nol tidak difaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan posisi unsur nol dan unsur satuan dalam definisi Daerah Faktorisasi Tunggal (UFD).</p>
  <h4>Poin bahasan</h4><p>Jika 0 dimasukkan, 0 = 0·p = 0·p² akan menghancurkan ketunggalan banyak faktor. Jika unsur satuan u dimasukkan, a = u·p₁⋯pᵣ akan memiliki panjang tak terbatas karena u = u·u⁻¹·u. Oleh karena itu definisi UFD mengecualikan 0 dan D× (atau menyatakan faktorisasi u = hasil kali 0 faktor tak tereduksi yang dikalikan satuan u).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain faktorisasi berlaku bagi D \ ({0} ∪ D×); unsur satuan dipandang sebagai produk kosong dikalikan satuan, dan 0 dikecualikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa syarat a ≠ 0 dan a ∉ D× sebelum menguraikan a menjadi faktor tak tereduksi atau menghitung banyaknya faktor prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ, bilangan 12 = 2²·3 mempunyai 3 faktor prima (menghitung multiplisitas: 2, 2, 3), bukan tak hingga seperti (−1)(−1)·2²·3 karena −1 ∈ ℤ× adalah satuan, bukan prima. Di ℚ[x], konstanta tak nol seperti 5 adalah unsur satuan (derajat 0), sehingga ia tidak memiliki faktor polinomial tak tereduksi berderajat ≥ 1. Verifikasi: 5·(1/5) = 1 di ℚ[x]. Latihan: Jelaskan mengapa polinomial 3x² − 3 ∈ ℚ[x] hanya memiliki 2 faktor tak tereduksi monik (yaitu x − 1 dan x + 1), meskipun koefisien 3 muncul di depan.</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas definisi UFD agar bebas kontradiksi panjang faktor dan nol.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan pembatasan domain yang bersih menuju pembuktian ketunggalan di Bab 12. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Ketunggalan faktorisasi dalam daerah ideal utama</h2></summary>
  <p><strong>Catatan:</strong> Bab ini membuktikan ketunggalan faktorisasi hingga urutan dan unsur satuan pada PID (sehingga PID ⇒ UFD) melalui sifat keprimaan unsur tak tereduksi dan induksi.</p>
  <details>
  <summary><h3>A. Unsur prima membagi hasil kali berhingga</h3></summary>
  <p><strong>Catatan:</strong> Jika unsur prima p membagi hasil kali berhingga b₁b₂⋯bₛ, maka p wajib membagi sedikitnya satu faktor bⱼ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan perluasan definisi unsur prima dari 2 faktor ke s faktor melalui induksi matematika.</p>
  <h4>Poin bahasan</h4><p>Kasus dasar s = 2 adalah definisi unsur prima: p | b₁b₂ ⇒ p | b₁ atau p | b₂. Untuk s &gt; 2, tulis b₁b₂⋯bₛ = b₁(b₂⋯bₛ). Jika p | b₁, selesai; jika tidak, keprimaan memaksa p | (b₂⋯bₛ), yang menurut hipotesis induksi menjamin p | bⱼ untuk suatu j ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p ∈ D prima dan p | ∏ⱼ₌₁ˢ bⱼ, maka terdapat j ∈ {1, …, s} sehingga p | bⱼ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan hasil kali menjadi faktor pertama dan sisa (s − 1) faktor, terapkan sifat prima dua suku, lalu ulangi secara induktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[i], ambil p = 2 + i (prima karena N(2 + i) = 5). Diketahui (2 + i) membagi hasil kali (1 + i)(3 − i)(4 + 3i) = (4 + 2i)(4 + 3i) = 10 + 20i = (2 + i)(8 + 4i). Periksa tiap faktor: N(1 + i) = 2 (5 ∤ 2), N(4 + 3i) = 25 tetapi (4 + 3i)/(2 + i) = (11 + 2i)/5 ∉ ℤ[i], sedangkan 3 − i = (2 + i)(1 − i) tepat terbagi oleh 2 + i! Verifikasi: (2 + i)(1 − i) = 2 − 2i + i + 1 = 3 − i. Latihan: Tunjukkan faktor mana pada (x² + 1)(x − 2)(x³ + x + 1) di ℚ[x] yang habis dibagi oleh unsur prima x² + x + 1? (Petunjuk: uji apakah (x² + x + 1) membagi hasil kali tersebut terlebih dahulu).</p>
  <h4>Batas Cakupan</h4><p>Sifat ini gagal bila p hanya tak tereduksi di luar UFD (seperti 2 | (1 + √−5)(1 − √−5) di Bab 10D).</p>
  <h4>Keterkaitan</h4><p>Memakai kesetaraan tak tereduksi = prima dari Bab 10C untuk menyiapkan pencocokan pasangan faktor pada Bab 12B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Memasangkan dua faktor tak tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Jika unsur prima p membagi unsur tak tereduksi q, maka p dan q wajib saling sekawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan p | q ⇒ p ~ q ketika p dan q keduanya tak tereduksi (dan p prima).</p>
  <h4>Poin bahasan</h4><p>Misalkan p | q, sehingga q = pc untuk suatu c ∈ D. Karena q adalah unsur tak tereduksi, salah satu dari p atau c harus menjadi unsur satuan. Namun p sebagai unsur prima tidak boleh menjadi unsur satuan (p ∉ D×), sehingga wajib c ∈ D×, yang berarti q = pc adalah sekawan dari p (p ~ q).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p prima (atau tak tereduksi) dan q tak tereduksi memenuhi p | q, maka p ~ q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis q = pc dari p | q, gunakan fakta p ∉ D× bersama ketaktereduksian q untuk menyimpulkan c ∈ D×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], misalkan p = 2x + 2 dan q = x + 1. Karena p | q (x + 1 = (1/2)(2x + 2)) dan p tak tereduksi serta tidak satuan, faktor pengali 1/2 adalah unsur satuan di ℚ[x], sehingga p ~ q. Di ℤ[i], p = 1 + 2i membagi q = −2 + i dengan q = i·p dan i ∈ (ℤ[i])×, sehingga p ~ q. Verifikasi: i(1 + 2i) = i − 2 = −2 + i. Latihan: Buktikan bahwa di ℤ[x], 2x + 2 membagi 2x + 2 tetapi tidak membagi x + 1, sehingga 2x + 2 justru tereduksi = 2(x + 1) di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Memerlukan kedua pihak bukan satuan dan q benar-benar tak tereduksi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 12A menuju penghapusan satu pasang faktor di Bab 12C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3.</p>
  </details>
  <details>
  <summary><h3>C. Penghapusan satu pasangan faktor lewat pencoretan</h3></summary>
  <p><strong>Catatan:</strong> Setelah menemukan p₁ ~ qⱼ pada dua faktorisasi p₁⋯pᵣ = q₁⋯qₛ, kita dapat mencoret keduanya sambil menyerap faktor satuan ke faktor tersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan langkah pengurangan panjang faktorisasi dari r menjadi r − 1 secara presisi dengan menjaga faktor satuan.</p>
  <h4>Poin bahasan</h4><p>Dari Bab 12A–12B, p₁ membagi salah satu qⱼ (setelah penyusunan ulang indeks, anggap j = 1), sehingga q₁ = u·p₁ dengan u ∈ D×. Substitusi ke persamaan p₁p₂⋯pᵣ = (up₁)q₂⋯qₛ memberi p₁(p₂⋯pᵣ − uq₂⋯qₛ) = 0. Karena p₁ ≠ 0 dan D daerah integral, pencoretan (Bab 1A) menghasilkan p₂⋯pᵣ = (uq₂)q₃⋯qₛ (jika s ≥ 2), dan uq₂ tetap unsur tak tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika q₁ = up₁ (u ∈ D×), maka p₁p₂⋯pᵣ = q₁q₂⋯qₛ tereduksi menjadi p₂⋯pᵣ = q'₂q₃⋯qₛ dengan q'₂ = uq₂ ~ q₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ulang faktor kanan agar q₁ ~ p₁ berada di depan, ganti q₁ dengan up₁, coret p₁, lalu gabungkan u ke q₂ (atau ke faktor satuan bila r = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[i], bandingkan dua faktorisasi dari 5: (2 + i)(2 − i) = (1 − 2i)(1 + 2i). Ambil p₁ = 2 + i; ia membagi q₁ = 1 − 2i karena 1 − 2i = (−i)(2 + i) dengan u = −i ∈ (ℤ[i])×. Mencoret (2 + i) memberi 2 − i = (−i)(1 + 2i) = 2 − i (sekawan dengan q₂ = 1 + 2i). Verifikasi: (−i)(2 + i) = −2i + 1 = 1 − 2i dan (−i)(1 + 2i) = 2 − i. Latihan: Lakukan langkah penghapusan serupa pada dua faktorisasi 12 di ℤ: 2·2·3 = (−3)·(−2)·2.</p>
  <h4>Batas Cakupan</h4><p>Memastikan faktor satuan u diserap ke q₂ (bila s ≥ 2) agar seluruh faktor tetap berupa unsur tak tereduksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah induktif inti bagi bukti ketunggalan lengkap di Bab 12D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>D. Induksi ketunggalan dan teorema PID adalah UFD</h3></summary>
  <p><strong>Catatan:</strong> Mengulang langkah pencoretan dari r = 1 hingga r umum membuktikan r = s dan setiap pasangan faktor saling sekawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuntaskan pembuktian ketunggalan faktorisasi sehingga menyimpulkan bahwa setiap PID adalah UFD.</p>
  <h4>Poin bahasan</h4><p>Gunakan induksi terhadap r (banyaknya faktor kiri). Jika r = 1, p₁ = q₁⋯qₛ; karena p₁ tak tereduksi dan tidak ada qⱼ yang satuan, hanya mungkin s = 1 dan p₁ = q₁. Untuk r &gt; 1, Bab 12C mencoret p₁ dan q₁ = up₁ sehingga tersisa r − 1 faktor di kiri dan s − 1 di kanan. Hipotesis induksi menyimpulkan r − 1 = s − 1 (jadi r = s) serta pasangan sekawan untuk sisa faktornya. Bersama Bab 11D, terbukti PID ⇒ UFD.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap PID adalah Daerah Faktorisasi Tunggal (PID ⇒ UFD): faktorisasi a = p₁⋯pᵣ tunggal dalam jumlah faktor r dan pasangan sekawan pᵢ ~ q_{σ(i)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan kasus dasar r = 1 terlebih dahulu, lalu terapkan langkah induksi Bab 12C untuk menurunkan panjang dari r ke r − 1 dan menyimpulkan ketunggalan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Karena ℤ, ℤ[i], dan ℚ[x] adalah daerah Euklides (Bab 5–8), maka ketiganya adalah PID (Bab 9D), dan menurut teorema ini ketiganya adalah UFD. Misalnya polinomial x⁴ − 1 di ℚ[x] hanya memiliki satu cara pemfaktoran monik tak tereduksi hingga urutan: (x − 1)(x + 1)(x² + 1). Tidak ada faktorisasi lain atas ℚ[x] yang menghasilkan faktor berbeda selain sekawannya (seperti (2x − 2)((1/2)x + 1/2)(x² + 1)). Verifikasi: (x − 1)(x + 1)(x² + 1) = (x² − 1)(x² + 1) = x⁴ − 1. Latihan: Tuliskan rantai implikasi lengkap yang membuktikan ℤ[i] adalah UFD.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan PID ⇒ UFD; contoh UFD yang bukan PID (seperti ℤ[x] dan ℚ[x, y]) dibahas pada Bab 16 dan Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan hierarki utama ED ⇒ PID ⇒ UFD dan menyiapkan kajian struktur pembagi dalam UFD pada Bab 13. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>E. Sertifikat lengkap Daerah Faktorisasi Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Daerah Faktorisasi Tunggal (UFD) didefinisikan secara aksiomatis tepat oleh dua syarat: keberadaan faktorisasi dan ketunggalannya hingga urutan dan sekawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kedua aksioma UFD (eksistensi dan ketunggalan) secara terpisah untuk mendiagnosis mengapa suatu domain lolos atau gagal menjadi UFD.</p>
  <h4>Poin bahasan</h4><p>Suatu daerah integral D disebut UFD jika untuk setiap a ∈ D \ ({0} ∪ D×): (1) a dapat ditulis sebagai hasil kali berhingga unsur tak tereduksi; (2) jika a = p₁⋯pᵣ = q₁⋯qₛ dengan pᵢ, qⱼ tak tereduksi, maka r = s dan terdapat permutasi σ sehingga pᵢ ~ q_{σ(i)}. Kegagalan (1) muncul pada gelanggang fungsi holomorfik atau bilangan aljabar tertentu, sedangkan kegagalan (2) muncul pada ℤ[√−5].</p>
  <h4>Definisi &amp; notasi</h4><p>Aksioma UFD terdiri dari dua bagian independen: (UFD-1) Eksistensi faktorisasi tak tereduksi; (UFD-2) Ketunggalan hingga urutan dan unsur satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menguji UFD, verifikasi terlebih dahulu kedua syarat secara terpisah (atau gunakan syarat setara: ACCP + setiap tak tereduksi adalah prima).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ℤ[√−5], syarat (UFD-1) terpenuhi (karena norma N(a + b√−5) = a² + 5b² membatasi panjang faktorisasi tiap unsur ke ≤ log₂ N(z)), tetapi syarat (UFD-2) gagal pada 6 = 2·3 = (1 + √−5)(1 − √−5) di mana N(2) = 4, N(3) = 9, dan N(1 ± √−5) = 6 sehingga 2 tidak sekawan dengan 1 ± √−5. Verifikasi: 2 ∤ (1 + √−5) dan 2 ∤ (1 − √−5). Latihan: Pada ℤ[√−6], periksa apakah faktorisasi 6 = 2·3 = (−√−6)(√−6) melanggar (UFD-2).</p>
  <h4>Batas Cakupan</h4><p>Karakterisasi setara UFD (ACCP + tak tereduksi ⇒ prima) dirangkum di Bab 13A; detail domain non-Noether tidak dikaji di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka pembahasan sifat internal UFD pada Bab 13. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Struktur pembagi dalam daerah faktorisasi tunggal</h2></summary>
  <p><strong>Catatan:</strong> Bab ini menguraikan bagaimana faktorisasi tunggal di dalam UFD menyamakan unsur tak tereduksi dengan unsur prima serta memberikan rumus eksponen untuk FPB, KPK, dan hasil kali keduanya.</p>
  <details>
  <summary><h3>A. Setiap unsur tak tereduksi adalah prima dalam UFD</h3></summary>
  <p><strong>Catatan:</strong> Sekalipun tidak semua UFD merupakan PID, kesetaraan antara unsur tak tereduksi dan unsur prima tetap berlaku di setiap UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan p tak tereduksi ⇒ p prima di sebarang UFD tanpa menggunakan identitas Bézout maupun ideal utama.</p>
  <h4>Poin bahasan</h4><p>Misalkan D adalah UFD, p tak tereduksi, dan p | ab, sehingga ab = pc untuk suatu c ∈ D. Jika a = 0 atau b = 0 maka jelas p | a atau p | b. Jika a, b ≠ 0, uraikan a, b, dan c menjadi hasil kali unsur tak tereduksi (dan faktor satuan jika ada). Menurut ketunggalan faktorisasi di D, p wajib sekawan dengan salah satu faktor tak tereduksi dari a atau b, sehingga p | a atau p | b.</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam sebarang UFD D: unsur p tak tereduksi jika dan hanya jika p adalah unsur prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan p tak tereduksi ⇒ prima di UFD, faktorkan kedua sisi persamaan ab = pc ke faktor tak tereduksi dan gunakan ketunggalan faktorisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di UFD ℤ[x] (yang bukan PID), p(x) = x tak tereduksi karena berderajat 1 dan primitif. Jika x | f(x)g(x) di ℤ[x], maka berdasarkan ketunggalan faktorisasi di ℤ[x], faktor x harus muncul (hingga tanda ±1) pada faktorisasi f(x) atau faktorisasi g(x), sehingga x | f(x) atau x | g(x). Verifikasi: x | (2x + 4)(3x²) memberi x | 3x². Latihan: Buktikan bahwa di ℤ[x], unsur 2 adalah unsur prima menggunakan ketunggalan faktorisasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak lagi bergantung pada kombinasi Bézout (yang memang gagal di ℤ[x]); berlaku murni dari aksioma UFD.</p>
  <h4>Keterkaitan</h4><p>Membalik sudut pandang dari Bab 10C ke konteks UFD umum dan melandasi eksponen prima pada Bab 13B–13D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. FPB dari eksponen minimum faktor prima</h3></summary>
  <p><strong>Catatan:</strong> Dalam sebuah UFD, setiap pasangan unsur tak nol dapat ditulis atas basis faktor prima yang sama sehingga FPB-nya langsung dibaca dari pangkat minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung FPB(a, b) di UFD menggunakan daftar faktor prima bersama dan fungsi minimum min(eᵢ, fᵢ).</p>
  <h4>Poin bahasan</h4><p>Jika a = u ∏ᵢ₌₁ᵏ pᵢ^{eᵢ} dan b = v ∏ᵢ₌₁ᵏ pᵢ^{fᵢ} (dengan pᵢ tak tereduksi tak saling sekawan, eᵢ, fᵢ ≥ 0, dan u, v ∈ D×), maka d = ∏ᵢ₌₁ᵏ pᵢ^{min(eᵢ, fᵢ)} membagi a dan b. Sebaliknya, setiap pembagi persekutuan c hanya boleh memuat pᵢ dengan pangkat ≤ eᵢ dan ≤ fᵢ, sehingga c | d.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam UFD, untuk a ~ ∏ pᵢ^{eᵢ} dan b ~ ∏ pᵢ^{fᵢ}, berlaku FPB(a, b) ~ ∏ᵢ₌₁ᵏ pᵢ^{min(eᵢ, fᵢ)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan a dan b ke dalam basis prima yang disamakan (sisipkan pangkat 0 bila perlu), lalu ambil pangkat terkecil min(eᵢ, fᵢ) untuk setiap prima pᵢ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di UFD ℤ[x], faktorkan f(x) = 12(x − 1)²(x + 2) = 2²·3¹·(x − 1)²·(x + 2)¹ dan g(x) = 18(x − 1)(x + 2)³ = 2¹·3²·(x − 1)¹·(x + 2)³. Dengan eksponen minimum per faktor prima {2, 3, x − 1, x + 2}, diperoleh FPB(f, g) = 2^min(2,1)·3^min(1,2)·(x − 1)^min(2,1)·(x + 2)^min(1,3) = 2·3·(x − 1)(x + 2) = 6(x − 1)(x + 2). Verifikasi: f = 2(x − 1)·FPB(f, g) dan g = 3(x + 2)²·FPB(f, g). Latihan: Hitung FPB dari 360 dan 450 di ℤ menggunakan rumus eksponen minimum.</p>
  <h4>Batas Cakupan</h4><p>Rumus eksponen ini tidak menyediakan cara cepat mencari faktorisasi prima (berbeda dari algoritma Euklides), tetapi membuktikan eksistensi FPB di setiap UFD.</p>
  <h4>Keterkaitan</h4><p>Menerapkan ketunggalan faktorisasi Bab 12D–13A dan berpasangan langsung dengan rumus KPK di Bab 13C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3.</p>
  </details>
  <details>
  <summary><h3>C. KPK dari eksponen maksimum faktor prima</h3></summary>
  <p><strong>Catatan:</strong> Secara dual terhadap FPB, KPK(a, b) di UFD dibentuk dengan mengambil eksponen maksimum maks(eᵢ, fᵢ) untuk setiap faktor prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung KPK(a, b) di UFD menggunakan daftar faktor prima bersama dan fungsi maksimum maks(eᵢ, fᵢ).</p>
  <h4>Poin bahasan</h4><p>Dengan menulis a = u ∏ᵢ₌₁ᵏ pᵢ^{eᵢ} dan b = v ∏ᵢ₌₁ᵏ pᵢ^{fᵢ} (eᵢ, fᵢ ≥ 0), unsur m = ∏ᵢ₌₁ᵏ pᵢ^{maks(eᵢ, fᵢ)} habis dibagi oleh a dan b. Setiap kelipatan persekutuan k dari a dan b wajib memuat setiap pᵢ dengan pangkat ≥ eᵢ dan ≥ fᵢ (berdasarkan keprimaan pᵢ), sehingga m | k.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam UFD, untuk a ~ ∏ pᵢ^{eᵢ} dan b ~ ∏ pᵢ^{fᵢ}, berlaku KPK(a, b) ~ ∏ᵢ₌₁ᵏ pᵢ^{maks(eᵢ, fᵢ)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan basis prima dari faktorisasi a dan b, lalu pilih eksponen terbesar maks(eᵢ, fᵢ) pada masing-masing prima pᵢ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk f(x) = 2²·3¹·(x − 1)²(x + 2)¹ dan g(x) = 2¹·3²·(x − 1)¹(x + 2)³ di ℤ[x] dari Bab 13B, eksponen maksimum memberi KPK(f, g) = 2^maks(2,1)·3^maks(1,2)·(x − 1)^maks(2,1)·(x + 2)^maks(1,3) = 2²·3²·(x − 1)²(x + 2)³ = 36(x − 1)²(x + 2)³. Verifikasi: KPK(f, g) = 3(x + 2)²·f = 2(x − 1)·g. Latihan: Tentukan KPK dari 2x²(x² + 1) dan 6x(x² + 1)² di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Menjamin eksistensi KPK di setiap UFD tanpa memerlukan struktur PID.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus FPB Bab 13B dan langsung menghasilkan hukum hasil kali pada Bab 13D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3.</p>
  </details>
  <details>
  <summary><h3>D. Hukum hasil kali FPB dan KPK</h3></summary>
  <p><strong>Catatan:</strong> Di dalam setiap UFD, hasil kali FPB(a, b) dan KPK(a, b) selalu sekawan dengan hasil kali a·b karena min(e, f) + maks(e, f) = e + f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan identitas FPB(a, b)·KPK(a, b) ~ ab di UFD dan menggunakannya untuk menghitung KPK dari FPB.</p>
  <h4>Poin bahasan</h4><p>Untuk dua bilangan bulat tak negatif eᵢ dan fᵢ, berlaku identitas elementer min(eᵢ, fᵢ) + maks(eᵢ, fᵢ) = eᵢ + fᵢ. Mengalikan rumus Bab 13B dan Bab 13C memberi FPB(a, b)·KPK(a, b) ~ ∏ pᵢ^{min(eᵢ, fᵢ) + maks(eᵢ, fᵢ)} = ∏ pᵢ^{eᵢ + fᵢ} ~ ab.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang unsur tak nol a, b dalam UFD D, berlaku FPB(a, b)·KPK(a, b) ~ ab.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d = FPB(a, b) (misalnya lewat algoritma Euklides bila di ED), lalu tentukan KPK(a, b) ~ (ab)/d di dalam D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[x] pada contoh Bab 13B–13C, FPB(f, g) = 6(x − 1)(x + 2) dan KPK(f, g) = 36(x − 1)²(x + 2)³. Hasil kalinya adalah 216(x − 1)³(x + 2)⁴, yang sama dengan f·g = 12(x − 1)²(x + 2)·18(x − 1)(x + 2)³ = 216(x − 1)³(x + 2)⁴. Di ℤ, untuk a = 84 dan b = 126 dengan FPB = 42, diperoleh KPK = (84·126)/42 = 252. Verifikasi: 42·252 = 10.584 = 84·126. Latihan: Gunakan algoritma Euklides untuk mencari FPB(x³ − 1, x² − 1) di ℚ[x], lalu hitung KPK-nya lewat hukum hasil kali.</p>
  <h4>Batas Cakupan</h4><p>Bergantung pada ketunggalan faktorisasi (UFD); di domain non-UFD seperti ℤ[√−5], FPB maupun KPK bahkan tidak selalu eksis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 13B–13C dengan komputasi FPB Bab 5–8 sebelum membandingkan saling prima dan saling maksimal di Bab 13E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3.</p>
  </details>
  <details>
  <summary><h3>E. Saling prima tidak selalu berarti saling maksimal</h3></summary>
  <p><strong>Catatan:</strong> Dalam UFD yang bukan PID, dua unsur bisa saling prima (FPB = 1) namun ideal jumlahnya ⟨a⟩ + ⟨b⟩ ≠ D (tidak saling maksimal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konsep saling prima (coprime) dan saling maksimal (comaximal) melalui contoh konkret di ℤ[x] dan ℚ[x, y].</p>
  <h4>Poin bahasan</h4><p>Dua unsur a, b disebut saling prima jika FPB(a, b) ~ 1, sedangkan disebut saling maksimal jika ⟨a⟩ + ⟨b⟩ = D (yakni ax + by = 1 untuk suatu x, y ∈ D). Di dalam PID, kedua syarat berimpit (Bab 9E). Di dalam UFD non-PID seperti ℤ[x] atau ℚ[x, y], dua unsur tanpa faktor prima bersama (seperti x dan y di ℚ[x, y]) memenuhi FPB(x, y) = 1, tetapi ⟨x, y⟩ adalah ideal sejati (suku konstantanya selalu 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Saling maksimal (⟨a, b⟩ = D) ⇒ saling prima (FPB(a, b) ~ 1); konversnya berlaku di PID/ED, tetapi gagal di UFD non-PID.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa FPB(a, b) lewat faktor prima (Bab 13B) untuk saling prima, dan periksa apakah 1 ∈ ⟨a, b⟩ untuk saling maksimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di UFD ℚ[x, y], unsur x dan y keduanya tak tereduksi dan tidak sekawan, sehingga himpunan faktor prima bersama keduanya kosong dan FPB(x, y) = 1 (saling prima). Namun setiap unsur di ⟨x⟩ + ⟨y⟩ berbentuk x·f(x, y) + y·g(x, y) yang bernilai 0 saat (x, y) = (0, 0), sehingga 1 ∉ ⟨x, y⟩ dan x, y tidak saling maksimal. Verifikasi: ℚ[x, y]/⟨x, y⟩ ≅ ℚ ≠ {0}. Latihan: Tunjukkan bahwa di ℤ[x], pasangan (5, x + 2) saling prima tetapi tidak saling maksimal.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan mengapa Teorema Sisa Cina (Buku 18 Bab 19) mensyaratkan saling maksimal ⟨I, J⟩ = R, bukan sekadar FPB = 1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4E dan Bab 13B dengan pemisahan UFD dari PID di Bab 18B. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; §9.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Kandungan polinomial dan Lema Gauss</h2></summary>
  <p><strong>Catatan:</strong> Bab ini memperkenalkan kandungan (content) polinomial dan polinomial primitif di D[x] atas UFD D, lalu membuktikan Lema Gauss sebagai jembatan menuju faktorisasi polinomial.</p>
  <details>
  <summary><h3>A. Memisahkan kandungan dari polinomial</h3></summary>
  <p><strong>Catatan:</strong> Setiap polinomial tak nol f(x) ∈ D[x] atas UFD D dapat difaktorkan menjadi c(f)·f₀(x) dengan c(f) ∈ D adalah FPB koefisiennya dan f₀(x) primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kandungan c(f) dan bagian primitif f₀(x) dari sebarang polinomial f(x) ∈ D[x] atas UFD D.</p>
  <h4>Poin bahasan</h4><p>Untuk f(x) = a₀ + a₁x + … + aₙxⁿ ∈ D[x] tak nol, kandungan (content) c(f) didefinisikan sebagai FPB(a₀, a₁, …, aₙ) di D (tunggal hingga unsur satuan D×). Dengan membagi setiap koefisien aᵢ oleh c(f), diperoleh polinomial primitif f₀(x) yang koefisien-koefisiennya memiliki FPB sama dengan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Kandungan f ∈ D[x] \ {0} adalah c(f) = FPB(a₀, …, aₙ) ∈ D; f disebut primitif apabila c(f) ~ 1_D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan semua koefisien f(x) di UFD D, tentukan FPB seluruh koefisien sebagai c(f), lalu keluarkan c(f) agar tersisa f(x) = c(f)·f₀(x) dengan c(f₀) ~ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[x], ambil f(x) = 12x³ − 18x² + 30x − 6. FPB koefisiennya adalah FPB(12, −18, 30, −6) = 6, sehingga c(f) = 6 (atau −6) dan f(x) = 6(2x³ − 3x² + 5x − 1). Bagian primitifnya f₀(x) = 2x³ − 3x² + 5x − 1 memiliki FPB(2, −3, 5, −1) = 1. Verifikasi: 6·2 = 12, 6·(−3) = −18, 6·5 = 30, 6·(−1) = −6. Latihan: Tentukan kandungan dan bagian primitif dari 15x⁴ + 25x² − 10x + 35 di ℤ[x], serta dari (2y)x² + (4y²)x − 6y di (ℚ[y])[x].</p>
  <h4>Batas Cakupan</h4><p>Konsep kandungan hanya terdefinisi baik bila gelanggang koefisien D memiliki FPB untuk himpunan berhingga (seperti di UFD).</p>
  <h4>Keterkaitan</h4><p>Mengawali teori faktorisasi polinomial atas UFD dan menjadi bahan baku definisi polinomial primitif pada Bab 14B–14C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Gallian (ed. 10, 2021), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Polinomial primitif tidak harus monik</h3></summary>
  <p><strong>Catatan:</strong> Setiap polinomial monik pasti primitif, tetapi polinomial primitif bisa berkoefisien utama bukan satuan selama FPB seluruh koefisiennya 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat primitif dari sifat monik dan menguji keprimitifan pada contoh yang koefisien utamanya komposit.</p>
  <h4>Poin bahasan</h4><p>Polinomial monik memiliki koefisien utama aₙ = 1, sehingga FPB(a₀, …, aₙ₋₁, 1) = 1 dan ia selalu primitif. Sebaliknya, polinomial primitif hanya menuntut FPB seluruh koefisiennya bersama-sama sama dengan 1; pasangan koefisien tertentu boleh saja punya pembagi bersama asal koefisien lain tidak terbagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Monik ⇒ primitif, tetapi primitif ⇏ monik; syarat primitif cukup FPB(a₀, …, aₙ) ~ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa FPB dari himpunan semua koefisien sekaligus, bukan hanya FPB sepasang koefisien atau sekadar melihat koefisien utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[x], polinomial f(x) = 6x² + 10x + 15 bukan monik (koefisien utama 6 ∉ ℤ×), bahkan setiap pasang koefisien memiliki faktor bersama (FPB(6, 10) = 2, FPB(10, 15) = 5, FPB(6, 15) = 3). Namun FPB ketiga koefisien sekaligus adalah FPB(6, 10, 15) = 1, sehingga 6x² + 10x + 15 adalah polinomial primitif! Verifikasi: tidak ada bilangan prima p yang membagi 6, 10, dan 15 sekaligus. Latihan: Periksa apakah 4x³ + 6x + 9 primitif di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Mematahkan miskonsepsi umum bahwa primitif berarti monik atau saling prima berpasangan.</p>
  <h4>Keterkaitan</h4><p>Memperjelas definisi Bab 14A sebelum membuktikan hasil kali dua polinomial primitif pada Bab 14C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3.</p>
  </details>
  <details>
  <summary><h3>C. Lema Gauss: hasil kali polinomial primitif tetap primitif</h3></summary>
  <p><strong>Catatan:</strong> Jika f, g ∈ D[x] keduanya primitif atas UFD D, maka hasil kalinya fg juga primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Lema Gauss dengan mengandaikan ada prima p ∈ D yang membagi seluruh koefisien fg.</p>
  <h4>Poin bahasan</h4><p>Andaikan fg tidak primitif; maka ada unsur prima p ∈ D yang membagi setiap koefisien dari fg (karena D UFD). Karena f dan g primitif, p tidak membagi semua koefisien f maupun semua koefisien g. Pilih indeks terkecil r dengan p ∤ aᵣ dan indeks terkecil s dengan p ∤ bₛ. Koefisien suku x^{r+s} pada fg adalah c_{r+s} = ∑_{i+j=r+s} aᵢbⱼ; setiap suku selain aᵣbₛ mengandung aᵢ (i &lt; r) atau bⱼ (j &lt; s) yang habis dibagi p. Karena p | c_{r+s}, terpaksa p | aᵣbₛ, bertentangan dengan keprimaan p.</p>
  <h4>Definisi &amp; notasi</h4><p>Lema Gauss: jika D adalah UFD dan f, g ∈ D[x] primitif, maka fg ∈ D[x] juga primitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan fg primitif (atau menelusuri jejak p), ambil prima p, identifikasi indeks terkecil r dan s dengan p ∤ aᵣ dan p ∤ bₛ, lalu reduksi c_{r+s} modulo p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil f(x) = 2x + 3 dan g(x) = 3x + 5 di ℤ[x] (keduanya primitif). Hasil kalinya h(x) = fg = 6x² + 19x + 15 juga primitif karena FPB(6, 19, 15) = 1. Uji argumen Lema Gauss untuk p = 2: r = 1 (2 | a₀ = 3? Salah, a₀ = 3 sehingga r = 0, s = 0 pada x⁰: c₀ = 3·5 = 15 ganjil). Uji untuk p = 3: pada f, a₀ = 3 (terbagi 3) dan a₁ = 2 (tak terbagi 3, jadi r = 1); pada g, b₀ = 5 (tak terbagi 3, jadi s = 0). Maka c_{1+0} = c₁ = a₀b₁ + a₁b₀ = 3·3 + 2·5 = 19 ≡ 2·5 = 10 ≢ 0 (mod 3)! Verifikasi: FPB(6, 19, 15) = 1. Latihan: Lakukan pengecekan indeks (r, s) yang sama untuk p = 2 pada f(x) = 2x² + x + 2 dan g(x) = x² + 2x + 4.</p>
  <h4>Batas Cakupan</h4><p>Versi lain Lema Gauss tentang ketereduksian di F[x] vs D[x] dibahas langsung pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema sentral Bab 14 yang langsung menghasilkan sifat multiplikatif kandungan pada Bab 14D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>D. Kandungan hasil kali sama dengan hasil kali kandungan</h3></summary>
  <p><strong>Catatan:</strong> Sebagai akibat langsung Lema Gauss, fungsi kandungan bersifat multiplikatif hingga sekawan: c(fg) ~ c(f)c(g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan c(fg) ~ c(f)c(g) untuk sebarang f, g ∈ D[x] tak nol atas UFD D.</p>
  <h4>Poin bahasan</h4><p>Tulis f = c(f)f₀ dan g = c(g)g₀ dengan f₀, g₀ primitif (Bab 14A). Maka fg = c(f)c(g)·(f₀g₀). Menurut Lema Gauss (Bab 14C), hasil kali f₀g₀ adalah primitif, sehingga kandungan dari c(f)c(g)(f₀g₀) tepat sekawan dengan c(f)c(g).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f, g ∈ D[x] \ {0} atas UFD D, berlaku c(fg) ~ c(f)c(g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak c(f) dan c(g) terlebih dahulu, kalikan bagian primitifnya, lalu nyatakan bahwa kandungan total hanyalah hasil kali kandungan masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[x], ambil f(x) = 6x + 9 = 3(2x + 3) dengan c(f) = 3, dan g(x) = 10x − 15 = 5(2x − 3) dengan c(g) = 5. Hasil kalinya fg = 60x² − 135? Mari hitung teliti: (6x + 9)(10x − 15) = 60x² − 90x + 90x − 135 = 60x² − 135 = 15(4x² − 9). Karena FPB(4, −9) = 1, maka 4x² − 9 primitif dan c(fg) = 15 = 3·5 = c(f)c(g). Verifikasi: FPB(60, 0, −135) = 15. Latihan: Verifikasi c(fg) = c(f)c(g) untuk f = 4x² + 6x dan g = 9x + 6 di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Kesamaan c(fg) ~ c(f)c(g) dinyatakan hingga unsur satuan D× karena FPB hanya tunggal hingga sekawan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14C dan membuka jalan bagi penyederhanaan faktor konstanta pada Bab 14E serta pengangkatan faktor di Bab 15. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Gallian (ed. 10, 2021), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Faktor konstanta sebagai unsur tak tereduksi di D[x]</h3></summary>
  <p><strong>Catatan:</strong> Unsur konstanta c ∈ D membagi polinomial f ∈ D[x] jika dan hanya jika c membagi kandungan c(f), sehingga prima di D tetap prima di D[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan pembagian oleh konstanta dan ketaktereduksian konstanta di dalam D[x].</p>
  <h4>Poin bahasan</h4><p>Jika c ∈ D \ {0} membagi f(x) = a₀ + … + aₙxⁿ di D[x], maka c | aᵢ untuk semua i, yang setara dengan c | FPB(a₀, …, aₙ) = c(f). Jika p ∈ D prima dan p | fg di D[x], maka p | c(fg) ~ c(f)c(g) di D (Bab 14D), sehingga p | c(f) atau p | c(g), yakni p | f atau p | g di D[x].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk c ∈ D \ {0} dan f ∈ D[x] \ {0}: c | f di D[x] ⇔ c | c(f) di D. Jika p prima di D, maka p juga prima di D[x].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah konstanta c membagi polinomial f, cukup periksa c | c(f); untuk memfaktorkan f sempurna di D[x], faktorkan c(f) menjadi prima di D terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[x], uji apakah 6 membagi f(x) = 18x² + 12x − 30. Kandungan f adalah c(f) = FPB(18, 12, −30) = 6, dan karena 6 | 6, maka 6 | f dengan f = 6(3x² + 2x − 5). Selanjutnya 6 difaktorkan menjadi dua konstanta prima di ℤ[x]: 2·3·(3x² + 2x − 5). Perhatikan bahwa 2 dan 3 keduanya tak tereduksi dan prima di ℤ[x], sedangkan 3x² + 2x − 5 primitif. Verifikasi: 6(3x² + 2x − 5) = 18x² + 12x − 30. Latihan: Tunjukkan bahwa di ℤ[x], polinomial 2x + 2 tidak tak tereduksi walaupun berderajat 1, sedangkan 2x + 3 tak tereduksi.</p>
  <h4>Batas Cakupan</h4><p>Khusus membahas faktor berderajat 0; faktor berderajat ≥ 1 diangkat dari medan pecahan pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dengan sifat prima unsur konstanta yang esensial untuk membuktikan D[x] UFD pada Bab 16. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Mengangkat faktor dari medan pecahan</h2></summary>
  <p><strong>Catatan:</strong> Bab ini menghubungkan faktorisasi di D[x] dengan faktorisasi di F[x] (dengan F = Frac(D) medan pecahan dari UFD D) melalui pembersihan penyebut dan pengangkatan faktor.</p>
  <details>
  <summary><h3>A. Medan pecahan dari daerah integral secara ringkas</h3></summary>
  <p><strong>Catatan:</strong> Setiap daerah integral D menyisip secara alami ke dalam medan pecahan F = Frac(D) yang unsur-unsurnya berbentuk pecahan a/b (b ≠ 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan konstruksi dasar F = Frac(D) untuk mengubah masalah faktorisasi di D[x] ke daerah Euklides F[x].</p>
  <h4>Poin bahasan</h4><p>Unsur-unsur F = {a/b : a, b ∈ D, b ≠ 0} dengan ekuivalensi a/b = c/d ⇔ ad = bc membentuk medan terkecil yang memuat D (melalui a ↦ a/1). Karena F adalah medan, gelanggang polinomial F[x] adalah daerah Euklides, PID, dan UFD (Bab 8–12). Penyisipan D ↪ F menginduksi D[x] ↪ F[x].</p>
  <h4>Definisi &amp; notasi</h4><p>Medan pecahan D adalah F = Frac(D) = {a/b : a, b ∈ D, b ≠ 0}, dan D[x] adalah subgelanggang dari F[x].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika menghadapi polinomial f ∈ D[x], pandang f sebagai unsur di F[x] agar algoritma pembagian dan sifat PID F[x] dapat diterapkan sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk D = ℤ, medan pecahannya adalah F = Frac(ℤ) = ℚ, sehingga ℤ[x] ⊆ ℚ[x]. Untuk D = ℤ[i], medan pecahannya adalah F = ℚ(i) = {r + si : r, s ∈ ℚ}. Untuk D = ℚ[y], medan pecahannya adalah medan fungsi rasional ℚ(y) = {P(y)/Q(y) : Q ≠ 0}. Verifikasi: 1/2 = 3/6 di Frac(ℤ) karena 1·6 = 2·3. Latihan: Tentukan medan pecahan dari daerah integral ℤ[√2] dan nyatakan invers dari 1 + √2 di medan pecahannya.</p>
  <h4>Batas Cakupan</h4><p>Detail aksiomatik konstruksi relasi ekuivalensi Frac(D) tidak diulang panjang; fokus pada perannya sebagai jembatan D[x] ↪ F[x].</p>
  <h4>Keterkaitan</h4><p>Mengawali Bab 15 dan menjadi panggung bagi teknik pembersihan penyebut pada Bab 15B. Sumber: Gallian (ed. 10, 2021), Bab 15; Dummit &amp; Foote (ed. 3, 2004), §7.5 &amp; §9.3.</p>
  </details>
  <details>
  <summary><h3>B. Membersihkan penyebut menjadi bentuk primitif</h3></summary>
  <p><strong>Catatan:</strong> Setiap polinomial tak nol h(x) ∈ F[x] dapat ditulis secara tunggal (hingga unsur satuan D×) sebagai (a/b)·h₀(x) dengan a, b ∈ D dan h₀ ∈ D[x] primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah polinomial berkoefisien pecahan di F[x] menjadi kelipatan skalar di F× dari polinomial primitif di D[x].</p>
  <h4>Poin bahasan</h4><p>Ambil h(x) ∈ F[x] \ {0}. Misalkan d ∈ D \ {0} adalah kelipatan persekutuan dari seluruh penyebut koefisien h(x) (misalnya hasil kali semua penyebut atau KPK penyebut). Maka d·h(x) ∈ D[x]. Pisahkan kandungan c = c(d·h) di D[x] menjadi d·h(x) = c·h₀(x) dengan h₀ ∈ D[x] primitif, sehingga h(x) = (c/d)·h₀(x).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap h ∈ F[x] \ {0}, terdapat r = c/d ∈ F× dan polinomial primitif h₀ ∈ D[x] sehingga h(x) = r·h₀(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari KPK d dari seluruh penyebut koefisien h(x), kalikan h(x) dengan d untuk masuk ke D[x], lalu ekstrak kandungan c dari dh(x) agar tersisa h₀ primitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], bersihkan penyebut dari h(x) = (3/4)x² − (9/10)x + 3/2. KPK penyebut {4, 10, 2} adalah d = 20, sehingga 20·h(x) = 15x² − 18x + 30 ∈ ℤ[x]. Kandungan dari 15x² − 18x + 30 adalah c = FPB(15, −18, 30) = 3, sehingga 20·h(x) = 3(5x² − 6x + 10). Jadi h(x) = (3/20)(5x² − 6x + 10) dengan h₀ = 5x² − 6x + 10 primitif. Verifikasi: (3/20)(5x² − 6x + 10) = (15/20)x² − (18/20)x + 30/20 = (3/4)x² − (9/10)x + 3/2. Latihan: Ubah h(x) = (4/9)x³ + (2/3)x − 8/15 ke bentuk (c/d)·h₀(x) dengan h₀ ∈ ℤ[x] primitif.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini berlaku untuk sebarang UFD D dan medan pecahannya F = Frac(D).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat teknis langsung bagi pembuktian ketunggalan faktor skalar (Bab 15C) dan pengangkatan faktorisasi (Bab 15D). Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>C. Skalar antar-polinomial primitif yang sekawan di F[x]</h3></summary>
  <p><strong>Catatan:</strong> Jika dua polinomial primitif f₀, g₀ ∈ D[x] saling sekawan di F[x], yakni g₀ = λ·f₀ untuk λ ∈ F×, maka λ wajib berupa unsur satuan di D×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kesamaan dua polinomial primitif hingga skalar rasional memaksa faktor pengalinya berasal dari D×.</p>
  <h4>Poin bahasan</h4><p>Tulis λ = a/b ∈ F× dengan a, b ∈ D \ {0} dan FPB(a, b) = 1. Persamaan g₀ = (a/b)f₀ di F[x] ekuivalen dengan b·g₀ = a·f₀ di dalam D[x]. Ambil kandungan kedua ruas (Bab 14D): karena g₀ dan f₀ primitif (c(g₀) ~ 1, c(f₀) ~ 1), diperoleh b ~ c(b·g₀) = c(a·f₀) ~ a. Karena FPB(a, b) = 1 dan a ~ b, maka a, b ∈ D× sehingga λ = a/b ∈ D×!</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f₀, g₀ ∈ D[x] primitif dan g₀ = λ·f₀ untuk suatu λ ∈ F×, maka λ ∈ D× (yakni f₀ ~ g₀ di D[x]).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah g₀ = (a/b)f₀ menjadi b·g₀ = a·f₀ di D[x], samakan kandungan kedua ruas menggunakan keprimitifan f₀ dan g₀, lalu simpulkan a ~ b dan λ ∈ D×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x], misalkan g₀(x) = (3/2)(2x² + 4x − 6) tidak mungkin terjadi karena 2x² + 4x − 6 tidak primitif; jika kita ambil f₀(x) = 2x² + 3x − 5 (primitif) dan g₀(x) = λ·f₀(x) ∈ ℤ[x] juga primitif dengan λ = a/b ∈ ℚ× (FPB(a, b) = 1), maka b·g₀ = a·(2x² + 3x − 5) memberi c(b·g₀) = |b| dan c(a·f₀) = |a|, sehingga |a| = |b| = 1 dan λ = ±1 ∈ ℤ×! Verifikasi: jika λ = 3/2, (3/2)(2x² + 3x − 5) = 3x² + (9/2)x − 15/2 ∉ ℤ[x]. Latihan: Buktikan bahwa jika f₀, g₀ ∈ ℤ[x] primitif memenuhi c·f₀ = d·g₀ untuk bilangan bulat tak nol c, d, maka |c| = |d| dan f₀ = ±g₀.</p>
  <h4>Batas Cakupan</h4><p>Menjadi jaminan bahwa pengangkatan faktor dari F[x] ke D[x] tidak kehilangan ketunggalan akibat skala pecahan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 15B dan mengunci bagian ketunggalan pada Bab 15D serta Bab 16D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>D. Mengangkat faktorisasi polinomial dari F[x] ke D[x]</h3></summary>
  <p><strong>Catatan:</strong> Jika f ∈ D[x] dapat difaktorkan di F[x] menjadi f = A(x)B(x), maka f juga terfaktor di D[x] menjadi f = A*(x)B*(x) dengan derajat yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan versi Lema Gauss untuk pemfaktoran dan mengubah faktorisasi pecahan di F[x] menjadi faktorisasi bulat di D[x].</p>
  <h4>Poin bahasan</h4><p>Misalkan f ∈ D[x] \ {0} dan f(x) = A(x)B(x) di F[x]. Dengan Bab 15B, tulis A(x) = r·A₀(x) dan B(x) = s·B₀(x) di mana r, s ∈ F× dan A₀, B₀ ∈ D[x] primitif. Maka f = (rs)·(A₀B₀). Tulis rs = a/b dengan FPB(a, b) = 1, sehingga b·f = a·(A₀B₀) di D[x]. Ambil kandungan: b·c(f) ~ a·1 = a (karena A₀B₀ primitif menurut Lema Gauss Bab 14C). Karena FPB(a, b) = 1 dan b | a, maka b ∈ D× sehingga rs = a/b ∈ D dan f = (rs·A₀)·B₀ berada di D[x]!</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f ∈ D[x] terfaktor sebagai A(x)B(x) di F[x], maka ada faktorisasi f = A*(x)B*(x) di D[x] dengan A* ~_F A dan B* ~_F B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bersihkan penyebut A dan B ke bentuk primitif A₀, B₀, gabungkan skalar pecahan menjadi a/b, lalu tunjukkan c(f) menyerap seluruh penyebut b hingga r·s ∈ D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Polinomial f(x) = 6x² + x − 2 ∈ ℤ[x] terfaktor di ℚ[x] sebagai A(x) = 3x + 2 dan B(x) = 2x − 1, atau dalam bentuk pecahan A(x) = (3/2)(2x + 4/3) dan B(x) = 2x − 1? Ambil misalnya A(x) = x + 2/3 dan B(x) = 6x − 3. Bersihkan penyebut: A = (1/3)(3x + 2) dan B = 3(2x − 1), sehingga r = 1/3, s = 3, rs = 1 ∈ ℤ, dan terangkat menjadi f(x) = (3x + 2)(2x − 1) di ℤ[x]! Verifikasi: (3x + 2)(2x − 1) = 6x² + x − 2. Latihan: Angkat faktorisasi x² − 1/4 = (x − 1/2)(x + 1/2) untuk polinomial 4x² − 1 ∈ ℤ[x] ke faktorisasi di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Bila f primitif di D[x], maka c(f) = 1 sehingga rs ∈ D× dan kedua faktor di D[x] sama-sama primitif.</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema inti Bab 15 dan langsung melahirkan kriteria ketaktereduksian di Bab 15E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Gallian (ed. 10, 2021), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria ketaktereduksian antara D[x] dan F[x]</h3></summary>
  <p><strong>Catatan:</strong> Untuk polinomial primitif f ∈ D[x] berderajat ≥ 1, f tak tereduksi di D[x] jika dan hanya jika f tak tereduksi di F[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ketaktereduksian di D[x] dan F[x] serta membedakan kasus ketika f tidak primitif.</p>
  <h4>Poin bahasan</h4><p>Arah (⇐): Jika f primitif dan tereduksi di D[x] sebagai f = gh (bukan satuan), karena f primitif maka g dan h tidak mungkin konstanta non-unit di D; jadi deg(g), deg(h) ≥ 1 sehingga f tereduksi di F[x]. Arah (⇒): Jika f tereduksi di F[x] sebagai AB dengan deg(A), deg(B) ≥ 1, Bab 15D mengangkatnya menjadi f = A*B* di D[x] dengan deg(A*), deg(B*) ≥ 1 (keduanya non-unit di D[x]), sehingga f tereduksi di D[x].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f ∈ D[x] dengan deg(f) ≥ 1: f tak tereduksi di D[x] ⇔ (f primitif di D[x] dan f tak tereduksi di F[x]).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa syarat primitif lebih dahulu di D[x] (misalnya 2x + 2 tereduksi di ℤ[x] meski tak tereduksi di ℚ[x]), baru periksa ketaktereduksian di F[x].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil f(x) = 3x² + 3x + 3 ∈ ℤ[x]. Di ℚ[x], 3x² + 3x + 3 = 3(x² + x + 1) tak tereduksi karena 3 ∈ ℚ× dan x² + x + 1 tak punya akar rasional. Namun di ℤ[x], f bukan primitif (c(f) = 3 ∉ ℤ×), sehingga f = 3·(x² + x + 1) tereduksi di ℤ[x]! Sebaliknya, x² + x + 1 primitif di ℤ[x] dan tak tereduksi di ℚ[x], sehingga ia tak tereduksi baik di ℤ[x] maupun ℚ[x]. Verifikasi: diskriminan x² + x + 1 adalah 1 − 4 = −3 &lt; 0. Latihan: Tentukan apakah 2x² − 4x + 6 tak tereduksi di ℚ[x] dan di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Memisahkan dengan tajam efek faktor konstanta non-unit sebelum merakit bukti penuh D[x] UFD di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi kunci langsung bagi Bab 16B–16C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Judson (2024), §18.2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Gelanggang polinomial atas UFD tetap UFD</h2></summary>
  <p><strong>Catatan:</strong> Bab ini membuktikan teorema besar Gauss bahwa jika D adalah UFD maka D[x] juga UFD, beserta perluasannya secara induktif ke polinomial banyak variabel D[x₁, …, xₙ].</p>
  <details>
  <summary><h3>A. Keberadaan faktorisasi polinomial di D[x]</h3></summary>
  <p><strong>Catatan:</strong> Setiap polinomial tak nol bukan satuan f ∈ D[x] atas UFD D dapat difaktorkan menjadi hasil kali unsur-unsur tak tereduksi di D[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bagian eksistensi (UFD-1) untuk D[x] dengan memisahkan kandungan konstanta dan menginduksi derajat.</p>
  <h4>Poin bahasan</h4><p>Tulis f(x) = c(f)·f₀(x) dengan c(f) ∈ D dan f₀ ∈ D[x] primitif. Jika c(f) ∉ D×, karena D adalah UFD, c(f) terfaktor menjadi hasil kali berhingga prima di D (yang juga tak tereduksi di D[x]). Untuk f₀, jika deg(f₀) ≥ 1 dan f₀ tereduksi di D[x], karena f₀ primitif maka faktor-faktornya wajib berderajat lebih kecil (≥ 1 dan &lt; deg(f₀)). Induksi kuat pada derajat menjamin f₀ terfaktor menjadi polinomial primitif tak tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika D adalah UFD, setiap f ∈ D[x] \ ({0} ∪ D×) memiliki faktorisasi berhingga menjadi unsur tak tereduksi di D[x].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan c(f) dan f₀; faktorkan c(f) di D, lalu faktorkan f₀ di F[x] dan angkat faktornya ke D[x] dengan Bab 15D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Faktorkan f(x) = 12x⁴ − 12 ∈ ℤ[x] menjadi unsur tak tereduksi di ℤ[x]. Langkah 1: ekstrak c(f) = 12 = 2²·3, tersisa f₀ = x⁴ − 1. Langkah 2: faktorkan f₀ di ℤ[x] menjadi (x² − 1)(x² + 1) = (x − 1)(x + 1)(x² + 1). Jadi f(x) = 2·2·3·(x − 1)(x + 1)(x² + 1), seluruhnya 6 faktor tak tereduksi di ℤ[x]. Verifikasi: 2²·3(x − 1)(x + 1)(x² + 1) = 12(x⁴ − 1) = 12x⁴ − 12. Latihan: Faktorkan 18x³ − 18x menjadi unsur tak tereduksi di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Baru membuktikan bagian keberadaan faktorisasi; ketunggalannya dikaji di Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 14A dan Bab 15D untuk menuntaskan separuh pertama bukti D[x] UFD. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>B. Dua jenis unsur tak tereduksi di D[x]</h3></summary>
  <p><strong>Catatan:</strong> Setiap unsur tak tereduksi di D[x] terbagi tepat menjadi dua kelas yang tidak tumpang tindih: unsur tak tereduksi di D (derajat 0) atau polinomial primitif tak tereduksi di F[x] (derajat ≥ 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan seluruh unsur tak tereduksi di D[x] berdasarkan derajatnya (0 vs ≥ 1).</p>
  <h4>Poin bahasan</h4><p>Jika p ∈ D[x] berderajat 0, maka p ∈ D dan p tak tereduksi di D[x] tepat ketika p tak tereduksi di D (karena faktor non-unit berderajat ≥ 1 tidak mungkin membagi konstanta). Jika p ∈ D[x] berderajat ≥ 1, Bab 15E menyatakan p tak tereduksi di D[x] jika dan hanya jika p primitif di D[x] dan p tak tereduksi di F[x].</p>
  <h4>Definisi &amp; notasi</h4><p>Unsur tak tereduksi di D[x] tepat terdiri atas: (1) unsur tak tereduksi p ∈ D (derajat 0); dan (2) polinomial primitif p(x) ∈ D[x] dengan deg(p) ≥ 1 yang tak tereduksi di F[x].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengklasifikasikan atau menguji unsur tak tereduksi di D[x], periksa derajatnya terlebih dahulu: bila 0, uji di D; bila ≥ 1, uji keprimitifan lalu uji di F[x].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[x], contoh tipe (1) adalah 2, 3, 5, 7 (konstanta prima di ℤ), sedangkan contoh tipe (2) adalah 2x + 3 dan x² + 1 (primitif dan tak tereduksi di ℚ[x]). Sebaliknya, 2x + 2 bukan tipe (1) karena berderajat 1, dan bukan tipe (2) karena tidak primitif (c = 2). Verifikasi: 2x + 2 = 2(x + 1) tereduksi. Latihan: Klasifikasikan mana yang tak tereduksi di ℤ[x]: 5, 6, 3x + 6, 3x + 5, x² − 2.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi lengkap ini memudahkan bukti keprimaan di Bab 16C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 14E dan Bab 15E sebagai klasifikasi bersih menuju Bab 16C–16D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3.</p>
  </details>
  <details>
  <summary><h3>C. Polinomial primitif tak tereduksi bersifat prima di D[x]</h3></summary>
  <p><strong>Catatan:</strong> Unsur tak tereduksi tipe (2) di D[x] juga bersifat prima di D[x] berkat keprimaannya di F[x] dan sifat skalar Bab 15C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa polinomial primitif p(x) ∈ D[x] yang tak tereduksi di F[x] merupakan unsur prima di D[x].</p>
  <h4>Poin bahasan</h4><p>Misalkan p | fg di D[x], sehingga fg = ph untuk suatu h ∈ D[x]. Di medan polinomial F[x] (yang adalah PID/UFD), p tak tereduksi sehingga p prima di F[x]. Jadi p | f atau p | g di F[x]; katakan f = p·q dengan q ∈ F[x]. Tulis q = (a/b)q₀ dengan q₀ ∈ D[x] primitif dan FPB(a, b) = 1. Maka b·f = a·(pq₀) di D[x]. Karena p dan q₀ primitif, pq₀ primitif (Lema Gauss), sehingga kandungan memberi b·c(f) ~ a. Jadi b | a dan q = (a/b)q₀ ∈ D[x], artinya p | f di D[x].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap polinomial primitif tak tereduksi p ∈ D[x] adalah unsur prima di D[x].</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan keterbagian p | f di F[x], ubah hasil bagi q menjadi (a/b)q₀ dengan q₀ primitif, lalu gunakan Lema Gauss agar kandungan menghapus penyebut b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[x], ambil p(x) = 2x + 1 (primitif dan tak tereduksi di ℚ[x]). Misalkan (2x + 1) membagi hasil kali f(x)g(x) di ℤ[x], misalnya (2x + 1)(x + 3) = 2x² + 7x + 3. Andaikan di ℚ[x] faktor (2x + 1) membagi f(x) = 6x² + 5x + 1: di ℚ[x] diperoleh f(x)/(2x + 1) = 3x + 1 ∈ ℤ[x], dan memang q = 3x + 1 tidak berpenyebut pecahan! Verifikasi: (2x + 1)(3x + 1) = 6x² + 5x + 1. Latihan: Tunjukkan bahwa jika p = 2x + 3 membagi f(x)g(x) di ℤ[x], maka 2x + 3 membagi f atau g di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Melengkapi Bab 14E (tipe 1 prima di D[x]); gabungan keduanya menuntaskan bukti bahwa semua tak tereduksi di D[x] adalah prima.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan terakhir sebelum membuktikan ketunggalan faktorisasi di D[x] pada Bab 16D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>D. Ketunggalan faktorisasi di D[x] dan Teorema Gauss</h3></summary>
  <p><strong>Catatan:</strong> Gabungan keberadaan faktorisasi (Bab 16A) dan keprimaan seluruh unsur tak tereduksi (Bab 14E &amp; 16C) membuktikan bahwa D[x] adalah UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketunggalan faktorisasi di D[x] hingga urutan dan unsur satuan D× untuk menuntaskan Teorema Gauss.</p>
  <h4>Poin bahasan</h4><p>Misalkan f = c₁⋯cₘ·p₁⋯pᵣ = d₁⋯dₙ·q₁⋯qₛ adalah dua faktorisasi tak tereduksi di D[x] (cᵢ, dⱼ ∈ D konstanta tak tereduksi dan pᵢ, qⱼ primitif berderajat ≥ 1). Karena pᵢ, qⱼ primitif, hasil kalinya primitif (Lema Gauss), sehingga membandingkan kandungan memberi c₁⋯cₘ ~ d₁⋯dₙ di D; ketunggalan di UFD D memaksa m = n dan pasangan sekawan konstanta. Untuk bagian primitifnya, ketunggalan di UFD F[x] memberi r = s dan pᵢ ~_F q_{σ(i)}; Bab 15C memastikan faktor skalanya berada di D×.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Gauss: Jika D adalah UFD, maka D[x] adalah UFD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan faktor derajat 0 dan derajat ≥ 1 pada kedua sisi faktorisasi; samakan faktor konstanta via UFD D, lalu samakan faktor primitif via UFD F[x] + Bab 15C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℤ[x], polinomial 6x² − 6 tidak dapat difaktorkan menjadi himpunan tak tereduksi yang berbeda selain urutan atau tanda ±1: satu-satunya uraian adalah 2·3·(x − 1)(x + 1) (atau (−2)·(−3)·(x − 1)(x + 1), tetap sekawan). Perhatikan bahwa konstanta {2, 3} tunggal di ℤ dan faktor primitif {x − 1, x + 1} tunggal di ℤ[x]. Verifikasi: 2·3·(x − 1)(x + 1) = 6x² − 6. Latihan: Jelaskan mengapa faktorisasi 6x² − 6 = (2x − 2)(3x + 3) belum selesai sebagai faktorisasi tak tereduksi di ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Menetapkan D[x] sebagai UFD sekaligus memberikan contoh utama UFD yang bukan PID (bila D bukan medan).</p>
  <h4>Keterkaitan</h4><p>Menuntaskan tujuan utama Bab 16 dan membuka jalan menuju induksi banyak variabel pada Bab 16E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Gallian (ed. 10, 2021), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Iterasi ke polinomial banyak variabel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema Gauss berulang kali secara induktif membuktikan bahwa gelanggang polinomial banyak variabel D[x₁, …, xₙ] atas UFD (atau medan) tetap UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan D[x₁, …, xₙ] adalah UFD dan memanfaatkannya untuk memfaktorkan polinomial multivariabel.</p>
  <h4>Poin bahasan</h4><p>Karena D[x₁, …, xₙ] ≅ (D[x₁, …, xₙ₋₁])[xₙ], induksi terhadap n langsung berjalan: basis n = 0 adalah UFD D; jika D[x₁, …, xₙ₋₁] adalah UFD, maka menurut Bab 16D penambahan satu variabel xₙ tetap menghasilkan UFD. Khususnya ℤ[x₁, …, xₙ] dan F[x₁, …, xₙ] semuanya UFD.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika D adalah UFD (khususnya medan F atau ℤ), maka D[x₁, x₂, …, xₙ] adalah UFD untuk setiap n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pandang polinomial dalam n variabel sebagai polinomial satu variabel xₙ dengan koefisien di gelanggang UFD D[x₁, …, xₙ₋₁], lalu ekstrak kandungan dalam variabel x₁, …, xₙ₋₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Faktorkan f(x, y) = xy² − x + y² − 1 di ℚ[x, y] dengan memandangnya dalam (ℚ[y])[x]: f(x, y) = (y² − 1)x + (y² − 1). Kandungan polinomial terhadap variabel x di UFD ℚ[y] adalah c(f) = y² − 1 = (y − 1)(y + 1), dan bagian primitifnya adalah x + 1. Jadi faktorisasi tunggal di ℚ[x, y] adalah (y − 1)(y + 1)(x + 1). Verifikasi: (y² − 1)(x + 1) = xy² − x + y² − 1. Latihan: Faktorkan 2x²y + 4xy − 6y menjadi unsur tak tereduksi di ℤ[x, y].</p>
  <h4>Batas Cakupan</h4><p>Meskipun F[x, y] adalah UFD, ia bukan PID karena ideal ⟨x, y⟩ tidak utama (Bab 18B).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menyiapkan kriteria uji ketaktereduksian praktis pada Bab 17. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.3; Judson (2024), §18.2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Kriteria ketaktereduksian melalui reduksi</h2></summary>
  <p><strong>Catatan:</strong> Bab ini menyajikan uji-uji konkret untuk membuktikan ketaktereduksian polinomial di ℤ[x] dan ℚ[x], meliputi reduksi modulo prima, uji derajat rendah, Kriteria Eisenstein, dan pergeseran variabel.</p>
  <details>
  <summary><h3>A. Reduksi koefisien modulo prima</h3></summary>
  <p><strong>Catatan:</strong> Jika polinomial primitif f(x) ∈ ℤ[x] tetap memiliki derajat yang sama saat direduksi modulo prima p dan f̄(x) tak tereduksi di 𝔽_p[x], maka f(x) tak tereduksi di ℤ[x] dan ℚ[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketaktereduksian f(x) ∈ ℤ[x] dengan memproyeksikan koefisiennya ke 𝔽_p[x] untuk prima p yang tidak membagi koefisien utama.</p>
  <h4>Poin bahasan</h4><p>Homomorfisme reduksi π : ℤ[x] → 𝔽_p[x] memetakan faktorisasi f = gh ke f̄ = ḡh̄. Apabila p tidak membagi koefisien utama aₙ dari f, maka deg(f̄) = deg(f). Andaikan f = gh tereduksi dengan deg(g), deg(h) ≥ 1, maka deg(ḡ) ≤ deg(g) &lt; deg(f) = deg(f̄) (dan karena aₙ = bₘcₖ tidak terbagi p, keduanya bₘ, cₖ ≢ 0 mod p sehingga deg(ḡ) = deg(g) ≥ 1 dan deg(h̄) = deg(h) ≥ 1). Kontradiksi dengan ketaktereduksian f̄!</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan f ∈ ℤ[x] berderajat ≥ 1 dan p prima dengan p ∤ aₙ. Jika f̄ ∈ 𝔽_p[x] tak tereduksi, maka f tak tereduksi di ℚ[x] (dan di ℤ[x] bila primitif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih prima p yang tidak membagi koefisien utama aₙ, reduksi tiap koefisien f modulo p, lalu uji ketaktereduksian f̄ di medan berhingga 𝔽_p[x].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Uji f(x) = x³ + 3x + 5 ∈ ℤ[x]. Pilih p = 2 (2 ∤ 1). Reduksi modulo 2 menghasilkan f̄(x) = x³ + x + 1 ∈ 𝔽₂[x]. Uji akar di 𝔽₂: f̄(0) = 1 ≠ 0 dan f̄(1) = 1 + 1 + 1 = 1 ≠ 0. Karena berderajat 3 tanpa akar di 𝔽₂, f̄ tak tereduksi di 𝔽₂[x], sehingga f(x) = x³ + 3x + 5 tak tereduksi di ℤ[x] dan ℚ[x]. Verifikasi: f̄(0) = 1, f̄(1) = 1. Latihan: Gunakan reduksi modulo p = 3 untuk menguji ketaktereduksian f(x) = 2x³ + 6x² + 3x + 1 ∈ ℤ[x].</p>
  <h4>Batas Cakupan</h4><p>Syarat p ∤ aₙ mutlak diperlukan: 2x² + x + 1 modulo 2 menjadi x + 1 (tak tereduksi di 𝔽₂[x]), tetapi 2x² + x + 1 berderajat 2.</p>
  <h4>Keterkaitan</h4><p>Menerapkan homomorfisme gelanggang (Buku 18) dan hasil bagi medan 𝔽_p[x] ke uji ketaktereduksian Bab 17B–17E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.4; Gallian (ed. 10, 2021), Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Batas uji akar untuk polinomial berderajat rendah</h3></summary>
  <p><strong>Catatan:</strong> Polinomial berderajat 2 atau 3 atas sebarang medan F tak tereduksi jika dan hanya jika tidak memiliki akar di F, sedangkan untuk derajat ≥ 4 diperlukan uji faktor kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketaktereduksian polinomial berderajat 2, 3, dan 4 dengan memisahkan akar linear dan faktor berderajat 2.</p>
  <h4>Poin bahasan</h4><p>Jika f ∈ F[x] berderajat 2 atau 3 tereduksi menjadi f = gh (deg ≥ 1), maka jumlah derajat deg(g) + deg(h) ∈ {2, 3} memaksa sedikitnya satu faktor berderajat 1 (yakni faktor linear x − r), sehingga f(r) = 0. Namun untuk derajat 4, f dapat terpecah menjadi dua faktor kuadratik tak tereduksi (2 + 2 = 4) tanpa memiliki akar sama sekali.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk deg(f) ∈ {2, 3} di F[x]: f tak tereduksi ⇔ f tidak punya akar di F. Untuk deg(f) = 4: f harus bebas akar DAN bebas faktor kuadratik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk derajat 2 atau 3 di ℚ[x], uji semua calon akar rasional p/q (p | a₀, q | aₙ); untuk derajat 4 di 𝔽₂[x] atau ℚ[x], samakan koefisien f = (ax² + bx + c)(dx² + ex + k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pertama, f(x) = x³ − 2 ∈ ℚ[x] berderajat 3; calon akar rasional hanyalah ±1, ±2 dan f(±1) ≠ 0, f(±2) ≠ 0, sehingga x³ − 2 tak tereduksi di ℚ[x]. Kedua, g(x) = x⁴ + 4 = (x² + 2x + 2)(x² − 2x + 2) di ℚ[x] tidak memiliki akar riil maupun rasional (selalu ≥ 4 &gt; 0), tetapi tereduksi menjadi dua faktor kuadratik! Verifikasi: (x² + 2)² − 4x² = x⁴ + 4x² + 4 − 4x² = x⁴ + 4. Latihan: Periksa ketaktereduksian x⁴ + x + 1 di 𝔽₂[x] dengan menguji akar dan satu-satunya polinomial kuadratik tak tereduksi x² + x + 1.</p>
  <h4>Batas Cakupan</h4><p>Menjaga agar uji akar rasional tidak disalahgunakan pada polinomial berderajat ≥ 4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik reduksi Bab 17A dan membedakan kekuatan uji akar dari Kriteria Eisenstein pada Bab 17C. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.4; Judson (2024), §17.3.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Eisenstein dari suku konstanta hingga koefisien utama</h3></summary>
  <p><strong>Catatan:</strong> Kriteria Eisenstein menjamin ketaktereduksian polinomial di ℤ[x] (dan UFD[x]) melalui tiga syarat keterbagian oleh satu unsur prima p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji dan membuktikan Kriteria Eisenstein untuk polinomial f(x) = aₙxⁿ + … + a₁x + a₀ di D[x] atas UFD D.</p>
  <h4>Poin bahasan</h4><p>Misalkan p ∈ D adalah unsur prima dan f(x) = ∑ᵢ₌₀ⁿ aᵢxⁱ ∈ D[x] memenuhi: (1) p ∤ aₙ; (2) p | aᵢ untuk semua 0 ≤ i ≤ n − 1; (3) p² ∤ a₀. Reduksi modulo p menjadi f̄(x) = āₙxⁿ di (D/⟨p⟩)[x]. Jika f = gh dengan deg(g), deg(h) ≥ 1, maka ḡh̄ = āₙxⁿ di daerah integral (D/⟨p⟩)[x] memaksa ḡ dan h̄ berupa monom tunggal b̄ₘxᵐ dan c̄ₖxᵏ, sehingga p membagi suku konstanta b₀ dan c₀; akibatnya p² | b₀c₀ = a₀, kontradiksi!</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria Eisenstein (UFD D, prima p): p ∤ aₙ, p | a₀,…,aₙ₋₁, dan p² ∤ a₀ ⇒ f(x) tak tereduksi di F[x] (dan di D[x] bila primitif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa koefisien satu per satu terhadap prima p: cek p ∤ koefisien utama, cek p membagi semua koefisien sisanya, dan cek p² tidak membagi suku konstanta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Uji f(x) = x⁴ + 6x² + 12x + 6 ∈ ℤ[x] dengan prima p = 3: (1) 3 ∤ 1 (koefisien utama); (2) 3 | 0, 3 | 6, 3 | 12, 3 | 6; (3) 3² = 9 ∤ 6 (konstanta). Ketiga syarat Eisenstein terpenuhi sehingga f tak tereduksi di ℚ[x] dan ℤ[x]. Untuk p = 2, syarat juga terpenuhi karena 2 ∤ 1, 2 | (0, 6, 12, 6), dan 4 ∤ 6! Verifikasi: 6 = 2·3 bukan kelipatan 4 maupun 9. Latihan: Gunakan Eisenstein di (ℚ[y])[x] dengan prima p = y − 1 untuk membuktikan x³ + (y² − 1)x + (y − 1) tak tereduksi di ℚ[x, y].</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini berlaku atas sebarang UFD D, termasuk polinomial dua variabel D = F[y] dengan prima p = y.</p>
  <h4>Keterkaitan</h4><p>Menerapkan reduksi modulo prima Bab 17A dalam bentuk paling umum dan menyiapkan trik pergeseran pada Bab 17D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.4; Gallian (ed. 10, 2021), Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran variabel sebelum menguji Eisenstein</h3></summary>
  <p><strong>Catatan:</strong> Karena substitusi x ↦ x + c merupakan automorfisme gelanggang D[x], polinomial f(x) tak tereduksi jika dan hanya jika f(x + c) tak tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pergeseran x = t + c (khususnya c = 1) untuk memunculkan syarat Eisenstein pada polinomial yang awalnya gagal.</p>
  <h4>Poin bahasan</h4><p>Peta σ : D[x] → D[x] dengan σ(f(x)) = f(x + c) memiliki invers f(x − c), sehingga merupakan isomorfisme gelanggang yang mempertahankan derajat dan faktorisasi. Aplikasi paling terkenal adalah polinomial siklotomik berderajat p − 1, Φ_p(x) = (xᵖ − 1)/(x − 1) = xᵖ⁻¹ + … + x + 1, yang gagal Eisenstein langsung tetapi lolos setelah digeser ke Φ_p(t + 1).</p>
  <h4>Definisi &amp; notasi</h4><p>f(x) tak tereduksi di D[x] ⇔ f(x + c) tak tereduksi di D[x] untuk sebarang c ∈ D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Eisenstein gagal pada f(x), hitung f(t + 1) atau f(t − 1) menggunakan ekspansi binomial, lalu uji apakah suatu prima p memenuhi Eisenstein pada bentuk hasil pergeseran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Buktikan Φ₅(x) = x⁴ + x³ + x² + x + 1 tak tereduksi di ℚ[x]. Secara langsung koefisiennya semua 1 (gagal Eisenstein). Geser x = t + 1: Φ₅(t + 1) = ((t + 1)⁵ − 1)/t = (t⁵ + 5t⁴ + 10t³ + 10t² + 5t)/t = t⁴ + 5t³ + 10t² + 10t + 5. Kini prima p = 5 memenuhi Eisenstein: 5 ∤ 1, 5 | (5, 10, 10, 5), dan 25 ∤ 5! Jadi Φ₅(t + 1) tak tereduksi, sehingga Φ₅(x) tak tereduksi di ℚ[x]. Verifikasi: (t + 1)⁵ − 1 = t(t⁴ + 5t³ + 10t² + 10t + 5). Latihan: Geser x = t + 1 pada f(x) = x³ − 3x² + 3x + 2 dan uji ketaktereduksiannya.</p>
  <h4>Batas Cakupan</h4><p>Khusus membahas pergeseran linear x ↦ x + c untuk menguji ketaktereduksian; teori ekstensi siklotomik penuh ada di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Memperluas jangkauan Bab 17C menggunakan automorfisme gelanggang sebelum memperingatkan arah konvers pada Bab 17E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.4; Gallian (ed. 10, 2021), Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan kriteria bukan bukti ketereduksian</h3></summary>
  <p><strong>Catatan:</strong> Reduksi modulo prima dan Kriteria Eisenstein hanyalah syarat cukup untuk ketaktereduksian: kegagalan pada satu uji tidak berarti polinomial tersebut tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan logika implikasi terbalik dengan menampilkan polinomial tak tereduksi yang gagal lolos Eisenstein maupun reduksi modulo p tertentu.</p>
  <h4>Poin bahasan</h4><p>Pernyataan kriteria berbentuk 'Jika uji X lolos ⇒ f tak tereduksi', bukan 'jika dan hanya jika'. Sebuah polinomial tak tereduksi di ℤ[x] dapat terpecah (tereduksi) di 𝔽_p[x] untuk satu atau bahkan semua prima p (misalnya x⁴ + 1 tereduksi modulo setiap prima p, padahal tak tereduksi di ℚ[x] lewat pergeseran x = t + 1!).</p>
  <h4>Definisi &amp; notasi</h4><p>Gagal Eisenstein atau f̄ tereduksi di 𝔽_p[x] tidak menyimpulkan f tereduksi di ℚ[x]; diperlukan pola derajat faktor di beberapa prima atau metode lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f̄ tereduksi di 𝔽_p[x], catat pola derajat faktornya (misalnya hanya faktor derajat 2+2 di p₁ dan derajat 1+3 di p₂ yang tidak kompatibel) atau coba pergeseran x ↦ x + c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Polinomial f(x) = x⁴ + 1 ∈ ℤ[x] gagal Eisenstein secara langsung karena suku tengahnya 0 dan konstantanya 1, dan modulo 2 menjadi (x + 1)⁴ (tereduksi!), modulo 3 menjadi (x² + x + 2)(x² + 2x + 2) (tereduksi!), bahkan tereduksi di 𝔽_p[x] untuk setiap prima p. Namun geser x = t + 1: f(t + 1) = (t + 1)⁴ + 1 = t⁴ + 4t³ + 6t² + 4t + 2 yang langsung memenuhi Eisenstein untuk p = 2 (2 ∤ 1, 2 | (4, 6, 4, 2), 4 ∤ 2)! Jadi x⁴ + 1 tak tereduksi di ℚ[x]. Verifikasi: (t + 1)⁴ + 1 = t⁴ + 4t³ + 6t² + 4t + 2. Latihan: Tunjukkan bahwa x² + 1 tereduksi modulo 2 dan modulo 5, namun tetap tak tereduksi di ℚ[x].</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 dengan disiplin logika sebelum merangkum pemisahan kelas domain pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan batas logika Bab 17A–17D dan mengantar ke studi pemisahan ED, PID, UFD pada Bab 18. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.4.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Pemisahan hierarki ED, PID, dan UFD</h2></summary>
  <p><strong>Catatan:</strong> Bab penutup ini merangkum rantai implikasi ketat Medan ⊊ ED ⊊ PID ⊊ UFD ⊊ Daerah Integral dan membuktikan bahwa setiap inklusi kelas bersifat sejati melalui contoh penyangkal standar.</p>
  <details>
  <summary><h3>A. Diagram inklusi ketat hierarki domain</h3></summary>
  <p><strong>Catatan:</strong> Seluruh kelas daerah integral membentuk rantai inklusi sejati: Medan ⊊ Daerah Euklides ⊊ PID ⊊ UFD ⊊ Daerah Integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan sebarang daerah integral ke posisi paling spesifiknya dalam hierarki serta menyebutkan pembuktian tiap inklusi.</p>
  <h4>Poin bahasan</h4><p>Rantai inklusi berurutan telah dibuktikan di buku ini: Medan ⇒ ED (Bab 5B), ED ⇒ PID (Bab 9D), PID ⇒ UFD (Bab 11D &amp; 12D), dan UFD ⇒ Daerah Integral (berdasarkan definisi). Untuk memisahkan keempat batas inklusi secara ketat, diperlukan empat penyangkal: ℤ (ED bukan Medan), ℤ[(1 + √−19)/2] (PID bukan ED), ℤ[x] (UFD bukan PID), dan ℤ[√−5] (Daerah Integral bukan UFD).</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki lengkap: Medan ⊊ Daerah Euklides (ED) ⊊ Daerah Ideal Utama (PID) ⊊ Daerah Faktorisasi Tunggal (UFD) ⊊ Daerah Integral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengklasifikasi sebuah domain D, uji dari bawah ke atas atau dari atas ke bawah: cek Medan → cek ED → cek PID → cek UFD → cek Daerah Integral.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Klasifikasi 5 domain tolok ukur: (1) ℚ adalah Medan (setiap a ≠ 0 punya invers); (2) ℤ adalah ED bukan Medan (2 tidak punya invers di ℤ); (3) ℤ[(1 + √−19)/2] adalah PID bukan ED (tidak ada pembagi semesta yang memetakan 2 atau 3 menjadi sisa beraturan); (4) ℤ[x] adalah UFD bukan PID (ideal ⟨2, x⟩ tidak utama); (5) ℤ[√−5] adalah Daerah Integral bukan UFD (6 = 2·3 = (1 + √−5)(1 − √−5)). Verifikasi: setiap contoh berada tepat satu tingkat di bawah kelas sebelumnya. Latihan: Tentukan posisi tepat dari 𝔽₅[x], ℚ[x, y], dan ℤ/7ℤ dalam hierarki.</p>
  <h4>Batas Cakupan</h4><p>Rantai bukti detail untuk ℤ[(1 + √−19)/2] sebagai PID non-ED dirujuk ke Dummit &amp; Foote §8.2; pemisahan UFD vs PID dan non-UFD dibuktikan penuh di Bab 18B–18C.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh hasil Bab 5 hingga Bab 16 menjadi peta konseptual lengkap dan menyiapkan analisis penyangkal pada Bab 18B–18D. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1–§8.3; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>B. Daerah faktorisasi tunggal yang bukan PID</h3></summary>
  <p><strong>Catatan:</strong> Gelanggang polinomial ℤ[x] dan F[x, y] merupakan UFD (berdasarkan Teorema Gauss) namun bukan PID karena memiliki ideal berpembangkit dua unsur yang tak dapat direduksi menjadi satu pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara lengkap bahwa ℤ[x] dan ℚ[x, y] adalah UFD tetapi bukan PID.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan Bab 16D–16E, ℤ[x] dan ℚ[x, y] adalah UFD. Namun di ℤ[x], ideal I = ⟨2, x⟩ bukanlah ideal utama ⟨d(x)⟩: andai ⟨2, x⟩ = ⟨d(x)⟩, maka d(x) | 2 memaksa d(x) konstan ∈ {±1, ±2}. Karena d(x) | x maka d(x) tidak mungkin ±2 (2 ∤ x di ℤ[x]), jadi harus d(x) = ±1, yang memberi 1 ∈ ⟨2, x⟩, yakni 2f(x) + xg(x) = 1; evaluasi x = 0 memberi 2f(0) = 1 di ℤ, kontradiksi.</p>
  <h4>Definisi &amp; notasi</h4><p>ℤ[x] dan F[x, y] adalah UFD tetapi bukan PID: ⟨2, x⟩ di ℤ[x] dan ⟨x, y⟩ di F[x, y] bukan ideal utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan D bukan PID, tampilkan satu ideal I = ⟨a, b⟩, andaikan I = ⟨d⟩, gunakan d | a untuk menyempitkan kandidat d, lalu tolak setiap kandidat dengan d | b atau substitusi titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ℚ[x, y], buktikan I = ⟨x, y⟩ bukan ideal utama. Andai ⟨x, y⟩ = ⟨d(x, y)⟩, maka d | x memberi degₓ(d) ≤ 1 dan deg_y(d) = 0 (jadi d hanya memuat x atau konstanta), sedangkan d | y memberi degₓ(d) = 0, sehingga d harus konstanta tak nol c ∈ ℚ×. Akibatnya ⟨x, y⟩ = ℚ[x, y] memuat 1 = x·f(x, y) + y·g(x, y); substitusi (x, y) = (0, 0) memberi 1 = 0, kontradiksi! Verifikasi: (ℚ[x, y])/⟨x, y⟩ ≅ ℚ adalah medan, bukan {0}. Latihan: Buktikan bahwa ⟨3, x² + 1⟩ di ℤ[x] bukan ideal utama.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan pemisahan ketat PID ⊊ UFD.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4E dan Bab 16D–16E untuk memisahkan kelas PID dan UFD secara permanen. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.2 &amp; §9.3; Judson (2024), §18.2.</p>
  </details>
  <details>
  <summary><h3>C. Daerah integral yang bukan UFD</h3></summary>
  <p><strong>Catatan:</strong> Daerah integral ℤ[√−5] gagal menjadi UFD karena memiliki unsur tak tereduksi yang bukan prima dan menghasilkan dua faktorisasi tak sekawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti lengkap bahwa ℤ[√−5] adalah daerah integral yang bukan UFD (sekaligus bukan PID maupun ED).</p>
  <h4>Poin bahasan</h4><p>Karena ℤ[√−5] ⊆ ℂ adalah subgelanggang bersatuan dari medan ℂ, ia otomatis daerah integral. Pada Bab 10D telah dibuktikan bahwa unsur 2, 3, 1 + √−5, dan 1 − √−5 semuanya tak tereduksi di ℤ[√−5] menggunakan norma N(a + b√−5) = a² + 5b² (tidak ada unsur bernorma 2 atau 3), sementara 6 = 2·3 = (1 + √−5)(1 − √−5). Karena N(2) = 4 berbeda dari N(1 ± √−5) = 6, 2 tidak sekawan dengan 1 ± √−5, menggagalkan (UFD-2).</p>
  <h4>Definisi &amp; notasi</h4><p>ℤ[√−5] adalah daerah integral bukan UFD; saksi kegagalannya adalah 6 = 2·3 = (1 + √−5)(1 − √−5) dengan keempat faktor tak tereduksi dan tak saling sekawan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa subgelanggang ℂ adalah daerah integral, gunakan norma untuk membuktikan tidak ada faktorisasi lanjutan bagi setiap faktor, lalu bandingkan norma faktor di dua uraian berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tunjukkan pula ℤ[√−5] gagal menjadi PID secara langsung lewat ideal I = ⟨2, 1 + √−5⟩: andai I = ⟨d⟩, maka d | 2 dan d | (1 + √−5) memberi N(d) | 4 dan N(d) | 6, sehingga N(d) | fpb(4, 6) = 2. Karena x² + 5y² = 2 tak punya solusi bulat, wajib N(d) = 1 sehingga I = ℤ[√−5] memuat 1 = 2α + (1 + √−5)β. Kalikan dengan 1 − √−5: 1 − √−5 = 2(1 − √−5)α + 6β habis dibagi 2 di ℤ[√−5], mustahil! Verifikasi: (1 − √−5)/2 ∉ ℤ[√−5]. Latihan: Uji apakah ℤ[√−3] merupakan UFD dengan memeriksa faktorisasi 4 = 2·2 = (1 + √−3)(1 − √−3).</p>
  <h4>Batas Cakupan</h4><p>Membuktikan pemisahan ketat UFD ⊊ Daerah Integral (dan memberi jembatan menuju faktorisasi ideal di teori bilangan aljabar).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 5E dan Bab 10D untuk melengkapi pemisahan hierarki domain. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.3; Gallian (ed. 10, 2021), Bab 18.</p>
  </details>
  <details>
  <summary><h3>D. Gelanggang koefisien menentukan posisi polinomial dalam hierarki</h3></summary>
  <p><strong>Catatan:</strong> Sifat struktural gelanggang polinomial R[x] bergantung tajam pada apakah gelanggang koefisien R adalah medan, UFD bukan medan, atau bukan UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan status hierarki R[x] secara tepat berdasarkan status gelanggang koefisien R.</p>
  <h4>Poin bahasan</h4><p>Tiga kasus dasar menentukan segalanya: (1) Jika R = F adalah medan, maka R[x] = F[x] adalah Daerah Euklides (sekaligus PID dan UFD, Bab 8B); (2) Jika R adalah UFD (atau bahkan PID/ED) yang bukan medan (misalnya R = ℤ atau R = ℚ[y]), maka R[x] adalah UFD tetapi bukan PID (karena jika p ∈ R tak tereduksi, ideal ⟨p, x⟩ bukan utama); (3) Jika R bukan UFD (misalnya R = ℤ[√−5]), maka R[x] juga bukan UFD (faktorisasi ganda di R tetap muncul pada konstanta di R[x]).</p>
  <h4>Definisi &amp; notasi</h4><p>F medan ⇔ F[x] PID ⇔ F[x] ED; D UFD bukan medan ⇒ D[x] UFD bukan PID; R bukan UFD ⇒ R[x] bukan UFD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengklasifikasi R[x], identifikasi terlebih dahulu posisi R dalam hierarki: cukup cek apakah R medan, UFD bukan medan, atau bukan UFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bandingkan tiga gelanggang polinomial: (1) 𝔽₇[x] adalah ED (dan PID, UFD) karena 𝔽₇ adalah medan; (2) (ℤ[i])[x] adalah UFD bukan PID karena ℤ[i] adalah ED/UFD bukan medan (saksinya ideal ⟨1 + i, x⟩ bukan utama); (3) (ℤ[√−5])[x] bukan UFD karena 6 = 2·3 = (1 + √−5)(1 − √−5) tetap melanggar ketunggalan faktorisasi di polinomial derajat 0. Verifikasi: di ℚ[y][x], ⟨y, x⟩ bukan ideal utama. Latihan: Tentukan posisi tepat dari (ℤ/5ℤ)[x], ℤ[x, y], dan (ℤ[√−5])[x] dalam hierarki.</p>
  <h4>Batas Cakupan</h4><p>Memberikan aturan keputusan satu langkah untuk seluruh keluarga gelanggang polinomial atas daerah integral.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8, Bab 16, dan Bab 18B–18C sebelum merangkum daftar periksa lengkap pada Bab 18E. Sumber: Dummit &amp; Foote (ed. 3, 2004), §9.2–§9.3.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa terpadu FPB, faktorisasi, dan ideal</h3></summary>
  <p><strong>Catatan:</strong> Seluruh teknik Buku 19 dirangkum menjadi satu prosedur diagnostik dari pengujian pembagi nol hingga pemilihan alat ideal dan faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur diagnostik menyeluruh untuk memilih teknik penyelesaian yang tepat (Euklides, Bézout, Lema Gauss, Eisenstein, atau penyangkal) pada sebarang masalah daerah integral.</p>
  <h4>Poin bahasan</h4><p>Untuk menyelesaikan persoalan di gelanggang D: (1) Pastikan D daerah integral (cek pembagi nol); (2) Cek apakah D = F[x] atau ℤ[i] (gunakan algoritma Euklides diperluas dan Bézout); (3) Jika perlu membuktikan keprimaan di PID, gunakan ideal maksimal ⟨p⟩ atau Bézout; (4) Jika berada di D[x] dengan D UFD, ekstrak kandungan dan terapkan Lema Gauss atau kriteria reduksi/Eisenstein; (5) Waspadai batas UFD non-PID (saling prima ≠ saling maksimal) dan domain non-UFD.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur keputusan: Cek Daerah Integral → Tentukan kelas (ED / PID / UFD) → Pilih alat (Euklides &amp; Bézout / Ideal Utama / Kandungan, Lema Gauss &amp; Eisenstein).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti urutan pemeriksaan berjenjang dari sifat dasar ke sifat khusus sebelum menarik kesimpulan tentang FPB, keprimaan, atau ketunggalan faktorisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Diagnosis cepat tiga soal sekaligus: (a) 'Cari invers [x + 2] di ℚ[x]/⟨x² + 1⟩' → ℚ[x] adalah ED, pakai Euklides diperluas: x² + 1 = (x + 2)(x − 2) + 5 ⇒ [x + 2]⁻¹ = [(−x + 2)/5]; (b) 'Buktikan 2x⁴ + 15x + 10 tak tereduksi di ℤ[x]' → primitif, pakai Eisenstein p = 5: 5 ∤ 2, 5 | 15, 5 | 10, 25 ∤ 10 ⇒ tak tereduksi di ℤ[x] dan ℚ[x]; (c) 'Cari ax + by = 1 untuk (2, x) di ℤ[x]' → ℤ[x] bukan PID, cek x = 0 menunjukkan mustahil. Verifikasi: (x + 2)(−x + 2)/5 = (−x² + 4)/5 = (−(x² + 1) + 5)/5 ≡ 1 (mod x² + 1). Latihan: Rancang strategi lengkap untuk menguji apakah ℤ[x]/⟨x² + 1, 5⟩ adalah medan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 19 dan mengarahkan kajian perluasan medan serta teori Galois ke Buku 20–22.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan keseluruhan Buku 19 dan menjadi jembatan langsung menuju teori perluasan medan pada Buku 20. Sumber: Dummit &amp; Foote (ed. 3, 2004), §8.1–§9.4; Judson (2024), §18.1–§18.2.</p>
  </details>
</details>
