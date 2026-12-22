<h1>Fungsi Euler Phi dan Fungsi Aritmetik Multiplikatif</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> fungsi Euler phi, sifat multiplikatif, identitas jumlah atas pembagi, serta hubungan phi dengan sistem residu; fungsi pembagi dan jumlahnya menjadi milik Buku 11, inversi Mobius beserta identitas turunannya menjadi milik Buku 12, teorema Euler terkaitnya menjadi milik Buku 09, serta ordo dan akar primitif menjadi milik Buku 13.</p>

<p><strong>Sumber Rujukan Primer:</strong></p>
<ul>
  <li>Apostol, T. M. (1976; cetak ulang 1998). <em>Introduction to Analytic Number Theory</em>. Undergraduate Texts in Mathematics. Springer. ISBN 978-0-387-90163-3 (0-387-90163-9). <a href="https://books.google.com/books/about/Introduction_to_Analytic_Number_Theory.html?id=Il64dZELHEIC">Google Books</a></li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (ed. ke-6, disunting R. Heath-Brown, J. Silverman, &amp; A. Wiles). Oxford University Press. ISBN 978-0-19-921986-5 (0-19-921986-9). <a href="https://global.oup.com/academic/product/an-introduction-to-the-theory-of-numbers-9780199219865">Oxford University Press</a></li>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (ed. ke-7). McGraw-Hill. ISBN 978-0-07-338314-9 (0-07-338314-7). <a href="https://www.mheducation.com/highered/product/elementary-number-theory-burton.html">McGraw-Hill</a></li>
</ul>

