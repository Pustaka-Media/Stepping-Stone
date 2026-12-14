<h1>Domain Integral dan Faktorisasi Tunggal: Domain Euclid, PID, dan Teorema Bézout</h1>
<p><strong>Catatan:</strong> Batas cakupan Buku 19: domain integral, unit dan associate, sifat universal gcd/lcm, identitas Bézout, Domain Euclid (termasuk ℤ[i] dan F[x]), algoritme Euclid diperluas, implikasi ED ⇒ PID ⇒ UFD, struktur pembagi UFD, content dan Lemma Gauss, pengangkatan faktor dari Frac(D)[x] ke D[x], D[x] UFD, kriteria reduksi modulo prima serta Eisenstein, dan pemisahan kelas domain ED, PID, UFD. Perluasan medan, polinomial siklotomik lanjut, dan teori Galois dibahas di Buku 20–22; teori bilangan analitik dan aljabar lanjut di cabang Teori Bilangan.</p>
<h2>Daftar Bab Buku 19</h2>
<details>
<summary><h2>Bab 1: Domain dan Pembagian Internal</h2></summary>
  <p><strong>Catatan:</strong> Batas: domain integral, domain Euclid, PID, dan faktorisasi unik beserta teorema Bézout. Faktorisasi polinomial elementer di Buku 05; teori bilangan di atasnya menjadi milik cabang Teori Bilangan. Letakkan ketiadaan pembagi nol sebagai alasan pembatalan, bukan asumsi semua elemen mempunyai invers.</p>
  <details>
  <summary><h3>A. Pembatalan oleh Elemen Nonnol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa a ≠ 0 ⇒ b = c; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan hukum pembatalan dalam domain integral tanpa mengasumsikan keberadaan invers perkalian.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi domain integral D (gelanggang komutatif berunsur satuan 1 ≠ 0 tanpa pembagi nol); (2) transformasi ab = ac menjadi a(b − c) = 0; (3) penarikan b = c dari a ≠ 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D adalah gelanggang komutatif dengan 1 ≠ 0 di mana xy = 0 ⇒ x = 0 atau y = 0; pembatalan kiri/kanan: ab = ac dengan a ≠ 0 ⇒ b = c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari ab = ac di D. 2) Kurangkan ac ke kedua ruas sehingga a(b − c) = 0. 3) Karena D bebas pembagi nol dan a ≠ 0, simpulkan b − c = 0 atau b = c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, 7x = 7y ⇒ 7(x − y) = 0 ⇒ x = y meski 7⁻¹ ∉ ℤ. Sebaliknya di ℤ/6ℤ, 2·1 ≡ 2·4 (mod 6) karena 2(1 − 4) = −6 ≡ 0 tanpa 1 ≡ 4. Latihan: Buktikan pembatalan untuk 5x = 5y di ℤ[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 1.A (Pembatalan oleh Elemen Nonnol) membatasi analisis pada kasus komutatif bersatuan, sementara gelanggang nonkomutatif atau pembagi nol topologis pada aljabar Banach diserahkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Buku 17–18 (gelanggang, ideal, dan gelanggang kuosien); dipakai di Subbab 1.B–1.C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 16 §16.2; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembatalan ab = ac mensyaratkan mengalikan kedua ruas dengan a⁻¹, padahal a⁻¹ tidak perlu ada di D.</p>
  </details>
  <details>
  <summary><h3>B. Pembagi Nol Merusak Argumen Pembatalan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa ℤ/nℤ bukan domain saat n komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pembagi nol dalam gelanggang kuosien dan menunjukkan secara eksplisit kegagalan pembatalan.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi pembagi nol a ≠ 0 dengan ab = 0 untuk suatu b ≠ 0; (2) bukti ℤ/nℤ adalah domain integral jika dan hanya jika n prima; (3) konstruksi contoh tandingan pembatalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a ∈ R \ {0} disebut pembagi nol bila ∃ b ∈ R \ {0} sehingga ab = 0; kelas residu [m] ∈ ℤ/nℤ adalah pembagi nol jika dan hanya jika gcd(m, n) lebih dari 1 dan n ∤ m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan n = rs dengan 1 kurang dari r, s kurang dari n. 2) Bentuk [r] ≠ [0] dan [s] ≠ [0] di ℤ/nℤ. 3) Verifikasi [r][s] = [rs] = [0], lalu susun [r]·[x] = [r]·[x + s] dengan [x] ≠ [x + s].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ/12ℤ, [4] ≠ [0] dan [3] ≠ [0], tetapi [4][3] = [12] = [0]. Akibatnya [4][2] = [8] = [4][5] padahal [2] ≠ [5]. Latihan: Cari semua pembagi nol di ℤ/15ℤ dan susun satu persamaan gagal batal.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis pada bagian ini terbatas pada pembagi nol dasar di gelanggang komutatif berunsur satuan (khususnya ℤ/nℤ); perluasan menuju dekomposisi primer untuk ideal pada gelanggang Noetherian umum dibahas dalam Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kontras langsung bagi Subbab 1.A; dipakai saat menguji ideal prima di Subbab 1.E. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 7 §7.1; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keberadaan pembagi nol dengan tidak adanya elemen satuan, padahal ℤ/12ℤ tetap memiliki 1 = [1] namun gagal menjadi domain.</p>
  </details>
  <details>
  <summary><h3>C. Relasi Keterbagian Internal dalam Domain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa 1 ∣ b, a ∣ 0, tetapi 0 ∣ b jika dan hanya jika b = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan sifat refleksif, transitif, dan perilaku nol serta satuan pada relasi keterbagian di dalam domain integral D.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi a ∣ b dalam D (∃ c ∈ D, b = ac); (2) bukti refleksivitas (a = a·1) dan transitivitas (a ∣ b ∧ b ∣ d ⇒ a ∣ d); (3) kasus batas 0 dan 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a ∣ b dalam D berarti b ∈ (a) = aD; relasi ∣ bersifat refleksif dan transitif (pre-order), namun tidak antisimetris bila ada unit selain 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji refleksif: tulis a = a·1. 2) Uji transitif: dari b = ac dan d = be, substitusi d = a(ce) dengan ce ∈ D. 3) Uji kasus 0: 0 = a·0 memberi a ∣ 0, sedangkan 0 ∣ b memaksa b = 0·c = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[√−5], (2 + √−5)(2 − √−5) = 9 membuktikan (2 + √−5) ∣ 9, sementara di ℤ, 3 ∣ (−12) karena −12 = 3·(−4) dan −3 ∣ 3 menunjukkan kegagalan antisimetri. Latihan: Buktikan jika a ∣ b dan a ∣ c maka a ∣ (bx + cy) untuk semua x, y ∈ D.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Relasi Keterbagian Internal dalam Domain hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai keterbagian dalam monoid nonkomutatif atau gelanggang dengan pembagi nol ditempatkan di Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengandalkan struktur gelanggang dari Buku 17–18; menjadi fondasi Bab 2 (Unit dan Associate). Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap a ∣ b dan b ∣ a selalu berarti a = b seperti pada bilangan asli ℕ, padahal di ℤ berlaku 5 ∣ −5 dan −5 ∣ 5.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Produk Nol dan Faktorisasi Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa D[x] domain integral dan akar polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa polinomial berderajat n di atas domain integral D memiliki paling banyak n akar di D.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) sifat derajat deg(fg) = deg(f) + deg(g) di D[x] saat D domain integral; (2) kontras deg(fg) kurang dari deg(f) + deg(g) bila ada pembagi nol; (3) batas jumlah akar polinomial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f, g ∈ D[x] \ {0} di atas domain integral D, koefisien utama a_n b_m ≠ 0 menjamin deg(fg) = deg(f) + deg(g), sehingga D[x] juga domain integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan a_n ≠ 0 dan b_m ≠ 0 adalah koefisien utama f dan g. 2) Gunakan bebas pembagi nol di D untuk menyimpulkan a_n b_m ≠ 0. 3) Gunakan induksi pada derajat dan teorema sisa (x − r) ∣ f(x) untuk membatasi banyak akar maksimal deg(f).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di (ℤ/8ℤ)[x], polinomial x² − 1 berderajat 2 memiliki 4 akar: [1], [3], [5], [7] (karena 3² = 9 ≡ 1, 5² = 25 ≡ 1, 7² = 49 ≡ 1 mod 8), yang mustahil terjadi di ℤ[x] atau ℚ[x]. Latihan: Tentukan semua akar x² − [1] di ℤ/12ℤ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi medan pemecah (splitting field) atau perluasan aljabar yang dibahas di buku teori medan.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 1.A–1.B; menjadi jembatan menuju Bab 8 dan Bab 14–16 tentang D[x]. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.1–§9.2; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 11 §11.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan dalil 'polinomial derajat n punya maksimal n akar' secara membabi buta pada koefisien gelanggang ℤ/nℤ dengan n komposit.</p>
  </details>
  <details>
  <summary><h3>E. Peta Bekal dari Ideal Prima ke Domain Integral</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa R/P domain integral jika dan hanya jika P ideal prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan konsep domain integral dengan ideal prima melalui gelanggang kuosien R/P.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) ekuivalensi definisi ideal prima P ⊂ R (ab ∈ P ⇒ a ∈ P atau b ∈ P); (2) karakterisasi R/P sebagai domain integral; (3) contoh ideal prima nonmaksimal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ideal sejati P ⊂ R (gelanggang komutatif ber-1) adalah ideal prima ⇔ R/P merupakan domain integral; setiap ideal maksimal M otomatis prima karena R/M adalah medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan P prima; ambil (a + P)(b + P) = 0 + P ⇒ ab ∈ P ⇒ a ∈ P atau b ∈ P ⇒ salah satu koset nol. 2) Sebaliknya, jika R/P domain, ab ∈ P ⇒ (a + P)(b + P) = P ⇒ a ∈ P atau b ∈ P.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x], ideal (x) adalah prima karena ℤ[x]/(x) ≅ ℤ (domain integral), namun (x) tidak maksimal karena (x) ⊂ (2, x) ⊂ ℤ[x] dan ℤ bukan medan. Latihan: Periksa apakah (x² + 1) prima di ℝ[x] dan di ℂ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektrum prima Spec(R) maupun topologi Zariski (masuk Geometri Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 (ideal dan kuosien) dengan fokus domain integral di Buku 19; dipakai di Bab 9–10. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 7 §7.4; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 16 §16.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap ideal prima di sembarang domain integral pasti maksimal—hal itu hanya berlaku pada PID untuk ideal prima taknol.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Unit dan Associate</h2></summary>
  <p><strong>Catatan:</strong> Batas: grup unit D^×, relasi associate, dan normalisasi pilihan pembagi hingga unit. Tidak membahas struktur grup unit pada medan bilangan aljabar umum (Teorema Unit Dirichlet).</p>
  <details>
  <summary><h3>A. Unit dan Pembagi Satu dalam Domain Integral</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa u ∈ D^× jika dan hanya jika u ∣ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi himpunan unit D^× sebagai pembagi unsur satuan 1 dan membuktikan bahwa D^× membentuk grup terhadap perkalian.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi unit u (∃ v ∈ D, uv = 1); (2) bukti (D^×, ·) adalah grup abelian; (3) penentuan D^× pada ℤ, ℤ[i], dan F[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D^× = {u ∈ D : u ∣ 1}; invers u⁻¹ tunggal karena jika uv = 1 dan uw = 1 maka v = v(uw) = (vu)w = w.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji tertutup: (u₁u₂)(u₂⁻¹u₁⁻¹) = 1. 2) Uji identitas 1·1 = 1 ⇒ 1 ∈ D^×. 3) Untuk menentukan D^× pada subring ℂ dengan norma multiplikatif N, selesaikan N(u) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, ℤ^× = {±1}. Di ℤ[i], N(a + bi) = a² + b² = 1 menghasilkan 4 solusi: ℤ[i]^× = {±1, ±i}. Di ℚ[x], ℚ[x]^× = ℚ \ {0} (polinomial konstan taknol). Latihan: Tentukan (ℤ[√−2])^×.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Unit dan Pembagi Satu dalam Domain Integral hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai grup unit pada medan kuadratik real seperti ℤ[√2] yang takhingga (persamaan Pell) ditempatkan di Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 1.C; menjadi dasar relasi associate di Subbab 2.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 7 §7.1 & Bab 8 §8.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hanya 1 dan −1 yang bisa menjadi unit pada domain bilangan kompleks kuadratik, melupakan ±i di ℤ[i] serta ±ω dan ±ω² pada himpunan unit {±1, ±ω, ±ω²} di ℤ[ω].</p>
  </details>
  <details>
  <summary><h3>B. Relasi Associate sebagai Relasi Ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa a ~ b jika dan hanya jika a = ub dengan u ∈ D^×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa relasi associate pada domain integral D membentuk relasi ekuivalensi yang mempartisi D\{0}.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi a ~ b (a = ub, u ∈ D^×); (2) verifikasi refleksif, simetris, transitif; (3) kelas ekuivalensi associate pada ℤ[i] dan F[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a ~ b ⇔ ∃ u ∈ D^×, a = ub; kelas associate dari a adalah D^×·a = {ua : u ∈ D^×}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Refleksif: a = 1·a dengan 1 ∈ D^×. 2) Simetris: a = ub ⇒ b = u⁻¹a dengan u⁻¹ ∈ D^×. 3) Transitif: a = ub dan b = vc ⇒ a = (uv)c dengan uv ∈ D^×.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[i], kelas associate dari 2 + i adalah {2 + i, −1 + 2i, −2 − i, 1 − 2i} karena dikalikan oleh {1, i, −1, −i}. Di ℝ[x], 2x² − 6 dan x² − 3 adalah associate karena faktor unit ½. Latihan: Tuliskan semua associate dari 3 − 2i di ℤ[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Relasi Associate sebagai Relasi Ekuivalensi difokuskan pada domain integral komutatif bersatuan; topik aksi grup unit pada ideal fraksional atau grup kelas ideal dialihkan ke Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 2.A; dipakai di Subbab 2.C untuk menyamakan pembagian dua arah dengan ideal utama. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §45.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua elemen berbeda seperti 1 + 2i dan −2 + i merupakan faktor berbeda saat menguji faktorisasi unik di ℤ[i].</p>
  </details>
  <details>
  <summary><h3>C. Pembagian Dua Arah dan Kesamaan Ideal Utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa a ∣ b ∧ b ∣ a ⇔ a ~ b ⇔ (a) = (b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ekuivalensi antara keterbagian saling timbal balik, relasi associate, dan kesamaan ideal utama dalam domain integral.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti a ∣ b ∧ b ∣ a ⇒ a = ub dengan u ∈ D^×; (2) karakterisasi (a) = (b); (3) pentingnya hukum pembatalan dalam bukti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam domain integral D: (a) ⊆ (b) ⇔ b ∣ a, sehingga (a) = (b) ⇔ a ∣ b dan b ∣ a ⇔ a ~ b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika a = 0, b ∣ 0 dan 0 ∣ b memaksa b = 0, keduanya associate. 2) Jika a ≠ 0, dari b = ac dan a = bd diperoleh a = a(cd) ⇒ a(1 − cd) = 0. 3) Pembatalan memberi cd = 1 sehingga c, d ∈ D^×.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, (6) = (−6) karena 6 ∣ −6 dan −6 ∣ 6 serta −6 = (−1)·6. Di ℚ[x], (3x + 6) = (x + 2) karena 3 ∈ ℚ^×. Latihan: Buktikan pernyataan (a) = (b) ⇒ a ~ b bisa gagal jika D memiliki pembagi nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ideal yang bukan utama dalam subbab ini (dibahas pada Bab 4 dan Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan pembatalan Subbab 1.A dengan associate Subbab 2.B; kunci pembuktian keunikan gcd di Bab 3. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kasus a = 0 dalam bukti a = a(cd) ⇒ cd = 1, sehingga pembatalan oleh a tidak sah tanpa pemisahan kasus.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi Pilihan Perwakilan Kelas Associate</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa konvensi perwakilan kanonik (positif, monik, kuadran I).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan aturan normalisasi untuk memilih tepat satu perwakilan kanonik dari setiap kelas ekuivalensi associate.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) konsep perwakilan kanonik kelas associate; (2) konvensi pada ℤ (nonnegatif), F[x] (monik), dan ℤ[i] (kuadran I: Re lebih dari 0, Im ≥ 0); (3) alasan kepraktisan komputasi gcd.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap elemen taknol a ∈ D mempunyai tepat satu asosiasi kanonik ā jika dipilih himpunan representatif S ⊂ D\{0} yang memotong setiap orbit D^×·a tepat sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada ℤ: pilih ā = |a| ≥ 0. 2) Pada F[x]: bagi f dengan koefisien utamanya lc(f) ∈ F^× agar menjadi monik. 3) Pada ℤ[i]: kalikan z dengan i^k (k ∈ {0,1,2,3}) hingga Re(z·i^k) lebih dari 0 dan Im(z·i^k) ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk z = −3 − 4i ∈ ℤ[i], kalikan dengan −1 = i² menghasilkan 3 + 4i (Re = 3, Im = 4 ≥ 0); untuk z = −2 + 5i, kalikan dengan −i menghasilkan 5 + 2i (Re = 5, Im = 2 ≥ 0). Untuk f(x) = 4x² − 8 ∈ ℚ[x], normalisasi moniknya adalah ¼f(x) = x² − 2. Latihan: Normalisasikan −1 − 7i di ℤ[i] dan −3x³ + 6x di ℝ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 2.D (Normalisasi Pilihan Perwakilan Kelas Associate) membatasi analisis pada kasus komutatif bersatuan, sementara representasi reduksi kisi Minkowski untuk orde kuadratik umum diserahkan ke Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konvensi tetap untuk gcd/lcm di Bab 3 dan algoritme Euclid di Bab 6–8. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.5; Joachim von zur Gathen & Jürgen Gerhard, Modern Computer Algebra, Ed. ke-3 (2013), Bab 3 §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih syarat Re(z) ≥ 0 dan Im(z) ≥ 0 tanpa melarang Re(z) = 0 (sumbu imajiner murni), yang mengakibatkan i dan 1·i ganda terhadap aturan sumbu.</p>
  </details>
  <details>
  <summary><h3>E. Unit dan Derajat pada Gelanggang Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa D[x]^× = D^× untuk domain D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa unit pada gelanggang polinomial D[x] tepat sama dengan unit pada domain koefisien D, serta membandingkannya dengan kasus non-domain.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti D[x]^× = D^× via sifat aditif derajat; (2) kontras pada gelanggang dengan elemen nilpoten (misal ℤ/4ℤ[x]); (3) implikasi pada associate polinomial atas ℤ versus ℚ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika D domain integral dan f(x)g(x) = 1 di D[x], maka deg(f) + deg(g) = deg(1) = 0 ⇒ deg(f) = deg(g) = 0 ⇒ f, g ∈ D^×.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan f(x) ∈ D[x]^× sehingga ∃ g(x) dengan fg = 1. 2) Terapkan rumus derajat deg(fg) = deg(f) + deg(g) = 0. 3) Karena derajat ≥ 0, f dan g konstan di D dan saling invers di D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x], 2x + 4 tidak associate dengan x + 2 karena 2 ∉ ℤ^×, sedangkan di ℚ[x] keduanya associate. Kontras pada (ℤ/4ℤ)[x]: (1 + 2x)(1 − 2x) = 1 − 4x² = 1, sehingga 1 + 2x adalah unit berderajat 1! Latihan: Tunjukkan 1 + 3x + 3x² adalah unit di (ℤ/9ℤ)[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada polinomial satu variabel atas domain integral serta kontrasnya dengan gelanggang berunsur nilpoten sederhana; perluasan menuju gelanggang deret pangkat formal D[[x]] di mana unitnya dicirikan oleh suku konstan ∈ D^× dialihkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 1.D dan 2.A; menjadi prasyarat definisi polinomial primitif dan content pada Bab 14. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.1; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 17 §17.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira polinomial 2x + 2 di ℤ[x] berasosiasi dengan x + 1, padahal 2 bukan unit di ℤ.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Gcd dan Lcm sebagai Sifat Universal</h2></summary>
  <p><strong>Catatan:</strong> Batas: definisi gcd/lcm murni lewat relasi keterbagian (universal property) sebelum mengandalkan algoritme Euclid. Aplikasi kriptografi RSA tetap di cabang Teori Bilangan.</p>
  <details>
  <summary><h3>A. Dua Syarat Universal Pembagi Persekutuan Terbesar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa (i) d ∣ a ∧ d ∣ b dan (ii) c ∣ a ∧ c ∣ b ⇒ c ∣ d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan pembagi persekutuan terbesar (gcd) dalam domain integral sembarang secara aljabar tanpa memakai istilah 'terbesar' secara urutan.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) mengapa urutan numerik tidak berlaku pada ℂ[x] atau ℤ[i]; (2) dua syarat universal gcd(a, b); (3) ilustrasi pengecekan dua syarat pada contoh konkret.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d ∈ D adalah gcd(a, b) jika: (i) d ∣ a dan d ∣ b (pembagi bersama), dan (ii) ∀ c ∈ D, (c ∣ a dan c ∣ b) ⇒ c ∣ d (terbesar dalam tatanan keterbagian).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi d membagi a dan b. 2) Ambil sembarang pembagi bersama c, tuliskan a = cx dan b = cy. 3) Buktikan c membagi d melalui struktur domain (faktorisasi atau kombinasi linear).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[i], gcd(3 + i, 1 + 3i) = 1 + i karena (1 + i)(2 − i) = 3 + i dan (1 + i)(2 + i) = 1 + 3i, serta setiap pembagi bersama membagi (3 + i) − (1 + 3i) = 2 − 2i = −2i(1 + i), dan karena untuk setiap pembagi bersama c berlaku N(c) ∣ gcd(N(3 + i), N(2 − 2i)) = gcd(10, 8) = 2, maka N(c) ∈ {1, 2}; jika N(c) = 1 maka c adalah unit, dan jika N(c) = 2 maka c ∈ {±1 ± i} yang seluruhnya berasosiasi dengan 1 + i, sehingga c ∣ (1 + i). Latihan: Verifikasi dua syarat gcd untuk 6 dan 10 di ℤ tanpa mengurutkan besar bilangannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan eksistensi gcd pada semua domain integral (domain tanpa gcd dibahas di Subbab 4.E).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai relasi ∣ dari Subbab 1.C; menjadi dasar keunikan gcd di Subbab 3.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1–§8.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan gcd sebagai 'pembagi bersama dengan nilai mutlak atau derajat terbesar' pada domain umum yang belum tentu memiliki fungsi norma.</p>
  </details>
  <details>
  <summary><h3>B. Keunikan Gcd Hingga Faktor Unit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa d₁ ~ d₂ jika keduanya gcd(a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika gcd(a, b) ada dalam domain integral D, maka ia tunggal sampai relasi associate.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) penerapan simetris syarat universal gcd; (2) kesimpulan d₁ ∣ d₂ dan d₂ ∣ d₁; (3) reduksi menjadi d₁ ~ d₂.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d₁ dan d₂ sama-sama memenuhi definisi gcd(a, b), maka d₁ ~ d₂, yakni ∃ u ∈ D^× sehingga d₁ = u d₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena d₁ pembagi bersama dan d₂ adalah gcd, maka d₁ ∣ d₂. 2) Sebaliknya, karena d₂ pembagi bersama dan d₁ adalah gcd, maka d₂ ∣ d₁. 3) Gunakan Subbab 2.C untuk menyimpulkan d₁ ~ d₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, baik 6 maupun −6 adalah gcd(12, 18), dan keduanya associate via −1. Di ℝ[x], gcd(x² − 1, x − 1) dapat ditulis x − 1 atau 3x − 3, semua berada dalam satu kelas associate. Latihan: Berikan semua 4 nilai gcd(4 + 2i, 2 + 4i) di ℤ[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penemuan gcd (dibahas pada Bab 5 dan Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 2.C dan 3.A; menjadi acuan saat menormalisasi hasil di Bab 2.D dan Bab 8.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'gcd(a, b) = d' secara kaku tanpa catatan 'hingga faktor unit' pada domain selain ℤ atau F[x] yang telah dinormalisasi.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Universal Kelipatan Persekutuan Terkecil (Lcm)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa sifat dualitas a ∣ m ∧ b ∣ m dan universalitas m ∣ n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan lcm sebagai dual keterbagian dari gcd serta membuktikan keunikannya hingga unit.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) dua syarat universal lcm(a, b); (2) pembalikan arah panah keterbagian dibanding gcd; (3) bukti keunikan lcm hingga associate.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m ∈ D adalah lcm(a, b) jika: (i) a ∣ m dan b ∣ m, serta (ii) ∀ n ∈ D, (a ∣ n ∧ b ∣ n) ⇒ m ∣ n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji m merupakan kelipatan bersama a dan b. 2) Ambil kelipatan bersama lain n dan tunjukkan m ∣ n. 3) Jika m₁, m₂ keduanya lcm, maka m₁ ∣ m₂ dan m₂ ∣ m₁ ⇒ m₁ ~ m₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ[x], untuk f = (x − 1)²(x + 2) dan g = (x − 1)(x + 2)², lcm(f, g) = (x − 1)²(x + 2)², dan setiap kelipatan bersama n wajib terbagi olehnya. Latihan: Verifikasi hubungan ab ~ gcd(a, b)·lcm(a, b) pada ℤ untuk a = 12, b = 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keberadaan lcm secara umum sebelum struktur UFD (dibahas pada Bab 13).</p>
  <h4>Keterkaitan</h4>
  <p>Dual langsung dari Subbab 3.A–3.B; kelak dihubungkan dengan eksponen maksimum di Bab 13.C–13.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan lcm sebagai ab / gcd(a, b) di awal sebelum membuktikan eksistensi gcd maupun sifat UFD.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan Keterbagian Gcd dengan Ideal Utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa d pembagi bersama jika dan hanya jika (a, b) ⊆ (d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan syarat pembagi bersama dan gcd ke dalam inklusi ideal yang dibangkitkan oleh a dan b.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) terjemahan d ∣ a ∧ d ∣ b menjadi (a, b) ⊆ (d); (2) definisi gcd sebagai ideal utama terkecil yang memuat (a, b); (3) kasus (a, b) itu sendiri utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam domain D, d adalah pembagi bersama a dan b ⇔ (a) ⊆ (d) dan (b) ⊆ (d) ⇔ (a, b) ⊆ (d); d adalah gcd(a, b) jika dan hanya jika (d) ideal utama terkecil yang memuat (a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan korespondensi b ∈ (d) ⇔ d ∣ b. 2) Gabungkan untuk ideal dua generator (a, b) = {ax + by : x, y ∈ D}. 3) Jika (a, b) = (d), otomatis d memenuhi kedua syarat universal gcd.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, (12, 18) ⊆ (d) ⇔ d ∈ {±1, ±2, ±3, ±6}; ideal utama terkecil yang memuat (12, 18) adalah (6) = (12, 18). Di ℤ[x], (2, x) ⊆ (1), dan tidak ada ideal utama sejati yang memuat (2, x), sehingga gcd(2, x) = 1 meski (2, x) ≠ (1)! Latihan: Tunjukkan ideal utama terkecil yang memuat (x², xy) di ℚ[x, y].</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Kaitan Keterbagian Gcd dengan Ideal Utama hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai ideal prima terkait (associated primes) pada modul umum ditempatkan di Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 2.C; menjadi kunci pembuktian identitas Bézout pada Bab 4 dan Bab 9. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jika gcd(a, b) = d maka selalu berlaku (a, b) = (d) di setiap domain—padahal contoh (2, x) ⊂ ℤ[x] memberi gcd(2, x) = 1 namun (2, x) ≠ ℤ[x].</p>
  </details>
  <details>
  <summary><h3>E. Kasus Degenerat Salah Satu atau Kedua Elemen Nol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa gcd(a, 0) ~ a dan gcd(0, 0) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani kasus batas a = 0 atau b = 0 secara konsisten sesuai definisi universal gcd dan lcm.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti gcd(a, 0) ~ a; (2) bukti gcd(0, 0) = 0; (3) perilaku lcm(a, 0) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena ∀ c ∈ D berlaku c ∣ 0, himpunan pembagi bersama a dan 0 tepat sama dengan pembagi a; maka gcd(a, 0) ~ a, dan gcd(0, 0) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji syarat pertama untuk d = a: a ∣ a dan a ∣ 0 benar. 2) Uji syarat kedua: jika c ∣ a dan c ∣ 0, otomatis c ∣ a. 3) Untuk lcm(a, 0): kelipatan bersama a dan 0 hanyalah 0 (karena 0 ∣ n ⇒ n = 0), maka lcm(a, 0) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, gcd(−15, 0) = 15 (setelah normalisasi) dan gcd(0, 0) = 0; di ℚ[x], gcd(x² + 1, 0) = x² + 1. Latihan: Buktikan bahwa pembagian algoritme Euclid berhenti tepat ketika sisa mencapai 0 karena sifat gcd(a, 0) ~ a.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Kasus Degenerat Salah Satu atau Kedua Elemen Nol difokuskan pada domain integral komutatif bersatuan; topik pembagian nol pada proyeksi atau limit kategoris dialihkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan dipakai langsung sebagai kondisi henti algoritme Euclid di Bab 5–6. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2; Joachim von zur Gathen & Jürgen Gerhard, Modern Computer Algebra, Ed. ke-3 (2013), Bab 3 §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gcd(a, 0) tak terdefinisi atau sama dengan 0 untuk a ≠ 0, padahal definisi universal memaksa gcd(a, 0) ~ a.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Kombinasi Bézout dan Ideal Dua Generator</h2></summary>
  <p><strong>Catatan:</strong> Batas: identitas Bézout d = ax + by dalam domain dan contoh kegagalannya di domain bukan PID. Tidak membahas solusi Diophantine multivariabel tingkat lanjut.</p>
  <details>
  <summary><h3>A. Ideal Kombinasi Linear Dua Elemen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa I = (a, b) = {ax + by : x, y ∈ D}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa himpunan semua kombinasi linear ax + by di dalam gelanggang komutatif membentuk ideal yang dibangkitkan oleh a dan b.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) penutupan terhadap pengurangan dan perkalian luar; (2) kesamaan I = (a, b); (3) sifat minimalitas I sebagai ideal yang memuat a dan b.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I = {ax + by : x, y ∈ D} memenuhi: (i) 0 ∈ I, (ii) u, v ∈ I ⇒ u − v ∈ I, dan (iii) r ∈ D, u ∈ I ⇒ ru ∈ I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji 0 = a·0 + b·0 ∈ I. 2) Hitung (ax₁ + by₁) − (ax₂ + by₂) = a(x₁ − x₂) + b(y₁ − y₂) ∈ I. 3) Kalikan r(ax + by) = a(rx) + b(ry) ∈ I. 4) Tunjukkan a = a·1 + b·0 ∈ I dan b ∈ I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, kombinasi linear 14x + 35y selalu habis dibagi 7 dan mencakup seluruh kelipatan 7: (14, 35) = 7ℤ. Di ℤ[x], (2, x) = {2f(x) + xg(x)} tepat berisi polinomial berkoefisien konstanta genap. Latihan: Buktikan bahwa (a, b) = (a, b + qa) untuk setiap q ∈ D.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis pada bagian ini terbatas pada ideal yang dibangkitkan oleh dua elemen di gelanggang komutatif; perluasan menuju ideal yang dibangkitkan takhingga banyak elemen dibahas dalam Buku 17–18 (teori gelanggang umum) atau Bab 6–12 pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 3.D; dipakai di Subbab 4.B untuk memunculkan identitas Bézout. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 7 §7.3 & Bab 8 §8.2; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kombinasi linear ax + by hanya berarti penjumlahan dengan x, y ∈ ℤ, padahal x, y boleh berasal dari seluruh domain D (misal polinomial atau ℤ[i]).</p>
  </details>
  <details>
  <summary><h3>B. Generator Ideal Utama Memberi Gcd dan Identitas Bézout</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa jika (a, b) = (d) maka d = ax + by adalah gcd(a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Teorema Bézout pada domain di mana ideal (a, b) bersifat utama, yakni generator d menjadi gcd sekaligus kombinasi linear a dan b.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) syarat (a, b) = (d) ⇒ d ∈ (a, b); (2) bukti d adalah gcd(a, b); (3) contoh pada ℤ dan F[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (a, b) = (d) di domain D, maka ∃ x, y ∈ D dengan d = ax + by, dan d memenuhi kedua syarat gcd(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena a, b ∈ (d), maka d ∣ a dan d ∣ b. 2) Karena d ∈ (a, b), tulis d = ax + by. 3) Untuk sembarang pembagi bersama c, c ∣ a dan c ∣ b ⇒ c ∣ (ax + by) = d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ[x], (x² − 1, x² + 3x + 2) = (x + 1) karena (−½)(x² − 1) + (½)(x² + 3x + 2) = (3/2)(x + 1), sehingga mengalikan kedua sisi dengan 2/3 menghasilkan identitas Bézout (−⅓)(x² − 1) + (⅓)(x² + 3x + 2) = x + 1. Latihan: Nyatakan 1 sebagai kombinasi linear x² + 1 dan x − 1 di ℚ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membuktikan bahwa setiap ideal (a, b) utama (hal itu dibuktikan untuk ED/PID di Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 3.D dan 4.A; menjadi inti Bab 6 dan Bab 9.E. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.1–§12.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberadaan gcd(a, b) otomatis menjamin eksistensi x, y ∈ D dengan ax + by = gcd(a, b) di semua domain.</p>
  </details>
  <details>
  <summary><h3>C. Relatif Prima (Coprime) dan Persamaan Satu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa ax + by = 1 ⇒ gcd(a, b) ~ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencirikan elemen relatif prima dalam domain Bézout melalui representasi 1 = ax + by dan implikasinya pada Lemma Euclid.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi relatif prima (gcd(a, b) ~ 1); (2) bukti ax + by = 1 ⇒ gcd(a, b) ~ 1; (3) penurunan a ∣ bc ∧ gcd(a, b) ~ 1 ⇒ a ∣ c jika Bézout berlaku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∃ x, y ∈ D dengan ax + by = 1, maka setiap pembagi bersama c membagi 1 sehingga c ∈ D^× dan gcd(a, b) ~ 1; sebaliknya hanya berlaku bila (a, b) = (1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan ax + by = 1. 2) Untuk menurunkan a ∣ c dari a ∣ bc: kalikan kedua ruas ax + by = 1 dengan c menjadi acx + bcy = c. 3) Karena a ∣ acx dan a ∣ bc, maka a ∣ c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, 5(−3) + 8(2) = 1 memaksa gcd(5, 8) = 1 dan menjamin jika 5 ∣ 8c maka 5 ∣ c. Di ℤ[x], gcd(2, x) = 1 namun persamaan 2f(x) + xg(x) = 1 tidak punya solusi karena ruas kiri selalu berkonstanta genap. Latihan: Tunjukkan bahwa x² + 1 dan x² + 2 relatif prima di ℚ[x] dengan menulis kombinasi 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Relatif Prima (Coprime) dan Persamaan Satu difokuskan pada domain integral komutatif bersatuan; topik himpunan banyak elemen yang koprima secara berpasangan maupun bersama-sama (Teorema Sisa Cina) dialihkan ke Buku 17–18 (teori gelanggang umum) atau Bab 6–12 pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 4.B; dipakai langsung untuk membuktikan keprimaan elemen taktereduksi di PID (Bab 10.C) dan invers kuosien (Bab 6.F). Sumber: Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 16–18; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 17 §17.2–§17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengacaukan 'relatif prima' (gcd(a, b) = 1) dengan 'komaksimal' ((a, b) = D); kedua konsep ini identik di PID tetapi berbeda di ℤ[x].</p>
  </details>
  <details>
  <summary><h3>D. Ketidakunikan Koefisien Bézout dan Solusi Umum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa (x₀ + k·b/d, y₀ − k·a/d) untuk sembarang k ∈ D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan keluarga lengkap pasangan koefisien Bézout dari satu solusi khusus melalui hukum pembatalan.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) ketidakunikan (x, y) pada persamaan ax + by = d; (2) parameterisasi solusi umum di domain integral; (3) pemilihan solusi minimal (misal |x| kurang dari |b|/d).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ax₀ + by₀ = d dan a = da', b = db', maka setiap solusi (x, y) berbentuk x = x₀ + kb', y = y₀ − ka' untuk k ∈ D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangkan ax + by = d dengan ax₀ + by₀ = d menjadi a(x − x₀) = −b(y − y₀). 2) Bagi kedua ruas dengan d menggunakan pembatalan (Subbab 1.A) menjadi a'(x − x₀) = −b'(y − y₀). 3) Dengan gcd(a', b') ~ 1 dan Bézout, simpulkan b' ∣ (x − x₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 15x + 21y = 3, satu solusi adalah (x₀, y₀) = (3, −2) karena 45 − 42 = 3. Dengan a' = 5, b' = 7, semua solusi bulatnya adalah (3 + 7k, −2 − 5k); pada k = −1 diperoleh solusi kecil (−4, 3). Latihan: Cari seluruh solusi polinomial di ℝ[x] untuk (x − 1)f(x) + (x + 1)g(x) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Ketidakunikan Koefisien Bézout dan Solusi Umum hanya mencakup struktur inti pada Bab 4; bahasan mengenai optimasi solusi Diophantine dengan LLL atau basis Gröbner menjadi bagian dari Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 1.A dan 4.B–4.C; berguna untuk menormalisasi hasil algoritme Euclid diperluas di Bab 6. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; Kenneth H. Rosen, Elementary Number Theory and Its Applications, Ed. ke-6 (2011), Bab 3 §3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keluaran (x, y) dari algoritme Euclid diperluas sebagai satu-satunya pasangan Bézout yang sah.</p>
  </details>
  <details>
  <summary><h3>E. Batas Keberadaan Gcd Tanpa Identitas Bézout</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa contoh domain UFD non-PID dan domain non-UFD tanpa gcd.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tiga kelas domain: domain Bézout, UFD yang memiliki gcd tanpa Bézout, serta domain yang bahkan tidak memiliki gcd.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) UFD ℤ[x] dan ℚ[x, y]: gcd(2, x) = 1 dan gcd(x, y) = 1 ada, tetapi identitas Bézout gagal; (2) domain ℤ[√−5]: pasangan elemen yang bahkan tidak memiliki gcd; (3) batas implikasi antar struktur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ℤ[x], (2, x) ≠ (1) meski gcd(2, x) = 1; dalam ℤ[√−5], elemen 6 dan 2(1 + √−5) memiliki dua pembagi bersama maksimal tak saling membagi yaitu 2 dan 1 + √−5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji ℤ[x]: tunjukkan 2f(x) + xg(x) = 1 mustahil pada x = 0. 2) Uji ℤ[√−5]: cek 2 ∣ 6 dan 2 ∣ 2(1 + √−5), serta (1 + √−5) ∣ 6 = (1 + √−5)(1 − √−5). 3) Buktikan lewat norma N(a + b√−5) = a² + 5b² bahwa tidak ada d dengan 2 ∣ d dan (1 + √−5) ∣ d yang membagi 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[√−5], N(2) = 4 dan N(1 + √−5) = 6, sedangkan N(6) = 36 dan N(2 + 2√−5) = 24. Jika d pembagi bersama yang terbagi oleh 2 dan 1 + √−5, maka lcm(4, 6) = 12 ∣ N(d) sekaligus N(d) ∣ gcd(36, 24) = 12 ⇒ N(d) = 12, padahal a² + 5b² = 12 tak punya solusi bulat (b = 0 ⇒ a² = 12; b = ±1 ⇒ a² = 7)! Latihan: Uji apakah gcd(x², x³) ada di subring ℚ[x², x³] ⊂ ℚ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 4.E (Batas Keberadaan Gcd Tanpa Identitas Bézout) membatasi analisis pada kasus komutatif bersatuan, sementara domain Prüfer atau domain Bézout tak-Noetherian secara mendalam diserahkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi preview pemisahan kelas domain yang akan diselesaikan di Bab 10 dan Bab 18. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2–§8.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan identitas Bézout berarti ketiadaan gcd (padahal ℤ[x] tetap memiliki gcd) atau mengira setiap domain integral memiliki gcd (gagal di ℤ[√−5]).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Domain Euclid dan Penurunan Ukuran</h2></summary>
  <p><strong>Catatan:</strong> Batas: aksioma pembagian Euclid melalui fungsi norma d: D\{0} → ℤ_≥0 dan algoritme sisa berulang. Kasus konkret ℤ[i] dan F[x] didetailkan di Bab 7 dan Bab 8.</p>
  <details>
  <summary><h3>A. Aksioma Pembagian Euclid dan Fungsi Norma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa a = bq + r dengan r = 0 atau N(r) kurang dari N(b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan definisi formal Domain Euclid (ED) menggunakan fungsi norma ke bilangan bulat nonnegatif serta membedakan syarat r = 0 atau N(r) kurang dari N(b).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi fungsi norma Euclid N: D\{0} → ℤ_≥0; (2) syarat eksistensi q, r untuk setiap a ∈ D, b ∈ D\{0}; (3) ketidakharusan keunikan pasangan (q, r).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain integral D adalah Domain Euclid jika ada N: D\{0} → ℤ_≥0 sedemikian hingga ∀ a ∈ D, ∀ b ∈ D\{0}, ∃ q, r ∈ D dengan a = bq + r dan (r = 0 atau N(r) kurang dari N(b)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan D adalah domain integral. 2) Definisikan fungsi N bernilai bulat nonnegatif pada D\{0}. 3) Tunjukkan konstruksi q dan r untuk sebarang pasangan (a, b) dan verifikasi ketidaksamaan ketat N(r) kurang dari N(b) bila r ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℤ dengan N(n) = |n|, untuk a = −17 dan b = 5, dua pasangan sah sekaligus adalah −17 = 5(−4) + 3 (N(3) = 3 kurang dari 5) dan −17 = 5(−3) + (−2) (N(−2) = 2 kurang dari 5). Latihan: Verifikasi apakah N(n) = |n| − 1 juga merupakan norma Euclid sah pada ℤ.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Aksioma Pembagian Euclid dan Fungsi Norma difokuskan pada domain integral komutatif bersatuan; topik definisi alternatif ED yang mensyaratkan sifat monoton N(a) ≤ N(ab) (meski setiap ED dapat dilengkapi norma demikian) dialihkan ke Buku 17–18 (teori gelanggang umum) atau Bab 6–12 pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Bab 1; menjadi fondasi langsung untuk Bab 6–9. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §46.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut keunikan (q, r) dalam definisi Domain Euclid umum, padahal hanya F[x] dan ℤ (dengan konvensi sisa positif) yang memiliki kuosien dan sisa tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Medan sebagai Domain Euclid Trivial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa setiap medan F adalah ED dengan N(x) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap medan F secara trivial adalah Domain Euclid dengan sisa selalu nol.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi norma konstan N(a) = 1 untuk a ∈ F\{0}; (2) konstruksi eksak q = a·b⁻¹ dan r = 0; (3) posisi medan dalam hierarki Medan ⊂ ED ⊂ PID ⊂ UFD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a ∈ F dan b ∈ F\{0}, pilih q = ab⁻¹ dan r = 0 sehingga a = b(ab⁻¹) + 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena F medan dan b ≠ 0, eksistensi b⁻¹ dijamin. 2) Set q = ab⁻¹ dan r = 0. 3) Karena r = 0, kondisi (r = 0 atau N(r) kurang dari N(b)) langsung terpenuhi untuk sembarang N: F\{0} → ℤ_≥0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di medan ℤ/7ℤ, pembagian a = [3] oleh b = [5] memberi b⁻¹ = [3] (karena 5·3 = 15 ≡ 1 mod 7), sehingga q = [3][3] = [2] dan r = [0], karena [5][2] + [0] = [10] = [3]. Latihan: Lakukan pembagian yang sama pada medan ℚ dan medan rasional ℚ(√2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur medan hingga GF(p^n) secara menyeluruh (dibahas di buku teori medan).</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan medan di dasar tangga inklusi Bab 18.A dan menjadi koefisien polinomial di Bab 8. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 16 §16.2 & Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan tidak memiliki fungsi norma Euclid karena pembagian tidak menyisakan residu taknol, padahal r = 0 selalu sah dalam definisi ED.</p>
  </details>
  <details>
  <summary><h3>C. Algoritme Sisa Berulang dan Bukti Terminasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa barisan N(r₀) lebih dari N(r₁) lebih dari ... ≥ 0 harus berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan algoritme Euclid abstrak dalam sembarang Domain Euclid dan membuktikan terminasinya lewat prinsip terurut baik pada ℤ_≥0.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) langkah berulang r_{k−1} = r_k q_k + r_{k+1}; (2) barisan menurun ketat pada nilai norma; (3) bukti terminasi terhingga berdasarkan Well-Ordering Principle.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan r₀ = a, r₁ = b ≠ 0, dan N(r_{k+1}) kurang dari N(r_k) selama r_{k+1} ≠ 0, himpunan {N(r_k)} ⊂ ℤ_≥0 paling banyak memiliki N(b) + 1 suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dengan r₀ = a, r₁ = b. 2) Selama r_k ≠ 0, terapkan pembagian Euclid r_{k−1} = r_k q_k + r_{k+1}. 3) Karena N(r_k) bilangan bulat nonnegatif yang turun ketat, pasti ada n dengan r_{n+1} = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 252 dan b = 105 di ℤ: 252 = 105(2) + 42 (N = 42), 105 = 42(2) + 21 (N = 21), 42 = 21(2) + 0. Barisan norma 105, 42, 21 turun ketat dan berhenti dalam 3 langkah. Latihan: Tentukan batas atas maksimum jumlah langkah jika norma awal b adalah 50 pada sembarang ED.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas asimtotik Fibonacci / bilangan Lamé secara rinci (masuk Teori Bilangan / Algoritma).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 5.A; dilanjutkan di Subbab 5.D untuk membuktikan sisa terakhir taknol adalah gcd. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat bahwa kodomain N adalah bilangan bulat nonnegatif (atau himpunan terurut baik); jika N bernilai real positif seperti 1/k, penurunan ketat tidak menjamin terminasi.</p>
  </details>
  <details>
  <summary><h3>D. Invarian Gcd Sepanjang Langkah Pembagian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa gcd(a, b) ~ gcd(b, r) jika a = bq + r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa himpunan pembagi bersama (dan karenanya gcd) tidak berubah pada setiap langkah pengurangan pembagian Euclid.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti kesamaan pembagi bersama (a, b) dan (b, r); (2) rantai kesamaan gcd(r₀, r₁) ~ ... ~ gcd(r_n, 0) ~ r_n; (3) akibat eksistensi gcd di semua ED.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a = bq + r dalam domain D, maka c ∣ a ∧ c ∣ b ⇔ c ∣ b ∧ c ∣ r, sehingga gcd(a, b) ada jika dan hanya jika gcd(b, r) ada, dan keduanya associate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika c ∣ a dan c ∣ b, maka c ∣ (a − bq) = r. 2) Sebaliknya, jika c ∣ b dan c ∣ r, maka c ∣ (bq + r) = a. 3) Induksikan sampai r_{n+1} = 0, menggunakan gcd(r_n, 0) ~ r_n (Subbab 3.E).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℚ[x], untuk f = x³ − 1 dan g = x² − 1: x³ − 1 = x(x² − 1) + (x − 1), sehingga pembagi bersama f dan g sama persis dengan pembagi bersama x² − 1 dan x − 1; langkah berikutnya x² − 1 = (x + 1)(x − 1) + 0 memberi gcd = x − 1. Latihan: Gunakan invarian ini untuk membuktikan gcd(F_{n+1}, F_n) = 1 pada barisan Fibonacci.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Invarian Gcd Sepanjang Langkah Pembagian terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju analisis algoritma Euclid biner atau Lehmer dibahas dalam Buku 17–18 (teori gelanggang umum) atau Bab 6–12 pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 3.E dan 5.C; menjadi jembatan ke algoritme Euclid diperluas di Bab 6. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan r_n adalah gcd tanpa memverifikasi arah balik (bahwa pembagi bersama b dan r pasti juga membagi a).</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan Divisibilitas Ukuran dan Domain Bukan Euclid</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa pembagian gagal bukan karena norma tidak multiplikatif, melainkan tidak ada pasangan (q, r) dengan N(r) kurang dari N(b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara tepat syarat kegagalan suatu domain untuk menjadi Domain Euclid, beserta contoh terkenal PID yang bukan ED (ℤ[(1 + √−19)/2]).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) syarat umum kegagalan fungsi norma (tidak ada universal side divisor); (2) kriteria universal side divisor Motzkin; (3) mengapa ℤ[(1 + √−19)/2] adalah PID namun bukan ED.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu domain integral D bukan Domain Euclid jika D tidak memiliki 'universal side divisor' u ∈ D \ (D^× ∪ {0}) di mana ∀ x ∈ D, ∃ z ∈ D^× ∪ {0} sehingga u ∣ (x − z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan D adalah ED dengan suatu norma N, ambil elemen taknol nonunit u dengan N(u) minimum. 2) Bagi sembarang x oleh u: x = uq + r dengan r = 0 atau N(r) kurang dari N(u). 3) Karena minimalitas N(u), r hanya bisa 0 atau unit! 4) Tunjukkan pada ℤ[(1 + √−19)/2] bahwa D^× = {±1} dan tidak ada elemen nonunit u yang membagi 2 − z atau 3 − z untuk z ∈ {0, 1, −1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R = ℤ[ω] dengan ω = (1 + √−19)/2, unitnya hanya {±1}, sedangkan elemen nonnol nonunit terkecil memiliki norma N(a + bω) = a² + ab + 5b² ≥ 4 (untuk b = 0, a = ±2 memberi N = 4; untuk b = ±1, nilai minimum dicapai saat a = 0 atau a = ∓1 (tanda berlawanan dengan b) yang memberi N = 5). Jika u ada sebagai universal side divisor, u harus membagi salah satu dari 2 − (−1) = 3, 2 − 0 = 2, atau 2 − 1 = 1 (untuk x = 2), yang memaksa u ~ 2 atau u ~ 3; tetapi u ~ 2 gagal untuk x = ω karena ω − z (z ∈ {0, ±1}) tidak habis dibagi 2 di R, dan u ~ 3 gagal untuk x = ω karena N(ω) = 5, N(ω − 1) = (−1)² + (−1)(1) + 5(1)² = 5, dan N(ω + 1) = 1² + 1·1 + 5(1)² = 7, sehingga N(3) = 9 tidak membagi N(ω − z) ∈ {5, 7}. Latihan: Verifikasi bahwa tidak ada elemen di R dengan norma 2 atau 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Kegagalan Divisibilitas Ukuran dan Domain Bukan Euclid hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai klasifikasi lengkap semua gelanggang bilangan kuadratik imajiner berkelas satu ditempatkan di Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan pemisahan PID vs ED di Bab 18. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1–§8.2; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suatu domain bukan ED hanya karena norma standar gagal, padahal bisa saja ada norma lain (harus dibuktikan dengan kriteria struktural seperti universal side divisor).</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Algoritme Euclid Diperluas</h2></summary>
  <p><strong>Catatan:</strong> Batas: komputasi matriks/baris koefisien Bézout, substitusi mundur, sertifikat verifikasi, dan invers di gelanggang kuosien. Aplikasi RSA dan kode koreksi kesalahan bukan cakupan.</p>
  <details>
  <summary><h3>A. Inisialisasi Baris Koefisien Bézout</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa (r₀, s₀, t₀) = (a, 1, 0) dan (r₁, s₁, t₁) = (b, 0, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan keadaan awal tabel algoritme Euclid diperluas dengan menjamin invarian r_k = a·s_k + b·t_k sejak baris nol dan satu.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) representasi tiga tupel (r_k, s_k, t_k); (2) verifikasi invarian awal untuk k = 0 dan k = 1; (3) interpretasi sebagai matriks identitas 2×2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan r₀ = a, s₀ = 1, t₀ = 0 dan r₁ = b, s₁ = 0, t₁ = 1, sehingga a·s₀ + b·t₀ = a = r₀ dan a·s₁ + b·t₁ = b = r₁.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis baris 0: [a | 1 | 0]. 2) Tulis baris 1: [b | 0 | 1]. 3) Pastikan urutan a dan b jelas sebelum iterasi agar tanda koefisien konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 99 dan b = 78 di ℤ: baris 0 adalah (99, 1, 0) karena 99 = 99(1) + 78(0), dan baris 1 adalah (78, 0, 1) karena 78 = 99(0) + 78(1). Latihan: Susun dua baris awal untuk a = x³ + 1 dan b = x² − 1 di ℚ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 6.A (Inisialisasi Baris Koefisien Bézout) membatasi analisis pada kasus komutatif bersatuan, sementara pengoptimalan memori atau versi paralel diserahkan ke bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun di atas Subbab 5.C–5.D; dipakai langsung di Subbab 6.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; Joachim von zur Gathen & Jürgen Gerhard, Modern Computer Algebra, Ed. ke-3 (2013), Bab 3 §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi s dan t pada baris inisialisasi sehingga pada akhir iterasi koefisien a tertukar dengan koefisien b.</p>
  </details>
  <details>
  <summary><h3>B. Pembaruan Pasangan dan Invarian Linear</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa r_{k+1} = r_{k−1} − q_k r_k dan aturan identik untuk s, t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus pembaruan iteratif untuk r_k, s_k, t_k serta membuktikan pelestarian invarian a·s_k + b·t_k = r_k dengan induksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) rumus pembaruan s_{k+1} = s_{k−1} − q_k s_k dan t_{k+1} = t_{k−1} − q_k t_k; (2) bukti induksi invarian; (3) simulasi langkah demi langkah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk q_k = kuosien pembagian r_{k−1} oleh r_k: (r_{k+1}, s_{k+1}, t_{k+1}) = (r_{k−1}, s_{k−1}, t_{k−1}) − q_k(r_k, s_k, t_k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung q_k dan sisa r_{k+1} = r_{k−1} − q_k r_k. 2) Perbarui s_{k+1} dan t_{k+1} dengan q_k yang sama. 3) Verifikasi via induksi: a·s_{k+1} + b·t_{k+1} = (a·s_{k−1} + b·t_{k−1}) − q_k(a·s_k + b·t_k) = r_{k−1} − q_k r_k = r_{k+1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan a = 99, b = 78: k=1: q₁=1, (21, 1, −1); k=2: q₂=3 (78=3·21+15), (15, −3, 4); k=3: q₃=1 (21=1·15+6), (6, 4, −5); k=4: q₄=2 (15=2·6+3), (3, −11, 14); k=5: q₅=2, r₆=0. Cek: 99(−11) + 78(14) = −1089 + 1092 = 3. Latihan: Jalankan tabel yang sama untuk a = 119, b = 54.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Pembaruan Pasangan dan Invarian Linear terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju algoritme subquadratic half-GCD dibahas dalam bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 6.A; alternatifnya dibandingkan dengan substitusi mundur di Subbab 6.C. Sumber: Joachim von zur Gathen & Jürgen Gerhard, Modern Computer Algebra, Ed. ke-3 (2013), Bab 3 §3.2; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. ke-4 (2022), Bab 31 §31.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan q_k·s_k bukannya mengurangkan, atau memakai sisa q_k pada baris yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Metode Substitusi Mundur dari Sisa Akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa menyusun r_n dari bawah ke atas dalam dua fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan metode substitusi mundur (back-substitution) terhadap metode tabel maju untuk menghitung koefisien Bézout pada perhitungan tangan.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) isolasi sisa pada setiap persamaan pembagian r_{k+1} = r_{k−1} − q_k r_k; (2) substitusi beruntun dari k = n−1 ke k = 1; (3) pengelompokan suku a dan b tanpa menyederhanakan perkalian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mulai dari r_n = r_{n−2} − q_{n−1} r_{n−1}, setiap substitusi menggantikan r_j dengan (r_{j−2} − q_{j−1} r_{j−1}) sampai hanya tersisa kombinasi linear r₀ = a dan r₁ = b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan algoritme Euclid biasa dan catat semua persamaan sisa. 2) Mulai dari persamaan sisa taknol terakhir untuk r_n. 3) Gantikan sisa terbesar di ruas kanan satu per satu dan kumpulkan koefisien di tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 99, b = 78: dari 15 = 2·6 + 3 ⇒ 3 = 15 − 2·6. Ganti 6 = 21 − 1·15 ⇒ 3 = 15 − 2(21 − 15) = 3·15 − 2·21. Ganti 15 = 78 − 3·21 ⇒ 3 = 3(78 − 3·21) − 2·21 = 3·78 − 11·21. Ganti 21 = 99 − 78 ⇒ 3 = 3·78 − 11(99 − 78) = 14·78 − 11·99. Latihan: Terapkan substitusi mundur pada (x³ + 1, x² − 1) di ℚ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Metode Substitusi Mundur dari Sisa Akhir hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai implementasi rekursif program komputer secara mendalam ditempatkan di bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi verifikasi independen terhadap Subbab 6.B. Sumber: Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 0; Kenneth H. Rosen, Elementary Number Theory and Its Applications, Ed. ke-6 (2011), Bab 3 §3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan angka mentah seperti 3·15 menjadi 45 sebelum selesai menggabungkan suku sejenis, sehingga jejak koefisien sisa hilang.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi Hasil Akhir Hingga Faktor Unit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa mengalikan (r_n, s_n, t_n) dengan u ∈ D^× menjaga identitas Bézout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan keluaran algoritme Euclid diperluas dengan unit u ∈ D^× agar gcd hasil memenuhi konvensi perwakilan kanonik (Subbab 2.D).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) sifat u·(a s_n + b t_n) = u·r_n; (2) normalisasi tanda di ℤ, koefisien utama di F[x], dan kuadran di ℤ[i]; (3) penerapan pada contoh polinomial dan bilangan kompleks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a s_n + b t_n = r_n dan r̄ = u·r_n adalah representasi kanonik untuk suatu u ∈ D^×, maka a(u s_n) + b(u t_n) = r̄.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan unit penormal u dari sisa akhir r_n (misal u = lc(r_n)⁻¹ pada F[x]). 2) Kalikan r_n, s_n, dan t_n seluruhnya dengan u. 3) Pastikan r̄ memenuhi konvensi kanonik Subbab 2.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ[x], bila sisa terakhir taknol adalah r_n = 3x + 6, unit penormalnya adalah u = ⅓, sehingga r̄ = x + 2 dan koefisien Bézout baru menjadi (⅓ s_n, ⅓ t_n). Di ℤ[i], bila r_n = −1 + 2i, kalikan semua suku dengan u = −i untuk mendapat r̄ = 2 + i (kuadran I). Latihan: Normalisasikan persamaan (1 + 2i)s + (3 − i)t = −2 − 2i di ℤ[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Normalisasi Hasil Akhir Hingga Faktor Unit difokuskan pada domain integral komutatif bersatuan; topik pemilihan perwakilan kanonik pada domain yang tidak punya algoritma normalisasi efektif dialihkan ke bidang Ilmu Komputer, Algoritma, dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 2.D pada hasil Subbab 6.B–6.C. Sumber: Joachim von zur Gathen & Jürgen Gerhard, Modern Computer Algebra, Ed. ke-3 (2013), Bab 3 §3.2; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menormalisasi r_n menjadi monik atau positif tanpa ikut mengalikan s_n dan t_n dengan unit penormal u yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Menguji Sertifikat Hasil Algoritme Euclid Diperluas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa tiga syarat sertifikat (d ∣ a, d ∣ b, dan d = ax + by).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur audit cepat (sertifikat) untuk memastikan kebenaran gcd dan koefisien Bézout tanpa mengulangi seluruh langkah algoritme.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) verifikasi aljabar d = ax + by; (2) verifikasi keterbagian d ∣ a dan d ∣ b; (3) mengapa satu syarat saja tidak cukup menjadi sertifikat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tupel (d, x, y) adalah sertifikat lengkap bagi gcd(a, b) jika dan hanya jika: (1) ax + by = d, (2) a mod d = 0, dan (3) b mod d = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ekspresi ax + by dan cocokkan persis dengan d. 2) Bagi a dengan d dan cek sisa = 0. 3) Bagi b dengan d dan cek sisa = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk (a, b) = (99, 78), klaim (d, x, y) = (3, −11, 14) lulus sertifikat karena: (1) 99(−11) + 78(14) = 3, (2) 99 = 3·33, dan (3) 78 = 3·26. Bandingkan dengan (9, −33, 42): 99(−33) + 78(42) = 9 dan 9 ∣ 99, tetapi 9 ∤ 78 sehingga gagal! Latihan: Uji sertifikat (x − 1, ½x, −½x + 1) untuk a = x² − 1 dan b = x² − 2x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Menguji Sertifikat Hasil Algoritme Euclid Diperluas hanya mencakup struktur inti pada Bab 6; bahasan mengenai protokol pembuktian bukti tanpa pengetahuan (zero-knowledge) atau kompleksitas verifikasi bit-level menjadi bagian dari bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 4.B dan Subbab 6.B–6.D sebagai langkah verifikasi wajib sebelum menggunakan hasil di Subbab 6.F. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; Thomas H. Cormen dkk., Introduction to Algorithms, Ed. ke-4 (2022), Bab 31 §31.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek ax + by = d tanpa mengecek d ∣ a dan d ∣ b; padahal setiap kelipatan d oleh bilangan m (md = a(mx) + b(my)) juga memenuhi persamaan linear.</p>
  </details>
  <details>
  <summary><h3>F. Identitas Bézout Memberi Invers pada Gelanggang Kuosien</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa ax + by = 1 ⇒ [a]⁻¹ = [x] di D/(b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung invers perkalian di dalam gelanggang kuosien D/(b) secara langsung dari koefisien Bézout apabila gcd(a, b) ~ 1.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) proyeksi ax + by = 1 ke kuosien D/(b); (2) kondisi perlu dan cukup keterbalikan [a] ∈ (D/(b))^×; (3) aplikasi pada ℤ/nℤ dan F[x]/(p(x)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam gelanggang kuosien D/(b), kelas [a] merupakan unit jika dan hanya jika ∃ x, y ∈ D dengan ax + by = 1; dalam hal ini [a]⁻¹ = [x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan Euclid diperluas pada (a, b) hingga diperoleh ax + by = d. 2) Jika d ∉ D^×, simpulkan [a] bukan unit (pembagi nol bila D PID). 3) Jika d ∈ D^×, bagi dengan d agar ax' + by' = 1, lalu reduksi x' modulo (b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di medan kuosien ℚ[x]/(x³ + x + 1), untuk mencari invers [x² + 1]: pembagian memberi x³ + x + 1 = x(x² + 1) + 1, sehingga 1·(x³ + x + 1) + (−x)(x² + 1) = 1. Jadi [x² + 1]⁻¹ = [−x] di ℚ[x]/(x³ + x + 1). Cek: (x² + 1)(−x) = −x³ − x = −(x³ + x + 1) + 1 ≡ 1. Latihan: Hitung invers [x + 1] di 𝔽₂[x]/(x³ + x + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab 6.F dibatasi pada penentuan invers modular di gelanggang kuosien D/(b) untuk domain D; kajian mengenai implementasi aritmetika kurva eliptik atau AES secara kriptografis diserahkan ke bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan aplikasi langsung dari Subbab 4.C dan 6.B–6.E; dipakai kembali di Bab 8 dan Bab 10. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 7 §7.3 & Bab 9 §9.2; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 17 §17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi balik koefisien x terhadap modulus b (atau menyederhanakan pangkat tinggi modulo polinomial pembagi) setelah mendapatkan x.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Gaussian Integers sebagai Domain Euclid</h2></summary>
  <p><strong>Catatan:</strong> Batas: pembuktian konstruktif bahwa ℤ[i] adalah Domain Euclid lewat norma N(a + bi) = a² + b² dan pembulatan kuosien kompleks. Klasifikasi lengkap prima Gaussian sebagai jumlah dua kuadrat hanya disinggung secukupnya; pendalaman analitiknya masuk Teori Bilangan.</p>
  <details>
  <summary><h3>A. Norma Multiplikatif pada Bilangan Bulat Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa N(zw) = N(z)N(w) karena N(z) = z·z̄.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan norma kuadrat pada ℤ[i] dan membuktikan sifat multiplikatifnya untuk mereduksi masalah keterbagian ke ℤ.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi ℤ[i] = {a + bi : a, b ∈ ℤ}; (2) definisi N(a + bi) = a² + b² = |z|²; (3) bukti N(zw) = N(z)N(w).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z = a + bi ∈ ℤ[i], konjugat z̄ = a − bi dan N(z) = z·z̄ = a² + b² ∈ ℤ_≥0; maka N(zw) = (zw)(z̄w̄) = (zz̄)(ww̄) = N(z)N(w).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan N(z) sebagai hasil kali z dengan konjugatnya z̄. 2) Gunakan sifat komutatif perkalian kompleks dan konjugasi (zw)̄ = z̄w̄. 3) Simpulkan bahwa z ∣ w di ℤ[i] mengimplikasikan N(z) ∣ N(w) di ℤ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil z = 3 + 2i dan w = 1 − 4i: zw = 11 − 10i, sehingga N(zw) = 11² + (−10)² = 121 + 100 = 221. Sementara N(z) = 3² + 2² = 13 dan N(w) = 1² + (−4)² = 17, dan 13·17 = 221. Latihan: Tunjukkan bahwa N(z) = 0 jika dan hanya jika z = 0, dan N(z) = 1 jika dan hanya jika z ∈ {±1, ±i}.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Norma Multiplikatif pada Bilangan Bulat Gaussian hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai norma pada gelanggang bilangan bulat aljabar berderajat lebih tinggi seperti ℤ[∛2] ditempatkan di cabang Aljabar Komutatif atau Buku 20 (Perluasan Medan).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 2.A dan 5.A; menjadi landasan pembuktian pembagian Euclid di Subbab 7.B–7.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §47.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap N(z + w) = N(z) + N(w) (norma bukan homomorfisma aditif) atau memakai |z| = √(a² + b²) yang tidak selalu bernilai bulat.</p>
  </details>
  <details>
  <summary><h3>B. Pembulatan Dua Koordinat untuk Mencari Kuosien</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa pembagian α/β di ℚ(i) lalu dibulatkan ke koordinat bulat terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonstruksi kuosien q ∈ ℤ[i] dari sebarang pasangan α ∈ ℤ[i] dan β ∈ ℤ[i]\{0} melalui konjugat rasional.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) rasionalisasi α/β = (αβ̄)/N(β) = x + yi dengan x, y ∈ ℚ; (2) pembulatan m = round(x) dan n = round(y) sehingga |x − m| ≤ ½, |y − n| ≤ ½; (3) penetapan q = m + ni dan r = α − βq.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika α/β = x + yi ∈ ℚ(i) dan q = m + ni dipilih dengan |x − m| ≤ ½ serta |y − n| ≤ ½, maka α/β − q = ε₁ + ε₂i dengan |ε₁|, |ε₂| ≤ ½.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung αβ̄ dan N(β) sehingga x = Re(αβ̄)/N(β), y = Im(αβ̄)/N(β). 2) Bulatkan x dan y ke bilangan bulat terdekat m, n ∈ ℤ. 3) Tetapkan q = m + ni dan hitung sisa r = α − βq.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bagi α = 11 + 3i dengan β = 1 + 2i: αβ̄ = (11 + 3i)(1 − 2i) = 17 − 19i, dan N(β) = 5, sehingga α/β = 3,4 − 3,8i. Pembulatan terdekat memberi m = 3, n = −4, yakni q = 3 − 4i. Sisa r = (11 + 3i) − (1 + 2i)(3 − 4i) = (11 + 3i) − (11 + 2i) = i. Latihan: Cari pasangan (q, r) untuk α = 7 + 5i dan β = 2 + i.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Pembulatan Dua Koordinat untuk Mencari Kuosien difokuskan pada domain integral komutatif bersatuan; topik ketidakunikan pilihan q saat x atau y tepat berujung ,5 (karena keduanya memberi sisa sah) dialihkan ke cabang Aljabar Komutatif atau Buku 20 (Perluasan Medan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjabarkan langkah konstruksi untuk Subbab 7.C. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.5; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §47.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan floor(x) alih-alih round(x) ke bulat terdekat; jika |x − m| lebih dari ½ maka norma sisa dapat melebihi N(β).</p>
  </details>
  <details>
  <summary><h3>C. Batas Norma Sisa dan Bukti ℤ[i] adalah Domain Euclid</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa N(r) ≤ (¼ + ¼)N(β) = ½ N(β) kurang dari N(β).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketidaksamaan ketat N(r) kurang dari N(β) untuk melengkapi bukti bahwa ℤ[i] adalah Domain Euclid.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) ekspresi r = β(ε₁ + ε₂i); (2) batas N(ε₁ + ε₂i) ≤ (½)² + (½)² = ½; (3) kesimpulan N(r) ≤ ½ N(β) kurang dari N(β).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan |ε₁| ≤ ½ dan |ε₂| ≤ ½, maka N(r) = N(β)·(ε₁² + ε₂²) ≤ (¼ + ¼)N(β) = ½ N(β) kurang dari N(β) karena N(β) ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis r = α − βq = β(α/β − q) = β(ε₁ + ε₂i). 2) Gunakan sifat multiplikatif N pada ℚ(i): N(r) = N(β)·(ε₁² + ε₂²). 3) Substitusikan batas kuadrat ε₁² ≤ ¼ dan ε₂² ≤ ¼ untuk memperoleh N(r) ≤ ½ N(β) kurang dari N(β).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Subbab 7.B (α = 11 + 3i, β = 1 + 2i), N(β) = 5 dan r = i memberi N(r) = 1 ≤ ½·5 = 2,5 kurang dari 5. Bahkan bila terjadi kasus ujung ε₁ = ½, ε₂ = −½ (misal α = 1, β = 1 + i ⇒ α/β = 0,5 − 0,5i, pilih q = 0), sisa r = 1 punya N(1) = 1 = ½ N(1 + i) kurang dari 2. Latihan: Selidiki mengapa metode pembulatan yang sama GAGAL membuktikan ℤ[√−5] adalah ED (hitung batas (½)² + 5(½)² = 6/4 lebih dari 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Batas Norma Sisa dan Bukti ℤ[i] adalah Domain Euclid hanya mencakup struktur inti pada Bab 7; bahasan mengenai daftar lengkap semua 5 domain kuadratik imajiner yang merupakan ED (d = −1, −2, −3, −7, −11) menjadi bagian dari Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 7.A–7.B dan mengonfirmasi posisi ℤ[i] sebagai contoh utama ED selain ℤ dan F[x]. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bukti ℤ[i] adalah ED selesai hanya dengan mendefinisikan N(a + bi) = a² + b² tanpa membuktikan batas N(r) ≤ ½ N(β).</p>
  </details>
  <details>
  <summary><h3>D. Unit dan Prima Gaussian Kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa ℤ[i]^× = {±1, ±i} dan faktorisasi 2 = −i(1 + i)².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh unit dan contoh elemen taktereduksi/prima di ℤ[i] menggunakan nilai norma dan sifat konjugasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) solusi N(u) = 1 memberi 4 unit; (2) norma prima p = 2, 3, 5 di ℤ[i]; (3) uji ketaktereduksian via kekosongan norma antara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika N(z) = p adalah bilangan prima di ℤ, maka z taktereduksi (irreducible) di ℤ[i] karena setiap pemfaktoran z = xy memberi N(x)N(y) = p ⇒ N(x) = 1 atau N(y) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji unit: a² + b² = 1 ⇒ (a, b) ∈ {(±1, 0), (0, ±1)}. 2) Jika N(z) prima di ℤ, langsung simpulkan z taktereduksi. 3) Untuk prima bulat p ∈ ℤ, uji apakah a² + b² = p punya solusi bulat (jika tidak, p tetap taktereduksi di ℤ[i]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 2: 2 = (1 + i)(1 − i) = −i(1 + i)² dengan N(1 + i) = 2 (prima di ℤ), sehingga 2 bukan prima Gaussian. Untuk p = 3: a² + b² = 3 tak punya solusi bulat, maka N(3) = 9 tidak bisa difaktorkan menjadi 3·3, sehingga 3 tetap prima di ℤ[i]! Untuk p = 5: 5 = (2 + i)(2 − i) dengan N(2 ± i) = 5. Latihan: Tentukan apakah 7 dan 13 tereduksi atau taktereduksi di ℤ[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema umum Fermat tentang p ≡ 1 (mod 4) secara penuh (masuk Teori Bilangan).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 2.A dan 7.A; menjadi contoh konkret konsep irreducible vs prime di Bab 10. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.5; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §47.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua bilangan prima di ℤ tetap prima di ℤ[i], padahal 2 dan setiap prima p ≡ 1 (mod 4) seperti 5 dan 13 terpecah menjadi dua prima Gaussian.</p>
  </details>
  <details>
  <summary><h3>E. Gcd Gaussian Sampai Faktor Unit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa algoritme Euclid di ℤ[i] dan normalisasi ke kuadran I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung gcd dan kombinasi Bézout dua bilangan bulat Gaussian secara sistematis serta menormalkannya ke kuadran I.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) iterasi pembagian Euclid pada ℤ[i]; (2) substitusi mundur untuk koefisien Bézout di ℤ[i]; (3) normalisasi ke Re lebih dari 0, Im ≥ 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap langkah α_k = β_k q_k + r_k menurunkan norma hingga sisa nol; jika sisa terakhir taknol adalah δ, kalikan dengan i^m (m ∈ {0,1,2,3}) agar Re(δ·i^m) lebih dari 0 dan Im(δ·i^m) ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lakukan pembagian berulang dengan metode Subbab 7.B sampai r = 0. 2) Catat setiap kuosien q_k dan sisa r_k. 3) Jika perlu koefisien Bézout, lakukan substitusi mundur dalam ℤ[i], lalu normalkan δ ke kuadran I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cari gcd(11 + 3i, 1 + 8i) di ℤ[i]: (11 + 3i)/(1 + 8i) = (11 + 3i)(1 − 8i)/65 = (35 − 85i)/65 ≈ 0,54 − 1,31i ⇒ q₁ = 1 − i, r₁ = (11 + 3i) − (1 + 8i)(1 − i) = 2 − 4i (N = 20 kurang dari 65). Langkah 2: (1 + 8i)/(2 − 4i) = (1 + 8i)(2 + 4i)/20 = (−30 + 20i)/20 = −1,5 + i ⇒ q₂ = −1 + i (atau −2 + i), r₂ = (1 + 8i) − (2 − 4i)(−1 + i) = −1 + 2i (N = 5 kurang dari 20). Langkah 3: (2 − 4i) = (−2)(−1 + 2i) + 0! Jadi sisa terakhir adalah −1 + 2i (kuadran II); untuk menormalkannya ke kuadran I, kalikan dengan unit −i sehingga diperoleh (−1 + 2i)(−i) = 2 + i. Latihan: Hitung gcd(5 + 3i, 2 + 2i) di ℤ[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Gcd Gaussian Sampai Faktor Unit terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju kompleksitas bit algoritme Euclid Gaussian dibahas dalam bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6 dan Subbab 7.B–7.D ke dalam satu perhitungan utuh. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.5; Joachim von zur Gathen & Jürgen Gerhard, Modern Computer Algebra, Ed. ke-3 (2013), Bab 3 §3.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonjugatkan penyebut saat menghitung α/β di tengah iterasi sehingga tanda bagian imajiner keliru.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Polinomial atas Medan sebagai Domain Euclid</h2></summary>
  <p><strong>Catatan:</strong> Batas: algoritme pembagian pada F[x] dengan norma derajat deg(f), keunikan kuosien dan sisa, serta gcd monik. Faktorisasi atas UFD umum ℤ[x] dibahas pada Bab 14–16.</p>
  <details>
  <summary><h3>A. Eliminasi Suku Utama dalam Pembagian Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa pengurangan a_n b_m⁻¹ x^{n−m} g(x) menurunkan derajat ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan satu langkah eliminasi suku utama dalam F[x] dan menunjukkan mengapa syarat koefisien F berupa medan esensial untuk menjamin b_m⁻¹ ada.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi norma deg(f) pada F[x]\{0}; (2) konstruksi suku pengeliminasi (a_n / b_m) x^{n−m}; (3) kegagalan eliminasi pada ℤ[x] bila lc(g) bukan unit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x) berderajat n ≥ m = deg(g) dengan suku utama a_n x^n dan b_m x^m (b_m ∈ F^×), tetapkan f₁(x) = f(x) − (a_n b_m⁻¹) x^{n−m} g(x); maka f₁ = 0 atau deg(f₁) kurang dari n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi derajat n = deg(f) dan m = deg(g) beserta koefisien utama a_n, b_m. 2) Jika n kurang dari m, hentikan dengan q = 0, r = f. 3) Jika n ≥ m, kurangkan (a_n b_m⁻¹) x^{n−m} g(x) dari f(x) dan tambahkan suku tersebut ke q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di 𝔽₃[x], bagi f(x) = x³ + 2x + 1 oleh g(x) = 2x + 1. Karena 2⁻¹ ≡ 2 (mod 3), langkah 1: suku kuosien 1·2⁻¹ x² = 2x², sisa f₁ = (x³ + 2x + 1) − 2x²(2x + 1) = x² + 2x + 1. Di ℤ[x], pembagian x³ + 1 oleh 2x + 1 gagal karena 2⁻¹ ∉ ℤ. Latihan: Selesaikan pembagian f(x) oleh g(x) di 𝔽₃[x] sampai selesai.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus bagian 8.A (Eliminasi Suku Utama dalam Pembagian Polinomial) terbatas pada polinomial satu variabel atas medan F; perluasan menuju pembagian polinomial multivariabel atau algoritma F4/Gröbner diserahkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aksioma ED (Subbab 5.A) pada F[x] dan menjadi dasar bukti terminasi di Subbab 8.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.2; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 17 §17.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membagi polinomial di ℤ[x] dengan pembagi non-monik seakan-akan koefisiennya berada di ℚ[x].</p>
  </details>
  <details>
  <summary><h3>B. Bukti Terminasi Pembagian Polinomial dengan Induksi Derajat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa induksi kuat pada deg(f) menjamin F[x] adalah ED.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan eksistensi pasangan (q, r) di F[x] melalui induksi kuat pada derajat polinomial yang dibagi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) kasus dasar f = 0 atau deg(f) kurang dari deg(g); (2) langkah induksi via f₁ = f − (a_n b_m⁻¹)x^{n−m}g; (3) penarikan F[x] adalah Domain Euclid.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap f, g ∈ F[x] dengan g ≠ 0, terdapat q, r ∈ F[x] sehingga f = gq + r dan (r = 0 atau deg(r) kurang dari deg(g)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika f = 0 atau deg(f) kurang dari deg(g), pilih q = 0 dan r = f. 2) Untuk deg(f) = n ≥ deg(g), terapkan eliminasi suku utama agar deg(f₁) kurang dari n. 3) Gunakan hipotesis induksi pada f₁ = gq₁ + r, lalu set q = (a_n b_m⁻¹)x^{n−m} + q₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan f(x) = x⁴ + 1 dan g(x) = x² + x + 1 di 𝔽₂[x]: langkah 1 memberi f₁ = (x⁴ + 1) − x²(x² + x + 1) = x³ + x² + 1 (derajat 3 kurang dari 4). Langkah 2: f₂ = (x³ + x² + 1) − x(x² + x + 1) = x + 1 (derajat 1 kurang dari 2), sehingga q = x² + x dan r = x + 1. Cek: (x² + x)(x² + x + 1) + (x + 1) = x⁴ + x³ + x² + x³ + x² + x + x + 1 = x⁴ + 1 di 𝔽₂[x]. Latihan: Verifikasi terminasi maksimal untuk f berderajat n dibagi g berderajat m.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus bagian 8.B (Bukti Terminasi Pembagian Polinomial dengan Induksi Derajat) terbatas pada polinomial satu variabel atas medan F; perluasan menuju pembagian dengan sisa untuk deret pangkat formal diserahkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengokohkan F[x] sebagai Domain Euclid (Bab 5); dipakai untuk membuktikan F[x] PID di Bab 9. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 17 §17.2; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa polinomial nol f = 0 tidak memiliki derajat berhingga (sering dikonvensikan deg(0) = −∞), sehingga kasus r = 0 harus dipisahkan secara eksplisit dalam syarat pembagian.</p>
  </details>
  <details>
  <summary><h3>C. Keunikan Kuosien dan Sisa pada F[x]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa g(q₁ − q₂) = r₂ − r₁ dan deg(r₂ − r₁) kurang dari deg(g) memaksa q₁ = q₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tidak seperti ℤ[i], pasangan kuosien q dan sisa r pada pembagian di F[x] bersifat tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) kontradiksi derajat bila q₁ ≠ q₂; (2) peran sifat deg(gh) = deg(g) + deg(h) di domain F[x]; (3) akibat langsung pada uji keterbagian g ∣ f ⇔ r = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gq₁ + r₁ = gq₂ + r₂ dengan r₁, r₂ memenuhi syarat sisa atas g, maka g(q₁ − q₂) = r₂ − r₁; bila q₁ ≠ q₂, ruas kiri berderajat ≥ deg(g) sedangkan ruas kanan berderajat kurang dari deg(g) (kontradiksi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangkan dua representasi f = gq₁ + r₁ dan f = gq₂ + r₂. 2) Andaikan q₁ ≠ q₂ sehingga deg(g(q₁ − q₂)) = deg(g) + deg(q₁ − q₂) ≥ deg(g). 3) Kontradiksikan dengan deg(r₂ − r₁) ≤ maks(deg(r₁), deg(r₂)) kurang dari deg(g), sehingga q₁ = q₂ dan r₁ = r₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ dengan sisa boleh negatif (−17 = 5(−4)+3 = 5(−3)−2), kuosien tidak tunggal; tetapi di ℚ[x], untuk x² + 1 dibagi x − 1, hanya ada tepat satu q = x + 1 dan satu r = 2 karena setiap selisih r₂ − r₁ harus berderajat kurang dari 1 (konstan) dan habis dibagi x − 1 ⇒ 0. Latihan: Tunjukkan keunikan (q, r) tetap berlaku di D[x] asalkan koefisien utama g adalah unit di D.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus bagian 8.C (Keunikan Kuosien dan Sisa pada F[x]) terbatas pada polinomial satu variabel atas medan F; perluasan menuju keunikan sisa pada polinomial multivariabel (yang bergantung pada urutan monomial) diserahkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengontraskan F[x] dengan Domain Euclid lain (Subbab 5.A dan 7.B). Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.2; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 11 §11.2 &amp; Bab 12 §12.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi keunikan (q, r) di F[x] ke seluruh Domain Euclid (salah untuk ℤ[i] dan ℤ tanpa konvensi sisa).</p>
  </details>
  <details>
  <summary><h3>D. Gcd Monik Polinomial dan Algoritme Euclid di F[x]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa menormalisasi sisa terakhir taknol dengan lc(r_n)⁻¹ memberi gcd monik tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung gcd monik tunggal dan kombinasi Bézout dua polinomial di F[x] melalui algoritme Euclid diperluas.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi gcd monik di F[x]; (2) pelaksanaan Euclid diperluas pada F[x]; (3) penormalan koefisien utama lc(r_n)⁻¹.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f, g ∈ F[x] tidak keduanya nol, gcd(f, g) monik adalah satu-satunya pembangkit monik dari ideal (f, g) = (d), dengan d = u·f + v·g untuk u, v ∈ F[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan algoritme Euclid diperluas (Bab 6) dengan pembagian polinomial. 2) Ambil sisa terakhir taknol r_n. 3) Bagi r_n, u_n, v_n dengan koefisien utama lc(r_n) agar gcd(f, g) berkoefisien utama 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ[x], cari gcd monik f = x³ − 2x² + x − 2 dan g = x² − 4: f = (x − 2)(x² − 4) + (5x − 10); lalu x² − 4 = (⅕x + ⅖)(5x − 10) + 0. Sisa terakhir taknol adalah 5x − 10; normalisasi dengan ⅕ memberi gcd monik x − 2, dengan identitas Bézout ⅕ f − ⅕(x − 2) g = x − 2. Latihan: Hitung gcd monik dan koefisien Bézout untuk x⁴ − 1 dan x³ − 1 di ℚ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus bagian 8.D (Gcd Monik Polinomial dan Algoritme Euclid di F[x]) terbatas pada polinomial satu variabel atas medan F; perluasan menuju subresultant PRS untuk mencegah ledakan koefisien di ℚ[x] diserahkan ke bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 6 (Euclid diperluas) dan Subbab 2.D (normalisasi monik). Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.2; Joachim von zur Gathen & Jürgen Gerhard, Modern Computer Algebra, Ed. ke-3 (2013), Bab 3 §3.1–§3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi polinomial koefisien Bézout u_n, v_n dengan lc(r_n) saat menormalkan r_n menjadi monik.</p>
  </details>
  <details>
  <summary><h3>E. Perubahan Karakteristik Medan Mengubah Gcd Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa polinomial yang koprima di ℚ[x] dapat berbagi faktor di 𝔽_p[x] (dan sebaliknya pada kasus khusus).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh karakteristik medan koefisien F (khususnya reduksi dari ℚ ke 𝔽_p) terhadap akar rangkap dan nilai gcd polinomial.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) turunan formal Df dan uji akar rangkap gcd(f, Df) di char 0 vs char p; (2) contoh polinomial separabel di ℚ[x] yang menjadi tak-separabel di 𝔽_p[x]; (3) keterbatasan koefisien utama yang terhapus mod p.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f ∈ ℤ[x], jika p ∤ lc(f), maka gcd(f, g) = 1 di ℚ[x] bisa berubah menjadi deg(gcd(f̄, ḡ)) ≥ 1 di 𝔽_p[x] apabila p membagi resultan Res(f, g).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung gcd(f, g) di ℚ[x] (misal lewat Bézout dengan penyebut bilangan bulat D). 2) Reduksi koefisien f, g modulo prima p. 3) Cek apakah p membagi D atau apakah polinomial memiliki akar bersama di 𝔽_p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = x² + 1 dan g(x) = x² − 1 di ℚ[x]: kombinasi ½ f − ½ g = 1 membuktikan gcd(f, g) = 1 di ℚ[x]. Namun saat direduksi ke 𝔽₂[x], keduanya menjadi x² + 1 = (x + 1)², sehingga gcd(f̄, ḡ) = x² + 1 berderajat 2! Di sisi lain, untuk f(x) = x^p − 1 di 𝔽_p[x], Df = p·x^{p−1} = 0, sehingga gcd(f, Df) = x^p − 1 (semua akarnya rangkap). Latihan: Tentukan semua prima p di mana gcd(x² − 1, x² − 9) ≠ 1 di 𝔽_p[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori medan tak-separabel secara penuh (dibahas pada buku Teori Medan & Galois).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 8 dengan uji reduksi modulo prima pada Bab 17.A. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.2 & §9.4; Joachim von zur Gathen & Jürgen Gerhard, Modern Computer Algebra, Ed. ke-3 (2013), Bab 6 §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gcd(f, g) = 1 di ℤ[x] atau ℚ[x] otomatis menjamin f̄ dan ḡ relatif prima di 𝔽_p[x] untuk setiap prima p.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Ideal Utama dan Implikasi ED ke PID</h2></summary>
  <p><strong>Catatan:</strong> Batas: bukti lengkap bahwa setiap Domain Euclid adalah Principal Ideal Domain (PID) melalui elemen bernorma minimum dalam ideal taknol, serta implikasinya terhadap ideal dua generator.</p>
  <details>
  <summary><h3>A. Kasus Ideal Nol sebagai Ideal Utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa I = {0} = (0) tidak memerlukan norma minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani kasus trivial ideal nol I = {0} sebelum menerapkan prinsip elemen minimal pada ideal taknol.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi Principal Ideal Domain (PID): domain integral di mana setiap ideal berbentuk (a) = aD; (2) bukti {0} = (0); (3) alasan pemisahan I = {0} dari I ≠ {0}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain integral D adalah PID jika ∀ ideal I ⊆ D, ∃ d ∈ D sedemikian hingga I = (d); untuk I = {0}, d = 0 memenuhi (0) = {0·r : r ∈ D} = {0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil sembarang ideal I di dalam ED D. 2) Periksa apakah I = {0}. 3) Jika ya, tetapkan pembangkit d = 0 dan hentikan; jika tidak, lanjutkan ke pemilihan elemen norma minimum (Subbab 9.B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam D = ℤ[i], ideal nol {0} dibangkitkan oleh 0, sedangkan N(0) tidak terdefinisi (domain fungsi N hanyalah D\{0}). Memisahkan kasus I = {0} menghindari pembagian oleh 0 pada Subbab 9.C. Latihan: Tunjukkan bahwa ideal satuan D sendiri selalu utama karena D = (1).</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Kasus Ideal Nol sebagai Ideal Utama terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju gelanggang utama non-domain (Principal Ideal Ring seperti ℤ/6ℤ) dibahas dalam Buku 17–18 (gelanggang umum) atau cabang Aljabar Komutatif lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Memulai pembuktian Teorema ED ⇒ PID; dilanjutkan langsung oleh Subbab 9.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil himpunan {N(x) : x ∈ I} tanpa mengecualikan 0 atau memeriksa apakah I\{0} takkosong.</p>
  </details>
  <details>
  <summary><h3>B. Elemen Norma Minimum pada Ideal Taknol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa Well-Ordering Principle pada S = {N(x) : x ∈ I\{0}} menjamin ada d ∈ I\{0} bernorma minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan elemen taknol d ∈ I yang meminimumkan fungsi norma Euclid N pada ideal taknol I.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) himpunan nilai norma S = {N(x) : x ∈ I\{0}} ⊂ ℤ_≥0; (2) jaminan S ≠ ∅ karena I ≠ {0}; (3) penerapan Well-Ordering Principle untuk memilih d ∈ I\{0}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena I ≠ {0}, himpunan S = {N(x) : x ∈ I\{0}} ⊆ ℤ_≥0 takkosong, sehingga memiliki elemen terkecil n₀ = N(d) untuk suatu d ∈ I\{0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan I\{0} ≠ ∅. 2) Definisikan S = {N(x) : x ∈ I\{0}}. 3) Terapkan prinsip terurut baik pada ℤ_≥0 untuk memperoleh n₀ = min(S) dan pilih d ∈ I\{0} dengan N(d) = n₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, untuk ideal I = (12, 18), himpunan S = {12, 18, 6, 24, ...} ∩ ℤ⁺ memiliki minimum n₀ = 6 yang dicapai oleh d = 6 (atau −6). Di ℚ[x], untuk I = (x² − 1, x² − 3x + 2), elemen berderajat minimum dalam I adalah d = x − 1 berderajat 1. Latihan: Cari satu elemen bernorma minimum dalam ideal (2 + i, 3 − i) ⊂ ℤ[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Elemen Norma Minimum pada Ideal Taknol hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai algoritma basis Gröbner untuk ideal polinomial multivariabel ditempatkan di Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 9.A; elemen d menjadi kandidat pembangkit ideal di Subbab 9.C–9.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan elemen d bernorma minimum harus unik (padahal setiap associate u·d dengan N(u·d) = N(d) juga mencapai minimum).</p>
  </details>
  <details>
  <summary><h3>C. Pembagian Anggota Ideal oleh Elemen Norma Minimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa r = a − dq ∈ I dan minimalitas N(d) memaksa r = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap anggota a ∈ I habis dibagi oleh elemen bernorma minimum d ∈ I\{0}.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pembagian a = dq + r di dalam ED; (2) pembuktian r = a − dq ∈ I menggunakan sifat ideal; (3) eliminasi kasus N(r) kurang dari N(d) akibat minimalitas N(d).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a ∈ I dan a = dq + r dengan r = 0 atau N(r) kurang dari N(d), maka r = a − dq ∈ I; jika r ≠ 0, N(r) ∈ S dan N(r) kurang dari N(d) = min(S), kontradiksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil sebarang a ∈ I. 2) Bagi a dengan d ≠ 0 di ED D: a = dq + r. 3) Karena a, d ∈ I dan I ideal, dq ∈ I sehingga r = a − dq ∈ I. 4) Simpulkan r = 0 sehingga a = dq ∈ (d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan I ⊂ ℚ[x] adalah ideal yang memuat f = x² + 1 dan g = x − 1, dan kita menguji d = x − 1 (derajat 1). Pembagian memberi x² + 1 = (x − 1)(x + 1) + 2, sehingga sisa r = 2 ∈ I berderajat 0 kurang dari 1! Ini membuktikan d = x − 1 sebenarnya BUKAN elemen berderajat minimum di I; minimum sesungguhnya adalah 2 (atau 1), sehingga I = (1) = ℚ[x]. Latihan: Gunakan metode ini pada I = (6, 10, 15) ⊂ ℤ untuk menemukan pembangkitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Pembagian Anggota Ideal oleh Elemen Norma Minimum difokuskan pada domain integral komutatif bersatuan; topik teknik reduksi ideal pada domain Dedekind dialihkan ke Buku 17–18, cabang Aljabar Komutatif, atau Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 5.A dan 9.B; dipakai di Subbab 9.D untuk menyelesaikan bukti I = (d). Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §46.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi bahwa r ∈ I sebelum mengklaim kontradiksi terhadap minimalitas N(d).</p>
  </details>
  <details>
  <summary><h3>D. Dua Inklusi Ideal untuk Menutup Bukti ED ⇒ PID</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa (d) ⊆ I (karena d ∈ I) dan I ⊆ (d) (karena setiap a = dq).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan pembuktian Teorema bahwa setiap Domain Euclid adalah PID melalui kesamaan dua inklusi himpunan.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti (d) ⊆ I dari sifat penutupan ideal; (2) bukti I ⊆ (d) dari Subbab 9.C; (3) kesimpulan resmi ED ⇒ PID dan akibat bagi ℤ, F[x], dan ℤ[i].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena d ∈ I dan I ideal, ∀ q ∈ D berlaku dq ∈ I ⇒ (d) ⊆ I; dari Subbab 9.C setiap a ∈ I memenuhi a = dq ∈ (d) ⇒ I ⊆ (d); jadi I = (d).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gabungkan kasus I = {0} (Subbab 9.A) dan I ≠ {0} (Subbab 9.B–9.C). 2) Tuliskan dua inklusi (d) ⊆ I dan I ⊆ (d) secara eksplisit. 3) Terapkan teorema ke ℤ, F[x], dan ℤ[i] bahwa seluruh idealnya utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada I = (3 + i, 1 + 3i) ⊂ ℤ[i], kombinasi (−i)(3 + i) + (1 + 3i) = (1 − 3i) + (1 + 3i) = 2 dan (3 + i) − 2 = 1 + i menunjukkan bahwa d = 1 + i ∈ I, sehingga (1 + i) ⊆ I. Sebaliknya, karena 3 + i = (1 + i)(2 − i) dan 1 + 3i = (1 + i)(2 + i), setiap anggota I merupakan kelipatan 1 + i sehingga I ⊆ (1 + i). Kedua inklusi menutup bukti bahwa I = (1 + i), dengan d = 1 + i sebagai elemen taknol bernorma minimum N(d) = 2 di I. Latihan: Buktikan bahwa setiap ideal di ℚ[x] berbentuk (f(x)) dengan f = 0 atau f monik tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvers yang gagal (PID tidak selalu ED, seperti ℤ[(1 + √−19)/2] di Subbab 5.E dan Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai bukti Bab 9; dipakai di Bab 10–12 untuk membuktikan PID ⇒ UFD. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembuktian arah (d) ⊆ I karena menganggapnya sudah jelas, padahal dalam penulisan bukti formal dua inklusi wajib ditunjukkan.</p>
  </details>
  <details>
  <summary><h3>E. Ideal Dua Generator dalam PID dan Eksistensi Bézout</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa dalam PID, (a, b) = (d) otomatis ada sehingga Teorema Bézout berlaku di semua PID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan eksistensi gcd dan identitas Bézout dalam sembarang PID (meskipun PID tersebut bukan Domain Euclid) tanpa memerlukan algoritme pembagian.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi (a, b) = (d) di dalam PID; (2) bukti d adalah gcd(a, b) dan d = ax + by; (3) konsekuensi bahwa domain Bézout berlaku pada PID non-ED seperti ℤ[(1 + √−19)/2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika D adalah PID dan a, b ∈ D, maka ideal I = (a, b) bersifat utama: I = (d) untuk suatu d ∈ D, sehingga d = ax + by dan d = gcd(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk ideal I = (a, b) = {ax + by : x, y ∈ D}. 2) Gunakan aksioma PID untuk menyatakan I = (d). 3) Tarik dua akibat langsung: d ∈ I memberi d = ax + by, dan a, b ∈ (d) memberi d ∣ a dan d ∣ b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di PID R = ℤ[(1 + √−19)/2] (yang bukan ED), meskipun algoritme Euclid tidak tersedia, untuk setiap dua elemen α, β ∈ R tetap dijamin ada x, y ∈ R sehingga αx + βy = gcd(α, β). Sebaliknya di ℤ[x] (bukan PID), (2, x) bukan utama sehingga tidak ada x, y dengan 2f(x) + xg(x) = 1. Latihan: Tunjukkan bahwa dalam PID, dua elemen relatif prima a, b selalu komaksimal: (a, b) = D.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 9.E (Ideal Dua Generator dalam PID dan Eksistensi Bézout) membatasi analisis pada kasus komutatif bersatuan, sementara domain Bézout tak-Noetherian (seperti gelanggang fungsi holomorfik utuh) yang bukan PID diserahkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 (Bézout) dengan Bab 9 (PID); dipakai di Bab 10.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2 (Proposition 5); Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira identitas Bézout hanya berlaku di Domain Euclid karena biasa dihitung lewat algoritme Euclid.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Elemen Taktereduksi dan Elemen Prima</h2></summary>
  <p><strong>Catatan:</strong> Batas: perbedaan konseptual antara irreducible dan prime dalam domain integral, ekuivalensi keduanya di PID, serta contoh tandingan ℤ[√−5].</p>
  <details>
  <summary><h3>A. Elemen Prima Selalu Mengakibatkan Taktereduksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa p ∣ ab ⇒ p ∣ a ∨ p ∣ b memaksa salah satu faktor dari p = xy adalah unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dalam sembarang domain integral D, setiap elemen prima pasti taktereduksi (irreducible).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi elemen taktereduksi (p ≠ 0, p ∉ D^×, dan p = ab ⇒ a ∈ D^× atau b ∈ D^×); (2) definisi elemen prima (p ≠ 0, p ∉ D^×, dan p ∣ ab ⇒ p ∣ a atau p ∣ b); (3) bukti prima ⇒ taktereduksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p prima dan p = ab, maka p ∣ ab ⇒ p ∣ a atau p ∣ b. Tanpa mengurangi keumuman p ∣ a, tulis a = pc; maka p = pcb ⇒ p(1 − cb) = 0 ⇒ cb = 1 ⇒ b ∈ D^×.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan p prima dalam domain integral D dan tuliskan p = ab. 2) Gunakan p ∣ ab untuk memilih p ∣ a (atau p ∣ b). 3) Substitusikan a = pc ke p = ab dan gunakan hukum pembatalan (Subbab 1.A) oleh p ≠ 0 untuk membuktikan b unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x], elemen x adalah prima karena ℤ[x]/(x) ≅ ℤ (domain integral), sehingga x pasti taktereduksi di ℤ[x]. Demikian pula 2 ∈ ℤ[x] prima karena ℤ[x]/(2) ≅ 𝔽₂[x] domain integral, maka 2 taktereduksi. Latihan: Tunjukkan bahwa argumen ini menggunakan hukum pembatalan oleh p ≠ 0, dan cari contoh gelanggang dengan pembagi nol di mana prima tidak berarti taktereduksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Elemen Prima Selalu Mengakibatkan Taktereduksi difokuskan pada domain integral komutatif bersatuan; topik elemen primal (Schreier domain) dialihkan ke Buku 17–18 (gelanggang umum) atau cabang Aljabar Komutatif lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 1.A dan 1.E; dibandingkan dengan arah sebaliknya di Subbab 10.B–10.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap definisi 'prima' dan 'taktereduksi' itu identik di semua domain integral, seperti halnya di ℤ.</p>
  </details>
  <details>
  <summary><h3>B. Ideal yang Dibangkitkan Elemen Taktereduksi dalam PID</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa dalam PID, p taktereduksi ⇒ (p) ideal maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dalam PID, ideal utama (p) yang dibangkitkan oleh elemen taktereduksi p merupakan ideal maksimal.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) penjumlahan ideal pengapit (p) ⊆ I ⊆ D; (2) penggantian I = (a) karena D PID; (3) penurunan p = ab ⇒ a ∈ D^× (I = D) atau b ∈ D^× (I = (p)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p taktereduksi di PID D dan (p) ⊆ I ⊆ D, tuliskan I = (a). Maka p ∈ (a) ⇒ p = ab untuk suatu b ∈ D; karena p taktereduksi, a ∈ D^× (I = D) atau b ∈ D^× (a ~ p ⇒ I = (p)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil ideal I dengan (p) ⊆ I ⊆ D. 2) Karena D PID, tulis I = (a). 3) Dari p ∈ (a), tulis p = ab dan terapkan definisi taktereduksi pada p. 4) Jika a unit, I = D; jika b unit, (a) = (p) sehingga I = (p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ[x], p(x) = x² + 1 taktereduksi (tak punya akar di ℚ), sehingga (x² + 1) adalah ideal maksimal di ℚ[x] dan kuosien ℚ[x]/(x² + 1) ≅ ℚ(i) merupakan medan! Sebaliknya di ℤ[x] (bukan PID), x² + 1 taktereduksi namun (x² + 1) ⊂ (2, x² + 1) ⊂ ℤ[x] bukan maksimal. Latihan: Buktikan bahwa dalam PID, setiap ideal prima taknol pasti maksimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur medan kuosien secara mendalam (dibahas pada buku perluasan medan).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Subbab 2.C dan definisi PID (Bab 9); menjadi jembatan bukti Subbab 10.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2 (Proposition 7) &amp; §8.3 (Proposition 12); Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ideal (p) maksimal untuk elemen taktereduksi p di UFD umum seperti ℤ[x] atau ℚ[x, y].</p>
  </details>
  <details>
  <summary><h3>C. PID Membuat Setiap Elemen Taktereduksi Menjadi Prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa dua jalur bukti—via (p) maksimal ⇒ prima atau langsung via Bézout (p, a) = (1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Lemma Euclid dalam PID: setiap elemen taktereduksi di dalam PID adalah elemen prima.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) jalur ideal maksimal: (p) maksimal ⇒ D/(p) medan ⇒ D/(p) domain ⇒ (p) prima ⇒ p prima; (2) jalur Bézout langsung: p ∣ ab ∧ p ∤ a ⇒ px + ay = 1 ⇒ b = bpx + bay; (3) ekuivalensi prima ⇔ taktereduksi di PID.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam PID D: p taktereduksi ⇔ (p) maksimal ⇔ (p) prima ⇔ p prima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan p taktereduksi di PID D dan p ∣ ab dengan p ∤ a. 2) Bentuk ideal (p, a) = (d). Karena d ∣ p dan p taktereduksi, d ~ p (mustahil karena p ∤ a) atau d ~ 1. 3) Jadi 1 = px + ay, kalikan dengan b: b = p(bx) + (ab)y ⇒ p ∣ b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[i], 3 adalah taktereduksi (N(3) = 9 dan tak ada elemen bernorma 3). Karena ℤ[i] adalah ED ⇒ PID, 3 otomatis prima di ℤ[i]: jika 3 ∣ (a + bi)(c + di), maka 3 ∣ (a + bi) atau 3 ∣ (c + di). Latihan: Verifikasi langsung dengan Bézout bahwa jika 2 + i ∣ (4 − 3i)(1 + 2i) di ℤ[i], maka 2 + i membagi salah satu faktornya.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 10.C (PID Membuat Setiap Elemen Taktereduksi Menjadi Prima) membatasi analisis pada kasus komutatif bersatuan, sementara karakterisasi umum domain GCD atau domain AP (Atom ⇒ Prima) diserahkan ke Buku 17–18 (gelanggang umum) atau cabang Aljabar Komutatif lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 9.E, 10.A, dan 10.B; berperan sebagai landasan struktural bukti keunikan faktorisasi pada Bab 12. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Lemma Euclid (p ∣ ab ⇒ p ∣ a atau p ∣ b) untuk elemen taktereduksi di domain yang bukan PID dan bukan UFD seperti ℤ[√−5].</p>
  </details>
  <details>
  <summary><h3>D. Contoh Tandingan Klasik pada Domain Non-UFD: ℤ[√−5]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa 6 = 2·3 = (1 + √−5)(1 − √−5) di ℤ[√−5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara lengkap bahwa 2, 3, 1 + √−5, dan 1 − √−5 semuanya taktereduksi di ℤ[√−5], tetapi bukan prima dan bukan saling associate.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi norma N(a + b√−5) = a² + 5b²; (2) bukti ketiadaan elemen bernorma 2 atau 3; (3) bukti 2 tidak prima dan ℤ[√−5] bukan UFD maupun PID.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di ℤ[√−5], N(a + b√−5) = a² + 5b² bersifat multiplikatif; N(2) = 4, N(3) = 9, N(1 ± √−5) = 6, sedangkan persamaan a² + 5b² = 2 dan a² + 5b² = 3 tidak memiliki solusi a, b ∈ ℤ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan unitnya hanya {±1} dari a² + 5b² = 1. 2) Untuk membuktikan 2 taktereduksi: andaikan 2 = xy ⇒ 4 = N(x)N(y); karena N = 2 mustahil, salah satu norma harus 1 (unit). 3) Ulangi untuk 3 (N = 9, tak ada N = 3) dan 1 ± √−5 (N = 6, tak ada N = 2 atau 3). 4) Tunjukkan 2 ∣ (1 + √−5)(1 − √−5) = 6 namun 2 ∤ (1 ± √−5) karena N(2) = 4 ∤ 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena 6 = 2·3 = (1 + √−5)(1 − √−5) memiliki dua faktorisasi menjadi elemen taktereduksi yang tak saling associate (normanya berbeda: 4, 9 vs 6, 6), ℤ[√−5] gagal menjadi UFD dan karenanya bukan PID (ideal (2, 1 + √−5) tidak utama). Latihan: Tunjukkan bahwa elemen 3 juga taktereduksi namun tidak prima pada faktorisasi 9 = 3·3 = (2 + √−5)(2 − √−5) di ℤ[√−5].</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Contoh Tandingan Klasik pada Domain Non-UFD: ℤ[√−5] terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju faktorisasi unik ideal (domain Dedekind) pada ℤ[√−5] secara penuh dibahas dalam Buku 17–18, cabang Aljabar Komutatif, atau Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengontraskan Subbab 10.C dengan kegagalan di domain non-UFD; dipakai kembali di Bab 18.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 13 §13.1–§13.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 6 = 2·3 = (1 + √−5)(1 − √−5) sudah cukup sebagai bukti non-UFD tanpa membuktikan terlebih dahulu bahwa keempat faktornya benar-benar taktereduksi dan tidak saling associate.</p>
  </details>
  <details>
  <summary><h3>E. Norma sebagai Saksi Ketaktereduksian dan Uji Unit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa jika N(α) prima di ℤ atau tidak terpecah menjadi dua norma nonunit, α taktereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan fungsi norma multiplikatif pada subring kuadratik ℤ[√d] sebagai alat uji cepat unit dan elemen taktereduksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) kriteria norma untuk unit (|N(α)| = 1); (2) kriteria cukup ketaktereduksian (|N(α)| prima di ℤ); (3) kasus norma komposit yang tetap taktereduksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam domain ℤ[√d] dengan norma N(a + b√d) = a² − d·b²: (1) α unit ⇔ |N(α)| = 1; (2) jika |N(α)| prima di ℤ, maka α taktereduksi; (3) jika |N(α)| = pq dan tidak ada elemen bernorma ±p, maka α juga taktereduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung N(α) = a² − d·b². 2) Faktorkan |N(α)| di ℤ. 3) Untuk setiap faktor sejati k ∣ |N(α)|, uji apakah persamaan a² − d·b² = ±k memiliki solusi bulat (sering kali mudah diuji secara modular).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[√−2], norma N(a + b√−2) = a² + 2b². Untuk α = 5, N(5) = 25 = 5·5. Uji a² + 2b² = 5: untuk b = 0, a² = 5 (gagal); untuk b = ±1, a² = 3 (gagal); untuk |b| ≥ 2, 2b² ≥ 8 lebih dari 5. Jadi tidak ada elemen bernorma 5, sehingga 5 taktereduksi di ℤ[√−2]. Sebaliknya, untuk α = 3, 3 = (1 + √−2)(1 − √−2) dengan N(1 ± √−2) = 3. Latihan: Gunakan analisis modulo 3 untuk membuktikan bahwa 3 tidak dapat difaktorkan menjadi norma lebih kecil di ℤ[√−5].</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Norma sebagai Saksi Ketaktereduksian dan Uji Unit hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai teori bentuk kuadratik biner Gauss secara umum ditempatkan di Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 7.D dan 10.D menjadi metode umum pengujian elemen taktereduksi. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.5 & Bab 13 §13.2; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konvers kriteria (2) berlaku, yaitu menyangka |N(α)| komposit pasti berarti α tereduksi (salah untuk 3 ∈ ℤ[i] dan 5 ∈ ℤ[√−2]).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Keberadaan Faktorisasi dalam PID</h2></summary>
  <p><strong>Catatan:</strong> Batas: pembuktian bagian eksistensi dari teorema PID ⇒ UFD melalui kondisi rantai naik (ACC untuk ideal utama / sifat Noetherian PID). Keunikan dibahas di Bab 12.</p>
  <details>
  <summary><h3>A. Gabungan (Union) Rantai Menaik Ideal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa ⋃ I_n adalah ideal apabila I₁ ⊆ I₂ ⊆ ... merupakan rantai naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa gabungan dari suatu rantai naik takhingga ideal-ideal dalam gelanggang komutatif tetap membentuk sebuah ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi rantai menaik ideal I₁ ⊆ I₂ ⊆ I₃ ⊆ ...; (2) bukti gabungan J = ⋃_{k≥1} I_k tertutup terhadap penjumlahan/pengurangan dan perkalian gelanggang; (3) mengapa gabungan dua ideal tak bersarang tidak selalu ideal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I₁ ⊆ I₂ ⊆ ... adalah rantai menaik ideal di R, maka J = ⋃_{k≥1} I_k adalah ideal di R: ∀ x, y ∈ J, ∃ m, n dengan x ∈ I_m, y ∈ I_n ⇒ keduanya di I_{maks(m, n)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil x, y ∈ J, temukan indeks m dan n sehingga x ∈ I_m dan y ∈ I_n. 2) Tetapkan M = maks(m, n); karena rantai menaik, x, y ∈ I_M. 3) Gunakan sifat ideal I_M untuk memperoleh x − y ∈ I_M ⊆ J dan rx ∈ I_m ⊆ J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, rantai ideal utama (24) ⊆ (12) ⊆ (6) ⊆ (3) ⊆ (3) ⊆ ... memiliki gabungan (3), yang memang ideal. Sebaliknya, gabungan dua ideal tak bersarang (2) ∪ (3) di ℤ bukanlah ideal karena 2, 3 ∈ (2) ∪ (3) tetapi 2 + 3 = 5 ∉ (2) ∪ (3). Latihan: Buktikan mengapa syarat I_k tersarang (nested) wajib dipakai saat membuktikan x − y ∈ J.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 11.A (Gabungan (Union) Rantai Menaik Ideal) membatasi analisis pada kasus komutatif bersatuan, sementara gelanggang Noetherian umum dan Teorema Basis Hilbert secara menyeluruh diserahkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama pembuktian Ascending Chain Condition (ACC) di Subbab 11.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §45.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa gabungan dua ideal pada umumnya bukan ideal, sehingga tidak menjelaskan peran indeks M = maks(m, n) pada rantai menaik.</p>
  </details>
  <details>
  <summary><h3>B. Stabilisasi Rantai Ideal pada PID</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa J = (a) dan a ∈ I_N memaksa I_n = I_N untuk semua n ≥ N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Kondisi Rantai Naik (ACC) pada PID: setiap rantai menaik ideal pada PID harus berhenti (stabil) pada indeks terhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) penerjemahan gabungan J = (a) karena D PID; (2) penarikan a ∈ I_N untuk suatu N; (3) rantai inklusi I_N ⊆ I_n ⊆ J = (a) ⊆ I_N.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam PID D, setiap rantai I₁ ⊆ I₂ ⊆ ... memiliki gabungan J = (a). Karena a ∈ J = ⋃ I_k, terdapat N ≥ 1 dengan a ∈ I_N, sehingga ∀ n ≥ N berlaku I_N ⊆ I_n ⊆ J = (a) ⊆ I_N ⇒ I_n = I_N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk J = ⋃_{k≥1} I_k (ideal menurut Subbab 11.A). 2) Gunakan sifat PID agar J = (a) untuk suatu a ∈ D. 3) Karena a ∈ J, pilih indeks N sehingga a ∈ I_N. 4) Tarik kesimpulan (a) ⊆ I_N dan stabilitas I_n = I_N untuk semua n ≥ N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada PID ℤ, setiap rantai (n₁) ⊂ (n₂) ⊂ ... berkorespondensi dengan pembagian ketat n_{k+1} ∣ n_k (dengan |n_{k+1}| kurang dari |n_k|), sehingga pasti berhenti paling lambat saat mencapai (1). Pada gelanggang bukan PID seperti ℤ[x], tidak semua idealnya utama namun ia tetap Noetherian sehingga setiap rantai idealnya stabil. Sebaliknya, pada domain non-Noetherian seperti gelanggang fungsi holomorfik atau ℤ + xℚ[x], rantai (x) ⊂ (x/2) ⊂ (x/4) ⊂ (x/8) ⊂ ... terus naik tak berhenti. Latihan: Tunjukkan bahwa rantai (x) ⊂ (x/2) ⊂ (x/4) ⊂ ... pada subring ℤ + xℚ[x] tidak pernah stabil.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Stabilisasi Rantai Ideal pada PID terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju ACC khusus untuk ideal utama (ACCP) pada UFD non-PID (misal ℤ[x]) dibahas dalam Buku 17–18 (gelanggang umum) atau cabang Aljabar Komutatif lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Subbab 11.A; menjadi alat kontradiksi untuk membuktikan eksistensi faktorisasi di Subbab 11.C–11.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rantai menaik ideal di UFD non-PID tidak stabil, padahal ℤ[x] tetap Noetherian (setiap UFD memenuhi ACCP—ACC untuk ideal utama—meski bukan PID).</p>
  </details>
  <details>
  <summary><h3>C. Pemfaktoran Elemen Reducible Menghasilkan Ideal Utama Lebih Besar Secara Ketat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa a = bc dengan b, c ∉ D^× ⇒ (a) ⊂ (b) secara sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan pemfaktoran tak-trivial suatu elemen a menjadi inklusi ideal utama yang membesar secara ketat.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pemecahan elemen tereduksi a = bc; (2) inklusi (a) ⊆ (b); (3) pembuktian inklusi sejati (a) ≠ (b) karena c bukan unit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a = bc dengan b, c bukan unit di domain integral D, maka (a) ⊂ (b) secara ketat (proper subset).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dari a = bc ∈ (b), diperoleh (a) ⊆ (b). 2) Andaikan (a) = (b); menurut Subbab 2.C, b ∣ a dan a ∣ b ⇒ b = u·a = ubc untuk suatu u ∈ D^×. 3) Pembatalan oleh b ≠ 0 memberi 1 = uc, kontradiksi karena c bukan unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, 12 = 3·4 dengan 3, 4 bukan unit; sesuai kaidah di atas, (12) = 12ℤ ⊂ 3ℤ = (3) secara ketat karena 3 ∉ (12). Sebaliknya bila kita memfaktorkan 12 = (−1)(−12), faktor −1 adalah unit sehingga (−12) = (12) tidak membesar secara ketat. Latihan: Tunjukkan bahwa untuk f(x) = x² − 1 = (x − 1)(x + 1) di ℚ[x], berlaku (x² − 1) ⊂ (x − 1) secara sejati.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Pemfaktoran Elemen Reducible Menghasilkan Ideal Utama Lebih Besar Secara Ketat hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai ideal fraksional atau pembalikan ideal ditempatkan di Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Subbab 2.C dan menjadi langkah pembangun rantai menaik dalam Subbab 11.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §45.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat 'c bukan unit' saat menyimpulkan (a) ⊂ (b) dari a = bc.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Kontradiksi Eksistensi Faktorisasi Taktereduksi dalam PID</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa pengandaian elemen tak berfaktor menghasilkan rantai (a₀) ⊂ (a₁) ⊂ (a₂) ⊂ ... yang melanggar ACC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bagian pertama Teorema PID ⇒ UFD: setiap elemen taknol nonunit dalam PID dapat ditulis sebagai hasil kali berhingga elemen taktereduksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pengandaian himpunan elemen yang gagal difaktorkan; (2) konstruksi rekursif a_n = a_{n+1} b_{n+1} dengan a_{n+1} ikut gagal difaktorkan; (3) kontradiksi terhadap stabilisasi rantai (Subbab 11.B).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a₀ ∈ D\({0} ∪ D^×) tidak dapat ditulis sebagai produk berhingga elemen taktereduksi, maka a₀ tereduksi: a₀ = a₁ b₁, dan setidaknya satu faktor (katakan a₁) juga tidak dapat difaktorkan menjadi produk elemen taktereduksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan a₀ bukan produk berhingga elemen taktereduksi. 2) Maka a₀ sendiri tidak taktereduksi, jadi a₀ = xy dengan x, y nonunit. 3) Jika x dan y keduanya dapat difaktorkan menjadi elemen taktereduksi, a₀ pun demikian (kontradiksi); pilih salah satunya sebagai a₁. 4) Ulangi untuk membangun rantai ketat (a₀) ⊂ (a₁) ⊂ (a₂) ⊂ ... yang melanggar Subbab 11.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan domain non-ACCP seperti gelanggang bilangan bulat aljabar semua bilangan aljabar ℤ̄ (gelanggang semua bilangan bulat aljabar): elemen 2 = √2 · √2 = ⁴√2 · ⁴√2 · ⁴√2 · ⁴√2 terus terpecah tanpa batas (tidak punya faktor taktereduksi sama sekali!), menghasilkan rantai tak berhenti (2) ⊂ (√2) ⊂ (⁴√2) ⊂ ... . Dalam PID hal ini dicegah oleh stabilisasi rantai ideal. Latihan: Jelaskan mengapa bukti eksistensi ini bersifat non-konstruktif dan bandingkan dengan pembuktian di ED menggunakan induksi pada N(a).</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Bukti Kontradiksi Eksistensi Faktorisasi Taktereduksi dalam PID difokuskan pada domain integral komutatif bersatuan; topik aksioma pilihan terhitung (Dependent Choice) dalam konstruksi barisan rekursif dialihkan ke bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 11.B dan 11.C; menyelesaikan separuh bagian dari Bab 12. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3 (Theorem 14); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembuktian eksistensi faktorisasi bisa dilakukan dengan induksi pada ukuran di PID sembarang—PID umum seperti ℤ[(1+√−19)/2] tidak selalu punya norma Euclid, sehingga harus memakai ACC.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Kasus Unit dan Elemen Nol dalam Faktorisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa 0 tidak difaktorkan dan unit dipandang sebagai produk kosong (atau ditaruh di depan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara tepat batas domain definisi faktorisasi unik agar tidak terjadi kontradiksi pada 0 dan elemen unit.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) alasan 0 bukan produk taktereduksi (0 = 0·a tidak unik); (2) konvensi produk kosong (0 faktor taktereduksi) bagi unit u ∈ D^×; (3) penulisan bentuk kanonik a = u · p₁^{e₁} ··· p_k^{e_k}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi faktorisasi unik berlaku khusus untuk himpunan D \ ({0} ∪ D^×); unit u dapat dipahami sebagai hasil kali kosong dengan faktor penyerta u, sedangkan 0 dikecualikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebelum memfaktorkan x ∈ D, uji x = 0 (tolak dari faktorisasi) dan x ∈ D^× (sudah berstatus unit). 2) Jika x ∉ {0} ∪ D^×, tuliskan x = p₁ p₂ ··· p_r dengan tiap p_i taktereduksi. 3) Kumpulkan faktor yang saling associate hingga diperoleh x = u · ∏ q_j^{e_j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ, −24 ditulis (−1)·2³·3 (unit u = −1 di depan, faktor prima positif 2, 3); di ℤ[i], 6 = 2·3 = (−i)(1 + i)²·3 (unit u = −i, faktor prima Gaussian kuadran I: 1 + i dan 3). Jika 1 dimasukkan sebagai 'prima', maka 6 = 1·2·3 = 1²·2·3 merusak keunikan panjang faktorisasi! Latihan: Tuliskan bentuk kanonik 10 − 10i di ℤ[i] dengan unit kuadran dan faktor prima kuadran I.</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Penanganan Kasus Unit dan Elemen Nol dalam Faktorisasi hanya mencakup struktur inti pada Bab 11; bahasan mengenai monoid bebas abelian pada ideal fraksional menjadi bagian dari Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menetapkan konvensi penulisan faktorisasi untuk Bab 12 dan Bab 13. Sumber: Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18; David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 1 atau unit lain sebagai elemen taktereduksi sehingga panjang faktorisasi menjadi tidak terdefinisi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Keunikan Faktorisasi dalam PID</h2></summary>
  <p><strong>Catatan:</strong> Batas: pembuktian bagian keunikan dari teorema PID ⇒ UFD melalui keprimaan elemen taktereduksi, pemasangan satu-satu, pembatalan, dan induksi matematika.</p>
  <details>
  <summary><h3>A. Elemen Prima Membagi Produk Berhingga Faktor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa p ∣ (q₁ q₂ ··· q_s) ⇒ ∃ j sehingga p ∣ q_j.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas sifat elemen prima dari dua faktor ke produk sebarang s ≥ 1 faktor dengan induksi matematika.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) kasus dasar s = 1 dan s = 2; (2) pemisahan asosiatif q₁ · (q₂ ··· q_s); (3) penarikan indeks j di mana p ∣ q_j.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p elemen prima di domain D dan p ∣ ∏_{j=1}^s q_j, maka terdapat indeks j ∈ {1, ..., s} sedemikian hingga p ∣ q_j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk s = 1: p ∣ q₁ jelas memberi j = 1. 2) Untuk s ≥ 2: tulis produk sebagai q₁ · Q dengan Q = q₂ ··· q_s. 3) Karena p prima, p ∣ q₁ (selesai) atau p ∣ Q; terapkan hipotesis induksi pada Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ[x], p(x) = x − 2 adalah prima; jika (x − 2) ∣ (x² + 1)(x − 5)(x² − 4), maka (x − 2) harus membagi salah satu dari tiga faktor tersebut (yakni x² − 4). Sebaliknya untuk elemen non-prima seperti 6 ∈ ℤ, 6 ∣ 2·3·5 namun 6 ∤ 2, 6 ∤ 3, 6 ∤ 5. Latihan: Buktikan bahwa jika p ∣ q₁ q₂ ··· q_s dengan p dan semua q_j taktereduksi dalam PID, maka p ~ q_j untuk suatu j.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Elemen Prima Membagi Produk Berhingga Faktor hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai lema pengangkatan Hensel ditempatkan di Buku 17–18 (gelanggang umum) atau cabang Aljabar Komutatif lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengandalkan Subbab 10.C (taktereduksi = prima di PID); menjadi langkah pertama keunikan faktorisasi di Subbab 12.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan p = q_j (kesamaan persis) alih-alih p ~ q_j (kesamaan hingga unit) saat semua faktornya taktereduksi.</p>
  </details>
  <details>
  <summary><h3>B. Memasangkan Faktor Taktereduksi Hingga Associate</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa p₁ ∣ q_j dan q_j taktereduksi memaksa q_j = u · p₁ dengan u ∈ D^×.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa keterbagian antara dua elemen taktereduksi memaksa keduanya berada pada kelas associate yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) substitusi p₁ ∣ q_j menjadi q_j = u p₁; (2) penerapan definisi q_j taktereduksi untuk mengeliminasi kemungkinan p₁ unit; (3) penetapan u ∈ D^× dan penukaran indeks j ke posisi 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p₁ dan q_j keduanya elemen taktereduksi dan p₁ ∣ q_j, maka q_j = u p₁; karena p₁ ∉ D^× dan q_j taktereduksi, wajib u ∈ D^×, sehingga p₁ ~ q_j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dari p₁ ∣ q_j tulis q_j = u p₁ untuk suatu u ∈ D. 2) Karena q_j taktereduksi, salah satu dari u atau p₁ adalah unit. 3) Karena p₁ taktereduksi, p₁ ∉ D^× sehingga u ∈ D^×. 4) Tukar urutan faktor sehingga q_j berada di posisi q₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℤ[i], bila 1 + i membagi faktor taktereduksi −1 + i, maka −1 + i = i(1 + i) dengan i ∈ ℤ[i]^×. Dalam ℚ[x], jika x − 2 membagi 3x − 6, maka 3x − 6 = 3(x − 2) dengan 3 ∈ ℚ^×. Latihan: Tunjukkan bahwa dua bilangan prima bulat positif p dan q yang memenuhi p ∣ q harus sama persis p = q karena satu-satunya unit positif di ℤ adalah 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Memasangkan Faktor Taktereduksi Hingga Associate difokuskan pada domain integral komutatif bersatuan; topik klasifikasi elemen primer dalam modul dialihkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 12.A; menyiapkan langkah pembatalan di Subbab 12.C. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2; John B. Fraleigh, A First Course in Abstract Algebra, Ed. ke-7 (2003), §45.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan p₁ ∣ q_j ⇒ p₁ = q_j secara langsung tanpa membuang kemungkinan p₁ adalah unit atau memasukkan faktor unit u.</p>
  </details>
  <details>
  <summary><h3>C. Pembatalan Satu Pasangan Faktor dalam Produk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa p₁ p₂ ··· p_r = u p₁ q'₂ ··· q'_s ⇒ p₂ ··· p_r = (u q'₂) q'₃ ··· q'_s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan reduksi panjang faktorisasi dengan membatalkan p₁ ≠ 0 dan menyerap unit u ke salah satu faktor tersisa.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pemakaian hukum pembatalan Subbab 1.A oleh p₁ ≠ 0; (2) penyerapan unit u ke faktor kedua (u·q'₂ tetap taktereduksi); (3) kasus khusus bila sisi kanan hanya tersisa unit (s = 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari p₁ p₂ ··· p_r = p₁ (u q'₂ ··· q'_s) dengan p₁ ≠ 0 di domain integral D, diperoleh p₂ ··· p_r = (u q'₂) · q'₃ ··· q'_s, di mana u q'₂ masih taktereduksi dan associate dengan q'₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan q_j = u p₁ ke persamaan produk dan pindahkan p₁ ke depan dengan sifat komutatif. 2) Batalkan p₁ ≠ 0 dari kedua ruas menggunakan Subbab 1.A. 3) Bila s ≥ 2, serap unit u ke q'₂ (jika s = 1, tersisa p₂···p_r = u ∈ D^× yang memaksa r = 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[i], misalkan (1 + i)(2 + i) = (1 − i)(−1 + 2i): karena 1 − i = −i(1 + i), tuliskan (1 + i)(2 + i) = (1 + i)·[(−i)(−1 + 2i)]. Pembatalan oleh 1 + i ≠ 0 menghasilkan 2 + i = 2 + i (atau unit terserap ke −1 + 2i). Latihan: Buktikan bahwa jika p₁ taktereduksi dan u ∈ D^×, maka u·p₁ juga taktereduksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Pembatalan Satu Pasangan Faktor dalam Produk hanya mencakup struktur inti pada Bab 12; bahasan mengenai pembatalan pada monoid nonkomutatif menjadi bagian dari Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 1.A dan 12.B; mengumpankan bentuk tereduksi ke induksi di Subbab 12.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa perkalian faktor taktereduksi q'₂ oleh unit u tetap menghasilkan elemen taktereduksi yang berasosiasi dengannya.</p>
  </details>
  <details>
  <summary><h3>D. Induksi Matematika pada Banyaknya Faktor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa induksi pada r menjamin r = s dan pemetaan bijektif associate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan bukti keunikan faktorisasi dalam PID melalui induksi pada jumlah faktor taktereduksi r.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) kasus dasar r = 1 (p₁ = q₁ ··· q_s ⇒ s = 1 karena p₁ taktereduksi); (2) langkah induksi r − 1 ⇒ r; (3) penarikan kesimpulan PID ⇒ UFD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p₁ ··· p_r = q₁ ··· q_s dengan semua p_i, q_j taktereduksi dalam PID D, maka r = s dan ada permutasi σ ∈ S_r sehingga p_i ~ q_{σ(i)} untuk setiap i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Basis r = 1: p₁ = q₁ · (q₂ ··· q_s); karena p₁ taktereduksi dan q_j nonunit, s harus 1 dan p₁ = q₁. 2) Langkah induksi: pasangkan p₁ ~ q_j (Subbab 12.B) dan batalkan (Subbab 12.C). 3) Terapkan hipotesis induksi pada r − 1 faktor tersisa untuk menyimpulkan r − 1 = s − 1 dan bijeksi associate.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila kita memiliki 60 = 2·2·3·5 dan 60 = (−5)·(−2)·3·2 di ℤ, basis induksi dan tiga kali pembatalan memasangkan 2 ~ −2, 2 ~ 2, 3 ~ 3, dan 5 ~ −5, sekaligus memastikan r = s = 4. Latihan: Tunjukkan bagian mana dalam bukti ini yang akan runtuh bila dijalankan di ℤ[√−5] untuk 6 = 2·3 = (1 + √−5)(1 − √−5).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 12.D (Induksi Matematika pada Banyaknya Faktor) membatasi analisis pada kasus komutatif bersatuan, sementara keunikan faktorisasi pada domain Krull diserahkan ke Buku 17–18, cabang Aljabar Komutatif, atau Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembuktian Teorema PID ⇒ UFD (bersama Bab 11); digunakan di Bab 13 untuk sifat pembagi UFD. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2–§8.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kasus dasar r = 1 atau tidak membuktikan r = s sebelum menyimpulkan korespondensi satu-satu.</p>
  </details>
  <details>
  <summary><h3>E. Sertifikat Lengkap Teorema ED ⇒ PID ⇒ UFD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa rangkuman rantai bukti lengkap beserta definisi aksiomatik UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh rantai implikasi Medan ⇒ ED ⇒ PID ⇒ UFD sebagai satu kerangka deduktif utuh dan kriteria verifikasi UFD.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) dua aksioma definisi Unique Factorization Domain (eksistensi + keunikan hingga urutan dan unit); (2) peta dependensi bukti dari Bab 5 sampai Bab 12; (3) posisi Teorema Dasar Aritmetika dan faktorisasi F[x] sebagai kasus khusus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain integral D adalah UFD jika: (UFD-1) setiap a ∈ D\({0} ∪ D^×) adalah produk berhingga elemen taktereduksi; (UFD-2) faktorisasi tersebut tunggal hingga urutan dan relasi associate.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi ED ⇒ PID lewat elemen norma minimum (Bab 9). 2) Verifikasi PID memberi ACC (Bab 11) → (UFD-1). 3) Verifikasi PID menjadikan taktereduksi = prima (Bab 10) → (UFD-2) (Bab 12). 4) Terapkan pada ℤ, ℤ[i], dan F[x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai contoh terhitung rantai ED ⇒ PID ⇒ UFD: (1) Di ℤ (ED bernorma |n|), pemecahan 60 = 2·30 = 2·2·15 = 2²·3·5 dijamin berhenti oleh kondisi rantai naik ideal (dari sifat PID ℤ), dan keunikannya dijamin oleh sifat keprimaan 2, 3, 5 (dari p taktereduksi ⇒ (p) maksimal ⇒ p prima di PID). (2) Di ℚ[x] (ED berderajat deg), x⁴ − 1 = (x² − 1)(x² + 1) = (x − 1)(x + 1)(x² + 1) berhenti karena derajat faktor sejati turun ketat dan tunggal hingga urutan serta skalar unit ℚ^×. Latihan: Terapkan sertifikat ED ⇒ PID ⇒ UFD langkah demi langkah untuk memfaktorkan 4 + 4i di ℤ[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas apakah konvers UFD ⇒ PID berlaku (dibuktikan salah oleh ℤ[x] pada Bab 16 dan Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis Paruh Kedua buku (Bab 5–12) sebelum masuk ke struktur UFD dan Lemma Gauss pada Bab 13–16. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Teorema Dasar Aritmetika di ℤ perlu dibuktikan sebelum masuk ke UFD tanpa menyadari bahwa ℤ sendiri adalah contoh pertama rantai ED ⇒ PID ⇒ UFD.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Struktur Pembagi dalam UFD</h2></summary>
  <p><strong>Catatan:</strong> Batas: karakterisasi keprimaan elemen taktereduksi dalam sembarang UFD, formula eksponen min/maks untuk gcd dan lcm, serta perbedaan koprima vs komaksimal.</p>
  <details>
  <summary><h3>A. Elemen Taktereduksi Otomatis Prima dalam UFD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa tanpa perlu sifat PID, aksioma keunikan UFD memaksa setiap taktereduksi menjadi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dalam sembarang UFD (termasuk yang bukan PID seperti ℤ[x]), setiap elemen taktereduksi adalah prima.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pemecahan a, b menjadi faktor taktereduksi; (2) pengandaian p ∣ ab ⇒ ab = pc; (3) penggunaan keunikan UFD pada ab = pc untuk menempatkan p ~ suatu faktor di a atau b.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam UFD D, p taktereduksi ⇔ p prima: jika p ∣ ab, tulis ab = pc, faktorkan a, b, c atas elemen taktereduksi, maka oleh keunikan UFD p harus berasosiasi dengan salah satu faktor taktereduksi milik a atau milik b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan p taktereduksi dan p ∣ ab, jadi ab = pc. 2) Jika a = 0 atau b = 0, p ∣ 0 jelas; jika a atau b unit, p ∣ b atau p ∣ a langsung. 3) Faktorkan a = u ∏ a_i, b = v ∏ b_j, c = w ∏ c_k; bandingkan faktorisasi ab dan pc melalui keunikan UFD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x] (UFD bukan PID), f(x) = x² + 1 adalah taktereduksi. Karena ℤ[x] adalah UFD, x² + 1 otomatis prima—artinya (x² + 1) adalah ideal prima di ℤ[x], sehingga jika (x² + 1) ∣ g(x)h(x) di ℤ[x], maka (x² + 1) ∣ g(x) atau (x² + 1) ∣ h(x). Latihan: Buktikan kebalikan teorema: domain integral dengan ACCP di mana setiap elemen taktereduksi prima pasti UFD.</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Elemen Taktereduksi Otomatis Prima dalam UFD hanya mencakup struktur inti pada Bab 13; bahasan mengenai domain Krull atau grup kelas pembagi (divisor class group) menjadi bagian dari Buku 17–18, cabang Aljabar Komutatif, atau Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai definisi UFD (Subbab 12.E); menjadi dasar eksponen prima di Subbab 13.B–13.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3 (Proposition 10); Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti 'taktereduksi ⇒ prima' di UFD harus melewati ideal maksimal (p), padahal di ℤ[x] ideal (x² + 1) bukan maksimal.</p>
  </details>
  <details>
  <summary><h3>B. Gcd dari Eksponen Minimum pada Faktorisasi Prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa v_p(gcd(a, b)) = min(e_i, f_i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan eksistensi dan rumus eksplisit gcd(a, b) dalam sembarang UFD melalui eksponen minimum faktor prima.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) representasi a = u ∏ p_i^{e_i} dan b = v ∏ p_i^{f_i} dengan e_i, f_i ≥ 0; (2) kriteria keterbagian c ∣ a ⇔ ∀ i, v_{p_i}(c) ≤ e_i; (3) verifikasi dua syarat universal gcd.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a = u ∏ p_i^{e_i} dan b = v ∏ p_i^{f_i} dalam UFD D (p_i tidak saling associate), maka d = ∏ p_i^{min(e_i, f_i)} memenuhi kedua syarat universal gcd(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Samakan basis himpunan prima {p_1, ..., p_k} dengan mengizinkan eksponen 0. 2) Cek d ∣ a dan d ∣ b karena min(e_i, f_i) ≤ e_i, f_i. 3) Untuk sebarang pembagi bersama c = w ∏ p_i^{g_i} (tidak boleh ada prima lain karena keunikan), berlaku g_i ≤ e_i dan g_i ≤ f_i ⇒ g_i ≤ min(e_i, f_i) ⇒ c ∣ d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x], faktorkan f = 12(x − 1)²(x + 2) = 2²·3¹·(x − 1)²·(x + 2)¹ dan g = 18(x − 1)(x + 2)³ = 2¹·3²·(x − 1)¹·(x + 2)³. Eksponen minimum memberi gcd(f, g) = 2¹·3¹·(x − 1)¹·(x + 2)¹ = 6(x − 1)(x + 2). Latihan: Hitung gcd(36(x² − 1), 24(x − 1)²) di ℤ[x] menggunakan faktorisasi prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 13.B (Gcd dari Eksponen Minimum pada Faktorisasi Prima) membatasi analisis pada kasus komutatif bersatuan, sementara efisiensi komputasi (faktorisasi prima lambat dibanding Euclid bila tersedia) diserahkan ke bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 3.A dan 13.A; menjadi pasangan langsung Subbab 13.C untuk lcm. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3 (Proposition 13); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor prima konstanta (seperti 2 dan 3) saat menghitung gcd di ℤ[x], padahal di ℤ[x] bilangan prima bulat juga termasuk elemen prima.</p>
  </details>
  <details>
  <summary><h3>C. Lcm dari Eksponen Maksimum pada Faktorisasi Prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa v_p(lcm(a, b)) = maks(e_i, f_i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan eksistensi lcm(a, b) dalam sembarang UFD melalui eksponen maksimum faktor prima.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) representasi basis sama a, b; (2) verifikasi m = ∏ p_i^{maks(e_i, f_i)} adalah kelipatan bersama; (3) bukti m ∣ n untuk setiap kelipatan bersama n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam UFD D, untuk a = u ∏ p_i^{e_i} dan b = v ∏ p_i^{f_i}, elemen m = ∏ p_i^{maks(e_i, f_i)} memenuhi definisi universal lcm(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena e_i, f_i ≤ maks(e_i, f_i), maka a ∣ m dan b ∣ m. 2) Ambil kelipatan bersama n ≠ 0; tulis faktorisasi primanya n = w ∏ p_i^{h_i} · q_j^{...}. 3) Dari a ∣ n dan b ∣ n didapat h_i ≥ e_i dan h_i ≥ f_i ⇒ h_i ≥ maks(e_i, f_i) ⇒ m ∣ n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan contoh f = 2²·3¹·(x − 1)²·(x + 2)¹ dan g = 2¹·3²·(x − 1)¹·(x + 2)³ di ℤ[x], eksponen maksimum memberi lcm(f, g) = 2²·3²·(x − 1)²·(x + 2)³ = 36(x − 1)²(x + 2)³. Latihan: Hitung lcm(1 + i, 2) di ℤ[i] menggunakan faktorisasi prima Gaussian.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Lcm dari Eksponen Maksimum pada Faktorisasi Prima terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju kisi distributif ideal utama dibahas dalam cabang Aljabar Universal atau Teori Tatanan.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 3.C dan 13.B; dipakai di Subbab 13.D untuk hukum hasil kali gcd·lcm. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis eksponen maks menjadi rata-rata atau jumlah, atau lupa memasukkan faktor prima yang hanya muncul di salah satu elemen (eksponen 0 di elemen lain).</p>
  </details>
  <details>
  <summary><h3>D. Hukum Hasil Kali Gcd dan Lcm di Domain UFD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa min(e, f) + maks(e, f) = e + f memberi gcd(a, b)·lcm(a, b) ~ ab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan identitas hasil kali gcd(a, b) · lcm(a, b) ~ ab dalam sembarang UFD.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) identitas bilangan bulat min(e, f) + maks(e, f) = e + f; (2) penjumlahan eksponen pada perkalian dua produk prima; (3) penyerapan faktor unit u·v.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a, b ∈ D\{0} dalam UFD D: gcd(a, b) · lcm(a, b) = (∏ p_i^{min(e_i, f_i)})(∏ p_i^{maks(e_i, f_i)}) = ∏ p_i^{e_i + f_i} ~ ab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan gcd dan lcm dalam bentuk kanonik tanpa unit (atau dengan unit). 2) Kalikan kedua ekspresi dan terapkan min(e_i, f_i) + maks(e_i, f_i) = e_i + f_i pada tiap basis p_i. 3) Bandingkan dengan ab = (uv) ∏ p_i^{e_i + f_i} untuk menyimpulkan hubungan associate.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Subbab 13.B–13.C di ℤ[x]: gcd(f, g)·lcm(f, g) = 6(x − 1)(x + 2) · 36(x − 1)²(x + 2)³ = 216(x − 1)³(x + 2)⁴, yang sama persis dengan f·g = 12(x − 1)²(x + 2) · 18(x − 1)(x + 2)³ = 216(x − 1)³(x + 2)⁴. Latihan: Perluas atau uji apakah identitas serupa berlaku untuk 3 bilangan a, b, c (uji dengan 2, 3, 6 di ℤ).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Hukum Hasil Kali Gcd dan Lcm di Domain UFD hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai identitas inklusi-eksklusi untuk lcm banyak bilangan ditempatkan di cabang Kombinatorika atau Teori Bilangan Elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai konstruktif Subbab 13.B–13.C; menunjukkan bahwa setiap UFD adalah domain GCD. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3; Kenneth H. Rosen, Elementary Number Theory and Its Applications, Ed. ke-6 (2011), Bab 3 §3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi secara keliru ke 3 elemen: gcd(a, b, c)·lcm(a, b, c) umumnya TIDAK berasosiasi dengan abc (contoh 2, 2, 2 memberi 2·2 = 4 ≠ 8).</p>
  </details>
  <details>
  <summary><h3>E. Elemen Koprima Tidak Selalu Komaksimal di UFD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa di UFD non-PID, gcd(a, b) ~ 1 tidak menjamin (a, b) = D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan secara tegas antara 'relatif prima / koprima' (gcd(a, b) ~ 1) dengan 'komaksimal' ((a, b) = D) dalam UFD yang bukan PID.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi koprima vs komaksimal; (2) bukti komaksimal ⇒ koprima di semua domain integral; (3) kegagalan arah balik pada ℤ[x] dan ℚ[x, y].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam domain integral D: (a, b) = D ⇒ ∃ x, y dengan ax + by = 1 ⇒ gcd(a, b) ~ 1; tetapi dalam UFD non-PID, gcd(a, b) ~ 1 belum tentu memaksa (a, b) = D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buktikan arah maju lewat ax + by = 1 (Subbab 4.C). 2) Untuk arah balik pada UFD non-PID: pilih dua elemen taktereduksi tak berasosiasi yang terletak dalam satu ideal sejati maksimal (seperti 2, x ∈ (2, x) ⊂ ℤ[x] atau x, y ∈ (x, y) ⊂ ℚ[x, y]). 3) Verifikasi gcd = 1 namun idealnya bukan D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ[x, y], elemen x dan y keduanya taktereduksi dan tidak saling associate, sehingga dari Subbab 13.B diperoleh gcd(x, y) = 1 (koprima). Namun setiap elemen dalam ideal (x, y) = xℚ[x, y] + yℚ[x, y] memiliki suku konstan 0, sehingga 1 ∉ (x, y) dan (x, y) ≠ ℚ[x, y]. Akibatnya Teorema Sisa Cina versi (a) + (b) = D tidak berlaku untuk (x) dan (y) di ℚ[x, y]! Latihan: Tunjukkan pasangan polinomial 3 dan x² + 1 di ℤ[x] adalah koprima tetapi tidak komaksimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Elemen Koprima Tidak Selalu Komaksimal di UFD difokuskan pada domain integral komutatif bersatuan; topik Teorema Sisa Cina umum pada ideal-ideal komaksimal dialihkan ke cabang Aljabar Komutatif dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Subbab 4.C dan 4.E dengan alat UFD Bab 13. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 7 §7.6 & Bab 8 §8.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Sisa Cina pada dua elemen di ℤ[x] atau ℚ[x, y] hanya karena gcd(f, g) = 1 tanpa memeriksa apakah (f, g) = (1).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Content dan Lemma Gauss</h2></summary>
  <p><strong>Catatan:</strong> Batas: pendefinisian content c(f) dan polinomial primitif pada D[x] untuk UFD D, beserta bukti Lemma Gauss bahwa hasil kali dua polinomial primitif tetap primitif.</p>
  <details>
  <summary><h3>A. Memisahkan Content dari Polinomial di atas UFD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa c(f) = gcd(a₀, a₁, ..., a_n) dan f = c(f)·f*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan content c(f) suatu polinomial taknol di D[x] (untuk UFD D) dan menuliskan dekomposisi kanonik f = c(f)·f* menjadi konstanta dan polinomial primitif.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) definisi c(f) = gcd semua koefisien f (hingga unit); (2) definisi polinomial primitif (c(f) ~ 1); (3) keunikan dekomposisi f = c(f)·f* hingga unit di D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x) = ∑_{i=0}^n a_i x^i ∈ D[x]\{0} (D UFD), c(f) = gcd(a₀, a₁, ..., a_n) ∈ D; bila d = c(f), maka f*(x) = ∑ (a_i/d) x^i ∈ D[x] memiliki c(f*) ~ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = gcd semua koefisien f di D (dijamin ada oleh Subbab 13.B). 2) Bagi setiap koefisien a_i dengan d. 3) Tulis f = d·f* dan verifikasi tidak ada elemen prima p ∈ D yang membagi semua koefisien f* sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = 12x³ − 18x² + 30x − 24 ∈ ℤ[x], gcd(12, −18, 30, −24) = 6, sehingga c(f) = 6 dan f*(x) = 2x³ − 3x² + 5x − 4 (primitif karena gcd(2, −3, 5, −4) = 1). Untuk g(x) = (2y² + 2y)x + (4y² − 4) ∈ (ℚ[y])[x], c(g) = y + 1 (atau 2(y + 1) bila di (ℤ[y])[x]). Latihan: Tentukan c(f) dan f* untuk f(x) = 6x² + 10x − 15 di ℤ[x] dan untuk g(x) = (3 + 3i)x² + 6x − (9 − 3i) di ℤ[i][x].</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Memisahkan Content dari Polinomial di atas UFD terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju content polinomial di atas domain bukan UFD (di mana content didefinisikan sebagai ideal, bukan elemen tunggal) dibahas dalam cabang Aljabar Komutatif dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 13.B; menjadi prasyarat langsung Lemma Gauss di Subbab 14.B–14.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jika koefisien utama f sama dengan 1 tidak berlaku, maka f pasti tidak primitif (contoh: 2x² + 3x + 5 berkoefisien utama 2 tetapi tetap primitif).</p>
  </details>
  <details>
  <summary><h3>B. Polinomial Primitif Tidak Sama dengan Polinomial Monik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa setiap polinomial monik pasti primitif, tetapi banyak polinomial primitif tidak monik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan dengan tegas konsep polinomial monik (lc(f) = 1) dan polinomial primitif (c(f) ~ 1), serta menjelaskan kasus khusus derajat 0.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti lc(f) = 1 ⇒ c(f) ~ 1; (2) contoh polinomial primitif non-monik (seperti 2x² + 3x + 3); (3) polinomial konstan primitif tepat sama dengan unit D^×.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>lc(f) ∈ D^× ⇒ c(f) ∣ lc(f) ⇒ c(f) ∈ D^× ⇒ f primitif; konvers gagal karena gcd(2, 3) = 1 meski 2 ∉ ℤ^×.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji syarat monik: periksa koefisien pangkat tertinggi apakah 1. 2) Uji syarat primitif: periksa gcd seluruh koefisien apakah unit. 3) Untuk deg(f) = 0, f(x) = a₀ primitif jika dan hanya jika a₀ ∈ D^×.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℤ[x]: x² + 6x + 12 monik dan otomatis primitif; 6x² + 10x + 15 tidak monik (lc = 6) tetapi tetap primitif karena gcd(6, 10, 15) = 1; sementara 4x² + 6x + 8 bukan keduanya. Di ℤ[x], polinomial konstan f(x) = 3 bukanlah primitif karena c(3) = 3 ∉ ℤ^×! Latihan: Berikan contoh polinomial di (ℚ[y])[x] yang primitif tetapi koefisien utamanya bukan konstanta di ℚ.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Polinomial Primitif Tidak Sama dengan Polinomial Monik hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai normalisasi tanda koefisien utama pada ℤ[x] ditempatkan di manual konvensi komputasi pada gelanggang polinomial D[x].</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas definisi Subbab 14.A agar tidak terjadi kekeliruan saat mengklasifikasikan dua jenis elemen taktereduksi pada Bab 16.B. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konstanta prima seperti 5 ∈ ℤ[x] adalah polinomial primitif (padahal content-nya 5 ≠ ±1), atau mengira polinomial primitif harus monik.</p>
  </details>
  <details>
  <summary><h3>C. Lemma Gauss: Hasil Kali Dua Polinomial Primitif Tetap Primitif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa proyeksi ke kuosien (D/(p))[x] yang merupakan domain integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Lemma Gauss menggunakan argumen reduksi modulo elemen prima p ∈ D.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pengandaian p prima di D membagi c(fg); (2) reduksi koefisien ke domain integral (D/(p))[x]; (3) kontradiksi terhadap f̄ ≠ 0 dan ḡ ≠ 0 di (D/(p))[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f, g ∈ D[x] keduanya primitif (D UFD), maka fg primitif. Bukti: untuk setiap prima p ∈ D, f̄ ≠ 0 dan ḡ ≠ 0 di (D/(p))[x]; karena (p) ideal prima, D/(p) domain integral ⇒ (D/(p))[x] domain integral ⇒ f̄·ḡ ≠ 0 ⇒ p ∤ c(fg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan fg tidak primitif, maka ada elemen prima p ∈ D yang membagi semua koefisien fg. 2) Terapkan homomorfisma reduksi φ: D[x] → (D/(p))[x]. 3) Karena f dan g primitif, f̄ ≠ 0 dan ḡ ≠ 0. 4) Karena D/(p) domain integral (Subbab 1.D–1.E), f̄·ḡ ≠ 0, kontradiksi dengan p ∣ fg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = 2x + 3 dan g(x) = 3x + 2 di ℤ[x] (keduanya primitif). Produknya fg = 6x² + 13x + 6 memiliki koefisien 6, 13, 6 dengan gcd(6, 13, 6) = 1. Bila diuji modulo p = 2: f̄ = 1, ḡ = x, dan f̄ḡ = x ≠ 0 di 𝔽₂[x]; modulo p = 3: f̄ = 2x, ḡ = 2, f̄ḡ = x ≠ 0 di 𝔽₃[x]. Latihan: Buktikan Lemma Gauss versi langsung dengan memilih indeks terkecil i, j di mana p ∤ a_i dan p ∤ b_j, lalu memeriksa koefisien x^{i+j}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi Lemma Gauss untuk polinomial beberapa variabel secara terpisah (diperoleh via induksi Bab 16.E).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 1.D, 1.E, dan 14.A; menjadi mesin utama Bab 15 dan Bab 16. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bukti indeks (i, j) sah tanpa memastikan p elemen prima (bukan sekadar komposit); syarat p prima esensial agar p ∣ a_r b_s memaksa p ∣ a_r atau p ∣ b_s.</p>
  </details>
  <details>
  <summary><h3>D. Multiplikativitas Content pada Hasil Kali Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa c(fg) ~ c(f)·c(g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus multiplikatif content c(fg) ~ c(f)·c(g) sebagai korolari langsung dari Lemma Gauss.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pemfaktoran f = c(f)f* dan g = c(g)g*; (2) penulisan fg = c(f)c(g)(f*g*); (3) penerapan keunikan c(h) dan sifat primitif f*g*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang f, g ∈ D[x]\{0} dengan D UFD: c(fg) ~ c(f) · c(g), dan (fg)* ~ f* g*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis f = c(f)f* dan g = c(g)g* dengan f*, g* primitif. 2) Kalikan menjadi fg = (c(f)c(g))·(f*g*). 3) Karena f*g* primitif (Subbab 14.C), content dari fg harus berasosiasi dengan skalar c(f)c(g).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = 6x + 9 = 3(2x + 3) dan g(x) = 4x − 6 = 2(2x − 3) di ℤ[x]. Di sini c(f) = 3, c(g) = 2. Hasil kalinya fg = 24x² − 54 = 6(4x² − 9), sehingga c(fg) = 6 = 3·2 = c(f)c(g), dan bagian primitifnya 4x² − 9 = (2x + 3)(2x − 3) = f*g*. Latihan: Hitung c(fg) untuk f = (y² − 1)x + (y + 1) dan g = yx + y² di (ℚ[y])[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Multiplikativitas Content pada Hasil Kali Polinomial hanya mencakup struktur inti pada Bab 14; bahasan mengenai sifat aditif content (yang tidak berlaku: c(f + g) hanya terbagi oleh gcd(c(f), c(g))) menjadi bagian dari cabang Aljabar Komutatif dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Konsekuensi langsung Subbab 14.C; dipakai untuk memisahkan faktor konstanta di Subbab 14.E dan 15.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap c(fg) = c(f)c(g) sebagai kesamaan ketat di UFD yang memiliki lebih dari dua unit, padahal keduanya hanya sama hingga faktor unit.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Faktor Konstanta vs Faktor Primitif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa jika g primitif dan g ∣ (a·f) di D[x] (a ∈ D\{0}), maka g ∣ f di D[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat keterbagian silang antara konstanta a ∈ D dan polinomial primitif g ∈ D[x] sebagai jembatan menuju medan pecahan F[x].</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pembandingan content kedua ruas a·f = g·h; (2) penarikan a ∣ c(h); (3) kesimpulan g ∣ f dalam D[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan D UFD, a ∈ D\{0}, dan g ∈ D[x] primitif. Jika g ∣ a·f di D[x], maka g ∣ f di D[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis a·f = g·h untuk suatu h ∈ D[x]. 2) Ambil content kedua ruas (Subbab 14.D): a·c(f) ~ c(g)·c(h) ~ c(h) karena c(g) ~ 1. 3) Oleh karena itu a ∣ c(h), sehingga h₁ = h/a ∈ D[x]. 4) Batalkan a pada a·f = a·g·h₁ untuk mendapat f = g·h₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x], ambil f(x) = x² − 1, g(x) = x − 1 (primitif), dan a = 6: dari 6(x² − 1) = (x − 1)(6x + 6), diperoleh c(h) = c(6x + 6) = 6 yang habis dibagi a = 6, sehingga h₁ = x + 1 ∈ ℤ[x] dan (x − 1) ∣ (x² − 1). Bandingkan bila g tidak primitif: g(x) = 2x − 2 membagi 2(x² − 1) = (2x − 2)(x + 1), tetapi 2x − 2 tidak membagi x² − 1 di ℤ[x]. Latihan: Buktikan bahwa jika a ∈ D^× atau g primitif, faktorisasi f di D[x] terpecah bersih menjadi faktorisasi konstanta c(f) dan faktorisasi bagian primitif f*.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 14.E (Pemisahan Faktor Konstanta vs Faktor Primitif) membatasi analisis pada kasus komutatif bersatuan, sementara lokalisasi gelanggang secara umum (S⁻¹D) diserahkan ke cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan langsung dipakai untuk mengangkat faktor dari F[x] ke D[x] pada Bab 15. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3; David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat 'g ∣ a·f ⇒ g ∣ f' tanpa memastikan bahwa g benar-benar primitif (seperti contoh kontra g = 2x − 2 dan a = 2 di atas).</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Mengangkat Faktor dari Medan Pecahan</h2></summary>
  <p><strong>Catatan:</strong> Batas: konstruksi ringkas medan pecahan F = Frac(D) dan pengangkatan faktorisasi dari F[x] ke D[x] (Teorema Gauss). Pembuktian konstruksi formal Frac(D) tidak diulang panjang lebar bila sudah di buku gelanggang.</p>
  <details>
  <summary><h3>A. Medan Pecahan Singkat dari Domain Integral</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa F = Frac(D) = {a/b : a ∈ D, b ∈ D\{0}} dengan D ↪ F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau ringkas konstruksi medan pecahan F = Frac(D) untuk domain integral D dan penyisipan alami D[x] ⊆ F[x].</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) kelas ekuivalensi a/b ~ c/d ⇔ ad = bc; (2) sifat universal penyisipan D ↪ F; (3) akibat penyebut persekutuan bagi sebarang polinomial di F[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap domain integral D tertanam secara injektif ke dalam medan pecahannya F = Frac(D) via a ↦ a/1; setiap h(x) ∈ F[x]\{0} dapat ditulis h(x) = (r/s) h₀(x) dengan r, s ∈ D\{0} dan h₀ ∈ D[x] primitif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil h(x) = ∑ (u_i/v_i) x^i ∈ F[x]. 2) Kalikan dengan kelipatan bersama penyebut d = ∏ v_i (atau lcm) agar d·h(x) ∈ D[x]. 3) Ekstrak c(d·h) sehingga h(x) = (c/d) h₀(x) dengan h₀ primitif di D[x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk h(x) = (⅔)x² − (½)x + (5/6) ∈ ℚ[x], kelipatan bersama penyebut adalah d = 6, sehingga 6h(x) = 4x² − 3x + 5 ∈ ℤ[x]. Karena gcd(4, −3, 5) = 1, h₀(x) = 4x² − 3x + 5 sudah primitif, sehingga h(x) = (1/6)(4x² − 3x + 5). Latihan: Tuliskan h(x) = (1/(y+1))x² + (y/(y−1))x ∈ ℚ(y)[x] dalam bentuk (r/s)h₀(x) dengan h₀ ∈ ℚ[y][x] primitif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lokalisasi gelanggang terhadap himpunan multiplikatif umum S (dibahas di Bab aljabar komutatif).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani struktur D[x] (Bab 14) dengan F[x] (Bab 8); dipakai di Subbab 15.B–15.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 7 §7.5 & Bab 9 §9.3; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap D dan Frac(D) hanya berlaku untuk ℤ dan ℚ, melupakan pasangan seperti ℤ[i] ↪ ℚ(i) atau k[y] ↪ k(y).</p>
  </details>
  <details>
  <summary><h3>B. Membersihkan Penyebut pada Faktorisasi di F[x]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa f = AB di F[x] diubah menjadi b·f = A₀ B₀ di D[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah faktorisasi di atas medan pecahan F[x] menjadi persamaan faktorisasi di D[x] dengan membersihkan penyebut dan mengekstrak content.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pemisahan A(x) = (r₁/s₁) A₀(x) dan B(x) = (r₂/s₂) B₀(x) dengan A₀, B₀ primitif; (2) pengalian silang penyebut ke ruas kiri; (3) penyederhanaan menjadi persamaan di D[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f ∈ D[x] terfaktor sebagai f = A·B di F[x], tuliskan A = (r₁/s₁)A₀ dan B = (r₂/s₂)B₀ (A₀, B₀ ∈ D[x] primitif); maka (s₁s₂) f = (r₁r₂) A₀ B₀ di D[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan Subbab 15.A pada masing-masing faktor A, B ∈ F[x]. 2) Kalikan kedua ruas f = AB dengan penyebut s = s₁s₂ ∈ D\{0}. 3) Gunakan sifat D ↪ F (injektif) sehingga persamaan s·f = r·A₀B₀ berlaku mutlak di D[x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = 6x² + x − 2 ∈ ℤ[x] yang terfaktor di ℚ[x] sebagai A(x)B(x) = (x − ½)(6x + 4). Dengan memisahkan penyebut dan content, tulis A = ½(2x − 1) dan B = 2(3x + 2), keduanya primitif di ℤ[x]. Mengalikan penyebut memberi 2·f = 2·(2x − 1)(3x + 2), dan pembatalan faktor 2 menghasilkan faktorisasi f = (2x − 1)(3x + 2) di ℤ[x]. Latihan: Bersihkan penyebut untuk faktorisasi f(x) = 2x² − 5x + 2 = (2x − 1)(x − 2) dari bentuk ℚ[x] yaitu (x − ½)(2x − 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Membersihkan Penyebut pada Faktorisasi di F[x] hanya mencakup struktur inti pada Bab 15; bahasan mengenai ledakan ukuran koefisien antara selama pembersihan penyebut menjadi bagian dari cabang Aljabar Komutatif dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 15.A dan menyiapkan penerapan Lemma Gauss pada Subbab 15.C–15.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3 (Proposition 5); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan penyebut sebelum memisahkan content dari A₀ dan B₀, yang dapat meninggalkan faktor pengali pecahan pada koefisien polinomial.</p>
  </details>
  <details>
  <summary><h3>C. Relasi Skalar Antar-Polinomial Primitif (Asosiasi di F[x] vs D[x])</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa jika f, g ∈ D[x] primitif berasosiasi di F[x] (f = (r/s)g), maka r/s ∈ D^× sehingga f ~ g di D[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dua polinomial primitif yang berasosiasi di F[x] wajib berasosiasi di D[x] (faktor pengalinya adalah unit di D).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) penulisan s·f = r·g di D[x] dengan gcd(r, s) ~ 1; (2) perbandingan content kedua ruas: s·c(f) ~ r·c(g); (3) penarikan s ~ r ⇒ r/s ∈ D^×.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f, g ∈ D[x] primitif dan f = (r/s)g di F[x] (r, s ∈ D\{0}), maka s·f = r·g ⇒ s ~ r (karena c(f) ~ 1 ~ c(g)) ⇒ r/s ∈ D^×.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kalikan persamaan f = (r/s)g dengan s menjadi s·f = r·g di D[x]. 2) Ambil content kedua ruas menggunakan Subbab 14.D: s·c(f) ~ r·c(g). 3) Karena c(f) ~ 1 dan c(g) ~ 1, diperoleh s ~ r, artinya r = u·s untuk suatu u ∈ D^×, sehingga f = u·g.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x], ambil f(x) = 2x + 3 dan g(x) = −2x − 3 (keduanya primitif dan berasosiasi lewat −1). Bandingkan dengan f = 2x + 3 (primitif) dan h = 4x + 6 (tidak primitif): di ℚ[x], h = 2f dengan skalar 2 ∉ ℤ^×, yang hanya mungkin terjadi karena h tidak primitif! Latihan: Buktikan bahwa jika f ∈ D[x] primitif, maka setiap kelipatannya di F[x] yang jatuh kembali ke D[x] harus berupa kelipatan di D[x]: (f)F[x] ∩ D[x] = (f)D[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 15.C (Relasi Skalar Antar-Polinomial Primitif (Asosiasi di F[x] vs D[x])) membatasi analisis pada kasus komutatif bersatuan, sementara perpanjangan ideal dari D[x] ke F[x] secara umum diserahkan ke cabang Aljabar Komutatif dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 14.D; menjadi kunci pembuktian keunikan di Bab 16.D. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3; David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa dua polinomial di D[x] yang berbeda faktor konstanta 2 di ℚ[x] tetap sama-sama primitif.</p>
  </details>
  <details>
  <summary><h3>D. Mengangkat Faktorisasi dari F[x] ke D[x] (Teorema Gauss)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa s·f = r·A₀ B₀ memaksa s ∣ r sehingga f = (r/s)·A₀ B₀ di D[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Teorema Gauss: jika f ∈ D[x] dapat difaktorkan menjadi f = AB di F[x] dengan deg(A), deg(B) ≥ 1, maka f juga dapat difaktorkan di D[x] dengan derajat faktor yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pembandingan content pada s·f = r·A₀B₀; (2) kesimpulan s·c(f) ~ r karena A₀B₀ primitif; (3) penulisan ulang f = (c(f)A₀')·B₀ di D[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f ∈ D[x] dan f = A·B di F[x], maka s·f = r·A₀B₀ ⇒ s·c(f) ~ r (karena A₀B₀ primitif oleh Lemma Gauss) ⇒ r/s = u·c(f) ∈ D ⇒ f = (u·c(f)·A₀)·B₀ di D[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan Subbab 15.B untuk mendapat s·f = r·A₀B₀ dengan A₀, B₀ primitif. 2) Gunakan Lemma Gauss (Subbab 14.C) sehingga c(A₀B₀) ~ 1. 3) Bandingkan content: s·c(f) ~ r ⇒ r/s = u·c(f) ∈ D. 4) Substitusikan balik ke f = (u·c(f)A₀)·B₀ dengan kedua faktor di D[x] dan derajat tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = 2x² − x − 1 ∈ ℤ[x] yang terfaktor di ℚ[x] sebagai (x − 1)(2x + 1) atau (2x − 2)(x + ½). Dengan memilih A₀ = x − 1 dan B₀ = 2x + 1 (keduanya primitif di ℤ[x]) serta c(f) = 1, Teorema Gauss langsung menjamin f = (x − 1)(2x + 1) berada utuh di ℤ[x]. Latihan: Angkat faktorisasi 3x² + 5x − 2 = 3(x − ⅓)(x + 2) dari ℚ[x] ke ℤ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Mengangkat Faktorisasi dari F[x] ke D[x] (Teorema Gauss) terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju algoritma komputasi faktorisasi Berlekamp–Zassenhaus dibahas dalam bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 14.C dan 15.B–15.C; menjadi puncak Bab 15 dan fondasi Subbab 15.E serta Bab 16. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3 (Proposition 5); Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira faktor konstanta c(f) hilang saat pengangkatan, padahal jika f tidak primitif maka c(f) ∈ D terserap ke salah satu faktor di D[x].</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Ketaktereduksian Polinomial Primitif atas F[x] vs D[x]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa f primitif (deg ≥ 1) taktereduksi di D[x] ⇔ taktereduksi di F[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ekuivalensi ketaktereduksian polinomial primitif berderajat ≥ 1 di dalam D[x] dan di dalam F[x].</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) arah F[x] ⇒ D[x] (jika tereduksi non-trivial di D[x] maka juga di F[x] selama tidak ada faktor konstanta); (2) arah D[x] ⇒ F[x] via Teorema Gauss (Subbab 15.D); (3) kasus gagal bila f tidak primitif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan D UFD, F = Frac(D), dan f ∈ D[x] berderajat ≥ 1 serta primitif. Maka f taktereduksi di D[x] ⇔ f taktereduksi di F[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) (⇐) Jika f = gh di D[x] dengan g, h bukan unit di D[x]: karena f primitif, tidak mungkin deg(g) = 0 (sebab konstanta nonunit akan membagi c(f) ~ 1), sehingga deg(g), deg(h) ≥ 1 ⇒ tereduksi di F[x]. 2) (⇒) Jika f = AB di F[x] dengan deg(A), deg(B) ≥ 1, Subbab 15.D memberi f = gh di D[x] berderajat ≥ 1 ⇒ tereduksi di D[x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = 2x² + 2 ∈ ℤ[x]: di ℚ[x], 2 adalah unit sehingga f = 2(x² + 1) masih taktereduksi di ℚ[x] (tak punya akar rasional). Namun di ℤ[x], 2 bukan unit, sehingga f = 2·(x² + 1) TEREDUKSI di ℤ[x]! Sebaliknya f*(x) = x² + 1 adalah primitif dan taktereduksi di keduanya. Latihan: Tentukan apakah 3x² + 6x + 9 taktereduksi di ℤ[x] dan di ℚ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Kriteria Ketaktereduksian Polinomial Primitif atas F[x] vs D[x] hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai ketaktereduksian di atas perluasan medan aljabar (misal ℚ(√2)[x]) ditempatkan di Buku 20–22 (Perluasan Medan dan Teori Galois).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15; menjadi kunci identifikasi dua jenis elemen taktereduksi di Bab 16.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3 (Corollary 6); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat 'primitif' pada pernyataan ekuivalensi f taktereduksi di ℤ[x] ⇔ f taktereduksi di ℚ[x].</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Polinomial di atas UFD Tetap UFD</h2></summary>
  <p><strong>Catatan:</strong> Batas: pembuktian lengkap bahwa jika D adalah UFD maka D[x] juga UFD, beserta perluasannya secara induktif ke gelanggang polinomial banyak variabel D[x₁, ..., x_n].</p>
  <details>
  <summary><h3>A. Keberadaan Faktorisasi di D[x] melalui Content dan Derajat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa dekomposisi f = c(f)·f* lalu faktorkan c(f) di D dan f* di F[x] (diangkat ke D[x]).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan syarat eksistensi faktorisasi (UFD-1) dalam D[x] dengan memisahkan faktor konstanta di D dan faktor primitif berderajat ≥ 1.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pemecahan f = c(f)·f*; (2) faktorisasi c(f) dalam UFD D; (3) induksi pada derajat f* dan pengangkatan dari F[x] ke D[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap f ∈ D[x]\({0} ∪ D^×) dapat ditulis f = c₁ ··· c_m · g₁ ··· g_k di mana c_i taktereduksi di D dan g_j polinomial primitif taktereduksi di D[x] (dan di F[x]).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis f = c(f)·f*. 2) Faktorkan c(f) menjadi elemen taktereduksi di D (dijamin ada karena D UFD). 3) Jika deg(f*) = 0, f* ∈ D^× selesai; jika deg(f*) ≥ 1, faktorkan f* menjadi faktor taktereduksi di PID F[x] lalu angkat tiap faktor menjadi faktor primitif di D[x] via Subbab 15.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Faktorkan f(x) = 12x³ − 12x ∈ ℤ[x]: pertama f = 12·(x³ − x) dengan c(f) = 12 = 2·2·3 (faktor prima di ℤ). Lalu bagian primitif f*(x) = x³ − x difaktorkan di ℚ[x] menjadi x(x − 1)(x + 1) yang seluruhnya sudah primitif di ℤ[x], sehingga faktorisasi taktereduksi lengkapnya di ℤ[x] adalah 2·2·3·x·(x − 1)·(x + 1). Latihan: Faktorkan 6x⁴ − 6 secara lengkap menjadi elemen taktereduksi di ℤ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 16.A (Keberadaan Faktorisasi di D[x] melalui Content dan Derajat) membatasi analisis pada kasus komutatif bersatuan, sementara kompleksitas faktorisasi polinomial atas ℤ[x] diserahkan ke bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 14.A dan 15.D–15.E; menyelesaikan separuh pertama pembuktian D UFD ⇒ D[x] UFD. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3 (Theorem 7); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memfaktorkan content c(f) di dalam D, sehingga faktor seperti 6 atau 12 tertinggal sebagai satu faktor padahal tereduksi di D[x].</p>
  </details>
  <details>
  <summary><h3>B. Dua Jenis Elemen Taktereduksi dalam D[x]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa taktereduksi di D[x] terbagi bersih menjadi (1) elemen taktereduksi di D (derajat 0) dan (2) polinomial primitif yang taktereduksi di F[x] (derajat ≥ 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan secara tuntas seluruh elemen taktereduksi pada D[x] berdasarkan derajatnya (deg = 0 vs deg ≥ 1).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti p taktereduksi di D ⇒ p taktereduksi di D[x]; (2) bukti deg(g) ≥ 1 taktereduksi di D[x] ⇒ g wajib primitif dan taktereduksi di F[x]; (3) disjungsi dua kelas tersebut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen q ∈ D[x]\({0} ∪ D^×) adalah taktereduksi di D[x] ⇔ salah satu berlaku: (Tipe I) deg(q) = 0 dan q taktereduksi di D; atau (Tipe II) deg(q) ≥ 1, q primitif di D[x], dan q taktereduksi di F[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika deg(q) = 0: q = ab di D[x] memaksa deg(a) = deg(b) = 0 (a, b ∈ D), sehingga ketaktereduksian di D[x] sama dengan di D. 2) Jika deg(q) ≥ 1: jika q tidak primitif, q = c(q)q* memberi faktorisasi nonunit di D[x]; jika q primitif, terapkan Subbab 15.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x]: 7 adalah taktereduksi Tipe I (prima di ℤ, derajat 0); x² + 1 adalah taktereduksi Tipe II (primitif dan taktereduksi di ℚ[x]); sementara 2x² + 2 = 2·(x² + 1) bukan Tipe I maupun Tipe II sehingga tereduksi di ℤ[x]. Latihan: Klasifikasikan elemen berikut di ℤ[x]: 11, 15, 2x − 4, 3x² + 2, dan x² − 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Dua Jenis Elemen Taktereduksi dalam D[x] terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju penggolongan elemen taktereduksi di atas gelanggang deret pangkat D[[x]] dibahas dalam Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 2.E dan 15.E; menjadi dasar pembuktian keprimaan dan keunikan di Subbab 16.C–16.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 3x + 6 taktereduksi di ℤ[x] karena berderajat 1 (padahal 3x + 6 = 3(x + 2) tereduksi di ℤ[x] akibat c = 3 ∉ ℤ^×).</p>
  </details>
  <details>
  <summary><h3>C. Keprimaan Faktor Konstanta dan Faktor Primitif di D[x]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa baik Tipe I maupun Tipe II bersifat prima di D[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara langsung bahwa kedua jenis elemen taktereduksi di D[x] memenuhi sifat elemen prima.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti p (Tipe I) prima di D[x] via reduksi (D/(p))[x] domain integral; (2) bukti g (Tipe II) prima di D[x] via keprimaan di F[x] + Subbab 14.E; (3) akibat otomatis menuju keunikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika p taktereduksi di D, D/(p) domain ⇒ (D/(p))[x] domain ⇒ p prima di D[x]; jika g primitif taktereduksi di F[x] dan g ∣ ab di D[x], maka g ∣ ab di F[x] ⇒ g ∣ a (atau b) di F[x] ⇒ s·a = g·h di D[x] ⇒ g ∣ a di D[x] oleh Subbab 14.E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk Tipe I (p ∈ D): tunjukkan p ∣ fg ⇒ p ∣ c(fg) ~ c(f)c(g) ⇒ p ∣ c(f) atau p ∣ c(g) karena p prima di D (Subbab 13.A). 2) Untuk Tipe II (g primitif): turunkan g ∣ a di F[x], bersihkan penyebut s·a = g·h, lalu pakai Subbab 14.E untuk menyimpulkan g ∣ a di D[x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x], g(x) = 2x + 1 adalah Tipe II. Misalkan (2x + 1) ∣ (2x² + 5x + 2)(x + 3). Di ℚ[x], (2x + 1) ∣ (2x + 1)(x + 2), dan penyebut sudah bulat sehingga langsung (2x + 1) ∣ (2x² + 5x + 2) di ℤ[x]. Latihan: Verifikasi langsung dengan reduksi modulo 5 bahwa jika 5 ∣ f(x)g(x) di ℤ[x], maka 5 membagi semua koefisien f atau semua koefisien g.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Keprimaan Faktor Konstanta dan Faktor Primitif di D[x] hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai pembuktian melalui lokalisasi prima ditempatkan di cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 14.C, 14.E, dan 16.B; menjamin keunikan di Subbab 16.D. Sumber: Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3; David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bukti g ∣ a di F[x] otomatis berarti g ∣ a di D[x] tanpa menggunakan sifat primitif g lewat Subbab 14.E.</p>
  </details>
  <details>
  <summary><h3>D. Keunikan Faktorisasi Polinomial di D[x]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa pencocokan faktor Tipe I via c(f) dan faktor Tipe II via F[x] serta Subbab 15.C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan syarat keunikan faktorisasi (UFD-2) di D[x] dan menuntaskan Teorema: D UFD ⇒ D[x] UFD.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) pemisahan dua faktorisasi f menjadi produk Tipe I dan produk Tipe II; (2) kesamaan faktor Tipe I melalui c(f) di D; (3) kesamaan faktor Tipe II melalui keunikan di PID F[x] dan Subbab 15.C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∏ c_i · ∏ g_j = ∏ d_r · ∏ h_s di D[x] (c_i, d_r Tipe I; g_j, h_s Tipe II), maka mengambil content memberi ∏ c_i ~ c(f) ~ ∏ d_r di D, dan melihat persamaan di F[x] (di mana c_i, d_r unit) memasangkan g_j ~ h_{σ(j)} di F[x], lalu Subbab 15.C memaksa g_j ~ h_{σ(j)} di D[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan faktor derajat 0 dan derajat ≥ 1 pada kedua ekspresi faktorisasi f. 2) Terapkan Lemma Gauss (Subbab 14.D) untuk menyamakan hasil kali Tipe I dengan c(f), lalu gunakan keunikan UFD D. 3) Pandang persamaan di F[x] (di mana F[x] adalah PID/UFD) untuk memasangkan faktor Tipe II hingga unit di F, lalu perketat ke unit di D lewat Subbab 15.C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ[x], tinjau dua faktorisasi f(x) = (−2)·(3)·(2x − 1)·(x + 2) = 3·2·(−2x + 1)·(x + 2). Kelompok Tipe I memberi {−2, 3} vs {3, 2} (berasosiasi via −1); kelompok Tipe II memberi {2x − 1, x + 2} vs {−2x + 1, x + 2} (berasosiasi via −1 di ℤ, karena keduanya primitif). Latihan: Buktikan keunikan faktorisasi di D[x] secara alternatif langsung dari sifat keprimaan Subbab 16.C dengan induksi ala Bab 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Keunikan Faktorisasi Polinomial di D[x] difokuskan pada domain integral komutatif bersatuan; topik grup Picard dari gelanggang polinomial dialihkan ke cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 15.C dan 16.A–16.C menjadi teorema utama D UFD ⇒ D[x] UFD. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3 (Theorem 7); Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira faktor Tipe II yang berasosiasi di F[x] cukup untuk UFD tanpa mengangkat ekuivalensi associate-nya kembali ke D[x] memakai Subbab 15.C.</p>
  </details>
  <details>
  <summary><h3>E. Iterasi Banyak Variabel: D[x₁, ..., x_n] Tetap UFD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa isomorfisma (D[x₁, ..., x_{n−1}])[x_n] ≅ D[x₁, ..., x_n] dan induksi pada n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi matematika bahwa gelanggang polinomial berhingga banyak variabel di atas UFD (khususnya F[x₁, ..., x_n] dan ℤ[x₁, ..., x_n]) selalu UFD.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) identifikasi D[x₁, ..., x_n] ≅ (D[x₁, ..., x_{n−1}])[x_n]; (2) basis induksi n = 0 (D UFD) dan langkah induksi memakai Subbab 16.D; (3) sumber UFD non-PID kaya seperti ℚ[x, y] dan ℤ[x, y].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan induksi pada n ≥ 1: bila R = D[x₁, ..., x_{n−1}] adalah UFD, maka D[x₁, ..., x_n] ≅ R[x_n] adalah UFD oleh Subbab 16.D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Basis n = 0: D adalah UFD. 2) Hipotesis induksi: asumsikan D[x₁, ..., x_{n−1}] adalah UFD. 3) Terapkan Teorema Subbab 16.D dengan gelanggang dasar R = D[x₁, ..., x_{n−1}] dan variabel tunggal x_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk polinomial dua variabel f(x, y) = (x² − y²)z + (x² − 2xy + y²) di ℚ[x, y, z], pandang sebagai polinomial dalam z atas UFD R = ℚ[x, y]: koefisiennya adalah x² − y² = (x − y)(x + y) dan (x − y)², sehingga content atas R adalah x − y dan faktorisasi tunggalnya di ℚ[x, y, z] adalah (x − y)((x + y)z + (x − y)). Latihan: Faktorkan x²y − y³ − x² + y² secara lengkap di ℤ[x, y].</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Iterasi Banyak Variabel: D[x₁, ..., x_n] Tetap UFD hanya mencakup struktur inti pada Bab 16; bahasan mengenai gelanggang polinomial dengan takhingga banyak variabel (tetap UFD karena setiap elemen hanya memuat berhingga variabel, namun bukan Noetherian) menjadi bagian dari Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16; menjadi sumber utama contoh UFD bukan PID di Bab 18.B. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.3 (Corollary 8); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa karena F[x] adalah PID, maka F[x, y] juga harus PID—padahal induksi hanya melestarikan sifat UFD, bukan PID atau ED.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Kriteria Ketaktereduksian Melalui Reduksi</h2></summary>
  <p><strong>Catatan:</strong> Batas: uji ketaktereduksian polinomial di D[x] (terutama ℤ[x]) melalui reduksi modulo prima, batas derajat rendah, kriteria Eisenstein, dan pergeseran variabel. Algoritma faktorisasi modular penuh bukan cakupan.</p>
  <details>
  <summary><h3>A. Uji Reduksi Modulo Prima (Pola Derajat Terpelihara)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa jika p ∤ lc(f) dan f̄ taktereduksi di (D/(p))[x], maka f taktereduksi di F[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dan menerapkan uji reduksi modulo prima untuk membuktikan ketaktereduksian polinomial primitif.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) syarat mutlak p ∤ lc(f) agar deg(f̄) = deg(f); (2) kontraposisi f = gh ⇒ f̄ = ḡ·h̄ berderajat sama; (3) contoh aplikasi di ℤ[x] dan (ℚ[y])[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f ∈ D[x] primitif berderajat n ≥ 1 dan p ∈ D prima dengan p ∤ lc(f). Jika proyeksi f̄ ∈ (D/(p))[x] taktereduksi di (Frac(D/(p)))[x], maka f taktereduksi di D[x] dan F[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan f primitif dan pilih prima p yang tidak membagi koefisien utama lc(f). 2) Reduksi semua koefisien f modulo p menjadi f̄. 3) Buktikan f̄ taktereduksi di medan (D/(p))[x] (untuk D = ℤ, di 𝔽_p[x]); simpulkan f taktereduksi di ℤ[x] dan ℚ[x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji f(x) = x³ + 12x² − 5x + 7 ∈ ℤ[x] modulo p = 2 (2 ∤ 1): diperoleh f̄(x) = x³ + x + 1 ∈ 𝔽₂[x]. Cek akar di 𝔽₂: f̄(0) = 1 ≠ 0, f̄(1) = 1 + 1 + 1 = 1 ≠ 0. Karena berderajat 3 tanpa akar di 𝔽₂, f̄ taktereduksi di 𝔽₂[x], sehingga f(x) taktereduksi di ℚ[x] dan ℤ[x]. Latihan: Uji ketaktereduksian x⁴ + 15x³ + 7 di ℤ[x] dengan reduksi modulo p = 2 dan p = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian Uji Reduksi Modulo Prima (Pola Derajat Terpelihara) hanya meninjau sifat dasar domain integral; kajian lanjutan mengenai teknik faktorisasi Berlekamp atau Cantor–Zassenhaus di 𝔽_p[x] ditempatkan di bidang Ilmu Komputer dan Komputasi Simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Subbab 15.E dan sifat homomorfisma D[x] → (D/(p))[x] dari Bab 14.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.4 (Proposition 12); Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai prima p yang membagi koefisien utama lc(f), sehingga derajat f̄ turun (misal 2x² + 3x + 1 = (2x + 1)(x + 1) yang tereduksi di ℤ[x], namun modulo 2 merosot menjadi x + 1 yang taktereduksi di 𝔽₂[x]).</p>
  </details>
  <details>
  <summary><h3>B. Batas Derajat Rendah (Derajat 2 dan 3) vs Derajat ≥ 4</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa untuk deg(f) ∈ {2, 3} atas medan F, f taktereduksi jika dan hanya jika tidak punya akar di F; gagal untuk deg ≥ 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan syarat perlu dan cukup ketaktereduksian via uji akar untuk derajat 2 dan 3 serta memperlihatkan kegagalannya mulai derajat 4.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti untuk deg(f) = 2 atau 3: setiap faktorisasi sejati memuat faktor linear; (2) uji akar rasional pada ℤ[x] (jika r/s akar, s ∣ a_n dan r ∣ a₀); (3) polinomial kuartik tanpa akar yang terpecah menjadi dua faktor kuadratik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Atas medan F, f berderajat 2 atau 3 taktereduksi ⇔ f tidak memiliki akar di F. Untuk deg(f) = 4, f dapat tereduksi menjadi f = g·h dengan deg(g) = deg(h) = 2 tanpa memiliki akar sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk deg(f) ∈ {2, 3}: periksa semua kandidat akar di F (atau r/s dengan r ∣ a₀, s ∣ a_n di ℚ). 2) Untuk deg(f) ≥ 4: uji akar TIDAK cukup; harus juga menguji kemungkinan faktorisasi kuadratik/derajat lebih tinggi dengan menyamakan koefisien atau reduksi modulo p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℚ[x], f(x) = x⁴ + 4 tidak punya akar di ℝ maupun ℚ (sebab x⁴ + 4 ≥ 4 lebih dari 0), namun ia TEREDUKSI: x⁴ + 4 = (x² − 2x + 2)(x² + 2x + 2)! Demikian pula di 𝔽₂[x], x⁴ + x² + 1 = (x² + x + 1)² tidak punya akar di 𝔽₂ namun tereduksi. Latihan: Tentukan apakah x⁴ + x + 1 taktereduksi di 𝔽₂[x] dengan memeriksa satu-satunya polinomial kuadratik taktereduksi di 𝔽₂[x] yaitu x² + x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Batas Derajat Rendah (Derajat 2 dan 3) vs Derajat ≥ 4 difokuskan pada domain integral komutatif bersatuan; topik uji faktorisasi LLL atau resolvent kubik untuk kuartik umum dialihkan ke Buku 20–22 (Perluasan Medan dan Teori Galois).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 17.A sebagai alat uji polinomial berderajat rendah di medan hingga maupun ℚ. Sumber: Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 17; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 17 §17.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan polinomial berderajat 4 atau lebih pasti taktereduksi hanya karena tidak memiliki akar di medan dasarnya.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Eisenstein dari Konstanta dan Koefisien Prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa p ∤ a_n, p ∣ a_i (i kurang dari n), dan p² ∤ a₀ ⇒ f taktereduksi di F[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Kriteria Eisenstein pada UFD sembarang (melalui ideal prima) serta menerapkannya untuk mengkonstruksi polinomial taktereduksi berderajat tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) tiga syarat hipotesis Eisenstein untuk prima p ∈ D; (2) bukti kontradiksi dengan mereduksi f = gh ke (D/(p))[x] menjadi ā_n x^n = ḡ·h̄; (3) penarikan kontradiksi p² ∣ a₀ dari suku konstan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f(x) = ∑_{i=0}^n a_i x^i ∈ D[x] (deg = n ≥ 1) dan p ∈ D prima memenuhi: (1) p ∤ a_n, (2) p ∣ a_i untuk semua 0 ≤ i ≤ n − 1, dan (3) p² ∤ a₀. Maka f taktereduksi di F[x] (dan di D[x] jika f primitif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan f = gh di D[x] dengan r = deg(g) ≥ 1, s = deg(h) ≥ 1 (boleh karena Teorema Gauss). 2) Reduksi mod p memberi ā_n x^n = ḡ(x)·h̄(x) di (D/(p))[x]. 3) Karena (D/(p))[x] UFD dan x prima, ḡ(x) = u·x^r dan h̄(x) = v·x^s, memaksa suku konstan g₀ dan h₀ keduanya terbagi oleh p. 4) Maka p² ∣ g₀h₀ = a₀, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Polinomial f(x) = 3x⁵ + 10x³ − 25x + 15 ∈ ℤ[x] memenuhi Eisenstein untuk p = 5 karena 5 ∤ 3, 5 ∣ 0, 10, 0, −25, 15, dan 25 ∤ 15; jadi f taktereduksi di ℚ[x] dan (karena primitif: gcd(3, 10, −25, 15) = 1) juga taktereduksi di ℤ[x]. Untuk UFD R = ℚ[y], polinomial x³ + yx + y ∈ R[x] memenuhi Eisenstein dengan prima p = y ∈ ℚ[y] (y ∤ 1, y ∣ y, y² ∤ y). Latihan: Gunakan Eisenstein pada x^n − 2 untuk membuktikan ⁿ√2 irasional bagi setiap n ≥ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Kriteria Eisenstein dari Konstanta dan Koefisien Prima hanya mencakup struktur inti pada Bab 17; bahasan mengenai poligon Newton (generalisasi geometris Eisenstein) menjadi bagian dari Buku 20–22 (Perluasan Medan dan Teori Galois).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai Subbab 15.E dan 14.C; menjadi dasar trik pergeseran variabel di Subbab 17.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.4 (Proposition 13); Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa syarat p² ∤ a₀ atau mengabaikan syarat p ∤ a_n, atau lupa mengecek f primitif saat menyimpulkan ketaktereduksian di ℤ[x] (misal 2x² + 2x + 2 gagal Eisenstein dan memang tereduksi di ℤ[x]).</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Variabel (Shift x ↦ x + c) untuk Memunculkan Eisenstein</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa f(x) taktereduksi ⇔ f(x + c) taktereduksi karena x ↦ x + c adalah automorfisma D[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan automorfisma pergeseran x ↦ x + c (serta pembalikan x ↦ x^n f(1/x)) untuk membuat polinomial memenuhi Kriteria Eisenstein.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti φ_c: D[x] → D[x] dengan f(x) ↦ f(x + c) adalah isomorfisma gelanggang; (2) aplikasi klasik pada polinomial siklotomik Φ_p(x) = (x^p − 1)/(x − 1); (3) variasi pembalikan koefisien (reverse polynomial).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena f(x) = g(x)h(x) ⇔ f(x + c) = g(x + c)h(x + c) dengan derajat tak berubah, f(x) taktereduksi di F[x] ⇔ f(x + c) taktereduksi di F[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila f(x) tidak langsung memenuhi Eisenstein, hitung ekspansi f(x + c) untuk c ∈ {±1, ±2, ...}. 2) Cek koefisien f(x + c) terhadap prima p (khususnya nilai konstanta f(c) untuk melihat p ∣ f(c) dan p² ∤ f(c)). 3) Terapkan Subbab 17.C pada f(x + c).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk polinomial siklotomik Φ_p(x) = x^{p−1} + x^{p−2} + ... + x + 1 = (x^p − 1)/(x − 1) dengan p prima: geser x ↦ x + 1 menghasilkan Φ_p(x + 1) = ((x + 1)^p − 1)/x = x^{p−1} + C(p,1)x^{p−2} + ... + C(p, p−1). Semua koefisien tengah C(p, k) (1 ≤ k ≤ p−1) habis dibagi p, koefisien utama 1 tidak terbagi p, dan konstanta C(p, p−1) = p tidak terbagi p²! Jadi Φ_p(x + 1) memenuhi Eisenstein di prima p, sehingga Φ_p(x) taktereduksi di ℚ[x]. Latihan: Gunakan pergeseran x ↦ x + 1 untuk membuktikan f(x) = x³ − 3x − 1 taktereduksi di ℚ[x] (menghasilkan x³ + 3x² − 3 yang memenuhi kriteria Eisenstein pada p = 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 17.D (Pergeseran Variabel (Shift x ↦ x + c) untuk Memunculkan Eisenstein) membatasi analisis pada kasus komutatif bersatuan, sementara ketaktereduksian Φ_n(x) untuk n komposit (yang memerlukan argumen akar satuan primitif tambahan) diserahkan ke Buku 20–22 (Perluasan Medan dan Teori Galois).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas jangkauan Subbab 17.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.4; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila f(x) tereduksi atau taktereduksi, koefisien yang berubah sesudah x ↦ x + c mengubah sifat primitifnya (padahal c(f(x + c)) = c(f(x)) karena isomorfisma mempertahankan gcd koefisien).</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan Kriteria Bukan Bukti Ketereduksian (Contoh x⁴ + 1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa semua uji reduksi mod p dan Eisenstein hanyalah syarat cukup, bukan syarat perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa suatu polinomial bisa saja taktereduksi di ℚ[x] meskipun ia tereduksi modulo SETIAP bilangan prima p (seperti x⁴ + 1).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) sifat logis syarat cukup (tidak memenuhi kriteria ≠ tereduksi); (2) bukti x⁴ + 1 tereduksi di 𝔽_p[x] untuk setiap prima p; (3) bukti x⁴ + 1 tetap taktereduksi di ℚ[x].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x) = x⁴ + 1: f̄(x) tereduksi di 𝔽_p[x] untuk semua prima p (karena p = 2 memberi (x+1)⁴, p ≡ 1 mod 8 memberi 4 akar, dan untuk p ≡ 3, 5, 7 mod 8 salah satu dari −1, 2, atau −2 adalah kuadrat di 𝔽_p), namun f(x) taktereduksi di ℚ[x] (lewat x ↦ x + 1 dan Eisenstein di p = 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji p = 2: x⁴ + 1 ≡ (x + 1)⁴ (mod 2). 2) Uji p ganjil lewat kasus kuadratik mod p: jika −1 kuadrat (a² ≡ −1), x⁴ + 1 = (x² − a)(x² + a); jika 2 kuadrat (b² ≡ 2), x⁴ + 1 = (x² − bx + 1)(x² + bx + 1); jika −2 kuadrat (c² ≡ −2), x⁴ + 1 = (x² − cx − 1)(x² + cx − 1). 3) Karena (−1/p)(2/p) = (−2/p), setidaknya satu dari {−1, 2, −2} selalu residu kuadratik mod p!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan p = 3: (−2) ≡ 1 = 1² (mod 3), jadi c = 1 memberi x⁴ + 1 ≡ (x² − x − 1)(x² + x − 1) (mod 3). Misalkan p = 5: (−1) ≡ 4 = 2² (mod 5), jadi a = 2 memberi x⁴ + 1 ≡ (x² − 2)(x² + 2) (mod 5). Misalkan p = 7: 2 ≡ 9 = 3² (mod 7), jadi b = 3 memberi x⁴ + 1 ≡ (x² − 3x + 1)(x² + 3x + 1) (mod 7). Namun di ℚ[x], (x + 1)⁴ + 1 = x⁴ + 4x³ + 6x² + 4x + 2 taktereduksi oleh Eisenstein pada p = 2! Latihan: Verifikasi faktorisasi x⁴ + 1 modulo p = 11 dan p = 17.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Kegagalan Kriteria Bukan Bukti Ketereduksian (Contoh x⁴ + 1) terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju teorema kepadatan Chebotarev yang menjelaskan fenomena ini secara umum dibahas dalam Buku 20–22 (Perluasan Medan dan Teori Galois).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan peringatan metodologis penting terhadap penyalahgunaan Subbab 17.A dan 17.C. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 9 §9.4; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu polinomial di ℤ[x] tereduksi hanya karena gagal uji Eisenstein atau karena tereduksi di beberapa prima kecil p = 2, 3, 5, 7.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Pemisahan ED, PID, dan UFD</h2></summary>
  <p><strong>Catatan:</strong> Batas: sintesis menyeluruh rantai inklusi tegas Medan ⊂ ED ⊂ PID ⊂ UFD ⊂ Domain Integral beserta saksi pemisah setiap tingkatannya.</p>
  <details>
  <summary><h3>A. Diagram Implikasi Tegas Antar-Kelas Domain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa Medan ⊊ ED ⊊ PID ⊊ UFD ⊊ Domain Integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan inklusi ketat lima kelas struktur utama dari Medan hingga Domain Integral beserta kriteria pembeda di tiap batas.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) rangkuman bukti setiap inklusi maju (Bab 5, 9, 11–12); (2) ringkasan saksi pemisah di setiap batas ketat; (3) posisi contoh standar ℚ, ℤ, ℤ[i], ℤ[(1+√−19)/2], ℤ[x], ℤ[√−5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai inklusi tegas: Medan ⊊ ED ⊊ PID ⊊ UFD ⊊ Domain Integral. Saksi pemisah berturut-turut: ℤ (ED bukan Medan), ℤ[(1+√−19)/2] (PID bukan ED), ℤ[x] dan F[x, y] (UFD bukan PID), serta ℤ[√−5] (Domain Integral bukan UFD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan sifat yang muncul di tiap lapisan: invers (Medan), algoritme pembagian (ED), semua ideal utama + Bézout (PID), faktorisasi unik + gcd/lcm (UFD), pembatalan (Domain). 2) Gunakan sifat invariansi (seperti keberadaan ideal non-utama atau ketiadaan universal side divisor) untuk memisahkan dua kelas berdekatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memposisikan ℚ[x, y]: (1) bukan Medan karena x⁻¹ ∉ ℚ[x, y]; (2) bukan ED karena bukan PID; (3) bukan PID karena ideal (x, y) bukan utama; (4) merupakan UFD oleh Teorema Bab 16.E (ℚ UFD ⇒ ℚ[x] UFD ⇒ ℚ[x, y] UFD). Latihan: Tentukan posisi tepat dari 𝔽₃[x], ℤ[√−3], ℤ[2i], dan ℚ(√5)[x] dalam diagram inklusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan materi Diagram Implikasi Tegas Antar-Kelas Domain hanya mencakup struktur inti pada Bab 18; bahasan mengenai domain Dedekind, domain Krull, atau domain Bézout pada diagram lengkap gelanggang komutatif menjadi bagian dari Buku 17–18, cabang Aljabar Komutatif, atau Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh hasil dari Bab 1 sampai Bab 17; detail saksi pemisah dibahas di Subbab 18.B–18.D. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.1–§8.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira UFD merupakan kelas tepat di atas Domain Integral tanpa ada domain antara seperti domain GCD atau domain faktorisasi tak-unik (atomic domain).</p>
  </details>
  <details>
  <summary><h3>B. UFD yang Bukan PID: Bukti ℤ[x] dan F[x, y] Bukan PID</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa ideal (2, x) ⊂ ℤ[x] dan (x, y) ⊂ F[x, y] bukan ideal utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bahwa ℤ[x] dan F[x, y] merupakan UFD (Bab 16) sekaligus bukan PID melalui satu ideal dua generator.</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) bukti ℤ[x] dan F[x, y] UFD via Bab 16; (2) bukti kontradiksi (2, x) = (d) pada ℤ[x]; (3) bukti kontradiksi (x, y) = (d) pada F[x, y].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (2, x) = (d(x)) di ℤ[x], maka d ∣ 2 memaksa d ∈ {±1, ±2}; karena d ∣ x, d = ±2 gagal (2 ∤ x), sedangkan d = ±1 memberi 1 ∈ (2, x), mustahil karena setiap 2f(x) + xg(x) berkonstanta genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan UFD berlaku lewat Teorema Bab 16. 2) Pilih ideal I = (a, b) dengan gcd(a, b) = 1 dan 1 ∉ I (Subbab 13.E). 3) Andaikan I = (d), gunakan d ∣ a dan d ∣ b untuk memaksa d ∈ D^×, lalu kontradiksikan dengan 1 ∉ I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di F[x, y] (F medan), misalkan (x, y) = (d(x, y)). Dari d ∣ x dan membandingkan derajat total (atau derajat terhadap y), d harus bebas dari y dan berderajat ≤ 1 terhadap x. Dari d ∣ y, d harus bebas dari x, sehingga d ∈ F\{0} adalah unit! Maka (x, y) = F[x, y] memuat 1, kontradiksi karena setiap x·p(x, y) + y·q(x, y) bernilai 0 pada (0, 0) ≠ 1. Latihan: Buktikan bahwa ideal (3, x² + 1) di ℤ[x] bukan ideal utama (petunjuk: evaluasi di x = 1 atau gunakan kuosien ℤ[x]/(3, x² + 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 18.B (UFD yang Bukan PID: Bukti ℤ[x] dan F[x, y] Bukan PID) membatasi analisis pada kasus komutatif bersatuan, sementara jumlah minimal pembangkit ideal pada ℤ[x] atau F[x, y] diserahkan ke Buku 17–18 atau cabang Aljabar Komutatif dan Geometri Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 13.E dan Bab 16 untuk membuktikan pemisahan PID ⊊ UFD. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2–§8.3 & Bab 9 §9.3; Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 18 §18.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan ℤ[x] bukan PID hanya dengan menyebut 'tidak ada algoritme pembagian di ℤ[x]', yang sebenarnya hanya membuktikan ℤ[x] bukan ED dengan norma derajat.</p>
  </details>
  <details>
  <summary><h3>C. Domain Bukan UFD: Dua Faktorisasi Berbeda dan Ketidaksamaan Norma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa selain ℤ[√−5], contoh ℤ[√−3] dan ℚ[x², x³] memberi kegagalan UFD dari sudut pandang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis beberapa konstruksi domain non-UFD dan mendiagnosis akar kegagalan masing-masing (kegagalan keprimaan elemen taktereduksi).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) rujukan silang kegagalan UFD pada ℤ[√−5] (Subbab 10.D); (2) domain ℤ[√−3]: 4 = 2·2 = (1 + √−3)(1 − √−3); (3) subring polinomial ℚ[x², x³]: x⁶ = (x²)³ = (x³)².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam R = ℚ[x², x³] = {f ∈ ℚ[x] : koefisien x¹ adalah 0}, baik x² maupun x³ adalah elemen taktereduksi karena tidak ada elemen berderajat 1 di R, namun (x²)³ = x⁶ = (x³)² melanggar keunikan panjang faktorisasi (3 ≠ 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi elemen unit di dalam domain target. 2) Buktikan bahwa faktor-faktor pada kedua dekomposisi benar-benar taktereduksi (via norma atau derajat). 3) Tunjukkan panjang faktorisasi berbeda atau pasangan faktor tidak saling associate.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R = ℚ[x², x³], derajat polinomial di R hanya bisa 0, 2, 3, 4, ... (tidak ada derajat 1). Oleh karena itu x² (derajat 2) tidak mungkin dipecah menjadi dua nonunit (karena 2 = 1 + 1 mustahil di R), dan x³ (derajat 3) tidak mungkin dipecah (3 = 1 + 2 mustahil). Maka x² dan x³ keduanya taktereduksi, tetapi x⁶ = x²·x²·x² = x³·x³ memiliki 3 faktor vs 2 faktor! Latihan: Buktikan bahwa di ℤ[√−3], elemen 2, 1 + √−3, dan 1 − √−3 semuanya taktereduksi dan berikan contoh elemen lain yang faktorisasinya tak tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Lingkup pembuktian dalam Domain Bukan UFD: Dua Faktorisasi Berbeda dan Ketidaksamaan Norma terbatas pada gelanggang komutatif berunsur satuan; perluasan menuju pemulihan faktorisasi unik melalui penutupan integral (misal ℤ[(1+√−3)/2] adalah ED, sedangkan ℤ[√−3] bukan) dibahas dalam Buku 17–18, cabang Aljabar Komutatif, atau Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 10.D ke dalam klasifikasi saksi pemisah UFD ⊊ Domain Integral. Sumber: Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 18; David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira faktorisasi unik gagal hanya di gelanggang akar kuadrat negatif ℤ[√−d], padahal subring polinomial sederhana seperti ℚ[x², x³] juga langsung gagal.</p>
  </details>
  <details>
  <summary><h3>D. Medan Koefisien Menentukan Hasil Faktorisasi Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa polinomial yang sama dapat taktereduksi di ℚ[x], terpecah sebagian di ℝ[x], dan terpecah linear penuh di ℂ[x] atau 𝔽_p[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dekomposisi prima suatu polinomial yang sama pada berbagai gelanggang koefisien (ℤ, ℚ, ℝ, ℂ, dan 𝔽_p).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) hierarki penyisipan ℤ[x] ⊂ ℚ[x] ⊂ ℝ[x] ⊂ ℂ[x]; (2) struktur elemen taktereduksi di ℝ[x] (derajat 1 dan derajat 2 dengan Δ kurang dari 0) vs ℂ[x] (hanya derajat 1); (3) perpecahan tambahan oleh faktor konstanta di ℤ[x] dan mod p.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x) ∈ ℤ[x], faktorisasi kanoniknya bergantung mutlak pada domain koefisien: faktor taktereduksi di ℚ[x] dapat terpecah lebih lanjut di ℝ[x], ℂ[x], dan 𝔽_p[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji ketaktereduksian f di ℚ[x] (via Eisenstein atau batas akar rasional). 2) Cari akar real/kompleks untuk memfaktorkan di ℝ[x] (faktor linear + kuadratik definit) dan ℂ[x] (linear penuh). 3) Reduksi koefisien ke 𝔽_p[x] dan cari akar/faktor di medan hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = x⁴ + 4 ∈ ℤ[x]: di ℤ[x] dan ℚ[x], f = (x² − 2x + 2)(x² + 2x + 2) dengan kedua faktor kuadratik taktereduksi di ℚ[x] dan ℝ[x] (karena diskriminan Δ = 4 − 8 = −4 kurang dari 0). Di ℂ[x], f terpecah menjadi 4 faktor linear: (x − 1 − i)(x − 1 + i)(x + 1 − i)(x + 1 + i). Sementara di 𝔽₅[x], x⁴ + 4 ≡ x⁴ − 1 = (x − 1)(x − 2)(x − 3)(x − 4) terpecah penuh menjadi 4 faktor linear! Latihan: Bandingkan faktorisasi lengkap x⁴ − 4 pada ℤ[x], ℚ[x], ℝ[x], ℂ[x], dan 𝔽₃[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi medan pemecah (splitting field) dan grup Galois (masuk Buku 20 dan buku-buku selanjutnya di rumpun ini).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan sifat polinomial dari Bab 8 dan Bab 15–17; mengantar transisi menuju teori perluasan medan di Buku 20. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications (2024), Bab 17 §17.3; Joseph A. Gallian, Contemporary Abstract Algebra, Ed. ke-9 (2016), Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan sebuah polinomial 'taktereduksi' secara absolut tanpa menyebutkan gelanggang koefisien tempat polinomial itu dipandang.</p>
  </details>
  <details>
  <summary><h3>E. Dossier Lengkap Dari Gcd ke Ideal dan Faktorisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa satu studi kasus terpadu menelusuri gcd, Bézout, ideal, faktorisasi, dan kuosien pada ℤ[x] vs ℚ[x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun dossier analisis lengkap untuk membedakan perilaku satu pasangan polinomial di ℚ[x] (ED/PID) versus di ℤ[x] (UFD bukan PID).</p>
  <h4>Poin bahasan</h4>
  <p>Pokok: (1) perhitungan gcd dan Bézout di ℚ[x] (ED); (2) pemeriksaan apakah (f, g) utama di ℤ[x]; (3) faktorisasi prima lengkap dan analisis kuosien.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan (f, g) ∈ ℤ[x] × ℤ[x]: di ℚ[x] selalu berlaku (f, g)ℚ[x] = (d)ℚ[x] dengan d = u·f + v·g (u, v ∈ ℚ[x]), sedangkan di ℤ[x] ideal (f, g)ℤ[x] hanya utama bila terdapat kombinasi linear bulat untuk d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung gcd(f, g) dan koefisien Bézout di ℚ[x] via Bab 8.D. 2) Kalikan koefisien Bézout dengan penyebut bersama m ∈ ℤ hingga m·d = U·f + V·g di ℤ[x]. 3) Uji apakah m membagi faktor-faktor di ℤ[x] untuk menentukan apakah (f, g) utama di ℤ[x]. 4) Bandingkan faktorisasi UFD di kedua domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau f(x) = 2x² − 2 = 2(x − 1)(x + 1) dan g(x) = 3x² − 6x + 3 = 3(x − 1)². Di ℚ[x], hubungan (3/2)f − g = 6(x − 1) memberi gcd_ℚ[x](f, g) = x − 1 dengan identitas Bézout ¼f − ⅙g = x − 1, sehingga (f, g)ℚ[x] = (x − 1)ℚ[x]. Di ℤ[x], karena c(f) = 2 dan c(g) = 3 relatif prima sedangkan bagian primitifnya berbagi faktor tunggal x − 1, diperoleh gcd_ℤ[x](f, g) = x − 1. Setiap elemen h ∈ (f, g)ℤ[x] berbentuk (x − 1)[2(x + 1)a(x) + 3(x − 1)b(x)]; pada evaluasi x = 2, f(2) = 6 dan g(2) = 3 keduanya kelipatan 3 sehingga 3 ∣ h(2). Karena (x − 1) bernilai 1 saat x = 2 (tidak habis dibagi 3), maka x − 1 ∉ (f, g)ℤ[x]. Dengan demikian (f, g)ℤ[x] ≠ (x − 1)ℤ[x], dan ideal (f, g)ℤ[x] bukan ideal utama. Latihan: Susun dossier lengkap serupa untuk f(x) = x² − 1 dan g(x) = 2x + 2 di ℚ[x] dan ℤ[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian pada Dossier Lengkap Dari Gcd ke Ideal dan Faktorisasi difokuskan pada domain integral komutatif bersatuan; topik teori ideal inversibel dan kelas ideal Dedekind (domain satu-dimensi) dialihkan ke Buku 17–18, cabang Aljabar Komutatif, atau Buku lanjutan Teori Bilangan Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 19 secara menyeluruh dan menyiapkan pembaca memasuki perluasan medan aljabar dan teori Galois di Buku 20. Sumber: David S. Dummit & Richard M. Foote, Abstract Algebra, Ed. ke-3 (2004), Bab 8 §8.2–§8.3 & Bab 9 §9.2–§9.3; Michael Artin, Algebra, Ed. ke-2 (2011), Bab 12 §12.2–§12.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena gcd_ℤ[x](f, g) = x − 1, maka x − 1 pasti dapat ditulis sebagai kombinasi linear U(x)f(x) + V(x)g(x) di ℤ[x].</p>
  </details>
</details>
