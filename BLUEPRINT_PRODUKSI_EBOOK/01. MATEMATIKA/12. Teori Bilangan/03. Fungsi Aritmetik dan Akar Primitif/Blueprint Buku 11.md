<h1>Pembagi dan Jumlah Pembagi: Bilangan Sempurna hingga Mersenne</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> fungsi pembagi τ(n) dan jumlah pembagi σ(n), bilangan sempurna genap dan ganjil, bilangan persahabatan, bilangan ramah (sociable), barisan aliquot, bilangan sangat komposit, serta bilangan Mersenne dan Fermat beserta keterkaitan faktorisasinya; fungsi Euler φ(n) menjadi milik Buku 10, inversi Möbius dan identitas deret Dirichlet menjadi milik Buku 12, konjektur terbuka (keberadaan bilangan sempurna ganjil, ketakterhinggaan prima Mersenne, dan konjektur Catalan-Dickson) menjadi milik Buku 39, serta algoritma faktorisasi bilangan besar komputasional menjadi milik cabang Ilmu Komputer.</p>

<p><strong>Identitas Kurikulum:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 03. Fungsi Aritmetik dan Akar Primitif | Berkas Blueprint Buku 11.md | Tingkat Pembaca: Mahasiswa S1 Matematika, Informatika, dan pembina olimpiade matematika | Prasyarat: Keterbagian dan Teorema Dasar Aritmatika (Buku 01–02), algoritma Euclid (Buku 03), kongruensi dan Teorema Fermat Kecil (Buku 09), serta fungsi Euler φ dan sifat multiplikatif (Buku 10).</p>

<p><strong>Konvensi Notasi:</strong> τ(n) = d(n) = σ_0(n) adalah banyak pembagi positif n; σ(n) = σ_1(n) = Σ_{d|n} d adalah jumlah seluruh pembagi positif n; s(n) = σ(n) − n adalah jumlah pembagi sejati; I(n) = σ(n)/n adalah indeks kelimpahan; M_p = 2^p − 1 adalah bilangan Mersenne; dan F_k = 2^{2^k} + 1 adalah bilangan Fermat.</p>

