<h1>Inversi Mobius dan Fungsi Aritmetik Lanjutan</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> fungsi Möbius μ(n), Teorema Inversi Möbius (aditif, perkalian, dan variabel real), aljabar konvolusi Dirichlet, fungsi Liouville λ(n), fungsi von Mangoldt Λ(n), fungsi Mertens M(x), kerapatan bilangan bebas kuadrat 6/π², fungsi Jordan/Dedekind/Pillai, jumlah Ramanujan c_q(n), polinomial siklotomik Φ_n(x), serta pengantar poset dan deret Dirichlet; fungsi Euler φ(n) menjadi milik Buku 10, fungsi pembagi τ(n) dan σ(n) menjadi milik Buku 11, ordo bilangan dan akar primitif menjadi milik Buku 13, tinjauan analisis kompleks deret Dirichlet dan konvergensinya menjadi milik cabang Calculus, serta hubungan dengan Hipotesis Riemann dan konjektur terbuka menjadi milik Buku 39.</p>

<p><strong>Identitas Kurikulum:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 03. Fungsi Aritmetik dan Akar Primitif | Berkas Blueprint Buku 12.md | Tingkat Pembaca: Mahasiswa S1 Matematika, Informatika, dan pembina olimpiade matematika | Prasyarat: Teorema Dasar Aritmatika (Buku 02), kongruensi (Rumpun 02), fungsi Euler φ dan fungsi multiplikatif (Buku 10), serta fungsi pembagi τ dan σ (Buku 11).</p>

<p><strong>Konvensi Notasi:</strong> μ(n) adalah fungsi Möbius; ε(n) = ⌊1/n⌋ adalah identitas konvolusi Dirichlet; f * g menyatakan konvolusi Dirichlet; λ(n) adalah fungsi Liouville; Λ(n) adalah fungsi von Mangoldt; ω(n) dan Ω(n) adalah banyak faktor prima berbeda dan dengan multiplisitas; M(x) = Σ μ(n) adalah fungsi Mertens; Q(x) adalah cacah bebas kuadrat; c_q(n) adalah jumlah Ramanujan; dan Φ_n(x) adalah polinomial siklotomik ke-n.</p>