<details>
<summary><h2>Bab 1: Ruang Fungsi Aritmetik dan Operasi Aljabar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan definisi fungsi aritmetik, operasi titik, serta kerangka konvolusi Dirichlet sebagai bahasa aljabar bersama bagi seluruh pembahasan fungsi Euler phi dan keluarga multiplikatif pada buku ini.</p>

  <details>
  <summary><h3>A. Definisi fungsi aritmetik bernilai kompleks</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan domain bilangan bulat positif, kodomain kompleks, dan cara membedakan sifat analitik dari sifat aritmetik suatu fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merumuskan definisi formal fungsi aritmetik serta mengklasifikasikan contoh fungsi bernilai bilangan bulat positif, rasional, dan kompleks secara tepat.</p>
  <h4>Poin bahasan</h4><p>Domain bilangan asli mulai dari 1; representasi nilai fungsi sebagai barisan terindeks; fungsi bernilai riil versus bernilai kompleks; identifikasi nilai awal f(1) dalam penyusunan sifat aljabar; konteks penyajian pada Apostol (1976/1998) Bab 2; rujukan Apostol (1976/1998, Bab 2.1–2.6, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi aritmetik adalah pemetaan f dari himpunan bilangan bulat positif N = {1, 2, 3, ...} ke himpunan bilangan kompleks C. Nilai f pada n ditulis f(n). Himpunan semua fungsi aritmetik dilambangkan A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dilakukan per elemen: f(n) dihitung dari representasi faktorisasi prima atau sifat keterbagian n. Untuk memverifikasi kesamaan dua fungsi f dan g, periksa f(n) = g(n) untuk seluruh n ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan u(n) = 1 untuk setiap n, dan id(n) = n. Hitung u(15) + id(15) = 1 + 15 = 16. Latihan: tentukan apakah fungsi g(n) = (-1)^n dan h(n) = sqrt(n) termasuk fungsi aritmetik bernilai kompleks dan hitung nilainya pada n = 1, 4, 9.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi pada bilangan bulat negatif atau nol; sifat analitik deret Dirichlet serta kelanjutan meromorfiknya diserahkan ke cabang Kalkulus dan buku teori bilangan analitik lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi notasi untuk seluruh subbab pada Bab 1 hingga Bab 19; merujuk sifat keterbagian dasar dari rumpun 01.</p>
  <h4>Kesalahan umum</h4><p>Menganggap domain fungsi aritmetik selalu dimulai dari nol sehingga menimbulkan pembagian dengan nol atau konflik nilai pada n = 0.</p>
  </details>

  <details>
  <summary><h3>B. Penjumlahan titik dan perkalian titik</h3></summary>
  <p><strong>Catatan:</strong> Membahas struktur gelanggang komutatif sederhana pada ruang fungsi aritmetik melalui operasi per titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melakukan operasi penjumlahan, pengurangan, perkalian skalar, dan perkalian titik antar-fungsi aritmetik serta memeriksa sifat aljabarnya.</p>
  <h4>Poin bahasan</h4><p>Operasi (f + g)(n) dan (f · g)(n); elemen nol dan elemen satuan titik u(n) = 1; pembagi nol pada gelanggang fungsi titik; tidak adanya invers perkalian titik bila f(n) = 0 pada suatu n; rujukan Apostol (1976/1998, Bab 2.1–2.6, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f, g dalam A dan skalar c dalam C, didefinisikan (f + g)(n) = f(n) + g(n), (cf)(n) = c·f(n), dan (f·g)(n) = f(n)g(n) bagi setiap n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan invers titik: suatu fungsi f memiliki invers g terhadap perkalian titik jika dan hanya jika f(n) ≠ 0 untuk semua n ≥ 1, dengan g(n) = 1/f(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f(n) = n dan g(n) = 2n − 1, maka (f·g)(6) = 6 × 11 = 66 dan (f + g)(6) = 6 + 11 = 17. Latihan: berikan dua fungsi tak nol f dan g dalam A sehingga (f·g)(n) = 0 untuk seluruh n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Struktur ruang vektor topologis maupun norma operator tidak dibahas; hanya operasi aljabar titik hingga yang diperlukan bagi fungsi aritmetik elementer.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kontras langsung terhadap konvolusi Dirichlet pada Subbab 1C dan sifat multiplikatif pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan perkalian titik (f·g)(n) dengan komposisi fungsi f(g(n)) atau dengan konvolusi Dirichlet (f * g)(n).</p>
  </details>

  <details>
  <summary><h3>C. Konvolusi Dirichlet sebagai perkalian struktural</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan operasi biner antar-fungsi aritmetik yang menjumlahkan hasil kali atas pasangan pembagi komplementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung nilai konvolusi Dirichlet (f * g)(n) untuk bilangan bulat positif n menggunakan daftar pembagi positif serta memahami sifat komutatifnya.</p>
  <h4>Poin bahasan</h4><p>Definisi penjumlahan atas pembagi d | n; bentuk simetris d dan n/d; sifat komutatif dan asosiatif; perbedaan hasil terhadap perkalian titik; rujukan definisi Apostol (1976/1998) Bab 2.6; rujukan Apostol (1976/1998, Bab 2.1–2.6, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvolusi Dirichlet dari f dan g ditulis f * g dan didefinisikan sebagai (f * g)(n) = Σ_{d | n} f(d) g(n/d) = Σ_{ab = n} f(a) g(b), dengan a, b ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) daftar semua pembagi positif d dari n; (2) pasangkan setiap d dengan n/d; (3) kalikan f(d) dengan g(n/d); (4) jumlahkan seluruh suku hasil kali tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = u (konstan 1) dan g = id pada n = 12, pembagi 12 adalah {1, 2, 3, 4, 6, 12}. Maka (u * id)(12) = 12 + 6 + 4 + 3 + 2 + 1 = 28. Latihan: hitung (id * id)(10) dan bandingkan dengan (id · id)(10) = 100.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap teorema inversi Möbius dan manipulasi invers konvolusi terhadap μ(n) menjadi milik Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung Bab 5 (konvolusi fungsi multiplikatif) dan Bab 6 (identitas Gauss φ * u = id).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagi 1 dan n sendiri ketika mendaftar pasangan (d, n/d) dalam penjumlahan konvolusi.</p>
  </details>

  <details>
  <summary><h3>D. Fungsi identitas Dirichlet ε(n)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan unsur netral bagi konvolusi Dirichlet beserta pembedaannya dari fungsi satuan titik u(n) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa ε(n) bertindak sebagai elemen identitas bagi konvolusi Dirichlet dan membedakannya secara tegas dari u(n).</p>
  <h4>Poin bahasan</h4><p>Definisi piecewise ε(1) = 1 dan ε(n) = 0 untuk n &gt; 1; verifikasi (f * ε)(n) = f(n) untuk setiap n; notasi simbol floor ⌊1/n⌋; peran ε dalam persamaan inversi konvolusi; rujukan Apostol (1976/1998, Bab 2.1–2.6, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi identitas Dirichlet ε : N → C didefinisikan oleh ε(1) = 1 dan ε(n) = 0 untuk semua bilangan bulat n ≥ 2. Secara ekivalen ε(n) = ⌊1/n⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti identitas: pada (f * ε)(n) = Σ_{d | n} f(d) ε(n/d), satu-satunya suku tak nol terjadi saat n/d = 1, yakni d = n, sehingga jumlahnya tepat f(n)·1 = f(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 18, hitung (id * ε)(18) = id(18)ε(1) + 0 + ... + 0 = 18. Sebaliknya (id * u)(18) = 1 + 2 + 3 + 6 + 9 + 18 = 39 ≠ 18. Latihan: buktikan bahwa ε unik sebagai elemen identitas kiri maupun kanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi Möbius μ sebagai invers Dirichlet dari u; topik tersebut dibahas tuntas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 3 untuk menguji sifat multiplikatif trivial dan pada Bab 5 saat merumuskan syarat invers Dirichlet.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi konstan u(n) = 1 adalah identitas konvolusi Dirichlet padahal u hanya identitas bagi perkalian titik.</p>
  </details>

  <details>
  <summary><h3>E. Keluarga fungsi dasar id_k, u, dan N</h3></summary>
  <p><strong>Catatan:</strong> Merangkum fungsi pangkat id_k serta kaitannya dengan notasi standar pada literatur klasik Hardy &amp; Wright serta Apostol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali variasi notasi fungsi pangkat aritmetik dalam literatur primer dan menerjemahkannya secara konsisten ke notasi buku ini.</p>
  <h4>Poin bahasan</h4><p>Fungsi pangkat id_k(n) = n^k; kasus khusus k = 0 menghasilkan u(n) = 1 dan k = 1 menghasilkan id(n) = n; fungsi indikator bilangan 1 yaitu ε; perbandingan notasi Apostol (I, u, N_α) dengan Hardy &amp; Wright; rujukan Apostol (1976/1998, Bab 2.1–2.6, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan kompleks α, fungsi pangkat didefinisikan id_α(n) = n^α. Dalam teks ini, id_0 ditulis u, id_1 ditulis id, dan nilai α berupa bilangan bulat tak negatif k pada pembahasan elementer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perkalian titik antar-fungsi pangkat: (id_a · id_b)(n) = n^a · n^b = n^{a+b} = id_{a+b}(n). Untuk konvolusi, (id_0 * id_0)(n) menghitung banyaknya pembagi positif n.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung id_2(6) = 36, id_3(4) = 64, dan (u * id_2)(4) = 1^2 + 2^2 + 4^2 = 21. Latihan: nyatakan konvolusi (id_1 * u)(p^2) untuk bilangan prima p dalam bentuk polinomial terhadap p.</p>
  <h4>Batas Cakupan</h4><p>Eksplorasi fungsi jumlah pembagi σ_k(n) = (id_k * u)(n) dan bilangan sempurna diserahkan sepenuhnya ke Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menyediakan notasi ringkas bagi identitas Gauss (Bab 6) dan fungsi totien Jordan J_k (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menulis id_k(n) sebagai perkalian k·n alih-alih perpangkatan n^k.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi Euler φ(n) dan Sistem Residu Tereduksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun definisi kombinatorik dan kongruensial fungsi totien Euler φ(n), memetakan sistem residu tereduksi modulo n, serta membuktikan sifat paritas dan simetri elemen koprima.</p>

  <details>
  <summary><h3>A. Definisi formal fungsi totien Euler φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan φ(n) secara tepat melalui syarat faktor persekutuan terbesar dan nilai batas φ(1) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyatakan definisi formal φ(n) dan menghitung nilai φ(n) untuk bilangan kecil n ≤ 20 secara langsung dari daftar elemen koprima.</p>
  <h4>Poin bahasan</h4><p>Pencacahan bilangan bulat 1 ≤ k ≤ n dengan gcd(k, n) = 1; kesepakatan fundamental gcd(1, 1) = 1 sehingga φ(1) = 1; interpretasi kombinatorik sebagai banyaknya pecahan murni k/n yang tidak dapat disederhanakan; rujukan Burton (2011) Bab 7.2; rujukan Burton (2011, Bab 7.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat positif n, fungsi Euler φ(n) adalah kardinalitas himpunan R_n = {k ∈ Z : 1 ≤ k ≤ n dan gcd(k, n) = 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur langsung: uji setiap k dari 1 hingga n menggunakan algoritma Euclid untuk memeriksa gcd(k, n) = 1, lalu cacah banyaknya k yang lolos syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12, kandidat koprima dalam {1..12} adalah {1, 5, 7, 11}, sehingga φ(12) = 4. Untuk n = 15, himpunannya {1, 2, 4, 7, 8, 11, 13, 14}, maka φ(15) = 8. Latihan: tentukan himpunan R_n dan nilai φ(n) untuk n = 18 dan n = 20.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan totien ke gelanggang bilangan bulat Gauss atau medan bilangan aljabar; fokus terbatas pada Z.</p>
  <h4>Keterkaitan</h4><p>Menggunakan definisi gcd dan koprimalitas dari rumpun 01; menjadi objek sentral seluruh bab selanjutnya.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan φ(1) = 0 karena mengira 1 bukan bilangan bulat positif yang koprima dengan dirinya sendiri.</p>
  </details>

  <details>
  <summary><h3>B. Sistem residu tereduksi modulo n</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan definisi pencacahan φ(n) dengan kelas kongruensi saling asing yang koprima dengan modulus n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji apakah suatu himpunan berisi k bilangan bulat membentuk sistem residu tereduksi modulo n dan membuktikan bahwa kardinalitasnya selalu φ(n).</p>
  <h4>Poin bahasan</h4><p>Pengertian kelas residu koprima; sifat invarian gcd(a, n) = gcd(b, n) bila a ≡ b (mod n); pergeseran sistem residu {a_1, ..., a_{φ(n)}} oleh perkalian elemen koprima c; rujukan Hardy &amp; Wright (2008) Bab 5.4; rujukan Burton (2011, Bab 7.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan S = {r_1, r_2, ..., r_m} disebut sistem residu tereduksi (SRT) modulo n jika: (1) setiap r_i memenuhi gcd(r_i, n) = 1; (2) unsur-unsurnya saling tak kongruen modulo n; dan (3) setiap bilangan bulat yang koprima dengan n kongruen dengan tepat satu r_i modulo n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lemma permutasi: jika S = {r_1, ..., r_t} adalah SRT mod n dan gcd(c, n) = 1, maka cS = {cr_1, ..., cr_t} juga merupakan SRT mod n.</p>
  <h4>Contoh &amp; latihan</h4><p>Modulo 10, himpunan {1, 3, 7, 9} maupun {11, −7, 17, −1} keduanya SRT karena setiap unsurnya koprima dengan 10 dan kongruen dengan 1, 3, 7, 9 secara berurutan. Latihan: kalikan {1, 5, 7, 11} dengan c = 5 mod 12 dan buktikan hasilnya tetap SRT mod 12.</p>
  <h4>Batas Cakupan</h4><p>Teorema Euler a^{φ(n)} ≡ 1 (mod n) tidak dibuktikan ulang di sini karena menjadi milik Buku 09.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada pembuktian multiplikativitas φ (Bab 4) dan struktur grup unit (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bilangan bulat negatif yang tidak saling bebas residu atau bilangan yang berbagi faktor genap dengan modulus genap.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi φ(p) pada bilangan prima dan karakterisasinya</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan ekuivalensi dua arah antara keprimaan suatu bilangan bulat p dan nilai φ(p) = p − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa φ(n) = n − 1 jika dan hanya jika n adalah bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Bukti arah maju: prima p hanya memiliki pembagi positif 1 dan p, maka semua 1 ≤ k ≤ p−1 koprima; bukti arah balik dengan kontraposisi: jika n komposit, ada pembagi sejati d dengan 1 &lt; d pembagi sejati n sehingga gcd(d, n) = d &gt; 1; rujukan Burton (2011, Bab 7.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima p &gt; 1 memiliki himpunan residu tereduksi kanonik {1, 2, ..., p − 1} berukuran p − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakterisasi: untuk bilangan bulat n ≥ 2, berlaku φ(n) = n − 1 ⇔ n prima, dan φ(n) ≤ n − 2 ⇔ n komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 13, φ(13) = 12; untuk p = 29, φ(29) = 28. Untuk bilangan komposit n = 9, karena 3 | 9 dan 6 | 9 maka φ(9) = 6 ≤ 7. Latihan: tentukan semua bilangan bulat n ≥ 2 dengan φ(n) ≥ n − 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan sebagai uji keprimaan algoritmik praktis karena menghitung φ(n) umumnya setara sulit dengan memfaktorisasi n.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus dasar bagi rumus pangkat prima φ(p^k) pada Bab 4 dan batas atas φ(n) pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap φ(1) = 0 mengikuti pola φ(p) = p − 1 sehingga keliru menyimpulkan 1 prima atau memakai rumus yang salah untuk n = 1.</p>
  </details>

  <details>
  <summary><h3>D. Pasangan simetris k dan n − k serta paritas φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap simetri involusi k ↦ n − k pada himpunan residu tereduksi yang langsung membuktikan φ(n) selalu genap untuk n ≥ 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan sifat gcd(n − k, n) = gcd(k, n) dan menggunakannya untuk menurunkan paritas genap φ(n) bagi setiap n ≥ 3.</p>
  <h4>Poin bahasan</h4><p>Lemma keterbagian selisih; tidak adanya titik tetap k = n − k dalam R_n untuk n ≥ 3 karena n/2 tidak koprima dengan n saat n genap ≥ 4; pengelompokan pasangan saling asing; dua pengecualian tunggal φ(1) = 1 dan φ(2) = 1; rujukan Burton (2011, Bab 7.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan refleksi modulo n adalah dua elemen berbeda k dan n − k dalam {1, ..., n − 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti genap: jika gcd(k, n) = 1 dan 1 ≤ k ≤ n − 1, maka gcd(n − k, n) = gcd(k, n) = 1. Persamaan k = n − k menghasilkan n = 2k, yang untuk n ≥ 3 berimplikasi gcd(k, 2k) = k ≥ 2 ≠ 1. Jadi semua anggota R_n berpasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 16, R_{16} terbagi menjadi 4 pasangan: (1, 15), (3, 13), (5, 11), (7, 9), sehingga φ(16) = 8. Latihan: pasangkan elemen R_{21} dan periksa apakah ada elemen yang berpasangan dengan dirinya sendiri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembagian kelipatan 4 atau 2^r pada φ(n); pendalaman tersebut dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyediakan syarat perlu ketiadaan solusi m ganjil pada persamaan totien φ(n) = m di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim φ(n) genap untuk seluruh bilangan bulat positif n tanpa mengecualikan n = 1 dan n = 2.</p>
  </details>

  <details>
  <summary><h3>E. Rumus jumlah seluruh bilangan koprima kurang dari n</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pasangan simetri k dan n − k untuk menghitung jumlah eksak semua elemen kanonik dalam R_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan dan menerapkan identitas jumlah Σ_{1 ≤ k ≤ n, gcd(k,n)=1} k = ½ n φ(n) untuk n ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Teknik penjumlahan balik ala Gauss pada himpunan R_n; verifikasi kasus n = 2 (½·2·1 = 1); kegagalan rumus pada n = 1 (menghasilkan ½ ≠ 1); implikasi jumlah rata-rata elemen R_n sama dengan n/2; rujukan Burton (2011, Bab 7.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Didefinisikan S(n) = Σ_{k ∈ R_n} k sebagai jumlah semua bilangan bulat positif tidak lebih dari n yang koprima dengan n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 2, 2S(n) = Σ_{k ∈ R_n} (k + (n − k)) = n·φ(n), sehingga S(n) = (1/2) n φ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12, R_{12} = {1, 5, 7, 11} dengan jumlah 1 + 5 + 7 + 11 = 24; rumus memberi ½·12·4 = 24. Untuk n = 15, ½·15·8 = 60. Latihan: hitung jumlah semua pecahan tereduksi k/18 dengan 0 &lt; k &lt; 18.</p>
  <h4>Batas Cakupan</h4><p>Jumlah pangkat lebih tinggi Σ_{k ∈ R_n} k^2 yang melibatkan fungsi Bernoulli tidak dicakup pada bab elementer ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan verifikasi penting pada Bab 18 dan kontrol kualitas tabel di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus ½ n φ(n) untuk n = 1 sehingga memperoleh ½ padahal jumlah elemen {1} adalah 1.</p>
  </details>

  <details>
  <summary><h3>F. Tafsiran φ(n) pada pecahan tereduksi dan lingkaran satuan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua interpretasi geometris dan aritmetik agar definisi φ(n) terhubung dengan struktur pecahan dan akar satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menafsirkan φ(n) sebagai banyaknya pecahan murni berpenyebut n dalam bentuk paling sederhana serta banyaknya akar satuan primitif ke-n.</p>
  <h4>Poin bahasan</h4><p>Korespondensi k ∈ R_n ↔ pecahan k/n dengan gcd(k, n) = 1; hubungan dengan barisan Farey orde N; pemetaan k ↦ exp(2πik/n) menuju akar satuan primitif di bidang kompleks; rujukan Burton (2011, Bab 7.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kompleks ζ = exp(2πik/n) adalah akar satuan primitif ke-n bila ζ^n = 1 dan ζ^d ≠ 1 untuk setiap 1 ≤ d &lt; n; syarat ini setara dengan gcd(k, n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyaknya pecahan tereduksi di selang (0, 1] dengan penyebut tepat n adalah φ(n). Total pecahan tereduksi di [0, 1] dengan penyebut ≤ N adalah 1 + Σ_{n=1}^{N} φ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6, pecahan tereduksi berpenyebut 6 di (0, 1) adalah 1/6 dan 5/6 (sebanyak φ(6) = 2), bersesuaian dengan akar satuan primitif exp(iπ/3) dan exp(5iπ/3). Latihan: hitung banyaknya suku dalam barisan Farey F_8 menggunakan nilai φ(1)..φ(8).</p>
  <h4>Batas Cakupan</h4><p>Teori polinomial siklotomik Φ_n(x) dan sifat tak tereduksiannya di Q[x] diserahkan ke cabang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi bagi jumlah parsial Φ(x) dan kerapatan kisi terlihat pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan pecahan 0/1 saat menghitung kardinalitas total barisan Farey F_N.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat Multiplikatif dan Multiplikatif Penuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan konsep multiplikatif sebagai mekanisme utama yang mereduksi perhitungan fungsi aritmetik pada sembarang bilangan bulat menjadi evaluasi pada pangkat bilangan prima.</p>

  <details>
  <summary><h3>A. Definisi fungsi multiplikatif dan kondisi f(1) = 1</h3></summary>
  <p><strong>Catatan:</strong> Menekankan syarat koprimalitas gcd(m, n) = 1 dan alasan mengapa fungsi identik nol dikecualikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyatakan definisi resmi fungsi multiplikatif serta membuktikan bahwa setiap fungsi multiplikatif tak nol wajib memenuhi f(1) = 1.</p>
  <h4>Poin bahasan</h4><p>Syarat f(mn) = f(m)f(n) khusus untuk gcd(m, n) = 1; pengecualian fungsi nol identik f ≡ 0; pembuktian cepat f(1) = f(1·1) = f(1)^2 dengan asumsi f(n_0) ≠ 0; rujukan Apostol (1976/1998) Bab 2.5; rujukan Apostol (1976/1998, Bab 2.5, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi aritmetik f yang tidak identik nol disebut multiplikatif jika untuk setiap pasangan bilangan bulat positif m dan n dengan gcd(m, n) = 1 berlaku f(mn) = f(m)f(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti f(1) = 1: pilih n_0 ≥ 1 dengan f(n_0) ≠ 0. Karena gcd(n_0, 1) = 1, maka f(n_0) = f(n_0·1) = f(n_0)f(1). Membagi kedua ruas dengan f(n_0) menghasilkan f(1) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji apakah f(n) = 2^{ω(n)} (dengan ω(n) jumlah faktor prima berbeda) multiplikatif: karena ω(mn) = ω(m) + ω(n) saat gcd(m, n) = 1, maka 2^{ω(mn)} = 2^{ω(m)}·2^{ω(n)}. Latihan: buktikan fungsi g(n) = 3 jika n &gt; 1 dan g(1) = 1 tidak multiplikatif.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sifat multiplikatif pada gelanggang Dedekind maupun fungsi dua peubah tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi bukti multiplikativitas φ (Bab 4) dan sifat penutupan konvolusi (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan f(mn) = f(m)f(n) pada pasangan m dan n yang tidak saling prima seperti m = 4 dan n = 6.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi multiplikatif penuh (completely multiplicative)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kelas yang lebih ketat di mana syarat koprimalitas dihapus sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan fungsi multiplikatif penuh dari multiplikatif biasa melalui uji pangkat prima f(p^k) = [f(p)]^k.</p>
  <h4>Poin bahasan</h4><p>Persamaan f(mn) = f(m)f(n) untuk semua m, n ≥ 1; ekuivalensi f(p^k) = f(p)^k bagi setiap prima p dan eksponen k ≥ 1; contoh id_k(n) = n^k, ε(n), dan fungsi Liouville λ(n); rujukan Apostol (1976/1998, Bab 2.5, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi aritmetik f (tidak identik nol) disebut multiplikatif penuh jika f(mn) = f(m)f(n) berlaku untuk seluruh pasangan bilangan bulat positif m dan n tanpa syarat koprimalitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria uji cepat: fungsi multiplikatif f bersifat multiplikatif penuh jika dan hanya jika f(p^k) = (f(p))^k untuk semua prima p dan semua k ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi id_2(n) = n^2 memenuhi id_2(mn) = m^2 n^2 = id_2(m)id_2(n) untuk semua m, n, sehingga multiplikatif penuh. Sebaliknya pada φ: φ(2) = 1 dan φ(4) = 2 ≠ 1^2, sehingga φ bukan multiplikatif penuh. Latihan: periksa apakah f(n) = 1/n multiplikatif penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas karakter Dirichlet modulo q secara menyeluruh; pembahasan tersebut merupakan topik lanjut teori bilangan analitik.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada Bab 5 untuk sifat distributif titik f·(g * h) = (f·g) * (f·h) khusus fungsi multiplikatif penuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap fungsi yang ditulis dalam bentuk perkalian atas faktor prima otomatis multiplikatif penuh.</p>
  </details>

  <details>
  <summary><h3>C. Reduksi evaluasi ke pangkat bilangan prima</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kekuatan utama Teorema Dasar Aritmetika ketika dipadukan dengan fungsi multiplikatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mereduksi nilai f(n) bagi bilangan bulat positif n ≥ 2 menjadi hasil kali f(p_i^{e_i}) berdasarkan faktorisasi prima kanonik.</p>
  <h4>Poin bahasan</h4><p>Induksi pada banyaknya faktor prima berbeda; sifat gcd(p_i^{e_i}, ∏_{j≠i} p_j^{e_j}) = 1; implikasi keunikan fungsi multiplikatif bila nilai pada seluruh pangkat prima diketahui; rujukan Hardy &amp; Wright (2008) Bab 16.2; rujukan Apostol (1976/1998, Bab 2.5, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n = p_1^{e_1} p_2^{e_2} ··· p_r^{e_r} dengan prima berbeda p_i dan eksponen e_i ≥ 1, ekspresi ini adalah faktorisasi prima kanonik dari n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f multiplikatif: f(n) = ∏_{i=1}^{r} f(p_i^{e_i}). Jika f multiplikatif penuh, formula menyederhana menjadi f(n) = ∏_{i=1}^{r} [f(p_i)]^{e_i}.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan f multiplikatif dengan f(p^e) = p^e + 1 untuk prima p dan e ≥ 1. Untuk n = 360 = 2^3·3^2·5, f(360) = f(8)f(9)f(5) = 9·10·6 = 540. Latihan: hitung g(420) bila g multiplikatif dan g(p^e) = e + 1.</p>
  <h4>Batas Cakupan</h4><p>Kompleksitas faktorisasi bilangan bulat besar menjadi ranah algoritma komputasional di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme pembuktian langsung rumus produk Euler pada Bab 4 dan rumus Jordan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memecah faktorisasi dengan faktor yang tidak saling prima seperti menulis f(36) = f(6)f(6) pada fungsi yang hanya multiplikatif biasa.</p>
  </details>

  <details>
  <summary><h3>D. Contoh tandingan: fungsi gagal multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Melatih kewaspadaan analitis melalui contoh fungsi aritmetik alami yang tidak memenuhi syarat multiplikatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membangun contoh tandingan koprima (m, n) yang membantah sifat multiplikatif dari suatu fungsi aritmetik yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Uji kegagalan pada pasangan terkecil koprima seperti (2, 3), (2, 5), atau (3, 4); fungsi aditif seperti ω(n) dan Ω(n); fungsi pergeseran f(n) = n + 1; fungsi floor atau bagian bulat tertentu; rujukan Apostol (1976/1998, Bab 2.5, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menyangkal sifat multiplikatif f, cukup ditemukan satu pasangan bilangan bulat positif (m, n) dengan gcd(m, n) = 1 sehingga f(mn) ≠ f(m)f(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi sistematis: pertama cek f(1) = 1; bila lulus, uji (m, n) = (2, 3), lalu (2, 5), lalu (3, 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi f(n) = n + 1 gagal sejak awal karena f(1) = 2 ≠ 1 (dan f(6) = 7 ≠ 3·4 = 12). Fungsi ω(n) (jumlah faktor prima berbeda) memenuhi ω(1) = 0 ≠ 1 sehingga gagal multiplikatif. Latihan: buktikan f(n) = gcd(n, 6) multiplikatif tetapi bukan multiplikatif penuh, sementara g(n) = lcm(n, 2) tidak multiplikatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelas fungsi hampir-multiplikatif dalam teori probabilistik bilangan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketelitian pembuktian saat menganalisis kesalahan umum pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membantah sifat multiplikatif menggunakan pasangan tak koprima seperti (2, 4).</p>
  </details>

  <details>
  <summary><h3>E. Penutupan di bawah perkalian titik dan pembagian titik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kelas fungsi multiplikatif tertutup terhadap hasil kali dan hasil bagi titik (saat penyebut tak nol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan sifat penutupan fungsi multiplikatif terhadap operasi f·g, f/g, dan f^k untuk skalar bulat k.</p>
  <h4>Poin bahasan</h4><p>Bukti (f·g)(mn) = f(mn)g(mn) = f(m)f(n)g(m)g(n) = (f·g)(m)(f·g)(n) untuk gcd(m, n) = 1; kasus hasil bagi f/g saat g(n) ≠ 0; kasus konjungsi kompleks; ketidaktertutupan terhadap penjumlahan f + g; rujukan Apostol (1976/1998, Bab 2.5, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas M memuat semua fungsi aritmetik multiplikatif; kelas CM ⊂ M memuat semua fungsi multiplikatif penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f, g ∈ M dan g(n) ≠ 0 untuk semua n, maka f·g ∈ M dan f/g ∈ M. Namun secara umum f + g ∉ M karena (f + g)(1) = 2 ≠ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio h(n) = φ(n)/n bersifat multiplikatif karena φ ∈ M dan id ∈ M tak nol. Nilai h(p^e) = 1 − 1/p tidak bergantung pada eksponen e ≥ 1. Latihan: buktikan bahwa f(n) = φ(n)^2 / n bersifat multiplikatif dan hitung nilainya untuk n = 60.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan struktur grup abelian (M, *) di bawah konvolusi Dirichlet dibahas tersendiri pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk memodelkan fungsi rasio φ(n)/n pada Bab 11 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa jumlah dua fungsi multiplikatif tetap merupakan fungsi multiplikatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Nilai φ(p^k) dan Rumus Produk Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat nilai φ pada pangkat prima, membuktikan sifat multiplikatif φ melalui Teorema Sisa Cina, serta menurunkan rumus produk Euler yang menjadi alat hitung utama.</p>

  <details>
  <summary><h3>A. Pencacahan kelipatan p pada himpunan {1, …, p^k}</h3></summary>
  <p><strong>Catatan:</strong> Menyusun argumen komplementer sederhana untuk menghitung elemen yang TIDAK koprima dengan p^k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa pada {1, ..., p^k} terdapat tepat p^{k-1} bilangan bulat yang tidak koprima dengan p^k.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi gcd(a, p^k) &gt; 1 ⇔ p | a; daftar eksplisit kelipatan p yaitu p·1, p·2, ..., p·p^{k-1}; pemisahan himpunan menjadi koprima dan kelipatan p; verifikasi untuk p = 2, 3, 5; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan prima p dan bilangan bulat k ≥ 1, himpunan komplemen C_{p^k} = {a ∈ {1, ..., p^k} : p | a}.</p>
  <h4>Rumus &amp; prosedur</h4><p>|C_{p^k}| = p^k / p = p^{k-1}, sehingga φ(p^k) = p^k − p^{k-1} = p^{k-1}(p − 1) = p^k(1 − 1/p).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 3, k = 3 (n = 27), kelipatan 3 di {1..27} adalah {3, 6, 9, 12, 15, 18, 21, 24, 27} sebanyak 3^2 = 9 bilangan. Maka φ(27) = 27 − 9 = 18. Latihan: hitung φ(32) dan φ(125) serta daftar seluruh kelipatan prima yang dibuang pada {1..25}.</p>
  <h4>Batas Cakupan</h4><p>Argumen tidak berlaku untuk komposit basis a^k karena faktor pembagi komposit saling beririsan.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen pertama dalam penurunan rumus produk Euler pada Subbab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menulis φ(p^k) = (p − 1)^k atau φ(p^k) = p^k − 1 (yang hanya benar bila k = 1).</p>
  </details>

  <details>
  <summary><h3>B. Bukti alternatif φ(p^k) berbasis sifat residu</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi φ(p^k) = p^{k-1}(p − 1) lewat struktur blok berukuran p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi nilai φ(p^k) dengan memecah {1, ..., p^k} menjadi p^{k-1} blok berurutan yang masing-masing membentuk sistem residu lengkap mod p.</p>
  <h4>Poin bahasan</h4><p>Partisi {1, ..., p^k} atas p^{k-1} interval [mp+1, (m+1)p]; tepat p − 1 bilangan dalam setiap blok yang tak habis dibagi p; perluasan intuitif ke masalah pencacahan modulo p^k; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Blok ke-m (0 ≤ m ≤ p^{k-1} − 1) adalah B_m = {mp + 1, mp + 2, ..., mp + p}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap B_m mengandung tepat p − 1 bilangan tak habis dibagi p, sehingga total elemen koprima terhadap p^k adalah p^{k-1} · (p − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 16 = 2^4, ada 8 blok berukuran 2: {1,2}, {3,4}, ..., {15,16}. Masing-masing memuat tepat 1 bilangan ganjil, jadi φ(16) = 8·1 = 8. Latihan: terapkan pemecahan blok untuk n = 49 = 7^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prinsip inklusi-eksklusi untuk n dengan banyak faktor prima berbeda.</p>
  <h4>Keterkaitan</h4><p>Memperjelas mengapa rasio φ(p^k)/p^k = 1 − 1/p invarian terhadap eksponen k ≥ 1.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pencacahan blok dengan ukuran p^2 alih-alih p sehingga salah menghitung elemen yang hanya berbagi satu faktor p.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian multiplikativitas φ melalui Teorema Sisa Cina</h3></summary>
  <p><strong>Catatan:</strong> Menyusun bukti struktural paling bersih bahwa φ(mn) = φ(m)φ(n) apabila gcd(m, n) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan sifat multiplikatif fungsi Euler φ menggunakan bijeksi Teorema Sisa Cina (CRT) antara sistem residu tereduksi.</p>
  <h4>Poin bahasan</h4><p>Konstruksi pemetaan Ψ : R_{mn} → R_m × R_n melalui Ψ(x) = (x mod m, x mod n); verifikasi gcd(x, mn) = 1 ⇔ gcd(x, m) = 1 dan gcd(x, n) = 1; injektivitas dan surjektivitas dari CRT; rujukan Burton (2011) Teorema 7.2; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan kanonik Ψ memetakan setiap x ∈ {1, ..., mn} ke pasangan sisa (r, s) dengan 1 ≤ r ≤ m, 1 ≤ s ≤ n, x ≡ r (mod m), dan x ≡ s (mod n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena gcd(m, n) = 1, CRT menjamin Ψ adalah bijeksi dari {1, ..., mn} ke {1, ..., m} × {1, ..., n}. Pembatasan Ψ pada elemen koprima menghasilkan bijeksi R_{mn} ≅ R_m × R_n, sehingga |R_{mn}| = |R_m|·|R_n|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 3 dan n = 5 (mn = 15), R_3 = {1, 2} dan R_5 = {1, 2, 3, 4}. Pasangan (2, 3) berkorespondensi tunggal dengan x = 8 mod 15. Seluruh 2 × 4 = 8 pasangan tepat membangun R_{15}. Latihan: susun tabel bijeksi 4 × 2 untuk R_{12} ≅ R_4 × R_3.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ulang CRT sendiri tidak diulang karena telah dibahas tuntas pada rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung dekomposisi grup unit (Z/mnZ)^× pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pemetaan Ψ untuk m dan n yang tidak koprima, yang mengakibatkan Ψ gagal injektif maupun surjektif.</p>
  </details>

  <details>
  <summary><h3>D. Penurunan rumus produk Euler φ(n) = n ∏_{p | n} (1 − 1/p)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan rumus pangkat prima dan multiplikativitas menjadi formula kompak untuk seluruh n ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan dan memakai rumus produk Euler baik dari faktorisasi prima maupun sebagai perkalian faktor (p − 1)/p.</p>
  <h4>Poin bahasan</h4><p>Penggabungan φ(n) = ∏ φ(p_i^{e_i}) = ∏ p_i^{e_i}(1 − 1/p_i) = n ∏ (1 − 1/p_i); kasus produk kosong untuk n = 1 menghasilkan φ(1) = 1; bentuk bebas pecahan φ(n) = ∏ p_i^{e_i−1}(p_i − 1); rujukan Hardy &amp; Wright (2008) Teorema 62; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n = ∏_{i=1}^r p_i^{e_i}, rumus produk Euler adalah φ(n) = n ∏_{p | n} (1 − 1/p), dengan produk dijalankan atas semua pembagi prima berbeda p dari n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur komputasi eksak (menghindari galat titik mengambang): mulai dengan hasil = n; untuk setiap faktor prima berbeda p yang membagi n, lakukan hasil ← (hasil // p) × (p − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 360 = 2^3·3^2·5: mulai 360 → bagi 2 kali 1 = 180 → bagi 3 kali 2 = 120 → bagi 5 kali 4 = 96. Cek via pangkat prima: 4·6·4 = 96. Latihan: hitung φ(420) dan φ(2310) dengan metode reduksi berurutan.</p>
  <h4>Batas Cakupan</h4><p>Formula menuntut diketahui faktor prima berbeda dari n; tanpa faktorisasi, formula tidak bisa langsung dievaluasi secara efisien untuk bilangan ratusan digit.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan hitung di hampir seluruh bab berikutnya, termasuk Bab 11, 12, 15, dan 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan faktor prima berulang ke dalam produk, misalnya mengalikan (1 − 1/2) sebanyak tiga kali untuk 2^3.</p>
  </details>

  <details>
  <summary><h3>E. Bukti inklusi-eksklusi sebagai alternatif geometris</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus produk Euler tanpa memakai CRT, melainkan melalui prinsip saringan pada kelipatan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan φ(n) = n ∏_{p | n}(1 − 1/p) untuk dua dan tiga faktor prima berbeda dengan prinsip inklusi-eksklusi.</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan himpunan A_p = {1 ≤ k ≤ n : p | k}; ukuran irisan |A_{p_1} ∩ ··· ∩ A_{p_j}| = n / (p_1 ··· p_j); penjumlahan berganti tanda; identifikasi dengan penjabaran produk ∏(1 − 1/p_i); rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan prima berbeda {p_1, ..., p_r} yang membagi n, R_n = {1, ..., n} \ ⋃_{i=1}^r A_{p_i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua prima p, q | n: φ(n) = n − n/p − n/q + n/(pq) = n(1 − 1/p)(1 − 1/q).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 30 = 2·3·5: 30 − (15 + 10 + 6) + (5 + 3 + 2) − 1 = 30 − 31 + 10 − 1 = 8. Verifikasi rumus produk: 1·2·4 = 8. Latihan: terapkan prinsip inklusi-eksklusi penuh untuk menghitung φ(42).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan ekspansi penuh inklusi-eksklusi menghasilkan 2^r suku sehingga tidak efisien untuk tangan saat r ≥ 4.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi fungsi Möbius μ(d) yang dibahas tuntas pada Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Keliru tanda pada suku irisan ganda atau lupa mengurangkan irisan tripel pada kasus tiga faktor prima.</p>
  </details>

  <details>
  <summary><h3>F. Rumus produk untuk pasangan koprima φ(ab)φ(gcd(a,b))</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan perkalian φ ke pasangan bilangan bulat a dan b yang TIDAK saling prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan dan memakai identitas umum φ(ab) = φ(a)φ(b) · d/φ(d) dengan d = gcd(a, b).</p>
  <h4>Poin bahasan</h4><p>Perbandingan faktor prima pada ab versus a dan b; prima bersama muncul di kedua himpunan sehingga harus disesuaikan faktor (1 − 1/p); kasus khusus d = 1 memulihkan multiplikativitas; kasus khusus a | b memberi φ(ab) = a·φ(b) bila seluruh prima a membagi b; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang a, b ≥ 1, misalkan d = gcd(a, b). Himpunan pembagi prima ab adalah gabungan pembagi prima a dan b, dengan irisan tepat pembagi prima d.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ(ab) = ab ∏_{p | ab}(1 − 1/p) = [a ∏_{p|a}(1 − 1/p)] [b ∏_{p|b}(1 − 1/p)] / ∏_{p|d}(1 − 1/p) = φ(a)φ(b) · d/φ(d).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 12 dan b = 18: d = gcd(12, 18) = 6, φ(12) = 4, φ(18) = 6, φ(6) = 2. Maka φ(216) = 4·6·(6/2) = 72. Cek langsung: 216 = 2^3·3^3 → 4·18 = 72. Latihan: buktikan φ(a^k) = a^{k-1}φ(a) untuk semua a, k ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika diganti dengan operasi lcm tanpa faktor penyesuaian d.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat analisis keterbagian dan rasio pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan φ(d)/d alih-alih mengalikan d/φ(d), sehingga menghasilkan nilai lebih kecil dari φ(a)φ(b).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Konvolusi Dirichlet Fungsi Multiplikatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan bahwa himpunan fungsi multiplikatif membentuk grup abelian di bawah konvolusi Dirichlet serta mengkaji fungsi penjumlahan atas pembagi.</p>

  <details>
  <summary><h3>A. Penutupan kelas multiplikatif di bawah konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema dasar bahwa konvolusi Dirichlet dua fungsi multiplikatif selalu menghasilkan fungsi multiplikatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa jika f, g ∈ M, maka f * g ∈ M menggunakan faktorisasi pembagi bilangan koprima.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi tunggal pembagi d | mn menjadi d = d_1 d_2 dengan d_1 | m dan d_2 | n saat gcd(m, n) = 1; pemisahan jumlah ganda; implikasi langsung bahwa f * u selalu multiplikatif bila f multiplikatif; rujukan Apostol (1976/1998) Teorema 2.14; rujukan Apostol (1976/1998, Bab 2.6–2.16, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gcd(m, n) = 1, setiap pembagi positif d dari mn berkorespondensi satu-satu dengan pasangan (d_1, d_2) di mana d_1 | m, d_2 | n, dan gcd(d_1, d_2) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(f * g)(mn) = Σ_{d_1|m} Σ_{d_2|n} f(d_1 d_2) g((m/d_1)(n/d_2)) = [Σ_{d_1|m} f(d_1)g(m/d_1)] [Σ_{d_2|n} f(d_2)g(n/d_2)] = (f * g)(m)(f * g)(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena φ, u ∈ M, maka φ * u ∈ M. Pada m = 4 dan n = 9: (φ * u)(4) = 1+1+2 = 4 dan (φ * u)(9) = 1+2+6 = 9, sehingga (φ * u)(36) = 36. Latihan: tunjukkan bahwa konvolusi dua fungsi multiplikatif penuh belum tentu multiplikatif penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penutupan terhadap konvolusi uniter atau konvolusi Bi-uniter.</p>
  <h4>Keterkaitan</h4><p>Menyediakan pembuktian alternatif bagi identitas Gauss pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan Σ_{d|mn} menjadi jumlah ganda ketika gcd(m, n) &gt; 1 sehingga pasangan pembagi terhitung ganda.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi penjumlahan atas pembagi F(n) = Σ_{d|n} f(d)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kasus khusus konvolusi dengan fungsi konstan u yang mengubah evaluasi fungsi multiplikatif menjadi deret pada pangkat prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung fungsi penjumlahan F = f * u dari nilai f(p^j) menggunakan sifat multiplikatif F.</p>
  <h4>Poin bahasan</h4><p>Identitas F(p^k) = Σ_{j=0}^{k} f(p^j); contoh F = φ * u = id; contoh F = λ * u (fungsi indikator bilangan kuadrat sempurna); struktur ringkas tanpa menghitung semua pembagi n secara manual; rujukan Apostol (1976/1998, Bab 2.6–2.16, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi aritmetik f, fungsi jumlah pembagi terkait adalah F(n) = Σ_{d | n} f(d) = (f * u)(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f multiplikatif, maka F multiplikatif dan untuk prima p serta k ≥ 1 berlaku F(p^k) = 1 + f(p) + f(p^2) + ··· + f(p^k).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan f(n) = λ(n) = (−1)^{Ω(n)}. Pada p^k, Σ_{j=0}^k (−1)^j bernilai 1 bila k genap dan 0 bila k ganjil. Jadi (λ * u)(n) = 1 jika n kuadrat sempurna dan 0 selainnya. Cek n = 36: F(4)F(9) = 1·1 = 1; n = 12: F(4)F(3) = 1·0 = 0. Latihan: evaluasi (id_2 * u)(100) via faktorisasi prima.</p>
  <h4>Batas Cakupan</h4><p>Kajian mendalam khusus fungsi pembagi τ(n) dan σ(n) serta bilangan sempurna tetap menjadi milik Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju identitas Gauss pada Bab 6 dan totien Jordan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku j = 0 (yaitu f(1) = 1) saat menghitung F(p^k).</p>
  </details>

  <details>
  <summary><h3>C. Eksistensi invers Dirichlet dan kriteria f(1) ≠ 0</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan suatu fungsi aritmetik memiliki kebalikan terhadap konvolusi Dirichlet serta konstruksi rekursif nilainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan apakah suatu fungsi aritmetik memiliki invers Dirichlet dan menghitung nilai f^{-1}(n) untuk bilangan kecil n ≤ 12 secara rekursif.</p>
  <h4>Poin bahasan</h4><p>Syarat perlu dan cukup f(1) ≠ 0; rumus rekursif nilai f^{-1}(1) = 1/f(1) dan f^{-1}(n) = −(1/f(1)) Σ_{d|n, d pembagi sejati n} f(n/d) f^{-1}(d); keunikan invers; invers dari fungsi multiplikatif tetap multiplikatif (Apostol Teorema 2.16); rujukan Apostol (1976/1998, Bab 2.6–2.16, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Invers Dirichlet f^{-1} dari f ∈ A adalah fungsi unik yang memenuhi (f * f^{-1})(n) = ε(n) untuk seluruh n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n &gt; 1: f^{-1}(n) = −(1/f(1)) · Σ_{d | n, d &lt; n} f(n/d) · f^{-1}(d).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = id, kita hitung f^{-1}(1) = 1; f^{-1}(2) = −id(2)·1 = −2; f^{-1}(3) = −3; f^{-1}(4) = −(4·1 + 2·(−2)) = 0; f^{-1}(6) = −(6·1 + 3·(−2) + 2·(−3)) = 6. Secara umum id^{-1}(n) = n μ(n). Latihan: hitung φ^{-1}(n) untuk n = 1, 2, 3, 4, 5, 6.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian rumus tertutup umum menggunakan fungsi Möbius μ(n) diserahkan kepada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menyusun kerangka grup abelian (M, *) pada ruang fungsi multiplikatif.</p>
  <h4>Kesalahan umum</h4><p>Mengira invers Dirichlet dari fungsi f(n) adalah 1/f(n) (yang sebenarnya invers perkalian titik).</p>
  </details>

  <details>
  <summary><h3>D. Sifat distributif perkalian titik pada fungsi multiplikatif penuh</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan identitas aljabar kuat f·(g * h) = (f·g) * (f·h) khusus bila f multiplikatif penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan identitas distributif untuk f multiplikatif penuh dan memakainya untuk menemukan invers Dirichlet f^{-1} = f · μ secara cepat.</p>
  <h4>Poin bahasan</h4><p>Pembuktian langsung memakai f(d)·f(n/d) = f(n) yang hanya berlaku tanpa syarat koprima; kegagalan identitas bila f hanya multiplikatif biasa; konsekuensi (f · g)^{-1} = f · g^{-1} bila f multiplikatif penuh; rujukan Apostol (1976/1998, Bab 2.6–2.16, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f ∈ CM dan g, h ∈ A, berlaku hukum distributif konvolusi terhadap perkalian titik: f·(g * h) = (f·g) * (f·h).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: ((f·g) * (f·h))(n) = Σ_{d|n} f(d)g(d)f(n/d)h(n/d) = f(n) Σ_{d|n} g(d)h(n/d) = (f·(g * h))(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena id ∈ CM, maka id · (u * u) = id * id. Periksa n = 6: ruas kiri 6·4 = 24; ruas kanan 1·6 + 2·3 + 3·2 + 6·1 = 24. Sebaliknya untuk φ ∉ CM pada n = 4: φ(4)(u*u)(4) = 2·3 = 6, sedangkan (φ * φ)(4) = φ(1)φ(4)+φ(2)φ(2)+φ(4)φ(1) = 2+1+2 = 5 ≠ 6. Latihan: uji identitas untuk f = id_2, g = u, h = id pada n = 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas sifat distributif ke deret tak hingga tanpa uji konvergensi mutlak.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat cepat bagi identitas fungsi totien Jordan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum distributif f·(g * h) = (f·g) * (f·h) pada f = φ yang bukan multiplikatif penuh.</p>
  </details>

  <details>
  <summary><h3>E. Struktur grup abelian (M, *) dan deret Bell lokal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aksioma grup pada kelas multiplikatif dan memperkenalkan cara membaca koefisien pangkat prima sebagai deret formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi seluruh aksioma grup abelian pada (M, *) dan menuliskan konvolusi pada pangkat prima sebagai perkalian koefisien polinomial formal.</p>
  <h4>Poin bahasan</h4><p>Penutupan, asosiatif, identitas ε, invers dalam M, komutatif; korespondensi lokal f(p^k) ↔ Σ_{k=0}^∞ f(p^k) x^k (deret Bell); perkalian Cauchy dua deret setara konvolusi Dirichlet pada p^k; rujukan Apostol (1976/1998, Bab 2.6–2.16, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi multiplikatif f dan prima p, deret Bell lokalnya adalah f_p(x) = Σ_{k=0}^∞ f(p^k) x^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>(f * g)_p(x) = f_p(x) · g_p(x), di mana perkalian adalah perkalian Cauchy deret pangkat formal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk u, u_p(x) = 1 + x + x^2 + ··· = 1/(1 − x). Untuk id, id_p(x) = 1 + px + p^2x^2 + ··· = 1/(1 − px). Untuk φ, φ_p(x) = 1 + (p−1)x + p(p−1)x^2 + ··· = (1 − x)/(1 − px). Hasil kali φ_p(x)·u_p(x) = 1/(1 − px) = id_p(x). Latihan: kalikan φ_p(x) dengan 1/(1 − x) hingga suku x^3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvergensi analitik deret Dirichlet L(s, f) maupun produk Euler global.</p>
  <h4>Keterkaitan</h4><p>Menyediakan sudut pandang kompak untuk memeriksa identitas Gauss pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan koefisien alih-alih melakukan perkalian Cauchy saat mengalikan dua deret Bell lokal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Identitas Penjumlahan Gauss Σ_{d|n} φ(d) = n</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tuntas identitas klasik Gauss yang menghubungkan seluruh nilai φ pada pembagi suatu bilangan n kembali ke bilangan n itu sendiri.</p>

  <details>
  <summary><h3>A. Partisi himpunan {1, …, n} menurut gcd(k, n)</h3></summary>
  <p><strong>Catatan:</strong> Membangun bukti kombinatorik paling intuitif dari identitas Gauss tanpa bergantung pada rumus produk Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mempartisi {1, ..., n} menjadi kelas ekivalensi berdasarkan nilai gcd(k, n) dan membuktikan setiap kelas berukuran φ(n/d).</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan C_d = {1 ≤ k ≤ n : gcd(k, n) = d}; substitusi k = d·m menghasilkan gcd(m, n/d) = 1 dengan 1 ≤ m ≤ n/d; penyatuan kelas saling asing; rujukan Burton (2011) Teorema 7.4; rujukan Burton (2011, Bab 7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap pembagi positif d dari n, kelas pembagi adalah C_d(n) = {k ∈ {1, ..., n} : gcd(k, n) = d}.</p>
  <h4>Rumus &amp; prosedur</h4><p>|C_d(n)| = φ(n/d), sehingga n = Σ_{d|n} |C_d(n)| = Σ_{d|n} φ(n/d) = Σ_{c|n} φ(c) dengan substitusi c = n/d.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 12, C_1 = {1, 5, 7, 11} (ukuran φ(12)=4); C_2 = {2, 10} (ukuran φ(6)=2); C_3 = {3, 9} (ukuran φ(4)=2); C_4 = {4, 8} (ukuran φ(3)=2); C_6 = {6} (ukuran φ(2)=1); C_{12} = {12} (ukuran φ(1)=1). Total = 4+2+2+2+1+1 = 12. Latihan: susun partisi lengkap C_d untuk n = 15.</p>
  <h4>Batas Cakupan</h4><p>Bukti hanya berlaku untuk himpunan berhingga {1, ..., n} dan pembagi positif.</p>
  <h4>Keterkaitan</h4><p>Menyediakan pemeriksaan silang paling andal pada konstruksi tabel di Bab 15 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Salah memasangkan ukuran kelas sebagai φ(d) alih-alih φ(n/d), meski jumlah total seluruh pembagi tetap sama karena simetri d ↔ n/d.</p>
  </details>

  <details>
  <summary><h3>B. Bukti alternatif melalui sifat multiplikatif dan deret teleskopik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas Gauss dengan mereduksinya ke kasus pangkat prima yang runtuh secara teleskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan Σ_{d|n} φ(d) = n dari sifat multiplikatif F = φ * u dan penjumlahan teleskopik pada p^k.</p>
  <h4>Poin bahasan</h4><p>Pembagi dari p^k hanyalah 1, p, p^2, ..., p^k; penulisan φ(p^j) = p^j − p^{j-1} untuk j ≥ 1; penyusunan ulang jumlah teleskopik menjadi p^k; penggunaan penutupan konvolusi (Bab 5A); rujukan Burton (2011, Bab 7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Didefinisikan F(n) = (φ * u)(n) = Σ_{d|n} φ(d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk prima p dan k ≥ 1: F(p^k) = 1 + (p − 1) + (p^2 − p) + ··· + (p^k − p^{k-1}) = p^k. Karena F multiplikatif, F(n) = ∏ p_i^{e_i} = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 36 = 2^2 · 3^2: F(4) = 1 + 1 + 2 = 4 dan F(9) = 1 + 2 + 6 = 9, maka F(36) = 4 × 9 = 36. Cek langsung: 1+1+2+2+2+6+4+6+12 = 36. Latihan: buktikan jumlah Σ_{d|n} φ(d) = n untuk n = 60 dengan memfaktorkan menjadi F(4)F(3)F(5).</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan sebagai pengganti pembuktian multiplikativitas φ (karena bergantung pada φ ∈ M).</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan contoh deret Bell pada Bab 5E dan generalisasi Jordan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menulis φ(1) = 1 − p^{-1} ketika memperluas deret teleskopik pada suku j = 0.</p>
  </details>

  <details>
  <summary><h3>C. Tafsiran pada grup siklik Z/nZ dan banyaknya unsur berordo d</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana identitas Gauss mencacah struktur subgrup dan ordo elemen dalam grup siklik berordo n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghubungkan φ(d) dengan banyaknya elemen berordo tepat d pada grup siklik aditif Z/nZ.</p>
  <h4>Poin bahasan</h4><p>Setiap pembagi d | n memiliki tepat satu subgrup siklik berordo d dalam Z/nZ; subgrup tersebut memiliki tepat φ(d) generator (elemen berordo d); total semua elemen Z/nZ sama dengan n; rujukan Burton (2011, Bab 7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Ordo aditif dari k ∈ Z/nZ adalah bilangan bulat positif terkecil d sehingga d·k ≡ 0 (mod n), yaitu d = n / gcd(k, n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap d | n, |{k ∈ Z/nZ : ord(k) = d}| = φ(d), sehingga Σ_{d|n} φ(d) = |Z/nZ| = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Z/10Z, pembaginya 1, 2, 5, 10. Elemen berordo 1: {0} (φ(1)=1); ordo 2: {5} (φ(2)=1); ordo 5: {2,4,6,8} (φ(5)=4); ordo 10: {1,3,7,9} (φ(10)=4). Jumlah = 10. Latihan: kelompokkan seluruh elemen Z/12Z menurut ordo aditifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema ordo elemen pada grup tak siklik (seperti grup unit komposit pada Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi langsung untuk pembahasan ordo dan akar primitif pada Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira banyaknya elemen berordo d dalam sembarang grup abelian berordo n selalu φ(d) (contoh gagal: Z/2Z × Z/2Z punya 3 elemen berordo 2).</p>
  </details>

  <details>
  <summary><h3>D. Pencarian nilai φ(n) yang hilang dengan identitas Gauss</h3></summary>
  <p><strong>Catatan:</strong> Memakai identitas Gauss secara operasional untuk menemukan φ(n) dari nilai pembagi sejatinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung nilai φ(n) secara rekursif menggunakan Σ_{d|n, d&lt;n} φ(d) tanpa memfaktorkan langsung untuk rumus produk.</p>
  <h4>Poin bahasan</h4><p>Isolasi suku d = n menjadi φ(n) = n − Σ_{d|n, d pembagi sejati n} φ(d); efisiensi pada n komposit yang pembagi sejatinya telah tercatat; kegunaan ganda sebagai pemeriksa kesalahan ketik pada tabel nilai; rujukan Burton (2011, Bab 7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus rekursif Gauss: φ(n) = n − Σ_{d|n, 1 ≤ d &lt; n} φ(d) untuk n ≥ 2 dengan φ(1) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) daftar semua pembagi sejati d &lt; n; (2) ambil nilai φ(d) dari tabel sebelumnya; (3) kurangkan jumlahnya dari n.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung φ(30) dari pembagi sejati {1, 2, 3, 5, 6, 10, 15}: jumlah = 1 + 1 + 2 + 4 + 2 + 4 + 8 = 22, sehingga φ(30) = 30 − 22 = 8. Latihan: tentukan φ(42) dan φ(45) dari daftar pembagi sejatinya.</p>
  <h4>Batas Cakupan</h4><p>Kurang cepat dibanding rumus produk Euler untuk satu bilangan sangat besar, tetapi sangat unggul saat membangun tabel berurutan.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada strategi audit silang tabel kerja pada Bab 15 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Terlewat satu pembagi sejati dalam daftar sehingga nilai φ(n) yang diperoleh menjadi terlalu besar.</p>
  </details>

  <details>
  <summary><h3>E. Latihan verifikasi dan keturunan identitas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menguji keluwesan identitas Gauss dalam membuktikan identitas sederhana terkait pecahan dan penjumlahan bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa dan membuktikan identitas turunan sederhana seperti Σ_{d|n} φ(d) = n dan perbandingan dengan batas atas/bawah.</p>
  <h4>Poin bahasan</h4><p>Penghitungan ulang jumlah pecahan dengan penyebut d | n yang direduksi ke penyebut n; verifikasi identitas Σ_{d|n} φ(n/d) = n; identifikasi pola Σ_{d|2n} φ(d) − Σ_{d|n} φ(d) = n untuk seluruh n ≥ 1; rujukan Burton (2011, Bab 7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah selisih genap didefinisikan Δ(n) = Σ_{d|2n} φ(d) − Σ_{d|n} φ(d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari identitas Gauss: Δ(n) = 2n − n = n. Hal yang sama berlaku secara umum: Σ_{d|kn} φ(d) = k Σ_{d|n} φ(d) untuk setiap k, n ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa n = 12 dan k = 3 (kn = 36): jumlah φ(d) untuk pembagi 36 yang tidak membagi 12 adalah φ(9) + φ(18) + φ(36) = 6 + 6 + 12 = 24 = (3 − 1)·12. Latihan: hitung Σ_{d|100, d∤50} φ(d) tanpa mendaftar semua pembagi 100.</p>
  <h4>Batas Cakupan</h4><p>Identitas balikan yang mengekspresikan φ(n) sebagai Σ_{d|n} μ(d)(n/d) dibahas lengkap pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian identitas Gauss dan mengantar ke perluasan fungsi multiplikatif lain pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah atas d | kn, d ∤ n selalu sama dengan φ(kn) alih-alih (k − 1)n.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Fungsi Multiplikatif Khusus di Luar φ</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan sejumlah fungsi multiplikatif dan aditif pendamping yang sering muncul berdampingan dengan φ(n) dalam teori bilangan elementer maupun analitik.</p>

  <details>
  <summary><h3>A. Fungsi radikal rad(n) sebagai kernel bebas kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hasil kali pembagi prima berbeda yang secara langsung menentukan nilai rasio φ(n)/n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rad(n), membuktikan sifat multiplikatifnya, dan membuktikan bahwa φ(n)/n hanya bergantung pada rad(n).</p>
  <h4>Poin bahasan</h4><p>Definisi rad(n) = ∏_{p | n} p dengan rad(1) = 1; sifat multiplikatif tak penuh; identitas φ(n)/n = φ(rad(n))/rad(n); peran rad(n) dalam persamaan keterbagian; rujukan Hardy &amp; Wright (2008, Bab 16.2–16.3 &amp; 22.10, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Radikal dari bilangan bulat positif n, ditulis rad(n), adalah hasil kali semua bilangan prima berbeda yang membagi n (dengan kesepakatan rad(1) = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n = ∏ p_i^{e_i}: rad(n) = ∏ p_i. Selain itu berlaku hubungan φ(n) = (n / rad(n)) · φ(rad(n)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 360 = 2^3·3^2·5, rad(360) = 2·3·5 = 30. Nilai φ(30) = 8, sehingga φ(360) = (360/30)·8 = 12·8 = 96. Latihan: cari dua bilangan bulat berbeda n_1, n_2 ∈ [50, 100] yang memiliki rad sama lalu bandingkan rasio φ(n)/n keduanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konjektur abc maupun aplikasi radikal pada persamaan Diophantine tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk mengelompokkan bilangan dengan rasio φ(n)/n identik pada Bab 11 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan eksponen prima saat menghitung rad(n), misalnya menulis rad(12) = 12 alih-alih rad(12) = 6.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi aditif ω(n) dan Ω(n) sebagai dual logaritmik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pencacah faktor prima berbeda dan dengan multiplisitas serta kaitannya dengan fungsi multiplikatif melalui eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung ω(n) dan Ω(n), membedakan aditif dari aditif penuh, serta mengonversinya menjadi fungsi multiplikatif melalui c^{ω(n)} dan c^{Ω(n)}.</p>
  <h4>Poin bahasan</h4><p>Definisi ω(n) = banyaknya prima berbeda pembagi n; Ω(n) = jumlah seluruh eksponen dalam faktorisasi prima n; hubungan f(n) = c^{ω(n)} ∈ M dan g(n) = c^{Ω(n)} ∈ CM; rujukan Hardy &amp; Wright (2008) Bab 22.10; rujukan Hardy &amp; Wright (2008, Bab 16.2–16.3 &amp; 22.10, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n = ∏_{i=1}^r p_i^{e_i}, maka ω(n) = r dan Ω(n) = Σ_{i=1}^r e_i, dengan ω(1) = Ω(1) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat aditif: ω(mn) = ω(m) + ω(n) untuk gcd(m, n) = 1, sedangkan Ω(mn) = Ω(m) + Ω(n) untuk semua m, n ≥ 1. Selalu berlaku ω(n) ≤ Ω(n) dengan kesamaan tepat saat n bebas kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 120 = 2^3·3·5, ω(120) = 3 dan Ω(120) = 3 + 1 + 1 = 5. Untuk n = 105 = 3·5·7, ω(105) = Ω(105) = 3. Latihan: hitung ω(n), Ω(n), dan 2^{ω(n)} untuk n = 72 dan n = 210.</p>
  <h4>Batas Cakupan</h4><p>Distribusi asimtotik Erdős–Kac dan orde normal log log n tidak dibahas di tingkat elementer ini.</p>
  <h4>Keterkaitan</h4><p>Menyusun fungsi Liouville λ(n) pada Subbab 7C dan batas banyaknya faktor prima ganjil pembagi φ(n) pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ω(n) dengan Ω(n) pada bilangan yang memuat faktor prima kuadrat atau lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi Liouville λ(n) = (−1)^{Ω(n)}</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji salah satu fungsi multiplikatif penuh klasik yang bernilai ±1 berdasarkan paritas jumlah faktor prima dengan multiplisitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung λ(n), membuktikan sifat multiplikatif penuhnya, serta memverifikasi identitas jumlah pembagi (λ * u)(n).</p>
  <h4>Poin bahasan</h4><p>Definisi λ(n) = (−1)^{Ω(n)}; nilai λ(1) = 1 dan λ(p^k) = (−1)^k; sifat multiplikatif penuh; perbedaan dengan fungsi Möbius μ(n) pada bilangan yang habis dibagi kuadrat prima; rujukan Apostol (1976/1998) Bab 2.12; rujukan Hardy &amp; Wright (2008, Bab 16.2–16.3 &amp; 22.10, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Liouville λ : N → {−1, +1} didefinisikan λ(1) = 1 dan λ(n) = (−1)^{e_1 + ··· + e_r} untuk n = p_1^{e_1} ··· p_r^{e_r}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat multiplikatif penuh: λ(mn) = (−1)^{Ω(m)+Ω(n)} = λ(m)λ(n). Jumlah atas pembagi: Σ_{d|n} λ(d) = 1 bila n kuadrat sempurna, dan 0 selainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>λ(12) = (−1)^{2+1} = −1, λ(16) = (−1)^4 = 1, λ(30) = (−1)^3 = −1. Sebagai kontras, μ(12) = 0 karena 4 | 12. Latihan: hitung λ(n) untuk n = 1..15 dan periksa Σ_{d|n} λ(d) pada n = 9 dan n = 18.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konjektur Pólya yang telah disanggah terkait jumlah parsial L(x) = Σ_{n≤x} λ(n).</p>
  <h4>Keterkaitan</h4><p>Menyajikan contoh nyata fungsi multiplikatif penuh bernilai ±1 di samping karakter utama.</p>
  <h4>Kesalahan umum</h4><p>Menganggap λ(p^2) = 0 seperti fungsi Möbius μ(p^2) padahal λ(p^2) = (−1)^2 = +1.</p>
  </details>

  <details>
  <summary><h3>D. Fungsi indikator bebas kuadrat |μ(n)|</h3></summary>
  <p><strong>Catatan:</strong> Membahas fungsi karakteristik bilangan bebas kuadrat secara ringkas tanpa mengambil alih teori inversi Möbius di Buku 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguji apakah bilangan n bebas kuadrat serta menghitung |μ(n)| melalui faktorisasi prima dan sifat multiplikatifnya.</p>
  <h4>Poin bahasan</h4><p>Pengertian bilangan bebas kuadrat (tidak habis dibagi p^2 untuk prima p mana pun); rumus |μ(p)| = 1 dan |μ(p^k)| = 0 untuk k ≥ 2; ekivalensi |μ(n)| = 1 ⇔ rad(n) = n; jumlah pembagi bebas kuadrat sama dengan 2^{ω(n)}; rujukan Hardy &amp; Wright (2008, Bab 16.2–16.3 &amp; 22.10, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi indikator bebas kuadrat q(n) = 1 jika n = rad(n) (bebas kuadrat), dan q(n) = 0 jika ada prima p dengan p^2 | n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat multiplikatif q(n) mengikuti q(p) = 1 dan q(p^k) = 0 (k ≥ 2). Banyaknya pembagi bebas kuadrat dari n adalah Σ_{d|n} q(d) = 2^{ω(n)}.</p>
  <h4>Contoh &amp; latihan</h4><p>n = 30 memiliki rad(30) = 30 sehingga q(30) = 1 dan memiliki 2^3 = 8 pembagi bebas kuadrat (semuanya). n = 36 memiliki rad(36) = 6 ≠ 36 sehingga q(36) = 0 dan hanya 2^2 = 4 pembagi bebas kuadrat ({1, 2, 3, 6}). Latihan: daftarkan bilangan bebas kuadrat di [20, 40].</p>
  <h4>Batas Cakupan</h4><p>Tanda ±1 fungsi Möbius μ(n) beserta teorema inversinya secara penuh adalah cakupan Buku 12.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan evaluasi radikal rad(n) dan sifat paritas ω(n).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bilangan ganjil atau semua bilangan hasil kali dua bilangan berbeda otomatis bebas kuadrat (contoh tandingan: 9 dan 12).</p>
  </details>

  <details>
  <summary><h3>E. Fungsi totien Dedekind ψ(n)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi kembar φ(n) yang mengganti tanda kurang dengan tambah pada faktor Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung fungsi Dedekind ψ(n) = n ∏_{p|n}(1 + 1/p) dan membandingkannya terhadap φ(n) serta n.</p>
  <h4>Poin bahasan</h4><p>Definisi ψ(n) = n ∏_{p|n}(1 + 1/p); sifat multiplikatif tak penuh; rumus pangkat prima ψ(p^k) = p^{k-1}(p + 1); ketidaksamaan φ(n) di bawah n dan n di bawah ψ(n) untuk n ≥ 2; identitas ψ(n)/n = ∏_{p|n}(1 + 1/p); rujukan Hardy &amp; Wright (2008, Bab 16.2–16.3 &amp; 22.10, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Dedekind ψ : N → N didefinisikan ψ(1) = 1 dan ψ(n) = n ∏_{p | n} (1 + 1/p) untuk n ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n = ∏ p_i^{e_i}: ψ(n) = ∏ p_i^{e_i − 1}(p_i + 1). Juga berlaku ψ(n) = (n / rad(n)) · ψ(rad(n)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 12 = 2^2·3: φ(12) = 4, ψ(12) = 2(3)·(4) = 24. Pada n = 30 = 2·3·5: φ(30) = 8, ψ(30) = 3·4·6 = 72. Latihan: buktikan bahwa ψ(n) selalu genap untuk n ≥ 3 dan hitung ψ(60).</p>
  <h4>Batas Cakupan</h4><p>Peran ψ(n) sebagai indeks subgrup kongruensi Γ_0(n) dalam teori bentuk modular berada di luar cakupan buku S1 ini.</p>
  <h4>Keterkaitan</h4><p>Menyajikan perbandingan langsung dengan rumus produk Euler φ(n) pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis ψ(p^k) = p^k + p^{k-1} sebagai p^k + 1 (yang merupakan fungsi jumlah pembagi σ(p) hanya saat k = 1).</p>
  </details>

  <details>
  <summary><h3>F. Fungsi karakter utama χ_0 mod m</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan syarat koprimalitas gcd(n, m) = 1 menjadi fungsi multiplikatif penuh bernilai 0 atau 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membangun fungsi karakter utama modulo m, membuktikan sifat multiplikatif penuhnya, dan menghitung jumlah parsialnya pada satu periode.</p>
  <h4>Poin bahasan</h4><p>Definisi χ_0(n) = 1 bila gcd(n, m) = 1 dan 0 selainnya; sifat periodik berperiode m; sifat multiplikatif penuh (gcd(ab, m) = 1 ⇔ gcd(a, m) = 1 dan gcd(b, m) = 1); jumlah satu periode tepat φ(m); rujukan Hardy &amp; Wright (2008, Bab 16.2–16.3 &amp; 22.10, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk modulus tetap m ≥ 1, fungsi karakter utama mod m adalah χ_{0,m}(n) = 1 jika gcd(n, m) = 1, dan 0 jika gcd(n, m) &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat dasar: (1) χ_{0,m}(n + m) = χ_{0,m}(n); (2) χ_{0,m}(ab) = χ_{0,m}(a)χ_{0,m}(b) untuk semua a, b ≥ 1; (3) Σ_{n=1}^m χ_{0,m}(n) = φ(m).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 6, nilai χ_{0,6}(1..6) adalah (1, 0, 0, 0, 1, 0) dengan jumlah 2 = φ(6). Nilai χ_{0,6}(25) = χ_{0,6}(1) = 1. Latihan: tuliskan satu periode penuh χ_{0,12} dan verifikasi sifat multiplikatif penuh pada a = 5 dan b = 7.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan karakter Dirichlet non-utama dan jumlah Gauss tidak dibahas dalam bab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyusun jembatan notasi antara definisi pencacahan φ(m) di Bab 2 dan kelas multiplikatif penuh di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap χ_{0,m} hanya multiplikatif biasa padahal kondisi koprimalitas terhadap m bersifat penuh tanpa syarat gcd(a, b) = 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Fungsi Totien Jordan J_k(n) dan Perumuman Multiplikatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperumum fungsi Euler φ(n) menjadi fungsi totien Jordan J_k(n) yang mencacah tupel koprima bersama terhadap n serta mempertahankan sifat multiplikatif dan identitas jumlah.</p>

  <details>
  <summary><h3>A. Definisi kombinatorik fungsi totien Jordan J_k(n)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas syarat gcd(a, n) = 1 menjadi gcd(a_1, ..., a_k, n) = 1 pada tupel berukuran k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyatakan definisi formal J_k(n) serta menghitung J_2(n) untuk bilangan kecil n ≤ 6 secara langsung dari pencacahan pasangan.</p>
  <h4>Poin bahasan</h4><p>Ruang sampel {1, ..., n}^k berukuran n^k; kondisi koprima bersama (setwise coprime) bukan berpasangan; reduksi k = 1 menghasilkan J_1(n) = φ(n); nilai batas J_k(1) = 1; rujukan Apostol (1976/1998, Bab 2.12 &amp; Latihan 2.17, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat positif k dan n, fungsi totien Jordan J_k(n) adalah banyaknya k-tupel (a_1, ..., a_k) ∈ {1, ..., n}^k yang memenuhi gcd(a_1, ..., a_k, n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n prima p: satu-satunya k-tupel yang gagal adalah (p, p, ..., p) sehingga J_k(p) = p^k − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 2 dan k = 2, pasangan di {1, 2}^2 ada 4: (1,1), (1,2), (2,1), (2,2). Hanya (2,2) yang memiliki gcd(2,2,2) = 2 &gt; 1, maka J_2(2) = 3 = 2^2 − 1. Pada n = 3, J_2(3) = 8. Latihan: daftarkan pasangan gagal pada {1, 2, 3, 4}^2 untuk menentukan J_2(4) = 12.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan ke ruang vektor atas lapangan hingga GL_k(Z/nZ) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Merupakan generalisasi langsung definisi Bab 2A dan memakai kerangka multiplikatif Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menuntut setiap pasangan (a_i, a_j) saling prima, padahal syarat Jordan hanya mensyaratkan gcd seluruh komponen bersama n bernilai 1.</p>
  </details>

  <details>
  <summary><h3>B. Rumus produk J_k(n) = n^k ∏_{p|n}(1 − p^{-k})</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan formula tertutup fungsi Jordan dari sifat multiplikatif dan evaluasi pangkat prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan dan mengevaluasi rumus produk J_k(n) pada bilangan bulat komposit n.</p>
  <h4>Poin bahasan</h4><p>Pencacahan k-tupel di {1, ..., p^e}^k di mana semua komponen habis dibagi p menghasilkan (p^{e-1})^k = p^{k(e-1)}; pengurangan menghasilkan J_k(p^e) = p^{ke}(1 − p^{-k}); bukti multiplikatif melalui CRT komponen demi komponen; rujukan Apostol (1976/1998, Bab 2.12 &amp; Latihan 2.17, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n = ∏ p_i^{e_i} dan k ≥ 1, rumus produk Jordan adalah J_k(n) = n^k ∏_{p | n} (1 − p^{-k}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk komputasi bilangan bulat: J_k(n) = ∏_{i=1}^r p_i^{k(e_i − 1)} (p_i^k − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 = 2^2·3 dan k = 2: J_2(12) = 2^2(2^2 − 1) · 3^0(3^2 − 1) = 4·3·8 = 96. Untuk n = 10, J_2(10) = 3·24 = 72. Latihan: hitung J_2(30) dan J_3(6).</p>
  <h4>Batas Cakupan</h4><p>Nilai k dibatasi bilangan bulat positif; generalisasi ke parameter kompleks s hanya relevan sebagai konteks deret Dirichlet ζ(s−k)/ζ(s).</p>
  <h4>Keterkaitan</h4><p>Mencerminkan pola penurunan rumus produk Euler pada Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menulis faktor (1 − 1/p)^k alih-alih (1 − 1/p^k) ketika menghitung J_k(n).</p>
  </details>

  <details>
  <summary><h3>C. Identitas penjumlahan Σ_{d|n} J_k(d) = n^k</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan perumuman langsung identitas Gauss untuk seluruh pangkat k ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan identitas (J_k * u)(n) = id_k(n) baik melalui partisi k-tupel menurut gcd maupun melalui deret teleskopik.</p>
  <h4>Poin bahasan</h4><p>Partisi {1, ..., n}^k berdasarkan d = gcd(a_1, ..., a_k, n); ukuran kelas sama dengan J_k(n/d); pembuktian teleskopik pada p^e: 1 + (p^k−1) + (p^{2k}−p^k) + ··· + (p^{ek}−p^{(e-1)k}) = p^{ek}; rujukan Apostol (1976/1998, Bab 2.12 &amp; Latihan 2.17, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvolusi penjumlahan Jordan adalah F_k(n) = (J_k * u)(n) = Σ_{d | n} J_k(d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap bilangan bulat positif k dan n berlaku Σ_{d | n} J_k(d) = n^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa n = 12 dan k = 2: pembagi 12 adalah 1, 2, 3, 4, 6, 12 dengan J_2 masing-masing 1, 3, 8, 12, 24, 96. Jumlahnya 1 + 3 + 8 + 12 + 24 + 96 = 144 = 12^2. Latihan: verifikasi Σ_{d|15} J_2(d) = 225.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian balik J_k = id_k * μ menggunakan inversi Möbius berada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Perumuman tepat dari Bab 6A dan Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira jumlah J_2(d) atas pembagi d | n bernilai [φ(n)]^2 atau n·φ(n).</p>
  </details>

  <details>
  <summary><h3>D. Rasio J_k(n)/φ(n) dan sifat multiplikatifnya</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan hubungan aljabar antara J_2(n), φ(n), dan fungsi Dedekind ψ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan identitas J_2(n) = φ(n) · ψ(n) dan mengevaluasi rasio J_k(n)/φ(n) untuk faktorisasi prima sederhana.</p>
  <h4>Poin bahasan</h4><p>Identitas (1 − p^{-2}) = (1 − p^{-1})(1 + p^{-1}); perkalian atas semua prima p | n menghasilkan J_2(n)/n^2 = (φ(n)/n)(ψ(n)/n); pemfaktoran siklotomik umum untuk k = 3 dan k = 4; rujukan Apostol (1976/1998, Bab 2.12 &amp; Latihan 2.17, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k = 2, hasil kali φ(n)·ψ(n) menghubungkan tiga fungsi multiplikatif fundamental sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_2(n) = n^2 ∏_{p|n}(1 − p^{-2}) = [n ∏_{p|n}(1 − p^{-1})] · [n ∏_{p|n}(1 + p^{-1})] = φ(n) · ψ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 12: φ(12) = 4 dan ψ(12) = 24, hasil kalinya 4 × 24 = 96 = J_2(12). Pada n = 30: φ(30) = 8 dan ψ(30) = 72, hasil kalinya 576 = J_2(30). Latihan: buktikan J_2(n) habis dibagi φ(n) dan ψ(n) untuk setiap n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas faktorisasi J_k(n) ke dalam polinomial siklotomik umum untuk k komposit besar.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan fungsi Dedekind ψ(n) pada Bab 7E langsung dengan totien Jordan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan J_2(n) dengan [φ(n)]^2 pada bilangan komposit (padahal pada n = 12: 96 ≠ 16).</p>
  </details>

  <details>
  <summary><h3>E. Tafsiran elemen berordo tepat n pada grup (Z/nZ)^k</h3></summary>
  <p><strong>Catatan:</strong> Memberikan konteks aljabar abstrak yang membenarkan kegunaan J_k(n) dalam teori grup abelian hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menafsirkan J_k(n) sebagai banyaknya elemen berordo tepat n di dalam grup aditif produk langsung (Z/nZ)^k.</p>
  <h4>Poin bahasan</h4><p>Ordo elemen (a_1, ..., a_k) di (Z/nZ)^k adalah n / gcd(a_1, ..., a_k, n); syarat ordo sama dengan n setara dengan gcd(a_1, ..., a_k, n) = 1; pemeriksaan total elemen Σ_{d|n} J_k(d) = n^k; rujukan Apostol (1976/1998, Bab 2.12 &amp; Latihan 2.17, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Ordo elemen v = (a_1, ..., a_k) ∈ (Z/nZ)^k adalah bilangan bulat positif terkecil m sehingga m·v = (0, ..., 0) mod n.</p>
  <h4>Rumus &amp; prosedur</h4><p>m·v ≡ 0 (mod n) ⇔ n | m·a_i untuk semua i ⇔ n | m·gcd(a_1, ..., a_k, n). Jadi ord(v) = n / gcd(a_1, ..., a_k, n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (Z/6Z)^2 (36 elemen), elemen berordo tepat 6 berjumlah J_2(6) = 3·8 = 24; ordo 3 berjumlah J_2(3) = 8; ordo 2 berjumlah J_2(2) = 3; ordo 1 berjumlah J_2(1) = 1. Total = 24 + 8 + 3 + 1 = 36. Latihan: klasifikasikan seluruh 16 elemen (Z/4Z)^2 menurut ordonya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghitungan subgrup siklik non-trivial (yang melibatkan pembagian J_k(d)/φ(d)).</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan tafsiran grup siklik Bab 6C dan menyiapkan ruang bagi Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung elemen berordo tepat n di (Z/nZ)^k hanya dengan mengalikan φ(n)^k.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Struktur Grup Perkalian (Z/nZ)^×</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandang himpunan residu tereduksi bukan sekadar sebagai himpunan tercacah berordo φ(n), melainkan sebagai grup abelian hingga terhadap perkalian modulo n.</p>

  <details>
  <summary><h3>A. Aksioma grup unit dan ordo grup φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa kelas residu koprima modulo n membentuk grup abelian terhadap perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa (Z/nZ)^× adalah grup abelian berordo φ(n) untuk setiap n ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Ketertutupan perkalian koprima; asosiatif dan komutatif diwarisi dari Z; identitas [1]; eksistensi invers melalui identitas Bézout ax + ny = 1; kardinalitas |(Z/nZ)^×| = φ(n); rujukan Burton (2011, Bab 4.4 &amp; 8.1–8.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Grup unit modulo n, ditulis (Z/nZ)^× atau U(n), adalah himpunan semua kelas residu [a] mod n yang memiliki invers perkalian modulo n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakterisasi keterbalikan: [a] ∈ (Z/nZ)^× jika dan hanya jika gcd(a, n) = 1. Oleh karena itu |(Z/nZ)^×| = φ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 10, U(10) = {1, 3, 7, 9} dengan tabel invers: 1^{-1}=1, 3^{-1}=7, 7^{-1}=3, 9^{-1}=9. Latihan: susun tabel Cayley penuh untuk U(8) = {1, 3, 5, 7} dan periksa invers setiap elemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori grup non-abelian maupun grup Galois.</p>
  <h4>Keterkaitan</h4><p>Menyusun struktur aljabar di balik sistem residu tereduksi Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kelas [0] ke dalam U(1) secara keliru atau menganggap U(n) tertutup terhadap penjumlahan.</p>
  </details>

  <details>
  <summary><h3>B. Dekomposisi produk langsung via Teorema Sisa Cina</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur internal grup unit bilangan komposit menjadi produk langsung dari grup unit pangkat prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan isomorfisma U(mn) ≅ U(m) × U(n) untuk gcd(m, n) = 1 guna mendekomposisi grup unit bilangan komposit.</p>
  <h4>Poin bahasan</h4><p>Penguatan bijeksi Ψ (Bab 4C) menjadi homomorfisma gelanggang dan grup; dekomposisi penuh U(n) ≅ ∏ U(p_i^{e_i}); contoh U(15) ≅ U(3) × U(5) ≅ Z_2 × Z_4; rujukan Burton (2011, Bab 4.4 &amp; 8.1–8.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika gcd(m, n) = 1, pemetaan Ψ([x]_{mn}) = ([x]_m, [x]_n) adalah isomorfisma grup antara U(mn) dan produk langsung U(m) × U(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n = ∏ p_i^{e_i}: U(n) ≅ U(p_1^{e_1}) × U(p_2^{e_2}) × ··· × U(p_r^{e_r}).</p>
  <h4>Contoh &amp; latihan</h4><p>U(12) ≅ U(4) × U(3) ≅ Z_2 × Z_2; artinya seluruh elemen bukan identitas di U(12) berordo 2 (bukan siklik). Cek: 5^2=25≡1, 7^2=49≡1, 11^2=121≡1 (mod 12). Latihan: tentukan dekomposisi produk langsung siklik bagi U(40).</p>
  <h4>Batas Cakupan</h4><p>Pernyataan bahwa U(p^k) siklik untuk prima ganjil p hanya digunakan sebagai fakta pengantar; pembuktian akar primitif dibahas tuntas di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi definisi eksponen grup Carmichael pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis U(mn) ≅ U(m) × U(n) saat gcd(m, n) &gt; 1 (contoh gagal: U(8) tidak isomorfik dengan U(4) × U(2)).</p>
  </details>

  <details>
  <summary><h3>C. Identifikasi invers perkalian dengan algoritma Euclid diperluas</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur algoritmik terukur untuk menentukan elemen invers dalam U(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung invers perkalian suatu elemen a ∈ U(n) menggunakan algoritma Euclid diperluas dan memverifikasi hasilnya.</p>
  <h4>Poin bahasan</h4><p>Langkah substitusi mundur identitas Bézout ax + ny = 1; reduksi x mod n ke selang [1, n − 1]; verifikasi a·x ≡ 1 (mod n); deteksi elemen tak terbalikkan bila gcd(a, n) &gt; 1; rujukan Burton (2011, Bab 4.4 &amp; 8.1–8.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Invers perkalian a mod n adalah bilangan bulat tunggal a^{-1} ∈ {1, ..., n − 1} yang memenuhi a·a^{-1} ≡ 1 (mod n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma Euclid diperluas mengembalikan (d, x, y) dengan ax + ny = d. Jika d = 1, maka a^{-1} = x mod n; jika d &gt; 1, invers tidak ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari 17^{-1} mod 43: 43 = 2(17) + 9; 17 = 1(9) + 8; 9 = 1(8) + 1. Substitusi mundur: 1 = 9 − 8 = 9 − (17 − 9) = 2(9) − 17 = 2(43 − 2·17) − 17 = 2(43) − 5(17). Jadi 17^{-1} ≡ −5 ≡ 38 (mod 43). Cek: 17×38 = 646 = 15×43 + 1. Latihan: hitung 11^{-1} mod 36.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompleksitas bit-level maupun implementasi invers modular biner cepat untuk kriptografi.</p>
  <h4>Keterkaitan</h4><p>Menyediakan keterampilan hitung praktis bagi Bab 17 (eksponen dan RSA struktural).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah hasil koefisien Bézout negatif x menjadi residu positif di [1, n − 1].</p>
  </details>

  <details>
  <summary><h3>D. Struktur non-siklik U(2^k) untuk k ≥ 3</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku khusus pangkat bilangan dua dari pangkat bilangan prima ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi bahwa U(2^k) tidak siklik untuk k ≥ 3 melalui fakta setiap elemen ganjil memenuhi a^{2^{k-2}} ≡ 1 (mod 2^k).</p>
  <h4>Poin bahasan</h4><p>Kasus kecil U(2) = {1} dan U(4) = {1, 3} siklik; kasus U(8) ≅ Z_2 × Z_2 tidak siklik; induksi pada a^{2^{k-2}} ≡ 1 (mod 2^k) untuk setiap bilangan ganjil a dan k ≥ 3; struktur U(2^k) ≅ Z_2 × Z_{2^{k-2}}; rujukan Burton (2011, Bab 4.4 &amp; 8.1–8.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k ≥ 3, eksponen maksimum elemen di U(2^k) adalah 2^{k-2}, tepat setengah dari ordo grup φ(2^k) = 2^{k-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti induksi: basis k = 3, setiap ganjil a memenuhi a^2 ≡ 1 (mod 8). Langkah induksi: jika a^{2^{k-2}} = 1 + m·2^k, kuadratkan kedua ruas untuk memperoleh a^{2^{k-1}} = 1 + m·2^{k+1} + m^2·2^{2k} ≡ 1 (mod 2^{k+1}).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 16 (k = 4), φ(16) = 8, tetapi 2^{k-2} = 4. Cek elemen 3: 3^1=3, 3^2=9, 3^3=11, 3^4=81≡1 (mod 16). Tidak ada elemen berordo 8. Latihan: periksa ordo seluruh elemen di U(32) untuk mengonfirmasi ordo maksimalnya adalah 8.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian penuh bahwa ⟨−1, 5⟩ membangun U(2^k) dibahas dalam teori akar primitif di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan kasus khusus p = 2, e ≥ 3 pada rumus fungsi Carmichael di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan U(2^k) memiliki akar primitif untuk seluruh k ≥ 1 sama seperti prima ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Isomorfisma grup unit untuk bilangan berordo φ sama</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bahwa dua bilangan n berbeda dengan φ(n) sama bisa memiliki struktur grup unit yang tidak isomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan struktur abelian dua grup unit berordo sama menggunakan dekomposisi CRT dan ordo maksimum elemen.</p>
  <h4>Poin bahasan</h4><p>Uji isomorfisma melalui faktor invarian grup abelian hingga; perbandingan U(5) ≅ Z_4 versus U(8) ≅ Z_2 × Z_2 (keduanya berordo 4); perbandingan U(15) ≅ Z_2 × Z_4 versus U(16) ≅ Z_2 × Z_4 versus U(20) ≅ Z_2 × Z_4 versus U(24) ≅ Z_2^3; rujukan Burton (2011, Bab 4.4 &amp; 8.1–8.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua grup unit U(n_1) dan U(n_2) isomorfik jika terdapat bijeksi homomorfik di antara keduanya, yang untuk grup abelian hingga setara dengan kesamaan daftar faktor siklik primernya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membedakan dua grup berordo sama, cukup hitung banyaknya elemen berordo 2 (solusi x^2 ≡ 1 mod n) atau eksponen grup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada φ(n) = 8: U(15) ≅ Z_2 × Z_4 (3 elemen berordo 2), U(24) ≅ Z_2 × Z_2 × Z_2 (7 elemen berordo 2), U(30) ≅ U(2)×U(3)×U(5) ≅ Z_2 × Z_4. Jadi U(15) ≅ U(30) tetapi keduanya tidak isomorfik dengan U(24). Latihan: klasifikasikan seluruh grup unit dengan φ(n) = 12 (n ∈ {13, 21, 26, 28, 36, 42}).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi lengkap Teorema Fundamental Grup Abelian Hingga berada pada cabang Aljabar Abstrak.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 10 (Carmichael) dan Bab 12 (persamaan φ(n) = m).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan U(n_1) ≅ U(n_2) semata-mata karena φ(n_1) = φ(n_2).</p>
  </details>

  <details>
  <summary><h3>F. Banyaknya solusi x^2 ≡ 1 (mod n) sebagai ukuran 2-torsi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung elemen yang berordo 1 atau 2 dalam grup unit menggunakan dekomposisi pangkat prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung banyaknya akar kuadrat dari 1 modulo n untuk sembarang faktorisasi prima n.</p>
  <h4>Poin bahasan</h4><p>Pada prima ganjil p^e: tepat 2 solusi (±1); pada 2: 1 solusi; pada 4: 2 solusi; pada 2^e (e ≥ 3): 4 solusi (±1, ±1 + 2^{e-1}); rumus umum 2^{ω(n)} dengan koreksi pangkat 2; rujukan Burton (2011, Bab 4.4 &amp; 8.1–8.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Subgrup 2-torsi adalah T_2(n) = {x ∈ U(n) : x^2 ≡ 1 (mod n)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika n = 2^a ∏ p_i^{e_i} dengan p_i ganjil berbeda sebanyak r: |T_2(n)| = 2^{r + δ(a)}, di mana δ(a) = 0 untuk a ∈ {0, 1}, δ(2) = 1, dan δ(a) = 2 untuk a ≥ 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 24 = 2^3·3 (a=3, r=1), |T_2(24)| = 2^{1+2} = 8, yaitu seluruh {1, 5, 7, 11, 13, 17, 19, 23}. Pada n = 15 = 3·5 (a=0, r=2), |T_2(15)| = 2^2 = 4 ({1, 4, 11, 14}). Latihan: hitung |T_2(120)| dan |T_2(42)|.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan residu kuadratik umum a ≠ 1 merupakan cakupan rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat diagnostik tajam untuk membedakan struktur grup unit pada Subbab 9E dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap x^2 ≡ 1 (mod p^e) selalu punya tepat dua solusi tanpa mengecek p = 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Fungsi Carmichael λ_C(n) dan Relasinya dengan φ(n)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan ordo grup φ(n) dari eksponen grup (fungsi Carmichael λ_C(n)) serta mengeksplorasi rasio φ(n)/λ_C(n) pada bilangan komposit.</p>

  <details>
  <summary><h3>A. Definisi eksponen universal grup unit λ_C(n)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi Carmichael sebagai eksponen terkecil m sehingga a^m ≡ 1 (mod n) bagi seluruh a koprima dengan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan definisi λ_C(n) dari φ(n) dan membuktikan sifat keterbagian λ_C(n) | φ(n).</p>
  <h4>Poin bahasan</h4><p>Notasi λ_C(n) agar tidak tertukar dengan fungsi Liouville λ(n) pada Bab 7C; definisi eksponen grup abelian; pembuktian λ_C(n) | φ(n) via Teorema Euler dan algoritma pembagian; kasus kesamaan λ_C(n) = φ(n) tepat saat U(n) siklik; rujukan Burton (2011, Bab 8.1–8.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Carmichael λ_C(n) adalah bilangan bulat positif terkecil m sehingga a^m ≡ 1 (mod n) untuk semua a dengan gcd(a, n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat keterbagian: karena a^{φ(n)} ≡ 1 (mod n) dan λ_C(n) eksponen terkecil, algoritma pembagian φ(n) = q·λ_C(n) + r memaksa r = 0, sehingga λ_C(n) | φ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 8, U(8) = {1, 3, 5, 7}. Semua elemen memenuhi a^2 ≡ 1 (mod 8), jadi λ_C(8) = 2 sedangkan φ(8) = 4. Pada n = 9, λ_C(9) = φ(9) = 6 karena 2^3 = 8 ≡ −1 ≠ 1. Latihan: tentukan λ_C(12) dan λ_C(15) dengan menguji pangkat elemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemakaian λ_C(n) dalam algoritma pembangkitan kunci privat RSA modern secara kriptografis.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis struktur grup unit dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan notasi fungsi Carmichael dengan fungsi Liouville λ(n) tanpa indeks pembeda.</p>
  </details>

  <details>
  <summary><h3>B. Rumus lcm untuk bilangan komposit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan krusial antara sifat multiplikatif φ(n) dan sifat lcm-multiplikatif λ_C(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung λ_C(n) untuk bilangan komposit n melalui kelipatan persekutuan terkecil (lcm) nilai pada pangkat primanya.</p>
  <h4>Poin bahasan</h4><p>Rumus pangkat prima ganjil λ_C(p^e) = φ(p^e); kasus khusus λ_C(2) = 1, λ_C(4) = 2, dan λ_C(2^e) = 2^{e-2} untuk e ≥ 3; teorema λ_C(mn) = lcm(λ_C(m), λ_C(n)) saat gcd(m, n) = 1; rujukan Burton (2011, Bab 8.1–8.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk faktorisasi prima kanonik n = p_1^{e_1} ··· p_r^{e_r}, nilai λ_C(n) = lcm(λ_C(p_1^{e_1}), ..., λ_C(p_r^{e_r})).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat bukti: a^m ≡ 1 (mod mn) ⇔ a^m ≡ 1 (mod m) dan a^m ≡ 1 (mod n) ⇔ λ_C(m) | m dan λ_C(n) | m ⇔ lcm(λ_C(m), λ_C(n)) | m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 120 = 2^3·3·5: λ_C(8) = 2, λ_C(3) = 2, λ_C(5) = 4, maka λ_C(120) = lcm(2, 2, 4) = 4 (bandingkan φ(120) = 32). Untuk n = 360 = 2^3·3^2·5: lcm(2, 6, 4) = 12 (bandingkan φ(360) = 96). Latihan: hitung λ_C(210) dan λ_C(1000).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema pengangkatan eksponen (LTE) secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke karakterisasi bilangan Carmichael pada Subbab 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan nilai λ_C(p_i^{e_i}) seperti fungsi multiplikatif biasa alih-alih mengambil nilai lcm.</p>
  </details>

  <details>
  <summary><h3>C. Rasio φ(n)/λ_C(n) dan bilangan dengan celah lebar</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi seberapa besar φ(n) dapat melampaui eksponen grupnya λ_C(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio φ(n)/λ_C(n) dan menjelaskan mengapa faktor 2 selalu terkumpul dalam rasio ini bagi bilangan komposit.</p>
  <h4>Poin bahasan</h4><p>Setiap faktor prima ganjil menyumbang faktor 2 pada φ(p) sehingga φ(n)/λ_C(n) minimal 2^{ω(n)-1} bagi bilangan dengan ≥ 2 faktor prima ganjil; perbandingan nilai pada primorial dan kelipatan 2^k; ketiadaan sifat multiplikatif pada rasio; rujukan Burton (2011, Bab 8.1–8.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks reduksi eksponen didefinisikan ρ(n) = φ(n) / λ_C(n) ∈ N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena λ_C(p_i^{e_i}) selalu genap untuk semua prima ganjil p_i, gcd(λ_C(p_i^{e_i}), λ_C(p_j^{e_j})) ≥ 2, menyebabkan pembagian ekstra minimal 2 pada setiap penggabungan lcm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 24: φ(24) = 8, λ_C(24) = 2, maka ρ(24) = 4. Pada n = 120: φ(120) = 32, λ_C(120) = 4, maka ρ(120) = 8. Pada n = 360: ρ(360) = 96/12 = 8. Latihan: cari bilangan komposit n ≤ 100 dengan rasio ρ(n) terbesar.</p>
  <h4>Batas Cakupan</h4><p>Pertumbuhan asimtotik rata-rata dan orde minimal λ_C(n) berada di ranah analitik lanjut.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan subgrup 2-torsi Bab 9F dan sifat keterbagian φ(n) oleh 2^r pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira ρ(n) hanya bergantung pada faktor pangkat dua dari n.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria Korselt dan konteks bilangan Carmichael</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan satu penerapan langsung paling terkenal dari λ_C(n) dalam uji keprimaan semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi apakah suatu bilangan komposit n merupakan bilangan Carmichael menggunakan syarat λ_C(n) | (n − 1).</p>
  <h4>Poin bahasan</h4><p>Definisi bilangan Carmichael (komposit bebas kuadrat yang memenuhi a^{n-1} ≡ 1 mod n untuk semua gcd(a, n) = 1); kriteria Korselt: n bebas kuadrat dan (p−1) | (n−1) untuk setiap p | n; ekuivalensi λ_C(n) | (n−1); verifikasi n = 561 = 3·11·17; rujukan Burton (2011, Bab 8.1–8.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat komposit n disebut bilangan Carmichael jika a^{n-1} ≡ 1 (mod n) untuk seluruh a dengan gcd(a, n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria Korselt (1899): n komposit adalah bilangan Carmichael ⇔ n bebas kuadrat dan λ_C(n) | (n − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 561 = 3·11·17: n bebas kuadrat; λ_C(561) = lcm(2, 10, 16) = 80; dan 561 − 1 = 560 = 7 × 80, sehingga λ_C(561) | 560. Latihan: periksa apakah n = 1105 = 5·13·17 dan n = 341 = 11·31 memenuhi kriteria Korselt.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Alford–Granville–Pomerance bahwa bilangan Carmichael berjumlah tak hingga berada jauh di luar cakupan S1.</p>
  <h4>Keterkaitan</h4><p>Menyajikan motivasi nyata mempelajari λ_C(n) dibanding hanya φ(n) pada reduksi eksponen di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat bebas kuadrat dalam kriteria Korselt saat menguji suatu kandidat bilangan komposit.</p>
  </details>

  <details>
  <summary><h3>E. Kapan λ_C(n) = φ(n): jembatan ke akar primitif</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tepat bilangan bulat positif n mana yang grup unitnya siklik sehingga eksponen grup sama dengan ordo grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi apakah suatu bilangan n memenuhi λ_C(n) = φ(n) dengan memanfaatkan rumus lcm dan faktor genap.</p>
  <h4>Poin bahasan</h4><p>Pengecualian semua n = 2^e dengan e ≥ 3; ketidakmungkinan dua faktor prima ganjil berbeda p, q karena gcd(p−1, q−1) ≥ 2; pengecualian 4p untuk prima ganjil p; daftar lengkap kandidat {1, 2, 4, p^k, 2p^k}; rujukan Burton (2011, Bab 8.1–8.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat positif n memiliki akar primitif tepat apabila grup unit U(n) siklik, yang setara dengan kesamaan λ_C(n) = φ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk prima ganjil p dan k ≥ 1: λ_C(p^k) = φ(p^k), dan λ_C(2p^k) = lcm(1, φ(p^k)) = φ(2p^k). Sebaliknya bila p, q prima ganjil berbeda, λ_C(pq) ≤ φ(pq)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>n = 18 = 2·3^2 memenuhi λ_C(18) = lcm(1, 6) = 6 = φ(18). Sebaliknya n = 20 = 4·5 memiliki λ_C(20) = lcm(2, 4) = 4 &lt; 8 = φ(20). Latihan: uji kesamaan λ_C(n) = φ(n) untuk n ∈ {14, 15, 22, 24, 25, 27, 28}.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian keberadaan dan pencacahan akar primitif (φ(φ(n)) akar) sepenuhnya menjadi milik Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian struktural grup unit dan menyiapkan transisi ke batas pertumbuhan φ(n) pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan kasus n = 2p^k sebagai bilangan yang tetap memenuhi λ_C(n) = φ(n).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pertidaksamaan dan Batas Pertumbuhan φ(n)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji batas atas dan batas bawah elementer dari fungsi Euler φ(n) serta perilaku rasio φ(n)/n pada bilangan prima dan primorial.</p>

  <details>
  <summary><h3>A. Batas atas trivial φ(n) ≤ n − 1 dan karakterisasinya</h3></summary>
  <p><strong>Catatan:</strong> Memetakan selang nilai atas yang dapat dicapai φ(n) dan mengkarakterisasi bilangan komposit melalui batas atas yang lebih ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan batas atas φ(n) ≤ n − 1 untuk n ≥ 2 serta membuktikan batas atas tajam φ(n) ≤ n − √n bagi setiap bilangan komposit n.</p>
  <h4>Poin bahasan</h4><p>Pencapaian maksimum di bilangan prima p; bukti batas komposit: jika n komposit, ada faktor prima p ≤ √n, sehingga sedikitnya n/p ≥ √n kelipatan p yang dibuang dari {1, ..., n}; rujukan Burton (2011) Bab 7.2; rujukan Hardy &amp; Wright (2008, Bab 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 2, himpunan residu tereduksi R_n adalah himpunan bagian sejati dari {1, ..., n} karena selalu tidak memuat n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 2: φ(n) ≤ n − 1 (sama ⇔ n prima). Jika n komposit, maka φ(n) ≤ n − √n (sama ⇔ n = p^2 untuk prima p).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 25 (prima kuadrat), φ(25) = 20 = 25 − √25. Pada n = 15 (komposit bukan kuadrat), φ(15) = 8 ≤ 15 − √15 ≈ 11,13. Latihan: buktikan tidak ada bilangan komposit n ≥ 2 yang memenuhi φ(n) = n − 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji selisih n − φ(n) sebagai fungsi aritmetik tersendiri (kototien).</p>
  <h4>Keterkaitan</h4><p>Menyusun kerangka batas atas bagi pencarian solusi persamaan totien pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan ketidaksamaan φ(n) ≤ n − 1 pada n = 1 sehingga memperoleh 1 ≤ 0.</p>
  </details>

  <details>
  <summary><h3>B. Batas bawah elementer φ(n) ≥ √(n/2)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas bawah sederhana bahwa φ(n) tumbuh menuju tak hingga ketika n → ∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan ketidaksamaan φ(n) ≥ √(n/2) untuk seluruh n ≥ 1 (serta φ(n) ≥ √n kecuali n = 2 dan n = 6).</p>
  <h4>Poin bahasan</h4><p>Pembuktian multiplikatif pada pangkat prima: untuk p ≥ 3 dan e ≥ 1, φ(p^e) = p^{e-1}(p−1) ≥ p^{e/2}; kasus khusus p = 2, e = 1 memberi φ(2) = 1 = √(2/2); pengalihan ke seluruh n menggunakan sifat multiplikatif; rujukan Hardy &amp; Wright (2008, Bab 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah elementer menyatakan bahwa nilai φ(n) tidak dapat turun terlalu dekat ke nol terhadap ukuran n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kuadrat: untuk prima ganjil p ≥ 3, [φ(p^e)]^2 = p^{2e-2}(p−1)^2 ≥ p^e ⇔ p^{e-2}(p−1)^2 ≥ 1, benar karena p−1 ≥ 2 dan bila e=1, (p−1)^2/p = (p^2−2p+1)/p &gt; 1. Untuk p=2: [φ(2^e)]^2 = 2^{2e-2} ≥ 2^e untuk e ≥ 2, dan = 2^1/2 saat e = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 2: φ(2) = 1 ≥ √1 = 1 (tetapi &lt; √2). Pada n = 6: φ(6) = 2 ≥ √3 ≈ 1,73 (tetapi &lt; √6 ≈ 2,45). Pada n = 30: φ(30) = 8 ≥ √30 ≈ 5,48. Latihan: gunakan batas bawah φ(n) ≥ √(n/2) untuk menyimpulkan bahwa φ(n) = 100 hanya mungkin memiliki solusi n ≤ 20.000.</p>
  <h4>Batas Cakupan</h4><p>Batas bawah √(n/2) sangat longgar dibandingkan batas asimtotik sejati n/(log log n).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk membuktikan banyaknya solusi φ(n) = m selalu berhingga pada Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim φ(n) ≥ √n berlaku tanpa kecuali bagi semua bilangan bulat positif n (melupakan n = 2 dan n = 6).</p>
  </details>

  <details>
  <summary><h3>C. Perilaku rasio φ(n)/n pada barisan primorial</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana penambahan faktor prima berbeda terkecil secara berurutan menekan rasio φ(n)/n mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rasio φ(P_r)/P_r pada primorial P_r dan menjelaskan alasan rasio tersebut dapat dibuat sekecil mungkin.</p>
  <h4>Poin bahasan</h4><p>Definisi primorial P_r = p_1 p_2 ··· p_r; perhitungan rasio untuk r = 1..5; divergensi deret Σ 1/p yang berimplikasi lim inf φ(n)/n = 0; perbandingan dengan lim sup φ(n)/n = 1 pada barisan prima; rujukan Hardy &amp; Wright (2008, Bab 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Primorial ke-r adalah hasil kali r bilangan prima pertama: P_r = 2 · 3 · 5 ··· p_r.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ(P_r) / P_r = ∏_{i=1}^r (1 − 1/p_i). Karena Σ_{i=1}^∞ 1/p_i divergen, maka ∏_{i=1}^∞ (1 − 1/p_i) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>P_1 = 2 (0,5000); P_2 = 6 (0,3333); P_3 = 30 (0,2667); P_4 = 210 (0,2286); P_5 = 2310 (0,2078). Latihan: hitung rasio φ(P_6)/P_6 untuk P_6 = 30030.</p>
  <h4>Batas Cakupan</h4><p>Bukti divergensi deret kebalikan prima tidak dibahas penuh di bab ini; cukup dikutip sebagai fakta standar dari Hardy &amp; Wright (2008) Teorema 19.</p>
  <h4>Keterkaitan</h4><p>Menyusun dasar bagi pembahasan bilangan dengan rasio minimum di Bab 13 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai rasio φ(n)/n memiliki batas bawah positif tetap seperti 1/5 untuk seluruh n.</p>
  </details>

  <details>
  <summary><h3>D. Klaim batas bawah tajam asimtotik (Teorema Mertens &amp; Landau)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil analitik tajam mengenai kecepatan penurunan ekstrem φ(n)/n sebagai peta konteks bagi mahasiswa S1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membaca dan menafsirkan rumus batas bawah lim inf φ(n)·(log log n)/n = e^{-γ} tanpa salah menganggapnya berlaku secara pasti untuk setiap n kecil.</p>
  <h4>Poin bahasan</h4><p>Konstanta Euler–Mascheroni γ ≈ 0,57721566; nilai e^{-γ} ≈ 0,56145948; makna lim inf pada barisan primorial; perbandingan terhadap batas bawah elementer √(n/2); rujukan Hardy &amp; Wright (2008) Teorema 328; rujukan Hardy &amp; Wright (2008, Bab 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Euler–Mascheroni didefinisikan γ = lim_{N→∞} (Σ_{k=1}^N 1/k − ln N) ≈ 0,577216.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema asimtotik: lim inf_{n→∞} [φ(n) · ln(ln n) / n] = e^{-γ} ≈ 0,5615.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P_4 = 210: φ(210) = 48, ln(ln 210) ≈ ln(5,347) ≈ 1,6766, maka φ(210)·ln(ln 210)/210 ≈ 0,3832 (masih di bawah e^{-γ} untuk n kecil). Latihan: hitung nilai yang sama untuk P_5 = 2310 dan amati kecenderungannya.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian analitik Teorema Mertens ketiga dan batas Rosser–Schoenfeld eksplisit tidak dilakukan di buku elementer ini.</p>
  <h4>Keterkaitan</h4><p>Menutup spektrum pertumbuhan φ(n) dari sisi bawah secara utuh bersama Subbab 11B dan 11C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pernyataan lim inf sebagai pertidaksamaan pasti φ(n) ≥ e^{-γ} n / ln(ln n) untuk bilangan kecil n.</p>
  </details>

  <details>
  <summary><h3>E. Uji ketidaksamaan perbandingan φ(n) dengan n/2</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji tepat kapan φ(n) ≥ n/2 dan kapan φ(n) &lt; n/2 berdasarkan faktor prima pembaginya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan tanpa menghitung nilai eksak apakah bilangan bulat n tertentu memenuhi φ(n) ≥ n/2 atau φ(n) &lt; n/2.</p>
  <h4>Poin bahasan</h4><p>Semua bilangan ganjil n memiliki faktor prima ≥ 3 sehingga untuk n hanya dengan 1 faktor prima ganjil berlaku φ(n) ≥ 2n/3 melebihi n/2; kasus n genap: φ(n) ≤ n/2 selalu berlaku dengan kesamaan tepat saat n = 2^k; bilangan ganjil terkecil dengan φ(n) di bawah n/2 adalah 105 = 3·5·7; rujukan Hardy &amp; Wright (2008, Bab 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat positif n dikelompokkan menurut tanda selisih φ(n) − n/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika n = 2^a m (m ganjil): φ(n)/n = (1/2) φ(m)/m untuk a ≥ 1, sehingga φ(n) = n/2 ⇔ n = 2^a dan φ(n) &lt; n/2 ⇔ n genap tak pangkat dua (atau n ganjil dengan cukup banyak prima kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 15 = 3·5: (2/3)(4/5) = 8/15 ≈ 0,533 &gt; 0,5. Uji n = 105 = 3·5·7: (2/3)(4/5)(6/7) = 48/105 ≈ 0,457 &lt; 0,5. Latihan: buktikan bahwa untuk n ganjil dengan tepat dua faktor prima berbeda p &lt; q, selalu berlaku φ(n) &gt; n/2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklasifikasikan semua bilangan ganjil dengan φ(n) &lt; n/c untuk c ≥ 3.</p>
  <h4>Keterkaitan</h4><p>Menyajikan penerapan cepat rumus produk Euler untuk estimasi rasio.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bilangan ganjil selalu memenuhi φ(n) &gt; n/2 (terbantahkan oleh n = 105).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Persamaan Totien φ(n) = m dan Klasifikasi Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik arah pertanyaan: alih-alih mencari φ(n) dari n, pembaca mencari seluruh bilangan bulat positif n yang memenuhi φ(n) = m.</p>

  <details>
  <summary><h3>A. Syarat perlu paritas dan bilangan nontotien</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bilangan bulat genap tertentu yang tetap tidak pernah muncul sebagai nilai φ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa m = 14 adalah bilangan genap terkecil yang tidak memiliki solusi φ(n) = m.</p>
  <h4>Poin bahasan</h4><p>Semua bilangan ganjil m ≥ 3 tidak punya solusi (Bab 2D); kandidat faktor prima p | n wajib memenuhi (p−1) | m; uji pohon faktorisasi untuk m = 14 (pembagi genap + 1: 3, 7+1=8 bukan prima, 14+1=15 bukan prima); daftar nontotien genap awal 14, 26, 34, 38, 50; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat positif m disebut nontotien apabila persamaan φ(n) = m tidak memiliki solusi bilangan bulat positif n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat wajib setiap prima p yang membagi solusi n: (p − 1) harus membagi m.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji m = 14: pembagi dari 14 adalah {1, 2, 7, 14}. Nilai d + 1 masing-masing {2, 3, 8, 15}; yang prima hanyalah p = 2 dan p = 3. Jadi n = 2^a 3^b. Karena φ(2^a 3^b) harus dibagi 7 namun 3−1=2 dan 2 tidak membagi 7, tidak ada pangkat a, b yang menghasilkan 14. Latihan: buktikan bahwa m = 26 juga nontotien.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan keberadaan tak hingga bilangan nontotien genap (misalnya keluarga 2·7^k? Periksa secara analitik; cukup sebut contoh terverifikasi).</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil paritas Bab 2D dan rumus produk Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap bilangan genap pasti memiliki solusi φ(n) = m.</p>
  </details>

  <details>
  <summary><h3>B. Metode pohon faktorisasi mundur dari pembagi m</h3></summary>
  <p><strong>Catatan:</strong> Menyusun algoritma sistematis berbasis cabang prima agar tidak ada solusi φ(n) = m yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan prosedur pencarian mundur untuk menemukan seluruh himpunan solusi n dari φ(n) = m pada m ≤ 40.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: daftar semua pembagi d | m sehingga p = d + 1 prima; Langkah 2: alokasikan pangkat p^e dengan φ(p^e) = p^{e-1}(p−1) | m; Langkah 3: bagi sisa m dengan φ(p^e) dan ulangi dengan prima lebih kecil; kasus penutupan faktor 2; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk m ≥ 1, himpunan kandidat prima didefinisikan P(m) = {p prima : (p − 1) | m}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap solusi berbentuk n = ∏_{p ∈ P(m)} p^{e_p} dengan e_p ≥ 0 dan ∏_{e_p ≥ 1} p^{e_p − 1}(p − 1) = m.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari semua solusi φ(n) = 12. P(12) = {2, 3, 5, 7, 13} (karena 1,2,4,6,12 adalah d | 12 dengan d+1 prima). Uji faktor prima terbesar turun: p=13 → sisa 1 → n=13, 26. p=7 → sisa 2 → (p_2=3) → n=21, 42. p=5 → sisa 3 (ganjil &gt; 1, gagal). p=3 → sisa 6 → dengan 3^2 (φ(9)=6, sisa 2 → p=2^2=4 memberi n=36), atau 3^1 (φ(3)=2, sisa 6 → habis terpakai di p=7 memberi n=21,42); cabang tanpa faktor prima ganjil ≥ 5 dan tanpa 3 hanya bisa 2^a·7 atau 2^a saja → p=7 dengan 2^2=4 memberi n=28. Solusi lengkap: {13, 21, 26, 28, 36, 42}. Latihan: temukan seluruh 5 solusi φ(n) = 8.</p>
  <h4>Batas Cakupan</h4><p>Metode pohon faktorisasi melambat drastis untuk m sangat besar dengan banyak pembagi.</p>
  <h4>Keterkaitan</h4><p>Memakai kembali data daftar faktor prima dan menguji konsistensi dengan tabel di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penggandaan ×2 pada setiap solusi ganjil n karena φ(2n) = φ(n) untuk n ganjil.</p>
  </details>

  <details>
  <summary><h3>C. Pasangan solusi ganjil dan genap: φ(2n) = φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat simetri penggandaan dua yang menjamin bahwa banyaknya solusi φ(n) = m dengan m &gt; 1 tidak pernah memiliki tepat satu solusi ganjil saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan φ(2n) = φ(n) untuk seluruh n ganjil serta memakainya untuk memasangkan solusi dalam klasifikasi φ(n) = m.</p>
  <h4>Poin bahasan</h4><p>Bukti dari multiplikativitas: jika n ganjil, gcd(2, n) = 1 sehingga φ(2n) = φ(2)φ(n) = 1·φ(n) = φ(n); sebaliknya jika n genap, φ(2n) = 2φ(n); akibatnya himpunan solusi ganjil selalu disalin menjadi solusi genap 2n; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat positif n, berlaku φ(2n) = φ(n) jika 2 ∤ n, dan φ(2n) = 2φ(n) jika 2 | n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika n_0 ganjil memenuhi φ(n_0) = m, maka 2n_0 juga memenuhi φ(2n_0) = m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada m = 10, solusi ganjilnya n = 11 sehingga otomatis menghasilkan pasangan n = 22 (jadi solusinya {11, 22}). Pada m = 18, solusi ganjil {19, 27} langsung berpasangan dengan {38, 54}. Latihan: temukan seluruh solusi φ(n) = 20 menggunakan sifat pasangan ganjil–genap.</p>
  <h4>Batas Cakupan</h4><p>Tidak berarti banyaknya total solusi selalu genap (contoh m = 2 punya 3 solusi: {3, 4, 6}, dan m = 12 punya 6 solusi).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan separuh langkah pencarian pada Subbab 12B dan 12E.</p>
  <h4>Kesalahan umum</h4><p>Mengira φ(2n) = 2φ(n) untuk semua bilangan bulat n.</p>
  </details>

  <details>
  <summary><h3>D. Bukti keterhinggaan banyaknya solusi φ(n) = m</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan batas bawah elementer untuk menjamin algoritma pohon pencarian selalu berhenti dalam langkah berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa untuk setiap bilangan bulat positif m, himpunan {n ∈ N : φ(n) = m} selalu berhingga.</p>
  <h4>Poin bahasan</h4><p>Bukti pertama memakai batas bawah φ(n) ≥ √(n/2) (Bab 11B) sehingga n ≤ 2m^2; bukti kedua memakai himpunan kandidat prima P(m) yang berhingga serta batas eksponen p^{e_p − 1} ≤ m; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi multiplisitas totien adalah A(m) = |{n ∈ N : φ(n) = m}|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari √(n/2) ≤ φ(n) = m diperoleh batas eksplisit n ≤ 2m^2. Dengan demikian 0 ≤ A(m) ≤ 2m^2 &lt; ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 8, batas atas kasar memberi n ≤ 128; solusi terbesar sebenarnya hanya n = 30. Untuk m = 12, batas atas kasar n ≤ 288; solusi terbesar sebenarnya n = 42. Latihan: gunakan batas e_p pada masing-masing prima p ∈ P(12) untuk memperketat batas atas solusi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan batas tajam pertumbuhan A(m) (teorema Erdős–Pomerance).</p>
  <h4>Keterkaitan</h4><p>Bergantung langsung pada batas bawah Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa n terbesar yang memenuhi φ(n) = m selalu sama dengan 2m + 1 atau selalu prima.</p>
  </details>

  <details>
  <summary><h3>E. Kajian lengkap solusi φ(n) = 24 dan φ(n) = 36</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua kasus latihan penuh berstruktur sedang untuk memantapkan eksekusi manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mendaftar seluruh 10 solusi φ(n) = 24 dan seluruh 8 solusi φ(n) = 36 secara sistematis dan memverifikasinya dengan rumus produk.</p>
  <h4>Poin bahasan</h4><p>Solusi φ(n) = 24: {35, 39, 45, 52, 56, 70, 72, 78, 84, 90}; solusi φ(n) = 36: {37, 57, 63, 74, 76, 108, 114, 126}; verifikasi masing-masing dengan faktorisasi prima; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan invers totien didefinisikan φ^{-1}({m}) = {n ∈ N : φ(n) = m} (dibedakan dari invers Dirichlet φ^{-1}(n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit kelengkapan: periksa apakah ada p ∈ P(m) yang belum diuji, cek pasangan 2n untuk setiap n ganjil, lalu verifikasi nilai φ(n) satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi sampel m = 24: 35=5·7 (4·6=24), 72=8·9 (4·6=24), 90=2·9·5 (1·6·4=24). Verifikasi sampel m = 36: 37 (36), 63=9·7 (6·6=36), 126=2·9·7 (36). Latihan: susun daftar lengkap solusi φ(n) = 18 dan periksa jumlah anggotanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas daftar ke m ≥ 100 tanpa bantuan program komputer.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke diskusi dugaan Carmichael di Subbab 12F.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan notasi invers himpunan φ^{-1}({m}) dengan invers konvolusi Dirichlet φ^{-1}(n).</p>
  </details>

  <details>
  <summary><h3>F. Dugaan fungsi totien Carmichael (masalah terbuka)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan masalah terbuka klasik mengenai apakah suatu nilai totien m dapat tercapai tepat satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merumuskan pernyataan dugaan Carmichael dengan tepat serta memahami mengapa solusi tunggal tidak mungkin berupa bilangan ganjil.</p>
  <h4>Poin bahasan</h4><p>Pernyataan dugaan (1907): untuk setiap n ∈ N, terdapat m ≠ n sehingga φ(m) = φ(n) (setara A(φ(n)) ≥ 2); ketidakmungkinan solusi tunggal ganjil karena φ(2n) = φ(n); batas pencarian numerik modern (dinyatakan sebagai konteks historis tanpa mengklaim bukti); rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Dugaan totien Carmichael menyatakan bahwa tidak ada bilangan bulat positif m dengan kardinalitas |φ^{-1}({m})| = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika n_0 menjadi contoh tandingan dugaan, maka n_0 wajib genap (khususnya 4 | n_0) dan untuk setiap prima p dengan (p − 1) | φ(n_0) tidak boleh terjadi φ(n_0) = p − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa nilai m kecil: A(1)=2, A(2)=3, A(4)=4, A(6)=4, A(8)=5, A(10)=2, A(12)=6, A(14)=0. Tidak ada satu pun m ≤ 14 dengan A(m) = 1. Latihan: buktikan bahwa jika n contoh tandingan dugaan Carmichael maka n harus habis dibagi 4.</p>
  <h4>Batas Cakupan</h4><p>Dugaan tetap berstatus masalah terbuka; pembuktian atau verifikasi komputasi skala triliunan di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas antara teori yang telah dibuktikan penuh pada buku ini dan riset terbuka.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan dugaan fungsi totien Carmichael dengan teori bilangan Carmichael (Bab 10D).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Keterbagian, Primorial, dan Bilangan Highly Totient</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis sifat keterbagian internal fungsi φ(n) serta mengklasifikasikan bilangan yang memaksimumkan atau meminimumkan karakteristik totien.</p>

  <details>
  <summary><h3>A. Sifat keterbagian m | n ⇒ φ(m) | φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat monoton keterbagian fungsi Euler sebagai akibat langsung rumus faktorisasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan implikasi m | n ⇒ φ(m) | φ(n) serta memverifikasi apakah kebalikannya berlaku.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi eksponen a_i ≤ b_i untuk prima pembagi bersama; faktorisasi φ(n)/φ(m) = ∏_{p|m} p^{b_i − a_i} · ∏_{p|n, p∤m} p^{b_i − 1}(p − 1); kegagalan kebalikan (contoh φ(3) = 2 | 4 = φ(5) tetapi 3 ∤ 5); rujukan Hardy &amp; Wright (2008, Bab 16.1 &amp; 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk m, n ∈ N dengan m | n, perbandingan φ(n)/φ(m) selalu berupa bilangan bulat positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika m | n dan n = m·k, maka φ(n) = k·φ(m) · ∏_{p|k, p∤m}(1 − 1/p). Setiap suku (1 − 1/p) diserap oleh satu faktor p dari k.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 12 dan n = 360 (k = 30): faktor prima baru di k yang tidak membagi 12 hanyalah p = 5. Maka φ(360)/φ(12) = 30 × (4/5) = 24, benar karena 96/4 = 24. Latihan: buktikan φ(m) | φ(n) jika m | n untuk contoh m = 15, n = 105.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implikasi lanjutan pada keterbagian σ(m) terhadap σ(n).</p>
  <h4>Keterkaitan</h4><p>Menyusun landasan bagi analisis pangkat dua pembagi φ(n) di Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap φ(m) | φ(n) mengakibatkan m | n (bantahan cepat: m = 4, n = 5).</p>
  </details>

  <details>
  <summary><h3>B. Keterbagian φ(n) oleh 2^r dari faktor prima ganjil</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap batasan banyaknya faktor prima ganjil berbeda yang dapat dimiliki suatu bilangan n dengan nilai φ(n) tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa jika n memiliki tepat r faktor prima ganjil berbeda, maka 2^r | φ(n).</p>
  <h4>Poin bahasan</h4><p>Setiap prima ganjil p_i menyumbang satu faktor genap (p_i − 1) dalam hasil kali φ(n); penambahan satu faktor 2 bila 4 | n; aplikasi untuk membatasi struktur solusi persamaan φ(n) = 2m (m ganjil); rujukan Hardy &amp; Wright (2008, Bab 16.1 &amp; 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Valuasi 2-adik v_2(k) adalah eksponen terbesar t sehingga 2^t | k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika n = 2^a ∏_{i=1}^r p_i^{e_i} dengan p_i prima ganjil berbeda, maka v_2(φ(n)) ≥ r + max(0, a − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 105 = 3·5·7 (a = 0, r = 3), v_2(φ(105)) ≥ 3; kenyataannya φ(105) = 48 = 16·3 (v_2 = 4 ≥ 3). Pada n = 12 = 4·3 (a = 2, r = 1), v_2(φ(12)) ≥ 1 + 1 = 2; kenyataannya φ(12) = 4 (v_2 = 2). Latihan: buktikan bahwa jika φ(n) = 2k dengan k ganjil, maka n harus berbentuk 2, 4, p^e, atau 2p^e untuk prima ganjil p ≡ 3 (mod 4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema valuasi p-adik untuk prima ganjil p ≥ 3 secara umum.</p>
  <h4>Keterkaitan</h4><p>Sangat tajam saat menyaring kandidat pada pencarian pohon Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan faktor max(0, a − 1) dari pangkat dua dalam n saat menaksir v_2(φ(n)).</p>
  </details>

  <details>
  <summary><h3>C. Rasio φ(n)/n dan peran bilangan sangat komposit</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bilangan yang meminimumkan rasio φ(n)/n (berbasis primorial) dari bilangan sangat komposit yang memaksimumkan banyaknya pembagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membandingkan himpunan bilangan yang meminimumkan rasio φ(n)/n pada selang [1, N] dengan barisan primorial.</p>
  <h4>Poin bahasan</h4><p>Karena φ(n)/n hanya bergantung pada rad(n) (Bab 7A), nilai minimum φ(n)/n pada [1, N] selalu tercapai di primorial terbesar P_r ≤ N; penambahan faktor pangkat lebih tinggi tidak menurunkan rasio; perbandingan dengan bilangan sangat komposit seperti 12, 24, 60; rujukan Hardy &amp; Wright (2008, Bab 16.1 &amp; 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat positif n disebut pemegang rekor rasio minimum (champion) bila φ(n)/n &lt; φ(k)/k untuk semua 1 ≤ k &lt; n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Himpunan tepat dari seluruh bilangan pemegang rekor rasio minimum adalah barisan primorial {1, 2, 6, 30, 210, 2310, ...}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada selang [1, 100], rasio minimum φ(n)/n = 8/30 = 0,2667 tercapai tepat pada n ∈ {30, 60, 90} (semuanya memiliki rad = 30). Bilangan 24 (sangat komposit) hanya mencapai 8/24 = 0,3333. Latihan: tentukan seluruh n ∈ [1, 300] yang mencapai rasio minimum pada selang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci bilangan sangat komposit milik Ramanujan berada pada konteks fungsi pembagi di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung sifat radikal Bab 7A dan barisan primorial Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan dengan jumlah pembagi terbanyak pada [1, N] selalu memiliki rasio φ(n)/n terkecil secara ketat.</p>
  </details>

  <details>
  <summary><h3>D. Definisi dan contoh bilangan highly totient</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bilangan m yang menjadi jawaban persamaan φ(n) = m dengan jumlah solusi terbanyak di antara bilangan yang lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali definisi bilangan highly totient serta memverifikasi suku-suku awalnya berdasarkan hitungan multiplisitas A(m).</p>
  <h4>Poin bahasan</h4><p>Definisi A(m) melampaui A(k) untuk semua k di bawah m; suku awal {1, 2, 4, 8, 12, 24, 48, ...}; alasan mengapa bilangan highly totient lebih sering berupa kelipatan 12 atau 24 (mempunyai banyak pembagi d sehingga d + 1 prima); rujukan Hardy &amp; Wright (2008, Bab 16.1 &amp; 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat positif m disebut highly totient jika banyaknya solusi A(m) = |{n : φ(n) = m}| secara ketat lebih besar daripada A(k) untuk setiap 1 ≤ k &lt; m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi berurutan: A(1) = 2, A(2) = 3, A(4) = 4, A(6) = 4 (bukan rekor), A(8) = 5, A(10) = 2, A(12) = 6, A(24) = 10.</p>
  <h4>Contoh &amp; latihan</h4><p>m = 8 adalah bilangan highly totient karena A(8) = 5 melampaui semua nilai k &lt; 8 (maksimum sebelumnya 4 pada m = 4 dan m = 6). Latihan: verifikasi bahwa m = 12 (A(12) = 6) mengalahkan m = 8.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian keterhinggan bilangan yang memiliki A(m) = k tertentu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel solusi Bab 12E dengan sudut pandang ekstremum.</p>
  <h4>Kesalahan umum</h4><p>Menganggap m = 6 sebagai highly totient padahal nilainya hanya seri (A(6) = A(4) = 4).</p>
  </details>

  <details>
  <summary><h3>E. Identitas keterbagian terkait gcd(a, b) dan lcm(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan simetri perkalian φ terhadap pasangan gcd dan lcm dari dua bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan identitas φ(a)φ(b) = φ(gcd(a, b)) · φ(lcm(a, b)) dan mengujinya pada contoh bilangan komposit.</p>
  <h4>Poin bahasan</h4><p>Penggunaan eksponen min(e_i, f_i) dan max(e_i, f_i) pada faktorisasi prima; penjumlahan min + max = e_i + f_i; kasus khusus gcd(a, b) = 1; konsekuensi keterbagian φ(gcd(a,b)) · φ(lcm(a,b)) oleh setiap faktor; rujukan Hardy &amp; Wright (2008, Bab 16.1 &amp; 18.4, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b ≥ 1, g = gcd(a, b) dan l = lcm(a, b) memenuhi g · l = a · b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti pangkat prima: pada prima p dengan eksponen (e, f), pasangan {min(e,f), max(e,f)} tepat sama dengan {e, f}, sehingga φ(p^{min})φ(p^{max}) = φ(p^e)φ(p^f). Perkalian atas seluruh prima menghasilkan φ(g)φ(l) = φ(a)φ(b).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil a = 12 dan b = 18: g = 6, l = 36. Ruas kiri: φ(12)φ(18) = 4·6 = 24. Ruas kanan: φ(6)φ(36) = 2·12 = 24. Latihan: uji identitas yang sama untuk a = 20 dan b = 30.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk tiga bilangan bulat a, b, c tanpa penyesuaian prinsip inklusi-eksklusi eksponen.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan rumus φ(ab) pada Bab 4F.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperluas identitas secara langsung ke bentuk φ(abc) = φ(gcd)φ(lcm).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Rerata Nilai φ(n) dan Taksiran Jumlah Parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih dari fluktuasi lokal φ(n) ke perilaku rata-ratanya melalui jumlah parsial Φ(x) dan menafsirkannya sebagai peluang koprimalitas.</p>

  <details>
  <summary><h3>A. Definisi jumlah parsial Φ(x) = Σ_{n≤x} φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi akumulasi totien dan hubungannya dengan pasangan bilangan bulat koprima pada persegi [1, N]^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung jumlah parsial Φ(N) secara langsung serta membuktikan bahwa banyaknya pasangan (a, b) ∈ [1, N]^2 yang koprima adalah 2Φ(N) − 1.</p>
  <h4>Poin bahasan</h4><p>Pemisahan persegi titik [1, N]^2 menjadi diagonal (a = b, hanya (1,1) yang koprima), segitiga atas (a &lt; b), dan segitiga bawah (a &gt; b); setiap segitiga memiliki tepat Φ(N) − 1 titik koprima; rujukan Hardy &amp; Wright (2008) Bab 18.5; rujukan Apostol (1976/1998, Bab 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan real x ≥ 1, fungsi sumatori totien didefinisikan Φ(x) = Σ_{1 ≤ n ≤ x} φ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>C(N) = |{(a, b) ∈ {1..N}^2 : gcd(a, b) = 1}| = 2Φ(N) − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N = 10: φ(1..10) = 1, 1, 2, 2, 4, 2, 6, 4, 6, 4. Maka Φ(10) = 32, sehingga C(10) = 2(32) − 1 = 63 pasangan koprima dari 100 pasangan. Latihan: hitung Φ(15) dan peluang dua bilangan acak di {1..15} saling prima.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian analitik penuh suku galat O(x log x) menggunakan inversi Möbius berada di luar cakupan bab elementer ini (dirujuk ke Buku 12 atau Apostol Teorema 3.7).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke interpretasi pecahan tereduksi pada Bab 2F.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan 1 saat menjumlahkan dua segitiga karena titik diagonal (1, 1) terhitung ganda.</p>
  </details>

  <details>
  <summary><h3>B. Aproksimasi orde rata-rata Φ(x) ~ (3/π^2) x^2</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan salah satu rumus asimtotik paling indah dalam teori bilangan serta memaknai konstanta 3/π^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menggunakan rumus Φ(x) ≈ (3/π^2) x^2 untuk menaksir jumlah parsial serta menghitung orde rata-rata φ(n) ≈ (6/π^2) n.</p>
  <h4>Poin bahasan</h4><p>Nilai numerik 3/π^2 ≈ 0,30396355 dan 6/π^2 ≈ 0,60792710; hubungan dengan deret ζ(2) = π^2/6; makna rata-rata bahwa secara garis besar φ(n) berperilaku seperti 0,608n; rujukan Apostol (1976/1998) Teorema 3.7; rujukan Apostol (1976/1998, Bab 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Orde rata-rata f(n) adalah fungsi sederhana g(n) apabila Σ_{n≤x} f(n) ~ Σ_{n≤x} g(n) saat x → ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Φ(x) = (3/π^2) x^2 + O(x log x). Karena Σ_{n≤x} n ≈ x^2/2, maka orde rata-rata φ(n) adalah (6/π^2) n ≈ 0,6079 n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 100: nilai eksak Φ(100) = 3044; taksiran (3/π^2)·10000 ≈ 3039,64 (galat hanya +4,36). Pada x = 120: eksak 4386; taksiran 4377,08 (galat +8,92). Latihan: bandingkan taksiran (3/π^2)x^2 terhadap nilai eksak Φ(20) = 128.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ζ(2) = π^2/6 diserahkan ke cabang Kalkulus/Analisis; rumus dikutip sebagai hasil mapan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan verifikasi kumulatif pada kajian kasus Bab 19D.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara konstanta jumlah parsial 3/π^2 dengan konstanta peluang koprimalitas 6/π^2.</p>
  </details>

  <details>
  <summary><h3>C. Makna kerapatan pasangan bilangan bulat koprima 6/π^2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan argumen heuristik probabilistik mengapa peluang dua bilangan bulat acak saling prima adalah ∏_p (1 − 1/p^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menafsirkan konstanta 6/π^2 melalui produk Euler atas kebalikan kuadrat bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Peluang prima p membagi satu bilangan adalah 1/p; peluang p membagi dua bilangan independen adalah 1/p^2; peluang keduanya tidak sama-sama habis dibagi p adalah 1 − 1/p^2; perkalian atas seluruh prima memberi 1/ζ(2) = 6/π^2 ≈ 60,79%; rujukan Apostol (1976/1998, Bab 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan asimtotik pasangan koprima adalah lim_{N→∞} C(N)/N^2 = lim_{N→∞} (2Φ(N) − 1)/N^2 = 6/π^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>∏_{p prima} (1 − 1/p^2) = [∏_{p prima} (1 − 1/p^2)^{-1}]^{-1} = 1 / ζ(2) = 6/π^2 ≈ 0,607927.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N = 10: C(10)/100 = 63/100 = 0,6300. Pada N = 30: C(30)/900 = (2·278−1)/900 = 555/900 ≈ 0,6167. Pada N = 100: C(100)/10000 = 6087/10000 = 0,6087. Latihan: kalikan 4 suku awal produk (1 − 1/p^2) untuk p ∈ {2, 3, 5, 7} lalu bandingkan dengan 0,6079.</p>
  <h4>Batas Cakupan</h4><p>Argumen probabilistik bersifat heuristik; bukti ketatnya tetap membutuhkan kendali suku galat jumlah parsial.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Subbab 14B dan interpretasi geometris kisi titik pada Subbab 14E.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua bilangan acak pada bilangan bulat positif memiliki distribusi seragam sejati di seluruh N.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan eksak Φ(N) dan pemeriksaan galat untuk N ≤ 50</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji fluktuasi nyata Φ(N) − (3/π^2)N^2 pada ukuran sampel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membangun tabel akumulasi Φ(N) serta mengukur galat mutlak dan galat relatif terhadap kurva (3/π^2)N^2.</p>
  <h4>Poin bahasan</h4><p>Titik evaluasi N = 10 (32), 20 (128), 30 (278), 50 (774); perhitungan galat absolut |Φ(N) − 3N^2/π^2| dan galat relatif; pengamatan bahwa galat relatif mengecil tajam dari 5% ke bawah 1%; rujukan Apostol (1976/1998, Bab 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pendekatan didefinisikan E(N) = Φ(N) − (3/π^2)N^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat relatif = |E(N)| / Φ(N) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N = 10: E(10) = 32 − 30,40 = +1,60 (5,00%). Pada N = 30: E(30) = 278 − 273,57 = +4,43 (1,59%). Pada N = 50: E(50) = 774 − 759,91 = +14,09 (1,82%). Pada N = 100: E(100) = 3044 − 3039,64 = +4,36 (0,14%). Latihan: hitung galat relatif pada N = 20 (Φ(20) = 128).</p>
  <h4>Batas Cakupan</h4><p>Fluktuasi tanda E(N) menjadi negatif pada beberapa titik N besar; tidak berarti E(N) selalu positif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metodologi evaluasi numerik pada Bab 19D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan Φ(N) terhadap (6/π^2)N^2 tanpa membagi dua.</p>
  </details>

  <details>
  <summary><h3>E. Tafsiran kisi titik terlihat dari titik asal</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan koprimalitas sebagai masalah garis pandang geometris pada bidang Kartesius bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membuktikan bahwa titik kisi (a, b) ∈ N^2 terlihat dari titik asal (0, 0) tepat jika gcd(a, b) = 1.</p>
  <h4>Poin bahasan</h4><p>Ruas garis dari (0, 0) ke (a, b) memuat titik bulat perantara jika dan hanya jika ada d &gt; 1 yang membagi a dan b; penghitungan titik terlihat dalam kotak [1, N]^2 sama dengan 2Φ(N) − 1; koneksi dengan panjang barisan Farey F_N = Φ(N) + 1; rujukan Apostol (1976/1998, Bab 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kisi (a, b) ≠ (0, 0) disebut terlihat dari asal bila tidak ada titik kisi lain pada segmen garis terbuka antara (0, 0) dan (a, b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyaknya titik terlihat di kuadran pertama 1 ≤ a, b ≤ N adalah 2Φ(N) − 1; panjang barisan Farey orde N adalah |F_N| = 1 + Φ(N).</p>
  <h4>Contoh &amp; latihan</h4><p>Titik (4, 6) tidak terlihat karena terhalang oleh (2, 3) (gcd = 2). Titik (3, 5) terlihat karena gcd(3, 5) = 1. Untuk barisan Farey F_5: Φ(5) = 1+1+2+2+4 = 10, sehingga |F_5| = 11 pecahan dari 0/1 hingga 1/1. Latihan: hitung |F_{10}| dari Φ(10) = 32.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sifat mediant dan lingkaran Ford dalam barisan Farey menjadi konteks lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali tafsiran pecahan tereduksi Bab 2F.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung titik (0, 1) dan (1, 0) bila soal menanyakan titik terlihat di kuadran tertutup [0, N]^2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Algoritma Evaluasi φ(n) dan Penyusunan Tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prosedur komputasional untuk menghitung satu nilai φ(n) maupun membangun seluruh tabel φ(1..N) secara efisien dan bebas galat.</p>

  <details>
  <summary><h3>A. Evaluasi tunggal dengan pembagian percobaan berulang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pseudokode ringkas untuk menghitung φ(n) tanpa menyimpan tabel prima terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menelusuri dan menjalankan algoritma evaluasi tunggal φ(n) dengan kompleksitas O(√n).</p>
  <h4>Poin bahasan</h4><p>Inisialisasi res = n; iterasi d dari 2 selama d^2 ≤ n; jika d | n, buang seluruh pangkat d dari n lalu perbarui res = res − res/d; penanganan faktor prima sisa jika n &gt; 1 di akhir loop; rujukan Burton (2011, Bab 7.2 &amp; 16.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma evaluasi tunggal menerima satu bilangan bulat positif n dan mengembalikan nilai bulat eksak φ(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Invarian loop: setiap kali pembagi prima p baru ditemukan dan seluruh pangkatnya dibagi keluar dari n, variabel res telah terkalikan tepat (p − 1)/p.</p>
  <h4>Contoh &amp; latihan</h4><p>Telusuri n = 360: d=2 membagi habis 8 → n=45, res=360−180=180; d=3 membagi habis 9 → n=5, res=180−60=120; loop selesai (d=4, 16&gt;5); sisa n=5 &gt; 1 → res=120−24=96. Latihan: telusuri algoritma step-by-step untuk n = 98 dan n = 231.</p>
  <h4>Batas Cakupan</h4><p>Kompleksitas O(√n) tidak praktis untuk n &gt; 10^{16}; algoritma faktorisasi sub-eksponensial berada di bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan rumus produk Euler Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa syarat sisa if n &gt; 1 setelah loop selesai sehingga faktor prima terbesar &gt; √n terlewat.</p>
  </details>

  <details>
  <summary><h3>B. Saringan Euler untuk tabel φ(1..N)</h3></summary>
  <p><strong>Catatan:</strong> Memodifikasi Saringan Eratosthenes untuk mengisi seluruh nilai φ(1) hingga φ(N) sekaligus dalam waktu hampir linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengeksekusi saringan Euler secara manual pada rentang kecil dan memahami kompleksitas O(N log log N).</p>
  <h4>Poin bahasan</h4><p>Inisialisasi larik phi[i] = i untuk 1 ≤ i ≤ N; saat menemukan indeks p ≥ 2 dengan phi[p] == p (artinya p prima), perbarui setiap kelipatan j = p, 2p, 3p, ... dengan phi[j] = phi[j] − phi[j]/p; bukti kebenaran berdasarkan sifat multiplikatif setiap faktor prima unik; rujukan Burton (2011, Bab 7.2 &amp; 16.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Saringan Euler adalah varian Saringan Eratosthenes yang memperbarui nilai totien pada setiap kelipatan bilangan prima yang ditemukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Operasi inti: jika phi[p] = p, maka untuk setiap j kelipatan p ≤ N lakukan phi[j] ← (phi[j] // p) × (p − 1). Total operasi ≈ N Σ_{p≤N} 1/p = O(N log log N).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 12, awal: [1,2,3,4,5,6,7,8,9,10,11,12]. Setelah p=2: [1,1,3,2,5,3,7,4,9,5,11,6]. Setelah p=3: indeks 3,6,9,12 menjadi 2,2,6,4. Setelah p=5: 5→4, 10→4. Setelah p=7: 7→6. Setelah p=11: 11→10. Hasil akhir tepat [1,1,2,2,4,2,6,4,6,4,10,4]. Latihan: jalankan saringan Euler untuk N = 16.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan memori O(N) sehingga memerlukan segmentasi untuk N sangat besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin hitung utama bagi kajian kasus tabel φ(1..120) pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan langkah pembaruan menggunakan nilai j semula saat p = 2, lalu membagi dengan nilai phi[j] yang tidak bulat (bukan masalah bila pembagian dilakukan sebelum perkalian karena setiap prima p membagi phi[j] persis sekali).</p>
  </details>

  <details>
  <summary><h3>C. Pemeriksaan konsistensi tabel dengan identitas Gauss</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar uji cepat agar kesalahan satu sel dalam tabel φ(1..N) dapat dideteksi seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang tiga uji invarian independen untuk mengaudit kebenaran tabel nilai φ(1..N).</p>
  <h4>Poin bahasan</h4><p>Uji 1 (paritas): pastikan φ(n) genap untuk semua n ≥ 3; Uji 2 (prima): pastikan φ(p) = p − 1; Uji 3 (Gauss): cek Σ_{d|n} φ(d) = n pada bilangan kaya pembagi seperti 12, 24, 30, 36, 48, 60; Uji 4 (penggandaan ganjil): pastikan φ(2n) = φ(n) untuk n ganjil; rujukan Burton (2011, Bab 7.2 &amp; 16.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Audit konsistensi tabel adalah serangkaian pemeriksaan deterministik yang harus bernilai benar bagi setiap sel tabel valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Invarian silang: untuk setiap n ≥ 1, wajib berlaku φ(n) ≤ n − 1 (n≥2), 2 | φ(n) (n≥3), dan Σ_{d|n} φ(d) = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seseorang keliru menulis φ(18) = 8 alih-alih 6, uji Gauss pada n = 18 memberi 1+1+2+2+6+8 = 20 ≠ 18, dan uji φ(2·9) = φ(9) langsung menangkap selisih 8 ≠ 6. Latihan: temukan satu sel salah pada daftar φ(1..10) = [1, 1, 2, 2, 4, 2, 6, 4, 5, 4] menggunakan uji paritas dan uji Gauss.</p>
  <h4>Batas Cakupan</h4><p>Uji satu titik tidak menjamin bebas kesalahan jika dua kesalahan saling meniadakan dalam satu jumlah, sehingga uji multi-invarian wajib digabung.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung sebagai protokol audit mutu pada Bab 19B.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa nilai prima dan mengabaikan uji jumlah pembagi pada bilangan komposit.</p>
  </details>

  <details>
  <summary><h3>D. Strategi penyusunan tabel kerja manual n = 1..60</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tata letak lembar kerja kolom ringkas yang meminimalkan kesalahan manusia saat menghitung dengan tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang tabel kerja terstruktur memuat n, faktorisasi prima, φ(n), rasio φ(n)/n, dan kolom verifikasi.</p>
  <h4>Poin bahasan</h4><p>Kolom standar: n | faktorisasi | rad(n) | φ(n) | λ_C(n) | cek Gauss; pengelompokan baris per blok 10 bilangan; pemanfaatan langsung φ(2m) = φ(m) untuk m ganjil agar memangkas beban kerja 25%; rujukan Burton (2011, Bab 7.2 &amp; 16.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar kerja totien adalah tabel matriks terindeks yang menyimpan nilai turunan fungsi Euler bersama data kontrol faktorisasinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan percepatan: setiap indeks genap tak habis dibagi 4 (n ≡ 2 mod 4) cukup menyalin nilai φ(n/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk blok 51..60: 51=3·17 (32), 52=4·13 (24), 53 (52), 54=2·27 (18), 55=5·11 (40), 56=8·7 (24), 57=3·19 (36), 58=2·29 (28), 59 (58), 60=4·3·5 (16). Latihan: lengkapi kolom rad(n) dan λ_C(n) bagi blok 51..60.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi perangkat lunak untuk rentang N &gt; 500.</p>
  <h4>Keterkaitan</h4><p>Menjadi purwarupa desain lembar kerja N = 120 di Bab 19A.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencantumkan kolom faktorisasi prima sehingga menyulitkan pelacakan sumber kesalahan hitung.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan kompleksitas waktu antar-metode</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi teoretis tiga strategi komputasi φ(n): uji gcd langsung, pembagian percobaan, dan saringan Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memilih metode evaluasi φ(n) paling sesuai berdasarkan kebutuhan apakah satu nilai tunggal atau rentang tabel penuh.</p>
  <h4>Poin bahasan</h4><p>Uji gcd langsung: O(n log n) untuk satu n dan O(N^2 log N) untuk tabel; pembagian percobaan: O(√n) untuk satu n dan O(N^{3/2}) untuk tabel; saringan Euler: O(N log log N) untuk tabel penuh; rujukan Burton (2011, Bab 7.2 &amp; 16.2, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas asimtotik menyatakan laju pertumbuhan jumlah operasi aritmetik dasar terhadap ukuran masukan N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio percepatan saringan terhadap uji gcd langsung pada N = 1000 adalah sekitar N / log log N (selisih lebih dari dua orde besaran).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membangun tabel φ(1..120), uji gcd langsung membutuhkan 120×121/2 = 7260 panggilan algoritma Euclid, sedangkan saringan Euler hanya memperbarui sekitar 120 × (1/2+1/3+1/5+...) ≈ 230 sel. Latihan: pilih metode terbaik untuk (a) satu bilangan n = 10^9 + 7 dan (b) seluruh n ∈ [1, 10^5].</p>
  <h4>Batas Cakupan</h4><p>Kompleksitas operasi perkalian bilangan besar (big integer) tidak diperhitungkan pada model word-RAM elementer ini.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek algoritmik sebelum memasuki bedah kesalahan umum di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan saringan Euler hingga n saat pengguna hanya membutuhkan evaluasi φ(n) untuk satu bilangan besar n.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Konseptual dan Jebakan Perhitungan φ</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengompilasi kekeliruan paling sering muncul dalam ujian, latihan mandiri, dan pembuktian mahasiswa terkait fungsi Euler dan sifat multiplikatif.</p>

  <details>
  <summary><h3>A. Mengasumsikan multiplikatif tanpa memeriksa koprimalitas</h3></summary>
  <p><strong>Catatan:</strong> Membedah jebakan paling populer saat memfaktorkan argumen φ(mn) menjadi dua bilangan genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mendeteksi dan memperbaiki kesalahan φ(mn) = φ(m)φ(n) ketika gcd(m, n) &gt; 1 menggunakan faktor koreksi d/φ(d).</p>
  <h4>Poin bahasan</h4><p>Contoh gagal klasik φ(12) ≠ φ(2)φ(6) dan φ(36) ≠ φ(6)φ(6); perbandingan terhadap rumus sah φ(4)φ(3) = 2·2 = 4; aturan koreksi penuh dari Bab 4F; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan pelanggaran koprimalitas terjadi ketika sifat multiplikatif diterapkan pada pasangan (m, n) dengan gcd(m, n) = d &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi eksak: φ(mn) = φ(m)φ(n) · d/φ(d) selalu lebih besar dari φ(m)φ(n) bila d &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim keliru: φ(24) = φ(4)φ(6) = 2·2 = 4. Koreksi: karena gcd(4, 6) = 2 dan φ(2) = 1, maka φ(24) = 4 × (2/1) = 8. Latihan: identifikasi galat dan perbaiki klaim φ(100) = φ(10)φ(10) = 16.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelanggaran serupa pada fungsi aditif atau fungsi non-multiplikatif.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 3A dan Bab 4F.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji gcd(m, n) = 1 pada pembagian pertama tetapi lupa mengecek pada faktorisasi bersarang berikutnya.</p>
  </details>

  <details>
  <summary><h3>B. Salah menerapkan rumus pangkat prima menjadi (p − 1)^k</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan akar kekeliruan yang mencampurkan nilai φ(p^k) dengan [φ(p)]^k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan dengan tegas nilai p^{k-1}(p − 1) dari (p − 1)^k serta mengukur besar selisihnya.</p>
  <h4>Poin bahasan</h4><p>Contoh p = 2, k = 3: (2−1)^3 = 1 vs 2^2(1) = 4; contoh p = 3, k = 2: 2^2 = 4 vs 3·2 = 6; pembuktian mengapa p^{k-1}(p − 1) &gt; (p − 1)^k untuk semua prima p dan k ≥ 2; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekeliruan perpangkatan terjadi bila seseorang memperlakukan φ seolah-olah fungsi multiplikatif penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk prima p dan k ≥ 2: φ(p^k) = p^{k-1}(p − 1), sedangkan [φ(p)]^k = (p − 1)^k. Selalu berlaku φ(p^k) &gt; [φ(p)]^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 25 = 5^2, rumus salah memberi 4^2 = 16 padahal yang benar 5^1·4 = 20 (empat bilangan 5, 10, 15, 20 memang kelipatan 5, bukan 9 bilangan). Latihan: hitung galat relatif rumus salah (p−1)^k untuk n = 27 dan n = 32.</p>
  <h4>Batas Cakupan</h4><p>Satu-satunya kasus kesamaan kedua rumus adalah saat k = 1.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung ke definisi multiplikatif penuh pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mengingat bentuk faktorial (p − 1)^k karena tertukar dengan aturan perpangkatan fungsi id_k.</p>
  </details>

  <details>
  <summary><h3>C. Kekeliruan memasukkan 0 atau n ke dalam sistem residu tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan batas selang pencacahan untuk n = 1 versus n ≥ 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan nilai gcd(0, n) dan gcd(n, n) secara tepat serta menghindari salah cacah sebesar 1.</p>
  <h4>Poin bahasan</h4><p>Nilai gcd(0, n) = n (bernilai 1 hanya bila n = 1); nilai gcd(n, n) = n; pengecualian tunggal n = 1 yang membuat {1} memenuhi gcd(1, 1) = 1; konsistensi antar definisi {0, ..., n−1} dan {1, ..., n}; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 2, selang {0, 1, ..., n − 1} dan {1, 2, ..., n} sama-sama memuat tepat φ(n) elemen koprima karena 0 dan n keduanya tidak koprima dengan n.</p>
  <h4>Rumus &amp; prosedur</h4><p>gcd(0, n) = n dan gcd(n, n) = n; keduanya ≠ 1 untuk seluruh n ≥ 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 6, daftar yang salah sering menulis {0, 1, 5} atau {1, 5, 6} dan menghasilkan 3. Daftar benar adalah {1, 5} dengan φ(6) = 2. Latihan: periksa apakah {0} merupakan sistem residu tereduksi modulo 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas definisi alternatif totien pada bilangan bulat negatif.</p>
  <h4>Keterkaitan</h4><p>Menguatkan definisi dasar Bab 2A dan 2B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung angka 0 sebagai koprima terhadap bilangan prima p karena tidak habis dibagi faktor sejati.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan faktor 2 pada paritas dan jumlah elemen koprima</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi kecerobohan penerapan teorema pada kasus tepi n = 1 dan n = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa syarat batas n ≥ 2 dan n ≥ 3 sebelum menerapkan rumus jumlah ½ n φ(n) dan teorema paritas genap.</p>
  <h4>Poin bahasan</h4><p>Tabel pengecualian eksplisit: φ(1) = 1 (ganjil), φ(2) = 1 (ganjil), S(1) = 1 (bukan ½); verifikasi mengapa S(2) = 1 cocok dengan ½·2·1 = 1; rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas adalah domain minimum n tempat suatu teorema aritmetik mulai sah digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Paritas genap 2 | φ(n) sah untuk n ≥ 3. Rumus jumlah S(n) = ½ n φ(n) sah untuk n ≥ 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim keliru: 'untuk setiap n ≥ 1, banyaknya elemen koprima di {1..n} selalu genap.' Bantahan tunggal cukup: n = 1 memberi φ(1) = 1 (ganjil) dan n = 2 memberi φ(2) = 1 (ganjil). Latihan: tuliskan versi perbaikan teorema yang sah untuk seluruh n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Kasus n = 0 tidak didefinisikan dalam domain fungsi aritmetik.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung ke Bab 2D dan Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pernyataan tanpa batas bawah n dalam langkah induksi matematika.</p>
  </details>

  <details>
  <summary><h3>E. Salah membaca faktor prima berulang pada rumus produk</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan memasukkan satu faktor prima sebanyak multiplisitasnya dalam produk Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung rumus produk Euler dengan mengambil himpunan prima berbeda {p : p | n} tanpa pengulangan.</p>
  <h4>Poin bahasan</h4><p>Contoh n = 12 = 2^2·3: rumus benar 12(1−1/2)(1−1/3) = 4, bukan 12(1−1/2)^2(1−1/3) = 2; perbedaan antara p | n (pembagi berbeda) dengan p^e ‖ n (pangkat eksak); rujukan Burton (2011, Bab 7.2–7.4, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol ∏_{p | n} menyatakan produk atas himpunan prima berbeda yang membagi n, masing-masing tepat satu kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n = ∏_{i=1}^r p_i^{e_i}, banyaknya faktor dalam ∏_{p|n} (1 − 1/p) tepat sama dengan ω(n) = r, bukan Ω(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 72 = 2^3·3^2 (ω = 2, Ω = 5), hanya ada 2 faktor: 72 × (1/2) × (2/3) = 24. Mengalikan (1/2) tiga kali dan (2/3) dua kali memberi 4 (salah besar). Latihan: hitung φ(108) dan jelaskan faktor mana yang harus dikalikan tepat sekali.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas notasi produk multi-indeks untuk fungsi multivariabel.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketepatan penerapan rumus produk Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Membaca notasi ∏_{p | n} seolah berarti perkalian atas seluruh faktor prima termasuk pengulangannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Jembatan ke Teorema Euler dan Aplikasinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan peran operasional φ(n) sebagai eksponen universal dalam kongruensi tanpa mengambil alih bukti lengkap Teorema Euler yang merupakan milik Buku 09.</p>

  <details>
  <summary><h3>A. Ringkasan peran φ(n) sebagai eksponen pada a^{φ(n)} ≡ 1 (mod n)</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan kembali syarat koprimalitas gcd(a, n) = 1 dan perbandingan langsung dengan eksponen lebih tajam λ_C(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menerapkan pernyataan Teorema Euler secara tepat bersama fungsi φ(n) dan λ_C(n) sambil memeriksa syarat koprimalitasnya.</p>
  <h4>Poin bahasan</h4><p>Pernyataan a^{φ(n)} ≡ 1 (mod n) untuk gcd(a, n) = 1; pengingat rujukan bukti ke Buku 09; reduksi eksponen besar e → e mod φ(n); perbandingan efisiensi menggunakan λ_C(n); rujukan Burton (2011, Bab 7.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gcd(a, n) = 1 dan bilangan bulat e ≥ 0, berlaku a^e ≡ a^{e mod φ(n)} (mod n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sama-sama sah dan sering lebih kecil: a^e ≡ a^{e mod λ_C(n)} (mod n) untuk setiap gcd(a, n) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung digit satuan (mod 10) dari 7^{2026}. Karena gcd(7, 10) = 1 dan φ(10) = 4, maka 2026 ≡ 2 (mod 4), sehingga 7^{2026} ≡ 7^2 = 49 ≡ 9 (mod 10). Latihan: tentukan dua digit terakhir (mod 100) dari 3^{403} menggunakan φ(100) = 40 (dan periksa juga dengan λ_C(100) = 20).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ulang Teorema Euler dari permutasi sistem residu tereduksi tidak diulang di sini (milik Buku 09).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan hasil Bab 2B, Bab 4, dan Bab 10 langsung ke kongruensi.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi eksponen e mod n alih-alih e mod φ(n).</p>
  </details>

  <details>
  <summary><h3>B. Reduksi eksponen pada kasus khusus gcd(a, n) &gt; 1</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah pakai Teorema Euler saat basis a dan modulus n berbagi faktor prima bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung a^e mod n ketika gcd(a, n) &gt; 1 dengan memecah modulus melalui CRT menjadi bagian koprima dan bagian pembagi bersama.</p>
  <h4>Poin bahasan</h4><p>Bantahan langsung bahwa 2^{φ(6)} = 2^2 = 4 ≢ 1 (mod 6); pemecahan n = n_1 n_2 dengan gcd(a, n_2) = 1 dan faktor prima n_1 membagi a; pemakaian Teorema Euler hanya pada n_2; rujukan Burton (2011, Bab 7.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat gcd(a, n) &gt; 1, eksponen φ(n) tidak menjamin a^{φ(n)} ≡ 1 (mod n), tetapi dapat diatasi lewat pemisahan modulus CRT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n = n_1 n_2 dengan gcd(n_1, n_2) = 1 dan gcd(a, n_2) = 1: hitung a^e mod n_1 (sering 0 bila e cukup besar) dan a^{e mod φ(n_2)} mod n_2, lalu gabungkan dengan CRT.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung 6^{50} mod 20: pecah 20 = 4 × 5. Modulo 4: karena 4 | 6^2, maka 6^{50} ≡ 0 (mod 4). Modulo 5: 6 ≡ 1 (mod 5), maka 6^{50} ≡ 1 (mod 5). Solusi CRT di [0, 19] yang 0 mod 4 dan 1 mod 5 adalah 16. Latihan: hitung 2^{100} mod 12.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema pengurangan eksponen umum a^e ≡ a^{φ(n) + (e mod φ(n))} (mod n) untuk seluruh n besar dengan eksponen bebas.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan penggunaan CRT Bab 4C dan mencegah kesalahan fatal pada Subbab 17A.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan a^{φ(n)} ≡ 1 (mod n) ketika gcd(a, n) &gt; 1.</p>
  </details>

  <details>
  <summary><h3>C. Struktur fungsi φ(pq) = (p − 1)(q − 1) dalam skema RSA</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aplikasi kriptografi kunci publik RSA secara murni struktural pada level matematika elementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memverifikasi hubungan ed ≡ 1 (mod φ(pq)) dan membuktikan pemulihan pesan (M^e)^d ≡ M (mod pq) untuk bilangan kecil.</p>
  <h4>Poin bahasan</h4><p>Pemilihan dua prima berbeda p, q dan modulus n = pq; rumus φ(n) = (p−1)(q−1); pemilihan e koprima dengan φ(n) dan pencarian invers d = e^{-1} mod φ(n) (Bab 9C); verifikasi dekripsi via Teorema Euler; rujukan Burton (2011, Bab 7.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan parameter RSA terdiri atas modulus n = pq, eksponen publik e dengan gcd(e, φ(n)) = 1, dan eksponen privat d memenuhi ed ≡ 1 (mod φ(n)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ed = 1 + k·φ(n). Untuk gcd(M, n) = 1: M^{ed} = M · (M^{φ(n)})^k ≡ M · 1^k = M (mod n). Kasus gcd(M, n) &gt; 1 juga tetap pulih menurut Teorema Kecil Fermat mod p dan mod q.</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih p = 5, q = 11 → n = 55, φ(55) = 4×10 = 40. Pilih e = 7 (gcd(7,40) = 1); inversnya d = 23 karena 7×23 = 161 ≡ 1 (mod 40). Pesan M = 2: C = 2^7 = 128 ≡ 18 (mod 55). Dekripsi: 18^{23} mod 55 = 2. Latihan: bangun parameter RSA mini untuk p = 7, q = 13, e = 5 dan enkripsi M = 4.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan keamanan kriptografis praktis, skema padding OAEP, dan serangan faktorisasi berada pada bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyatukan rumus produk Bab 4D, invers modular Bab 9C, dan Teorema Euler Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Memilih e yang hanya koprima terhadap n alih-alih koprima terhadap φ(n).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung n = pq dari nilai n dan φ(n)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan fakta menarik bahwa mengetahui nilai φ(n) bagi bilangan semiprima n = pq setara mudah dengan memfaktorisasi n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menurunkan dan menyelesaikan persamaan kuadrat untuk memulihkan kedua faktor prima p dan q dari pasangan (n, φ(n)).</p>
  <h4>Poin bahasan</h4><p>Ekspansi φ(n) = pq − (p + q) + 1 = n − (p + q) + 1; isolasi jumlah p + q = n − φ(n) + 1; penyusunan polinomial kuadrat t^2 − (p+q)t + n = 0; implikasi bahwa merahasiakan φ(n) sama pentingnya dengan merahasiakan faktorisasi n; rujukan Burton (2011, Bab 7.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan semiprima adalah hasil kali dua bilangan prima berbeda n = pq.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan s = n − φ(n) + 1, kedua faktor prima adalah akar t = (s ± √(s^2 − 4n)) / 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui semiprima n = 77 dan φ(77) = 60. Maka s = 77 − 60 + 1 = 18. Akar kuadrat t^2 − 18t + 77 = 0 memberi t = (18 ± √(324 − 308))/2 = (18 ± 4)/2, yaitu 11 dan 7. Latihan: tentukan faktor prima dari semiprima n = 221 bila diketahui φ(221) = 192.</p>
  <h4>Batas Cakupan</h4><p>Metode langsung hanya berlaku untuk hasil kali dua prima; untuk komposit ≥ 3 prima dibutuhkan informasi tambahan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan hubungan dua arah antara faktorisasi dan evaluasi φ(n).</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 saat menghitung s = p + q = n − φ(n) + 1.</p>
  </details>

  <details>
  <summary><h3>E. Pencacahan generator aditif dan perkalian dalam modul kecil</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tajam kapan φ(n) menghitung generator aditif versus peran φ(φ(n)) sebagai konteks pengantar ke Buku 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung banyaknya generator aditif Z/nZ dan membedakannya dari banyaknya akar primitif modulo prima p.</p>
  <h4>Poin bahasan</h4><p>Setiap grup siklik berordo N memiliki tepat φ(N) generator; untuk grup aditif Z/nZ (ordo n) jumlahnya φ(n); untuk grup perkalian U(p) (ordo p − 1) jumlahnya φ(p − 1); konfirmasi pada p = 7 dan p = 11; rujukan Burton (2011, Bab 7.3 &amp; 10.3, ISBN 978-0-07-338314-9).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen g adalah generator dari grup siklik G berordo N bila setiap elemen G merupakan pangkat (atau kelipatan) dari g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyaknya generator aditif Z/nZ = φ(n). Jika U(n) siklik (misalnya n = p prima), banyaknya akar primitif mod n = φ(φ(n)).</p>
  <h4>Contoh &amp; latihan</h4><p>Di Z/7Z ada φ(7) = 6 generator aditif ({1..6}). Di U(7) (berordo 6) ada φ(6) = 2 akar primitif, yakni 3 dan 5. Latihan: hitung banyaknya akar primitif modulo p = 13 menggunakan φ(12) = 4.</p>
  <h4>Batas Cakupan</h4><p>Bukti bahwa U(p) selalu siklik untuk prima p berada di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menyajikan jembatan langsung terakhir ke Buku 13 (Akar Primitif, Ordo Bilangan, dan Teori Indeks).</p>
  <h4>Kesalahan umum</h4><p>Menganggap banyaknya akar primitif modulo p adalah φ(p) = p − 1 alih-alih φ(p − 1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Terstruktur dan Soal Cerita Koprimalitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan latihan berjenjang dari komputasi murni hingga pemodelan soal cerita dan audit bukti agar pembaca menguasai seluruh cakupan buku.</p>

  <details>
  <summary><h3>A. Latihan bertingkat evaluasi φ(n) untuk komposit 3–4 faktor prima</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rangkaian soal hitung terukur dari faktorisasi sederhana hingga bilangan berangka ribuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memfaktorkan dan menghitung nilai φ(n), rad(n), dan λ_C(n) secara akurat untuk bilangan komposit besar.</p>
  <h4>Poin bahasan</h4><p>Paket A (3 prima berbeda): 105, 165, 231, 385; Paket B (4 prima berbeda): 210, 330, 420, 462; Paket C (eksponen tinggi): 1000, 1440, 2500; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Paket latihan berjenjang memisahkan uji kelancaran faktorisasi dari penerapan rumus produk Euler dan rumus lcm Carmichael.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi silang setiap jawaban menggunakan identitas φ(n) = (n/rad(n))·φ(rad(n)).</p>
  <h4>Contoh &amp; latihan</h4><p>Solusi sampel n = 420 = 2^2·3·5·7: rad(420) = 210, φ(420) = 2·2·4·6 = 96, λ_C(420) = lcm(2, 2, 4, 6) = 12. Latihan: selesaikan seluruh nilai untuk n = 462, 1000, dan 1440.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan soal yang menuntut faktorisasi prima bilangan &gt; 10^5 tanpa alat bantu.</p>
  <h4>Keterkaitan</h4><p>Merangkum keterampilan Bab 4D, Bab 7A, dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Terburu-buru menganggap suatu bilangan ganjil berakhiran 1 atau 7 (seperti 147 atau 231) sebagai bilangan prima.</p>
  </details>

  <details>
  <summary><h3>B. Soal pembuktian identitas fungsi multiplikatif baru</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi bukti formal memanfaatkan sifat multiplikatif dan konvolusi Dirichlet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyusun bukti formal yang sah untuk identitas fungsi aritmetik baru dengan mereduksi ke pangkat prima.</p>
  <h4>Poin bahasan</h4><p>Bukti bahwa f(n) = Σ_{d|n} φ(d) μ^2(n/d) bersifat multiplikatif (evaluasi f(p^k) = p^k); bukti bahwa Σ_{d|n} φ(d)/d bersifat multiplikatif; bukti bahwa n | Σ_{d|n} φ(n/d) · d^0; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi pembuktian reduksi lokal menyatakan dua fungsi multiplikatif f dan g sama apabila f(p^k) = g(p^k) untuk setiap prima p dan eksponen k ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur 3 langkah: (1) pastikan kedua ruas multiplikatif; (2) evaluasi ruas kiri pada p^k; (3) evaluasi ruas kanan pada p^k dan samakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan bahwa h(n) = Σ_{d|n} φ(d) · |μ(d)| sama dengan ∏_{p|n} p = rad(n). Bukti: h multiplikatif karena konvolusi fungsi multiplikatif dengan u; pada p^k (k ≥ 1), suku tak nol hanyalah d = 1 dan d = p sehingga h(p^k) = φ(1) + φ(p) = 1 + (p − 1) = p = rad(p^k). Latihan: buktikan bahwa f(n) = φ(n) / n memiliki nilai Σ_{d|n} |μ(d)| φ(d) = rad(n).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas bukti inversi Möbius penuh (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh kerangka Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuktikan terlebih dahulu bahwa kedua ruas benar-benar multiplikatif sebelum membandingkan pada p^k.</p>
  </details>

  <details>
  <summary><h3>C. Soal cerita jadwal rotasi, gir koprima, dan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persoalan nyata terkait siklus periode dan penyederhanaan perbandingan ke dalam fungsi Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memodelkan masalah pencacahan langkah loncatan periodik dan penyaringan pecahan tereduksi menggunakan φ(n).</p>
  <h4>Poin bahasan</h4><p>Model loncatan bintang/poligon bintang {n/k} yang menyentuh seluruh n titik (syarat gcd(k, n) = 1); jumlah poligon bintang reguler berbeda = φ(n)/2 untuk n ≥ 3; banyaknya pecahan tak tersederhanakan di antara 0 dan 1 dengan penyebut tetap; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Poligon bintang {n/k} (1 &lt; k &lt; n/2, gcd(k, n) = 1) dibentuk dengan menghubungkan setiap titik ke-k pada lingkaran berisi n titik berjarak sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyaknya langkah loncatan 1 ≤ k ≤ n − 1 yang melintasi semua n titik adalah φ(n); karena k dan n − k menggambar bentuk sama dengan arah berlawanan, banyaknya bentuk unik (termasuk poligon konveks {n/1}) adalah φ(n)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran dengan n = 12 titik, nilai k yang melintasi seluruh 12 titik adalah {1, 5, 7, 11}. Karena simetri arah, hanya ada 2 bentuk unik: dodekagon biasa {12/1} dan bintang {12/5}. Latihan: tentukan banyaknya bentuk unik (poligon + bintang) untuk n = 15 dan n = 18.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan fisika roda gigi maupun rasio torsi rekayasa mesin.</p>
  <h4>Keterkaitan</h4><p>Menerapkan tafsiran simetri Bab 2D dan generator aditif Bab 17E.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua ketika soal menanyakan banyaknya bentuk geometris tak berarah yang berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Latihan membalik persamaan φ(n) = m</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan keterampilan klasifikasi pohon pencarian mundur untuk beberapa nilai m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menentukan apakah suatu bilangan m adalah nontotien atau menemukan seluruh solusi φ(n) = m dengan terstruktur.</p>
  <h4>Poin bahasan</h4><p>Tantangan m = 16 (6 solusi: 17, 32, 34, 40, 48, 60); tantangan m = 34 (nontotien); tantangan m = 22 (2 solusi: 23, 46); rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi solusi membutuhkan bukti lengkap bahwa setiap n dalam daftar memenuhi φ(n) = m DAN tidak ada kandidat lain yang lolos.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring prima p dengan (p − 1) | m, bangun pohon perkalian dari prima terbesar turun ke prima terkecil, lalu selalu gandakan solusi ganjil dengan 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji m = 22: pembagi 22 adalah {1, 2, 11, 22}; nilai d + 1 prima hanyalah p ∈ {2, 3, 23}. Karena 11 ∤ 2 dan 11 ∤ (3−1), satu-satunya cara mendapat faktor 11 adalah p = 23 (φ(23) = 22). Solusi ganjil {23}, pasangan genap {46}. Latihan: buktikan m = 34 adalah nontotien dan cari seluruh 6 solusi φ(n) = 16 (verifikasi terhadap daftar {17, 32, 34, 40, 48, 60}).</p>
  <h4>Batas Cakupan</h4><p>Pengujian manual dibatasi hingga m ≤ 50.</p>
  <h4>Keterkaitan</h4><p>Menguji langsung penguasaan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek pangkat tinggi dari prima kecil seperti 2^5 = 32 saat mencari solusi m = 16.</p>
  </details>

  <details>
  <summary><h3>E. Latihan audit langkah bukti dan deteksi klaim cacat</h3></summary>
  <p><strong>Catatan:</strong> Melatih membaca kritis seperti peninjau jurnal dengan mengidentifikasi langkah tak sah dalam bukti pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menemukan letak kekeliruan logis atau asumsi tersembunyi pada tiga cuplikan bukti terkait φ(n).</p>
  <h4>Poin bahasan</h4><p>Cuplikan 1: klaim 'φ(n) selalu habis dibagi 4 untuk n ≥ 5'; Cuplikan 2: bukti salah bahwa 'φ(p^2) = (p−1)^2'; Cuplikan 3: pembuktian salah 'multiplikativitas' yang membagi dengan gcd tanpa memeriksa syarat 1; rujukan Hardy &amp; Wright (2008, Bab 5.4–5.5 &amp; 16.1, ISBN 978-0-19-921986-5).</p>
  <h4>Definisi &amp; notasi</h4><p>Audit bukti memeriksa keabsahan setiap implikasi dan apakah semua hipotesis teorema yang dipanggil terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menolak suatu implikasi universal ∀n, cukup sajikan satu contoh tandingan eksplisit; untuk memperbaiki bukti, nyatakan hipotesis yang hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Cuplikan 1 gagal pada n = 6 (φ(6) = 2, tidak habis dibagi 4) dan pada seluruh prima p ≡ 3 (mod 4) seperti p = 7 (φ(7) = 6). Latihan: periksa klaim 'jika φ(n) = φ(m) maka rad(n) = rad(m)' dan sajikan contoh tandingan terkecilnya.</p>
  <h4>Batas Cakupan</h4><p>Bukan audit perangkat lunak atau formalisasi Lean/Coq.</p>
  <h4>Keterkaitan</h4><p>Menyusun refleksi kritis terhadap seluruh bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Menolak bukti hanya karena hasil akhirnya terasa aneh tanpa menunjuk langkah deduksi atau contoh tandingan spesifik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Kajian Kasus — Konstruksi dan Audit Tabel φ(1..120) serta Analisis Rasio</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menjalankan satu kajian proyek terpadu: membangun tabel referensi φ(1..120), mengaudit silang nilai dengan identitas Gauss, memetakan distribusi rasio φ(n)/n, dan membandingkan jumlah parsialnya terhadap taksiran analitik.</p>

  <details>
  <summary><h3>A. Perancangan lembar kerja saringan Euler untuk n = 1..120</h3></summary>
  <p><strong>Catatan:</strong> Menyusun spesifikasi tabel induk 120 baris terbagi atas 4 blok 30-an (mengikuti primorial P_3 = 30).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merancang dan mengeksekusi pengisian tabel φ(1..120) menggunakan saringan Euler berblok 30.</p>
  <h4>Poin bahasan</h4><p>Keuntungan pemisahan per 30 (P_3 = 2·3·5) karena koprimalitas dengan 30 hanya terjadi pada 8 residu per blok ({1, 7, 11, 13, 17, 19, 23, 29}); daftar seluruh bilangan prima ≤ 120 (30 prima); kolom faktorisasi, rad(n), φ(n), dan λ_C(n); rujukan Apostol (1976/1998, Bab 2.5 &amp; 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Blok roda-30 (wheel mod 30) membagi {1..120} menjadi empat selang berukuran 30: [1,30], [31,60], [61,90], dan [91,120].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saringan berjalan hanya untuk prima p ≤ 120; pembaruan langsung hanya perlu dilakukan pada p ≤ √120 (yaitu 2, 3, 5, 7) untuk mendeteksi faktor komposit, sedangkan prima besar p &gt; 10 hanya menyisakan φ(kp) = φ(k)(p − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blok [91,120], bilangan prima adalah {97, 101, 103, 107, 109, 113} dengan nilai φ langsung p − 1. Nilai batas blok n = 120 = 2^3·3·5 menghasilkan φ(120) = 32 dan λ_C(120) = 4. Latihan: identifikasi seluruh 8 bilangan pada blok [61, 90] yang koprima dengan 30 dan hitung φ-nya.</p>
  <h4>Batas Cakupan</h4><p>Penyajian fisik tidak memuat cetak 120 baris penuh di naskah ini; rancangan berfokus pada prosedur pengisian dan nilai ringkasan terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan algoritma saringan Bab 15B dan desain tabel Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira 91 (= 7×13) atau 119 (= 7×17) sebagai bilangan prima pada blok [91, 120].</p>
  </details>

  <details>
  <summary><h3>B. Audit silang jumlah blok Σ_{d|n} φ(d) = n untuk sampel strategis</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kebenaran tabel induk melalui uji Gauss pada bilangan kaya pembagi di masing-masing blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menjalankan protokol audit Gauss pada n ∈ {30, 60, 90, 120} serta memverifikasi nol anomali.</p>
  <h4>Poin bahasan</h4><p>Sampel n = 30 (8 pembagi, jumlah 30); sampel n = 60 (12 pembagi, jumlah 60); sampel n = 90 (12 pembagi, jumlah 90); sampel n = 120 (16 pembagi, jumlah 120); pemeriksaan paritas 2 | φ(n) untuk n = 3..120; rujukan Apostol (1976/1998, Bab 2.5 &amp; 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Sampel audit strategis adalah himpunan bilangan bulat dengan pembagi terbanyak pada setiap blok yang mencakup hampir seluruh indeks kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek eksak n = 60: pembagi {1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60}, φ = {1, 1, 2, 2, 4, 2, 4, 4, 8, 8, 8, 16}, jumlah = 60.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek n = 120: 16 pembaginya memuat 12 pembagi dari 60 ditambah {8, 24, 40, 120}. Nilai φ keempat pembagi baru adalah φ(8)=4, φ(24)=8, φ(40)=16, φ(120)=32 (jumlah tambahan = 60). Total keseluruhan 60 + 60 = 120. Latihan: jalankan uji audit yang sama untuk n = 84 dan n = 108.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan otomatis skrip unit-test pada file CSV penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan protokol konsistensi Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pembagi seperti 24 atau 40 saat menjumlahkan 16 pembagi dari 120.</p>
  </details>

  <details>
  <summary><h3>C. Analisis distribusi rasio φ(n)/n pada [1, 120]</h3></summary>
  <p><strong>Catatan:</strong> Memetakan nilai ekstrem atas, ekstrem bawah, dan pengelompokan rasio berdasarkan radikal rad(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memetakan sebaran rasio φ(n)/n di [1, 120] serta menjelaskan mengapa titik minimum terjadi tepat di kelipatan 30.</p>
  <h4>Poin bahasan</h4><p>Minimum ketat pada n ∈ {30, 60, 90, 120} sebesar 8/30 = 4/15 ≈ 0,2667 (semua ber-rad 30); nilai kedua terendah pada n ∈ {42, 84} sebesar 12/42 = 2/7 ≈ 0,2857; maksimum dicapai bilangan prima terbesar p = 113 sebesar 112/113 ≈ 0,9912; rujukan Apostol (1976/1998, Bab 2.5 &amp; 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum rasio totien pada [1, N] adalah distribusi nilai r(n) = φ(n)/n untuk 1 ≤ n ≤ N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas selang rasio di [2, 120]: 4/15 ≈ 0,2667 ≤ φ(n)/n ≤ 112/113 ≈ 0,9912.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan n = 60 (16/60 = 0,2667) vs n = 61 (60/61 = 0,9836): melompat sebesar 0,7169 hanya dalam satu langkah bilangan bulat. Bandingkan juga n = 105 = 3·5·7 (48/105 = 0,4571) sebagai rasio ganjil terendah. Latihan: cari bilangan ganjil dengan rasio φ(n)/n terbesar di [50, 120].</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan sebaran empiris [1, 120] mewakili distribusi limit fungsi distribusi kumulatif Schoenberg D(u).</p>
  <h4>Keterkaitan</h4><p>Menyintesis hasil Bab 7A, Bab 11C, dan Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan n = 1 (rasio 1,0000) sebagai tren asimtotik maksimum bersama bilangan prima besar.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi kerapatan kumulatif Φ(120) terhadap 6/π^2</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akumulasi eksak tabel φ(1..120) terhadap prediksi analitik Hardy &amp; Wright dan Apostol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung Φ(120) serta menguji seberapa dekat kerapatan pasangan koprima empiris terhadap limit asimtotik 6/π^2.</p>
  <h4>Poin bahasan</h4><p>Nilai akumulasi eksak Φ(100) = 3044 dan Φ(120) = 4386; jumlah pasangan koprima C(120) = 2(4386) − 1 = 8771 dari 14.400 pasangan; perbandingan terhadap 6/π^2 ≈ 0,607927; selisih relatif hanya +0,19%; rujukan Apostol (1976/1998, Bab 2.5 &amp; 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konvergensi empiris mengevaluasi rasio R(N) = (2Φ(N) − 1) / N^2 dan membandingkannya terhadap 6/π^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>R(120) = 8771 / 14400 ≈ 0,609097; 6/π^2 ≈ 0,607927; galat mutlak = +0,001170.</p>
  <h4>Contoh &amp; latihan</h4><p>Amati perbandingan per tonggak: N=10 (0,6300), N=30 (0,6167), N=50 (0,6188), N=100 (0,6087), N=120 (0,6091). Konvergensi tampak jelas mendekati 0,6079 dengan osilasi kecil. Latihan: gunakan nilai Φ(120) = 4386 untuk memprediksi panjang barisan Farey F_{120}.</p>
  <h4>Batas Cakupan</h4><p>Osilasi galat tidak monoton turun; nilai pada N = 120 sedikit lebih jauh dari 6/π^2 dibanding N = 100.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran analisis jumlah parsial dari Bab 14B–14D.</p>
  <h4>Kesalahan umum</h4><p>Membagi Φ(120) dengan 120^2 tanpa mengalikan 2 dan mengurangkan 1, sehingga memperoleh setengah nilai peluang sebenarnya.</p>
  </details>

  <details>
  <summary><h3>E. Pelaporan temuan komputasi dan peta lanjut ke Buku 11–13</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format ringkasan hasil kajian kasus serta menggariskan perbatasan resmi menuju buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca merumuskan ringkasan hasil tabel φ(1..120) secara terukur serta memetakan topik lanjutan ke Buku 11, 12, dan 13.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi temuan: nilai maksimum, minimum, total Φ(120) = 4386, galat aproksimasi 0,20%, serta audit nol kesalahan; pemetaan batas ke Buku 11 (fungsi pembagi σ, τ, bilangan sempurna), Buku 12 (inversi Möbius μ), dan Buku 13 (akar primitif dan indeks); rujukan Apostol (1976/1998, Bab 2.5 &amp; 3.7, ISBN 978-0-387-90163-3).</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan audit komputasi memuat: (1) ruang lingkup indeks; (2) metode pembangkitan; (3) uji invarian independen; (4) anomali bila ada; (5) rujukan pustaka terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksiran galat relatif jumlah parsial: |Φ(120) − 3·120^2/π^2| / Φ(120) = |4386 − 4377,08| / 4386 ≈ 0,20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kalimat simpulan laporan: 'Tabel φ(1..120) lolos uji paritas untuk seluruh 118 indeks n ≥ 3, lolos audit Gauss pada {12, 30, 60, 90, 120}, dan menghasilkan Φ(120) = 4386 (selisih +8,92 atau 0,20% terhadap 3·120^2/π^2).' Latihan: susun ringkasan eksekutif 1 paragraf serupa bila Anda memperluas kajian ke N = 150.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat daftar pustaka spekulatif atau klaim analitik di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab Buku 10 sekaligus menjaga kohesi rumpun 03 Teori Bilangan.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan angka taksiran asimtotik dengan nilai eksak tanpa label jelas dalam laporan akhir.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Apostol, T. M. (1976; cetak ulang 1998). <em>Introduction to Analytic Number Theory</em>. New York: Springer. ISBN 978-0-387-90163-3.</li>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (ed. ke-7). New York: McGraw-Hill. ISBN 978-0-07-338314-9.</li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (ed. ke-6). Oxford: Oxford University Press. ISBN 978-0-19-921986-5.</li>
</ol>
