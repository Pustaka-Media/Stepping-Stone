<h1>Fungsi Invers Trigonometri</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> definisi, grafik, dan sifat fungsi invers trigonometri pada nilai pokok; pemilihan cabang utama untuk keperluan kalkulus beserta turunan dan antiturundannya menjadi milik cabang Calculus Buku 07.</p>

<h2>Sumber Rujukan Primer</h2>
<ul>
  <li>Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021). <em>Trigonometry</em> (12th ed.). Pearson. ISBN 978-0-13-592418-1.</li>
  <li>Stewart, J., Redlin, L., &amp; Watson, S. (2016). <em>Precalculus: Mathematics for Calculus</em> (7th ed.). Cengage Learning. ISBN 978-1-305-07175-9.</li>
  <li>Abramson, J. (2021). <em>Algebra and Trigonometry 2e</em>. OpenStax. ISBN 978-1-711494-03-6.</li>
  <li>Young, C. Y. (2020). <em>Precalculus</em> (3rd ed.). Wiley. ISBN 978-1-119-75969-0.</li>
</ul>

<details>
<summary><h2>Bab 1: Konsep Fungsi Satu-Satu, Uji Garis Horizontal, dan Syarat Keberadaan Invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun syarat konseptual agar suatu fungsi memiliki invers sebagai fungsi, dengan perhatian khusus pada enam fungsi trigonometri. Pembahasan mencakup injektivitas, pembatasan domain, pemilihan interval nilai pokok, dan simetri grafik. Cakupan dibatasi pada definisi, grafik, dan sifat nilai pokok; pemilihan cabang untuk kalkulus serta turunan dan antiturunan dibahas dalam Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Syarat injektivitas (satu-satu) dan uji garis horizontal untuk fungsi real</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kapan keluaran fungsi dapat menentukan masukannya secara unik. Uji garis horizontal digunakan sebagai pemeriksaan grafik untuk injektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji injektivitas fungsi melalui definisi dan uji garis horizontal. Pembaca dapat membedakan fungsi yang memiliki invers sebagai fungsi dari fungsi yang invers relasinya tidak tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Suatu fungsi injektif tidak memetakan dua masukan berbeda ke keluaran yang sama. Secara simbolis, kesamaan f(x₁) = f(x₂) harus mengakibatkan x₁ = x₂ untuk setiap x₁ dan x₂ dalam domain. Pada grafik, setiap garis horizontal harus memotong grafik paling banyak satu kali agar fungsi injektif. Kriteria ini menjadi dasar pembahasan invers fungsi trigonometri (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: D → ℝ, dengan D ⊆ ℝ, disebut injektif apabila untuk setiap x₁, x₂ ∈ D, f(x₁) = f(x₂) mengakibatkan x₁ = x₂. Invers f⁻¹ sebagai fungsi pada f(D) ada tepat ketika f injektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji aljabar: mulai dari f(x₁) = f(x₂), lalu sederhanakan hingga diperoleh x₁ = x₂. Uji grafik: untuk setiap c ∈ ℝ, persamaan f(x) = c memiliki paling banyak satu solusi di D. Jika ada garis y = c yang memotong grafik pada dua titik berbeda, f tidak injektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = 2x + 3 pada D = ℝ, misalkan f(x₁) = f(x₂). Maka 2x₁ + 3 = 2x₂ + 3, sehingga 2x₁ = 2x₂ dan x₁ = x₂; jadi f injektif dan inversnya ada. Latihan: Tentukan apakah g(x) = x² pada D = ℝ injektif dengan membandingkan g(2) dan g(−2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan ini berlaku pada domain yang dinyatakan; perubahan domain dapat mengubah hasil uji injektivitas. Bab ini tidak membahas turunan sebagai alat untuk menguji monotonisitas.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang injektivitas diperlukan untuk menilai enam fungsi trigonometri pada domain alaminya di Subbab B. Kriteria yang sama digunakan kembali saat domain fungsi dibatasi pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan fungsi injektif hanya karena beberapa nilai keluaran yang dicoba berbeda. Gunakan definisi untuk semua pasangan masukan atau uji garis horizontal pada seluruh grafik.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan sifat satu-satu pada enam fungsi trigonometri di domain penuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah mengapa periodisitas atau kesimetrian membuat fungsi trigonometri tidak injektif pada domain alaminya. Domain alami tetap mengecualikan titik yang membuat fungsi tidak terdefinisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memberi pasangan masukan berbeda dengan keluaran sama untuk masing-masing dari enam fungsi trigonometri. Pembaca dapat menjelaskan kegagalan injektivitas melalui periodisitas, kesimetrian, atau uji garis horizontal.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi sinus dan kosinus berulang dengan periode 2π, sedangkan tangen berulang dengan periode π pada titik-titik tempat fungsi terdefinisi. Fungsi kosekan dan sekan juga berulang karena masing-masing merupakan kebalikan sinus dan kosinus pada domain alaminya. Fungsi kotangen berulang dengan periode π; karena itu, setiap fungsi tersebut memiliki pasangan masukan berbeda dengan keluaran sama. Konsekuensinya, invers pada domain alami tidak merupakan fungsi tunggal (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain alami sin θ dan cos θ adalah ℝ; domain tan θ dan sec θ adalah {θ ∈ ℝ | θ ≠ π/2 + kπ, k ∈ ℤ}; domain csc θ dan cot θ adalah {θ ∈ ℝ | θ ≠ kπ, k ∈ ℤ}. Domain alami adalah himpunan masukan yang membuat fungsi terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangan saksi: sin(θ + 2π) = sin θ; cos(θ + 2π) = cos θ; tan(θ + π) = tan θ; csc(θ + 2π) = csc θ; sec(θ + 2π) = sec θ; cot(θ + π) = cot θ, selama kedua masukan berada dalam domain fungsi terkait. Karena periode-periode tersebut bukan nol, tiap pasangan menunjukkan masukan berbeda dengan keluaran sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(π/6) = 1/2 dan sin(π/6 + 2π) = sin(13π/6) = 1/2. Karena π/6 ≠ 13π/6, sinus tidak injektif pada ℝ. Latihan: Tunjukkan bahwa tan(π/4) dan tan(5π/4) bernilai sama dan keduanya terdefinisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pernyataan tidak injektif berlaku pada domain alami masing-masing fungsi, bukan otomatis pada setiap pembatasan domain. Subbab ini tidak menetapkan cabang nilai pokok secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil ini memotivasi pembatasan domain pada Subbab C. Domain alami dan periode yang dibahas menjadi prasyarat untuk memilih interval nilai pokok pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan tan dan sec terdefinisi di semua bilangan real. Periksa titik pengecualian domain sebelum memakai identitas periodik atau memilih pasangan saksi.</p>
  </details>
  <details>
  <summary><h3>C. Strategi pembatasan domain (domain restriction) untuk menciptakan invers</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan bahwa pembatasan domain dapat menghilangkan pengulangan keluaran tanpa mengubah aturan fungsi. Pemilihan pembatasan harus mempertahankan bagian grafik yang sesuai dengan tujuan invers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah pembatasan domain menjadikan fungsi injektif. Pembaca dapat menghitung rentang fungsi pada domain terbatas dan menyatakan domain inversnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatasan domain memilih himpunan masukan D₀ dari domain awal D sehingga fungsi yang sama menjadi injektif pada D₀. Rentang fungsi terbatas adalah f(D₀), dan himpunan ini menjadi domain bagi invers. Pembatasan yang dipilih sebaiknya mempertahankan rentang yang diperlukan serta memberi satu keluaran untuk setiap masukan pada rentang tersebut. Strategi ini mendasari definisi fungsi invers trigonometri nilai pokok (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: D → ℝ dan D₀ ⊆ D, pembatasan f pada D₀ ditulis f|D₀: D₀ → f(D₀). Apabila f|D₀ injektif, inversnya adalah f⁻¹: f(D₀) → D₀ dengan f⁻¹(f(x)) = x untuk setiap x ∈ D₀.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: tentukan domain alami D; pilih D₀ ⊆ D; uji apakah f(x₁) = f(x₂) pada D₀ mengakibatkan x₁ = x₂; tentukan rentang f(D₀); lalu balik pasangan masukan-keluaran untuk mendefinisikan f⁻¹. Untuk sin, pembatasan D₀ = [−π/2, π/2] memberi rentang [−1, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(x) = sin x dengan D₀ = [−π/2, π/2], persamaan sin x = 1/2 memiliki satu solusi dalam D₀, yaitu x = π/6. Maka f⁻¹(1/2) = π/6. Latihan: Pada pembatasan g(x) = cos x untuk x ∈ [0, π], tentukan nilai x yang memenuhi g(x) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatasan domain tidak mengubah rumus fungsi, tetapi mengubah himpunan masukan dan dapat mengubah rentangnya. Pembahasan berfokus pada keberadaan invers, bukan penggunaan cabang untuk kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi injektivitas dari Subbab A dan contoh kegagalan pada Subbab B. Pemilihan interval yang tepat untuk enam fungsi dibahas pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membatasi domain tanpa memeriksa apakah setiap keluaran dalam rentang benar-benar memiliki tepat satu praimaji. Pastikan injektivitas dan rentang dihitung untuk pembatasan yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan interval nilai pokok agar mencakup seluruh rentang secara kontinu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan interval nilai pokok yang lazim untuk enam fungsi trigonometri. Interval dipilih agar fungsi satu-satu dan menghasilkan rentang kontinu yang menjadi domain invers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan interval nilai pokok dan rentang masing-masing fungsi trigonometri. Pembaca dapat memeriksa apakah suatu nilai masukan invers berada dalam rentang yang diperbolehkan.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sinus, interval nilai pokoknya [−π/2, π/2] dengan rentang [−1, 1]; untuk kosinus, [0, π] dengan rentang [−1, 1]. Untuk tangen, intervalnya (−π/2, π/2) dengan rentang ℝ; untuk kotangen, (0, π) dengan rentang ℝ. Untuk sekan digunakan [0, π] dengan π/2 dikecualikan, dan untuk kosekan digunakan [−π/2, π/2] dengan 0 dikecualikan; keduanya memiliki rentang (−∞, −1] ∪ [1, ∞) (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval nilai pokok adalah pembatasan domain yang dipilih agar fungsi trigonometri injektif dan rentangnya sesuai dengan domain invers. Notasi [a, b] mencakup kedua ujung, sedangkan (a, b) tidak mencakupnya; dalam interval yang mengecualikan titik tertentu, titik tersebut tidak termasuk domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sin: [−π/2, π/2] → [−1, 1]; cos: [0, π] → [−1, 1]; tan: (−π/2, π/2) → ℝ; cot: (0, π) → ℝ; sec: [0, π] dengan π/2 dikecualikan → (−∞, −1] ∪ [1, ∞); csc: [−π/2, π/2] dengan 0 dikecualikan → (−∞, −1] ∪ [1, ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai 2 termasuk rentang sec pada interval nilai pokok karena 2 ≥ 1. Persamaan sec x = 2 setara dengan cos x = 1/2; satu nilai x pada interval [0, π] dengan π/2 dikecualikan adalah π/3, sehingga sec⁻¹(2) = π/3. Latihan: Tentukan apakah −1/2 termasuk rentang sin pada interval nilai pokok dan nyatakan sudut nilai pokok yang bersesuaian.</p>
  <h4>Batas Cakupan</h4>
  <p>Interval yang dicantumkan menetapkan nilai pokok dan rentang, bukan aturan untuk memilih cabang lain bagi keperluan kalkulus. Turunan dan antiturunan fungsi invers berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pemilihan interval bergantung pada injektivitas dan pembatasan domain yang dibahas pada Subbab A dan C. Pasangan fungsi dan inversnya pada interval ini mendukung pemahaman refleksi grafik di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan titik tempat tan, cot, sec, atau csc tidak terdefinisi ke dalam interval nilai pokok. Tuliskan titik pengecualian secara eksplisit dan cocokkan setiap nilai dengan rentang fungsi.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip simetri refleksi grafik fungsi dan inversnya terhadap garis y = x</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan pasangan nilai suatu fungsi dan inversnya melalui refleksi terhadap garis y = x. Prinsip tersebut berlaku bagi fungsi yang telah dibatasi sehingga injektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan titik pada grafik invers dari titik pada grafik fungsi. Pembaca dapat menggunakan refleksi terhadap y = x untuk menjelaskan hubungan grafik fungsi trigonometri nilai pokok dan inversnya.</p>
  <h4>Poin bahasan</h4>
  <p>Jika titik (a, b) berada pada grafik f, maka f(a) = b dan titik (b, a) berada pada grafik f⁻¹. Pertukaran koordinat tersebut merupakan refleksi terhadap garis y = x. Karena itu, grafik fungsi dan inversnya saling mencerminkan, dengan domain dan rentang yang saling bertukar. Prinsip ini diterapkan pada fungsi trigonometri setelah domainnya dibatasi agar injektif (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi injektif f: D → f(D), invers f⁻¹: f(D) → D memenuhi f⁻¹(y) = x tepat ketika f(x) = y. Grafik f adalah himpunan titik (x, f(x)); grafik f⁻¹ diperoleh dengan menukar koordinat setiap titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika (a, b) ∈ grafik f, maka (b, a) ∈ grafik f⁻¹. Refleksi koordinat: (x, y) → (y, x); garis cermin: y = x. Domain f⁻¹ = rentang f dan rentang f⁻¹ = domain f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = sin x dengan domain [−π/2, π/2], titik (π/6, 1/2) berada pada grafik f karena sin(π/6) = 1/2. Refleksinya adalah (1/2, π/6), sehingga sin⁻¹(1/2) = π/6. Latihan: Untuk g(x) = cos x pada [0, π], tuliskan titik pada grafik g⁻¹ yang merupakan refleksi titik (π/3, 1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip refleksi sebagai grafik invers fungsi mensyaratkan fungsi asal injektif pada domain yang digunakan. Refleksi relasi dari fungsi yang tidak injektif belum tentu merupakan grafik fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum hubungan antara injektivitas, pembatasan domain, dan interval nilai pokok dari Subbab A sampai D. Refleksi grafik membantu menafsirkan definisi serta sifat fungsi invers trigonometri pada bab-bab selanjutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mempertahankan urutan koordinat saat menggambar invers. Tukarkan koordinat setiap titik dan pastikan domain serta rentang benar-benar bertukar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Definisi dan Nilai Pokok Fungsi Invers Sinus (arcsin / sin⁻¹)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi invers sinus melalui pembatasan domain sinus, definisi formal, notasi, dan penetapan nilai pokok. Pembahasan dibatasi pada pemahaman definisi, rentang keluaran, serta evaluasi nilai pokok dalam radian. Grafik fungsi, pemilihan cabang untuk keperluan kalkulus, turunan, dan antiturunan tidak dibahas di sini.</p>
  <details>
  <summary><h3>A. Pembatasan domain sinus pada [−π/2, π/2] dan rentang nilai [−1, 1]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa domain sinus perlu dibatasi agar sinus memiliki invers berupa fungsi. Fokusnya adalah perilaku sinus pada interval [−π/2, π/2] dan rentang nilainya pada interval tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan domain terbatas dan rentang fungsi sinus dengan benar. Pembaca juga dapat menentukan nilai sinus pada kedua ujung interval serta menjelaskan hubungan pembatasan itu dengan keberadaan fungsi invers.</p>
  <h4>Poin bahasan</h4>
  <p>Pada seluruh bilangan real, sinus mengulang nilai sehingga tidak satu-ke-satu dan tidak memiliki invers yang merupakan fungsi. Pada interval [−π/2, π/2], sinus meningkat dan setiap nilai keluarannya berasal dari tepat satu masukan. Nilai sinus di kedua ujung interval adalah −1 dan 1, sehingga rentangnya [−1, 1]. Pembatasan ini menjadi dasar definisi arcsin (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f: [−π/2, π/2] → [−1, 1] didefinisikan oleh f(θ) = sin θ, dengan θ ∈ ℝ. Fungsi sinus terbatas ini memiliki domain [−π/2, π/2] dan rentang [−1, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sin(−π/2) = −1 dan sin(π/2) = 1. Untuk menentukan rentang pada interval tersebut, gunakan bahwa sin θ meningkat dari −1 hingga 1 saat θ bergerak dari −π/2 ke π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(−π/2) = −1 dan sin(π/2) = 1; karena sin θ meningkat pada [−π/2, π/2], rentangnya adalah [−1, 1]. Latihan: Tentukan nilai sin(0) dan nyatakan apakah nilai tersebut termasuk rentang fungsi sinus terbatas ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini hanya membatasi fungsi sinus untuk membentuk invers yang berupa fungsi. Sifat grafik sinus di luar interval tersebut dan penggunaan cabang dalam kalkulus berada di luar cakupan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman nilai sinus dan interval sudut dalam radian. Pembatasan ini digunakan pada Subbab B untuk menyatakan definisi formal arcsin.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum adalah menyatakan rentang sinus terbatas sebagai seluruh bilangan real. Hindari kesalahan itu dengan memeriksa nilai sinus pada kedua ujung interval serta sifatnya di dalam interval.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal y = arcsin x ⇔ sin y = x dengan −π/2 ≤ y ≤ π/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan arti formal arcsin melalui hubungan invers dengan sinus terbatas. Syarat rentang y memastikan setiap x yang sah memiliki tepat satu nilai pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerjemahkan notasi y = arcsin x menjadi hubungan sin y = x beserta syarat rentang y. Pembaca dapat menguji apakah pasangan x dan y memenuhi definisi arcsin.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk x ∈ [−1, 1], arcsin x adalah sudut y pada [−π/2, π/2] yang sinusnya sama dengan x. Hubungan ini ditulis y = arcsin x ⇔ sin y = x dan −π/2 ≤ y ≤ π/2. Syarat rentang bukan tambahan yang boleh diabaikan, melainkan bagian dari definisi. Domain arcsin adalah [−1, 1] (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ [−1, 1], y = arcsin x jika dan hanya jika sin y = x dan −π/2 ≤ y ≤ π/2. Dengan demikian, arcsin: [−1, 1] → [−π/2, π/2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa y = arcsin x, pastikan terlebih dahulu −1 ≤ x ≤ 1, lalu periksa sin y = x dan −π/2 ≤ y ≤ π/2. Kedua syarat harus terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 1/2, sudut π/6 berada dalam [−π/2, π/2] dan sin(π/6) = 1/2; jadi arcsin(1/2) = π/6. Latihan: Tentukan apakah y = −π/4 memenuhi y = arcsin(−√2/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi ini menetapkan nilai pokok dalam radian dan tidak mencakup seluruh sudut yang sinusnya sama dengan x. Penyelesaian persamaan sinus secara umum dibahas di luar cakupan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman fungsi invers dan rentang sinus terbatas dari Subbab A menjadi prasyarat langsung. Definisi ini mendasari pembahasan notasi pada Subbab C dan evaluasi nilai pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menerima y = 5π/6 sebagai arcsin(1/2) hanya karena sin(5π/6) = 1/2. Periksa syarat −π/2 ≤ y ≤ π/2 sebelum menetapkan nilai arcsin.</p>
  </details>
  <details>
  <summary><h3>C. Notasi arcsin x versus sin⁻¹ x dan pencegahan kerancuan dengan 1/sin x</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan dua notasi yang lazim untuk fungsi invers sinus dari notasi kebalikan perkalian sinus. Penekanan diberikan pada penulisan dan penafsiran agar makna ekspresi tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali arcsin x dan sin⁻¹ x sebagai notasi fungsi invers sinus dalam konteks ini. Pembaca dapat membedakannya dari 1/sin x dan menentukan nilai keduanya pada argumen yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi arcsin x dan sin⁻¹ x sama-sama dapat menyatakan fungsi invers sinus, dengan syarat nilai pokok yang telah ditetapkan. Sebaliknya, 1/sin x adalah kebalikan perkalian sinus, bukan fungsi invers sinus. Misalnya, untuk x = 1/2, arcsin x = π/6, sedangkan 1/sin x = 2. Penulisan arcsin dapat membantu menghindari kerancuan (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ [−1, 1], sin⁻¹ x berarti arcsin x, yaitu sudut y ∈ [−π/2, π/2] dengan sin y = x. Simbol 1/sin x berarti kebalikan nilai sin x dan hanya terdefinisi jika sin x ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca sin⁻¹ x sebagai arcsin x hanya ketika pangkat −1 melekat pada nama fungsi sinus dalam notasi invers. Baca 1/sin x sebagai kebalikan perkalian; hitung nilai sin x terlebih dahulu, lalu ambil kebalikannya jika nilainya tidak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 1/2, sin⁻¹(1/2) = arcsin(1/2) = π/6, sedangkan 1/sin(π/6) = 1/(1/2) = 2. Latihan: Bandingkan arcsin(−1/2) dengan 1/sin(−π/6).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas makna notasi, bukan teknik menghitung seluruh nilai fungsi kebalikan sinus. Notasi sin⁻¹ dapat bergantung pada konteks, sehingga pembaca perlu memeriksa definisi yang digunakan.</p>
  <h4>Keterkaitan</h4>
  <p>Definisi formal pada Subbab B diperlukan untuk memahami notasi invers. Pembedaan ini mempersiapkan pembaca mengevaluasi argumen positif, nol, dan negatif pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menyamakan sin⁻¹(1/2) dengan 1/sin(1/2). Hindari hal itu dengan membedakan argumen fungsi invers dari operasi mengambil kebalikan nilai sinus.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi nilai pokok arcsin x untuk argumen positif, nol, dan negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih evaluasi arcsin untuk argumen dalam domainnya, terutama nilai positif, nol, dan negatif. Nilai jawaban harus memenuhi definisi serta rentang nilai pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengevaluasi arcsin untuk argumen khusus yang nilai sudutnya diketahui. Pembaca dapat memeriksa hasil dengan mengambil sinus sudut tersebut dan memastikan sudut berada pada rentang nilai pokok.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai arcsin x dicari sebagai sudut dalam [−π/2, π/2] yang sinusnya sama dengan x. Contoh nilai khusus meliputi arcsin(1) = π/2, arcsin(0) = 0, dan arcsin(−1) = −π/2. Untuk argumen negatif, nilai pokoknya juga negatif karena sinus bersifat ganjil pada rentang tersebut. Argumen harus selalu berada dalam [−1, 1] (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ [−1, 1], nilai pokok arcsin x adalah y ∈ [−π/2, π/2] yang memenuhi sin y = x. Argumen x positif, nol, atau negatif tidak mengubah syarat domain maupun rentang keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi arcsin x dengan langkah berikut: pastikan −1 ≤ x ≤ 1; cari sudut y yang sinusnya x; pilih y yang memenuhi −π/2 ≤ y ≤ π/2; lalu verifikasi sin y = x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(−1) mencari y pada [−π/2, π/2] dengan sin y = −1. Karena sin(−π/2) = −1, diperoleh arcsin(−1) = −π/2. Latihan: Tentukan arcsin(0) dan arcsin(1).</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh nilai dibatasi pada argumen yang menghasilkan sudut khusus agar definisi nilai pokok tampak jelas. Pendekatan numerik untuk argumen umum tidak menjadi fokus subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi dan pembedaan notasi dari Subbab B dan C. Hasil evaluasi selalu harus sesuai dengan rentang keluaran yang ditegaskan pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah memberi arcsin(−1) nilai 3π/2 karena sinus sudut itu juga −1. Pilih sudut yang berada dalam [−π/2, π/2], bukan sembarang sudut dengan sinus yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Penetapan rentang nilai pokok [−π/2, π/2] sebagai keluaran tunggal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa keluaran arcsin selalu dipilih dari satu interval tetap. Rentang tersebut menjadikan setiap nilai fungsi invers sinus tunggal, meskipun sinus memiliki sudut lain dengan nilai yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan rentang [−π/2, π/2] untuk memilih satu nilai arcsin dari beberapa sudut yang sinusnya sama. Pembaca dapat menolak sudut di luar rentang tersebut sebagai nilai pokok.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk suatu x ∈ [−1, 1], dapat terdapat banyak sudut yang sinusnya sama dengan x. Fungsi arcsin menetapkan hanya sudut y dalam [−π/2, π/2] sebagai keluaran. Karena sinus terbatas satu-ke-satu pada interval itu, keluaran arcsin tunggal. Rentang ini berlaku untuk argumen positif, nol, maupun negatif (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang nilai pokok arcsin adalah [−π/2, π/2]. Untuk setiap x ∈ [−1, 1], terdapat tepat satu y ∈ [−π/2, π/2] sehingga y = arcsin x dan sin y = x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sin α = x untuk beberapa sudut α, pilih hanya sudut yang memenuhi −π/2 ≤ α ≤ π/2. Sudut yang berada di luar interval itu bukan nilai arcsin x, sekalipun sin α = x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(5π/6) = 1/2, tetapi 5π/6 &gt; π/2 sehingga bukan nilai pokok arcsin(1/2). Sudut π/6 berada dalam rentang dan sin(π/6) = 1/2; jadi arcsin(1/2) = π/6. Latihan: Dari π/6 dan 5π/6, tentukan sudut yang menjadi arcsin(1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang ini menjelaskan keluaran nilai pokok, bukan daftar semua solusi persamaan sin y = x. Cabang untuk keperluan kalkulus beserta turunan dan antiturunannya diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman nilai sinus dan definisi formal arcsin menjadi prasyarat untuk menerapkan pemilihan rentang. Subbab ini merangkum ketentuan keluaran yang digunakan dalam seluruh pembahasan fungsi invers sinus pada bab ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menyatakan arcsin(1/2) = 5π/6 karena sinusnya 1/2. Hindari kesalahan dengan selalu membandingkan sudut calon jawaban dengan kedua batas rentang nilai pokok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Grafik dan Sifat Dasar Fungsi y = arcsin x</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi grafik y = arcsin x melalui refleksi, lalu menetapkan domain, rentang, perpotongan sumbu, kemonotonan, simetri, dan perilaku di dekat ujung domain. Pembahasan dibatasi pada sifat fungsi invers sinus bernilai pokok dan penalaran aljabar serta geometri; pemilihan cabang untuk kalkulus, turunan, dan antiturunan tidak dibahas.</p>
  <details>
  <summary><h3>A. Konstruksi titik kunci (−1, −π/2), (0, 0), dan (1, π/2) melalui refleksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun grafik y = arcsin x dengan mencerminkan bagian grafik y = sin θ yang dibatasi pada interval sudut pokok. Perhatian diarahkan pada pasangan titik yang menghasilkan tiga titik kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan hubungan refleksi antara grafik sinus terbatas dan grafik inversnya. Pembaca dapat menentukan tiga titik kunci arcsin x secara eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi sinus dibatasi pada −π/2 ≤ θ ≤ π/2 agar memiliki invers berupa fungsi. Refleksi terhadap garis y = x menukar koordinat setiap titik, yakni (θ, sin θ) menjadi (sin θ, θ). Karena sin(−π/2) = −1, sin 0 = 0, dan sin(π/2) = 1, titik kunci grafik inversnya adalah (−1, −π/2), (0, 0), dan (1, π/2) (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada interval sudut pokok I = [−π/2, π/2], fungsi sin θ memiliki invers yang dinotasikan arcsin x. Jika sin θ = x untuk θ ∈ I, maka arcsin x = θ; grafik fungsi invers ini merupakan refleksi grafik y = sin θ pada I terhadap garis y = x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tukar koordinat dengan aturan (a, b) → (b, a). Terapkan pada (−π/2, −1), (0, 0), dan (π/2, 1), sehingga diperoleh (−1, −π/2), (0, 0), dan (1, π/2). Dalam desimal, π/2 ≈ 1,5708.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (π/6, 1/2) pada y = sin θ, dengan −π/2 ≤ θ ≤ π/2, direfleksikan menjadi (1/2, π/6) pada y = arcsin x; nilai koordinat sudutnya π/6 ≈ 0,5236. Latihan: Tentukan titik hasil refleksi dari (−π/6, −1/2) dan nyatakan koordinat sudutnya dalam radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi ini menggunakan hanya bagian grafik sinus pada interval sudut pokok, bukan seluruh grafik sinus yang periodik. Pemilihan cabang utama untuk keperluan kalkulus beserta turunan dan antiturunannya menjadi cakupan Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman refleksi dan nilai sinus pada sudut istimewa menjadi prasyarat untuk membaca grafik invers. Titik hasil refleksi pada subbab ini digunakan untuk menetapkan domain, rentang, dan perpotongan sumbu pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah mempertahankan urutan koordinat titik sinus, padahal refleksi terhadap y = x menukar koordinat. Periksa hasil dengan memastikan titik (1, π/2) memenuhi sin(π/2) = 1.</p>
  </details>
  <details>
  <summary><h3>B. Domain [−1, 1], rentang [−π/2, π/2], dan perpotongan sumbu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan masukan dan keluaran yang diperbolehkan untuk arcsin x serta titik potong grafik dengan kedua sumbu. Hubungan antara domain dan rentang dijelaskan melalui pertukaran koordinat pada refleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan domain dan rentang arcsin x menggunakan notasi interval. Pembaca dapat menentukan perpotongan grafik dengan sumbu x dan sumbu y.</p>
  <h4>Poin bahasan</h4>
  <p>Karena nilai sin θ pada −π/2 ≤ θ ≤ π/2 mencakup semua nilai dari −1 sampai 1, domain arcsin x adalah [−1, 1]. Sudut keluaran invers berada pada [−π/2, π/2], sehingga interval tersebut merupakan rentangnya. Persamaan arcsin x = 0 berlaku tepat ketika x = 0; dengan demikian grafik memotong kedua sumbu di (0, 0) (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain adalah himpunan masukan x yang menghasilkan nilai fungsi, sedangkan rentang adalah himpunan nilai y yang dihasilkan. Untuk y = arcsin x, domainnya [−1, 1] = {x ∈ ℝ | −1 ≤ x ≤ 1} dan rentangnya [−π/2, π/2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat masukan: −1 ≤ x ≤ 1. Nilai keluaran: −π/2 ≤ arcsin x ≤ π/2. Perpotongan sumbu x diperoleh dari arcsin x = 0, sehingga x = 0; perpotongan sumbu y diperoleh dengan memasukkan x = 0, sehingga y = arcsin 0 = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 1/2, masukan memenuhi −1 ≤ 1/2 ≤ 1 dan arcsin(1/2) = π/6 ≈ 0,5236, yang berada dalam rentang [−1,5708, 1,5708]. Perpotongan sumbu tetap (0, 0). Latihan: Periksa apakah x = −1,2 termasuk domain arcsin x; berikan alasan berdasarkan batas domain.</p>
  <h4>Batas Cakupan</h4>
  <p>Domain dan rentang dinyatakan untuk fungsi invers sinus bernilai pokok, bukan untuk semua kemungkinan sudut yang memenuhi persamaan sinus. Analisis turunan atau perubahan lokal fungsi tidak termasuk dalam subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai sinus pada interval −π/2 ≤ θ ≤ π/2 dan notasi interval menjadi prasyarat untuk menentukan domain serta rentang. Sifat naik pada subbab C menjelaskan keterurutan nilai fungsi di seluruh domain tersebut.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menukar domain [−1, 1] dengan rentang [−π/2, π/2]; refleksi memang menukar kedua koordinat, tetapi nilai x dan y tetap memiliki peran berbeda. Untuk memeriksa perpotongan sumbu, substitusikan x = 0 dan gunakan arcsin 0 = 0.</p>
  </details>
  <details>
  <summary><h3>C. Kemonotonan naik murni pada seluruh domain [−1, 1]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa nilai arcsin x bertambah secara ketat ketika x bertambah pada seluruh domainnya. Argumen kemonotonan menggunakan sifat sinus pada interval sudut pokok, tanpa kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan definisi kemonotonan naik murni untuk arcsin x. Pembaca dapat menggunakan sifat tersebut untuk membandingkan nilai fungsi pada dua masukan berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Pada interval −π/2 ≤ θ ≤ π/2, sinus naik secara ketat: jika θ₁ kurang dari θ₂, maka sin θ₁ kurang dari sin θ₂. Karena arcsin merupakan invers dari sinus pada interval itu, urutan nilai masukan dipertahankan oleh fungsi inversnya. Jadi, untuk setiap x₁, x₂ ∈ [−1, 1] dengan x₁ kurang dari x₂, berlaku arcsin x₁ kurang dari arcsin x₂ (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f naik murni pada himpunan D jika untuk setiap a, b ∈ D, a &lt; b mengakibatkan f(a) &lt; f(b). Untuk f(x) = arcsin x, himpunan D yang dimaksud adalah [−1, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika −1 ≤ x₁ &lt; x₂ ≤ 1, maka arcsin x₁ &lt; arcsin x₂. Untuk memeriksa contoh, hitung nilai invers pada kedua masukan atau gunakan sudut istimewa, lalu bandingkan hasilnya dengan urutan yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: −1/2 &lt; 1/2, sehingga arcsin(−1/2) = −π/6 ≈ −0,5236 &lt; arcsin(1/2) = π/6 ≈ 0,5236. Latihan: Urutkan arcsin(−1), arcsin(0), dan arcsin(1) dari nilai terkecil ke terbesar, lalu tuliskan nilainya dalam radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Kemonotonan dibahas pada seluruh domain tertutup [−1, 1], termasuk kedua ujungnya, dan dibuktikan melalui sifat invers sinus pada interval sudut pokok. Laju perubahan fungsi atau pembuktian menggunakan turunan tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Pengetahuan bahwa sinus naik secara ketat pada interval sudut pokok diperlukan untuk memahami kemonotonan fungsi invers. Sifat ini mendukung pembacaan simetri pada subbab D tanpa mengubah urutan masukan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang perlu dihindari ialah menyimpulkan fungsi tidak naik murni karena domainnya memiliki ujung. Bandingkan dua masukan berbeda dalam domain; misalnya arcsin(−1) = −π/2 &lt; arcsin(1) = π/2.</p>
  </details>
  <details>
  <summary><h3>D. Sifat ganjil arcsin(−x) = −arcsin x dan simetri terhadap titik asal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan sifat ganjil arcsin x dari sifat ganjil fungsi sinus pada interval sudut pokok. Sifat tersebut diterjemahkan menjadi simetri grafik terhadap titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa arcsin(−x) = −arcsin x untuk setiap x dalam domain. Pembaca dapat menggunakan sifat itu untuk memperoleh nilai pada masukan negatif dari nilai pada masukan positif.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi sinus bersifat ganjil, yakni sin(−θ) = −sin θ. Jika θ = arcsin x, maka sin θ = x dan sin(−θ) = −x; karena −θ tetap berada dalam interval sudut pokok, diperoleh arcsin(−x) = −θ = −arcsin x. Akibatnya, setiap titik (x, arcsin x) pada grafik memiliki pasangan (−x, −arcsin x), sehingga grafik simetris terhadap titik asal (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f disebut ganjil pada domain yang simetris terhadap 0 jika f(−x) = −f(x) untuk setiap x dalam domain. Fungsi arcsin x ganjil pada [−1, 1], dan simetri terhadap titik asal berarti rotasi setengah putaran memetakan grafik ke dirinya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap x ∈ [−1, 1], arcsin(−x) = −arcsin x. Prosedur: tentukan nilai arcsin x untuk x ≥ 0, ubah tanda masukan menjadi −x, lalu ubah tanda hasilnya tanpa mengubah besar nilai sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(−1/2) = −arcsin(1/2) = −π/6 ≈ −0,5236. Latihan: Gunakan sifat ganjil untuk menentukan arcsin(−√2/2) dalam radian dan membulatkan nilainya ke empat angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat ganjil ini berlaku untuk masukan x dan −x yang keduanya berada dalam domain [−1, 1]. Pembahasan simetri hanya menyangkut grafik fungsi bernilai pokok dan tidak memperluasnya ke cabang invers lain.</p>
  <h4>Keterkaitan</h4>
  <p>Sifat ganjil sinus dan penetapan interval sudut pokok menjadi dasar pembuktian. Subbab ini menggabungkan refleksi titik kunci dan kemonotonan untuk membantu membaca bentuk grafik secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap arcsin(−x) = arcsin x; tanda negatif pada masukan menghasilkan nilai keluaran dengan tanda berlawanan. Pastikan pula x berada di [−1, 1] sebelum menerapkan sifat tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan global, ketiadaan asimptot, dan bentuk kemiringan ujung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan keterbatasan nilai fungsi, alasan grafik tidak memiliki asimtot, serta perilaku grafik saat mendekati ujung domain. Bentuk kemiringan ujung dijelaskan secara geometris dan numerik tanpa menggunakan kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan batas global nilai arcsin x dan menjelaskan mengapa tidak ada asimtot. Pembaca dapat membandingkan kemiringan ruas garis dekat ujung domain menggunakan nilai pendekatan yang dibulatkan ke empat angka desimal.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk semua x ∈ [−1, 1], berlaku −π/2 ≤ arcsin x ≤ π/2, sehingga nilai fungsi terbatas secara global. Grafik tidak mempunyai asimtot vertikal karena nilai fungsi tetap terbatas saat x mendekati −1 atau 1; grafik juga tidak mempunyai asimtot horizontal karena domainnya tidak memanjang menuju tak hingga. Di dekat ujung domain, grafik tampak makin tegak; sebagai ilustrasi, kemiringan ruas garis dari (0,99, arcsin 0,99) ke (1, π/2) sekitar 14,1539 (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbatasan global berarti terdapat bilangan tetap M sehingga |f(x)| ≤ M untuk semua x dalam domain; untuk arcsin x, M = π/2. Asimtot adalah garis yang didekati grafik pada perilaku yang relevan. Kemiringan ruas garis melalui dua titik berbeda (x₁, y₁) dan (x₂, y₂) adalah (y₂ − y₁)/(x₂ − x₁).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas nilai: −π/2 ≤ arcsin x ≤ π/2 untuk −1 ≤ x ≤ 1. Untuk membandingkan kemiringan dekat ujung kanan, gunakan m = [arcsin(1) − arcsin(0,99)]/(1 − 0,99); arcsin(1) = π/2 ≈ 1,5708 dan arcsin(0,99) ≈ 1,4293, sehingga m ≈ 14,1539 dengan nilai tak dibulatkan pada pembagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih keluaran antara x = 0,99 dan x = 1 adalah 1,5707963 − 1,4292569 ≈ 0,1415395; selisih masukan 0,01, sehingga kemiringan ruas garisnya ≈ 14,1539. Latihan: Dengan arcsin(0,8) ≈ 0,9273 dan arcsin(1) ≈ 1,5708, hitung kemiringan ruas garis antara x = 0,8 dan x = 1, lalu bulatkan ke empat angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Deskripsi kemiringan ujung di sini bersifat geometris dan menggunakan kemiringan ruas garis antara titik-titik, bukan turunan atau nilai kemiringan garis singgung. Teknik kalkulus untuk menganalisis kemiringan ujung diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Batas keluaran menggunakan rentang yang telah ditetapkan pada subbab B, sedangkan kemonotonan pada subbab C membantu menjelaskan bentuk grafik mendekati ujung domain. Pengamatan ini melengkapi uraian grafik tanpa memperkenalkan perangkat kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan adanya asimtot vertikal hanya karena grafik tampak semakin tegak; asimtot vertikal memerlukan perilaku nilai fungsi yang tak terbatas, sedangkan |arcsin x| ≤ π/2. Bedakan pula kemiringan ruas garis berhingga dari kemiringan garis singgung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Definisi dan Nilai Pokok Fungsi Invers Cosinus (arccos / cos⁻¹)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pengertian arccos melalui pembatasan domain cosinus, definisi nilai pokok, evaluasi argumen, perbandingan tanda, dan penentuan sudut dari koordinat absis. Pembahasan berfokus pada fungsi invers trigonometri sebagai fungsi bernilai tunggal dengan keluaran pada [0, π]. Pemilihan cabang untuk keperluan kalkulus, termasuk turunan dan antiturunan, berada di luar cakupan dan dibahas dalam Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Pembatasan domain cosinus pada [0, π] dan alasan pemilihan kuadran I–II</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa cosinus dibatasi pada interval [0, π] agar memiliki invers sebagai fungsi. Interval tersebut mencakup sudut di kuadran I dan II serta menghasilkan seluruh nilai cosinus pada [−1, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan hubungan pembatasan domain dengan sifat satu-ke-satu cosinus. Pembaca juga dapat menentukan kuadran yang memuat sudut nilai pokok berdasarkan tanda absisnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pada seluruh bilangan real, cosinus berulang sehingga tidak satu-ke-satu dan tidak memiliki invers yang bernilai tunggal tanpa pembatasan. Pada [0, π], cosinus menurun dari 1 ke −1 dan setiap nilai dalam [−1, 1] muncul tepat satu kali (Lial dkk., 2021). Sudut di [0, π/2] berada di kuadran I, sedangkan sudut di [π/2, π] berada di kuadran II. Karena absis pada lingkaran satuan sama dengan cosinus, absis positif mengarah ke kuadran I dan absis negatif ke kuadran II.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembatasan cosinus yang digunakan untuk mendefinisikan arccos adalah fungsi cosinus dengan domain [0, π] dan kodomain [−1, 1]. Pada interval ini, setiap x ∈ [−1, 1] berpasangan dengan tepat satu sudut θ ∈ [0, π] sehingga cos θ = x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>cos|[0,π] : [0, π] → [−1, 1]. Nilai ujungnya adalah cos 0 = 1 dan cos π = −1; nilai tengahnya cos(π/2) = 0. Untuk x &gt; 0, sudut nilai pokok berada di [0, π/2); untuk x = 0 sudutnya π/2; untuk x &lt; 0 sudutnya berada di (π/2, π].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = −1/2, absis negatif menempatkan sudut nilai pokok di kuadran II. Karena cos(2π/3) = −1/2 dan 2π/3 berada dalam [0, π], diperoleh arccos(−1/2) = 2π/3 ≈ 2,0944 radian. Latihan: Tentukan kuadran dan nilai arccos(1/2) dalam radian, lalu bulatkan ke empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatasan ini membahas alasan penetapan cabang nilai pokok, bukan seluruh solusi persamaan cos θ = x. Pemilihan cabang untuk keperluan kalkulus diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman lingkaran satuan, kuadran, dan nilai cosinus sudut istimewa. Pembatasan pada subbab ini menjadi dasar definisi formal arccos pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap cosinus satu-ke-satu pada seluruh ℝ karena mengetahui satu nilai sudut yang sesuai. Hindari kekeliruan dengan memastikan sudut yang dipilih berada pada [0, π].</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal y = arccos x ⇔ cos y = x dengan 0 ≤ y ≤ π</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan arccos sebagai fungsi yang mengembalikan satu-satunya sudut pada [0, π] yang cosinusnya sama dengan argumen. Notasi invers dibedakan dari pangkat negatif cosinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan definisi arccos beserta domain dan jangkauannya secara tepat. Pembaca dapat memeriksa apakah suatu pasangan argumen dan keluaran memenuhi definisi tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk x ∈ [−1, 1], arccos x adalah sudut y ∈ [0, π] yang memenuhi cos y = x. Dengan demikian, domain arccos adalah [−1, 1] dan jangkauannya [0, π] (Stewart dkk., 2016). Simbol cos⁻¹ x menyatakan fungsi invers cosinus, bukan 1/cos x. Keunikan keluaran dijamin oleh pembatasan domain cosinus pada subbab sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap x ∈ [−1, 1], y = arccos x jika dan hanya jika cos y = x dan 0 ≤ y ≤ π. Domain arccos adalah [−1, 1], sedangkan jangkauannya adalah [0, π].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>y = arccos x ⇔ cos y = x dan 0 ≤ y ≤ π, dengan x ∈ [−1, 1]. Prosedur: periksa bahwa x berada di [−1, 1], cari sudut y yang cosinusnya x, lalu pilih satu-satunya sudut y pada [0, π].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 0, cari y ∈ [0, π] dengan cos y = 0. Sudut yang memenuhi adalah y = π/2, sehingga arccos 0 = π/2 ≈ 1,5708 radian. Latihan: Tentukan arccos(−√2/2) dalam radian dan bulatkan ke empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi ini hanya berlaku untuk argumen real x ∈ [−1, 1] dan keluaran nilai pokok pada [0, π]. Identitas yang melibatkan turunan atau antiturunan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang sudut pada interval [0, π] diperlukan untuk menerapkan definisi secara benar. Definisi ini digunakan pada Subbab C untuk mengevaluasi argumen positif, nol, dan negatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menafsirkan cos⁻¹ x sebagai 1/cos x. Bedakan notasi invers dengan resiprokal: arccos x menghasilkan sudut, sedangkan 1/cos x menghasilkan nilai secan.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi nilai pokok arccos x untuk argumen positif, nol, dan negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih evaluasi arccos dengan memanfaatkan sudut istimewa dan rentang nilai pokok. Tanda argumen membantu menentukan sisi interval [0, π] tempat sudut keluaran berada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan nilai arccos untuk argumen positif, nol, dan negatif yang berasal dari nilai cosinus sudut istimewa. Pembaca dapat menyatakan hasil dalam radian dan membulatkan pendekatan desimal dengan benar.</p>
  <h4>Poin bahasan</h4>
  <p>Jika 0 kurang dari x ≤ 1, nilai arccos x berada pada [0, π/2); jika x = 0, nilainya π/2; dan jika −1 ≤ x kurang dari 0, nilainya berada pada (π/2, π]. Nilai batasnya adalah arccos 1 = 0 dan arccos(−1) = π. Evaluasi dilakukan dengan mencari sudut dalam rentang nilai pokok, bukan dengan memilih sembarang sudut yang kosinusnya sesuai (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi arccos x adalah penentuan sudut y ∈ [0, π] yang memenuhi cos y = x, untuk x ∈ [−1, 1]. Tanda x membatasi letak y di dalam rentang nilai pokok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x ∈ (0, 1], 0 ≤ arccos x &lt; π/2. Untuk x = 0, arccos x = π/2. Untuk x ∈ [−1, 0), π/2 &lt; arccos x ≤ π. Gunakan pasangan nilai sudut istimewa, misalnya cos(π/3) = 1/2 dan cos(2π/3) = −1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena cos(π/3) = 1/2 dan π/3 berada di [0, π], arccos(1/2) = π/3 ≈ 1,0472 radian. Untuk argumen negatif, cos(2π/3) = −1/2 sehingga arccos(−1/2) = 2π/3 ≈ 2,0944 radian. Latihan: Tentukan arccos(−√3/2) dalam radian dan bulatkan ke empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh evaluasi dibatasi pada argumen dalam [−1, 1] dan nilai sudut pokok. Penyelesaian umum persamaan trigonometri dengan semua sudut koterminal tidak termasuk fokus subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan definisi pada Subbab B dan penempatan kuadran dari Subbab A. Hasilnya menjadi landasan untuk membandingkan tanda keluaran arccos dan arcsin pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memberi arccos(−1/2) nilai 4π/3 karena cosinusnya juga −1/2. Periksa syarat 0 ≤ y ≤ π sebelum menerima suatu sudut sebagai nilai pokok.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan tanda keluaran arccos(−x) dengan arcsin(−x)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan letak dan tanda keluaran arccos(−x) dengan arcsin(−x) ketika 0 &lt; x ≤ 1. Perbandingan menegaskan bahwa kedua fungsi memiliki rentang nilai pokok yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan tanda arccos(−x) dan arcsin(−x) untuk 0 &lt; x ≤ 1. Pembaca dapat menjelaskan perbedaan tanda kedua hasil dengan menggunakan rentang nilai pokok masing-masing fungsi.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk 0 kurang dari x ≤ 1, argumen −x pada arccos berada dalam domainnya dan arccos(−x) berada di (π/2, π], sehingga keluarannya positif. Sebaliknya, arcsin memiliki nilai pokok pada [−π/2, π/2], sehingga arcsin(−x) berada di [−π/2, 0) dan bernilai negatif (Young, 2020). Perbedaan ini berasal dari rentang nilai pokok yang berbeda, bukan dari perubahan tanda argumen saja. Pada x = 0, kedua keluaran sama-sama nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; x ≤ 1, arccos(−x) adalah sudut y ∈ (π/2, π] dengan cos y = −x, sedangkan arcsin(−x) adalah sudut z ∈ [−π/2, 0) dengan sin z = −x. Tanda keluaran ditentukan oleh rentang nilai pokok masing-masing fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 0 &lt; x ≤ 1: arccos(−x) &gt; 0 dan arcsin(−x) &lt; 0. Untuk x = 0: arccos(0) = arcsin(0) = 0. Sebagai hubungan sudut, arccos(−x) = π/2 + arcsin x untuk 0 ≤ x ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil x = 1/2. Karena cos(2π/3) = −1/2, arccos(−1/2) = 2π/3 ≈ 2,0944 radian. Karena sin(−π/6) = −1/2, arcsin(−1/2) = −π/6 ≈ −0,5236 radian; hasil pertama positif dan hasil kedua negatif. Latihan: Untuk x = √2/2, tentukan tanda dan nilai arccos(−x) serta arcsin(−x), lalu bulatkan ke empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan tanda ini dibatasi pada x ∈ [0, 1], agar argumen −x berada dalam domain kedua fungsi. Pembahasan tidak mencakup turunan atau antiturunan fungsi-fungsi tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi arccos dan evaluasi nilai pokok dari Subbab B dan C, serta pengetahuan tentang rentang nilai pokok arcsin. Pemahaman tanda ini diterapkan pada pembacaan koordinat absis di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap arccos(−x) negatif karena argumennya negatif. Periksa rentang keluaran arccos, yaitu [0, π], sebelum menentukan tanda.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan penentuan sudut dari koordinat absis titik terminal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan arccos dengan absis titik terminal pada lingkaran satuan. Koordinat absis menentukan nilai cosinus, sedangkan rentang nilai pokok menentukan sudut yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan sudut nilai pokok dari absis titik terminal pada lingkaran satuan. Pembaca dapat menggunakan tanda absis untuk memilih kuadran dan mengecek hasilnya terhadap rentang [0, π].</p>
  <h4>Poin bahasan</h4>
  <p>Pada lingkaran satuan, titik terminal sudut θ memiliki koordinat (cos θ, sin θ), sehingga absisnya adalah cos θ. Jika absisnya x, maka sudut nilai pokok pada [0, π] adalah arccos x (Lial dkk., 2021). Untuk absis positif, sudut berada di kuadran I atau pada sudut 0; untuk absis negatif, sudut berada di kuadran II atau pada sudut π. Absis nol menghasilkan sudut π/2 pada rentang nilai pokok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk titik terminal pada lingkaran satuan dengan koordinat (x, y), berlaku x = cos θ. Jika θ dipilih pada [0, π], maka θ = arccos x, dengan x ∈ [−1, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada lingkaran satuan: x² + y² = 1 dan x = cos θ. Prosedur: baca absis x, hitung θ = arccos x, lalu pastikan 0 ≤ θ ≤ π. Tanda x positif menunjukkan kuadran I atau sudut 0, x = 0 menunjukkan π/2, dan x negatif menunjukkan kuadran II atau sudut π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik terminal pada lingkaran satuan memiliki koordinat (−√3/2, 1/2). Absisnya −√3/2, sehingga sudut nilai pokoknya θ = arccos(−√3/2) = 5π/6 ≈ 2,6180 radian; titik berada di kuadran II. Latihan: Titik terminal memiliki koordinat (1/2, √3/2). Tentukan sudut nilai pokoknya dalam radian dan bulatkan ke empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan absis dibatasi pada titik di lingkaran satuan dan penentuan sudut pada rentang [0, π]. Penentuan sudut di luar rentang nilai pokok atau pembahasan kalkulus diserahkan ke bagian lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi arccos pada Subbab B dan penentuan kuadran pada Subbab A. Hubungan koordinat dan nilai pokok ini merangkum penerapan materi Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memakai ordinat sebagai argumen arccos, padahal absis titik terminal menyatakan cosinus sudut. Hindari kekeliruan dengan menuliskan koordinat sebagai (cos θ, sin θ) sebelum menentukan sudut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Grafik dan Sifat Dasar Fungsi y = arccos x</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji grafik y = arccos x melalui konstruksi dari fungsi kosinus pada interval nilai pokok [0, π], kemudian membahas domain, rentang, titik potong, kemonotonan, simetri, dan perbandingannya dengan y = arcsin x. Pembahasan berfokus pada sifat fungsi dan penalaran aljabar-geometri tanpa turunan maupun integral; pemilihan cabang untuk keperluan kalkulus dibahas dalam Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Konstruksi titik kunci (−1, π), (0, π/2), dan (1, 0) melalui refleksi y = x</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun grafik arccos sebagai refleksi grafik kosinus yang dibatasi pada [0, π]. Perhatian diberikan pada korespondensi koordinat titik dan nilai sudut istimewa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan mengapa grafik arccos merupakan refleksi grafik kosinus terbatas terhadap y = x. Mahasiswa mampu menentukan dan memeriksa tiga titik kunci (−1, π), (0, π/2), dan (1, 0).</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi kosinus dibatasi pada interval [0, π] agar bersifat satu-satu dan memiliki invers. Refleksi terhadap garis y = x menukar koordinat setiap titik grafik, sehingga titik (0, 1), (π/2, 0), dan (π, −1) pada grafik kosinus terbatas menghasilkan titik (1, 0), (0, π/2), dan (−1, π) pada grafik invers setelah dipasangkan sesuai koordinat (x, y). Secara langsung, cos π = −1, cos(π/2) = 0, dan cos 0 = 1, sehingga titik arccos yang benar ialah (−1, π), (0, π/2), dan (1, 0) (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi arccos adalah invers fungsi cosinus yang dibatasi pada [0, π]. Untuk x ∈ [−1, 1], arccos x = θ berarti θ ∈ [0, π] dan cos θ = x; grafiknya terdiri atas pasangan (x, θ) yang diperoleh dengan menukar koordinat titik grafik cosinus terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika (θ, cos θ) berada pada grafik y = cos θ untuk θ ∈ [0, π], maka titik refleksinya pada y = arccos x adalah (cos θ, θ). Substitusi θ = π, π/2, 0 berturut-turut memberi (−1, π), (0, π/2), (1, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk θ = 2π/3, cos θ = −1/2. Titik (2π/3, −1/2) pada grafik kosinus terbatas direfleksikan menjadi (−1/2, 2π/3) pada grafik arccos, sehingga arccos(−1/2) = 2π/3 ≈ 2,0944 radian. Latihan: Tentukan titik pada grafik arccos yang berasal dari θ = π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai refleksi dan nilai kosinus pada interval [0, π], tanpa turunan atau integral. Pemilihan cabang utama untuk penerapan kalkulus diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman koordinat titik, refleksi terhadap y = x, dan nilai kosinus sudut istimewa. Titik hasil konstruksi menjadi dasar pembacaan domain, rentang, dan titik potong pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menukar koordinat secara tidak konsisten atau menulis titik (−1, π) sebagai (π, −1). Hindari kekeliruan dengan memastikan koordinat pertama adalah masukan arccos dan koordinat kedua adalah sudut hasilnya.</p>
  </details>
  <details>
  <summary><h3>B. Domain [−1, 1], rentang [0, π], dan titik potong sumbu koordinat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan himpunan masukan dan keluaran arccos serta menentukan titik potong grafik dengan kedua sumbu koordinat. Nilai batas dan titik kunci digunakan untuk memeriksa konsistensi grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyatakan domain [−1, 1] dan rentang [0, π] dengan notasi himpunan. Mahasiswa mampu menentukan titik potong sumbu x dan sumbu y beserta alasan berdasarkan definisi arccos.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai fungsi kosinus selalu berada dalam [−1, 1], sehingga hanya bilangan dalam interval itu yang menjadi masukan arccos. Karena nilai pokok arccos berada dalam [0, π], rentang grafiknya adalah [0, π]. Titik potong sumbu x diperoleh dari arccos x = 0, sedangkan titik potong sumbu y diperoleh dengan menetapkan x = 0; hasilnya masing-masing (1, 0) dan (0, π/2) (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain arccos adalah himpunan semua x ∈ ℝ yang memenuhi −1 ≤ x ≤ 1, yaitu [−1, 1]. Rentangnya adalah himpunan semua y ∈ ℝ yang memenuhi 0 ≤ y ≤ π, yaitu [0, π]. Titik potong sumbu x memiliki y = 0, sedangkan titik potong sumbu y memiliki x = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Domain: D = {x ∈ ℝ | −1 ≤ x ≤ 1} = [−1, 1]. Rentang: R = {y ∈ ℝ | 0 ≤ y ≤ π} = [0, π]. Titik potong sumbu x: arccos x = 0 ⇔ x = cos 0 = 1, jadi (1, 0). Titik potong sumbu y: x = 0 ⇒ y = arccos 0 = π/2, jadi (0, π/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = −1/2, masukan memenuhi −1 ≤ −1/2 ≤ 1 dan arccos(−1/2) = 2π/3 ≈ 2,0944 radian, yang berada dalam [0, π]. Titik ini berada pada grafik, tetapi bukan titik potong sumbu; titik potongnya adalah (1, 0) dan (0, π/2). Latihan: Tentukan apakah x = 1,2 termasuk domain arccos dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Domain dan rentang diturunkan dari kosinus serta pembatasan nilai pokok, bukan dari analisis kalkulus. Subbab ini tidak membahas perilaku fungsi di luar domain karena arccos x tidak bernilai real untuk x &lt; −1 atau x &gt; 1.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah definisi fungsi invers dan rentang kosinus. Domain serta rentang yang telah ditetapkan menjadi himpunan tempat sifat kemonotonan pada Subbab C diperiksa.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap domain arccos sebagai [0, π], padahal interval itu merupakan rentangnya. Periksa peran variabel: x adalah masukan pada [−1, 1], sedangkan arccos x adalah sudut pada [0, π].</p>
  </details>
  <details>
  <summary><h3>C. Kemonotonan turun murni pada seluruh domain [−1, 1]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa arccos menurun secara murni pada seluruh domainnya dengan memanfaatkan sifat kosinus pada interval nilai pokok. Penalaran disampaikan melalui urutan masukan dan keluaran, bukan melalui turunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa jika −1 ≤ x₁ &lt; x₂ ≤ 1, maka arccos x₁ &gt; arccos x₂. Mahasiswa mampu menggunakan sifat tersebut untuk membandingkan nilai fungsi pada dua masukan dalam domain.</p>
  <h4>Poin bahasan</h4>
  <p>Pada [0, π], fungsi kosinus menurun secara murni: jika θ₁ kurang dari θ₂, maka cos θ₁ lebih dari cos θ₂. Ambil −1 ≤ x₁ kurang dari x₂ ≤ 1 dan tetapkan θ₁ = arccos x₂ serta θ₂ = arccos x₁; karena kosinus menurun dan cos θ₁ = x₂ lebih dari x₁ = cos θ₂, diperoleh θ₁ kurang dari θ₂. Dengan demikian, arccos x₁ lebih dari arccos x₂, sehingga arccos menurun secara murni pada seluruh domainnya (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f menurun secara murni pada interval I apabila untuk setiap u, v ∈ I, u &lt; v mengakibatkan f(u) &gt; f(v). Untuk arccos, interval tersebut adalah I = [−1, 1] dan f(x) = arccos x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap x₁, x₂ ∈ [−1, 1], jika x₁ &lt; x₂, maka arccos x₁ &gt; arccos x₂. Prosedur: tetapkan θ₁ = arccos x₁ dan θ₂ = arccos x₂; gunakan cos θ₁ = x₁ &lt; x₂ = cos θ₂ serta sifat kosinus menurun pada [0, π] untuk menyimpulkan θ₁ &gt; θ₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena −1/2 &lt; 1/2, sifat menurun memberi arccos(−1/2) &gt; arccos(1/2). Nilainya adalah 2π/3 ≈ 2,0944 radian dan π/3 ≈ 1,0472 radian, sehingga pertidaksamaan benar. Latihan: Bandingkan arccos(−√2/2) dan arccos(√2/2) tanpa menggunakan kalkulator.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti menggunakan sifat kosinus pada [0, π] dan tidak menggunakan turunan. Kemonotonan pada cabang lain atau penerapannya dalam kalkulus berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah sifat kosinus menurun pada [0, π] dan definisi arccos sebagai invers. Kemonotonan ini membantu memahami bentuk grafik sebelum sifat simetri pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan arccos meningkat karena kosinus memiliki grafik yang berosilasi pada ℝ. Kesimpulan itu mengabaikan pembatasan kosinus pada [0, π], tempat fungsi tersebut menurun dan mempunyai invers.</p>
  </details>
  <details>
  <summary><h3>D. Bukti sifat bukan genap-ganjil serta simetri titik arccos(−x) = π − arccos x</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji paritas arccos dan membuktikan hubungan antara nilai fungsi pada masukan yang berlawanan tanda. Hubungan tersebut ditafsirkan sebagai simetri titik terhadap titik tengah (0, π/2), bukan sebagai simetri terhadap sumbu atau titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menunjukkan dengan contoh bahwa arccos bukan fungsi genap dan bukan fungsi ganjil. Mahasiswa mampu membuktikan arccos(−x) = π − arccos x untuk setiap x ∈ [−1, 1] dan mengenali simetri titik grafiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi genap harus memenuhi f(−x) = f(x), sedangkan fungsi ganjil harus memenuhi f(−x) = −f(x). Untuk arccos, arccos(0) = π/2 ≠ 0 = −arccos(0), sehingga fungsi ini bukan ganjil; selain itu, arccos(1) = 0 sedangkan arccos(−1) = π, sehingga fungsi ini bukan genap. Jika θ = arccos x, maka cos(π − θ) = −cos θ = −x dan π − θ ∈ [0, π], sehingga arccos(−x) = π − arccos x (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f pada domain yang simetris terhadap 0 disebut genap jika f(−x) = f(x) dan ganjil jika f(−x) = −f(x) untuk setiap x dalam domain. Untuk arccos, identitas simetrinya adalah arccos(−x) = π − arccos x bagi setiap x ∈ [−1, 1]; pasangan titik (x, y) dan (−x, π − y) berpusat pada (0, π/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan θ = arccos x, sehingga cos θ = x dan 0 ≤ θ ≤ π. Karena cos(π − θ) = −cos θ = −x serta π − θ ∈ [0, π], menurut keunikan nilai pokok arccos(−x) = π − θ = π − arccos x. Uji paritas: arccos(0) = π/2 ≠ 0 dan arccos(−1) = π ≠ arccos(1) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 1/2, arccos(1/2) = π/3 ≈ 1,0472 radian dan arccos(−1/2) = 2π/3 ≈ 2,0944 radian; jumlahnya π, sesuai identitas. Latihan: Gunakan identitas untuk menentukan arccos(−√3/2) jika arccos(√3/2) = π/6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada paritas dan simetri grafik arccos di domain realnya. Identitas ini tidak menyatakan bahwa arccos merupakan fungsi genap atau ganjil dan tidak melibatkan kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah definisi fungsi genap dan ganjil serta identitas cos(π − θ) = −cos θ. Simetri titik yang diperoleh dapat dibandingkan dengan hubungan antara grafik arccos dan arcsin pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan identitas arccos(−x) = π − arccos x dengan sifat genap. Periksa bahwa ruas kanan tidak sama dengan arccos x secara umum; identitas tersebut justru memasangkan nilai fungsi yang jumlahnya π.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan posisi relatif grafik y = arcsin x dan y = arccos x</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kedua grafik pada domain bersama [−1, 1] melalui jumlah nilai fungsi dan titik perpotongannya. Posisi relatif grafik ditentukan dengan membandingkan masukan terhadap √2/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menggunakan identitas arcsin x + arccos x = π/2 pada [−1, 1]. Mahasiswa mampu menentukan titik potong kedua grafik dan menyatakan grafik mana yang lebih tinggi pada setiap bagian domain.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk x ∈ [−1, 1], jika θ = arcsin x, maka θ ∈ [−π/2, π/2] dan cos(π/2 − θ) = sin θ = x; nilai π/2 − θ berada pada [0, π], sehingga arccos x = π/2 − arcsin x. Kedua grafik berpotongan ketika arcsin x = arccos x, yang mengharuskan masing-masing bernilai π/4 dan x = sin(π/4) = √2/2. Karena arcsin meningkat pada [−1, 1], untuk x kurang dari √2/2 grafik arcsin berada di bawah grafik arccos, sedangkan untuk x lebih dari √2/2 grafik arcsin berada di atasnya (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain bersama [−1, 1], grafik arcsin dan arccos adalah himpunan pasangan (x, arcsin x) dan (x, arccos x). Titik potongnya memenuhi arcsin x = arccos x; posisi relatif ditentukan dengan membandingkan kedua nilai y untuk x yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk −1 ≤ x ≤ 1, arcsin x + arccos x = π/2. Persamaan potong arcsin x = arccos x memberi 2 arcsin x = π/2, sehingga arcsin x = π/4 dan x = sin(π/4) = √2/2; titik potongnya (√2/2, π/4). Jika x &lt; √2/2, arcsin x &lt; arccos x; jika x &gt; √2/2, arcsin x &gt; arccos x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x = 0, arcsin 0 = 0 dan arccos 0 = π/2 ≈ 1,5708 radian, sehingga grafik arcsin berada di bawah grafik arccos. Pada x = 1, arcsin 1 = π/2 dan arccos 1 = 0, sehingga urutannya berbalik. Latihan: Tentukan grafik yang lebih tinggi pada x = 1/2 dan berikan nilai kedua ordinat dalam radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan hanya berlaku pada domain bersama [−1, 1] dan menggunakan identitas trigonometri serta nilai pokok kedua fungsi. Turunan, integral, dan pemilihan cabang untuk keperluan kalkulus diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah nilai pokok arcsin dan arccos, identitas sudut komplemen, serta sifat arcsin meningkat pada [−1, 1]. Hasilnya merangkum hubungan grafik yang dibangun dalam Subbab A–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap kedua grafik selalu saling mencerminkan terhadap y = x karena keduanya fungsi invers kosinus dan sinus. Periksa identitas jumlahnya dan titik potong (√2/2, π/4); grafik beralih posisi pada titik tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Definisi dan Nilai Pokok Fungsi Invers Tangen (arctan / tan⁻¹)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembatasan domain tangen, definisi arctan, domain dan rentang nilai pokok, serta evaluasi dan alasan keterbukaan kedua ujung rentang. Fokusnya adalah memahami arctan sebagai fungsi bernilai tunggal dan menghitung nilai sudutnya tanpa turunan atau integral. Pemilihan cabang untuk kalkulus dibahas dalam Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Pembatasan domain tangen pada interval terbuka (−π/2, π/2)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa tangen dibatasi pada satu interval yang membuatnya berkorespondensi satu-satu dengan semua bilangan real. Perhatian diberikan pada perilaku tangen di dalam interval dan pada batas-batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan interval pembatasan tangen dan menjelaskan mengapa pembatasan itu diperlukan untuk membentuk fungsi invers. Pembaca dapat menentukan sudut dalam interval tersebut yang memenuhi persamaan tangen sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Pada domain alaminya, tangen berulang dan tidak satu-satu, sehingga satu nilai tangen dapat berasal dari banyak sudut. Pembatasan domain ke interval terbuka (−π/2, π/2) memilih tepat satu sudut untuk setiap nilai real. Di dalam interval ini, tangen meningkat dan mencakup seluruh ℝ (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membentuk fungsi invers, fungsi tangen dibatasi sebagai tan: (−π/2, π/2) → ℝ. Dengan demikian, setiap x ∈ ℝ berpasangan dengan tepat satu θ ∈ (−π/2, π/2) yang memenuhi tan θ = x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembatasan: −π/2 &lt; θ &lt; π/2. Prosedur: untuk tan θ = x, pilih sudut θ yang memenuhi persamaan dan berada dalam interval tersebut; sudut di luar interval tidak dipakai sebagai nilai pokok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan θ = 1. Sudut dengan tangen 1 adalah π/4 + kπ, dengan k ∈ ℤ; satu-satunya yang memenuhi −π/2 &lt; θ &lt; π/2 ialah θ = π/4. Latihan: Tentukan sudut θ dalam interval (−π/2, π/2) jika tan θ = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi tangen untuk mendasari definisi inversnya dan tidak membahas grafik secara terperinci. Turunan dan integral fungsi invers tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tangen, radian, dan periodisitas tan θ. Pembatasan ini menjadi dasar definisi formal arctan pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap tan θ = 1 hanya memiliki solusi π/4; sebenarnya solusinya berulang, tetapi hanya π/4 yang berada pada interval pembatasan. Periksa interval sebelum menetapkan sudut.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal y = arctan x ⇔ tan y = x dengan −π/2 &lt; y &lt; π/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan arctan sebagai fungsi yang mengembalikan sudut tunggal pada interval nilai pokok. Notasi arctan x dan tan⁻¹ x dikenalkan sebagai notasi invers, bukan sebagai kebalikan perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan definisi formal arctan dengan domain dan rentang yang tepat. Pembaca dapat menggunakan definisi tersebut untuk memeriksa nilai arctan dari nilai tangen sudut istimewa.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk setiap x ∈ ℝ, arctan x adalah satu-satunya y ∈ (−π/2, π/2) yang memenuhi tan y = x. Notasi arctan x dan tan⁻¹ x menyatakan fungsi invers tangen pada pembatasan domain yang telah ditetapkan, bukan 1/tan x. Karena itu, tan(arctan x) = x (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>y = arctan x ⇔ tan y = x dan −π/2 &lt; y &lt; π/2, dengan x ∈ ℝ. Domain arctan adalah ℝ dan rentang nilai pokoknya adalah (−π/2, π/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tan θ = x dan −π/2 &lt; θ &lt; π/2, maka arctan x = θ. Untuk mengevaluasi, cari sudut θ yang memenuhi tan θ = x, lalu pastikan θ berada dalam interval nilai pokok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan √3 = y berarti tan y = √3 dengan −π/2 &lt; y &lt; π/2. Karena tan(π/3) = √3 dan π/3 berada dalam interval itu, arctan √3 = π/3. Latihan: Tentukan arctan(−√3) dalam radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi ini mencakup nilai pokok dan hubungan invers arctan dengan tangen. Penentuan cabang utama untuk penggunaan kalkulus serta turunan dan antiturunannya diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pembatasan domain tangen pada subbab A dan nilai tangen sudut istimewa. Domain ℝ dan keluaran berupa sudut dibahas lebih lanjut pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep yang sering terjadi adalah membaca tan⁻¹ x sebagai 1/tan x. Gunakan definisi tan y = x dengan y berada pada interval nilai pokok.</p>
  </details>
  <details>
  <summary><h3>C. Peran domain tak terbatas (−∞, ∞) bagi keluaran sudut lancip bertanda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan domain arctan yang mencakup semua bilangan real dengan rentang sudutnya yang terbatas. Istilah sudut lancip bertanda digunakan untuk menekankan bahwa keluaran dapat positif, nol, atau negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan domain arctan sebagai ℝ dan rentang nilai pokoknya sebagai interval terbuka. Pembaca dapat menjelaskan tanda sudut keluaran berdasarkan tanda masukan dan mengevaluasi satu nilai numerik.</p>
  <h4>Poin bahasan</h4>
  <p>Masukan arctan dapat berupa bilangan real positif, nol, atau negatif tanpa batas atas maupun bawah. Keluaran selalu berupa sudut di antara −π/2 dan π/2; tandanya mengikuti tanda masukan. Sebutan sudut lancip bertanda mengacu pada besar sudut yang kurang dari π/2 serta kemungkinan tanda negatif (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain arctan adalah ℝ = (−∞, ∞), sedangkan rentang nilai pokoknya ialah (−π/2, π/2). Untuk x &gt; 0, arctan x ∈ (0, π/2); untuk x &lt; 0, arctan x ∈ (−π/2, 0); dan arctan 0 = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x ∈ ℝ, tetapkan y = arctan x sehingga tan y = x dan −π/2 &lt; y &lt; π/2. Langkah evaluasi: tentukan tanda x, cari sudut dalam rentang yang sesuai dengan tan y = x, lalu nyatakan hasil dalam radian atau derajat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan 2 adalah sudut y dalam (0, π/2) dengan tan y = 2. Dengan kalkulator pada mode radian, y ≈ 1,1071 rad; dalam derajat, y ≈ 63,4349°. Latihan: Hitung arctan 5 dalam radian hingga empat angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas domain dan keluaran nilai pokok, bukan grafik lengkap atau perilaku asimtotik secara mendalam. Sudut harus dibedakan dari nilai real masukan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah definisi arctan pada subbab B dan pemahaman tanda bilangan real. Pembahasan tanda dan nilai khusus diterapkan secara langsung pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyangka masukan yang besar membuat keluaran arctan menjadi tak terbatas. Keluaran tetap di dalam (−π/2, π/2), meskipun dapat semakin dekat ke salah satu ujungnya.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi nilai pokok arctan x untuk x &gt; 0, x = 0, dan x &lt; 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengelompokkan evaluasi arctan menurut tanda masukannya. Nilai untuk masukan positif, nol, dan negatif ditentukan dengan mencari sudut yang tangen-nya sesuai serta berada pada rentang nilai pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan tanda dan rentang sudut arctan berdasarkan tanda x. Pembaca dapat mengevaluasi nilai tepat untuk masukan sudut istimewa dan memeriksa hasil dengan hubungan tan(arctan x) = x.</p>
  <h4>Poin bahasan</h4>
  <p>Jika x lebih dari 0, nilai arctan x berada di kuadran I; jika x = 0, nilainya 0; dan jika x kurang dari 0, nilainya berada di kuadran IV. Untuk nilai yang sesuai dengan sudut istimewa, gunakan nilai tangen yang diketahui. Simetri arctan(−x) = −arctan x membantu memeriksa hasil (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ, arctan x adalah y ∈ (−π/2, π/2) dengan tan y = x. Secara khusus, x &gt; 0 menghasilkan 0 &lt; y &lt; π/2, x = 0 menghasilkan y = 0, dan x &lt; 0 menghasilkan −π/2 &lt; y &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>arctan 1 = π/4, arctan 0 = 0, dan arctan(−1) = −π/4. Prosedur: tentukan tanda x, cari nilai sudut yang tangennya x, pilih sudut dalam (−π/2, π/2), lalu periksa tandanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x = 1, tan(π/4) = 1 sehingga arctan 1 = π/4 ≈ 0,7854 rad. Untuk x = 0, arctan 0 = 0; untuk x = −1, tan(−π/4) = −1 sehingga arctan(−1) = −π/4 ≈ −0,7854 rad. Latihan: Tentukan arctan √3 dalam radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi dibatasi pada definisi dan nilai pokok, baik dalam bentuk tepat maupun pendekatan numerik. Tidak ada pembahasan turunan atau antiturunan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah nilai tangen sudut istimewa dan rentang arctan pada subbab C. Pemahaman rentang ini diperlukan untuk menjelaskan pengecualian titik ujung pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung konkret ialah menulis arctan(−1) = π/4 karena hanya mencocokkan besar nilai tangen. Gunakan tanda masukan dan rentang nilai pokok sehingga hasilnya −π/4.</p>
  </details>
  <details>
  <summary><h3>E. Alasan titik ujung −π/2 dan π/2 tidak termasuk dalam rentang nilai pokok</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa rentang nilai pokok arctan terbuka dan tidak mencakup ±π/2. Alasannya ditautkan pada ketakterdefinisian tangen di kedua sudut tersebut serta kenyataan bahwa tangen pada sudut interior selalu menghasilkan bilangan real berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa ±π/2 bukan keluaran arctan untuk masukan real berhingga. Pembaca dapat membedakan nilai yang mendekati titik ujung dari titik ujung itu sendiri.</p>
  <h4>Poin bahasan</h4>
  <p>Tangen tidak terdefinisi pada θ = −π/2 dan θ = π/2 karena cos θ = 0. Tidak ada x ∈ ℝ berhingga yang dapat memenuhi tan(±π/2) = x, sehingga kedua titik itu tidak termasuk rentang nilai pokok arctan. Untuk masukan besar, nilai arctan mendekati ujung rentang tetapi tidak mencapainya (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang nilai pokok arctan adalah (−π/2, π/2), bukan [−π/2, π/2]. Untuk setiap x ∈ ℝ, y = arctan x memenuhi −π/2 &lt; y &lt; π/2; nilai y = ±π/2 tidak mungkin memenuhi tan y = x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>cos(−π/2) = cos(π/2) = 0, sehingga tan θ = sin θ/cos θ tidak terdefinisi pada kedua titik tersebut. Contoh pendekatan: arctan 100 ≈ 1,5608 rad, yang masih kurang dari π/2 ≈ 1,5708 rad.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan 100 ≈ 1,5608 rad, sedangkan π/2 ≈ 1,5708 rad. Jadi, walaupun nilainya dekat dengan π/2, arctan 100 tidak sama dengan π/2 dan tetap berada di dalam rentang terbuka. Latihan: Hitung arctan(−50) dalam radian hingga empat angka di belakang koma dan bandingkan dengan −π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menjelaskan pengecualian titik ujung melalui definisi tangen dan nilai numerik yang mendekatinya. Analisis kalkulus tentang perilaku limit dan pemilihan cabang untuk kalkulus berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah definisi formal arctan pada subbab B dan pemahaman domain tangen pada subbab A. Hasil ini melengkapi rentang serta evaluasi nilai pokok yang dibahas pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah memasukkan ±π/2 ke rentang karena nilai arctan dapat mendekatinya. Bedakan kedekatan numerik dari kesamaan: tangen tidak terdefinisi pada kedua titik ujung tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Grafik, Asimptot Horizontal, dan Sifat Fungsi y = arctan x</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji grafik dan sifat dasar y = arctan x melalui hubungan fungsi invers dengan tangen pada interval nilai pokok. Pembahasan mencakup asimtot horizontal, domain dan rentang, kemonotonan, simetri, serta perilaku ujung grafik secara kualitatif. Turunan, antiturunan, dan pemilihan cabang untuk keperluan kalkulus berada di luar cakupan dan dibahas dalam Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Transformasi asimptot vertikal tangen menjadi asimptot horizontal y = ±π/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana pertukaran koordinat pada hubungan fungsi dan inversnya mengubah asimtot vertikal tangen menjadi asimtot horizontal arctan. Perhatian dibatasi pada cabang tangen di antara −π/2 dan π/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan pertukaran koordinat pada grafik fungsi invers dan mengidentifikasi garis y = −π/2 serta y = π/2 sebagai asimtot horizontal grafik y = arctan x.</p>
  <h4>Poin bahasan</h4>
  <p>Pada cabang nilai pokok, y = tan x memiliki asimtot vertikal x = −π/2 dan x = π/2. Grafik fungsi invers diperoleh dengan menukar koordinat setiap titik, sehingga garis-garis tersebut berpadanan dengan garis horizontal y = −π/2 dan y = π/2. Garis asimtot tidak termasuk dalam grafik arctan karena nilai arctan x selalu berada di antara kedua batas itu (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi y = arctan x adalah invers dari y = tan θ ketika −π/2 &lt; θ &lt; π/2. Untuk setiap x ∈ ℝ, θ = arctan x memenuhi tan θ = x dan −π/2 &lt; θ &lt; π/2; garis y = ±π/2 merupakan asimtot horizontal, bukan nilai yang dicapai fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari y = tan θ pada −π/2 &lt; θ &lt; π/2; tukar koordinat untuk memperoleh x = tan y, sehingga y = arctan x dan −π/2 &lt; y &lt; π/2. Asimtot x = ±π/2 pada grafik tangen cabang tersebut berpadanan dengan y = ±π/2 pada grafik invers.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x = 1, tan(π/4) = 1 dan −π/2 &lt; π/4 &lt; π/2, sehingga arctan 1 = π/4 ≈ 0,7854 radian; titik (1, π/4) berada di antara garis y = −π/2 dan y = π/2. Latihan: Tentukan arctan(−1) dalam radian dan bulatkan ke 4 desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menggunakan hubungan geometris antara grafik tangen pada cabang nilai pokok dan grafik inversnya. Pemilihan cabang untuk keperluan kalkulus, turunan, dan antiturunan diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman grafik tangen dan konsep fungsi invers. Hubungan asimtot ini menjadi landasan untuk membaca domain, rentang, dan bentuk keseluruhan grafik pada subbab B dan C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi adalah menyebut y = ±π/2 sebagai nilai fungsi atau asimtot vertikal arctan. Periksa arah garisnya: pada grafik arctan, kedua garis itu horizontal dan tidak pernah dicapai.</p>
  </details>
  <details>
  <summary><h3>B. Domain (−∞, ∞), rentang terbuka (−π/2, π/2), dan perpotongan titik asal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan himpunan masukan dan keluaran arctan serta menunjukkan bahwa grafiknya melalui titik asal. Notasi interval terbuka digunakan untuk menegaskan bahwa batas rentang tidak tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan domain dan rentang y = arctan x dengan tepat serta menentukan perpotongan grafik dengan sumbu koordinat. Pembaca juga dapat memverifikasi nilai sudut pokok sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap bilangan real x dapat menjadi masukan arctan, sehingga domainnya adalah ℝ atau (−∞, ∞). Rentangnya adalah (−π/2, π/2), sebab tangen pada interval nilai pokok mencakup seluruh bilangan real dan tidak menyertakan kedua ujung interval. Karena tan 0 = 0, grafik arctan berpotongan dengan kedua sumbu di (0, 0) (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain fungsi f(x) = arctan x ialah ℝ = (−∞, ∞), dengan x ∈ ℝ. Rentangnya ialah {y ∈ ℝ | −π/2 &lt; y &lt; π/2} = (−π/2, π/2); titik asal (0, 0) adalah perpotongan grafik dengan sumbu x dan sumbu y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f(x) = arctan x; domain: x ∈ ℝ; rentang: −π/2 &lt; f(x) &lt; π/2. Untuk perpotongan sumbu, tetapkan x = 0: y = arctan 0 = 0; untuk perpotongan sumbu x, tetapkan y = 0: tan 0 = x, sehingga x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan 0 = 0 karena tan 0 = 0 dan 0 berada dalam interval (−π/2, π/2); jadi perpotongan sumbu adalah (0, 0). Latihan: Tentukan nilai arctan(√3) dalam radian dan bulatkan ke 4 desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas domain, rentang, dan perpotongan grafik, bukan perhitungan turunan atau integral. Nilai fungsi ditafsirkan dalam radian dan berdasarkan cabang nilai pokok arctan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pengertian domain, rentang, dan sudut istimewa pada tangen. Rentang terbuka yang diperoleh menjelaskan keterbatasan global pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan −π/2 atau π/2 ke dalam rentang; keduanya adalah batas yang tidak dicapai. Untuk memeriksa perpotongan, gunakan arctan 0 = 0, bukan menyamakan domain dengan rentang.</p>
  </details>
  <details>
  <summary><h3>C. Kemonotonan naik murni dan keterbatasan global di antara garis y = ±π/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan kemonotonan arctan dengan kemonotonan tangen pada cabang nilai pokok. Sifat tersebut dipakai untuk menyimpulkan bahwa grafik naik tanpa melampaui dua garis horizontal pembatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa arctan naik murni menggunakan sifat invers fungsi tangen pada cabang nilai pokok. Pembaca dapat menyatakan batas global nilai fungsi tanpa menggunakan turunan.</p>
  <h4>Poin bahasan</h4>
  <p>Tangen naik murni pada interval (−π/2, π/2), sehingga fungsi inversnya, arctan, juga naik murni pada ℝ. Secara langsung, jika x₁ kurang dari x₂, maka arctan x₁ kurang dari arctan x₂. Untuk setiap x ∈ ℝ berlaku −π/2 kurang dari arctan x kurang dari π/2, sehingga grafik tetap berada di antara dua garis horizontal tersebut (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: ℝ → (−π/2, π/2), f(x) = arctan x, naik murni jika untuk setiap x₁, x₂ ∈ ℝ, x₁ &lt; x₂ mengakibatkan f(x₁) &lt; f(x₂). Fungsi ini terbatas secara global karena −π/2 &lt; f(x) &lt; π/2 untuk semua x ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x₁ &lt; x₂, gunakan kemonotonan tan pada (−π/2, π/2) dan hubungan tan(arctan x) = x. Hasilnya arctan x₁ &lt; arctan x₂. Batas global: −π/2 &lt; arctan x &lt; π/2, untuk setiap x ∈ ℝ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena 0 &lt; 1, kemonotonan memberi arctan 0 &lt; arctan 1; nilainya 0 &lt; π/4 ≈ 0,7854, dan 0,7854 &lt; π/2 ≈ 1,5708. Latihan: Urutkan arctan(−2), arctan 0, dan arctan 3 dari yang terkecil ke terbesar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian menggunakan sifat kemonotonan tangen pada cabang nilai pokok dan sifat fungsi invers, tanpa turunan. Batas ini tidak menyatakan bahwa arctan mencapai nilai maksimum atau minimum.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah sifat fungsi invers dan kemonotonan tangen pada (−π/2, π/2). Keterbatasan dan kemonotonan ini membantu menafsirkan simetri serta perilaku ujung pada subbab D dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Keterbatasan tidak berarti nilai fungsi mencapai ±π/2; ketaksamaannya ketat. Hindari pula menganggap arctan menurun karena grafik tangen pada cabang nilai pokok justru naik.</p>
  </details>
  <details>
  <summary><h3>D. Pembuktian sifat ganjil arctan(−x) = −arctan x</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan sifat ganjil arctan dari kejanggalan fungsi tangen dan keunikan invers pada cabang nilai pokok. Sifat tersebut memberi simetri pusat grafik terhadap titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan identitas arctan(−x) = −arctan x untuk setiap x ∈ ℝ. Pembaca dapat menggunakan identitas itu untuk menentukan nilai pada masukan negatif dari nilai pada masukan positif.</p>
  <h4>Poin bahasan</h4>
  <p>Misalkan θ = arctan x, sehingga tan θ = x dan −π/2 kurang dari θ kurang dari π/2. Karena tangen fungsi ganjil, tan(−θ) = −x, sedangkan −θ tetap berada pada interval nilai pokok. Keunikan sudut dalam interval itu memberikan arctan(−x) = −θ = −arctan x; grafiknya simetris terhadap titik asal (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f disebut ganjil apabila f(−x) = −f(x) untuk setiap x dalam domainnya. Fungsi arctan memiliki domain ℝ dan memenuhi arctan(−x) = −arctan x untuk semua x ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil θ = arctan x. Maka tan θ = x dan −π/2 &lt; θ &lt; π/2. Dari tan(−θ) = −tan θ = −x serta −π/2 &lt; −θ &lt; π/2, diperoleh arctan(−x) = −θ = −arctan x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan(−1) = −arctan 1 = −π/4 ≈ −0,7854 radian. Latihan: Gunakan sifat ganjil untuk menentukan arctan(−√3) dalam radian dan bulatkan ke 4 desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian hanya memakai identitas tan(−θ) = −tan θ dan keunikan invers pada interval nilai pokok. Bab ini tidak membahas penerapan sifat ganjil dalam teknik integrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah definisi fungsi invers, identitas tangen untuk sudut negatif, dan interval nilai pokok. Simetri yang dibuktikan membantu memahami pasangan perilaku ujung pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengubah tanda masukan tanpa mengubah tanda keluaran: arctan(−x) = −arctan x, bukan arctan x. Pastikan sudut −θ tetap berada dalam interval nilai pokok agar identifikasi invers sah.</p>
  </details>
  <details>
  <summary><h3>E. Perilaku ujung grafik saat x → +∞ dan x → −∞ secara kualitatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggambarkan arah kedua ujung grafik dengan menghubungkan nilai besar positif dan negatif pada arctan dengan perilaku tangen dekat batas interval nilai pokok. Uraian bersifat kualitatif dan menegaskan asimtot horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bahwa grafik mendekati y = π/2 ketika x bertambah tanpa batas dan mendekati y = −π/2 ketika x berkurang tanpa batas. Pembaca dapat membedakan pendekatan terhadap asimtot dari pencapaian nilai asimtot.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika x bernilai positif sangat besar, sudut nilai pokok yang tangennya sama dengan x berada semakin dekat ke π/2 dari bawah. Ketika x bernilai negatif dengan besar yang semakin besar, sudutnya berada semakin dekat ke −π/2 dari atas. Karena kedua garis itu tidak dicapai, keduanya menggambarkan asimtot horizontal; simetri ganjil membuat perilaku kedua ujung saling mencerminkan (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku ujung grafik secara kualitatif menyatakan arah nilai f(x) ketika masukan bergerak tanpa batas. Untuk f(x) = arctan x, nilai f(x) mendekati π/2 dari bawah saat x → +∞ dan mendekati −π/2 dari atas saat x → −∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika x → +∞, maka arctan x → π/2 dengan arctan x &lt; π/2. Jika x → −∞, maka arctan x → −π/2 dengan arctan x &gt; −π/2. Secara grafik, ujung kanan mendekati y = π/2 dan ujung kiri mendekati y = −π/2; garis tersebut tidak pernah dicapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan 100 ≈ 1,5608 radian, yang berada di bawah π/2 ≈ 1,5708; ini menggambarkan pendekatan dari bawah, bukan kesamaan. Latihan: Jelaskan secara kualitatif posisi arctan(−100) terhadap −π/2 dan tuliskan nilai arctan(−100) sebagai negatif dari arctan 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian ini menjelaskan kecenderungan ujung secara kualitatif dan tidak menggunakan definisi formal limit atau kalkulus. Nilai pendekatan bukan nilai fungsi pada masukan tak berhingga, sebab ±∞ bukan anggota domain ℝ.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah asimtot horizontal pada subbab A, rentang terbuka pada subbab B, dan sifat ganjil pada subbab D. Bersama subbab C, perilaku ujung ini melengkapi sketsa grafik arctan.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menulis arctan(+∞) = π/2 atau arctan(−∞) = −π/2 sebagai nilai fungsi, karena ±∞ bukan masukan real. Nyatakan bahwa grafik mendekati garis asimtot dan tetap berada di dalam rentang terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Definisi, Grafik, dan Sifat Invers Kotangen (arccot / cot⁻¹)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas invers kotangen pada nilai pokok, dengan menetapkan domain kotangen yang sesuai, mendefinisikan arccot, serta menguraikan grafik, kemonotonan, sifat refleksi, dan perbedaan konvensi rentang. Pembahasan berfokus pada makna fungsi dan representasi grafik; pemilihan cabang untuk kalkulus, turunan, dan antiturunan tidak termasuk cakupan dan diserahkan kepada Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Pembatasan domain kotangen pada interval terbuka (0, π) dan konvensi baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa kotangen dibatasi pada satu interval terbuka agar memiliki invers bernilai tunggal. Konvensi rentang (0, π) menjadi dasar definisi yang digunakan dalam bab ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan alasan pembatasan domain kotangen dan menyebutkan domain serta rentang kotangen pada pembatasan tersebut. Pembaca juga dapat menentukan nilai kotangen pada sudut-sudut acuan di interval itu.</p>
  <h4>Poin bahasan</h4>
  <p>Kotangen didefinisikan sebagai cot θ = cos θ ÷ sin θ, sehingga tidak terdefinisi ketika sin θ = 0. Pada interval (0, π), kotangen terdefinisi dan turun secara ketat dari nilai yang mendekati ∞ menuju nilai yang mendekati −∞, sehingga setiap bilangan real muncul tepat sekali. Pembatasan ini menghasilkan invers dengan rentang nilai pokok (0, π) (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pembatasan baku, fungsi kotangen adalah cot: (0, π) → ℝ, dengan cot θ = cos θ ÷ sin θ. Domainnya ialah {θ ∈ ℝ | 0 &lt; θ &lt; π}; rentangnya ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan cot θ = cos θ ÷ sin θ. Untuk memastikan sudut berada pada pembatasan baku, periksa 0 &lt; θ &lt; π dan sin θ ≠ 0; nilai cot θ kemudian dihitung sebagai perbandingan cos θ terhadap sin θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk θ = π/4, cos θ = √2/2 dan sin θ = √2/2, sehingga cot(π/4) = 1. Sudut π/4 berada dalam (0, π), jadi nilai ini termasuk pada pembatasan baku. Latihan: Tentukan cot(3π/4) dengan menggunakan nilai sinus dan kosinus sudut acuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatasan ini menjelaskan domain kotangen yang dipakai untuk mendefinisikan invers, bukan seluruh domain alami kotangen. Pemilihan cabang untuk keperluan kalkulus dibahas dalam Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman domain dan rentang kotangen menjadi prasyarat untuk membaca definisi formal arccot pada Subbab B. Nilai-nilai sudut istimewa juga membantu memeriksa contoh grafik pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap cot θ terdefinisi pada θ = 0 atau θ = π, padahal sin θ = 0 pada kedua sudut tersebut. Hindari kesalahan ini dengan selalu memeriksa syarat 0 &lt; θ &lt; π.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal y = arccot x ⇔ cot y = x dengan 0 &lt; y &lt; π</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan arccot sebagai fungsi invers kotangen yang memakai rentang nilai pokok (0, π). Notasi arccot x dan cot⁻¹ x dibahas dengan penekanan bahwa cot⁻¹ menyatakan invers fungsi, bukan kebalikan perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan definisi formal arccot dan mengidentifikasi domain serta rentangnya. Pembaca dapat menghitung arccot untuk nilai masukan yang menghasilkan sudut acuan sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi formalnya ialah y = arccot x jika dan hanya jika cot y = x serta 0 kurang dari y kurang dari π. Dengan demikian, domain arccot adalah ℝ dan rentangnya (0, π). Notasi cot⁻¹ x pada konteks ini berarti invers kotangen, bukan 1 ÷ cot x (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap x ∈ ℝ, y = arccot x ⇔ cot y = x dengan 0 &lt; y &lt; π. Jadi, arccot: ℝ → (0, π), dan cot⁻¹ x merupakan notasi lain bagi arccot x dalam konvensi ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencari y = arccot x: tentukan sudut y yang memenuhi cot y = x, lalu pilih satu-satunya sudut dengan 0 &lt; y &lt; π. Contoh kesetaraan: arccot 1 = π/4 karena cot(π/4) = 1 dan 0 &lt; π/4 &lt; π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = −1, cot y = −1 dipenuhi oleh y = 3π/4 dalam rentang (0, π). Jadi, arccot(−1) = 3π/4 ≈ 2,3562 radian (pembulatan empat desimal). Latihan: Tentukan arccot(√3) dalam radian dan pilih sudut yang berada dalam (0, π).</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi ini memakai konvensi rentang (0, π) dan tidak membahas pemilihan cabang untuk kalkulus. Turunan serta antiturunan arccot diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan pembatasan kotangen yang diperlukan bagi definisi invers ini. Definisi tersebut menjadi dasar untuk membangun grafik arccot pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menafsirkan cot⁻¹ x sebagai 1 ÷ cot x; notasi itu menyatakan fungsi invers. Pastikan pula hasil sudut memenuhi 0 &lt; y &lt; π, bukan hanya memenuhi cot y = x.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi grafik dengan asimptot horizontal y = 0 dan y = π</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun grafik arccot dari grafik kotangen yang dibatasi pada (0, π), atau melalui pencerminan terhadap garis y = x. Perilaku grafik saat x menuju ujung tak berhingga dijelaskan melalui asimtot horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat sketsa grafik arccot dengan menandai titik acuan dan asimtot horizontalnya. Pembaca dapat menjelaskan kecenderungan nilai arccot x ketika x membesar positif atau negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Grafik y = arccot x dapat dikonstruksi sebagai pencerminan grafik y = cot x pada 0 kurang dari x kurang dari π terhadap garis y = x. Grafiknya melalui titik (0, π/2), (1, π/4), dan (−1, 3π/4). Ketika x → ∞, arccot x → 0, sedangkan ketika x → −∞, arccot x → π; karena itu y = 0 dan y = π merupakan asimtot horizontal (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik arccot ialah himpunan pasangan {(x, y) ∈ ℝ × ℝ | y = arccot x}, dengan x ∈ ℝ dan 0 &lt; y &lt; π. Asimtot horizontalnya adalah y = 0 untuk x → ∞ dan y = π untuk x → −∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi: gambar garis y = x; cerminkan grafik y = cot θ pada 0 &lt; θ &lt; π terhadap garis tersebut; tandai (0, π/2), (1, π/4), dan (−1, 3π/4); lalu hubungkan sebagai kurva turun yang mendekati y = 0 dan y = π tanpa menyentuh keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik saat x = 1 memenuhi y = arccot 1 = π/4 ≈ 0,7854 radian, sehingga titik grafiknya (1, 0,7854). Nilai ini berada di antara asimtot y = 0 dan y = π ≈ 3,1416. Latihan: Tentukan koordinat titik grafik arccot untuk x = −√3 dengan sudut dalam radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Sketsa dan asimtot dijelaskan secara kualitatif; tidak digunakan turunan untuk memperoleh kemiringan atau persamaan garis singgung. Perhitungan kalkulus atas fungsi ini termasuk Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Konstruksi pencerminan memerlukan definisi invers dan rentang nilai pokok dari Subbab B. Bentuk kurva yang diperoleh menjadi dasar untuk memahami kemonotonan dan refleksi pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggambar grafik yang menyentuh y = 0 atau y = π pada nilai x berhingga, sebab kedua garis itu asimtot horizontal. Periksa titik acuan dengan mensubstitusikan kembali ke hubungan cot y = x.</p>
  </details>
  <details>
  <summary><h3>D. Kemonotonan turun murni dan sifat refleksi arccot(−x) = π − arccot x</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa arccot turun secara ketat pada seluruh domain real dan memiliki simetri yang dinyatakan melalui hubungan refleksi. Sifat-sifat tersebut diturunkan dari perilaku kotangen pada interval baku dan identitas sudutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan urutan nilai arccot dari urutan masukan dan menerapkan sifat arccot(−x) = π − arccot x. Pembaca dapat memeriksa hubungan tersebut melalui substitusi pada contoh numerik.</p>
  <h4>Poin bahasan</h4>
  <p>Karena cot θ turun secara ketat pada (0, π), fungsi invers arccot juga turun secara ketat pada ℝ: jika x₁ kurang dari x₂, maka arccot x₁ lebih dari arccot x₂. Identitas cot(π − θ) = −cot θ menghasilkan arccot(−x) = π − arccot x. Sebagai akibatnya, arccot 0 = π/2 dan nilai untuk masukan berlawanan berjumlah π (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemonotonan turun murni berarti untuk setiap x₁, x₂ ∈ ℝ, x₁ &lt; x₂ mengakibatkan arccot x₁ &gt; arccot x₂. Sifat refleksinya adalah arccot(−x) = π − arccot x untuk setiap x ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji refleksi dengan menghitung arccot x, kemudian membentuk π − arccot x; hasilnya harus sama dengan arccot(−x). Untuk kemonotonan, urutkan x₁ &lt; x₂ dan pastikan nilai fungsi memenuhi arccot x₁ &gt; arccot x₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arccot 1 = π/4 ≈ 0,7854 radian. Maka arccot(−1) = π − π/4 = 3π/4 ≈ 2,3562 radian; jumlah kedua nilai adalah π ≈ 3,1416. Latihan: Gunakan sifat refleksi untuk menentukan arccot(−√3) jika arccot(√3) = π/6.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat yang dibahas merupakan sifat fungsi pada definisi nilai pokok (0, π). Tidak ada pembuktian menggunakan turunan atau pembahasan laju perubahan; materi kalkulus menjadi bagian Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menetapkan rentang yang membuat invers kotangen bernilai tunggal, sedangkan Subbab C menunjukkan bentuk grafik yang turun. Subbab E membandingkan bagaimana sifat dan domain berubah di bawah konvensi rentang lain.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menulis arccot(−x) = −arccot x, padahal rentang (0, π) menuntut bentuk π − arccot x. Hindari kesalahan dengan memastikan kedua sudut hasil tetap berada dalam (0, π).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan konvensi rentang (0, π) versus (−π/2, π/2)\{0} pada literatur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan konvensi baku bab dengan pilihan rentang alternatif yang kadang dijumpai dalam literatur. Perbandingan menyoroti dampaknya terhadap keberadaan nilai invers, bukan menetapkan bahwa kedua konvensi dapat dipertukarkan tanpa penyesuaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan rentang (0, π) dan (−π/2, π/2)\{0} serta menjelaskan konsekuensi masing-masing terhadap nilai arccot. Pembaca dapat mengenali bahwa pilihan rentang alternatif yang mengecualikan nol tidak menghasilkan invers untuk masukan x = 0.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi (0, π) membuat kotangen bijektif dari interval tersebut ke ℝ, sehingga arccot terdefinisi untuk setiap x ∈ ℝ. Pada rentang alternatif (−π/2, π/2)\{0}, nilai kotangen hanya mencakup ℝ\{0}: sudut π/2 yang menghasilkan kotangen nol tidak termasuk, sedangkan θ = 0 tempat kotangen tidak terdefinisi juga dikecualikan. Oleh sebab itu, konvensi alternatif tersebut tidak memberikan invers kotangen bernilai real untuk x = 0 dan bukan fungsi yang sama dengan arccot pada konvensi bab ini (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi baku: cot dibatasi pada (0, π), dengan rentang ℝ, sehingga inversnya arccot: ℝ → (0, π). Konvensi alternatif: cot dibatasi pada (−π/2, π/2)\{0}, dengan rentang ℝ\{0}; invers pada pembatasan ini hanya berlaku bagi x ∈ ℝ\{0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membedakan konvensi, periksa domain sudut dan rentang nilai kotangennya. Pada (0, π), arccot 0 = π/2; pada (−π/2, π/2)\{0}, tidak ada sudut yang memenuhi cot θ = 0. Untuk x ≠ 0, pilih sudut yang memenuhi cot θ = x sekaligus berada pada rentang yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam konvensi baku, arccot 0 = π/2 ≈ 1,5708 radian karena cot(π/2) = 0 dan 0 &lt; π/2 &lt; π. Dalam konvensi alternatif, π/2 tidak termasuk rentang dan tidak ada sudut lain di rentang itu dengan kotangen nol, sehingga invers untuk x = 0 tidak tersedia. Latihan: Tentukan arccot(−1) dalam konvensi baku dan nyatakan apakah hasilnya berada dalam (−π/2, π/2)\{0}.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini menjelaskan konsekuensi definisional dari dua rentang, bukan menyeragamkan notasi seluruh literatur. Pembahasan tetap pada nilai fungsi dan tidak mencakup pemilihan cabang untuk kalkulus, turunan, atau antiturunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A sampai D menggunakan konvensi baku (0, π), sehingga seluruh definisi, grafik, dan sifat sebelumnya konsisten. Pengenalan konvensi alternatif membantu pembaca menafsirkan sumber lain tanpa mencampur rentang yang berbeda.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyatakan bahwa konvensi alternatif tetap mendefinisikan invers pada x = 0; rentang sudutnya tidak memuat π/2. Saat membandingkan nilai, catat rentang yang dipakai sebelum memilih sudut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Definisi, Grafik, dan Sifat Invers Secan (arcsec / sec⁻¹)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi nilai pokok, grafik, domain, range, dan sifat dasar fungsi invers secan. Pembatasan domain secan menghasilkan dua cabang yang membentuk invers, dengan perilaku berbeda pada sisi positif dan negatif. Hubungan arcsec x dengan arccos(1/x) digunakan untuk menentukan nilai dan memeriksa grafik. Turunan dan antiturunan tidak dibahas karena termasuk cakupan Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Pembatasan domain secan pada [0, π/2) ∪ (π/2, π] untuk nilai pokok</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa domain secan perlu dibatasi agar setiap nilai keluaran memiliki tepat satu pasangan masukan. Pembatasan tersebut menjadi dasar penetapan nilai pokok arcsec.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan domain secan yang dipakai untuk nilai pokok dan menjelaskan alasan pembatasannya. Pembaca juga dapat menentukan tanda secan pada kedua bagian domain tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi secan didefinisikan sebagai sec θ = 1/cos θ, sehingga tidak terdefinisi ketika cos θ = 0. Pada [0, π/2), sec θ bernilai positif dan meningkat dari 1 tanpa batas atas. Pada (π/2, π], sec θ bernilai negatif, dengan nilai dari tak hingga negatif hingga −1. Pembatasan ini membuat secan satu-ke-satu pada domain gabungan tersebut (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain nilai pokok secan adalah D = [0, π/2) ∪ (π/2, π]. Untuk θ ∈ D, sec θ = 1/cos θ; titik θ = π/2 dikecualikan karena cos(π/2) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan domain menjadi D₊ = [0, π/2) dan D₋ = (π/2, π]. Pada D₊, cos θ &gt; 0 sehingga sec θ ≥ 1; pada D₋, cos θ &lt; 0 sehingga sec θ ≤ −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: θ = π/3 berada di D₊ dan sec(π/3) = 1/(1/2) = 2. Sudut π/3 ≈ 1,0472 radian. Latihan: Tentukan tanda dan nilai sec(2π/3); gunakan cos(2π/3) = −1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada domain nilai pokok di dalam satu putaran yang dinyatakan, bukan seluruh domain periodik secan. Pemilihan cabang untuk keperluan kalkulus dibahas dalam Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat subbab ini ialah definisi secan dan nilai cosinus sudut istimewa. Hasil pembatasan domain digunakan langsung untuk mendefinisikan arcsec pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah memasukkan π/2 ke domain, padahal secan tidak terdefinisi di sana. Periksa cos θ sebelum menghitung 1/cos θ.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal y = arcsec x ⇔ sec y = x dengan |x| ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan arcsec sebagai fungsi invers secan setelah domain secan dibatasi. Syarat nilai x dan rentang nilai y dinyatakan secara eksplisit agar notasi invers tidak tertukar dengan kebalikan secan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan domain dan range arcsec serta menafsirkan definisi ekuivalen arcsec x = y dan sec y = x. Pembaca dapat membedakan arcsec x dari 1/sec x.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan domain secan nilai pokok D = [0, π/2) ∪ (π/2, π], range secan adalah (−∞, −1] ∪ [1, ∞). Karena itu, domain arcsec adalah nilai-nilai x dengan |x| ≥ 1. Nilai arcsec x adalah satu-satunya sudut y ∈ D yang memenuhi sec y = x (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan |x| ≥ 1, y = arcsec x jika dan hanya jika y ∈ [0, π/2) ∪ (π/2, π] dan sec y = x. Domain arcsec ialah (−∞, −1] ∪ [1, ∞), sedangkan range-nya ialah [0, π/2) ∪ (π/2, π].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menentukan arcsec x, pastikan terlebih dahulu |x| ≥ 1; kemudian cari y dalam domain nilai pokok yang memenuhi cos y = 1/x. Verifikasi hasil dengan menghitung sec y dan memastikan y berada pada rentang nilai pokok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 2, syarat |2| ≥ 1 terpenuhi. Karena cos y = 1/2 dan y dalam domain nilai pokok, y = π/3 ≈ 1,0472 radian; jadi arcsec 2 = π/3. Latihan: Tentukan arcsec 3 dengan menyatakan sudut dalam radian dan pembulatan empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi ini hanya berlaku untuk x dengan |x| ≥ 1 dan memakai rentang nilai pokok yang telah ditetapkan. Turunan dan antiturunan arcsec tidak termasuk pembahasan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman fungsi invers dan domain secan pada subbab A. Definisi ini menjadi acuan untuk menyusun titik-titik dan cabang grafik pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menafsirkan arcsec x sebagai 1/sec x; notasi tersebut menyatakan invers fungsi, bukan kebalikan nilai fungsi. Uji syarat |x| ≥ 1 sebelum mencari sudut.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi dua cabang grafik pada (−∞, −1] dan [1, ∞)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun grafik arcsec dengan menukar koordinat pada grafik secan yang telah dibatasi domainnya. Dua komponen domain menghasilkan dua cabang terpisah dengan titik ujung yang dapat ditentukan secara eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggambar dua cabang grafik arcsec dengan menandai titik ujung, domain, dan rentangnya. Pembaca dapat memeriksa titik pada grafik melalui hubungan sec y = x.</p>
  <h4>Poin bahasan</h4>
  <p>Grafik arcsec diperoleh dengan mencerminkan grafik secan terbatas terhadap garis y = x. Cabang kiri memiliki domain (−∞, −1] dan berawal di (−1, π); cabang kanan memiliki domain [1, ∞) dan berawal di (1, 0). Kedua cabang tidak terhubung karena arcsec tidak terdefinisi untuk −1 kurang dari x kurang dari 1 (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik arcsec adalah himpunan pasangan (x, y) ∈ ℝ² yang memenuhi y = arcsec x, dengan x ∈ (−∞, −1] ∪ [1, ∞) dan y ∈ [0, π/2) ∪ (π/2, π].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai titik (1, 0) dan (−1, π). Untuk x ≥ 1, plot y = arcsec x pada cabang kanan; untuk x ≤ −1, plot pada cabang kiri. Periksa setiap titik dengan sec y = x dan cermati bahwa tidak ada titik grafik untuk −1 &lt; x &lt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = −2, cos y = −1/2 dan sudut nilai pokoknya y = 2π/3 ≈ 2,0944 radian. Jadi titik (−2, 2,0944) berada pada cabang kiri karena sec(2π/3) = −2. Latihan: Tentukan koordinat titik grafik arcsec untuk x = 4; bulatkan ordinat ke empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik hanya digambarkan pada rentang nilai pokok yang dinyatakan, bukan pada semua cabang periodik secan. Pembahasan tidak mencakup transformasi grafik yang lebih luas.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah definisi formal dan rentang arcsec pada subbab B. Bentuk kedua cabang menjadi dasar untuk memahami asimptot dan kemonotonan pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggambar grafik untuk nilai x di antara −1 dan 1. Periksa domain arcsec sebelum menempatkan titik; nilai tersebut tidak mempunyai pasangan sudut real.</p>
  </details>
  <details>
  <summary><h3>D. Asimptot horizontal y = π/2 dan kemonotonan naik pada setiap cabang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menganalisis perilaku asimptot horizontal y = π/2 saat |x| → ∞ serta membuktikan bahwa kedua cabang y = arcsec x pada (−∞, −1] dan [1, ∞) sama-sama naik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keberadaan asimptot horizontal y = π/2 serta membuktikan sifat naik murni fungsi y = arcsec x pada masing-masing cabang domainnya tanpa menggunakan kalkulus.</p>
  <h4>Poin bahasan</h4>
  <p>Pada konvensi rentang nilai pokok [0, π/2) ∪ (π/2, π], nilai sec y membesar tanpa batas ketika y mendekati π/2 dari kiri maupun dari kanan, sehingga fungsi invers y = arcsec x mendekati garis asimptot horizontal y = π/2 saat x → +∞ maupun x → −∞ (Abramson, 2021). Dari hubungan arcsec x = arccos(1/x), ketika x₁ kurang dari x₂ pada [1, ∞) maka 1/x₁ lebih dari 1/x₂ di (0, 1], dan karena arccos turun murni, diperoleh arcsec x₁ kurang dari arcsec x₂ (Lial dkk., 2021). Pola serupa berlaku pada cabang kiri (−∞, −1]: saat x₁ kurang dari x₂ ≤ −1, maka 1/x₁ lebih dari 1/x₂ di [−1, 0), sehingga arccos(1/x₁) kurang dari arccos(1/x₂) yang berarti cabang kiri juga naik murni dari π/2 (saat x → −∞) menuju π (di x = −1) (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis y = π/2 adalah asimptot horizontal grafik y = arcsec x karena y → (π/2)⁻ saat x → +∞ dan y → (π/2)⁺ saat x → −∞. Sifat naik murni pada setiap cabang menyatakan: untuk setiap x₁, x₂ ∈ (−∞, −1] dengan x₁ &lt; x₂ berlaku arcsec x₁ &lt; arcsec x₂, dan untuk setiap x₁, x₂ ∈ [1, ∞) dengan x₁ &lt; x₂ berlaku arcsec x₁ &lt; arcsec x₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi komposisi y = arcsec x = arccos(1/x) untuk |x| ≥ 1. Cabang kanan [1, ∞): x₁ &lt; x₂ ⇒ 1/x₁ &gt; 1/x₂ ⇒ arccos(1/x₁) &lt; arccos(1/x₂) ⇒ arcsec x₁ &lt; arcsec x₂ (naik dari 0 ke π/2). Cabang kiri (−∞, −1]: x₁ &lt; x₂ ≤ −1 ⇒ 1/x₁ &gt; 1/x₂ ⇒ arccos(1/x₁) &lt; arccos(1/x₂) ⇒ arcsec x₁ &lt; arcsec x₂ (naik dari π/2 ke π).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan arcsec(−4) dengan arcsec(−2) serta arcsec(2) dengan arcsec(4). Pada cabang kiri: arcsec(−4) = arccos(−0,25) ≈ 1,8235 dan arcsec(−2) = arccos(−0,5) = 2π/3 ≈ 2,0944. Karena −4 &lt; −2 dan 1,8235 &lt; 2,0944, cabang kiri naik murni saat x bertambah menuju −1. Pada cabang kanan: arcsec(2) = π/3 ≈ 1,0472 &lt; arcsec(4) = arccos(0,25) ≈ 1,3181, sehingga cabang kanan juga naik murni. Latihan: Hitung nilai pendekatan empat desimal arcsec(−5) dan arcsec(−3/2) lalu buktikan urutannya konsisten dengan sifat naik cabang kiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kemonotonan dibatasi pada masing-masing cabang domain terpisah menggunakan sifat aljabar arccos(1/x); pembuktian melalui turunan d/dx (arcsec x) menjadi bagian Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti definisi dua cabang pada Bab 9B–C serta menjadi dasar perbandingan kemonotonan dengan arccsc pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira cabang kiri (−∞, −1] turun karena nilai y berada di kuadran II, atau menyimpulkan arcsec(−2) &lt; arcsec(2) padahal arcsec(−2) = 2π/3 &gt; π/3 = arcsec(2) karena keduanya berada di cabang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan nilai pokok arcsec x = arccos(1/x) untuk |x| ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan representasi arcsec melalui fungsi invers kosinus pada domain yang sama. Identitas tersebut menyederhanakan penentuan nilai dan menyediakan cara langsung untuk memeriksa nilai pokok pada kedua cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan arcsec x = arccos(1/x) ketika |x| ≥ 1. Pembaca dapat menghitung nilai eksak untuk argumen istimewa serta menyajikan pendekatan radian hingga empat desimal.</p>
  <h4>Poin bahasan</h4>
  <p>Dari sec y = x diperoleh cos y = 1/x. Karena y berada pada [0, π/2) ∪ (π/2, π], sudut tersebut merupakan nilai arccos(1/x) pada range [0, π]. Oleh sebab itu, arcsec x = arccos(1/x) untuk |x| ≥ 1. Syarat domain tetap diperlukan agar 1/x berada dalam [−1, 1] (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan |x| ≥ 1, arcsec x = arccos(1/x), dengan arccos mengambil nilai pada [0, π]. Pada x = 1 diperoleh arcsec 1 = 0, sedangkan pada x = −1 diperoleh arcsec(−1) = π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasional: periksa |x| ≥ 1; hitung 1/x; tentukan sudut y = arccos(1/x) dalam [0, π]; lalu nyatakan hasil eksak jika sudut istimewa atau bulatkan hasil radian ke empat desimal. Jangan mengubah hasil menjadi derajat kecuali diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsec(−2) = arccos(−1/2) = 2π/3 ≈ 2,0944 radian. Latihan: Hitung arcsec 2√2 menggunakan identitas tersebut dan nyatakan hasil dalam radian, dibulatkan hingga empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas ini berlaku untuk x real dengan |x| ≥ 1 dan menggunakan nilai pokok arccos pada [0, π]. Turunan maupun antiturunan yang dapat diturunkan dari identitas ini diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah definisi arcsec pada subbab B serta nilai-nilai pokok arccos. Identitas ini menghubungkan perhitungan nilai pada subbab A–D dan menjadi pemeriksaan akhir bagi grafik.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menghitung arccos x alih-alih arccos(1/x); hubungan yang benar memuat kebalikan argumen. Pastikan pula |x| ≥ 1 sebelum memasukkan 1/x ke arccos.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Definisi, Grafik, dan Sifat Invers Cosecan (arccsc / csc⁻¹)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cosecan sebagai fungsi yang dibatasi pada dua interval agar inversnya terdefinisi sebagai fungsi bernilai tunggal. Uraian mencakup definisi formal arccsc, domain dan jangkauan, konstruksi grafik, sifat simetri dan kemonotonan, serta hubungannya dengan arcsin. Pemilihan cabang untuk keperluan kalkulus, turunan, dan antiturunan tidak dibahas.</p>
  <details>
  <summary><h3>A. Pembatasan domain cosecan pada [−π/2, 0) ∪ (0, π/2]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa cosecan dibatasi pada dua interval yang tidak memuat titik nol. Pembatasan tersebut membuat setiap nilai keluaran cosecan memiliki tepat satu sudut asal pada domain yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan domain pembatasan cosecan dan menjelaskan alasan titik 0 dikeluarkan. Pembaca juga dapat menentukan apakah sudut tertentu termasuk dalam domain tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi cosecan dinyatakan sebagai csc θ = 1/sin θ, sehingga tidak terdefinisi ketika sin θ = 0. Pada interval [−π/2, 0) ∪ (0, π/2], cosecan bernilai monoton turun pada masing-masing bagian dan mencakup nilai keluaran yang diperlukan untuk invers pada |x| ≥ 1. Pembatasan domain dan jangkauan ini menjadi dasar pendefinisian invers cosecan sebagai fungsi (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan θ ∈ ℝ. Cosecan didefinisikan oleh csc θ = 1/sin θ untuk sin θ ≠ 0. Untuk mendefinisikan invers bernilai tunggal, sudut dibatasi pada S = [−π/2, 0) ∪ (0, π/2], dengan 0 dikeluarkan karena sin 0 = 0; pada S, jangkauan csc adalah (−∞, −1] ∪ [1, ∞).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S = [−π/2, 0) ∪ (0, π/2]; csc θ = 1/sin θ. Prosedur: periksa apakah θ berada pada S; jika θ = 0, csc θ tidak terdefinisi; jika θ ∈ S, hitung sin θ lalu ambil kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: θ = π/6 berada pada (0, π/2], sehingga csc(π/6) = 1/sin(π/6) = 1/(1/2) = 2. Sebaliknya, θ = 0 tidak termasuk S dan csc 0 tidak terdefinisi. Latihan: Tentukan apakah θ = −π/3 termasuk S dan hitung csc(−π/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menetapkan pembatasan domain dan jangkauan cosecan untuk membangun invers bernilai tunggal. Pembahasan pemilihan cabang untuk kalkulus serta turunan dan antiturunan diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman sinus, cosecan, dan nilai sudut istimewa. Pembatasan ini digunakan pada Subbab B untuk merumuskan definisi formal arccsc.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan θ = 0 karena menganggap intervalnya menyambung; padahal 0 dikeluarkan dan cosecan tidak terdefinisi di sana. Periksa keanggotaan sudut pada S sebelum menghitung nilai cosecan.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal y = arccsc x ⇔ csc y = x dengan |x| ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan arccsc sebagai invers cosecan pada pembatasan domain yang telah ditetapkan. Domain masukan dan jangkauan keluaran dinyatakan secara eksplisit agar notasi invers tidak tertukar dengan kebalikan cosecan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan definisi arccsc menggunakan hubungan ekuivalen dengan cosecan beserta domain dan jangkauannya. Pembaca dapat menentukan sudut pokok untuk masukan numerik yang memenuhi |x| ≥ 1.</p>
  <h4>Poin bahasan</h4>
  <p>Arccsc x adalah sudut y pada S yang cosecannya sama dengan x, sehingga y = arccsc x ⇔ csc y = x. Domain arccsc ialah (−∞, −1] ∪ [1, ∞), sedangkan jangkauannya S = [−π/2, 0) ∪ (0, π/2]. Notasi csc⁻¹ x menyatakan fungsi invers cosecan, bukan 1/(csc x) (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan |x| ≥ 1, y = arccsc x jika dan hanya jika y ∈ [−π/2, 0) ∪ (0, π/2] dan csc y = x. Dengan demikian, domain arccsc adalah (−∞, −1] ∪ [1, ∞), dan jangkauannya [−π/2, 0) ∪ (0, π/2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>y = arccsc x ⇔ csc y = x, dengan |x| ≥ 1 dan y ∈ S. Prosedur: pastikan |x| ≥ 1; cari sudut y ∈ S yang memenuhi sin y = 1/x; nyatakan sudut itu sebagai arccsc x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 2, syarat |2| ≥ 1 terpenuhi. Karena sin(π/6) = 1/2, maka csc(π/6) = 2 dan arccsc 2 = π/6 rad = 0,5236 rad (dibulatkan ke empat angka desimal). Latihan: Tentukan arccsc(−2) dalam radian dan derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi ini hanya berlaku untuk masukan real dengan |x| ≥ 1 dan keluaran pada jangkauan yang dinyatakan. Tidak dibahas penggunaan arccsc dalam turunan atau antiturunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan pembatasan domain cosecan pada Subbab A. Definisi formal tersebut menjadi acuan untuk menggambar dua cabang grafik pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membaca csc⁻¹ x sebagai 1/csc x, yang bukan arti notasi fungsi invers. Hindari kekeliruan dengan selalu memeriksa hubungan csc(arccsc x) = x.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi dua cabang grafik dengan asimptot horizontal y = 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun grafik arccsc dari titik-titik acuan dan jangkauannya. Bentuk grafik terdiri atas dua cabang terpisah yang mendekati sumbu horizontal ketika nilai mutlak masukan membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi titik ujung dan jangkauan kedua cabang grafik arccsc. Pembaca dapat menjelaskan perilaku grafik terhadap garis y = 0 tanpa menganggap garis tersebut bagian dari grafik.</p>
  <h4>Poin bahasan</h4>
  <p>Grafik arccsc memiliki domain x ≤ −1 atau x ≥ 1 dan jangkauan [−π/2, 0) ∪ (0, π/2]. Cabang kiri berawal di (−1, −π/2), sedangkan cabang kanan berawal di (1, π/2). Ketika |x| membesar, nilai arccsc x mendekati 0, sehingga y = 0 merupakan asimtot horizontal dan tidak dicapai oleh grafik (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik arccsc adalah himpunan pasangan (x, y) ∈ ℝ² yang memenuhi y = arccsc x. Grafik terdiri atas cabang pada x ≤ −1 dengan −π/2 ≤ y &lt; 0 dan cabang pada x ≥ 1 dengan 0 &lt; y ≤ π/2; garis y = 0 merupakan asimtot horizontal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik ujung: arccsc(−1) = −π/2 dan arccsc 1 = π/2. Titik acuan: arccsc(−2) = −π/6 dan arccsc 2 = π/6. Prosedur menggambar: tandai titik ujung dan titik acuan, gambar cabang pada x ≤ −1 dan x ≥ 1 sesuai arah perubahannya, lalu tunjukkan y = 0 sebagai asimtot yang tidak dicapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 2, sin y = 1/2 pada jangkauan arccsc memberikan y = π/6 = 0,5236 rad = 30°. Jadi titik (2, 0,5236) berada pada cabang kanan; titik itu terletak di atas y = 0. Latihan: Tentukan koordinat titik grafik arccsc untuk x = −2 dalam radian, lalu nyatakan pendekatannya terhadap asimtot.</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik dibahas pada domain real arccsc dan tidak diperluas ke masukan dengan −1 &lt; x &lt; 1. Asimtot dijelaskan secara kualitatif; analisis berbasis kalkulus berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pembuatan grafik memerlukan definisi dan jangkauan pada Subbab B serta nilai sudut istimewa. Grafik ini membantu memvisualisasikan sifat ganjil dan kemonotonan pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggambar grafik pada seluruh sumbu x atau memasukkan titik dengan y = 0. Gunakan domain x ≤ −1 atau x ≥ 1 dan ingat bahwa y = 0 hanya didekati.</p>
  </details>
  <details>
  <summary><h3>D. Sifat ganjil arccsc(−x) = −arccsc x dan kemonotonan turun tiap cabang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan simetri terhadap titik asal dan arah perubahan nilai arccsc pada masing-masing interval domain. Sifat-sifat tersebut dapat diperiksa melalui definisi, nilai sudut, dan grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan sifat ganjil untuk mengubah arccsc(−x) menjadi −arccsc x pada domain yang sah. Pembaca dapat menjelaskan kemonotonan turun pada cabang kiri dan kanan dengan membandingkan masukan dan keluaran.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk |x| ≥ 1, arccsc(−x) = −arccsc x, sehingga grafik simetris terhadap titik asal. Pada cabang kanan, ketika x bertambah dari 1, nilai arccsc x turun dari π/2 menuju 0. Pada cabang kiri, ketika x bertambah dari −∞ menuju −1, nilai arccsc x turun dari nilai yang mendekati 0 menuju −π/2; jadi tiap cabang monoton turun (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi arccsc bersifat ganjil jika arccsc(−x) = −arccsc x untuk setiap x dalam domainnya, yaitu x ∈ (−∞, −1] ∪ [1, ∞). Fungsi monoton turun pada suatu cabang apabila x₁ &lt; x₂ pada cabang tersebut mengakibatkan arccsc x₁ &gt; arccsc x₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>arccsc(−x) = −arccsc x untuk |x| ≥ 1. Kemonotonan: jika 1 ≤ x₁ &lt; x₂, maka arccsc x₁ &gt; arccsc x₂; jika x₁ &lt; x₂ ≤ −1, maka arccsc x₁ &gt; arccsc x₂. Prosedur: pastikan kedua masukan berada pada cabang yang sama, lalu bandingkan urutan masukan dan sudut keluarannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arccsc(−2) = −arccsc 2 = −π/6 = −0,5236 rad (dibulatkan ke empat angka desimal). Pada cabang kanan, 2 &lt; 4 dan arccsc 2 = π/6 lebih besar daripada arccsc 4 = arcsin(1/4) ≈ 0,2527 rad, sehingga nilai fungsi turun saat masukan bertambah. Latihan: Gunakan sifat ganjil untuk menyatakan arccsc(−4) melalui arccsc 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Kemonotonan dibandingkan hanya pada masing-masing cabang, bukan melintasi interval yang tidak termasuk domain. Pembuktian atau penerapan yang memerlukan turunan diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Sifat ini diturunkan dari simetri cosecan dan pembatasan cabang pada Subbab A–C. Simetri dan kemonotonan mendukung pemeriksaan kesesuaian rumus pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan kemonotonan pada seluruh garis real meskipun domain terputus. Bandingkan masukan hanya dalam cabang x ≤ −1 atau x ≥ 1.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan nilai pokok arccsc x = arcsin(1/x) untuk |x| ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan arccsc dengan arcsin melalui kebalikan nilai masukan. Kesetaraan berlaku karena sudut hasil berada pada jangkauan nilai pokok yang sama dan memenuhi persamaan cosecan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan arcsin untuk menghitung arccsc pada masukan real yang memenuhi |x| ≥ 1. Pembaca dapat memeriksa hasil dengan memastikan sudutnya berada dalam jangkauan arccsc dan cosecannya sama dengan masukan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika |x| ≥ 1, maka 1/x ∈ [−1, 0) ∪ (0, 1]. Sudut arcsin(1/x) berada pada [−π/2, 0) ∪ (0, π/2], yaitu jangkauan arccsc yang ditetapkan. Karena sin(arcsin(1/x)) = 1/x, cosecan sudut tersebut sama dengan x, sehingga arccsc x = arcsin(1/x) (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan |x| ≥ 1, nilai pokok arccsc memenuhi arccsc x = arcsin(1/x), dengan arcsin mengambil nilai pada [−π/2, π/2]. Karena 1/x ≠ 0, hasilnya berada pada [−π/2, 0) ∪ (0, π/2], sesuai jangkauan arccsc.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>arccsc x = arcsin(1/x), |x| ≥ 1. Prosedur: periksa |x| ≥ 1; hitung 1/x; tentukan sudut arcsin(1/x) pada nilai pokok [−π/2, π/2]; nyatakan hasil dalam radian atau derajat sesuai kebutuhan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arccsc(−2) = arcsin(1/(−2)) = arcsin(−1/2) = −π/6 = −0,5236 rad = −30°. Sudut tersebut berada pada jangkauan arccsc dan csc(−π/6) = −2. Latihan: Hitung arccsc 4 menggunakan hubungan dengan arcsin, lalu bulatkan hasil radian ke empat angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesetaraan berlaku hanya untuk x real dengan |x| ≥ 1 dan menggunakan nilai pokok arcsin pada [−π/2, π/2]. Penerapan hubungan ini dalam perhitungan turunan atau antiturunan tidak termasuk cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Hubungan ini menggunakan definisi formal pada Subbab B dan jangkauan grafik pada Subbab C. Kesetaraan tersebut juga menyediakan cara hitung yang konsisten dengan sifat ganjil pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghitung arcsin x alih-alih arcsin(1/x), atau memakai nilai sudut di luar jangkauan nilai pokok. Balik masukan terlebih dahulu dan periksa bahwa hasil berada pada jangkauan arccsc.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Komposisi Jenis Pertama: f(f⁻¹(x)) = x dan Syarat Domainnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komposisi fungsi trigonometri dengan inversnya dalam urutan f(f⁻¹(x)), dengan perhatian pada domain invers agar identitas hanya diterapkan ketika masukan terdefinisi. Pembahasan mencakup enam pasangan fungsi, pengujian nilai di luar domain, dan penyederhanaan komposisi berargumen linear. Pemilihan cabang utama untuk keperluan kalkulus serta turunan dan antiturunannya berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Identitas tepat sin(arcsin x) = x dan cos(arccos x) = x pada [−1, 1]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan identitas komposisi sinus dengan arcsinus dan kosinus dengan arccosinus pada domain masukan yang tepat. Fokusnya ialah mengembalikan nilai x tanpa perubahan selama x berada di antara −1 dan 1, termasuk kedua ujung interval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat menyatakan domain komposisi sin(arcsin x) dan cos(arccos x), lalu mengevaluasi keduanya untuk sedikitnya dua nilai yang memenuhi syarat. Peserta didik juga dapat memeriksa apakah nilai masukan tertentu termasuk dalam domain invers terkait.</p>
  <h4>Poin bahasan</h4>
  <p>Arcsinus dan arccosinus menerima masukan pada interval [−1, 1], sehingga komposisi yang dibahas hanya terdefinisi pada interval tersebut. Karena sin(arcsin x) dan cos(arccos x) menerapkan fungsi asal pada sudut yang dihasilkan inversnya, hasilnya tepat x. Nilai x = −1 dan x = 1 termasuk domain, sedangkan nilai di luarnya tidak termasuk (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan −1 ≤ x ≤ 1, arcsin x menyatakan sudut yang sinusnya x dan arccos x menyatakan sudut yang kosinusnya x. Dengan demikian, domain kedua komposisi sin(arcsin x) dan cos(arccos x) adalah [−1, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika −1 ≤ x ≤ 1, maka sin(arcsin x) = x dan cos(arccos x) = x. Prosedur: periksa dahulu apakah −1 ≤ x ≤ 1; jika benar, hapus pasangan fungsi luar dan inversnya, lalu tulis hasil x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 3/5, nilai ini memenuhi −1 ≤ 3/5 ≤ 1. Maka sin(arcsin(3/5)) = 3/5 = 0,6 dan cos(arccos(3/5)) = 3/5 = 0,6; tidak diperlukan pembulatan. Latihan: Hitung sin(arcsin(−0,8)) dan cos(arccos(−0,8)) serta nyatakan pemeriksaan domainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas dibahas hanya untuk komposisi fungsi asal di luar inversnya dan masukan x ∈ [−1, 1]. Penentuan cabang utama untuk kalkulus, turunan, dan antiturunan diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman domain sinus, kosinus, arcsinus, dan arccosinus. Aturan pemeriksaan domain yang sama diterapkan pada pasangan tangen dan kotangen di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan identitas berlaku untuk x = 2, padahal arcsin 2 dan arccos 2 tidak terdefinisi pada bilangan real. Hindari kesalahan ini dengan memeriksa −1 ≤ x ≤ 1 sebelum menyederhanakan.</p>
  </details>
  <details>
  <summary><h3>B. Identitas tan(arctan x) = x dan cot(arccot x) = x pada seluruh ℝ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pasangan tangen–arctangen dan kotangen–arkotangen yang identitas komposisinya berlaku untuk setiap bilangan real. Perhatian diberikan pada perbedaan domain masukan pasangan ini dibandingkan pasangan sinus dan kosinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat menyatakan domain kedua komposisi sebagai ℝ dan menyederhanakan tan(arctan x) serta cot(arccot x) untuk nilai real yang diberikan. Peserta didik dapat membedakan domain tersebut dari domain komposisi pada Subbab A.</p>
  <h4>Poin bahasan</h4>
  <p>Arctan dan arccot menerima setiap bilangan real sebagai masukan, sehingga tidak ada pembatasan interval seperti pada arcsin dan arccos. Komposisi fungsi asal dengan inversnya mengembalikan masukan: tan(arctan x) = x dan cot(arccot x) = x. Identitas ini berlaku untuk semua x ∈ ℝ (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap x ∈ ℝ, arctan x adalah sudut pada nilai pokok yang tangennya x, sedangkan arccot x adalah sudut pada nilai pokok yang kotangennya x. Domain tan(arctan x) dan cot(arccot x) adalah ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x ∈ ℝ, tan(arctan x) = x dan cot(arccot x) = x. Prosedur: pastikan x merupakan bilangan real, kemudian hapus fungsi luar dan invers yang berpasangan tanpa mengubah nilai x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = −7/3, yang merupakan bilangan real, tan(arctan(−7/3)) = −7/3 dan cot(arccot(−7/3)) = −7/3; dalam desimal keduanya −2,3333 setelah pembulatan empat angka di belakang koma. Latihan: Sederhanakan tan(arctan(4,5)) dan cot(arccot(4,5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada komposisi fungsi asal dengan inversnya dan nilai real masukan. Pembahasan pemilihan cabang untuk keperluan kalkulus beserta turunan dan antiturunan menjadi bagian Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman bahwa domain fungsi invers menentukan masukan yang dapat digunakan dalam komposisi. Perbandingan berikutnya ialah pasangan secan–kosekan pada Subbab C yang domainnya dibatasi oleh |x| ≥ 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap identitas ini hanya berlaku pada [−1, 1] karena mencampuradukkannya dengan arcsin dan arccos. Periksa nama invers dan domainnya: arctan serta arccot menerima seluruh ℝ.</p>
  </details>
  <details>
  <summary><h3>C. Identitas sec(arcsec x) = x dan csc(arccsc x) = x untuk |x| ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan identitas komposisi secan–arkosekan dan kosekan–arkosekan beserta syarat masukan |x| ≥ 1. Nilai batas x = −1 dan x = 1 termasuk dalam domain, sementara bilangan di antara keduanya selain kedua batas tidak termasuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat menentukan apakah suatu x memenuhi |x| ≥ 1 dan menggunakan identitas komposisi terkait jika syarat itu terpenuhi. Peserta didik dapat mengevaluasi contoh dengan masukan positif maupun negatif yang berada dalam domain.</p>
  <h4>Poin bahasan</h4>
  <p>Domain arcsec dan arccsc sebagai fungsi real adalah {x ∈ ℝ : |x| ≥ 1}. Oleh karena itu, sec(arcsec x) dan csc(arccsc x) mengembalikan x tepat pada domain tersebut. Misalnya, sudut π/3 memiliki secan 2 dan kosekan 2/√3 (yakni 2√3/3), sesuai dengan pasangan fungsi asal dan inversnya (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan |x| ≥ 1, arcsec x adalah sudut yang secannya x dan arccsc x adalah sudut yang kosekannya x. Domain kedua komposisi sec(arcsec x) dan csc(arccsc x) ialah {x ∈ ℝ : |x| ≥ 1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika x ≤ −1 atau x ≥ 1, maka sec(arcsec x) = x dan csc(arccsc x) = x. Prosedur: hitung |x| atau periksa kedua ketaksamaan tersebut; sederhanakan komposisi hanya jika syarat |x| ≥ 1 terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 2, |2| ≥ 1 dan arcsec 2 = π/3 karena sec(π/3) = 2. Maka sec(arcsec 2) = sec(π/3) = 2. Latihan: Sederhanakan sec(arcsec(−3)) dan csc(arccsc(−2)); periksa syarat domain untuk keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas hanya dinyatakan untuk masukan real yang memenuhi |x| ≥ 1. Penetapan cabang untuk keperluan kalkulus dan pembahasan turunan atau antiturunan tidak termasuk subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman nilai mutlak dan domain fungsi invers trigonometri. Subbab D menerapkan pemeriksaan domain dengan menunjukkan akibat ketika masukan berada di luar domain invers.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menerapkan identitas pada x = 0, padahal arcsec 0 dan arccsc 0 tidak terdefinisi dalam bilangan real. Hindari kesalahan dengan menguji |x| ≥ 1 terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian keluaran tak terdefinisi saat argumen x berada di luar domain f⁻¹</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada pengujian domain sebelum menerapkan identitas komposisi. Jika x berada di luar domain invers yang digunakan, nilai komposisi tidak terdefinisi dalam bilangan real dan tidak boleh diperlakukan sebagai hasil numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat menguji keanggotaan masukan pada domain arcsin, arccos, arcsec, dan arccsc. Peserta didik dapat menandai komposisi sebagai tidak terdefinisi dalam bilangan real ketika syarat domainnya gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Komposisi f(f⁻¹(x)) = x hanya dapat digunakan apabila f⁻¹(x) terdefinisi. Untuk arcsin dan arccos, syaratnya −1 ≤ x ≤ 1; untuk arcsec dan arccsc, syaratnya |x| ≥ 1. Jika syarat tidak terpenuhi, keluaran komposisi tidak terdefinisi dalam bilangan real, bukan suatu nilai yang dapat disederhanakan menjadi x (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu komposisi f(f⁻¹(x)) terdefinisi sebagai bilangan real hanya jika x berada dalam domain f⁻¹. Jika x ∉ dom(f⁻¹), notasi f⁻¹(x), dan karenanya f(f⁻¹(x)), tidak memiliki nilai real.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji domain: untuk arcsin atau arccos, periksa −1 ≤ x ≤ 1; untuk arcsec atau arccsc, periksa x ≤ −1 atau x ≥ 1; untuk arctan atau arccot, periksa x ∈ ℝ. Jika uji gagal, tulis “tidak terdefinisi dalam ℝ”; jika lulus, sederhanakan komposisi menjadi x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 1,2, syarat arcsin adalah −1 ≤ 1,2 ≤ 1, yang salah. Maka arcsin(1,2) dan sin(arcsin(1,2)) tidak terdefinisi dalam ℝ; tidak tepat menyatakan hasil komposisinya 1,2. Latihan: Tentukan apakah cos(arccos(−1,1)) terdefinisi dalam ℝ dan jelaskan dengan uji domain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian ini membahas keterdefinisian pada bilangan real, bukan perluasan fungsi ke bilangan kompleks. Pembahasan tetap pada komposisi fungsi asal dengan inversnya dan tidak mencakup kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah mengetahui domain masing-masing invers dari Subbab A, B, dan C. Sesudah uji domain, Subbab E menggunakan syarat yang sama untuk komposisi dengan argumen linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah mengubah sin(arcsin(1,2)) menjadi 1,2 tanpa memeriksa domain arcsin. Selalu lakukan uji domain invers sebelum menghapus pasangan fungsi.</p>
  </details>
  <details>
  <summary><h3>E. Penyederhanaan ekspresi komposisi linear seperti sin(arcsin(2u − 1))</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan identitas komposisi ketika masukan invers berupa ekspresi linear dalam variabel, bukan hanya satu nilai konstan. Syarat domain diubah menjadi ketaksamaan pada variabel agar penyederhanaan hanya berlaku untuk nilai yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat menentukan himpunan nilai variabel yang membuat komposisi linear terdefinisi dan menyederhanakan komposisi pada himpunan tersebut. Peserta didik dapat membedakan hasil penyederhanaan dari syarat yang harus dipenuhi oleh variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sin(arcsin(2u − 1)), masukan arcsin adalah 2u − 1 sehingga harus memenuhi −1 ≤ 2u − 1 ≤ 1. Penyelesaian ketaksamaan memberi 0 ≤ u ≤ 1, dan hanya pada rentang itu komposisi dapat disederhanakan menjadi 2u − 1. Pemeriksaan domain sebelum substitusi mencegah penggunaan identitas di luar syaratnya (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika L(u) merupakan ekspresi linear dalam u, komposisi sin(arcsin(L(u))) terdefinisi dalam ℝ hanya apabila −1 ≤ L(u) ≤ 1; komposisi tersebut kemudian bernilai L(u). Untuk L(u) = 2u − 1, syarat domainnya adalah 0 ≤ u ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sin(arcsin(2u − 1)) = 2u − 1 untuk 0 ≤ u ≤ 1. Prosedur: tetapkan −1 ≤ 2u − 1 ≤ 1, selesaikan ketaksamaan berurutan untuk u, lalu sederhanakan komposisi pada rentang yang diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk u = 0,8, masukan inversnya 2(0,8) − 1 = 0,6, yang memenuhi −1 ≤ 0,6 ≤ 1. Jadi sin(arcsin(2(0,8) − 1)) = 0,6, tepat hingga empat angka di belakang koma. Latihan: Tentukan nilai dan syarat domain cos(arccos(3v − 2)) saat v = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada komposisi linear yang dapat disederhanakan dengan identitas fungsi asal dan inversnya serta syarat domain real. Tidak dibahas turunan, antiturunan, atau pemilihan cabang utama untuk kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah identitas dan domain pada Subbab A–C serta kemampuan menyelesaikan ketaksamaan linear. Gagasan ini menggabungkan penyederhanaan komposisi dengan pengujian domain yang telah dibahas pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menulis sin(arcsin(2u − 1)) = 2u − 1 untuk semua u ∈ ℝ. Hindari kesalahan dengan menyelesaikan −1 ≤ 2u − 1 ≤ 1 sebelum menyatakan hasil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Komposisi Jenis Kedua: f⁻¹(f(θ)) dan Reduksi ke Rentang Nilai Pokok</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komposisi fungsi invers trigonometri dengan fungsi trigonometri asal, dengan penekanan pada pengembalian nilai ke rentang nilai pokok. Pembahasan mencakup syarat identitas, reduksi sudut menggunakan sudut acuan dan kuadran, serta titik ketika komposisi tidak terdefinisi. Pemilihan cabang untuk kalkulus, turunan, dan antiturunan tidak termasuk cakupan bab ini.</p>
  <details>
  <summary><h3>A. Berlakunya arcsin(sin θ) = θ hanya ketika −π/2 ≤ θ ≤ π/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa arcsin selalu menghasilkan nilai dalam rentang nilai pokok [−π/2, π/2]. Karena itu, komposisi arcsin(sin θ) mengembalikan θ hanya ketika θ berada dalam rentang tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan domain θ yang membuat arcsin(sin θ) = θ benar. Pembaca juga dapat menghitung komposisi tersebut untuk sudut di dalam maupun di luar rentang nilai pokok.</p>
  <h4>Poin bahasan</h4>
  <p>Definisikan sin θ terlebih dahulu, lalu terapkan arcsin dengan mengingat bahwa hasilnya harus berada dalam [−π/2, π/2]. Jika θ berada di luar rentang itu, hasil komposisi merupakan sudut dalam rentang nilai pokok yang memiliki nilai sinus sama dengan sin θ. Uji hasil dengan membandingkan sinus sudut asal dan sudut hasil (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk θ ∈ ℝ, arcsin(sin θ) terdefinisi karena sin θ ∈ [−1, 1], dan hasil arcsin berada dalam [−π/2, π/2]. Identitas arcsin(sin θ) = θ berlaku tepat ketika −π/2 ≤ θ ≤ π/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika −π/2 ≤ θ ≤ π/2, maka arcsin(sin θ) = θ. Di luar rentang tersebut, cari α ∈ [−π/2, π/2] yang memenuhi sin α = sin θ; nilai komposisi adalah α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi arcsin(sin(π/4)) dan arcsin(sin(2π/3)). Karena −π/2 ≤ π/4 ≤ π/2, maka arcsin(sin(π/4)) = π/4 secara langsung. Sebaliknya, 2π/3 berada di luar [−π/2, π/2], sehingga kita hitung sin(2π/3) = √3/2 ≈ 0,8660, lalu arcsin(√3/2) = π/3 ≈ 1,0472 (bukan 2π/3). Latihan: Evaluasi arcsin(sin(−π/3)) dan arcsin(sin(5π/4)) lalu verifikasi apakah keduanya masuk dalam rentang [−π/2, π/2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada nilai sinus dan keluaran arcsin pada rentang nilai pokok, tanpa membahas turunan atau antiturunan. Identitas ini tidak boleh digunakan untuk menyimpulkan hasil sama dengan θ ketika θ berada di luar [−π/2, π/2].</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman nilai sinus pada lingkaran satuan dan rentang keluaran arcsin. Prinsip rentang nilai pokok ini menjadi dasar untuk menelaah komposisi arccos(cos θ) pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap arcsin membatalkan sin untuk setiap θ, misalnya menyatakan arcsin(sin(5π/6)) = 5π/6. Hindari kesalahan itu dengan selalu memeriksa apakah θ berada di [−π/2, π/2] dan memastikan hasil akhir berada dalam rentang keluaran arcsin.</p>
  </details>
  <details>
  <summary><h3>B. Berlakunya arccos(cos θ) = θ hanya ketika 0 ≤ θ ≤ π</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa arccos menghasilkan sudut pada [0, π], sehingga komposisi arccos(cos θ) sama dengan θ hanya pada rentang tersebut. Untuk θ di luar rentang, keluaran harus dicari kembali pada rentang nilai pokok arccos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan syarat θ agar arccos(cos θ) = θ berlaku. Pembaca dapat mengevaluasi komposisi untuk sudut negatif atau sudut yang lebih besar dari π dengan mempertahankan rentang keluaran arccos.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai cos θ berada dalam [−1, 1], sehingga arccos(cos θ) selalu terdefinisi dan hasilnya berada dalam [0, π]. Identitas langsung berlaku hanya jika θ sudah berada dalam rentang tersebut. Untuk sudut di luarnya, gunakan simetri dan periodisitas kosinus untuk mencari sudut ekuivalen dalam [0, π] (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk θ ∈ ℝ, arccos(cos θ) terdefinisi karena cos θ ∈ [−1, 1], dan hasil arccos berada dalam [0, π]. Identitas arccos(cos θ) = θ berlaku tepat ketika 0 ≤ θ ≤ π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika 0 ≤ θ ≤ π, maka arccos(cos θ) = θ. Jika θ di luar rentang itu, tentukan α ∈ [0, π] yang memenuhi cos α = cos θ; nilai komposisi adalah α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: θ = −π/3 berada di luar [0, π]. Karena cos(−π/3) = 1/2, maka arccos(cos(−π/3)) = arccos(1/2) = π/3 ≈ 1,0472 radian, bukan −π/3. Latihan: Hitung arccos(cos(4π/3)) dan nyatakan hasil dalam radian serta pembulatan empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas komposisi nilai dan rentang keluaran arccos, bukan pemilihan cabang untuk keperluan kalkulus. Nilai θ di luar [0, π] tidak dapat langsung dipertahankan sebagai hasil arccos.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah mengetahui nilai kosinus dan rentang nilai pokok arccos. Konsep pembatasan keluaran yang sama digunakan pada subbab C untuk fungsi arctan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menyatakan arccos(cos(−π/3)) = −π/3, padahal arccos tidak menghasilkan nilai negatif. Periksa rentang [0, π] sebelum menerima hasil komposisi.</p>
  </details>
  <details>
  <summary><h3>C. Berlakunya arctan(tan θ) = θ hanya ketika −π/2 &lt; θ &lt; π/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan komposisi arctan(tan θ) dengan rentang nilai pokok arctan, yaitu (−π/2, π/2). Selain membatasi identitas langsung, pembahasan memperhatikan bahwa tan θ tidak terdefinisi pada sudut ganjil kelipatan π/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan rentang θ tempat arctan(tan θ) = θ berlaku. Pembaca dapat mereduksi sudut lain yang tan-nya terdefinisi ke rentang nilai pokok arctan.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi arctan menerima setiap bilangan real dan menghasilkan sudut dalam (−π/2, π/2). Komposisi arctan(tan θ) hanya dapat dihitung jika tan θ terdefinisi, yakni jika θ bukan π/2 + kπ untuk k ∈ ℤ. Identitas langsung berlaku ketika θ berada dalam rentang terbuka nilai pokok (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk θ ∈ ℝ dengan θ ≠ π/2 + kπ untuk setiap k ∈ ℤ, arctan(tan θ) terdefinisi dan bernilai dalam (−π/2, π/2). Identitas arctan(tan θ) = θ berlaku tepat ketika −π/2 &lt; θ &lt; π/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika −π/2 &lt; θ &lt; π/2, maka arctan(tan θ) = θ. Jika θ berada di luar rentang ini tetapi tan θ terdefinisi, cari α ∈ (−π/2, π/2) dengan tan α = tan θ; kesamaan sudut berlaku modulo π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk θ = 3π/4, tan(3π/4) = −1, sehingga arctan(tan(3π/4)) = arctan(−1) = −π/4 ≈ −0,7854 radian; hasilnya bukan 3π/4. Latihan: Hitung arctan(tan(5π/6)) dan nyatakan hasil dalam radian serta pembulatan empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Komposisi tidak dibahas pada θ = π/2 + kπ karena tan θ tidak terdefinisi di sana. Cakupan hanya mencakup definisi, rentang, dan evaluasi nilai, tanpa turunan atau antiturunan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman periodisitas tangen dan rentang keluaran arctan. Prosedur reduksi yang lebih terstruktur dengan sudut acuan dan kuadran dijelaskan pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai identitas pembatalan tanpa memeriksa rentang atau domain tangen. Hindari dengan memeriksa bahwa tan θ terdefinisi dan bahwa hasil arctan berada dalam (−π/2, π/2).</p>
  </details>
  <details>
  <summary><h3>D. Prosedur reduksi sudut di luar rentang pokok memakai sudut acuan dan kuadran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun langkah operasional untuk mengubah sudut di luar rentang nilai pokok menjadi sudut yang memiliki nilai trigonometri sama. Penentuan kuadran dan tanda nilai fungsi digunakan agar sudut hasil tidak keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan sudut acuan dan kuadran untuk mereduksi sudut di luar rentang pokok bagi sinus, kosinus, dan tangen. Pembaca dapat memeriksa hasil reduksi melalui fungsi trigonometri asal dan rentang keluaran fungsi invers.</p>
  <h4>Poin bahasan</h4>
  <p>Kurangi atau tambahkan kelipatan periode yang sesuai untuk memperoleh sudut koterminal yang mudah dianalisis. Tentukan kuadran sudut tersebut, sudut acuannya, serta tanda fungsi trigonometri yang relevan. Pilih sudut akhir dalam rentang nilai pokok fungsi invers dan verifikasi nilai trigonometrinya (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut acuan adalah sudut lancip antara sisi akhir suatu sudut dan sumbu-x. Sudut koterminal berbeda sebesar 2kπ untuk sinus dan kosinus, serta sebesar kπ untuk kesamaan nilai tangen, dengan k ∈ ℤ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: 1) identifikasi fungsi dan rentang nilai pokok inversnya; 2) reduksi sudut menggunakan periodisitas; 3) tentukan kuadran dan sudut acuan; 4) cocokkan tanda nilai fungsi; 5) pilih sudut hasil dalam rentang nilai pokok; 6) verifikasi dengan substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reduksi arcsin(sin(7π/6)). Sudut 7π/6 berada di kuadran III dengan sudut acuan π/6, dan sin(7π/6) = −1/2. Karena hasil arcsin harus berada dalam [−π/2, π/2], hasilnya −π/6 ≈ −0,5236 radian. Latihan: Reduksi arccos(cos(5π/3)) dan nyatakan hasil dalam radian serta pembulatan empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini hanya menentukan nilai komposisi melalui sifat sudut, kuadran, dan rentang nilai pokok. Prosedur ini tidak memilih cabang untuk kalkulus dan tidak mencakup turunan ataupun antiturunan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah periode fungsi trigonometri, nilai pada sudut istimewa, serta tanda fungsi pada tiap kuadran. Prosedur ini diterapkan secara khusus pada contoh jebakan di subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah mempertahankan tanda positif dari sudut acuan tanpa melihat kuadran, misalnya menetapkan sin(7π/6) = 1/2. Tentukan kuadran terlebih dahulu, lalu cocokkan tanda dan rentang hasil invers.</p>
  </details>
  <details>
  <summary><h3>E. Analisis contoh jebakan seperti arcsin(sin(5π/6)) dan arccos(cos(−π/3))</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan sudut asal dengan sudut hasil komposisi untuk memperlihatkan jebakan pembatalan langsung. Kedua contoh menuntut pemeriksaan rentang nilai pokok sebelum hasil ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung dan menjelaskan mengapa arcsin(sin(5π/6)) dan arccos(cos(−π/3)) tidak mengembalikan sudut asal. Pembaca dapat menerapkan pemeriksaan rentang untuk menolak jawaban yang berada di luar rentang keluaran invers.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk arcsin(sin(5π/6)), nilai sinusnya 1/2 dan hasil arcsin harus berada dalam [−π/2, π/2]. Untuk arccos(cos(−π/3)), nilai kosinusnya 1/2 dan hasil arccos harus berada dalam [0, π]. Kedua perhitungan menunjukkan bahwa keluaran invers ditentukan oleh rentang nilai pokok, bukan oleh sudut asal (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh jebakan adalah komposisi f⁻¹(f(θ)) ketika θ berada di luar rentang nilai pokok f⁻¹. Dalam keadaan itu, hasilnya merupakan nilai ekuivalen yang berada di rentang keluaran f⁻¹, bukan selalu θ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>arcsin(sin(5π/6)) = arcsin(1/2) = π/6. arccos(cos(−π/3)) = arccos(1/2) = π/3. Pada setiap komposisi, hitung fungsi dalam terlebih dahulu, lalu terapkan invers dan periksa rentang hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(sin(5π/6)) = arcsin(1/2) = π/6 ≈ 0,5236 radian, sedangkan arccos(cos(−π/3)) = arccos(1/2) = π/3 ≈ 1,0472 radian. Dalam kedua kasus, hasil berbeda dari sudut asal karena masing-masing harus berada dalam rentang nilai pokok inversnya. Latihan: Hitung arccos(cos(−2π/3)) dan tuliskan hasil dalam radian serta pembulatan empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh dibatasi pada evaluasi nilai dan alasan rentang, bukan pembuktian identitas untuk seluruh sudut atau analisis kalkulus. Sudut hasil harus dinyatakan dalam rentang nilai pokok invers yang bersangkutan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah identitas nilai sinus dan kosinus sudut istimewa serta rentang invers pada subbab A dan B. Pemeriksaan domain yang lebih mendasar dilanjutkan pada subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menyamakan hasil pertama dengan 5π/6 atau hasil kedua dengan −π/3 hanya karena fungsi trigonometri dan invers tampak saling membatalkan. Hitung nilai fungsi dalam dahulu, kemudian pastikan sudut keluaran berada pada rentang invers.</p>
  </details>
  <details>
  <summary><h3>F. Kasus batas ketakterdefinisi pada arctan(tan(π/2)) dan arcsec(sec(π/2))</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan komposisi yang bernilai dari komposisi yang tidak terdefinisi akibat fungsi di bagian dalam tidak memiliki nilai. Perhatian khusus diberikan pada tangen dan sekan di π/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa arctan(tan(π/2)) dan arcsec(sec(π/2)) tidak terdefinisi. Pembaca dapat memeriksa domain fungsi bagian dalam sebelum menerapkan fungsi invers.</p>
  <h4>Poin bahasan</h4>
  <p>Pada θ = π/2, cos θ = 0 sehingga tan θ = sin θ/cos θ tidak terdefinisi. Sekan juga tidak terdefinisi karena sec θ = 1/cos θ, sehingga arcsec(sec(π/2)) tidak dapat dihitung. Jangan menafsirkan komposisi tersebut sebagai nilai batas atau sebagai hasil pembatalan formal (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tan θ terdefinisi hanya ketika cos θ ≠ 0. Fungsi sec θ = 1/cos θ juga mensyaratkan cos θ ≠ 0; domain arcsec adalah {x ∈ ℝ: x ≤ −1 atau x ≥ 1}. Pada θ = π/2, tan θ dan sec θ tidak terdefinisi, sehingga kedua komposisi yang disebutkan tidak terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>cos(π/2) = 0, maka tan(π/2) tidak terdefinisi dan sec(π/2) tidak terdefinisi. Oleh sebab itu, arctan(tan(π/2)) tidak terdefinisi dan arcsec(sec(π/2)) tidak terdefinisi; periksa domain fungsi bagian dalam sebelum menerapkan invers.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk θ = π/2, cos θ = 0. Maka tan(π/2) = sin(π/2)/0 tidak terdefinisi dan sec(π/2) = 1/0 tidak terdefinisi; akibatnya arctan(tan(π/2)) dan arcsec(sec(π/2)) sama-sama tidak terdefinisi, bukan nilai numerik yang dapat dibulatkan. Latihan: Tentukan apakah arctan(tan(π)) dan arcsec(sec(π)) terdefinisi, lalu hitung nilainya jika terdefinisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketakterdefinisian pada π/2 dibahas berdasarkan domain fungsi, bukan melalui pendekatan limit. Tidak dibahas analisis kalkulus atau perilaku fungsi di sekitar titik tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah definisi tangen dan sekan sebagai hasil bagi yang melibatkan cos θ serta domain arcsec. Pengetahuan domain ini melengkapi prosedur reduksi sudut pada subbab D dan mencegah pembatalan yang tidak sah.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menulis arctan(tan(π/2)) = π/2 karena menganggap fungsi saling membatalkan. Periksa dahulu apakah tan(π/2) terdefinisi; jika fungsi bagian dalam tidak terdefinisi, seluruh komposisi juga tidak terdefinisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Komposisi Silang Aljabar: f(g⁻¹(x)) Menggunakan Segitiga Siku-Siku</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas evaluasi komposisi silang yang melibatkan fungsi trigonometri dan fungsi invers trigonometri bernilai pokok, dengan segitiga siku-siku sebagai alat untuk menghubungkan rasio sisi dan nilai fungsi. Cakupannya meliputi konstruksi segitiga, pengaruh tanda dan kuadran, domain identitas, serta penyederhanaan bentuk pecahan dan aljabar; pemilihan cabang untuk kalkulus, turunan, dan antiturunan tidak dibahas.</p>
  <details>
  <summary><h3>A. Metode konstruksi segitiga referensi untuk argumen x &gt; 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan nilai positif sebagai rasio sisi segitiga siku-siku setelah sudut invers ditetapkan pada nilai pokok. Fokusnya ialah menentukan sisi yang belum diketahui dan membaca rasio trigonometri yang diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah nilai seperti arcsin x atau arctan x menjadi segitiga siku-siku dengan sisi positif. Pembaca juga dapat menghitung komposisi silang terkait dan membulatkan hasil numeriknya dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk arcsin x, tetapkan sin θ = x sehingga sisi depan dan hipotenusa dapat dipilih berbanding x:1. Untuk arccos x, gunakan cos θ = x dan pilih sisi samping serta hipotenusa berbanding x:1; untuk arctan x, gunakan tan θ = x dan pilih sisi depan serta samping berbanding x:1. Teorema Pythagoras melengkapi sisi ketiga, lalu rasio yang sesuai memberikan nilai komposisi. Konstruksi ini berlaku langsung untuk x positif dalam domain masing-masing fungsi invers (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan 0 &lt; x ≤ 1, θ = arcsin x berarti θ ∈ [−π/2, π/2] dan sin θ = x; θ = arccos x berarti θ ∈ [0, π] dan cos θ = x; θ = arctan x berarti θ ∈ (−π/2, π/2) dan tan θ = x. Segitiga referensi memiliki sisi positif yang merepresentasikan rasio trigonometri tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: tentukan fungsi invers dan rasionya; pilih sisi-sisi dalam perbandingan yang sesuai; hitung sisi ketiga dengan a² + b² = c²; lalu gunakan rasio yang diminta. Contoh pola: sin θ = x → depan = x, hipotenusa = 1, samping = √(1 − x²); tan θ = x → depan = x, samping = 1, hipotenusa = √(1 + x²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung cos(arcsin(0,6)). Ambil θ = arcsin(0,6), sehingga sisi depan = 0,6 dan hipotenusa = 1. Sisi samping = √(1 − 0,6²) = √0,64 = 0,8; jadi cos θ = 0,8. Karena arcsin(0,6) ≈ 36,8699°, hasilnya 0,8000. Latihan: Untuk θ = arctan(0,75), gunakan segitiga referensi untuk menentukan sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Segitiga referensi di sini memakai sisi positif dan digunakan untuk argumen x &gt; 0 yang berada dalam domain fungsi invers terkait. Penanganan tanda ketika x &lt; 0 dibahas pada subbab B; turunan dan antiturunan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman rasio sinus, kosinus, tangen, dan teorema Pythagoras. Subbab B memperluas prosedur ini dengan memperhatikan tanda nilai dan kuadran sudut.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menempatkan x sebagai sisi yang salah, misalnya menjadikan x sisi samping untuk sin θ. Cocokkan dahulu rasio yang diberikan dengan definisi sisi depan, samping, dan hipotenusa sebelum memakai teorema Pythagoras.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan tanda kuadran ketika argumen x &lt; 0 pada arcsin, arccos, arctan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana tanda argumen negatif menentukan tanda sisi berarah dan kuadran sudut nilai pokok. Perbedaan rentang nilai pokok ketiga fungsi invers digunakan agar tanda hasil komposisi tidak ditentukan hanya dari panjang sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan rentang sudut nilai pokok untuk arcsin x, arccos x, dan arctan x ketika x &lt; 0. Pembaca dapat menggunakan tanda kuadran untuk mengevaluasi rasio trigonometri komposisi dengan benar.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk −1 ≤ x kurang dari 0, arcsin x berada di kuadran IV sehingga sinusnya negatif, sedangkan kosinusnya positif. Arccos x berada di kuadran II sehingga kosinusnya negatif dan sinusnya positif. Untuk x kurang dari 0, arctan x berada di kuadran IV, dengan tangen negatif dan kosinus positif; tanda rasio harus disesuaikan dengan kuadran nilai pokok (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pokok arcsin x adalah θ ∈ [−π/2, π/2] dengan sin θ = x dan domain x ∈ [−1, 1]. Nilai pokok arccos x adalah θ ∈ [0, π] dengan cos θ = x dan domain x ∈ [−1, 1]. Nilai pokok arctan x adalah θ ∈ (−π/2, π/2) dengan tan θ = x dan domain x ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk −1 ≤ x &lt; 0: sin(arcsin x) = x dan cos(arcsin x) = √(1 − x²) ≥ 0. Selain itu, cos(arccos x) = x dan sin(arccos x) = √(1 − x²) ≥ 0. Untuk x &lt; 0, tan(arctan x) = x, sin(arctan x) = x/√(1 + x²) &lt; 0, dan cos(arctan x) = 1/√(1 + x²) &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tentukan sin(arctan(−3/4)). Sudut arctan(−3/4) berada di kuadran IV; ambil sisi depan = −3, sisi samping = 4, dan hipotenusa = 5. Maka sin(arctan(−3/4)) = −3/5 = −0,6000. Latihan: Tentukan tanda dan nilai cos(arcsin(−0,8)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada rentang nilai pokok yang dinyatakan dan tanda fungsi trigonometri di kuadran terkait. Tidak dibahas pemilihan cabang alternatif untuk keperluan kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan cara membangun segitiga referensi, sedangkan subbab ini menambahkan tanda sisi berarah dan kuadran. Pemahaman tanda tersebut menjadi dasar untuk identitas dan domain pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memberi nilai negatif pada panjang hipotenusa atau menganggap semua rasio dalam kuadran IV negatif. Panjang sisi tetap positif; tanda hasil ditentukan oleh fungsi trigonometri dan kuadran sudut.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi bentuk seperti cos(arcsin x) = √(1 − x²) dan domain berlakunya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan komposisi kosinus dengan arcsin melalui segitiga referensi dan teorema Pythagoras. Penekanan diberikan pada domain argumen dan alasan akar yang dipilih bernilai tidak negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan identitas cos(arcsin x) = √(1 − x²) untuk seluruh domainnya. Pembaca dapat menguji apakah nilai x tertentu sah sebelum menyederhanakan ekspresi.</p>
  <h4>Poin bahasan</h4>
  <p>Misalkan θ = arcsin x, maka sin θ = x dan θ berada pada [−π/2, π/2]. Identitas sin² θ + cos² θ = 1 menghasilkan cos² θ = 1 − x². Karena kosinus tidak negatif pada rentang nilai pokok arcsin, akar yang dipilih adalah akar positif atau nol, sehingga identitas berlaku untuk −1 ≤ x ≤ 1 (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain cos(arcsin x) adalah x ∈ [−1, 1], sebab arcsin hanya terdefinisi untuk masukan tersebut. Untuk setiap x dalam domain itu, cos(arcsin x) = √(1 − x²), dengan akar kuadrat utama yang bernilai ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan θ = arcsin x; tulis sin θ = x; gunakan cos² θ = 1 − sin² θ = 1 − x²; ambil cos θ = √(1 − x²) karena θ ∈ [−π/2, π/2]. Maka cos(arcsin x) = √(1 − x²), −1 ≤ x ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung cos(arcsin(−0,8)). Karena −0,8 ∈ [−1, 1], hasilnya √(1 − (−0,8)²) = √0,36 = 0,6000. Sudut arcsin(−0,8) ≈ −53,1301°, dan kosinusnya positif sesuai kuadran IV. Latihan: Hitung cos(arcsin(0,28)) hingga empat angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas hanya berlaku jika masukan arcsin berada pada [−1, 1], dan akar yang digunakan ialah akar utama nonnegatif. Bab ini tidak membahas turunan atau integral dari ekspresi tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menjelaskan mengapa kosinus bernilai nonnegatif pada rentang nilai pokok arcsin. Subbab D menerapkan konstruksi serupa pada komposisi dengan arctan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menulis ±√(1 − x²) tanpa mempertimbangkan rentang arcsin. Gunakan rentang [−π/2, π/2] untuk memastikan cos(arcsin x) ≥ 0 dan periksa domain sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi bentuk sin(arctan x) = x/√(1 + x²) dan sec(arctan x) = √(1 + x²)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan tangen suatu sudut dengan sinus dan secan melalui segitiga siku-siku. Domain arctan yang mencakup semua bilangan real memungkinkan identitas digunakan untuk setiap x ∈ ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperoleh sin(arctan x) dan sec(arctan x) dari segitiga referensi untuk sembarang bilangan real x. Pembaca dapat mempertahankan tanda sinus dan menentukan tanda secan sesuai rentang nilai pokok.</p>
  <h4>Poin bahasan</h4>
  <p>Tetapkan θ = arctan x sehingga tan θ = x = x/1. Pilih sisi depan bertanda x, sisi samping positif 1, dan hipotenusa √(1 + x²); panjang hipotenusa selalu positif. Dengan demikian sin θ = x/√(1 + x²) dan cos θ = 1/√(1 + x²), sehingga sec θ = √(1 + x²). Rentang arctan memastikan kosinus positif untuk semua x ∈ ℝ (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap x ∈ ℝ, θ = arctan x adalah sudut dalam (−π/2, π/2) yang memenuhi tan θ = x. Sec θ didefinisikan sebagai 1/cos θ; nilai sin dan sec pada komposisi ini masing-masing adalah x/√(1 + x²) dan √(1 + x²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan θ = arctan x. Dari tan θ = depan/samping = x/1, hipotenusa = √(x² + 1²) = √(1 + x²). Maka sin(arctan x) = x/√(1 + x²), cos(arctan x) = 1/√(1 + x²), dan sec(arctan x) = √(1 + x²), untuk x ∈ ℝ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung sin(arctan(−5/12)) dan sec(arctan(−5/12)). Segitiga memiliki depan = −5, samping = 12, dan hipotenusa = 13. Jadi sinus = −5/13 ≈ −0,3846 dan secan = 13/12 ≈ 1,0833; sudutnya ≈ −22,6199°. Latihan: Hitung sin(arctan(7)) hingga empat angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk semua x ∈ ℝ karena domain arctan tidak terbatas. Pembahasan secan di sini terbatas pada komposisi tersebut dan tidak mencakup penerapan kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C menunjukkan penggunaan teorema Pythagoras pada arcsin, sedangkan subbab ini menerapkannya pada arctan. Hasilnya menjadi perangkat untuk menyederhanakan ekspresi pecahan dan variabel aljabar pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghilangkan tanda negatif x pada pembilang sin(arctan x), atau memberi tanda negatif pada sec(arctan x) hanya karena x negatif. Pertahankan tanda x pada sinus dan gunakan fakta bahwa kosinus serta secan positif dalam rentang nilai pokok arctan.</p>
  </details>
  <details>
  <summary><h3>E. Penyederhanaan komposisi silang dengan argumen pecahan dan variabel aljabar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan identitas komposisi dan aturan domain untuk menyederhanakan argumen berbentuk pecahan atau ekspresi aljabar. Pembaca diarahkan untuk memeriksa pembatas variabel sebelum memilih akar dan menghilangkan tanda kurung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyederhanakan komposisi silang dengan argumen numerik pecahan dan variabel aljabar. Pembaca dapat menyatakan pembatas domain yang menjamin setiap fungsi invers dan akar terdefinisi.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk cos(arcsin u), ganti x dengan u dalam √(1 − x²), dengan syarat −1 ≤ u ≤ 1. Untuk sin(arctan u), hasilnya u/√(1 + u²), yang terdefinisi untuk setiap u ∈ ℝ. Pada arccos dan arcsin, perhatikan rentang nilai pokok sebelum menetapkan tanda; jika u berupa pecahan, sederhanakan kuadrat dan akar hanya setelah domain diperiksa (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi silang adalah bentuk f(g⁻¹(u)) yang menggabungkan fungsi trigonometri f dengan fungsi invers trigonometri bernilai pokok g⁻¹. Jika u = p/q, penyebut q harus ≠ 0; jika u menjadi masukan arcsin atau arccos, harus berlaku −1 ≤ u ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan: (1) tentukan masukan u dan syarat penyebut; (2) periksa domain fungsi invers; (3) substitusikan identitas, misalnya cos(arcsin u) = √(1 − u²) atau sin(arctan u) = u/√(1 + u²); (4) sederhanakan pecahan dan akar; (5) pilih tanda berdasarkan rentang nilai pokok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan cos(arcsin(3/5)). Karena 3/5 ∈ [−1, 1], hasilnya √(1 − (3/5)²) = √(16/25) = 4/5 = 0,8000; sudut arcsin(3/5) ≈ 36,8699°. Latihan: Sederhanakan sin(arctan(5/12)) dan berikan hasil desimal hingga empat angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan hanya sah jika semua masukan memenuhi domain fungsi invers, penyebut tidak nol, dan akar yang muncul terdefinisi. Pembahasan tetap pada identitas aljabar dan nilai pokok; turunan serta antiturunan diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan konstruksi segitiga pada A dan aturan tanda pada B, serta identitas yang diturunkan pada C dan D. Keterampilan pemeriksaan domain dan penyederhanaan menjadi bekal untuk mempelajari sifat fungsi invers trigonometri lebih lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyederhanakan √(1 − u²) sebelum memastikan |u| ≤ 1, atau mengubah √(16/25) menjadi ±4/5. Periksa domain terlebih dahulu dan ingat bahwa simbol √ menyatakan akar utama nonnegatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Identitas Nilai Pokok Antar Fungsi Invers Trigonometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembuktian dan penggunaan identitas nilai pokok antara pasangan fungsi invers trigonometri, dengan memperhatikan domain, rentang nilai pokok, dan tanda sudut. Cakupan dibatasi pada definisi, grafik, serta sifat nilai pokok; pemilihan cabang untuk kalkulus, turunan, dan antiturunan tidak dibahas dan diserahkan kepada Buku 07.</p>
  <details>
  <summary><h3>A. Pembuktian identitas komplementer arcsin x + arccos x = π/2 untuk |x| ≤ 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan hubungan komplementer melalui definisi nilai pokok arcsin dan arccos. Perhatian utama diberikan pada domain bersama dan sudut-sudut yang jumlahnya π/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan identitas arcsin x + arccos x = π/2 untuk setiap x ∈ ℝ dengan |x| ≤ 1. Pembaca juga dapat menggunakan identitas tersebut untuk menghitung salah satu nilai ketika nilai yang lain diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Tetapkan θ = arcsin x, sehingga θ ∈ [−π/2, π/2] dan sin θ = x. Karena cos(π/2 − θ) = sin θ dan π/2 − θ ∈ [0, π], definisi arccos memberi arccos x = π/2 − θ. Maka arcsin x + arccos x = π/2 pada seluruh domain bersama [−1, 1] (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan −1 ≤ x ≤ 1, arcsin x adalah satu-satunya θ ∈ [−π/2, π/2] yang memenuhi sin θ = x, sedangkan arccos x adalah satu-satunya φ ∈ [0, π] yang memenuhi cos φ = x. Simbol |x| menyatakan nilai mutlak x dan π adalah konstanta sudut setengah putaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>−1 ≤ x ≤ 1; tetapkan θ = arcsin x, maka sin θ = x dan −π/2 ≤ θ ≤ π/2. Selanjutnya, 0 ≤ π/2 − θ ≤ π dan cos(π/2 − θ) = sin θ = x, sehingga arccos x = π/2 − θ dan arcsin x + arccos x = π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 0,6, arcsin(0,6) ≈ 0,6435 rad dan arccos(0,6) ≈ 0,9273 rad. Jumlahnya 0,6435 + 0,9273 = 1,5708 rad, yaitu π/2 hingga pembulatan empat desimal. Latihan: Hitung arccos(−0,8) jika arcsin(−0,8) ≈ −0,9273 rad, lalu periksa identitas komplementernya.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas berlaku hanya untuk x ∈ [−1, 1], yaitu domain bersama arcsin dan arccos. Pembahasan tidak mencakup turunan atau antiturunan fungsi-fungsi tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah definisi nilai pokok sinus dan kosinus serta identitas sudut komplementer. Hasil ini menjadi pola pembuktian bagi identitas pada subbab B dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap rentang arccos sama dengan rentang arcsin; arccos memiliki rentang [0, π]. Periksa bahwa π/2 − θ berada dalam rentang arccos sebelum menyimpulkan kesamaan.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian identitas arctan x + arccot x = π/2 untuk setiap x ∈ ℝ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan identitas dengan konvensi nilai pokok arccot x ∈ (0, π). Penetapan konvensi tersebut penting agar identitas berlaku untuk x positif, nol, maupun negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan arctan x + arccot x = π/2 untuk setiap x ∈ ℝ menggunakan rentang nilai pokok yang dinyatakan. Pembaca dapat menentukan arccot x dari arctan x tanpa keliru memilih sudut.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk x ∈ ℝ, tetapkan θ = arctan x sehingga −π/2 kurang dari θ kurang dari π/2 dan tan θ = x. Sudut π/2 − θ berada di (0, π), dan cot(π/2 − θ) = tan θ = x; berdasarkan nilai pokok arccot, diperoleh arccot x = π/2 − θ. Jadi jumlah kedua nilai pokok itu adalah π/2 (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap x ∈ ℝ, arctan x adalah satu-satunya θ ∈ (−π/2, π/2) dengan tan θ = x. Dalam subbab ini, arccot x ditetapkan sebagai satu-satunya φ ∈ (0, π) dengan cot φ = x; konvensi rentang ini merupakan bagian dari definisi yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil x ∈ ℝ dan θ = arctan x. Maka −π/2 &lt; θ &lt; π/2, sehingga 0 &lt; π/2 − θ &lt; π; cot(π/2 − θ) = tan θ = x. Dengan definisi arccot pada rentang (0, π), arccot x = π/2 − arctan x, jadi arctan x + arccot x = π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 1, arctan 1 = π/4 ≈ 0,7854 rad. Karena arccot 1 berada di (0, π) dan cot(π/4) = 1, arccot 1 = π/4 ≈ 0,7854 rad; jumlahnya 1,5708 rad. Latihan: Tentukan arccot(−1) dan verifikasi jumlahnya dengan arctan(−1).</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas ini bergantung pada konvensi arccot dengan rentang (0, π); konvensi lain dapat mengubah bentuk hubungan nilai pokok. Subbab ini tidak membahas kalkulus atau pemilihan cabang untuk keperluan kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah definisi tangen dan kotangen serta nilai pokok arctan dan arccot. Penalaran tentang rentang sudut berlanjut pada identitas arcsec dan arccsc di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah memakai arccot(−1) = −π/4, padahal menurut konvensi subbab ini arccot(−1) = 3π/4. Hindari kesalahan tersebut dengan selalu memeriksa rentang (0, π) sebelum menentukan nilai arccot.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian identitas arcsec x + arccsc x = π/2 untuk |x| ≥ 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan identitas komplementer arcsec dan arccsc dengan rentang nilai pokok yang ditentukan secara eksplisit. Pembuktian mencakup kedua bagian domain, yakni x ≥ 1 dan x ≤ −1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan identitas arcsec x + arccsc x = π/2 pada domain |x| ≥ 1. Pembaca dapat memeriksa validitas nilai pokok pada kasus x positif maupun negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan rentang arcsec [0, π] dengan π/2 dikecualikan, serta rentang arccsc [−π/2, 0) ∪ (0, π/2]. Untuk |x| ≥ 1, tetapkan θ = arcsec x; maka cos θ = 1/x dan θ berada di kuadran I atau II. Sudut π/2 − θ berada dalam rentang arccsc dan csc(π/2 − θ) = 1/cos θ = x, sehingga arccsc x = π/2 − θ (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan |x| ≥ 1, arcsec x adalah sudut θ ∈ [0, π], θ ≠ π/2, yang memenuhi sec θ = x; arccsc x adalah sudut φ ∈ [−π/2, 0) ∪ (0, π/2] yang memenuhi csc φ = x. Domain bersama kedua fungsi adalah (−∞, −1] ∪ [1, ∞).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk |x| ≥ 1, tetapkan θ = arcsec x, sehingga cos θ = 1/x. Karena θ ∈ [0, π] dan θ ≠ π/2, sudut φ = π/2 − θ berada dalam rentang arccsc; csc φ = 1/sin(π/2 − θ) = 1/cos θ = x. Jadi arccsc x = π/2 − arcsec x dan arcsec x + arccsc x = π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 2, arcsec 2 = π/3 ≈ 1,0472 rad dan arccsc 2 = π/6 ≈ 0,5236 rad. Jumlahnya 1,5708 rad, yaitu π/2 hingga pembulatan empat desimal. Latihan: Tentukan arcsec(−2) dan arccsc(−2), kemudian periksa jumlah nilai pokoknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas hanya berlaku pada domain bersama |x| ≥ 1, dan nilai pokok mengikuti rentang yang dinyatakan dalam definisi. Tidak dibahas turunan, antiturunan, maupun penggunaan identitas ini dalam kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah hubungan sec θ = 1/cos θ, csc θ = 1/sin θ, dan rentang nilai pokok. Kasus tanda pada domain terpisah ini menjadi penghubung menuju pembahasan tanda pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memperlakukan arcsec dan arccsc seolah-olah keduanya memiliki rentang yang sama, sehingga kasus x negatif menghasilkan sudut yang salah. Periksa rentang masing-masing fungsi, khususnya saat x ≤ −1.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan penjumlahan arctan x + arctan(1/x) = ±π/2 bergantung tanda x</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa jumlah arctan x dan arctan(1/x) bergantung pada tanda x. Kasus x = 0 dikecualikan karena 1/x tidak terdefinisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan dan membuktikan hubungan penjumlahan arctan untuk x &gt; 0 dan x &lt; 0 secara terpisah. Pembaca dapat menghitung jumlahnya dengan nilai pokok tanpa mengabaikan tanda.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk x lebih dari 0, θ = arctan x berada di (0, π/2) dan tan(π/2 − θ) = 1/x; karena π/2 − θ berada dalam rentang arctan, arctan(1/x) = π/2 − θ. Untuk x kurang dari 0, θ berada di (−π/2, 0), sehingga −π/2 − θ berada dalam rentang arctan dan tan(−π/2 − θ) = 1/x. Akibatnya, jumlahnya π/2 untuk x lebih dari 0 dan −π/2 untuk x kurang dari 0 (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi arctan memetakan setiap bilangan riil ke sudut nilai pokok dalam (−π/2, π/2). Ekspresi arctan(1/x) terdefinisi untuk x ∈ ℝ dengan x ≠ 0; tanda ± ditentukan oleh tanda x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x ∈ ℝ dan x ≠ 0: jika x &gt; 0, arctan x + arctan(1/x) = π/2; jika x &lt; 0, arctan x + arctan(1/x) = −π/2. Prosedur: tentukan tanda x, pilih rumus yang sesuai, lalu pastikan kedua sudut berada dalam rentang (−π/2, π/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = −2, arctan(−2) ≈ −1,1071 rad dan arctan(−1/2) ≈ −0,4636 rad. Jumlahnya −1,5707 rad, yang menjadi −1,5708 rad apabila jumlah dihitung dari nilai tak dibulatkan; hasil tepatnya −π/2. Latihan: Hitung arctan 3 + arctan(1/3) dan nyatakan hasilnya dalam radian serta hingga empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan hanya berlaku untuk x ≠ 0 karena 1/x tidak terdefinisi saat x = 0. Pembahasan terbatas pada nilai pokok arctan dan tidak menggunakan turunan atau antiturunan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah rentang nilai pokok arctan dan identitas tangen sudut komplemen. Pemilahan kasus tanda ini mendukung penyederhanaan ekspresi nilai pokok pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang sering terjadi adalah memakai π/2 untuk x negatif; misalnya, saat x = −2 jumlahnya −π/2, bukan π/2. Tentukan tanda x sebelum menerapkan rumus.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi identitas komplementer dalam penyederhanaan ekspresi nilai pokok</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan identitas komplementer untuk menyederhanakan ekspresi dan memeriksa hasil terhadap domain serta rentang nilai pokok. Contoh mencakup pasangan arcsin–arccos, arctan–arccot, dan arcsec–arccsc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyederhanakan ekspresi yang memuat pasangan fungsi invers dengan mengubah satu fungsi menjadi selisih dari π/2. Pembaca dapat menjelaskan syarat domain dan konvensi rentang yang mendasari setiap penyederhanaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada domain bersama, ganti arccos x dengan π/2 − arcsin x atau sebaliknya; untuk arctan dan arccot, gunakan rentang arccot (0, π) yang telah ditetapkan. Pasangan arcsec dan arccsc dapat disederhanakan dengan identitasnya jika |x| ≥ 1 dan rentang nilainya sesuai. Untuk ekspresi yang melibatkan 1/x, periksa x ≠ 0 dan gunakan tanda x sebelum menerapkan hubungan pada subbab D (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan ekspresi nilai pokok adalah penggantian ekspresi dengan bentuk setara yang mempertahankan domain, nilai, serta rentang nilai pokok fungsi yang terlibat. Variabel x harus memenuhi domain setiap fungsi dalam ekspresi; misalnya, |x| ≤ 1 untuk arcsin x dan arccos x, serta |x| ≥ 1 untuk arcsec x dan arccsc x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan arcsin x + arccos x = π/2 untuk |x| ≤ 1; arctan x + arccot x = π/2 untuk x ∈ ℝ dengan rentang arccot (0, π); dan arcsec x + arccsc x = π/2 untuk |x| ≥ 1 dengan rentang nilai pokok pada subbab C. Untuk arctan x + arctan(1/x), gunakan π/2 jika x &gt; 0 dan −π/2 jika x &lt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 0,6, arccos(0,6) − arcsin(0,6) = π/2 − 2 arcsin(0,6). Karena arcsin(0,6) ≈ 0,6435 rad, hasilnya ≈ 1,5708 − 1,2870 = 0,2838 rad. Latihan: Sederhanakan arccos(−0,8) + arcsin(−0,8) dan nyatakan hasilnya hingga empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan hanya sah jika semua argumen berada dalam domain fungsi terkait dan rentang nilai pokok yang digunakan konsisten. Pemilihan cabang untuk kalkulus, turunan, dan antiturunan diserahkan kepada Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pembuktian identitas pada subbab A–D serta penguasaan domain dan rentang nilai pokok. Subbab ini merangkum penerapan identitas sebagai bekal untuk bab selanjutnya tentang sifat fungsi invers trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah mengubah arctan x + arctan(1/x) menjadi π/2 tanpa memeriksa tanda x; untuk x &lt; 0 hasilnya −π/2. Hindari kesalahan dengan mencatat domain, tanda argumen, dan rentang nilai pokok sebelum menyederhanakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Transformasi Grafik Fungsi Invers Trigonometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perubahan grafik fungsi invers trigonometri melalui pergeseran, peregangan, refleksi, dan transformasi linear, dengan perhatian pada domain, rentang, asimtot, serta titik kunci. Pembahasan dibatasi pada nilai pokok dan penalaran grafik tanpa turunan maupun integral. Bab ini menyiapkan penggunaan kurva invers trigonometri sebagai model terbatas, sedangkan pemilihan cabang utama untuk kalkulus dan penerapan turunannya menjadi bagian Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Pergeseran horizontal dan vertikal pada y = arcsin(x − h) + k dan arccos</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pengaruh parameter h dan k terhadap grafik arcsin dan arccos nilai pokok. Domain dan rentang ditentukan dengan menggeser domain serta rentang dasar, bukan dengan mengubah cabang nilai pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan domain dan rentang y = arcsin(x − h) + k serta y = arccos(x − h) + k. Pembaca juga dapat menghitung titik kunci hasil pergeseran dengan ketepatan sudut yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Grafik arcsin(x) memiliki domain [−1, 1] dan rentang [−π/2, π/2], sedangkan arccos(x) memiliki domain [−1, 1] dan rentang [0, π]. Penggantian x dengan x − h menggeser grafik sejauh h satuan ke kanan jika h positif, sementara penambahan k menggeser grafik sejauh k satuan secara vertikal. Domain baru diperoleh dari syarat −1 ≤ x − h ≤ 1, sedangkan rentang baru bergeser sebesar k. Sifat nilai pokok dan grafik dasar fungsi invers trigonometri menjadi landasan analisis ini (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk h, k ∈ ℝ, fungsi y = arcsin(x − h) + k mempunyai domain [h − 1, h + 1] dan rentang [k − π/2, k + π/2]. Fungsi y = arccos(x − h) + k mempunyai domain [h − 1, h + 1] dan rentang [k, k + π]. Notasi arcsin dan arccos menyatakan nilai pokok fungsi invers sinus dan kosinus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran horizontal: (u, f(u)) → (u + h, f(u)); pergeseran vertikal: (u, f(u)) → (u, f(u) + k). Untuk arcsin, titik dasar (−1, −π/2), (0, 0), (1, π/2) menjadi (h − 1, k − π/2), (h, k), (h + 1, k + π/2). Untuk arccos, titik dasar (−1, π), (0, π/2), (1, 0) menjadi (h − 1, k + π), (h, k + π/2), (h + 1, k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = arcsin(x − 2) + π/6, domainnya diperoleh dari −1 ≤ x − 2 ≤ 1, sehingga 1 ≤ x ≤ 3. Rentangnya [π/6 − π/2, π/6 + π/2] = [−π/3, 2π/3]. Titik dasar (−1, −π/2), (0, 0), (1, π/2) berpindah menjadi (1, −π/3), (2, 0,5236), (3, 2π/3). Latihan: Tentukan domain, rentang, dan tiga titik kunci y = arccos(x + 1) − π/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan arcsin dan arccos pada nilai pokok, dengan domain fungsi asal dibatasi pada [−1, 1]. Pemilihan cabang untuk keperluan kalkulus serta turunan dan antiturunan tidak dibahas dan diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman domain, rentang, dan titik kunci grafik dasar arcsin serta arccos. Hasil pergeseran ini menjadi dasar untuk memahami peregangan dan refleksi pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggeser rentang arcsin dengan mengubah domain, atau menggeser kedua koordinat titik dengan arah yang sama. Hindari kekeliruan dengan menerapkan perubahan x → x + h pada absis dan y → y + k pada ordinat.</p>
  </details>
  <details>
  <summary><h3>B. Peregangan dan refleksi amplitudo sudut pada y = A·arctan(Bx)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan peran A dan B dalam mengubah skala vertikal, skala horizontal, serta orientasi grafik arctan. Analisis menekankan nilai pokok arctan dan batas grafiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan domain, rentang, arah perubahan, dan asimtot horizontal y = A·arctan(Bx) untuk A, B ∈ ℝ dengan AB ≠ 0. Pembaca dapat menghitung nilai fungsi pada masukan tertentu serta membedakan efek tanda A dan B.</p>
  <h4>Poin bahasan</h4>
  <p>Domain arctan adalah ℝ dan rentang nilai pokoknya adalah (−π/2, π/2). Faktor A mengalikan semua ordinat sehingga mengubah skala vertikal dan, jika negatif, merefleksikan grafik terhadap sumbu x. Faktor B mengubah skala horizontal dengan faktor 1/|B| dan, jika negatif, merefleksikan grafik terhadap sumbu y; perilaku asimtot horizontal ditentukan oleh tanda A dan besar A (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A, B ∈ ℝ dengan A ≠ 0 dan B ≠ 0, fungsi g(x) = A·arctan(Bx) mempunyai domain ℝ dan rentang (−|A|π/2, |A|π/2). Nilai pokok arctan(Bx) berada dalam (−π/2, π/2); kedua batas rentang g merupakan asimtot horizontal dan tidak dicapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik dasar (u, arctan(u)) berpeta menjadi (u/B, A·arctan(u)). Pilih titik u = −1, 0, 1 sehingga sudut dasarnya berturut-turut −π/4, 0, π/4. Asimtot horizontal: y = Aπ/2 dan y = −Aπ/2; jika B &gt; 0 grafik naik untuk A &gt; 0 dan turun untuk A &lt; 0, sedangkan jika B &lt; 0 orientasi tersebut terbalik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = −2·arctan(3x), domainnya ℝ dan rentangnya (−π, π). Titik dasar u = −1, 0, 1 berubah menjadi (−1/3, π/2), (0, 0), (1/3, −π/2). Asimtot horizontalnya y = π dan y = −π; grafik turun karena A &lt; 0 dan B &gt; 0. Latihan: Tentukan domain, rentang, asimtot horizontal, dan tiga titik hasil transformasi y = 3·arctan(2x).</p>
  <h4>Batas Cakupan</h4>
  <p>Peregangan yang dibahas hanya transformasi grafik, bukan penentuan cabang lain dari fungsi invers tangen. Turunan, integral, dan penggunaan asimtot dalam kalkulus berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah mengenali domain, rentang, dan grafik dasar arctan. Aturan pemetaan titik pada subbab ini mendukung pembahasan domain, rentang, serta asimtot transformasi linear di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa B memperbesar ordinat atau bahwa faktor negatif mengubah asimtot menjadi garis yang dicapai. Periksa pemetaan absis u/B, ordinat A·arctan(u), dan sifat asimtot yang tidak pernah dicapai.</p>
  </details>
  <details>
  <summary><h3>C. Perubahan domain, rentang, dan asimptot horizontal akibat transformasi linear</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum dampak transformasi linear pada domain dan rentang grafik invers trigonometri serta membedakan asimtot arctan dari batas domain arcsin dan arccos. Perhatian diberikan pada kasus faktor skala nol dan bukan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan domain dan rentang fungsi y = A·f(B(x − h)) + k untuk f berupa arcsin, arccos, atau arctan. Pembaca dapat menetapkan asimtot horizontal hasil transformasi arctan dan menjelaskan kapan batas grafik bukan asimtot.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk B ≠ 0, syarat bahwa masukan B(x − h) berada dalam domain f menentukan domain baru. Transformasi ordinat A·f(·) + k menghasilkan rentang yang diperoleh dengan mengalikan rentang dasar dengan A lalu menggesernya sebesar k, dengan urutan ujung rentang dibalik jika A kurang dari 0. Pada arctan, asimtot horizontal y = ±π/2 berubah menjadi y = k ± Aπ/2 sebagai pasangan garis, sedangkan batas ujung domain arcsin dan arccos bukan asimtot horizontal (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan g(x) = A·f(B(x − h)) + k dengan A, B, h, k ∈ ℝ dan B ≠ 0. Jika domain f adalah D, domain g adalah {x ∈ ℝ : B(x − h) ∈ D}. Rentang g adalah {A·t + k : t ∈ R}, dengan R rentang f; jika f = arctan dan A ≠ 0, asimtot horizontalnya adalah y = k − Aπ/2 dan y = k + Aπ/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f = arcsin atau arccos: −1 ≤ B(x − h) ≤ 1, sehingga h − 1/|B| ≤ x ≤ h + 1/|B|. Rentang arcsin: [k − |A|π/2, k + |A|π/2]; rentang arccos: [min(k, k + Aπ), max(k, k + Aπ)]. Untuk f = arctan, domain ℝ dan rentang (min(k − Aπ/2, k + Aπ/2), max(k − Aπ/2, k + Aπ/2)); asimtotnya y = k ± Aπ/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: g(x) = 2·arcsin(3(x − 1)) − 1. Syarat −1 ≤ 3(x − 1) ≤ 1 memberi 2/3 ≤ x ≤ 4/3. Rentang g adalah [−1 − π, −1 + π], yaitu [−4,1416, 2,1416] setelah pembulatan empat desimal. Grafik memiliki titik ujung, bukan asimtot horizontal. Latihan: Tentukan domain, rentang, dan asimtot horizontal y = −2·arctan(4(x + 1)) + 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus domain interval di atas mengasumsikan B ≠ 0; jika B = 0, fungsi masukan menjadi konstan dan harus diperiksa terpisah terhadap domain f. Tidak dibahas perilaku limit atau konsep asimtot dalam kerangka kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah transformasi horizontal dan vertikal pada subbab A serta peregangan dan refleksi pada subbab B. Rumus interval dan rentang ini digunakan untuk memeriksa titik kunci hasil transformasi tiga langkah di subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai faktor B, bukan 1/|B|, untuk lebar domain, atau menukar rentang tanpa memperhatikan tanda A. Gunakan syarat −1 ≤ B(x − h) ≤ 1 dan urutkan kembali kedua ujung rentang setelah transformasi.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan titik kunci hasil transformasi tiga langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan prosedur sistematis untuk memetakan titik kunci dari grafik invers trigonometri dasar melalui skala horizontal, pergeseran, lalu transformasi vertikal. Titik yang dipilih harus berasal dari domain nilai pokok fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan sekurang-kurangnya tiga titik kunci untuk fungsi berbentuk y = A·f(B(x − h)) + k. Pembaca dapat memeriksa hasil koordinat dan kelayakannya terhadap domain serta rentang fungsi.</p>
  <h4>Poin bahasan</h4>
  <p>Mulailah dengan memilih titik (u, f(u)) pada grafik dasar yang sudut atau nilainya diketahui, misalnya titik untuk arctan dengan u = −1, 0, 1. Jika B ≠ 0, pemetaan absis menjadi x = h + u/B; pemetaan ordinat menjadi y = A·f(u) + k. Urutan ini menjaga agar skala horizontal tidak tertukar dengan skala vertikal dan tetap berlaku untuk refleksi ketika A atau B negatif (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g(x) = A·f(B(x − h)) + k dengan B ≠ 0, setiap titik dasar (u, f(u)) berpeta menjadi (h + u/B, A·f(u) + k). Titik kunci adalah titik pada grafik dasar yang dipilih karena nilai f(u) diketahui secara tepat atau dapat dihitung dengan akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tiga langkah: 1) pilih titik dasar (u, f(u)); 2) ubah absis menjadi h + u/B; 3) ubah ordinat menjadi A·f(u) + k. Untuk f = arctan gunakan u = −1, 0, 1 dengan f(u) = −π/4, 0, π/4. Untuk f = arcsin atau arccos, pilih u = −1, 0, 1 dan gunakan nilai pokoknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk g(x) = −2·arctan(3(x − 1)) + 0,5, titik dasar arctan (−1, −π/4), (0, 0), (1, π/4) berpeta menjadi (2/3, 2·π/4 + 0,5), (1, 0,5), (4/3, −2·π/4 + 0,5). Dengan π ≈ 3,1416, titik-titiknya adalah (0,6667, 2,0708), (1,0000, 0,5000), (1,3333, −1,0708). Latihan: Petakan titik dasar u = −1, 0, 1 untuk y = 2·arctan(2(x + 1)) − 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini menentukan koordinat titik, bukan membuat sketsa berskala atau membuktikan sifat grafik dengan kalkulus. Nilai yang digunakan harus tetap konsisten dengan nilai pokok fungsi invers trigonometri.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah tabel nilai pokok fungsi dasar serta aturan transformasi dan domain pada subbab A–C. Titik-titik hasilnya dapat digunakan untuk membangun model kurva terbatas pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengubah absis menjadi h + Bu, padahal harus h + u/B, atau mengalikan ordinat sebelum menerapkan pergeseran k. Terapkan rumus koordinat lengkap pada setiap titik dan periksa kembali substitusinya ke fungsi.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan transformasi untuk memodelkan kurva jenuh (saturasi) terbatas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan transformasi arctan untuk membangun model dengan nilai keluaran yang mendekati dua batas jenuh. Parameter model ditafsirkan melalui titik tengah, skala keluaran, dan lokasi perubahan kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun model jenuh berbentuk y = k + A·arctan(B(x − h)) dari batas keluaran dan parameter skala yang diberikan. Pembaca dapat menghitung keluaran pada masukan tertentu serta menentukan kedua nilai jenuhnya.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang arctan yang terbatas membuat transformasi y = k + A·arctan(B(x − h)) memiliki dua batas keluaran jenuh, yaitu k − |A|π/2 dan k + |A|π/2. Parameter k menentukan titik tengah kedua batas, sedangkan |A| menentukan setengah jarak antara batas atas dan bawah. Parameter h menggeser pusat kurva dan |B| mengatur skala horizontal; model ini cocok untuk respons terbatas yang berubah mulus, bukan untuk menyatakan bahwa batas jenuh tercapai pada masukan berhingga (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model kurva jenuh arctan adalah S(x) = k + A·arctan(B(x − h)), dengan A, B, h, k ∈ ℝ dan B ≠ 0. Nilai jenuhnya adalah k − |A|π/2 dan k + |A|π/2, sedangkan S(h) = k; domain model adalah ℝ dan rentangnya terbuka di antara kedua nilai jenuh jika A ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk model: S(x) = k + A·arctan(B(x − h)). Nilai pusat: S(h) = k. Batas jenuh: Smin = k − |A|π/2 dan Smax = k + |A|π/2. Untuk menghitung keluaran, tentukan z = B(x − h), lalu hitung S(x) = k + A·arctan(z); bulatkan hasil akhir sesuai ketelitian yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model S(x) = 2 + (3/π)·arctan(2(x − 4)) mempunyai nilai jenuh bawah 2 − 1,5 = 0,5 dan nilai jenuh atas 2 + 1,5 = 3,5. Pada x = 4,5, argumen arctan adalah 1 sehingga S(4,5) = 2 + (3/π)(π/4) = 2,75, atau 2,7500 hingga empat desimal. Latihan: Untuk S(x) = 1 + (2/π)·arctan(3(x − 2)), tentukan kedua nilai jenuh dan S(2,3333) hingga empat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini merupakan pemodelan matematis dengan arctan dan tidak menjamin kecocokan empiris tanpa data. Pembahasan tidak menggunakan turunan atau integral untuk menganalisis laju perubahan maupun luas.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah rentang dan asimtot arctan pada subbab B–C serta pemetaan titik pada subbab D. Model ini menerapkan transformasi grafik pada contoh respons terbatas tanpa memasuki materi kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap nilai jenuh tercapai saat x = h atau menggunakan A sebagai jarak penuh antara batas. Nilai pusat adalah k, sedangkan jarak dari pusat ke setiap batas adalah |A|π/2; kedua batas hanya didekati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Persamaan Sederhana yang Memuat Fungsi Invers Trigonometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyelesaian persamaan yang memuat fungsi invers trigonometri pada nilai pokok, dengan perhatian pada domain, rentang, dan keabsahan solusi. Materi mencakup persamaan satu suku maupun beberapa suku serta penggunaan kemonotonan untuk menilai ketunggalan akar. Pemilihan cabang utama untuk kalkulus, turunan, dan antiturunan tidak dibahas di sini dan diserahkan kepada Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Penyelesaian persamaan dasar f⁻¹(ax + b) = c dengan syarat domain c</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyelesaikan persamaan dengan menerapkan fungsi langsung pada kedua ruas, setelah memastikan c berada dalam rentang nilai pokok fungsi invers. Domain argumen fungsi invers tetap harus diperiksa pada solusi yang diperoleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat menentukan syarat nilai c dan menyelesaikan persamaan f⁻¹(ax + b) = c untuk fungsi trigonometri invers pada nilai pokok. Peserta didik dapat memeriksa apakah solusi memenuhi domain argumennya.</p>
  <h4>Poin bahasan</h4>
  <p>Dijelaskan bahwa f⁻¹(ax + b) = c dapat diubah menjadi ax + b = f(c) hanya jika c berada dalam domain f⁻¹, yaitu rentang nilai pokok f. Untuk arcsin, syaratnya −π/2 ≤ c ≤ π/2, sedangkan untuk arccos syaratnya 0 ≤ c ≤ π. Nilai x hasil penyelesaian kemudian diuji terhadap domain argumen, misalnya −1 ≤ ax + b ≤ 1 untuk arcsin dan arccos (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi trigonometri f yang dibatasi pada cabang nilai pokok dan memiliki invers f⁻¹, persamaan f⁻¹(ax + b) = c memiliki solusi hanya jika c ∈ ran(f⁻¹) = dom(f). Di sini a, b, c, x ∈ ℝ dan a ≠ 0; solusi juga harus memenuhi ax + b ∈ dom(f⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan apakah c ∈ dom(f); (2) ubah f⁻¹(ax + b) = c menjadi ax + b = f(c); (3) selesaikan x = (f(c) − b)/a; (4) periksa ax + b ∈ dom(f⁻¹). Untuk arcsin, −1 ≤ ax + b ≤ 1; untuk arccos, −1 ≤ ax + b ≤ 1; untuk arctan, ax + b ∈ ℝ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selesaikan arccos(2x − 1) = π/3. Karena 0 ≤ π/3 ≤ π, konstanta berada dalam rentang nilai pokok arccos. Maka 2x − 1 = cos(π/3) = 1/2, sehingga x = 3/4 = 0,7500. Pemeriksaan domain memberi 2(3/4) − 1 = 1/2 ∈ [−1, 1], jadi solusi sah. Latihan: Selesaikan arcsin(3x + 1) = π/6 dan periksa domain argumennya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada penyelesaian persamaan dasar dan pemeriksaan domain serta rentang nilai pokok. Pemilihan cabang utama untuk keperluan kalkulus, turunan, dan antiturunan menjadi materi Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman definisi, domain, rentang, dan nilai pokok arcsin, arccos, serta arctan. Pemeriksaan rentang pada subbab ini menjadi dasar untuk menghindari solusi palsu pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah langsung menerapkan fungsi trigonometri tanpa memastikan c berada dalam rentang nilai pokok, atau tidak memeriksa domain argumen setelah memperoleh x. Hindari keduanya dengan memeriksa syarat rentang sebelum menyelesaikan dan syarat domain sesudahnya.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian solusi palsu ketika konstanta c di luar rentang nilai pokok</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa menerapkan fungsi trigonometri pada kedua ruas tidak selalu menghasilkan persamaan yang setara jika konstanta berada di luar rentang fungsi invers. Setiap kandidat harus diuji kembali pada persamaan semula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat mengenali konstanta yang berada di luar rentang nilai pokok fungsi invers. Peserta didik dapat membedakan kandidat hasil manipulasi aljabar dari solusi persamaan semula.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang nilai pokok arcsin adalah [−π/2, π/2], arccos adalah [0, π], dan arctan adalah (−π/2, π/2). Jika konstanta c berada di luar rentang tersebut, persamaan f⁻¹(g(x)) = c tidak memiliki solusi, meskipun penerapan fungsi trigonometri dapat menghasilkan kandidat. Kandidat yang muncul dari langkah tersebut bukan solusi kecuali memenuhi persamaan semula (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi palsu adalah nilai x yang memenuhi persamaan hasil manipulasi, tetapi tidak memenuhi persamaan awal. Untuk f⁻¹(g(x)) = c, jika c ∉ ran(f⁻¹), himpunan solusinya kosong, yaitu ∅, tanpa memandang kandidat yang diperoleh dari penerapan f pada kedua ruas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji rentang terlebih dahulu: jika c ∉ ran(f⁻¹), simpulkan tidak ada solusi. Jika tetap dilakukan manipulasi, peroleh kandidat dari g(x) = f(c), lalu substitusikan setiap kandidat ke f⁻¹(g(x)) = c dan periksa domain g(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selesaikan arcsin(2x) = π. Karena π ∉ [−π/2, π/2], persamaan tidak memiliki solusi. Jika kedua ruas dikenai sinus, diperoleh 2x = sin π = 0 sehingga kandidat x = 0; tetapi arcsin(0) = 0 ≠ π, jadi kandidat itu palsu. Latihan: Tentukan solusi arctan(2x − 1) = π dan jelaskan apakah manipulasi dengan tangen menghasilkan solusi sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengujian solusi dalam persamaan bernilai pokok, bukan penyelesaian persamaan trigonometrik umum dengan periode. Identitas periodik tidak mengubah rentang yang ditetapkan bagi fungsi invers.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah mengetahui rentang nilai pokok setiap fungsi invers dan prosedur pemeriksaan solusi. Prinsip substitusi kembali digunakan pula ketika persamaan memuat dua suku invers pada Subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menerima x = 0 dari arcsin(2x) = π setelah memperoleh 2x = sin π. Substitusikan kembali: arcsin(0) = 0, bukan π, sehingga x = 0 harus ditolak.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan dua suku seperti arcsin x + arccos(2x) = π/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan hubungan antara arcsin dan arccos untuk mengubah persamaan dua suku menjadi persamaan yang lebih sederhana. Domain bersama kedua suku diperiksa sebelum kesimpulan diambil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat menggunakan identitas arcsin u + arccos u = π/2 pada domain yang sesuai. Peserta didik dapat menyelesaikan persamaan dua suku dengan argumen berbeda dan memeriksa solusi pada persamaan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk −1 ≤ u ≤ 1 berlaku arcsin u + arccos u = π/2. Pada persamaan arcsin x + arccos(2x) = π/2, domain bersama mensyaratkan −1 ≤ x ≤ 1 dan −1 ≤ 2x ≤ 1, sehingga −1/2 ≤ x ≤ 1/2. Identitas dapat digunakan dengan menyamakan argumen hanya setelah bentuk suku dan domain diperiksa (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan dua suku invers adalah persamaan yang melibatkan penjumlahan atau pengurangan dua nilai fungsi trigonometri invers. Untuk arcsin x + arccos(2x), domain bersama adalah himpunan x ∈ ℝ yang memenuhi −1 ≤ x ≤ 1 dan −1 ≤ 2x ≤ 1, yaitu [−1/2, 1/2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identitas nilai pokok: arcsin u + arccos u = π/2 untuk −1 ≤ u ≤ 1. Prosedur: (1) tentukan domain bersama; (2) gunakan identitas hanya jika argumennya sama; (3) sederhanakan persamaan; (4) uji hasil pada persamaan semula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selesaikan arcsin x + arccos(2x) = π/2. Dari identitas arcsin x + arccos x = π/2, persamaan ini mensyaratkan arccos(2x) = arccos x. Karena arccos bersifat satu-satu pada [−1, 1], diperoleh 2x = x, sehingga x = 0. Nilai ini berada dalam domain bersama [−1/2, 1/2], dan kedua ruas bernilai π/2. Latihan: Selesaikan arcsin x + arccos(3x) = π/2 dengan memeriksa domain bersama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada identitas nilai pokok dan persamaan dua suku yang dapat disederhanakan melalui hubungan arcsin dan arccos. Tidak dibahas metode numerik untuk persamaan yang tidak dapat diselesaikan secara eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah identitas arcsin u + arccos u = π/2 serta penentuan domain gabungan. Pemeriksaan domain dan solusi palsu menghubungkan subbab ini dengan Subbab B, sedangkan penggabungan sudut arctan dibahas pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menyamakan argumen arccos(2x) dan arccos x sebelum memperhatikan domain persamaan. Tentukan domain bersama terlebih dahulu, lalu gunakan sifat satu-satu arccos hanya pada argumen yang berada di [−1, 1].</p>
  </details>
  <details>
  <summary><h3>D. Persamaan melibatkan arctan a + arctan b = c dengan verifikasi kuadran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penjumlahan dua sudut arctan melalui rumus tangen jumlah sudut. Karena rumus tersebut tidak menentukan sudut secara tunggal, hasilnya harus disesuaikan dengan kuadran dan rentang sudut yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat mengubah persamaan penjumlahan dua arctan menjadi persamaan aljabar dengan rumus tangen jumlah sudut. Peserta didik dapat memeriksa kuadran dan menguji solusi pada persamaan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk A = arctan a dan B = arctan b, berlaku tan(A + B) = (a + b)/(1 − ab) jika 1 − ab ≠ 0. Rentang A dan B masing-masing adalah (−π/2, π/2), sehingga jumlahnya berada dalam (−π, π). Nilai tangen saja tidak menentukan sudut; tanda dan kuadran jumlah harus diperiksa, termasuk keadaan 1 − ab = 0 (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b ∈ ℝ, sudut A = arctan a dan B = arctan b berada dalam (−π/2, π/2). Persamaan arctan a + arctan b = c menuntut c = A + B, dengan c ∈ (−π, π), dan tidak cukup dipenuhi hanya oleh tan c = (a + b)/(1 − ab).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika 1 − ab ≠ 0, gunakan tan c = (a + b)/(1 − ab), lalu periksa tanda sin(A + B) = (a + b)/√((1 + a²)(1 + b²)) dan cos(A + B) = (1 − ab)/√((1 + a²)(1 + b²)) untuk menentukan kuadran. Jika 1 − ab = 0, jumlahnya dapat bernilai π/2 atau −π/2; tentukan tandanya dari a + b dan verifikasi pada persamaan semula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selesaikan arctan x + arctan(1/2) = π/4. Rumus tangen memberi (x + 1/2)/(1 − x/2) = 1, sehingga x + 1/2 = 1 − x/2 dan x = 1/3. Untuk x = 1/3, kedua sudut positif dan jumlahnya berada di kuadran I; secara numerik arctan(1/3) ≈ 18,4349° dan arctan(1/2) ≈ 26,5651°, sehingga jumlahnya 45,0000° = π/4. Latihan: Selesaikan arctan x + arctan(1/3) = π/4 dan verifikasi kuadran jumlahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan identitas sudut dan verifikasi kuadran pada rentang nilai pokok arctan. Tidak dibahas perluasan identitas ke sudut umum di luar rentang tersebut atau metode kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah rentang arctan, tanda fungsi trigonometri menurut kuadran, dan rumus tangen jumlah sudut. Verifikasi solusi dan penggunaan sifat satu-satu fungsi invers mengantar pada pembahasan kemonotonan di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah mengambil c sebagai arctan((a + b)/(1 − ab)) tanpa memeriksa kuadran, sehingga sudut dapat berbeda sebesar π. Periksa tanda sinus dan kosinus jumlah serta substitusikan kandidat ke persamaan semula.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan sifat kemonotonan untuk memastikan ketunggalan akar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan sifat naik atau turun fungsi invers pada rentang nilai pokok untuk membuktikan bahwa persamaan paling banyak memiliki satu akar. Keberadaan akar tetap diperiksa secara terpisah dengan menentukan domain dan menguji nilai yang memenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik dapat membandingkan kemonotonan suku-suku dalam persamaan untuk memastikan ketunggalan akar. Peserta didik dapat membedakan pembuktian ketunggalan dari pembuktian keberadaan solusi.</p>
  <h4>Poin bahasan</h4>
  <p>Arcsin dan arctan bersifat naik pada domainnya, sedangkan arccos bersifat turun pada [−1, 1]. Komposisi dengan argumen linear dapat mempertahankan atau membalik arah monoton sesuai tanda koefisiennya. Jika selisih kedua ruas bersifat naik ketat atau turun ketat pada domain persamaan, persamaan memiliki paling banyak satu akar; keberadaan akar harus tetap ditunjukkan secara terpisah (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi g bersifat naik ketat pada interval I jika untuk setiap x₁, x₂ ∈ I dengan x₁ &lt; x₂ berlaku g(x₁) &lt; g(x₂); fungsi bersifat turun ketat jika g(x₁) &gt; g(x₂). Fungsi naik ketat atau turun ketat hanya dapat mengambil setiap nilai paling banyak satu kali pada I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk persamaan F(x) = G(x), bentuk H(x) = F(x) − G(x). Jika H naik ketat atau turun ketat pada domain bersama, H(x) = 0 memiliki paling banyak satu akar. Untuk memastikan ada akar, tunjukkan suatu nilai x dalam domain yang memenuhi persamaan atau gunakan perubahan tanda yang dapat dibuktikan tanpa kalkulus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selesaikan arcsin x = arccos(2x). Domain bersama adalah −1/2 ≤ x ≤ 1/2. arcsin x naik ketat, sedangkan arccos(2x) turun ketat karena 2x naik dan arccos turun; maka persamaan paling banyak memiliki satu solusi. Ambil x = 1/√5 ≈ 0,4472. Jika θ = arcsin(1/√5), maka θ berada di (0, π/2), cos θ = 2/√5, dan arccos(2/√5) = θ. Jadi x = 1/√5 adalah solusi tunggal. Latihan: Tentukan solusi dan buktikan ketunggalan akar persamaan arcsin x = arccos(3x) pada domain bersama.</p>
  <h4>Batas Cakupan</h4>
  <p>Kemonotonan digunakan secara kualitatif tanpa turunan maupun integral. Pembuktian keberadaan akar dibatasi pada substitusi nilai tepat atau argumen perubahan tanda yang dapat dijelaskan secara elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah sifat monoton fungsi invers pada rentang nilai pokok dan penentuan domain bersama. Cara ini melengkapi pemeriksaan solusi pada Subbab C dan D serta menutup bab dengan kriteria yang lebih kuat daripada sekadar menemukan satu kandidat.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menyimpulkan suatu akar tunggal hanya karena satu nilai telah ditemukan. Buktikan terlebih dahulu bahwa salah satu ruas naik ketat dan ruas lainnya turun ketat pada domain bersama, lalu pastikan nilai yang ditemukan memang memenuhi persamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Evaluasi Numerik dan Ketaksamaan Dasar Fungsi Invers Trigonometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas evaluasi numerik fungsi invers trigonometri pada nilai pokok, perbandingan ketaksamaan dasar, pengurutan nilai dengan monotonisitas, penaksiran sudut dari rasio, dan pemeriksaan hasil melalui fungsi trigonometri asal. Seluruh sudut dinyatakan dalam radian dan contoh numerik dibulatkan hingga empat angka desimal. Turunan, antiturunan, dan penerapan kalkulus tidak termasuk dalam cakupan bab ini.</p>
  <details>
  <summary><h3>A. Aproksimasi nilai pokok sudut dalam radian menggunakan kalkulator mode RAD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penggunaan kalkulator dalam mode RAD untuk mengevaluasi arcsin, arccos, dan arctan pada masukan yang sesuai. Hasil dibaca sebagai sudut nilai pokok dan dibulatkan secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan sudut nilai pokok dari suatu masukan dengan kalkulator mode RAD. Pembaca dapat mencatat hasil dalam radian dan membulatkannya hingga empat angka desimal.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi invers mengembalikan sudut nilai pokok sesuai domain dan jangkauan yang ditetapkan untuk masing-masing fungsi. Sebelum menghitung, pastikan indikator kalkulator menunjukkan RAD, bukan DEG. Contohnya, arcsin(0,5) menghasilkan π/6 radian, sekitar 0,5236 radian. Prosedur penggunaan kalkulator dan penulisan hasil radian sejalan dengan pembahasan fungsi trigonometri invers (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ ℝ dengan −1 ≤ x ≤ 1, arcsin x adalah sudut θ pada −π/2 ≤ θ ≤ π/2 yang memenuhi sin θ = x. Untuk x ∈ ℝ, arctan x adalah sudut θ pada −π/2 &lt; θ &lt; π/2 yang memenuhi tan θ = x. Untuk −1 ≤ x ≤ 1, arccos x adalah sudut θ pada 0 ≤ θ ≤ π yang memenuhi cos θ = x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: pilih mode RAD, masukkan nilai x, tekan fungsi invers yang sesuai, lalu catat hasil dalam radian. Contoh rumus: arcsin(0,5) = π/6 ≈ 0,5236 rad; arccos(0,5) = π/3 ≈ 1,0472 rad; arctan(0,5) ≈ 0,4636 rad.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung arcsin(0,5) dalam radian. Pada kalkulator mode RAD, masukkan sin⁻¹(0,5); hasilnya 0,523598… rad, sehingga setelah dibulatkan menjadi 0,5236 rad. Latihan: Dengan kalkulator mode RAD, hitung arctan(0,75) dan bulatkan hasilnya hingga empat angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi numerik dibatasi pada masukan dalam domain fungsi dan hasil pada jangkauan nilai pokok yang telah ditetapkan. Pemilihan cabang utama untuk keperluan kalkulus, termasuk turunan dan antiturunan, diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat subbab ini ialah pemahaman radian, fungsi trigonometri, serta domain dan jangkauan nilai pokok. Hasil evaluasi numerik menjadi dasar perbandingan nilai pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah kalkulator masih berada pada mode DEG sehingga hasil terbaca dalam derajat, bukan radian. Periksa indikator RAD sebelum menghitung dan tuliskan satuan hasil secara eksplisit.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan nilai arcsin x, x, dan arctan x pada interval 0 &lt; x ≤ 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengkaji urutan nilai arcsin x, x, dan arctan x untuk masukan positif hingga satu. Penekanan diberikan pada ketaksamaan yang berlaku di seluruh interval, bukan hanya pada contoh tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan dan menggunakan urutan arcsin x &gt; x &gt; arctan x untuk 0 &lt; x ≤ 1. Pembaca dapat memeriksa urutan tersebut melalui evaluasi numerik pada nilai x tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk setiap x dengan 0 kurang dari x ≤ 1 berlaku arctan x kurang dari x kurang dari arcsin x. Ketaksamaan ini membandingkan besar sudut dalam radian dengan nilai masukan yang sama, dan tetap berlaku pada x = 1. Contoh x = 0,6 menghasilkan arctan x ≈ 0,5404, x = 0,6000, dan arcsin x ≈ 0,6435. Perbandingan nilai fungsi invers dan pembacaan grafiknya dibahas dalam rujukan trigonometri (Stewart dkk., 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada interval 0 &lt; x ≤ 1, arcsin x adalah sudut θ ∈ ℝ dengan 0 &lt; θ ≤ π/2 dan sin θ = x, sedangkan arctan x adalah sudut φ ∈ ℝ dengan 0 &lt; φ &lt; π/4 dan tan φ = x. Ketaksamaan yang dikaji ialah arctan x &lt; x &lt; arcsin x, dengan x dipandang sebagai bilangan real.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 0 &lt; x ≤ 1: arctan x &lt; x &lt; arcsin x. Untuk membandingkan suatu nilai, hitung atau identifikasi ketiga kuantitas dengan masukan x yang sama, lalu susun dari yang terkecil ke terbesar: arctan x, x, arcsin x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = 0,6, kalkulator mode RAD memberi arctan(0,6) ≈ 0,5404 dan arcsin(0,6) ≈ 0,6435. Karena 0,5404 &lt; 0,6000 &lt; 0,6435, urutannya ialah arctan(0,6) &lt; 0,6 &lt; arcsin(0,6). Latihan: Susun arctan(0,8), 0,8, dan arcsin(0,8) dari nilai terkecil ke terbesar; hitung nilai sudutnya dan bulatkan hingga empat angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketaksamaan ini dinyatakan hanya untuk 0 &lt; x ≤ 1 dan tidak menyatakan urutan yang sama pada semua bilangan real. Pembuktian dengan perangkat kalkulus tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman nilai pokok arcsin dan arctan serta perbandingan bilangan real. Ketaksamaan pada subbab ini menjadi landasan pengurutan tanpa kalkulator pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membalik urutan arcsin x dan arctan x atau menganggap ketaksamaan membandingkan sudut dalam derajat. Gunakan radian dan periksa urutan yang benar, yaitu arctan x &lt; x &lt; arcsin x.</p>
  </details>
  <details>
  <summary><h3>C. Penerapan sifat naik/turun murni untuk mengurutkan nilai tanpa kalkulator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan sifat monoton fungsi invers pada nilai pokok untuk mengurutkan keluaran tanpa menghitung pendekatan desimal. Perbandingan dilakukan dengan membandingkan masukan, lalu memanfaatkan sifat naik atau turun fungsi terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengurutkan nilai arcsin atau arccos dari masukan yang diketahui tanpa kalkulator. Pembaca dapat menjelaskan pengaruh sifat naik atau turun terhadap urutan keluaran.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi arcsin naik murni pada [−1, 1], sedangkan arccos turun murni pada [−1, 1]. Karena itu, urutan masukan yang meningkat mempertahankan urutan keluaran arcsin, tetapi membalik urutan keluaran arccos. Misalnya, 1/2 kurang dari √2/2 kurang dari √3/2 memberikan arcsin(1/2) kurang dari arcsin(√2/2) kurang dari arcsin(√3/2). Sifat nilai pokok dan grafik fungsi invers dibahas dalam sumber trigonometri dan prakalukulus (Abramson, 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f naik murni pada domain D ⊆ ℝ jika untuk setiap u, v ∈ D, u &lt; v mengakibatkan f(u) &lt; f(v). Fungsi f turun murni pada D jika u &lt; v mengakibatkan f(u) &gt; f(v). Pada nilai pokok, arcsin naik murni dan arccos turun murni di [−1, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika −1 ≤ u &lt; v ≤ 1, maka arcsin u &lt; arcsin v dan arccos u &gt; arccos v. Prosedur: urutkan masukan terlebih dahulu; untuk arcsin pertahankan urutan, sedangkan untuk arccos balik urutan. Identitas nilai khusus: arcsin(1/2) = π/6, arcsin(√2/2) = π/4, dan arcsin(√3/2) = π/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena 1/2 &lt; √2/2 &lt; √3/2 dan arcsin naik murni, diperoleh arcsin(1/2) &lt; arcsin(√2/2) &lt; arcsin(√3/2), yaitu π/6 &lt; π/4 &lt; π/3, tanpa kalkulator. Latihan: Urutkan arccos(−1/2), arccos(0), dan arccos(1/2) dari terkecil ke terbesar tanpa kalkulator.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengurutan ini berlaku hanya pada domain nilai pokok fungsi yang disebutkan dan tidak memerlukan aproksimasi desimal. Pembahasan monotonisitas yang dibuktikan melalui turunan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah sifat urutan bilangan real, nilai sudut khusus, dan definisi nilai pokok. Subbab ini mendukung penaksiran batas sudut dari rasio pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mempertahankan urutan masukan saat menggunakan arccos, padahal fungsi tersebut turun murni. Tentukan terlebih dahulu apakah fungsi naik atau turun sebelum menyusun keluarannya.</p>
  </details>
  <details>
  <summary><h3>D. Penaksiran batas atas dan batas bawah sudut dari rasio numerik terukur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara membatasi sudut nilai pokok ketika rasio trigonometri diketahui secara numerik. Batas diperoleh dengan membandingkan rasio terhadap nilai trigonometri atau sudut khusus yang mudah dikenali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan batas bawah dan batas atas sudut nilai pokok dari suatu rasio yang terukur. Pembaca dapat menyatakan batas tersebut dalam radian dan, bila diperlukan, memberikan aproksimasi empat angka desimal.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk rasio r yang memenuhi 0 ≤ r ≤ 1 dan θ = arcsin r, sifat naik arcsin memungkinkan batas rasio diterjemahkan langsung menjadi batas sudut. Jika a ≤ r ≤ b, maka arcsin a ≤ θ ≤ arcsin b. Sebagai contoh, 1/2 ≤ 0,6 ≤ √2/2 menghasilkan π/6 ≤ arcsin(0,6) ≤ π/4. Penggunaan nilai khusus dan grafik fungsi untuk membatasi nilai dibahas dalam sumber prakalukulus (Young, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan r ∈ ℝ adalah rasio terukur dengan 0 ≤ r ≤ 1 dan θ = arcsin r, sehingga 0 ≤ θ ≤ π/2. Batas bawah L dan batas atas U bagi θ memenuhi L ≤ θ ≤ U; apabila a ≤ r ≤ b, monotonisitas arcsin memberikan arcsin a ≤ θ ≤ arcsin b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 0 ≤ a ≤ r ≤ b ≤ 1, berlaku arcsin a ≤ arcsin r ≤ arcsin b. Prosedur: pilih a dan b yang mengapit r serta memiliki sudut khusus yang diketahui, terapkan arcsin pada ketaksamaan, lalu ubah batas ke desimal bila diperlukan. Contoh batas: arcsin(1/2) = π/6 ≈ 0,5236 rad dan arcsin(√2/2) = π/4 ≈ 0,7854 rad.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rasio terukur r = 0,6 memenuhi 1/2 ≤ 0,6 ≤ √2/2 karena √2/2 ≈ 0,7071. Maka π/6 ≤ arcsin(0,6) ≤ π/4, atau 0,5236 ≤ θ ≤ 0,7854 rad; nilai kalkulatornya 0,6435 rad berada di dalam batas tersebut. Latihan: Rasio r = 0,7 diketahui memenuhi 1/2 ≤ r ≤ √2/2; nyatakan batas bawah dan atas sudut arcsin r dalam radian hingga empat angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Penaksiran mengasumsikan rasio berada dalam domain fungsi invers yang digunakan dan sudut yang dicari adalah sudut nilai pokok. Ketidakpastian pengukuran atau sudut di luar jangkauan nilai pokok memerlukan informasi tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah nilai sudut khusus dan sifat naik arcsin dari Subbab C. Batas yang diperoleh dapat diperiksa melalui substitusi pada fungsi trigonometri asal di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menerapkan batas sudut tanpa memeriksa bahwa arcsin naik, atau menggunakan nilai rasio di luar [−1, 1]. Pastikan domain terpenuhi dan terapkan fungsi yang sama pada setiap bagian ketaksamaan.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi balik hasil numerik melalui substitusi ke fungsi trigonometri awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa hasil evaluasi fungsi invers dengan mensubstitusikan sudut hasil ke fungsi trigonometri asal. Verifikasi dilakukan dengan memperhitungkan pembulatan dan kecocokan domain serta nilai pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa hasil numerik arcsin, arccos, atau arctan melalui substitusi balik. Pembaca dapat membedakan selisih kecil akibat pembulatan dari kesalahan mode kalkulator atau pemilihan nilai pokok.</p>
  <h4>Poin bahasan</h4>
  <p>Jika θ = arcsin x, hasil yang diperoleh harus memenuhi sin θ ≈ x; jika θ = arccos x, harus berlaku cos θ ≈ x; dan jika θ = arctan x, harus berlaku tan θ ≈ x. Perbandingan dilakukan dengan ketelitian yang sesuai dengan angka desimal yang ditampilkan, bukan dengan menuntut kesamaan tepat setelah pembulatan. Substitusi balik membantu memeriksa evaluasi fungsi invers dan penggunaan kalkulator (Lial dkk., 2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi balik ialah pemeriksaan hasil numerik θ dengan mengevaluasi fungsi trigonometri asal pada θ dan membandingkan hasilnya dengan masukan x. Untuk θ = arcsin x, domain masukan ialah −1 ≤ x ≤ 1 dan jangkauan θ ialah −π/2 ≤ θ ≤ π/2; toleransi numerik ditentukan oleh ketelitian pembulatan yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk θ yang dihitung: arcsin x = θ diperiksa dengan sin θ ≈ x; arccos x = θ diperiksa dengan cos θ ≈ x; arctan x = θ diperiksa dengan tan θ ≈ x. Prosedur: catat θ dalam radian, masukkan kembali θ pada fungsi asal dengan kalkulator mode RAD, lalu bandingkan hasilnya dengan x sesuai ketelitian pembulatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil arcsin(0,6) dibulatkan menjadi θ = 0,6435 rad. Dengan kalkulator mode RAD, sin(0,6435) ≈ 0,6000; nilai ini cocok dengan masukan 0,6 hingga empat angka desimal sehingga hasil terverifikasi pada ketelitian tersebut. Latihan: Periksa hasil arctan(0,75) ≈ 0,6435 rad dengan menghitung tan(0,6435) dalam mode RAD dan membandingkannya dengan 0,75.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi numerik hanya memastikan kecocokan dalam ketelitian kalkulator dan pembulatan yang dipakai; verifikasi ini bukan bukti kesamaan eksak. Pemeriksaan tetap mensyaratkan bahwa hasil berada pada jangkauan nilai pokok fungsi invers yang bersangkutan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah evaluasi numerik pada Subbab A serta pemahaman hubungan fungsi invers dengan fungsi asal. Verifikasi balik melengkapi seluruh prosedur evaluasi, perbandingan, dan penaksiran dalam Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan sudut dalam derajat saat menguji fungsi asal yang seharusnya memakai radian, atau mengharapkan kecocokan lebih banyak angka daripada hasil pembulatan. Gunakan mode RAD dan bandingkan pada ketelitian yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Profil Nilai Pokok dan Aplikasi Geometri Sudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum domain, rentang nilai pokok, paritas, kemonotonan, dan perilaku asimtotik enam fungsi invers trigonometri, lalu menerapkannya pada geometri bidang datar. Pembahasan dibatasi pada nilai pokok dan penalaran geometri, tanpa turunan maupun integral. Bagian akhir menyiapkan pemahaman tentang pembatasan cabang yang diperlukan untuk kalkulus, yang dibahas dalam Calculus Buku 07.</p>
  <details>
  <summary><h3>A. Tabel sintesis domain, rentang pokok, paritas, kemonotonan, dan asimptot enam fungsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan perbandingan sistematis enam fungsi invers trigonometri dengan konvensi rentang nilai pokok yang dinyatakan secara eksplisit. Perilaku pada domain terpisah, khususnya untuk arcsec dan arccsc, dibedakan dari kemonotonan pada seluruh domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan domain, rentang pokok, paritas, dan kemonotonan setiap fungsi invers trigonometri. Pembaca juga dapat mengidentifikasi asimtot horizontal yang relevan dan menjelaskan apakah fungsi monoton pada domainnya atau hanya pada masing-masing bagiannya.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel sintesis memuat arcsin, arccos, arctan, arccot, arcsec, dan arccsc dengan konvensi nilai pokok yang konsisten (Lial dkk., 2021). Arcsin dan arctan ganjil serta meningkat, sedangkan arccos dan arccot menurun pada domainnya. Arcsec dan arccsc mempunyai domain terpisah, sehingga sifat monotoninya dicatat pada setiap bagian domain; perilaku asimtotik arcsec dan arccsc juga ditampilkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi invers nilai pokok, domain adalah himpunan masukan yang menghasilkan nilai fungsi terdefinisi, sedangkan rentang pokok adalah himpunan sudut keluaran yang dipilih. Dengan konvensi di sini, arcsin: [−1, 1] → [−π/2, π/2], arccos: [−1, 1] → [0, π], arctan: ℝ → (−π/2, π/2), arccot: ℝ → (0, π), arcsec: (−∞, −1] ∪ [1, ∞) → [0, π/2) ∪ (π/2, π], dan arccsc: (−∞, −1] ∪ [1, ∞) → [−π/2, 0) ∪ (0, π/2]. Paritas genap berarti f(−x) = f(x), dan paritas ganjil berarti f(−x) = −f(x), untuk setiap x dalam domain yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format sintesis enam fungsi nilai pokok: arcsin — domain [−1, 1], rentang [−π/2, π/2], ganjil, naik murni, tanpa asimtot; arccos — domain [−1, 1], rentang [0, π], bukan genap maupun ganjil, turun murni, tanpa asimtot; arctan — domain ℝ, rentang (−π/2, π/2), ganjil, naik murni, asimtot horizontal y = −π/2 dan y = π/2; arccot — domain ℝ, rentang (0, π), bukan genap maupun ganjil, turun murni, asimtot horizontal y = 0 dan y = π; arcsec — domain (−∞, −1] ∪ [1, ∞), rentang [0, π/2) ∪ (π/2, π], bukan genap maupun ganjil, naik pada tiap cabang (−∞, −1] dan [1, ∞), asimtot horizontal y = π/2; arccsc — domain (−∞, −1] ∪ [1, ∞), rentang [−π/2, 0) ∪ (0, π/2], ganjil, turun pada tiap cabang (−∞, −1] dan [1, ∞), asimtot horizontal y = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arctan(1) = π/4 = 45,0000°. Karena arctan meningkat dan memiliki rentang (−π/2, π/2), nilai tersebut merupakan satu-satunya sudut dalam rentang pokok yang memiliki tangen 1. Latihan: Tentukan domain, rentang, dan nilai arccos(−1/2) dalam derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan ini memakai rentang nilai pokok yang dinyatakan dalam definisi dan tidak membahas turunan atau integral. Konvensi rentang arccot harus dipertahankan secara konsisten; pembahasan pemilihan cabang untuk keperluan kalkulus diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tentang fungsi trigonometri, domain, rentang, paritas, dan grafik dasar. Profil ini menjadi acuan untuk memilih fungsi invers yang sesuai pada aplikasi geometri di subbab B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyebut arcsec atau arccsc monoton pada seluruh ℝ, padahal domain keduanya terpisah dan bukan ℝ. Periksa domain terlebih dahulu, lalu nyatakan kemonotonan pada masing-masing bagian domain.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan sudut elevasi dan kemiringan jalan menggunakan arctan rasio tinggi-jarak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan arctan pada segitiga siku-siku yang mewakili tinggi objek terhadap jarak mendatar atau kenaikan jalan terhadap panjang mendatarnya. Sudut dan rasio dibedakan dari kemiringan yang dinyatakan sebagai persentase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan sudut elevasi atau sudut kemiringan dari rasio tinggi terhadap jarak mendatar. Pembaca dapat mengubah hasil sudut ke derajat dan menghitung persentase kemiringan dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk segitiga siku-siku, tangen sudut adalah perbandingan sisi tegak terhadap sisi mendatar; karena itu sudut diperoleh dengan arctan dari rasio tersebut (Abramson, 2021). Rasio kenaikan terhadap jarak mendatar bukan sudut, sedangkan persentase kemiringan adalah 100 kali rasio itu. Sudut elevasi diukur dari garis horizontal ke arah pandang yang menanjak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan h ≥ 0 adalah kenaikan vertikal dan d &gt; 0 adalah jarak mendatar, dengan satuan panjang yang sama. Sudut elevasi atau sudut kemiringan θ adalah sudut nilai pokok dalam [0, π/2) yang memenuhi tan θ = h/d; kemiringan persentase m% didefinisikan sebagai 100(h/d)%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>θ = arctan(h/d). Dalam derajat, θ° = θ × 180°/π. Kemiringan persentase = 100h/d%. Prosedur: samakan satuan h dan d, hitung r = h/d, tentukan θ = arctan(r), lalu bulatkan hasil sudut sesuai ketelitian yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah jalan naik 3 m untuk setiap jarak mendatar 4 m. Rasio h/d = 3/4 = 0,75, sehingga θ = arctan(0,75) ≈ 36,8699°. Kemiringan persentasenya adalah 100(3/4)% = 75%. Latihan: Jalan naik 2,4 m dalam jarak mendatar 18 m; tentukan sudut kemiringan dalam derajat hingga empat angka di belakang koma dan persentase kemiringannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan permukaan atau arah pandang dapat dimodelkan dengan segitiga siku-siku dan jarak yang dipakai benar-benar mendatar. Analisis lintasan melengkung, galat pengukuran, dan model medan yang lebih rumit berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah definisi tangen pada segitiga siku-siku dan pemahaman nilai pokok arctan dari subbab A. Rasio sudut ini melengkapi penggunaan arccos untuk arah dua garis atau vektor pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah memakai panjang sisi miring sebagai d, padahal rumus h/d memerlukan jarak mendatar. Kenali sisi terhadap sudut terlebih dahulu dan samakan satuan sebelum membentuk rasio.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi arccos pada sudut antara dua garis atau arah vektor bidang datar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan arccos untuk memperoleh sudut dari hasil kali titik dua vektor bidang datar. Perbedaan antara sudut arah vektor dan sudut terkecil antara dua garis dijelaskan agar orientasi vektor tidak tertukar dengan geometri garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung sudut antara dua vektor bukan nol menggunakan hasil kali titik dan norma. Pembaca dapat menentukan sudut terkecil antara dua garis dengan memperhitungkan bahwa arah garis tidak bergantung pada orientasi vektor.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil kali titik menghubungkan komponen vektor dengan kosinus sudut di antara keduanya, sehingga arccos mengembalikan sudut nilai pokok dalam [0, π] (Stewart dkk., 2016). Untuk dua garis, sudut terkecil berada dalam [0, π/2] dan dapat diperoleh dengan nilai mutlak hasil kali titik. Vektor nol tidak dapat digunakan karena normanya nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk vektor u = (u₁, u₂) dan v = (v₁, v₂) yang bukan vektor nol, hasil kali titik u · v = u₁v₁ + u₂v₂, dan norma ‖u‖ = √(u₁² + u₂²). Sudut θ antara arah kedua vektor didefinisikan oleh θ = arccos((u · v)/(‖u‖‖v‖)), dengan θ ∈ [0, π].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sudut arah vektor: θ = arccos((u₁v₁ + u₂v₂)/(√(u₁² + u₂²)√(v₁² + v₂²))). Sudut terkecil antara garis yang searah dengan u dan v: φ = arccos(|u · v|/(‖u‖‖v‖)). Prosedur: hitung hasil kali titik, hitung kedua norma, bagi hasil kali titik dengan hasil kali norma, lalu gunakan arccos; untuk sudut garis, gunakan nilai mutlak pada pembilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u = (1, 2) dan v = (2, 1). Hasil kali titiknya 1·2 + 2·1 = 4, sedangkan ‖u‖ = ‖v‖ = √5. Maka θ = arccos(4/5) ≈ 36,8699°. Kedua komponennya positif, sehingga sudut arah ini juga merupakan sudut terkecil antara garis-garisnya. Latihan: Tentukan sudut terkecil antara garis berarah u = (3, 1) dan v = (1, −2), dalam derajat hingga empat angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus memerlukan vektor bukan nol dan hasil pembagian yang berada dalam [−1, 1]; penyimpangan kecil akibat pembulatan dapat ditangani sebelum menerapkan arccos. Pembahasan ini terbatas pada sudut bidang datar dan tidak mencakup geometri ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah komponen vektor, norma, hasil kali titik, dan rentang arccos pada subbab A. Sudut yang diperoleh juga menjadi konsep dasar untuk menganalisis sudut pandang pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan arccos((u · v)/(‖u‖‖v‖)) langsung untuk sudut terkecil antara garis dapat menghasilkan sudut tumpul jika arah vektor berlawanan. Untuk sudut antar-garis, gunakan nilai mutlak pada hasil kali titik.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan sudut pandang maksimum terhadap objek vertikal memakai selisih arctan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memodelkan sudut pandang terhadap objek vertikal sebagai selisih dua sudut elevasi. Untuk pengamat yang berada pada garis mendatar melalui kaki objek, posisi dengan sudut pandang terbesar ditentukan melalui kesimetrian jarak terhadap ujung bawah dan atas objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan sudut pandang sebagai selisih dua nilai arctan untuk objek vertikal dan jarak mendatar tertentu. Pembaca dapat menentukan posisi yang memaksimumkan sudut tersebut pada model pengamat yang berada di sisi objek dan segaris dengan kaki objek.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut elevasi ke ujung atas dan bawah objek masing-masing dapat dinyatakan dengan arctan dari rasio tinggi terhadap jarak mendatar; sudut pandang adalah selisih keduanya (Young, 2020). Untuk objek dengan ujung bawah pada ketinggian x dan ujung atas pada ketinggian x + h, jarak mendatar d yang menyamakan kedua rasio adalah d = √(x(x + h)). Kesamaan itu membuat selisih sudut pandang mencapai maksimum pada model geometri yang ditetapkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan objek vertikal memiliki ujung bawah pada ketinggian x ≥ 0 dan ujung atas pada ketinggian x + h, dengan h &gt; 0. Pengamat berada pada garis mendatar melalui kaki objek, pada jarak mendatar d &gt; 0 dari objek. Sudut pandang α adalah sudut antara arah pandang ke ujung atas dan arah pandang ke ujung bawah, sehingga α = arctan((x + h)/d) − arctan(x/d).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x &gt; 0, sudut pandang maksimum terjadi saat d = √(x(x + h)), sebab pada jarak itu x/d = d/(x + h), sehingga kedua sudut elevasi saling melengkapi dan selisihnya paling besar. Prosedur: tetapkan x dan h, hitung d dengan rumus tersebut, lalu hitung α = arctan((x + h)/d) − arctan(x/d) dan nyatakan hasil dalam derajat. Jika x = 0, sudut pandang α = arctan(h/d) menurun saat d bertambah dan tidak memiliki maksimum pada d &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ujung bawah objek berada 2 m di atas garis mendatar pengamat dan tingginya 6 m, sehingga x = 2 dan h = 6. Jarak yang memaksimumkan sudut pandang adalah d = √(2·8) = 4 m. Maka α = arctan(8/4) − arctan(2/4) = arctan(2) − arctan(0,5) ≈ 36,8699°. Latihan: Objek memiliki ujung bawah 3 m di atas garis mendatar pengamat dan tinggi 5 m; tentukan jarak mendatar yang memaksimumkan sudut pandang serta sudut maksimumnya dalam derajat hingga empat angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Model menganggap objek tegak, permukaan datar, dan pengamat berada pada garis mendatar melalui kaki objek dengan jarak d &gt; 0; tinggi dan jarak memakai satuan yang sama. Jika tinggi mata pengamat, medan, atau batas posisi pengamat berbeda, geometri dan rumus optimumnya perlu disesuaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah penggunaan arctan pada rasio tinggi-jarak dari subbab B serta pemahaman sudut sebagai selisih arah pandang. Model ini merangkum penerapan geometri sudut sebelum jembatan konseptual menuju pembahasan cabang pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menjumlahkan sudut elevasi ke ujung atas dan bawah, padahal sudut pandang merupakan selisih keduanya. Pastikan kedua sudut diukur dari garis horizontal yang sama, lalu kurangkan sudut bawah dari sudut atas.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan konseptual menuju pemilihan cabang utama dan kalkulus (Calculus Buku 07)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa pembatasan rentang membuat fungsi trigonometri memiliki invers bernilai tunggal pada cabang tertentu. Hubungan itu dipakai sebagai pengantar konseptual, bukan sebagai pembahasan teknik kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa rentang fungsi trigonometri perlu dibatasi agar inversnya bernilai tunggal. Pembaca dapat mengidentifikasi bahwa pemilihan cabang untuk kalkulus dan konsekuensi turunannya merupakan materi Calculus Buku 07, bukan materi bab ini.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi trigonometri periodik umumnya tidak satu-satu pada seluruh domain, sehingga nilai pokok invers ditentukan dengan membatasi rentang sudut (Lial dkk., 2021). Pembatasan tersebut memungkinkan setiap masukan dalam domain fungsi invers dipasangkan dengan satu sudut keluaran. Penerapan pembatasan cabang pada teknik kalkulus menjadi penghubung menuju Calculus Buku 07 tanpa membahas turunan atau integral di sini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cabang utama adalah pembatasan domain suatu fungsi trigonometri pada interval sudut yang membuat fungsi itu satu-satu dan mempunyai rentang keluaran yang ditetapkan. Nilai pokok invers adalah sudut dalam rentang cabang tersebut yang memenuhi hubungan trigonometri dengan masukan invers.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh hubungan nilai pokok: jika θ ∈ [−π/2, π/2], maka arcsin(sin θ) = θ; jika θ ∈ [0, π], maka arccos(cos θ) = θ; jika θ ∈ (−π/2, π/2), maka arctan(tan θ) = θ. Di luar rentang yang bersesuaian, invers mengembalikan sudut ekuivalen dalam rentang nilai pokok, bukan selalu sudut asal. Prosedur: identifikasi fungsi, periksa rentang nilai pokoknya, lalu tentukan apakah sudut asal berada dalam rentang itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arcsin(sin(5π/6)) tidak sama dengan 5π/6 karena 5π/6 berada di luar rentang arcsin, yaitu [−π/2, π/2]. Karena sin(5π/6) = 1/2 dan arcsin(1/2) = π/6, hasilnya adalah π/6 = 30,0000°. Latihan: Tentukan arccos(cos(4π/3)) sebagai sudut dalam radian dan derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menjelaskan nilai pokok, pembatasan rentang, dan komposisi fungsi invers secara konseptual. Pemilihan cabang untuk keperluan kalkulus serta turunan dan antiturunan sepenuhnya diserahkan kepada Calculus Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah domain, rentang pokok, dan nilai fungsi invers pada subbab A serta contoh penerapannya pada subbab B–D. Bagian ini menjadi pengantar langsung bagi pembahasan cabang utama dalam Calculus Buku 07.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menyimpulkan arcsin(sin(5π/6)) = 5π/6 dengan mengabaikan rentang nilai pokok arcsin. Periksa rentang fungsi invers terlebih dahulu, lalu cari sudut ekuivalen yang berada di dalam rentang tersebut.</p>
  </details>
</details>
