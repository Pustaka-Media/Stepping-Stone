<h1>Homomorfisme Grup: Subgrup Normal, Hasil Bagi, dan Teorema Isomorfisme</h1>

<h2>Daftar Bab Buku 14</h2>
<details>
<summary><h2>Bab 1: Peta yang menghormati operasi</h2></summary>

<p><strong>Catatan:</strong> Homomorfisme grup mempertahankan struktur operasi biner antara dua grup, bukan sekadar memetakan unsur himpunan atau menyamakan kardinalitas.</p>

  <details>
  <summary><h3>A. Persamaan homomorfisme</h3></summary>

  <p><strong>Catatan:</strong> Operasi pada grup domain dan grup kodomain sering memakai lambang yang berbeda sehingga harus dibaca sesuai konteks masing-masing grup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu pemetaan antara dua grup memenuhi persamaan homomorfisme dengan membandingkan hasil operasi di domain dan di kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu pemetaan antara dua grup hanya mempertahankan struktur aljabar apabila citra dari hasil operasi di domain sama dengan hasil operasi dari citra-citranya di kodomain. Pengujian harus membedakan operasi biner asal dengan operasi biner tujuan secara cermat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan (G, ·) dan (K, ∗) adalah grup. Pemetaan φ : G → K disebut homomorfisme grup apabila untuk semua a, b ∈ G berlaku φ(a · b) = φ(a) ∗ φ(b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pertama, pilih dua unsur sebarang a, b ∈ G dan hitung hasil operasi a · b lalu terapkan φ. Langkah kedua, hitung φ(a) dan φ(b) di K lalu operasikan dengan ∗, dan periksa kesamaan kedua ruas untuk seluruh pasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau pemetaan φ : (ℤ, +) → (ℝ*, ·) yang didefinisikan oleh φ(x) = 2ˣ. Langkah 1: Untuk sebarang x, y ∈ ℤ, hitung ruas kiri φ(x + y) = 2^(x+y). Langkah 2: Hitung ruas kanan φ(x) · φ(y) = 2ˣ · 2ʸ = 2^(x+y). Hasil akhir: Kedua ruas identik untuk semua x, y ∈ ℤ sehingga φ adalah homomorfisme grup. Verifikasi: Ambil x = 3 dan y = −1, maka φ(3 + (−1)) = 2² = 4 dan φ(3) · φ(−1) = 8 · (1/2) = 4. Latihan: Ujilah apakah ψ : (ℤ, +) → (ℝ*, ·) dengan ψ(x) = 3ˣ + 1 merupakan homomorfisme grup.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup domain dan kodomain beserta aksioma operasinya diasumsikan sudah dikuasai dari Buku 12. Sifat khusus kernel dan citra belum dibahas di sini dan diserahkan ke Bab 2 serta Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini membuka fondasi seluruh Buku 14 setelah pembahasan grup siklik dan permutasi di Buku 13, serta menyiapkan pembuktian pelestarian identitas pada subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.6.</p>

  </details>

  <details>
  <summary><h3>B. Identitas dipertahankan</h3></summary>

  <p><strong>Catatan:</strong> Sebuah homomorfisme grup tidak bebas memilih ke mana unsur identitas domain dipetakan karena sifat operasi menguncinya ke identitas kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap homomorfisme grup memetakan identitas domain ke identitas kodomain serta memakainya sebagai uji penolakan cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat pelestarian identitas merupakan konsekuensi langsung dari persamaan homomorfisme dan hukum pembatalan di kodomain. Apabila suatu fungsi tidak mengirim identitas asal ke identitas tujuan, fungsi tersebut langsung gugur sebagai homomorfisme.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme grup dengan e_G identitas di G dan e_K identitas di K, maka φ(e_G) = e_K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis φ(e_G) = φ(e_G · e_G) = φ(e_G)φ(e_G), lalu kalikan kedua ruas dengan (φ(e_G))⁻¹ di K atau gunakan hukum pembatalan untuk memperoleh e_K = φ(e_G).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau fungsi f : (ℤ, +) → (ℤ, +) dengan rumus f(x) = x + 5. Langkah 1: Identitas grup aditif ℤ adalah 0. Langkah 2: Hitung f(0) = 0 + 5 = 5 ≠ 0. Hasil akhir: Karena f(0) tidak sama dengan identitas kodomain 0, f bukan homomorfisme grup. Verifikasi: Coba pasangan a = 1, b = 2; diperoleh f(1 + 2) = f(3) = 8, sedangkan f(1) + f(2) = 6 + 7 = 13 ≠ 8. Latihan: Buktikan bahwa pemetaan g : (ℝ*, ·) → (ℝ*, ·) dengan g(x) = −x bukan homomorfisme grup menggunakan uji identitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian hanya mengandalkan keunikan unsur identitas dan hukum pembatalan grup dari Buku 12. Pemanfaatan sifat ini untuk mendefinisikan kernel dibahas pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini langsung memakai persamaan homomorfisme dari subbab A dan mendasari pembuktian pelestarian invers pada subbab C. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>C. Invers dipertahankan</h3></summary>

  <p><strong>Catatan:</strong> Pelestarian unsur invers mengikuti langsung dari pelestarian identitas dan keunikan invers di kodomain, bukan aksioma tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan sifat pelestarian invers pada homomorfisme grup dan menggunakannya untuk menghitung citra invers tanpa membalik rumus fungsi.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap unsur a dan inversnya a⁻¹ di domain menghasilkan identitas bila dioperasikan, sehingga citra keduanya di kodomain juga saling meniadakan. Pada grup aditif, sifat ini tampak sebagai pemetaan negatif ke negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap homomorfisme φ : G → K dan setiap a ∈ G, berlaku φ(a⁻¹) = (φ(a))⁻¹. Dalam notasi aditif, φ(−a) = −φ(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan φ pada persamaan a · a⁻¹ = e_G sehingga diperoleh φ(a) · φ(a⁻¹) = φ(e_G) = e_K, lalu simpulkan φ(a⁻¹) = (φ(a))⁻¹ berdasarkan keunikan invers di K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diketahui homomorfisme φ : GL₂(ℝ) → ℝ* dengan φ(A) = det(A), dan matriks A = [[2, 1], [1, 1]]. Langkah 1: Hitung det(A) = 2(1) − 1(1) = 1, atau ambil matriks B = [[3, 1], [1, 1]] dengan det(B) = 3(1) − 1(1) = 2. Langkah 2: Hitung invers B⁻¹ = (1/2)[[1, −1], [−1, 3]], sehingga φ(B⁻¹) = det(B⁻¹) = (1/4)(3 − 1) = 1/2 = (φ(B))⁻¹. Hasil akhir: Terbukti φ(B⁻¹) = 1/2 = 2⁻¹. Verifikasi: Perkalian φ(B) · φ(B⁻¹) = 2 · (1/2) = 1 = e_(ℝ*). Latihan: Untuk homomorfisme φ : ℤ₁₀ → ℤ₁₀ dengan φ(x) = 3x mod 10, hitung φ(−4 mod 10) dengan dua cara: langsung dari φ(6) dan dari −φ(4) mod 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan invers dalam grup diambil dari Buku 12. Penerapan pelestarian invers untuk matriks dan determinan secara khusus diperdalam pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini bergantung pada pelestarian identitas di subbab B dan menjadi tangga menuju perluasan pangkat bulat pada subbab D. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1.</p>

  </details>

  <details>
  <summary><h3>D. Pangkat dipertahankan</h3></summary>

  <p><strong>Catatan:</strong> Karena homomorfisme mempertahankan pangkat bilangan bulat, nilai peta pada seluruh subgrup siklik terkunci oleh citra satu generator.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan aturan pangkat bulat pada homomorfisme grup untuk menyederhanakan perhitungan citra unsur berorde tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Kombinasi induksi matematika untuk pangkat positif, pelestarian identitas untuk pangkat nol, dan pelestarian invers untuk pangkat negatif menjadikan φ(aⁿ) = (φ(a))ⁿ berlaku bagi seluruh n ∈ ℤ. Di grup aditif, rumus ini berubah menjadi φ(na) = nφ(a).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme grup, a ∈ G, dan n ∈ ℤ, maka φ(aⁿ) = (φ(a))ⁿ; khusus operasi aditif di kedua grup berlaku φ(na) = nφ(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan untuk n &gt; 0 dengan induksi memakai φ(a^(k+1)) = φ(aᵏ · a) = φ(aᵏ)φ(a), tetapkan kasus n = 0 lewat subbab B, dan turunkan n &lt; 0 dengan menulis a^(-m) = (a⁻¹)^m memakai subbab C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan φ : (ℤ, +) → (ℤ₁₂, +) adalah homomorfisme dengan φ(1) = 5. Langkah 1: Tulis 19 sebagai kelipatan generator 1, yaitu 19 = 19 · 1. Langkah 2: Terapkan sifat pangkat aditif: φ(19) = 19 · φ(1) = 19 · 5 = 95 ≡ 11 (mod 12). Hasil akhir: φ(19) = 11 di ℤ₁₂. Verifikasi: Hitung φ(−3) = (−3) · 5 = −15 ≡ 9 (mod 12), lalu cek φ(19 + (−3)) = φ(16) = 16 · 5 = 80 ≡ 8 (mod 12), cocok dengan 11 + 9 = 20 ≡ 8 (mod 12). Latihan: Jika ψ : (ℤ, +) → (ℤ₁₅, +) adalah homomorfisme dengan ψ(1) = 6, tentukan ψ(22) dan ψ(−4).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pangkat satu unsur pada homomorfisme sebarang. Syarat lengkap agar peta dari grup siklik berhingga ℤ_n ke ℤ_m terdefinisi baik dibahas pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan subbab A, B, dan C serta menjadi jembatan menuju pembuktian bijeksi non-homomorfik pada subbab E dan peta siklik di Bab 4. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>E. Bijeksi yang bukan homomorfisme</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan banyaknya anggota antara dua grup sama sekali tidak menjamin kedua grup tersebut memiliki struktur operasi yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan contoh konkret pemetaan bijektif antara dua grup berorde sama yang gagal menjadi homomorfisme karena melanggar pelestarian operasi.</p>

  <h4>Poin bahasan</h4>
  <p>Banyak pemula keliru mengira fungsi satu-satu dan pada antara dua grup sudah cukup untuk menyamakan struktur aljabarnya. Kenyataannya, dua grup berorde sama seperti ℤ₄ dan ℤ₂ × ℤ₂ atau ℤ₆ dan S₃ memiliki profil orde unsur berbeda sehingga tidak ada bijeksi mana pun yang dapat melestarikan operasinya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan f : G → K dapat bersifat bijektif (injektif sekaligus surjektif) namun bukan homomorfisme apabila terdapat a, b ∈ G dengan f(ab) ≠ f(a)f(b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua unsur a, b ∈ G, hitung f(ab) di kodomain lalu bandingkan dengan f(a)f(b); cukup temukan satu pasang penyangkal atau tunjukkan ketidakcocokan orde unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau grup aditif (ℤ₄, +) dan grup Klein V = ℤ₂ × ℤ₂ dengan bijeksi f : ℤ₄ → V yang memetakan f(0) = (0,0), f(1) = (1,0), f(2) = (0,1), f(3) = (1,1). Langkah 1: Hitung f(1 + 1) = f(2) = (0,1). Langkah 2: Hitung f(1) + f(1) = (1,0) + (1,0) = (0,0) di V. Hasil akhir: Karena (0,1) ≠ (0,0), bijeksi f bukan homomorfisme grup. Verifikasi: Di ℤ₄ unsur 1 berorde 4, sedangkan seluruh unsur bukan identitas di V berorde paling tinggi 2, sehingga tidak mungkin ada homomorfisme bijektif di antara keduanya. Latihan: Konstruksikan satu bijeksi antara ℤ₆ dan S₃, lalu tunjukkan pasangan unsur yang menggagalkan persamaan homomorfisme.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyangkalan bijeksi konkret sebagai homomorfisme. Sifat invarian isomorfisme secara umum dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mempertegas batas antara teori himpunan dan teori grup setelah subbab D, serta menyiapkan komposisi homomorfisme pada subbab F. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.6; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §9.1.</p>

  </details>

  <details>
  <summary><h3>F. Komposisi homomorfisme</h3></summary>

  <p><strong>Catatan:</strong> Merangkai dua homomorfisme berturutan selalu menghasilkan homomorfisme baru sehingga sifat pelestarian operasi bersifat transitif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa komposisi dua homomorfisme grup adalah homomorfisme dan menghitung rumus peta komposisinya secara tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Apabila φ memetakan G ke K dan ψ memetakan K ke H dengan masing-masing melestarikan operasi grupnya, maka peta gabungan ψ ∘ φ juga melestarikan operasi dari G langsung ke H. Sifat ini sangat penting saat memfaktorkan peta melalui grup hasil bagi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K dan ψ : K → H adalah homomorfisme grup, maka komposisi (ψ ∘ φ) : G → H yang didefinisikan oleh (ψ ∘ φ)(a) = ψ(φ(a)) adalah homomorfisme grup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a, b ∈ G sebarang, jabarkan (ψ ∘ φ)(ab) = ψ(φ(ab)) = ψ(φ(a)φ(b)) = ψ(φ(a))ψ(φ(b)) = (ψ ∘ φ)(a)(ψ ∘ φ)(b).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan φ : (ℤ, +) → (ℤ₆, +) dengan φ(x) = 2x mod 6 dan ψ : (ℤ₆, +) → (ℤ₃, +) dengan ψ(y) = y mod 3. Langkah 1: Rumus komposisi (ψ ∘ φ)(x) = (2x mod 6) mod 3 = 2x mod 3. Langkah 2: Uji untuk a = 4 dan b = 5: (ψ ∘ φ)(4 + 5) = (ψ ∘ φ)(9) = 18 mod 3 = 0, sementara (ψ ∘ φ)(4) + (ψ ∘ φ)(5) = (8 mod 3) + (10 mod 3) = 2 + 1 = 3 ≡ 0 (mod 3). Hasil akhir: Komposisi ψ ∘ φ adalah homomorfisme dari ℤ ke ℤ₃. Verifikasi: Nilai 2(a + b) mod 3 selalu kongruen dengan (2a mod 3) + (2b mod 3) mod 3 karena 3 membagi 6. Latihan: Tentukan rumus komposisi ψ ∘ φ untuk φ : ℝ* → ℝ⁺ dengan φ(x) = |x| dan ψ : ℝ⁺ → ℝ dengan ψ(y) = ln(y), lalu uji dengan x₁ = −2 dan x₂ = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas komposisi terdefinisi dari domain ke kodomain perantara ke target; pembalikan peta khusus untuk isomorfisme dibahas pada Bab 9 dan pemfaktoran melalui hasil bagi pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan dipakai langsung untuk menganalisis citra pada Bab 2 serta pemfaktoran peta pada Bab 10 dan Bab 11. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Citra dan pembatasan kodomain</h2></summary>

<p><strong>Catatan:</strong> Citra homomorfisme selalu membentuk subgrup di kodomain sehingga kodomain dapat dipersempit tanpa merusak sifat homomorfisme.</p>

  <details>
  <summary><h3>A. Definisi citra (image)</h3></summary>

  <p><strong>Catatan:</strong> Citra peta adalah himpunan nilai keluaran yang benar-benar tercapai di kodomain, dan sering kali lebih kecil daripada seluruh kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan himpunan citra suatu homomorfisme grup baik untuk grup berhingga maupun tak berhingga secara eksplisit.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan kodomain dari citra sangat penting sebelum menguji surjektivitas suatu homomorfisme. Himpunan citra Im(φ) hanya berisi unsur k ∈ K yang memiliki sedikitnya satu prapeta di domain G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme φ : G → K, citra dari φ didefinisikan sebagai Im(φ) = φ(G) = {φ(g) : g ∈ G} ⊆ K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan unsur-unsur pembangkit atau seluruh unsur G ke dalam rumus φ, kumpulkan semua hasil berbeda di K, dan tulis himpunan Im(φ) secara ringkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau homomorfisme φ : (ℤ₈, +) → (ℤ₁₂, +) yang didefinisikan oleh φ(x) = 3x mod 12. Langkah 1: Hitung nilai φ(x) untuk x = 0, 1, 2, 3: φ(0) = 0, φ(1) = 3, φ(2) = 6, φ(3) = 9. Langkah 2: Untuk x = 4, 5, 6, 7 diperoleh 12 ≡ 0, 15 ≡ 3, 18 ≡ 6, 21 ≡ 9 (mod 12). Hasil akhir: Im(φ) = {0, 3, 6, 9} ⊂ ℤ₁₂. Verifikasi: Banyaknya unsur Im(φ) adalah 4, yang membagi |ℤ₁₂| = 12 maupun |ℤ₈| = 8. Latihan: Tentukan Im(ψ) untuk homomorfisme ψ : (ℤ₁₀, +) → (ℤ₁₀, +) dengan ψ(x) = 4x mod 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menentukan himpunan Im(φ) untuk keseluruhan domain G; pembuktian sifat subgrup dari Im(φ) dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan konsep dasar pemetaan dari Bab 1 dan menjadi dasar pembuktian subgrup citra pada subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>B. Citra merupakan subgrup</h3></summary>

  <p><strong>Catatan:</strong> Sifat ketertutupan operasi dan invers pada homomorfisme otomatis memaksa citra φ(G) membentuk subgrup di dalam kodomain K.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa Im(φ) selalu merupakan subgrup dari K dengan menggunakan uji subgrup satu-langkah maupun tiga-syarat.</p>

  <h4>Poin bahasan</h4>
  <p>Meskipun himpunan bagian sebarang di K belum tentu menjadi subgrup, citra suatu homomorfisme mewarisi identitas, ketertutupan operasi, dan invers dari G. Oleh sebab itu, Im(φ) selalu sah diperlakukan sebagai grup tersendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap homomorfisme φ : G → K, himpunan Im(φ) adalah subgrup dari K, ditulis Im(φ) ≤ K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga syarat subgrup: (1) e_K = φ(e_G) ∈ Im(φ) sehingga tak kosong; (2) jika y₁ = φ(g₁) dan y₂ = φ(g₂), maka y₁y₂ = φ(g₁g₂) ∈ Im(φ); (3) y₁⁻¹ = φ(g₁⁻¹) ∈ Im(φ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau homomorfisme φ : (ℝ*, ·) → (ℝ*, ·) dengan φ(x) = x². Langkah 1: Im(φ) = ℝ⁺ (semua bilangan real positif), dan 1 = φ(1) ∈ Im(φ). Langkah 2: Ambil dua unsur di Im(φ), yaitu 4 = φ(2) dan 9 = φ(−3); hasil kalinya 4 · 9 = 36 = φ(6) ∈ Im(φ), dan invers dari 4 adalah 1/4 = φ(1/2) ∈ Im(φ). Hasil akhir: ℝ⁺ adalah subgrup dari ℝ*. Verifikasi: Pembagian 4/9 = 4 · 9⁻¹ = φ(2) · φ((−3)⁻¹) = φ(−2/3) = 4/9 ∈ ℝ⁺. Latihan: Buktikan dengan uji subgrup bahwa citra homomorfisme det : GL₂(ℚ) → ℚ* merupakan subgrup dari ℚ*, dan identifikasi citra tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas status Im(φ) sebagai subgrup dari K; apakah Im(φ) normal di K tidak selalu benar dan dianalisis lebih jauh pada Bab 17C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai uji subgrup dari Buku 12 bersama sifat pelestarian dari Bab 1, lalu dipakai untuk membatasi kodomain pada subbab C. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1.</p>

  </details>

  <details>
  <summary><h3>C. Surjektif ke citra</h3></summary>

  <p><strong>Catatan:</strong> Setiap homomorfisme selalu dapat diubah menjadi epimorfisme (surjektif) hanya dengan mempersempit kodomainnya menjadi Im(φ).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi peta surjektif yang terinduksi dari sebarang homomorfisme dengan membatasi kodomain ke Im(φ) tanpa mengubah aturan pemetaannya.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu fungsi tidak dapat menjadi isomorfisme jika kodomainnya memuat unsur yang tidak pernah dicapai. Dengan mengganti kodomain K menjadi subgrup Im(φ), peta yang sama persis kini bersifat surjektif sehingga siap dianalisis menggunakan Teorema Isomorfisme Pertama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan homomorfisme φ : G → K, pemetaan φ̃ : G → Im(φ) yang didefinisikan oleh φ̃(g) = φ(g) untuk semua g ∈ G adalah homomorfisme surjektif (epimorfisme).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan daerah hasil baru K' = Im(φ) ≤ K, pertahankan aturan φ̃(g) = φ(g), lalu verifikasi bahwa setiap y ∈ Im(φ) memiliki sedikitnya satu g ∈ G dengan φ̃(g) = y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau φ : S₃ → ℤ₄ dengan φ(σ) = 0 jika σ genap dan φ(σ) = 2 jika σ ganjil. Langkah 1: Nilai keluaran hanya 0 dan 2, sehingga Im(φ) = {0, 2} ≤ ℤ₄ (yang isomorfik dengan ℤ₂). Langkah 2: Batasi kodomain menjadi φ̃ : S₃ → {0, 2}; kini unsur 0 dicapai oleh (1) dan unsur 2 dicapai oleh (1 2). Hasil akhir: φ̃ bersifat surjektif ke {0, 2}, sedangkan φ asal tidak surjektif ke ℤ₄ karena 1 dan 3 tidak tercapai. Verifikasi: Cek operasi untuk σ = (1 2) dan τ = (2 3): στ = (1 2 3) genap sehingga φ̃(στ) = 0, sedangkan φ̃(σ) + φ̃(τ) = 2 + 2 = 4 ≡ 0 (mod 4). Latihan: Untuk φ : ℤ → ℤ₆ dengan φ(x) = 3x mod 6, tentukan kodomain baru Im(φ) agar peta menjadi surjektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembatasan kodomain; contoh kesalahan akibat menyamakan kodomain besar dengan citra dibahas lebih lanjut pada Bab 10E dan Bab 17C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini bergantung langsung pada subbab B yang menjamin Im(φ) adalah grup, dan menyiapkan pemahaman Teorema Isomorfisme Pertama di Bab 10. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1–11.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3.</p>

  </details>

  <details>
  <summary><h3>D. Citra subgrup domain</h3></summary>

  <p><strong>Catatan:</strong> Homomorfisme tidak hanya memetakan seluruh grup menjadi subgrup, tetapi juga membawa setiap subgrup dari domain ke subgrup di kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menghitung citra langsung φ(H) dari suatu subgrup H ≤ G di dalam kodomain K.</p>

  <h4>Poin bahasan</h4>
  <p>Apabila H adalah subgrup dari G, maka pembatasan peta φ pada H kembali menjadi homomorfisme dari H ke K sehingga himpunan φ(H) mewarisi struktur subgrup. Sifat ini menjadi dasar korespondensi subgrup pada Bab 12.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme grup dan H ≤ G, maka φ(H) = {φ(h) : h ∈ H} adalah subgrup dari K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua unsur φ(h₁), φ(h₂) ∈ φ(H) dengan h₁, h₂ ∈ H, lalu tunjukkan φ(h₁)(φ(h₂))⁻¹ = φ(h₁h₂⁻¹) ∈ φ(H) karena h₁h₂⁻¹ ∈ H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau φ : ℤ₁₂ → ℤ₆ dengan φ(x) = x mod 6 dan subgrup H = ⟨4⟩ = {0, 4, 8} ≤ ℤ₁₂. Langkah 1: Hitung peta setiap unsur H: φ(0) = 0, φ(4) = 4, φ(8) = 2. Langkah 2: Diperoleh φ(H) = {0, 2, 4} ⊆ ℤ₆. Hasil akhir: φ(H) = ⟨2⟩ adalah subgrup berorde 3 di ℤ₆. Verifikasi: Jumlah dua unsur di φ(H), misalnya 4 + 2 = 6 ≡ 0 ∈ φ(H), dan invers dari 4 adalah 2 ∈ φ(H). Latihan: Untuk homomorfisme yang sama, tentukan citra subgrup H' = ⟨3⟩ = {0, 3, 6, 9} di ℤ₆.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas citra langsung φ(H) dari subgrup H ≤ G; prapeta subgrup kodomain φ⁻¹(M) dibahas pada Bab 6E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas subbab B dari keseluruhan grup ke subgrup bagian, lalu membandingkannya dengan prapeta pada subbab E. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1.</p>

  </details>

  <details>
  <summary><h3>E. Citra himpunan bukan prapeta</h3></summary>

  <p><strong>Catatan:</strong> Notasi φ(H) dan φ⁻¹(M) bekerja berlawanan arah: citra bergerak maju dari domain ke kodomain, sedangkan prapeta menarik balik himpunan dari kodomain ke domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan operasi citra langsung dan prapeta himpunan serta menghitung keduanya tanpa tertukar pada homomorfisme yang tidak bijektif.</p>

  <h4>Poin bahasan</h4>
  <p>Pada pemetaan yang tidak injektif, prapeta dari citra suatu subgrup sering kali lebih besar daripada subgrup asalnya karena ikut menyerap unsur-unsur kernel. Memahami perbedaan ini mencegah kesalahan fatal saat membuktikan Teorema Korespondensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan S ⊆ G, citra langsung adalah φ(S) = {φ(s) : s ∈ S} ⊆ K. Untuk himpunan T ⊆ K, prapeta adalah φ⁻¹(T) = {g ∈ G : φ(g) ∈ T} ⊆ G, yang terdefinisi meskipun φ tidak memiliki fungsi invers.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung φ⁻¹(T), daftarkan semua g ∈ G yang memenuhi φ(g) ∈ T; perhatikan bahwa selalu berlaku S ⊆ φ⁻¹(φ(S)), namun kesamaan hanya terjadi bila kondisi tertentu terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau φ : ℤ₆ → ℤ₃ dengan φ(x) = x mod 3, dan ambil H = {0} ≤ ℤ₆ (subgrup trivial). Langkah 1: Hitung citra φ(H) = {φ(0)} = {0} ⊆ ℤ₃. Langkah 2: Hitung prapeta dari citra tersebut, yaitu φ⁻¹({0}) = {x ∈ ℤ₆ : x mod 3 = 0} = {0, 3}. Hasil akhir: Diperoleh φ⁻¹(φ(H)) = {0, 3} ≠ {0} = H. Verifikasi: Selisih unsur 3 − 0 = 3 dipetakan ke φ(3) = 0, sehingga 3 ikut masuk ke prapeta {0} meski tidak berada di H. Latihan: Dengan peta yang sama φ : ℤ₆ → ℤ₃, hitung φ(S) dan φ⁻¹(φ(S)) untuk S = {1, 2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembedaan arah citra vs prapeta secara himpunan. Rumus pasti φ⁻¹(φ(H)) = H · ker(φ) dan korespondensi subgrup dibahas pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan langsung mengantar ke analisis mendalam mengenai prapeta identitas (kernel) pada Bab 3. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kernel dan injektivitas</h2></summary>

<p><strong>Catatan:</strong> Kernel mengukur seberapa banyak informasi yang hilang akibat homomorfisme: semakin besar kernel, semakin banyak unsur domain yang dilebur menjadi satu.</p>

  <details>
  <summary><h3>A. Definisi kernel</h3></summary>

  <p><strong>Catatan:</strong> Kernel adalah prapeta dari satu unsur tunggal, yaitu identitas kodomain, bukan himpunan semua unsur nol secara harfiah jika operasinya bukan penjumlahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi formal kernel dan menentukan seluruh anggota ker(φ) dari sebarang homomorfisme grup secara tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap homomorfisme pasti mengirim identitas domain ke identitas kodomain, tetapi unsur lain di domain juga dapat ikut dipetakan ke identitas kodomain. Kumpulan seluruh unsur domain yang mendarat di e_K inilah yang membentuk kernel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme grup φ : G → K dengan identitas e_K ∈ K, kernel dari φ didefinisikan sebagai ker(φ) = φ⁻¹({e_K}) = {g ∈ G : φ(g) = e_K}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi terlebih dahulu unsur identitas e_K pada kodomain K (misalnya 0 untuk penjumlahan, 1 untuk perkalian, atau matriks identitas untuk grup matriks), lalu selesaikan persamaan φ(g) = e_K untuk g ∈ G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan kernel dari homomorfisme φ : (ℝ*, ·) → (ℝ*, ·) yang diberikan oleh φ(x) = |x|. Langkah 1: Identitas kodomain (ℝ*, ·) adalah 1. Langkah 2: Selesaikan |x| = 1 pada ℝ*, diperoleh x = 1 atau x = −1. Hasil akhir: ker(φ) = {−1, 1}. Verifikasi: Uji φ(−1) = |−1| = 1 dan φ(1) = |1| = 1, sedangkan untuk x = 2 berlaku φ(2) = 2 ≠ 1. Latihan: Tentukan kernel dari homomorfisme ψ : (ℂ*, ·) → (ℝ*, ·) dengan ψ(z) = |z|.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas cara menentukan himpunan ker(φ) dari definisi. Pembuktian sifat subgrup dan normalitas kernel dibahas berturut-turut di Bab 3B dan Bab 5C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memanfaatkan konsep prapeta dari Bab 2E dan identitas dari Bab 1B, serta menjadi syarat awal bagi subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1.</p>

  </details>

  <details>
  <summary><h3>B. Kernel merupakan subgrup</h3></summary>

  <p><strong>Catatan:</strong> Sama seperti citra yang membentuk subgrup di kodomain, kernel selalu membentuk subgrup di dalam domain G.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa ker(φ) adalah subgrup dari G menggunakan sifat identitas dan invers homomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>Keanggotaan di kernel dapat diuji langsung melalui persamaan φ(g) = e_K. Karena homomorfisme melestarikan identitas, hasil kali, dan invers, himpunan ker(φ) selalu tertutup terhadap operasi grup domain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme grup, maka ker(φ) ≤ G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan tiga hal: (1) φ(e_G) = e_K sehingga e_G ∈ ker(φ); (2) jika a, b ∈ ker(φ), maka φ(ab) = φ(a)φ(b) = e_K e_K = e_K; (3) jika a ∈ ker(φ), maka φ(a⁻¹) = (φ(a))⁻¹ = e_K⁻¹ = e_K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau homomorfisme φ : (ℤ, +) → (ℤ₅, +) dengan φ(x) = x mod 5. Langkah 1: Identitas ℤ₅ adalah 0, sehingga ker(φ) = {x ∈ ℤ : 5 | x} = 5ℤ. Langkah 2: Ambil dua anggota 5ℤ, yaitu 15 dan −10; selisihnya 15 − (−10) = 25 = 5 · 5 ∈ 5ℤ dan 0 = 5 · 0 ∈ 5ℤ. Hasil akhir: ker(φ) = 5ℤ membentuk subgrup aditif dari ℤ. Verifikasi: Untuk setiap k ∈ ℤ, φ(5k) = 5k mod 5 = 0. Latihan: Buktikan secara langsung dengan uji subgrup satu-langkah bahwa kernel dari ψ : GL₂(ℝ) → ℝ*, ψ(A) = det(A), yaitu SL₂(ℝ), adalah subgrup dari GL₂(ℝ).</p>

  <h4>Batas Cakupan</h4>
  <p>Membuktikan status ker(φ) sebagai subgrup dari G. Sifat lebih kuat bahwa ker(φ) adalah subgrup normal dibahas pada Bab 5C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini bertumpu pada subbab A serta Bab 1B–C, dan menyiapkan kriteria injektivitas pada subbab C. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1.</p>

  </details>

  <details>
  <summary><h3>C. Kernel trivial jika dan hanya jika injektif</h3></summary>

  <p><strong>Catatan:</strong> Untuk menguji apakah suatu homomorfisme grup bersifat satu-satu, kita tidak perlu memeriksa semua pasangan unsur domain; cukup periksa kernelnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekuivalensi antara ker(φ) = {e_G} dan sifat injektif dari φ, lalu menggunakannya sebagai uji injektivitas cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Pada fungsi himpunan biasa, injektivitas harus diuji pada setiap pasangan (a, b) dengan f(a) = f(b). Namun pada homomorfisme grup, persamaan φ(a) = φ(b) setara dengan φ(ab⁻¹) = e_K, sehingga seluruh pengujian terpusat pada apakah ab⁻¹ harus sama dengan e_G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Homomorfisme grup φ : G → K bersifat injektif (monomorfisme) jika dan hanya jika ker(φ) = {e_G}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah maju: misalkan φ injektif dan a ∈ ker(φ), maka φ(a) = e_K = φ(e_G) sehingga a = e_G. Arah balik: misalkan ker(φ) = {e_G} dan φ(a) = φ(b), maka φ(ab⁻¹) = φ(a)φ(b)⁻¹ = e_K sehingga ab⁻¹ ∈ ker(φ) = {e_G}, berakibat a = b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau homomorfisme φ : (ℝ, +) → (ℂ*, ·) dengan φ(t) = e^(it) dan ψ : (ℝ, +) → (ℝ⁺, ·) dengan ψ(t) = eᵗ. Langkah 1: Untuk φ, selesaikan e^(it) = 1; diperoleh t = 2πk untuk k ∈ ℤ, sehingga ker(φ) = 2πℤ ≠ {0}. Langkah 2: Untuk ψ, selesaikan eᵗ = 1; karena fungsi eksponensial real ketat naik, satu-satunya solusi adalah t = 0 sehingga ker(ψ) = {0}. Hasil akhir: ψ injektif, sedangkan φ tidak injektif. Verifikasi: φ(0) = 1 = φ(2π) dengan 0 ≠ 2π, sementara jika e^a = e^b untuk a, b ∈ ℝ maka e^(a−b) = 1 yang memaksa a = b. Latihan: Tentukan apakah homomorfisme α : ℤ₉ → ℤ₁₅ dengan α(x) = 5x mod 15 injektif menggunakan uji kernel.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas uji injektivitas melalui kernel; analisis ukuran setiap prapeta titik ketika kernel tidak trivial dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperdalam subbab B dan langsung menjelaskan struktur serat (fiber) pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1.</p>

  </details>

  <details>
  <summary><h3>D. Prapeta satu titik</h3></summary>

  <p><strong>Catatan:</strong> Ketika dua unsur memiliki citra yang sama, selisih keduanya pasti berada di kernel; akibatnya seluruh prapeta satu titik berupa koset dari kernel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan prapeta lengkap φ⁻¹({y}) dari suatu unsur y ∈ Im(φ) sebagai satu koset kernel g · ker(φ).</p>

  <h4>Poin bahasan</h4>
  <p>Pada homomorfisme grup, hilangnya informasi bersifat seragam di seluruh domain. Jika ada satu unsur g dengan φ(g) = y, maka semua unsur lain yang juga dipetakan ke y tepat merupakan anggota koset kiri g · ker(φ) sekaligus koset kanan ker(φ) · g.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme grup dan y = φ(g) ∈ Im(φ), maka φ⁻¹({y}) = g · ker(φ) = ker(φ) · g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan satu wakil khusus g ∈ G yang memenuhi φ(g) = y, hitung K_0 = ker(φ), lalu bentuk himpunan {g · k : k ∈ K_0} untuk memperoleh seluruh prapeta y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau φ : ℤ₁₂ → ℤ₄ dengan φ(x) = x mod 4. Langkah 1: Cari ker(φ) = {x ∈ ℤ₁₂ : x ≡ 0 (mod 4)} = {0, 4, 8}. Langkah 2: Untuk mencari prapeta unsur y = 3 ∈ ℤ₄, ambil satu wakil g = 3 karena φ(3) = 3. Bentuk koset 3 + ker(φ) = {3 + 0, 3 + 4, 3 + 8} = {3, 7, 11}. Hasil akhir: φ⁻¹({3}) = {3, 7, 11}. Verifikasi: 3 mod 4 = 3, 7 mod 4 = 3, 11 mod 4 = 3, dan tidak ada anggota ℤ₁₂ lain yang bersisa 3 dibagi 4. Latihan: Pada homomorfisme φ : S₃ → {−1, 1} (tanda permutasi), tentukan ker(φ) dan prapeta φ⁻¹({−1}) menggunakan satu wakil transposisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan konsep koset dari Buku 12 secara langsung tanpa perlu membahas operasi pada himpunan koset terlebih dahulu (yang dibahas di Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjeneralisasi subbab C untuk titik selain identitas dan menjadi kunci penurunan rumus kardinalitas pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>E. Rumus ukuran homomorfisme berhingga</h3></summary>

  <p><strong>Catatan:</strong> Setiap serat prapeta memiliki ukuran yang sama dengan ukuran kernel, sehingga ukuran domain berhingga selalu terbagi rata menjadi ukuran kernel kali ukuran citra.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hubungan |G| = |ker(φ)| · |Im(φ)| untuk memeriksa kelayakan suatu homomorfisme antar-grup berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>Partisi domain G ke dalam koset-koset ker(φ) berkorespondensi satu-satu dengan unsur di Im(φ). Akibatnya, baik |ker(φ)| maupun |Im(φ)| harus membagi |G|, dan |Im(φ)| juga harus membagi |K| menurut Teorema Lagrange.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme dengan G grup berhingga, maka |G| = |ker(φ)| · |Im(φ)|. Jika K juga berhingga, maka |Im(φ)| membagi gcd(|G|, |K|).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji kemungkinan peta φ : G → K, daftar pembagi bersama dari |G| dan |K| sebagai kandidat nilai |Im(φ)|, lalu hitung ukuran kernel yang bersesuaian via |ker(φ)| = |G| / |Im(φ)|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan semua kemungkinan ukuran citra dan kernel untuk sebarang homomorfisme φ : ℤ₁₀ → ℤ₁₅. Langkah 1: |Im(φ)| harus membagi |ℤ₁₀| = 10 dan juga membagi |ℤ₁₅| = 15, sehingga |Im(φ)| membagi gcd(10, 15) = 5. Langkah 2: Pembagi positif dari 5 hanyalah 1 dan 5. Jika |Im(φ)| = 1, maka |ker(φ)| = 10/1 = 10; jika |Im(φ)| = 5, maka |ker(φ)| = 10/5 = 2. Hasil akhir: Hanya mungkin ada homomorfisme trivial (|Im| = 1, |ker| = 10) atau homomorfisme dengan |Im| = 5 dan |ker| = 2. Verifikasi: Contoh realisasi |Im| = 5 adalah φ(x) = 3x mod 15, dengan Im(φ) = {0, 3, 6, 9, 12} (orde 5) dan ker(φ) = {0, 5} (orde 2), serta 2 · 5 = 10. Latihan: Tentukan semua kemungkinan nilai |Im(φ)| dan |ker(φ)| untuk homomorfisme dari grup berorde 14 ke grup berorde 21.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan Teorema Lagrange dari Buku 12 sebagai prasyarat, namun belum membuktikan isomorfisme G/ker(φ) ≅ Im(φ) secara struktural (Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 dari definisi kernel hingga batasan kardinalitasnya dan langsung dipakai untuk menghitung peta antar-grup siklik pada Bab 4. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §6.2 &amp; §11.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Homomorfisme dari generator siklik</h2></summary>

<p><strong>Catatan:</strong> Jika domainnya siklik, seluruh homomorfisme ditentukan secara unik oleh satu nilai citra generatornya, namun pada grup siklik berhingga tidak semua pilihan sah.</p>

  <details>
  <summary><h3>A. Peta dari ℤ</h3></summary>

  <p><strong>Catatan:</strong> Karena ℤ adalah grup siklik tak berhingga tanpa relasi pembatas pada generatornya, setiap unsur kodomain bisa menjadi citra dari 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi seluruh homomorfisme dari (ℤ, +) ke sebarang grup K dengan memilih citra generator 1 secara bebas.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap bilangan bulat n dapat ditulis secara tunggal sebagai n · 1. Oleh karena itu, menetapkan φ(1) = k di grup K otomatis menentukan φ(n) = kⁿ (atau nk dalam notasi aditif) secara terdefinisi baik tanpa syarat tambahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang grup K dan unsur k ∈ K, terdapat tepat satu homomorfisme φ_k : (ℤ, +) → K dengan φ_k(1) = k, yaitu φ_k(n) = kⁿ (atau nk bila K aditif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sebarang k ∈ K sebagai φ(1), lalu tuliskan rumus eksplisit φ(n) = kⁿ; untuk membuktikan keabsahannya, cek φ(m + n) = k^(m+n) = kᵐ · kⁿ = φ(m)φ(n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan banyaknya homomorfisme dari (ℤ, +) ke grup simetri (S₃, ∘) dan tuliskan salah satu rumus petanya untuk k = (1 2 3). Langkah 1: Karena |S₃| = 6 dan setiap unsur S₃ dapat dipilih sebagai φ(1), terdapat tepat 6 homomorfisme berbeda. Langkah 2: Untuk pilihan k = (1 2 3), rumusnya adalah φ(n) = (1 2 3)ⁿ, sehingga φ(0) = (), φ(1) = (1 2 3), φ(2) = (1 3 2), φ(3) = (), dan seterusnya bergantung pada n mod 3. Hasil akhir: Ada 6 homomorfisme, dan untuk k = (1 2 3) nilai φ(7) = (1 2 3)⁷ = (1 2 3)¹ = (1 2 3). Verifikasi: φ(4 + 3) = φ(7) = (1 2 3), sedangkan φ(4) ∘ φ(3) = (1 2 3) ∘ () = (1 2 3). Latihan: Tentukan rumus homomorfisme φ : (ℤ, +) → (ℝ*, ·) yang memenuhi φ(1) = −3, lalu hitung φ(4) dan φ(−2).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus membahas domain tak berhingga ℤ; kasus domain siklik berhingga ℤ_n yang memiliki kendala orde dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan sifat pangkat dari Bab 1D pada domain siklik bebas dan membandingkannya dengan kasus berhingga pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3 &amp; §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>B. Peta dari C_n</h3></summary>

  <p><strong>Catatan:</strong> Berbeda dengan ℤ, pada grup siklik berhingga berorde n berlaku aⁿ = e, sehingga citra generatornya wajib memenuhi (φ(a))ⁿ = e_K.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan syarat perlu dan cukup agar penentuan citra generator grup siklik berhingga C_n menghasilkan homomorfisme yang terdefinisi baik.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam grup siklik C_n = ⟨a⟩, pangkat ke-n dari a kembali ke identitas, artinya x ≡ y (mod n) harus menghasilkan nilai peta yang sama. Syarat ini terpenuhi jika dan hanya jika orde unsur φ(a) di kodomain K membagi n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan C_n = ⟨a⟩ berorde n dan K adalah sebarang grup. Pemetaan φ(aᵏ) = bᵏ terdefinisi baik dan merupakan homomorfisme jika dan hanya jika bⁿ = e_K, atau setara dengan ord(b) | n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pertama, periksa seluruh unsur b ∈ K untuk mencari unsur yang memenuhi ord(b) | n. Langkah kedua, definisikan φ(aᵏ) = bᵏ hanya untuk b yang lolos uji tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan unsur k ∈ D₄ (grup simetri persegi berorde 8) yang dapat menjadi citra generator 1 pada homomorfisme φ : ℤ₃ → D₄. Langkah 1: Syarat perlu dan cukup adalah ord(k) | 3, sehingga ord(k) ∈ {1, 3}. Langkah 2: Di D₄ (berorde 8), Teorema Lagrange menyatakan orde unsur hanya bisa 1, 2, atau 4; tidak ada unsur berorde 3. Hasil akhir: Satu-satunya pilihan yang sah adalah k = identitas e, sehingga hanya ada 1 homomorfisme (peta trivial). Verifikasi: Jika memilih rotasi r berorde 4, maka φ(0) = e sedangkan φ(3) = r³ ≠ e meski 0 ≡ 3 (mod 3). Latihan: Tentukan berapa banyak homomorfisme dari ℤ₄ ke S₃ dengan mencacah semua unsur S₃ yang ordenya membagi 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Menetapkan syarat umum dari C_n ke grup sebarang K; perhitungan khusus antara dua grup siklik berhingga ℤ_n ke ℤ_m dirinci pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mengkontraskan subbab A dengan kendala relasi berhingga dan menjadi dasar teknik hitung cepat pada subbab C. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung peta C_n ke C_m</h3></summary>

  <p><strong>Catatan:</strong> Banyaknya homomorfisme dari ℤ_n ke ℤ_m tidak bergantung pada dugaan, melainkan tepat sama dengan gcd(n, m).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencacah seluruh homomorfisme dari ℤ_n ke ℤ_m dan menuliskan rumus eksplisit masing-masing peta menggunakan pembagi bersama terbesar.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk memetakan ℤ_n ke ℤ_m, pilihan k = φ(1) ∈ ℤ_m harus memenuhi nk ≡ 0 (mod m). Persamaan kongruensi linear ini tepat memiliki d = gcd(n, m) solusi berbeda modulo m, yaitu kelipatan dari m/d.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap homomorfisme φ : ℤ_n → ℤ_m berbentuk φ(x) = k·x mod m dengan nk ≡ 0 (mod m). Banyaknya homomorfisme yang mungkin adalah d = gcd(n, m), dan pilihan sahnya adalah k = t·(m/d) untuk t = 0, 1, …, d − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(n, m), tentukan kelipatan dasar c = m/d, lalu daftarkan semua k = 0, c, 2c, …, (d−1)c sebagai koefisien pengali φ(x) = kx mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cacah dan tuliskan seluruh homomorfisme φ : ℤ₁₂ → ℤ₁₈. Langkah 1: Hitung d = gcd(12, 18) = 6, sehingga terdapat tepat 6 homomorfisme. Langkah 2: Hitung kelipatan dasar c = 18/6 = 3, sehingga nilai sah untuk k = φ(1) adalah 0, 3, 6, 9, 12, dan 15. Hasil akhir: Keenam homomorfisme tersebut adalah φ_t(x) = 3tx mod 18 untuk t ∈ {0, 1, 2, 3, 4, 5}. Verifikasi: Ambil t = 5 sehingga φ₅(x) = 15x mod 18; periksa φ₅(12) = 180 mod 18 = 0, dan orde 15 di ℤ₁₈ adalah 18/gcd(15, 18) = 6 yang membagi 12. Latihan: Tentukan banyaknya dan rumus eksplisit semua homomorfisme dari ℤ₁₅ ke ℤ₂₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada grup siklik berhingga ℤ_n ke ℤ_m dengan operasi aditif standar. Penentuan kernel dari tiap peta tersebut dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mengoperasionalkan syarat subbab B secara aljabar modular dan menyediakan bahan langsung untuk perhitungan kernel di subbab D. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1.</p>

  </details>

  <details>
  <summary><h3>D. Kernel peta siklik</h3></summary>

  <p><strong>Catatan:</strong> Kernel dari homomorfisme antar-grup siklik selalu merupakan subgrup siklik yang pembangkitnya dapat dihitung langsung lewat pembagi bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung generator dan ukuran kernel dari homomorfisme φ : ℤ_n → ℤ_m dengan rumus modular yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk peta φ(x) = kx mod m dari ℤ_n ke ℤ_m, anggota kernel adalah x ∈ ℤ_n yang memenuhi kx ≡ 0 (mod m). Kondisi ini setara dengan (m / gcd(k, m)) membagi x, sehingga kernel langsung teridentifikasi sebagai subgrup siklik berorde gcd(n, k) atau sesuai ukuran citranya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme φ : ℤ_n → ℤ_m dengan φ(x) = kx mod m (syarat nk ≡ 0 mod m), citra memiliki orde r = m / gcd(k, m) dan kernel adalah subgrup siklik ⟨r⟩ ⊆ ℤ_n berorde n/r = gcd(n, k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung g = gcd(k, m), tentukan r = m/g sebagai pembangkit terkecil kernel di ℤ_n (dan sekaligus |Im(φ)|), lalu daftarkan kelipatan r modulo n untuk memperoleh ker(φ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan kernel dan citra dari homomorfisme φ : ℤ₁₂ → ℤ₁₈ dengan φ(x) = 15x mod 18. Langkah 1: Hitung g = gcd(15, 18) = 3, lalu hitung r = 18/3 = 6. Langkah 2: Di ℤ₁₂, subgrup yang dibangkitkan oleh 6 adalah ⟨6⟩ = {0, 6}. Hasil akhir: ker(φ) = {0, 6} berorde 2, dan |Im(φ)| = 12/2 = 6 yaitu Im(φ) = {0, 3, 6, 9, 12, 15}. Verifikasi: Cek φ(6) = 90 mod 18 = 0, dan untuk x = 1, 2, 3, 4, 5 nilai 15x mod 18 berturut-turut 15, 12, 9, 6, 3 (tak ada yang 0). Latihan: Tentukan ker(ψ) dan |Im(ψ)| untuk homomorfisme ψ : ℤ₂₀ → ℤ₁₅ dengan ψ(x) = 6x mod 15.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus menganalisis kernel untuk pemetaan antar-grup siklik berhingga yang sah. Cara mendeteksi rumus peta siklik yang cacat dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi subbab C dengan analisis kernel dan citra, serta memverifikasi rumus ukuran Bab 3E. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1.</p>

  </details>

  <details>
  <summary><h3>E. Peta siklik tak terdefinisi</h3></summary>

  <p><strong>Catatan:</strong> Rumus yang ditulis pada kelas residu [x]_n bisa menipu jika wakil berbeda dalam kelas yang sama menghasilkan keluaran berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi pemetaan calon dari ℤ_n ke ℤ_m yang tidak terdefinisi baik dengan mencari dua wakil kongruen yang menghasilkan citra berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Karena setiap unsur di ℤ_n mewakili tak hingga banyak bilangan bulat x + qn, sebuah rumus f([x]_n) = kx mod m tidak otomatis sah sebagai fungsi. Jika n·k tidak habis dibagi m, dua wakil dari kelas yang sama akan terpecah ke dua hasil berbeda di ℤ_m.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan f([x]_n) = kx mod m tidak terdefinisi baik (ill-defined) jika terdapat x ≡ y (mod n) sehingga kx ≢ ky (mod m), yang terjadi tepat ketika m tidak membagi nk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah m membagi nk; jika tidak, ambil dua wakil untuk nol yaitu x = 0 dan y = n, lalu hitung kx mod m dan ky mod m untuk menunjukkan hasilnya bertentangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau calon pemetaan f : ℤ₄ → ℤ₆ dengan aturan f([x]₄) = 2x mod 6. Langkah 1: Uji keterbagian: n = 4, k = 2, m = 6; periksa nk = 8 tidak habis dibagi 6. Langkah 2: Ambil dua wakil berbeda untuk kelas [0]₄, yaitu x = 0 dan y = 4. Hitung f(0) = 2(0) mod 6 = 0, sedangkan f(4) = 2(4) mod 6 = 8 mod 6 = 2. Hasil akhir: Karena 0 ≠ 2 di ℤ₆ padahal [0]₄ = [4]₄, f bahkan bukan fungsi (tidak terdefinisi baik), apalagi homomorfisme. Verifikasi: Coba juga [1]₄ = [5]₄; diperoleh 2(1) = 2 ≠ 10 ≡ 4 (mod 6). Latihan: Tunjukkan dengan dua wakil eksplisit bahwa g : ℤ₆ → ℤ₉ dengan g([x]₆) = 4x mod 9 tidak terdefinisi baik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan keterdefinisian fungsi akibat kelas residu; masalah keterdefinisian serupa untuk grup hasil bagi non-abelian dianalisis di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dengan menyoroti jebakan wakil kelas residu dan menjadi pengantar alami menuju subgrup normal pada Bab 5. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Normalitas melalui konjugasi</h2></summary>

<p><strong>Catatan:</strong> Normalitas adalah sifat subgrup yang invarian terhadap konjugasi oleh seluruh unsur grup induknya, bukan sifat internal subgrup itu sendiri.</p>

  <details>
  <summary><h3>A. Definisi normal</h3></summary>

  <p><strong>Catatan:</strong> Menguji apakah H normal di G memerlukan konjugasi gHg⁻¹ terhadap seluruh anggota G, bukan hanya unsur di dalam H.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan subgrup normal dan membuktikan atau menyangkal normalitas suatu subgrup menggunakan uji konjugasi.</p>

  <h4>Poin bahasan</h4>
  <p>Pada grup non-abelian, mengonjugasi suatu subgrup oleh unsur luar sering memindahkannya ke subgrup lain yang isomorfik tetapi berbeda himpunan. Hanya subgrup yang tetap kembali ke dirinya sendiri di bawah semua konjugasi yang disebut normal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subgrup N ≤ G disebut subgrup normal dari G, ditulis N ⊴ G, apabila gNg⁻¹ ⊆ N (atau setara gNg⁻¹ = N) untuk semua g ∈ G; yaitu gng⁻¹ ∈ N untuk setiap g ∈ G dan n ∈ N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan N ⊴ G, pilih sebarang g ∈ G dan n ∈ N (atau cukup g dari himpunan pembangkit G dan n dari pembangkit N), hitung gng⁻¹, lalu tunjukkan hasilnya berada di N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji normalitas subgrup H = {(), (1 2)} dan K = {(), (1 2 3), (1 3 2)} di dalam S₃. Langkah 1: Untuk H, konjugasikan (1 2) oleh g = (1 3): (1 3)(1 2)(1 3)⁻¹ = (1 3)(1 2)(1 3) = (2 3) ∉ H, sehingga H tidak normal di S₃. Langkah 2: Untuk K, konjugasikan (1 2 3) oleh g = (1 2): (1 2)(1 2 3)(1 2) = (1 3 2) ∈ K; karena seluruh konjugasi mempertahankan struktur siklus, konjugat siklus-3 selalu siklus-3 yang semuanya termuat di K. Hasil akhir: K ⊴ S₃, sedangkan H bukan subgrup normal di S₃. Verifikasi: Hitung juga (2 3)(1 2)(2 3) = (1 3) ∉ H. Latihan: Uji apakah subgrup refleksi {e, s} pada grup dihedral D₄ = ⟨r, s | r⁴ = s² = e, srs = r⁻¹⟩ normal di D₄ dengan menghitung rsr⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji konjugasi langsung. Ekuivalensi dengan kesamaan koset kiri-kanan dibahas pada subbab B, dan alasan normalitas untuk grup hasil bagi di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini membuka konsep kunci Buku 14 setelah sifat dasar homomorfisme di Bab 1–4 dan menyiapkan kriteria koset pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>B. Koset kiri sama dengan koset kanan</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan gN = Ng tidak berarti setiap unsur n ∈ N komutatif dengan g, melainkan hanya sebagai himpunan secara keseluruhan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekuivalensi antara gNg⁻¹ = N dan gN = Ng serta menyangkal normalitas melalui ketidaksamaan koset kiri dan kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria koset gN = Ng sangat praktis untuk grup berhingga kecil karena cukup membandingkan daftar koset kiri dan koset kanan. Yang perlu dicermati, g·n₁ boleh sama dengan n₂·g dengan n₁ ≠ n₂ selama himpunannya tetap identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subgrup N ≤ G bersifat normal di G jika dan hanya jika gN = Ng untuk setiap g ∈ G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari gNg⁻¹ = N, kalikan kedua sisi dari kanan dengan g sehingga diperoleh gN = Ng. Sebaliknya, dari gN = Ng kalikan kanan dengan g⁻¹ untuk memperoleh gNg⁻¹ = N. Untuk menyangkal, cari satu g ∈ G dengan gN ≠ Ng.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji normalitas H = {(), (1 2)} di S₃ menggunakan perbandingan koset kiri dan kanan untuk g = (1 3). Langkah 1: Hitung koset kiri (1 3)H = {(1 3)(), (1 3)(1 2)} = {(1 3), (1 2 3)}. Langkah 2: Hitung koset kanan H(1 3) = {()(1 3), (1 2)(1 3)} = {(1 3), (1 3 2)}. Hasil akhir: Karena {(1 3), (1 2 3)} ≠ {(1 3), (1 3 2)}, maka (1 3)H ≠ H(1 3) dan H tidak normal di S₃. Verifikasi: Cek pada subgrup normal A₃ = {(), (1 2 3), (1 3 2)} dengan g = (1 2): (1 2)A₃ = {(1 2), (2 3), (1 3)} = A₃(1 2). Latihan: Bandingkan koset kiri dan koset kanan subgrup ⟨s⟩ = {e, s} terhadap g = r dalam grup dihedral D₃ (simetri segitiga berorde 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kriteria kesamaan himpunan koset tanpa mengoperasikan koset sebagai unsur grup (yang dibahas pada Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi definisi konjugasi pada subbab A dan dipakai untuk membuktikan normalitas subgrup berindeks dua pada subbab D. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>C. Kernel selalu normal</h3></summary>

  <p><strong>Catatan:</strong> Setiap kernel homomorfisme otomatis normal di domainnya, dan sebaliknya setiap subgrup normal merupakan kernel dari suatu homomorfisme.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa ker(φ) ⊴ G untuk setiap homomorfisme φ : G → K dan memakainya untuk mengenali subgrup normal tanpa menghitung koset.</p>

  <h4>Poin bahasan</h4>
  <p>Uji konjugasi menjadi sangat singkat untuk kernel karena citra dari gng⁻¹ di bawah φ langsung menghilangkan g dan g⁻¹ saat n berada di kernel. Fakta ini menjadikan pencarian homomorfisme yang tepat sebagai cara paling efisien membuktikan normalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme grup, maka ker(φ) ⊴ G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang g ∈ G dan n ∈ ker(φ). Hitung φ(gng⁻¹) = φ(g)φ(n)φ(g)⁻¹ = φ(g) · e_K · φ(g)⁻¹ = e_K, sehingga gng⁻¹ ∈ ker(φ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Buktikan bahwa SL₂(ℝ) = {A ∈ GL₂(ℝ) : det(A) = 1} adalah subgrup normal dari GL₂(ℝ). Langkah 1: Definisikan φ : GL₂(ℝ) → ℝ* dengan φ(A) = det(A), yang merupakan homomorfisme karena det(AB) = det(A)det(B). Langkah 2: Identifikasi ker(φ) = {A ∈ GL₂(ℝ) : det(A) = 1} = SL₂(ℝ). Hasil akhir: Karena SL₂(ℝ) adalah kernel dari homomorfisme φ, maka SL₂(ℝ) ⊴ GL₂(ℝ). Verifikasi: Uji contoh matriks B = [[2, 1], [0, 3]] (det = 6) dan A = [[1, 1], [0, 1]] ∈ SL₂(ℝ); maka det(BAB⁻¹) = 6 · 1 · (1/6) = 1, sehingga BAB⁻¹ ∈ SL₂(ℝ). Latihan: Buktikan bahwa subgrup permutasi genap A_n normal di S_n menggunakan homomorfisme tanda σ ↦ sgn(σ) ke {−1, 1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan arah 'kernel ⇒ normal'; pembuktian arah balik 'normal ⇒ kernel proyeksi alami' dibahas pada Bab 8B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan konsep kernel dari Bab 3 dengan normalitas pada subbab A dan dipakai di seluruh teorema isomorfisme pada Bab 10–14. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>D. Subgrup indeks dua</h3></summary>

  <p><strong>Catatan:</strong> Setiap subgrup yang tepat setengah ukuran grup induknya (indeks 2) selalu normal, bahkan pada grup yang sangat non-abelian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap subgrup H ≤ G dengan [G : H] = 2 bersifat normal di G dan menerapkannya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <p>Jika indeks [G : H] = 2, maka G terpartisi menjadi tepat dua koset kiri (H dan G \ H) serta tepat dua koset kanan (H dan G \ H). Karena salah satu kosetnya sudah sama-sama H, koset komplemennya mau tidak mau harus identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H ≤ G dan [G : H] = 2, maka H ⊴ G (yaitu gH = Hg untuk semua g ∈ G).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi kasus untuk g ∈ G: jika g ∈ H maka gH = H = Hg; jika g ∉ H maka gH = G \ H dan Hg = G \ H karena partisi hanya menyisakan satu koset selain H, sehingga gH = Hg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau subgrup rotasi R = ⟨r⟩ = {e, r, r², r³} di dalam grup dihedral D₄ (berorde 8). Langkah 1: Hitung indeks [D₄ : R] = |D₄| / |R| = 8 / 4 = 2. Langkah 2: Koset kiri dari R hanyalah R dan sR = {s, sr, sr², sr³} = D₄ \ R, dan koset kanannya hanyalah R dan Rs = D₄ \ R. Hasil akhir: Karena [D₄ : R] = 2, maka R ⊴ D₄. Verifikasi: Cek konjugasi srs⁻¹ = r⁻¹ = r³ ∈ R. Latihan: Tunjukkan bahwa subgrup A₄ (berorde 12) adalah subgrup normal di S₄ (berorde 24) tanpa menghitung konjugasi satu per satu.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjamin normalitas untuk indeks 2; pada indeks 3 atau lebih, subgrup tidak otomatis normal (seperti H berorde 2 di S₃ yang berindeks 3 pada subbab A–B).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memanfaatkan kesamaan koset kiri-kanan dari subbab B dan menyiapkan pembahasan transitivitas pada subbab E. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.2.</p>

  </details>

  <details>
  <summary><h3>E. Normalitas tidak transitif</h3></summary>

  <p><strong>Catatan:</strong> Walaupun K normal di H dan H normal di G, K tidak otomatis normal di G; sifat normalitas tidak selalu menurun secara transitif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan contoh penyangkal terhadap transitivitas normalitas dan menjelaskan mengapa konjugasi dari luar H dapat mengeluarkan anggota K.</p>

  <h4>Poin bahasan</h4>
  <p>Banyak pembelajar mengira relasi ⊴ bersifat transitif seperti relasi subgrup ≤. Kenyataannya, normalitas K di H hanya melindungi K terhadap konjugasi oleh anggota H, bukan oleh anggota G di luar H.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika K ⊴ H dan H ⊴ G, maka K ≤ G, namun belum tentu K ⊴ G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari grup non-abelian berorde kecil (seperti D₄ atau A₄), pilih H ⊴ G berindeks 2, lalu pilih K ⊴ H yang juga berindeks 2 di H tetapi gagal diuji konjugasi oleh suatu g ∈ G \ H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau G = D₄ = ⟨r, s | r⁴ = s² = e, srs = r⁻¹⟩ (berorde 8), H = {e, r², s, r²s} (berorde 4), dan K = {e, s} (berorde 2). Langkah 1: [D₄ : H] = 8/4 = 2 sehingga H ⊴ D₄, dan [H : K] = 4/2 = 2 sehingga K ⊴ H. Langkah 2: Uji konjugasi s ∈ K oleh g = r ∈ D₄ \ H: rsr⁻¹ = rs r³ = r(r⁻³s) = r⁻²s = r²s ∉ K. Hasil akhir: K ⊴ H dan H ⊴ D₄, tetapi K tidak normal di D₄. Verifikasi: Cek langsung dalam H bahwa H ≅ ℤ₂ × ℤ₂ bersifat abelian sehingga setiap subgrup H pasti normal di H, namun di D₄ unsur s dan r²s saling berkonjugasi lewat r. Latihan: Periksa apakah subgrup ⟨(1 2)(3 4)⟩ dalam V₄ ⊴ A₄ normal di A₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyangkalan transitivitas normalitas. Syarat tambahan agar rantai subgrup normal dapat dibagi bertingkat dibahas pada Teorema Isomorfisme Ketiga di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 menggunakan hasil indeks 2 dari subbab D dan menyiapkan operasi himpunan pada subgrup normal di Bab 6. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9.</p>

  </details>

</details>
<details>
<summary><h2>Bab 6: Operasi himpunan pada subgrup normal</h2></summary>

<p><strong>Catatan:</strong> Operasi irisan dan hasil kali dua subgrup normal tetap menghasilkan subgrup normal, sedangkan untuk gabungan himpunan tidak selalu demikian.</p>

  <details>
  <summary><h3>A. Irisan subgrup normal</h3></summary>

  <p><strong>Catatan:</strong> Irisan dua subgrup normal bukan hanya kembali menjadi subgrup, tetapi juga langsung mewarisi sifat normalitas terhadap grup induknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa irisan sebarang koleksi subgrup normal dari G kembali merupakan subgrup normal dari G.</p>

  <h4>Poin bahasan</h4>
  <p>Jika suatu unsur x berada dalam irisan M ∩ N, maka setiap konjugat gxg⁻¹ tetap berada di M (karena M normal) dan di N (karena N normal), sehingga otomatis tetap berada di irisannya. Sifat ini berlaku baik untuk irisan dua subgrup maupun keluarga tak hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika M ⊴ G dan N ⊴ G, maka M ∩ N ⊴ G. Secara umum, jika {N_i} adalah keluarga subgrup normal di G, maka ⋂_i N_i ⊴ G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama, pastikan M ∩ N ≤ G karena irisan subgrup selalu subgrup. Kedua, ambil g ∈ G dan x ∈ M ∩ N, lalu verifikasi gxg⁻¹ ∈ M dan gxg⁻¹ ∈ N secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di dalam grup aditif ℤ, tinjau dua subgrup normal M = 6ℤ dan N = 10ℤ. Langkah 1: Hitung irisan M ∩ N = {x ∈ ℤ : 6 | x dan 10 | x} = lcm(6, 10)ℤ = 30ℤ. Langkah 2: Karena ℤ abelian, untuk sebarang g ∈ ℤ dan 30k ∈ 30ℤ berlaku g + 30k − g = 30k ∈ 30ℤ. Hasil akhir: 6ℤ ∩ 10ℤ = 30ℤ ⊴ ℤ. Verifikasi: Bilangan 60 merupakan kelipatan 6 (6·10) dan kelipatan 10 (10·6), serta habis dibagi 30 (30·2). Latihan: Di grup Q₈ = {±1, ±i, ±j, ±k}, hitung irisan ⟨i⟩ ∩ ⟨j⟩ dan periksa apakah irisan tersebut normal di Q₈.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada irisan subgrup normal di grup induk yang sama. Irisan H ∩ N ketika hanya N yang normal di G dibahas pada Teorema Isomorfisme Kedua di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas sifat irisan subgrup dari Buku 12 dengan syarat normalitas dari Bab 5 dan menjadi pembanding langsung bagi produk subgrup pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>B. Produk subgrup</h3></summary>

  <p><strong>Catatan:</strong> Hasil kali himpunan HK dari dua subgrup sebarang tidak selalu membentuk subgrup kecuali salah satunya menormalkan yang lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung himpunan produk HK, menghitung ukurannya memakai rumus |HK|, serta menguji apakah HK merupakan subgrup.</p>

  <h4>Poin bahasan</h4>
  <p>Berbeda dengan irisan, himpunan HK = {hk : h ∈ H, k ∈ K} belum tentu tertutup terhadap perkalian. Syarat cukup yang paling penting adalah HK = KH, yang otomatis terpenuhi apabila salah satu dari H atau K bersifat normal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H, K ≤ G, didefinisikan HK = {hk : h ∈ H, k ∈ K}. Jika H, K berhingga maka |HK| = |H|·|K| / |H ∩ K|, dan HK ≤ G jika dan hanya jika HK = KH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji HK ≤ G, periksa apakah kh ∈ HK untuk setiap k ∈ K dan h ∈ H. Jika N ⊴ G, maka setiap nh dapat ditulis ulang sebagai h(h⁻¹nh) = hn' ∈ HN sehingga HN = NH selalu subgrup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam S₃, ambil H = {(), (1 2)} dan K = {(), (1 3)}. Langkah 1: Hitung produk HK = {(), (1 3), (1 2), (1 2)(1 3)} = {(), (1 3), (1 2), (1 3 2)}. Langkah 2: Hitung ukuran memakai rumus: |H|·|K| / |H ∩ K| = 2·2 / 1 = 4. Hasil akhir: |HK| = 4 tidak membagi |S₃| = 6, sehingga HK bukan subgrup dari S₃. Verifikasi: Unsur (1 3 2) ∈ HK memiliki invers (1 2 3) ∉ HK, membuktikan kegagalan ketertutupan. Latihan: Dalam S₃, hitung produk H·A₃ untuk H = {(), (1 2)} dan A₃ = {(), (1 2 3), (1 3 2)}, lalu pastikan hasilnya merupakan subgrup.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pembentukan subgrup HK secara umum; pembuktian normalitas produk dua subgrup normal dibahas pada subbab C dan penerapannya pada Bab 13A.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjembatani subbab A dan pembuktian normalitas HK di subbab C, sekaligus menjadi landasan utama Bab 13. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9.</p>

  </details>

  <details>
  <summary><h3>C. Normalitas produk dua normal</h3></summary>

  <p><strong>Catatan:</strong> Apabila kedua faktor M dan N normal di G, maka produk MN tidak hanya menjadi subgrup, tetapi juga normal di G dan merupakan subgrup terkecil yang memuat keduanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa produk MN dari dua subgrup normal di G adalah subgrup normal di G.</p>

  <h4>Poin bahasan</h4>
  <p>Karena MN = NM dijamin oleh normalitas, MN membentuk subgrup. Selanjutnya, mengonjugasi hasil kali mn oleh unsur g ∈ G cukup dilakukan dengan menyisipkan g⁻¹g di tengah sehingga menghasilkan (gmg⁻¹)(gng⁻¹) ∈ MN.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika M ⊴ G dan N ⊴ G, maka MN ⊴ G, dan MN merupakan subgrup normal terkecil yang memuat M dan N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sebarang g ∈ G, m ∈ M, dan n ∈ N, tulis g(mn)g⁻¹ = (gmg⁻¹)(gng⁻¹), lalu gunakan gmg⁻¹ ∈ M dan gng⁻¹ ∈ N untuk menyimpulkan g(mn)g⁻¹ ∈ MN.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di dalam grup aditif ℤ, ambil M = 12ℤ dan N = 18ℤ yang keduanya normal di ℤ. Langkah 1: Himpunan jumlah M + N = {12a + 18b : a, b ∈ ℤ}. Langkah 2: Berdasarkan identitas Bézout, gcd(12, 18) = 6, sehingga setiap kelipatan 6 dapat ditulis sebagai 12a + 18b (misalnya 6 = 12(−1) + 18(1)). Hasil akhir: 12ℤ + 18ℤ = 6ℤ ⊴ ℤ. Verifikasi: Kedua faktor termuat di 6ℤ (12 = 6·2 dan 18 = 6·3), dan setiap konjugat x + 6k − x = 6k ∈ 6ℤ. Latihan: Dalam grup D₄ = ⟨r, s⟩, periksa M = ⟨r²⟩ ⊴ D₄ dan N = ⟨r², s⟩ ⊴ D₄, lalu tentukan MN.</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan kedua faktor normal di G agar MN normal di G; bila hanya satu yang normal (misal H ≤ G dan N ⊴ G), maka HN hanya dijamin sebagai subgrup (Bab 13A).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menyempurnakan subbab B dan menyiapkan pembahasan perilaku subgrup normal di bawah peta homomorfisme pada subbab D dan E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1–3.2; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>D. Citra subgrup normal</h3></summary>

  <p><strong>Catatan:</strong> Citra langsung dari subgrup normal hanya dijamin normal di dalam Im(φ), bukan di seluruh kodomain K jika peta tidak surjektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jika N ⊴ G dan φ : G → K surjektif, maka φ(N) ⊴ K, serta memberi contoh tandingan saat φ tidak surjektif.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk mengonjugasi φ(n) oleh sebarang unsur k ∈ K, kita perlu menulis k sebagai φ(g). Langkah ini hanya bisa dilakukan jika k berada di Im(φ); itulah sebabnya syarat surjektivitas mutlak diperlukan agar φ(N) normal di K.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme surjektif dan N ⊴ G, maka φ(N) ⊴ K. Untuk homomorfisme umum, berlaku φ(N) ⊴ Im(φ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan φ(N) ⊴ K saat φ surjektif: ambil k ∈ K dan n ∈ N, pilih g ∈ G dengan φ(g) = k, lalu hitung kφ(n)k⁻¹ = φ(gng⁻¹) ∈ φ(N).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau homomorfisme penyertaan tidak surjektif ι : ℤ₂ → S₃ yang memetakan 0 ↦ () dan 1 ↦ (1 2), dengan N = ℤ₂ ⊴ ℤ₂. Langkah 1: Citra dari N adalah ι(ℤ₂) = {(), (1 2)} ≤ S₃. Langkah 2: Konjugasikan (1 2) ∈ ι(ℤ₂) oleh unsur S₃ di luar Im(ι), yaitu (1 3): (1 3)(1 2)(1 3) = (2 3) ∉ ι(ℤ₂). Hasil akhir: ι(ℤ₂) normal di Im(ι) = {(), (1 2)}, tetapi tidak normal di kodomain penuh S₃. Verifikasi: Sebaliknya, pada proyeksi surjektif π : S₃ → S₃/A₃, setiap subgrup normal di S₃ dipetakan menjadi subgrup normal di grup hasil bagi. Latihan: Tunjukkan bahwa untuk φ : D₄ → D₄/⟨r²⟩ yang surjektif, citra subgrup normal ⟨r⟩ ⊴ D₄ normal di kodomainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengawetan normalitas arah maju. Arah tarik-balik (prapeta subgrup normal) dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperdalam Bab 2D tentang citra subgrup dengan syarat normalitas dan mengantar ke sifat simetris prapeta pada subbab E. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1.</p>

  </details>

  <details>
  <summary><h3>E. Prapeta subgrup normal</h3></summary>

  <p><strong>Catatan:</strong> Berbeda dengan citra langsung, prapeta dari subgrup normal di kodomain selalu normal di domain tanpa memerlukan syarat surjektivitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa φ⁻¹(M) ⊴ G untuk setiap M ⊴ K pada sebarang homomorfisme φ : G → K.</p>

  <h4>Poin bahasan</h4>
  <p>Saat mengonjugasi x ∈ φ⁻¹(M) oleh g ∈ G, kita cukup menerapkan φ pada gxg⁻¹. Karena φ(g) ∈ K dan φ(x) ∈ M serta M ⊴ K, maka φ(gxg⁻¹) = φ(g)φ(x)φ(g)⁻¹ otomatis masuk ke M tanpa perlu mencari prapeta dari unsur K.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme grup (tidak harus surjektif) dan M ⊴ K, maka φ⁻¹(M) ⊴ G dan ker(φ) ≤ φ⁻¹(M).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama buktikan φ⁻¹(M) ≤ G dengan uji subgrup. Kedua, ambil g ∈ G dan x ∈ φ⁻¹(M), hitung φ(gxg⁻¹) = φ(g)φ(x)φ(g)⁻¹ ∈ M karena M ⊴ K, sehingga gxg⁻¹ ∈ φ⁻¹(M).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau homomorfisme φ : GL₂(ℝ) → ℝ* dengan φ(A) = det(A), dan pilih subgrup normal M = {−1, 1} ⊴ ℝ*. Langkah 1: Tentukan prapeta φ⁻¹(M) = {A ∈ GL₂(ℝ) : det(A) = ±1}, yaitu grup matriks berdeterminan ±1 (sering disebut SL₂±(ℝ)). Langkah 2: Uji konjugasi dengan B = [[2, 0], [0, 3]] ∈ GL₂(ℝ) (det = 6) dan A = [[0, 1], [1, 0]] ∈ φ⁻¹(M) (det = −1): det(BAB⁻¹) = 6·(−1)·(1/6) = −1 ∈ M. Hasil akhir: φ⁻¹({−1, 1}) ⊴ GL₂(ℝ). Verifikasi: Ker(φ) = SL₂(ℝ) jelas termuat sebagai subgrup berindeks 2 di dalam φ⁻¹({−1, 1}). Latihan: Untuk homomorfisme φ : ℤ₁₂ → ℤ₆ dengan φ(x) = 2x mod 6, hitung prapeta φ⁻¹({0, 3}) dan pastikan ia subgrup normal di ℤ₁₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas tarik-balik satu subgrup normal; korespondensi bijektif lengkap antara seluruh subgrup di atas kernel dan subgrup di K dibahas pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dengan sifat penting prapeta yang memulihkan normalitas secara universal dan menjadi fondasi konstruksi grup hasil bagi pada Bab 7. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Mengapa grup hasil bagi membutuhkan normalitas</h2></summary>

<p><strong>Catatan:</strong> Perkalian koset dari wakil tidak pernah terdefinisi baik pada grup non-abelian kecuali subgrup pembaginya bersifat normal.</p>

  <details>
  <summary><h3>A. Wakil berbeda dalam satu kelas</h3></summary>

  <p><strong>Catatan:</strong> Setiap koset kiri gH memiliki |H| wakil berbeda, sehingga operasi antar-koset wajib menghasilkan kelas yang sama siapa pun wakil yang dipilih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan syarat keterdefinisian baik bagi perkalian koset kiri (aH)(bH) = (ab)H ketika a dan b diganti dengan wakil lain.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan operasi pada himpunan koset lewat wakilnya berisiko melanggar sifat fungsi jika hasilnya bergantung pada pemilihan wakil. Jika a' ∈ aH dan b' ∈ bH, maka kita menuntut agar a'b'H = abH.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi (aH)(bH) = (ab)H pada himpunan koset kiri G/H terdefinisi baik (well-defined) jika dan hanya jika untuk semua a, a', b, b' ∈ G dengan aH = a'H dan bH = b'H berlaku abH = a'b'H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis wakil lain sebagai a' = ah₁ dan b' = bh₂ dengan h₁, h₂ ∈ H, lalu hitung a'b' = ah₁bh₂ dan periksa apakah b⁻¹h₁b selalu berada di dalam H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada grup aditif ℤ dengan subgrup H = 4ℤ, uji keterdefinisian penjumlahan koset (a + 4ℤ) + (b + 4ℤ) = (a + b) + 4ℤ. Langkah 1: Ambil dua wakil berbeda untuk koset 1 + 4ℤ, yaitu a = 1 dan a' = 5, serta dua wakil untuk koset 2 + 4ℤ, yaitu b = 2 dan b' = −6. Langkah 2: Hitung a + b = 1 + 2 = 3 ∈ 3 + 4ℤ dan a' + b' = 5 + (−6) = −1. Karena 3 − (−1) = 4 ∈ 4ℤ, maka 3 + 4ℤ = −1 + 4ℤ. Hasil akhir: Penjumlahan koset pada ℤ/4ℤ bebas dari pemilihan wakil. Verifikasi: Secara aljabar, (a + 4k₁) + (b + 4k₂) = (a + b) + 4(k₁ + k₂) selalu berada dalam koset (a + b) + 4ℤ. Latihan: Pada ℤ dengan H = 6ℤ, uji wakil a = 2, a' = 14 dan b = 5, b' = −7 untuk memverifikasi (a + b) + 6ℤ = (a' + b') + 6ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengujian syarat keterdefinisian baik lewat wakil. Contoh konkret kegagalan pada grup non-abelian dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memulai konstruksi grup hasil bagi berdasarkan partisi koset Buku 12 dan normalitas Bab 5, lalu diuji kegagalannya pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan pada S₃</h3></summary>

  <p><strong>Catatan:</strong> Jika H tidak normal di G, menabrakkan dua koset lewat rumus wakilnya akan menghasilkan dua koset berbeda dari kelas masukan yang persis sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan secara eksplisit kegagalan perkalian koset kiri pada subgrup tak normal H = {(), (1 2)} di S₃.</p>

  <h4>Poin bahasan</h4>
  <p>Kegagalan keterdefinisian baik bukan sekadar hal teknis, melainkan berarti perkalian koset tersebut bahkan bukan operasi biner yang sah. Contoh paling jernih muncul di S₃ dengan membagi oleh subgrup berorde 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H = {(), (1 2)} ≤ S₃ yang tidak normal, rumus calon (σH)(τH) = (στ)H gagal karena terdapat σ' ∈ σH dan τ' ∈ τH dengan σ'τ'H ≠ στH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar ketiga koset kiri H di S₃: H, (1 3)H, dan (2 3)H. Pilih dua wakil dari koset (1 3)H dan dua wakil dari (2 3)H, lalu kalikan kedua pasang tersebut dan bandingkan koset hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di S₃, ambil H = {(), (1 2)}, sehingga koset kirinya adalah C₁ = H = {(), (1 2)}, C₂ = (1 3)H = {(1 3), (1 2 3)}, dan C₃ = (2 3)H = {(2 3), (1 3 2)}. Langkah 1: Untuk menghitung C₂ · C₃, pilih wakil pertama σ = (1 3) ∈ C₂ dan τ = (2 3) ∈ C₃; hasil kalinya στ = (1 3)(2 3) = (1 3 2) ∈ C₃. Langkah 2: Pilih wakil kedua dari koset yang sama, σ' = (1 2 3) ∈ C₂ dan τ' = (1 3 2) ∈ C₃; hasil kalinya σ'τ' = (1 2 3)(1 3 2) = () ∈ C₁. Hasil akhir: Karena C₃ ≠ C₁, produk C₂ · C₃ menghasilkan dua koset bertentangan bergantung wakilnya. Verifikasi: Coba juga σ' = (1 2 3) ∈ C₂ dan τ = (2 3) ∈ C₃: diperoleh (1 2 3)(2 3) = (1 2) ∈ C₁ ≠ C₃. Latihan: Tunjukkan kegagalan serupa untuk koset kanan H(1 3) dan H(2 3) pada H = {(), (1 2)} di S₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus membuktikan kegagalan operasi koset untuk subgrup tak normal. Bagaimana normalitas memperbaiki masalah ini dibuktikan pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperlihatkan urgensi normalitas setelah subbab A dan memotivasi pembuktian konstruktif pada subbab C. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>C. Normalitas memperbaiki produk</h3></summary>

  <p><strong>Catatan:</strong> Syarat N ⊴ G ternyata bukan hanya cukup, tetapi juga perlu agar perkalian koset (aN)(bN) = (ab)N terdefinisi baik sebagai operasi biner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa (aN)(bN) = (ab)N terdefinisi baik jika dan hanya jika N ⊴ G, serta memakainya dalam perhitungan perkalian koset.</p>

  <h4>Poin bahasan</h4>
  <p>Ketika N normal, himpunan produk dua koset (aN)(bN) sebagai perkalian himpunan tepat sama dengan koset tunggal abN. Hal ini karena N dapat digeser melewati b melalui kesamaan Nb = bN.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan koset kiri G/N, aturan (aN)(bN) = (ab)N terdefinisi baik jika dan hanya jika N ⊴ G. Dalam hal ini, perkalian himpunan {xy : x ∈ aN, y ∈ bN} tepat sama dengan abN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah cukup: misalkan a' = an₁ dan b' = bn₂ dengan n₁, n₂ ∈ N; tulis a'b' = an₁bn₂ = ab(b⁻¹n₁b)n₂. Karena N ⊴ G, b⁻¹n₁b ∈ N sehingga (b⁻¹n₁b)n₂ ∈ N, akibatnya a'b'N = abN. Arah perlu: jika terdefinisi baik, untuk g ∈ G dan n ∈ N, ambil wakil a = g, a' = gn dan b = g⁻¹, b' = g⁻¹ sehingga (gn)g⁻¹N = gg⁻¹N = N, berakibat gng⁻¹ ∈ N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau N = A₃ = {(), (1 2 3), (1 3 2)} ⊴ S₃ dengan dua koset yaitu N dan C = (1 2)N = {(1 2), (1 3), (2 3)}. Langkah 1: Hitung C · C dengan wakil pertama σ = (1 2) dan τ = (1 2): στ = () ∈ N. Langkah 2: Uji wakil berbeda σ' = (1 3) ∈ C dan τ' = (2 3) ∈ C: σ'τ' = (1 3)(2 3) = (1 3 2) ∈ N. Hasil akhir: Seluruh pilihan wakil menghasilkan koset N, sehingga tabel Cayley S₃/A₃ terdefinisi sempurna dengan C · C = N. Verifikasi: Coba σ' = (2 3) ∈ C dan τ = (1 2) ∈ C; diperoleh (2 3)(1 2) = (1 2 3) ∈ N. Latihan: Pada D₄ dengan subgrup normal N = ⟨r²⟩ = {e, r²}, hitung produk koset (rN)(sN) dengan dua pasang wakil berbeda untuk memastikan hasilnya tetap rsN.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjamin keterdefinisian operasi biner pada G/N; verifikasi ketiga aksioma grup (asosiatif, identitas, invers) dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjawab kegagalan subbab B secara tuntas dan membuka pembuktian lengkap aksioma grup hasil bagi pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9.</p>

  </details>

  <details>
  <summary><h3>D. Aksioma pada grup hasil bagi</h3></summary>

  <p><strong>Catatan:</strong> Setelah perkalian koset terdefinisi baik, himpunan G/N otomatis mewarisi asosiatif, identitas N, dan invers a⁻¹N langsung dari grup induknya G.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa (G/N, ·) memenuhi seluruh aksioma grup apabila N ⊴ G dan menentukan invers setiap koset.</p>

  <h4>Poin bahasan</h4>
  <p>Sebuah operasi biner yang terdefinisi baik belum tentu membentuk grup sampai sifat asosiatif, identitas, dan invers diverifikasi. Pada G/N, ketiganya diturunkan langsung dari wakil di G tanpa perhitungan rumit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika N ⊴ G, himpunan G/N = {gN : g ∈ G} dengan operasi (aN)(bN) = (ab)N adalah grup, disebut grup hasil bagi (quotient group) dengan identitas e_G N = N dan invers (aN)⁻¹ = a⁻¹N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi berturut-turut: (1) asosiatif: ((aN)(bN))(cN) = ((ab)c)N = (a(bc))N = (aN)((bN)(cN)); (2) identitas: (aN)(eN) = (ae)N = aN; (3) invers: (aN)(a⁻¹N) = (aa⁻¹)N = eN = N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau grup hasil bagi D₄ / ⟨r²⟩, dengan N = {e, r²} ⊴ D₄. Keempat kosetnya adalah N, rN = {r, r³}, sN = {s, r²s}, dan rsN = {rs, r³s}. Langkah 1: Identitas grup hasil bagi adalah N, dan cek (rN)(rN) = r²N = N, (sN)(sN) = s²N = N, serta (rsN)(rsN) = (rs)(rs)N = eN = N. Langkah 2: Cek komutativitas: (rN)(sN) = rsN dan (sN)(rN) = srN = r³sN = r²(rs)N = rsN karena r² ∈ N. Hasil akhir: D₄/⟨r²⟩ memenuhi seluruh aksioma grup dengan setiap unsur bukan identitas berorde 2 (isomorfik dengan V₄ = ℤ₂ × ℤ₂). Verifikasi: Cek asosiatif ((rN)(sN))(rsN) = (rsN)(rsN) = N, dan (rN)((sN)(rsN)) = (rN)(srsN) = (rN)(r⁻¹N) = N. Latihan: Susun daftar koset dan tentukan invers masing-masing unsur dalam grup hasil bagi Q₈ / {1, −1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas aksioma grup hasil bagi dalam notasi multiplikatif. Penulisan khusus grup hasil bagi dalam notasi aditif dirinci pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi subbab C sehingga G/N sah sebagai grup baru dan menyiapkan notasi aditif di subbab E serta proyeksi alami di Bab 8. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9.</p>

  </details>

  <details>
  <summary><h3>E. Notasi aditif grup hasil bagi</h3></summary>

  <p><strong>Catatan:</strong> Pada grup abelian yang ditulis secara aditif, koset ditulis sebagai a + N dan operasi kosetnya berupa penjumlahan (a + N) + (b + N) = (a + b) + N.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan dan menghitung operasi, identitas, serta invers pada grup hasil bagi yang ditulis dalam notasi aditif.</p>

  <h4>Poin bahasan</h4>
  <p>Kekeliruan membaca tanda + pada a + N sebagai perkalian atau mencampur notasi multiplikatif aN dengan aditif sering terjadi pada grup seperti ℤ/nℤ atau ℝ/ℤ. Pada notasi aditif, unsur identitasnya adalah 0 + N = N dan invers dari a + N adalah (−a) + N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk grup aditif (G, +) dan subgrup N ≤ G (otomatis normal jika G abelian), koset ditulis a + N = {a + n : n ∈ N}, operasi grup hasil bagi adalah (a + N) + (b + N) = (a + b) + N, identitasnya N, dan inversnya −(a + N) = (−a) + N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyederhanakan ekspresi k·(a + N) di grup hasil bagi aditif, hitung ka di G lalu reduksi hasilnya modulo anggota N agar mendapatkan wakil kanonik paling sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung jumlah dan invers dalam grup hasil bagi (ℤ₁₂, +) / ⟨4⟩, dengan N = ⟨4⟩ = {0, 4, 8}. Langkah 1: Tentukan koset-koset berbeda: 0 + N = {0, 4, 8}, 1 + N = {1, 5, 9}, 2 + N = {2, 6, 10}, 3 + N = {3, 7, 11}. Langkah 2: Hitung (3 + N) + (2 + N) = (3 + 2) + N = 5 + N = 1 + N (karena 5 − 1 = 4 ∈ N), dan invers dari (3 + N) adalah (−3) + N = 9 + N = 1 + N. Hasil akhir: Dalam ℤ₁₂/⟨4⟩, berlaku (3 + N) + (2 + N) = 1 + N dan −(3 + N) = 1 + N. Verifikasi: Cek (3 + N) + (1 + N) = 4 + N = 0 + N = N. Latihan: Dalam grup hasil bagi (ℝ, +)/ℤ (grup lingkaran aditif), hitung (0,7 + ℤ) + (0,6 + ℤ) dan tentukan invers dari 0,35 + ℤ dengan wakil di selang [0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus membahas konvensi penulisan dan hitung pada grup hasil bagi aditif; sifat proyeksi alami dan ukuran grup hasil bagi dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dengan melengkapi bentuk aditif dari subbab D dan menyiapkan aplikasi proyeksi alami pada Bab 8. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Proyeksi alami dan ukuran hasil bagi</h2></summary>

<p><strong>Catatan:</strong> Setiap subgrup normal N menginduksi peta surjektif kanonik π : G → G/N yang kernelnya tepat N, dan ukuran hasil baginya sama dengan indeks [G : N].</p>

  <details>
  <summary><h3>A. Proyeksi alami</h3></summary>

  <p><strong>Catatan:</strong> Proyeksi kanonik memetakan setiap unsur grup ke koset yang memuatnya dan selalu menjadi homomorfisme surjektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan peta proyeksi alami π : G → G/N, membuktikan sifat homomorfisme serta surjektivitasnya, dan menghitung citra unsur tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Begitu G/N sah sebagai grup, pemetaan yang mengirim setiap g ∈ G ke kosetnya gN menjadi jembatan utama antara grup induk dan grup hasil bagi. Sifat surjektivitasnya langsung dijamin karena setiap koset gN berasal dari sedikitnya g itu sendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk N ⊴ G, proyeksi alami (peta kuosien kanonik) π : G → G/N didefinisikan oleh π(g) = gN untuk semua g ∈ G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi homomorfisme lewat π(ab) = (ab)N = (aN)(bN) = π(a)π(b), dan verifikasi surjektivitas karena setiap unsur di G/N berbentuk gN = π(g).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau proyeksi alami π : ℤ → ℤ/7ℤ dengan π(x) = x + 7ℤ. Langkah 1: Hitung π(−10) = −10 + 7ℤ = 4 + 7ℤ (karena −10 + 14 = 4). Langkah 2: Uji sifat homomorfisme pada x = 15 dan y = 11: π(15 + 11) = π(26) = 26 + 7ℤ = 5 + 7ℤ, sedangkan π(15) + π(11) = (1 + 7ℤ) + (4 + 7ℤ) = 5 + 7ℤ. Hasil akhir: π adalah epimorfisme dari ℤ ke ℤ/7ℤ. Verifikasi: Setiap kelas sisa k + 7ℤ dengan k ∈ {0, 1, …, 6} dicapai oleh π(k). Latihan: Untuk proyeksi alami π : S₄ → S₄/V₄ dengan V₄ = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)}, hitung π((1 2 3)) dan π((1 2)(3 4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konstruksi dan sifat peta π; penentuan kernel π dan implikasinya bagi subgrup normal dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memanfaatkan struktur grup G/N dari Bab 7 dan langsung menjadi kunci pembuktian arah balik 'normal ⇒ kernel' pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>B. Kernel proyeksi</h3></summary>

  <p><strong>Catatan:</strong> Kernel proyeksi alami π : G → G/N tepat sama dengan N, sehingga membuktikan bahwa setiap subgrup normal memang merupakan kernel suatu homomorfisme.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ker(π) = N dan menyimpulkan ekuivalensi utuh antara subgrup normal dan kernel homomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>Pada Bab 5C kita telah melihat bahwa setiap kernel bersifat normal. Dengan proyeksi alami π : G → G/N, arah sebaliknya tertutup sempurna: setiap subgrup normal N adalah kernel dari π itu sendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proyeksi alami π : G → G/N dengan N ⊴ G, berlaku ker(π) = N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis g ∈ ker(π) ⇔ π(g) = e_(G/N) ⇔ gN = N ⇔ g ∈ N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau grup D₃ = ⟨r, s | r³ = s² = e, srs = r⁻¹⟩ dengan subgrup normal R = ⟨r⟩ = {e, r, r²} dan proyeksi alami π : D₃ → D₃/R. Langkah 1: Identitas D₃/R adalah koset R. Langkah 2: Uji setiap unsur D₃: π(e) = π(r) = π(r²) = R, sedangkan π(s) = π(sr) = π(sr²) = sR ≠ R. Hasil akhir: ker(π) = {e, r, r²} = R. Verifikasi: Tidak ada unsur di sR yang termasuk dalam R karena [D₃ : R] = 2 mempartisi D₃ menjadi tepat dua koset saling lepas. Latihan: Diberikan subgrup normal N = ⟨6⟩ di ℤ₁₈, tuliskan proyeksi alami π : ℤ₁₈ → ℤ₁₈/N dan verifikasi secara eksplisit bahwa ker(π) = {0, 6, 12}.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kernel proyeksi alami; hubungan ukuran antara G, N, dan G/N dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Bab 5C sekaligus subbab A dan digunakan secara langsung dalam Teorema Isomorfisme Pertama pada Bab 10. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1.</p>

  </details>

  <details>
  <summary><h3>C. Ukuran grup hasil bagi berhingga</h3></summary>

  <p><strong>Catatan:</strong> Banyaknya unsur dalam grup hasil bagi G/N adalah banyaknya koset N di G, yaitu |G| / |N| bila G berhingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung orde |G/N| dan membedakan ukuran grup hasil bagi dari ukuran subgrup normal pembaginya.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap koset dari N berukuran |N| dan mempartisi G secara merata. Oleh karena itu, grup hasil bagi G/N memiliki orde sama dengan indeks [G : N], bukan |N|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G grup berhingga dan N ⊴ G, maka |G/N| = [G : N] = |G| / |N|. Jika G tak berhingga namun indeksnya berhingga, tetap berlaku |G/N| = [G : N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |G| dan |N| terlebih dahulu, lalu bagi |G| dengan |N| untuk memperoleh banyaknya unsur di G/N; jika G tak berhingga seperti ℤ/nℤ, tentukan jumlah kelas sisa yang berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung orde dari tiga grup hasil bagi berikut: (1) S₄ / V₄ dengan |S₄| = 24 dan |V₄| = 4; (2) (ℤ₁₈ × ℤ₆) / ⟨(6, 2)⟩; (3) ℤ / 9ℤ. Langkah 1: |S₄/V₄| = 24 / 4 = 6. Untuk (2), |ℤ₁₈ × ℤ₆| = 108, sedangkan unsur (6, 2) berorde lcm(18/gcd(6,18), 6/gcd(2,6)) = lcm(3, 3) = 3, sehingga |(ℤ₁₈ × ℤ₆)/⟨(6, 2)⟩| = 108 / 3 = 36. Langkah 2: Untuk (3), meski |ℤ| dan |9ℤ| tak berhingga, indeks [ℤ : 9ℤ] = 9 karena kelas sisanya adalah 0+9ℤ s.d. 8+9ℤ. Hasil akhir: Orde ketiga grup hasil bagi berturut-turut adalah 6, 36, dan 9. Verifikasi: Pada (2), kelipatan (6, 2) adalah (0,0), (6,2), (12,4) yang tepat berjumlah 3 unsur, dan 108/3 = 36. Latihan: Tentukan orde grup hasil bagi (ℤ₂₄ × ℤ₁₀) / ⟨(8, 5)⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penghitungan kardinalitas grup hasil bagi; kasus ekstrem ketika hasil baginya trivial atau isomorfik dengan G dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mengaitkan Teorema Lagrange dari Buku 12 dengan hasil bagi di Bab 8A–B dan menyiapkan analisis orde unsur hasil bagi di subbab E. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>D. Hasil bagi trivial</h3></summary>

  <p><strong>Catatan:</strong> Membagi grup oleh dirinya sendiri meruntuhkan seluruh struktur menjadi grup berorde satu, sedangkan membagi oleh subgrup trivial mempertahankan grup asalnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis dua kasus batas grup hasil bagi yaitu G/G dan G/{e} serta menjelaskan arti strukturalnya.</p>

  <h4>Poin bahasan</h4>
  <p>Kedua ujung ekstrem subgrup normal selalu ada pada setiap grup: {e} dan G sendiri. Pada G/G, semua unsur dilebur ke satu koset tunggal sehingga tidak ada informasi tersisa; pada G/{e}, tidak ada unsur yang dilebur sehingga G/{e} identik dengan G secara struktural.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap grup G: (1) G/G = {G} berorde 1 (grup trivial); (2) G/{e} = {{g} : g ∈ G} ≅ G melalui isomorfisme g ↦ {g}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada G/G, periksa bahwa setiap g ∈ G memenuhi gG = G sehingga hanya ada satu koset. Pada G/{e}, periksa bahwa π(g) = {g} memiliki kernel {e} sehingga bersifat bijektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau grup S₃ (berorde 6). Langkah 1: Jika dibagi oleh N₁ = S₃, maka hanya ada |S₃|/|S₃| = 6/6 = 1 koset yaitu S₃ itu sendiri, sehingga S₃/S₃ ≅ {e}. Langkah 2: Jika dibagi oleh N₂ = {()}, maka setiap koset berbentuk σ{()} = {σ}, sehingga ada 6/1 = 6 koset tunggal dan peta σ ↦ {σ} bersifat homomorfisme bijektif. Hasil akhir: S₃/S₃ berorde 1 dan S₃/{()} ≅ S₃. Verifikasi: Pada S₃/{()}, hasil kali {(1 2)}{(2 3)} = {(1 2)(2 3)} = {(1 2 3)} persis menyalin tabel perkalian S₃. Latihan: Tentukan orde dan struktur isomorfik dari ℤ₈ / 8ℤ dan ℤ₈ / {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus membahas dua batas ekstrem N = G dan N = {e}; orde unsur dalam hasil bagi nontrivial dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi pemahaman ukuran hasil bagi pada subbab C dan menjadi kasus batas yang berguna saat memeriksa ker(φ) = G atau ker(φ) = {e} di Bab 10. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9.</p>

  </details>

  <details>
  <summary><h3>E. Orde unsur hasil bagi</h3></summary>

  <p><strong>Catatan:</strong> Orde koset gN dalam G/N adalah bilangan bulat positif terkecil k sehingga gᵏ masuk ke dalam N, bukan sehingga gᵏ = e.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung orde unsur gN di grup hasil bagi G/N dan membuktikan bahwa ord(gN) selalu membagi ord(g).</p>

  <h4>Poin bahasan</h4>
  <p>Kesalahan paling sering saat bekerja di G/N adalah mencari pangkat terkecil k dengan gᵏ = e. Karena identitas di G/N adalah seluruh himpunan N, syarat (gN)ᵏ = N setara dengan gᵏ ∈ N, sehingga orde koset bisa jauh lebih kecil daripada orde g di G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk N ⊴ G dan g ∈ G, orde koset gN di G/N adalah bilangan bulat positif terkecil k sehingga gᵏ ∈ N (atau dalam notasi aditif, kg ∈ N). Jika ord(g) berhingga, maka ord(gN) membagi ord(g).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berturut-turut g¹, g², g³, … (atau g, 2g, 3g, … pada grup aditif) lalu periksa pada langkah ke berapa hasilnya pertama kali mendarat di dalam subgrup N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan orde koset 2 + N dalam grup hasil bagi ℤ₁₂ / N, dengan N = ⟨4⟩ = {0, 4, 8}. Langkah 1: Hitung kelipatan 2 di ℤ₁₂ dan periksa keanggotaannya di N: 1·2 = 2 ∉ N, tetapi 2·2 = 4 ∈ N. Langkah 2: Karena 2 adalah bilangan positif terkecil dengan 2·2 ∈ N, maka ord(2 + N) = 2 di ℤ₁₂/N, padahal ord(2) = 6 di ℤ₁₂. Hasil akhir: ord(2 + N) = 2 (dan 2 membagi 6). Verifikasi: Cek juga untuk unsur 1 + N: 1 ∉ N, 2 ∉ N, 3 ∉ N, 4 ∈ N, sehingga ord(1 + N) = 4, sementara ord(1) = 12 di ℤ₁₂ (4 membagi 12). Latihan: Tentukan orde koset (1 2 3)V₄ dan (1 2)V₄ dalam grup hasil bagi S₄ / V₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas orde unsur dalam grup hasil bagi; penggunaan profil orde unsur untuk membedakan dua grup yang tidak isomorfik dibahas pada Bab 9C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan langsung menjadi alat utama saat menguji sifat invarian orde unsur antar-grup isomorfik pada Bab 9. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Isomorfisme dan sifat invarian</h2></summary>

<p><strong>Catatan:</strong> Dua grup yang isomorfik memiliki struktur aljabar identik hingga ke penggantian label unsurnya, sehingga seluruh sifat struktural wajib sama persis.</p>

  <details>
  <summary><h3>A. Definisi isomorfisme</h3></summary>

  <p><strong>Catatan:</strong> Isomorfisme adalah homomorfisme yang sekaligus bijektif, menggabungkan pelestarian operasi dengan korespondensi satu-satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa suatu pemetaan antara dua grup adalah isomorfisme melalui empat langkah uji: terdefinisi baik, homomorfisme, injektif, dan surjektif.</p>

  <h4>Poin bahasan</h4>
  <p>Menguji isomorfisme tidak cukup hanya dengan membuat tabel korespondensi satu-satu seperti pada Bab 1E. Pemetaan tersebut harus menghormati operasi grup, dan pada grup berhingga atau tak berhingga pembuktian injektivitas paling efisien dilakukan dengan menunjukkan ker(φ) = {e}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Homomorfisme φ : G → K disebut isomorfisme apabila φ bersifat bijektif (injektif dan surjektif). Jika ada isomorfisme dari G ke K, keduanya disebut isomorfik dan ditulis G ≅ K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun pembuktian berurutan: (1) pastikan φ fungsi terdefinisi baik; (2) buktikan φ(ab) = φ(a)φ(b); (3) buktikan injektif lewat ker(φ) = {e_G}; (4) buktikan surjektif dengan mencari prapeta untuk setiap y ∈ K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Buktikan bahwa grup aditif (ℝ, +) isomorfik dengan grup perkalian bilangan real positif (ℝ⁺, ·) lewat φ(x) = eˣ. Langkah 1: Homomorfisme: φ(x + y) = e^(x+y) = eˣ · eʸ = φ(x)φ(y). Langkah 2: Injektif: ker(φ) = {x ∈ ℝ : eˣ = 1} = {0}, sehingga φ injektif. Surjektif: untuk setiap y ∈ ℝ⁺, pilih x = ln(y) ∈ ℝ sehingga φ(ln y) = e^(ln y) = y. Hasil akhir: (ℝ, +) ≅ (ℝ⁺, ·). Verifikasi: Ambil x = ln(2) dan y = ln(3); φ(ln 2 + ln 3) = e^(ln 6) = 6 = 2 · 3 = φ(ln 2)φ(ln 3). Latihan: Buktikan bahwa pemetaan ψ : (ℤ₆, +) → (ℤ₂ × ℤ₃, +) dengan ψ(x) = (x mod 2, x mod 3) adalah isomorfisme grup.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembuktian langsung isomorfisme dari rumus eksplisit; konstruksi isomorfisme lewat grup hasil bagi dibahas pada Bab 10–14.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memadukan persamaan homomorfisme Bab 1 dan uji kernel Bab 3C, lalu mendasari sifat invers isomorfisme pada subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §9.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 6.</p>

  </details>

  <details>
  <summary><h3>B. Invers suatu isomorfisme</h3></summary>

  <p><strong>Catatan:</strong> Fungsi invers dari suatu isomorfisme grup otomatis menjadi homomorfisme juga, sehingga hubungan isomorfik bersifat dua arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jika φ : G → K isomorfisme, maka fungsi invers himpunannya φ⁻¹ : K → G juga merupakan isomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>Pada struktur lain seperti ruang topologi, peta kontinu bijektif belum tentu memiliki invers kontinu. Namun dalam teori grup, syarat pelestarian operasi begitu kuat sehingga invers fungsi dari sebuah isomorfisme otomatis melestarikan operasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah isomorfisme grup, maka pemetaan invers φ⁻¹ : K → G juga merupakan isomorfisme grup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang y₁, y₂ ∈ K. Karena φ bijektif, ada x₁ = φ⁻¹(y₁) dan x₂ = φ⁻¹(y₂) sehingga φ(x₁x₂) = φ(x₁)φ(x₂) = y₁y₂. Terapkan φ⁻¹ pada kedua ruas untuk memperoleh φ⁻¹(y₁y₂) = x₁x₂ = φ⁻¹(y₁)φ⁻¹(y₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau isomorfisme φ : (ℝ, +) → (ℝ⁺, ·) dengan φ(x) = 10ˣ, yang fungsi inversnya adalah φ⁻¹(y) = log₁₀(y). Langkah 1: Ambil y₁ = 100 dan y₂ = 1000 di ℝ⁺. Langkah 2: Hitung φ⁻¹(100 · 1000) = log₁₀(100000) = 5, dan bandingkan dengan φ⁻¹(100) + φ⁻¹(1000) = 2 + 3 = 5. Hasil akhir: φ⁻¹ adalah homomorfisme bijektif dari (ℝ⁺, ·) ke (ℝ, +). Verifikasi: Komposisi φ(φ⁻¹(y)) = 10^(log₁₀ y) = y dan φ⁻¹(φ(x)) = log₁₀(10ˣ) = x berlaku untuk semua y &gt; 0 dan x ∈ ℝ. Latihan: Tentukan rumus invers φ⁻¹ dari isomorfisme φ : ℤ → 3ℤ, φ(n) = 3n, dan buktikan φ⁻¹ juga isomorfisme.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas sifat invers bagi isomorfisme bijektif; untuk homomorfisme umum yang tidak bijektif, φ⁻¹ hanya berupa prapeta himpunan (Bab 2E).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi subbab A dan diperlukan untuk membuktikan sifat simetris relasi isomorfik pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.6; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 6.</p>

  </details>

  <details>
  <summary><h3>C. Orde unsur bersifat invarian</h3></summary>

  <p><strong>Catatan:</strong> Isomorfisme mempertahankan orde setiap unsur secara persis, sehingga perbedaan jumlah unsur berorde tertentu langsung membuktikan dua grup tidak isomorfik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa ord(φ(g)) = ord(g) untuk setiap isomorfisme φ dan memakainya untuk menyangkal isomorfisme antar-grup berorde sama.</p>

  <h4>Poin bahasan</h4>
  <p>Pada homomorfisme umum, ord(φ(g)) hanya dijamin membagi ord(g) karena unsur bisa runtuh ke identitas. Pada isomorfisme yang injektif, gᵏ = e_G jika dan hanya jika (φ(g))ᵏ = e_K, sehingga profil orde unsur kedua grup harus identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah isomorfisme grup, maka untuk setiap g ∈ G berlaku ord(φ(g)) = ord(g). Akibatnya, untuk setiap k ≥ 1, banyaknya unsur berorde k di G sama dengan di K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis φ(gᵏ) = (φ(g))ᵏ = e_K ⇔ gᵏ ∈ ker(φ) = {e_G} ⇔ gᵏ = e_G. Karena syarat pangkatnya identik, bilangan positif terkecilnya pun sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selidiki apakah grup aditif ℤ₈ isomorfik dengan grup perkalian unit U(16) = {1, 3, 5, 7, 9, 11, 13, 15} (mod 16), yang sama-sama berorde 8. Langkah 1: Di ℤ₈, unsur 1 memiliki orde 8 (1 + 1 + … + 1 delapan kali baru menjadi 0). Langkah 2: Di U(16), hitung pangkat ke-4 setiap unsur: 3⁴ = 81 ≡ 1, 5⁴ = 625 ≡ 1, 7² = 49 ≡ 1, 9² = 81 ≡ 1, 11² ≡ 121 ≡ 9 → 11⁴ ≡ 1, 13⁴ ≡ (−3)⁴ ≡ 1, 15² ≡ 1 (mod 16). Tidak ada satu pun unsur di U(16) berorde 8. Hasil akhir: ℤ₈ ≇ U(16) karena invarian orde unsur tidak cocok. Verifikasi: Selain itu, U(16) memiliki lebih dari satu unsur berorde 2 (yaitu 7, 9, 15), sedangkan ℤ₈ hanya punya satu unsur berorde 2 (yaitu 4). Latihan: Bandingkan jumlah unsur berorde 2 di grup ℤ₄ × ℤ₂ dan grup quaternion Q₈ (keduanya berorde 8) untuk membuktikan keduanya tidak isomorfik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyangkalan isomorfisme memakai orde unsur; invarian komutativitas dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperketat sifat pangkat Bab 1D dengan injektivitas dan menjadi alat uji negatif tercepat sebelum membahas subbab D. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 6; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §9.1.</p>

  </details>

  <details>
  <summary><h3>D. Komutativitas bersifat invarian</h3></summary>

  <p><strong>Catatan:</strong> Grup abelian tidak pernah isomorfik dengan grup non-abelian, dan sifat kesikikan juga ikut dipertahankan oleh isomorfisme.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa sifat abelian maupun non-abelian tetap terjaga di bawah isomorfisme dan memakainya sebagai pemisah struktur.</p>

  <h4>Poin bahasan</h4>
  <p>Karena persamaan ab = ba di domain langsung diterjemahkan menjadi φ(a)φ(b) = φ(b)φ(a) di kodomain (dan sebaliknya melalui φ⁻¹), dua grup yang satu komutatif dan yang lain tidak komutatif mustahil isomorfik meski berorde sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah isomorfisme grup, maka G abelian jika dan hanya jika K abelian. Demikian pula G siklik jika dan hanya jika K siklik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika G abelian, ambil y₁, y₂ ∈ K, tulis y₁ = φ(x₁) dan y₂ = φ(x₂), lalu hitung y₁y₂ = φ(x₁x₂) = φ(x₂x₁) = y₂y₁. Sebaliknya, gunakan φ⁻¹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan grup ℤ₆ dan grup simetri S₃ yang keduanya berorde 6. Langkah 1: Di ℤ₆, setiap a, b ∈ ℤ₆ memenuhi a + b ≡ b + a (mod 6), sehingga ℤ₆ abelian. Langkah 2: Di S₃, ambil (1 2) dan (1 3); (1 2)(1 3) = (1 3 2), sedangkan (1 3)(1 2) = (1 2 3) ≠ (1 3 2), sehingga S₃ non-abelian. Hasil akhir: ℤ₆ ≇ S₃ karena sifat abelian adalah invarian isomorfisme. Verifikasi: Hal yang sama memisahkan ℤ₁₀ dari D₅ (orde 10) serta ℤ₂ × ℤ₄ dari D₄ (orde 8). Latihan: Buktikan bahwa grup perkalian (ℚ*, ·) tidak isomorfik dengan grup matriks GL₂(ℚ) menggunakan invarian komutativitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas invarian abelian dan siklik; daftar lengkap semua kelas isomorfik grup abelian berhingga dibahas di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi daftar invarian setelah subbab C dan mengantar ke sifat relasi ekuivalensi isomorfisme pada subbab E. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §9.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Relasi isomorfik</h3></summary>

  <p><strong>Catatan:</strong> Relasi 'isomorfik dengan' (≅) memenuhi sifat refleksif, simetris, dan transitif sehingga mempartisi seluruh grup ke dalam kelas-kelas struktur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa relasi isomorfisme adalah relasi ekuivalensi pada kelas grup dan merangkai komposisi isomorfisme antar-grup.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam aljabar, dua grup dalam satu kelas ekuivalensi dianggap 'sama' secara struktural. Sifat refleksif dijamin oleh peta identitas, simetris oleh peta invers (subbab B), dan transitif oleh komposisi dua isomorfisme.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi G ≅ K pada himpunan grup bersifat: (1) refleksif: G ≅ G; (2) simetris: G ≅ K ⇒ K ≅ G; (3) transitif: G ≅ K dan K ≅ H ⇒ G ≅ H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan tiga sifat berturut-turut memakai: (1) id_G(g) = g; (2) invers φ⁻¹ dari subbab B; (3) komposisi ψ ∘ φ dengan verifikasi bijeksi dan Bab 1F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tunjukkan bahwa grup faktor ℤ₁₂/⟨4⟩ isomorfik dengan grup rotasi persegi R₄ = ⟨r⟩ ≤ D₄ melalui rantai transitif ke ℤ₄. Langkah 1: Definisikan φ : ℤ₁₂/⟨4⟩ → ℤ₄ dengan φ(k + ⟨4⟩) = k mod 4, yang bijektif dan homomorfik sehingga ℤ₁₂/⟨4⟩ ≅ ℤ₄. Langkah 2: Definisikan ψ : ℤ₄ → R₄ dengan ψ(k mod 4) = rᵏ, yang juga bijektif dan homomorfik karena ord(r) = 4, sehingga ℤ₄ ≅ R₄. Hasil akhir: Dengan sifat transitif, komposisi (ψ ∘ φ)(k + ⟨4⟩) = rᵏ membuktikan ℤ₁₂/⟨4⟩ ≅ R₄. Verifikasi: Cek (ψ ∘ φ)(3 + ⟨4⟩ + 2 + ⟨4⟩) = (ψ ∘ φ)(1 + ⟨4⟩) = r¹, sama dengan r³ · r² = r⁵ = r¹. Latihan: Rangkai dua isomorfisme untuk menunjukkan 4ℤ ≅ ℤ/0ℤ jika diketahui φ(4n) = n dan ψ(m) = m + {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan umum isomorfisme; cara membuktikan isomorfisme G/ker(φ) ≅ Im(φ) secara universal dibahas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan Bab 1F dan Bab 9A–D menjadi relasi ekuivalensi yang mendasari seluruh Teorema Isomorfisme pada Bab 10–14. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.6; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Teorema isomorfisme pertama</h2></summary>

<p><strong>Catatan:</strong> Setiap homomorfisme φ : G → K menginduksi isomorfisme alami dari grup hasil bagi G/ker(φ) ke citranya Im(φ).</p>

  <details>
  <summary><h3>A. Mendefinisikan peta faktor</h3></summary>

  <p><strong>Catatan:</strong> Peta faktor φ̄ : G/ker(φ) → Im(φ) dibangun dengan mengirim koset g·ker(φ) langsung ke citra wakilnya φ(g).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan aturan peta faktor φ̄(gN) = φ(g) dari sebarang homomorfisme φ : G → K dengan N = ker(φ).</p>

  <h4>Poin bahasan</h4>
  <p>Ketika suatu homomorfisme φ kehilangan informasi di dalam kernel N = ker(φ), membagi G oleh N berarti melembur tepat unsur-unsur yang dikirim ke identitas. Peta faktor φ̄ bertugas menerjemahkan setiap koset hasil peleburan itu kembali ke nilai φ di kodomain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan homomorfisme φ : G → K dengan N = ker(φ), peta faktor terinduksi φ̄ : G/N → Im(φ) didefinisikan oleh φ̄(gN) = φ(g) untuk semua g ∈ G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dahulu K_0 = ker(φ), tuliskan unsur umum G/K_0 sebagai gK_0, lalu tetapkan rumus φ̄(gK_0) = φ(g) (atau φ̄(g + K_0) = φ(g) dalam notasi aditif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau homomorfisme φ : ℤ → ℤ₆ dengan φ(x) = 2x mod 6. Langkah 1: Tentukan kernel N = ker(φ) = {x ∈ ℤ : 2x ≡ 0 (mod 6)} = 3ℤ, dan citra Im(φ) = {0, 2, 4} ≤ ℤ₆. Langkah 2: Tuliskan peta faktor φ̄ : ℤ/3ℤ → {0, 2, 4} dengan aturan φ̄(x + 3ℤ) = 2x mod 6. Hasil akhir: Peta faktor mengirim 0 + 3ℤ ↦ 0, 1 + 3ℤ ↦ 2, dan 2 + 3ℤ ↦ 4. Verifikasi: Nilai-nilai keluaran tepat mencakup seluruh {0, 2, 4}. Latihan: Rumuskan peta faktor φ̄ untuk homomorfisme det : GL₂(ℝ) → ℝ* dengan menyebutkan domain hasil bagi dan kodomain citranya secara tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Baru merumuskan definisi peta faktor φ̄. Bukti bahwa peta ini bebas dari pemilihan wakil koset dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memulai konstruksi Teorema Isomorfisme Pertama setelah persiapan G/N di Bab 7–8 dan isomorfisme di Bab 9, lalu diuji keterdefinisiannya pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>B. Bebas wakil pada peta faktor</h3></summary>

  <p><strong>Catatan:</strong> Karena semua anggota satu koset g·ker(φ) hanya berbeda oleh faktor kernel yang dipetakan ke identitas, peta faktor φ̄ tidak bergantung pada pemilihan wakil g.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa φ̄(gN) = φ(g) terdefinisi baik (well-defined) untuk N = ker(φ) dan mengecek sifat tersebut pada contoh nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Mengirim koset gN ke φ(g) berpotensi cacat apabila ada g' ∈ gN dengan φ(g') ≠ φ(g). Namun karena N = ker(φ), setiap g' ∈ gN berbentuk gn untuk suatu n ∈ ker(φ), sehingga φ(g') = φ(g)φ(n) = φ(g)·e_K = φ(g).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika N = ker(φ) dan g₁N = g₂N, maka g₂⁻¹g₁ ∈ N = ker(φ), sehingga φ(g₁) = φ(g₂) dan φ̄(g₁N) = φ̄(g₂N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan g₁N = g₂N. Tuliskan g₁ = g₂n dengan n ∈ N = ker(φ), lalu hitung φ(g₁) = φ(g₂n) = φ(g₂)φ(n) = φ(g₂)e_K = φ(g₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji keterdefinisian peta faktor φ̄(x + 3ℤ) = 2x mod 6 dari subbab A menggunakan dua wakil berbeda dalam koset 2 + 3ℤ. Langkah 1: Pilih wakil x₁ = 2 dan x₂ = −7 (karena 2 − (−7) = 9 ∈ 3ℤ, keduanya berada dalam koset yang sama). Langkah 2: Hitung φ(2) = 2(2) mod 6 = 4, dan φ(−7) = 2(−7) mod 6 = −14 mod 6 = 4. Hasil akhir: Kedua wakil menghasilkan nilai yang sama persis yaitu 4. Verifikasi: Secara umum, jika x' = x + 3k maka 2(x + 3k) = 2x + 6k ≡ 2x (mod 6). Latihan: Buktikan bebas wakil untuk peta faktor dari φ : (ℂ*, ·) → (ℝ⁺, ·) dengan φ(z) = |z| menggunakan dua bilangan kompleks dalam koset yang sama dari lingkaran satuan S¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Membuktikan bahwa φ̄ adalah fungsi yang sah. Pembuktian bahwa φ̄ adalah homomorfisme dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjamin keabsahan fungsi dari konstruksi subbab A dan menyiapkan verifikasi sifat homomorfisme pada subbab C. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>C. Homomorfisme faktor</h3></summary>

  <p><strong>Catatan:</strong> Peta faktor φ̄ langsung mewarisi sifat pelestarian operasi dari homomorfisme asalnya φ karena perkalian koset di G/N juga dihitung melalui wakilnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa peta faktor φ̄ : G/ker(φ) → Im(φ) adalah homomorfisme grup.</p>

  <h4>Poin bahasan</h4>
  <p>Setelah dijamin sebagai fungsi yang sah, memeriksa φ̄((aN)(bN)) = φ̄(aN)φ̄(bN) berlangsung satu baris aljabar dengan memindahkan operasi koset ke operasi di G lalu meneruskan φ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme dengan N = ker(φ), maka φ̄((aN)(bN)) = φ̄((ab)N) = φ(ab) = φ(a)φ(b) = φ̄(aN)φ̄(bN).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari ruas kiri φ̄((aN)(bN)), gunakan definisi perkalian koset dari Bab 7D untuk menggantinya dengan φ̄((ab)N), terapkan definisi φ̄ dan sifat homomorfisme φ, lalu kembalikan ke φ̄(aN)φ̄(bN).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji sifat homomorfisme untuk φ̄ : (ℤ/3ℤ, +) → ({0, 2, 4}, + mod 6) dengan φ̄(x + 3ℤ) = 2x mod 6 pada pasangan koset (1 + 3ℤ) dan (2 + 3ℤ). Langkah 1: Hitung ruas kiri: (1 + 3ℤ) + (2 + 3ℤ) = 3 + 3ℤ = 0 + 3ℤ, sehingga φ̄(0 + 3ℤ) = 0. Langkah 2: Hitung ruas kanan: φ̄(1 + 3ℤ) + φ̄(2 + 3ℤ) = (2 + 4) mod 6 = 6 mod 6 = 0. Hasil akhir: Kedua ruas sama yaitu 0, konsisten dengan sifat homomorfisme faktor. Verifikasi: Coba pula pasangan (2 + 3ℤ) + (2 + 3ℤ) = 1 + 3ℤ; φ̄(1 + 3ℤ) = 2 dan (4 + 4) mod 6 = 2. Latihan: Buktikan dengan langkah simbolik lengkap bahwa peta faktor φ̄ : S₃/A₃ → {−1, 1} yang diinduksi oleh homomorfisme tanda adalah homomorfisme grup.</p>

  <h4>Batas Cakupan</h4>
  <p>Membuktikan φ̄ sebagai homomorfisme; pembuktian injektivitas dan surjektivitasnya ke Im(φ) dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi subbab B dan menyisakan tahap akhir bijektivitas menuju Teorema Isomorfisme Pertama utuh pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>D. Bijektivitas ke citra</h3></summary>

  <p><strong>Catatan:</strong> Karena semua faktor pengganggu di kernel telah dibagi habis, peta faktor φ̄ otomatis injektif dan surjektif ke Im(φ), merampungkan Teorema Isomorfisme Pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan injektivitas serta surjektivitas φ̄ : G/ker(φ) → Im(φ) dan menerapkan G/ker(φ) ≅ Im(φ) untuk mengidentifikasi struktur grup hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema Isomorfisme Pertama adalah salah satu alat terkuat dalam teori grup karena mengubah soal mencari struktur grup hasil bagi G/N menjadi soal mencari homomorfisme ber-kernel N dan mengenali citranya. Injektivitas φ̄ terbukti karena ker(φ̄) hanya memuat koset identitas N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Isomorfisme Pertama: Jika φ : G → K homomorfisme grup, maka G/ker(φ) ≅ Im(φ) melalui φ̄(g·ker(φ)) = φ(g). Khusus bila φ surjektif, G/ker(φ) ≅ K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan injektif dengan mengecek ker(φ̄) = {N}: φ̄(gN) = e_K ⇔ φ(g) = e_K ⇔ g ∈ ker(φ) = N ⇔ gN = N. Buktikan surjektif karena setiap y ∈ Im(φ) berbentuk φ(g) = φ̄(gN). Untuk mengidentifikasi G/N, cari φ surjektif dari G ke grup dikenal K dengan ker(φ) = N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Identifikasi struktur grup hasil bagi (ℝ*, ·) / {−1, 1} menggunakan Teorema Isomorfisme Pertama. Langkah 1: Definisikan homomorfisme φ : (ℝ*, ·) → (ℝ⁺, ·) oleh φ(x) = |x|, yang memenuhi |xy| = |x|·|y|. Langkah 2: Hitung ker(φ) = {x ∈ ℝ* : |x| = 1} = {−1, 1}, dan cek bahwa φ surjektif ke ℝ⁺ karena untuk setiap y ∈ ℝ⁺ terdapat y ∈ ℝ* dengan φ(y) = y. Hasil akhir: Berdasarkan Teorema Isomorfisme Pertama, (ℝ*, ·)/{−1, 1} ≅ (ℝ⁺, ·). Verifikasi: Peta faktor φ̄ mengirim koset {−x, x} ke bilangan positif tunggal x, membentuk bijeksi yang melestarikan perkalian. Latihan: Gunakan Teorema Isomorfisme Pertama untuk membuktikan bahwa (ℂ*, ·) / S¹ ≅ (ℝ⁺, ·) dengan S¹ = {z ∈ ℂ* : |z| = 1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas bentuk standar Teorema Isomorfisme Pertama; peringatan tentang kesalahan mengklaim G/ker(φ) ≅ K ketika φ tidak surjektif dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menyempurnakan Bab 10A–C menjadi Teorema Isomorfisme Pertama yang utuh dan menjadi dasar bagi pemfaktoran umum pada Bab 11 serta Teorema Kedua dan Ketiga pada Bab 13–14. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3.</p>

  </details>

  <details>
  <summary><h3>E. Contoh kodomain terlalu besar</h3></summary>

  <p><strong>Catatan:</strong> G/ker(φ) selalu isomorfik dengan Im(φ), bukan otomatis dengan seluruh kodomain K apabila homomorfisme φ tidak bersifat surjektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kekeliruan klaim G/ker(φ) ≅ K pada homomorfisme tak surjektif dan memperbaikinya menjadi isomorfisme ke Im(φ).</p>

  <h4>Poin bahasan</h4>
  <p>Banyak kekeliruan timbul karena menghafal versi singkat G/ker(φ) ≅ K tanpa memeriksa syarat surjektivitas. Bila kodomain K lebih besar daripada Im(φ), G/ker(φ) hanya isomorfik dengan subgrup sejati Im(φ) ⊂ K.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K tidak surjektif, maka G/ker(φ) ≅ Im(φ) ⊊ K, sehingga pada grup berhingga berlaku |G/ker(φ)| = |Im(φ)| &lt; |K|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh anggota K memiliki prapeta di G. Jika tidak, hitung Im(φ) yang sebenarnya lalu nyatakan hasil isomorfisme terhadap subgrup Im(φ), bukan K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau homomorfisme φ : (ℤ, +) → (ℤ₁₀, +) dengan φ(x) = 5x mod 10. Langkah 1: Hitung ker(φ) = {x ∈ ℤ : 5x ≡ 0 (mod 10)} = 2ℤ, sehingga ℤ/ker(φ) = ℤ/2ℤ berorde 2. Langkah 2: Jika secara keliru diklaim ℤ/2ℤ ≅ ℤ₁₀, itu mustahil karena |ℤ₁₀| = 10 ≠ 2. Nilai yang dicapai φ hanyalah 0 dan 5, sehingga Im(φ) = {0, 5} ≤ ℤ₁₀. Hasil akhir: Hasil yang benar adalah ℤ/2ℤ ≅ {0, 5} ≅ ℤ₂, bukan ℤ₁₀. Verifikasi: Peta faktor mengirim 0 + 2ℤ ↦ 0 dan 1 + 2ℤ ↦ 5, dengan (5 + 5) mod 10 = 0. Latihan: Perbaiki klaim keliru berikut: untuk φ : ℤ₆ → ℤ₁₂ dengan φ(x) = 4x mod 12, seseorang menulis ℤ₆/⟨3⟩ ≅ ℤ₁₂; tentukan Im(φ) yang benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 dengan pencegahan salah pakai kodomain; pemfaktoran peta sebarang melalui grup hasil bagi lain dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mempertegas batas keabsahan subbab D serta Bab 2C dan menyiapkan syarat pemfaktoran umum pada Bab 11. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

</details>
<details>
<summary><h2>Bab 11: Pemfaktoran peta melalui hasil bagi</h2></summary>

<p><strong>Catatan:</strong> Suatu homomorfisme φ : G → K dapat difaktorkan melalui grup hasil bagi G/N jika dan hanya jika subgrup normal N termuat seluruhnya di dalam ker(φ).</p>

  <details>
  <summary><h3>A. Syarat turun ke hasil bagi</h3></summary>

  <p><strong>Catatan:</strong> Sifat universal grup hasil bagi mensyaratkan N ⊆ ker(φ), bukan kesamaan N = ker(φ), agar peta terinduksi dari G/N ke K ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu homomorfisme φ : G → K dapat turun ke grup hasil bagi G/N dengan memeriksa inklusi N ⊆ ker(φ).</p>

  <h4>Poin bahasan</h4>
  <p>Berbeda dengan Teorema Isomorfisme Pertama yang membagi tepat oleh ker(φ), pemfaktoran umum mengizinkan pembagian oleh subgrup normal N yang lebih kecil asalkan setiap anggota N sudah dihancurkan oleh φ ke identitas kodomain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan homomorfisme φ : G → K dan N ⊴ G. Peta φ turun ke (factors through) G/N jika dan hanya jika N ⊆ ker(φ), yakni φ(n) = e_K untuk setiap n ∈ N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ker(φ) terlebih dahulu atau uji apakah φ(n) = e_K untuk seluruh pembangkit N. Jika semua pembangkit N dipetakan ke e_K, maka N ⊆ ker(φ) terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selidiki apakah φ : ℤ₁₂ → ℤ₄ dengan φ(x) = x mod 4 dapat turun ke grup hasil bagi ℤ₁₂ / N₁ dan ℤ₁₂ / N₂ untuk N₁ = ⟨8⟩ = {0, 4, 8} serta N₂ = ⟨6⟩ = {0, 6}. Langkah 1: Hitung ker(φ) = {0, 4, 8}. Langkah 2: Untuk N₁ = {0, 4, 8}, jelas N₁ ⊆ ker(φ) terpenuhi; untuk N₂ = {0, 6}, cek φ(6) = 6 mod 4 = 2 ≠ 0, sehingga N₂ ⊈ ker(φ). Hasil akhir: φ dapat turun ke ℤ₁₂/⟨8⟩, tetapi tidak dapat turun ke ℤ₁₂/⟨6⟩. Verifikasi: Pada N₂, wakil 0 dan 6 berada di koset 0 + N₂ yang sama namun φ(0) = 0 ≠ 2 = φ(6). Latihan: Tentukan semua subgrup N ≤ ℤ₁₈ sehingga homomorfisme ψ : ℤ₁₈ → ℤ₉, ψ(x) = x mod 9, dapat turun ke ℤ₁₈/N.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji inklusi N ⊆ ker(φ); konstruksi eksplisit peta terinduksinya dibahas pada subbab B dan kegagalan ketika N ⊈ ker(φ) pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas Teorema Isomorfisme Pertama dari Bab 10 menjadi sifat universal grup hasil bagi dan langsung menyiapkan konstruksi pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi faktor umum</h3></summary>

  <p><strong>Catatan:</strong> Ketika N ⊆ ker(φ), aturan φ̃(gN) = φ(g) mendefinisikan homomorfisme yang memfaktorkan φ menjadi φ̃ ∘ π.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi homomorfisme terinduksi φ̃ : G/N → K dan membuktikan sifat keterdefinisian baik serta persamaan komposisi φ = φ̃ ∘ π.</p>

  <h4>Poin bahasan</h4>
  <p>Diagram komutatif φ = φ̃ ∘ π menyatakan bahwa memetakan g langsung lewat φ memberikan hasil persis sama dengan memproyeksikan g ke koset gN lebih dahulu lalu menerapkan φ̃. Pembuktian bebas wakil tetap berlaku karena perbedaan dua wakil berada di N ⊆ ker(φ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K homomorfisme dan N ⊴ G dengan N ⊆ ker(φ), maka terdapat homomorfisme φ̃ : G/N → K dengan φ̃(gN) = φ(g) sehingga φ = φ̃ ∘ π, dengan π : G → G/N proyeksi alami.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan terdefinisi baik: jika g₁N = g₂N maka g₂⁻¹g₁ ∈ N ⊆ ker(φ) ⇒ φ(g₁) = φ(g₂). Buktikan homomorfisme: φ̃((aN)(bN)) = φ̃((ab)N) = φ(ab) = φ(a)φ(b) = φ̃(aN)φ̃(bN). Cek komposisi: (φ̃ ∘ π)(g) = φ̃(gN) = φ(g).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau φ : ℤ → ℤ₃ dengan φ(x) = x mod 3 dan subgrup normal N = 6ℤ ⊆ 3ℤ = ker(φ). Langkah 1: Konstruksikan peta faktor φ̃ : ℤ/6ℤ → ℤ₃ dengan φ̃(x + 6ℤ) = x mod 3. Langkah 2: Uji pada dua wakil koset 5 + 6ℤ, yaitu x₁ = 5 dan x₂ = −1: φ(5) = 2 dan φ(−1) = −1 mod 3 = 2. Hasil akhir: φ̃ terdefinisi baik dengan φ̃(x + 6ℤ) = x mod 3 dan memenuhi φ̃(π(x)) = φ(x). Verifikasi: Cek operasi: φ̃((4 + 6ℤ) + (5 + 6ℤ)) = φ̃(3 + 6ℤ) = 0, sama dengan (4 mod 3) + (5 mod 3) = 1 + 2 = 3 ≡ 0 (mod 3). Latihan: Konstruksikan peta terinduksi φ̃ : ℤ₂₄/⟨12⟩ → ℤ₄ dari φ(x) = x mod 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas eksistensi dan sifat homomorfisme φ̃; bukti ketunggalan φ̃ dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini merealisasikan syarat subbab A secara konstruktif dan menjadi dasar pembuktian keunikan pada subbab C serta Teorema Isomorfisme Ketiga di Bab 14. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1 &amp; §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>C. Keunikan pemfaktoran</h3></summary>

  <p><strong>Catatan:</strong> Karena proyeksi alami π bersifat surjektif, hanya ada tepat satu homomorfisme φ̃ : G/N → K yang memenuhi φ = φ̃ ∘ π.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketunggalan peta terinduksi φ̃ pada sifat universal grup hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>Pada diagram komutatif, keunikan berarti tidak ada cara alternatif untuk memetakan koset G/N ke K yang tetap cocok dengan φ setelah dikomposisikan dengan π. Sifat ini penting saat membuktikan keunikan isomorfisme pada teorema-teorema lanjutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ̃₁, φ̃₂ : G/N → K keduanya memenuhi φ̃₁ ∘ π = φ = φ̃₂ ∘ π, maka φ̃₁ = φ̃₂ pada seluruh G/N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang koset c ∈ G/N; karena π surjektif, terdapat g ∈ G dengan c = π(g). Maka φ̃₁(c) = φ̃₁(π(g)) = φ(g) = φ̃₂(π(g)) = φ̃₂(c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau φ : S₃ → {−1, 1} (tanda permutasi) dan proyeksi π : S₃ → S₃/A₃. Misalkan α, β : S₃/A₃ → {−1, 1} adalah sebarang fungsi yang memenuhi α ∘ π = φ dan β ∘ π = φ. Langkah 1: Untuk koset A₃ = π(()), wajib berlaku α(A₃) = φ(()) = 1 = β(A₃). Langkah 2: Untuk koset (1 2)A₃ = π((1 2)), wajib berlaku α((1 2)A₃) = φ((1 2)) = −1 = β((1 2)A₃). Hasil akhir: Nilai α dan β identik pada kedua koset di S₃/A₃ sehingga α = β. Verifikasi: Tidak ada unsur lain di S₃/A₃ selain A₃ dan (1 2)A₃ karena [S₃ : A₃] = 2. Latihan: Tunjukkan secara eksplisit mengapa dua peta dari ℤ/10ℤ ke ℤ₅ yang sama-sama memfaktorkan φ(x) = 2x mod 5 harus bernilai sama pada seluruh 10 kosetnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas keunikan pemfaktoran ketika N ⊆ ker(φ); akibat kegagalan syarat inklusi dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi sifat universal grup hasil bagi dari subbab B dan menjadi pegangan pembuktian di Bab 14B–D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan syarat kernel</h3></summary>

  <p><strong>Catatan:</strong> Jika N memuat satu saja unsur di luar ker(φ), maka φ gagal konstan pada koset N sehingga pemfaktoran melalui G/N mustahil dilakukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara konstruktif mengapa φ̃ tidak terdefinisi baik apabila N ⊈ ker(φ) dengan mencari dua wakil yang bertentangan.</p>

  <h4>Poin bahasan</h4>
  <p>Memahami kegagalan syarat N ⊆ ker(φ) mencegah kesalahan mencoba memfaktorkan peta lewat pembagi yang terlalu besar. Begitu ada n ∈ N dengan φ(n) ≠ e_K, koset identitas N = e_G N memiliki wakil e_G dan n dengan citra berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika N ⊴ G namun N ⊈ ker(φ), maka terdapat n ∈ N \ ker(φ) sehingga e_G N = nN padahal φ(e_G) = e_K ≠ φ(n); akibatnya tidak ada peta φ̃ : G/N → K dengan φ̃ ∘ π = φ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu unsur n ∈ N yang tidak berada di ker(φ), lalu tunjukkan bahwa π(e_G) = N = π(n) menuntut φ̃(N) bernilai e_K sekaligus φ(n), sebuah kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji coba memfaktorkan φ : ℤ → ℤ₆ dengan φ(x) = x mod 6 melalui grup hasil bagi ℤ/4ℤ (yakni N = 4ℤ). Langkah 1: Periksa apakah 4ℤ ⊆ ker(φ) = 6ℤ; ternyata 4 ∈ 4ℤ tetapi 4 ∉ 6ℤ karena φ(4) = 4 ≠ 0. Langkah 2: Di ℤ/4ℤ, unsur x₁ = 0 dan x₂ = 4 berada dalam koset yang sama 0 + 4ℤ, namun φ(0) = 0 ≠ 4 = φ(4). Hasil akhir: Aturan calon φ̃(x + 4ℤ) = x mod 6 tidak terdefinisi baik dan gagal menjadi fungsi. Verifikasi: Hal serupa terjadi pada koset 1 + 4ℤ: wakil 1 memberi 1 mod 6 = 1, sedangkan wakil 5 memberi 5 mod 6 = 5. Latihan: Tunjukkan dengan dua wakil eksplisit mengapa homomorfisme det : GL₂(ℝ) → ℝ* tidak dapat difaktorkan melalui GL₂(ℝ)/N apabila N = {A ∈ GL₂(ℝ) : det(A) = ±1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyangkalan pemfaktoran ketika N ⊈ ker(φ). Penentuan kernel dari peta terinduksi saat pemfaktoran berhasil dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperjelas batas perlu dari subbab A dan menyiapkan analisis kernel faktor umum pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>E. Kernel faktor umum</h3></summary>

  <p><strong>Catatan:</strong> Kernel dari peta terinduksi φ̃ : G/N → K tepat sama dengan ker(φ)/N, bukan trivial kecuali N kebetulan tepat sama dengan ker(φ).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kernel dan citra dari peta terinduksi φ̃ : G/N → K serta menentukan kapan φ̃ menjadi injektif.</p>

  <h4>Poin bahasan</h4>
  <p>Meskipun φ̃ terdefinisi baik untuk setiap N ⊆ ker(φ), informasi yang hilang antara N dan ker(φ) masih tersisa di dalam G/N. Sisa informasi yang hilang tersebut tepat terekam oleh subgrup hasil bagi ker(φ)/N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta terinduksi φ̃ : G/N → K dengan N ⊆ ker(φ), berlaku Im(φ̃) = Im(φ) dan ker(φ̃) = ker(φ)/N = {kN : k ∈ ker(φ)}. Khususnya, φ̃ injektif jika dan hanya jika N = ker(φ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis syarat koset gN ∈ ker(φ̃) ⇔ φ̃(gN) = e_K ⇔ φ(g) = e_K ⇔ g ∈ ker(φ) ⇔ gN ∈ ker(φ)/N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau φ : ℤ₁₂ → ℤ₃ dengan φ(x) = x mod 3 dan subgrup normal N = ⟨6⟩ = {0, 6} ⊆ {0, 3, 6, 9} = ker(φ). Langkah 1: Peta terinduksi φ̃ : ℤ₁₂/⟨6⟩ → ℤ₃ mengirim x + ⟨6⟩ ↦ x mod 3, dengan domain berorde 12/2 = 6. Langkah 2: Cari koset yang dipetakan ke 0 di ℤ₃: hanya 0 + ⟨6⟩ = {0, 6} dan 3 + ⟨6⟩ = {3, 9}, karena anggota ker(φ) = {0, 3, 6, 9} membentuk tepat dua koset modulo ⟨6⟩. Hasil akhir: ker(φ̃) = ker(φ)/N = {0 + ⟨6⟩, 3 + ⟨6⟩} berorde 2, dan (ℤ₁₂/⟨6⟩)/ker(φ̃) ≅ ℤ₃. Verifikasi: Orde domain 6 dibagi orde kernel 2 sama dengan 3 = |Im(φ̃)|. Latihan: Untuk φ : ℤ₁₈ → ℤ₃ dengan φ(x) = x mod 3 dan N = ⟨9⟩, tentukan ker(φ̃) dan ordenya.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 tentang pemfaktoran umum; korespondensi seluruh subgrup yang memuat N dibahas secara sistematis pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan Bab 10D dengan pemfaktoran umum Bab 11B–C dan mengantar langsung ke Teorema Korespondensi di Bab 12 serta Teorema Ketiga di Bab 14. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Korespondensi subgrup di atas kernel</h2></summary>

<p><strong>Catatan:</strong> Terdapat bijeksi yang mempertahankan inklusi, indeks, dan normalitas antara subgrup G yang memuat N dan seluruh subgrup dari grup hasil bagi G/N.</p>

  <details>
  <summary><h3>A. Pasangan peta subgrup</h3></summary>

  <p><strong>Catatan:</strong> Teorema Korespondensi (Teorema Isomorfisme Keempat) memetakan subgrup H yang terletak di antara N dan G ke subgrup H/N di G/N.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan kedua arah pemetaan korespondensi antara koleksi subgrup {H ≤ G : N ≤ H} dan koleksi semua subgrup di G/N.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk memahami struktur subgrup dari G/N, kita tidak perlu membangunnya dari nol jika subgrup dari G di atas N sudah diketahui. Proyeksi alami π memetakan H ke H/N = π(H), sedangkan arah balik menarik subgrup M ≤ G/N kembali ke π⁻¹(M) di G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan N ⊴ G dan π : G → G/N proyeksi alami. Definisikan Φ(H) = H/N = {hN : h ∈ H} untuk setiap H dengan N ≤ H ≤ G, dan Ψ(M) = π⁻¹(M) = {g ∈ G : gN ∈ M} untuk setiap M ≤ G/N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa jika N ≤ H ≤ G maka H/N ≤ G/N, dan jika M ≤ G/N maka Ψ(M) = π⁻¹(M) adalah subgrup dari G yang otomatis memuat ker(π) = N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau G = ℤ₁₂ dan N = ⟨6⟩ = {0, 6} ⊴ ℤ₁₂, sehingga G/N berorde 6 (isomorfik dengan ℤ₆). Langkah 1: Daftar semua subgrup H ≤ ℤ₁₂ yang memuat {0, 6}, yaitu subgrup berorde kelipatan 2 pembagi 12: H₁ = ⟨6⟩ (orde 2), H₂ = ⟨2⟩ = {0, 2, 4, 6, 8, 10} (orde 6), H₃ = ⟨3⟩ = {0, 3, 6, 9} (orde 4), dan H₄ = ℤ₁₂ (orde 12). Langkah 2: Hitung Φ(H_i) = H_i/N: berturut-turut berorde 1, 3, 2, dan 6 di ℤ₁₂/⟨6⟩. Hasil akhir: Keempat subgrup tersebut berkorespondensi tepat satu-satu dengan keempat subgrup dari ℤ₁₂/⟨6⟩ ≅ ℤ₆ (berorde 1, 2, 3, 6). Verifikasi: Subgrup ⟨4⟩ = {0, 4, 8} di ℤ₁₂ tidak ikut karena tidak memuat 6 ∈ N. Latihan: Daftar semua subgrup di ℤ₁₈ yang memuat N = ⟨9⟩ dan tuliskan pasangannya di ℤ₁₈/⟨9⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pendefinisian pasangan peta Φ dan Ψ; pembuktian bahwa keduanya saling invers dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memanfaatkan citra subgrup (Bab 2D) dan prapeta subgrup (Bab 6E) serta menyiapkan bukti bijeksi pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>B. Dua komposisi saling membalik</h3></summary>

  <p><strong>Catatan:</strong> Syarat N ≤ H mutlak diperlukan agar π⁻¹(H/N) kembali tepat menjadi H, tanpa menyerap unsur tambahan dari luar H.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa Ψ(Φ(H)) = H untuk setiap N ≤ H ≤ G dan Φ(Ψ(M)) = M untuk setiap M ≤ G/N.</p>

  <h4>Poin bahasan</h4>
  <p>Pada Bab 2E kita melihat bahwa secara umum φ⁻¹(φ(H)) = H·ker(φ) bisa lebih besar daripada H. Namun karena di sini H sudah diwajibkan memuat ker(π) = N, hasil kali HN tepat sama dengan H sehingga kedua komposisi menjadi identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap H dengan N ≤ H ≤ G berlaku π⁻¹(H/N) = H, dan untuk setiap M ≤ G/N berlaku π(π⁻¹(M)) = M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah pertama: jika g ∈ π⁻¹(H/N), maka gN ∈ H/N sehingga gN = hN untuk suatu h ∈ H; akibatnya g ∈ hN ⊆ HN = H (karena N ≤ H). Untuk arah kedua: π surjektif sehingga π(π⁻¹(M)) = M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji komposisi Φ dan Ψ pada G = D₄ = ⟨r, s⟩ dengan N = ⟨r²⟩ = {e, r²} ⊴ D₄ dan H = ⟨r⟩ = {e, r, r², r³} yang memuat N. Langkah 1: Hitung Φ(H) = H/N = {N, rN} ≤ D₄/N. Langkah 2: Hitung prapeta Ψ(H/N) = {g ∈ D₄ : gN ∈ {N, rN}} = N ∪ rN = {e, r²} ∪ {r, r³} = {e, r, r², r³} = H. Hasil akhir: Ψ(Φ(H)) = H kembali persis ke subgrup asal. Verifikasi: Sebaliknya, jika mengambil subgrup K = {e, s} yang tidak memuat N, maka K/N bukan subgrup tereduksi biasa karena π⁻¹(π(K)) = K·N = {e, r², s, r²s} ≠ K. Latihan: Untuk G = ℤ₁₂, N = ⟨4⟩, dan M = {0 + N, 2 + N} ≤ ℤ₁₂/N, hitung H = Ψ(M) lalu verifikasi Φ(H) = M.</p>

  <h4>Batas Cakupan</h4>
  <p>Membuktikan bijeksi antara dua himpunan subgrup; pelestarian urutan inklusi dan struktur kisi dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjawab pertanyaan Bab 2E dengan syarat N ≤ H dan melengkapi bukti bijektivitas korespondensi menuju subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>C. Inklusi terpelihara</h3></summary>

  <p><strong>Catatan:</strong> Korespondensi subgrup mempertahankan relasi himpunan bagian di kedua arah sehingga diagram kisi subgrup G di atas N kongruen dengan kisi seluruh subgrup G/N.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa H₁ ≤ H₂ jika dan hanya jika H₁/N ≤ H₂/N serta membuktikan rumus irisan dan gabungan terkecil di hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>Bukan hanya jumlah subgrupnya yang sama, struktur hubungan antar-subgrupnya juga ikut terpelihara. Jika satu subgrup termuat di subgrup lain pada G (di atas N), maka citranya di G/N juga termuat secara identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subgrup H₁, H₂ ≤ G yang memuat N: (1) H₁ ≤ H₂ ⇔ H₁/N ≤ H₂/N; (2) (H₁ ∩ H₂)/N = (H₁/N) ∩ (H₂/N); (3) ⟨H₁, H₂⟩/N = ⟨H₁/N, H₂/N⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah maju: jika H₁ ≤ H₂, maka H₁/N ⊆ H₂/N langsung dari definisi. Arah balik: jika H₁/N ≤ H₂/N, terapkan Ψ dari subbab B dan sifat monotonik prapeta untuk memperoleh H₁ = Ψ(H₁/N) ≤ Ψ(H₂/N) = H₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di G = ℤ₂₄ dengan N = ⟨12⟩ = {0, 12}, tinjau H₁ = ⟨4⟩ (berorde 6) dan H₂ = ⟨2⟩ (berorde 12), yang keduanya memuat 12. Langkah 1: Jelas H₁ ≤ H₂ karena 4 = 2·2. Di ℤ₂₄/⟨12⟩ ≅ ℤ₁₂, H₁/N = ⟨4 + N⟩ berorde 3 dan H₂/N = ⟨2 + N⟩ berorde 6, serta H₁/N ≤ H₂/N. Langkah 2: Ambil juga H₃ = ⟨6⟩ (berorde 4) yang memuat 12; irisan H₁ ∩ H₃ = ⟨12⟩ = N, dan di hasil bagi (H₁/N) ∩ (H₃/N) = {N} = (H₁ ∩ H₃)/N. Hasil akhir: Inklusi dan irisan terpelihara sempurna di hasil bagi. Verifikasi: |H₂/N| = 6, |H₁/N| = 3, |H₃/N| = 2, dan 3 membagi 6 sedangkan 2 membagi 6. Latihan: Gambarkan rantai inklusi semua subgrup D₄ yang memuat ⟨r²⟩ dan cocokkan dengan rantai inklusi di D₄/⟨r²⟩ ≅ V₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pelestarian relasi subgrup (≤) dan kisi; pelestarian normalitas (⊴) dan indeks dibahas pada subbab D dan E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperkaya bijeksi subbab B menjadi isomorfisme kisi dan langsung mendasari pelestarian normalitas pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>D. Normalitas berkorespondensi</h3></summary>

  <p><strong>Catatan:</strong> Subgrup H (dengan N ≤ H) normal di G jika dan hanya jika H/N normal di G/N, memungkinkan kita menguji kesederhanaan grup lewat hasil baginya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan H ⊴ G ⇔ H/N ⊴ G/N untuk N ≤ H ≤ G dan memakainya mendeteksi subgrup normal di G.</p>

  <h4>Poin bahasan</h4>
  <p>Menguji apakah suatu subgrup H normal di grup besar G sering lebih mudah dilakukan di grup hasil bagi G/N yang ukurannya jauh lebih kecil. Jika G/N bersifat abelian, maka setiap subgrup M ≤ G/N otomatis normal, yang berarti seluruh subgrup H di atas N otomatis normal di G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan N ⊴ G dan N ≤ H ≤ G. Maka H ⊴ G jika dan hanya jika H/N ⊴ G/N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah maju: karena π : G → G/N surjektif, gunakan Bab 6D bahwa citra subgrup normal H di bawah peta surjektif adalah π(H) = H/N ⊴ G/N. Arah balik: gunakan Bab 6E bahwa prapeta subgrup normal H/N adalah π⁻¹(H/N) = H ⊴ G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan apakah setiap subgrup D₄ yang memuat N = ⟨r²⟩ = {e, r²} bersifat normal di D₄. Langkah 1: Hitung grup hasil bagi D₄/⟨r²⟩ berorde 8/2 = 4 dengan semua unsur bukan identitas berorde 2, sehingga D₄/⟨r²⟩ ≅ ℤ₂ × ℤ₂ bersifat abelian. Langkah 2: Karena D₄/⟨r²⟩ abelian, seluruh 3 subgrup sejatinya berorde 2 pasti normal di D₄/⟨r²⟩. Hasil akhir: Berdasarkan korespondensi normalitas, ketiga subgrup D₄ berorde 4 yang memuat ⟨r²⟩—yakni ⟨r⟩, {e, r², s, r²s}, dan {e, r², rs, r³s}—semuanya normal di D₄. Verifikasi: Ketiganya memang berindeks 2 di D₄ (Bab 5D), yang mengonfirmasi normalitasnya. Latihan: Tunjukkan bahwa S₄ tidak memiliki subgrup normal berorde 8 atau berorde 3 di atas V₄ dengan memeriksa subgrup normal di S₄/V₄ ≅ S₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas korespondensi normalitas; pencocokan indeks [G : H] = [G/N : H/N] dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memadukan Bab 6D–E dengan subbab B–C dan menjadi batu loncatan langsung bagi Teorema Isomorfisme Ketiga di Bab 14. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>E. Indeks dalam korespondensi</h3></summary>

  <p><strong>Catatan:</strong> Memindahkan pasangan subgrup H₁ ≤ H₂ ke grup hasil bagi G/N tidak mengubah indeks relatifnya: [H₂ : H₁] = [H₂/N : H₁/N].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menghitung pelestarian indeks [G : H] = [G/N : H/N] untuk grup berhingga maupun tak berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>Selain urutan dan normalitas, indeks subgrup juga merupakan besaran invarian di bawah korespondensi. Hal ini mudah dipahami untuk grup berhingga lewat pembagian |N|, tetapi juga berlaku umum lewat bijeksi koset langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika N ⊴ G dan N ≤ H₁ ≤ H₂ ≤ G, maka [H₂ : H₁] = [H₂/N : H₁/N]. Khususnya, [G : H] = [G/N : H/N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kasus berhingga: [G/N : H/N] = |G/N| / |H/N| = (|G|/|N|) / (|H|/|N|) = |G| / |H| = [G : H]. Untuk kasus umum, tunjukkan korespondensi satu-satu xH ↦ (xN)(H/N) antar-koset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau G = ℤ, N = 12ℤ, dan H = 4ℤ (dengan 12ℤ ≤ 4ℤ ≤ ℤ). Langkah 1: Hitung indeks di grup induk: [ℤ : 4ℤ] = 4 karena kosetnya 0+4ℤ, 1+4ℤ, 2+4ℤ, 3+4ℤ. Langkah 2: Di grup hasil bagi ℤ/12ℤ berorde 12, subgrup H/N = 4ℤ/12ℤ = {0+12ℤ, 4+12ℤ, 8+12ℤ} berorde 3, sehingga indeksnya [ℤ/12ℤ : 4ℤ/12ℤ] = 12 / 3 = 4. Hasil akhir: Kedua indeks sama persis yaitu 4. Verifikasi: Indeks [4ℤ : 12ℤ] = 3 sama dengan |H/N| = 3, sehingga berlaku aturan rantai 4 · 3 = 12. Latihan: Untuk G = S₄, N = V₄, dan H = A₄, hitung [S₄ : A₄] dan [S₄/V₄ : A₄/V₄] lalu pastikan keduanya sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 tentang Teorema Korespondensi; pemanfaatan subgrup normal dalam Teorema Isomorfisme Kedua dan Ketiga dibahas pada Bab 13 dan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi seluruh sifat Teorema Korespondensi pada Bab 12A–D dan menyiapkan perhitungan pada Teorema Isomorfisme Kedua di Bab 13. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Teorema isomorfisme kedua</h2></summary>

<p><strong>Catatan:</strong> Jika H ≤ G dan N ⊴ G, maka HN adalah subgrup dari G dan hasil bagi HN/N isomorfik dengan H/(H ∩ N).</p>

  <details>
  <summary><h3>A. Subgrup produk HN</h3></summary>

  <p><strong>Catatan:</strong> Meski H sendiri tidak normal di G, normalitas N sudah cukup memaksa himpunan produk HN menjadi subgrup (terkecil yang memuat H dan N).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa HN = NH ≤ G apabila H ≤ G dan N ⊴ G, serta membedakannya dari kasus ketika tidak ada faktor yang normal.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam Bab 6B telah dibahas bahwa HK menjadi subgrup jika dan hanya jika HK = KH. Karena N normal di G, unsur h ∈ H yang berada di dalam G tetap memenuhi hN = Nh, sehingga HN = NH otomatis berlaku.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H ≤ G dan N ⊴ G, maka HN = {hn : h ∈ H, n ∈ N} adalah subgrup dari G (serta N ⊴ HN), dan H ∩ N ⊴ H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan ketertutupan HN: ambil h₁n₁, h₂n₂ ∈ HN, tulis (h₁n₁)(h₂n₂) = (h₁h₂)(h₂⁻¹n₁h₂ · n₂) ∈ HN karena h₂⁻¹n₁h₂ ∈ N. Untuk invers: (hn)⁻¹ = n⁻¹h⁻¹ = h⁻¹(hn⁻¹h⁻¹) ∈ HN.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam G = S₃, ambil H = {(), (1 2)} (tidak normal) dan N = A₃ = {(), (1 2 3), (1 3 2)} ⊴ S₃. Langkah 1: Hitung produk HN = H · A₃: perkalian () dengan A₃ menghasilkan A₃, sedangkan perkalian (1 2) dengan A₃ menghasilkan {(1 2), (2 3), (1 3)}. Langkah 2: Gabungan keduanya mencakup seluruh 6 unsur S₃, sehingga HN = S₃ ≤ S₃. Hasil akhir: HN = S₃ adalah subgrup dari S₃, dengan N ⊴ HN dan H ∩ N = {()}. Verifikasi: Rumus ukuran |HN| = |H|·|N| / |H ∩ N| = 2·3 / 1 = 6 cocok dengan |S₃|. Latihan: Dalam grup dihedral D₄, ambil H = ⟨s⟩ = {e, s} dan N = ⟨r²⟩ = {e, r²} ⊴ D₄; daftar anggota HN dan tunjukkan HN ≤ D₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembuktian HN ≤ G dan N ⊴ HN; konstruksi homomorfisme dari H ke HN/N dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan Bab 6B pada kondisi khusus H ≤ G, N ⊴ G dan membangun domain serta kodomain bagi Teorema Isomorfisme Kedua di subbab B–D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>B. Peta dari H ke HN/N</h3></summary>

  <p><strong>Catatan:</strong> Pembatasan proyeksi alami π : HN → HN/N ke subgrup H menghasilkan homomorfisme surjektif dari H langsung ke HN/N.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan peta φ : H → HN/N dengan φ(h) = hN dan membuktikan bahwa φ adalah epimorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>Alih-alih memetakan langsung dari HN/N ke H/(H ∩ N) yang perlu dicek bebas wakil, pembuktian paling bersih justru memetakan dari H ke HN/N dengan mengirim h ke koset hN, lalu memanfaatkan Teorema Isomorfisme Pertama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Didefinisikan pemetaan φ : H → HN/N oleh φ(h) = hN untuk semua h ∈ H. Pemetaan φ adalah homomorfisme grup yang surjektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Homomorfisme: φ(h₁h₂) = (h₁h₂)N = (h₁N)(h₂N) = φ(h₁)φ(h₂). Surjektif: setiap koset di HN/N berbentuk (hn)N dengan h ∈ H, n ∈ N; karena n ∈ N maka (hn)N = h(nN) = hN = φ(h).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam G = ℤ, ambil H = 4ℤ dan N = 6ℤ, sehingga H + N = 2ℤ. Tinjau peta φ : 4ℤ → 2ℤ/6ℤ dengan φ(4k) = 4k + 6ℤ. Langkah 1: Hitung citra beberapa unsur 4ℤ: φ(0) = 0 + 6ℤ, φ(4) = 4 + 6ℤ, φ(8) = 8 + 6ℤ = 2 + 6ℤ. Langkah 2: Karena 2ℤ/6ℤ hanya memiliki 3 koset yaitu {0+6ℤ, 2+6ℤ, 4+6ℤ}, seluruh kodomain tercapai oleh unsur-unsur 4ℤ. Hasil akhir: φ surjektif dari 4ℤ ke 2ℤ/6ℤ. Verifikasi: Cek operasi: φ(4 + 8) = φ(12) = 12 + 6ℤ = 0 + 6ℤ, sama dengan (4 + 6ℤ) + (2 + 6ℤ) = 6 + 6ℤ = 0 + 6ℤ. Latihan: Untuk G = S₃, H = {(), (1 2)}, dan N = A₃, daftar pemetaan φ : H → HN/N = S₃/A₃ dan verifikasi surjektivitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Membuktikan φ sebagai epimorfisme; penentuan kernel dari peta φ dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan konstruksi subbab A dan menyiapkan langkah penentuan kernel pada subbab C menuju Teorema Isomorfisme Kedua di subbab D. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3.</p>

  </details>

  <details>
  <summary><h3>C. Kernel H ∩ N</h3></summary>

  <p><strong>Catatan:</strong> Unsur h ∈ H dipetakan ke koset identitas N di HN/N tepat ketika h juga berada di N, sehingga kernel φ adalah H ∩ N.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa ker(φ) = H ∩ N untuk epimorfisme φ : H → HN/N serta menyimpulkan H ∩ N ⊴ H.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan kernel φ memberikan dua hasil sekaligus: pertama, ia mengidentifikasi pembagi pada Teorema Isomorfisme Pertama; kedua, karena setiap kernel normal di domainnya, fakta H ∩ N ⊴ H terbukti otomatis meskipun H tidak normal di G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk φ : H → HN/N dengan φ(h) = hN, berlaku ker(φ) = H ∩ N, dan karenanya H ∩ N ⊴ H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis h ∈ ker(φ) ⇔ h ∈ H dan φ(h) = N ⇔ h ∈ H dan hN = N ⇔ h ∈ H dan h ∈ N ⇔ h ∈ H ∩ N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Lanjutkan contoh G = ℤ, H = 4ℤ, N = 6ℤ dengan φ : 4ℤ → 2ℤ/6ℤ, φ(4k) = 4k + 6ℤ. Langkah 1: Cari semua x ∈ 4ℤ yang memenuhi 4k + 6ℤ = 6ℤ, yakni 6 | 4k. Langkah 2: Karena gcd(4, 6) = 2, syarat 6 | 4k setara dengan 3 | 2k, yang memaksa 3 | k, sehingga x = 4(3m) = 12m ∈ 12ℤ. Hasil akhir: ker(φ) = 12ℤ = 4ℤ ∩ 6ℤ = H ∩ N. Verifikasi: Nilai φ(12) = 12 + 6ℤ = 0 + 6ℤ (identitas), sedangkan φ(4) = 4 + 6ℤ ≠ 0 + 6ℤ dan φ(8) = 2 + 6ℤ ≠ 0 + 6ℤ. Latihan: Tentukan ker(φ) untuk peta φ : ⟨s⟩ → D₄/⟨r²⟩ jika D₄ memiliki N = ⟨r²⟩ dan H = ⟨r², s⟩? Cek terlebih dahulu kasus H = ⟨s⟩ dan N = ⟨r⟩ ⊴ D₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus membuktikan ker(φ) = H ∩ N; penutup kesimpulan isomorfisme H/(H ∩ N) ≅ HN/N dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi subbab B dan langsung memicu penerapan Teorema Isomorfisme Pertama pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>D. Isomorfisme kedua eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Teorema Isomorfisme Kedua (Teorema Berlian) menyamakan struktur hasil bagi HN/N dengan H/(H ∩ N) dan menjelaskan rumus ukuran |HN|.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dan membuktikan Teorema Isomorfisme Kedua serta menerapkannya untuk menyederhanakan grup hasil bagi berbentuk HN/N.</p>

  <h4>Poin bahasan</h4>
  <p>Gabungan subbab B dan C ke dalam Teorema Isomorfisme Pertama langsung menghasilkan H/(H ∩ N) ≅ HN/N. Di diagram kisi, bentuk ini tampak seperti jajaran genjang (diamond) dengan sisi berhadapan memiliki hasil bagi isomorfik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Isomorfisme Kedua: Jika H ≤ G dan N ⊴ G, maka HN ≤ G, N ⊴ HN, H ∩ N ⊴ H, dan H/(H ∩ N) ≅ HN/N melalui h(H ∩ N) ↦ hN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan Teorema Isomorfisme Pertama pada epimorfisme φ : H → HN/N (subbab B) dengan ker(φ) = H ∩ N (subbab C) untuk memperoleh H/(H ∩ N) ≅ HN/N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup S₄ (berorde 24), ambil N = A₄ ⊴ S₄ (berorde 12) dan H = D₄ (salah satu subgrup dihedral berorde 8 di S₄, misalnya pembangkit (1 2 3 4) dan (1 3)). Langkah 1: Karena (1 2 3 4) permutasi ganjil (∉ A₄), H tidak termuat dalam A₄. Karena [S₄ : A₄] = 2 dan H·A₄ memuat H di luar A₄, maka H·A₄ = S₄. Langkah 2: Hitung |H ∩ A₄| lewat Teorema Isomorfisme Kedua: |H / (H ∩ A₄)| = |H·A₄ / A₄| = |S₄ / A₄| = 2, sehingga |H ∩ A₄| = 8 / 2 = 4. Hasil akhir: D₄ / (D₄ ∩ A₄) ≅ S₄ / A₄ ≅ ℤ₂, dan D₄ ∩ A₄ adalah subgrup berorde 4 (yaitu V₄ = {(), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)}). Verifikasi: Unsur genap di D₄ memang tepat V₄ berjumlah 4 unsur, dan keempat unsur ganjil lainnya membentuk satu koset di luar V₄. Latihan: Terapkan Teorema Isomorfisme Kedua pada H = ⟨(1 2)⟩ ≤ S₄ dan N = A₄ ⊴ S₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas bentuk umum Teorema Isomorfisme Kedua; kasus khusus grup aditif dengan irisan nontrivial besar dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menuntaskan pembuktian Teorema Isomorfisme Kedua dari subbab A–C dan menyiapkan contoh aditif terukur pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>E. Contoh aditif dengan irisan besar</h3></summary>

  <p><strong>Catatan:</strong> Pada grup aditif seperti ℤ atau ℤ_m, produk HN berubah menjadi jumlah subgrup H + N = ⟨gcd⟩ dan irisannya menjadi ⟨lcm⟩.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan Teorema Isomorfisme Kedua pada grup aditif ketika H ∩ N memiliki ukuran besar atau nontrivial.</p>

  <h4>Poin bahasan</h4>
  <p>Banyak pembelajar hanya terbiasa dengan contoh saat H ∩ N = {e}. Saat H ∩ N nontrivial, misalnya pada kelipatan bilangan bulat aℤ + bℤ = gcd(a, b)ℤ dan aℤ ∩ bℤ = lcm(a, b)ℤ, Teorema Isomorfisme Kedua menjelaskan secara elegan mengapa aℤ / lcm(a, b)ℤ ≅ gcd(a, b)ℤ / bℤ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subgrup aℤ dan bℤ di (ℤ, +), berlaku aℤ + bℤ = dℤ dengan d = gcd(a, b) dan aℤ ∩ bℤ = Lℤ dengan L = lcm(a, b), sehingga aℤ / Lℤ ≅ dℤ / bℤ (keduanya berorde b/d = L/a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(a, b) dan L = lcm(a, b), verifikasi bahwa [aℤ : Lℤ] = L/a sama dengan [dℤ : bℤ] = b/d, lalu tuliskan pemetaan eksplisit ax + Lℤ ↦ ax + bℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Terapkan Teorema Isomorfisme Kedua di ℤ untuk H = 6ℤ dan N = 15ℤ. Langkah 1: Hitung H + N = 6ℤ + 15ℤ = gcd(6, 15)ℤ = 3ℤ, dan H ∩ N = 6ℤ ∩ 15ℤ = lcm(6, 15)ℤ = 30ℤ. Langkah 2: Hitung ukuran kedua hasil bagi: |6ℤ / 30ℤ| = 30/6 = 5, dan |3ℤ / 15ℤ| = 15/3 = 5. Peta eksplisit mengirim 6k + 30ℤ ↦ 6k + 15ℤ. Hasil akhir: 6ℤ / 30ℤ ≅ 3ℤ / 15ℤ ≅ ℤ₅. Verifikasi: Cek koset-koset 6ℤ/30ℤ = {0+30ℤ, 6+30ℤ, 12+30ℤ, 18+30ℤ, 24+30ℤ} dipetakan satu-satu ke {0+15ℤ, 6+15ℤ, 12+15ℤ, 3+15ℤ, 9+15ℤ} = 3ℤ/15ℤ. Latihan: Lakukan hal serupa untuk H = 10ℤ dan N = 14ℤ di ℤ; tentukan H + N, H ∩ N, dan orde grup hasil baginya.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 dengan aplikasi aritmetika modular pada Teorema Kedua; pembagian bertingkat dua subgrup normal dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperdalam subbab D dalam konteks grup aditif dan menyambungkan konsep indeks bertingkat menuju Teorema Isomorfisme Ketiga di Bab 14. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teorema isomorfisme ketiga</h2></summary>

<p><strong>Catatan:</strong> Jika N ≤ H ≤ G dan keduanya normal di G, maka membagi grup hasil bagi G/N oleh H/N menghasilkan grup yang isomorfik dengan G/H.</p>

  <details>
  <summary><h3>A. Normalitas H/N</h3></summary>

  <p><strong>Catatan:</strong> Syarat N ≤ H dengan N ⊴ G dan H ⊴ G menjamin H/N adalah subgrup normal dari G/N sehingga hasil bagi bertingkat (G/N)/(H/N) sah dibentuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi normalitas H/N di G/N baik secara langsung lewat konjugasi koset maupun melalui Teorema Korespondensi.</p>

  <h4>Poin bahasan</h4>
  <p>Sebelum membentuk grup hasil bagi (G/N)/(H/N), kita wajib memastikan penyebutnya H/N benar-benar subgrup normal di G/N. Sifat ini datang langsung dari normalitas H di G lewat proyeksi surjektif π : G → G/N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika N ⊴ G, H ⊴ G, dan N ≤ H, maka H/N ⊴ G/N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang gN ∈ G/N dan hN ∈ H/N. Hitung konjugat (gN)(hN)(gN)⁻¹ = (ghg⁻¹)N; karena H ⊴ G, unsur ghg⁻¹ ∈ H sehingga (ghg⁻¹)N ∈ H/N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup G = ℤ₂₄, tinjau N = ⟨12⟩ = {0, 12} dan H = ⟨4⟩ = {0, 4, 8, 12, 16, 20}. Langkah 1: Karena ℤ₂₄ abelian, N ⊴ ℤ₂₄ dan H ⊴ ℤ₂₄, dan 12 = 3·4 ∈ H sehingga N ≤ H. Langkah 2: Di grup hasil bagi ℤ₂₄/⟨12⟩ (berorde 12), himpunan H/N = {0+N, 4+N, 8+N} adalah subgrup berorde 3 yang juga normal karena ℤ₂₄/⟨12⟩ abelian. Hasil akhir: H/N ⊴ G/N terdefinisi dan sah sebagai pembagi. Verifikasi: Pada grup non-abelian, contohnya N = ⟨r²⟩ ⊴ D₄ dan H = ⟨r⟩ ⊴ D₄ dengan N ≤ H; maka H/N = {N, rN} berindeks 2 di D₄/N sehingga otomatis normal. Latihan: Dalam grup S₄, periksa apakah V₄ ⊴ S₄, A₄ ⊴ S₄, dan V₄ ≤ A₄ terpenuhi, lalu daftar unsur A₄/V₄ di S₄/V₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas keabsahan H/N ⊴ G/N sebagai persiapan; konstruksi peta antar-hasil bagi dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memanfaatkan Bab 12D dan membuka pembangunan Teorema Isomorfisme Ketiga menuju konstruksi peta bertingkat di subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3.</p>

  </details>

  <details>
  <summary><h3>B. Peta hasil bagi bertingkat</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan ψ : G/N → G/H yang mengirim koset kecil gN ke koset lebih besar gH adalah epimorfisme yang memfaktorkan proyeksi ke G/H.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan peta bertingkat ψ(gN) = gH, membuktikan keterdefinisian baiknya, serta membuktikan sifat homomorfisme dan surjektivitasnya.</p>

  <h4>Poin bahasan</h4>
  <p>Karena N ≤ H, setiap koset gN termuat di dalam tepat satu koset yang lebih besar gH. Mengirim gN ke gH tidak menimbulkan keraguan wakil karena perbedaan dua wakil di dalam gN berada di N, yang otomatis juga berada di H.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika N, H ⊴ G dengan N ≤ H, pemetaan ψ : G/N → G/H yang didefinisikan oleh ψ(gN) = gH adalah homomorfisme surjektif yang terdefinisi baik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bebas wakil: jika g₁N = g₂N maka g₂⁻¹g₁ ∈ N ⊆ H, sehingga g₁H = g₂H. Homomorfisme: ψ((aN)(bN)) = ψ((ab)N) = (ab)H = (aH)(bH) = ψ(aN)ψ(bN). Surjektif: setiap gH ∈ G/H adalah ψ(gN).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau G = ℤ, N = 12ℤ, dan H = 4ℤ (12ℤ ≤ 4ℤ). Definisikan ψ : ℤ/12ℤ → ℤ/4ℤ dengan ψ(x + 12ℤ) = x + 4ℤ. Langkah 1: Uji bebas wakil untuk koset 5 + 12ℤ dengan wakil x₁ = 5 dan x₂ = 17: ψ(5 + 12ℤ) = 1 + 4ℤ dan ψ(17 + 12ℤ) = 17 + 4ℤ = 1 + 4ℤ. Langkah 2: Uji operasi pada (3 + 12ℤ) + (7 + 12ℤ) = 10 + 12ℤ: ψ(10 + 12ℤ) = 2 + 4ℤ, sedangkan ψ(3 + 12ℤ) + ψ(7 + 12ℤ) = (3 + 4ℤ) + (3 + 4ℤ) = 6 + 4ℤ = 2 + 4ℤ. Hasil akhir: ψ adalah epimorfisme dari ℤ/12ℤ ke ℤ/4ℤ. Verifikasi: Setiap koset k + 4ℤ (k = 0, 1, 2, 3) dicapai oleh ψ(k + 12ℤ). Latihan: Tuliskan peta bertingkat ψ : S₄/V₄ → S₄/A₄ dan uji keterdefinisiannya pada dua wakil berbeda dari koset (1 2)V₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas konstruksi dan sifat epimorfisme ψ; penentuan kernel ψ dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan pemfaktoran peta dari Bab 11B pada dua proyeksi alami dan menyiapkan identifikasi kernel pada subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>C. Kernel peta bertingkat</h3></summary>

  <p><strong>Catatan:</strong> Unsur-unsur di G/N yang dikirim ke koset identitas H di G/H tepat adalah koset-koset dari H/N.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa ker(ψ) = H/N untuk epimorfisme ψ : G/N → G/H.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan kernel dari ψ sangat ringkas karena syarat gH = H tepat berarti g ∈ H. Dengan demikian, koset gN masuk ke kernel ψ jika dan hanya jika wakilnya g berada di H, yang berarti gN ∈ H/N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta bertingkat ψ : G/N → G/H dengan ψ(gN) = gH, berlaku ker(ψ) = H/N = {hN : h ∈ H}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis gN ∈ ker(ψ) ⇔ ψ(gN) = H ⇔ gH = H ⇔ g ∈ H ⇔ gN ∈ H/N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada epimorfisme ψ : ℤ/12ℤ → ℤ/4ℤ dengan ψ(x + 12ℤ) = x + 4ℤ dari subbab B, tentukan ker(ψ). Langkah 1: Identitas kodomain ℤ/4ℤ adalah 0 + 4ℤ = 4ℤ. Langkah 2: Koset x + 12ℤ dipetakan ke 4ℤ jika dan hanya jika x ∈ 4ℤ. Dari 12 koset di ℤ/12ℤ, hanya x ∈ {0, 4, 8} (mod 12) yang merupakan kelipatan 4. Hasil akhir: ker(ψ) = {0 + 12ℤ, 4 + 12ℤ, 8 + 12ℤ} = 4ℤ/12ℤ berorde 3. Verifikasi: |ℤ/12ℤ| / |ker(ψ)| = 12 / 3 = 4 = |ℤ/4ℤ|. Latihan: Tentukan ker(ψ) untuk peta ψ : ℤ/30ℤ → ℤ/5ℤ dengan ψ(x + 30ℤ) = x + 5ℤ, dan hitung ordenya.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penentuan ker(ψ) = H/N; kesimpulan akhir Teorema Isomorfisme Ketiga dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi subbab B dan langsung menghasilkan Teorema Isomorfisme Ketiga lewat Teorema Pertama pada subbab D. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3.</p>

  </details>

  <details>
  <summary><h3>D. Teorema isomorfisme ketiga</h3></summary>

  <p><strong>Catatan:</strong> Secara simbolis mirip penyederhanaan pecahan: (G/N) / (H/N) ≅ G/H apabila N ≤ H dan keduanya normal di G.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan Teorema Isomorfisme Ketiga untuk menyederhanakan grup hasil bagi bertingkat.</p>

  <h4>Poin bahasan</h4>
  <p>Analogi pencoretan pembilang dan penyebut pecahan (G/N)/(H/N) = G/H sangat membantu ingatan, tetapi syarat normalitas ganda N ⊴ G dan H ⊴ G serta N ≤ H tidak boleh dilupakan agar pembagiannya sah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Isomorfisme Ketiga: Jika N ⊴ G, H ⊴ G, dan N ≤ H, maka H/N ⊴ G/N dan (G/N)/(H/N) ≅ G/H melalui (gN)(H/N) ↦ gH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan epimorfisme ψ : G/N → G/H (subbab B) dan ker(ψ) = H/N (subbab C) ke dalam Teorema Isomorfisme Pertama (Bab 10D) untuk menyimpulkan (G/N)/(H/N) ≅ G/H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sederhanakan grup hasil bagi bertingkat (S₄ / V₄) / (A₄ / V₄). Langkah 1: Verifikasi syarat: V₄ ⊴ S₄ (berorde 4), A₄ ⊴ S₄ (berorde 12), dan setiap anggota V₄ adalah produk dua transposisi sehingga V₄ ≤ A₄. Langkah 2: Terapkan Teorema Isomorfisme Ketiga: (S₄/V₄)/(A₄/V₄) ≅ S₄/A₄. Karena |S₄/A₄| = 24/12 = 2, hasil baginya isomorfik dengan ℤ₂. Hasil akhir: (S₄/V₄)/(A₄/V₄) ≅ ℤ₂. Verifikasi: Di sisi kiri, |S₄/V₄| = 24/4 = 6 dan |A₄/V₄| = 12/4 = 3, sehingga |(S₄/V₄)/(A₄/V₄)| = 6/3 = 2 = |ℤ₂|. Latihan: Gunakan Teorema Isomorfisme Ketiga untuk menyederhanakan (ℤ/36ℤ) / (9ℤ/36ℤ) dan tentukan orde serta grup siklik yang isomorfik dengannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas bentuk baku Teorema Isomorfisme Ketiga; pemeriksaan rantai normal yang melanggar syarat normalitas di G dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menyempurnakan Bab 14A–C menjadi Teorema Isomorfisme Ketiga utuh dan menyiapkan pemeriksaan kesalahan rantai normal pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>E. Mengaudit rantai normal yang tidak cukup</h3></summary>

  <p><strong>Catatan:</strong> Rantai N ⊴ H ⊴ G saja tidak cukup untuk membentuk (G/N)/(H/N) maupun G/H; kedua subgrup N dan H wajib normal terhadap G.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit rantai subgrup N ≤ H ≤ G untuk mendeteksi mengapa Teorema Isomorfisme Ketiga gagal apabila hanya diketahui N ⊴ H ⊴ G atau N ⊴ G tanpa H ⊴ G.</p>

  <h4>Poin bahasan</h4>
  <p>Mengaitkan Bab 5E tentang ketidaktansitifan normalitas dengan Teorema Ketiga sangat penting agar tidak sembarangan menuliskan G/N atau G/H. Jika N ⊴ H dan H ⊴ G tetapi N tidak normal di G, maka grup hasil bagi G/N bahkan tidak ada.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan (G/N)/(H/N) ≅ G/H mensyaratkan N ⊴ G DAN H ⊴ G (bukan sekadar N ⊴ H ⊴ G, dan bukan sekadar N ⊴ G dengan H ≤ G).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua syarat terpisah: (1) apakah N ⊴ G sehingga G/N terdefinisi; (2) apakah H ⊴ G sehingga G/H dan H/N ⊴ G/N terdefinisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Audit dua klaim gagal pada G = D₄ (berorde 8): Kasus 1: N = {e, s} dan H = {e, r², s, r²s}. Di sini N ⊴ H dan H ⊴ D₄, namun rsr⁻¹ = r²s ∉ N (Bab 5E), sehingga D₄/N tidak ada dan Teorema Ketiga tidak berlaku. Kasus 2: N = ⟨r²⟩ = {e, r²} ⊴ D₄ dan H = ⟨r², s⟩? Cek H' = {e, s} (jika ambil N' = {e} ⊴ D₄ dan H' = {e, s}): N' ⊴ D₄ sehingga D₄/N' ada, tetapi H' tidak normal di D₄ (rsr⁻¹ = r²s ∉ H'), sehingga D₄/H' tidak ada. Hasil akhir: Rantai {e} ⊴ {e, s} ≤ D₄ gagal karena H' tidak normal di D₄, dan {e, s} ⊴ {e, r², s, r²s} ⊴ D₄ gagal karena N tidak normal di D₄. Verifikasi: Pada kasus 1, indeks [D₄ : N] = 4, namun koset rN = {r, rs} dan Nr = {r, r³s} berbeda. Latihan: Audit klaim penulisan (S₃/{()}) / ({(), (1 2)}/{()}) ≅ S₃/{(), (1 2)} dan tunjukkan bagian mana yang tidak sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 dengan audit syarat Teorema Ketiga; pembahasan aplikasi konkret homomorfisme pada permutasi dan matriks dimulai pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan kembali Bab 5E dengan Teorema Isomorfisme Ketiga pada subbab D dan menutup rangkaian tiga teorema isomorfisme sebelum masuk ke Bab 15. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1 &amp; §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9–10.</p>

  </details>

</details>
<details>
<summary><h2>Bab 15: Homomorfisme tanda dan determinan</h2></summary>

<p><strong>Catatan:</strong> Homomorfisme tanda pada S_n dan determinan pada GL_n(F) adalah dua contoh klasik yang menjelaskan mengapa A_n dan SL_n(F) selalu merupakan subgrup normal.</p>

  <details>
  <summary><h3>A. Peta tanda</h3></summary>

  <p><strong>Catatan:</strong> Paritas permutasi dari Buku 13 ternyata membentuk homomorfisme surjektif sgn : S_n → {−1, 1} dengan kernel A_n untuk n ≥ 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat homomorfisme peta tanda sgn : S_n → {−1, 1}, menentukan kernel dan indeksnya, serta menyimpulkan S_n/A_n ≅ ℤ₂.</p>

  <h4>Poin bahasan</h4>
  <p>Pada Buku 13 tanda permutasi diperkenalkan sebagai sifat dekomposisi transposisi. Dalam Buku 14, sifat tersebut dinaikkan menjadi homomorfisme grup yang otomatis membelah S_n (n ≥ 2) menjadi separuh permutasi genap (A_n) dan separuh ganjil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 2, pemetaan tanda sgn : S_n → ({−1, 1}, ·) didefinisikan oleh sgn(σ) = (−1)^k jika σ ditulis sebagai produk k transposisi, dengan ker(sgn) = A_n dan [S_n : A_n] = 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis σ sebagai produk k transposisi dan τ sebagai produk m transposisi; maka στ adalah produk k + m transposisi sehingga sgn(στ) = (−1)^(k+m) = (−1)ᵏ(−1)ᵐ = sgn(σ)sgn(τ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau S₄ (berorde 24) dengan permutasi σ = (1 2 3 4) dan τ = (1 2)(3 4). Langkah 1: Dekomposisi ke transposisi: σ = (1 4)(1 3)(1 2) memakai 3 transposisi sehingga sgn(σ) = (−1)³ = −1, sedangkan τ memakai 2 transposisi sehingga sgn(τ) = (−1)² = 1. Langkah 2: Hitung komposisi στ = (1 2 3 4)(1 2)(3 4) = (1 3), yang merupakan 1 transposisi dengan sgn(στ) = −1 = (−1)·1. Hasil akhir: sgn adalah epimorfisme dari S₄ ke {−1, 1} sehingga S₄/A₄ ≅ {−1, 1} ≅ ℤ₂ dan |A₄| = 24/2 = 12. Verifikasi: Tidak ada permutasi ganjil yang masuk ke ker(sgn) = A₄. Latihan: Hitung sgn(α), sgn(β), dan sgn(αβ) untuk α = (1 3 5) dan β = (2 4) di S₅, lalu verifikasi bahwa S₅/A₅ ≅ ℤ₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan keunikan paritas permutasi yang sudah dibuktikan pada Buku 13; kesederhanaan A_n untuk n ≥ 5 dibahas pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mengangkat materi Buku 13 ke kerangka Teorema Isomorfisme Pertama Bab 10D dan menginspirasi analogi matriks pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>B. Determinan sebagai peta grup</h3></summary>

  <p><strong>Catatan:</strong> Sifat multiplikatif determinan det(AB) = det(A)det(B) menjadikan determinan sebagai homomorfisme alami dari grup matriks dapat dibalik ke medan skalar tak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan det : GL_n(F) → F* sebagai homomorfisme grup, membuktikan ker(det) = SL_n(F), dan mengidentifikasi hasil baginya.</p>

  <h4>Poin bahasan</h4>
  <p>Banyak pembelajar hanya melihat determinan sebagai angka uji keterbalikan matriks di aljabar linear. Dalam teori grup, determinan adalah homomorfisme grup yang kernelnya langsung mendefinisikan grup linear khusus SL_n(F) sebagai subgrup normal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 1 dan medan F, pemetaan det : GL_n(F) → (F*, ·) adalah homomorfisme grup dengan kernel ker(det) = SL_n(F) = {A ∈ GL_n(F) : det(A) = 1}, sehingga SL_n(F) ⊴ GL_n(F).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas det(AB) = det(A)det(B) untuk memverifikasi homomorfisme, lalu tetapkan identitas kodomain 1 ∈ F* untuk memperoleh ker(det) = SL_n(F).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau det : GL₂(ℝ) → ℝ* pada matriks A = [[2, 1], [1, 3]] dan B = [[0, −1], [2, 1]]. Langkah 1: Hitung det(A) = 2(3) − 1(1) = 5 dan det(B) = 0(1) − (−1)(2) = 2. Langkah 2: Hitung produk AB = [[2, −1], [6, 2]] dengan det(AB) = 2(2) − (−1)(6) = 4 + 6 = 10 = 5 · 2 = det(A)det(B). Hasil akhir: det adalah homomorfisme grup dengan kernel SL₂(ℝ) ⊴ GL₂(ℝ). Verifikasi: Matriks C = [[3, 2], [1, 1]] memiliki det(C) = 1 sehingga C ∈ SL₂(ℝ), dan det(ACA⁻¹) = 5·1·(1/5) = 1. Latihan: Tunjukkan bahwa untuk matriks atas medan berhingga 𝔽₃, pemetaan det : GL₂(𝔽₃) → 𝔽₃* = {1, 2} adalah homomorfisme grup.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas sifat homomorfisme dan kernel determinan; surjektivitas determinan ke F* dibuktikan pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas konsep kernel dari Bab 3 dan Bab 5C ke grup matriks serta menyiapkan bukti surjektivitas pada subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1.</p>

  </details>

  <details>
  <summary><h3>C. Surjektivitas determinan</h3></summary>

  <p><strong>Catatan:</strong> Untuk membuktikan GL_n(F)/SL_n(F) ≅ F*, kita harus menunjukkan bahwa setiap skalar tak nol c ∈ F* benar-benar dicapai oleh suatu matriks di GL_n(F).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan surjektivitas det : GL_n(F) → F* menggunakan matriks diagonal eksplisit dan menyimpulkan GL_n(F)/SL_n(F) ≅ F*.</p>

  <h4>Poin bahasan</h4>
  <p>Mengingat peringatan Bab 10E tentang kodomain terlalu besar, pembuktian isomorfisme GL_n(F)/SL_n(F) ≅ F* tidak sah sebelum surjektivitas determinan dibuktikan. Konstruksi paling ringkas adalah memasang c pada entri (1, 1) matriks diagonal dan angka 1 pada diagonal lainnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan det : GL_n(F) → F* bersifat surjektif karena untuk setiap c ∈ F*, matriks diagonal D(c) = diag(c, 1, …, 1) ∈ GL_n(F) memenuhi det(D(c)) = c; akibatnya GL_n(F)/SL_n(F) ≅ F*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sebarang c ∈ F*, bentuk matriks D(c) dengan entri (1,1) bernilai c, entri diagonal lain bernilai 1, dan entri luar diagonal 0; hitung det(D(c)) = c ≠ 0 sehingga D(c) dapat dibalik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan ukuran dan struktur GL₂(𝔽₅) / SL₂(𝔽₅), dengan 𝔽₅ = {0, 1, 2, 3, 4} dan 𝔽₅* = {1, 2, 3, 4}. Langkah 1: Untuk setiap c ∈ {1, 2, 3, 4}, matriks diag(c, 1) = [[c, 0], [0, 1]] berada di GL₂(𝔽₅) dan berdeterminan c, sehingga det surjektif ke 𝔽₅*. Langkah 2: Karena |GL₂(𝔽₅)| = (5² − 1)(5² − 5) = 24 · 20 = 480 dan |𝔽₅*| = 4, Teorema Isomorfisme Pertama memberi GL₂(𝔽₅)/SL₂(𝔽₅) ≅ 𝔽₅* ≅ ℤ₄. Hasil akhir: [GL₂(𝔽₅) : SL₂(𝔽₅)] = 4 dan |SL₂(𝔽₅)| = 480 / 4 = 120. Verifikasi: Pada 𝔽₅, unsur 2 adalah generator 𝔽₅* karena 2¹ = 2, 2² = 4, 2³ = 3, 2⁴ = 1, membuktikan 𝔽₅* ≅ ℤ₄. Latihan: Hitung |GL₂(𝔽₃)|, |𝔽₃*|, dan |SL₂(𝔽₃)| menggunakan isomorfisme GL₂(𝔽₃)/SL₂(𝔽₃) ≅ 𝔽₃*.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pembuktian surjektivitas determinan ke F*; pembatasan domain matriks ke subgrup khusus dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup celah surjektivitas dari subbab B dengan menerapkan Bab 10D dan mengantar ke pembatasan domain matriks pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>D. Pembatasan determinan</h3></summary>

  <p><strong>Catatan:</strong> Membatasi determinan ke subgrup matriks tertentu sering menyusutkan citranya secara drastis, misalnya hanya bernilai {−1, 1} atau menjadi trivial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kernel dan citra ketika homomorfisme determinan dibatasi ke subgrup dari GL_n(F) seperti matriks ortogonal O_n(ℝ) atau matriks atas ℤ.</p>

  <h4>Poin bahasan</h4>
  <p>Sesuai Bab 2D dan Bab 10E, membatasi domain homomorfisme ke subgrup H ≤ GL_n(F) menghasilkan homomorfisme baru det|_H : H → F* yang citranya det(H) adalah subgrup dari F*, belum tentu seluruh F*.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subgrup H ≤ GL_n(F), pembatasan det|_H : H → F* memiliki kernel H ∩ SL_n(F) ⊴ H dan memenuhi H / (H ∩ SL_n(F)) ≅ det(H) ≤ F*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai determinan yang mungkin muncul di H (misalnya untuk matriks ortogonal AᵀA = I berlaku (det A)² = 1), lalu buktikan semua nilai kandidat tersebut benar-benar dicapai oleh contoh matriks di H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau pembatasan determinan pada grup ortogonal O₂(ℝ) = {A ∈ GL₂(ℝ) : AᵀA = I₂}. Langkah 1: Dari AᵀA = I₂ diperoleh det(Aᵀ)det(A) = (det A)² = 1, sehingga det(A) ∈ {−1, 1}. Langkah 2: Nilai 1 dicapai oleh I₂ dan nilai −1 dicapai oleh matriks refleksi R = [[1, 0], [0, −1]] (RᵀR = I₂). Hasil akhir: det(O₂(ℝ)) = {−1, 1} (bukan ℝ*), dan ker(det|_O₂) = SO₂(ℝ), sehingga O₂(ℝ)/SO₂(ℝ) ≅ {−1, 1} ≅ ℤ₂. Verifikasi: Setiap rotasi [[cos θ, −sin θ], [sin θ, cos θ]] memiliki determinan cos²θ + sin²θ = 1 ∈ SO₂(ℝ). Latihan: Tentukan citra dan kernel dari pembatasan determinan ke grup matriks integer dapat dibalik GL₂(ℤ) = {A ∈ M₂(ℤ) : det(A) = ±1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus membahas pembatasan homomorfisme multiplikatif determinan; homomorfisme aditif dari matriks segitiga atas berdiagonal 1 dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mengaitkan pembatasan domain dengan Teorema Isomorfisme Pertama (Bab 10E) serta Teorema Kedua (Bab 13D) pada grup matriks. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1–3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>E. Matriks unipotent aditif</h3></summary>

  <p><strong>Catatan:</strong> Perkalian matriks segitiga atas 2×2 berdiagonal 1 berubah persis menjadi penjumlahan entri kanan atasnya, membentuk isomorfisme ke grup aditif medan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa grup matriks unitriangular atas U₂(F) isomorfik dengan grup aditif (F, +) dan menganalisis peta ke entri atas pada U₃(F).</p>

  <h4>Poin bahasan</h4>
  <p>Contoh matriks sering dianggap selalu non-abelian, padahal subgrup matriks unipotent 2×2 justru abelian dan isomorfik dengan (F, +). Sebaliknya, pada ukuran 3×3, matriks unitriangular U₃(F) non-abelian namun tetap memiliki homomorfisme aditif ke F × F dengan kernel pusatnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan U₂(F) = {[[1, a], [0, 1]] : a ∈ F} adalah subgrup dari SL₂(F), dan peta φ([[1, a], [0, 1]]) = a adalah isomorfisme U₂(F) ≅ (F, +). Pada U₃(F), peta pembuangan entri pojok kanan atas memberi epimorfisme U₃(F) → (F, +) × (F, +).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan dua matriks [[1, a], [0, 1]] · [[1, b], [0, 1]] = [[1, a + b], [0, 1]] untuk memverifikasi ketertutupan sekaligus sifat homomorfisme ke (F, +).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau U₂(ℝ) dan hitung produk A = [[1, 3], [0, 1]] dengan B = [[1, −5], [0, 1]], serta uji peta pada U₃(ℝ). Langkah 1: Kalikan AB = [[1·1 + 3·0, 1(−5) + 3·1], [0, 1]] = [[1, −2], [0, 1]]. Di bawah φ([[1, a], [0, 1]]) = a, diperoleh φ(AB) = −2 = 3 + (−5) = φ(A) + φ(B). Langkah 2: Pada U₃(ℝ) dengan elemen M(a, b, c) = [[1, a, c], [0, 1, b], [0, 0, 1]], perkalian memberi M(a, b, c)·M(a', b', c') = M(a+a', b+b', c+c'+ab'). Maka ψ(M(a, b, c)) = (a, b) adalah epimorfisme ke (ℝ × ℝ, +) dengan kernel {M(0, 0, c) : c ∈ ℝ} ≅ (ℝ, +). Hasil akhir: U₂(ℝ) ≅ (ℝ, +) dan U₃(ℝ)/Z(U₃(ℝ)) ≅ ℝ². Verifikasi: Cek pada U₃(ℝ): jika a = 1, b = 2, c = 0 dan a' = 3, b' = 4, c' = 0, entri (1,2) produk adalah 1+3 = 4 dan entri (2,3) produk adalah 2+4 = 6, tidak terpengaruh oleh suku ab' = 4 pada posisi (1,3). Latihan: Buktikan bahwa U₂(𝔽₅) isomorfik dengan ℤ₅ dan tentukan orde setiap matriks tak identitas di dalamnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 tentang homomorfisme konkret permutasi dan matriks; analisis umum mengenai kapan suatu grup hasil bagi bersifat abelian dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperkaya koleksi contoh homomorfisme antara grup perkalian matriks dan grup aditif sebelum membahas abelianisasi di Bab 16. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Hasil bagi abelian dan komutator</h2></summary>

<p><strong>Catatan:</strong> Subgrup komutator [G, G] menangkap seluruh kegagalan komutativitas di G, sehingga G/N bersifat abelian jika dan hanya jika [G, G] termuat di N.</p>

  <details>
  <summary><h3>A. Ukuran kegagalan komutatif</h3></summary>

  <p><strong>Catatan:</strong> Komutator [x, y] = x⁻¹y⁻¹xy bernilai identitas tepat ketika x dan y saling komutatif (xy = yx).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung komutator dua unsur grup baik pada konvensi [x, y] = x⁻¹y⁻¹xy maupun xyx⁻¹y⁻¹ dan membuktikan ekuivalensinya dengan komutativitas.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk memaksa dua unsur x dan y menjadi komutatif di grup hasil bagi, kita cukup melenyapkan selisih multiplikatif antara xy dan yx. Unsur pengukur selisih tersebut adalah komutator, yang bernilai e jika dan hanya jika xy = yx.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x, y ∈ G, komutator x dan y didefinisikan sebagai [x, y] = x⁻¹y⁻¹xy (sebagian buku memakai xyx⁻¹y⁻¹). Berlaku [x, y] = e jika dan hanya jika xy = yx, serta [x, y]⁻¹ = [y, x].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan x⁻¹y⁻¹xy di depan dengan yx untuk melihat hubungan yx[x, y] = xy; untuk menghitung [x, y] pada permutasi atau matriks, cari invers x⁻¹ dan y⁻¹ terlebih dahulu lalu kalikan berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung komutator [σ, τ] = σ⁻¹τ⁻¹στ dalam S₃ untuk σ = (1 2) dan τ = (1 2 3). Langkah 1: Tentukan inversnya: σ⁻¹ = (1 2) dan τ⁻¹ = (1 3 2). Langkah 2: Kalikan dari kanan ke kiri (konvensi komposisi fungsi): στ = (1 2)(1 2 3) = (2 3), lalu τ⁻¹(στ) = (1 3 2)(2 3) = (1 3), dan akhirnya σ⁻¹(1 3) = (1 2)(1 3) = (1 3 2). Hasil akhir: [(1 2), (1 2 3)] = (1 3 2) ≠ (). Verifikasi: Memang (1 2)(1 2 3) = (2 3) ≠ (1 3) = (1 2 3)(1 2), dan cek yx[x, y] = (1 2 3)(1 2)(1 3 2) = (1 3)(1 3 2) = (2 3) = xy. Latihan: Hitung komutator [r, s] = r⁻¹s⁻¹rs dalam grup dihedral D₄ = ⟨r, s | r⁴ = s² = e, srs = r⁻¹⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi dan perhitungan komutator sepasang unsur; himpunan semua komutator belum tentu tertutup menjadi subgrup sehingga perlu dibangkitkan pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memulai pembahasan abelianisasi setelah sifat komutativitas Bab 9D dan menjadi bahan baku pembentukan subgrup komutator pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §5.4; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9.</p>

  </details>

  <details>
  <summary><h3>B. Subgrup komutator</h3></summary>

  <p><strong>Catatan:</strong> Himpunan semua komutator tunggal tidak selalu tertutup terhadap perkalian pada grup besar, sehingga subgrup komutator [G, G] didefinisikan sebagai subgrup yang dibangkitkan oleh semua komutator.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan subgrup komutator G' = [G, G] dan menentukannya pada grup-grup konkret berorde kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap produk dari komutator juga bernilai identitas di bawah peta ke grup abelian. Oleh karena itu, ukuran minimal yang harus dilebur adalah subgrup terkecil yang memuat semua komutator, yakni G' = ⟨[x, y] : x, y ∈ G⟩.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subgrup komutator (atau subgrup turunan) dari G didefinisikan sebagai G' = [G, G] = ⟨{ [x, y] : x, y ∈ G }⟩, yaitu himpunan semua produk berhingga dari komutator unsur-unsur G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung [G, G] pada grup berhingga: (1) hitung beberapa komutator pembangkit G untuk mendapat batas bawah ukuran [G, G]; (2) cari subgrup normal N yang membuat G/N abelian sebagai batas atas, lalu pastikan keduanya bertemu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan subgrup komutator [D₄, D₄] untuk D₄ = ⟨r, s | r⁴ = s² = e, srs = r⁻¹⟩ (berorde 8). Langkah 1: Hitung [r, s] = r⁻¹s⁻¹rs = r³srs = r³(r⁻¹) = r². Karena (r²)² = e, ⟨r²⟩ = {e, r²} ⊆ [D₄, D₄]. Langkah 2: Pada Bab 7D sudah dibuktikan bahwa D₄/⟨r²⟩ ≅ ℤ₂ × ℤ₂ bersifat abelian, sehingga setiap komutator koset di D₄/⟨r²⟩ bernilai identitas, artinya seluruh komutator di D₄ masuk ke ⟨r²⟩. Hasil akhir: [D₄, D₄] = {e, r²} = ⟨r²⟩. Verifikasi: Cek komutator pasangan lain, misalnya [r², s] = r⁻²sr²s = r⁻²r⁻² = e ∈ ⟨r²⟩ dan [r, sr] = r³(r³s)r(sr) = r². Latihan: Tentukan subgrup komutator [S₃, S₃] dan [Q₈, Q₈].</p>

  <h4>Batas Cakupan</h4>
  <p>Mendefinisikan [G, G] dan teknik penentuannya; bukti formal bahwa [G, G] selalu normal di G dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas subbab A menjadi subgrup sejati dan langsung disusul pembuktian normalitasnya pada subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §5.4; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>C. Normalitas subgrup komutator</h3></summary>

  <p><strong>Catatan:</strong> Karena konjugat dari sebuah komutator kembali berupa komutator, subgrup komutator [G, G] selalu normal di G (bahkan bersifat karakteristik).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa [G, G] ⊴ G menggunakan identitas konjugasi g[x, y]g⁻¹ = [gxg⁻¹, gyg⁻¹].</p>

  <h4>Poin bahasan</h4>
  <p>Sebuah komutator tidak berubah jenisnya saat dikonjugasi oleh unsur G karena konjugasi adalah automorfisme grup. Akibatnya, [G, G] selalu aman dijadikan penyebut grup hasil bagi G/[G, G] yang disebut abelianisasi dari G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang grup G, berlaku [G, G] ⊴ G. Lebih kuat lagi, φ([G, G]) ⊆ [K, K] untuk setiap homomorfisme φ : G → K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sebarang g, x, y ∈ G, jabarkan g[x, y]g⁻¹ = g(x⁻¹y⁻¹xy)g⁻¹ = (gx⁻¹g⁻¹)(gy⁻¹g⁻¹)(gxg⁻¹)(gyg⁻¹) = [gxg⁻¹, gyg⁻¹] ∈ [G, G]; karena pembangkit tetap di [G, G], seluruh produknya pun tetap di [G, G].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Buktikan bahwa untuk grup S₄ (berorde 24), subgrup komutator [S₄, S₄] normal dan tepat sama dengan A₄. Langkah 1: Hitung komutator dua transposisi dan siklus-3: [(1 2), (2 3)] = (1 2)(2 3)(1 2)(2 3) = (1 2 3) ∈ [S₄, S₄]. Karena konjugasi di S₄ menghasilkan seluruh siklus-3 (yang membangkitkan A₄), dan [S₄, S₄] ⊴ S₄, maka A₄ ≤ [S₄, S₄]. Langkah 2: Karena setiap komutator σ⁻¹τ⁻¹στ adalah permutasi genap (sgn = 1), [S₄, S₄] ≤ A₄. Hasil akhir: [S₄, S₄] = A₄ ⊴ S₄. Verifikasi: Konjugasi (1 4)[(1 2), (2 3)](1 4) = [(1 4)(1 2)(1 4), (1 4)(2 3)(1 4)] = [(2 4), (2 3)] = (2 4 3) ∈ A₄. Latihan: Buktikan bahwa jika φ : G → G adalah sebarang automorfisme, maka φ([G, G]) = [G, G].</p>

  <h4>Batas Cakupan</h4>
  <p>Membuktikan normalitas [G, G]; syarat perlu dan cukup agar G/N abelian dibuktikan pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjamin keabsahan grup hasil bagi G/[G, G] setelah subbab B dan menjadi fondasi langsung bagi kriteria hasil bagi abelian pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §5.4; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9.</p>

  </details>

  <details>
  <summary><h3>D. Hasil bagi abelian jika dan hanya jika komutator masuk N</h3></summary>

  <p><strong>Catatan:</strong> Grup hasil bagi G/N bersifat abelian tepat ketika subgrup normal N menelan seluruh subgrup komutator [G, G].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekuivalensi antara G/N abelian dan [G, G] ⊆ N serta menyimpulkan bahwa G/[G, G] adalah hasil bagi abelian terbesar dari G.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam G/N, dua koset aN dan bN saling komutatif jika dan hanya jika (aN)(bN) = (bN)(aN), yang ekuivalen dengan [a, b]N = N atau [a, b] ∈ N. Karena syarat ini harus berlaku bagi semua a, b ∈ G, N wajib memuat seluruh pembangkit [G, G].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan N ⊴ G. Grup hasil bagi G/N bersifat abelian jika dan hanya jika [G, G] ⊆ N. Khususnya, abelianisasi G^ab = G/[G, G] bersifat abelian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis (aN)(bN) = (bN)(aN) ⇔ (aN)⁻¹(bN)⁻¹(aN)(bN) = N ⇔ [a, b]N = N ⇔ [a, b] ∈ N untuk semua a, b ∈ G ⇔ [G, G] ⊆ N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan subgrup normal N pada grup quaternion Q₈ = {±1, ±i, ±j, ±k} agar Q₈/N bersifat abelian. Langkah 1: Hitung [i, j] = i⁻¹j⁻¹ij = (−i)(−j)ij = (−k)ij = (−j)j = 1? Cek ulang: (−i)(−j) = ij = k, lalu k·i = j, dan j·j = −1! Jadi [i, j] = −1. Karena Q₈/{±1} berorde 4 (isomorfik V₄) bersifat abelian, maka [Q₈, Q₈] = {1, −1}. Langkah 2: Subgrup normal Q₈ adalah {1}, {±1}, ⟨i⟩, ⟨j⟩, ⟨k⟩, dan Q₈. Hanya {1} yang tidak memuat −1, sedangkan kelima subgrup normal lainnya memuat [Q₈, Q₈] = {1, −1}. Hasil akhir: Q₈/N abelian jika dan hanya jika N ≠ {1} (yakni {±1} ⊆ N). Verifikasi: Q₈/{1} ≅ Q₈ jelas non-abelian, sedangkan |Q₈/⟨i⟩| = 2 sehingga abelian. Latihan: Tunjukkan bahwa untuk A₄ (berorde 12), satu-satunya hasil bagi abelian sejati non-trivial adalah A₄/V₄ ≅ ℤ₃ dengan menghitung [A₄, A₄].</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kondisi N agar G/N abelian; sifat universal pemfaktoran peta dari G ke sebarang grup abelian melalui G/[G, G] dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi subbab C dan mengantar ke sifat universal abelianisasi pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §5.4; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>E. Faktor peta ke grup abelian</h3></summary>

  <p><strong>Catatan:</strong> Setiap homomorfisme dari grup non-abelian G ke grup abelian A pasti memetakan seluruh [G, G] ke identitas A, sehingga otomatis terfaktorkan melalui G/[G, G].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat universal abelianisasi: setiap homomorfisme φ : G → A (dengan A abelian) turun secara tunggal ke φ̃ : G/[G, G] → A.</p>

  <h4>Poin bahasan</h4>
  <p>Menggabungkan Bab 11 tentang pemfaktoran peta dengan sifat komutator menjelaskan mengapa grup non-abelian seperti S₃ atau SL₂(ℝ) tidak punya banyak peta menuju grup abelian seperti ℂ* atau ℤ_n: peta-peta itu tidak bisa membedakan unsur dalam [G, G].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → A adalah homomorfisme dan A adalah grup abelian, maka [G, G] ⊆ ker(φ), sehingga terdapat tepat satu homomorfisme φ̃ : G/[G, G] → A dengan φ = φ̃ ∘ π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang komutator [x, y] ∈ G. Hitung φ([x, y]) = φ(x)⁻¹φ(y)⁻¹φ(x)φ(y) = φ(x)⁻¹φ(x)φ(y)⁻¹φ(y) = e_A karena A abelian. Simpulkan [G, G] ⊆ ker(φ) lalu terapkan Bab 11B–C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan semua homomorfisme φ : S₃ → ℤ₆ menggunakan sifat faktor abelianisasi. Langkah 1: Karena ℤ₆ abelian, setiap homomorfisme φ : S₃ → ℤ₆ memenuhi [S₃, S₃] = A₃ ⊆ ker(φ). Langkah 2: Dengan Bab 11B–C, himpunan Hom(S₃, ℤ₆) berkorespondensi satu-satu dengan Hom(S₃/A₃, ℤ₆) ≅ Hom(ℤ₂, ℤ₆). Di ℤ₆, unsur yang ordenya membagi 2 hanyalah 0 dan 3. Hasil akhir: Hanya ada tepat 2 homomorfisme S₃ → ℤ₆, yaitu φ₀(σ) = 0 dan φ₁(σ) = 0 jika σ ∈ A₃, φ₁(σ) = 3 jika σ ∉ A₃. Verifikasi: Cek φ₁((1 2)(2 3)) = φ₁((1 2 3)) = 0, sama dengan φ₁((1 2)) + φ₁((2 3)) = 3 + 3 = 6 ≡ 0 (mod 6). Latihan: Tentukan banyaknya homomorfisme dari D₄ ke ℤ₁₂ dengan memfaktorkan melalui D₄/[D₄, D₄] ≅ ℤ₂ × ℤ₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 tentang abelianisasi; diagnosis kesalahan umum saat bekerja dengan homomorfisme dan hasil bagi dibahas pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan Bab 11B–C dan Bab 16C–D menjadi alat hitung Hom(G, A) yang ampuh, sebelum masuk ke bab audit kesalahan di Bab 17. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §5.4 &amp; §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Menentukan kesalahan peta dan hasil bagi</h2></summary>

<p><strong>Catatan:</strong> Sebagian besar kesalahan pembuktian pada homomorfisme dan grup hasil bagi bersumber dari lima jebakan klasik yang dapat diaudit secara sistematis.</p>

  <details>
  <summary><h3>A. Rumus fungsi yang ambigu</h3></summary>

  <p><strong>Catatan:</strong> Menulis rumus pada koset atau kelas sisa tanpa membuktikan bebas wakil bisa menciptakan 'fungsi hantu' yang bernilai ganda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan memperbaiki kesalahan keterdefinisian baik pada calon homomorfisme yang didefinisikan lewat wakil koset.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam mengerjakan soal Teorema Isomorfisme, pembelajar sering menuliskan f(gN) = … berdasarkan intuisi tanpa mengecek apakah g₁N = g₂N menjamin f(g₁N) = f(g₂N). Bila gagal, fungsi tersebut tidak sah sejak langkah pertama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Calon pemetaan f : G/N → K dengan f(gN) = h(g) sah (well-defined) jika dan hanya jika n ∈ N ⇒ h(gn) = h(g) untuk semua g ∈ G dan n ∈ N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengaudit rumus calon f(gN) = h(g), substitusi dua wakil berbeda dari koset yang sama (misal g dan gn dengan n ∈ N, n ≠ e); jika h(g) ≠ h(gn), rumus ditolak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Audit klaim pemetaan f : ℤ/6ℤ → ℤ/4ℤ yang didefinisikan oleh f(x + 6ℤ) = x + 4ℤ. Langkah 1: Uji dua wakil dari koset 1 + 6ℤ, yaitu x₁ = 1 dan x₂ = 7 (sebab 7 − 1 = 6 ∈ 6ℤ). Langkah 2: Hitung f(1 + 6ℤ) = 1 + 4ℤ dan f(7 + 6ℤ) = 7 + 4ℤ = 3 + 4ℤ. Hasil akhir: Karena 1 + 4ℤ ≠ 3 + 4ℤ, rumus tersebut cacat (tidak terdefinisi baik) dan bukan fungsi. Untuk membuatnya sah ke ℤ/4ℤ, pengali k pada kx + 4ℤ harus memenuhi 6k ≡ 0 (mod 4), yakni k genap (seperti f(x + 6ℤ) = 2x + 4ℤ). Verifikasi: Untuk f_baru(x + 6ℤ) = 2x + 4ℤ, wakil 1 memberi 2 + 4ℤ dan wakil 7 memberi 14 + 4ℤ = 2 + 4ℤ. Latihan: Audit calon pemetaan g : ℤ/9ℤ → ℤ/6ℤ dengan g(x + 9ℤ) = 3x + 6ℤ dan tentukan apakah ia terdefinisi baik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada audit kesalahan definisi fungsi lewat wakil; kesalahan menukar kernel dan kodomain dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperdalam kewaspadaan Bab 4E dan Bab 10B dalam bentuk daftar periksa kesalahan, dan dilanjutkan oleh audit kernel-kodomain di subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1.</p>

  </details>

  <details>
  <summary><h3>B. Kernel dan kodomain tertukar</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan mengira Im(φ) ≅ ker(φ) atau menyebut ker(φ) terletak di kodomain K langsung terdeteksi lewat pemeriksaan tipe himpunan dan uji ukuran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan letak himpunan ker(φ) ⊆ G dengan Im(φ) ⊆ K serta mengoreksi kesalahan penulisan G/Im(φ) ≅ ker(φ).</p>

  <h4>Poin bahasan</h4>
  <p>Pada homomorfisme φ : G → K, kernel adalah subgrup normal di domain G, sedangkan citra adalah subgrup di kodomain K. Menukar kedua posisi ini membuat penulisan hasil bagi tidak bermakna atau menghasilkan orde yang bertentangan dengan |G| = |ker(φ)| · |Im(φ)|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada φ : G → K, berlaku ker(φ) ⊴ G dan Im(φ) ≤ K, sehingga Teorema Pertama selalu berbunyi G/ker(φ) ≅ Im(φ), bukan G/Im(φ) ≅ ker(φ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga hal: (1) apakah penyebut hasil bagi benar-benar subset dari G; (2) apakah kodomain isomorfisme benar-benar subset dari K; (3) apakah |G| / |penyebut| = |ruas kanan|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Audit pernyataan berikut untuk φ : ℤ₁₂ → ℤ₄ dengan φ(x) = x mod 4: 'Karena citranya ℤ₄ dan kernelnya berorde 3, maka ℤ₁₂/ℤ₄ ≅ {0, 4, 8}'. Langkah 1: Periksa letak himpunan: ℤ₄ = {0, 1, 2, 3} bukanlah subgrup dari ℤ₁₂ (meski ukurannya 4, 3 + 3 = 6 ≡ 2 ∉ ℤ₄ di ℤ₁₂), sehingga penulisan ℤ₁₂/ℤ₄ tidak sah. Langkah 2: Periksa Teorema Pertama yang benar: ker(φ) = {0, 4, 8} ⊴ ℤ₁₂ dan Im(φ) = ℤ₄, sehingga ℤ₁₂/{0, 4, 8} ≅ ℤ₄. Hasil akhir: Klaim awal tertukar antara kernel dan citra; bentuk yang benar berorde 12/3 = 4. Verifikasi: Pada hasil bagi yang benar, 12/3 = 4 cocok dengan |ℤ₄| = 4. Latihan: Audit klaim untuk φ : S₃ → {−1, 1} bahwa 'S₃/{−1, 1} ≅ A₃' dan tuliskan pernyataan yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus mengaudit tertukarnya domain/kodomain antara kernel dan citra; kesalahan mengasumsikan citra normal di K dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Bab 3E dan Bab 10D dengan perspektif diagnosis kesalahan dan berlanjut ke audit normalitas citra pada subbab C. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

  <details>
  <summary><h3>C. Normalitas citra tanpa surjektivitas</h3></summary>

  <p><strong>Catatan:</strong> Banyak bukti keliru mengasumsikan Im(φ) selalu normal di kodomain K sehingga berani membentuk grup hasil bagi K/Im(φ) (kokernel) tanpa bukti normalitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dengan contoh penyangkal bahwa Im(φ) tidak selalu normal di K dan mengecek syarat tambahan yang diperlukan sebelum menulis K/Im(φ).</p>

  <h4>Poin bahasan</h4>
  <p>Pada ruang vektor dan grup abelian, setiap subruang atau subgrup otomatis normal sehingga grup hasil bagi K/Im(φ) selalu ada. Namun pada grup non-abelian umum, Im(φ) hanya dijamin sebagai subgrup biasa dari K, bukan subgrup normal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ : G → K adalah homomorfisme grup non-abelian, maka Im(φ) ≤ K, namun belum tentu Im(φ) ⊴ K; penulisan K/Im(φ) tidak sah kecuali K abelian atau Im(φ) terbukti normal di K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah Im(φ) stabil di bawah konjugasi oleh unsur-unsur K di luar Im(φ); jika terdapat k ∈ K dan y ∈ Im(φ) dengan kyk⁻¹ ∉ Im(φ), maka K/Im(φ) tidak ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Audit klaim bahwa penyertaan φ : ℤ₂ → S₃ dengan φ(0) = () dan φ(1) = (1 2) menghasilkan grup hasil bagi S₃/Im(φ) berorde 3. Langkah 1: Hitung Im(φ) = {(), (1 2)} ≤ S₃. Langkah 2: Konjugasikan (1 2) ∈ Im(φ) oleh unsur (1 3) ∈ S₃: (1 3)(1 2)(1 3) = (2 3) ∉ Im(φ). Hasil akhir: Im(φ) tidak normal di S₃, sehingga 'grup hasil bagi S₃/Im(φ)' tidak terdefinisi (bukan grup). Verifikasi: Seperti dibuktikan di Bab 7B, perkalian koset kiri S₃/Im(φ) gagal karena tergantung wakil. Latihan: Berikan contoh homomorfisme φ : ℤ₂ → D₄ sehingga D₄/Im(φ) tidak terdefinisi sebagai grup, dan satu contoh lain φ' : ℤ₂ → D₄ sehingga D₄/Im(φ') terdefinisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan menganggap Im(φ) normal di K; kesalahan menyimpulkan isomorfisme hanya dari kesamaan orde atau sifat lokal dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mempertegas batas Bab 2B dan Bab 6D dalam konteks diagnosis kesalahan dan dilanjutkan ke audit isomorfisme tanpa peta di subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>D. Isomorfisme tanpa peta</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan orde, kesamaan status abelian, atau kesamaan komposisi subgrup berindeks sama belum cukup untuk menyimpulkan G ≅ K tanpa menunjukkan isomorfisme eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi klaim isomorfisme yang melompat tanpa membangun peta bijektif homomorfik dan menunjukkan dua grup tak isomorfik yang berbagi beberapa invarian.</p>

  <h4>Poin bahasan</h4>
  <p>Dua grup bisa sama-sama berorde 8, sama-sama non-abelian, dan bahkan sama-sama memiliki subgrup normal N yang isomorfik serta hasil bagi G/N yang isomorfik, tetapi G tetap tidak isomorfik dengan K (masalah ekstensi grup).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat invarian (orde grup, abelian/non-abelian, kesamaan N ⊴ G dan G/N) merupakan syarat perlu agar G ≅ K, tetapi bukan syarat cukup. Pembuktian G ≅ K wajib menyertakan isomorfisme eksplisit atau penerapan sah salah satu teorema isomorfisme.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengaudit klaim G ≅ K tanpa peta, periksa invarian yang lebih halus (jumlah unsur berorde 2 atau 4, pusat grup, atau eksponen) guna menemukan penyangkal; jika memang isomorfik, tuliskan rumus peta dan buktikan keempat syaratnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Audit klaim keliru berikut: 'D₄ dan Q₈ sama-sama berorde 8, non-abelian, berpusat ℤ₂, dan hasil baginya oleh pusat sama-sama V₄, maka D₄ ≅ Q₈'. Langkah 1: Hitung jumlah unsur berorde 2 di D₄: ada r², s, rs, r²s, r³s, yakni 5 unsur berorde 2. Langkah 2: Hitung jumlah unsur berorde 2 di Q₈: hanya −1 (1 unsur), karena ±i, ±j, ±k semuanya berorde 4. Hasil akhir: Klaim gugur; D₄ ≇ Q₈ meski memiliki orde, pusat, dan hasil bagi pusat yang identik. Verifikasi: Invarian orde unsur (Bab 9C) memisahkan keduanya secara mutlak. Latihan: Bandingkan ℤ₄ × ℤ₂ dengan ℤ₈ (keduanya abelian berorde 8 dan punya subgrup normal ℤ₂ dengan hasil bagi ℤ₄) lalu jelaskan mengapa keduanya tidak isomorfik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bahaya menyimpulkan isomorfisme tanpa peta; pemilihan strategi pembuktian di antara ketiga teorema isomorfisme dibahas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperdalam Bab 9C–D sebagai alat audit klaim isomorfisme dan membuka perbandingan strategis antar-teorema pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1 &amp; §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 6.</p>

  </details>

  <details>
  <summary><h3>E. Pilihan teorema isomorfisme</h3></summary>

  <p><strong>Catatan:</strong> Memilih teorema isomorfisme yang keliru sering memaksa pembuktian memutar yang tidak perlu atau melanggar syarat hipotesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih secara tepat antara Teorema Isomorfisme Pertama, Kedua, Ketiga, atau Korespondensi sesuai struktur masalah yang dihadapi.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap teorema isomorfisme memiliki pola input khas. Mengenali pola tersebut—apakah diberikan peta φ, pasangan H ≤ G dan N ⊴ G, atau rantai normal N ≤ H ≤ G—mempercepat penyelesaian sekaligus mencegah penggunaan hipotesis yang tidak tersedia.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Panduan pemilihan: (1) Teorema Pertama: menyederhanakan G/ker(φ) jika ada peta φ : G → K; (2) Teorema Kedua: membandingkan HN/N dengan H/(H ∩ N); (3) Teorema Ketiga: mereduksi (G/N)/(H/N) ke G/H bila N, H ⊴ G dan N ≤ H; (4) Korespondensi: mencacah atau menguji normalitas subgrup di G/N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi pola target soal terlebih dahulu, cek apakah seluruh syarat hipotesis teorema terpilih terpenuhi (terutama normalitas di G), lalu baru eksekusi langkah pembuktian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pilih teorema paling tepat untuk tiga masalah berikut: (a) Identifikasi (ℝ*, ·)/ℝ⁺; (b) Sederhanakan (ℤ/45ℤ)/(15ℤ/45ℤ); (c) Hitung |H ∩ A₄| jika H ≤ S₄ berorde 6 memuat transposisi. Langkah 1: Untuk (a), buat peta tanda φ(x) = x/|x| ∈ {−1, 1} dengan kernel ℝ⁺, lalu pakai Teorema Pertama ⇒ (ℝ*, ·)/ℝ⁺ ≅ ℤ₂. Untuk (b), kenali rantai normal 45ℤ ≤ 15ℤ ≤ ℤ, lalu pakai Teorema Ketiga ⇒ (ℤ/45ℤ)/(15ℤ/45ℤ) ≅ ℤ/15ℤ ≅ ℤ₁₅. Langkah 2: Untuk (c), H tidak termuat di A₄ sehingga H·A₄ = S₄; pakai Teorema Kedua ⇒ |H/(H ∩ A₄)| = |S₄/A₄| = 2, sehingga |H ∩ A₄| = 6/2 = 3. Hasil akhir: Masing-masing masalah selesai dalam dua baris dengan teorema yang sesuai. Verifikasi: Pada (c), contoh konkretnya H = S₃ ≤ S₄ berorde 6 dengan H ∩ A₄ = A₃ berorde 3. Latihan: Tentukan teorema mana yang paling tepat untuk membuktikan bahwa setiap subgrup di D₄ yang memuat ⟨r²⟩ berindeks 1, 2, atau 4 dan semuanya normal di D₄.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 tentang diagnosis kesalahan dan strategi teorema; studi kasus menyeluruh dari awal hingga akhir dirangkum pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mengintegrasikan Bab 10, 12, 13, dan 14 menjadi matriks keputusan sebelum diterapkan pada studi kasus lengkap pada Bab 18. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sertifikat homomorfisme berhingga yang lengkap</h2></summary>

<p><strong>Catatan:</strong> Seluruh alat pada Buku 14—peta, kernel, citra, proyeksi, hasil bagi, korespondensi, dan orde unsur—diuji bersama pada satu studi kasus utuh tanpa melompati satu pun verifikasi.</p>

  <details>
  <summary><h3>A. Peta penggandaan pada ℤ₁₂</h3></summary>

  <p><strong>Catatan:</strong> Studi kasus dimulai dengan menguji kelayakan homomorfisme μ₄ : ℤ₁₂ → ℤ₁₂, μ₄(x) = 4x mod 12, beserta kernel dan citranya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keterdefinisian baik, sifat homomorfisme, kernel, dan citra dari peta penggandaan μ₄ : ℤ₁₂ → ℤ₁₂.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan satu peta konkret di seluruh Bab 18 memungkinkan setiap teorema pada Buku 14 diverifikasi angka demi angka. Pada μ₄(x) = 4x mod 12, domain dan kodomain identik tetapi peta tidak bijektif sehingga menghasilkan kernel dan citra nontrivial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Didefinisikan μ₄ : ℤ₁₂ → ℤ₁₂ oleh μ₄(x) = 4x mod 12. Peta ini memenuhi 4(x + y) ≡ 4x + 4y (mod 12) dan 12·4 ≡ 0 (mod 12).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keterdefinisian baik lewat x ≡ y (mod 12) ⇒ 4x ≡ 4y (mod 12), verifikasi homomorfisme, lalu hitung seluruh nilai μ₄(0) s.d. μ₄(11) untuk mendata ker(μ₄) dan Im(μ₄).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung lengkap ker(μ₄) dan Im(μ₄) untuk μ₄ : ℤ₁₂ → ℤ₁₂, μ₄(x) = 4x mod 12. Langkah 1: Hitung nilai keluaran: μ₄(0)=0, μ₄(1)=4, μ₄(2)=8, μ₄(3)=0, μ₄(4)=4, μ₄(5)=8, dan berulang setiap kelipatan 3 hingga μ₄(11)=8. Langkah 2: Kumpulkan pemetaan ke 0 dan himpunan seluruh keluaran: ker(μ₄) = {0, 3, 6, 9} = ⟨3⟩ (berorde 4) dan Im(μ₄) = {0, 4, 8} = ⟨4⟩ (berorde 3). Hasil akhir: μ₄ adalah homomorfisme terdefinisi baik dengan |ker(μ₄)| = 4 dan |Im(μ₄)| = 3. Verifikasi: Rumus ukuran Bab 3E terpenuhi: |ker(μ₄)| · |Im(μ₄)| = 4 · 3 = 12 = |ℤ₁₂|. Latihan: Lakukan perhitungan lengkap yang sama untuk peta penggandaan μ₆ : ℤ₁₈ → ℤ₁₈ dengan μ₆(x) = 6x mod 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyiapan data dasar peta μ₄; konstruksi peta faktor dan pembuktian isomorfisme pada μ₄ dibahas pada subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mengintegrasikan Bab 1, Bab 2, Bab 3, dan Bab 4 pada satu objek tunggal dan langsung diteruskan ke pemfaktoran hasil bagi di subbab B. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1.</p>

  </details>

  <details>
  <summary><h3>B. Isomorfisme faktor penggandaan</h3></summary>

  <p><strong>Catatan:</strong> Dari μ₄ : ℤ₁₂ → ℤ₁₂ terbentuk peta faktor μ̄₄ : ℤ₁₂/⟨3⟩ → ⟨4⟩ yang teruji bebas wakil, homomorfik, dan bijektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel lengkap peta faktor μ̄₄ : ℤ₁₂/⟨3⟩ → ⟨4⟩ dan memverifikasi Teorema Isomorfisme Pertama secara eksplisit.</p>

  <h4>Poin bahasan</h4>
  <p>Setelah ker(μ₄) = ⟨3⟩ dan Im(μ₄) = ⟨4⟩ diperoleh, langkah berikutnya adalah mendaftar semua koset di ℤ₁₂/⟨3⟩ dan mencocokkannya satu-satu dengan unsur di ⟨4⟩ untuk memverifikasi pelestarian operasi secara langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta faktor μ̄₄ : ℤ₁₂/⟨3⟩ → ⟨4⟩ didefinisikan oleh μ̄₄(x + ⟨3⟩) = 4x mod 12, membentuk isomorfisme ℤ₁₂/⟨3⟩ ≅ ⟨4⟩ ≅ ℤ₃.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar ketiga koset dari ⟨3⟩ = {0, 3, 6, 9} di ℤ₁₂, uji dua wakil berbeda per koset, hitung nilai μ̄₄ masing-masing koset, lalu bandingkan tabel penjumlahan koset dengan tabel penjumlahan di ⟨4⟩.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Verifikasi eksplisit isomorfisme μ̄₄ : ℤ₁₂/⟨3⟩ → {0, 4, 8}. Langkah 1: Ketiga koset adalah C₀ = 0 + ⟨3⟩ = {0, 3, 6, 9}, C₁ = 1 + ⟨3⟩ = {1, 4, 7, 10}, dan C₂ = 2 + ⟨3⟩ = {2, 5, 8, 11}. Nilai peta faktor: μ̄₄(C₀) = 0, μ̄₄(C₁) = 4 (cek wakil lain: 4·7 = 28 ≡ 4 mod 12), dan μ̄₄(C₂) = 8 (cek wakil lain: 4·11 = 44 ≡ 8 mod 12). Langkah 2: Uji operasi C₁ + C₂ = (1 + 2) + ⟨3⟩ = C₀: μ̄₄(C₀) = 0, sama dengan μ̄₄(C₁) + μ̄₄(C₂) = 4 + 8 = 12 ≡ 0 (mod 12); dan C₂ + C₂ = C₁: μ̄₄(C₁) = 4, sama dengan 8 + 8 = 16 ≡ 4 (mod 12). Hasil akhir: μ̄₄ adalah isomorfisme eksplisit dari ℤ₁₂/⟨3⟩ ke ⟨4⟩. Verifikasi: Baik domain maupun kodomain berorde 3 dengan setiap unsur tak identitas berorde 3. Latihan: Susun verifikasi tabel koset serupa untuk peta faktor μ̄₆ : ℤ₁₈/⟨3⟩ → ⟨6⟩ dari μ₆(x) = 6x mod 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas isomorfisme faktor pada μ₄; pelacakan korespondensi subgrup melalui citra dan prapeta pada μ₄ dibahas pada subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan Bab 10A–D secara menyeluruh pada data subbab A dan menyiapkan analisis subgrup pada subbab C. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3.</p>

  </details>

  <details>
  <summary><h3>C. Subgrup citra dan prapeta</h3></summary>

  <p><strong>Catatan:</strong> Pada μ₄ : ℤ₁₂ → ℤ₁₂, prapeta suatu subgrup di Im(μ₄) selalu merupakan subgrup di ℤ₁₂ yang memuat ker(μ₄) = ⟨3⟩, mengonfirmasi Teorema Korespondensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung citra langsung dan prapeta seluruh subgrup ℤ₁₂ di bawah μ₄ serta memverifikasi rumus μ₄⁻¹(μ₄(H)) = H + ker(μ₄).</p>

  <h4>Poin bahasan</h4>
  <p>Menguji seluruh subgrup ℤ₁₂ yang berjumlah 6 buah (⟨1⟩, ⟨2⟩, ⟨3⟩, ⟨4⟩, ⟨6⟩, ⟨0⟩) di bawah μ₄ memperlihatkan secara gamblang perbedaan antara subgrup yang memuat kernel (yang pulih utuh saat ditarik balik) dan subgrup yang tidak memuat kernel (yang membengkak menjadi H + ⟨3⟩).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap H ≤ ℤ₁₂, berlaku μ₄(H) ≤ ⟨4⟩ dan μ₄⁻¹(μ₄(H)) = H + ⟨3⟩. Korespondensi satu-satu hanya terjadi antara {⟨3⟩, ℤ₁₂} dengan {{0}, ⟨4⟩}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap pembagi d | 12, hitung μ₄(⟨d⟩) dengan mengalikan pembangkitnya dengan 4 mod 12, lalu cari seluruh x ∈ ℤ₁₂ yang memenuhi 4x mod 12 ∈ μ₄(⟨d⟩).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung citra dan prapeta dari subgrup H₁ = ⟨2⟩ = {0, 2, 4, 6, 8, 10} dan H₂ = ⟨3⟩ = {0, 3, 6, 9} di bawah μ₄(x) = 4x mod 12. Langkah 1: Untuk H₁ = ⟨2⟩: μ₄(2) = 8, μ₄(4) = 4, μ₄(6) = 0, sehingga μ₄(⟨2⟩) = {0, 4, 8} = ⟨4⟩. Prapeta μ₄⁻¹(⟨4⟩) = ℤ₁₂ = ⟨2⟩ + ⟨3⟩ ≠ ⟨2⟩ karena gcd(2, 3) = 1. Langkah 2: Untuk H₂ = ⟨3⟩: μ₄(⟨3⟩) = {0}, dan prapeta μ₄⁻¹({0}) = ⟨3⟩ = H₂ karena ⟨3⟩ memuat ker(μ₄). Hasil akhir: Terverifikasi μ₄⁻¹(μ₄(H₁)) = ℤ₁₂ = H₁ + ker(μ₄) sedangkan μ₄⁻¹(μ₄(H₂)) = H₂. Verifikasi: Untuk H₃ = ⟨4⟩ = {0, 4, 8}, μ₄(⟨4⟩) = {0, 4, 8} dan prapetanya kembali ke ℤ₁₂ = ⟨4⟩ + ⟨3⟩. Latihan: Hitung μ₄(⟨6⟩) dan μ₄⁻¹(μ₄(⟨6⟩)) lalu bandingkan hasilnya dengan ⟨6⟩ + ⟨3⟩.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas korespondensi subgrup dan rumus penarikan balik pada μ₄; perhitungan orde unsur di hasil bagi ℤ₁₂/⟨3⟩ dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menguji Bab 2E dan Bab 12A–C pada contoh penuh dan dilanjutkan ke pemeriksaan orde unsur pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 10.</p>

  </details>

  <details>
  <summary><h3>D. Pangkat dalam hasil bagi penggandaan</h3></summary>

  <p><strong>Catatan:</strong> Orde setiap koset di ℤ₁₂/⟨3⟩ cocok tepat dengan orde citranya di ⟨4⟩ di bawah isomorfisme μ̄₄, dan selalu membagi orde wakilnya di ℤ₁₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung orde setiap koset di ℤ₁₂/⟨3⟩ menggunakan definisi orde hasil bagi dan mencocokkannya dengan orde citra di bawah μ̄₄.</p>

  <h4>Poin bahasan</h4>
  <p>Pada Bab 8E dan Bab 9C dibahas dua hal terpisah: orde koset gN dihitung dari pangkat terkecil yang masuk ke N, dan isomorfisme mempertahankan orde unsur. Di sini keduanya diuji bersamaan pada ℤ₁₂/⟨3⟩ dan ⟨4⟩.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap koset x + ⟨3⟩ ∈ ℤ₁₂/⟨3⟩, ord(x + ⟨3⟩) = min{k ≥ 1 : kx ∈ ⟨3⟩} = ord(μ̄₄(x + ⟨3⟩)) di ⟨4⟩, dan ord(x + ⟨3⟩) | ord(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk masing-masing koset C₀, C₁, C₂, hitung kelipatan k·x mod 12 sampai pertama kali masuk ke {0, 3, 6, 9}, lalu bandingkan k tersebut dengan orde μ̄₄(C_i) di {0, 4, 8} ≤ ℤ₁₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung dan bandingkan orde seluruh unsur di ℤ₁₂/⟨3⟩ dan di ⟨4⟩ ≤ ℤ₁₂. Langkah 1: Untuk C₀ = 0 + ⟨3⟩: 1·0 = 0 ∈ ⟨3⟩ ⇒ ord(C₀) = 1, cocok dengan ord(0) = 1. Untuk C₁ = 1 + ⟨3⟩: 1·1 = 1 ∉ ⟨3⟩, 2·1 = 2 ∉ ⟨3⟩, 3·1 = 3 ∈ ⟨3⟩ ⇒ ord(C₁) = 3 (dan 3 membagi ord(1) = 12). Di kodomain, μ̄₄(C₁) = 4 dengan 1·4=4, 2·4=8, 3·4=12≡0 ⇒ ord(4) = 3. Langkah 2: Untuk C₂ = 2 + ⟨3⟩ (pakai wakil 2 yang berorde 6 di ℤ₁₂): 1·2=2 ∉ ⟨3⟩, 2·2=4 ∉ ⟨3⟩, 3·2=6 ∈ ⟨3⟩ ⇒ ord(C₂) = 3 (dan 3 membagi ord(2) = 6). Citra μ̄₄(C₂) = 8 juga berorde 3 karena 3·8 = 24 ≡ 0 (mod 12). Hasil akhir: Orde ketiga koset (1, 3, 3) identik dengan orde citranya (1, 3, 3) dan selalu membagi orde wakilnya. Verifikasi: Coba wakil lain di C₂ yaitu x = 8 (berorde 3 di ℤ₁₂): 3 membagi 3, dan ord(8 + ⟨3⟩) tetap 3. Latihan: Hitung orde semua koset di ℤ₁₈/⟨3⟩ untuk peta μ₆ dan cocokkan dengan orde citranya di ⟨6⟩ ≤ ℤ₁₈.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus memverifikasi orde unsur hasil bagi dan invarian orde; penyusunan sertifikat penyelesaian akhir yang menyatukan seluruh tahap Bab 18 dirangkum pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini mempertemukan Bab 8E dan Bab 9C pada studi kasus μ₄ sebelum dirangkai menjadi sertifikat utuh pada subbab E. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 9–10; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §10.1.</p>

  </details>

  <details>
  <summary><h3>E. Rangkaian solusi tanpa lompatan</h3></summary>

  <p><strong>Catatan:</strong> Sertifikat homomorfisme lengkap memadukan verifikasi terdefinisi baik, kernel, citra, peta faktor, korespondensi subgrup, dan pemfaktoran tanpa satu pun celah logika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sertifikat audit lengkap untuk sebarang homomorfisme grup berhingga dari verifikasi definisi hingga identifikasi semua hasil bagi terkait.</p>

  <h4>Poin bahasan</h4>
  <p>Sebagai penutup Buku 14, subbab ini menetapkan daftar periksa akhir yang merangkum seluruh rantai pembuktian dari Bab 1 hingga Bab 17. Dengan mengikuti urutan verifikasi yang disiplin, tidak ada celah seperti fungsi tidak bebas wakil, kodomain terlalu besar, atau normalitas yang terlewat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat homomorfisme lengkap untuk φ : G → K berhingga mencakup 6 pos berurutan: (1) uji terdefinisi baik dan φ(ab) = φ(a)φ(b); (2) ker(φ) ⊴ G dan Im(φ) ≤ K serta |G| = |ker(φ)|·|Im(φ)|; (3) φ̄ : G/ker(φ) ≅ Im(φ); (4) korespondensi subgrup di atas ker(φ); (5) cek normalitas N ⊴ G jika memfaktorkan lewat G/N (N ⊆ ker(φ)); (6) verifikasi orde koset terhadap orde citra.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keenam pos secara berurutan pada satu berkas kerja tunggal, sertakan satu contoh wakil berbeda untuk uji bebas wakil, dan tutup dengan pengecekan konsistensi kardinalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Susun ringkasan sertifikat lengkap untuk proyeksi ganda π : ℤ₁₂ → ℤ₁₂/⟨6⟩ diikuti ψ : ℤ₁₂/⟨6⟩ → ℤ₁₂/⟨2⟩ (yaitu rantai normal ⟨6⟩ ≤ ⟨2⟩ ≤ ℤ₁₂). Langkah 1: Pos 1–3 untuk φ(x) = x mod 2: φ terdefinisi baik karena 2 | 12, ker(φ) = ⟨2⟩ = {0, 2, 4, 6, 8, 10} ⊴ ℤ₁₂ (berorde 6), Im(φ) = ℤ₂ (berorde 2), dan 6·2 = 12. Pos 4: Subgrup yang memuat ⟨6⟩ = {0, 6} adalah ⟨6⟩, ⟨3⟩, ⟨2⟩, ℤ₁₂ (4 subgrup), cocok dengan banyaknya subgrup di ℤ₁₂/⟨6⟩ ≅ ℤ₆. Langkah 2: Pos 5–6 (Teorema Ketiga): karena ⟨6⟩ ⊴ ℤ₁₂, ⟨2⟩ ⊴ ℤ₁₂, dan ⟨6⟩ ≤ ⟨2⟩, berlaku (ℤ₁₂/⟨6⟩)/(⟨2⟩/⟨6⟩) ≅ ℤ₁₂/⟨2⟩ ≅ ℤ₂, dengan |(ℤ₁₂/⟨6⟩)/(⟨2⟩/⟨6⟩)| = 6 / 3 = 2 = |ℤ₂|. Hasil akhir: Keenam pos sertifikat terverifikasi tuntas tanpa satu pun lompatan logika. Verifikasi: Unsur pembangkit 1 + ⟨6⟩ berorde 6 di ℤ₁₂/⟨6⟩ dipetakan ke 1 + ⟨2⟩ yang berorde 2 di ℤ₁₂/⟨2⟩ (2 membagi 6). Latihan: Susun sertifikat 6 pos yang sama untuk homomorfisme μ₆ : ℤ₁₈ → ℤ₁₈ beserta rantai normal ⟨9⟩ ≤ ⟨3⟩ ≤ ℤ₁₈.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 14 tentang homomorfisme, subgrup normal, hasil bagi, dan teorema isomorfisme; topik aksi grup, orbit, dan stabilizer dilanjutkan di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum seluruh Bab 1–18 Buku 14 dan menjadi jembatan resmi menuju pembahasan aksi grup sebagai homomorfisme ke grup permutasi pada Buku 15. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.1–3.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §11.1–11.2.</p>

  </details>

</details>
