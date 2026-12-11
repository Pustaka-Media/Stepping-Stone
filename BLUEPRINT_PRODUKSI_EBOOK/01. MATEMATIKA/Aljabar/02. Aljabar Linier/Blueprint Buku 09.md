<h1>Ruang Vektor dan Transformasi Linear: Basis, Kernel, dan Isomorfisme</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan buku:</strong> Buku ini membahas ruang vektor umum atas ℝ maupun ℂ, subruang, kombinasi linear, kebebasan linear, basis, dimensi, koordinat, jumlah langsung, transformasi linear beserta kernel dan ruang hasilnya, teorema rank–nullity, matriks representasi dan pergantian basis, isomorfisme, ruang quotient, ruang dual beserta annihilator, serta bekal hasil kali dalam real dan proyeksi ortogonal. Operasi matriks dasar, determinan, dan sistem persamaan linear telah dibahas pada Buku 08, sedangkan nilai eigen, diagonalisasi, dan bentuk kanonik dibahas pada buku lanjutan berikutnya.</p>

<details>
<summary><h2>Bab 1: Medan skalar dan aksioma ruang vektor</h2></summary>

<p><strong>Catatan:</strong> Bab ini beralih dari angka ke himpunan beroperasi eksplisit, menetapkan medan skalar, lalu merumuskan aksioma ruang vektor.</p>

  <details>
  <summary><h3>A. Menetapkan medan sebelum membahas vektor</h3></summary>

  <p><strong>Catatan:</strong> Dimensi dan basis bergantung pada medan skalar; himpunan yang sama dapat memiliki dimensi berbeda atas medan berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan skalar dari vektor dan menyatakan medan skalar suatu ruang vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Skalar berasal dari medan, sedangkan vektor ialah unsur himpunan beroperasi penjumlahan dan perkalian skalar. Medan lazimnya ℝ atau ℂ; kebebasan linear, basis, dan dimensi selalu relatif terhadap medan itu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan 𝔽 memiliki operasi tambah dan kali yang memenuhi aksioma medan, biasanya ℝ atau ℂ. Ruang vektor V atas 𝔽 memiliki operasi V × V → V dan 𝔽 × V → V yang memenuhi aksioma ruang vektor. Unsur 𝔽 disebut skalar, unsur V vektor; vektor tak harus berupa susunan bilangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan medan 𝔽, himpunan V, dan kedua operasinya; lalu periksa seluruh aksioma ruang vektor atas 𝔽.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan ℂ atas ℝ dan ℂ. Langkah 1: Atas ℝ, z = a + bi = a(1) + b(i), sehingga basis (1,i) berdimensi 2. Langkah 2: Atas ℂ, z = z(1), sehingga basis (1) berdimensi 1. Hasil akhir: Dimensi ℂ ialah 2 atas ℝ dan 1 atas ℂ. Verifikasi: a + bi = 0 memaksa a = b = 0; 1 membentang ℂ atas ℂ. Latihan: Nyatakan 3 + 2i sebagai kombinasi 1 dan i dengan koefisien real.</p>

  <h4>Batas Cakupan</h4>
  <p>Memakai sifat dasar medan, tanpa teori medan umum; ℂ dibahas melalui aljabar dasar, bukan analisis kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Medan menentukan dimensi dan basis, serta operasi skalar mendasari transformasi linear. Sumber: <em>Introduction to Linear Algebra</em>, Gilbert Strang, edisi ke-5 (2016), §3.1; <em>Linear Algebra and Its Applications</em>, David C. Lay, Steven R. Lay, dan Judi J. McDonald, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>B. Aksioma penjumlahan vektor</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penjumlahan berarti menguji seluruh aksiomanya, bukan hanya penutupan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa aksioma penjumlahan tanpa bergantung pada bentuk koordinat vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Penjumlahan tertutup, asosiatif, dan komutatif; terdapat vektor nol dan setiap vektor memiliki lawan aditif. Sifat-sifat ini berlaku bagi semua unsur terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk u,v,w ∈ V, berlaku u + v ∈ V, (u + v) + w = u + (v + w), dan u + v = v + u. Ada 0_V ∈ V dengan v + 0_V = v, serta −v ∈ V dengan v + (−v) = 0_V. Vektor nol 0_V berbeda dari skalar nol 0_𝔽.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa penutupan, asosiativitas, komutativitas, identitas, dan lawan aditif pada V; bedakan 0_V dari 0_𝔽 berdasarkan himpunan asalnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji penjumlahan komponen pada ℝ². Langkah 1: u = (1,2), v = (3,−2), maka u + v = (4,0) ∈ ℝ². Langkah 2: 0_ℝ² = (0,0) dan −u = (−1,−2), sehingga u + (−u) = (0,0). Hasil akhir: Penjumlahan tertutup, memiliki nol dan lawan. Verifikasi: Asosiativitas dan komutativitas berlaku per komponen karena berlaku di ℝ. Latihan: Tentukan nol dan lawan dari (−3,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas aksioma penjumlahan; contoh yang memenuhi sifat tersebut belum membuktikan seluruh aksioma ruang vektor.</p>

  <h4>Keterkaitan</h4>
  <p>Penjumlahan yang diwarisi dari ruang induk memudahkan pemeriksaan subruang. Sumber: <em>Introduction to Linear Algebra</em>, Gilbert Strang, edisi ke-5 (2016), §3.1; <em>Linear Algebra and Its Applications</em>, David C. Lay, Steven R. Lay, dan Judi J. McDonald, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>C. Aksioma perkalian skalar</h3></summary>

  <p><strong>Catatan:</strong> Hukum distributif terhadap penjumlahan vektor dan skalar melibatkan operasi berbeda, sehingga perlu dibedakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa aksioma perkalian skalar dan membedakan kedua hukum distributifnya.</p>

  <h4>Poin bahasan</h4>
  <p>Perkalian skalar tertutup, kompatibel dengan perkalian medan, dan skalar satu bertindak sebagai identitas. Distributivitas berlaku terhadap penjumlahan vektor maupun penjumlahan skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a,b ∈ 𝔽 dan u,v ∈ V, berlaku av ∈ V, 1_𝔽v = v, a(bv) = (ab)v, a(u + v) = au + av, dan (a + b)v = av + bv. Di sini 1_𝔽 ialah identitas perkalian medan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa penutupan, identitas skalar satu, kompatibilitas dengan perkalian medan, lalu uji terpisah kedua hukum distributif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji distributivitas di ℝ², u = (1,0), v = (0,1), a = 2, b = 3. Langkah 1: 2(u + v) = (2,2) = 2u + 2v. Langkah 2: (2 + 3)u = (5,0) = 2u + 3u. Hasil akhir: Kedua hukum terpenuhi pada contoh. Verifikasi: Kedua sisi tiap persamaan sama per komponen; secara umum operasi ℝ² mewarisi hukum ℝ. Latihan: Bandingkan 3((1,−2) + (2,1)) dengan 3(1,−2) + 3(2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh mengilustrasikan, bukan membuktikan aksioma umum; penutupan tetap perlu diperiksa dari definisi himpunan dan operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Aksioma ini mendasari kombinasi linear dan pemeriksaan linearitas pemetaan. Sumber: <em>Introduction to Linear Algebra</em>, Gilbert Strang, edisi ke-5 (2016), §3.1; <em>Linear Algebra</em>, Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, edisi ke-5 (2019), §1.2.</p>

  </details>

  <details>
  <summary><h3>D. Polinomial, matriks, dan fungsi sebagai vektor</h3></summary>

  <p><strong>Catatan:</strong> Objek berlainan bentuk dapat memenuhi aksioma yang sama tanpa identik secara literal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali polinomial, matriks, dan fungsi sebagai vektor bila operasinya memenuhi aksioma ruang vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Vektor tak terbatas pada rangkap bilangan. Polinomial berderajat paling tinggi dua, matriks berukuran tetap, dan fungsi bernilai di medan dapat dijumlahkan serta dikalikan skalar; operasi fungsi ditetapkan titik demi titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan 𝔽, P₂(𝔽) = {a + bt + ct² : a,b,c ∈ 𝔽}, termasuk polinomial nol; M₂×₂(𝔽) memuat matriks 2 × 2 berentri di 𝔽. Untuk f,g : S → 𝔽, definisikan (f + g)(s) = f(s) + g(s) dan (af)(s) = af(s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan bentuk unsur, medan koefisien, operasi, dan vektor nol; periksa penutupan serta aksioma melalui koefisien, entri matriks, atau nilai fungsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung jumlah polinomial di P₂(ℝ) dan kalikan matriks identitas dengan 2. Langkah 1: (1 + t) + (2 − t + t²) = 3 + t². Langkah 2: 2[[1,0],[0,1]] = [[2,0],[0,2]]. Hasil akhir: Kedua hasil tetap di himpunan masing-masing. Verifikasi: Derajat hasil paling tinggi dua; matriks tetap 2 × 2 berentri real. Latihan: Hitung (2t − 1) + (t² + 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengenalkan operasi dasar pada polinomial, matriks, dan fungsi; diferensiasi, integrasi, serta teori matriks lanjutan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ruang berlainan bentuk menjadi landasan kombinasi linear, basis, dan dimensi. Sumber: <em>Linear Algebra</em>, Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, edisi ke-5 (2019), §1.2; <em>Linear Algebra and Its Applications</em>, David C. Lay, Steven R. Lay, dan Judi J. McDonald, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>E. Akibat aksioma dan contoh bukan ruang</h3></summary>

  <p><strong>Catatan:</strong> Satu saksi pelanggaran cukup menolak ruang vektor; pembuktian bahwa himpunan merupakan ruang menuntut seluruh aksioma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan 0_𝔽v = 0_V dan menolak kandidat ruang melalui satu pelanggaran aksioma.</p>

  <h4>Poin bahasan</h4>
  <p>Aksioma menghasilkan identitas, termasuk hasil perkalian skalar nol dengan vektor, melalui distributivitas dan pembatalan. Untuk menolak kandidat ruang, cukup tunjukkan satu unsur atau operasi yang melanggar aksioma.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk v ∈ V, distributivitas memberi 0_𝔽v = (0_𝔽 + 0_𝔽)v = 0_𝔽v + 0_𝔽v. Menambahkan lawan aditif 0_𝔽v pada kedua sisi menghasilkan 0_𝔽v = 0_V; 0_𝔽 skalar nol, sedangkan 0_V vektor nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan aksioma yang diuji, gunakan hukum terkait dan pembatalan; untuk menolak kandidat, cari saksi kegagalan penutupan atau aksioma lain. Satu saksi cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau W = {(x,y) ∈ ℝ² : x &gt; 0} dengan operasi standar. Langkah 1: v = (1,0) ∈ W dan −1 ∈ ℝ. Langkah 2: (−1)v = (−1,0) ∉ W. Hasil akhir: W bukan ruang vektor atas ℝ, sebab tidak tertutup terhadap perkalian skalar. Verifikasi: Satu pelanggaran aksioma sudah cukup. Latihan: Tunjukkan {(x,y) ∈ ℝ² : x + y = 1} tak memuat (0,0); simpulkan apakah ia ruang vektor.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan bergantung pada himpunan dan operasinya; perubahan salah satunya menghasilkan struktur berbeda. Tidak mengklasifikasikan semua himpunan bukan ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Saksi kegagalan membantu membedakan ruang vektor dari himpunan afin dan menguji subruang. Sumber: <em>Linear Algebra</em>, Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, edisi ke-5 (2019), §1.2; <em>Linear Algebra and Its Applications</em>, David C. Lay, Steven R. Lay, dan Judi J. McDonald, edisi ke-5 (2016), §4.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Subruang dan kendala homogen</h2></summary>

<p><strong>Catatan:</strong> Uji subruang memakai operasi warisan; kendala homogen menghasilkan subruang, sedangkan kendala nonhomogen umumnya menghasilkan himpunan afin.</p>

  <details>
  <summary><h3>A. Uji subruang dengan kombinasi dua vektor</h3></summary>

  <p><strong>Catatan:</strong> Syarat tidak kosong mencegah penutupan yang berlaku secara hampa pada himpunan kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji subruang dengan kriteria kombinasi linear dua vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Pada himpunan tak kosong, kriteria ini merangkum penutupan penjumlahan dan perkalian skalar; aksioma lain diwarisi dari ruang induk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan 𝔽 dan ruang vektor V atas 𝔽, U≤V jika U⊆V, U≠∅, dan au+bv∈U bagi u,v∈U serta a,b∈𝔽.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan U tak kosong. Ambil u,v∈U dan a,b∈𝔽 sembarang, lalu buktikan au+bv∈U; aksioma lain diwarisi dari V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: U={(x,y)∈ℝ²:x+y=0}. Langkah 1: (0,0)∈U. Langkah 2: Untuk u=(r,−r), v=(s,−s), au+bv=(ar+bs,−ar−bs)∈U. Hasil akhir: U≤ℝ². Verifikasi: 2(1,−1)+3(2,−2)=(8,−8)∈U. Latihan: Buktikan {(x,y,z):x−2y+z=0}≤ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>U memakai operasi V dan skalar dari medan 𝔽 yang sama; aksioma ruang vektor tidak diulang.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini berlaku pada ruang nol dan ruang kolom pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>B. Sistem homogen sebagai subruang</h3></summary>

  <p><strong>Catatan:</strong> Homogenitas menjamin penutupan kombinasi linear solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan solusi sistem homogen merupakan subruang.</p>

  <h4>Poin bahasan</h4>
  <p>Ruas kanan nol membuat vektor nol solusi; kombinasi linear solusi tetap memenuhi sistem. Jadi, himpunan solusi adalah subruang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A∈M_{m×n}(𝔽), N(A)={x∈𝔽ⁿ:Ax=0}. Karena A0=0 dan A(ax+by)=aAx+bAy, N(A)≤𝔽ⁿ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis Ax=0. Karena 0 solusi dan A(ax+by)=aAx+bAy=0 untuk Ax=Ay=0, himpunan solusi merupakan subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: U={(x₁,x₂,x₃):x₁+x₂+x₃=0}. Langkah 1: u=(1,−1,0), v=(0,1,−1)∈U. Langkah 2: u+v=(1,0,−1)∈U. Hasil akhir: U≤ℝ³. Verifikasi: jumlah koordinat au+bv ialah a·0+b·0=0. Latihan: Buktikan solusi x₁−x₂+2x₃=0 membentuk subruang ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas struktur solusi homogen, bukan eliminasi; ruas kanan tak nol menghasilkan himpunan afin.</p>

  <h4>Keterkaitan</h4>
  <p>Parameterisasi ruang nol membantu menentukan basis dan dimensi serta mengaitkannya dengan pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>C. Himpunan afin yang bukan subruang</h3></summary>

  <p><strong>Catatan:</strong> Solusi bukan otomatis ruang vektor; sifatnya bergantung pada homogenitas kendala.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan solusi nonhomogen dari subruang dan mengenali subruang arahnya.</p>

  <h4>Poin bahasan</h4>
  <p>Solusi nonhomogen tak kosong adalah translasi ruang solusi homogen terkait. Jika ruas kanan tak nol, nol bukan solusi; selisih dua solusi memenuhi sistem homogen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk linear tak nol ℓ:V→𝔽 dan c≠0, S={v:ℓ(v)=c} bukan subruang karena 0∉S. Jika x₀∈S, maka S=x₀+ker(ℓ), himpunan afin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah 0 memenuhi kendala. Kurangkan persamaan dua solusi untuk memperoleh kendala homogen; jika x₀ solusi, tulis semua solusi sebagai x₀ ditambah solusi homogen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: S={(x,y):x+y=1}. Langkah 1: (1,0),(0,1)∈S. Langkah 2: (0,0)∉S, sedangkan (1,0)−(0,1)=(1,−1) memenuhi x+y=0. Hasil akhir: S bukan subruang dan S=(1,0)+{(t,−t):t∈ℝ}. Verifikasi: (1+t)+(−t)=1. Latihan: Nyatakan 2x−y=3 sebagai translasi solusi homogen terkait.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas himpunan afin berkendala linear, bukan geometri afin umum; himpunan kosong juga bukan subruang.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan solusi nonhomogen dan homogen mendasari pemahaman serat pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>D. Subruang polinomial dari syarat nilai</h3></summary>

  <p><strong>Catatan:</strong> Contoh ini menguji struktur ruang vektor fungsi tanpa kalkulus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan syarat nilai nol pada titik tetap menentukan subruang polinomial.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi pada titik tetap linear terhadap polinomial; jumlah dan kelipatan skalar polinomial bernilai nol di titik itu tetap bernilai nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P₂(𝔽) memuat polinomial berkoefisien di medan 𝔽 berderajat paling tinggi dua, termasuk nol. U={p∈P₂(𝔽):p(1)=0} adalah kernel evaluasi p↦p(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk p,q∈U dan a,b∈𝔽, (ap+bq)(1)=ap(1)+bq(1)=0. Polinomial nol memenuhi syarat; jadi U≤P₂(𝔽).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di P₂(ℝ), U={p:p(1)=0}. Langkah 1: p=1−t dan q=t²−t bernilai nol di 1. Langkah 2: p+q=1−2t+t² juga bernilai 0 di 1. Hasil akhir: p,q,p+q∈U dan U≤P₂(ℝ). Verifikasi: (ap+bq)(1)=0 untuk semua a,b∈ℝ. Latihan: Buktikan {p∈P₂(ℝ):p(−1)=0} subruang dan berikan unsur tak nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas satu syarat evaluasi tanpa turunan atau integral; polinomial nol termasuk P₂(𝔽).</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi adalah pemetaan linear dan syarat nilai nol membentuk ruang nol. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>E. Subruang matriks dengan kendala entri</h3></summary>

  <p><strong>Catatan:</strong> Matriks adalah anggota ruang vektor; kendala entri diuji dengan operasi matriks warisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan matriks simetris berukuran tetap membentuk subruang.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks harus berukuran sama. Karena (aA+bB)ᵀ=aAᵀ+bBᵀ, kombinasi linear matriks simetris tetap simetris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M₂(𝔽) ialah ruang matriks 2×2 berentri di medan 𝔽. Untuk S={A∈M₂(𝔽):Aᵀ=A}, berlaku S≤M₂(𝔽).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>0ᵀ=0. Jika A,B∈S dan a,b∈𝔽, maka (aA+bB)ᵀ=aAᵀ+bBᵀ=aA+bB; jadi S subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di M₂(ℝ), A=[[1,2],[2,3]], B=[[0,1],[1,0]]. Langkah 1: Aᵀ=A dan Bᵀ=B. Langkah 2: A+B=[[1,3],[3,3]]. Hasil akhir: A+B simetris dan berada di S. Verifikasi: (A+B)ᵀ=[[1,3],[3,3]]=A+B. Latihan: Buktikan matriks diagonal di M₂(ℝ) membentuk subruang.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas syarat Aᵀ=A, bukan nilai eigen atau definit matriks; ukuran semua matriks harus sama.</p>

  <h4>Keterkaitan</h4>
  <p>Subruang matriks simetris dapat dikaji melalui pembangun, basis, dan dimensi. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.2–§1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>F. Gabungan dua subruang tidak selalu subruang</h3></summary>

  <p><strong>Catatan:</strong> Gabungan biasa berbeda dari jumlah dua subruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan gabungan dua subruang tidak selalu subruang dan menentukan syarat tepatnya.</p>

  <h4>Poin bahasan</h4>
  <p>U∪W memuat anggota U atau W, tetapi belum tentu jumlahnya; kegagalan penutupan membantah sifat subruang. Gabungan dua subruang merupakan subruang tepat jika salah satunya termuat dalam yang lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U,W≤V, U∪W={x:x∈U atau x∈W}, sedangkan U+W={u+w:u∈U,w∈W}. Selalu U∪W⊆U+W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika u∈U, w∈W, tetapi u+w∉U∪W, penutupan gagal. Jika U∪W subruang dan U⊄W, pilih u∈U∖W. Untuk setiap w∈W, u+w∈U atau W; kemungkinan W memberi u∈W, kontradiksi. Maka u+w∈U dan w∈U, sehingga W⊆U. Jadi gabungan subruang tepat jika salah satunya termuat dalam yang lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², U={(x,0)}, W={(0,y)}. Langkah 1: (1,0)∈U dan (0,1)∈W. Langkah 2: Jumlahnya (1,1) bukan anggota U∪W. Hasil akhir: U∪W bukan subruang, sedangkan U+W=ℝ². Verifikasi: (1,1) tak memiliki koordinat nol. Latihan: Apakah gabungan {(x,0)} dan {(x,x)} subruang ℝ²? Jelaskan dengan syarat pemuatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas gabungan dan jumlah dua subruang; irisan dan jumlah langsung dikembangkan pada bab lain.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan gabungan dan jumlah membedakan himpunan tertutup dari ruang yang dibangun oleh beberapa subruang. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kombinasi linear dan span</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas span sebagai subruang terkecil yang memuat pembangkit serta membedakan keberadaan representasi dari keunikannya.</p>

  <details>
  <summary><h3>A. Kombinasi linear berhingga</h3></summary>

  <p><strong>Catatan:</strong> Kombinasi berhingga adalah operasi aljabar, bukan deret atau operasi topologis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun vektor sebagai kombinasi linear berhingga dalam ruang yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>Kombinasi linear berhingga memakai sejumlah hingga vektor dengan koefisien dari medan yang sama; hasilnya berada di ruang asal. Pembangkit boleh tak hingga, tetapi tiap kombinasi memakai sejumlah hingga anggotanya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(v_1,\ldots,v_n\in V\) atas \(\mathbb{F}\), \(a_1v_1+\cdots+a_nv_n\), dengan \(a_i\in\mathbb{F}\), adalah kombinasi linear berhingga; jumlah kosong bernilai \(0_V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan vektor dan koefisien, kalikan tiap vektor dengan koefisien, lalu jumlahkan menurut operasi \(V\). Pastikan hasil berada di ruang yang memuat vektor asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung \(2(1,0,1)+3(0,1,1)\). Langkah 1: \(2(1,0,1)=(2,0,2)\), \(3(0,1,1)=(0,3,3)\). Langkah 2: Jumlahkan menjadi \((2,3,5)\). Hasil akhir: \((2,3,5)\in\mathbb{R}^3\). Verifikasi: \((2+0,0+3,2+3)=(2,3,5)\). Latihan: Hitung \(4(1,0,1)-2(0,1,1)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kombinasi berhingga, bukan jumlah tak hingga, deret, atau konvergensi; pembangkit boleh tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Kombinasi berhingga mendasari definisi span dan pengujian keanggotaan pada subbab B–C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.A.</p>

  </details>

  <details>
  <summary><h3>B. Span sebagai subruang terkecil</h3></summary>

  <p><strong>Catatan:</strong> Sifat terkecil span adalah klaim inklusi yang perlu dibuktikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan span \(S\) adalah irisan subruang yang memuat \(S\).</p>

  <h4>Poin bahasan</h4>
  <p>\(\operatorname{span}(S)\) memuat kombinasi linear berhingga anggota \(S\), merupakan subruang yang memuat \(S\), dan termuat dalam setiap subruang yang memuatnya; karena itu span adalah subruang terkecil menurut inklusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(S\subseteq V\), \(\operatorname{span}(S)\) adalah himpunan kombinasi linear berhingga anggota \(S\), setara dengan irisan semua subruang \(U\subseteq V\) yang memuat \(S\). Dengan jumlah kosong, \(\operatorname{span}(\varnothing)=\{0_V\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan span memuat \(0_V\), tertutup terhadap penjumlahan dan perkalian skalar, serta memuat \(S\). Untuk subruang \(U\supseteq S\), sifat tertutup \(U\) memastikan semua kombinasi anggota \(S\) berada di \(U\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cari span \(u=(1,0,1)\), \(v=(0,1,1)\). Langkah 1: \(au+bv=(a,b,a+b)\), untuk \(a,b\in\mathbb{R}\). Langkah 2: Setiap pasangan \(a,b\) menghasilkan vektor tersebut, dan sebaliknya. Hasil akhir: \(\operatorname{span}\{u,v\}=\{(a,b,a+b):a,b\in\mathbb{R}\}\). Verifikasi: Himpunan memuat \(u,v\) dan tertutup terhadap operasi ruang. Latihan: Nyatakan \(\operatorname{span}\{(1,1,0),(0,1,1)\}\) dengan parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas span aljabar dari kombinasi berhingga, bukan jarak, penutupan topologis, atau span tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat minimal span menjelaskan penghapusan pembangkit redundan pada subbab D tanpa mengubah subruang. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1.</p>

  </details>

  <details>
  <summary><h3>C. Keanggotaan span melalui sistem koefisien</h3></summary>

  <p><strong>Catatan:</strong> Representasi target harus memenuhi semua persamaan komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keanggotaan target dalam span dengan menyelesaikan sistem koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>Target berada dalam span tepat jika ada koefisien yang menghasilkan target, yakni jika sistem persamaan terkait konsisten.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(v_1,\ldots,v_n,w\in V\), \(w\in\operatorname{span}\{v_i\}\) tepat jika \(a_1v_1+\cdots+a_nv_n=w\) untuk suatu \(a_i\in\mathbb{F}\). Jika \(A=[v_1\ \cdots\ v_n]\), ini setara dengan \(Ax=w\) yang memiliki solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan koefisien tak diketahui, samakan tiap komponen dengan target, lalu selesaikan seluruh sistem. Target berada dalam span tepat jika sistem konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji \((2,3,5)\) dan \((2,3,6)\) pada span \(\{(1,0,1),(0,1,1)\}\). Langkah 1: \(a(1,0,1)+b(0,1,1)=(a,b,a+b)\). Langkah 2: Target \((x,y,z)\) perlu \(a=x,b=y,z=x+y\); syarat dipenuhi untuk \((2,3,5)\), tidak untuk \((2,3,6)\). Hasil akhir: Hanya \((2,3,5)\) berada dalam span. Verifikasi: \(2v_1+3v_2=(2,3,5)\); komponen ketiga target lain gagal. Latihan: Uji \((1,4,5)\) dan \((1,4,6)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan sistem linear dasar tanpa mengembangkan teori matriks; ruang kolom dan pemetaan linear dibahas kemudian.</p>

  <h4>Keterkaitan</h4>
  <p>Keanggotaan span memeriksa konsistensi \(Ax=w\), sedangkan hubungan dengan ruang kolom dibahas pada materi pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>D. Menghapus pembangkit redundan</h3></summary>

  <p><strong>Catatan:</strong> Pembangkit hanya dapat dihapus jika span terbukti tidak berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus pembangkit yang merupakan kombinasi linear pembangkit lain tanpa mengubah span.</p>

  <h4>Poin bahasan</h4>
  <p>Vektor redundan merupakan kombinasi linear vektor lain dalam daftar dan dapat dihapus tanpa mengubah span; buktikan kesamaan dengan menunjukkan inklusi dua arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>\(v_k\) redundan jika berada dalam span vektor lain pada daftar. Maka \(\operatorname{span}\{v_1,\ldots,v_n\}\) sama dengan span daftar setelah \(v_k\) dihapus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan vektor yang dihapus sebagai kombinasi vektor tersisa untuk memperoleh satu inklusi. Inklusi sebaliknya berlaku karena daftar tersisa termuat dalam daftar semula.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil \(v_1=(1,0,1),v_2=(0,1,1),v_3=(1,2,3)\). Langkah 1: \(v_1+2v_2=(1,2,3)=v_3\). Langkah 2: \(av_1+bv_2+cv_3=(a+c)v_1+(b+2c)v_2\). Hasil akhir: \(\operatorname{span}\{v_1,v_2,v_3\}=\operatorname{span}\{v_1,v_2\}\). Verifikasi: \(v_3\) kombinasi dua vektor lain, dan \(v_1,v_2\) ada pada kedua daftar. Latihan: Uji apakah \((2,1,4)\) dapat dihapus dari daftar \((1,0,1),(0,1,1),(2,1,4)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Penghapusan memerlukan kombinasi linear eksplisit; basis, kebebasan linear, dan algoritme basis dibahas tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Penghapusan redundansi menyederhanakan daftar dan mengantar pada basis serta dimensi. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4.</p>

  </details>

  <details>
  <summary><h3>E. Ruang polinomial semua derajat</h3></summary>

  <p><strong>Catatan:</strong> Pembangkit tak hingga dapat membentuk ruang yang tidak dibangkitkan oleh sejumlah hingga vektor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa tiap polinomial kombinasi berhingga monomial, meski ruangnya memiliki pembangkit tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>\(\mathbb{F}[t]\) memuat polinomial berderajat berhingga; \(1,t,t^2,\ldots\) membangkitkannya karena tiap polinomial memiliki sejumlah hingga suku tak nol. Pembangkit tak hingga tidak mengizinkan kombinasi dengan suku tak nol tak hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan \(\mathbb{F}\), \(\mathbb{F}[t]\) memuat polinomial \(a_0+\cdots+a_nt^n\), dengan \(n\geq0\) dan \(a_i\in\mathbb{F}\). Jadi, \(\mathbb{F}[t]=\operatorname{span}\{t^k:k\geq0\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis polinomial sebagai jumlah monomial, ambil koefisien dan pangkatnya, lalu nyatakan sebagai kombinasi monomial terkait. Koefisien lain nol, sehingga hanya ada sejumlah hingga suku tak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Nyatakan \(3-2t+5t^4\) melalui monomial. Langkah 1: Koefisien tak nol ialah \(3,-2,5\) untuk \(1,t,t^4\). Langkah 2: Koefisien \(t^2,t^3\) nol. Hasil akhir: \(3-2t+5t^4=3\cdot1-2t+5t^4\). Verifikasi: Penggabungan suku mengembalikan polinomial semula. Latihan: Nyatakan \(t^7-4t^2+1\) sebagai kombinasi berhingga dan sebutkan monomial berkoefisien tak nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas polinomial berderajat berhingga, bukan deret formal atau fungsi analitik; ketiadaan pembangkit hingga dibahas pada materi dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini membedakan pembangkit tak hingga dari kombinasi berhingga dan menyiapkan pembahasan dimensi. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.A.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kebebasan linear dan relasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji kebebasan melalui relasi nol, membuktikan dependensi dengan relasi nontrivial, dan mengaitkan kebebasan dengan keunikan representasi.</p>

  <details>
  <summary><h3>A. Relasi nol dan definisi independen</h3></summary>

  <p><strong>Catatan:</strong> Relasi nol menjadi uji umum kebebasan linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kebebasan dengan menunjukkan bahwa relasi nol hanya memiliki koefisien nol.</p>

  <h4>Poin bahasan</h4>
  <p>Relasi nol ialah kombinasi linear yang menghasilkan vektor nol. Daftar bebas jika relasi itu hanya memiliki koefisien nol; urutan daftar menentukan vektor bagi setiap koefisien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan 𝔽 medan dan V ruang vektor atas 𝔽. Daftar terurut (v₁,…,vₖ) bebas jika Σᵢ₌₁ᵏ aᵢvᵢ = 0 mengharuskan semua aᵢ = 0; jika tidak, daftar bergantung linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis a₁v₁ + ⋯ + aₖvₖ = 0, samakan komponen, lalu selesaikan persamaan koefisien. Daftar bebas tepat jika semua koefisiennya nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji v₁ = (1,0,1) dan v₂ = (0,1,1) di ℝ³. Langkah 1: Misalkan av₁ + bv₂ = 0, sehingga (a,b,a+b) = (0,0,0). Langkah 2: Komponen pertama dan kedua memberi a = b = 0. Hasil akhir: Kedua vektor bebas. Verifikasi: Koefisien itu juga memenuhi komponen ketiga. Latihan: Uji (1,1,0) dan (0,1,1) di ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas definisi dan uji langsung untuk daftar berhingga; eliminasi baris belum dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Relasi nol mendasari dependensi (B) dan keunikan representasi (F). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Dependensi dari satu relasi nontrivial</h3></summary>

  <p><strong>Catatan:</strong> Satu relasi nol nontrivial cukup membuktikan dependensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dependensi dengan memberikan relasi nol nontrivial dan memeriksanya.</p>

  <h4>Poin bahasan</h4>
  <p>Tunjukkan satu kombinasi bernilai nol dengan koefisien tak semuanya nol. Relasi tersebut juga menyatakan bahwa setidaknya satu vektor merupakan kombinasi vektor lain dalam daftar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar (v₁,…,vₖ) bergantung linear jika ada koefisien tak semuanya nol dengan Σᵢ₌₁ᵏ aᵢvᵢ = 0. Contohnya, v₁ + 2v₂ − v₃ = 0 ialah relasi nontrivial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan koefisien, hitung kombinasinya hingga terbukti nol, lalu pastikan koefisien tak semuanya nol dan simpulkan dependensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa v₁ = (1,0,1), v₂ = (0,1,1), v₃ = (1,2,3). Langkah 1: v₁ + 2v₂ = (1,2,3). Langkah 2: v₁ + 2v₂ − v₃ = (0,0,0). Hasil akhir: Daftar bergantung linear. Verifikasi: Koefisien 1, 2, −1 tak semuanya nol; v₃ = v₁ + 2v₂. Latihan: Temukan relasi nol nontrivial untuk (1,0), (0,1), (1,1) di ℝ².</p>

  <h4>Batas Cakupan</h4>
  <p>Satu relasi nontrivial menjadi saksi dependensi; banyaknya vektor saja bukan bukti tanpa teorema dimensi yang sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Dependensi memungkinkan anggota dihilangkan tanpa mengubah span, terkait pembentukan basis pada Bab 5. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.5.</p>

  </details>

  <details>
  <summary><h3>C. Vektor nol, pengulangan, dan daftar kosong</h3></summary>

  <p><strong>Catatan:</strong> Kasus batas menjaga konsistensi definisi, termasuk pada ruang vektor nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kebebasan daftar yang memuat vektor nol, anggota berulang, atau kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Vektor nol menyebabkan dependensi karena koefisien tak nol tetap menghasilkan nol. Dua anggota sama memberi relasi dengan koefisien berlawanan. Daftar kosong bebas karena tak memiliki koefisien untuk relasi nontrivial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar yang memuat 0 ∈ V bergantung: beri koefisien 1 padanya dan 0 pada anggota lain. Daftar kosong () bebas secara konvensi; anggota berulang dihitung pada tiap posisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 0, gunakan koefisien 1; untuk dua anggota sama, gunakan 1 dan −1. Daftar kosong bebas karena tidak memiliki koefisien maupun relasi nontrivial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji ((0,0),(1,0)) dan ((1,0),(1,0)) di ℝ². Langkah 1: Pada daftar pertama, 1(0,0) + 0(1,0) = (0,0). Langkah 2: Pada daftar kedua, 1(1,0) − 1(1,0) = (0,0). Hasil akhir: Keduanya bergantung; daftar kosong bebas. Verifikasi: Dua daftar memiliki relasi nontrivial, sedangkan daftar kosong tidak. Latihan: Uji ((2,−1),(2,−1)) dan tuliskan relasi nolnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus batas diturunkan dari definisi; daftar berulang tetap diperlakukan sebagai daftar, bukan himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Konvensi daftar kosong bebas mendukung basis ruang nol dan dimensi nol pada Bab 5. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3 dan §4.5; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.5–§1.6.</p>

  </details>

  <details>
  <summary><h3>D. Independensi polinomial dari koefisien</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan polinomial diuji lewat koefisien pangkat bersesuaian, bukan nilainya di satu titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kebebasan polinomial dengan menyamakan koefisien dalam relasi.</p>

  <h4>Poin bahasan</h4>
  <p>Relasi polinomial merupakan identitas: polinomial nol tepat jika semua koefisiennya nol. Kesamaan nilai pada titik tertentu tidak membuktikan identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>𝔽[t] ialah ruang polinomial berkoefisien di medan 𝔽. Polinomial a + bt + ct² nol tepat jika a = b = c = 0; daftar bebas jika identitas Σᵢ₌₁ᵏ aᵢpᵢ(t) = 0 memaksa semua aᵢ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan kombinasi linear dengan polinomial nol, kumpulkan pangkat sejenis, lalu samakan tiap koefisien dengan nol. Daftar bebas jika sistem memaksa semua koefisien kombinasi nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji p₁ = 1, p₂ = 1 + t, p₃ = t² di ℝ[t]. Langkah 1: ap₁ + bp₂ + cp₃ = (a+b) + bt + ct² = 0. Langkah 2: a+b = 0, b = 0, c = 0, sehingga a = 0. Hasil akhir: Ketiganya bebas. Verifikasi: Satu-satunya solusi ialah a = b = c = 0. Latihan: Uji 1 + t dan 1 − t di ℝ[t].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian mencakup polinomial berderajat hingga melalui koefisien; evaluasi dan sistem matriks dibahas di bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Uji koefisien membantu menentukan koordinat polinomial dan membuktikan identitas aljabar. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.3–§4.4.</p>

  </details>

  <details>
  <summary><h3>E. Independensi matriks melalui entri</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan entri bersesuaian dapat langsung menguji kebebasan matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kebebasan daftar matriks dengan memeriksa entri bersesuaian.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap posisi entri memberi persamaan koefisien; matriks satuan posisi membentuk daftar bebas. Jika entri diratakan menjadi vektor, nyatakan urutan pembacaannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mₘ,ₙ(𝔽) ialah ruang matriks m × n berentri di 𝔽. Eᵢⱼ memiliki entri 1 pada posisi (i,j) dan 0 lainnya; dua matriks sama tepat jika semua entri bersesuaian sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam Σᵢ,ⱼ aᵢⱼEᵢⱼ = 0, entri (i,j) ruas kiri ialah aᵢⱼ. Jika semua entri memaksa aᵢⱼ = 0, daftar itu bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji E₁₁, E₁₂, E₂₁, E₂₂ di M₂,₂(ℝ). Langkah 1: aE₁₁ + bE₁₂ + cE₂₁ + dE₂₂ = [[a,b],[c,d]]. Langkah 2: Jika sama dengan 0₂, tiap entri memberi a = b = c = d = 0. Hasil akhir: Keempat matriks bebas. Verifikasi: Setiap koefisien adalah satu entri matriks hasil. Latihan: Uji [[1,0],[0,0]] dan [[0,0],[0,1]] di M₂,₂(ℝ).</p>

  <h4>Batas Cakupan</h4>
  <p>Kebebasan dibuktikan melalui entri, bukan determinan; perataan entri harus menjaga urutan dan korespondensi koefisien.</p>

  <h4>Keterkaitan</h4>
  <p>Matriks satuan posisi memberi contoh basis ruang matriks dan terkait dimensi pada Bab 5. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3 dan §4.5; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.3–§4.5.</p>

  </details>

  <details>
  <summary><h3>F. Keunikan representasi pada span</h3></summary>

  <p><strong>Catatan:</strong> Kebebasan menjamin keunikan koefisien; keberadaan representasi bergantung pada keanggotaan vektor dalam span.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan daftar bebas tepat jika representasi vektor dalam span-nya unik.</p>

  <h4>Poin bahasan</h4>
  <p>Selisih dua representasi vektor yang sama menghasilkan relasi nol. Kebebasan memaksa selisih koefisien nol; sebaliknya, keunikan representasi memaksa setiap relasi nol trivial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Span (v₁,…,vₖ) ialah himpunan Σᵢ₌₁ᵏ aᵢvᵢ, dengan aᵢ ∈ 𝔽. Representasi x memenuhi x = Σaᵢvᵢ; dua representasi memberi Σ(aᵢ − bᵢ)vᵢ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan dua representasi; kebebasan memberi aᵢ = bᵢ untuk setiap i. Sebaliknya, terapkan keunikan pada vektor nol dan representasi trivialnya untuk memperoleh relasi nol trivial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan koefisien tunggal bagi \(v=(3,5,-1)\) dalam \(\operatorname{span}\{(1,2,0),(0,1,1)\}\). Langkah 1: Daftar \((1,2,0),(0,1,1)\) bebas linear. Langkah 2: Persamaan \(c_1(1,2,0)+c_2(0,1,1)=(3,5,-1)\) memberi \(c_1=3\) dan \(c_2=-1\). Hasil akhir: Koefisien tunggalnya \((3,-1)\). Verifikasi: \(3(1,2,0)-(0,1,1)=(3,5,-1)\). Latihan: Ulangi untuk \(w=(2,7,3)\) pada daftar yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan berlaku bagi daftar tertentu dan vektor dalam span-nya; daftar itu belum tentu membangun seluruh ruang ambien.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan kebebasan dan representasi, dasar definisi basis pada Bab 5. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Basis pada beberapa jenis ruang</h2></summary>

<p><strong>Catatan:</strong> Basis memerlukan perentangan dan kebebasan linear, selalu relatif terhadap ruang yang dinyatakan.</p>

  <details>
  <summary><h3>A. Dua syarat basis dan ruang ambien</h3></summary>

  <p><strong>Catatan:</strong> Buktikan kedua syarat basis; arah vektor yang tampak berbeda bukan bukti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah daftar vektor merupakan basis ruang yang dinyatakan.</p>

  <h4>Poin bahasan</h4>
  <p>Basis merentang seluruh ruang dan bebas linear. Kedua sifat bergantung pada ruang ambien; basis subruang belum tentu basis ruang yang lebih besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang \(V\) atas medan \(\mathbb{F}\), daftar \(B=(v_1,\ldots,v_k)\) merupakan basis jika \(\operatorname{span}(B)=V\) dan \(\sum a_i v_i=0\) hanya memiliki solusi \(a_1=\cdots=a_k=0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan setiap \(x\in V\) merupakan kombinasi anggota \(B\), lalu tunjukkan bahwa relasi \(\sum a_i v_i=0\) hanya memiliki koefisien nol. Pastikan kedua bukti memakai ruang ambien yang dinyatakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(V=\{(x,y,z):z=x+y\}\), \(u=(1,0,1)\), \(v=(0,1,1)\). Langkah 1: Setiap \((x,y,z)\in V\) sama dengan \(xu+yv\), jadi \(u,v\) merentang \(V\). Langkah 2: \(au+bv=(a,b,a+b)=0\) memaksa \(a=b=0\). Hasil akhir: \(\{u,v\}\) basis \(V\), bukan \(\mathbb{R}^3\). Verifikasi: \((0,0,1)\notin V\). Latihan: Buktikan \(\{(1,0),(0,1)\}\) basis \(\mathbb{R}^2\), bukan \(\mathbb{R}^3\).</p>

  <h4>Batas Cakupan</h4>
  <p>Basis dibuktikan melalui perentangan dan kebebasan linear; setiap klaim harus menyebut ruang yang direntang.</p>

  <h4>Keterkaitan</h4>
  <p>Perentangan dan kebebasan linear mendasari koordinat relatif pada Bab 7. Pembahasan ruang, subruang, basis, dan dimensi terdapat pada sumber berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Basis standar dan basis bergeser polinomial</h3></summary>

  <p><strong>Catatan:</strong> Basis bergeser mengubah koefisien, bukan polinomial yang diwakili.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dua daftar polinomial merupakan basis \(P_2\).</p>

  <h4>Poin bahasan</h4>
  <p>\(P_2\) berisi polinomial real berderajat paling tinggi dua, termasuk polinomial nol. Basis standar dan bergeser mewakili polinomial yang sama dengan koefisien berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>\(P_2=\{a_0+a_1t+a_2t^2:a_i\in\mathbb{R}\}\). Daftar \(E=(1,t,t^2)\) dan \(B=(1,t-1,(t-1)^2)\) merupakan basis jika merentang \(P_2\) dan bebas linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan anggota \(B\) dalam basis standar, nyatakan \(1,t,t^2\) melalui \(B\), lalu bandingkan koefisien dalam relasi linear untuk membuktikan representasi unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Nyatakan \(1+t^2\) dengan \(B=(1,t-1,(t-1)^2)\). Langkah 1: \(2+2(t-1)+(t-1)^2=2+2t-2+t^2-2t+1=1+t^2\). Langkah 2: Koefisien terhadap \(B\) ialah \(2,2,1\). Hasil akhir: \(1+t^2=2\cdot1+2(t-1)+(t-1)^2\). Verifikasi: Ruas kanan menyederhana menjadi \(1+t^2\). Latihan: Nyatakan \(t^2\) sebagai kombinasi anggota \(B\).</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan terbatas pada \(P_2\) real, tanpa turunan atau rumus Taylor; polinomial nol termasuk meski derajatnya tidak didefinisikan.</p>

  <h4>Keterkaitan</h4>
  <p>Perubahan basis ini mendasari koordinat relatif pada Bab 7C; basis dan koordinat polinomial juga dibahas dalam sumber berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>C. Basis matriks umum dan simetris</h3></summary>

  <p><strong>Catatan:</strong> Simetri membuat dua entri luar diagonal berbagi satu parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan basis \(M_{2\times2}(\mathbb{R})\) dan subruang simetrisnya.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks satuan \(E_{ij}\) bernilai satu pada posisi \((i,j)\), nol di tempat lain. Pada matriks simetris, entri luar diagonal sama dan hanya satu parameter bebas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>\(M_{2\times2}(\mathbb{R})\) memuat matriks real \(2\times2\); \(S=\{A:A^{\mathsf T}=A\}\) ialah subruang simetris. \(E_{ij}\) bernilai satu pada posisi \((i,j)\), nol lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan matriks umum dengan empat matriks satuan; syarat \(A^{\mathsf T}=A\) menyisakan tiga parameter. Bandingkan entri untuk memastikan koefisien unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(A=\begin{bmatrix}2&-1\\-1&3\end{bmatrix}\). Langkah 1: Dengan matriks satuan \(E_{ij}\), \(A=2E_{11}-E_{12}-E_{21}+3E_{22}\). Langkah 2: Matriks simetris umum ialah \(\begin{bmatrix}a&b\\b&c\end{bmatrix}=aE_{11}+b(E_{12}+E_{21})+cE_{22}\); entri menentukan koefisien unik. Hasil akhir: \(\{E_{11},E_{12}+E_{21},E_{22}\}\) basis \(S\), jadi \(\dim S=3\). Verifikasi: Koefisien \(2,-1,3\) menghasilkan entri \(A\). Latihan: Uraikan \(\begin{bmatrix}4&2\\2&-1\end{bmatrix}\) pada basis itu.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan mencakup matriks real \(2\times2\) dan subruang simetris; dimensi menghitung anggota basis, bukan entri tercetak.</p>

  <h4>Keterkaitan</h4>
  <p>Penguraian komponen simetris dan antisimetris pada Bab 9D memakai gagasan basis subruang; basis dan dimensi ruang matriks juga dibahas berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>D. Basis fungsi pada himpunan hingga</h3></summary>

  <p><strong>Catatan:</strong> Fungsi indikator membaca nilai satu titik, menjadikan contoh abstrak konkret.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun dan memeriksa basis fungsi pada domain hingga tanpa kalkulus.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi pada domain hingga ditentukan nilainya di setiap titik. Fungsi indikator memisahkan nilai pada satu titik dari nilai lainnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(X=\{a,b,c\}\), \(\mathbb{F}^X\) ialah ruang fungsi \(X\to\mathbb{F}\). Indikator \(\delta_j(s)=1\) jika \(s=j\), dan \(0\) jika \(s\ne j\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis \(f=f(a)\delta_a+f(b)\delta_b+f(c)\delta_c\), periksa nilainya di tiap titik, lalu uji relasi linear dengan evaluasi untuk membuktikan kebebasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(X=\{a,b,c\}\), dengan \(f(a)=2,f(b)=-1,f(c)=3\). Langkah 1: Bentuk \(g=2\delta_a-\delta_b+3\delta_c\). Langkah 2: \(g(a)=2,g(b)=-1,g(c)=3\), sehingga \(g=f\). Hasil akhir: \(f=2\delta_a-\delta_b+3\delta_c\); indikator membentuk basis \(\mathbb{F}^X\). Verifikasi: Relasi \(\alpha\delta_a+\beta\delta_b+\gamma\delta_c=0\), dievaluasi di \(a,b,c\), memaksa semua koefisien nol. Latihan: Uraikan \(h(a)=0,h(b)=4,h(c)=-2\) dengan indikator.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen meluas ke himpunan hingga, tetapi tidak menyatakan indikator membentuk basis semua fungsi pada domain tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Representasi fungsi melalui nilainya berkaitan dengan evaluasi dan ruang dual pada Bab 18A–B; basis, koordinat, dan ruang fungsi berdimensi hingga dibahas pula berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>E. Basis ruang nol dan batas klaim daftar</h3></summary>

  <p><strong>Catatan:</strong> Ruang nol memastikan definisi basis konsisten pada ruang berdimensi paling kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan basis kosong ruang nol dari daftar yang memuat vektor nol.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang nol hanya memuat nol. Rentang daftar kosong ialah ruang nol; daftar yang memuat nol tidak bebas linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar kosong \(()\) memiliki \(\operatorname{span}(\varnothing)=\{0\}\) dan bebas linear secara hampa; ia basis ruang nol, sehingga \(\dim\{0\}=0\). Daftar berisi nol tidak bebas linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar kosong merentang hanya nol dan bebas linear secara hampa. Jika daftar memuat nol, beri koefisien satu pada vektor itu dan nol pada yang lain untuk memperoleh relasi taktrivial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan \(()\) dan \(((0,0))\) di \(\mathbb{R}^2\). Langkah 1: Rentang daftar kosong ialah \(\{(0,0)\}\), yaitu ruang nol. Langkah 2: Daftar \(((0,0))\) juga merentang ruang itu, tetapi \(1(0,0)=(0,0)\) relasi taktrivial. Hasil akhir: Hanya daftar kosong basis ruang nol karena bebas linear. Verifikasi: Basisnya memiliki nol anggota, jadi dimensinya nol. Latihan: Apakah daftar kosong basis subruang \(\{0\}\) di \(\mathbb{R}^3\)? Jelaskan.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan membedakan vektor nol, daftar kosong, dan ruang nol; teorema rank–nullitas tidak digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Ruang nol berkaitan dengan kernel pada Bab 11A dan rank penuh pada Bab 12C; ruang nol, basis, dan dimensi juga dibahas berikut. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Dimensi, pertukaran, dan perluasan basis</h2></summary>

<p><strong>Catatan:</strong> Dimensi diturunkan dari lemma pertukaran, bukan pengamatan visual. Argumen ukuran daftar dan perluasan basis berlaku pada ruang berdimensi hingga; ruang polinomial tak hingga dibahas khusus.</p>

  <details>
  <summary><h3>A. Lemma pertukaran dan ukuran daftar</h3></summary>

  <p><strong>Catatan:</strong> Pertukaran membuktikan kesamaan ukuran basis; koefisien pertukaran harus tak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa daftar bebas dalam ruang yang dibangkitkan daftar hingga panjangnya tak melebihi daftar pembangkit.</p>

  <h4>Poin bahasan</h4>
  <p>Tulis vektor bebas pertama sebagai kombinasi linear pembangkit. Karena vektor itu tak nol, ada koefisien tak nol untuk mengganti satu pembangkit tanpa mengubah rentang. Ulangi untuk setiap vektor bebas; panjang daftar bebas tak melebihi panjang daftar pembangkit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di ruang \(V\) atas medan \(\mathbb{F}\), \(u_1,\ldots,u_r\) bebas jika \(\sum a_i u_i=0\) hanya untuk semua \(a_i=0\); \(v_1,\ldots,v_n\) membangkitkan \(V\) jika rentangnya \(V\). Lemma pertukaran memberi \(r\le n\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan vektor bebas pertama melalui pembangkit; koefisien tak nol memungkinkan satu pembangkit diganti tanpa mengubah rentang. Ulangi: kebebasan memastikan vektor baru tak berada dalam rentang vektor bebas sebelumnya. Setelah \(r\) penggantian, diperoleh \(r\le n\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji \((1,0),(0,1),(1,1)\) di \(\mathbb{R}^2\). Langkah 1: Misalkan kombinasi \(a,b,c\) menghasilkan nol. Langkah 2: Persamaan komponen memberi \(a+c=b+c=0\); ambil \(c=1,a=b=-1\). Hasil akhir: Daftar bergantung linear. Verifikasi: \(-(1,0)-(0,1)+(1,1)=(0,0)\). Latihan: Uji kebebasan dua vektor pertama dan jelaskan mengapa tiga vektor bebas mustahil bila dua vektor membangkitkan ruang.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti memakai daftar pembangkit hingga; pembagian hanya dengan koefisien yang terbukti tak nol.</p>

  <h4>Keterkaitan</h4>
  <p>Lemma ini mendasari ekstraksi basis dan kesamaan ukuran semua basis hingga. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Mengekstrak basis dari pembangkit</h3></summary>

  <p><strong>Catatan:</strong> Penghapusan vektor berlebih mempertahankan rentang dan berhenti karena daftar terus memendek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah daftar pembangkit hingga menjadi basis dengan menghapus vektor yang bergantung pada lainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Vektor yang merupakan kombinasi linear vektor lain dapat dihapus tanpa mengubah rentang. Penghapusan berulang pada daftar hingga berakhir pada daftar yang tetap membangkitkan ruang dan bebas linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam \(S=(v_1,\ldots,v_n)\), \(v_j\) dapat dihapus jika berada dalam rentang vektor lainnya. Basis \(V\) ialah daftar bebas yang membangkitkan \(V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika daftar pembangkit tak bebas, relasi taktrivial menyatakan satu vektor sebagai kombinasi vektor lain. Hapus vektor itu; rentang tetap. Ulangi hingga bebas; proses berhenti karena panjang daftar berkurang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ekstrak basis dari \(p_1=1+t,p_2=t+t^2,p_3=1-t^2,p_4=2+t+t^2\). Langkah 1: \(p_3=p_1-p_2\), jadi hapus \(p_3\). Langkah 2: Relasi \(ap_1+bp_2+cp_4=0\) memberi \(a+2c=a+b+c=b+c=0\), maka \(c=a=b=0\). Hasil akhir: \(p_1,p_2,p_4\) basis \(P_2(\mathbb{R})\). Verifikasi: \(p_3=p_1-p_2\). Latihan: Ekstrak basis dari \((1,1,0),(0,1,1),(1,2,1),(2,1,-1)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Basis hasil tidak tunggal; prosedur berlaku untuk daftar pembangkit hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur memakai kebebasan dan rentang, lalu mengantar pada definisi dimensi melalui basis. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6.</p>

  </details>

  <details>
  <summary><h3>C. Memperluas daftar bebas menjadi basis</h3></summary>

  <p><strong>Catatan:</strong> Tambahkan vektor di luar rentang; sekadar berbeda dari vektor lama tidak cukup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas daftar bebas di ruang berdimensi hingga menjadi basis dengan menambah vektor di luar rentangnya.</p>

  <h4>Poin bahasan</h4>
  <p>Penambahan vektor di luar rentang mempertahankan kebebasan: relasi dengan koefisien tak nol pada vektor baru akan menempatkannya dalam rentang lama. Di ruang berdimensi hingga, proses berakhir saat ruang terbangkitkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \(S\) bebas dan \(v\notin\operatorname{span}(S)\), daftar \(S\) bersama \(v\) tetap bebas. Basis ialah daftar bebas yang rentangnya seluruh ruang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika daftar bebas belum membangkitkan \(V\), pilih vektor di luar rentangnya dan tambahkan. Ulangi; lemma pertukaran membatasi panjang daftar bebas bila \(V\) memiliki pembangkit hingga, sehingga proses berakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Perluas \((1,1,0)\) menjadi basis \(\mathbb{R}^3\). Langkah 1: Tambahkan \((0,1,0)\), yang bukan kelipatan vektor pertama. Langkah 2: Tambahkan \((0,0,1)\); relasi nol memberi berurutan \(a=b=c=0\). Hasil akhir: Ketiganya basis. Verifikasi: \((x,y,z)=x(1,1,0)+(y-x)(0,1,0)+z(0,0,1)\). Latihan: Perluas \((1,0,1)\) menjadi basis dan verifikasi kebebasan serta sifat pembangkitnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses berakhir jika \(V\) dibangkitkan daftar hingga; pelengkap basis tidak harus tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan melengkapi penghapusan pada subbab B dan membantu menghubungkan dimensi ruang asal, kernel, serta jangkauan transformasi linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi tidak bergantung basis</h3></summary>

  <p><strong>Catatan:</strong> Buktikan kesamaan ukuran basis sebelum mendefinisikan dimensi; terapkan lemma pertukaran dua arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan semua basis hingga suatu ruang berukuran sama dan mendefinisikan dimensi.</p>

  <h4>Poin bahasan</h4>
  <p>Dua basis \(B,C\) bebas dan membangkitkan ruang yang sama. Pertukaran memberi \(|B|\le|C|\), lalu sebaliknya \(|C|\le|B|\); jadi ukurannya sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang berdimensi hingga memiliki basis hingga; \(\dim_{\mathbb{F}}V\) ialah jumlah anggotanya, bebas dari pilihan basis. Dimensi ruang nol adalah nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk basis \(B,C\) bagi \(V\), lemma pertukaran memberi \(|B|\le|C|\) dan \(|C|\le|B|\). Maka \(|B|=|C|\) dan \(\dim_{\mathbb{F}}V=|B|\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan dimensi \(P_2(\mathbb{R})\). Langkah 1: \(1,t,t^2\) bebas melalui kesamaan koefisien dan membangkitkan setiap polinomial derajat paling tinggi dua. Langkah 2: \(1,t-1,(t-1)^2\) juga membangkitkan ruang yang sama dan bebas menurut koefisien pangkat tertinggi. Hasil akhir: Kedua basis berukuran tiga, jadi dimensinya 3. Verifikasi: \(t=(t-1)+1\), \(t^2=(t-1)^2+2(t-1)+1\). Latihan: Buktikan dua daftar \((1,0),(0,1)\) dan \((1,1),(1,-1)\) basis \(\mathbb{R}^2\), lalu bandingkan ukurannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi menghitung vektor basis, bukan entri atau koefisien; definisi ini untuk ruang berbasis hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Dimensi yang bebas dari pilihan basis memungkinkan perbandingan ukuran ruang dan mendasari teorema dimensi subruang. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh medan dan kesamaan dimensi subruang</h3></summary>

  <p><strong>Catatan:</strong> Dimensi bergantung pada medan. Kesamaan dimensi menyiratkan kesamaan subruang hanya jika ada inklusi, ruang berdimensi hingga, dan medannya sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dimensi menurut medan dan memakai inklusi serta dimensi hingga untuk menyimpulkan kesamaan subruang.</p>

  <h4>Poin bahasan</h4>
  <p>\(\mathbb{C}\) berdimensi dua atas \(\mathbb{R}\), tetapi satu atas \(\mathbb{C}\). Jika \(U\subseteq V\) berdimensi hingga atas medan sama, basis \(U\) dapat diperluas menjadi basis \(V\); dimensi sama berarti \(U=V\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis \(\mathbb{C}\) atas \(\mathbb{R}\) ialah \(1,i\), sedangkan atas \(\mathbb{C}\) ialah \(1\). Untuk \(U\subseteq V\) berdimensi hingga atas \(\mathbb{F}\), \(\dim U\le\dim V\), dengan kesamaan tepat saat \(U=V\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan medan sama sebelum membandingkan dimensi. Perluas basis \(U\) menjadi basis \(V\); jika dimensinya sama, tak ada vektor tambahan dan \(U=V\). Tanpa inklusi, kesamaan dimensi tidak menyamakan ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan \(U=\mathbb{R}\cdot1\) dan \(V=\mathbb{C}\) atas \(\mathbb{R}\). Langkah 1: Basis \(U\) ialah \(\{1\}\), sedangkan basis \(V\) ialah \(\{1,i\}\). Langkah 2: Jadi dimensinya 1 dan 2; \(U\subseteq V\), tetapi dimensinya berbeda. Hasil akhir: \(U\) subruang sejati \(V\); atas \(\mathbb{C}\), dimensi \(\mathbb{C}\) ialah 1. Verifikasi: \(i\notin U\). Latihan: Hitung dimensi \(U=\{(x,0):x\in\mathbb{R}\}\) dan \(\mathbb{R}^2\); simpulkan apakah keduanya sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan \(U=V\) memerlukan inklusi, dimensi hingga, dan medan sama; kesamaan dimensi saja tak cukup.</p>

  <h4>Keterkaitan</h4>
  <p>Dimensi dihitung relatif terhadap medan skalar; kriteria inklusi membantu membandingkan ruang dengan subruangnya. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.2.</p>

  </details>

  <details>
  <summary><h3>F. Batas dimensi hingga dan ruang polinomial</h3></summary>

  <p><strong>Catatan:</strong> Batas derajat menunjukkan polinomial satu variabel tak dapat dibangkitkan daftar hingga, tanpa teori basis tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan \(\mathbb{F}[t]\) berdimensi tak hingga melalui batas derajat daftar pembangkit hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Jika derajat maksimum anggota tak nol daftar hingga ialah \(d\), setiap kombinasinya berderajat paling tinggi \(d\); jadi \(t^{d+1}\) di luar rentang. Maka \(\mathbb{F}[t]\) tak memiliki pembangkit hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>\(\mathbb{F}[t]\) ialah polinomial berkoefisien di medan \(\mathbb{F}\). Untuk daftar tak nol \(p_i\), ambil \(d=\max\deg p_i\); kombinasi tak nol berderajat paling tinggi \(d\). Polinomial nol ditangani terpisah karena derajatnya tak terdefinisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan ada pembangkit hingga. Abaikan polinomial nol dan ambil derajat maksimum \(d\); semua kombinasi berderajat paling tinggi \(d\), sehingga \(t^{d+1}\) tak terjangkau, kontradiksi. Daftar kosong atau nol saja merentang \(\{0\}\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tunjukkan \(t^3\notin\operatorname{span}(1,t,t^2)\). Langkah 1: Setiap kombinasi \(a+bt+ct^2\) berderajat paling tinggi dua. Langkah 2: \(t^3\) berderajat tiga, jadi tak mungkin sama dengan kombinasi itu. Hasil akhir: Daftar tersebut tak membangkitkan \(\mathbb{F}[t]\). Verifikasi: Koefisien \(t^3\) di ruas kanan nol, di kiri satu. Latihan: Buktikan setiap daftar hingga di \(\mathbb{F}[t]\) memiliki polinomial yang tidak berada dalam rentangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti menunjukkan \(\mathbb{F}[t]\) tak memiliki basis hingga; argumen berlaku untuk polinomial satu variabel atas medan yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini membedakan ruang berdimensi hingga dari ruang yang memerlukan pembangkit tak hingga; sejumlah hasil aljabar linear mensyaratkan dimensi hingga. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Koordinat relatif terhadap basis terurut</h2></summary>

<p><strong>Catatan:</strong> Koordinat bergantung pada urutan basis; daftar angka tanpa label basis belum menyatakan vektor secara lengkap.</p>

  <details>
  <summary><h3>A. Definisi vektor koordinat terurut</h3></summary>

  <p><strong>Catatan:</strong> Label basis merupakan bagian dari jawaban.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koordinat vektor sesuai urutan basis.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat ialah koefisien ekspansi terhadap basis terurut, ditulis mengikuti urutan anggotanya dan disertai label basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang vektor \(V\) atas medan \(\mathbb{F}\) dengan basis terurut \(B=(b_1,\ldots,b_n)\), setiap \(v\in V\) unik ditulis \(v=\sum_i c_i b_i\). Koordinatnya \([v]_B=(c_1,\ldots,c_n)^{\mathsf T}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis basis sesuai urutan, nyatakan \(v\) sebagai kombinasi linear anggotanya, tentukan koefisien, lalu susun sebagai kolom dengan urutan sama dan cantumkan label basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(B=((1,1),(1,-1))\), \(v=(3,1)\). Langkah 1: \(c_1+c_2=3\), \(c_1-c_2=1\). Langkah 2: Jumlahkan persamaan: \(2c_1=4\), jadi \(c_1=2,c_2=1\). Hasil akhir: \([v]_B=(2,1)^{\mathsf T}\). Verifikasi: \(2(1,1)+(1,-1)=(3,1)\). Latihan: Tentukan \([(4,2)]_B\).</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat \([v]_B\) memerlukan \(v\in V\) dan \(B\) basis \(V\); angka tanpa label basis tidak lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Koordinat terurut mendasari rekonstruksi vektor pada Subbab B dan penyusunan matriks transformasi linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>B. Rekonstruksi vektor dari koordinat</h3></summary>

  <p><strong>Catatan:</strong> Rekonstruksi dapat memeriksa koefisien yang telah ditentukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekonstruksi vektor dengan kolom basis dalam urutan yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>Vektor diperoleh sebagai kombinasi linear basis; matriks kolom basis menyatakan operasi itu dan berukuran sesuai ruang ambien serta jumlah anggota basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(B=(b_1,\ldots,b_n)\), \(b_i\in\mathbb{F}^m\), tetapkan \(P_B=[\,b_1\ \cdots\ b_n\,]\). Jika \(v\in\operatorname{span}(B)\), maka \(v=P_B[v]_B=\sum_i c_i b_i\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun anggota basis sebagai kolom \(P_B\), kalikan dengan koordinat, lalu periksa hasil melalui kombinasi linear kolom-kolomnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diketahui \(B=((2,1),(1,1))\) di \(\mathbb{R}^2\) dan \([v]_B=(3,-2)^{\mathsf T}\). Langkah 1: Hitung \(v=3(2,1)-2(1,1)\). Langkah 2: Jumlahkan per komponen menjadi \((6-2,3-2)=(4,1)\). Hasil akhir: \(v=(4,1)\). Verifikasi: \(3(2,1)-2(1,1)=(4,1)\) cocok. Latihan: Rekonstruksi \(w\) jika \([w]_B=(-1,4)^{\mathsf T}\) pada basis yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>\(P_B\) berukuran \(m\times n\); invers dua sisi hanya mungkin jika \(m=n\) dan matriks tak singular. Perubahan basis dibahas tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Rekonstruksi membalik penentuan koordinat pada Subbab A; perubahan basis menghubungkan sistem koordinat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>C. Koordinat polinomial pada basis bergeser</h3></summary>

  <p><strong>Catatan:</strong> Polinomial yang sama dapat memiliki koordinat berbeda pada basis berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koordinat pada basis bergeser dengan menyamakan koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat pada basis bergeser diperoleh dengan mencari koefisien kombinasi linear sesuai urutan basis; polinomial yang sama dapat memiliki koordinat berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam \(P_2\), ambil basis terurut \(B=(1,t-1,(t-1)^2)\). Jika \(p(t)=c_0+c_1(t-1)+c_2(t-1)^2\), maka \([p]_B=(c_0,c_1,c_2)^{\mathsf T}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan polinomial sebagai kombinasi basis, kembangkan ke pangkat baku \(1,t,t^2\), samakan koefisien, lalu substitusikan kembali untuk memeriksa identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(p(t)=3-t+2t^2\), basis \(B=(1,t-1,(t-1)^2)\). Langkah 1: Kembangkan \(c_0+c_1(t-1)+c_2(t-1)^2=(c_0-c_1+c_2)+(c_1-2c_2)t+c_2t^2\). Langkah 2: \(c_2=2,c_1=3,c_0=4\). Hasil akhir: \([p]_B=(4,3,2)^{\mathsf T}\). Verifikasi: \(4+3(t-1)+2(t-1)^2=3-t+2t^2\). Latihan: Tentukan koordinat \(5+2t-t^2\).</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat ditentukan dari kesamaan polinomial, bukan nilai pada sejumlah titik; perubahan basis dibahas tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan koordinat pada Subbab A dan rekonstruksi pada Subbab B dalam ruang polinomial. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6.</p>

  </details>

  <details>
  <summary><h3>D. Koordinat subruang berdimensi lebih kecil</h3></summary>

  <p><strong>Catatan:</strong> Panjang koordinat mencerminkan dimensi subruang, bukan banyak komponen ambien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan panjang koordinat berdasarkan dimensi subruang, bukan ruang ambien.</p>

  <h4>Poin bahasan</h4>
  <p>Panjang koordinat sama dengan banyak anggota basis subruang; pastikan vektor termasuk subruang sebelum menentukan koordinatnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil \(V=\operatorname{span}\{(1,0,1),(0,1,1)\}\subseteq\mathbb{R}^3\), dengan basis terurut \(B=((1,0,1),(0,1,1))\). Setiap \(v=(a,b,a+b)\in V\) memiliki \([v]_B=(a,b)^{\mathsf T}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keanggotaan melalui kombinasi basis, cocokkan komponen untuk menentukan koefisien, lalu substitusikan kembali untuk memeriksa semuanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada subruang \(U=\{(x,y,z)\in\mathbb{R}^3:x+y-z=0\}\) dengan basis \(B=((1,0,1),(0,1,1))\), tentukan \([v]_B\) untuk \(v=(4,-1,3)\). Langkah 1: Cek \(4+(-1)-3=0\), sehingga \(v\in U\). Langkah 2: Samakan \(c_1(1,0,1)+c_2(0,1,1)=(4,-1,3)\) hingga \(c_1=4,c_2=-1\). Hasil akhir: \([v]_B=(4,-1)^{\mathsf T}\in\mathbb{R}^2\). Verifikasi: \(4(1,0,1)-(0,1,1)=(4,-1,3)\). Latihan: Tentukan \([(2,3,5)]_B\) pada subruang yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks kolom basis berukuran \(3\times2\), tanpa invers dua sisi; cakupan terbatas pada koordinat subruang, bukan proyeksi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas rekonstruksi pada Subbab B dengan membedakan dimensi subruang dan ruang ambien; dimensi serta basis menentukan panjang koordinat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>E. Peta koordinat sebagai peta linear bijektif</h3></summary>

  <p><strong>Catatan:</strong> Peta koordinat mempertahankan informasi tanpa memerlukan teori pemetaan yang lebih luas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan peta koordinat linear dan bijektif, dengan invers berupa rekonstruksi.</p>

  <h4>Poin bahasan</h4>
  <p>Keunikan ekspansi memberi satu koordinat untuk tiap vektor; operasi linear dipertahankan dan setiap koordinat merekonstruksi tepat satu vektor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang berdimensi \(n\) dengan basis terurut \(B\), definisikan \(\kappa_B(v)=[v]_B\). Peta \(\rho_B((c_i)^{\mathsf T})=\sum_i c_i b_i\) merupakan inversnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan keunikan ekspansi untuk memperoleh \([au+bv]_B=a[u]_B+b[v]_B\). Verifikasi \(\rho_B\kappa_B(v)=v\) dan \(\kappa_B\rho_B(c)=c\); keduanya saling invers dan bijektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dengan \(B=((1,2),(0,1))\) di \(\mathbb{R}^2\), hitung peta koordinat pada \(v=(2,5)\). Langkah 1: Selesaikan \(c_1(1,2)+c_2(0,1)=(2,5)\) sehingga \(c_1=2, c_2=1\). Langkah 2: Karena \([v]_B=(2,1)^{\mathsf T}\) tunggal, peta \(v\mapsto[v]_B\) bijektif. Hasil akhir: \(\kappa_B(2,5)=(2,1)^{\mathsf T}\). Verifikasi: \(2(1,2)+1(0,1)=(2,5)\). Latihan: Tentukan \(\kappa_B(u+w)\) untuk \(u=(1,0), w=(0,1)\) dan bandingkan dengan \(\kappa_B(u)+\kappa_B(w)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil berlaku pada ruang berdimensi hingga yang memiliki basis; matriks pemetaan linear umum dan komposisi dibahas tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Peta koordinat merangkum Subbab A–D dan mengisomorfkan ruang berdimensi \(n\) dengan \(\mathbb{F}^n\). Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.D.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Irisan, jumlah, dan rumus dimensi</h2></summary>

<p><strong>Catatan:</strong> Menentukan irisan dan jumlah subruang melalui basis, lalu menghubungkannya dengan dimensi.</p>

<details>
<summary><h3>A. Irisan subruang melalui syarat serentak</h3></summary>

<p><strong>Catatan:</strong> Irisan mensyaratkan keanggotaan pada kedua subruang, bukan penggabungan pembangkit.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan irisan subruang dan menentukan basisnya melalui syarat keanggotaan.</p>

<h4>Poin bahasan</h4>
<p>Irisan memuat nol dan tertutup terhadap kombinasi linear. Basisnya diperoleh dengan menyelesaikan serentak syarat keanggotaan kedua subruang.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk \(U,W\subseteq V\) atas medan \(\mathbb{F}\), \(U\cap W=\{v\in V:v\in U,\ v\in W\}\). Jika \(x,y\in U\cap W\), maka \(ax+by\in U\cap W\) untuk \(a,b\in\mathbb{F}\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan serentak syarat keanggotaan, tulis vektor hasil dengan parameter bebas, lalu pilih pembangkit bebas linear sebagai basis.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Di \(\mathbb{R}^3\), \(U=\operatorname{span}\{e_1,e_2\}\), \(W=\operatorname{span}\{e_2,e_3\}\). Langkah 1: Tulis anggota masing-masing sebagai \((a,b,0)\) dan \((0,c,d)\). Langkah 2: Penyamaan memberi \(a=d=0,\ b=c\). Hasil akhir: \(U\cap W=\operatorname{span}\{e_2\}\). Verifikasi: \(e_2\) berada di kedua subruang. Latihan: Tentukan basis irisan \(\operatorname{span}\{e_1,e_3\}\) dan \(\operatorname{span}\{(1,1,0),e_3\}\).</p>

<h4>Batas Cakupan</h4>
<p>Subruang harus berada dalam ruang dan medan yang sama; metode ini berfokus pada syarat keanggotaan, terutama di dimensi hingga.</p>

<h4>Keterkaitan</h4>
<p>Irisan trivial menjadi syarat jumlah langsung (Bab 9A); basis irisan memakai konsep basis dan dimensi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

</details>

<details>
<summary><h3>B. Jumlah subruang dari gabungan pembangkit</h3></summary>

<p><strong>Catatan:</strong> Jumlah menyediakan semua arah dari kedua subruang, tetapi pembangkit berlebih harus disingkirkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan jumlah subruang direntang gabungan pembangkit dan menentukan basisnya.</p>

<h4>Poin bahasan</h4>
<p>Jumlah memuat semua \(u+w\), dengan \(u\in U,w\in W\), dan direntang gabungan pembangkit. Gabungan itu belum tentu bebas linear; hapus unsur berlebih untuk memperoleh basis.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk \(U,W\subseteq V\), \(U+W=\{u+w:u\in U,w\in W\}\). Jika \(U=\operatorname{span}(B_U)\) dan \(W=\operatorname{span}(B_W)\), maka \(U+W=\operatorname{span}(B_U\cup B_W)\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan kombinasi linear gabungan pembangkit menjadi bagian di \(U\) dan \(W\), dan tulis \(u+w\) memakai pembangkit tersebut. Uji kebebasan gabungan; singkirkan unsur bergantung.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Misalkan \(U=\operatorname{span}\{(1,1,0)\}\) dan \(W=\operatorname{span}\{(0,1,1)\}\) di \(\mathbb{R}^3\). Langkah 1: Gabungkan pembangkit menjadi \(S=\{(1,1,0),(0,1,1)\}\). Langkah 2: Karena kedua vektor tidak saling berkelipatan, \(S\) bebas linear. Hasil akhir: Basis \(U+W\) ialah \(\{(1,1,0),(0,1,1)\}\). Verifikasi: Setiap vektor \(u+w=a(1,1,0)+b(0,1,1)\) berada di \(\operatorname{span}(S)\). Latihan: Tentukan basis \(U+W\) bagi \(U=\operatorname{span}\{(1,0,1),(0,1,1)\}\) dan \(W=\operatorname{span}\{(1,1,2)\}\).</p>

<h4>Batas Cakupan</h4>
<p>\(U+W\) selalu subruang, tetapi \(U\cup W\) umumnya bukan. Gabungan basis menjadi basis jumlah hanya jika bebas linear.</p>

<h4>Keterkaitan</h4>
<p>Penentuan jumlah memakai rentang dan basis (Bab 6B); hubungannya dengan irisan dinyatakan rumus dimensi pada subbab D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

</details>

<details>
<summary><h3>C. Irisan dari persamaan dua kombinasi</h3></summary>

<p><strong>Catatan:</strong> Petakan solusi koefisien kembali ke vektor agar jawaban berada di ruang yang tepat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan basis irisan dari basis kedua subruang melalui persamaan antarkombinasi.</p>

<h4>Poin bahasan</h4>
<p>Vektor irisan memiliki representasi pada kedua basis. Menyamakan representasi menghasilkan sistem homogen koefisien; solusinya harus dipetakan ke vektor asal sebelum basis irisan dipilih.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika kolom \(A,B\) membentuk basis \(U,W\), maka \(x\in U\cap W\) jika \(A\alpha=B\beta=x\). Koefisien memenuhi \([A\ -B](\alpha,\beta)^T=0\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan \(A\alpha-B\beta=0\), petakan solusi melalui \(x=A\alpha\), lalu ambil basis rentang vektor hasil pemetaan dengan menghapus ketergantungan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Di \(\mathbb{R}^3\), misalkan \(U=\operatorname{span}\{(1,1,0),(0,1,1)\}\) dan \(W=\operatorname{span}\{(1,0,1),(1,2,1)\}\). Langkah 1: Tulis \(A\alpha=(\alpha_1,\alpha_1+\alpha_2,\alpha_2)\) dan \(B\beta=(\beta_1+\beta_2,2\beta_2,\beta_1+\beta_2)\). Langkah 2: Sistem \(A\alpha-B\beta=0\) memberi \(\alpha_1=\alpha_2=\beta_1+\beta_2\) dan \(2\alpha_1=2\beta_2\), sehingga \(\beta_2=\alpha_1\), \(\beta_1=0\), dan \(x=A\alpha=\alpha_1(1,2,1)\). Hasil akhir: \(U\cap W=\operatorname{span}\{(1,2,1)\}\). Verifikasi: \((1,2,1)=(1,1,0)+(0,1,1)\in U\) dan \((1,2,1)=0(1,0,1)+1(1,2,1)\in W\). Latihan: Cari basis irisan \(\operatorname{span}\{(1,0,1),(0,1,0)\}\) dan \(\operatorname{span}\{(1,1,1),(0,0,1)\}\).</p>

<h4>Batas Cakupan</h4>
<p>Basis ruang solusi koefisien belum tentu basis irisan; solusi harus dipetakan melalui \(A\alpha\). Metode ini memakai sistem linear.</p>

<h4>Keterkaitan</h4>
<p>Metode ini menghubungkan basis, sistem homogen, dan ruang nol; hasilnya dapat diuji dengan rumus dimensi subbab D. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2.</p>

</details>

<details>
<summary><h3>D. Pembuktian rumus dimensi jumlah</h3></summary>

<p><strong>Catatan:</strong> Basis irisan yang dihitung satu kali menjelaskan pengurangan dalam rumus dimensi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan dan menggunakan \(\dim(U+W)=\dim U+\dim W-\dim(U\cap W)\) untuk subruang berdimensi hingga.</p>

<h4>Poin bahasan</h4>
<p>Perluas basis irisan menjadi basis masing-masing subruang. Gabungkan basis irisan sekali dengan unsur tambahan kedua basis; hasilnya basis jumlah, sehingga irisan tak dihitung dua kali.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk subruang berdimensi hingga \(U,W\) atas medan \(\mathbb{F}\), dimensi adalah banyak vektor basis dan \(\dim(U+W)=\dim U+\dim W-\dim(U\cap W)\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Perluas basis irisan berukuran \(r\) dengan \(p\) vektor untuk \(U\), \(q\) untuk \(W\). Gabungannya basis \(U+W\) berukuran \(r+p+q\); karena \(\dim U=r+p,\dim W=r+q\), rumus berlaku.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk \(U=\operatorname{span}\{e_1,e_2\}\), \(W=\operatorname{span}\{e_2,e_3\}\), diketahui \(\dim U=\dim W=2\). Langkah 1: \(U\cap W=\operatorname{span}\{e_2\}\), jadi dimensinya 1. Langkah 2: \(\dim(U+W)=2+2-1=3\). Hasil akhir: \(\dim(U+W)=3\). Verifikasi: \(\{e_1,e_2,e_3\}\) basis jumlah. Latihan: Jika dimensi \(U,W,U\cap W\) berturut-turut 4, 3, 2, tentukan \(\dim(U+W)\).</p>

<h4>Batas Cakupan</h4>
<p>Rumus berlaku bagi dua subruang berdimensi hingga dalam ruang dan medan yang sama; tidak mendefinisikan dimensi \(U\cup W\).</p>

<h4>Keterkaitan</h4>
<p>Rumus ini mendasari batas dimensi irisan pada subbab E dan jumlah langsung pada Bab 9A; buktinya memakai perluasan basis. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C.</p>

</details>

<details>
<summary><h3>E. Perpotongan besar yang dipaksa dimensi</h3></summary>

<p><strong>Catatan:</strong> Dimensi dapat menjamin adanya vektor irisan tak nol sebelum vektornya dihitung.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan batas bawah dimensi irisan untuk menjamin vektor bersama tak nol.</p>

<h4>Poin bahasan</h4>
<p>Karena \(U+W\subseteq V\), dimensinya tidak melebihi \(\dim V\). Rumus jumlah memberi batas bawah dimensi irisan; jika positif, irisan memuat vektor tak nol.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika \(U,W\subseteq V\) dan \(\dim V=n<\infty\), maka \(\dim(U+W)\le n\), sehingga \(\dim(U\cap W)\ge\dim U+\dim W-n\).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan \(\dim(U+W)\le\dim V\) dalam rumus dimensi jumlah. Batas bawah positif menjamin vektor irisan tak nol, tetapi tidak selalu memberi dimensi tepat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: \(U,W\subseteq\mathbb{R}^5\), dengan \(\dim U=\dim W=3\). Langkah 1: \(\dim(U+W)\le5\). Langkah 2: \(6-\dim(U\cap W)\le5\), jadi \(\dim(U\cap W)\ge1\). Hasil akhir: Irisan memuat vektor tak nol. Verifikasi: Dimensi irisan nol akan bertentangan dengan batas bawah. Latihan: Cari batas bawah dimensi irisan jika \(U,W\subseteq\mathbb{R}^7\), berdimensi 5 dan 4.</p>

<h4>Batas Cakupan</h4>
<p>Batas bawah tidak menentukan dimensi tepat atau basis; vektor tak nol terjamin hanya jika batas bawah positif.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan rumus dimensi jumlah subbab D dan batas dimensi ruang ambien untuk menguji kemungkinan irisan trivial. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C.</p>

</details>

<details>
<summary><h3>F. Jumlah yang tidak langsung dan banyak dekomposisi</h3></summary>

<p><strong>Catatan:</strong> Vektor irisan dapat dipindahkan antarkomponen tanpa mengubah jumlahnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan ketidakunikan dekomposisi jumlah ketika irisan memuat vektor tak nol.</p>

<h4>Poin bahasan</h4>
<p>Jika \(h\in U\cap W\), pemindahan \(h\) antarkomponen memberi pasangan berbeda dengan jumlah sama. Dekomposisi tunggal berlaku tepat ketika irisan hanya memuat nol.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk \(h\in U\cap W\), \(u+w=(u+h)+(w-h)\). Jumlah langsung, \(U\oplus W\), berarti \(U\cap W=\{0\}\); setiap vektor jumlah lalu memiliki dekomposisi tunggal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jika \(h\ne0\) di irisan, bandingkan \((u,w)\) dan \((u+h,w-h)\). Jika irisan nol, samakan dua dekomposisi; selisih komponennya berada di irisan, maka keduanya sama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil \(U=\operatorname{span}\{e_1,e_2\}\), \(W=\operatorname{span}\{e_2,e_3\}\), dan \(h=e_2\). Langkah 1: \(e_2=e_2+0\), dengan komponen di \(U,W\). Langkah 2: \(e_2=0+e_2\) juga memenuhi syarat. Hasil akhir: Dekomposisi tidak tunggal. Verifikasi: Kedua pasangan berbeda dan jumlahnya \(e_2\). Latihan: Buktikan dekomposisi tunggal jika \(U\cap W=\{0\}\).</p>

<h4>Batas Cakupan</h4>
<p>Ketidakunikan berlaku pada pasangan komponen, bukan hasil jumlah; pembahasan ini mencakup dua subruang.</p>

<h4>Keterkaitan</h4>
<p>Kriteria ketunggalan mendasari jumlah langsung pada Bab 9A dan tampak pada rumus dimensi saat irisan nol. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Jumlah langsung dan pelengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas dekomposisi unik, perluasan basis, dan proyeksi aljabar tanpa asumsi ortogonalitas.</p>

  <details>
  <summary><h3>A. Definisi jumlah langsung internal</h3></summary>

  <p><strong>Catatan:</strong> Jumlah seluruh ruang dan irisan nol menjamin eksistensi serta keunikan dekomposisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah V=U⊕W melalui jumlah dan irisan subruang.</p>

  <h4>Poin bahasan</h4>
  <p>U+W={u+w:u∈U,w∈W}; jumlahnya sama dengan V jika setiap v∈V dapat ditulis u+w. Jumlah itu langsung jika U∩W={0}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U,W⊆V atas medan 𝔽, V=U⊕W berarti U+W=V dan U∩W={0}; ekuivalen dengan representasi v=u+w yang unik bagi setiap v∈V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan setiap v∈V dapat ditulis u+w, lalu buktikan U∩W={0}. Kedua syarat itu memastikan V=U⊕W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ³, U=span{(1,0,0),(0,1,0)} dan W=span{(0,0,1)}. Langkah 1: (a,b,c)=(a,b,0)+(0,0,c), jadi U+W=ℝ³. Langkah 2: Kesamaan (a,b,0)=(0,0,c) memaksa a=b=c=0. Hasil akhir: ℝ³=U⊕W. Verifikasi: Irisannya nol, sehingga representasi unik. Latihan: Uji apakah ℝ²=span{(1,0)}+span{(1,1)} langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas jumlah langsung internal dua subruang; irisan nol saja tidak cukup jika jumlahnya belum seluruh V.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini memakai konsep subruang dan dimensi serta mendasari proyeksi aljabar pada Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>B. Ekuivalensi irisan nol dan dekomposisi unik</h3></summary>

  <p><strong>Catatan:</strong> Bukti dua arah menunjukkan irisan nol menghilangkan pilihan komponen yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keunikan dekomposisi di U+W ekuivalen dengan U∩W={0}.</p>

  <h4>Poin bahasan</h4>
  <p>Dua dekomposisi menghasilkan selisih komponen di U∩W. Sebaliknya, vektor taknol di irisan memberi dua dekomposisi berbeda; maka keunikan di U+W setara dengan irisan nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi v∈U+W berbentuk v=u+w, u∈U, w∈W; unik jika u+w=u′+w′ memaksa u=u′ dan w=w′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika U∩W={0}, kesamaan u+w=u′+w′ memberi u−u′=w′−w∈U∩W, jadi kedua selisih nol. Sebaliknya, jika dekomposisi unik, h∈U∩W dan h+0=0+h memaksa h=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², U=span{(1,0)}, W=span{(0,1)}. Langkah 1: (3,2)=(3,0)+(0,2). Langkah 2: Jika (3,2)=(a,0)+(0,b), maka a=3 dan b=2. Hasil akhir: Dekomposisinya unik. Verifikasi: U∩W={(0,0)}. Latihan: Buktikan keunikan dekomposisi untuk U=span{(1,0)} dan W=span{(1,1)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan berlaku pada U+W; agar setiap v∈V terurai, juga perlu U+W=V.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menjelaskan keunikan pada definisi Subbab A dan mendukung sifat proyeksi di Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>C. Pelengkap ada tetapi tidak unik</h3></summary>

  <p><strong>Catatan:</strong> Pilihan vektor tambahan yang berbeda dapat menghasilkan pelengkap berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun pelengkap subruang berdimensi hingga dengan memperluas basis.</p>

  <h4>Poin bahasan</h4>
  <p>Basis subruang di ruang berdimensi hingga dapat diperluas menjadi basis ruang. Vektor tambahan merentang pelengkap, yang umumnya tidak unik karena pilihan vektornya beragam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>W melengkapi U⊆V jika V=U⊕W. Jika basis U, {u₁,…,uₖ}, diperluas menjadi basis V dengan w₁,…,wₘ, maka W=span{w₁,…,wₘ}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perluas basis U menjadi basis V dan tetapkan W sebagai span vektor tambahan. Gabungan basis merentang V dan bebas linear, sehingga U+W=V dan U∩W={0}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: U=span{(1,0)} di ℝ². Langkah 1: Tambahkan (0,1); diperoleh W₁=span{(0,1)}. Langkah 2: Tambahkan (1,1); diperoleh W₂=span{(1,1)}. Hasil akhir: W₁ dan W₂ adalah pelengkap berbeda bagi U. Verifikasi: Determinan pasangan basis masing-masing 1, jadi keduanya basis ℝ². Latihan: Tunjukkan span{(1,0)} melengkapi span{(0,1)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi berlaku di ruang berdimensi hingga dan tak menjamin pelengkap ortogonal, yang memerlukan hasil kali dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan basis menghubungkan dimensi dengan jumlah langsung dan menyediakan pelengkap bagi proyeksi pada Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>D. Dekomposisi simetris dan antisimetris</h3></summary>

  <p><strong>Catatan:</strong> Setiap matriks real 2×2 terurai unik menjadi bagian simetris dan antisimetris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan M₂₂(ℝ)=Sym₂⊕Skew₂ dan menghitung kedua komponennya.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks simetris memenuhi Sᵀ=S; antisimetris memenuhi Kᵀ=−K. Setiap A adalah jumlah keduanya dan irisan subruangnya hanya matriks nol, sehingga dekomposisinya unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M₂₂(ℝ) ialah ruang matriks real 2×2; Sym₂={S:Sᵀ=S}, Skew₂={K:Kᵀ=−K}. Setiap A memenuhi A=(A+Aᵀ)/2+(A−Aᵀ)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung S=(A+Aᵀ)/2 dan K=(A−Aᵀ)/2; periksa Sᵀ=S, Kᵀ=−K, dan A=S+K. Jika X ada di irisan, X=−X, jadi X=0 di ℝ; jumlahnya langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: A=[[2,4],[0,−1]]. Langkah 1: S=(A+Aᵀ)/2=[[2,2],[2,−1]]. Langkah 2: K=(A−Aᵀ)/2=[[0,2],[−2,0]]. Hasil akhir: A=S+K. Verifikasi: Sᵀ=S, Kᵀ=−K, dan jumlahnya A. Latihan: Untuk B=[[1,−2],[6,3]], hitung kedua komponen dan verifikasi jumlahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada M₂₂(ℝ), tempat pembagian dua terdefinisi; medan berkarakteristik dua tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Dekomposisi memakai transpose dan operasi matriks serta menjadi contoh jumlah langsung untuk proyeksi aljabar. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3.</p>

  </details>

  <details>
  <summary><h3>E. Proyeksi aljabar sepanjang pelengkap</h3></summary>

  <p><strong>Catatan:</strong> Proyeksi aljabar tidak memerlukan konsep panjang atau sudut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan proyeksi pada U sepanjang W saat V=U⊕W serta citra, kernel, dan sifat idempotennya.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi unik v=u+w menentukan pemetaan yang mengambil komponen U. Pemetaan ini linear, bercitra U, berkernel W, dan idempoten; belum tentu ortogonal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika V=U⊕W, proyeksi p_U:V→V didefinisikan p_U(u+w)=u. Berlaku p_U²=p_U, im(p_U)=U, dan ker(p_U)=W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis v=u+w secara unik dan tetapkan p_U(v)=u. Dekomposisi menjamin linearitas; keluaran berada di U dan p_U(u)=u, sedangkan p_U(u+w)=0 tepat saat u=0, jadi kernelnya W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², U=span{(1,0)}, W=span{(1,1)}. Langkah 1: (x,y)=(x−y,0)+(y,y). Langkah 2: p_U(x,y)=(x−y,0). Hasil akhir: Citra U, kernel W. Verifikasi: p_U²(x,y)=p_U(x−y,0)=(x−y,0). Latihan: Untuk U=span{(1,0)} dan W=span{(0,1)}, tentukan rumus, citra, dan kernel p_U.</p>

  <h4>Batas Cakupan</h4>
  <p>Proyeksi sepanjang pelengkap tidak harus ortogonal atau bermatriks simetris; proyeksi ortogonal memerlukan hasil kali dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini memakai keunikan dekomposisi pada Subbab B dan pelengkap pada Subbab C, serta menghubungkan jumlah langsung dengan pemetaan linear. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Transformasi linear dan ruang peta</h2></summary>

<p><strong>Catatan:</strong> Definisikan pelestarian operasi, bangun peta melalui basis, lalu representasikan dengan matriks.</p>

  <details>
  <summary><h3>A. Definisi linearitas dua skalar</h3></summary>

  <p><strong>Catatan:</strong> Peta adalah aturan pada objek, bukan sekadar matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan pelestarian kombinasi linear untuk semua vektor dan skalar.</p>

  <h4>Poin bahasan</h4>
  <p>Linearitas menghubungkan operasi pada ruang asal dan tujuan atas medan yang sama; syarat berlaku untuk semua vektor dan skalar, bukan sekadar contoh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang \(V,W\) atas \(\mathbb{F}\), \(T:V\to W\) linear jika \(T(au+bv)=aT(u)+bT(v)\) untuk semua \(u,v\in V\), \(a,b\in\mathbb{F}\). Ini setara dengan melestarikan penjumlahan dan perkalian skalar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan ruang dan medannya; ambil \(u,v,a,b\) umum. Hitung \(T(au+bv)\), lalu bandingkan dengan \(aT(u)+bT(v)\). Kesamaan umum membuktikan linearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(T:\mathbb{R}^3\to\mathbb{R}^2\), \(T(x,y,z)=(x+y,y+z)\). Langkah 1: Ambil \(u,v\) umum dan \(a,b\in\mathbb R\); \(T(au+bv)=(a(u_1+u_2)+b(v_1+v_2),a(u_2+u_3)+b(v_2+v_3))\). Langkah 2: Ini sama dengan \(aT(u)+bT(v)\). Hasil akhir: \(T\) linear. Verifikasi: \(T(1,2,3)=(3,5)\). Latihan: Buktikan linearitas \(S(x,y)=(2x-y,x+3y)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi dan bukti langsung; beberapa uji vektor tak membuktikan linearitas seluruh ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini mendasari kernel dan jangkauan. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>B. Nol dipertahankan tetapi tidak cukup</h3></summary>

  <p><strong>Catatan:</strong> Contoh memenuhi uji nol agar syarat penuh tetap diperiksa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa \(T(0)=0\) perlu, tetapi tidak cukup bagi linearitas.</p>

  <h4>Poin bahasan</h4>
  <p>Peta linear mengirim nol ke nol, tetapi syarat itu tak menjamin pelestarian operasi; satu kegagalan cukup membuktikan peta tidak linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \(T\) linear, \(T(0_V)=T(0_V+0_V)=T(0_V)+T(0_V)\), sehingga \(T(0_V)=0_W\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji \(T(0_V)=0_W\); jika gagal, peta bukan linear. Jika terpenuhi, uji penjumlahan atau perkalian skalar dan cari satu kegagalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(f:\mathbb R\to\mathbb R\), \(f(x)=x^2\). Langkah 1: \(f(0)=0\), jadi syarat perlu terpenuhi. Langkah 2: \(f(1+1)=4\), tetapi \(f(1)+f(1)=2\). Hasil akhir: \(f\) tidak linear. Verifikasi: \(4\ne2\), sehingga penjumlahan tak dipertahankan. Latihan: Tunjukkan \(g(x)=|x|\) memenuhi \(g(0)=0\), tetapi gagal mempertahankan penjumlahan untuk \(1,-1\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas syarat perlu dan contoh tandingan; peta afin dan klasifikasi nonlinear tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Uji ini melengkapi definisi linearitas Subbab A dan mengawali kajian kernel. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi dan pengambilan koefisien polinomial</h3></summary>

  <p><strong>Catatan:</strong> Linearitas tak mensyaratkan turunan atau integral.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan evaluasi di titik tetap dan pengambilan koefisien adalah peta linear.</p>

  <h4>Poin bahasan</h4>
  <p>Polinomial menjadi vektor lewat operasinya pada koefisien; evaluasi dan pengambilan koefisien mempertahankan kombinasi linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(p(t)=a+bt+ct^2\) di \(P_2(\mathbb R)\), definisikan \(\operatorname{ev}_1(p)=a+b+c\) dan \(\operatorname{coeff}_2(p)=c\), keduanya bernilai real.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil \(p,q\) dan \(\alpha,\beta\) umum. Bentuk \(\alpha p+\beta q\); evaluasi di titik tetap atau ambil koefisien terkait. Bandingkan dengan kombinasi hasil masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(p=1+2t+3t^2,\ q=2-t+t^2,\ \alpha=2,\beta=-1\). Langkah 1: \(2p-q=5t+5t^2\). Langkah 2: \(\operatorname{ev}_1(2p-q)=10=2(6)-2\), dan \(\operatorname{coeff}_2(2p-q)=5=2(3)-1\). Hasil akhir: Kedua peta mempertahankan kombinasi ini. Verifikasi: Identitas berlaku untuk polinomial umum. Latihan: Buktikan \(\operatorname{ev}_{-1}(p)=p(-1)\) linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi titik tetap dan satu koefisien di \(P_2(\mathbb R)\), bukan turunan atau integral.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan linearitas pada polinomial; peta bernilai skalar berkaitan dengan ruang dual. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.2 dan §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §1.B dan §3.A.</p>

  </details>

  <details>
  <summary><h3>D. Peta ditentukan nilai pada basis</h3></summary>

  <p><strong>Catatan:</strong> Citra vektor basis dapat dipilih bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun satu-satunya peta linear dengan nilai tertentu pada basis ruang berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspansi basis setiap vektor unik; karena itu nilai pada basis menentukan peta di seluruh ruang, dengan citra basis bebas dipilih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \(B=(b_1,\ldots,b_n)\) basis \(V\), untuk \(w_i\in W\) ada tepat satu peta linear dengan \(T(b_i)=w_i\): \(T(\sum c_ib_i)=\sum c_iw_i\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis \(v=\sum c_ib_i\), lalu tetapkan \(T(v)=\sum c_iw_i\). Keunikan koefisien menjamin definisi sah; periksa linearitas dan gunakan ekspansi untuk membuktikan keunikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Basis \(b_1=(1,1),b_2=(1,-1)\); tetapkan \(T(b_1)=(2,0),T(b_2)=(0,3)\). Langkah 1: \((3,1)=2b_1+b_2\). Langkah 2: \(T(3,1)=2(2,0)+(0,3)=(4,3)\). Hasil akhir: \(T(3,1)=(4,3)\). Verifikasi: \(2(1,1)+(1,-1)=(3,1)\). Latihan: Hitung \(T(1,3)\) dengan ekspansi basis yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku bagi basis berdimensi hingga; citra himpunan pembangkit bergantung linear harus mematuhi relasi ketergantungannya.</p>

  <h4>Keterkaitan</h4>
  <p>Penentuan melalui basis mendasari representasi matriks dan perbandingan ruang berdimensi hingga. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6 dan §2.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.B dan §3.C.</p>

  </details>

  <details>
  <summary><h3>E. Ruang L(V,W) dengan operasi titik demi titik</h3></summary>

  <p><strong>Catatan:</strong> Anggota ruang ini adalah peta; nolnya peta nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan peta linear \(V\to W\) membentuk ruang vektor dengan operasi titik demi titik.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah dan kelipatan skalar peta didefinisikan pada keluaran tiap vektor; keduanya membentuk ruang peta linear atas medan yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>\(L(V,W)\) memuat peta linear \(V\to W\), dengan \((S+T)(v)=S(v)+T(v)\), \((aT)(v)=aT(v)\); peta nol memenuhi \(0(v)=0_W\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah dan kelipatan peta linear tetap linear. Peta nol dan lawan \((-T)(v)=-T(v)\) juga linear; aksioma lain diwarisi dari \(W\) lewat operasi titik demi titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(S(x,y)=(x,0), T(x,y)=(0,y)\). Langkah 1: Keduanya linear karena keluarannya kombinasi linear koordinat. Langkah 2: \((S+T)(x,y)=(x,0)+(0,y)=(x,y)\). Hasil akhir: \(S+T=I\). Verifikasi: Pada \((2,-1)\), jumlah keluaran ialah \((2,-1)=I(2,-1)\). Latihan: Tentukan \((2S-T)(x,y)\) dan nilainya pada \((1,3)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas struktur ruang peta; komposisi berbeda dari penjumlahan titik demi titik dan tak selalu internal pada \(L(V,W)\).</p>

  <h4>Keterkaitan</h4>
  <p>Untuk dimensi hingga, basis kedua ruang menentukan dimensi ruang peta; jika \(W=\mathbb F\), terkait ruang dual. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.2 dan §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §1.B dan §3.A.</p>

  </details>

  <details>
  <summary><h3>F. Linear atas ℝ tetapi tidak atas ℂ</h3></summary>

  <p><strong>Catatan:</strong> Pelestarian penjumlahan saja tak menentukan medan skalar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan peta dapat linear atas real, tetapi tidak atas kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Linearitas bergantung pada medan: konjugasi mempertahankan penjumlahan dan skalar real, tetapi tidak semua skalar kompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan \(K:\mathbb C\to\mathbb C\) dengan \(K(z)=\overline z\). Syarat linearitas memakai skalar real atau kompleks sesuai medan ruang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan \(\overline{z+w}=\bar z+\bar w\) dan \(\overline{az}=a\bar z\) untuk \(a\in\mathbb R\); uji skalar \(i\). Jika \(K(iz)\ne iK(z)\), peta tak linear atas \(\mathbb C\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(K(z)=\overline z\). Langkah 1: Konjugasi mempertahankan penjumlahan dan \(K(az)=aK(z)\) untuk \(a\in\mathbb R\). Langkah 2: \(K(i\cdot1)=-i\), sedangkan \(iK(1)=i\). Hasil akhir: \(K\) linear atas \(\mathbb R\), bukan \(\mathbb C\). Verifikasi: \(-i\ne i\). Latihan: Buktikan \(J(z)=2\bar z\) linear atas \(\mathbb R\), tetapi tidak atas \(\mathbb C\).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan medan untuk konjugasi; keholomorfan dan persamaan Cauchy–Riemann tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menegaskan pentingnya menyebut medan saat membahas basis dan dimensi. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §1.B dan §3.A; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.2 dan §2.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kernel, ruang hasil, dan serat</h2></summary>

<p><strong>Catatan:</strong> Kernel berada di domain, ruang hasil di kodomain, dan serat menghubungkan keduanya melalui prapeta.</p>

  <details>
  <summary><h3>A. Kernel sebagai subruang domain</h3></summary>

  <p><strong>Catatan:</strong> Masukan yang menghasilkan keluaran nol merupakan unsur domain, bukan ruang keluaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kernel transformasi linear sebagai subruang domain dan menentukannya.</p>

  <h4>Poin bahasan</h4>
  <p>Kernel memuat vektor domain yang dipetakan ke nol kodomain; sifat subruangnya mengikuti linearitas. Nol domain dan kodomain dapat berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:V\to W\) linear atas medan \(\mathbb{F}\), \(\ker(T)=\{v\in V:T(v)=0_W\}\leq V\); \(0_W\) ialah nol di \(W\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Linearitas memberi \(T(0_V)=0_W\). Jika \(u,v\in\ker(T)\), maka \(T(au+bv)=aT(u)+bT(v)=0_W\); kernel memuat nol dan tertutup terhadap kombinasi linear, jadi subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(T(x,y,z)=(x+y,y+z)\). Tentukan kernelnya. Langkah 1: \(T(x,y,z)=0\) memberi \(x+y=0,\ y+z=0\). Langkah 2: Ambil \(y=-s\); maka \(x=z=s\). Hasil akhir: \(\ker(T)=\operatorname{span}\{(1,-1,1)\}\). Verifikasi: \(T(1,-1,1)=(0,0)\), dan semua solusi berbentuk \(s(1,-1,1)\). Latihan: Tentukan kernel \(S(x,y)=2x-y\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas sifat subruang kernel, bukan kriteria lengkap keterbalikan; dimensi domain dan kodomain tidak harus sama.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel mendasari keunikan prapeta dan hubungan dimensi domain, kernel, serta ruang hasil. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>B. Image sebagai subruang kodomain</h3></summary>

  <p><strong>Catatan:</strong> Untuk menunjukkan keluaran berada di ruang hasil, gunakan unsur domain sebagai saksinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ruang hasil sebagai subruang kodomain dan membedakannya dari kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang hasil memuat keluaran yang dicapai dari domain. Ketertutupan dibuktikan dengan menulis unsur sebagai keluaran; ruang hasil belum tentu seluruh kodomain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:V\to W\) linear atas medan \(\mathbb{F}\), \(\operatorname{im}(T)=\{T(v):v\in V\}\leq W\); ruang hasil merupakan subruang kodomain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena \(T(0_V)=0_W\), nol berada di ruang hasil. Jika \(T(u),T(v)\in\operatorname{im}(T)\), maka \(aT(u)+bT(v)=T(au+bv)\); kombinasi linear itu juga berada di ruang hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan basis ruang hasil bagi \(T:\mathbb{R}^3\to\mathbb{R}^2\) dengan \(T(x,y,z)=(x-y,2y+z)\). Langkah 1: Hitung citra basis standar, yakni \(T(1,0,0)=(1,0)\), \(T(0,1,0)=(-1,2)\), dan \(T(0,0,1)=(0,1)\). Langkah 2: Karena \((-1,2)=-(1,0)+2(0,1)\), vektor kedua dapat dihapus sehingga tersisa \((1,0)\) dan \((0,1)\) yang bebas linear. Hasil akhir: \(\operatorname{im}T=\mathbb{R}^2\) dengan basis \(\{(1,0),(0,1)\}\). Verifikasi: Untuk sembarang \((a,b)\in\mathbb{R}^2\), pilih \((a,0,b)\in\mathbb{R}^3\) agar \(T(a,0,b)=(a,b)\). Latihan: Tentukan basis \(\operatorname{im}S\) bagi \(S(x,y,z)=(x+2y,2x+4y,z)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas ruang hasil sebagai subruang kodomain; basis dan dimensinya dibahas berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Dalam representasi matriks, ruang hasil berkaitan dengan ruang kolom; kesamaannya dengan kodomain menyatakan surjektivitas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>C. Basis kernel dan image pada model koordinat</h3></summary>

  <p><strong>Catatan:</strong> Matriks membantu menghitung kernel di domain dan ruang hasil di kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan basis kernel dan ruang hasil transformasi yang direpresentasikan matriks.</p>

  <h4>Poin bahasan</h4>
  <p>Kernel diperoleh dari \(Ax=0\), ruang hasil direntang kolom \(A\), dan kolom pivot matriks asal membentuk basisnya. Basis kernel berada di domain, basis ruang hasil di kodomain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(A=\begin{bmatrix}1&1&0\\0&1&1\end{bmatrix}\), \(T(x)=Ax:\mathbb{R}^3\to\mathbb{R}^2\); \(\ker(T)=\{x:Ax=0\}\), \(\operatorname{im}(T)=\{Ax:x\in\mathbb{R}^3\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan \(Ax=0\) dan nyatakan solusi sebagai rentangan. Temukan kolom pivot melalui reduksi, pilih kolom terkait dari matriks asal, lalu verifikasi kedua basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(A=\begin{bmatrix}1&1&0\\0&1&1\end{bmatrix}\), cari basis kernel dan ruang hasil. Langkah 1: \(Ax=0\) memberi \(x_1=-x_2,\ x_3=-x_2\), jadi \(x=s(1,-1,1)\). Langkah 2: Dua kolom pertama bebas karena determinannya \(1\). Hasil akhir: Basis kernel \(\{(1,-1,1)\}\); basis ruang hasil \(\{(1,0),(1,1)\}\). Verifikasi: \(A(1,-1,1)=(0,0)\), dan dua kolom merentang \(\mathbb{R}^2\). Latihan: Tentukan basis kernel dan ruang hasil \(B=\begin{bmatrix}1&2&0\\0&0&1\end{bmatrix}\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas basis melalui sistem homogen dan kolom matriks; teorema dimensi dibahas terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Perhitungan menghubungkan ruang nol dan ruang kolom matriks dengan kernel dan ruang hasil transformasi linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

  <details>
  <summary><h3>D. Kernel evaluasi pada ruang polinomial</h3></summary>

  <p><strong>Catatan:</strong> Kernel ruang polinomial dapat ditentukan langsung tanpa menganggap polinomial sebagai daftar koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kernel transformasi evaluasi pada polinomial berderajat paling tinggi dua.</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi evaluasi mengirim polinomial ke nilainya pada titik tertentu; kernel memuat polinomial yang bernilai nol di semua titik itu. Selesaikan syarat melalui koefisien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(P_2\), definisikan \(E(p)=(p(0),p(1))\). Jika \(p(t)=a+bt+ct^2\), maka \(E(p)=(a,a+b+c)\) dan \(\ker(E)=\{p:p(0)=p(1)=0\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis \(p(t)=a+bt+ct^2\), terapkan \(p(0)=p(1)=0\), selesaikan persamaan koefisien, lalu nyatakan solusi sebagai rentangan dan verifikasi evaluasinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan kernel \(E(p)=(p(0),p(1))\) pada \(P_2\). Langkah 1: \(E(p)=0\) memberi \(a=0,\ a+b+c=0\). Langkah 2: Maka \(b=-c\) dan \(p(t)=c(t^2-t)\). Hasil akhir: \(\ker(E)=\operatorname{span}\{t^2-t\}\). Verifikasi: Polinomial itu nol di \(0,1\); \(E(1+2t)=(1,3)\). Latihan: Tentukan kernel \(F(p)=(p(1),p(2))\) pada \(P_2\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas syarat evaluasi melalui koefisien, tanpa teorema turunan atau teori akar tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperluas kernel dari ruang koordinat ke ruang vektor fungsi dan polinomial. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.B.</p>

  </details>

  <details>
  <summary><h3>E. Serat kosong atau translasi kernel</h3></summary>

  <p><strong>Catatan:</strong> Serat keluaran tercapai merupakan translasi kernel; serat keluaran yang tidak tercapai kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menggunakan \(T^{-1}(\{w\})=v_0+\ker(T)\) jika \(w\) tercapai.</p>

  <h4>Poin bahasan</h4>
  <p>Serat berisi semua unsur domain yang dipetakan ke keluaran tertentu. Jika \(v_0\) prapetanya, selisih prapeta lain dengannya berada di kernel; tanpa prapeta, serat kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:V\to W\), \(T^{-1}(\{w\})=\{v:T(v)=w\}\). Jika \(T(v_0)=w\), maka \(v_0+\ker(T)=\{v_0+k:k\in\ker(T)\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika \(T(v_0)=w\), maka \(T(v_0+k)=w\) untuk \(k\in\ker(T)\). Sebaliknya, \(T(v)=w\) memberi \(T(v-v_0)=0\), jadi \(v-v_0\in\ker(T)\). Tanpa prapeta, serat kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(T(x,y,z)=(x+y,y+z)\), cari serat \((2,3)\). Langkah 1: \(v_0=(2,0,3)\) adalah prapeta dan \(\ker(T)=\operatorname{span}\{(1,-1,1)\}\). Langkah 2: Semua prapeta berbentuk \((2,0,3)+s(1,-1,1)\). Hasil akhir: \(T^{-1}(\{(2,3)\})=\{(2+s,-s,3+s):s\in\mathbb{R}\}\). Verifikasi: Tiap unsur dipetakan ke \((2,3)\); persamaan \(x+y=2,\ y+z=3\) memastikan tidak ada prapeta lain. Latihan: Tentukan serat \((1,0)\) untuk \(S(x,y)=(x+y,x-y)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas serat satu keluaran tanpa mengandaikan invers; prapeta ada tepat saat keluaran berada di ruang hasil.</p>

  <h4>Keterkaitan</h4>
  <p>Jika persamaan linear tak homogen memiliki solusi, himpunannya merupakan translasi solusi homogen; gagasan ini menyiapkan kelas ekuivalensi terkait kernel. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Teorema rank–nullity dan kriteria bijeksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan teorema rank–nullity dengan memperluas basis kernel, lalu menggunakannya untuk menguji injektivitas, surjektivitas, dan bijektivitas. Teorema berlaku jika ruang asal berdimensi hingga.</p>

  <details>
  <summary><h3>A. Rank dan nullitas sebagai dimensi</h3></summary>

  <p><strong>Catatan:</strong> Rank dan nullitas adalah dimensi dua subruang berbeda; nilainya tidak menyamakan kernel dengan image.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rank dan nullitas dari basis image dan kernel.</p>

  <h4>Poin bahasan</h4>
  <p>Kernel adalah subruang ruang asal, sedangkan image subruang kodomain. Nullitas dan rank ialah dimensi masing-masing subruang, bukan ruang vektor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:V\to W\) linear, \(\ker T=\{v:T(v)=0_W\}\) dan \(\operatorname{im}T=\{T(v):v\in V\}\). Nullitas \(T=\dim(\ker T)\); rank \(T=\dim(\operatorname{im}T)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan \(T(v)=0_W\) untuk kernel dan cari semua citra untuk image. Tentukan basis keduanya, hitung banyak vektornya, dan nyatakan ruang ambien agar tidak tertukar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan rank dan nullitas peta \(T:\mathbb{R}^3\to\mathbb{R}^2\) dengan \(T(x,y,z)=(x-2y,2y+z)\). Langkah 1: Selesaikan \(x-2y=0\) dan \(2y+z=0\), memberi \(\ker T=\operatorname{span}\{(2,1,-2)\}\) sehingga \(\operatorname{nullity}(T)=1\). Langkah 2: Citra \(T(1,0,0)=(1,0)\) dan \(T(0,0,1)=(0,1)\) membentuk basis \(\mathbb{R}^2\), sehingga \(\operatorname{rank}(T)=2\). Hasil akhir: \(\operatorname{nullity}(T)=1\) dan \(\operatorname{rank}(T)=2\). Verifikasi: \(\operatorname{nullity}(T)+\operatorname{rank}(T)=1+2=3=\dim\mathbb{R}^3\). Latihan: Hitung rank dan nullitas \(S(x,y,z)=(x+y-z,2x+2y-2z)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Rank dan nullitas dibahas untuk ruang asal berdimensi hingga; dasar matriks dan sistem linear ada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Rank dan nullitas menjadi suku teorema pada Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>B. Bukti rank–nullity melalui basis kernel</h3></summary>

  <p><strong>Catatan:</strong> Citra vektor tambahan membentuk basis image jika bebas linear dan merentangnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan \(\dim V=\operatorname{nullity}(T)+\operatorname{rank}(T)\) untuk \(\dim V&lt;\infty\).</p>

  <h4>Poin bahasan</h4>
  <p>Perluas basis kernel menjadi basis \(V\); citra vektor tambahan menjadi basis image karena bebas linear dan merentang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika basis \((k_1,\ldots,k_r)\) bagi \(\ker T\) diperluas menjadi basis \(V\), \((k_1,\ldots,k_r,v_1,\ldots,v_s)\), maka \((T(v_1),\ldots,T(v_s))\) basis image dan \(\dim V=r+s\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap \(T(x)\) direntang oleh \(T(v_j)\), sebab komponen \(x\) pada arah \(k_i\) dipetakan ke nol. Jika \(\sum a_jT(v_j)=0\), maka \(\sum a_jv_j\in\ker T\); kebebasan basis \(V\) memaksa semua \(a_j=0\). Jadi citra itu basis image dan \(n=r+s\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(T(x,y,z)=(x+y,y+z)\), ambil \(k=(-1,1,-1)\). Langkah 1: \(k,e_1,e_2\) bebas dan membentuk basis \(\mathbb R^3\). Langkah 2: \(T(e_1)=(1,0)\), \(T(e_2)=(1,1)\) membentuk basis image. Hasil akhir: nullitas \(1\), rank \(2\), dan \(3=1+2\). Verifikasi: \(\det[k\ e_1\ e_2]=-1\ne0\). Latihan: Untuk \(U(x,y,z)=(x-y,0)\), cari basis kernel dan image serta verifikasi teorema.</p>

  <h4>Batas Cakupan</h4>
  <p>\(V\) harus berdimensi hingga; \(W\) boleh tak hingga karena image direntang oleh citra basis \(V\).</p>

  <h4>Keterkaitan</h4>
  <p>Bukti memakai perluasan basis dan mendasari kriteria bijeksi pada Subbab C–E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6.</p>

  </details>

  <details>
  <summary><h3>C. Injektif tepat ketika kernel trivial</h3></summary>

  <p><strong>Catatan:</strong> Kriteria kernel trivial berlaku untuk setiap peta linear, tidak hanya matriks persegi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan \(T\) injektif tepat ketika \(\ker T=\{0_V\}\).</p>

  <h4>Poin bahasan</h4>
  <p>Kesamaan citra setara dengan selisih vektor asal berada di kernel. Injektivitas berarti hanya vektor nol dipetakan ke nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>\(T:V\to W\) injektif jika \(T(u)=T(v)\) mengakibatkan \(u=v\). Karena \(T(u)=T(v)\) tepat ketika \(u-v\in\ker T\), ini ekuivalen dengan \(\ker T=\{0_V\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika \(T\) injektif dan \(T(x)=0_W=T(0_V)\), maka \(x=0_V\). Sebaliknya, jika kernel trivial dan \(T(u)=T(v)\), maka \(T(u-v)=0_W\), sehingga \(u=v\). Untuk \(V\) berdimensi hingga, ini ekuivalen dengan \(\operatorname{rank}(T)=\dim V\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(T:\mathbb R^2\to\mathbb R^3,\ T(x,y)=(x,y,0)\). Langkah 1: \(T(x,y)=0\) memberi \(x=y=0\), jadi kernel trivial. Langkah 2: Kesamaan dua citra memberi kesamaan koordinat pertama dan kedua. Hasil akhir: \(T\) injektif. Verifikasi: \(T(x_1,y_1)=T(x_2,y_2)\) memaksa \((x_1,y_1)=(x_2,y_2)\). Latihan: Uji injektivitas \(S(x,y)=(x+y,2x+2y)\) dengan menghitung kernelnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria kernel berlaku tanpa syarat dimensi; kesetaraan dengan rank maksimum memakai rank–nullity untuk ruang asal berdimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menguji injektivitas tanpa memeriksa semua pasangan vektor dan dipakai pada Subbab E. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.1.</p>

  </details>

  <details>
  <summary><h3>D. Surjektif dan basis ruang hasil</h3></summary>

  <p><strong>Catatan:</strong> Surjektivitas bergantung pada kodomain yang ditetapkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji surjektivitas dengan membandingkan image dan kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>\(T:V\to W\) surjektif tepat ketika \(\operatorname{im}T=W\). Jika \(V\) berdimensi hingga, citra basis \(V\) merentang image.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis \(B=(v_1,\ldots,v_n)\) dari \(V\) berdimensi hingga, \(\operatorname{im}T=\operatorname{span}\{T(v_1),\ldots,T(v_n)\}\). Jika \(W\) juga berdimensi hingga, surjektivitas setara dengan \(\operatorname{rank}(T)=\dim W\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kodomain, hitung citra setiap vektor basis \(V\), lalu uji apakah citra itu merentang \(W\). Jika \(W\) berdimensi hingga, bandingkan rank dengan \(\dim W\). Jangan mengganti kodomain saat menguji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(T:\mathbb R^2\to\mathbb R^2,\ T(x,y)=(x,0)\). Langkah 1: Citra basis ialah \((1,0)\) dan \((0,0)\), jadi image \(=\operatorname{span}\{(1,0)\}\). Langkah 2: Image bukan \(\mathbb R^2\), sebab \((0,1)\) tidak tercakup. Hasil akhir: Tidak surjektif ke \(\mathbb R^2\), tetapi surjektif ke image-nya. Verifikasi: Setiap \((a,0)\) ialah \(T(a,0)\). Latihan: Uji surjektivitas \(S(x,y)=(x+y,2x+2y)\) ke \(\mathbb R^2\).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesetaraan dengan rank berlaku untuk kodomain berdimensi hingga; perubahan kodomain mengubah spesifikasi peta.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi kriteria kernel dan menyiapkan perbandingan pada Subbab E. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.3.</p>

  </details>

  <details>
  <summary><h3>E. Injektif dan surjektif pada dimensi sama</h3></summary>

  <p><strong>Catatan:</strong> Ekuivalensi injektif dan surjektif mensyaratkan dimensi asal dan kodomain sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan injektivitas, surjektivitas, dan bijektivitas ekuivalen pada dimensi sama.</p>

  <h4>Poin bahasan</h4>
  <p>Rank–nullity menghubungkan dimensi asal, nullitas, dan rank. Jika dimensi asal dan kodomain sama, kernel trivial memaksa rank penuh, dan rank penuh memaksa nullitas nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:V\to W\) linear dengan \(\dim V=\dim W=n&lt;\infty\), injektif, surjektif, dan bijektif ekuivalen; semuanya setara dengan nullitas \(0\) dan rank \(n\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika \(T\) injektif, nullitasnya nol; rank–nullity memberi rank \(n=\dim W\), jadi surjektif. Jika surjektif, rank \(n\), sehingga nullitas nol dan \(T\) injektif. Bijektif berarti injektif sekaligus surjektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(T:\mathbb R^2\to\mathbb R^2,\ T(x,y)=(x+y,y)\). Langkah 1: \(T(x,y)=0\) memberi \(y=x=0\), jadi injektif dan rank \(2\). Langkah 2: Untuk \((a,b)\), pilih \(y=b,\ x=a-b\). Hasil akhir: \(T\) bijektif. Verifikasi: \(T^{-1}(a,b)=(a-b,b)\). Latihan: Tentukan apakah \(S(x,y)=(x+y,2x+2y)\) injektif, surjektif, atau bijektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekuivalensi mensyaratkan kedua ruang berdimensi hingga dan sama; tanpa syarat itu, injektivitas dan surjektivitas dapat berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menghubungkan rank–nullity dengan invers dan isomorfisme pada bab lanjutan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.6.</p>

  </details>

  <details>
  <summary><h3>F. Batas rank untuk komposisi</h3></summary>

  <p><strong>Catatan:</strong> Komposisi dapat menghilangkan informasi; rank-nya tidak selalu sama dengan rank peta penyusun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan rank komposisi tidak melebihi rank masing-masing peta.</p>

  <h4>Poin bahasan</h4>
  <p>Image komposisi adalah citra image peta pertama oleh peta kedua, sehingga termuat dalam image peta kedua. Dimensinya juga tidak melebihi dimensi image pertama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:U\to V\) dan \(S:V\to W\) linear berdimensi hingga, \(\operatorname{im}(S\circ T)=S(\operatorname{im}T)\subseteq\operatorname{im}S\). Maka \(\operatorname{rank}(S\circ T)\leq\min\{\operatorname{rank}S,\operatorname{rank}T\}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Inklusi image memberi \(\operatorname{rank}(S\circ T)\leq\operatorname{rank}S\). Pembatasan \(S\) pada \(\operatorname{im}T\) memiliki image berdimensi paling besar \(\operatorname{rank}T\). Gabungkan kedua batas dan periksa contoh rank komposisi yang lebih kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: \(T(x,y)=(x,0)\), \(S(x,y)=(0,y)\) pada \(\mathbb R^2\). Langkah 1: Masing-masing image berdimensi \(1\), jadi rank \(T=\) rank \(S=1\). Langkah 2: \((S\circ T)(x,y)=S(x,0)=(0,0)\). Hasil akhir: Rank komposisi \(0\leq\min\{1,1\}\). Verifikasi: \(S\) memetakan seluruh image \(T\) ke nol. Latihan: Untuk \(T(x,y)=(x,0)\), \(S(x,y)=(x+y,y)\), cari rank \(S,T,S\circ T\).</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen dimensi mengasumsikan ruang berdimensi hingga; komposisi mensyaratkan kodomain \(T\) sesuai dengan ruang asal \(S\).</p>

  <h4>Keterkaitan</h4>
  <p>Batas rank berkaitan dengan komposisi peta linear dan perkalian matriks setelah basis dipilih. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Matriks representasi transformasi</h2></summary>

<p><strong>Catatan:</strong> Bangun matriks dari citra basis dan bedakan koordinat domain dari koordinat kodomain.</p>

  <details>
  <summary><h3>A. Kolom sebagai koordinat citra basis</h3></summary>

  <p><strong>Catatan:</strong> Citra standar bukan selalu kolom matriks jika basis keluaran tidak standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun matriks transformasi linear relatif terhadap basis terurut domain dan kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang berdimensi hingga \(V,W\) atas medan yang sama, dengan basis terurut \(B=(b_1,\ldots,b_n)\) dan \(C=(c_1,\ldots,c_m)\), kolom ke-\(j\) adalah koordinat \(T(b_j)\) relatif terhadap \(C\), bukan selalu komponen standar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:V\to W\), \([T]_{C\leftarrow B}=[[T(b_1)]_C\ \cdots\ [T(b_n)]_C]\in\mathbb{F}^{m\times n}\); \(T(b_j)=\sum_i([T(b_j)]_C)_i c_i\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung \(T(b_j)\), nyatakan tiap citra sebagai kombinasi \(C\), lalu susun koefisiennya sebagai kolom berurutan. Matriks hasil berukuran \(m\times n\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk \(T(x,y)=(x+2y,y)\), \(B=((1,1),(1,-1))\), \(C=((1,0),(1,1))\), cari matriksnya. Langkah 1: \(T(b_1)=(3,1)=2(1,0)+(1,1)\), \(T(b_2)=(-1,-1)=0(1,0)-(1,1)\). Langkah 2: Koordinatnya \((2,1)\) dan \((0,-1)\). Hasil akhir: \([T]_{C\leftarrow B}=\begin{bmatrix}2&amp;0\\1&amp;-1\end{bmatrix}\). Verifikasi: Kolomnya tepat koordinat kedua citra. Latihan: Cari kolom pertama jika \(b_1=(2,1)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas transformasi linear antara ruang berdimensi hingga dengan basis terurut; operasi matriks dasar, determinan, dan sistem linear telah dibahas dalam Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Kolom-kolom ini mendasari identitas evaluasi koordinat pada Subbab B. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2 dan §4.4.</p>

  </details>

  <details>
  <summary><h3>B. Identitas evaluasi koordinat</h3></summary>

  <p><strong>Catatan:</strong> Jika jawaban diminta sebagai objek semula, lengkapi perhitungan dengan rekonstruksinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menggunakan identitas \([T(v)]_C=[T]_{C\leftarrow B}[v]_B\).</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat \([v]_B\) berisi koefisien basis \(B\). Oleh linearitas, koefisien itu membobot kolom matriks representasi dan menghasilkan koordinat \(T(v)\) relatif terhadap \(C\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \([v]_B=(\alpha_1,\ldots,\alpha_n)^{\mathsf T}\), maka \(v=\sum_j\alpha_jb_j\) dan \([T]_{C\leftarrow B}[v]_B=\sum_j\alpha_j[T(b_j)]_C=[T(v)]_C\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan \([v]_B\), kalikan dengan \([T]_{C\leftarrow B}\) untuk memperoleh \([T(v)]_C\), lalu rekonstruksi \(T(v)\) jika jawaban diminta sebagai objek di \(W\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan \(T,B,C\) pada A untuk mencari \(T(3,1)\). Langkah 1: \((3,1)=2(1,1)+(1,-1)\), jadi \([v]_B=(2,1)^{\mathsf T}\). Langkah 2: \(\begin{bmatrix}2&amp;0\\1&amp;-1\end{bmatrix}\begin{bmatrix}2\\1\end{bmatrix}=(4,1)^{\mathsf T}\), maka \(T(v)=4(1,0)+(1,1)\). Hasil akhir: \(T(3,1)=(5,1)\). Verifikasi: \(T(3,1)=(3+2,1)\). Latihan: Tentukan \([v]_B,[T(v)]_C,T(v)\) untuk \(v=(1,0)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas berlaku untuk transformasi linear dengan basis terurut; \([T(v)]_C\) berbeda dari komponen standar \(T(v)\), kecuali \(C\) basis standar.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas memakai koordinat basis dan memeriksa perubahan basis pada Bab 14C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>C. Matriks evaluasi dua titik pada P₂</h3></summary>

  <p><strong>Catatan:</strong> Perbedaan jenis objek tidak menghalangi penggunaan satu mekanisme representasi matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk matriks transformasi linear dari ruang polinomial ke ruang koordinat melalui citra basis.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang \(P_2(\mathbb{R})\) memuat polinomial real berderajat paling tinggi dua, dengan basis \((1,t,t^2)\). Evaluasi di \(0,1\) memetakan polinomial ke pasangan real, sehingga matriks berukuran \(2\times3\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan \(E(p)=(p(0),p(1))\). Relatif terhadap \((1,t,t^2)\) dan basis standar, matriksnya \(\begin{bmatrix}1&amp;0&amp;0\\1&amp;1&amp;1\end{bmatrix}\), sebab citra basis berturut-turut \((1,1),(0,1),(0,1)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiap polinomial basis di \(0,1\), susun hasil sebagai kolom, lalu verifikasi dengan polinomial umum \(p(t)=a+bt+ct^2\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan matriks peta evaluasi \(E:P_2(\mathbb{R})\to\mathbb{R}^2\), \(E(p)=(p(1),p(2))\), terhadap basis standar \(B=(1,t,t^2)\) dan \(C=((1,0),(0,1))\). Langkah 1: Hitung \(E(1)=(1,1)\), \(E(t)=(1,2)\), dan \(E(t^2)=(1,4)\). Langkah 2: Susun ketiga vektor itu sebagai kolom matriks. Hasil akhir: \([E]_{C\leftarrow B}=\begin{bmatrix}1&1&1\\1&2&4\end{bmatrix}\). Verifikasi: Untuk \(p(t)=2-t+3t^2\), \([E]_{C\leftarrow B}(2,-1,3)^{\mathsf T}=(4,12)^{\mathsf T}=(p(1),p(2))^{\mathsf T}\). Latihan: Tentukan matriks evaluasi \(F(p)=(p(-1),p(1))\) pada pasangan basis yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas evaluasi polinomial berderajat paling tinggi dua pada dua titik; \(P_2(\mathbb{R})\) bukan \(\mathbb{R}^3\), tetapi terhubung melalui koordinat basis polinomial.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel peta evaluasi dikaji melalui ruang nol matriks representasinya, dengan membedakan polinomial dari vektor koordinat. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2 dan §4.4.</p>

  </details>

  <details>
  <summary><h3>D. Rank representasi dan pilihan basis</h3></summary>

  <p><strong>Catatan:</strong> Dimensi invariant meskipun entri dan label koordinat berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kesamaan rank matriks representasi dan dimensi citra transformasi linear.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan koordinat basis adalah isomorfisme yang mempertahankan dimensi; ruang kolom matriks representasi menyatakan citra transformasi dalam koordinat kodomain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:V\to W\), \(\operatorname{rank}T=\dim(\operatorname{im}T)\). Karena \(\operatorname{Col}([T]_{C\leftarrow B})=\{[w]_C:w\in\operatorname{im}T\}\), rank matriks sama dengan \(\dim(\operatorname{im}T)\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kolom matriks adalah koordinat citra basis domain; kombinasinya menghasilkan koordinat seluruh citra \(T\). Koordinat kodomain mempertahankan dimensi, maka rank matriks sama dengan dimensi citra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan matriks \(\begin{bmatrix}2&amp;0\\1&amp;-1\end{bmatrix}\) dari A. Langkah 1: Determinannya \(2(-1)-0(1)=-2\ne0\). Langkah 2: Matriks dapat dibalik, sehingga kolomnya bebas linear dan ruang kolom berdimensi dua. Hasil akhir: Rank representasi dan \(\dim(\operatorname{im}T)\) adalah \(2\). Verifikasi: \(T(1,1)=(3,1)\) dan \(T(1,-1)=(-1,-1)\) bukan kelipatan. Latihan: Tentukan rank \(\begin{bmatrix}1&amp;2&amp;3\\2&amp;4&amp;6\end{bmatrix}\) dan dimensi citranya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan rank berlaku untuk matriks persegi maupun tidak persegi; determinan hanya membantu pada contoh persegi, bukan definisi rank transformasi.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan rank membandingkan citra saat basis domain atau kodomain berubah, sebagaimana dibahas pada Bab 14F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.6.</p>

  </details>

  <details>
  <summary><h3>E. Dimensi ruang semua transformasi</h3></summary>

  <p><strong>Catatan:</strong> Basis ruang peta menunjukkan bahwa semua entri matriks dapat dipilih bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun basis ruang transformasi linear dari peta yang ditentukan melalui citra vektor basis domain.</p>

  <h4>Poin bahasan</h4>
  <p>Jika \(\dim V=n,\dim W=m\), setiap \(T:V\to W\) ditentukan oleh \(n\) citra vektor basis domain; masing-masing dapat dipilih bebas di \(W\).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tulis \(\mathcal{L}(V,W)\). Untuk basis \(B=(b_1,\ldots,b_n)\), \(C=(c_1,\ldots,c_m)\), definisikan \(E_{ij}(b_k)=\delta_{jk}c_i\), dengan \(\delta_{jk}=1\) jika \(j=k\), selain itu \(0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis \(T(b_j)=\sum_i a_{ij}c_i\). Maka \(T=\sum_{i,j}a_{ij}E_{ij}\); koefisien citra basis juga membuktikan kebebasan linear keluarga \(E_{ij}\). Jadi keluarga itu basis dan \(\dim\mathcal{L}(V,W)=mn\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cari dimensi \(\mathcal{L}(P_2(\mathbb{R}),\mathbb{R}^2)\). Langkah 1: \(P_2(\mathbb{R})\) berdimensi \(3\), sedangkan \(\mathbb{R}^2\) berdimensi \(2\). Langkah 2: \(\dim\mathcal{L}(V,W)=(\dim W)(\dim V)=2\cdot3=6\). Hasil akhir: Dimensinya \(6\). Verifikasi: Citra tiga vektor basis masing-masing memerlukan dua koefisien real. Latihan: Tentukan dimensi \(\mathcal{L}(\mathbb{R}^2,P_2(\mathbb{R}))\) dan banyak koefisien bebasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk ruang berdimensi hingga atas medan yang sama; dimensi ruang seluruh transformasi berbeda dari dimensi citra atau rank satu transformasi.</p>

  <h4>Keterkaitan</h4>
  <p>Untuk \(W=\mathbb{F}\), \(\mathcal{L}(V,\mathbb{F})\) adalah ruang dual \(V\), penghubung ke Bab 18B. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.D; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pergantian basis dan diagram koordinat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan arah konversi koordinat dan perubahan representasi dari definisi matriks transisi; diagonalisasi dan bentuk kanonik tidak dibahas.</p>

  <details>
  <summary><h3>A. Matriks transisi sebagai koordinat basis lama</h3></summary>

  <p><strong>Catatan:</strong> Tentukan arah konversi dari persamaan definisi, bukan letak subskrip.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun matriks transisi B ke C dan mengujinya pada vektor.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom transisi memuat koordinat basis B terhadap C. Matriks mengubah koordinat, bukan vektor; arahnya ditentukan oleh persamaan masukan dan keluaran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis B=(b₁,…,bₙ) dan C=(c₁,…,cₙ) pada ruang berdimensi n atas medan 𝔽, [v]_C=P_C←B[v]_B; kolom ke-j P_C←B ialah [bⱼ]_C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan tiap bⱼ dalam basis C, susun koordinatnya sebagai kolom P_C←B, lalu uji [v]_C=P_C←B[v]_B pada v yang koordinatnya diketahui di kedua basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: B=((1,1),(1,−1)), C=((1,0),(1,1)). Langkah 1: Koordinat kedua vektor B dalam C ialah (0,1) dan (2,−1). Langkah 2: Susun kolom, P_C←B=[[0,2],[1,−1]]. Hasil akhir: [v]_C=P_C←B[v]_B. Verifikasi: Untuk v=(1,1), [v]_B=(1,0), sehingga P_C←B[v]_B=(0,1)=[v]_C. Latihan: Hitung koordinat v=(2,0) di kedua basis dan verifikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas transisi antarbasis berdimensi sama; operasi matriks dan sistem linear telah dibahas dalam Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Matriks transisi memakai basis dan koordinat, sedangkan komposisinya dibahas pada Subbab 14B. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7; Howard Anton &amp; Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.6.</p>

  </details>

  <details>
  <summary><h3>B. Invers dan komposisi matriks transisi</h3></summary>

  <p><strong>Catatan:</strong> Transisi balik menguji arah dan urutan faktor matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan transisi balik adalah invers dan transisi berantai mengikuti urutan koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>Transisi B ke C dan C ke B saling membatalkan. Dalam rantai, faktor yang diterapkan lebih dahulu berada di kanan; hasilnya membawa koordinat ke basis tujuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis B,C,D pada ruang berdimensi n, P_B←C P_C←B=Iₙ dan P_B←C=(P_C←B)⁻¹; [v]_D=P_D←C P_C←B[v]_B, jadi P_D←B=P_D←C P_C←B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan koordinat berarah jelas, substitusikan koordinat antara dengan faktor pertama di kanan, lalu gunakan keunikan koordinat untuk memperoleh identitas dan invers transisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: P_C←B=[[0,2],[1,−1]]. Langkah 1: Determinannya −2, sehingga matriks dapat dibalik. Langkah 2: Invers 2×2-nya [[1/2,1],[1/2,0]]. Hasil akhir: P_B←C=[[1/2,1],[1/2,0]]. Verifikasi: P_B←C P_C←B=I₂. Latihan: Hitung [v]_B dari [v]_C=(3,2) menggunakan transisi balik.</p>

  <h4>Batas Cakupan</h4>
  <p>Antarbasis ruang berdimensi sama, matriks transisi berukuran sama dan dapat dibalik; pemetaan yang bukan isomorfisme tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini memakai invers dan perkalian matriks serta menjadi dasar diagram koordinat pada Subbab 14F. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7; Howard Anton &amp; Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.6.</p>

  </details>

  <details>
  <summary><h3>C. Mengubah basis domain dan kodomain sekaligus</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus dari arah koordinat mencegah kekeliruan konjugasi saat basis domain dan kodomain berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan perubahan matriks pemetaan linear saat kedua basis berubah.</p>

  <h4>Poin bahasan</h4>
  <p>Perubahan basis domain mengubah masukan sebelum pemetaan; perubahan basis kodomain mengubah keluaran sesudahnya. Matriks transisinya tidak harus sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T:V→W, M_lama=[T]_{C_lama←B_lama} dan M_baru=[T]_{C_baru←B_baru}. Jika [v]_{B_lama}=R[v]_{B_baru} dan [w]_{C_lama}=S[w]_{C_baru}, maka M_baru=S⁻¹M_lama R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan koordinat lama melalui koordinat baru pada domain dan kodomain. Substitusikan hubungan domain ke persamaan pemetaan, lalu kalikan keluaran dengan S⁻¹ di kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: M_lama=[[1,2],[0,1]], R=[[1,1],[1,−1]], S=[[1,1],[0,1]]. Langkah 1: S⁻¹=[[1,−1],[0,1]] dan M_lama R=[[3,−1],[1,−1]]. Langkah 2: S⁻¹M_lama R=[[2,0],[1,−1]]. Hasil akhir: M_baru=[[2,0],[1,−1]]. Verifikasi: Masukan baru (1,0) menjadi (1,1) di domain lama; keluarannya (3,1), lalu menjadi (2,1) di kodomain baru. Latihan: Hitung keluaran baru untuk masukan (0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku bagi pemetaan antarruang berdimensi hingga dengan perubahan basis dapat dibalik; konjugasi dibahas pada Subbab 14D.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini menggabungkan representasi pemetaan linear dan transisi pada Subbab 14A–14B. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7.</p>

  </details>

  <details>
  <summary><h3>D. Operator dengan basis sama di dua sisi</h3></summary>

  <p><strong>Catatan:</strong> Operator memakai ruang yang sama pada domain dan kodomain; arah koordinat menentukan urutan faktor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung representasi operator saat basis ruang diganti.</p>

  <h4>Poin bahasan</h4>
  <p>Operator linear memetakan ruang ke dirinya. Jika basis domain dan kodomain diganti dengan basis sama, rumus umum Subbab 14C memberi rumus perubahan representasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T:V→V, jika [v]_{B_lama}=P[v]_{B_baru}, maka M_lama=[T]_{B_lama←B_lama} dan M_baru=[T]_{B_baru←B_baru} memenuhi M_baru=P⁻¹M_lama P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan P yang mengubah koordinat baru ke lama, hitung P⁻¹M_lama P, lalu uji keluaran pada kolom koordinat baru melalui kedua basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: M_lama=[[1,2],[0,1]], P=[[1,1],[1,−1]]. Langkah 1: P⁻¹=[[1/2,1/2],[1/2,−1/2]] dan M_lama P=[[3,−1],[1,−1]]. Langkah 2: P⁻¹M_lama P=[[2,−1],[1,0]]. Hasil akhir: M_baru=[[2,−1],[1,0]]. Verifikasi: Masukan baru (1,0) menjadi (1,1) di basis lama; keluarannya (3,1), lalu P⁻¹(3,1)=(2,1). Latihan: Hitung keluaran baru untuk masukan (0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas perubahan representasi tanpa basis khusus; eigenvektor, diagonalisasi, dan bentuk kanonik tidak termasuk.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini mengkhususkan Subbab 14C dengan matriks transisi sama di kedua sisi; pemilihan basis untuk bentuk khusus dibahas lebih lanjut. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7.</p>

  </details>

  <details>
  <summary><h3>E. Pergantian basis polinomial tanpa turunan</h3></summary>

  <p><strong>Catatan:</strong> Basis polinomial menunjukkan transisi berlaku pada ruang abstrak, bukan hanya vektor koordinat biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun transisi polinomial dengan menguraikan basis terhadap basis tujuan.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat monomial ialah koefisien menurut pangkat; kolom transisi memuat koefisien polinomial basis. Perkalian mengubah koordinat, bukan polinomial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada P₂(ℝ), polinomial real berderajat paling tinggi dua, ambil E=(1,t,t²), B=(1,t−1,(t−1)²); [p]_E=P_E←B[p]_B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan anggota B dalam 1,t,t², susun koefisiennya sebagai kolom sesuai urutan basis, lalu uji hasil kali pada koordinat p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: E=(1,t,t²), B=(1,t−1,(t−1)²), q=1+3(t−1)−2(t−1)². Langkah 1: Kolom koefisien memberi P_E←B=[[1,−1,1],[0,1,−2],[0,0,1]]. Langkah 2: P_E←B(1,3,−2)ᵀ=(−4,7,−2)ᵀ. Hasil akhir: [q]_B=(1,3,−2)ᵀ dan q=−4+7t−2t². Verifikasi: Pengembangan langsung memberi −4+7t−2t². Latihan: Tentukan koordinat 5+4t−t² terhadap B.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada polinomial dan matriks di P₂(ℝ); deret Taylor, turunan, integral, dan perubahan variabel tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Perhitungan menerapkan koordinat dan basis pada ruang polinomial dengan prosedur Subbab 14A. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Howard Anton &amp; Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §4.4.</p>

  </details>

  <details>
  <summary><h3>F. Audit invariant dan arah transisi</h3></summary>

  <p><strong>Catatan:</strong> Beberapa vektor dan sifat invariant dapat mengungkap kesalahan arah yang luput pada satu uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit arah transisi dan representasi melalui rekonstruksi, komposisi balik, dan rank.</p>

  <h4>Poin bahasan</h4>
  <p>Koordinat benar merekonstruksi vektor yang sama, dan transisi balik memberi identitas. Rank representasi pemetaan linear tetap karena perubahan basis dapat dibalik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika P=P_C←B, maka P_B←C P=Iₙ. Representasi terkait lewat perkalian kiri dan kanan dengan matriks dapat dibalik, sehingga rank—dimensi ruang kolom—tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji hasil kali transisi dengan invers terhadap identitas, rekonstruksi vektor pada kedua basis, lalu bandingkan rank representasi sebelum dan sesudah perubahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: B=((1,1),(1,−1)), C=((1,0),(1,1)), P_C←B=[[0,2],[1,−1]]. Langkah 1: Untuk v=(3,1), koordinatnya di B dan C ialah (2,1). Langkah 2: Untuk v=(1,0), koordinatnya B=(1/2,1/2), C=(1,0). Hasil akhir: P mengubah koordinat B menjadi C. Verifikasi: P(2,1)ᵀ=(2,1)ᵀ dan P(1/2,1/2)ᵀ=(1,0)ᵀ; P_B←C P=I₂. Latihan: Hitung koordinat (0,2) pada kedua basis dan uji transisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat satu vektor dapat kebetulan sama pada dua basis, jadi satu uji tak cukup. Invariant terbatas pada rekonstruksi, invers, dan rank; nilai eigen serta diagonalisasi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Audit menggabungkan transisi Subbab 14A–14B dan perubahan representasi Subbab 14C–14D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Komposisi, restriksi, dan invers linear</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan operasi peta linear dengan matriks serta menekankan kecocokan domain dan kodomain.</p>

  <details>
  <summary><h3>A. Komposisi linear dengan ruang perantara cocok</h3></summary>

  <p><strong>Catatan:</strong> Kecocokan ruang perantara memastikan komposisi terdefinisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan komposisi peta linear tetap linear dan menentukan urutan penerapannya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk T: U → V dan S: V → W, S∘T menerapkan T lalu S; kodomain T harus sama dengan domain S.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang atas medan 𝔽, (S∘T)(u)=S(T(u)). Jika S,T linear, (S∘T)(αu₁+βu₂)=α(S∘T)(u₁)+β(S∘T)(u₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kodomain T sama dengan domain S; hitung T lebih dahulu, lalu S. Gunakan linearitas keduanya untuk memeriksa komposisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T(x,y)=(x+y,y), S(a,b)=a−b. Langkah 1: T(x,y)=(x+y,y). Langkah 2: S(T(x,y))=(x+y)−y. Hasil akhir: (S∘T)(x,y)=x. Verifikasi: Komposisi pada αu+βv sama dengan α(S∘T)(u)+β(S∘T)(v). Latihan: Jika R(t)=(t,2t), tentukan (S∘R)(t) dan buktikan linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas komposisi dan kecocokan domain-kodomain; perkalian matriks dibahas pada Subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi dasar produk matriks yang merepresentasikan komposisi pada Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>B. Matriks komposisi dan basis perantara yang sama</h3></summary>

  <p><strong>Catatan:</strong> Ukuran matriks dan basis ruang perantara harus cocok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan rumus matriks komposisi dengan basis konsisten dan menghitung hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks peta bergantung pada basis domain dan kodomain. Basis kodomain peta pertama harus sama dengan basis domain peta kedua; jika berbeda, sisipkan perubahan basis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis B,C,D pada U,V,W, matriks komposisi memenuhi M<sub>D←B</sub>(S∘T)=M<sub>D←C</sub>(S)M<sub>C←B</sub>(T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan basis tiap domain-kodomain, samakan basis perantara, lalu kalikan matriks peta kedua di kiri matriks pertama; periksa ukurannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T=[[1,1],[0,1]], S=[[1,−1]] pada basis standar. Langkah 1: Basis perantara sama. Langkah 2: ST=[[1,−1]][[1,1],[0,1]]=[[1,0]]. Hasil akhir: Matriks S∘T ialah [[1,0]], jadi (S∘T)(x,y)=x. Verifikasi: S(T(x,y))=(x+y)−y=x. Latihan: Hitung R∘T jika R=[[2,0],[1,1]].</p>

  <h4>Batas Cakupan</h4>
  <p>Basis representasi ditentukan; basis perantara berbeda memerlukan matriks perubahan basis sebelum perkalian.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini menghubungkan komposisi pada Subbab A dengan koordinat dan perubahan basis. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.2.</p>

  </details>

  <details>
  <summary><h3>C. Restriksi peta pada subruang</h3></summary>

  <p><strong>Catatan:</strong> Restriksi dapat mengubah kernel dan sifat injektif atau surjektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan restriksi peta linear pada subruang dan menentukan citranya.</p>

  <h4>Poin bahasan</h4>
  <p>Restriksi mempertahankan aturan peta dengan masukan dari subruang; linearitas diwarisi dari ruang asal. Citra berada di kodomain, tetapi tidak harus sama dengan domain restriksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T: V→W linear dan U⊆V subruang, T|<sub>U</sub>:U→W diberikan oleh T|<sub>U</sub>(u)=T(u); T(U)={T(u):u∈U} subruang W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan U subruang V, batasi masukan pada U, lalu tentukan T(u) untuk semua u∈U dan pastikan hasilnya di kodomain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T(x,y)=(x+y,y), U=span{(1,0)}. Langkah 1: u∈U berbentuk (t,0). Langkah 2: T(t,0)=(t,0). Hasil akhir: T(U)=span{(1,0)} dan T|<sub>U</sub>(t,0)=(t,0). Verifikasi: T|<sub>U</sub>(αu+βv)=αT|<sub>U</sub>(u)+βT|<sub>U</sub>(v). Latihan: Tentukan T(U) jika U=span{(1,1)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Restriksi tidak menjamin subruang dipetakan ke dirinya; citra dapat berada di subruang lain pada kodomain. Peta hasil bagi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Restriksi mengungkap perilaku peta pada bagian domain dan membantu memahami pemetaan yang melibatkan subruang. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1.</p>

  </details>

  <details>
  <summary><h3>D. Invers fungsi bijektif otomatis linear</h3></summary>

  <p><strong>Catatan:</strong> Linearitas invers perlu dibuktikan, bukan diasumsikan dari keberadaannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan invers peta linear bijektif juga linear.</p>

  <h4>Poin bahasan</h4>
  <p>Bijektivitas memberi prapeta tunggal; linearitas peta asal lalu membuktikan linearitas invers. Invers fungsi berbeda dari prapeta himpunan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika T:V→W bijektif, T⁻¹(T(v))=v dan T(T⁻¹(w))=w. Untuk T linear, T⁻¹(αw₁+βw₂)=αT⁻¹(w₁)+βT⁻¹(w₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kebijektifan untuk prapeta tunggal; tetapkan x=T⁻¹(w₁), y=T⁻¹(w₂), lalu pakai linearitas T dan keunikan prapeta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau bijeksi linear T:ℝ²→ℝ² dengan T(x,y)=(2x+y,x+y). Langkah 1: Selesaikan 2x+y=a dan x+y=b sehingga x=a−b dan y=−a+2b; fungsi inversnya T⁻¹(a,b)=(a−b,−a+2b). Langkah 2: Periksa T⁻¹(ca+a′,cb+b′)=(c(a−b)+(a′−b′),c(−a+2b)+(−a′+2b′))=cT⁻¹(a,b)+T⁻¹(a′,b′). Hasil akhir: T⁻¹ linear dan matriksnya [[1,−1],[−1,2]]. Verifikasi: T(T⁻¹(a,b))=(2(a−b)+(−a+2b),(a−b)+(−a+2b))=(a,b). Latihan: Tentukan invers T(x,y)=(3x−y,x) dan buktikan linearitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Invers linear memerlukan peta asal linear dan bijektif; tanpa bijektivitas, invers fungsi pada seluruh kodomain tidak ada.</p>

  <h4>Keterkaitan</h4>
  <p>Invers linear membantu menentukan isomorfisme ruang berhingga dimensi dan membalik perubahan koordinat. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.D.</p>

  </details>

  <details>
  <summary><h3>E. Kernel komposisi dan relasi citra</h3></summary>

  <p><strong>Catatan:</strong> Citra tak nol peta pertama dapat berada dalam kernel peta kedua, memperbesar kernel komposisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan hubungan kernel komposisi dengan prapeta kernel peta kedua dan membandingkan kernel.</p>

  <h4>Poin bahasan</h4>
  <p>u berada di ker(S∘T) tepat ketika T(u) berada di ker S; maka ker T⊆ker(S∘T). Kesamaan bergantung pada perilaku S terhadap citra T.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T:U→V dan S:V→W, ker(S∘T)=T⁻¹(ker S)={u:T(u)∈ker S}, dengan T⁻¹ prapeta himpunan, bukan invers fungsi; ker T⊆ker(S∘T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis S(T(u))=0, setara dengan T(u)∈ker S. Lalu gunakan T(u)=0 untuk memperoleh ker T⊆ker(S∘T), dan periksa unsur tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T(x,y)=(x,0), S(a,b)=b. Langkah 1: ker T=span{(0,1)}. Langkah 2: (S∘T)(x,y)=S(x,0)=0. Hasil akhir: ker(S∘T)=ℝ², sehingga ker T⊊ker(S∘T). Verifikasi: ker S=span{(1,0)} dan T⁻¹(ker S)=ℝ². Latihan: Jika S(a,b)=a, tentukan kedua kernel dan periksa inklusinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas kernel komposisi dan inklusinya; kesamaan berlaku tepat jika T(u)∈ker S mengakibatkan T(u)=0.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan ini melengkapi pembahasan kernel dan menunjukkan pengaruh komposisi terhadap unsur yang dipetakan ke nol. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Isomorfisme dan klasifikasi dimensi hingga</h2></summary>

<p><strong>Catatan:</strong> Bedakan kesamaan objek dari kesamaan struktur melalui peta pembanding.</p>

  <details>
  <summary><h3>A. Definisi dan konstruksi isomorfisme dari basis</h3></summary>

  <p><strong>Catatan:</strong> Isomorfisme menjaga operasi, bukan sekadar banyaknya elemen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa peta yang mengirim basis ke basis lain dengan panjang sama merupakan isomorfisme linear.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang harus atas medan yang sama. Basis berurutan dengan panjang sama menentukan perluasan linear unik melalui koordinat setiap vektor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V,W berdimensi n atas 𝔽, berbasis B=(b₁,…,bₙ) dan C=(c₁,…,cₙ). Peta linear T dengan T(bᵢ)=cᵢ memenuhi T(∑aᵢbᵢ)=∑aᵢcᵢ; jika bijektif, T isomorfisme dan V≅W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan vektor terhadap B, ganti bᵢ dengan cᵢ sambil mempertahankan koefisien, lalu periksa linearitas. Peta balik cᵢ↦bᵢ membuat kedua komposisi identitas pada basis, jadi pada seluruh ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil P₁(ℝ) berbasis (1,t) dan ℝ² berbasis standar. T(a+bt)=(a,b). Langkah 1: Koordinat a,b menentukan T secara unik. Langkah 2: S(x,y)=x+yt memenuhi S∘T dan T∘S identitas. Hasil akhir: T isomorfisme dengan invers S. Verifikasi: T linear karena koordinat jumlah dan kelipatan skalar mengikuti operasi di ℝ². Latihan: Kirim (1,t) ke ((1,1),(1,−1)); tentukan citra 2+3t.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas peta linear antarruang berdimensi hingga yang ditentukan citra basis; ruang berdimensi tak hingga dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi memakai basis dan kebebasan linear, lalu mendukung klasifikasi Subbab D. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.D.</p>

  </details>

  <details>
  <summary><h3>B. Isomorfisme koefisien polinomial</h3></summary>

  <p><strong>Catatan:</strong> Konstruksi konkret membedakan keberadaan isomorfisme dari pilihan peta tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun isomorfisme antara polinomial berderajat paling tinggi dua dan 𝔽³ melalui koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>Koefisien terhadap basis (1,t,t²) menjadi koordinat. Setiap tripel menentukan tepat satu polinomial; operasi pada keduanya sejalan melalui koefisien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk medan 𝔽, P₂(𝔽)={a+bt+ct²:a,b,c∈𝔽}. Φ:P₂(𝔽)→𝔽³, Φ(a+bt+ct²)=(a,b,c), berinvers Φ⁻¹(a,b,c)=a+bt+ct².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil koefisien terhadap basis baku dan periksa linearitas Φ. Kernel nol, jadi Φ injektif; setiap tripel tercapai, jadi surjektif. Rumus invers mengikuti langsung dari koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan Φ:P₂(ℝ)→ℝ³. Langkah 1: p(t)=1+2t+3t² memberi Φ(p)=(1,2,3). Langkah 2: Φ⁻¹(1,2,3)=p(t). Hasil akhir: Φ isomorfisme. Verifikasi: Φ(p+(4−t+t²))=(5,1,4)=(1,2,3)+(4,−1,1). Latihan: Tentukan Φ(−2+5t−t²) dan Φ⁻¹(0,−3,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Koordinat memakai basis (1,t,t²); perubahan basis polinomial tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Pemetaan menghubungkan basis, koordinat, dan dimensi untuk klasifikasi Subbab D. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.C.</p>

  </details>

  <details>
  <summary><h3>C. Subruang ambien besar isomorfik ke koordinat kecil</h3></summary>

  <p><strong>Catatan:</strong> Ukuran ruang ambien tidak menentukan dimensi intrinsik subruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun isomorfisme antara bidang z=x+y di ℝ³ dan ℝ², lalu memeriksa inversnya.</p>

  <h4>Poin bahasan</h4>
  <p>Subruang dapat berdimensi lebih kecil daripada ruang ambien. Pada z=x+y, dua koordinat menentukan koordinat ketiga, sehingga proyeksi dapat dibalik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil U={(x,y,z)∈ℝ³:z=x+y}, Φ(x,y,x+y)=(x,y), dan Ψ(a,b)=(a,b,a+b). U subruang karena z−x−y=0 homogen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis unsur U sebagai (x,y,x+y), periksa linearitas Φ dan Ψ(ℝ²)⊆U, lalu hitung Φ∘Ψ dan Ψ∘Φ. Jika keduanya identitas, peta saling invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: (2,3,5)∈U karena 5=2+3. Langkah 1: Φ(2,3,5)=(2,3). Langkah 2: Ψ(2,3)=(2,3,5). Hasil akhir: U≅ℝ². Verifikasi: Φ(Ψ(a,b))=(a,b) dan Ψ(Φ(x,y,x+y))=(x,y,x+y). Latihan: Tentukan Φ(−1,4,3), lalu rekonstruksi titik itu dengan Ψ.</p>

  <h4>Batas Cakupan</h4>
  <p>Isomorfisme menghubungkan U, bukan seluruh ℝ³, dengan ℝ²; bentuk matriks subruang dan penyelesaian sistem tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh menghubungkan subruang dengan koordinat dan menunjukkan dimensi ditentukan struktur, bukan koordinat ambien. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi ruang hingga oleh dimensi</h3></summary>

  <p><strong>Catatan:</strong> Teorema menjamin adanya peta; soal dapat meminta peta eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dua ruang berdimensi hingga atas medan sama isomorfik jika dan hanya jika dimensinya sama.</p>

  <h4>Poin bahasan</h4>
  <p>Isomorfisme mengirim basis ke basis, sehingga dimensi sama. Jika dimensi sama, pasangkan basis masing-masing dan gunakan konstruksi Subbab A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk V,W berdimensi hingga atas 𝔽, V≅W jika dan hanya jika dim𝔽V=dim𝔽W. Dimensi adalah banyaknya vektor dalam basis dan tidak bergantung pada basis; medan skalar harus sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isomorfisme membawa basis V menjadi basis W: surjektivitas memberi rentangan, injektivitas memberi kebebasan linear. Sebaliknya, jika dimensinya n, pasangkan basis berurutan; konstruksi Subbab A menghasilkan isomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan P₂(ℝ) dan Sym₂(ℝ). Langkah 1: (1,t,t²) basis P₂, jadi dimensinya 3. Langkah 2: Matriks simetris ((a,b),(b,c)) ditentukan tiga parameter, dengan basis E₁₁, E₁₂+E₂₁, E₂₂. Hasil akhir: Kedua ruang isomorfik. Verifikasi: T(a+bt+ct²)=((a,b),(b,c)) linear dan bijektif. Latihan: Bangun isomorfisme P₂(ℝ)→ℝ³ dan tentukan citra 2−t+4t².</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku bagi ruang berdimensi hingga atas medan sama; dimensi sama tidak berarti ruangnya identik, dan ruang tak hingga dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema merangkum konstruksi basis Subbab A dan koordinat Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5.</p>

  </details>

  <details>
  <summary><h3>E. Saksi ketidakisomorfikan dan peta yang salah</h3></summary>

  <p><strong>Catatan:</strong> Ketidakisomorfikan dua ruang berbeda dari kegagalan satu kandidat peta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan bukti dua ruang tidak isomorfik dari bukti kandidat pemetaan bukan isomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang berdimensi hingga atas medan sama, dimensi berbeda meniadakan semua isomorfisme. Kegagalan satu peta hanya menggugurkan peta itu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk V,W berdimensi hingga atas medan sama, V≇W jika dan hanya jika dimV≠dimW. Peta T bukan isomorfisme jika tak linear atau tak bijektif; kegagalan T tidak membuktikan V≇W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan medan sama dan dimensi hingga, lalu bandingkan dimensi. Untuk kandidat tertentu, uji linearitas, injektivitas, dan kesurjektifan; kegagalan salah satu hanya menggugurkan kandidat itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan P₂(ℝ) dengan ℝ² dan ambil T(x,y)=(x,0). Langkah 1: Dimensinya 3 dan 2, jadi kedua ruang tidak isomorfik. Langkah 2: T(0,1)=(0,0), sehingga T tidak injektif. Hasil akhir: Perbedaan dimensi menolak semua isomorfisme; T gagal sebagai peta tertentu. Verifikasi: T(1,0)=T(1,1)=(1,0). Latihan: Mengapa kegagalan S(x,y)=(x,0) tidak membuktikan ℝ² tidak isomorfik dengan dirinya?</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi menjadi kriteria lengkap hanya untuk ruang berdimensi hingga atas medan sama; ruang tak hingga tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab memakai klasifikasi D dan menghubungkannya dengan uji injektivitas serta kesurjektifan peta linear. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.5; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.D.</p>

  </details>

  <details>
  <summary><h3>F. Isomorfisme memindahkan subruang dan basis</h3></summary>

  <p><strong>Catatan:</strong> Isomorfisme memindahkan struktur bagian dan mempertahankan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan isomorfisme mengirim subruang menjadi subruang dan basis menjadi basis citra.</p>

  <h4>Poin bahasan</h4>
  <p>Linearitas menjaga operasi pada citra subruang. Injektivitas mempertahankan kebebasan linear citra basis, sedangkan representasi basis memberi perentangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan T:V→W isomorfisme dan U⊆V subruang; T(U)={T(u):u∈U}. Jika B=(u₁,…,uₖ) basis U, maka (T(u₁),…,T(uₖ)) basis T(U) dan dimT(U)=dimU.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Linearitas menjadikan T(U) subruang. Representasi u dalam basis memberi perentangan citra. Jika ∑aᵢT(uᵢ)=0, injektivitas memberi ∑aᵢuᵢ=0; kebebasan basis memaksa semua aᵢ=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan Φ(a+bt+ct²)=(a,b,c) dan U=span{1,t²}. Langkah 1: Φ(1)=(1,0,0), Φ(t²)=(0,0,1). Langkah 2: Φ(α+βt²)=(α,0,β). Hasil akhir: Kedua vektor citra menjadi basis Φ(U), berdimensi 2. Verifikasi: r(1,0,0)+s(0,0,1)=0 memaksa r=s=0. Latihan: Tentukan citra span{1+t,t²} dan basis citranya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelestarian kebebasan citra basis memerlukan injektivitas; hasil bagi dan ruang dual tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini memakai isomorfisme dan kebebasan linear untuk memindahkan subruang tanpa mengubah dimensinya. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.B.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Ruang quotient dan isomorfisme pertama</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana kelas ekuivalensi menghapus arah kernel dan membentuk ruang quotient.</p>

  <details>
  <summary><h3>A. Kelas v+U dan kesamaan kelas</h3></summary>

  <p><strong>Catatan:</strong> Satu wakil bukan seluruh kelasnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan ruang quotient sebagai himpunan kelas dan menguji kesamaan kelas melalui wakilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk U⊆V, kelas v+U={v+u:u∈U} dan V/U={v+U:v∈V}. Kelas sama tepat ketika selisih wakil berada di U; kelas nol ialah U.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetapkan v+U=w+U jika dan hanya jika v−w∈U. Relasi ini ekuivalensi; V/U memuat semua kelasnya, dengan nol 0+U=U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk v+U dengan menambahkan semua u∈U pada v. Uji kesamaan kelas melalui v−w∈U; setiap anggota U mewakili kelas nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: V=ℝ², U=span{(1,0)}. Langkah 1: (2,3)+U={(2+a,3):a∈ℝ}. Langkah 2: (2,3)−(0,3)=(2,0)∈U. Hasil akhir: (2,3)+U=(0,3)+U; kelas nol ialah U. Verifikasi: Kedua kelas berisi tepat titik berkoordinat kedua 3. Latihan: U=span{(1,1)}; apakah (3,2)+U=(1,0)+U?</p>

  <h4>Batas Cakupan</h4>
  <p>Elemen V/U ialah kelas, bukan wakil tertentu; satu kelas dapat memiliki banyak wakil. Koordinat quotient belum dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan kelas menjadi dasar pembuktian operasi quotient pada Subbab B tidak bergantung pada wakil. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.E; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.4.</p>

  </details>

  <details>
  <summary><h3>B. Operasi quotient yang tidak bergantung wakil</h3></summary>

  <p><strong>Catatan:</strong> Ketertutupan U membuat operasi bebas dari pilihan wakil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan operasi pada V/U dan membuktikan keduanya terdefinisi dengan baik.</p>

  <h4>Poin bahasan</h4>
  <p>Penjumlahan dan perkalian skalar diwarisi dari V. Mengganti wakil hanya menambah unsur U pada hasil, sebab U tertutup terhadap kedua operasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan (v+U)+(w+U)=(v+w)+U dan a(v+U)=(av)+U. Keduanya terdefinisi dengan baik bila pergantian wakil tidak mengubah kelas hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika v′=v+u dan w′=w+u′, selisih jumlahnya u+u′∈U; selisih hasil skalar ialah au∈U. Jadi operasi bebas dari wakil dan aksioma diwarisi dari V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: V=ℝ², U=span{(1,0)}. Langkah 1: (2,3)+(4,1)=(6,4). Langkah 2: (6,4)−(0,4)=(6,0)∈U. Hasil akhir: jumlah kelas ialah (0,4)+U. Verifikasi: Wakil lain memberi jumlah (6+a+b,4), yang berbeda sebesar (a+b,0)∈U. Latihan: Hitung 2((1,3)+U) dan berikan wakil lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi quotient harus dibuktikan bebas dari wakil; representasi matriksnya tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Operasi yang terdefinisi dengan baik memungkinkan peta linear turun melalui quotient pada Subbab C. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.E; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.4.</p>

  </details>

  <details>
  <summary><h3>C. Peta turun melalui quotient</h3></summary>

  <p><strong>Catatan:</strong> Peta turun jika dan hanya jika T mematikan U.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan syarat agar T̄(v+U)=T(v) mendefinisikan peta linear V/U→W.</p>

  <h4>Poin bahasan</h4>
  <p>Peta linear T:V→W turun ke V/U tepat ketika U⊆ker T. Kodomainnya W, tetapi peta turun belum tentu surjektif ke W.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T:V→W linear, T̄(v+U)=T(v) terdefinisi dengan baik jika dan hanya jika U⊆ker T, dengan ker T={v:T(v)=0}; jika demikian, T̄ linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan v dan v+u: T(v+u)=T(v)+T(u). Hasil tak berubah tepat saat T(u)=0 untuk semua u∈U, yakni U⊆ker T; lalu T̄(v+U)=T(v) linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: U=span{(1,0)}⊆ℝ² dan T(x,y)=y. Langkah 1: T(a,0)=0, maka U⊆ker T. Langkah 2: Tetapkan T̄((x,y)+U)=y. Hasil akhir: T̄:ℝ²/U→ℝ terdefinisi dan linear. Verifikasi: Wakil lain (x+a,y) tetap bernilai y. Latihan: Apakah S(x,y)=x dapat turun? Uji S(1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>U⊆ker T menjamin peta turun terdefinisi, bukan injektif atau surjektif ke W; kernel dan citranya dibahas pada teorema isomorfisme pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Untuk U=ker T, peta turun menjadi bijeksi dari quotient ke citra T pada Subbab E. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi quotient dari basis yang diperluas</h3></summary>

  <p><strong>Catatan:</strong> Dimensi quotient menghitung arah yang tersisa setelah U dihapus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menerapkan dim(V/U)=dim V−dim U pada ruang berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Perluas basis U menjadi basis V. Kelas vektor tambahan membentuk basis quotient, sedangkan kelas basis U menjadi nol; jadi dim(V/U)=dim V−dim U.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika basis U ialah (u₁,…,uᵣ), perluas menjadi basis V dengan v₁,…,vₛ. Maka kelas v₁+U,…,vₛ+U menjadi basis V/U dan dimensinya s=dim V−dim U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih basis U lalu perluas menjadi basis V. Kelas vektor tambahan merentang quotient; jika kombinasinya berada di U, keunikan representasi basis V memaksa semua koefisiennya nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di V=ℝ³, tinjau subruang U={(x,y,z)∈ℝ³:x+y+z=0}. Langkah 1: Basis U adalah u₁=(1,−1,0) dan u₂=(1,0,−1) sehingga dim U=2. Langkah 2: Perluas menjadi basis ℝ³ dengan menambah v₁=(0,0,1), karena det[[1,1,0],[−1,0,0],[0,−1,1]]=1≠0. Hasil akhir: {(0,0,1)+U} merupakan basis ℝ³/U, sehingga dim(ℝ³/U)=3−2=1. Verifikasi: Untuk sembarang (x,y,z)∈ℝ³, (x,y,z)−(x+y+z)(0,0,1)=(x,y,−x−y)∈U. Latihan: Tentukan basis dan dimensi ℝ³/W untuk W=span{(1,1,1)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku di sini untuk V berdimensi hingga; kelas vektor basis U menjadi nol dan tidak masuk basis quotient.</p>

  <h4>Keterkaitan</h4>
  <p>Dimensi quotient menghitung arah tersisa dan mendukung teorema isomorfisme pertama pada Subbab E. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C.</p>

  </details>

  <details>
  <summary><h3>E. Teorema isomorfisme pertama dengan peta eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Peta eksplisit menunjukkan struktur, bukan hanya kesamaan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun dan membuktikan V/ker T≅im T bagi setiap peta linear T:V→W.</p>

  <h4>Poin bahasan</h4>
  <p>Wakil yang berbeda sebesar anggota kernel memiliki citra sama. Peta quotient injektif karena hanya kelas nol dipetakan ke nol, dan surjektif ke im T karena setiap citranya berbentuk T(v).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan T̃:V/ker T→im T dengan T̃(v+ker T)=T(v). Teorema isomorfisme pertama menyatakan T̃ isomorfisme linear, sehingga V/ker T≅im T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>T̃ terdefinisi dan linear karena ker T⊆ker T. Jika T̃(v+ker T)=0, v∈ker T sehingga kelasnya nol. Setiap y∈im T berbentuk T(v)=T̃(v+ker T); jadi T̃ bijektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau T:ℝ³→ℝ² dengan T(x,y,z)=(x+y,y−z). Langkah 1: ker T={(−t,t,t):t∈ℝ}=span{(−1,1,1)} berdimensi 1, dan im T=ℝ² karena T(1,0,0)=(1,0) serta T(1,0,−1)=(1,1) bebas linear. Langkah 2: Peta T̃((x,y,z)+ker T)=(x+y,y−z) terdefinisi baik dan bijektif ke ℝ². Hasil akhir: ℝ³/ker T≅ℝ² dengan dimensi 3−1=2. Verifikasi: Jika (x,y,z)−(x′,y′,z′)=t(−1,1,1), maka T(x,y,z)=T(x′,y′,z′). Latihan: Terapkan teorema ini pada S:P₁(ℝ)→ℝ, S(a+bt)=a+2b.</p>

  <h4>Batas Cakupan</h4>
  <p>Kodomain isomorfisme ialah im T, bukan seluruh W kecuali T surjektif; V tidak harus berdimensi hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema ini menyatukan kelas quotient, peta turun, kernel, dan citra dari Subbab A–D. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.E.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Ruang dual, basis dual, dan annihilator</h2></summary>

<p><strong>Catatan:</strong> Fungsional linear membaca koefisien; berbeda dari identifikasi melalui hasil kali dalam.</p>

  <details>
  <summary><h3>A. Fungsional linear dan ruang dual</h3></summary>

  <p><strong>Catatan:</strong> Fungsional memetakan vektor ke skalar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan ruang dual dan operasi vektornya.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsional linear memetakan ruang vektor ke medannya, mempertahankan operasi, dan dijumlahkan titik demi titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk V atas 𝔽, dual aljabar V*=L(V,𝔽) memuat semua f linear. Operasi: (f+g)(v)=f(v)+g(v), (αf)(v)=αf(v), dan 0*(v)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji f(u+v)=f(u)+f(v) dan f(αv)=αf(v); operasi titik demi titik mempertahankan linearitas. Evaluasi f dilakukan dengan memasukkan koordinat vektor ke rumusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², f(x,y)=2x−y dan v=(3,1). Langkah 1: f(x₁+x₂,y₁+y₂)=f(x₁,y₁)+f(x₂,y₂). Langkah 2: f(3,1)=6−1=5. Hasil akhir: f linear dan f(v)=5. Verifikasi: f(αx,αy)=αf(x,y). Latihan: Hitung g(2,−1) untuk g(x,y)=x+3y dan uji linearitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas dual aljabar, bukan hasil kali dalam, kontinuitas, atau dual topologis berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Ruang dual mendasari basis dual pada Subbab B dan merupakan ruang pemetaan linear ke 𝔽. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.F.</p>

  </details>

  <details>
  <summary><h3>B. Basis dual sebagai pembaca koefisien</h3></summary>

  <p><strong>Catatan:</strong> Fungsional basis dual mengambil koefisien yang bersesuaian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk basis dual dan menggunakannya untuk membaca koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>Basis terurut menentukan basis dual dengan nilai delta Kronecker. Fungsionalnya membaca koordinat, dan merentang V* secara tunggal bila V berdimensi hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis B=(b₁,…,bₙ), basis dual B*=(b¹,…,bⁿ) memenuhi bⁱ(bⱼ)=δᵢⱼ. Jika v=Σcⱼbⱼ, maka bⁱ(v)=cᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan bⁱ(bⱼ)=δᵢⱼ dan perluas linear. Setiap f∈V* memiliki representasi tunggal f=Σf(bⱼ)bʲ, sehingga fungsional tersebut membentuk basis V*.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ², B=((1,1),(1,−1)). Langkah 1: Dari (x,y)=c₁(1,1)+c₂(1,−1), diperoleh c₁=(x+y)/2 dan c₂=(x−y)/2. Langkah 2: Ambil b¹=(x+y)/2, b²=(x−y)/2. Hasil akhir: B*=(b¹,b²). Verifikasi: Nilainya pada b₁,b₂ berturut-turut (1,0) dan (0,1). Latihan: Bentuk basis dual untuk ((1,0),(1,1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dimensi hingga; basis dual bergantung pada basis asal.</p>

  <h4>Keterkaitan</h4>
  <p>Basis dual memakai teori basis dan dimensi, serta membantu menyatakan matriks pemetaan dual pada Subbab C. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6 dan §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4.</p>

  </details>

  <details>
  <summary><h3>C. Matriks dual sebagai transpose</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan dual menarik fungsional keluaran menjadi fungsional masukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan matriks pemetaan dual adalah transpose matriks asal.</p>

  <h4>Poin bahasan</h4>
  <p>T:V→W menginduksi T*:W*→V* melalui komposisi, sehingga arah berbalik. Pada basis dual yang sesuai, indeks matriks saling bertukar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T*(f)=f∘T, yakni T*(f)(v)=f(T(v)). Untuk basis B di V dan C di W, [T*]_{B*←C*}=([T]_{C←B})ᵀ; ukurannya n×m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis T(bⱼ)=Σᵢaᵢⱼcᵢ. Karena T*(cⁱ)(bⱼ)=cⁱ(T(bⱼ))=aᵢⱼ, koefisien matriks T* adalah transpose matriks T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: T:ℝ²→ℝ³ bermatriks M=[[1,1],[0,1],[0,1]]. Langkah 1: Kolom M ialah T(e₁)=(1,0,0), T(e₂)=(1,1,1). Langkah 2: Mᵀ=[[1,0,0],[1,1,1]]. Hasil akhir: Itulah matriks T* pada basis dual standar. Verifikasi: T*(ε¹)=(1,1), T*(ε²)=T*(ε³)=(0,1). Latihan: Tentukan matriks dual dari [[2,−1],[3,4]].</p>

  <h4>Batas Cakupan</h4>
  <p>Transpose aljabar bukan transpose konjugat; rumus memakai basis dan basis dual yang sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menghubungkan komposisi pemetaan dengan transpose matriks dan memakai basis dual Subbab B. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.2 dan §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.C dan §3.F.</p>

  </details>

  <details>
  <summary><h3>D. Annihilator subruang dan dimensinya</h3></summary>

  <p><strong>Catatan:</strong> Annihilator tidak memerlukan panjang, sudut, atau hasil kali dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan annihilator dan dimensinya di ruang berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Annihilator memuat fungsional yang nol pada subruang. Perluasan basis subruang menunjukkan dimensinya selisih dimensi ruang dan subruang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U⊆V, U°={f∈V*: f(u)=0 untuk setiap u∈U}. Jika V berdimensi hingga, dim U°=dim V−dim U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perluas basis u₁,…,uₖ bagi U menjadi basis V. Fungsional dual bagi vektor tambahan membentuk basis U°: semuanya menolkan U, bebas, dan merentang; jumlahnya n−k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ³, U=span{(1,1,0)} dan f(x,y,z)=ax+by+cz. Langkah 1: f|U=0 tepat ketika a+b=0. Langkah 2: Ambil b=−a, maka f=a(x−y)+cz. Hasil akhir: U°={f_{a,−a,c}} dan dimensinya 2=3−1. Verifikasi: f(t,t,0)=0; f_{1,−1,0} dan f_{0,0,1} membentuk basis. Latihan: Tentukan annihilator span{(1,0,0),(0,1,0)} di ℝ³.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk dimensi hingga; U° bukan otomatis komplemen ortogonal.</p>

  <h4>Keterkaitan</h4>
  <p>Annihilator memakai basis dual Subbab B dan dapat dibandingkan dengan komplemen ortogonal setelah hasil kali dalam ditetapkan. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.3 dan §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C dan §3.F.</p>

  </details>

  <details>
  <summary><h3>E. Dual ganda dan evaluasi alami</h3></summary>

  <p><strong>Catatan:</strong> Evaluasi alami ke dual ganda tidak memerlukan pilihan basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan evaluasi alami V→V** adalah isomorfisme bila V berdimensi hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap v∈V menentukan fungsional evaluasi pada V*. Pemetaan ini linear dan injektif; pada dimensi hingga, kesamaan dimensi V dan V** memberinya surjektivitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dual ganda V**=(V*)*. Pemetaan alami J:V→V** didefinisikan J(v)(f)=f(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>J(v) linear terhadap f dan J linear terhadap v. Jika J(v)=0, evaluasi pada basis dual menunjukkan semua koordinat v nol. Jadi J injektif; dimensi hingga memberi surjektivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada ℝ³, tetapkan v=(1,−2,3) dan f(x,y,z)=x−y+2z∈(ℝ³)*. Langkah 1: Hitung J(v)(f)=f(v)=1−(−2)+6=9. Langkah 2: Karena J(v) tidak bergantung basis dan dim(ℝ³)=dim(ℝ³)**=3, J merupakan isomorfisme alami. Hasil akhir: J(1,−2,3)(f)=9. Verifikasi: Untuk e₁*,e₂*,e₃* basis dual standar, J(v)(eᵢ*)=vᵢ mengembalikan (1,−2,3). Latihan: Hitung J(2,0,−1)(g) untuk g(x,y,z)=3x+y−z.</p>

  <h4>Batas Cakupan</h4>
  <p>Surjektivitas dijamin di dimensi hingga. J tak memerlukan basis, berbeda dari identifikasi sebarang V dengan V*.</p>

  <h4>Keterkaitan</h4>
  <p>Injektivitas memakai fungsional basis dual Subbab B; isomorfisme mengikuti kesamaan dimensi hingga. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6 dan §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C dan §3.F.</p>

  </details>

  <details>
  <summary><h3>F. Irisan annihilator dan jumlah subruang</h3></summary>

  <p><strong>Catatan:</strong> Annihilator mengubah jumlah subruang menjadi irisan fungsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan (U+W)°=U°∩W°.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsional menolkan U+W tepat ketika menolkan U dan W. Satu arah memakai u=u+0 dan w=0+w; arah balik mengikuti linearitas, tanpa hasil kali dalam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U+W={u+w:u∈U,w∈W}; U°={f∈V*:f(u)=0 untuk semua u∈U}. Maka (U+W)°=U°∩W°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f menolkan U+W, ambil u+0 dan 0+w agar f(u)=f(w)=0. Sebaliknya, f∈U°∩W° memberi f(u+w)=f(u)+f(w)=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℝ³, U=span{e₁}, W=span{e₂}. Langkah 1: U+W terdiri atas (x,y,0). Langkah 2: f_{a,b,c}=ax+by+cz menolkan jumlah tepat saat a=b=0. Hasil akhir: (U+W)°=span{ε³}, berdimensi 1. Verifikasi: U°={f_{0,b,c}}, W°={f_{a,0,c}}; irisannya {f_{0,0,c}}. Latihan: Untuk U=span{e₁}, W=span{e₂+e₃} di ℝ³, tentukan kedua annihilator pada identitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas berlaku bagi annihilator aljabar; ° bukan komplemen ortogonal tanpa hasil kali dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas memakai definisi annihilator Subbab D dan linearitas fungsional Subbab A. Sumber: Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.3 dan §2.6; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §2.C dan §3.F.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Bekal hasil kali dalam real dan ortogonalitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenalkan struktur pengukuran sebagai bekal Buku 11; struktur ini tidak melekat pada setiap ruang vektor.</p>

  <details>
  <summary><h3>A. Aksioma hasil kali dalam real</h3></summary>

  <p><strong>Catatan:</strong> Hasil kali dalam ialah struktur tambahan yang dapat berbeda pada ruang vektor yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah fungsi dua masukan memenuhi aksioma hasil kali dalam pada ruang vektor real.</p>

  <h4>Poin bahasan</h4>
  <p>Hasil kali dalam memetakan pasangan vektor ke bilangan real, linear pada tiap masukan, simetris, dan positif definit: nilainya pada pasangan vektor yang sama positif kecuali untuk vektor nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang real \(V\), hasil kali dalam \(\langle\cdot,\cdot\rangle:V\times V\to\mathbb{R}\) linear pada tiap masukan, simetris, dan memenuhi \(\langle v,v\rangle>0\) untuk \(v\ne0\). Linearitas berarti \(\langle au+bw,v\rangle=a\langle u,v\rangle+b\langle w,v\rangle\); simetri memberi linearitas pada masukan kedua.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan fungsi, domain, dan kodomain; periksa linearitas tiap masukan dan simetri untuk semua pasangan. Buktikan pula \(\langle v,v\rangle>0\) saat \(v\ne0\), dan nilainya nol hanya saat \(v=0\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada \(V=\mathbb{R}^2\), tetapkan \(\langle(x,y),(a,b)\rangle=2xa+yb\). Langkah 1: Rumus linear dan simetris. Langkah 2: \(\langle(x,y),(x,y)\rangle=2x^2+y^2>0\) jika \((x,y)\ne(0,0)\). Hasil akhir: Ini hasil kali dalam; \(\langle(1,2),(3,4)\rangle=14\). Verifikasi: \(2x^2+y^2=0\) hanya jika \(x=y=0\). Latihan: Uji \(\langle(x,y),(a,b)\rangle=xa-yb\).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibahas hasil kali dalam real, bukan hasil kali dalam kompleks yang melibatkan konjugasi kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Aksioma ini mendasari norma dan ortogonalitas pada Subbab B, serta membedakan struktur pengukuran dari struktur ruang vektor. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

  <details>
  <summary><h3>B. Norma dan ortogonalitas dari hasil kali dalam</h3></summary>

  <p><strong>Catatan:</strong> Hasil kali dalam menentukan ukuran vektor; panjang tidak dapat disimpulkan dari tampilan koordinat saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan norma dan menguji ortogonalitas dari hasil kali dalam yang diberikan, tanpa mengandaikan basis standar.</p>

  <h4>Poin bahasan</h4>
  <p>Norma ialah akar hasil kali vektor dengan dirinya sendiri; dua vektor ortogonal jika hasil kali dalamnya nol. Vektor nol ortogonal terhadap semua vektor, sedangkan norma nol hanya dimiliki vektor nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk hasil kali dalam real, norma \(v\) ialah \(\|v\|=\sqrt{\langle v,v\rangle}\), sehingga \(\|v\|^2=\langle v,v\rangle\). Vektor \(u,v\) ortogonal, ditulis \(u\perp v\), tepat ketika \(\langle u,v\rangle=0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung \(\langle v,v\rangle\), lalu ambil akar nonnegatifnya untuk memperoleh \(\|v\|\). Hitung \(\langle u,v\rangle\) untuk menguji ortogonalitas; kedua pemeriksaan berbeda, termasuk saat salah satu vektor nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan hasil kali dalam standar di \(\mathbb{R}^2\). Langkah 1: Untuk \(v=(3,4)\), \(\|v\|^2=9+16=25\), jadi \(\|v\|=5\). Langkah 2: Untuk \(u=(1,1)\), \(w=(1,-1)\), \(\langle u,w\rangle=1-1=0\). Hasil akhir: Norma \(v\) ialah 5 dan \(u\perp w\). Verifikasi: Norma nonnegatif dan hasil kali pasangan \(u,w\) nol. Latihan: Tentukan norma \((5,12)\) dan uji apakah \((2,1)\perp(1,-2)\).</p>

  <h4>Batas Cakupan</h4>
  <p>Norma berasal dari hasil kali dalam positif definit; bentuk bilinear yang tidak positif definit tidak menghasilkan norma dengan rumus ini.</p>

  <h4>Keterkaitan</h4>
  <p>Norma dipakai untuk normalisasi dan Gram–Schmidt pada Subbab E; ortogonalitas mendasari proyeksi lanjutan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

  <details>
  <summary><h3>C. Cauchy–Schwarz dan tanda positif</h3></summary>

  <p><strong>Catatan:</strong> Dalam pembuktian, pisahkan kasus vektor nol sebelum melakukan pembagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ketaksamaan Cauchy–Schwarz dan menjelaskan kondisi kesamaannya.</p>

  <h4>Poin bahasan</h4>
  <p>Ketaksamaan Cauchy–Schwarz membatasi hasil kali dalam oleh hasil kali norma. Buktinya memakai kepositifan norma kuadrat; vektor nol ditangani sebelum pembagian. Kesamaan terjadi tepat saat kedua vektor bergantung linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(u,v\) dalam ruang hasil kali dalam real, \(|\langle u,v\rangle|^2\leq\|u\|^2\|v\|^2\). Jika \(v\ne0\), gunakan \(0\leq\left\|u-\frac{\langle u,v\rangle}{\|v\|^2}v\right\|^2\); kesamaan tepat saat \(u,v\) bergantung linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika \(v=0\), kedua ruas nol. Jika \(v\ne0\), kembangkan \(0\leq\left\|u-\frac{\langle u,v\rangle}{\|v\|^2}v\right\|^2\) dengan linearitas dan simetri, lalu susun ulang; kesamaan terjadi saat vektor di dalam norma nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada hasil kali dalam standar, ambil \(u=(1,2)\), \(v=(2,1)\). Langkah 1: \(\langle u,v\rangle=4\), jadi \(|\langle u,v\rangle|^2=16\). Langkah 2: \(\|u\|^2=\|v\|^2=5\), sehingga hasil kalinya 25. Hasil akhir: \(16\leq25\). Verifikasi: Kedua vektor bukan kelipatan skalar, jadi ketaksamaan ketat. Latihan: Untuk \(u=(1,0)\), \(v=(3,4)\), hitung kedua ruas dan uji kesamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian dengan \(\|v\|^2\) hanya sah jika \(v\ne0\); ketaksamaan pada ruang bernorma umum tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Ketaksamaan ini mendasari pengukuran sudut dan proyeksi, serta berkaitan dengan ortogonalitas pada Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

  <details>
  <summary><h3>D. Koordinat terhadap basis ortogonal</h3></summary>

  <p><strong>Catatan:</strong> Koefisien pada basis ortogonal diperoleh melalui hasil kali dalam yang dinyatakan secara eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan koefisien representasi vektor terhadap basis ortogonal dengan hasil kali dalam.</p>

  <h4>Poin bahasan</h4>
  <p>Vektor basis ortogonal tak nol dan saling ortogonal. Hasil kali dalam dengan satu vektor basis meniadakan suku lainnya; pada basis ortonormal, setiap vektor basis bernorma satu sehingga rumus koefisien lebih sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika \(\{u_1,\ldots,u_n\}\) basis ortogonal dan \(v=\sum_i c_i u_i\), maka \(c_i=\frac{\langle v,u_i\rangle}{\langle u_i,u_i\rangle}=\frac{\langle v,u_i\rangle}{\|u_i\|^2}\). Untuk basis ortonormal, \(c_i=\langle v,u_i\rangle\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan vektor basis saling ortogonal dan tak nol. Untuk tiap \(i\), hitung \(\langle v,u_i\rangle\) dan \(\|u_i\|^2\), lalu bagi untuk memperoleh \(c_i\). Susun kombinasi linear dan periksa hasilnya sama dengan \(v\).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada \(\mathbb{R}^2\) standar, ambil \(u_1=(1,1)\), \(u_2=(1,-1)\), \(v=(3,1)\). Langkah 1: \(\langle u_1,u_2\rangle=0\), dan kedua norma kuadrat 2. Langkah 2: \(c_1=(3+1)/2=2\), \(c_2=(3-1)/2=1\). Hasil akhir: Koordinat \(v\) ialah \((2,1)\). Verifikasi: \(2u_1+u_2=(3,1)\). Latihan: Tentukan koordinat \((2,0)\) pada basis yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk basis ortogonal, bukan basis tidak ortogonal; representasi mengandaikan \(v\) berada dalam ruang bentang basis.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini berbeda dari koordinat pada basis umum dan mendasari penguraian vektor dalam Gram–Schmidt pada Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>

  </details>

  <details>
  <summary><h3>E. Gram–Schmidt dan normalisasi yang sah</h3></summary>

  <p><strong>Catatan:</strong> Pastikan setiap residu tidak nol; syarat algoritme ini tidak boleh dilewati.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk basis ortogonal, lalu ortonormal, dari daftar vektor bebas linear.</p>

  <h4>Poin bahasan</h4>
  <p>Gram–Schmidt mengurangi komponen searah vektor ortogonal sebelumnya. Untuk masukan bebas linear, residu tak nol dan ruang bentang tiap bagian awal tetap; normalisasi residu menghasilkan basis ortonormal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk daftar bebas linear \(v_1,\ldots,v_n\), tetapkan \(u_1=v_1\) dan \(u_k=v_k-\sum_{j<k}\frac{\langle v_k,u_j\rangle}{\|u_j\|^2}u_j\). Vektor \(u_k\) saling ortogonal dan membentang ruang yang sama; \(e_k=u_k/\|u_k\|\) membentuk basis ortonormal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan \(u_1=v_1\ne0\). Untuk tiap \(k\) berikutnya, kurangi \(v_k\) dengan jumlah proyeksinya pada arah \(u_1,\ldots,u_{k-1}\). Verifikasi ortogonalitas dan ruang bentang; kebebasan linear menjamin \(u_k\ne0\), sehingga normalisasi sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di \(\mathbb{R}^3\) standar, ambil \(v_1=(1,1,0)\), \(v_2=(1,0,1)\). Langkah 1: \(u_1=v_1\), \(\|u_1\|^2=2\), \(\langle v_2,u_1\rangle=1\). Langkah 2: \(u_2=v_2-\frac12u_1=(\frac12,-\frac12,1)\). Hasil akhir: \(\|u_2\|^2=\frac32\). Verifikasi: \(\langle u_1,u_2\rangle=0\) dan \(u_2\ne0\), jadi normalisasi sah. Latihan: Terapkan Gram–Schmidt pada \((1,0),(1,1)\) di \(\mathbb{R}^2\), lalu tentukan basis ortonormal.</p>

  <h4>Batas Cakupan</h4>
  <p>Masukan bergantung linear dapat menghasilkan residu nol yang tak boleh dinormalisasi. Dibahas prosedur eksak, bukan algoritme numerik seperti QR atau dekomposisi nilai singular.</p>

  <h4>Keterkaitan</h4>
  <p>Gram–Schmidt memakai norma dan ortogonalitas pada Subbab B serta koefisien ortogonal pada Subbab D; hasilnya berguna untuk menyusun basis ortonormal bagi proyeksi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.4; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Komplemen dan proyeksi ortogonal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas komplemen ortogonal, rumus dan sifat proyeksi ortogonal, serta dekomposisi ortogonal ruang hasil kali dalam real berdimensi hingga.</p>

<details>
<summary><h3>A. Komplemen ortogonal sebagai subruang</h3></summary>
<p><strong>Catatan:</strong> Cukup uji ortogonalitas pada basis U, berkat linearitas hasil kali dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan U⊥ subruang dan menentukannya lewat persamaan linear.</p>
<h4>Poin bahasan</h4>
<p>Komplemen ortogonal memuat vektor yang ortogonal terhadap seluruh U. Jika U memiliki basis, pengujian cukup pada setiap vektor basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ruang hasil kali dalam real V dan U⊆V, U⊥={v∈V:⟨v,u⟩=0 untuk setiap u∈U}. Jika U=span{u₁,…,uₖ}, syaratnya ⟨v,uᵢ⟩=0 untuk semua i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih basis {uᵢ} bagi U, tulis ⟨v,uᵢ⟩=0 dalam koordinat, lalu selesaikan sistemnya. Persamaan ini dipenuhi vektor nol dan tertutup terhadap kombinasi linear; jadi U⊥ subruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan U⊥ untuk U=span{(1,1,0)} di ℝ³. Langkah 1: Ambil v=(a,b,c). Langkah 2: ⟨v,(1,1,0)⟩=a+b=0, jadi b=−a. Hasil akhir: U⊥={(a,−a,c):a,c∈ℝ}. Verifikasi: Setiap vektor itu ortogonal terhadap (1,1,0). Latihan: Tentukan komplemen ortogonal span{(1,0,1)}.</p>
<h4>Batas Cakupan</h4>
<p>Dibahas ruang hasil kali dalam berdimensi hingga, bukan annihilator ruang dual. Dimensi tak hingga memerlukan struktur tambahan.</p>
<h4>Keterkaitan</h4>
<p>Komplemen ortogonal menghubungkan hasil kali dalam dan subruang serta mendasari proyeksi dan dekomposisi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.1.</p>
</details>
<details>
<summary><h3>B. Proyeksi dari basis ortogonal</h3></summary>
<p><strong>Catatan:</strong> Rumus proyeksi terbukti jika hasilnya di U dan sisanya di U⊥.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan dan membuktikan rumus proyeksi ortogonal pada basis ortogonal.</p>
<h4>Poin bahasan</h4>
<p>Proyeksi ke U berada di U dan residualnya di U⊥. Basis ortogonal memungkinkan koefisien dihitung terpisah; setiap vektor basis tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis ortogonal tak nol {u₁,…,uₖ} bagi U, p<sub>U</sub>(v)=Σ(⟨v,uᵢ⟩/⟨uᵢ,uᵢ⟩)uᵢ. Hasilnya di U dan v−p<sub>U</sub>(v) di U⊥.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ⟨v,uᵢ⟩/⟨uᵢ,uᵢ⟩ untuk tiap basis, lalu jumlahkan koefisien kali uᵢ. Residual r=v−p<sub>U</sub>(v) memenuhi ⟨r,uᵢ⟩=0 untuk semua i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Proyeksikan v=(3,1,2) ke U=span{(1,1,0)}. Langkah 1: ⟨v,u⟩=4 dan ⟨u,u⟩=2. Langkah 2: p<sub>U</sub>(v)=2u=(2,2,0), residualnya (1,−1,2). Hasil akhir: (2,2,0). Verifikasi: Residual ortogonal terhadap u sebab 1−1=0. Latihan: Proyeksikan (2,0,1) ke span{(1,0,1)}.</p>
<h4>Batas Cakupan</h4>
<p>Rumus memerlukan basis ortogonal; basis umum perlu diortogonalkan atau ditangani dengan metode lain. Terbatas pada dimensi hingga.</p>
<h4>Keterkaitan</h4>
<p>Gram–Schmidt menyediakan basis ortogonal; dekomposisi ortogonal dibahas pada D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.2; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.3.</p>
</details>
<details>
<summary><h3>C. Peta proyeksi ortogonal dan idempoten</h3></summary>
<p><strong>Catatan:</strong> Idempotensi saja tak menjamin proyeksi ortogonal; ortogonalitas harus dibuktikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan linearitas, idempotensi, citra, dan kernel proyeksi ortogonal.</p>
<h4>Poin bahasan</h4>
<p>Proyeksi ke U mempertahankan U dan memetakan U⊥ ke nol; peta linear, p<sub>U</sub>²=p<sub>U</sub>, im(p<sub>U</sub>)=U, dan ker(p<sub>U</sub>)=U⊥.</p>
<h4>Definisi &amp; notasi</h4>
<p>Proyeksi ortogonal memenuhi p<sub>U</sub>(v)∈U dan v−p<sub>U</sub>(v)∈U⊥. Untuk U=span{(1,1)}⊆ℝ², matriksnya pada basis baku P=(1/2)[[1,1],[1,1]].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa linearitas dan bahwa peta bertindak sebagai identitas pada U; citranya U dan idempoten. Intinya U⊥ karena p<sub>U</sub>(v)=0 tepat saat v∈U⊥. Pastikan peta itu proyeksi ortogonal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan citra, kernel, dan idempotensi P=(1/2)[[1,1],[1,1]]. Langkah 1: P(x,y)=((x+y)/2,(x+y)/2), sehingga im(P)=span{(1,1)}. Langkah 2: P(x,y)=0 jika x+y=0; perkalian matriks memberi P²=P. Hasil akhir: ker(P)=span{(1,−1)}, P idempoten. Verifikasi: (1,1)·(1,−1)=0. Latihan: Tentukan citra dan kernel (1/2)[[1,−1],[−1,1]] serta uji idempotensi.</p>
<h4>Batas Cakupan</h4>
<p>Dibedakan proyeksi ortogonal dari peta idempoten umum. Kesimetrian matriks dan proyeksi pada basis tak ortogonal tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan rumus B dengan dekomposisi D dan membedakannya dari proyeksi aljabar umum. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.3.</p>
</details>
<details>
<summary><h3>D. Dekomposisi V=U⊕U⊥ pada dimensi hingga</h3></summary>
<p><strong>Catatan:</strong> Kepositifan definit memastikan U∩U⊥={0}, sehingga dekomposisi unik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dekomposisi unik setiap vektor ke komponen U dan U⊥.</p>
<h4>Poin bahasan</h4>
<p>Setiap v=p<sub>U</sub>(v)+(v−p<sub>U</sub>(v)), dengan suku-suku di U dan U⊥. Karena irisannya {0}, V=U⊕U⊥ dan dekomposisinya unik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk V berdimensi hingga dan U⊆V, berlaku V=U⊕U⊥; setiap v unik berbentuk v=u+w, dengan u∈U dan w∈U⊥.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil u=p<sub>U</sub>(v), w=v−p<sub>U</sub>(v). Jika x∈U∩U⊥, maka ⟨x,x⟩=0; kepositifan definit memberi x=0. Irisan trivial membuktikan jumlah langsung dan keunikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: U=span{(1,1,0)} dan v=(3,1,2). Langkah 1: p<sub>U</sub>(v)=(2,2,0). Langkah 2: Residual v−p<sub>U</sub>(v)=(1,−1,2), ortogonal terhadap (1,1,0). Hasil akhir: (3,1,2)=(2,2,0)+(1,−1,2). Verifikasi: Irisan U∩U⊥={0}, jadi uraian unik. Latihan: Uraikan (2,0,1) terhadap span{(1,1,0)} dan komplemen ortogonalnya.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada dimensi hingga; proyeksi ke subruang tak tertutup pada dimensi tak hingga memerlukan hipotesis tambahan.</p>
<h4>Keterkaitan</h4>
<p>Dekomposisi ini menunjukkan komplemen ortogonal ditentukan hasil kali dalam, berbeda dari pelengkap aljabar yang dapat bergantung pilihan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.2.</p>
</details>
<details>
<summary><h3>E. Dimensi komplemen dan ortogonal ganda</h3></summary>
<p><strong>Catatan:</strong> Rumus dimensi mengikuti dekomposisi ortogonal; kesamaan dimensi saja tak membuktikan kesamaan subruang tanpa inklusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dim U⊥=dim V−dim U dan (U⊥)⊥=U.</p>
<h4>Poin bahasan</h4>
<p>Dari V=U⊕U⊥, dim V=dim U+dim U⊥. Selain itu U⊆(U⊥)⊥; kesamaan dimensi memberi (U⊥)⊥=U.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk V berdimensi hingga dan U⊆V, dim U⊥=dim V−dim U serta (U⊥)⊥=U, dengan hasil kali dalam yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dekomposisi memberi dim U⊥=dim V−dim U. Simetri memberi U⊆(U⊥)⊥; dim (U⊥)⊥=dim V−dim U⊥=dim U, maka inklusi menjadi kesamaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: U=span{(1,1,0)}⊆ℝ³. Langkah 1: dim U=1, maka dim U⊥=3−1=2. Langkah 2: U⊆(U⊥)⊥ dan dim (U⊥)⊥=3−2=1. Hasil akhir: dim U⊥=2 dan (U⊥)⊥=U. Verifikasi: U⊥={(a,−a,c)}; ortogonalitas terhadap semua anggotanya memaksa z=0, x=y. Latihan: Tentukan dimensi komplemen ortogonal bidang melalui asal di ℝ⁴.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan mengandaikan dimensi hingga dan hasil kali dalam positif definit; argumen dimensi tak berlaku umum pada dimensi tak hingga.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini merangkum konsekuensi dimensi dari dekomposisi D dan menjadi landasan kajian struktur spektral. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.3.</p>
</details>
<details>
<summary><h3>F. Pemeriksaan ortogonalitas bergantung struktur</h3></summary>
<p><strong>Catatan:</strong> Perubahan hasil kali dalam dapat mengubah komplemen dan proyeksi tanpa mengubah ruang atau subruangnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan komplemen ortogonal terhadap dua hasil kali dalam.</p>
<h4>Poin bahasan</h4>
<p>Ortogonalitas bergantung pada hasil kali dalam, bukan hanya vektor dan ruang ambien. Jika hasil kali dalam berubah, hitung ulang komplemen dan proyeksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Di ℝ², ⟨(x,y),(a,b)⟩<sub>W</sub>=2xa+yb positif definit. Untuk U=span{(1,1)}, syarat v=(x,y)∈U⊥<sub>W</sub> ialah 2x+y=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan vektor umum dan basis subruang ke hasil kali dalam, samakan dengan nol, lalu selesaikan. Periksa terpisah untuk setiap hasil kali dalam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan (1,−1) dan (1,1) pada hasil kali dalam baku dan berbobot 2xa+yb. Langkah 1: Hasil kali baku ialah 1−1=0. Langkah 2: Hasil berbobotnya 2−1=1; untuk (1,−2), hasilnya 2−2=0. Hasil akhir: komplemen berbobot U ialah span{(1,−2)}. Verifikasi: Syarat 2x+y=0 dipenuhi (1,−2), bukan (1,−1). Latihan: Tentukan komplemen span{(1,2)} untuk hasil kali dalam 3xa+yb.</p>
<h4>Batas Cakupan</h4>
<p>Dibahas perubahan akibat hasil kali dalam positif definit, bukan medan skalar; representasi matriks umum tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Pelengkap aljabar ditentukan struktur linear, sedangkan komplemen ortogonal juga bergantung pada hasil kali dalam. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.1; Howard Anton dan Chris Rorres, <em>Elementary Linear Algebra: Applications Version</em>, edisi ke-11 (2014), §6.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Tugas integratif ruang dan peta</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan basis, representasi, kernel, image, serat, dan isomorfisme dengan menyebut ruang vektor serta medan skalarnya.</p>

  <details>
  <summary><h3>A. Evaluasi, serat, dan quotient polinomial</h3></summary>

  <p><strong>Catatan:</strong> Berbagai deskripsi peta evaluasi dihubungkan melalui pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kernel, image, serat, dan peta quotient evaluasi.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi mengirim polinomial ke nilai pada titik tertentu. Kernel, image, dan serat menggambarkan peta; quotient domain oleh kernel berhubungan alami dengan image.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil \(P_2(\mathbb{R})=\{a+bt+ct^2\}\) dan \(E(p)=(p(0),p(1))\). Kernel ialah \(E^{-1}(0,0)\), image himpunan nilai \(E(p)\), dan \(P_2(\mathbb{R})/\ker E\) ruang kelas sisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk \(p=a+bt+ct^2\), \(E(p)=(a,a+b+c)\). Selesaikan persamaan untuk kernel dan serat; buktikan \([p]\mapsto E(p)\) terdefinisi baik dan menjadi isomorfisme quotient ke image.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan kernel, image, dan \(E^{-1}(1,3)\). Langkah 1: \(E(p)=0\) memberi \(a=0,b+c=0\), jadi \(\ker E=\operatorname{span}\{t^2-t\}\). Langkah 2: Setiap \((u,v)\) dicapai oleh \(u+(v-u)t\); untuk \((1,3)\), \(a=1,b+c=2\). Hasil akhir: \(E^{-1}(1,3)=\{1+2t+s(t^2-t):s\in\mathbb R\}\), image \(\mathbb R^2\). Verifikasi: Evaluasi setiap anggota serat memberi \((1,3)\); quotient isomorfik dengan \(\mathbb R^2\). Latihan: Tentukan \(E^{-1}(2,5)\) dan dimensi seratnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi polinomial berderajat paling tinggi dua pada dua titik; tanpa turunan atau integral.</p>

  <h4>Keterkaitan</h4>
  <p>Kernel dan image menjelaskan serat serta isomorfisme quotient; basis standar membantu menghitung peta. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2 dan §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.2 dan §4.5.</p>

  </details>

  <details>
  <summary><h3>B. Isomorfisme polinomial dan matriks simetris</h3></summary>

  <p><strong>Catatan:</strong> Isomorfisme ruang vektor belum tentu isomorfisme aljabar; nyatakan struktur yang dipertahankan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun isomorfisme eksplisit dan memeriksa peta serta pembaliknya.</p>

  <h4>Poin bahasan</h4>
  <p>\(P_2(\mathbb R)\) dan matriks simetris \(2\times2\) masing-masing berdimensi tiga. Koefisien dapat dipasangkan dengan entri sebagai isomorfisme ruang vektor, tanpa harus mempertahankan perkalian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Atas medan \(\mathbb R\), definisikan \(\Phi:P_2(\mathbb R)\to\operatorname{Sym}_2(\mathbb R)\) dengan \(\Phi(a+bt+ct^2)=\begin{bmatrix}a&b\\b&c\end{bmatrix}\); \(\operatorname{Sym}_2\) berisi matriks simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa linearitas dan gunakan \(\Phi^{-1}\begin{bmatrix}x&y\\y&z\end{bmatrix}=x+yt+zt^2\). Verifikasi kedua komposisi, \(\Phi^{-1}\Phi\) dan \(\Phi\Phi^{-1}\), sebagai identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung citra \(1+2t+3t^2\) dan citra balik \(\begin{bmatrix}4&-1\\-1&2\end{bmatrix}\). Langkah 1: Masukkan koefisien \(1,2,3\) ke \(\Phi\). Langkah 2: Baca entri \(4,-1,2\) untuk \(\Phi^{-1}\). Hasil akhir: \(\Phi(p)=\begin{bmatrix}1&2\\2&3\end{bmatrix}\), dan citra baliknya \(4-t+2t^2\). Verifikasi: Masing-masing pemetaan balik menghasilkan objek semula. Latihan: Buktikan linearitas \(\Phi\) dan tentukan citra basis \(\{1,t,t^2\}\).</p>

  <h4>Batas Cakupan</h4>
  <p>Isomorfisme berlaku sebagai ruang vektor; \(\Phi\) tidak diklaim mempertahankan perkalian polinomial atau matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh menerapkan basis, dimensi, dan peta linear pada dua jenis objek. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.3 dan §4.5; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.6 dan §2.1.</p>

  </details>

  <details>
  <summary><h3>C. Tiga subruang dan jebakan irisan sepasang</h3></summary>

  <p><strong>Catatan:</strong> Irisan nol untuk setiap pasangan belum menjamin jumlah langsung tiga subruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa irisan nol berpasangan tidak menjamin jumlah langsung.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah langsung mensyaratkan representasi komponen tunggal. Pada tiga subruang, relasi yang melibatkan ketiganya dapat menggagalkan ketunggalan meskipun irisan tiap pasangan nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam \(\mathbb R^2\), ambil \(e_1=(1,0),e_2=(0,1)\), \(L_1=\operatorname{span}\{e_1\}\), \(L_2=\operatorname{span}\{e_2\}\), \(L_3=\operatorname{span}\{e_1+e_2\}\). Jumlah langsung bila \(\sum u_i=0\) hanya untuk semua \(u_i=0\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa arah garis untuk irisan pasangan, lalu gunakan \(e_1+e_2-(e_1+e_2)=0\). Relasi nontrivial ini menggagalkan jumlah langsung; bandingkan dimensi jumlah dengan total dimensi subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa irisan dan jumlah \(L_1,L_2,L_3\). Langkah 1: Ketiga arah berbeda, sehingga setiap irisan pasangan \(\{0\}\). Langkah 2: \(e_1+e_2-(e_1+e_2)=0\) memakai tiga suku taknol dari subruang berbeda. Hasil akhir: Jumlahnya \(\mathbb R^2\), berdimensi \(2\), bukan \(1+1+1=3\); jumlah tidak langsung. Verifikasi: Vektor \(e_1+e_2\) memiliki dekomposisi \(e_1+e_2+0\) maupun \(0+0+(e_1+e_2)\). Latihan: Nyatakan syarat jumlah langsung dengan \(u_1,u_2,u_3\).</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat jumlah langsung dan contoh di \(\mathbb R^2\); jangan ulangi rumus dimensi jumlah dua subruang tanpa memeriksa syarat.</p>

  <h4>Keterkaitan</h4>
  <p>Ketunggalan representasi jumlah langsung berkaitan dengan kebebasan linear dan dimensi. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.1 dan §4.5; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §1.3 dan §1.6.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dengan basis perantara berbeda</h3></summary>

  <p><strong>Catatan:</strong> Label basis mengungkap kesalahan komposisi yang tak terlihat dari ukuran matriks saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan perubahan koordinat untuk matriks komposisi dengan basis perantara berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks peta bergantung pada basis domain dan kodomain. Basis keluaran peta pertama harus diselaraskan dengan basis masukan peta kedua melalui matriks perubahan koordinat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk \(T:U\to V,S:V\to W\), \([T]_{C\leftarrow A}\) memakai basis \(A\) di \(U\), \(C\) di \(V\). Jika masukan \(S\) berbasis \(C'\), maka \([S\circ T]_{D\leftarrow A}=[S]_{D\leftarrow C'}P_{C'\leftarrow C}[T]_{C\leftarrow A}\).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat basis tiap matriks, ubah koordinat keluaran peta pertama ke basis masukan peta kedua, lalu kalikan sesuai urutan komposisi. Uji hasil pada vektor untuk memastikan konsistensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil \(T(x,y)=(x+y,2y)\) dan \(S(x,y)=(x,x-y)\) dengan basis standar \(E=((1,0),(0,1))\) dan \(B=((1,1),(0,1))\). Langkah 1: \([T]_{B\leftarrow E}=\begin{bmatrix}1&1\\-1&1\end{bmatrix}\) karena \(T(1,0)=(1,0)=1(1,1)-1(0,1)\) dan \(T(0,1)=(1,2)=1(1,1)+1(0,1)\), sedangkan \([S]_{E\leftarrow E}=\begin{bmatrix}1&0\\1&-1\end{bmatrix}\). Langkah 2: Sisipkan matriks transisi \(P_{E\leftarrow B}=\begin{bmatrix}1&0\\1&1\end{bmatrix}\), sehingga \([S\circ T]_{E\leftarrow E}=[S]_{E\leftarrow E}P_{E\leftarrow B}[T]_{B\leftarrow E}=\begin{bmatrix}1&0\\1&-1\end{bmatrix}\begin{bmatrix}1&1\\0&2\end{bmatrix}=\begin{bmatrix}1&1\\1&-1\end{bmatrix}\). Hasil akhir: \([S\circ T]_{E\leftarrow E}=\begin{bmatrix}1&1\\1&-1\end{bmatrix}\). Verifikasi: \((S\circ T)(x,y)=S(x+y,2y)=(x+y,x-y)\). Latihan: Ulangi jika basis masukan \(S\) diubah menjadi \(B\).</p>

  <h4>Batas Cakupan</h4>
  <p>Komposisi peta linear dan perubahan basis pada ruang perantara; perkalian matriks saja tidak memastikan komposisi yang tepat.</p>

  <h4>Keterkaitan</h4>
  <p>Perubahan basis menghubungkan representasi matriks dengan peta linear yang bebas koordinat. Sumber: David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §4.4 dan §4.7; Stephen H. Friedberg, Arnold J. Insel, Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §2.3 dan §2.5.</p>

  </details>

  <details>
  <summary><h3>E. Audit klaim universal dengan bukti dan penyangkal</h3></summary>

  <p><strong>Catatan:</strong> Penilaian klaim memerlukan alasan matematis, bukan sekadar jawaban benar atau salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan contoh, bukti, dan penyangkal klaim universal tentang ruang dan peta.</p>

  <h4>Poin bahasan</h4>
  <p>Klaim peta harus menyatakan domain, kodomain, medan, dan kuantor. Satu objek yang memenuhi hipotesis tetapi menggagalkan kesimpulan cukup menjadi penyangkal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>\(T:V\to W\) linear bila menjaga penjumlahan dan perkalian skalar; injektif bila \(T(u)=T(v)\Rightarrow u=v\), surjektif bila tiap \(w\) punya prapeta. \(P^2=P\) disebut idempoten; proyeksi ortogonal juga ortogonal terhadap hasil kali dalam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan hipotesis dan kesimpulan. Untuk membantah, berikan objek yang memenuhi hipotesis tetapi tidak kesimpulan, lalu hitung sifatnya. Rumuskan dan buktikan versi benar bila klaim salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji \(M(p)=tp\) pada \(\mathbb R[t]\), \(f(x)=x^2\), dan \(P(x,y)=(x-y,0)\). Langkah 1: \(M(p)=0\Rightarrow p=0\), tetapi \(tp=1\) tak punya solusi polinomial. Langkah 2: \(f(1+1)=4\ne2\); \(P^2=P\), tetapi matriks \(P=\begin{bmatrix}1&-1\\0&0\end{bmatrix}\) tidak simetris. Hasil akhir: \(M\) injektif tak surjektif, \(f\) tak linear, dan \(P\) bukan proyeksi ortogonal standar. Verifikasi: Proyeksi ortogonal pada hasil kali dalam standar bermatriks simetris. Latihan: Buktikan \(\ker T=\{0\}\) mengakibatkan injektivitas, bukan otomatis surjektivitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Klaim tentang linearitas, injektivitas, surjektivitas, dan proyeksi; ruang, medan, serta hasil kali dalam harus dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi kernel, peta linear, dan proyeksi membantu menyusun bukti atau penyangkal. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2 dan §4.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §3.A dan §6.C.</p>

  </details>

</details>