<details>
<summary><h2>Bab 1: Fungsi Möbius μ(n) dan Bilangan Bebas Kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun definisi formal fungsi Möbius μ(n), sifat multiplikatifnya, dan perannya sebagai detektor bilangan bebas kuadrat (square-free) dalam teori bilangan elementer.</p>

  <details>
  <summary><h3>A. Definisi formal fungsi Möbius μ(n) dan tiga nilainya</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan μ(n) bernilai 1, −1, atau 0 berdasarkan faktorisasi prima kanonik dan sifat bebas kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi μ(n) untuk sembarang bilangan bulat positif n dari faktorisasi primanya.</p>
  <h4>Poin bahasan</h4><p>Definisi μ(1) = 1; μ(n) = (−1)^r bila n = p_1 p_2 ... p_r dengan p_i berbeda; μ(n) = 0 bila terdapat p² | n (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>μ: Z_+ → {−1, 0, 1}; n bebas kuadrat ⇔ μ(n)² = |μ(n)| = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Faktorkan n secara kanonik; (2) Jika ada eksponen ≥ 2, hasil 0; (3) Bila semua eksponen 1, hitung banyak prima r dan kembalikan (−1)^r.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai awal μ(1..12): 1, −1, −1, 0, −1, 1, −1, 0, 0, 1, −1, 0. Pada n = 30 = 2·3·5 (r=3), μ(30) = −1. Pada n = 210 = 2·3·5·7 (r=4), μ(210) = +1. Latihan: hitung μ(42), μ(90), μ(105), dan μ(2.310).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keterkaitan μ(n) dengan lokasi nol fungsi zeta Riemann di bab ini (ranah Buku 39).</p>
  <h4>Keterkaitan</h4><p>Menjadi definisi inti yang dipakai di seluruh Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira μ(1) = 0 atau μ(n) = 1 untuk setiap bilangan bebas kuadrat (lupa tanda (−1)^r untuk r ganjil).</p>
  </details>

  <details>
  <summary><h3>B. Bukti sifat multiplikatif μ(mn) = μ(m)μ(n) untuk fpb(m, n) = 1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat multiplikatif μ secara analisis kasus bebas kuadrat dan tidak bebas kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan μ bersifat multiplikatif namun tidak multiplikatif penuh.</p>
  <h4>Poin bahasan</h4><p>Analisis kasus: (a) salah satu m atau n memuat p²; (b) keduanya bebas kuadrat dengan fpb(m, n) = 1 sehingga jumlah faktor prima dijumlahkan (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika fpb(m, n) = 1: μ(mn) = μ(m)μ(n). Contoh non-multiplikatif penuh: μ(2·2) = 0 ≠ μ(2)² = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika m = p_1...p_r dan n = q_1...q_s dengan himpunan prima saling lepas, maka mn bebas kuadrat dengan r + s faktor prima sehingga μ(mn) = (−1)^{r+s} = (−1)^r(−1)^s = μ(m)μ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji m = 6 (μ = 1), n = 35 (μ = 1): μ(210) = 1 = 1·1. Uji m = 6 (μ = 1), n = 10 (μ = 1): μ(60) = 0 ≠ 1·1 karena fpb(6, 10) = 2. Latihan: verifikasi μ(mn) untuk m = 15, n = 14 dan m = 15, n = 21.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori umum fungsi multiplikatif milik Buku 10.</p>
  <h4>Keterkaitan</h4><p>Memastikan sifat multiplikatif μ sebelum membuktikan identitas fundamental Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan μ(mn) = μ(m)μ(n) tanpa mengecek apakah m dan n saling koprima.</p>
  </details>

  <details>
  <summary><h3>C. Identitas fundamental Σ_{d|n} μ(d) = ε(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas paling penting dari fungsi Möbius bahwa jumlah μ(d) atas seluruh pembagi n adalah 1 jika n = 1 dan 0 jika n ≥ 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Σ_{d|n} μ(d) = ⌊1/n⌋ baik dengan sifat multiplikatif maupun teorema binomial.</p>
  <h4>Poin bahasan</h4><p>Bukti multiplikatif pada p^a (1 − 1 + 0 + ... + 0 = 0 untuk a ≥ 1) serta bukti kombinatorik (1 − 1)^r = 0 untuk r ≥ 1 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>ε(n) = ⌊1/n⌋ = 1 jika n = 1 dan 0 jika n lebih dari 1; berlaku Σ_{d|n} μ(d) = ε(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 2, ambil bagian bebas kuadrat n' = p_1...p_r (r ≥ 1): Σ_{d|n} μ(d) = Σ_{k=0}^r C(r, k)(−1)^k = (1 − 1)^r = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 = 2²·3¹, pembagi bebas kuadratnya adalah {1, 2, 3, 6}: μ(1)+μ(2)+μ(3)+μ(6) = 1 − 1 − 1 + 1 = 0! Untuk n = 30: C(3,0)−C(3,1)+C(3,2)−C(3,3) = 1−3+3−1 = 0. Latihan: verifikasi identitas secara eksplisit untuk n = 18 dan n = 42.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan aljabar abstrak tingkat lanjut untuk bukti langsung ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin tunggal di balik Teorema Inversi Möbius pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penjumlahan hanya atas pembagi sejati d kurang dari n sehingga gagal memperoleh 0 untuk n prima.</p>
  </details>

  <details>
  <summary><h3>D. Indikator bebas kuadrat |μ(n)| = μ²(n) dan dekomposisi n = a²b</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan identitas Σ_{d²|n} μ(d) = μ²(n) sebagai penyaring analitik bilangan bebas kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan identitas Σ_{d²|n} μ(d) = |μ(n)| untuk semua n ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Setiap bilangan bulat n ditulis unik sebagai n = a²b dengan b bebas kuadrat; kondisi d² | n setara dengan d | a (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>|μ(n)| = μ²(n) = Σ_{d² | n} μ(d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti kondisi d² | n menjadi d | a di mana a² adalah kuadrat terbesar yang membagi n; gunakan Bab 1C untuk memperoleh ε(a) = 1 ⇔ a = 1 ⇔ n bebas kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 = 2²·3 (a=2, b=3): d² | 12 adalah d ∈ {1, 2} ⇒ μ(1)+μ(2) = 1−1 = 0 = μ²(12). Untuk n = 30 (a=1): hanya d = 1 ⇒ μ(1) = 1 = μ²(30). Latihan: uji identitas untuk n = 36 dan n = 45.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kerapatan asimtotik 6/π² dari Σ μ²(n) dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi pertama identitas fundamental Bab 1C untuk penyaringan kuadrat.</p>
  <h4>Kesalahan umum</h4><p>Lupa mensyaratkan d² | n dan justru menjumlahkan μ(d) atas semua d | n.</p>
  </details>

  <details>
  <summary><h3>E. Fungsi jumlah atas pembagi |μ| * 1 = 2^{ω(n)}</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas indah bahwa banyaknya pembagi bebas kuadrat dari n tepat sama dengan 2^{ω(n)}, di mana ω(n) adalah banyak faktor prima berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung Σ_{d|n} |μ(d)| secara instan dari ω(n) tanpa mendaftar semua pembagi.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi n = Π p_i^{a_i}; pembagi bebas kuadrat memilih setiap p_i sebanyak 0 atau 1 kali sehingga berjumlah 2^r = 2^{ω(n)} (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{d|n} |μ(d)| = Σ_{d|n} μ²(d) = 2^{ω(n)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung ω(n) (banyak prima berbeda yang membagi n, mengabaikan eksponennya); (2) Evaluasi 2^{ω(n)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 360 = 2³·3²·5¹: ω(360) = 3, sehingga dari 24 pembagi totalnya terdapat tepat 2³ = 8 pembagi bebas kuadrat ({1, 2, 3, 5, 6, 10, 15, 30}). Latihan: hitung banyak pembagi bebas kuadrat dari 720 dan 2.310.</p>
  <h4>Batas Cakupan</h4><p>Distribusi statistik Erdős–Kac atas ω(n) tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fungsi τ(n) (Buku 11) dengan indikator |μ(n)| (Buku 12).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ω(n) dengan Ω(n) (banyak faktor prima dengan multiplisitas) sehingga mendapat 2^6 = 64 untuk 360.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Teorema Inversi Möbius Klasik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan Teorema Inversi Möbius dalam bentuk aditif, perkalian (multiplikatif), dan kebalikannya (konvers), sebagai alat pembalik paling kuat di teori bilangan elementer.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti lengkap Inversi Möbius aditif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa F(n) = Σ_{d|n} f(d) jika dan hanya jika f(n) = Σ_{d|n} μ(d) F(n/d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan bukti lengkap penukaran urutan penjumlahan ganda menggunakan identitas Σ μ = ε.</p>
  <h4>Poin bahasan</h4><p>Bukti dua arah melalui substitusi F(n/d) = Σ_{c | (n/d)} f(c) dan pengelompokan menurut c | n (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>F(n) = Σ_{d|n} f(d) ⇔ f(n) = Σ_{d|n} μ(d) F(n/d) = Σ_{d|n} μ(n/d) F(d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tukar indeks: Σ_{d|n} μ(d) Σ_{c|(n/d)} f(c) = Σ_{c|n} f(c) Σ_{d|(n/c)} μ(d) = Σ_{c|n} f(c) ε(n/c) = f(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi cepat dengan F(n) = n = Σ_{d|n} φ(d): untuk n = 12, f(12) = μ(1)·12 + μ(2)·6 + μ(3)·4 + μ(4)·3 + μ(6)·2 + μ(12)·1 = 12 − 6 − 4 + 0 + 2 + 0 = 4 = φ(12)! Latihan: buktikan arah konversnya (mulai dari f = μ * F untuk mendapatkan F = 1 * f).</p>
  <h4>Batas Cakupan</h4><p>Inversi Möbius bentuk jumlah kontinu (Σ_{k ≤ x} F(x/k)) ditunda ke Bab 7.</p>
  <h4>Keterkaitan</h4><p>Merupakan teorema pusat yang menggerakkan seluruh aplikasi Bab 3, 7, 10, dan 11.</p>
  <h4>Kesalahan umum</h4><p>Salah memasangkan argumen μ(d) F(d) alih-alih μ(d) F(n/d).</p>
  </details>

  <details>
  <summary><h3>B. Bentuk perkalian (multiplikatif) Inversi Möbius</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan versi perkalian dari Inversi Möbius: F(n) = Π_{d|n} f(d) ⇔ f(n) = Π_{d|n} F(n/d)^{μ(d)} untuk fungsi bernilai tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan Inversi Möbius perkalian pada persamaan polinomial dan fungsi bernilai positif.</p>
  <h4>Poin bahasan</h4><p>Penerapan logaritma pada kedua ruas untuk mereduksi ke bentuk aditif (atau bukti langsung pada eksponen μ(d)) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>F(n) = Π_{d|n} f(d) ⇔ f(n) = Π_{d|n} F(n/d)^{μ(d)} = Π_{d|n} F(d)^{μ(n/d)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan f → ln f dan F → ln F ke Bab 2A bila f, F positif; atau gunakan identitas eksponen Π F(n/d)^{μ(d)} = Π_c f(c)^{Σ_{d|(n/c)} μ(d)} = f(n) untuk grup abelian umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F(n) = x^n − 1 = Π_{d|n} Φ_d(x), inversi perkalian langsung memberikan rumus polinomial siklotomik Φ_n(x) = Π_{d|n} (x^{n/d} − 1)^{μ(d)}! Latihan: terapkan untuk n = 6 guna memperoleh Φ_6(x) = x² − x + 1.</p>
  <h4>Batas Cakupan</h4><p>Hati-hati bila f(d) bernilai 0 di suatu titik; versi grup abelian hanya sah di dalam himpunan unsur invertible.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju polinomial siklotomik (Bab 11) dan jumlah Ramanujan (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menulis eksponen sebagai −μ(d) atau lupa membalik faktor bertanda μ(d) = −1 menjadi penyebut.</p>
  </details>

  <details>
  <summary><h3>C. Inversi Möbius untuk membalik τ, σ, dan σ_k</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema Inversi Möbius untuk menurunkan rumus balik langsung atas fungsi pembagi dari Buku 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Σ_{d|n} μ(d) σ_k(n/d) = n^k dan Σ_{d|n} μ(d) τ(n/d) = 1.</p>
  <h4>Poin bahasan</h4><p>Dari τ(n) = Σ 1, σ(n) = Σ d, σ_k(n) = Σ d^k langsung diperoleh 1 = μ * τ, Id = μ * σ, dan Id_k = μ * σ_k (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{d|n} μ(d) τ(n/d) = 1; Σ_{d|n} μ(d) σ(n/d) = n; Σ_{d|n} μ(d) σ_k(n/d) = n^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup kenali bentuk F(n) = Σ_{d|n} f(d) lalu terapkan Bab 2A secara mekanis tanpa menguraikan kembali ke faktorisasi prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 6 (τ: 1,2,2,4; σ: 1,3,4,12): Σ μ(d) τ(6/d) = 1(4) − 1(2) − 1(2) + 1(1) = 1! Σ μ(d) σ(6/d) = 1(12) − 1(4) − 1(3) + 1(1) = 6! Latihan: verifikasi Σ_{d|12} μ(d) σ_2(12/d) = 144.</p>
  <h4>Batas Cakupan</h4><p>Identitas lanjutan τ_3 dan konvolusi ganda dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat kembali fungsi pembagi Buku 11 ke dalam kerangka Inversi Möbius Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Σ μ(d) σ(d) (urutan salah) dan berharap hasilnya sama dengan n.</p>
  </details>

  <details>
  <summary><h3>D. Menurunkan rumus Euler φ(n) = n Π(1 − 1/p) via Inversi Möbius</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bukti klasik paling singkat atas rumus produk Euler φ(n) sebagai akibat langsung dari identitas Gauss Σ_{d|n} φ(d) = n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan φ(n) = Σ_{d|n} μ(d)(n/d) = n Π_{p|n} (1 − 1/p) dalam tiga baris.</p>
  <h4>Poin bahasan</h4><p>Identitas Gauss dari Buku 10 (n = Σ_{d|n} φ(d)) dibalik dengan Inversi Möbius menjadi φ(n) = n Σ_{d|n} μ(d)/d (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>φ(n) = n Σ_{d|n} (μ(d) / d) = n Π_{p|n} (1 − 1/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena μ(d)/d multiplikatif, penjumlahan Σ_{d|n} μ(d)/d terfaktor menjadi Π_{p^a || n} (1 + μ(p)/p + 0 + ...) = Π_{p|n} (1 − 1/p).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 12: φ(12) = 12(μ(1)/1 + μ(2)/2 + μ(3)/3 + μ(6)/6) = 12(1 − 1/2 − 1/3 + 1/6) = 12(1/3) = 4. Latihan: gunakan metode yang sama untuk menurunkan rumus jumlah bilangan koprima ≤ n.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian identitas Gauss φ * 1 = Id (sudah menjadi milik Buku 10).</p>
  <h4>Keterkaitan</h4><p>Menyajikan bukti alternatif yang amat elegan bagi rumus utama Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa p^2 | n menyumbang suku +1/p² (faktanya μ(p²) = 0).</p>
  </details>

  <details>
  <summary><h3>E. Sifat pewarisan multiplikatif pada Inversi Möbius</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika F(n) = Σ_{d|n} f(d) adalah fungsi multiplikatif, maka f(n) sendiri wajib bersifat multiplikatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan konvers teorema multiplikatif jumlah atas pembagi memakai Inversi Möbius.</p>
  <h4>Poin bahasan</h4><p>Bukti 2 baris: f = μ * F; karena μ multiplikatif dan F multiplikatif, maka konvolusinya f juga multiplikatif (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>F multiplikatif ∧ F(n) = Σ_{d|n} f(d) ⇒ f multiplikatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Terapkan Inversi Möbius sehingga f(n) = Σ_{d|n} μ(d) F(n/d); (2) Verifikasi langsung f(mn) = f(m)f(n) untuk fpb(m, n) = 1 (atau gunakan penutupan konvolusi Dirichlet di Bab 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena Id(n) = n adalah multiplikatif dan Id = φ * 1, langsung terjamin tanpa argumen panjang bahwa φ(n) adalah multiplikatif! Latihan: gunakan teorema ini untuk membuktikan fungsi Liouville λ(n) multiplikatif dari λ * 1 = 1_{kuadrat}.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus fungsi hampir-multiplikatif.</p>
  <h4>Keterkaitan</h4><p>Memperkuat jembatan antara Bab 2A dan aljabar konvolusi Dirichlet pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira teorema konvers hanya berlaku bila F multiplikatif penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Konvolusi Dirichlet sebagai Struktur Gelanggang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengangkat operasi jumlah pembagi menjadi aljabar abstrak yang amat bersih: gelanggang komutatif (A, +, *) atas fungsi aritmetik dengan identitas ε dan invers Dirichlet f^{−1}.</p>

  <details>
  <summary><h3>A. Definisi konvolusi Dirichlet (f * g)(n) dan sifat komutatif-asosiatif</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan konvolusi Dirichlet serta membuktikan sifat komutatif, asosiatif, distributif, dan elemen identitas ε.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung (f * g)(n) secara langsung dan membuktikan asosiatifitasnya dengan penjumlahan rangkap tiga.</p>
  <h4>Poin bahasan</h4><p>Definisi (f * g)(n) = Σ_{d|n} f(d) g(n/d) = Σ_{ab=n} f(a) g(b); sifat identitas (f * ε)(n) = f(n) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>(f * g)(n) = Σ_{ab = n} f(a) g(b); elemen identitas: ε(1) = 1, ε(n) = 0 (n ≥ 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti asosiatifitas: ((f * g) * h)(n) = Σ_{abc = n} f(a) g(b) h(c) = (f * (g * h))(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung (φ * τ)(6): karena φ * 1 = Id dan τ = 1 * 1, maka φ * τ = (φ * 1) * 1 = Id * 1 = σ! Cek manual di n = 6: φ(1)τ(6)+φ(2)τ(3)+φ(3)τ(2)+φ(6)τ(1) = 1(4)+1(2)+2(2)+2(1) = 12 = σ(6)! Latihan: buktikan secara aljabar bahwa σ = φ * τ dan hitung nilainya untuk n = 12.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topik ring-teoretik lanjutan seperti domain faktorisasi unik (UFD) gelanggang Dirichlet.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan semua bukti penjumlahan ganda di Bab 1–2 menjadi aljabar satu baris.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi konstan 1(n) = 1 adalah identitas perkalian konvolusi (identitasnya adalah ε, bukan 1).</p>
  </details>

  <details>
  <summary><h3>B. Syarat perlu-cukup eksistensi invers Dirichlet f^{−1}</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema bahwa f mempunyai invers Dirichlet unik jika dan hanya jika f(1) ≠ 0, beserta rumus rekursifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung nilai awal f^{−1}(1), f^{−1}(p), f^{−1}(p²) dari suatu fungsi aritmetik f.</p>
  <h4>Poin bahasan</h4><p>Konstruksi induksi kuat: f^{−1}(1) = 1/f(1), dan untuk n ≥ 2 berlaku f^{−1}(n) = −(1/f(1)) Σ_{d|n, d kurang dari n} f(n/d) f^{−1}(d) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>∃ f^{−1} dengan f * f^{−1} = ε ⇔ f(1) ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis (f * f^{−1})(n) = 0 untuk n ≥ 2, pisahkan suku d = n yaitu f(1) f^{−1}(n), lalu pindahkan semua suku sisa ke ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung invers dari f = 1: f^{−1}(1) = 1; f^{−1}(p) = −1; f^{−1}(p²) = −(1 + (−1)) = 0 ⇒ persis μ(n)! Hitung invers dari f = τ: τ^{−1}(1) = 1, τ^{−1}(p) = −2, τ^{−1}(p²) = −(3·1 + 2·(−2)) = +1 ⇒ persis μ * μ! Latihan: hitung invers Dirichlet dari φ(n) untuk n = 1, 2, 3, 4, 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus partisi non-rekursif invers Dirichlet.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar mengapa μ disebut invers Dirichlet dari fungsi 1.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari invers Dirichlet untuk fungsi yang memiliki f(1) = 0 seperti Id − 1 atau Λ(n).</p>
  </details>

  <details>
  <summary><h3>C. Grup fungsi multiplikatif di bawah konvolusi Dirichlet</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa himpunan seluruh fungsi multiplikatif (dengan f(1) = 1) membentuk grup abelian tertutup terhadap * dan inversnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa konvolusi dua fungsi multiplikatif selalu multiplikatif, dan invers Dirichlet dari fungsi multiplikatif tetap multiplikatif.</p>
  <h4>Poin bahasan</h4><p>Bukti bijeksi pembagi (d_1, d_2) → d_1 d_2 untuk fpb(m, n) = 1; bukti induksi kuat untuk f^{−1} multiplikatif (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f, g multiplikatif maka f * g dan f^{−1} juga multiplikatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan sifat ini, untuk menghitung nilai (f * g)(n) atau f^{−1}(n), cukup hitung nilainya pada pangkat prima p^a saja lalu kalikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena σ = Id * 1 dan Id, 1 keduanya multiplikatif, maka σ otomatis multiplikatif. Untuk f(n) = n (multiplikatif penuh), inversnya adalah f^{−1}(n) = n · μ(n) (cek di Bab 3D!). Latihan: buktikan bahwa f(n) = φ(n) · τ(n) juga menghasilkan invers yang multiplikatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan bahwa konvolusi dua fungsi multiplikatif penuh tetap multiplikatif penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadikan seluruh verifikasi identitas fungsi di Bab 4–6 jauh lebih cepat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap τ = 1 * 1 harus multiplikatif penuh karena 1 multiplikatif penuh.</p>
  </details>

  <details>
  <summary><h3>D. Invers Dirichlet fungsi multiplikatif penuh: f^{−1} = μ · f</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus pintas amat elegan: jika f multiplikatif penuh, maka invers Dirichletnya adalah hasil kali titik-demi-titik μ(n) f(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung invers Dirichlet dari Id_k(n) = n^k dan fungsi Liouville λ(n) secara instan.</p>
  <h4>Poin bahasan</h4><p>Bukti satu baris: ((μ f) * f)(n) = Σ_{d|n} μ(d) f(d) f(n/d) = f(n) Σ_{d|n} μ(d) = f(n) ε(n) = ε(n) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>f multiplikatif penuh ⇒ f^{−1}(n) = μ(n) f(n) dan f · (g * h) = (f g) * (f h).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat distributif f terhadap konvolusi Dirichlet hanya saat f multiplikatif penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi: (1) Id_k^{−1}(n) = μ(n) n^k; (2) λ^{−1}(n) = μ(n) λ(n) = |μ(n)| (karena pada n bebas kuadrat, μ(n) dan λ(n) bertanda sama sehingga produknya +1!). Latihan: buktikan f(n) = n^2 · μ(n) adalah invers Dirichlet dari n^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila f hanya multiplikatif biasa (gagal untuk τ dan σ).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan identitas kunci untuk fungsi Liouville (Bab 4) dan jumlah Ramanujan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus f^{−1} = μ · f pada fungsi φ(n) yang tidak multiplikatif penuh.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan kamus identitas konvolusi klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel referensi cepat dari 10 identitas konvolusi Dirichlet utama sebagai kotak alat untuk Bab 4–18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan satu identitas dari identitas lain secara murni aljabar dalam 1–2 baris.</p>
  <h4>Poin bahasan</h4><p>Kamus: 1 * μ = ε; τ = 1 * 1; σ_k = Id_k * 1; φ = Id * μ; σ = φ * τ; Λ * 1 = ln; λ * |μ| = ε; Id * φ = P (Pillai); |μ| * 1 = 2^ω; μ * σ = Id (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Manipulasi cepat: contoh dari φ * 1 = Id, konvolusi dengan 1 → φ * τ = σ; konvolusi dengan μ → φ = Id * μ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hafalkan hanya basis atom (1, μ, ε, Id, Λ) dan gunakan asosiatifitas untuk menurunkan identitas lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Turunkan φ^{−1} = 1 * (μ · Id): karena φ = Id * μ, maka φ^{−1} = Id^{−1} * μ^{−1} = (μ · Id) * 1! Cek di n = 6: φ^{−1}(6) = (1)(1) + (−2)(1) + (−3)(1) + (6)(1) = 2! Latihan: turunkan rumus σ^{−1} = μ * (μ · Id).</p>
  <h4>Batas Cakupan</h4><p>Identitas tingkat lanjut seperti konvolusi Ramanujan atau seri Eisenstein di luar kamus dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pusat rujukan bagi seluruh bab selanjutnya di Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menukar perkalian biasa (f·g)(n) = f(n)g(n) dengan konvolusi Dirichlet (f*g)(n).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Fungsi Liouville λ(n) dan Fungsi Omega ω(n), Ω(n)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji saudara kandung fungsi Möbius yang multiplikatif penuh—fungsi Liouville λ(n) = (−1)^{Ω(n)}—serta keterkaitannya dengan penghitung faktor prima ω(n) dan Ω(n).</p>

  <details>
  <summary><h3>A. Definisi ω(n), Ω(n), dan fungsi Liouville λ(n)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan penghitung faktor prima berbeda ω(n), penghitung dengan multiplisitas Ω(n), dan fungsi Liouville λ(n) = (−1)^{Ω(n)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan nilai μ(n) dan λ(n) untuk bilangan yang tidak bebas kuadrat.</p>
  <h4>Poin bahasan</h4><p>ω(n) = Σ_{p|n} 1 (aditif); Ω(n) = Σ_{p^a || n} a (aditif penuh); λ(n) = (−1)^{Ω(n)} (multiplikatif penuh) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>λ(1) = 1; λ(p_1^{a_1} ... p_r^{a_r}) = (−1)^{a_1 + ... + a_r}; relasi λ(a²b) = μ(b) bila b bebas kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbedaan tegas dengan μ(n): λ(n) tidak pernah bernilai 0! Pada bilangan bebas kuadrat λ(n) = μ(n), namun pada n = p² bernilai λ(p²) = +1 (sementara μ(p²) = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 12 = 2²·3: ω(12) = 2, Ω(12) = 3 ⇒ λ(12) = (−1)³ = −1 (bandingkan μ(12) = 0). Pada n = 36 = 2²·3²: Ω(36) = 4 ⇒ λ(36) = +1. Latihan: buat tabel ω, Ω, μ, λ untuk n = 1 hingga 16.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi normal Erdős–Kac untuk ω(n) di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi ω(n) (Buku 11) dengan fungsi Liouville.</p>
  <h4>Kesalahan umum</h4><p>Mengira λ(p²) = 0 seperti μ(p²).</p>
  </details>

  <details>
  <summary><h3>B. Identitas fundamental Σ_{d|n} λ(d) = 1_{kuadrat}(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah λ(d) atas seluruh pembagi n adalah 1 bila n kuadrat sempurna dan 0 selainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan λ * 1 = 1_{Sq} melalui sifat multiplikatif pada pangkat prima.</p>
  <h4>Poin bahasan</h4><p>Pada n = p^a: Σ_{j=0}^a λ(p^j) = Σ_{j=0}^a (−1)^j = 1 jika a genap dan 0 jika a ganjil (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{d|n} λ(d) = 1 jika n = k² dan 0 jika n bukan kuadrat sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena λ * 1 multiplikatif, hasilnya bernilai 1 jika dan hanya jika setiap faktor p^a menghasilkan 1, yakni setiap eksponen a genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12 (bukan kuadrat): pembagi {1, 2, 3, 4, 6, 12} ⇒ λ = 1, −1, −1, 1, 1, −1 ⇒ jumlah 0! Uji n = 16 (kuadrat): λ(1, 2, 4, 8, 16) = 1 − 1 + 1 − 1 + 1 = 1! Latihan: gunakan Inversi Möbius untuk menurunkan rumus balik λ(n) = Σ_{d²|n} μ(n/d²).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konjektur Pólya (yang sudah disangkal oleh Haselgrove 1958).</p>
  <h4>Keterkaitan</h4><p>Merupakan padanan persis dari Σ_{d|n} μ(d) = ε(n) pada Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka Σ λ(d) selalu bernilai 0 untuk n ≥ 2 seperti μ(n).</p>
  </details>

  <details>
  <summary><h3>C. Inversi Dirichlet dari λ(n) dan hubungan dengan |μ(n)|</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas mengejutkan λ * |μ| = ε (invers Dirichlet dari fungsi Liouville adalah indikator bebas kuadrat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa λ^{−1}(n) = |μ(n)| dengan dua cara berbeda (Bab 3D dan uji p^a).</p>
  <h4>Poin bahasan</h4><p>Cara 1: Bab 3D memberi λ^{−1} = μ · λ = |μ|. Cara 2: pada p^a, Σ_{j=0}^a λ(p^j)|μ(p^{a−j})| = λ(p^a)·1 + λ(p^{a−1})·(1) = (−1)^a + (−1)^{a−1} = 0 untuk a ≥ 1 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>λ * |μ| = ε ⇔ λ^{−1}(n) = |μ(n)| = μ²(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pula ekuivalensinya pada tingkat deret Dirichlet: (ζ(2s)/ζ(s)) · (ζ(s)/ζ(2s)) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12: Σ_{d|12} λ(12/d) |μ(d)| hanya menjumlahkan d bebas kuadrat {1, 2, 3, 6} ⇒ λ(12) + λ(6) + λ(4) + λ(2) = (−1) + 1 + 1 + (−1) = 0! Latihan: verifikasi (λ * |μ|)(18) = 0 dan (λ * |μ|)(30) = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyinggung deret Dirichlet secara formal tanpa pembuktian konvergensi analitik kompleks.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan aljabar langsung Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Mengira λ^{−1} = μ atau λ^{−1} = λ (salah: λ * λ = τ · λ, bukan ε).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung fungsi karakteristik prima via ω * μ dan Ω * μ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas unik bahwa konvolusi ω * μ tepat adalah fungsi karakteristik bilangan prima 1_P(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan (ω * μ)(n) = 1 jika n prima dan 0 selainnya.</p>
  <h4>Poin bahasan</h4><p>Karena ω(n) = Σ_{p|n} 1 = Σ_{d|n} 1_P(d) (ω = 1_P * 1), Inversi Möbius langsung menghasilkan 1_P = ω * μ (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>ω * μ = 1_P (1 jika n prima, 0 selainnya); Ω * μ = 1_{p^k} (1 jika n pangkat prima p^k, k ≥ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dengan λ dan μ: Ω(n) = Σ_{p^k | n} 1 = Σ_{d|n} 1_{p^k}(d), sehingga inversinya tepat menunjuk pangkat prima!</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12: ω(12)=2, ω(6)=2, ω(4)=1, ω(3)=1, ω(2)=1, ω(1)=0 ⇒ (ω*μ)(12) = μ(1)ω(12)+μ(2)ω(6)+μ(3)ω(4)+μ(6)ω(2) = 2 − 2 − 1 + 1 = 0. Uji n = 7 (prima): ω(7)−ω(1) = 1 − 0 = 1! Latihan: verifikasi (Ω * μ)(8) = 1 dan (Ω * μ)(12) = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan identitas ini untuk menghitung π(x) skala besar (kalah efisien dibanding saringan Legendre).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sisi lain Inversi Möbius untuk mengekstrak fungsi indikator prima dari fungsi aditif.</p>
  <h4>Kesalahan umum</h4><p>Mengira (ω * μ)(p²) = 1 (pada p², ω(p²)−ω(p) = 1−1 = 0; yang bernilai 1 pada p² adalah Ω * μ!).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tanda μ(n) vs λ(n) dan kesalahan Pólya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat jumlah parsial Liouville L(x) = Σ_{n ≤ x} λ(n) dan kegagalan historis konjektur Pólya pada x = 906.150.257.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memahami mengapa bukti komputasi awal sering menyesatkan pada fungsi berosilasi tanda.</p>
  <h4>Poin bahasan</h4><p>Konjektur Pólya (1919): L(x) ≤ 0 untuk semua x ≥ 2; disangkal Haselgrove (1958) dan contoh tandingan terkecil ditemukan Tanaka (1980) yaitu x = 906.150.257 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>L(x) = Σ_{n=1}^{⌊x⌋} λ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dengan nilai awal L(10) = 1−1−1+1−1+1−1−1+1+1 = 0; L(11) = −1; L(12) = −2.</p>
  <h4>Contoh &amp; latihan</h4><p>Hingga 906 juta lebih, L(x) tampak selalu ≤ 0, lalu berubah menjadi positif (+1) di 906.150.257! Ini menjadi peringatan kembar terhadap bilangan Skewes di Buku 04. Latihan: hitung nilai L(1) sampai L(20) dan tentukan titik pertama saat L(x) bernilai −2.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan analitik penuh L(x) dan kaitannya dengan Hipotesis Riemann milik Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pelajaran epistemologis Buku 04 (Skewes) ke keluarga fungsi Möbius–Liouville.</p>
  <h4>Kesalahan umum</h4><p>Mengutip konjektur Pólya sebagai teorema yang berlaku untuk semua bilangan bulat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Fungsi von Mangoldt Λ(n) dan Turunan Logaritmik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan fungsi von Mangoldt Λ(n) dari Buku 04 ke dalam aljabar konvolusi Dirichlet, lengkap dengan derivatif logaritmik f'(n) = f(n) ln n.</p>

  <details>
  <summary><h3>A. Identitas konvolusi Λ * 1 = ln dan rumus balik Λ = μ * ln</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas Λ * 1 = ln dari Teorema Dasar Aritmatika dan menurunkannya via Inversi Möbius menjadi Λ(n) = −Σ_{d|n} μ(d) ln d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Λ(n) = Σ_{d|n} μ(d) ln(n/d) = −Σ_{d|n} μ(d) ln d secara lengkap.</p>
  <h4>Poin bahasan</h4><p>Dari ln n = Σ a_i ln p_i = Σ_{p^k | n} ln p = Σ_{d|n} Λ(d) diperoleh ln = Λ * 1; Inversi Möbius memberikan Λ = μ * ln (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Λ(n) = Σ_{d|n} μ(d) ln(n/d) = −Σ_{d|n} μ(d) ln d (untuk n ≥ 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanda negatif muncul karena Σ_{d|n} μ(d) ln n = ln n · ε(n) = 0 untuk semua n ≥ 2, sehingga tersisa −Σ_{d|n} μ(d) ln d.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12: −(μ(1)ln 1 + μ(2)ln 2 + μ(3)ln 3 + μ(6)ln 6) = −(0 − ln 2 − ln 3 + ln 6) = 0 = Λ(12)! Uji n = 8: −(μ(1)ln 1 + μ(2)ln 2) = +ln 2 = Λ(8)! Latihan: verifikasi identitas Λ(n) = −Σ μ(d) ln d untuk n = 10 dan n = 9.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang perhitungan fungsi Chebyshev ψ(x) dari Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menyatukan fungsi von Mangoldt (Buku 04) ke dalam struktur konvolusi (Buku 12).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti tanda menjadi minus saat menyingkirkan suku ln n pada identitas Λ(n) = −Σ_{d|n} μ(d) ln d.</p>
  </details>

  <details>
  <summary><h3>B. Turunan Dirichlet f'(n) = f(n) ln n dan aturan Leibniz</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa operator f' yang didefinisikan f'(n) = f(n) ln n adalah sebuah derivasi pada gelanggang Dirichlet: (f * g)' = f' * g + f * g'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan aturan produk Leibniz untuk konvolusi Dirichlet dalam tiga baris.</p>
  <h4>Poin bahasan</h4><p>Dari ln n = ln d + ln(n/d) diperoleh (f * g)'(n) = Σ_{d|n} f(d) g(n/d) (ln d + ln(n/d)) = (f' * g)(n) + (f * g')(n) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Derivasi Dirichlet: (f * g)' = f' * g + f * g'; catatan notasi f' bukan turunan kalkulus biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menurunkan identitas fungsi baru, terapkan operator ( )' pada identitas konvolusi dasar seperti 1 * μ = ε (di mana ε' = 0!).</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan ( )' pada 1 * μ = ε: diperoleh 1' * μ + 1 * μ' = 0 ⇒ ln * μ = −(1 * μ'). Konvolusikan dengan μ menghasilkan μ' = −(μ * μ * ln) = −(μ * Λ)! Latihan: buktikan identitas μ(n) ln n = −Σ_{d|n} μ(d) Λ(n/d) dan uji untuk n = 6.</p>
  <h4>Batas Cakupan</h4><p>Kaitan dengan turunan fungsi analitik F'(s) = −Σ f(n) ln(n)/n^s hanya disinggung singkat (ranah Calculus).</p>
  <h4>Keterkaitan</h4><p>Menghasilkan cara aljabar yang luar biasa cepat untuk menemukan identitas logaritmik.</p>
  <h4>Kesalahan umum</h4><p>Mengira operator ( )' mengikuti aturan rantai kalkulus biasa alih-alih perkalian dengan ln n.</p>
  </details>

  <details>
  <summary><h3>C. Identitas Selberg sebagai turunan kedua dari konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bentuk aljabar identitas terkenal Atle Selberg (1949) sebagai latihan memukau aturan derivasi Leibniz Bab 5B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan Λ(n) ln n + Σ_{d|n} Λ(d) Λ(n/d) = Σ_{d|n} μ(d) ln²(n/d).</p>
  <h4>Poin bahasan</h4><p>Terapkan ( )' pada Λ * 1 = ln menghasilkan Λ' * 1 + Λ * ln = ln²; lalu substitusi ln = Λ * 1 dan konvolusikan dengan μ (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Λ' + Λ * Λ = μ * (ln²); yaitu Λ(n) ln n + Σ_{d|n} Λ(d) Λ(n/d) = Σ_{d|n} μ(d) ln²(n/d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 3 baris: (1) (Λ * 1)' = ln' ⇒ Λ' * 1 + Λ * (Λ * 1) = ln²; (2) Gunakan asosiatifitas (Λ' + Λ * Λ) * 1 = ln²; (3) Konvolusikan kedua ruas dengan μ.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 6 (bukan pangkat prima): Λ(6) = 0, ruas kiri hanya Σ Λ(d)Λ(6/d) = Λ(2)Λ(3) + Λ(3)Λ(2) = 2 ln 2 ln 3. Ruas kanan: ln² 6 − ln² 3 − ln² 2 + 0 = (ln 2 + ln 3)² − ln² 3 − ln² 2 = 2 ln 2 ln 3 — cocok eksak! Latihan: verifikasi identitas Selberg untuk n = 4 dan n = 12.</p>
  <h4>Batas Cakupan</h4><p>Bukti elementer PNT oleh Erdős–Selberg tidak dibahas di buku ini (ranah buku lanjutan / Calculus).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan puncak keindahan aljabar derivasi Dirichlet di dalam buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan suku 0 pada n = pq tanpa menyadari bahwa Λ * Λ tetap tidak nol pada n = pq.</p>
  </details>

  <details>
  <summary><h3>D. Menghubungkan ln(n!) dan jumlah parsial Λ melalui T(x)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat bahwa identitas Chebyshev ln(⌊x⌋!) = Σ_{n ≤ x} Λ(n) ⌊x/n⌋ dari Buku 04 adalah jumlah parsial dari konvolusi ln = Λ * 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengubah sembarang identitas konvolusi f * 1 = g menjadi identitas jumlah parsial Σ_{n ≤ x} g(n) = Σ_{d ≤ x} f(d) ⌊x/d⌋.</p>
  <h4>Poin bahasan</h4><p>Skema umum jumlah parsial: Σ_{n ≤ x} (f * h)(n) = Σ_{d ≤ x} f(d) H(x/d) di mana H(y) = Σ_{m ≤ y} h(m) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika g = f * 1, maka Σ_{n ≤ x} g(n) = Σ_{d ≤ x} f(d) ⌊x/d⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan f = Λ dan g = ln untuk memperoleh Σ_{n ≤ x} ln n = ln(⌊x⌋!) = Σ_{d ≤ x} Λ(d) ⌊x/d⌋.</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi f = μ dan g = ε menghasilkan identitas klasik Σ_{d ≤ x} μ(d) ⌊x/d⌋ = 1 untuk seluruh x ≥ 1! Cek x = 10: μ(1)·10 + μ(2)·5 + μ(3)·3 + μ(5)·2 + μ(6)·1 + μ(7)·1 + μ(10)·1 = 10 − 5 − 3 − 2 + 1 − 1 + 1 = 1! Latihan: verifikasi Σ_{d ≤ 15} μ(d) ⌊15/d⌋ = 1.</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke inversi Möbius jumlah parsial penuh dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 04 dengan teknik penjumlahan ganda di Bab 6–8.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk x ≥ 1 hasil Σ_{d ≤ x} μ(d) ⌊x/d⌋ adalah 1 (bukan 0!).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan sifat fungsi von Mangoldt sebagai jembatan analitik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan peran Λ(n) (eksklusif pada pangkat prima) vs μ(n) (eksklusif pada bilangan bebas kuadrat) dalam keluarga fungsi aritmetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan domain aktif, sifat multiplikatif, dan rumus konvolusi dari μ, λ, dan Λ.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tiga fungsi: μ (multiplikatif, aktif di bebas kuadrat), λ (multiplikatif penuh, aktif di semua n), Λ (bukan multiplikatif, aktif di pangkat prima) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel 3 fungsi: dukungan (support), sifat multiplikatif, dan konvolusi dengan 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah suatu fungsi bernilai 1 di n = 1: μ(1)=1, λ(1)=1, tetapi Λ(1)=0 (sehingga Λ tidak punya invers Dirichlet!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena Λ(1) = 0, Λ tidak memiliki invers Dirichlet; sebaliknya μ dan λ keduanya memiliki invers Dirichlet (1 dan |μ|). Latihan: klasifikasikan μ, λ, Λ, τ, σ, φ ke dalam 'invertible' dan 'non-invertible' di gelanggang Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi eksplisit von Mangoldt atas nol zeta Riemann.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian aljabar fungsi atom Bab 4–5 sebelum memasuki teknik penjumlahan parsial Bab 6–8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan Λ bersifat multiplikatif seperti μ atau λ.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Fungsi Jumlah Mertens M(x) dan Pembatalan Tanda</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji jumlah parsial fungsi Möbius, yaitu fungsi Mertens M(x) = Σ_{n ≤ x} μ(n), serta sifat keterikatan, identitas rekursif, dan pelajaran dari runtuhnya konjektur Mertens.</p>

  <details>
  <summary><h3>A. Definisi M(x) dan nilai awal untuk x = 1 hingga 30</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan fungsi Mertens M(x) dan menghitung tabel nilainya secara manual untuk memahami perilaku osilasi di sekitar nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung M(x) untuk x ≤ 30 dan menafsirkan loncatan nilainya.</p>
  <h4>Poin bahasan</h4><p>Definisi M(x) = Σ_{1 ≤ n ≤ x} μ(n); fungsi tangga yang melompat +1, −1, atau tetap 0 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>M(x) = Σ_{n=1}^{⌊x⌋} μ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari M(1) = 1; tambahkan μ(n) untuk tiap n berikutnya; catat bila n tak bebas kuadrat nilai M tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai M(1..12): 1, 0, −1, −1, −2, −1, −2, −2, −2, −1, −2, −2. Nilai M(20) = −3; M(30) = −3. Latihan: lanjutkan perhitungan M(13) sampai M(25) dan tentukan nilai minimumnya pada rentang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji komputasi skala besar M(10^{24}).</p>
  <h4>Keterkaitan</h4><p>Mengubah fungsi lokal μ(n) (Bab 1) menjadi fungsi kumulatif yang sejajar dengan L(x) (Bab 4E).</p>
  <h4>Kesalahan umum</h4><p>Mengira M(x) selalu naik atau selalu bernilai negatif (ia terus melintasi nol berkali-kali).</p>
  </details>

  <details>
  <summary><h3>B. Identitas rekursif eksak Σ_{d ≤ x} M(x/d) = 1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas indah Σ_{d=1}^{⌊x⌋} M(x/d) = 1 dari penukaran urutan penjumlahan atas identitas Bab 1C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggunakan Σ_{d ≤ x} M(x/d) = 1 untuk menghitung M(x) secara rekursif atau memverifikasi tabel.</p>
  <h4>Poin bahasan</h4><p>Dari Σ_{n ≤ x} ε(n) = 1 dan ε(n) = Σ_{d|n} μ(d) diperoleh Σ_{d ≤ x} M(x/d) = 1 (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>M(x) = 1 − Σ_{d=2}^{⌊x⌋} M(x/d) untuk semua real x ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengelompokan nilai ⌊x/d⌋ yang sama untuk mempercepat perhitungan jumlah rekursif.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji x = 10: M(10) = 1 − (M(5)+M(3)+M(2)+M(2)+5·M(1)) = 1 − (−2 − 1 + 0 + 0 + 5) = 1 − 2 = −1 (cocok eksak!). Latihan: gunakan identitas ini untuk menghitung M(12) dan verifikasi hasilnya sama dengan −2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode algoritmik pemotongan √x untuk M(x) tingkat ilmu komputer.</p>
  <h4>Keterkaitan</h4><p>Paralel langsung dengan identitas Chebyshev T(x) = Σ ψ(x/d) di Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa suku d = 1 adalah M(x) sendiri sehingga harus disendirikan di ruas kiri.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan batas |M(x)| dengan jumlah bilangan bebas kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas trivial |M(x)| ≤ Q(x) ≤ x serta hubungan antara pertumbuhan M(x) dan keseimbangan paritas bebas kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa M(x) = o(x) sudah setara dengan kesamaan proporsi bebas kuadrat berfaktor prima genap dan ganjil.</p>
  <h4>Poin bahasan</h4><p>Jika Q_+(x) adalah banyak bebas kuadrat ≤ x dengan ω(n) genap dan Q_−(x) dengan ω(n) ganjil, maka Q(x) = Q_+(x) + Q_−(x) dan M(x) = Q_+(x) − Q_−(x) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>|M(x)| = |Q_+(x) − Q_−(x)| ≤ Q(x) ≤ x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Akibat: bila Q(x) ~ (6/π²) x (Bab 8) dan M(x) = o(x), maka baik Q_+(x) maupun Q_−(x) masing-masing memiliki kerapatan asimtotik 3/π² ≈ 0,304.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 10: bebas kuadrat ada 7 buah ({1,2,3,5,6,7,10}); Q_+ = 3 ({1,6,10}), Q_− = 4 ({2,3,5,7}) ⇒ M(10) = 3 − 4 = −1. Latihan: hitung Q_+(20), Q_−(20), dan Q(20) secara langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan ekuivalensi M(x) = o(x) ⇔ PNT di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi langsung untuk kajian Q(x) pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa M(x) = o(x) berarti semua bilangan bebas kuadrat hampir selalu habis berpasangan secara lokal.</p>
  </details>

  <details>
  <summary><h3>D. Ekuivalensi konseptual Hipotesis Riemann dan batas M(x)</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan secara ringkas (tanpa bukti kompleks) bahwa laju pertumbuhan |M(x)| = O(x^{1/2 + ε}) untuk setiap ε positif ekuivalen dengan Hipotesis Riemann.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan status terbukti (PNT: M(x) = o(x)) dari status terbuka (RH: M(x) = O(x^{1/2 + ε})).</p>
  <h4>Poin bahasan</h4><p>Fakta bahwa 1/ζ(s) = Σ μ(n)/n^s; batas M(x) = O(x^{1/2+ε}) memberi ekstensi analitik hingga Re(s) lebih dari 1/2 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Status: M(x) = o(x) [Terbukti, 1896]; M(x) = O(x^{1/2+ε}) [Ekuivalen RH, Terbuka].</p>
  <h4>Rumus &amp; prosedur</h4><p>Interpretasi heuristik acak: seperti jalan acak (random walk) dengan probabilitas ±1 sama besar, simpangan rata-rata setelah x langkah adalah seorde √x.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 100, √100 = 10 dan M(100) = 1. Pada x = 1.000, √1.000 ≈ 31,6 dan M(1.000) = 2. Nilai-nilai kecil inilah yang sempat menipu Mertens! Latihan: hitung nilai M(x)/√x untuk x = 25 dan x = 50, lalu bandingkan jaraknya terhadap batas konstanta 1.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teknis analitik kompleks dari 1/ζ(s) berada di luar lingkup buku ini (Buku 39 / Calculus).</p>
  <h4>Keterkaitan</h4><p>Memberi konteks mengapa fungsi Mertens menjadi salah satu objek paling penting di seluruh matematika.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan M(x) = o(x) (sudah terbukti) dengan M(x) = O(x^{1/2 + ε}) (belum terbukti).</p>
  </details>

  <details>
  <summary><h3>E. Runtuhnya konjektur Mertens (Odlyzko-te Riele, 1985)</h3></summary>
  <p><strong>Catatan:</strong> Menceritakan sejarah konjektur |M(x)| ≤ √x (Mertens, 1897) dan pembuktian penyangkalannya oleh Odlyzko & te Riele (1985).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa bukti ketidaksamaan pada x besar tanpa contoh eksplisit tetap sah menyangkal konjektur Mertens.</p>
  <h4>Poin bahasan</h4><p>Konjektur Mertens: |M(x)| kurang dari √x untuk semua x lebih dari 1; disangkal secara non-konstruktif pada 1985 bahwa lim sup M(x)/√x lebih dari 1,06 dan lim inf kurang dari −1,009 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai uji: r_M(x) = |M(x)| / √x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Meski tidak ada satu pun x terhitung secara langsung yang melanggar |M(x)| ≤ √x hingga 10^{16}, bukti LLL oleh Odlyzko–te Riele memastikan pelanggaran pasti terjadi di bawah sekitar 10^{3,21×10^{64}} (bahkan dipersempit menjadi e^{1,59×10^{40}}).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x ≤ 10.000, nilai |M(x)|/√x selalu nyaman di bawah 0,6, namun osilasi dari nol zeta Riemann akhirnya memaksa rasio ini menembus 1! Latihan: hitung |M(x)|/√x untuk x = 5, 10, 20, dan 30.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma reduksi basis kisi LLL.</p>
  <h4>Keterkaitan</h4><p>Melengkapi trio peringatan ilmiah bersama Skewes (Buku 04) dan Pólya (Bab 4E).</p>
  <h4>Kesalahan umum</h4><p>Menyangka konjektur Mertens masih terbuka atau sudah terbantah pada nilai x kecil (di bawah 10^{16}).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Bentuk Umum Inversi Möbius untuk Variabel Real</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas Teorema Inversi Möbius dari domain bilangan bulat pembagi d | n ke domain kontinu bilangan real positif x ≥ 1, menghasilkan rumus Σ_{n ≤ x} μ(n) F(x/n).</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti Inversi Möbius bentuk kedua (real)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika G(x) = Σ_{n ≤ x} F(x/n) untuk semua x ≥ 1, maka F(x) = Σ_{n ≤ x} μ(n) G(x/n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bentuk kedua Inversi Möbius dengan mengubah urutan penjumlahan atas mn ≤ x.</p>
  <h4>Poin bahasan</h4><p>Substitusi G(x/n) = Σ_{m ≤ x/n} F(x/(mn)); kelompokkan menurut k = mn ≤ x menghasilkan Σ_{k ≤ x} F(x/k) Σ_{n|k} μ(n) = F(x) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>G(x) = Σ_{1 ≤ n ≤ x} F(x/n) ⇔ F(x) = Σ_{1 ≤ n ≤ x} μ(n) G(x/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) Pastikan F(t) = 0 dan G(t) = 0 untuk t kurang dari 1; (2) Tukar penjumlahan ganda terhadap mn ≤ x menjadi k = mn dan n | k; (3) Pakai Σ_{n|k} μ(n) = ε(k).</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih F(x) = 1 untuk semua x ≥ 1; maka G(x) = ⌊x⌋. Bentuk kedua Inversi Möbius langsung menghasilkan identitas terkenal 1 = Σ_{n ≤ x} μ(n) ⌊x/n⌋! Cek x = 6: 6 − 3 − 2 − 1 + 1 = 1! Latihan: verifikasi arah konvers dengan mengambil F(x) = x.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan syarat kontinuitas atau diferensiabilitas atas F dan G; berlaku untuk semua fungsi bernilai kompleks di [1, ∞).</p>
  <h4>Keterkaitan</h4><p>Merupakan perluasan alami dari Bab 2A ke fungsi peubah real seperti π(x) dan ψ(x).</p>
  <h4>Kesalahan umum</h4><p>Lupa mensyaratkan domain x ≥ 1 (pada x ∈ (0, 1), penjumlahan kosong bernilai 0).</p>
  </details>

  <details>
  <summary><h3>B. Aplikasi pada identitas Chebyshev T(x) = Σ ψ(x/n)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Inversi Möbius bentuk kedua pada T(x) = ln(⌊x⌋!) = Σ_{n ≤ x} ψ(x/n) untuk mengekstrak ψ(x) langsung dari logaritma faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rumus eksak ψ(x) = Σ_{n ≤ x} μ(n) ln(⌊x/n⌋!).</p>
  <h4>Poin bahasan</h4><p>Substitusi F(x) = ψ(x) dan G(x) = T(x) = ln(⌊x⌋!) ke Bab 7A (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>ψ(x) = Σ_{1 ≤ n ≤ x} μ(n) ln(⌊x/n⌋!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus ini sekaligus menyatakan bahwa e^{ψ(x)} = kpk(1, ..., ⌊x⌋) = Π_{n ≤ x} (⌊x/n⌋!)^{μ(n)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji x = 6: ⌊6/1⌋! = 720, ⌊6/2⌋! = 6, ⌊6/3⌋! = 2, ⌊6/6⌋! = 1; maka e^{ψ(6)} = (720^1) / (6^1 · 2^1) · 1 = 720 / 12 = 60 = kpk(1, 2, 3, 4, 5, 6)! Latihan: hitung e^{ψ(10)} menggunakan rumus inversi ini dan verifikasi sama dengan 2.520.</p>
  <h4>Batas Cakupan</h4><p>Tidak efisien secara komputasi untuk x besar dibanding saringan Eratosthenes.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali identitas Chebyshev Buku 04 dengan Inversi Möbius Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil fungsi lantai ⌊x/n⌋ sebelum menghitung faktorial.</p>
  </details>

  <details>
  <summary><h3>C. Inversi Möbius bentuk jumlah terbalik Σ_{n ≤ x} f(n) g(⌊x/n⌋)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk umum dengan fungsi multiplikatif penuh α(n): G(x) = Σ_{n ≤ x} α(n) F(x/n) ⇔ F(x) = Σ_{n ≤ x} μ(n) α(n) G(x/n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan inversi berbobot α(n) untuk fungsi multiplikatif penuh seperti α(n) = n^k.</p>
  <h4>Poin bahasan</h4><p>Pembuktian menggunakan α(n) α(m) = α(mn) sehingga α(k) dapat ditarik ke luar penjumlahan dalam Σ_{n|k} μ(n) = ε(k) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>G(x) = Σ_{n ≤ x} α(n) F(x/n) ⇔ F(x) = Σ_{n ≤ x} μ(n) α(n) G(x/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α(n) = n: G(x) = Σ_{n ≤ x} n F(x/n) menghasilkan F(x) = Σ_{n ≤ x} μ(n) n G(x/n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih α(n) = 1/n dan F(x) = x: maka G(x) = Σ_{n ≤ x} (1/n)(x/n) = x Σ_{n ≤ x} 1/n². Kebalikannya memberi x = Σ_{n ≤ x} (μ(n)/n) G(x/n). Latihan: uji kasus α(n) = n, F(x) = 1 pada x = 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila α hanya multiplikatif biasa (tidak multiplikatif penuh).</p>
  <h4>Keterkaitan</h4><p>Merupakan analog real langsung dari invers Dirichlet f^{−1} = μ · f pada Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus ini pada α(n) = φ(n) yang tidak multiplikatif penuh.</p>
  </details>

  <details>
  <summary><h3>D. Batas jumlah parsial dari inversi fungsi jumlah 1/n</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memanfaatkan identitas Σ_{n ≤ x} (μ(n)/n) ⌊x/n⌋ untuk membatasi |Σ_{n ≤ x} μ(n)/n| ≤ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan pertidaksamaan klasik |Σ_{n ≤ x} μ(n)/n| ≤ 1 untuk semua x ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Substitusi x = ⌊x⌋ ke 1 = Σ_{n ≤ x} μ(n) ⌊x/n⌋; tulis ⌊x/n⌋ = x/n − {x/n} di mana 0 ≤ {x/n} kurang dari 1 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>|Σ_{1 ≤ n ≤ x} (μ(n) / n)| ≤ 1 untuk semua x ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari 1 = x Σ μ(n)/n − Σ μ(n){x/n}, pindahkan suku kedua: |x Σ μ(n)/n| ≤ 1 + Σ_{n=1}^{⌊x⌋} |μ(n)|{x/n} ≤ 1 + (x − 1) = x (karena untuk n = 1, {x/1} = 0 untuk x bulat!).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji x = 10: Σ_{n=1}^{10} μ(n)/n = 1 − 1/2 − 1/3 − 1/5 + 1/6 − 1/7 + 1/10 = 7/30 − 1/7 = 19/210 ≈ 0,0905 (jelas |0,0905| ≤ 1!). Latihan: verifikasi batas ini untuk x = 6 dan x = 12.</p>
  <h4>Batas Cakupan</h4><p>Konvergensi eksak Σ_{n=1}^∞ μ(n)/n = 0 setara dengan PNT dan di luar bukti elementer bab ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pemakaian cerdas 1 = Σ μ(n) ⌊x/n⌋ dari Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa {x/1} = 0 untuk x bulat saat mengikat Σ_{n=1}^x {x/n} ≤ x − 1.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan: Inversi aditif, perkalian, dan real</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pembanding tiga wujud Teorema Inversi Möbius (Bab 2A, Bab 2B, dan Bab 7A) beserta domain dan contoh utamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih bentuk Inversi Möbius yang tepat dalam satu kali lihat terhadap bentuk persamaan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Tiga wujud: aditif (F(n) = Σ_{d|n} f(d)), perkalian (F(n) = Π_{d|n} f(d)), dan real (G(x) = Σ_{n ≤ x} F(x/n)) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci seleksi: lihat apakah indeks berkisar pada pembagi d | n (bentuk 1–2) atau pada semua bilangan bulat n ≤ x (bentuk 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah operasi luar adalah penjumlahan (aditif/real) atau perkalian (multiplikatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan x^n − 1 = Π Φ_d(x) → bentuk perkalian; Σ φ(d) = n → bentuk aditif; Σ ψ(x/n) = ln(⌊x⌋!) → bentuk real. Latihan: tentukan bentuk inversi yang sesuai untuk membalik G(x) = Σ_{n ≤ x} τ(x/n).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Inversi Möbius umum pada himpunan terurut parsial (poset) Rota di bab ini (sekilas di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menutup blok utama Teorema Inversi Möbius sebelum beralih ke aplikasi kerapatan Bab 8–11.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan batas penjumlahan d | n dengan n ≤ x saat menulis rumus inversi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kerapatan Bilangan Bebas Kuadrat: 6/π²</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara elementer salah satu teorema paling terkenal di teori bilangan: proporsi bilangan bulat positif yang bebas kuadrat (|μ(n)| = 1) tepat menuju 1/ζ(2) = 6/π² ≈ 0,6079.</p>

  <details>
  <summary><h3>A. Menyatakan fungsi cacah bebas kuadrat Q(x) via μ(d)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksak Q(x) = Σ_{d ≤ √x} μ(d) ⌊x/d²⌋ dari identitas Bab 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung Q(x) secara eksak untuk x = 20, 50, dan 100 tanpa memeriksa semua bilangan satu per satu.</p>
  <h4>Poin bahasan</h4><p>Pertukaran urutan Σ_{n ≤ x} Σ_{d²|n} μ(d) = Σ_{d ≤ √x} μ(d) ⌊x/d²⌋ (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Q(x) = Σ_{n=1}^{⌊x⌋} μ²(n) = Σ_{d=1}^{⌊√x⌋} μ(d) ⌊x/d²⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hanya perlu mengecek d ≤ √x dan buang d yang memiliki μ(d) = 0 (seperti d = 4, 8, 9).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung Q(100) (√100 = 10; d aktif: 1, 2, 3, 5, 6, 7, 10): ⌊100/1⌋ − ⌊100/4⌋ − ⌊100/9⌋ − ⌊100/25⌋ + ⌊100/36⌋ − ⌊100/49⌋ + ⌊100/100⌋ = 100 − 25 − 11 − 4 + 2 − 2 + 1 = 61! Latihan: hitung Q(50) memakai rumus eksak ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pengantar deret Basel ζ(2) = π²/6.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung identitas Bab 1D ke perhitungan global.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda μ(7) = −1 (menganggap +1 karena prima ganjil) sehingga merusak hasil Q(100).</p>
  </details>

  <details>
  <summary><h3>B. Bukti asimtotik Q(x) = (6/π²) x + O(√x)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus asimtotik Q(x) = (6/π²) x + O(√x) dengan mengganti fungsi lantai ⌊x/d²⌋ oleh x/d² + O(1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan suku galat tepat O(√x) memakai batas ekor deret Σ_{d more than √x} 1/d² = O(1/√x).</p>
  <h4>Poin bahasan</h4><p>Langkah: Q(x) = x Σ_{d ≤ √x} μ(d)/d² + O(√x) = x Σ_{d=1}^∞ μ(d)/d² − x Σ_{d lebih dari √x} μ(d)/d² + O(√x) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{d=1}^∞ (μ(d) / d²) = 1 / ζ(2) = 6 / π² ≈ 0,607927.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suku ekor dibatasi |Σ_{d lebih dari √x} μ(d)/d²| ≤ Σ_{d lebih dari √x} 1/d² ≤ ∫_{√x − 1}^∞ dt/t² = O(1/√x); kalikan x menghasilkan O(√x)!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 100: nilai eksak Q(100) = 61 dibandingkan dengan (6/π²)·100 ≈ 60,79 (galat hanya 0,21 bilangan — sangat akurat!). Latihan: buktikan identitas produk Euler Σ μ(d)/d² = Π_p (1 − 1/p²) = 1/ζ(2).</p>
  <h4>Batas Cakupan</h4><p>Pengecilan suku galat di bawah O(√x) (tergantung RH) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan bukti elementer penuh pertama tentang kerapatan konstan non-trivial di Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan suku galat ekor −x Σ_{d lebih dari √x} μ(d)/d² saat memperluas penjumlahan hingga tak hingga.</p>
  </details>

  <details>
  <summary><h3>C. Perumuman ke bilangan bebas k-pangkat (k-free integers)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus Q(x) menjadi Q_k(x) untuk bilangan yang tidak habis dibagi p^k mana pun, dengan kerapatan 1/ζ(k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Q_k(x) = Σ_{d ≤ x^{1/k}} μ(d) ⌊x/d^k⌋ ~ x / ζ(k).</p>
  <h4>Poin bahasan</h4><p>Untuk k = 2 (bebas kuadrat): 6/π² ≈ 60,79%; untuk k = 3 (bebas kubus): 1/ζ(3) ≈ 83,19%; untuk k = 4: 90/π⁴ ≈ 92,39% (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_k(x) = x / ζ(k) + O(x^{1/k}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti d² dengan d^k di seluruh langkah Bab 8A–B; integral ekor menjadi ∫_{x^{1/k}}^∞ dt/t^k = O(x^{(1−k)/k}), sehingga x dikali ekor = O(x^{1/k}).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 3 dan x = 100 (⌊100^{1/3}⌋ = 4; d aktif: 1, 2, 3): Q_3(100) = 100 − ⌊100/8⌋ − ⌊100/27⌋ = 100 − 12 − 3 = 85 (bandingkan dengan 100/1,20206 ≈ 83,19!). Latihan: hitung Q_4(100) secara eksak dan bandingkan dengan 92,39.</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak ζ(3) (konstanta Apéry) diterima sebagai fakta numerik tanpa pembuktian irasionalitasnya.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan generalisasi instan dari metode Bab 8A–B.</p>
  <h4>Kesalahan umum</h4><p>Mengira suku galat Q_k(x) tetap O(√x) alih-alih O(x^{1/k}).</p>
  </details>

  <details>
  <summary><h3>D. Kerapatan pasangan bilangan bulat koprima: 6/π²</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa peluang dua bilangan bulat acak dalam [1, x] saling koprima juga tepat menuju 6/π² ≈ 0,6079.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Σ_{1 ≤ a, b ≤ x, fpb(a, b)=1} 1 = Σ_{d ≤ x} μ(d) ⌊x/d⌋² = (6/π²) x² + O(x ln x).</p>
  <h4>Poin bahasan</h4><p>Mengganti indikator fpb(a, b) = 1 oleh ε(fpb(a, b)) = Σ_{d | fpb(a, b)} μ(d) dan menukar urutan penjumlahan (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>C(x) = |{(a, b) ∈ [1, x]² : fpb(a, b) = 1}| = Σ_{d=1}^{⌊x⌋} μ(d) ⌊x/d⌋² = (6/π²) x² + O(x ln x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ⌊x/d⌋² = x²/d² + O(x/d); penjumlahan atas d dari 1 sampai x menghasilkan O(x ln x) dari suku harmonik Σ x/d!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 10 (100 pasangan): eksak C(10) = 1 + 2·Σ_{n=2}^{10} φ(n) = 1 + 2(1+2+2+4+2+6+4+6+4) = 1 + 62 = 63 pasangan (bandingkan dengan (6/π²)·100 ≈ 60,79!). Latihan: hitung C(12) memakai rumus Σ μ(d) ⌊12/d⌋².</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke peluang k bilangan saling koprima 1/ζ(k) diberikan sebagai soal latihan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali nilai rata-rata φ(n) (Buku 10) dengan fungsi Möbius (Buku 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang dua bilangan acak koprima adalah 1/2 atau lupa suku galat logaritmik O(x ln x).</p>
  </details>

  <details>
  <summary><h3>E. Kaitan nilai rata-rata φ(n) = (3/π²) n dengan C(x)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kembali rumus Σ_{n ≤ x} φ(n) = (3/π²) x² + O(x ln x) hanya dalam dua baris dari hasil pasangan koprima C(x) di Bab 8D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Σ_{n ≤ x} φ(n) = (C(x) + 1) / 2.</p>
  <h4>Poin bahasan</h4><p>Simetri pasangan koprima (a, b) dengan a ≠ b: tepat separuh pasangan memiliki a kurang dari b, yang dihitung persis oleh φ(b) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{n=1}^{⌊x⌋} φ(n) = (1 + C(x)) / 2 = (3/π²) x² + O(x ln x); nilai 3/π² ≈ 0,30396.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk b = 1..⌊x⌋, banyak a ≤ b dengan fpb(a, b) = 1 adalah φ(b); pasangan (a, b) = (1, 1) berada di diagonal dan terhitung sekali.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 10: Σ_{n=1}^{10} φ(n) = 1+1+2+2+4+2+6+4+6+4 = 32; cek (1 + C(10))/2 = (1 + 63)/2 = 32! Latihan: bandingkan Σ_{n=1}^{100} φ(n) terhadap taksiran (3/π²)·10.000 ≈ 3.039,6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah galat tajam Walfisz untuk Σ φ(n).</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara mulus Buku 10 (Euler φ) dengan metode penyaringan Möbius Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 untuk pasangan diagonal (1, 1) sehingga membagi C(x) dengan 2 menghasilkan pecahan setengah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Aritmetik Lanjutan: Jordan, Dedekind, dan Pillai</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas katalog fungsi aritmetik klasik melampaui φ, τ, σ ke tiga fungsi yang sering muncul di teori grup, bentuk modular, dan olimpiade: Jordan J_k(n), Dedekind ψ_D(n), dan Pillai P(n).</p>

  <details>
  <summary><h3>A. Fungsi totient Jordan J_k(n) dan inversi Möbius-nya</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan J_k(n) sebagai banyak k-tupel (a_1, ..., a_k) modulo n dengan fpb(a_1, ..., a_k, n) = 1 dan menurunkan rumusnya lewat Inversi Möbius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung J_k(n) dari faktorisasi prima dan menunjukkan J_1(n) = φ(n).</p>
  <h4>Poin bahasan</h4><p>Identitas Σ_{d|n} J_k(d) = n^k ⇒ J_k = Id_k * μ ⇒ J_k(n) = n^k Π_{p|n} (1 − 1/p^k) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>J_k(n) = Σ_{d|n} μ(d) (n/d)^k = n^k Π_{p|n} (1 − p^{−k}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Faktorkan n ke prima berbeda yang membagi n; (2) Kalikan n^k dengan (1 − 1/p^k) untuk setiap prima p | n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 2 dan n = 6 = 2·3: J_2(6) = 36(1 − 1/4)(1 − 1/9) = 36(3/4)(8/9) = 24! (Sama dengan |SL_2(Z/6Z)| / 6 = 144 / 6 = 24). Untuk k = 2, n = 4: J_2(4) = 16(3/4) = 12. Latihan: hitung J_2(12) dan J_3(6).</p>
  <h4>Batas Cakupan</h4><p>Keterkaitan mendalam J_2(n) dengan indeks subgrup kongruensi modular tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Generalisasi langsung bukti φ(n) pada Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Mengira J_k(n) = (φ(n))^k (salah: J_2(4) = 12 ≠ 2² = 4!).</p>
  </details>

  <details>
  <summary><h3>B. Fungsi psi Dedekind ψ_D(n) = n Π(1 + 1/p)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi Dedekind ψ_D(n) sebagai pasangan tanda '+' dari φ(n) dan membuktikan sifat multiplikatif serta konvolusi ψ_D = Id * |μ|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung ψ_D(n) dan membuktikan ψ_D(n) = n Σ_{d|n} μ²(d)/d.</p>
  <h4>Poin bahasan</h4><p>Definisi ψ_D(n) = n Π_{p|n} (1 + 1/p); bukti ψ_D = Id * |μ| dan perbandingan φ(n) ≤ n ≤ ψ_D(n) ≤ σ(n) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>ψ_D(n) = n Σ_{d|n} (|μ(d)| / d) = n Π_{p|n} (1 + 1/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan hubungan eksak dengan J_2 dan φ: J_2(n) = φ(n) · ψ_D(n) karena (1 − 1/p²)/(1 − 1/p) = (1 + 1/p)!</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 = 2²·3: ψ_D(12) = 12(1 + 1/2)(1 + 1/3) = 24. Cek: φ(12)·ψ_D(12) = 4·24 = 96 = 144(3/4)(8/9) = J_2(12)! Latihan: hitung ψ_D(30) dan bandingkan dengan σ(30).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas indeks subgrup kongruensi Γ_0(N) dalam bentuk modular.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan indikator bebas kuadrat |μ| (Bab 1D) dengan J_2 (Bab 9A).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan ψ_D(n) (Dedekind) dengan ψ(x) (Chebyshev dari Buku 04).</p>
  </details>

  <details>
  <summary><h3>C. Fungsi Pillai P(n) = Σ_{k=1}^n fpb(k, n) = (Id * φ)(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus cepat untuk jumlah fpb semua bilangan bulat 1..n terhadap n memakai konvolusi Dirichlet φ dan Id.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan dan menghitung P(n) = Σ_{d|n} d φ(n/d) untuk n ≤ 100.</p>
  <h4>Poin bahasan</h4><p>Kelompokkan indeks k ∈ [1, n] menurut nilai d = fpb(k, n): tepat φ(n/d) nilai k memiliki fpb(k, n) = d (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>P(n) = Σ_{k=1}^n fpb(k, n) = Σ_{d|n} d · φ(n/d) = (Id * φ)(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pangkat prima p^a: P(p^a) = p^a + a · p^{a−1}(p − 1) = p^{a−1}((a + 1)p − a).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 = 2²·3: P(4) = 2(3·2 − 2) = 8; P(3) = 1(2·3 − 1) = 5 ⇒ P(12) = 8·5 = 40! Cek langsung: 1+2+3+4+1+6+1+4+3+2+1+12 = 40! Latihan: hitung P(18) dan P(30) dengan rumus multiplikatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan Pillai ke dimensi lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Contoh paling elegan pemakaian sifat multiplikatif konvolusi Dirichlet Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa P(p^a) bukan φ(p^a) + p^a karena ada beberapa nilai k dengan fpb(k, p^a) = p^j (1 ≤ j ≤ a − 1).</p>
  </details>

  <details>
  <summary><h3>D. Fungsi eksponen Carmichael λ_C(n) versus φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara ringkas fungsi Carmichael λ_C(n) (eksponen grup (Z/nZ)^×) terhadap fungsi Euler φ(n) untuk menghindari kekeliruan notasi dengan λ(n) Liouville.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan notasi dan rumus λ(n) Liouville (Bab 4) dari λ_C(n) Carmichael (Buku 05).</p>
  <h4>Poin bahasan</h4><p>Rumus Carmichael: λ_C(2) = 1, λ_C(4) = 2, λ_C(2^k) = 2^{k−2} (k ≥ 3), λ_C(p^a) = φ(p^a) (p ganjil), dan λ_C(mn) = kpk(λ_C(m), λ_C(n)) saat fpb = 1 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu berlaku λ_C(n) | φ(n) dan λ_C(n) ≤ φ(n); sifat kpk ini membuat λ_C TIDAK multiplikatif!</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu konteks: bila pembahasan mengenai tanda (−1)^{Ω(n)} maka itu Liouville; bila mengenai a^m ≡ 1 (mod n) maka itu Carmichael.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 12 = 4·3: λ_C(12) = kpk(2, 2) = 2 (sedangkan φ(12) = 4). Pada n = 15 = 3·5: λ_C(15) = kpk(2, 4) = 4 (sedangkan φ(15) = 8). Latihan: hitung λ_C(24) dan bandingkan dengan φ(24).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi bilangan Carmichael dan uji Fermat–Euler sudah menjadi milik Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketajaman notasi antara Buku 05, Buku 10, dan Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan λ_C(mn) = λ_C(m) λ_C(n) (seharusnya kpk, bukan perkalian!).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan sifat multiplikatif 6 fungsi lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta pembanding J_k, ψ_D, P, μ, λ (Liouville), dan λ_C (Carmichael) pada nilai pangkat prima dan nilai n = 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi seluruh enam fungsi pada n = 12 dan memverifikasi relasi J_2 = φ · ψ_D.</p>
  <h4>Poin bahasan</h4><p>Evaluasi serentak pada n = 12 = 2²·3: J_2(12) = 96, ψ_D(12) = 24, P(12) = 40, μ(12) = 0, λ(12) = −1, λ_C(12) = 2 (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pembanding 4 kolom: Nama & Simbol, Sifat Multiplikatif, Nilai di p^a, Nilai di n = 12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan n = 12 sebagai batu uji cepat setiap kali meragukan definisi salah satu fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek pula pada n = 6 = 2·3: J_2(6) = 24, ψ_D(6) = 12, P(6) = 15, μ(6) = 1, λ(6) = 1, λ_C(6) = 2. Latihan: lengkapi baris yang sama untuk n = 18 = 2·3².</p>
  <h4>Batas Cakupan</h4><p>Tidak memperpanjang ke fungsi modular atau karakter Dirichlet.</p>
  <h4>Keterkaitan</h4><p>Menutup blok perluasan fungsi aritmetik sebelum memasuki jumlah Ramanujan (Bab 10) dan polinomial siklotomik (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menukar simbol ψ (Chebyshev), ψ_D (Dedekind), λ (Liouville), dan λ_C (Carmichael).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Jumlah Ramanujan c_q(n) dan Akar Satuan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji jumlah eksponensial bernilai bulat yang luar biasa dari Srinivasa Ramanujan (1918), yaitu c_q(n) = Σ e^{2πian/q}, dan membuktikan rumusnya menggunakan Inversi Möbius.</p>

  <details>
  <summary><h3>A. Definisi jumlah Ramanujan c_q(n) dan kasus n = 1</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan c_q(n) sebagai jumlah pangkat ke-n dari seluruh akar satuan primitif ke-q dan membuktikan c_q(1) = μ(q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung c_1(n), c_2(n), c_3(n), dan c_4(n) secara langsung dari akar satuan.</p>
  <h4>Poin bahasan</h4><p>Definisi c_q(n) = Σ_{1 ≤ a ≤ q, fpb(a, q)=1} e^{2πian/q}; fakta bahwa jumlah semua akar ke-q primitif adalah μ(q) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>c_q(n) = Σ_{fpb(a, q)=1} e^{2πian/q}; pada n = 1 berlaku c_q(1) = μ(q).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n sembarang, jumlah semua akar (primitif + tak primitif) η_q(n) = Σ_{k=1}^q e^{2πikn/q} bernilai q bila q | n dan 0 selainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi: c_1(n) = 1; c_2(n) = (−1)^n; c_4(n) = 2 cos(πn/2) (yaitu 2, 0, −2, 0 berulang). Khusus n = 1: c_1(1)=1, c_2(1)=−1, c_3(1)=−1, c_4(1)=0, c_6(1)=1 — persis μ(q)! Latihan: hitung c_6(n) untuk n = 1 sampai 6.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi Fourier fungsi aritmetik dalam deret Ramanujan hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kemunculan langsung μ(q) dalam jumlah akar satuan.</p>
  <h4>Kesalahan umum</h4><p>Mengira c_q(n) bernilai kompleks (faktanya c_q(n) selalu bilangan bulat!).</p>
  </details>

  <details>
  <summary><h3>B. Rumus Kluyver c_q(n) = Σ_{d | fpb(q, n)} μ(q/d) d</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus eksplisit Kluyver (1906) melalui Inversi Möbius atas hubungan η_q(n) = Σ_{d|q} c_d(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggunakan rumus Kluyver untuk membuktikan bahwa c_q(n) selalu bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan akar satuan menurut ordenya d | q memberi η_q(n) = Σ_{d|q} c_d(n); Inversi Möbius menghasilkan c_q(n) = Σ_{d|q} μ(q/d) η_d(n) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>c_q(n) = Σ_{d | fpb(q, n)} d · μ(q/d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena η_d(n) = d bila d | n dan 0 selainnya, penjumlahan otomatis terpotong ke d yang membagi sekaligus q dan n, yaitu d | fpb(q, n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q = 6, n = 4: fpb(6, 4) = 2 ⇒ d ∈ {1, 2} ⇒ c_6(4) = 1·μ(6) + 2·μ(3) = 1(1) + 2(−1) = −1! Untuk q = 6, n = 6: fpb = 6 ⇒ d ∈ {1,2,3,6} ⇒ 1−2−3+6 = 2 = φ(6)! Latihan: hitung c_{12}(4), c_{12}(6), dan c_{12}(12) memakai rumus Kluyver.</p>
  <h4>Batas Cakupan</h4><p>Bukti analitik menggunakan jumlah Gauss di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Merupakan aplikasi paling memukau dari Inversi Möbius aditif (Bab 2A) pada analisis kompleks dasar.</p>
  <h4>Kesalahan umum</h4><p>Salah menaruh argumen menjadi μ(d)·(q/d) alih-alih μ(q/d)·d.</p>
  </details>

  <details>
  <summary><h3>C. Rumus von Sterneck–Hölder dan sifat multiplikatif dalam q</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus tertutup Hölder yang menghubungkan c_q(n) langsung dengan μ dan φ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi c_q(n) dengan cepat untuk q besar memakai rumus von Sterneck.</p>
  <h4>Poin bahasan</h4><p>Untuk q tetap sebagai fungsi n tidak multiplikatif; sebaliknya untuk n tetap, c_q(n) multiplikatif dalam q (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>c_q(n) = μ(q / g) · φ(q) / φ(q / g) dengan g = fpb(q, n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung g = fpb(q, n) dan m = q / g; (2) Jika m tidak bebas kuadrat, hasil langsung 0; (3) Selainnya kalikan μ(m) dengan φ(q)/φ(m).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q = 12, n = 4: g = 4, m = 3 (bebas kuadrat) ⇒ c_{12}(4) = μ(3)·φ(12)/φ(3) = (−1)·4/2 = −2! Untuk q = 12, n = 2: g = 2, m = 6 ⇒ c_{12}(2) = μ(6)·4/2 = +2! Latihan: verifikasi kecocokan rumus Hölder dan Kluyver untuk q = 10, n = 5 dan q = 8, n = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian identitas Brauer–Rademacher penuh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan fungsi μ dan φ dalam satu rumus tertutup elegan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sifat multiplikatif c_q(mn) = c_q(m) c_q(n) (salah! multiplikatifnya terhadap q, bukan n).</p>
  </details>

  <details>
  <summary><h3>D. Sifat ortogonalitas jumlah Ramanujan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas hubungan ortogonalitas Σ_{k=1}^m c_{m_1}(k) c_{m_2}(k) = m φ(m) δ_{m_1, m_2}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memeriksa ortogonalitas c_2(k) dan c_3(k) pada periode m = kpk(2, 3) = 6.</p>
  <h4>Poin bahasan</h4><p>Sifat jumlah dalam satu periode penuh Σ_{n=1}^q c_q(n) = 0 untuk q ≥ 2; ortogonalitas pada kpk(m_1, m_2) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika m = kpk(m_1, m_2): (1/m) Σ_{k=1}^m c_{m_1}(k) c_{m_2}(k) = φ(m) bila m_1 = m_2, dan 0 bila m_1 ≠ m_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun nilai c_{m_1}(k) dan c_{m_2}(k) sepanjang k = 1..m, kalikan berpasangan, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_1 = 2, m_2 = 3 (m = 6): c_2 = (−1, 1, −1, 1, −1, 1) dan c_3 = (−1, −1, 2, −1, −1, 2). Hasil kali dalam: 1 − 1 − 2 − 1 + 1 + 2 = 0! Untuk m_1 = m_2 = 3: 1 + 1 + 4 + 1 + 1 + 4 = 12 = 6·φ(3)! Latihan: periksa ortogonalitas c_2(k) dan c_4(k) pada m = 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian teorema tiga prima Vinogradov yang menggunakan c_q(n).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran c_q(n) sebagai basis ortogonal alami untuk fungsi aritmetik periodik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas penjumlahan m_1 · m_2 alih-alih kpk(m_1, m_2) (keduanya hanya kebetulan sama bila koprima).</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi c_{p^k}(n) pada pangkat prima</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aturan tiga cabang sederhana untuk c_{p^k}(n) sebagai dasar pemrograman atau perhitungan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi c_{p^k}(n) tanpa menghitung φ atau μ secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Tiga cabang: 0 jika p^{k−1} ∤ n; −p^{k−1} jika p^{k−1} || n; φ(p^k) jika p^k | n (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>c_{p^k}(n) = φ(p^k) jika p^k | n; −p^{k−1} jika p^{k−1} || n; 0 selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bersama sifat multiplikatif dalam q untuk menghitung c_q(n) untuk sembarang q.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q = 8 = 2³: p^{k−1} = 4. Jadi c_8(n) = 4 bila 8 | n; −4 bila 4 || n; dan 0 bila n tidak habis dibagi 4! Latihan: tulis aturan tiga cabang untuk c_9(n) dan c_{25}(n).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk p prima dan k ≥ 1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan algoritma evaluasi praktis tercepat.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk k = 1, p^{k−1} = 1 selalu membagi n sehingga cabang 0 tidak pernah muncul pada c_p(n).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Polinomial Siklotomik Φ_n(x) dan Inversi Perkalian</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan Inversi Möbius bentuk perkalian (Bab 2B) pada pemfaktoran x^n − 1 menjadi polinomial siklotomik Φ_n(x) yang tak tereduksi atas bilangan bulat.</p>

  <details>
  <summary><h3>A. Definisi Φ_n(x) dan pemfaktoran x^n − 1 = Π_{d|n} Φ_d(x)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan Φ_n(x) sebagai polinomial monik berakar seluruh akar satuan primitif ke-n dan menurunkan rumus derajat deg(Φ_n) = φ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rumus Φ_n(x) = Π_{d|n} (x^{n/d} − 1)^{μ(d)} dari Inversi Möbius perkalian.</p>
  <h4>Poin bahasan</h4><p>Partisi akar x^n − 1 menurut orde perkaliannya d | n; derajat deg(Φ_n) = φ(n) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>x^n − 1 = Π_{d|n} Φ_d(x) ⇔ Φ_n(x) = Π_{d|n} (x^{n/d} − 1)^{μ(d)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung eksplisit: pisahkan pembilang (suku dengan μ(d) = +1) dan penyebut (suku dengan μ(d) = −1), lalu lakukan pembagian polinomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6: Φ_6(x) = (x^6 − 1)(x − 1) / ((x^3 − 1)(x^2 − 1)) = (x^3 + 1)/(x + 1) = x² − x + 1! Derajatnya 2 = φ(6). Latihan: hitung Φ_8(x), Φ_{10}(x), dan Φ_{12}(x) memakai rumus Inversi Möbius perkalian.</p>
  <h4>Batas Cakupan</h4><p>Bukti ketaktereduksian Φ_n(x) di atas Q (teorema Gauss–Eisenstein) hanya dirujuk sebagai fakta aljabar.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi paling spektakuler dari Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Salah membagi x^{n/d} − 1 dengan x^d − 1 saat μ(d) = −1.</p>
  </details>

  <details>
  <summary><h3>B. Rumus reduksi cepat: Φ_p, Φ_{2p}, dan Φ_{p^k}</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup langsung untuk polinomial siklotomik ketika n berbentuk prima, dua kali prima ganjil, atau pangkat prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan Φ_{11}(x), Φ_{14}(x), dan Φ_{27}(x) dalam satu detik tanpa pembagian panjang.</p>
  <h4>Poin bahasan</h4><p>Φ_p(x) = 1 + x + ... + x^{p−1}; Φ_{2p}(x) = Φ_p(−x) (p ganjil); Φ_{p^k}(x) = Φ_p(x^{p^{k−1}}) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima: Φ_{p^k}(x) = (x^{p^k} − 1)/(x^{p^{k−1}} − 1) = 1 + x^{p^{k−1}} + ... + x^{(p−1)p^{k−1}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan reduksi umum: jika n memiliki radikal bebas kuadrat q, maka Φ_n(x) = Φ_q(x^{n/q}).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Φ_{12}(x) memiliki radikal q = 6 sehingga Φ_{12}(x) = Φ_6(x^{12/6}) = Φ_6(x²) = x⁴ − x² + 1! Latihan: gunakan radikal untuk menulis Φ_{18}(x) dan Φ_{30}(x).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku mudah bagi n dengan maksimal dua faktor prima ganjil.</p>
  <h4>Keterkaitan</h4><p>Mempercepat perhitungan Bab 11A untuk n khusus.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Φ_{2n}(x) = Φ_n(−x) saat n sendiri genap (hanya berlaku untuk n GANJIL!).</p>
  </details>

  <details>
  <summary><h3>C. Kejutan koefisien Φ_{105}(x) dan koefisien −2 pertama</h3></summary>
  <p><strong>Catatan:</strong> Menggugah kewaspadaan induksi empiris dengan menceritakan fakta terkenal bahwa koefisien Φ_n(x) selalu berada di {−1, 0, 1} untuk seluruh n ≤ 104, lalu pecah menjadi −2 di n = 105.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa 105 = 3·5·7 adalah bilangan bulat pertama dengan koefisien polinomial siklotomik di luar {−1, 0, 1}.</p>
  <h4>Poin bahasan</h4><p>Karena n dengan ≤ 2 faktor prima ganjil selalu berkoefisien di {−1, 0, 1} (teorema Migotti, 1883), kandidat pertama yang bisa melanggar adalah 3·5·7 = 105 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Φ_{105}(x) (derajat φ(105) = 48), koefisien suku x^7 dan x^{41} bernilai tepat −2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup periksa suku berderajat rendah ≤ 7 dari ekspansi deret (1 − x^{105})(1 − x^3)(1 − x^5)(1 − x^7) / ((1 − x)(1 − x^{15})(1 − x^{21})(1 − x^{35}))!</p>
  <h4>Contoh &amp; latihan</h4><p>Hingga n = 104, semua koefisien Φ_n(x) tampak selalu −1, 0, atau 1; namun pada n = 105 muncul koefisien −2 (dan untuk n lebih besar bahkan tidak terbatas!). Latihan: buktikan koefisien x^0 = 1 untuk semua n ≥ 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan ke-49 suku dari Φ_{105}(x) secara lengkap di dalam brief.</p>
  <h4>Keterkaitan</h4><p>Melengkapi deretan peringatan empiris bersama Skewes, Pólya, dan Mertens.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa seluruh koefisien polinomial siklotomik selalu bernilai −1, 0, atau 1.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi Φ_n(1) dan keterkaitan dengan faktor prima khusus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan nilai khusus Φ_n(1) (bernilai p jika n = p^k, 1 jika n punya ≥ 2 faktor prima berbeda) menggunakan batas x → 1 pada rumus Inversi Möbius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung Φ_n(1) dan Φ_n(0) untuk sembarang n ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Limit x → 1 dari (x^d − 1)/(x − 1) = d; pada Φ_n(1) diperoleh Π_{d|n} d^{μ(n/d)} = e^{Λ(n)}! (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_n(1) = e^{Λ(n)} = p jika n = p^k (k ≥ 1), dan 1 jika n memiliki ≥ 2 faktor prima berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti 1 baris: ambil logaritma dari Φ_n(1) = Π_{d|n} d^{μ(n/d)} = Σ_{d|n} μ(n/d) ln d = (μ * ln)(n) = Λ(n) (Bab 5A)!</p>
  <h4>Contoh &amp; latihan</h4><p>Uji Φ_6(1) = 1 − 1 + 1 = 1 = e^0 (6 bukan pangkat prima). Uji Φ_8(1) = 1⁴ + 1 = 2 = e^{Λ(8)}! Uji Φ_9(1) = 1 + 1 + 1 = 3 = e^{Λ(9)}! Latihan: gunakan Φ_n(1) untuk membuktikan bahwa Σ_{d|n} μ(n/d) ln d = Λ(n).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi Φ_n(−1) dibahas sebagai latihan tambahan.</p>
  <h4>Keterkaitan</h4><p>Koneksi luar biasa tak terduga antara fungsi von Mangoldt Λ(n) (Bab 5A) dan polinomial siklotomik!</p>
  <h4>Kesalahan umum</h4><p>Mengira Φ_n(1) = p untuk setiap bilangan yang habis dibagi p.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan peran Φ_n(x) dalam bukti prima p ≡ 1 (mod n)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat bagaimana nilai Φ_n(a) dipakai untuk membuktikan keberadaan tak berhingga banyak prima dalam kelas residu p ≡ 1 (mod n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa pembagi prima q dari Φ_n(a) (dengan q ∤ n) wajib memenuhi ordo_q(a) = n sehingga q ≡ 1 (mod n).</p>
  <h4>Poin bahasan</h4><p>Sketsa bukti: q | Φ_n(a) ⇒ q | a^n − 1; jika q ∤ a^d − 1 untuk d kurang dari n, maka ordo_q(a) = n ⇒ n | q − 1 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika q | Φ_n(a) dan q ∤ n, maka q ≡ 1 (mod n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perluasan Euclid: jika himpunan prima ≡ 1 (mod n) berhingga {q_1, ..., q_k}, pilih a = n q_1 ... q_k dan ambil faktor prima dari Φ_n(a).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4, Φ_4(x) = x² + 1; setiap pembagi prima ganjil dari a² + 1 memenuhi p ≡ 1 (mod 4). Untuk n = 6, Φ_6(x) = x² − x + 1 menghasilkan prima ≡ 1 (mod 6). Latihan: uji nilai Φ_5(2) = 31 dan periksa 31 ≡ 1 (mod 5).</p>
  <h4>Batas Cakupan</h4><p>Teorema Dirichlet umum untuk a sembarang (tidak hanya a = 1 mod n) di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 04 (prima pada kelas residu) dan Buku 13 (ordo) dengan polinomial siklotomik.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecualikan kasus pembagi prima q | n (misalnya pada Φ_3(1) = 3 yang habis dibagi 3).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Inversi Möbius pada Himpunan Terurut Parsial (Poset)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas perspektif konseptual bahwa Inversi Möbius klasik (d | n) hanyalah satu contoh khusus dari teori umum Gian-Carlo Rota (1964) pada himpunan terurut parsial berhingga.</p>

  <details>
  <summary><h3>A. Mengapa d | n dapat digeneralisasi ke subset dan rantai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif analogi antara kisi pembagi (D_n, |) dan kisi himpunan bagian (2^S, ⊆) — yaitu Prinsip Inklusi–Eksklusi!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerjemahkan μ(d) = (−1)^r pada n bebas kuadrat menjadi (−1)^{|A|} pada inklusi–eksklusi.</p>
  <h4>Poin bahasan</h4><p>Isomorfisme antara kisi pembagi dari n = p_1 ... p_r (bebas kuadrat) dan kisi himpunan bagian dari {1, ..., r} (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada (2^S, ⊆): μ(A, B) = (−1)^{|B| − |A|} untuk A ⊆ B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta analogi: FPB ↔ irisan (∩); KPK ↔ gabungan (∪); 1 ↔ ∅; faktor prima p_i ↔ elemen tunggal {i}.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 30 = 2·3·5, pembaginya tepat berkorespondensi 1–1 dengan 2^3 = 8 subset dari {2, 3, 5}. Rumus inklusi–eksklusi |A| = Σ_{B ⊇ A} (−1)^{|B|−|A|} |B| adalah persis Inversi Möbius! Latihan: gambarkan korespondensi untuk n = 12 dan jelaskan mengapa n = 12 bukan aljabar Boolean.</p>
  <h4>Batas Cakupan</h4><p>Tidak masuk ke rincian pembuktian formal aljabar insidensi Rota untuk poset sembarang.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori bilangan dengan kombinatorika tingkat lanjut.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap bilangan n menghasilkan kisi pembagi yang isomorfis dengan himpunan kuasa (hanya bila n bebas kuadrat).</p>
  </details>

  <details>
  <summary><h3>B. Fungsi Möbius pada rantai linear (beda hingga)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pada rantai bilangan bulat (Z_+, ≤), fungsi Möbius menghasilkan operator selisih mundur (backward difference).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan f(n) = g(n) − g(n − 1) dari g(n) = Σ_{k=1}^n f(k) sebagai kasus poset Inversi Möbius.</p>
  <h4>Poin bahasan</h4><p>Pada poset (N, ≤): μ(k, n) = +1 jika k = n; −1 jika k = n − 1; dan 0 selainnya (analogi dari Σ_{k=1}^n f(k)) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>g(n) = Σ_{k ≤ n} f(k) ⇔ f(n) = g(n) − g(n − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa Σ_{k ≤ j ≤ n} μ(j, n) = μ(n, n) + μ(n−1, n) = 1 − 1 = 0 bila k kurang dari n, dan 1 bila k = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Inilah versi diskrit dari Teorema Dasar Kalkulus! Sama seperti d/dx ∫ f = f adalah inversi pada rantai kontinu, μ(n) adalah inversi pada kisi pembagi. Latihan: tuliskan matriks fungsi zeta dan matriks fungsi Möbius untuk poset rantai {1, 2, 3, 4}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topik kalkulus lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi pedagogis kuat tentang mengapa Inversi Möbius bekerja.</p>
  <h4>Kesalahan umum</h4><p>Mengira μ(x, y) pada rantai linear sama dengan μ(y/x) (salah: hanya pada kisi perkalian | berlaku μ(x, y) = μ(y/x)!).</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi menghitung kata aperiodik (kalung / Lyndon words)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan aplikasi nyata Inversi Möbius dalam kombinatorika dan ilmu komputer: menghitung banyaknya string biner primitif (tak periodik) panjang n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung jumlah string primitif panjang 6 di atas alfabet k huruf memakai rumus (1/n) Σ_{d|n} μ(n/d) k^d.</p>
  <h4>Poin bahasan</h4><p>Setiap string panjang n memiliki periode minimal unik d | n; jumlah semua string k^n = Σ_{d|n} P_k(d) sehingga Inversi Möbius memberi P_k(n) = Σ_{d|n} μ(n/d) k^d (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kata Lyndon (kalung aperiodik) panjang n atas k simbol: L_k(n) = (1/n) Σ_{d|n} μ(n/d) k^d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan sifat menakjubkan: L_k(n) selalu berupa bilangan bulat, sehingga n | Σ_{d|n} μ(n/d) k^d (perumuman Teorema Fermat Kecil!).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 2, n = 6: Σ_{d|6} μ(6/d) 2^d = 2^6 − 2^3 − 2^2 + 2^1 = 64 − 8 − 4 + 2 = 54 ⇒ L_2(6) = 54/6 = 9 kata Lyndon! Untuk n = p prima, diperoleh p | (k^p − k) yaitu tepat Teorema Fermat Kecil! Latihan: hitung L_2(4) dan L_3(6).</p>
  <h4>Batas Cakupan</h4><p>Teorema penghitungan Pólya penuh untuk grup simetri umum di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan dampak lintas disiplin Inversi Möbius pada kombinatorika kata.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil Σ μ(n/d) k^d dengan n saat menghitung kelas ekuivalensi rotasi (kalung) dibandingkan string berorientasi.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung polinomial monik tak tereduksi atas lapangan hingga F_q</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus terkenal Gauss untuk banyaknya polinomial monik tak tereduksi berderajat n atas lapangan hingga F_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung N_q(n) = (1/n) Σ_{d|n} μ(n/d) q^d untuk q = 2, n = 4 dan n = 6.</p>
  <h4>Poin bahasan</h4><p>Karena polinomial x^{q^n} − x adalah hasil kali seluruh polinomial monik tak tereduksi berderajat d | n, didapat q^n = Σ_{d|n} d · N_q(d) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>N_q(n) = (1/n) Σ_{d|n} μ(n/d) q^d (rumus identik secara formal dengan L_q(n) di Bab 12C!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Inversi Möbius aditif pada q^n = Σ_{d|n} d N_q(d), lalu bagi dengan n.</p>
  <h4>Contoh &amp; latihan</h4><p>Atas F_2 (q = 2): derajat 2 → (4−2)/2 = 1 (x²+x+1); derajat 3 → (8−2)/3 = 2; derajat 4 → (16−4)/4 = 3! Latihan: hitung banyaknya polinomial monik tak tereduksi derajat 5 atas F_2 dan derajat 2 atas F_3.</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh aljabar lapangan hingga F_{q^n} berada di cabang Aljabar dan Rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara anggun fungsi Möbius dengan teori koding dan kriptografi F_{2^n}.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa koefisien polinomial harus berupa bilangan bulat biasa alih-alih elemen lapangan hingga F_q.</p>
  </details>

  <details>
  <summary><h3>E. Matriks insidensi fungsi zeta dan Möbius</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan interpretasi aljabar linear bahwa tabel nilai ζ(d, n) = 1 (untuk d | n) adalah matriks segitiga atas yang inversnya adalah matriks μ(n/d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan matriks 4×4 pembagi untuk {1, 2, 3, 6} dan memverifikasi Z · M = I.</p>
  <h4>Poin bahasan</h4><p>Perkalian matriks segitiga atas (Z·M)_{i,j} = Σ_{i|k|j} μ(j/k) = δ_{i,j} adalah wujud matriks dari 1 * μ = ε (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_{d,n} = 1 jika d | n, 0 selainnya; M = Z^{−1} memiliki entri M_{d,n} = μ(n/d) jika d | n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun urutan indeks menaik (1, 2, 3, 6); setiap baris hanya memuat angka 1 pada kolom kelipatannya; inversnya memuat 1, −1, 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada indeks (1, 2, 3, 6), matriks Z memiliki baris pertama (1, 1, 1, 1); baris pertama matriks M adalah (μ(1), μ(2), μ(3), μ(6)) = (1, −1, −1, 1). Hasil kali baris-kolom pertama dengan kolom terakhir: 1·1 + 1·(−1) + 1·(−1) + 1·1 = 0! Latihan: verifikasi perkalian Z · M = I untuk indeks pembagi 12.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterbacaan matriks kecil, bukan perhitungan determinan Smith (det(fpb)).</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori bilangan dengan aljabar linear dasar.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan himpunan indeks tidak sesuai urutan linear perluasan dari relasi bagi (misalnya menempatkan 6 sebelum 3).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Deret Dirichlet dan Produk Euler (Pengantar)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar formal (tanpa analisis kompleks) tentang bagaimana fungsi aritmetik dikodekan sebagai deret Dirichlet F(s) = Σ f(n)/n^s agar konvolusi berubah menjadi perkalian biasa.</p>

  <details>
  <summary><h3>A. Pengkodean fungsi aritmetik ke dalam deret Dirichlet</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep deret pembangkit Dirichlet D_f(s) = Σ_{n=1}^∞ f(n)/n^s serta alasan D_{f * g}(s) = D_f(s) · D_g(s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengubah identitas konvolusi Dirichlet dari Bab 3E menjadi identitas fungsi zeta ζ(s).</p>
  <h4>Poin bahasan</h4><p>D_1(s) = ζ(s); D_μ(s) = 1/ζ(s); perkalian deret Dirichlet persis cocok dengan rumus (f * g)(n) = Σ_{ab=n} f(a)g(b) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>D_{f * g}(s) = D_f(s) · D_g(s); D_ε(s) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan langsung: dari 1 * μ = ε didapat ζ(s) · D_μ(s) = 1 ⇒ D_μ(s) = 1/ζ(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Deretan rumus langsung: D_τ(s) = ζ(s)²; D_{σ_k}(s) = ζ(s)ζ(s−k); D_φ(s) = ζ(s−1)/ζ(s); D_λ(s) = ζ(2s)/ζ(s); D_{|μ|}(s) = ζ(s)/ζ(2s). Latihan: tentukan deret Dirichlet untuk fungsi Dedekind ψ_D(n) dan fungsi Jordan J_k(n).</p>
  <h4>Batas Cakupan</h4><p>Daerah konvergensi mutlak dan kelanjutan analitik ke bidang kompleks diserahkan ke cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa ahli teori bilangan sangat menggemari konvolusi Dirichlet.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa perkalian biasa titik-demi-titik D_{f·g}(s) sama dengan D_f(s) · D_g(s).</p>
  </details>

  <details>
  <summary><h3>B. Produk Euler untuk fungsi multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara formal bagaimana fungsi multiplikatif memecah deret Dirichlet menjadi produk tak hingga atas bilangan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menulis produk Euler untuk ζ(s), 1/ζ(s), dan D_λ(s).</p>
  <h4>Poin bahasan</h4><p>Ekspansi Π_p (1 + f(p)p^{−s} + f(p²)p^{−2s} + ...) menggunakan keunikan faktorisasi prima; kasus multiplikatif penuh menjadi Π_p (1 − f(p)p^{−s})^{−1} (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>D_f(s) = Π_p (1 + f(p)/p^s + f(p²)/p^{2s} + ...).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fungsi multiplikatif penuh, deret geometri di dalam tiap faktor p runtuh menjadi 1 / (1 − f(p) p^{−s}).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk μ(n): karena μ(p) = −1 dan μ(p^k) = 0 (k ≥ 2), diperoleh 1/ζ(s) = Π_p (1 − p^{−s}). Untuk |μ(n)|: Π_p (1 + p^{−s}) = Π_p (1 − p^{−2s})/(1 − p^{−s}) = ζ(s)/ζ(2s)! Latihan: turunkan produk Euler untuk D_τ(s) = ζ(s)².</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan konvergensi seragam produk Euler pada garis Re(s) = 1.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal-usul faktor 6/π² = 1/ζ(2) pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bentuk (1 − f(p) p^{−s})^{−1} untuk fungsi yang hanya multiplikatif biasa seperti τ atau μ.</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan kembali hubungan fungsi Λ(n) dengan −ζ'(s)/ζ(s)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan identitas ikonik D_Λ(s) = −ζ'(s)/ζ(s) secara formal dari derivasi Dirichlet Bab 5B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menunjukkan hubungan langsung antara operator f'(n) = f(n) ln n dan turunan D'_f(s).</p>
  <h4>Poin bahasan</h4><p>Dari d/ds (n^{−s}) = −ln(n) n^{−s} diperoleh D'_f(s) = −D_{f'}(s); terapkan pada Λ * 1 = ln (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>−ζ'(s) / ζ(s) = Σ_{n=1}^∞ Λ(n) / n^s (untuk Re(s) lebih dari 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari Λ * 1 = ln = 1' didapat D_Λ(s) · ζ(s) = D_{1'}(s) = −ζ'(s), lalu bagi kedua ruas dengan ζ(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Inilah jembatan emas yang menghubungkan teori bilangan elementer dengan nol-nol fungsi zeta Riemann! Latihan: turunkan deret Dirichlet untuk μ(n) ln n dari identitas Bab 5B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formula eksplisit Riemann.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran konsep dari Bab 5B ke fungsi zeta.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif di depan ζ'(s)/ζ(s).</p>
  </details>

  <details>
  <summary><h3>D. Deret Lambert sebagai alat pembangkit alternatif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas deret Lambert Σ f(n) q^n/(1 − q^n) = Σ (f * 1)(n) q^n untuk beberapa fungsi klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Σ φ(n) q^n/(1 − q^n) = q/(1 − q)² secara formal.</p>
  <h4>Poin bahasan</h4><p>Ekspansi q^n/(1 − q^n) = Σ_{k=1}^∞ q^{kn} dan pengelompokan koefisien q^m menghasilkan Σ_{d|m} f(d) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{n=1}^∞ f(n) (q^n / (1 − q^n)) = Σ_{m=1}^∞ (f * 1)(m) q^m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih f = μ ⇒ hasil tepat q! Pilih f = φ ⇒ hasil q/(1 − q)²! Pilih f = λ ⇒ hasil Σ_{k=1}^∞ q^{k²}!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = μ: q/(1−q) − q²/(1−q²) − q³/(1−q³) − q⁵/(1−q⁵) + q⁶/(1−q⁶) − ... = q (semua suku berderajat ≥ 2 saling habis tepat!). Latihan: verifikasi koefisien q¹ sampai q⁶ untuk deret Lambert fungsi λ(n).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat modular fungsi theta Jacobi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan versi deret kuasa dari konvolusi Dirichlet f * 1.</p>
  <h4>Kesalahan umum</h4><p>Salah menaruh batas bawah m = 0 alih-alih m = 1 pada penjumlahan Σ (f * 1)(m) q^m.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi khusus nilai deret Dirichlet di s = 2 dan s = 3</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus Bab 13A pada s = 2 dan s = 3 untuk mengevaluasi jumlah tak hingga yang melibatkan τ, φ, μ, dan |μ|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung Σ μ(n)/n², Σ |μ(n)|/n², dan Σ τ(n)/n² dalam bentuk π.</p>
  <h4>Poin bahasan</h4><p>Dengan ζ(2) = π²/6 dan ζ(4) = π⁴/90: Σ τ(n)/n² = π⁴/36; Σ μ(n)/n² = 6/π²; Σ |μ(n)|/n² = 15/π² (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ |μ(n)| / n² = ζ(2) / ζ(4) = (π²/6) / (π⁴/90) = 15 / π² ≈ 1,5198.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup substitusi s = 2 ke identitas D_f(s) pada Bab 13A dan sederhanakan pecahan π.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung Σ λ(n)/n² = ζ(4)/ζ(2) = (π⁴/90)/(π²/6) = π²/15 ≈ 0,65797! Latihan: evaluasi Σ τ(n)/n³ dalam bentuk ζ(3) dan Σ σ(n)/n³ dalam bentuk π dan ζ(3).</p>
  <h4>Batas Cakupan</h4><p>Konvergensi absolut di s = 2 sudah terjamin; evaluasi di s = 1 untuk D_φ tidak konvergen.</p>
  <h4>Keterkaitan</h4><p>Memberi penutup kuantitatif yang memuaskan bagi bagian deret Dirichlet.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasukkan s = 1 ke dalam Σ σ(n)/n^s yang jelas divergen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Jumlah Rata-Rata Fungsi Aritmetik Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan metode penjumlahan ganda dan trik hiperbola dari Buku 11 untuk menemukan laju pertumbuhan rata-rata dari fungsi bebas kuadrat, Pillai, dan 2^{ω(n)}.</p>

  <details>
  <summary><h3>A. Nilai rata-rata fungsi 2^{ω(n)} = Σ |μ(d)|</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suku utama dari Σ_{n ≤ x} 2^{ω(n)} ~ (6/π²) x ln x memakai hubungan 2^ω = |μ| * 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Σ_{n ≤ x} 2^{ω(n)} = Σ_{d ≤ x} |μ(d)| ⌊x/d⌋ dan menafsirkan rasionya terhadap rata-rata τ(n).</p>
  <h4>Poin bahasan</h4><p>Bandingkan Σ τ(n) ~ x ln x dengan Σ 2^{ω(n)} ~ (6/π²) x ln x: rata-rata proporsi pembagi bebas kuadrat adalah tepat 6/π²! (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{n ≤ x} 2^{ω(n)} = (6/π²) x ln x + O(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Σ_{d ≤ x} |μ(d)| / d = (6/π²) ln x + O(1) yang berasal dari integrasi parsial atas Q(x) = (6/π²) x + O(√x) (Bab 8B).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 10: jumlah 2^{ω(n)} = 1+2+2+2+2+4+2+2+2+4 = 23 (dibanding D(10) = 27). Pada x = 100, rata-rata 2^{ω(n)} mulai mendekati 0,608 × rata-rata τ(n). Latihan: hitung jumlah 2^{ω(n)} untuk n = 1 sampai 15 dan bandingkan dengan D(15).</p>
  <h4>Batas Cakupan</h4><p>Suku konstanta orde O(x) tidak diturunkan penuh di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan identitas Bab 1E dan kerapatan Q(x) Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa Σ 2^{ω(n)} jauh lebih kecil dalam orde pertumbuhan dibanding Σ τ(n) (keduanya sama-sama seorde x ln x!).</p>
  </details>

  <details>
  <summary><h3>B. Nilai rata-rata fungsi Dedekind ψ_D(n)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan Σ_{n ≤ x} ψ_D(n) = (15 / (2π²)) x² + O(x ln x) dari konvolusi ψ_D = Id * |μ|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan konstanta rata-rata ψ_D(n)/n terhadap φ(n)/n (6/π²) dan σ(n)/n (π²/6).</p>
  <h4>Poin bahasan</h4><p>Dari ψ_D = Id * |μ| diperoleh Σ_{n ≤ x} ψ_D(n) = (1/2) x² Σ |μ(d)|/d² + O(x ln x) = (1/2)(15/π²) x² + O(x ln x) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata ψ_D(n)/n → ζ(2)/ζ(4) = 15/π² ≈ 1,5198 (berada di antara φ/n ≈ 0,6079 dan σ/n ≈ 1,6449!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan evaluasi Σ |μ(d)|/d² = 15/π² langsung dari Bab 13E.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan urutan rata-rata indah: φ(n)/n (0,608) kurang dari 1 kurang dari ψ_D(n)/n (1,520) kurang dari σ(n)/n (1,645)! Latihan: hitung rata-rata ψ_D(n)/n untuk n = 1..10.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan suku galat di bawah O(x ln x).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kepraktisan hasil Bab 13E untuk menghitung konstanta asimtotik.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konstanta rata-rata Σ ψ_D(n) (= 15/(2π²) x²) dengan rata-rata ψ_D(n)/n (= 15/π²).</p>
  </details>

  <details>
  <summary><h3>C. Orde rata-rata fungsi Pillai P(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa jumlah parsial P(n) = Σ_{k=1}^n fpb(k, n) tumbuh jauh melampaui n² yaitu seorde (3/π²) n² ln n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung suku utama Σ_{n ≤ x} P(n) = Σ_{d ≤ x} φ(d) · (1/2)⌊x/d⌋².</p>
  <h4>Poin bahasan</h4><p>Substitusi P = φ * Id ke rumus jumlah parsial menghasilkan (1/2) x² Σ_{d ≤ x} φ(d)/d² + O(x ln x); karena φ(d)/d² ~ 6/(π² d), jumlahnya ~ (3/π²) x² ln x (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{n ≤ x} P(n) = (3/π²) x² ln x + O(x²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci: Σ_{d ≤ x} φ(d)/d² = (6/π²) ln x + O(1), lalu kalikan dengan x²/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai rata-rata P(n)/n untuk n ≤ x adalah sekitar (6/π²) ln x ≈ 0,608 ln x — seorde dengan rata-rata 2^{ω(n)}! Latihan: hitung nilai rata-rata P(n)/n secara eksak untuk n = 1..10.</p>
  <h4>Batas Cakupan</h4><p>Hanya suku utama O(x² ln x) yang dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali fungsi Pillai Bab 9C dengan rata-rata φ(n) Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengira P(n) hanya tumbuh linier dalam n (faktanya rata-ratanya ≈ (6/π²) n ln n).</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan jumlah Σ_{d ≤ x} μ(d) ln(x/d)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat identitas klasik Σ_{n ≤ x} μ(n) ln(x/n) dan kaitannya dengan pembuktian PNT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi jumlah tersebut untuk x = 6 dan x = 10 secara eksak.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara M(x) dan jumlah terbobot logaritma: integrasi parsial mengubah Σ μ(n) ln(x/n) menjadi ∫_1^x M(t)/t dt (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{n ≤ x} μ(n) ln(x/n) = ∫_1^x (M(t) / t) dt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk evaluasi eksak x kecil: hitung Σ μ(n) ln x − Σ μ(n) ln n = M(x) ln x − ln(Π_{n ≤ x} n^{μ(n)}).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 6: μ = (1, −1, −1, 0, −1, 1) ⇒ Σ μ(n) ln(6/n) = ln(6) − ln(3) − ln(2) − ln(6/5) + ln(1) = −ln(6/5) = ln(5/6) ≈ −0,1823. Latihan: evaluasi jumlah untuk x = 10 dan bandingkan dengan M(10) ln 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak melanjutkan ke bukti integrasi Tauberian untuk ∫ M(t)/t dt.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran bobot logaritmik pada analisis lanjutan fungsi Mertens.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk n = x suku ln(x/x) = ln 1 = 0.</p>
  </details>

  <details>
  <summary><h3>E. Tabel sintesis laju pertumbuhan rata-rata 6 fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel ringkasan akhir laju pertumbuhan rata-rata bagi φ, τ, σ, 2^ω, ψ_D, dan P pada [1, x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan konstanta asimtotik dan orde magnitudo keenam fungsi tersebut dalam satu pandangan.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi konstanta: φ/n → 6/π²; ψ_D/n → 15/π²; σ/n → π²/6; τ → ln x; 2^ω → (6/π²) ln x; P/n → (6/π²) ln x (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua keluarga orde rata-rata: konstan (φ/n, ψ_D/n, σ/n) dan logaritmik (τ, 2^ω, P/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan berdasarkan skala: jika f ~ c·n maka Σ f ~ (c/2) x²; jika f ~ c·ln n maka Σ f ~ c x ln x.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi konsistensi urutan pada x = 100: φ/n (0,61) kurang dari ψ_D/n (1,52) kurang dari σ/n (1,64); dan 2^ω (2,80) ≈ P/n (2,80) kurang dari τ (4,61). Latihan: taksir jumlah parsial dari masing-masing keenam fungsi pada x = 1.000.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan hanya mencakup suku utama asimtotik.</p>
  <h4>Keterkaitan</h4><p>Mengonsolidasikan hasil Buku 10, Buku 11, dan Buku 12 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menukar konstanta jumlah parsial (dibagi 2) dengan konstanta nilai rata-rata rasio f(n)/n.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Identitas Lanjutan dan Metode Pembuktian Kreatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih kecerdikan aljabar dalam membuktikan identitas tidak langsung yang melibatkan μ, φ, τ, σ, dan jumlah pembagi dengan metode konvolusi dan penjumlahan ganda.</p>

  <details>
  <summary><h3>A. Membuktikan identitas Liouville (Σ_{d|n} τ(d))² = Σ_{d|n} τ(d)³</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas memukau bahwa kuadrat jumlah τ atas pembagi sama dengan jumlah kubus τ atas pembagi untuk setiap n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan (τ * 1)² = τ³ * 1 menggunakan sifat multiplikatif pada pangkat prima p^a.</p>
  <h4>Poin bahasan</h4><p>Pada p^a: Σ_{j=0}^a τ(p^j) = 1 + 2 + ... + (a+1) = (a+1)(a+2)/2; kuadratnya sama dengan 1³ + 2³ + ... + (a+1)³ = Σ_{j=0}^a τ(p^j)³ (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>∀ n ≥ 1: (Σ_{d|n} τ(d))² = Σ_{d|n} τ(d)³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena kedua ruas adalah fungsi multiplikatif, cukup buktikan kesamaan pada p^a lalu terapkan identitas terkenal jumlah kubus Nicomachus!</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12 (pembagi 1, 2, 3, 4, 6, 12; τ = 1, 2, 2, 3, 4, 6): jumlah τ = 18 ⇒ kuadrat = 324. Jumlah τ³ = 1+8+8+27+64+216 = 324 — cocok persis! Latihan: verifikasi identitas untuk n = 18 dan n = 30.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk fungsi σ(n) atau φ(n) (hanya khusus τ(n) karena nilainya berupa deret bilangan asli berurutan di p^a).</p>
  <h4>Keterkaitan</h4><p>Contoh terbaik pemanfaatan teorema multiplikatif (Bab 3C) untuk mereduksi bukti ke p^a.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan identitas ini langsung pada n umum tanpa mereduksinya ke pangkat prima p^a.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Σ_{d|n} μ(d) τ(d) = (−1)^{ω(n)}</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus tertutup sederhana untuk Σ_{d|n} μ(d) f(d) pada fungsi multiplikatif umum f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi Σ_{d|n} μ(d) f(d) = Π_{p|n} (1 − f(p)) dalam satu langkah.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap fungsi multiplikatif f, g(n) = Σ_{d|n} μ(d) f(d) multiplikatif dengan g(p^a) = 1 − f(p) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>f multiplikatif ⇒ Σ_{d|n} μ(d) f(d) = Π_{p|n} (1 − f(p)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kasus: f = τ (f(p)=2 ⇒ Π(1−2) = (−1)^{ω(n)}); f = σ (f(p)=p+1 ⇒ Π(−p)); f = φ (f(p)=p−1 ⇒ Π(2−p)).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12 (ω = 2): Σ μ(d) τ(d) = μ(1)τ(1) + μ(2)τ(2) + μ(3)τ(3) + μ(6)τ(6) = 1 − 2 − 2 + 4 = +1 = (−1)²! Uji f = σ: 1 − 3 − 4 + 12 = 6 = (−2)(−3)! Latihan: hitung Σ_{d|30} μ(d) φ(d) dan verifikasi sama dengan Π_{p|30} (2 − p) = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku saat f bersifat multiplikatif.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan teknik evaluasi super-cepat yang jauh lebih ringkas daripada menghitung satu per satu pembagi.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan Σ μ(d) f(d) dengan Σ μ(d) f(n/d) (keduanya memberikan hasil berbeda total!).</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan Σ_{d|n} μ²(d) / φ(d) = n / φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas pecahan terkenal ini yang kerap dipakai dalam metode tapis (sieve) Brun dan Selberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan Σ_{d|n} μ²(d)/φ(d) = n/φ(n) memakai sifat multiplikatif pada prima p.</p>
  <h4>Poin bahasan</h4><p>Pada p^a: 1 + 1/(p−1) = p/(p−1) = 1/(1 − 1/p); kalikan atas seluruh prima p | n menghasilkan n/φ(n) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>∀ n ≥ 1: Σ_{d|n} (μ²(d) / φ(d)) = n / φ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena μ²(p^k) = 0 untuk k ≥ 2, jumlah hanya memuat dua suku d = 1 dan d = p.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 6: d ∈ {1, 2, 3, 6} ⇒ 1/1 + 1/1 + 1/2 + 1/2 = 3; cek 6/φ(6) = 6/2 = 3! Uji n = 12: tetap 3 = 12/4! Latihan: buktikan pula identitas kembar Σ_{d|n} μ²(d)/d = ψ_D(n)/n.</p>
  <h4>Batas Cakupan</h4><p>Tidak melanjutkan ke batas atas tapis Selberg.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi nyata indikator bebas kuadrat μ²(d) pada fungsi φ.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa φ(2) = 1 dan φ(1) = 1 sehingga keliru menghitung suku d = 2.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung Σ_{d|n} φ(d) / d dan identitas σ-φ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas rasio antara Σ_{d|n} (φ(d)/d) dengan fungsi aritmetik dan mengevaluasinya pada n = 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung Σ_{d|n} φ(d)/d menggunakan faktorisasi prima kanonik.</p>
  <h4>Poin bahasan</h4><p>Pada p^a: Σ_{j=0}^a φ(p^j)/p^j = 1 + a(1 − 1/p) = (p + a(p − 1))/p (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_{d|n} (φ(d) / d) = Π_{p^a || n} (1 + a(1 − 1/p)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap prima p, φ(p^j)/p^j bernilai tetap (1 − 1/p) untuk seluruh j ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12 = 2²·3¹: (1 + 2(1/2)) · (1 + 1(2/3)) = 2 · (5/3) = 10/3! Cek langsung: φ(1)/1 + φ(2)/2 + φ(3)/3 + φ(4)/4 + φ(6)/6 + φ(12)/12 = 1 + 1/2 + 2/3 + 1/2 + 1/3 + 1/3 = 10/3! Latihan: evaluasi Σ_{d|30} φ(d)/d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rata-rata asimtotik jumlah ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi latihan fungsi multiplikatif pada pecahan pembagi.</p>
  <h4>Kesalahan umum</h4><p>Mengira φ(p^j)/p^j bergantung pada nilai j untuk j ≥ 1.</p>
  </details>

  <details>
  <summary><h3>E. Identitas Busche-Ramanujan untuk σ_k(mn)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bentuk khusus identitas Busche–Ramanujan untuk τ(mn) sebagai senjata pamungkas faktorisasi indeks perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi identitas τ(mn) = Σ_{d | fpb(m, n)} μ(d) τ(m/d) τ(n/d).</p>
  <h4>Poin bahasan</h4><p>Reduksi ke pangkat prima p^a, p^b (dengan a ≤ b): τ(p^a)τ(p^b) − τ(p^{a−1})τ(p^{b−1}) = (a+1)(b+1) − ab = a + b + 1 = τ(p^{a+b}) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>τ(mn) = Σ_{d | fpb(m, n)} μ(d) τ(m/d) τ(n/d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan keindahan pembuktiannya: seluruh kasus fpb(m, n) = 1 langsung kembali ke sifat multiplikatif biasa karena hanya ada d = 1!</p>
  <h4>Contoh &amp; latihan</h4><p>Uji m = 6, n = 4 (fpb = 2, d ∈ {1, 2}): τ(6)τ(4) − τ(3)τ(2) = 4·3 − 2·2 = 12 − 4 = 8 = τ(24)! Latihan: verifikasi identitas Busche–Ramanujan untuk m = 12, n = 18 (fpb = 6).</p>
  <h4>Batas Cakupan</h4><p>Perumuman penuh ke σ_k(mn) diberikan sebagai bacaan lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengubah kekurangan non-multiplikatif penuh τ(mn) menjadi identitas eksak yang melibatkan μ.</p>
  <h4>Kesalahan umum</h4><p>Lupa mensyaratkan d membagi fpb(m, n) dan mencoba menjumlahkan d | m.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Inversi Möbius pada Masalah Kongruensi & Sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara memakai fungsi Möbius untuk menghitung banyak elemen atau solusi pada sistem residu modulo n dengan kendala keterbagian tertentu.</p>

  <details>
  <summary><h3>A. Menghitung Σ_{fpb(k, n)=1} k dan momen lebih tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jumlah semua bilangan koprima terhadap n di [1, n] dan memperluasnya ke jumlah kuadrat Σ k² memakai Inversi Möbius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung Σ_{1 ≤ k ≤ n, fpb(k, n)=1} k² dengan rumus tertutup melibatkan n, φ(n), dan μ.</p>
  <h4>Poin bahasan</h4><p>Tulis S_r(n) = Σ_{fpb(k, n)=1} k^r = Σ_{d|n} μ(d) d^r Σ_{m=1}^{n/d} m^r (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk r = 1 (n ≥ 2): S_1(n) = (1/2) n φ(n). Untuk r = 2: S_2(n) = (1/3) n² φ(n) + (1/6) n Π_{p|n} (1 − p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan rumus Σ m² = M(M+1)(2M+1)/6 dengan M = n/d, lalu terapkan Σ μ(d) d^j = Π (1 − p^j).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 6 (koprima: 1, 5): S_1(6) = 6 = (1/2)·6·2; S_2(6) = 1² + 5² = 26. Cek rumus: (1/3)(36)(2) + (1/6)(6)(1−2)(1−3) = 24 + 2 = 26! Latihan: hitung S_2(10) dan S_2(12) secara langsung maupun memakai rumus.</p>
  <h4>Batas Cakupan</h4><p>Tidak melanjutkan ke polinomial Bernoulli derajat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 10 dengan teknik evaluasi Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus S_1(n) = nφ(n)/2 pada n = 1 (yang benar S_1(1) = 1, bukan 1/2!).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung akar primitif dan elemen berorde d modulo p</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat bagaimana Inversi Möbius memastikan banyaknya elemen berorde d dalam grup siklik berorde p − 1 tepat adalah φ(d) (jembatan ke Buku 13).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memahami mengapa Σ_{d|(p−1)} N(d) = p − 1 bersama N(d) ≤ φ(d) memaksa N(d) = φ(d).</p>
  <h4>Poin bahasan</h4><p>Teorema Lagrange & akar polinomial modulo p: jumlah elemen berorde membagi d adalah ≤ d; dengan Inversi Möbius didapat jumlah akar primitif modulo p adalah φ(p − 1) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>N(p − 1) = φ(p − 1) = Σ_{d|(p−1)} μ(d) (p − 1)/d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ini menjadi gerbang pembuka langsung menuju kajian penuh akar primitif dan teori indeks pada Buku 13.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 13 (p − 1 = 12): banyak akar primitif modulo 13 adalah φ(12) = 4 (yaitu 2, 6, 7, 11). Latihan: hitung banyak elemen berorde 1, 2, 3, 4, 6, 12 modulo 13 dan periksa jumlahnya 12.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap eksistensi akar primitif untuk modul p^k dan 2p^k milik Buku 13.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Buku 12 dengan buku berikutnya dalam Rumpun 03 (Buku 13).</p>
  <h4>Kesalahan umum</h4><p>Mengira banyak akar primitif modulo p adalah φ(p) alih-alih φ(p − 1).</p>
  </details>

  <details>
  <summary><h3>C. Inklusi-eksklusi bilangan koprima terhadap q di dalam selang [1, x]</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan fungsi Möbius untuk menaksir banyak bilangan bulat ≤ x yang koprima terhadap suatu bilangan q (termasuk rumus fungsi Legendre Φ(x, a)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan Φ(x, q) = Σ_{d|q} μ(d) ⌊x/d⌋ = (φ(q)/q) x + O(2^{ω(q)}).</p>
  <h4>Poin bahasan</h4><p>Substitusi indikator fpb(n, q) = 1 oleh Σ_{d|fpb(n, q)} μ(d) dan penukaran penjumlahan (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>|{n ≤ x : fpb(n, q) = 1}| = Σ_{d|q} μ(d) ⌊x/d⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti ⌊x/d⌋ = x/d + O(1); suku utama menjadi x Σ_{d|q} μ(d)/d = (φ(q)/q) x, dan suku galat paling besar Σ_{d|q} |μ(d)| = 2^{ω(q)}!</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung banyak bilangan ≤ 100 yang koprima terhadap 30 (= 2·3·5): φ(30)/30 · 100 = 80/3 ≈ 26,67. Eksak: 100−50−33−20+16+10+6−3 = 26 (galat −0,67, jauh di bawah 2³ = 8!). Latihan: hitung banyak bilangan ≤ 50 yang koprima terhadap 42.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan galat 2^{ω(q)} saat q memiliki banyak faktor prima (alasan perlu tapis Brun/Selberg).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan saringan Legendre (Buku 04) dengan identitas 2^{ω(q)} (Bab 1E).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan suku galat 2^{ω(q)} saat q = p_k# tumbuh besar.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung pasangan (a, b) mod n dengan fpb(a, b, n) = 1</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan fungsi totient Jordan J_2(n) untuk menghitung probabilitas acak bahwa sebuah vektor (a, b) ∈ (Z/nZ)² dapat diperluas menjadi baris matriks invertibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung rasio J_2(n)/n² untuk n = 6, 10, dan 12.</p>
  <h4>Poin bahasan</h4><p>Dari Bab 9A: peluang fpb(a, b, n) = 1 adalah J_2(n)/n² = Π_{p|n} (1 − 1/p²) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>P(fpb(a, b, n) = 1) = J_2(n) / n² = Π_{p|n} (1 − 1/p²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas saat n memuat makin banyak faktor prima kecil: nilai ini turun mendekati 1/ζ(2) = 6/π² ≈ 0,6079!</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6: (1 − 1/4)(1 − 1/9) = 2/3 ≈ 0,6667. Untuk n = 30: (2/3)(24/25) = 16/25 = 0,6400. Latihan: hitung peluang fpb(a, b, c, 30) = 1 memakai J_3(30).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas enumerasi orde GL_2(Z/nZ).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8D (peluang koprima di Z) dengan versi modularnya di Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluangnya sama dengan φ(n)/n.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tanda dan paritas dalam penyaringan Möbius</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan fungsi Möbius berfungsi sebagai penghapus duplikasi sempurna (eksak) dan kapan ia hanya memberi batas aproksimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan syarat berlakunya persamaan eksak Σ_{d|q} μ(d) ⌊x/d⌋.</p>
  <h4>Poin bahasan</h4><p>Persamaan selalu eksak untuk semua x dan q; hanya saat membuang fungsi lantai ⌊x/d⌋ muncul galat kumulatif paling besar 2^{ω(q)} (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pemotongan lantai: |E(x, q)| ≤ 2^{ω(q) − 1} (atau ≤ 2^{ω(q)} secara aman).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk q kecil (ω(q) ≤ 5), galat amat kecil; untuk q = primorial besar (ω(q) ~ √x), galat meledak melebihi suku utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk q = 2·3·5·7·11 = 2.310 (ω = 5), galat ≤ 32. Untuk q = 30# (10 prima pertama), 2^{10} = 1.024. Latihan: bandingkan suku utama (φ(q)/q)x dengan batas galat 2^{ω(q)} untuk x = 1.000, q = 210.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan bobot tapis Brun λ_d^+.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dengan kesadaran tajam atas batas metode Inklusi–Eksklusi Möbius.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku galat selalu O(1) tanpa memperhatikan banyaknya pembagi bebas kuadrat dari q.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Audit Kekeliruan Umum pada Möbius dan Konvolusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit lima sumber kesalahan klasik yang paling sering menjebak mahasiswa saat memanipulasi μ(n), konvolusi Dirichlet, dan Inversi Möbius.</p>

  <details>
  <summary><h3>A. Salah urutan argumen: μ(d) f(d) vs μ(d) f(n/d)</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis secara tajam perbedaan antara Σ μ(d) f(d) dan Σ μ(d) f(n/d) memakai contoh konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguji dengan cepat apakah rumus Inversi Möbius yang ditulisnya sudah benar urutannya.</p>
  <h4>Poin bahasan</h4><p>Pada n = 12, Σ μ(d) σ(n/d) = 12 (benar!), sedangkan Σ μ(d) σ(d) = 1 − 3 − 4 + 12 = 6 ≠ 12 (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Benar: (μ * F)(n) = Σ_{d|n} μ(d) F(n/d) = Σ_{d|n} μ(n/d) F(d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kilat pada n = p prima: rumus balik harus menghasilkan F(p) − F(1), bukan F(1) − F(p)!</p>
  <h4>Contoh &amp; latihan</h4><p>Bila f(n) = φ(n) dan F(n) = n: uji di p = 5 memberi F(5) − F(1) = 5 − 1 = 4 = φ(5). Bila salah menulis Σ μ(d) d, akan didapat 1 − 5 = −4 (langsung ketahuan salah!). Latihan: deteksi kesalahan pada tiga rumus balik yang disajikan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan galat aljabar dalam penulisan konvolusi.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan ketelitian Bab 2A dan Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil penjumlahan simetris sehingga menukar F(n/d) dengan F(d) tanpa menukar μ(d) dengan μ(n/d).</p>
  </details>

  <details>
  <summary><h3>B. Menganggap invers Dirichlet sama dengan kebalikan aljabar 1/f(n)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas invers Dirichlet f^{−1}(n) (sehingga f * f^{−1} = ε) dari invers titik-demi-titik 1/f(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menunjukkan contoh tandingan 1/1(n) = 1 ≠ μ(n).</p>
  <h4>Poin bahasan</h4><p>Invers fungsi konstan 1 di gelanggang Dirichlet adalah μ(n), bukan 1/1 = 1 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>f * f^{−1} = ε ≠ (f(n) · (1/f(n)) = 1(n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali melihat notasi f^{−1} di teori fungsi aritmetik, pastikan dari konteks apakah yang dimaksud invers Dirichlet atau invers komposisi fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 2: 1^{−1}(2) = μ(2) = −1, bukan 1. Pada n = 2: φ^{−1}(2) = 1 − 2 = −1, bukan 1/φ(2) = 1. Latihan: periksa apakah (1/τ) adalah invers Dirichlet dari τ pada n = 1, 2, 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas invers aljabar pada ruang fungsi umum.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tajam peringatan notasi dari Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menulis f^{−1}(n) = 1/f(n) saat membalik identitas konvolusi.</p>
  </details>

  <details>
  <summary><h3>C. Salah memakai f^{−1} = μ · f pada fungsi non-multiplikatif penuh</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan rumus pintas f^{−1} = μ · f gagal dan kapan wajib kembali ke rumus rekursif umum Bab 3B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguji kegagalan μ · f pada τ(n), σ(n), dan φ(n).</p>
  <h4>Poin bahasan</h4><p>Pada n = 4: (φ * (μ · φ))(4) = φ(4)μ(1)φ(1) + φ(2)μ(2)φ(2) + 0 = 2 − 1 = 1 ≠ 0! Jadi φ^{−1} ≠ μ · φ (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus f^{−1} = μ · f ⇔ f multiplikatif penuh (bukan sekadar multiplikatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menggunakan μ · f, uji syarat f(p²) = f(p)² pada p = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek p = 2: Id(4) = 4 = 2² (sah!); λ(4) = 1 = (−1)² (sah!); τ(4) = 3 ≠ 2² (gagal!); φ(4) = 2 ≠ 1² (gagal!); σ(4) = 7 ≠ 3² (gagal!). Latihan: hitung φ^{−1}(4) dan σ^{−1}(4) yang benar memakai rumus rekursif Bab 3B.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku di gelanggang Dirichlet standar.</p>
  <h4>Keterkaitan</h4><p>Melindungi pembaca dari penyalahgunaan pintasan Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap fungsi multiplikatif otomatis memiliki invers μ · f.</p>
  </details>

  <details>
  <summary><h3>D. Galat tanda pada μ(n) untuk n berfaktor prima genap/ganjil</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeriksaan cepat nilai μ(n) terutama pada bilangan bebas kuadrat dengan 3 atau 4 faktor prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengidentifikasi dengan tepat μ(30) = −1, μ(42) = −1, μ(210) = +1, μ(2.310) = −1.</p>
  <h4>Poin bahasan</h4><p>Kesalahan umum: menghitung faktor 2 sebagai 'pengecualian' atau lupa bahwa prima 1 tidak dihitung sebagai faktor prima (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>μ(p_1 p_2 ... p_r) = (−1)^r; r genap → +1; r ganjil → −1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa dua hal: (1) adakah faktor prima yang muncul dua kali? (bila ya → 0); (2) hitung jumlah prima berbeda r dengan jari atau tabel, jangan menebak.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek beruntun: μ(6) = +1 (2·3), μ(30) = −1 (2·3·5), μ(210) = +1 (2·3·5·7), μ(2.310) = −1 (2·3·5·7·11). Latihan: evaluasi μ(105), μ(110), μ(114), dan μ(126).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma komputasional μ(n) tanpa faktorisasi penuh.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tanda berantai pada seluruh bab inversi dan Q(x).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan μ(1) = −1 atau menghitung μ(2) = +1.</p>
  </details>

  <details>
  <summary><h3>E. Mengabaikan batas status konjektur pada M(x) dan L(x)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist status ilmiah agar pembaca membedakan tegas antara teorema terbukti (6/π², PNT) dan konjektur terbuka/terbantah (RH, Pólya, Mertens).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengklasifikasikan 6 klaim analitik seputar μ(n) dan λ(n) dengan benar.</p>
  <h4>Poin bahasan</h4><p>Terbukti benar: Q(x) ~ 6x/π², M(x) = o(x). Terbukti salah: Konjektur Pólya (1980), Konjektur Mertens (1985). Terbuka: RH (M(x) = O(x^{1/2+ε})) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel status tiga kategori: [Terbukti Benar], [Terbukti Salah], [Terbuka].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum mengutip pernyataan batas atas |M(x)| atau tanda L(x), pastikan statusnya dari ketiga kategori tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengutip '|M(x)| kurang dari √x untuk semua x' sebagai teorema adalah SALAH (telah dibantah Odlyzko–te Riele 1985). Latihan: beri label status pada 6 pernyataan terkait μ, λ, dan ζ(s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian teknis bukti sangkalan Haselgrove atau Odlyzko–te Riele.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian audit konsistensi epistemologis di seluruh Bidang 01 Matematika.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konjektur yang belum ditemukan contoh tandingannya di komputer dengan teorema yang telah terbukti.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Integratif dan Jembatan ke Buku 13</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alat Buku 12—μ, λ, Λ, konvolusi Dirichlet, Inversi Möbius tiga bentuk, kerapatan bebas kuadrat, Ramanujan, dan siklotomik—ke dalam 6 studi kasus akhir.</p>

  <details>
  <summary><h3>A. Audit menyeluruh n = 30 dan n = 42 atas 8 fungsi aritmetik</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan verifikasi serentak nilai τ, σ, φ, μ, λ, ω, Ω, Λ, ψ_D, dan P pada dua bilangan bebas kuadrat tiga faktor prima (30 dan 42).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyusun satu tabel terverifikasi penuh untuk seluruh fungsi inti Buku 10–12.</p>
  <h4>Poin bahasan</h4><p>n = 30 = 2·3·5; n = 42 = 2·3·7; cek silang seluruh identitas konvolusi dasar pada kedua bilangan (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar fungsi: τ, σ, φ, μ, λ, ω, Ω, Λ, ψ_D, P.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap nilai memakai rumus faktorisasi, lalu uji 4 identitas: σ = φ * τ, 2^ω = |μ| * 1, J_2 = φ · ψ_D, dan Σ μ(d) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 30: τ=8, σ=72, φ=8, μ=−1, λ=−1, ω=3, Ω=3, Λ=0, ψ_D=72, P=135. Perhatikan karena 30 bebas kuadrat, ψ_D(30) = σ(30) = 72 dan μ(30) = λ(30) = −1! Latihan: lengkapi baris yang sama untuk n = 42 dan n = 60.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konsistensi lintas fungsi tanpa pengulangan definisi panjang.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara nyata seluruh Rumpun 03 sejauh ini (Buku 10, 11, dan 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ψ_D(n) = σ(n) berlaku untuk semua n (hanya berlaku bila n bebas kuadrat; pada n = 12, ψ_D(12) = 24 ≠ 28 = σ(12)).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung dan memverifikasi tabel Q(x), M(x), dan L(x) hingga x = 30</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan perhitungan fungsi cacah bebas kuadrat Q(x), Mertens M(x), dan Liouville L(x) dalam satu lembar audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi keterkaitan Q(x) ~ 6x/π² serta perbedaan tanda M(x) dan L(x) pada x = 1..30.</p>
  <h4>Poin bahasan</h4><p>Pada x = 30: Q(30) = 19 (bandingkan dengan (6/π²)·30 ≈ 18,24), M(30) = −3 (rasio |M|/√30 ≈ 0,548), L(30) = −4 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Kaitan: Q(x) = Σ μ²(n); M(x) = Σ μ(n); L(x) = Σ λ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan Q(30) = 19 dengan rumus Bab 8A: 30 − ⌊30/4⌋ − ⌊30/9⌋ − ⌊30/25⌋ = 30 − 7 − 3 − 1 = 19 (tepat!).</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih Q(30) − 18,24 hanya 0,76! Sementara Q_+(30) = 8 dan Q_−(30) = 11 sehingga M(30) = 8 − 11 = −3. Latihan: perluas verifikasi ke x = 50 memakai rumus Q(50) dan identitas rekursif M(50).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan manual dibatasi hingga x = 50.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 4E, Bab 6A–B, dan Bab 8A–B dalam satu contoh.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa angka 1 termasuk bebas kuadrat dan memiliki μ(1) = λ(1) = +1.</p>
  </details>

  <details>
  <summary><h3>C. Uji lengkap tiga identitas Ramanujan dan siklotomik pada n = 12</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan perhitungan simultan Φ_{12}(x), c_{12}(k), dan pemeriksaan akar satuan primitif ke-12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi bahwa jumlah pangkat ke-k akar-akar dari Φ_{12}(x) = x⁴ − x² + 1 tepat sama dengan c_{12}(k).</p>
  <h4>Poin bahasan</h4><p>Akar dari x⁴ − x² + 1 = 0 adalah ζ_{12}, ζ_{12}^5, ζ_{12}^7, ζ_{12}^{11}; hubungan Newton jumlah pangkat akar polinomial = c_{12}(k) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_{12}(x) = x⁴ − x² + 1; c_{12}(k) = Σ_{d | fpb(12, k)} d μ(12/d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Kluyver untuk mengevaluasi c_{12}(1..12) lalu cocokkan dengan koefisien polinomial Φ_{12}(x) (misalnya c_{12}(1) = −(koef x³) = 0!).</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai c_{12}(k) untuk k = 1..6: 0, 2, 0, −2, 0, −4; untuk k = 12: φ(12) = 4! Perhatikan pangkat ζ_{12}^k untuk k = 1..4 sesuai identitas Newton atas x⁴ − x² + 1! Latihan: ulangi pemeriksaan yang sama untuk n = 10 (Φ_{10}(x) = x⁴ − x³ + x² − x + 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak melanjutkan ke teori Galois ekstensi siklotomik Q(ζ_{12}).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 10 dan Bab 11 dalam satu contoh yang jernih.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa pangkat ke-1 akar Φ_{12}(x) berjumlah −1 (koefisien x³ adalah 0, tepat cocok μ(12) = 0!).</p>
  </details>

  <details>
  <summary><h3>D. Proyek aljabar: membuktikan 3 identitas baru dari kamus Bab 3E</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemandirian deduktif dengan menurunkan tiga identitas baru yang belum ditulis langsung menggunakan asosiatifitas dan inversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rumus invers Dirichlet dari σ, τ, dan ψ_D dalam kurang dari 5 baris per identitas.</p>
  <h4>Poin bahasan</h4><p>Tiga target penurunan: (1) σ^{−1} = μ * (μ · Id); (2) ψ_D = Id * |μ| sehingga ψ_D = J_2 / φ; (3) μ * σ = Id dan μ * τ = 1 (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan aturan (f * g)^{−1} = f^{−1} * g^{−1} dan Id_k^{−1} = μ · Id_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu hasil penurunan pada n = 1, 2, 4, 6 untuk memastikan tidak ada kesalahan tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk σ = Id * 1: σ^{−1} = (μ · Id) * μ. Uji n = 6 (pembagi 1, 2, 3, 6): σ^{−1}(6) = μ(1)·6·μ(1) + μ(2)·3·μ(2) + μ(3)·2·μ(3) + μ(6)·1·μ(6) = 6 + 3 + 2 + 1 = 12 = (−3)(−4) = σ^{−1}(2)σ^{−1}(3)! Latihan: hitung σ^{−1}(p^a) untuk semua a ≥ 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya menuntut verifikasi aljabar elementer.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan penuh atas Bab 3B–3E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kesalahan tanda pada μ(6) = +1 saat menguji identitas konvolusi di n = 6.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus kombinatorika: kata biner dan lapangan F_2</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tabel lengkap L_2(n) (kata Lyndon) dan N_2(n) (polinomial tak tereduksi atas F_2) untuk n = 1 sampai 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa jumlah seluruh polinomial tak tereduksi monik berderajat ≤ 4 atas F_2 mempartisi tepat ruang berderajat 12 atau 4.</p>
  <h4>Poin bahasan</h4><p>L_2(1..8) = 2, 1, 2, 3, 6, 9, 18, 30; pengecekan identitas Σ_{d|n} d N_2(d) = 2^n untuk n = 8 (2 + 2 + 12 + 240 = 256!) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>N_2(n) = (1/n) Σ_{d|n} μ(n/d) 2^d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi untuk n = 8: d ∈ {1, 2, 4, 8} ⇒ μ(8)=0, μ(4)=0, μ(2)=−1, μ(1)=1 ⇒ (2^8 − 2^4)/8 = (256 − 16)/8 = 240/8 = 30.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek penjumlahan kembali: 1·N_2(1) + 2·N_2(2) + 4·N_2(4) + 8·N_2(8) = 2 + 2 + 12 + 240 = 256 = 2^8! Latihan: hitung N_3(4) dan cek Σ_{d|4} d N_3(d) = 81.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi eksplisit polinomial primitif atas F_2.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keidentikan struktural Bab 12C dan Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa μ(8) dan μ(4) menyumbang pada perhitungan N_2(8).</p>
  </details>

  <details>
  <summary><h3>F. Sintesis Buku 12 dan jembatan menuju Akar Primitif (Buku 13)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh jalur konseptual Buku 12 dan memetakan transisinya menuju Buku 13 (Akar Primitif, Ordo Bilangan, dan Teori Indeks) dalam Rumpun 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merangkum 18 bab Buku 12 dan menjelaskan peran μ(n) dalam membuka kajian akar primitif.</p>
  <h4>Poin bahasan</h4><p>Peta penuh: μ & |μ| (Bab 1) → Inversi Möbius (Bab 2) → Gelanggang Dirichlet (Bab 3) → λ, ω, Ω, Λ (Bab 4–5) → Mertens & Inversi Real (Bab 6–7) → Kerapatan 6/π² (Bab 8) → Fungsi Lanjutan, Ramanujan & Siklotomik (Bab 9–11) → Poset, Deret Dirichlet & Rata-rata (Bab 12–14) → Identitas, Aplikasi & Audit (Bab 15–18) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi: Buku 13 mendalami ordo modulo n, eksistensi akar primitif (p, 2p, p^k, 2p^k), dan logaritma diskrit (teori indeks); masalah terbuka RH dan M(x) → Buku 39.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa akhir: mampu membuktikan Inversi Möbius aditif/perkalian/real, menghitung invers Dirichlet, membuktikan Q(x) ~ 6x/π², dan mengevaluasi jumlah Ramanujan serta Φ_n(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek akhir: pilih satu bilangan komposit N berjumlah 3 faktor prima berbeda (mis. 66, 70, 78, atau 105); susun lembar referensi 1 halaman berisi (a) tabel fungsi μ, λ, τ, σ, φ, ψ_D, P, (b) rumus Φ_N(x) atau c_N(k) untuk k | N, dan (c) verifikasi 3 identitas konvolusi Dirichlet. Latihan: tuliskan satu pertanyaan tentang ordo bilangan modulo p yang akan dijawab di Buku 13.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi praktis algoritma logaritma diskrit di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 12 dan menyambungkan estafet Rumpun 03 menuju Buku 13 (Akar Primitif, Ordo Bilangan, dan Teori Indeks).</p>
  <h4>Kesalahan umum</h4><p>Menganggap Inversi Möbius sebagai rumus hafalan terpisah dari struktur grup abelian konvolusi Dirichlet.</p>
  </details>

</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
<li>Apostol, T. M. (1976). <em>Introduction to Analytic Number Theory</em>. Undergraduate Texts in Mathematics. Springer-Verlag New York. ISBN 978-0-387-90163-3.</li>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). McGraw-Hill. ISBN 978-0-07-338314-9.</li>
<li>Hardy, G. H. &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (6th ed., ed. D. R. Heath-Brown, J. H. Silverman, &amp; A. Wiles). Oxford University Press. ISBN 978-0-19-921986-5.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Pearson / Addison-Wesley. ISBN 978-1-292-05514-5.</li>
</ul>