<details>
<summary><h2>Bab 1: Fungsi Banyak Pembagi τ(n) dan Faktorisasi Prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun konsep fungsi banyak pembagi τ(n) (dikenal juga sebagai d(n) atau σ_0(n)) langsung dari Teorema Dasar Aritmatika dan mengkaji sifat dasar paritas serta perkaliannya.</p>

  <details>
  <summary><h3>A. Definisi τ(n) dan hubungan langsung dengan faktorisasi kanonik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksak τ(n) = Π(a_i + 1) dari prinsip perkalian kombinatorika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung τ(n) untuk sembarang bilangan bulat positif n dari faktorisasi primanya tanpa mendaftar seluruh pembagi.</p>
  <h4>Poin bahasan</h4><p>Pembagi positif d | n berbentuk Π p_i^{b_i} dengan 0 ≤ b_i ≤ a_i; banyak pilihan b_i untuk tiap faktor prima adalah a_i + 1 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>τ(n) = d(n) = σ_0(n) = Σ_{d|n} 1; untuk n = Π_{i=1}^r p_i^{a_i}, berlaku τ(n) = Π_{i=1}^r (a_i + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Faktorkan n secara kanonik; (2) Tambah 1 pada setiap eksponen a_i; (3) Kalikan seluruh nilai (a_i + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 360 = 2³ · 3² · 5¹, diperoleh τ(360) = (3+1)(2+1)(1+1) = 4·3·2 = 24. Untuk n = 12 = 2² · 3¹, τ(12) = 6 (pembagi: 1, 2, 3, 4, 6, 12). Latihan: hitung τ(720) dan τ(2.310).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian keunikan faktorisasi prima dari Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Teorema Dasar Aritmatika (Buku 02) sebagai fondasi Bab 2–18.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan eksponen a_i secara langsung tanpa menambahkan 1 untuk pilihan pangkat nol.</p>
  </details>

  <details>
  <summary><h3>B. Karakterisasi paritas: τ(n) ganjil jika dan hanya jika n kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat klasik bahwa pemasangan pembagi (d, n/d) membuat τ(n) genap kecuali saat ada pasangan kembar d = √n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan paritas τ(n) secara instan dan menerapkannya pada soal teka-teki saklar lampu.</p>
  <h4>Poin bahasan</h4><p>Involusi d → n/d pada himpunan pembagi positif; titik tetap d = n/d hanya muncul bila n = d² (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>τ(n) ≡ 1 (mod 2) ⇔ n = k² untuk suatu k ∈ Z_+; ekuivalen dengan setiap eksponen a_i bernilai genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari Π(a_i + 1): hasil kali bernilai ganjil jika dan hanya jika setiap faktor (a_i + 1) ganjil, yang berarti setiap a_i genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 100 = 2²·5², τ(100) = 9 (ganjil); untuk n = 96 = 2⁵·3¹, τ(96) = 12 (genap). Pada masalah 100 loker yang dibalik kelipatannya, hanya 10 loker bernomor kuadrat (1, 4, ..., 100) yang berakhir terbuka. Latihan: tentukan banyak bilangan n ≤ 500 dengan τ(n) ganjil.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas paritas modulo 2; sifat keterbagian τ(n) modulo bilangan lebih besar dibahas selektif.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan rumus Bab 1A dengan struktur simetri pembagi pada Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap τ(n) ganjil berarti n harus berupa pangkat prima genap tunggal (mengabaikan produk seperti 36 = 2²·3²).</p>
  </details>

  <details>
  <summary><h3>C. Pasangan pembagi komplementer dan hasil kali semua pembagi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan identitas eksak hasil kali seluruh pembagi positif dari n yaitu Π_{d|n} d = n^{τ(n)/2}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan dan menghitung hasil kali seluruh pembagi n tanpa menguraikannya satu per satu.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan pasangan {d, n/d} yang masing-masing berhasil kali n; penanganan kasus n kuadrat sempurna di mana √n = n^{1/2} berdiri sendiri (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>P(n) = Π_{d|n} d; berlaku P(n)² = (Π_{d|n} d)(Π_{d|n} (n/d)) = n^{τ(n)} sehingga P(n) = n^{τ(n)/2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung τ(n); (2) Substitusi ke n^{τ(n)/2}; (3) Bila n = k² (τ ganjil), tulis k^{τ(n)} agar tetap dalam eksponen bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 (τ = 6): P(12) = 1·2·3·4·6·12 = 1.728 = 12³ = 12^{6/2}. Untuk n = 16 (τ = 5): P(16) = 16^{5/2} = 4⁵ = 1.024. Latihan: hitung hasil kali semua pembagi 18 dan 36.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jumlah logaritma pembagi di luar konversi langsung ln P(n) = (τ(n)/2) ln n.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pasangan (d, n/d) dari Bab 1B untuk identitas perkalian.</p>
  <h4>Kesalahan umum</h4><p>Menulis hasil kali pembagi sebagai n^{τ(n)} akibat lupa membagi 2 pada duplikasi pasangan (d, n/d).</p>
  </details>

  <details>
  <summary><h3>D. Bukti sifat multiplikatif τ(mn) = τ(m)τ(n) untuk fpb(m, n) = 1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat multiplikatif τ dari korespondensi bijektif antara pembagi mn dan pasangan pembagi (d_1, d_2) dari m dan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa τ bersifat multiplikatif tetapi tidak multiplikatif penuh (completely multiplicative).</p>
  <h4>Poin bahasan</h4><p>Bijeksi (d_1, d_2) → d_1 d_2 saat fpb(m, n) = 1; contoh tandingan τ(2·2) = 3 ≠ τ(2)τ(2) = 4 (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Multiplikatif: jika fpb(m, n) = 1 maka τ(mn) = τ(m)τ(n). Tidak multiplikatif penuh karena τ(p²) = 3 ≠ 4 = τ(p)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap pembagi d | mn dengan fpb(m, n) = 1, definisikan d_1 = fpb(d, m) dan d_2 = fpb(d, n); maka d = d_1 d_2 secara unik.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji m = 8, n = 9 (fpb = 1): τ(72) = 12 = 4 · 3 = τ(8)τ(9). Uji m = 6, n = 4 (fpb = 2): τ(24) = 8 ≠ 4 · 3 = 12. Latihan: verifikasi sifat multiplikatif pada m = 15, n = 14.</p>
  <h4>Batas Cakupan</h4><p>Definisi umum fungsi aritmetik multiplikatif sudah menjadi fokus utama Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 10 dengan pembahasan fungsi σ(n) multiplikatif pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan τ(mn) = τ(m)τ(n) pada pasangan m, n yang tidak koprima.</p>
  </details>

  <details>
  <summary><h3>E. Bilangan bulat dengan τ(n) kecil: prima, semiprima, dan kubus prima</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan seluruh bilangan bulat positif yang memiliki τ(n) bernilai 1, 2, 3, 4, atau 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan bentuk faktorisasi kanonik yang mungkin bagi nilai τ(n) tertentu.</p>
  <h4>Poin bahasan</h4><p>τ(n) = 1 ⇔ n = 1; τ(n) = 2 ⇔ n = p; τ(n) = 3 ⇔ n = p²; τ(n) = 4 ⇔ n = p³ atau pq; τ(n) = 6 ⇔ n = p⁵ atau p²q (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk τ(n) = k, faktorkan k menjadi hasil kali bilangan bulat ≥ 2 untuk memetakan semua kemungkinan vektor eksponen (a_1+1, ..., a_r+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencarian bilangan terkecil dengan τ(n) = k: urutkan faktorisasi k menurun lalu pasangkan eksponen terbesar ke prima terkecil (2, 3, 5, ...).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ(n) = 12, pola eksponen bisa: 11 (2^{11}=2.048), (5,1) (2⁵·3=96), (3,2) (2³·3²=72), atau (2,1,1) (2²·3·5=60). Jadi n terkecil dengan 12 pembagi adalah 60! Latihan: cari bilangan bulat positif terkecil dengan tepat 16 pembagi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma konstruksi bilangan sangat komposit (highly composite) skala besar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan penguasaan rumus Bab 1A sebelum memasuki kajian bilangan sangat komposit di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan untuk mencari n terkecil dengan τ(n) = 12 cukup memakai 2^{11} tanpa menguji kombinasi beberapa prima kecil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi Jumlah Pembagi σ(n) dan Perumuman σ_k(n)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan fungsi jumlah pembagi σ(n) = Σ_{d|n} d serta perumuman pangkat ke-k yaitu σ_k(n), termasuk pembuktian sifat multiplikatif dan rumus tertutup deret geometri.</p>

  <details>
  <summary><h3>A. Definisi σ(n) dan rumus tertutup berbasis deret geometri</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup σ(p^a) = (p^{a+1} − 1)/(p − 1) dan perluasan produknya untuk sembarang n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung σ(n) dengan cepat dan akurat dari faktorisasi prima kanonik.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan 1 + p + p² + ... + p^a = (p^{a+1} − 1)/(p − 1); ekspansi perkalian untuk n = Π p_i^{a_i} (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>σ(n) = σ_1(n) = Σ_{d|n} d = Π_{i=1}^r (p_i^{a_i+1} − 1) / (p_i − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap faktor prima p^a: lebih mudah menghitung p^{a+1} − 1 lalu dibagi p − 1, atau menjumlahkan manual bila a kecil (misalnya σ(3²) = 1 + 3 + 9 = 13).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 360 = 2³ · 3² · 5¹: σ(360) = (15)(13)(6) = 1.170. Untuk n = 28 = 2² · 7¹: σ(28) = 7 · 8 = 56 = 2 · 28. Latihan: hitung σ(120) dan σ(496).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang rumus deret geometri tak hingga dari Calculus.</p>
  <h4>Keterkaitan</h4><p>Menerapkan faktorisasi prima Buku 02 dan menjadi alat inti definisi bilangan sempurna Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis σ(p^a) = (p^a − 1)/(p − 1) sehingga melupakan suku p^a itu sendiri.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian sifat multiplikatif σ(n) dan σ_k(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika f adalah fungsi multiplikatif, maka fungsi jumlah atas pembagi F(n) = Σ_{d|n} f(d) juga multiplikatif, dengan τ = Σ 1 dan σ_k = Σ d^k sebagai akibat langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan sifat multiplikatif σ_k(n) untuk sembarang bilangan real atau kompleks k.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi Σ_{d|mn} f(d) = Σ_{d_1|m} Σ_{d_2|n} f(d_1 d_2) = (Σ_{d_1|m} f(d_1))(Σ_{d_2|n} f(d_2)) saat fpb(m, n) = 1 (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_k(n) = Σ_{d|n} d^k; untuk k ≠ 0: σ_k(p^a) = (p^{k(a+1)} − 1) / (p^k − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi f(d) = d^k (multiplikatif penuh) ke teorema jumlah atas pembagi dari Buku 10; untuk k = 0 diperoleh τ(n), untuk k = 1 diperoleh σ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 = 2² · 3¹ dan k = 2: σ_2(12) = σ_2(4)σ_2(3) = (1+4+16)(1+9) = 21 · 10 = 210. Cek langsung: 1²+2²+3²+4²+6²+12² = 1+4+9+16+36+144 = 210. Latihan: hitung σ_2(18) dan σ_3(6).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deret Dirichlet Σ σ_k(n)/n^s = ζ(s)ζ(s−k) (ranah Calculus dan Buku 12).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung sifat fungsi multiplikatif Buku 10 dengan keluarga fungsi σ_k.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan σ(p^a q^b) = σ(p^a) σ(q^b) saat p = q (faktor prima yang sama).</p>
  </details>

  <details>
  <summary><h3>C. Hubungan jumlah pembagi sejati s(n) = σ(n) − n</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi aliquot s(n) sebagai jumlah seluruh pembagi sejati positif dari n yang kurang dari n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengonversi sifat bilangan sempurna, berlimpah, dan kurang antara notasi σ(n) dan notasi s(n).</p>
  <h4>Poin bahasan</h4><p>Definisi s(n) = σ(n) − n; sifat penting bahwa s(n) BUKAN fungsi multiplikatif; nilai s(p) = 1 dan s(1) = 0 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>s(n) = Σ_{d|n, d kurang dari n} d = σ(n) − n; indeks kelimpahan I(n) = σ(n) / n = 1 + s(n)/n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah s(n) = n, selalu lebih mudah menghitung σ(n) lewat rumus multiplikatif lalu memeriksa σ(n) = 2n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ketidakmultiplikatifan s: fpb(2, 3) = 1, s(2) = 1, s(3) = 1, tetapi s(6) = 1+2+3 = 6 ≠ 1·1. Untuk n = 12, σ(12) = 28 sehingga s(12) = 16 dan I(12) = 28/12 = 7/3. Latihan: hitung s(n) dan I(n) untuk n = 10, 18, dan 28.</p>
  <h4>Batas Cakupan</h4><p>Dinamika barisan aliquot panjang dibahas khusus di Bab 11, bukan di bab pengenalan ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan bahasa langsung menuju klasifikasi Bab 3 dan bilangan persahabatan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira s(n) bersifat multiplikatif seperti σ(n).</p>
  </details>

  <details>
  <summary><h3>D. Rekonstruksi dua prima p, q dari σ(pq) dan φ(pq)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan identitas aljabar menarik yang memulihkan faktor prima dari bilangan semiprima n = pq hanya dari nilai σ(n) dan φ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan persamaan kuadrat dengan akar p dan q menggunakan σ(n) dan φ(n).</p>
  <h4>Poin bahasan</h4><p>Identitas σ(pq) = (p+1)(q+1) = n + 1 + (p+q) dan φ(pq) = (p−1)(q−1) = n + 1 − (p+q) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>n + 1 = (σ(n) + φ(n)) / 2; p + q = (σ(n) − φ(n)) / 2; akar kuadrat t² − (p+q)t + n = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung S = (σ(n) − φ(n))/2 = p + q; (2) Hitung N = (σ(n) + φ(n))/2 − 1 = pq; (3) Selesaikan t² − St + N = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui sebuah semiprima n = pq memiliki σ(n) = 96 dan φ(n) = 60. Maka p + q = (96−60)/2 = 18 dan n = (96+60)/2 − 1 = 77; akar t² − 18t + 77 = 0 adalah 7 dan 11! Latihan: pulihkan p, q dari σ(n) = 144 dan φ(n) = 96.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk n = pq produk dua prima berbeda; untuk n dengan tiga faktor prima tidak dapat diselesaikan oleh persamaan kuadrat tunggal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung fungsi φ(n) milik Buku 10 dengan fungsi σ(n) Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan identitas tersebut pada n = p² (yang memiliki σ(p²) = p² + p + 1 dan φ(p²) = p² − p).</p>
  </details>

  <details>
  <summary><h3>E. Sifat paritas σ(n): kapan σ(n) bernilai ganjil?</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan karakterisasi paritas untuk σ(n) dan mengontraskannya dengan karakterisasi paritas τ(n) dari Bab 1B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan σ(n) ganjil jika dan hanya jika n = k² atau n = 2k².</p>
  <h4>Poin bahasan</h4><p>Analisis σ(p^a) mod 2 untuk p = 2 (selalu ganjil) dan untuk p ganjil (ganjil ⇔ a genap) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>σ(2^a) = 2^{a+1} − 1 ≡ 1 (mod 2) selalu; untuk p ganjil, σ(p^a) ≡ a + 1 (mod 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hasil kali Π σ(p_i^{a_i}) ganjil jika dan hanya jika setiap faktor σ(p_i^{a_i}) ganjil; artinya eksponen semua prima ganjil wajib genap, sedangkan eksponen 2 bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 18 = 2¹·3² (berbentuk 2·3²): σ(18) = 3·13 = 39 (ganjil). Untuk n = 12 = 2²·3¹: σ(12) = 7·4 = 28 (genap). Latihan: tentukan semua bilangan n ≤ 50 yang memiliki σ(n) ganjil.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke kongruensi σ(n) modulo prima p ≥ 3 secara umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis paritas τ(n) di Bab 1B dan digunakan dalam analisis bilangan sempurna ganjil di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan σ(n) ganjil hanya untuk kuadrat sempurna k² (lupa faktor bebas 2 sehingga terlewat kasus n = 2k²).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Klasifikasi Bilangan: Kurang, Sempurna, dan Berlimpah</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengklasifikasikan seluruh bilangan bulat positif berdasarkan perbandingan s(n) terhadap n menjadi tiga kategori Yunani klasik: kurang (deficient), sempurna (perfect), dan berlimpah (abundant).</p>

  <details>
  <summary><h3>A. Tiga kelas klasik dan sifat pewarisan pada kelipatan-pembagi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema pewarisan: setiap kelipatan dari bilangan sempurna atau berlimpah selalu berlimpah, dan setiap pembagi sejati dari bilangan sempurna atau kurang selalu kurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan sifat kemonotonan indeks kelimpahan I(n) = σ(n)/n terhadap relasi keterbagian.</p>
  <h4>Poin bahasan</h4><p>Bukti ketidaksamaan I(kn) lebih dari I(n) untuk k ≥ 2; akibat bahwa setiap kelipatan sejati bilangan sempurna pasti berlimpah (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d | n dan d kurang dari n, maka I(d) kurang dari I(n), karena setiap pembagi c dari d juga memunculkan pembagi (n/d)c yang lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan I(kn) lebih dari I(n) saat k ≥ 2: jika pembagi n adalah d_1, ..., d_m, maka kd_1, ..., kd_m adalah pembagi kn, ditambah pembagi 1. Jadi σ(kn) ≥ kσ(n) + 1 ⇒ σ(kn)/(kn) lebih dari σ(n)/n.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari bilangan sempurna 6 (I = 2): kelipatannya 12 (I = 2,33), 18 (I = 2,17), 24 (I = 2,50) semuanya berlimpah. Pembagi sejatinya 1, 2, 3 semuanya kurang. Latihan: buktikan tidak ada dua bilangan sempurna yang saling membagi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi kerapatan asimtotik bilangan berlimpah di bab ini (dibahas ringkas di Subbab 3D).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar klasifikasi sebelum fokus pada kasus batas σ(n) = 2n di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa kelipatan dari bilangan kurang selalu kurang (salah: 6 dan 12 adalah kelipatan dari 3 yang kurang).</p>
  </details>

  <details>
  <summary><h3>B. Bilangan kurang (deficient) dan keluarga pangkat prima</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa semua bilangan prima, semua pangkat prima p^a, dan semua bilangan produk 2 prima berbeda selain 6 selalu bersifat kurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan I(p^a) kurang dari p/(p−1) ≤ 2 dan I(pq) kurang dari 2 untuk semua prima berbeda p, q kecuali (2, 3).</p>
  <h4>Poin bahasan</h4><p>Batas atas deret geometri σ(p^a)/p^a = (1 − p^{−(a+1)})/(1 − p^{−1}) kurang dari p/(p − 1) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p ≥ 2: I(p^a) kurang dari p/(p − 1) ≤ 2. Untuk p kurang dari q: I(pq) = (1 + 1/p)(1 + 1/q) ≤ (3/2)(4/3) = 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi batas terburuk p = 2, q = 3 memberikan tepat I(6) = 2 (sempurna); untuk seluruh pasangan lain minimal satu prima naik sehingga hasil kali ketat kurang dari 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 2, q = 3: I(6) = 2 (sempurna). Untuk p = 2, q ≥ 5: I(2q) ≤ (3/2)(6/5) = 1,8 kurang dari 2. Untuk p ≥ 3, q ≥ 5: I(pq) ≤ (4/3)(6/5) = 1,6 kurang dari 2. Latihan: uji apakah bilangan semiprima p²q dapat berlimpah (misalnya 2²·3 = 12).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bilangan almost-perfect (s(n) = n − 1) di luar catatan bahwa semua pangkat dua 2^k bersifat almost-perfect.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh audit kasus batas (pq = 6) sebelum menganalisis bilangan berlimpah di Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kasus p = 2, q = 3 saat mengklaim semua hasil kali dua prima berbeda bersifat kurang.</p>
  </details>

  <details>
  <summary><h3>C. Bilangan berlimpah (abundant) terkecil dan bilangan berlimpah ganjil</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bilangan berlimpah genap terkecil (12) dan bilangan berlimpah ganjil terkecil (945) menggunakan batas indeks kelimpahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan 945 adalah bilangan berlimpah ganjil terkecil.</p>
  <h4>Poin bahasan</h4><p>Mengapa 3·5·7 = 105 (I ≈ 1,829) dan 3²·5·7 = 315 (σ = 624 kurang dari 630) masih kurang; bagaimana menaikkan eksponen 3 menjadi 3³ memberi 945 = 3³·5·7 dengan σ(945) = 1.920 lebih dari 1.890 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>945 = 3³ · 5 · 7; σ(945) = 40 · 6 · 8 = 1.920; s(945) = 975 lebih dari 945.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan tidak ada bilangan ganjil ≤ 944 yang berlimpah: (1) Jika ≤ 2 faktor prima ganjil, I(n) kurang dari (3/2)(5/4) = 1,875 kurang dari 2; (2) Jadi wajib minimal 3 faktor prima ganjil (≥ 105); (3) Uji kandidat dari faktor 3, 5, 7, 11.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek 3²·5·7 = 315: σ(315) = 13·6·8 = 624 kurang dari 630 (kurang sebesar 6). Cek 3³·5·7 = 945: σ(945) = 1.920 lebih dari 1.890 (berlimpah sebesar 30!). Latihan: buktikan 3·5·7·11 = 1.155 adalah bilangan berlimpah ganjil berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Pencarian bilangan weird (berlimpah tetapi bukan pseudoperfect) tidak dibahas secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan betapa langkanya indeks I(n) ≥ 2 pada bilangan ganjil, sebagai intuisi awal kelangkaan bilangan sempurna ganjil di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan berlimpah ganjil pertama adalah 105 atau 315 tanpa menghitung σ(315) = 624.</p>
  </details>

  <details>
  <summary><h3>D. Bilangan primitif berlimpah dan pernyataan kerapatan alami</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep bilangan berlimpah primitif serta mengutip fakta bahwa bilangan berlimpah memiliki kerapatan alami sekitar 0,2476.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguji apakah suatu bilangan berlimpah bersifat primitif (tidak punya pembagi sejati berlimpah).</p>
  <h4>Poin bahasan</h4><p>Definisi abundant primitif: n berlimpah dan semua pembagi sejati d | n kurang dari n bersifat kurang atau sempurna; contoh 12, 18, 20, 30, 42, 70, 945 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan alami bilangan berlimpah δ(A) ≈ 0,2476 (batas Deléglise 1998: 0,2474 kurang dari δ(A) kurang dari 0,2480).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji primitif: faktorkan n, periksa σ(n/p) untuk setiap faktor prima p | n; n primitif jika dan hanya jika untuk semua p | n berlaku σ(n/p) ≤ 2(n/p).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 20 = 2²·5: σ(20) = 42 lebih dari 40 (berlimpah). Pembagi maksimalnya 10 (σ=18 ≤ 20) dan 4 (σ=7 ≤ 8). Jadi 20 berlimpah primitif! Sebaliknya 24 memiliki pembagi 12 yang berlimpah sehingga 24 tidak primitif. Latihan: uji keprimitifan bilangan berlimpah 30, 36, dan 70.</p>
  <h4>Batas Cakupan</h4><p>Bukti analitik eksistensi kerapatan alami Davenport (1933) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi gambaran distribusi tiga kelas bilangan sebelum membedah bilangan sempurna.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bilangan berlimpah adalah kelipatan dari bilangan berlimpah genap terkecil 12 (contoh tandingan: 20, 70, 945).</p>
  </details>

  <details>
  <summary><h3>E. Bilangan sempurna lipat (multiperfect) sebagai perluasan I(n) = k</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bilangan k-sempurna dengan σ(n) = kn untuk k ≥ 3 sebagai perumuman langsung bilangan sempurna biasa (k = 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi bilangan 3-sempurna pertama n = 120 dan n = 672.</p>
  <h4>Poin bahasan</h4><p>Definisi k-sempurna: σ(n) = kn; contoh 120 = 2³·3·5 dengan σ(120) = 15·4·6 = 360 = 3·120; contoh 672 = 2⁵·3·7 dengan σ(672) = 63·4·8 = 2.016 = 3·672 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>I(n) = σ(n) / n = k ∈ Z_{≥2}; k = 2 adalah bilangan sempurna klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus multiplikatif σ(n), lalu bagi dengan n untuk mengecek apakah hasil baginya berupa bilangan bulat k.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 523.776 = 2⁹·3·11·31: σ = 1.023·4·12·32 = 1.571.328 = 3 · 523.776 (3-sempurna!). Latihan: buktikan bahwa n = 30.240 = 2⁵·3³·5·7 adalah bilangan 4-sempurna.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode komputer pencarian bilangan 10-sempurna atau dugaan jumlah berhingga.</p>
  <h4>Keterkaitan</h4><p>Menempatkan bilangan sempurna biasa σ(n) = 2n ke dalam spektrum umum I(n) = k.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan bilangan sempurna lipat dengan bilangan berlimpah sembarang (hanya yang rasionya tepat bulat).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Teorema Euclid-Euler untuk Bilangan Sempurna Genap</h2></summary>

<p><strong>Catatan:</strong> Bab inti ini membuktikan secara lengkap dua arah Teorema Euclid–Euler: bilangan bulat genap n bersifat sempurna jika dan hanya jika n = 2^{p−1}(2^p − 1) dengan 2^p − 1 adalah bilangan prima Mersenne.</p>

  <details>
  <summary><h3>A. Bagian Euclid (kecukupan): 2^{p−1}(2^p − 1) selalu sempurna</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan arah cukup dari Proposisi IX.36 Elemen Euclid bahwa bila 2^p − 1 prima maka n = 2^{p−1}(2^p − 1) memenuhi σ(n) = 2n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan bukti lengkap arah kecukupan dalam empat baris tanpa celah.</p>
  <h4>Poin bahasan</h4><p>Fakta fpb(2^{p−1}, 2^p − 1) = 1; penerapan sifat multiplikatif σ; nilai σ(2^p − 1) = 2^p karena diasumsikan prima (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>n = 2^{p−1} (2^p − 1) dengan M_p = 2^p − 1 prima ⇒ σ(n) = σ(2^{p−1}) · σ(M_p) = (2^p − 1) · 2^p = 2n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Catat M_p ganjil sehingga koprima dengan 2^{p−1}; (2) Gunakan σ multiplikatif; (3) Evaluasi σ(2^{p−1}) = 2^p − 1 dan σ(M_p) = M_p + 1 = 2^p; (4) Sederhanakan menjadi 2n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 2: M_2 = 3 (prima) → n = 2·3 = 6. Untuk p = 3: M_3 = 7 (prima) → n = 4·7 = 28. Untuk p = 5: M_5 = 31 (prima) → n = 16·31 = 496. Untuk p = 7: M_7 = 127 (prima) → n = 64·127 = 8.128. Latihan: hitung bilangan sempurna ke-5 untuk p = 13 (M_13 = 8.191 prima).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan p = 4 atau p komposit; syarat prima pada 2^p − 1 otomatis memaksa p prima (dibuktikan di Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menjadi separuh pertama bukti korespondensi satu-satu antara bilangan sempurna genap dan prima Mersenne.</p>
  <h4>Kesalahan umum</h4><p>Lupa mensyaratkan bahwa 2^p − 1 harus prima sebelum memakai σ(2^p − 1) = 2^p (misalnya untuk p = 11, 2^{11}−1 = 2.047 = 23·89 bukan prima).</p>
  </details>

  <details>
  <summary><h3>B. Bagian Euler (keperluan): struktur wajib n = 2^{k−1} m</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan arah balik yang pertama kali dibuktikan Leonhard Euler: setiap bilangan sempurna genap wajib berbentuk 2^{k−1}(2^k − 1) dengan 2^k − 1 prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merekonstruksi bukti aljabar Euler menggunakan pemisahan bagian genap dan ganjil n = 2^{k−1} m.</p>
  <h4>Poin bahasan</h4><p>Penulisan unik n = 2^{k−1} m dengan k ≥ 2 dan m ganjil; persamaan σ(n) = (2^k − 1)σ(m) = 2^k m; fakta fpb(2^k − 1, 2^k) = 1 memaksa (2^k − 1) | m (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis m = (2^k − 1) t untuk suatu t ∈ Z_+; substitusi memberi σ(m) = 2^k t = (2^k − 1)t + t = m + t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutup: karena t | m dan t kurang dari m (sebab k ≥ 2 ⇒ 2^k − 1 ≥ 3), maka m memiliki minimal dua pembagi berbeda yaitu m dan t. Akibat σ(m) = m + t, m tidak boleh punya pembagi ketiga (seperti 1 bila t ≠ 1). Jadi t = 1, m = 2^k − 1, dan m harus prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi kontradiksi jika t ≥ 2: maka 1, t, dan m adalah tiga pembagi positif berbeda dari m, sehingga σ(m) ≥ 1 + t + m lebih dari m + t — kontradiksi! Latihan: tulis ulang bukti lengkap untuk memeriksa tepat di mana hipotesis 'n genap' (k ≥ 2) dipakai.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk bilangan sempurna GENAP; kasus ganjil (k = 1) membatalkan 2^k − 1 = 1 dan tidak dapat diselesaikan dengan metode ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4A menjadi Teorema Euclid–Euler penuh.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuktikan t ≠ m sebelum menyimpulkan bahwa 1, t, m adalah tiga pembagi berbeda saat t lebih dari 1.</p>
  </details>

  <details>
  <summary><h3>C. Korespondensi satu-satu dengan bilangan prima Mersenne</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa hingga saat ini banyak bilangan sempurna genap yang diketahui selalu persis sama dengan banyak bilangan prima Mersenne yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyebutkan dampak setiap penemuan prima Mersenne baru oleh proyek GIMPS terhadap daftar bilangan sempurna.</p>
  <h4>Poin bahasan</h4><p>Pemetaan bijektif M_p → 2^{p−1} M_p; catatan bahwa pada Oktober 2024 GIMPS menemukan prima Mersenne ke-52 yaitu 2^{136.279.841} − 1 (41.024.320 digit desimal) (GIMPS, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah digit desimal dari bilangan sempurna ke-r kira-kira 2p_r · log_{10}(2) ≈ 0,60206 p_r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek sifat tumbuh super-eksponensial: jika M_p memiliki D digit desimal, maka bilangan sempurna pasangannya 2^{p−1} M_p memiliki sekitar 2D digit desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Delapan eksponen p pertama adalah 2, 3, 5, 7, 13, 17, 19, 31. Bilangan sempurna ke-4 (p = 7) adalah 8.128 (4 digit); ke-5 (p = 13) adalah 33.550.336 (8 digit). Latihan: taksir banyak digit bilangan sempurna yang dihasilkan oleh M_31 = 2.147.483.647.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas status terbuka apakah prima Mersenne berjumlah tak berhingga (milik Buku 39).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Teorema Euclid–Euler dengan kajian khusus Mersenne di Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa p = 11 dan p = 23 ikut menghasilkan bilangan sempurna genap.</p>
  </details>

  <details>
  <summary><h3>D. Bukti setiap bilangan sempurna genap adalah bilangan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan identitas geometri-aljabar bahwa setiap bilangan sempurna genap dapat ditulis sebagai jumlah 1 + 2 + ... + M_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa setiap bilangan sempurna genap sekaligus merupakan bilangan heksagonal dan bilangan segitiga.</p>
  <h4>Poin bahasan</h4><p>Identitas T_k = k(k+1)/2 dengan k = M_p = 2^p − 1 menghasilkan T_{M_p} = (2^p − 1)·2^p/2 = 2^{p−1}(2^p − 1) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>n = T_{2^p − 1} = Σ_{j=1}^{2^p − 1} j = H_{2^{p−1}} (bilangan heksagonal ke-2^{p−1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi langsung m = 2^{p−1} ke rumus bilangan heksagonal H_m = m(2m − 1) = 2^{p−1}(2^p − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>6 = 1+2+3 = T_3; 28 = 1+2+...+7 = T_7; 496 = 1+2+...+31 = T_31; 8.128 = 1+2+...+127 = T_127. Latihan: buktikan pula bahwa untuk setiap p ≥ 3 (ganjil), bilangan sempurna genap sama dengan jumlah kubus bilangan ganjil pertama: 1³ + 3³ + ... + (2^{(p+1)/2} − 1)³.</p>
  <h4>Batas Cakupan</h4><p>Sifat representasi poligonal di atas tidak menjadi syarat cukup bagi kesempurnaan (T_4 = 10 tidak sempurna).</p>
  <h4>Keterkaitan</h4><p>Menyajikan sifat struktural turunan langsung dari bentuk Euclid–Euler Bab 4A–B.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bilangan segitiga atau semua bilangan heksagonal adalah bilangan sempurna.</p>
  </details>

  <details>
  <summary><h3>E. Digit satuan dan kongruensi modulo 9 bilangan sempurna genap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dua pola digit klasik bilangan sempurna genap: selalu berakhiran 6 atau 8, serta selalu bersisa 1 modulo 9 untuk semua n lebih dari 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan n mod 10 ∈ {6, 8} dan n ≡ 1 (mod 9) untuk n ≥ 28.</p>
  <h4>Poin bahasan</h4><p>Analisis p = 2 (n = 6) versus p ganjil berbentuk 4k + 1 (digit akhir 6) dan 4k + 3 (digit akhir 8); sifat 2^{p−1} ≡ 1 (mod 3) sehingga n ≡ 1 (mod 9) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p ganjil: jika p ≡ 1 (mod 4) → n ≡ 6 (mod 10); jika p ≡ 3 (mod 4) → n ≡ 8 (mod 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan siklus pangkat 2 modulo 10 (2, 4, 8, 6 berperioda 4): untuk p = 4k+1, 2^{4k}(2^{4k+1}−1) ≡ 6(2−1) ≡ 6 (mod 10). Untuk p = 4k+3, 2^{4k+2}(2^{4k+3}−1) ≡ 4(8−1) = 28 ≡ 8 (mod 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Cek barisan: 6, 28 (8), 496 (6), 8.128 (8), 33.550.336 (6). Cek modulo 9: 28 ≡ 1, 496 ≡ 1, 8.128 ≡ 1 (mod 9), kecuali 6 ≡ 6 (mod 9). Latihan: buktikan bahwa akar digital setiap bilangan sempurna genap n ≥ 28 selalu bernilai 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan pola dua digit terakhir (tidak selalu bergantian 6 dan 8 pada daftar eksponen Mersenne).</p>
  <h4>Keterkaitan</h4><p>Menggunakan kongruensi dasar (Rumpun 02) untuk memperkaya karakterisasi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira digit akhir bilangan sempurna genap selalu bergantian 6, 8, 6, 8 (contoh tandingan: p = 13 → 6 dan p = 17 → 6 keduanya berakhiran 6).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Bilangan Mersenne dan Faktorisasi Aljabarnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji sifat-sifat struktural bilangan Mersenne M_n = 2^n − 1 secara umum (baik prima maupun komposit), termasuk syarat perlu keprimaan n serta teorema Fermat–Euler tentang bentuk faktor pembagi primanya.</p>

  <details>
  <summary><h3>A. Syarat perlu: jika 2^n − 1 prima maka n harus prima</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kontraposisi aljabar bahwa bila n = ab komposit (a, b ≥ 2), maka 2^a − 1 adalah pembagi sejati dari 2^{ab} − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memfaktorkan M_{ab} menjadi hasil kali dua bilangan bulat lebih dari 1 dan mengecek konversnya.</p>
  <h4>Poin bahasan</h4><p>Identitas x^b − 1 = (x − 1)(x^{b−1} + ... + 1) dengan x = 2^a; contoh tandingan konvers M_11 = 2.047 = 23 · 89 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>M_{ab} = (2^a − 1) · (2^{a(b−1)} + 2^{a(b−2)} + ... + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila a ≥ 2 dan b ≥ 2, maka 2^a − 1 ≥ 3 dan 2^a − 1 kurang dari 2^{ab} − 1, sehingga M_{ab} pasti komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6 = 2·3: M_6 = 63 = (2²−1)(2⁴+2²+1) = 3·21 = (2³−1)(2³+1) = 7·9. Sebaliknya n = 11 prima tetapi M_11 = 2.047 = 23·89 komposit. Latihan: temukan dua faktorisasi sejati M_15 = 32.767.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat primitif divisor Zsigmondy secara umum.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan syarat p prima pada daftar eksponen Euclid–Euler di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konversnya benar: 'jika p prima maka 2^p − 1 pasti prima' (gagal mulai dari p = 11).</p>
  </details>

  <details>
  <summary><h3>B. Bentuk faktor prima dari M_p: teorema q ≡ 1 (mod 2p)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap pembagi prima q dari bilangan Mersenne M_p (dengan p prima ganjil) wajib memenuhi q ≡ 1 (mod 2p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membatasi daftar kandidat pembagi prima saat menguji keprimaan M_p secara manual.</p>
  <h4>Poin bahasan</h4><p>Dari q | 2^p − 1 diperoleh 2^p ≡ 1 (mod q), sehingga ordo_q(2) = p; oleh Teorema Fermat Kecil p | q − 1; karena q ganjil, q = 2kp + 1 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p prima ganjil dan q | (2^p − 1) dengan q prima, maka q = 2kp + 1 untuk suatu k ∈ Z_+.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Perlihatkan ordo_q(2) membagi p sehingga ordo_q(2) ∈ {1, p}; (2) Karena 2^1 − 1 = 1 tidak dibagi q, maka ordo_q(2) = p; (3) Berdasarkan Fermat Kecil, p | (q − 1); (4) Karena q ganjil, 2 | (q − 1), sehingga 2p | (q − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M_11 = 2.047 (√2.047 ≈ 45,2): kandidat q = 22k + 1 ≤ 45 hanyalah q = 23 (k = 1)! Tes 2.047 ÷ 23 = 89 (pas!). Jadi M_11 langsung terfaktor dalam satu kali pembagian! Latihan: faktorkan M_23 = 8.388.607 dengan mencoba kandidat q = 46k + 1 (cek k = 1 → q = 47).</p>
  <h4>Batas Cakupan</h4><p>Pengujian skala besar tidak lagi memakai uji bagi melainkan uji Lucas–Lehmer (lihat Bab 6).</p>
  <h4>Keterkaitan</h4><p>Memakai Teorema Fermat Kecil (Buku 09) dan konsep ordo (diperdalam di Buku 13).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat 'p prima' saat menulis q ≡ 1 (mod 2p); untuk n komposit faktor M_n bisa berasal dari faktor n yang lebih kecil.</p>
  </details>

  <details>
  <summary><h3>C. Penajaman residu kuadratik: q ≡ ±1 (mod 8)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan (dengan mengutip fakta residu kuadratik dari Rumpun 04) bahwa setiap pembagi prima q dari M_p (p prima ganjil) juga harus memenuhi q ≡ 1 atau 7 (mod 8).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggabungkan q ≡ 1 (mod 2p) dan q ≡ ±1 (mod 8) untuk memangkas separuh kandidat pembagi M_p.</p>
  <h4>Poin bahasan</h4><p>Dari 2^p ≡ 1 (mod q) diperoleh 2 ≡ (2^{(p+1)/2})² (mod q), sehingga 2 adalah residu kuadratik modulo q, yang setara q ≡ ±1 (mod 8) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat gabungan: q ≡ 1 (mod 2p) DAN q ≡ ±1 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kandidat q = 2kp + 1 secara langsung modulo 8 dan buang semua q yang bersisa 3 atau 5 modulo 8.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M_13 = 8.191 (√8.191 ≈ 90,5): kandidat q = 26k + 1 ≤ 90 adalah 27 (komposit), 53 (≡ 5 mod 8 → buang), 79 (≡ 7 mod 8 → uji 8.191 ÷ 79 = 103 sisa 54). Karena habis seluruh kandidat, M_13 = 8.191 terbukti PRIMA! Latihan: buktikan keprimaan M_7 = 127 dan temukan faktor terkecil M_29 = 536.870.911.</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh kriteria Legendre (2/q) = 1 ⇔ q ≡ ±1 (mod 8) menjadi milik Rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi indah antara sifat Mersenne dan kongruensi modulo 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek apakah kandidat q = 2kp + 1 sendiri bilangan prima sebelum dipakai.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria khusus prima Sophie Germain: bila 2p + 1 prima</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema Euler yang amat cepat: bila p ≡ 3 (mod 4) prima dan q = 2p + 1 juga prima, maka q membagi M_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu langsung menyimpulkan M_11, M_23, M_83, M_131, ... semuanya komposit dalam satu baris.</p>
  <h4>Poin bahasan</h4><p>Untuk p ≡ 3 (mod 4), q = 2p + 1 memenuhi q ≡ 7 (mod 8), sehingga (2/q) = 1 ⇒ 2^p = 2^{(q−1)/2} ≡ 1 (mod q) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p ≡ 3 (mod 4) prima dan q = 2p + 1 prima, maka (2p + 1) | (2^p − 1); karena M_p lebih dari 2p + 1 untuk p ≥ 5, maka M_p komposit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua syarat: (1) p ≡ 3 (mod 4); (2) q = 2p + 1 prima. Bila keduanya terpenuhi dan p ≥ 5, M_p langsung gugur sebagai komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji p = 11 (≡ 3 mod 4): 2(11)+1 = 23 prima → 23 | M_11! Uji p = 23 (≡ 3 mod 4): 2(23)+1 = 47 prima → 47 | M_23! Uji p = 83: 167 prima → 167 | M_83! Latihan: cek apakah teorema berlaku untuk p = 5 (≡ 1 mod 4, 2p+1 = 11) — mengapa M_5 = 31 prima?</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila p ≡ 1 (mod 4) karena saat itu q = 2p + 1 ≡ 3 (mod 8) sehingga 2 bukan residu kuadratik modulo q.</p>
  <h4>Keterkaitan</h4><p>Menggunakan Bab 5C sebagai jalan pintas elegan untuk menyingkirkan banyak kandidat Mersenne.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kriteria q = 2p + 1 pada p = 5 atau p = 29 yang bersisa 1 modulo 4.</p>
  </details>

  <details>
  <summary><h3>E. Sifat saling koprima fpb(M_m, M_n) = M_{fpb(m, n)}</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas indah fpb(2^m − 1, 2^n − 1) = 2^{fpb(m, n)} − 1 dan akibat bahwa M_p untuk prima p berbeda selalu saling koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung fpb dari dua bilangan Mersenne raksasa tanpa menguraikannya.</p>
  <h4>Poin bahasan</h4><p>Reduksi Euclidean eksponen: dari m = qn + r diperoleh 2^m − 1 ≡ 2^r − 1 (mod 2^n − 1), sehingga fpb(M_m, M_n) = fpb(M_n, M_r) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>fpb(2^m − 1, 2^n − 1) = 2^{fpb(m, n)} − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d = fpb(m, n) dengan algoritma Euclid (Buku 03), lalu kembalikan jawaban 2^d − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung fpb(2^{12} − 1, 2^{18} − 1) = 2^{fpb(12, 18)} − 1 = 2^6 − 1 = 63. Untuk prima berbeda p ≠ q, fpb(p, q) = 1 sehingga fpb(M_p, M_q) = 2^1 − 1 = 1. Latihan: gunakan fakta ini untuk memberikan bukti lain bahwa terdapat tak berhingga banyak bilangan prima.</p>
  <h4>Batas Cakupan</h4><p>Perumuman ke barisan Lucas umum U_n di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Memadukan algoritma Euclid (Buku 03) dengan sifat eksponensial Mersenne.</p>
  <h4>Kesalahan umum</h4><p>Menulis fpb(2^m − 1, 2^n − 1) = 2^{fpb(m,n)} (lupa mengurangi 1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Uji Keprimaan Lucas-Lehmer dan Sejarah Mersenne</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menentukan keprimaan M_p dengan tepat tanpa faktorisasi menggunakan Uji Lucas–Lehmer, serta meninjau sejarah kesalahan daftar asli Marin Mersenne (1644).</p>

  <details>
  <summary><h3>A. Definisi barisan Lucas-Lehmer dan pernyataan teorema</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan barisan rekursif S_0 = 4, S_{k+1} = (S_k² − 2) mod M_p serta kriteria tepat S_{p−2} ≡ 0 (mod M_p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjalankan Uji Lucas–Lehmer secara manual untuk p = 3, 5, dan 7.</p>
  <h4>Poin bahasan</h4><p>Definisi S_0 = 4, S_k = S_{k−1}² − 2; pernyataan teorema untuk prima ganjil p: M_p prima ⇔ S_{p−2} ≡ 0 (mod M_p) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji Lucas–Lehmer (p prima ganjil): hitung S_k mod M_p untuk k = 1, ..., p − 2; M_p prima ⇔ S_{p−2} ≡ 0 (mod M_p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Pastikan p prima ganjil (p = 2 ditangani terpisah: M_2 = 3 prima); (2) Mulai S_0 = 4; (3) Ulangi p − 2 kali: S ← (S² − 2) mod M_p; (4) Cek apakah nilai akhir tepat 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji M_5 = 31 (p−2 = 3 langkah): S_0 = 4 → S_1 = 14 → S_2 = 194 mod 31 = 8 → S_3 = 62 mod 31 = 0 ⇒ PRIMA! Uji M_7 = 127 (5 langkah): 4 → 14 → 67 → 42 → 111 → 0 ⇒ PRIMA! Latihan: jalankan Uji Lucas–Lehmer untuk M_11 = 2.047 dan tunjukkan S_9 ≠ 0.</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh aljabar dalam gelanggang Z[√3] hanya diuraikan idenya; fokus pada penggunaan dan akurasi perhitungan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi langsung bagi daftar eksponen Mersenne Bab 4C dan Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan uji Lucas–Lehmer pada p = 2 (tidak berlaku karena p − 2 = 0 dan S_0 = 4 ≢ 0 mod 3).</p>
  </details>

  <details>
  <summary><h3>B. Sejarah daftar Marin Mersenne (1644) dan lima kekeliruannya</h3></summary>
  <p><strong>Catatan:</strong> Meninjau prediksi terkenal Marin Mersenne dalam Cogitata Physica-Mathematica untuk p ≤ 257 dan lima koreksi yang memakan waktu lebih dari 300 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyebutkan daftar kesalahan Mersenne (melewatkan 61, 89, 107; keliru memasukkan 67 dan 257).</p>
  <h4>Poin bahasan</h4><p>Daftar asli Mersenne (1644): p ∈ {2, 3, 5, 7, 13, 17, 19, 31, 67, 127, 257}; daftar benar ≤ 257 memuat 12 eksponen dengan 61, 89, 107 menggantikan 67 dan 257 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi: terlewat = {61, 89, 107}; keliru dimasukkan = {67, 257}; total benar hingga 257 adalah 12 prima Mersenne.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel kronologis penemuan: 1883 (Pervushin: p=61), 1903 (Cole: memfaktorkan M_67 di hadapan AMS), 1911 (Powers: p=89), 1914 (Powers: p=107).</p>
  <h4>Contoh &amp; latihan</h4><p>Kisah legendaris Frank Nelson Cole (1903): menghitung 2^{67} − 1 = 147.573.952.589.676.412.927 = 193.707.721 × 761.838.257.287 di papan tulis. Latihan: hitung selisih banyak digit antara M_67 dan M_61.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian kode perakitan komputer untuk penemuan abad ke-21.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks historis atas kesulitan verifikasi keprimaan bilangan besar sebelum era komputasi.</p>
  <h4>Kesalahan umum</h4><p>Menyebutkan 2^{67} − 1 atau 2^{257} − 1 sebagai bilangan prima Mersenne karena mengikuti daftar kuno 1644.</p>
  </details>

  <details>
  <summary><h3>C. Pembandingan efisiensi: uji bagi versus Lucas-Lehmer</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa faktorisasi langsung mustahil untuk M_p besar sedangkan Uji Lucas–Lehmer dapat dijalankan hanya dalam O(p) langkah kuadrat modulo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan jumlah operasi perkiraan antara uji bagi (2^{p/2}) dan Lucas–Lehmer (p).</p>
  <h4>Poin bahasan</h4><p>Kompleksitas eksponensial O(2^{p/2} / p) dari uji bagi Bab 5B vs kompleksitas polinomial dalam p pada Lucas–Lehmer (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio langkah: untuk p = 127, uji bagi menuntut sekitar 2^{63} ≈ 9,2 × 10^{18} kandidat, sedangkan Lucas–Lehmer hanya membutuhkan 125 iterasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung orde digit: 2^{p/2} memiliki sekitar 0,1505 p digit, sehingga tak mungkin diselesaikan brute force bahkan untuk p = 257.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 127 (M_127 memiliki 39 digit): 125 iterasi pengkuadratan 39-digit selesai dalam milidetik pada komputer modern; sebaliknya uji bagi membutuhkan jutaan tahun CPU. Latihan: bandingkan orde operasi untuk p = 61.</p>
  <h4>Batas Cakupan</h4><p>Analisis kompleksitas perkalian FFT (Schönhage–Strassen) berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa seluruh prima terbesar yang diketahui sejak 1952 adalah prima Mersenne.</p>
  <h4>Kesalahan umum</h4><p>Mengira Uji Lucas–Lehmer dapat digunakan untuk memfaktorkan M_p yang komposit (uji ini hanya membuktikan komposit, tidak menghasilkan faktornya).</p>
  </details>

  <details>
  <summary><h3>D. Rekor modern GIMPS dan batas pengetahuan saat ini</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan gambaran tonggak penemuan modern GIMPS (Great Internet Mersenne Prime Search) hingga Oktober 2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan fakta terverifikasi tentang prima Mersenne terbesar yang diketahui dari klaim status keutuhan urutan di bawahnya.</p>
  <h4>Poin bahasan</h4><p>Prima Mersenne terbesar yang terkonfirmasi (per Okt 2024): p = 136.279.841, 41.024.320 digit desimal, ditemukan via GPU oleh proyek GIMPS; catatan bahwa verifikasi celah antar-eksponen tetap penting untuk memastikan nomor urut (GIMPS, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima terbesar terverifikasi (per Okt 2024): M_{136.279.841} = 2^{136.279.841} − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus 0,30103 × p untuk memverifikasi estimasi digit desimal dari setiap M_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek estimasi digit: 136.279.841 × 0,3010299957 ≈ 41.024.319,6 ⇒ 41.024.320 digit desimal (cocok persis dengan laporan resmi GIMPS). Latihan: estimasi banyak digit M_{82.589.933} (ditemukan 2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim belum ada prima Mersenne baru yang ditemukan setelah batas waktu data terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menutup narasi perjalanan dari Euclid (300 SM) hingga komputasi terdistribusi abad ke-21.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim eksponen M_p yang baru ditemukan otomatis berurutan tanpa memeriksa apakah seluruh eksponen lebih kecil sudah tuntas diuji.</p>
  </details>

  <details>
  <summary><h3>E. Heuristik kepadatan prima Mersenne (Wagstaff / Gillies)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual mengapa para ahli meyakini prima Mersenne tak berhingga banyaknya meski tumbuhnya sangat jarang (~ c ln ln X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menaksir jumlah prima Mersenne baru yang diharapkan muncul ketika eksponen p dilipatgandakan.</p>
  <h4>Poin bahasan</h4><p>Peluang heuristik M_p prima ~ e^γ · ln(2p) / p; ekspektasi jumlah prima Mersenne pada selang eksponen [P, 2P] bersifat konstan (≈ 2 setelah koreksi kongruensi) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspektasi E(jumlah M_p prima dengan p ∈ [P, 2P]) ≈ 2 (pendekatan Wagstaff).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena peluang per eksponen turun sebagai 1/p dan jumlah prima di [P, 2P] tumbuh sebagai P/ln P, perkalian keduanya memberi jumlah harapan per selang diadik yang relatif tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Lihat jarak antar-eksponen besar: dari 13 juta ke 25 juta (p=13.466.917, 20.996.011, 24.036.583: ada 3); dari 25 juta ke 50 juta (30M, 32M, 37M, 42M, 43M: ada 5). Latihan: bandingkan heuristik ini dengan kelangkaan bilangan Fermat F_k = 2^{2^k} + 1.</p>
  <h4>Batas Cakupan</h4><p>Heuristik bukan pembuktian; pertanyaan tak berhingganya prima Mersenne tetap terbuka (Buku 39).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 04 (kepadatan prima umum) dengan keluarga eksponensial Mersenne.</p>
  <h4>Kesalahan umum</h4><p>Mengutip heuristik Wagstaff sebagai bukti deduktif ketakterhinggaan bilangan sempurna genap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Struktur Bilangan Fermat dan Kontras dengan Mersenne</h2></summary>

<p><strong>Catatan:</strong> Bab ringkas ini membandingkan keluarga 2^n + 1 (bilangan Fermat F_k = 2^{2^k} + 1) dengan keluarga 2^n − 1 (Mersenne), menegaskan syarat pangkat dua serta kontras faktorisasinya.</p>

  <details>
  <summary><h3>A. Syarat perlu: jika 2^n + 1 prima maka n = 2^k</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kontraposisi aljabar bahwa bila n memiliki faktor ganjil m ≥ 3 (n = 2^k m), maka 2^{2^k} + 1 membagi 2^n + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memfaktorkan 2^n + 1 setiap kali n mempunyai pembagi ganjil lebih dari 1.</p>
  <h4>Poin bahasan</h4><p>Identitas x^m + 1 = (x + 1)(x^{m−1} − x^{m−2} + ... + 1) untuk m ganjil; definisi F_k = 2^{2^k} + 1 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n = ab dengan b ≥ 3 ganjil, maka (2^a + 1) | (2^{ab} + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dengan Mersenne: pada 2^n − 1 eksponen n wajib prima; pada 2^n + 1 eksponen n wajib berupa pangkat dua 2^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6 = 2·3: 2^6 + 1 = 65 = (2^2 + 1)(2^4 − 2^2 + 1) = 5·13. Untuk n = 12 = 4·3: 2^{12} + 1 = 4.097 = 17·241. Latihan: faktorkan 2^{10} + 1 = 1.025 dan 2^{20} + 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat konstruksi poligon beraturan Gauss–Wantzel secara luas.</p>
  <h4>Keterkaitan</h4><p>Memberi kontras aljabar yang tajam terhadap Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan identitas x^m + 1 pada m genap (misalnya 2^4 + 1 = 17 tidak habis dibagi 2^2 + 1 = 5).</p>
  </details>

  <details>
  <summary><h3>B. Bilangan Fermat F_0–F_4 dan faktorisasi Euler atas F_5</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji lima bilangan Fermat prima yang diketahui (3, 5, 17, 257, 65.537) dan pembuktian elegan Euler (1732) bahwa 641 membagi F_5 = 4.294.967.297.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan 641 | (2^{32} + 1) secara manual dalam 4 baris tanpa melakukan pembagian panjang.</p>
  <h4>Poin bahasan</h4><p>Trik Euler: 641 = 5·2^7 + 1 = 5^4 + 2^4 ⇒ 5·2^7 ≡ −1 (mod 641) ⇒ 5^4·2^{28} ≡ 1 ⇒ (−2^4)·2^{28} ≡ 1 ⇒ 2^{32} + 1 ≡ 0 (mod 641) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>F_k = 2^{2^k} + 1; F_0=3, F_1=5, F_2=17, F_3=257, F_4=65.537; F_5 = 641 × 6.700.417.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian 641 | F_5: tulis 641 = 640 + 1 = 5·2^7 + 1 dan 641 = 625 + 16 = 5^4 + 2^4; eliminasi 5^4 menggunakan kongruensi modulo 641.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi numerik: 5·128 = 640 ≡ −1 (mod 641); pangkatkan 4: 625·2^{28} ≡ 1 (mod 641); karena 625 = 641 − 16 ≡ −2^4, diperoleh −2^{32} ≡ 1 (mod 641) yaitu 641 | F_5. Latihan: verifikasi identitas rekursi F_0 · F_1 · ... · F_{k−1} = F_k − 2 untuk k = 1, 2, 3, 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji Pépin untuk F_k yang lebih besar.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan kegagalan dugaan Fermat dengan kesalahan daftar Mersenne (Bab 6B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap F_5 prima karena 5 prima (mengikuti kesesatan logika Fermat sendiri).</p>
  </details>

  <details>
  <summary><h3>C. Sifat koprima berpasangan fpb(F_m, F_n) = 1 dan bukti Goldbach</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas F_n − 2 = Π_{k=0}^{n−1} F_k dan memakainya untuk membuktikan seluruh bilangan Fermat saling koprima berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan fpb(F_m, F_n) = 1 untuk m ≠ n dalam tiga baris.</p>
  <h4>Poin bahasan</h4><p>Induksi F_{n+1} − 2 = 2^{2^{n+1}} − 1 = (2^{2^n} − 1)(2^{2^n} + 1) = (F_n − 2)F_n; konsekuensi bahwa setiap pembagi prima bersama d | F_m, F_n (m kurang dari n) wajib membagi 2, padahal F_m ganjil (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 0 ≤ m kurang dari n: fpb(F_m, F_n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: jika d | F_m dan d | F_n, karena F_m membagi F_n − 2, maka d | (F_n − (F_n − 2)) = 2. Karena F_m selalu ganjil, maka d = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek m=1, n=3: F_1 = 5, F_3 = 257, dan F_0·F_1·F_2 = 3·5·17 = 255 = 257 − 2, sehingga fpb(5, 257) = 1. Latihan: gunakan sifat ini untuk mengulangi bukti Goldbach bahwa ada tak berhingga banyak bilangan prima.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyinggung bukti Goldbach sebagai kaitan singkat ke Buku 02.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat fpb Mersenne (Bab 5E) dengan analognya pada bilangan Fermat.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan fpb(F_m, F_n) = F_{fpb(m,n)} (keliru: F_m dan F_n selalu koprima untuk m ≠ n, bahkan bila m | n).</p>
  </details>

  <details>
  <summary><h3>D. Bentuk faktor prima F_n: teorema Euler-Lucas q = k·2^{n+2} + 1</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan dan menerapkan bentuk ketat faktor pembagi prima bilangan Fermat (q ≡ 1 mod 2^{n+1}, diperkuat Lucas menjadi mod 2^{n+2}).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menemukan kandidat faktor terkecil dari F_5 = 641 menggunakan bentuk k·2^7 + 1.</p>
  <h4>Poin bahasan</h4><p>Dari 2^{2^n} ≡ −1 (mod q) diperoleh 2^{2^{n+1}} ≡ 1 (mod q) sehingga ordo_q(2) = 2^{n+1} ⇒ 2^{n+1} | (q − 1); karena n ≥ 2, q ≡ 1 (mod 8) sehingga (2/q) = 1 menaikkan pangkat ke 2^{n+2} | (q − 1) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 2 dan q prima pembagi F_n: q = k · 2^{n+2} + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk F_5 (n = 5): 2^{5+2} = 128, sehingga kandidat berbentuk 128k + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji k = 1..5 pada 128k + 1: k=1 → 129 (÷3), k=2 → 257 (prima, tak membagi), k=3 → 385 (÷5), k=4 → 513 (÷3), k=5 → 641 (prima, membagi F_5). Hanya butuh dua pembagian prima untuk menemukan 641! Latihan: cari faktor pertama F_6 menggunakan bentuk 256k + 1.</p>
  <h4>Batas Cakupan</h4><p>Bukti langkah penajaman 2^{n+1} ke 2^{n+2} memakai residu kuadratik (Rumpun 04).</p>
  <h4>Keterkaitan</h4><p>Paralel langsung dengan teorema q = 2kp + 1 untuk Mersenne di Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 2^{n+2} untuk n = 0 atau n = 1 (pada F_0 = 3 dan F_1 = 5, 2^{n+2} terlalu besar).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan banding: Mersenne versus Fermat</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks perbandingan lengkap antara M_n dan F_k dari definisi, syarat eksponen, bentuk faktor prima, sifat fpb, hingga rekor prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa bilangan Mersenne jauh lebih produktif menghasilkan prima daripada bilangan Fermat.</p>
  <h4>Poin bahasan</h4><p>Perbandingan laju pertumbuhan eksponensial (2^p) vs eksponensial ganda (2^{2^k}); peluang heuristik 1/p vs 1/2^k sehingga Σ 1/2^k konvergen (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>M_p ~ 2^p (jumlah kandidat ≤ X tumbuh sebagai ln X / ln ln X); F_k ~ 2^{2^k} (jumlah kandidat ≤ X tumbuh sebagai ln ln X).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah heuristik prima total: Σ 1/p divergen (sehingga diduga tak berhingga prima Mersenne), sedangkan Σ 1/2^k konvergen (sehingga diduga hanya berhingga prima Fermat).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada batas raksasa X = 10^{1000}, ada puluhan kandidat Mersenne prima, namun hanya 12 bilangan Fermat (F_0 sampai F_11, dan F_5–F_11 semuanya sudah terbukti komposit). Latihan: susun tabel perbandingan 6 atribut antara M_n dan F_k.</p>
  <h4>Batas Cakupan</h4><p>Kedua dugaan jumlah prima tersebut tetap berstatus terbuka (Buku 39).</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan dua keluarga bilangan berbasis pangkat dua yang paling terkenal di teori bilangan.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan syarat eksponen Mersenne (prima) dan Fermat (pangkat dua).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kondisi Perlu Bilangan Sempurna Ganjil (Euler)</h2></summary>

<p><strong>Catatan:</strong> Meskipun belum diketahui apakah bilangan sempurna ganjil ada, Leonhard Euler berhasil membuktikan syarat struktural yang sangat ketat. Bab ini menurunkan bentuk Euler dan beberapa batas bawah klasik yang telah terbukti.</p>

  <details>
  <summary><h3>A. Teorema bentuk Euler: n = p^a m² dengan p ≡ a ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema klasik Euler tentang struktur kanonik setiap bilangan sempurna ganjil yang mungkin ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa tepat satu faktor prima n berpangkat ganjil dan memenuhi p ≡ a ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Substitusi n ganjil ke σ(n) = 2n: karena 2 || 2n, maka tepat satu faktor σ(p_i^{a_i}) bernilai ≡ 2 (mod 4), sedangkan semua faktor lain wajib ganjil (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n bilangan sempurna ganjil, maka n = p^a m² dengan p prima ganjil, fpb(p, m) = 1, p ≡ 1 (mod 4), dan a ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis modulo 4 pada σ(p^a) = 1 + p + ... + p^a: jika p ≡ 3 (mod 4), nilai σ(p^a) bergantian 1, 0, 1, 0 (tak pernah ≡ 2 mod 4). Jika p ≡ 1 (mod 4), σ(p^a) ≡ a + 1 (mod 4), sehingga ≡ 2 (mod 4) memaksa a ≡ 1 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan syarat ini, bilangan seperti 3·5²·7² = 3.675 atau 13³·5² langsung gugur karena p = 3 ≡ 3 (mod 4) atau a = 3 ≡ 3 (mod 4). Latihan: uji apakah n = 5¹·3²·7² memenuhi syarat bentuk Euler lalu hitung σ(n) dibanding 2n.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim eksistensi maupun ketiadaan bilangan sempurna ganjil (masalah terbuka tertua matematika, Buku 39).</p>
  <h4>Keterkaitan</h4><p>Menggunakan sifat paritas σ(p^a) yang sudah dibangun pada Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa p^a hanya boleh memiliki a = 1 (sebenarnya a bisa 1, 5, 9, 13, ... yaitu a ≡ 1 mod 4).</p>
  </details>

  <details>
  <summary><h3>B. Mengapa bilangan sempurna ganjil tidak bisa punya ≤ 2 faktor prima</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan menggunakan batas atas indeks kelimpahan I(n) bahwa setiap bilangan sempurna ganjil wajib memiliki setidaknya 3 faktor prima berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan I(p^a q^b) kurang dari 2 untuk semua prima ganjil berbeda p, q.</p>
  <h4>Poin bahasan</h4><p>Batas atas I(p^a) kurang dari p/(p−1); kasus terburuk dua prima ganjil terkecil adalah p = 3, q = 5 yang memberi I(n) kurang dari (3/2)(5/4) = 15/8 = 1,875 kurang dari 2 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 3 ≤ p kurang dari q: I(p^a q^b) kurang dari (p/(p−1)) · (q/(q−1)) ≤ (3/2)(5/4) = 1,875 kurang dari 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan sifat monoton turun fungsi f(p) = p/(p−1) = 1 + 1/(p−1): semakin besar prima p, semakin kecil f(p). Jadi kasus terbesar selalu dicapai pada pasangan terkecil (3, 5).</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan jika digabung dengan syarat Euler (p ≡ 1 mod 4, terkecil p = 5) dan q = 3: I(n) kurang dari (5/4)(3/2) = 1,875. Untuk tiga prima ganjil (3, 5, 7): I(n) kurang dari (3/2)(5/4)(7/6) = 35/16 = 2,1875 lebih dari 2, sehingga mulai mungkin! Latihan: buktikan bahwa jika 3 ∤ n, maka n harus punya sedikitnya 4 faktor prima berbeda.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan batas 3 faktor prima berbeda (batas modern Nielsen 2015 yaitu ≥ 10 faktor prima hanya dirujuk di Subbab 8D).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode batas indeks kelimpahan Bab 3B ke masalah terbuka terkenal.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya eksponen kecil (a = 1, b = 1) padahal batas p/(p−1) bekerja untuk seluruh a, b ≥ 1 sekaligus.</p>
  </details>

  <details>
  <summary><h3>C. Bukti bahwa jika 3 ∤ n maka ω(n) ≥ 4 (bahkan ≥ 7)</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat batas bawah jumlah faktor prima berbeda ω(n) ketika faktor terkecil n adalah 5 atau lebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan dengan batas p/(p−1) bahwa 3 ∤ n memaksa ω(n) ≥ 7.</p>
  <h4>Poin bahasan</h4><p>Untuk 3 ∤ n, tiga prima ganjil terkecil adalah 5, 7, 11 yang memberi I(n) kurang dari (5/4)(7/6)(11/10) = 77/48 ≈ 1,604 kurang dari 2 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan 6 prima terkecil (5, 7, 11, 13, 17, 19): produk p/(p−1) ≈ 1,949 kurang dari 2 ⇒ ω(n) ≥ 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung hasil kali berurutan f(p_i) = p_i/(p_i − 1) mulai dari p = 5 sampai hasil kalinya untuk pertama kali melampaui 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 5 prima (5, 7, 11, 13, 17): 1,8465 kurang dari 2; uji 6 prima (+19): 1,9490 kurang dari 2; uji 7 prima (+23): 2,0376 lebih dari 2! Jadi bila 3 ∤ n, n wajib memiliki setidaknya 7 faktor prima berbeda. Latihan: hitung ω(n) minimal jika 3 ∤ n dan 5 ∤ n.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pembatasan 3-adik tambahan oleh Sylvester (1888).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kekuatan dramatis pertidaksamaan elementer p/(p−1).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa 5, 7, 11, 13, 17, 19 semuanya masih bisa ditolak hanya dengan aritmetika pecahan sederhana.</p>
  </details>

  <details>
  <summary><h3>D. Batas Touchard: n ≡ 1 (mod 12) atau n ≡ 9 (mod 36)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan teorema Touchard (1953) beserta rangkuman singkat batas komputasi modern (n lebih dari 10^{1500} dan ω(n) ≥ 10) sebagai konteks riset mutakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan makna syarat kongruensi Touchard terhadap kandidat bilangan sempurna ganjil.</p>
  <h4>Poin bahasan</h4><p>Teorema Touchard (1953): setiap bilangan sempurna ganjil memenuhi n ≡ 1 (mod 12) atau n ≡ 9 (mod 36); hasil komputasi modern Ochem–Rao (2012): n lebih dari 10^{1500} dan Nielsen (2015): ω(n) ≥ 10 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>n ≡ 1 (mod 12) ∨ n ≡ 9 (mod 36) (setara 3 ∤ n → n ≡ 1 mod 12; 3 | n → n ≡ 9 mod 36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi dengan bentuk Euler: karena n = p^a m² dengan p ≡ a ≡ 1 (mod 4) dan m ganjil (m² ≡ 1 mod 8), maka otomatis n ≡ 1 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh uji: angka 945 (berlimpah ganjil terkecil) memenuhi 945 = 26·36 + 9 ≡ 9 (mod 36) dan 945 ≡ 1 (mod 4). Latihan: periksa apakah bilangan berbentuk 3²·5·7² = 2.205 memenuhi syarat Touchard dan Euler.</p>
  <h4>Batas Cakupan</h4><p>Bukti analitik Ochem–Rao (2012) tidak disajikan; dicatat sebagai informasi referensi mutakhir.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan terhadap riset terbuka Buku 39.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas n lebih dari 10^{1500} sebagai bukti bahwa bilangan sempurna ganjil tidak ada.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan syarat perlu dan jebakan bukti palsu</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa 5 syarat wajib bagi bilangan sempurna ganjil untuk membantu pembaca mengaudit klaim atau 'bukti' populer yang beredar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengidentifikasi di mana sebuah contoh kandidat gagal memenuhi syarat Euler atau batas indeks kelimpahan.</p>
  <h4>Poin bahasan</h4><p>Lima saringan wajib: (1) Euler p^a m² dengan p ≡ a ≡ 1 mod 4; (2) Touchard 1 mod 12 atau 9 mod 36; (3) σ(n) = 2n; (4) ω(n) ≥ 3 (elementer) / ≥ 10 (Nielsen); (5) I(n) = 2 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Kandidat n lolos saringan dasar ⇔ (1) ∧ (2) ∧ (3) ∧ (4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: cek (1) faktorisasi eksponen ganjil tunggal; cek (2) residu mod 12/36; cek (4) banyak prima berbeda; baru hitung σ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 5 · 3² · 7² · 11² = 267.025: memenuhi (1) p=5, a=1; memenuhi (2) 267.025 mod 36 = 9; tetapi gagal (3) karena σ(5)·σ(9)·σ(49)·σ(121) = 6·13·57·133 = 591.318 ≠ 534.050 (berlimpah!). Latihan: buat satu kandidat yang memenuhi (1) dan (2) lalu cek indeks kelimpahannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode lanjutan faktorisasi Descartes (spoof odd perfect number 198.585.576.189).</p>
  <h4>Keterkaitan</h4><p>Menutup kajian bilangan sempurna ganjil dengan ketelitian audit matematis.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa memenuhi syarat Euler dan Touchard sudah cukup untuk menjadi bilangan sempurna ganjil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bilangan Persahabatan (Amicable Numbers)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas kondisi titik tetap s(n) = n menjadi siklus panjang dua: s(m) = n dan s(n) = m (m ≠ n), lengkap dengan aturan konstruksi klasik Thabit ibn Qurra (abad ke-9) dan perumuman Euler.</p>

  <details>
  <summary><h3>A. Definisi pasangan persahabatan dan pasangan klasik (220, 284)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bilangan persahabatan secara ekuivalen memakai s(n) maupun σ(n), lalu memverifikasi pasangan tertua (220, 284) dari aliran Pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan secara cepat bahwa dua bilangan membentuk pasangan persahabatan menggunakan rumus σ(m) = σ(n) = m + n.</p>
  <h4>Poin bahasan</h4><p>Definisi s(m) = n, s(n) = m (m ≠ n); ekuivalensi σ(m) = σ(n) = m + n; verifikasi (220, 284) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan (m, n) dengan m ≠ n bersahabat ⇔ σ(m) = σ(n) = m + n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) Faktorkan m dan n; (2) Hitung σ(m) dan σ(n) lewat rumus multiplikatif; (3) Pastikan σ(m) = σ(n) = m + n.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji (220, 284): 220 = 2²·5·11 ⇒ σ(220) = 7·6·12 = 504; 284 = 2²·71 ⇒ σ(284) = 7·72 = 504; dan 220 + 284 = 504! Jadi (220, 284) bersahabat. Latihan: verifikasi pasangan kedua terkecil (1.184, 1.210) yang ditemukan Niccolò Paganini (1867).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klaim numerologi/talisman historis di luar konteks sejarah matematika.</p>
  <h4>Keterkaitan</h4><p>Menggunakan identitas s(n) = σ(n) − n dari Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek syarat m ≠ n sehingga keliru memasukkan bilangan sempurna (n, n) sebagai pasangan persahabatan.</p>
  </details>

  <details>
  <summary><h3>B. Aturan Thabit ibn Qurra (abad ke-9) dan pembuktiannya</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema konstruksi terkenal Thabit ibn Qurra untuk membangkitkan pasangan persahabatan genap dari tiga bilangan prima simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa bila p = 3·2^{n−1} − 1, q = 3·2^n − 1, r = 9·2^{2n−1} − 1 semuanya prima (n ≥ 2), maka (2^n pq, 2^n r) bersahabat.</p>
  <h4>Poin bahasan</h4><p>Verifikasi aljabar σ(2^n pq) = (2^{n+1} − 1)(3·2^{n−1})(3·2^n) = (2^{n+1} − 1)·9·2^{2n−1} = σ(2^n r) = 2^n pq + 2^n r (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 2: p = 3·2^{n−1} − 1, q = 3·2^n − 1, r = 9·2^{2n−1} − 1 semuanya prima ⇒ (2^n pq, 2^n r) bersahabat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa juga bahwa p, q, r semuanya ganjil dan p ≠ q (jelas karena n ≥ 2), sehingga fpb(2^n, p, q) = 1 dan sifat multiplikatif σ sah digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 2: p = 5, q = 11, r = 71 (semua prima) → pasangan (4·5·11, 4·71) = (220, 284). Uji n = 4: p = 23, q = 47, r = 1.151 (semua prima) → pasangan (16·23·47, 16·1.151) = (17.296, 18.416). Latihan: uji n = 3 dan n = 7.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini tidak menghasilkan semua pasangan (misalnya melewatkan (1.184, 1.210)).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keanggunan pembuktian aljabar fungsi σ untuk konstruksi multi-prima.</p>
  <h4>Kesalahan umum</h4><p>Mengira aturan Thabit berlaku untuk n = 1 (untuk n = 1, p = 2 genap sehingga fpb(2^1, p) ≠ 1 dan sifat multiplikatif gagal).</p>
  </details>

  <details>
  <summary><h3>C. Perumuman Euler untuk pasangan persahabatan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aturan Euler (1747) yang memperumum Thabit ibn Qurra dengan memperkenalkan parameter kedua m (n lebih dari m lebih dari 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menunjukkan bahwa aturan Thabit adalah kasus khusus aturan Euler saat m = n − 1.</p>
  <h4>Poin bahasan</h4><p>Aturan Euler: p = (2^{n−m}+1)·2^m − 1, q = (2^{n−m}+1)·2^n − 1, r = (2^{n−m}+1)²·2^{m+n} − 1 semuanya prima ⇒ (2^n pq, 2^n r) bersahabat (Pomerance, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi m = n − 1 menghasilkan pengali 2^{n−(n−1)} + 1 = 3, tepat kembali ke aturan Thabit ibn Qurra.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa untuk (m, n) = (1, 8), pengali adalah 2^7 + 1 = 129, yang menghasilkan pasangan (2^8 · 257 · 33.023, 2^8 · 8.520.191).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi kesamaan σ(2^n pq) = σ(2^n r): dengan c = 2^{n−m} + 1, p+1 = c·2^m, q+1 = c·2^n, r+1 = c²·2^{m+n}, maka (p+1)(q+1) = r+1 secara identik. Latihan: hitung nilai (p, q, r) untuk (m, n) = (1, 8).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Borho (1972) tingkat riset.</p>
  <h4>Keterkaitan</h4><p>Memperluas langsung Bab 9B dengan satu parameter tambahan.</p>
  <h4>Kesalahan umum</h4><p>Lupa mensyaratkan n lebih dari m lebih dari 0 sehingga p = q atau pengali menjadi tidak bulat.</p>
  </details>

  <details>
  <summary><h3>D. Pasangan persahabatan ganjil pertama dan ketidakteraturan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pasangan persahabatan ganjil terkecil (12.285, 14.595) yang ditemukan Euler serta membandingkannya dengan misteri bilangan sempurna ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi bahwa (12.285, 14.595) adalah pasangan ganjil bersahabat menggunakan faktorisasi prima.</p>
  <h4>Poin bahasan</h4><p>Kontras tajam: belum satu pun bilangan sempurna ganjil ditemukan, tetapi jutaan pasangan persahabatan diketahui dan banyak yang ganjil, dimulai dari (12.285, 14.595) dan (69.615, 87.633) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>12.285 = 3³ · 5 · 7 · 13; 14.595 = 3 · 5 · 7 · 139.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung σ(12.285) = 40·6·8·14 = 26.880; hitung σ(14.595) = 4·6·8·140 = 26.880; cek 12.285 + 14.595 = 26.880.</p>
  <h4>Contoh &amp; latihan</h4><p>Terlihat jelas bahwa ketiga angka sama persis (26.880), membuktikan pasangan ganjil bersahabat benar-benar ada! Latihan: faktorkan dan verifikasi pasangan ganjil (69.615, 87.633) atau hitung I(12.285) = 26.880/12.285.</p>
  <h4>Batas Cakupan</h4><p>Masalah apakah pasangan persahabatan berjumlah tak berhingga dan apakah ada pasangan koprima fpb(m, n) = 1 tetap terbuka.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan kelangkaan 1-siklus ganjil (Bab 8) dengan keberadaan 2-siklus ganjil (Bab 9D).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa aturan Thabit dan Euler dapat menghasilkan pasangan persahabatan ganjil (keduanya selalu memuat faktor 2^n dengan n ≥ 2).</p>
  </details>

  <details>
  <summary><h3>E. Kepadatan nol dan studi kasus pasangan (1.184, 1.210)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa meskipun jutaan pasangan telah ditemukan, himpunan bilangan persahabatan memiliki kerapatan alami nol (Erdős, 1955).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguraikan mengapa pasangan (1.184, 1.210) luput dari seluruh matematikawan sebelum 1867.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi 1.184 = 2⁵ · 37 dan 1.210 = 2 · 5 · 11²; keduanya tidak memiliki pangkat dua yang sama (2⁵ vs 2¹), sehingga bukan pasangan 'reguler' dan gagal tertangkap aturan Thabit maupun Euler (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>σ(1.184) = 63 · 38 = 2.394; σ(1.210) = 3 · 6 · 133 = 2.394; 1.184 + 1.210 = 2.394.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek definisi pasangan reguler: fpb(m, n) = g dengan m = gM, n = gN, fpb(g, M) = fpb(g, N) = 1. Pada (1.184, 1.210), g = 2 namun M = 592 masih genap sehingga tidak reguler.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan: pada (220, 284), g = 4, M = 55, N = 71 (keduanya ganjil → reguler). Pada (1.184, 1.210), pangkat 2 berbeda (32 vs 2) sehingga berada di luar semua keluarga aturan Thabit/Euler. Latihan: periksa apakah (2.620, 2.924) bersifat reguler atau tidak.</p>
  <h4>Batas Cakupan</h4><p>Bukti analitik Erdős (1955) bahwa A(x) = o(x) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengajarkan batas cakupan metode konstruktif aljabar terhadap fenomena teori bilangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa aturan Thabit dan Euler mencakup semua pasangan persahabatan genap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Bilangan Ramah (Sociable) dan Klasifikasi Aliquot</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperumum konsep bilangan sempurna (siklus-1) dan persahabatan (siklus-2) ke dalam siklus-k (bilangan ramah/sociable) serta konsep bilangan bertunangan (betrothed/quasi-amicable).</p>

  <details>
  <summary><h3>A. Siklus aliquot dan bilangan ramah (sociable numbers)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bilangan ramah orde k sebagai siklus tertutup panjang k di bawah iterasi fungsi aliquot s(n) = σ(n) − n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menelusuri langkah iterasi siklus-5 Poulet (12.496) atau siklus-4 (1.264.460).</p>
  <h4>Poin bahasan</h4><p>Iterasi s(n_1) = n_2, ..., s(n_k) = n_1; penemuan Poulet (1918) tentang siklus-5 dimulai dari 12.496 dan siklus-28 dimulai dari 14.316 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus-k: s^k(n_1) = n_1 dengan k terkecil; k=1 sempurna, k=2 persahabatan, k ≥ 3 ramah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi satu langkah siklus s(a) = b: faktorkan a, hitung σ(a) dengan rumus multiplikatif, kurangi a, dan cocokkan dengan b.</p>
  <h4>Contoh &amp; latihan</h4><p>Siklus-5 Poulet: 12.496 → 14.288 → 15.472 → 14.536 → 14.264 → 12.496. Cek langkah 1: 12.496 = 2⁴·11·71 ⇒ σ = 31·12·72 = 26.784 ⇒ s(12.496) = 26.784 − 12.496 = 14.288! Latihan: verifikasi langkah kedua 14.288 → 15.472 (14.288 = 2⁴·19·47).</p>
  <h4>Batas Cakupan</h4><p>Belum ada siklus panjang 3 (crowd) yang pernah ditemukan; tidak dibahas spekulasi keberadaannya.</p>
  <h4>Keterkaitan</h4><p>Memperumum secara mulus Bab 4 (k=1) dan Bab 9 (k=2).</p>
  <h4>Kesalahan umum</h4><p>Menyebut barisan yang berakhir di 1 (seperti 12 → 16 → 15 → 9 → 4 → 3 → 1 → 0) sebagai bilangan ramah.</p>
  </details>

  <details>
  <summary><h3>B. Bilangan ramah orde 4 dan dominasi panjang siklus genap</h3></summary>
  <p><strong>Catatan:</strong> Meninjau fakta empiris bahwa selain siklus-5 Poulet dan siklus-28, hampir seluruh bilangan ramah yang diketahui memiliki panjang siklus k = 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguji langkah awal dari siklus-4 terkecil (1.264.460).</p>
  <h4>Poin bahasan</h4><p>Siklus-4: 1.264.460 → 1.547.860 → 1.727.636 → 1.305.184 → 1.264.460; pengamatan distribusi panjang siklus oleh peneliti komputer (Pomerance, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>σ(1.264.460) − 1.264.460 = 1.547.860.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek faktorisasi 1.264.460 = 2² · 5 · 17 · 3.719 untuk mempercepat verifikasi σ secara manual atau kalkulator.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung σ(1.264.460) = 7 · 6 · 18 · 3.720 = 2.812.320; kurangi 1.264.460 diperoleh tepat 1.547.860! Latihan: jelaskan mengapa dalam sistem dinamika s(n) suatu titik dengan n = 1 berhenti di 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode heuristik pencarian komputer siklus-4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta siklus-k di Subbab 10A.</p>
  <h4>Kesalahan umum</h4><p>Mengira siklus-3 harus muncul lebih dahulu daripada siklus-4 dan siklus-5 hanya karena 3 lebih kecil.</p>
  </details>

  <details>
  <summary><h3>C. Bilangan bertunangan (betrothed / quasi-amicable)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan varian dekat persahabatan di mana jumlah pembagi sejati masing-masing bilangan sama dengan pasangannya ditambah 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi pasangan bertunangan pertama (48, 75) menggunakan σ(m) = σ(n) = m + n + 1.</p>
  <h4>Poin bahasan</h4><p>Definisi σ(m) = σ(n) = m + n + 1 (atau s(m) = n + 1, s(n) = m + 1); pasangan terkenal (48, 75), (140, 195), (1.050, 1.925) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>(m, n) bertunangan ⇔ σ(m) = σ(n) = m + n + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: hitung σ(m) dan σ(n); periksa apakah keduanya sama dan bernilai tepat m + n + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji (48, 75): 48 = 2⁴·3 ⇒ σ(48) = 31·4 = 124; 75 = 3·5² ⇒ σ(75) = 4·31 = 124; dan 48 + 75 + 1 = 124! Pasangan (140, 195): σ(140) = 7·6·8 = 336, σ(195) = 4·6·14 = 336, dan 140 + 195 + 1 = 336! Latihan: uji pasangan (1.050, 1.925).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas apakah ada pasangan bertunangan berparitas sama (kedua pasangan yang dikenal selalu satu genap, satu ganjil).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan variasi alami persamaan σ(m) = σ(n) dari Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menguji syarat m + n alih-alih m + n + 1 sehingga menolak pasangan (48, 75) secara keliru.</p>
  </details>

  <details>
  <summary><h3>D. Bilangan quasi-perfect dan almost-perfect</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua kelas bilangan yang hanya berjarak ±1 dari kondisi sempurna σ(n) = 2n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa setiap pangkat dua 2^k bersifat almost-perfect.</p>
  <h4>Poin bahasan</h4><p>Almost-perfect: σ(n) = 2n − 1 (termasuk semua 2^k dengan k ≥ 0); quasi-perfect: σ(n) = 2n + 1 (belum ada yang ditemukan) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Almost-perfect: s(n) = n − 1. Quasi-perfect: s(n) = n + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti 2^k almost-perfect: σ(2^k) = 2^{k+1} − 1 = 2(2^k) − 1 untuk semua k ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 1, 2, 4, 8, 16: σ(16) = 31 = 2(16) − 1 (almost-perfect). Catatan: belum ada satu pun bilangan quasi-perfect (s(n) = n + 1) yang pernah ditemukan; bila ada, wajib berupa kuadrat ganjil lebih dari 10^{35}. Latihan: tunjukkan mengapa bilangan quasi-perfect harus merupakan kuadrat sempurna atau dua kali kuadrat sempurna (pakai Bab 2E).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas upaya pencarian komputer quasi-perfect di atas 10^{35}.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan paritas σ(n) (Bab 2E) dengan keluarga dekat bilangan sempurna.</p>
  <h4>Kesalahan umum</h4><p>Menukar definisi almost-perfect (2n − 1) dengan quasi-perfect (2n + 1).</p>
  </details>

  <details>
  <summary><h3>E. Peta hubungan struktural keluarga σ(n) dan s(n)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta sintesis yang menempatkan semua definisi dari Bab 3 hingga Bab 10 dalam satu skema persamaan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan secara presisi syarat aljabar dari 6 kelas bilangan berbasis σ(n).</p>
  <h4>Poin bahasan</h4><p>Ringkasan: kurang (σ kurang dari 2n), sempurna (σ = 2n), berlimpah (σ lebih dari 2n), almost-perfect (2n − 1), quasi-perfect (2n + 1), k-sempurna (kn), persahabatan (σ(m)=σ(n)=m+n), bertunangan (m+n+1) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu bahasa terpadu: klasifikasi menurut nilai σ(n) − 2n atau sistem persamaan atas σ(m), σ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel perbandingan tiga kolom: Nama Kelas, Persamaan/Pertidaksamaan σ, Contoh Terkecil (atau status terbuka).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sempurna → 6; 3-sempurna → 120; persahabatan → (220, 284); bertunangan → (48, 75); siklus-5 ramah → 12.496; almost-perfect → 1; quasi-perfect → belum diketahui. Latihan: klasifikasikan 10 bilangan/pasangan campuran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bilangan superperfect (σ(σ(n)) = 2n) secara panjang di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jeda konsolidasi sebelum beralih ke perilaku dinamika barisan aliquot dan sifat rata-rata Bab 11–18.</p>
  <h4>Kesalahan umum</h4><p>Menghafal nama kelas tanpa mampu menuliskan ekuivalensinya dalam bentuk σ(n).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Barisan Aliquot dan Dinamika Iterasi s(n)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandang s(n) = σ(n) − n sebagai sistem dinamika diskrit pada bilangan bulat positif: bagaimana lintasan dapat berakhir di 0, terjebak dalam siklus, atau diduga tumbuh tak terbatas.</p>

  <details>
  <summary><h3>A. Definisi barisan aliquot a_0 = n, a_{k+1} = s(a_k)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan lintasan aliquot untuk bilangan kecil dan mengklasifikasikan tiga perilaku akhirnya (terminating, periodic, atau open).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung lintasan aliquot lengkap untuk bilangan awal n ≤ 30.</p>
  <h4>Poin bahasan</h4><p>Rekurensi a_{k+1} = s(a_k) dengan s(0) = 0; lintasan berakhir di prima → 1 → 0 atau masuk siklus sempurna/persahabatan/ramah (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>A(n) = (a_0, a_1, a_2, ...) dengan a_0 = n, a_{k+1} = σ(a_k) − a_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung langkah demi langkah: faktorkan a_k, cari s(a_k), berhenti jika mencapai 0 (terminasi) atau mengulang angka yang sudah muncul (siklus).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12: 12 → 16 → 15 → 9 → 4 → 3 → 1 → 0 (terminasi panjang 7). Untuk n = 25: 25 → 6 → 6 → ... (masuk bilangan sempurna 6). Untuk n = 95: 95 → 25 → 6 → ... Latihan: hitung lintasan aliquot lengkap untuk n = 18, 24, dan 30.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung lintasan panjang seperti bilangan Lehmer Five (n = 276).</p>
  <h4>Keterkaitan</h4><p>Menggunakan fungsi s(n) (Bab 2C) sebagai operator iterasi dinamis.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan iterasi setelah mencapai s(p) = 1 ke s(1) dengan anggapan s(1) = 1 (yang benar s(1) = 0 karena 1 tidak punya pembagi sejati).</p>
  </details>

  <details>
  <summary><h3>B. Kasus terkenal tak terpecahkan: lintasan n = 276 (Lehmer Five)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual misteri lintasan aliquot dimulai dari 276 serta konjektur Catalan–Dickson versus hipotesis Guy–Selfridge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan dua skenario bersaing bagi masa depan lintasan aliquot n = 276.</p>
  <h4>Poin bahasan</h4><p>Lima bilangan terkecil di bawah 1.000 yang nasibnya belum diketahui (Lehmer Five): 276, 552, 564, 660, 966; konjektur Catalan–Dickson (semua berakhir/berulang) vs Guy–Selfridge (banyak lintasan genap tak terbatas) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>a_0 = 276 → 396 → 696 → 1.104 → 1.872 → 3.770 → ...</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati lonjakan ukuran suku pada lintasan 276: hampir setiap langkah menaikkan nilai suku karena munculnya kelipatan 6 atau 12 (yang berindeks kelimpahan tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung 3 langkah pertama untuk n = 276: 276 = 2²·3·23 ⇒ σ = 7·4·24 = 672 ⇒ s(276) = 396; 396 = 2²·3²·11 ⇒ σ = 7·13·12 = 1.092 ⇒ s(396) = 696; 696 = 2³·3·29 ⇒ σ = 15·4·30 = 1.800 ⇒ s(696) = 1.104! Latihan: hitung dua langkah berikutnya dari 1.104.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim penyelesaian konjektur Catalan–Dickson (masih terbuka, Buku 39).</p>
  <h4>Keterkaitan</h4><p>Memberi contoh konkret mengapa iterasi fungsi aritmetik sederhana dapat melahirkan masalah sangat dalam.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila sebuah lintasan naik selama 100 langkah maka pasti naik selamanya (banyak lintasan naik jutaan kali lalu tiba-tiba jatuh ke prima).</p>
  </details>

  <details>
  <summary><h3>C. Bilangan tak tersentuh (untouchable numbers)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan himpunan bilangan bulat positif yang tidak pernah menjadi nilai s(m) untuk bilangan m mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa semua bilangan ganjil dari 1 hingga 50 kecuali 5 dan beberapa contoh kecil dapat dibentuk sebagai s(m).</p>
  <h4>Poin bahasan</h4><p>Definisi untouchable: tidak ada m ∈ Z_+ dengan s(m) = n; daftar awal {2, 5, 52, 88, 96, 120, 124, ...}; catatan s(2) = 1, s(4) = 3, s(p) = 1 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>n untouchable ⇔ s^{−1}({n}) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan n bukan untouchable, cukup tunjukkan satu contoh m dengan s(m) = n; misalnya untuk bilangan ganjil n = p + q + 1 (p ≠ q prima), m = pq memberi s(pq) = p + q + 1 = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apakah 11 untouchable? Coba pq = 3·7 = 21: s(21) = 1 + 3 + 7 = 11 ⇒ bukan untouchable! Apakah 5 untouchable? Cek semua m dengan s(m) = 5: prima memberi 1; m = p² memberi p + 1 ⇒ p = 4 (gagal); m = pq memberi p + q = 4 (gagal untuk p ≠ q prima). Jadi 5 untouchable! Latihan: tunjukkan 7, 9, dan 13 bukan untouchable.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema Erdős (1973) bahwa bilangan untouchable berjumlah tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan citra (range) fungsi s(n) kembali dengan teorema Goldbach untuk bilangan ganjil.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka 1 untouchable (padahal s(p) = 1 untuk setiap prima p).</p>
  </details>

  <details>
  <summary><h3>D. Mengapa bilangan kelipatan 6 cenderung mendorong lintasan naik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis secara kuantitatif alasan bilangan genap yang habis dibagi 3 memiliki faktor pengali rata-rata s(n)/n ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung batas bawah rasio s(n)/n untuk setiap bilangan berbentuk 6k.</p>
  <h4>Poin bahasan</h4><p>Karena 6 adalah bilangan sempurna (I(6) = 2), setiap kelipatan sejati 6k (k ≥ 2) adalah berlimpah sehingga s(6k) lebih dari 6k (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 6 | n dan n ≥ 12, maka s(n) lebih dari n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat 'driver' (seperti faktor 2^a · 3 dengan a kecil yang bertahan dari satu langkah ke langkah berikutnya) dalam lintasan aliquot.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan 276 → 396 → 696 → 1.104 → 1.872, seluruh suku habis dibagi 12 (= 2²·3), sehingga setiap suku selalu bersifat berlimpah dan mendorong nilai suku berikutnya naik! Latihan: buktikan bahwa jika 12 | n, maka s(n) ≥ (4/3)n + 1.</p>
  <h4>Batas Cakupan</h4><p>Analisis probabilistik transisi 'driver' Guy–Selfridge hanya diuraikan secara intuitif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat pewarisan kelimpahan Bab 3A langsung dengan dinamika lintasan Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan s(6k) selalu tetap habis dibagi 6 (misalnya 6·3 = 18 memiliki s(18) = 21 ganjil).</p>
  </details>

  <details>
  <summary><h3>E. Pra-citra (preimage) fungsi s(n) dan solusi tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus di mana sebuah bilangan n memiliki tepat satu atau beberapa pra-citra m dengan s(m) = n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menemukan semua solusi m dari s(m) = 10 atau s(m) = 12.</p>
  <h4>Poin bahasan</h4><p>Kasus pra-citra tak berhingga: s^{−1}(1) = P (seluruh prima); kasus berhingga untuk n ≥ 2; hubungan dengan jumlah cara menulis n − 1 = p + q (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi s(m) = n dengan m = pq (p ≠ q prima) tepat berkorespondensi dengan partisi Goldbach n − 1 = p + q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas pencarian untuk m dengan s(m) = n (n ≥ 2): tidak ada prima; uji m = p² (cek p = n − 1 prima); uji m = pq (p ≠ q prima dengan p + q = n − 1); lalu uji m ≤ (n − 1)² dengan ≥ 3 faktor prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari semua m dengan s(m) = 6: m = p² ⇒ p = 5 (m = 25); m = pq ⇒ p + q = 5 ⇒ {2, 3} (m = 6). Tidak ada solusi lain! Jadi s^{−1}(6) = {6, 25}. Latihan: temukan seluruh himpunan pra-citra s^{−1}(8) dan s^{−1}(10).</p>
  <h4>Batas Cakupan</h4><p>Algoritma inversi umum σ^{−1}(N) dibahas terpisah pada studi kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memakai pemahaman struktural σ(n) untuk menyelesaikan persamaan balik sederhana.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa solusi m = p² ketika mencari pra-citra bilangan n di mana n − 1 kebetulan prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Batas Bawah dan Atas untuk τ(n) dan σ(n)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji seberapa kecil dan seberapa besar nilai τ(n) dan σ(n) dapat berayun untuk suatu n besar, dari batas bawah trivial hingga batas pertumbuhan √n dan n ln ln n.</p>

  <details>
  <summary><h3>A. Batas atas elementer τ(n) ≤ 2√n</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas atas klasik dan super-sederhana τ(n) ≤ 2√n untuk seluruh bilangan bulat positif n ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan τ(n) ≤ 2√n dari pemasangan pembagi (d, n/d).</p>
  <h4>Poin bahasan</h4><p>Untuk setiap pasangan pembagi {d, n/d}, salah satunya wajib ≤ √n; dalam [1, ⌊√n⌋] terdapat paling banyak √n bilangan bulat, sehingga total pembagi ≤ 2√n (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>∀ n ≥ 1: τ(n) ≤ 2√n (bahkan τ(n) kurang dari 2√n bila n bukan kuadrat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti 3 baris: misalkan D_1 = {d | n : d ≤ √n} dan D_2 = {d | n : d lebih dari √n}. Pemetaan d → n/d adalah injeksi dari D_2 ke D_1, jadi |D_2| ≤ |D_1| ≤ √n ⇒ τ(n) = |D_1| + |D_2| ≤ 2√n.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 1: τ(1) = 1 ≤ 2. Uji n = 4: τ(4) = 3 ≤ 4. Uji n = 12: τ(12) = 6 ≤ 6,93. Uji n = 100: τ(100) = 9 ≤ 20. Latihan: periksa ketajaman rasio τ(n)/√n pada n = 12 dan n = 60.</p>
  <h4>Batas Cakupan</h4><p>Batas atas lebih tajam Wigert lim sup (ln τ(n) ln ln n)/ln n = ln 2 hanya disinggung sebagai bacaan lanjut.</p>
  <h4>Keterkaitan</h4><p>Menggunakan pemasangan (d, n/d) dari Bab 1C untuk mengikat ukuran τ(n).</p>
  <h4>Kesalahan umum</h4><p>Menulis τ(n) ≤ √n (lupa bahwa setiap pembagi ≤ √n dapat berpasangan dengan pembagi lebih dari √n).</p>
  </details>

  <details>
  <summary><h3>B. Batas τ(n) = o(n^ε) untuk setiap ε positif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara elementer mengapa τ(n) tumbuh jauh lebih lambat daripada pangkat positif n^ε sekecil apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa untuk setiap ε lebih dari 0, rasio τ(n) / n^ε terbatas dan menuju 0.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran τ(n)/n^ε = Π_{p^a || n} (a + 1)/p^{aε}; fakta bahwa untuk p cukup besar (p ≥ 2^{1/ε}), selalu berlaku (a + 1)/p^{aε} ≤ 1 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>τ(n) / n^ε = Π_{p^a || n} (a + 1) / p^{aε}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan prima ke dua kelompok: (1) p ≥ 2^{1/ε} → tiap faktor ≤ (a+1)/2^a ≤ 1; (2) p kurang dari 2^{1/ε} (berhingga banyaknya) → tiap faktor dibatasi konstanta C_p(ε) yang hanya bergantung pada p dan ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ε = 1/2: 2^{1/ε} = 4, sehingga untuk semua prima p ≥ 5 berlaku (a+1)/p^{a/2} ≤ (a+1)/2^a ≤ 1. Sisa faktor p = 2, 3 memberikan batas atas konstanta C. Latihan: hitung nilai maksimum (a+1)/2^{a/2} atas semua a ≥ 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode optimasi eksponen dengan pertidaksamaan Lagrange.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa batas 2√n dari Bab 12A sangat longgar untuk n besar.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan τ(n) kurang dari C · ln n untuk semua n (keliru: pada bilangan sangat komposit, τ(n) melampaui ln n berkali-kali lipat).</p>
  </details>

  <details>
  <summary><h3>C. Batas atas kasar σ(n) ≤ n(1 + ln n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas atas klasik elementer σ(n) ≤ n(1 + ln n) memakai perbandingan deret harmonik terhadap integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan σ(n)/n ≤ H_n ≤ 1 + ln n untuk semua n ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Substitusi d → n/d: σ(n)/n = Σ_{d|n} 1/d ≤ Σ_{k=1}^n 1/k = H_n ≤ 1 + ln n (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>∀ n ≥ 1: σ(n) / n = Σ_{d|n} (1/d) ≤ H_n ≤ 1 + ln n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Bagi σ(n) dengan n dan ganti indeks d dengan m = n/d; (2) Perbesar himpunan penjumlahan dari pembagi n ke seluruh {1, ..., n}; (3) Ikat jumlah harmonik dengan 1 + ∫_1^n (1/t) dt = 1 + ln n.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12: σ(12)/12 = 2,333 ≤ H_12 ≈ 3,103 ≤ 1 + ln 12 ≈ 3,485. Uji n = 120: σ(120)/120 = 3,000 ≤ 1 + ln 120 ≈ 5,787. Latihan: uji batas ini pada n = 360 dan n = 840.</p>
  <h4>Batas Cakupan</h4><p>Batas atas tajam Grönwall (ln ln n) dirangkum pada Subbab 12D.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat jumlah harmonik dari Buku 04 dengan fungsi σ(n).</p>
  <h4>Kesalahan umum</h4><p>Mengira σ(n)/n ≤ ln n tanpa suku +1 (gagal di n = 1 dan n = 2).</p>
  </details>

  <details>
  <summary><h3>D. Teorema Grönwall dan orde sejati σ(n) ~ e^γ n ln ln n</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan pencapaian analitik Grönwall (1913) bahwa maksimum sejati rasio σ(n)/n tumbuh seorde e^γ ln ln n, jauh lebih lambat daripada ln n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung nilai pembanding e^γ ln ln n (dengan e^γ ≈ 1,78107) terhadap σ(n)/n pada bilangan super-berlimpah.</p>
  <h4>Poin bahasan</h4><p>Teorema Grönwall (1913): lim sup_{n→∞} σ(n) / (n ln ln n) = e^γ ≈ 1,781072 (konstanta Euler–Mascheroni γ ≈ 0,577216); kaitan konseptual dengan Teorema Mertens (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Pembanding Grönwall: G(n) = e^γ · n · ln(ln n) dengan γ ≈ 0,577216, e^γ ≈ 1,781072.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai σ(n)/n terhadap e^γ ln ln n pada bilangan sangat berlimpah seperti 120, 5.040, dan 55.440.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 5.040 (= 7!): σ(5.040) = 19.344 ⇒ σ(n)/n = 3,8381; sementara ln ln 5.040 ≈ 2,1430 dan e^γ ln ln 5.040 ≈ 3,8169 (bahkan Robin 1984 membuktikan σ(n) kurang dari e^γ n ln ln n untuk semua n ≥ 5.041 ekuivalen dengan Hipotesis Riemann). Latihan: cek σ(5.040) vs G(5.040) dan σ(5.041) vs G(5.041).</p>
  <h4>Batas Cakupan</h4><p>Ekuivalensi Robin dengan Hipotesis Riemann hanya dicatat sebagai informasi referensi di batas cakupan Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstanta Mertens (Buku 04) dengan batas tajam σ(n).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas Robin σ(n) kurang dari e^γ n ln ln n untuk n ≥ 5.041 sebagai fakta terbukti mutlak tanpa menyebutkan status kondisional RH-nya.</p>
  </details>

  <details>
  <summary><h3>E. Batas bawah trivial τ(n) ≥ 2 dan σ(n) ≥ n + 1</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan batas bawah tajam untuk kedua fungsi (tercapai tepat pada bilangan prima) dan membandingkannya dengan rasio σ(n) / τ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan pertidaksamaan AM–GM σ(n) / τ(n) ≥ √n untuk seluruh n ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Dari ketidaksamaan rata-rata aritmetika–geometri (AM–GM) pada seluruh τ(n) pembagi positif n: σ(n)/τ(n) ≥ (Π_{d|n} d)^{1/τ(n)} = (n^{τ(n)/2})^{1/τ(n)} = √n (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>∀ n ≥ 1: σ(n) ≥ τ(n) · √n (kesamaan terjadi hanya untuk n = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan AM–GM langsung pada {d : d | n} menggunakan hasil kali pembagi P(n) = n^{τ(n)/2} dari Bab 1C.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12: σ(12) = 28, τ(12)·√12 = 6·3,464 = 20,78 (28 ≥ 20,78). Uji n = 17 (prima): σ(17) = 18, 2·√17 = 8,25 (18 ≥ 8,25). Latihan: buktikan bahwa untuk n komposit, σ(n) ≥ n + √n + 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rata-rata harmonik pembagi (bilangan harmonik Ore).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan identitas hasil kali pembagi Bab 1C dengan kedua fungsi τ dan σ sekaligus.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas bawah σ(n) ≥ n + 1 berlaku di n = 1 (pada n = 1, σ(1) = 1 kurang dari 2).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Nilai Rata-Rata τ(n) dan σ(n) (Metode Hiperbola)</h2></summary>

<p><strong>Catatan:</strong> Meski nilai individual τ(n) dan σ(n) melonjak liar dari satu bilangan ke berikutnya, nilai rata-ratanya amat teratur! Bab ini menurunkan jumlah parsial Σ τ(n) dan Σ σ(n) secara elementer.</p>

  <details>
  <summary><h3>A. Jumlah parsial Σ_{n ≤ x} τ(n) = Σ_{d ≤ x} ⌊x/d⌋</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan identitas eksak penghitungan ganda (double counting) yang mengubah penjumlahan τ(n) menjadi jumlah fungsi lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung Σ_{n ≤ 10} τ(n) dan Σ_{n ≤ 20} τ(n) secara cepat menggunakan Σ ⌊x/d⌋.</p>
  <h4>Poin bahasan</h4><p>Pertukaran urutan penjumlahan: Σ_{n ≤ x} Σ_{d|n} 1 = Σ_{d ≤ x} |{n ≤ x : d | n}| = Σ_{d ≤ x} ⌊x/d⌋ (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>D(x) = Σ_{n=1}^{⌊x⌋} τ(n) = Σ_{d=1}^{⌊x⌋} ⌊x/d⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Artinya: rata-rata banyak pembagi dari 1 sampai x kira-kira (1/x) Σ x/d = H_x ≈ ln x + γ.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung eksak x = 10: ⌊10/1⌋ + ⌊10/2⌋ + ... + ⌊10/10⌋ = 10+5+3+2+2+1+1+1+1+1 = 27. Cek manual: 1+2+2+3+2+4+2+4+3+4 = 27! Bandingkan dengan x ln x ≈ 23,03. Latihan: hitung D(15) dan D(20) dengan kedua cara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah pembagi Dirichlet tingkat tinggi Δ(x) = O(x^{1/3}).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan identitas dasar bagi trik hiperbola Dirichlet pada Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ⌊x/d⌋ hanya untuk d ≤ √x tanpa memperhitungkan simetri hiperbola.</p>
  </details>

  <details>
  <summary><h3>B. Trik hiperbola Dirichlet untuk Σ_{n ≤ x} τ(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus asimtotik terkenal Dirichlet D(x) = x ln x + (2γ − 1)x + O(√x) dengan menghitung titik kisi di bawah hiperbola uv = x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan pemotongan simetris di √x untuk menghitung D(x) secara eksak.</p>
  <h4>Poin bahasan</h4><p>Titik kisi (u, v) dengan uv ≤ x dipecah menjadi u ≤ √x, v ≤ √x, dikurangi potongan ganda u, v ≤ √x (persegi ⌊√x⌋²) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>D(x) = 2 Σ_{d=1}^{⌊√x⌋} ⌊x/d⌋ − ⌊√x⌋².</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus ini untuk memotong jumlah perhitungan dari x langkah menjadi hanya √x langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek x = 10 (⌊√10⌋ = 3): D(10) = 2(10 + 5 + 3) − 9 = 27! Cek x = 100 (⌊√100⌋ = 10): 2(100+50+33+25+20+16+14+12+11+10) − 100 = 2(291) − 100 = 482! Bandingkan dengan 100(ln 100 + 2γ − 1) ≈ 475,96. Latihan: hitung D(50) memakai trik hiperbola.</p>
  <h4>Batas Cakupan</h4><p>Hanya menurunkan suku galat O(√x) yang elementer.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan secara dramatis rumus Σ_{d ≤ x} ⌊x/d⌋ dari Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan ⌊√x⌋² sehingga menghitung ulang titik-titik kisi pada persegi [1, √x] × [1, √x].</p>
  </details>

  <details>
  <summary><h3>C. Nilai rata-rata τ(n) yaitu ln x + 2γ − 1</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan makna intuitif dari rata-rata τ(n) ≈ ln x + 0,1544 dibandingkan dengan nilai individual yang sangat fluktuatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menaksir rata-rata banyak pembagi pada rentang [1, x] dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Substitusi H_m = ln m + γ + O(1/m) ke rumus hiperbola D(x) = 2x(ln √x + γ + O(1/√x)) − x + O(√x) = x ln x + (2γ − 1)x + O(√x) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata τ pada [1, x]: D(x)/x = ln x + (2γ − 1) + O(1/√x), dengan 2γ − 1 ≈ 0,15443.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan koefisien 2γ − 1: dari 2(ln(√x) + γ) = ln x + 2γ, dikurangi 1 dari −⌊√x⌋²/x menghasilkan ln x + 2γ − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 100: eksak D(100)/100 = 4,820 vs ln 100 + 0,1544 ≈ 4,760 (galat hanya 1,25%). Pada x = 1.000: taksiran ln 1.000 + 0,1544 ≈ 7,062. Latihan: bandingkan D(20)/20 dengan ln 20 + 0,1544.</p>
  <h4>Batas Cakupan</h4><p>Asimtotik normal (teorema Erdős–Kac untuk ω(n)) tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keteraturan makro yang mirip dengan semangat PNT pada Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata τ(n) adalah ln x + γ (itu adalah Σ 1/d sampai x; faktor ganda hiperbola mengubah γ menjadi 2γ − 1).</p>
  </details>

  <details>
  <summary><h3>D. Jumlah parsial Σ_{n ≤ x} σ(n) = (π²/12) x² + O(x ln x)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rata-rata jumlah pembagi σ(n) ≈ (π²/12) n ≈ 0,8225 n menggunakan penjumlahan ganda dan nilai deret Basel ζ(2) = π²/6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan S(x) = Σ_{n ≤ x} σ(n) = Σ_{d ≤ x} d ⌊x/d⌋ dan menurunkan suku utamanya.</p>
  <h4>Poin bahasan</h4><p>Pertukaran urutan Σ_{n ≤ x} Σ_{d|n} n/d = Σ_{d ≤ x} Σ_{m ≤ x/d} m = Σ_{d ≤ x} (1/2)⌊x/d⌋(⌊x/d⌋ + 1) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>S(x) = Σ_{n=1}^{⌊x⌋} σ(n) = (π² / 12) x² + O(x ln x); nilai π²/12 ≈ 0,822467.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena (1/2)(x/d)² = x² / (2d²), penjumlahan atas d dari 1 sampai x mendekati (x²/2) · ζ(2) = (x²/2) · (π²/6) = (π²/12) x².</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung eksak S(10) = 1+3+4+7+6+12+8+15+13+18 = 87. Bandingkan dengan (π²/12) · 100 ≈ 82,25! Untuk rata-rata I(n) = σ(n)/n: (1/x) Σ σ(n)/n ≈ ζ(2) = π²/6 ≈ 1,6449! Latihan: hitung S(12) secara langsung dan bandingkan dengan (π²/12)·144 ≈ 118,44.</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak ζ(2) = π²/6 diterima sebagai hasil dari cabang Calculus tanpa pembuktian ulang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan nilai rata-rata indeks kelimpahan π²/6 ≈ 1,645 dengan fakta bahwa sebagian besar bilangan bersifat kurang (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rata-rata σ(n) adalah (π²/6) n (itu adalah rata-rata σ(n)/n; rata-rata σ(n) pada [1, x] adalah (π²/12)x).</p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi rata-rata I(n) = π²/6 terhadap kelas bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa rata-rata indeks kelimpahan I(n) = σ(n)/n bernilai ≈ 1,6449 meskipun 75% bilangan bulat bersifat kurang (I(n) kurang dari 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung rata-rata I(n) secara eksak pada n = 1..10 dan membandingkannya dengan π²/6.</p>
  <h4>Poin bahasan</h4><p>Perbandingan rata-rata eksak I(n) pada [1, 10] dengan ζ(2) = 1,6449; pengaruh ekor kanan bilangan berlimpah besar terhadap nilai rata-rata (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>R(x) = (1/⌊x⌋) Σ_{n=1}^{⌊x⌋} (σ(n) / n) = Σ_{d=1}^{⌊x⌋} (1/d²) + O(ln x / x) → π²/6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pertukaran urutan Σ_{n ≤ x} Σ_{d|n} (1/d) = Σ_{d ≤ x} (1/d)⌊x/d⌋.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 10: I(1..10) = 1,00 + 1,50 + 1,33 + 1,75 + 1,20 + 2,00 + 1,14 + 1,88 + 1,44 + 1,80 = 15,04 ⇒ rata-rata 1,504 (mendekati 1,645). Latihan: tambahkan I(11) dan I(12) dan hitung rata-rata barunya untuk x = 12.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi limit fungsi Davenport atas I(n).</p>
  <h4>Keterkaitan</h4><p>Menutup blok analisis rata-rata Bab 13 dengan intuisi statistik yang jernih.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila rata-rata I(n) adalah 1,645, maka bilangan berlimpah hampir tidak mungkin ada.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Jumlah Pembagi pada Masalah Geometri dan Titik Kisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan aplikasi visual dan geometris fungsi pembagi τ(n) dan jumlah pembagi pada perhitungan titik kisi di kuadran pertama, luas hiperbola, dan pasangan faktor persegi panjang.</p>

  <details>
  <summary><h3>A. Menghitung persegi panjang bertitik kisi dengan luas n</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nilai τ(n) secara langsung dengan banyaknya persegi panjang berbeda bersisi bilangan bulat positif yang memiliki luas tepat n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung jumlah persegi panjang berorientasi vs tak berorientasi (sampai kongruensi) berluas n.</p>
  <h4>Poin bahasan</h4><p>Pasangan terurut (a, b) dengan ab = n berjumlah τ(n); pasangan tak terurut {a, b} berjumlah ⌈τ(n)/2⌉ (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak persegi panjang tak berorientasi berluas n: R(n) = ⌈τ(n) / 2⌉ = ⌊(τ(n) + 1) / 2⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika n bukan kuadrat sempurna, τ(n) genap sehingga R(n) = τ(n)/2. Jika n = k², τ(n) ganjil dan persegi k × k muncul sekali sehingga R(n) = (τ(n) + 1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 (τ = 6): 3 persegi panjang (1×12, 2×6, 3×4). Untuk n = 36 (τ = 9): 5 persegi panjang (1×36, 2×18, 3×12, 4×9, 6×6). Latihan: hitung R(72) dan R(100).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persegi panjang dengan orientasi miring (bukan sejajar sumbu koordinat).</p>
  <h4>Keterkaitan</h4><p>Visualisasi geometris langsung dari rumus τ(n) Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Membagi τ(n) dengan 2 dan membulatkan ke bawah saat n adalah kuadrat sempurna.</p>
  </details>

  <details>
  <summary><h3>B. Representasi n sebagai selisih dua kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jumlah cara menulis n = x² − y² (x, y ∈ Z_{≥0}) dengan faktorisasi n = ab yang berparitas sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung banyak representasi n = x² − y² menggunakan fungsi τ.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran n = (x − y)(x + y) = ab dengan a ≡ b (mod 2); kasus n ganjil (semua pasang berparitas sama), n ≡ 2 (mod 4) (nol solusi), n ≡ 0 (mod 4) (pakai τ(n/4)) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak pasangan (x, y) non-negatif dengan x² − y² = n: jika n ganjil → ⌈τ(n)/2⌉; jika n ≡ 2 (mod 4) → 0; jika n ≡ 0 (mod 4) → ⌈τ(n/4)/2⌉.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n = 4k: tulis a = 2a', b = 2b' sehingga a'b' = n/4; maka x = a' + b' dan y = |a' − b'|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 15 (ganjil, τ = 4): 2 cara yaitu 4² − 1² (a=3, b=5) dan 8² − 7² (a=1, b=15). Untuk n = 18 (≡ 2 mod 4): 0 cara. Untuk n = 20 (= 4·5, τ(5) = 2): 1 cara yaitu 6² − 4². Latihan: temukan seluruh representasi n = 36 dan n = 45 sebagai selisih dua kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode faktorisasi Fermat berbasis selisih dua kuadrat untuk bilangan besar.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan sifat paritas pembagi dengan identitas aljabar selisih kuadrat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus τ(n) langsung untuk n kelipatan 4 tanpa membagi 4 terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Representasi pecahan satuan 1/n = 1/x + 1/y</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas 1/n = 1/x + 1/y ⇔ (x − n)(y − n) = n² sehingga banyak solusi bulat positifnya ditentukan tepat oleh τ(n²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung banyak solusi tak terurut 1/n = 1/x + 1/y dengan rumus (τ(n²) + 1)/2.</p>
  <h4>Poin bahasan</h4><p>Manipulasi aljabar xy − nx − ny = 0 ⇔ (x − n)(y − n) = n²; fakta bahwa n² selalu kuadrat sehingga τ(n²) = Π(2a_i + 1) selalu ganjil (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi terurut (x, y): τ(n²) = Π(2a_i + 1); solusi tak terurut (x ≤ y): (τ(n²) + 1) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap pembagi d | n² dengan d ≤ n, tetapkan x = n + d dan y = n + n²/d.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6 = 2·3: n² = 36, τ(36) = 3·3 = 9 ⇒ (9+1)/2 = 5 solusi! (d = 1, 2, 3, 4, 6 → (7,42), (8,24), (9,18), (10,15), (12,12)). Latihan: hitung banyak pasangan (x ≤ y) untuk 1/12 = 1/x + 1/y.</p>
  <h4>Batas Cakupan</h4><p>Persamaan pecahan Mesir tiga suku 1/n = 1/x + 1/y + 1/z (konjektur Erdős–Straus) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Aplikasi aljabar paling klasik dari fungsi τ(n²) pada kompetisi matematika.</p>
  <h4>Kesalahan umum</h4><p>Menghitung τ(n) alih-alih τ(n²) pada persamaan pecahan satuan 1/n = 1/x + 1/y.</p>
  </details>

  <details>
  <summary><h3>D. Bilangan bulat dan luas diskrit di bawah hiperbola xy = n</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan persamaan garis dan geometri sederhana untuk memahami distribusi solusi ab = n di dalam kisi Z_+².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menafsirkan jumlah titik kisi di bawah hiperbola xy = n secara langsung sebagai D(n) = Σ_{k ≤ n} τ(k).</p>
  <h4>Poin bahasan</h4><p>Interpretasi titik kisi positif (a, b) dengan ab ≤ n sebagai penjumlahan luas diskrit di bawah kurva y = n/x (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>|{(a, b) ∈ Z_+² : ab ≤ n}| = D(n) = Σ_{k=1}^n τ(k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap titik kisi (a, b) menentukan satu hasil kali k = ab ≤ n; jumlah titik pada hiperbola ke-k tepat adalah τ(k).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 10, daerah xy ≤ 10 memuat tepat 27 titik kisi positif (termasuk (1,10), (2,5), (3,3), (5,2), (10,1)). Latihan: daftar semua titik kisi dengan ab ≤ 8 dan cek D(8) = 20.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah titik kisi di dalam lingkaran Gauss (r_2(n)).</p>
  <h4>Keterkaitan</h4><p>Menyajikan tafsir visual langsung bagi Trik Hiperbola Dirichlet di Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung titik pada sumbu x = 0 atau y = 0 (tidak termasuk dalam kisi bilangan bulat positif Z_+²).</p>
  </details>

  <details>
  <summary><h3>E. Jumlah pembagi pada konfigurasi matriks dan grid simetri</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan τ(n) pada pembagian grid m × n atau penataan N benda ke dalam baris-kolom seragam tanpa sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung total pasangan dimensi (baris, kolom) serta keliling minimum dari persegi panjang berluas tetap N.</p>
  <h4>Poin bahasan</h4><p>Minimalisasi keliling K = 2(a + b) dengan kendala ab = N tercapai saat a dan b paling dekat dengan √N (AM–GM) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk N benda: banyaknya konfigurasi baris×kolom seragam adalah τ(N); keliling terkecil diperoleh pada pembagi d terbesar dengan d ≤ √N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Faktorkan N; (2) Cari τ(N) untuk menghitung semua opsi; (3) Daftar pembagi di sekitar √N untuk menemukan opsi paling mendekati persegi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 60: τ(60) = 12 konfigurasi (6 tak berorientasi); √60 ≈ 7,75 sehingga pembagi terdekat adalah 6 × 10 (keliling 32, minimum dibanding 1×60 keliling 122). Latihan: tentukan konfigurasi paling rapat untuk N = 84 dan N = 120.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat pembagi diskrit, bukan optimasi kontinu tanpa kendala bulat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri pembagi Bab 14A dengan optimasi desain diskrit.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jumlah baris dan kolom minimal keliling harus selalu berupa bilangan prima atau pangkat dua.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Bilangan Sangat Komposit (Highly Composite) Ramanujan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas temuan monumental Srinivasa Ramanujan (1915) tentang bilangan yang memiliki lebih banyak pembagi daripada seluruh bilangan bulat positif yang lebih kecil darinya.</p>

  <details>
  <summary><h3>A. Definisi bilangan sangat komposit (HCN) dan 12 suku awalnya</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bilangan sangat komposit dan membuktikan mengapa eksponen prima dalam faktorisasinya harus tak naik dan berbasis prima awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi 12 bilangan sangat komposit pertama (1, 2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240).</p>
  <h4>Poin bahasan</h4><p>Definisi HCN: τ(n) lebih dari τ(m) untuk semua 1 ≤ m kurang dari n; sifat wajib a_1 ≥ a_2 ≥ ... ≥ a_r (tidak ada 'lubang' prima yang terlewat) (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>n ∈ HCN ⇔ ∀ m ∈ {1, ..., n − 1}, τ(m) kurang dari τ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ketaknaikan eksponen: bila ada p_i kurang dari p_j dengan a_i kurang dari a_j, tukar eksponennya menghasilkan m = n · (p_i / p_j)^{a_j − a_i} kurang dari n dengan τ(m) = τ(n) — kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>12 suku pertama dan τ-nya: 1(1), 2(2), 4(3), 6(4), 12(6), 24(8), 36(9), 48(10), 60(12), 120(16), 180(18), 240(20). Perhatikan 180 = 2²·3²·5¹ (18 pembagi) dan 240 = 2⁴·3¹·5¹ (20 pembagi). Latihan: tentukan apakah 360 dan 720 merupakan HCN.</p>
  <h4>Batas Cakupan</h4><p>Bukti batas akhir eksponen prima terbesar (a_r = 1 untuk n ≥ 37) hanya diulas sebagai fakta Ramanujan di Subbab 15B.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep pencarian τ(n) terkecil dari Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua HCN adalah kelipatan dari HCN sebelumnya (contoh tandingan: 36 bukan kelipatan dari 24, dan 180 bukan kelipatan dari 120).</p>
  </details>

  <details>
  <summary><h3>B. Sifat faktorisasi Ramanujan: eksponen akhir bernilai 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual hasil Ramanujan bahwa untuk setiap HCN lebih dari 36, faktor prima terbesarnya tepat berpangkat 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengaudit sebuah bilangan besar menggunakan aturan tanpa lubang prima dan aturan a_r = 1.</p>
  <h4>Poin bahasan</h4><p>Dua kasus pengecualian klasik: 4 = 2² dan 36 = 2²·3²; untuk semua HCN lain, eksponen prima terbesar a_r = 1; selain itu, urutan eksponen tak naik a_1 ≥ a_2 ≥ ... ≥ a_r (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat perlu HCN (n lebih dari 36): n = 2^{a_1} 3^{a_2} ... p_r^{a_r} dengan a_1 ≥ a_2 ≥ ... ≥ a_{r−1} ≥ a_r = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji eliminasi cepat: (1) Jika ada faktor prima terlewat (mis. 2·5), bukan HCN; (2) Jika ada eksponen naik (mis. 2·3²), bukan HCN; (3) Jika n lebih dari 36 dan a_r ≥ 2, bukan HCN.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek 900 = 2²·3²·5²: langsung tereliminasi karena lebih dari 36 dan a_3 = 2! Cek 840 = 2³·3·5·7: memenuhi syarat perlu (a = (3,1,1,1), τ = 32) — dan benar 840 adalah HCN (berikutnya setelah 720 yang punya τ = 30)! Latihan: uji 420, 600, dan 1.260 dengan aturan eliminasi cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema eksponen tepat a_i pada kasus superior highly composite.</p>
  <h4>Keterkaitan</h4><p>Menguatkan karakterisasi struktural dari Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bilangan 36 sebagai contoh tandingan tanpa mencatat bahwa batas aturan a_r = 1 dimulai dari n lebih dari 36.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan HCN, faktorial, dan primorial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kepadatan pembagi τ(n) pada tiga barisan ikon teori bilangan: bilangan sangat komposit, faktorial n!, dan primorial p_k#.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa 360 dan 840 jauh lebih efisien dalam menghasilkan pembagi dibandingkan 5! = 120 atau 6! = 720.</p>
  <h4>Poin bahasan</h4><p>Perbandingan primorial 2·3·5·7 = 210 (τ = 16) vs 120 (τ = 16); 2.310 (τ = 32) vs 840 (τ = 32) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi pembagi: ε(n) = τ(n) / n; atau perbandingan τ terhadap besarnya n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk primorial p_k# = 2·3·...·p_k, τ(p_k#) = 2^k. Sering kali mengganti prima besar p_k dengan faktor 2^a·3^b menghasilkan bilangan lebih kecil dengan τ sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan primorial 210 (τ = 16) dengan 120 (τ = 16): 120 jauh lebih kecil dengan jumlah pembagi sama persis! Bandingkan 2.310 (τ = 32) dengan 840 (τ = 32): 840 hampir tiga kali lebih kecil! Latihan: cari bilangan lebih kecil dari 2·3·5·7·11·13 = 30.030 yang tetap punya τ = 64.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma enumerasi HCN hingga 10^{100}.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan primorial (Buku 04) dengan struktur eksponen HCN (Buku 11).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua primorial adalah bilangan sangat komposit (hanya 2 dan 6 yang merupakan HCN).</p>
  </details>

  <details>
  <summary><h3>D. Mengapa sejarah memilih 60, 360, dan 5.040 sebagai basis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat kejenuhan pembagi HCN (60, 360, 5.040) dengan pilihan sistem waktu, derajat lingkaran, dan desain pembagian klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan keunggulan aritmetika bilangan 60 (τ = 12) dan 360 (τ = 24) dibandingkan 100 (τ = 9).</p>
  <h4>Poin bahasan</h4><p>Penggunaan basis 60 Babilonia (60 habis dibagi 1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60); 360 derajat (τ = 24); 5.040 dalam karya Laws Plato (τ = 60, habis dibagi 1 sampai 10) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak pembagi 100 adalah 9; 60 adalah 12; 360 adalah 24; 5.040 adalah 60.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung berapa banyak pecahan satuan 1/2, 1/3, 1/4, 1/5, 1/6, ..., 1/10 yang bernilai bulat saat dikalikan dengan masing-masing basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 1 sampai 10, angka 60 habis dibagi 7 buah ({1,2,3,4,5,6,10}); 360 habis dibagi 9 buah (hanya gagal di 7); 5.040 = 7! habis dibagi seluruh 10 bilangan {1..10}! Sebaliknya 100 hanya habis dibagi 5 buah. Latihan: cek apakah 2.520 = kpk(1..10) lebih kecil dari 5.040 dan bandingkan τ(2.520) dengan τ(5.040).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat teori bilangan murni, bukan sejarah astronomi kuno secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks budaya-aplikatif yang jernih bagi bilangan sangat komposit.</p>
  <h4>Kesalahan umum</h4><p>Mengira 360 hanya dipilih karena dekat dengan 365 hari setahun (jumlah pembaginya yang tinggi berperan besar).</p>
  </details>

  <details>
  <summary><h3>E. Rasio tak terbatas τ(n) pada subbarisan HCN</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana subbarisan HCN dapat mencapai nilai τ(n) melampaui sembarang batas M sekaligus menjadi penguji ketajaman batas Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi rasio τ(n)/ln n pada barisan HCN hingga 5.040.</p>
  <h4>Poin bahasan</h4><p>Perbandingan τ(n)/ln n untuk 12, 60, 120, 360, 840, 2.520, dan 5.040 yang terus membesar dari 2,41 menjadi 7,04 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai uji: r_log(n) = τ(n) / ln n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung τ(n) dengan rumus Bab 1A, bagi dengan ln n, dan perhatikan kenaikan monoton terhadap nilai rata-rata Bab 13C (~ ln n).</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai τ(n): 12→6 (rata-rata sekitar 3,4), 60→12 (rata-rata 5,1), 360→24 (rata-rata 6,9), 5.040→60 (rata-rata 9,5). Terlihat betapa jauh puncak HCN melampaui nilai rata-rata! Latihan: hitung τ(7.560) dan bandingkan dengan τ(5.040) = 60 serta ln 7.560.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema asimtotik Ramanujan atas log τ(n).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 12B (batas atas τ) dan Bab 13C (nilai rata-rata τ) dengan barisan ekstrem HCN.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila nilai rata-rata τ(n) sekitar ln n, maka nilai terbesarnya juga selalu dekat ln n.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Persamaan yang Melibatkan τ(n) dan σ(n)</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih teknik penyelesaian persamaan Diophantine dan teka-teki aljabar yang melibatkan τ(n) dan σ(n), menggunakan faktorisasi dan pertidaksamaan batas.</p>

  <details>
  <summary><h3>A. Menyelesaikan persamaan berbentuk τ(n) = c</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan faktorisasi nilai c untuk menentukan semua bentuk kanonik solusi τ(n) = c beserta solusi terkecilnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyelesaikan secara tuntas persamaan τ(n) = 6, τ(n) = 8, atau τ(n) = 10 untuk n ≤ 100.</p>
  <h4>Poin bahasan</h4><p>Konversi τ(n) = Π(a_i + 1) = c menjadi partisi multiplikatif bilangan bulat ≥ 2 dari c (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>τ(n) = p_0 (prima) ⇒ n wajib berbentuk p^{p_0 − 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Faktorkan c menjadi produk faktor ≥ 2; (2) Untuk tiap pola eksponen, petakan prima berbeda ≤ batas atas yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari semua n ≤ 100 dengan τ(n) = 6: pola eksponen (5) memberi 2⁵ = 32; pola (2, 1) memberi p²q ≤ 100 → p=2 (q∈{3,5,7,11,13,17,19,23}), p=3 (q∈{2,5,7,11}), p=5 (q∈{2,3}). Total ada 1 + 8 + 4 + 2 = 15 solusi! Latihan: cari semua n ≤ 100 dengan τ(n) = 8.</p>
  <h4>Batas Cakupan</h4><p>Persamaan gabungan yang melibatkan faktorisasi raksasa berada di luar latihan manual.</p>
  <h4>Keterkaitan</h4><p>Memperluas pengenalan Bab 1E menjadi metode pencarian menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek syarat p ≠ q saat menghitung solusi dari pola p²q (misalnya p = 2, q = 2 menghasilkan 2³ bukan 6 pembagi).</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan persamaan berbentuk σ(n) = c</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode sistematis menggunakan batas bawah σ(n) ≥ n + 1 dan sifat multiplikatif untuk menemukan seluruh solusi σ(n) = c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan apakah suatu nilai c memiliki 0, 1, atau banyak solusi σ(n) = c.</p>
  <h4>Poin bahasan</h4><p>Contoh nilai tanpa solusi σ(n) = c: c = 2, 5, 9, 10, 11, 16, ...; contoh solusi ganda: σ(6) = σ(11) = 12 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas: setiap solusi n dari σ(n) = c wajib memenuhi n ≤ c − 1 (dengan kesamaan ⇔ c − 1 prima).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah sistematis: (1) Cek apakah c − 1 prima (solusi n = c − 1); (2) Pecah c menjadi produk faktor d_1 d_2 ≥ 3 yang masing-masing berbentuk σ(p^a) dengan prima p berbeda; (3) Verifikasi fpb = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari semua solusi σ(n) = 24: (a) 23 prima → n = 23; (b) 24 = 4·6 = σ(3)·σ(5) → n = 15; (c) 24 = 3·8 = σ(2)·σ(7) → n = 14. Jadi solusinya adalah {14, 15, 23}! Latihan: temukan seluruh solusi σ(n) = 18 dan buktikan σ(n) = 10 tidak punya solusi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemecahan inversi σ(n) = c untuk c lebih dari 10^6.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik yang dipakai kembali pada inversi σ(n) di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa faktorisasi 2 faktor dan melewatkan kasus 3 faktor prima seperti σ(30) = 3·4·6 = 72.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan gabungan dengan τ(n) membagi n atau σ(n)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep bilangan refactorable (τ(n) | n) dan bilangan harmonik Ore (τ(n) membagi n·σ(n) atau rata-rata harmonik pembagi bulat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguji apakah suatu bilangan n bersifat refactorable (tau number).</p>
  <h4>Poin bahasan</h4><p>Definisi bilangan refactorable (Cooper & Kennedy, 1990): τ(n) | n; contoh 1, 2, 8, 9, 12, 18, 24, 36, 40, ... (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Refactorable: n mod τ(n) = 0. Bilangan harmonik Ore: H_d(n) = (n · τ(n)) / σ(n) ∈ Z_+.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: hitung τ(n) dan σ(n) dari faktorisasi prima, lalu periksa keterbagian n / τ(n) dan (n·τ(n)) / σ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 12: τ = 6 (12 ÷ 6 = 2 → refactorable), σ = 28 (72 ÷ 28 bukan bulat → bukan Ore). Uji n = 6: τ = 4 (bukan refactorable), σ = 12 (24 ÷ 12 = 2 → Ore; bahkan semua bilangan sempurna adalah bilangan harmonik Ore karena σ(n) = 2n sehingga H_d(n) = τ(n)/2 yang selalu bulat). Latihan: buktikan H_d(n) = τ(n)/2 bulat untuk semua bilangan sempurna genap.</p>
  <h4>Batas Cakupan</h4><p>Konjektur Ore bahwa tidak ada bilangan harmonik Ore ganjil selain 1 tetap terbuka.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara kreatif paritas τ(n) (Bab 1B) dengan bilangan sempurna (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa semua bilangan sempurna otomatis refactorable (untuk 2^{p−1}(2^p − 1), τ(n) = 2p tidak membagi n untuk p ≥ 3).</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan n + τ(n) = c dan n − τ(n) = c</h3></summary>
  <p><strong>Catatan:</strong> Memakai batas atas τ(n) ≤ 2√n dari Bab 12A untuk mengurung jendela pencarian solusi persamaan campuran antara n dan τ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mencari semua solusi n dari n + τ(n) = 50 hanya dengan memeriksa sedikit kandidat.</p>
  <h4>Poin bahasan</h4><p>Dari n + τ(n) = c dan 2 ≤ τ(n) ≤ 2√n diperoleh batas ketat c − 2√c ≤ n ≤ c − 2 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela pencarian: c − 2√c ≤ n ≤ c − 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung batas bawah kasar n ≥ c − 2√c; (2) Uji semua bilangan bulat di dalam jendela kecil itu; (3) Pastikan tidak ada solusi di luar jendela.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan n + τ(n) = 50: √50 ≈ 7,07 ⇒ 36 ≤ n ≤ 48 (hanya 13 angka). Uji: n = 48 (τ=10→58), 46 (τ=4→50 ✓), 44 (τ=6→50 ✓), 42 (τ=8→50 ✓), 40 (τ=8→48). Jadi solusinya adalah {42, 44, 46}! Latihan: selesaikan n + τ(n) = 100.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila suku n berkoefisien positif; untuk n − τ(n) = c gunakan c + 2 ≤ n ≤ c + 2√c + 4.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan manfaat praktis batas atas Bab 12A dalam memecahkan persamaan Diophantine.</p>
  <h4>Kesalahan umum</h4><p>Menebak satu solusi (misalnya 46) lalu berhenti tanpa membuktikan seluruh solusi lain sudah teruji.</p>
  </details>

  <details>
  <summary><h3>E. Persamaan σ(n) = 2n + 2 dan σ(n) = 2n − 2</h3></summary>
  <p><strong>Catatan:</strong> Melatih teknik aljabar identifikasi solusi kecil pada variasi ringan persamaan kesempurnaan σ(n) = 2n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguji seluruh kandidat kecil untuk σ(n) = 2n − 2 dan σ(n) = 2n + 2.</p>
  <h4>Poin bahasan</h4><p>Variasi klasik: σ(n) = 2n + 2 (contoh n = 20, n = 104); tidak ada rumus tunggal seperti Euclid–Euler untuk kasus ini (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Defisiensi 2: σ(n) = 2n − 2; kelimpahan 2: σ(n) = 2n + 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji faktorisasi n = 2^a m dan terapkan paritas σ(n) = 2(n ± 1) ≡ 0 (mod 2) untuk membuang kasus ganjil tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 20 = 2²·5: σ(20) = 7·6 = 42 = 2(20) + 2! Uji n = 104 = 2³·13: σ(104) = 15·14 = 210 = 2(104) + 2! Latihan: cari satu bilangan n dengan σ(n) = 2n − 2 dan tunjukkan apakah ia genap atau ganjil.</p>
  <h4>Batas Cakupan</h4><p>Pencarian umum solusi berjarak tetap d (σ(n) = 2n + d) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diskusi almost-perfect dan quasi-perfect (Bab 10D) dengan latihan pencarian.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai teorema Euclid–Euler untuk persamaan σ(n) = 2n + 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Audit Kekeliruan Umum pada Pembagi dan Mersenne</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun lima kategori kekeliruan paling sering muncul saat mengerjakan soal τ(n), σ(n), bilangan sempurna, dan Mersenne, dilengkapi prosedur pemeriksaan mandiri.</p>

  <details>
  <summary><h3>A. Salah mengasumsikan fungsi non-multiplikatif sebagai multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis galat pemakaian sifat multiplikatif pada pasangan tidak koprima atau pada fungsi aliquot s(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengoreksi perhitungan palsu σ(mn) dan s(mn) dalam satu langkah pemeriksaan.</p>
  <h4>Poin bahasan</h4><p>Contoh galat: σ(12) = σ(2)·σ(6) = 3·12 = 36 (salah; seharusnya 28); s(6) = s(2)·s(3) = 1 (salah; seharusnya 6) (Apostol, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat sah: f(mn) = f(m)f(n) hanya bila f multiplikatif DAN fpb(m, n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit 2 pertanyaan sebelum memecah fungsi f(mn): (1) Apakah f terbukti multiplikatif? (2) Apakah fpb(m, n) = 1?</p>
  <h4>Contoh &amp; latihan</h4><p>Perbaikan untuk σ(12): faktorkan ke blok saling koprima σ(4)·σ(3) = 7·4 = 28 (benar). Latihan: temukan dan perbaiki tiga contoh pemecahan salah pada τ(36), σ(18), dan s(10).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fungsi dasar Buku 11; fungsi Möbius dan totient dibahas pada Buku 10 dan Buku 12.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan disiplin Bab 1D, Bab 2B, dan Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pemecahan τ(ab) = τ(a)τ(b) sebagai kebiasaan otomatis tanpa mengecek fpb(a, b) = 1.</p>
  </details>

  <details>
  <summary><h3>B. Konvers palsu pada syarat prima Mersenne dan Fermat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar contoh tandingan terkecil untuk setiap pernyataan konvers keliru seputar 2^n − 1 dan 2^n + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mematahkan klaim keliru seperti 'p prima ⇒ M_p prima' atau 'n = 2^k ⇒ F_k prima'.</p>
  <h4>Poin bahasan</h4><p>Tabel contoh tandingan: M_11 = 2.047 = 23·89; F_5 = 4.294.967.297 = 641·6.700.417; σ(2^{10}·2.047) ≠ 2n (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Implikasi satu arah: M_p prima ⇒ p prima (BUKAN ⇔); F_k prima ⇒ eksponen berbentuk 2^k (BUKAN ⇔).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali menjumpai kata 'jika dan hanya jika' pada syarat prima eksponensial, uji segera kasus terkecil yang diketahui gagal (p = 11 untuk Mersenne, k = 5 untuk Fermat).</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan palsu 'sempurna' n = 2^{10}(2^{11}−1) = 2.096.128: karena 2.047 = 23·89 komposit, σ(2.047) = 24·90 = 2.160 ≠ 2.048, sehingga σ(n) = 2.047·2.160 = 4.421.520 lebih dari 2n = 4.192.256 (berlimpah). Latihan: buktikan 2^{22}(2^{23}−1) juga berlimpah, bukan sempurna.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji konvers bagi bilangan sempurna ganjil karena belum ada contoh.</p>
  <h4>Keterkaitan</h4><p>Menghindari kekeliruan logika klasik dari Bab 4A, Bab 5A, dan Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap bilangan berbentuk 2^{p−1}(2^p − 1) dengan p prima sebagai bilangan sempurna.</p>
  </details>

  <details>
  <summary><h3>C. Galat batas pada pembuktian Euler dan kondisi pangkat</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan teknis dalam mengulang bukti Teorema Euclid–Euler, khususnya pembuktian t = 1 dan kasus p = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengaudit sebuah rancangan bukti Euler dan menandai langkah yang belum sah.</p>
  <h4>Poin bahasan</h4><p>Langkah kritis yang sering dilompati: (a) memastikan k ≥ 2 agar 2^k − 1 ≥ 3; (b) membuktikan t ≠ m; (c) memastikan σ(m) = m + t melarang adanya faktor ketiga termasuk angka 1 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika t ≥ 2, maka 1, t, dan m adalah tiga pembagi yang berbeda: 1 kurang dari t kurang dari m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu: mengapa 1 ≠ t? (asumsi t ≥ 2). Mengapa t ≠ m? (karena m/t = 2^k − 1 ≥ 3 untuk k ≥ 2). Baru sah menyimpulkan σ(m) ≥ 1 + t + m.</p>
  <h4>Contoh &amp; latihan</h4><p>Seandainya k = 1 (n ganjil): 2^k − 1 = 1 sehingga t = m! Karena t = m, argumen 'tiga pembagi berbeda' langsung runtuh dan bukti tidak dapat melompat ke kasus ganjil. Latihan: tulis catatan perbaikan untuk 2 bukti palsu yang sengaja dihilangkan satu barisnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya membedah bukti Euler untuk bilangan sempurna genap.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian deduktif Bidang 01 Matematika atas teorema puncak Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'karena σ(m) = m + t maka t = 1 dan m prima' tanpa menjelaskan alasan mengapa t tidak boleh lebih dari 1.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan membedakan batas terbukti dan status terbuka</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketajaman epistemologis antara fakta yang sudah tuntas dibuktikan dan konjektur yang belum terpecahkan pada topik buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengklasifikasikan 8 pernyataan populer tentang bilangan sempurna dan Mersenne sebagai [Terbukti] atau [Terbuka].</p>
  <h4>Poin bahasan</h4><p>Terbukti: Euclid–Euler, bentuk Euler ganjil, Touchard, M_p ⇒ p prima, F_n saling koprima. Terbuka: tak berhingga prima Mersenne, keberadaan sempurna ganjil, tak berhingga pasangan persahabatan, konjektur Catalan–Dickson, quasi-perfect (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan penulisan akademik: setiap konjektur wajib diawali frasa 'diduga' atau 'masih terbuka', bukan 'terbukti' atau 'diketahui'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek setiap kalimat simpulan dalam esai atau jawaban ujian terhadap tabel klasifikasi status terbukti vs terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim 'tidak ada bilangan sempurna ganjil' adalah keliru secara status ilmiah (yang benar: belum ada yang ditemukan dan bila ada wajib lebih dari 10^{1500}). Latihan: beri label status pada 6 pernyataan terkait Fermat, Mersenne, dan aliquot.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan riset atas konjektur terbuka menjadi wilayah Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas rujukan yang telah ditekankan sejak Batas Cakupan awal buku.</p>
  <h4>Kesalahan umum</h4><p>Mengutip batas heuristik atau ketiadaan contoh hingga 10^{1500} sebagai bukti tidak adanya bilangan sempurna ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan aritmetika pada pangkat besar dan deret geometri</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan teknik cek-silang modulo 9 (casting out nines) dan estimasi digit untuk mencegah galat hitung saat mengevaluasi σ(n) dan M_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendeteksi kesalahan perkalian pada perhitungan σ(n) secara instan memakai modulo 9 atau paritas.</p>
  <h4>Poin bahasan</h4><p>Uji konsistensi modulo 9 pada Π(p_i^{a_i+1} − 1)/(p_i − 1); cek paritas menggunakan kriteria Bab 2E; cek batas bawah σ(n) ≥ n + 1 (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat cek-silang: jika hasil σ(n) bernilai ganjil padahal n bukan k² atau 2k², maka hasil dipastikan salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga cek cepat: (1) Paritas (Bab 2E); (2) Batas bawah n + √n + 1 ≤ σ(n) ≤ n(1 + ln n); (3) Sisa pembagian modulo 9.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya seorang siswa menghitung σ(360) = 1.150. Cek modulo 9: σ(8)=15≡6, σ(9)=13≡4, σ(5)=6 ⇒ 6·4·6 = 144 ≡ 0 (mod 9). Karena 1.150 ≡ 7 (mod 9), hasil 1.150 langsung ketahuan salah (yang benar 1.170 ≡ 0 mod 9). Latihan: deteksi kesalahan pada klaim σ(496) = 990 dengan cek modulo 9.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian langsung dengan aritmetika penuh.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan uji paritas Bab 2E dan batas atas Bab 12C sebagai alat audit hitung mandiri.</p>
  <h4>Kesalahan umum</h4><p>Menghitung deret geometri (p^{a+1} − 1)/(p − 1) dengan lupa mengurangi 1 di pembilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Audit dan Studi Kasus Integratif Buku 11</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alat—τ(n), σ(n), s(n), Euclid–Euler, Mersenne, Fermat, HCN, dan inversi—ke dalam 6 studi kasus integratif yang siap dikerjakan sebagai proyek akhir.</p>

  <details>
  <summary><h3>A. Audit lengkap bilangan sempurna ke-4 (8.128) dan ke-5 (33.550.336)</h3></summary>
  <p><strong>Catatan:</strong> Melakukan verifikasi menyeluruh atas dua bilangan sempurna genap klasik dari faktorisasi, τ, σ, representasi segitiga, hingga digit akhir dan modulo 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyusun lembar audit lengkap bagi suatu bilangan sempurna genap.</p>
  <h4>Poin bahasan</h4><p>8.128 = 2⁶·127 (p=7); 33.550.336 = 2^{12}·8.191 (p=13); keprimaan 127 dan 8.191 diuji melalui batas kandidat Bab 5B–C (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter audit: faktorisasi, τ(n) = 2p, σ(n) = 2n, T_{M_p}, digit satuan, n mod 9, dan sifat bilangan harmonik Ore.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan 6 pemeriksaan berurutan dan sajikan seluruh hasilnya dalam satu tabel ringkasan terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 8.128: τ = 7·2 = 14; σ = 127·128 = 16.256 = 2·8.128; T_127 = 127·128/2 = 8.128; digit akhir 8 (sesuai p = 7 ≡ 3 mod 4); mod 9 = 1; Ore H_d = 14/2 = 7 (bulat). Latihan: lakukan audit 6 parameter yang sama untuk 33.550.336.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian ulang teorema Euclid–Euler.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 1, Bab 2, Bab 4, Bab 5, dan Bab 16C pada contoh konkret.</p>
  <h4>Kesalahan umum</h4><p>Mengecek keprimaan 8.191 dengan membagi semua bilangan ganjil sampai 90 tanpa memakai saringan q ≡ 1 (mod 26) dan q ≡ ±1 (mod 8).</p>
  </details>

  <details>
  <summary><h3>B. Menelusuri dan menguji faktorisasi Mersenne komposit M_23 dan M_29</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan penghematan kerja dramatis dari teorema q ≡ 1 (mod 2p) dan q ≡ ±1 (mod 8) untuk memfaktorkan M_23 dan M_29.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan M_23 dan M_29 komposit beserta faktor prima terkecilnya dalam hitungan menit.</p>
  <h4>Poin bahasan</h4><p>M_23 = 8.388.607 = 47 × 178.481 (kriteria Sophie Germain); M_29 = 536.870.911 = 233 × 1.103 × 2.089 (kandidat q = 58k + 1) (Burton, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Kandidat M_29: q = 58k + 1 dengan q ≡ ±1 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah untuk M_29: daftar k = 1, 2, 3, 4: k=1 (59 ≡ 3 mod 8 → buang); k=2 (117 komposit); k=3 (175 komposit); k=4 (233 ≡ 1 mod 8 → prima → uji).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada k = 4: 536.870.911 ÷ 233 = 2.304.167 (sisa 0). Hasil itu langsung membuktikan M_29 komposit. Latihan: faktorkan sisa 2.304.167 memakai kandidat q = 58k + 1 yang lebih besar dari 233.</p>
  <h4>Batas Cakupan</h4><p>Pengujian Mersenne di atas M_37 di luar batas manual.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung gabungan Bab 5B, 5C, dan 5D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan filter modulo 8 sehingga membuang waktu menguji kandidat seperti 59.</p>
  </details>

  <details>
  <summary><h3>C. Inversi terstruktur: menemukan semua n dengan σ(n) = 72</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan algoritma pemecahan lengkap untuk persamaan inversi σ(n) = 72 menggunakan tabel faktorisasi dan batas koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menemukan seluruh 5 solusi n dari σ(n) = 72 tanpa melewatkan satu pun.</p>
  <h4>Poin bahasan</h4><p>Pemecahan sistematis σ(n) = 72 dengan mendaftar semua nilai σ(p^a) yang membagi 72: 3, 4, 6, 8, 9, 12, 18, 24, 36, 72 (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar pemetaan σ(p^a) | 72: 3→2; 4→3; 6→5; 8→7; 12→11; 18→17; 24→23; 72→71.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk semua produk faktor yang bernilai 72 dengan himpunan prima saling berbeda: 72 (71); 3·24 (46); 4·18 (51); 6·12 (55); 3·4·6 (30).</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh solusi σ(n) = 72 adalah {30, 46, 51, 55, 71} — 5 bilangan. Latihan: cari seluruh solusi σ(n) = 60.</p>
  <h4>Batas Cakupan</h4><p>Untuk c lebih dari 150, pencabangan pohon faktor sebaiknya dibantu program komputer.</p>
  <h4>Keterkaitan</h4><p>Mengonsolidasikan teknik inversi Bab 16B dalam kasus yang lebih kaya.</p>
  <h4>Kesalahan umum</h4><p>Mengira 9 = σ(8) padahal 8 bukan prima, atau melewatkan kasus 3 faktor prima (30 = 2·3·5).</p>
  </details>

  <details>
  <summary><h3>D. Analisis indeks kelimpahan keluarga n = 2^a · 3^b · 5^c</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peta nilai indeks I(n) = σ(n)/n pada bilangan 5-halus (smooth) untuk mengamati lonjakan dari kurang → sempurna → berlimpah → 3-sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mencari batas tertinggi teoritis I(2^a 3^b 5^c) saat a, b, c → ∞.</p>
  <h4>Poin bahasan</h4><p>Batas atas sup I(2^a 3^b 5^c) = (2/1)(3/2)(5/4) = 15/4 = 3,75 (Hardy & Wright, 2008).</p>
  <h4>Definisi &amp; notasi</h4><p>I(2^a 3^b 5^c) = (2 − 2^{−a})(3/2 − (1/2)3^{−b})(5/4 − (1/4)5^{−c}) kurang dari 3,75.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai ini tidak pernah mencapai 4, sehingga tidak ada bilangan 4-sempurna yang hanya tersusun dari prima 2, 3, dan 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 6 (I = 2,00), n = 12 (I = 2,33), n = 120 (I = 3,00, 3-sempurna), n = 180 (I = 3,033), n = 360 (I = 3,25), n = 720 (I = 3,36). Latihan: buktikan bahwa bilangan 4-sempurna memerlukan sedikitnya satu faktor prima lebih besar dari 5.</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke bilangan 7-halus hanya diberikan sebagai soal latihan tambahan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan batas atas deret geometri (Bab 3B) dengan bilangan multiperfect (Bab 3E).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari bilangan 4-sempurna dengan memperbesar eksponen 2, 3, dan 5 tanpa memeriksa batas sup = 3,75.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi pasangan persahabatan dan dinamika lintasan mini</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pengujian pasangan persahabatan (2.620, 2.924) dengan penelusuran lintasan aliquot sampai terminasi atau siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyusun laporan verifikasi 2 pasangan sekaligus serta membandingkan sifat regulernya.</p>
  <h4>Poin bahasan</h4><p>Verifikasi (2.620, 2.924) dan (5.020, 5.564); identifikasi pasangan reguler vs tak reguler (Pomerance, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>2.620 = 2² · 5 · 131; 2.924 = 2² · 17 · 43.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung σ(2.620) dan σ(2.924), pastikan keduanya sama dengan 2.620 + 2.924 = 5.544, lalu periksa fpb(2.620, 2.924).</p>
  <h4>Contoh &amp; latihan</h4><p>σ(2.620) = 7·6·132 = 5.544; σ(2.924) = 7·18·44 = 5.544; jumlahnya 5.544! fpb = 4 dengan M = 655 dan N = 731 (keduanya ganjil → reguler tipe (2, 2)). Latihan: verifikasi pasangan (5.020, 5.564) dan tentukan tipe regulernya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji siklus ramah panjang di atas orde 5.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9 dan Bab 11 dalam evaluasi studi kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa hanya pasangan tipe (2, 1) dari aturan Thabit yang bersifat reguler.</p>
  </details>

  <details>
  <summary><h3>F. Sintesis Buku 11 dan jembatan menuju Inversi Möbius (Buku 12)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh jalur konseptual dari τ(n) dan σ(n) menuju kajian inversi Möbius dan konvolusi Dirichlet di Buku 12 serta masalah terbuka di Buku 39.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memetakan keterkaitan logis 18 bab Buku 11 dan mengidentifikasi pertanyaan yang akan dijawab di Buku 12.</p>
  <h4>Poin bahasan</h4><p>Alur penuh: τ, σ, σ_k (Bab 1–2) → Klasifikasi (Bab 3) → Euclid–Euler (Bab 4) → Mersenne & Fermat (Bab 5–7) → Sempurna Ganjil (Bab 8) → Persahabatan, Ramah & Aliquot (Bab 9–11) → Batas, Rata-rata, Geometri, HCN & Persamaan (Bab 12–16) → Audit & Studi Kasus (Bab 17–18) (Rosen, 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi: inversi Σ_{d|n} f(d) = g(n) → f(n) = Σ_{d|n} μ(d) g(n/d) menjadi fokus Buku 12; sifat konjektur terbuka → Buku 39.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa akhir: mampu membuktikan Euclid–Euler, menguji M_p dengan Lucas–Lehmer, membuktikan 945 berlimpah ganjil terkecil, dan menghitung D(x) lewat trik hiperbola?</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek akhir: pilih satu bilangan bulat komposit berurutan dari tanggal lahir Anda yang telah dikali 12; hitung τ, σ, s, I, klasifikasi, lintasan aliquot 5 langkah pertama, dan posisi dalam rasio Grönwall. Latihan: tuliskan satu paragraf penghubung antara fungsi σ(n) dan inversi Möbius.</p>
  <h4>Batas Cakupan</h4><p>Tidak memaparkan pembuktian inversi Möbius di sini; hanya membuka jembatan konseptual.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 11 dan menyambungkan estafet Rumpun 03 menuju Buku 12 (Inversi Mobius dan Fungsi Aritmetik Lanjutan).</p>
  <h4>Kesalahan umum</h4><p>Mempelajari bilangan sempurna dan Mersenne sebagai fakta terisolasi tanpa mengaitkannya dengan teori fungsi aritmetik multiplikatif.</p>
  </details>

</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
<li>Apostol, T. M. (1976). <em>Introduction to Analytic Number Theory</em>. Undergraduate Texts in Mathematics. Springer-Verlag New York. ISBN 978-0-387-90163-3.</li>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). McGraw-Hill. ISBN 978-0-07-338314-9.</li>
<li>GIMPS (Great Internet Mersenne Prime Search). (2024). <em>GIMPS Discovers Largest Known Prime Number: 2^136,279,841 − 1</em>. https://www.mersenne.org/primes/?press=M136279841</li>
<li>Hardy, G. H. &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (6th ed., ed. D. R. Heath-Brown, J. H. Silverman, &amp; A. Wiles). Oxford University Press. ISBN 978-0-19-921986-5.</li>
<li>Pomerance, C. (2011). <em>Amicable Numbers</em> (lecture notes, Dartmouth College). https://math.dartmouth.edu/~carlp/amicabletalk.pdf</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Pearson / Addison-Wesley. ISBN 978-1-292-05514-5.</li>
</ul>
