<h1>Algoritma Simbolik: Manipulasi Polinomial, Faktorisasi Simbolik, dan Basis Gröbner</h1>

<h2>Identitas dan Rancangan Buku</h2>
<ul>
<li><strong>Bidang:</strong> 01 - Matematika.</li>
<li><strong>Cabang:</strong> Aljabar.</li>
<li><strong>Rumpun:</strong> 07. Terapan &amp; Komputasi.</li>
<li><strong>Objek utama:</strong> algoritma aljabar komputer eksak untuk representasi dan manipulasi polinomial univariat maupun multivariat, komputasi pembagi persekutuan terbesar dan resultan, faktorisasi polinomial atas medan hingga dan bilangan rasional, isolasi akar aljabar eksak, serta teori dan komputasi basis Gröbner beserta aplikasinya.</li>
<li><strong>Sasaran pembaca:</strong> mahasiswa tingkat sarjana akhir dan pascasarjana matematika, ilmu komputer, kriptografi, serta pengembang perangkat lunak ilmiah yang membutuhkan pemahaman algoritmik dan matematis mengenai komputasi simbolik eksak.</li>
<li><strong>Prasyarat:</strong> aljabar linier dasar (matriks, ruang nol, determinan), struktur aljabar pengantar (gelanggang, ideal, medan, homomorfisme), aritmetika modular, serta analisis kompleksitas asimtotik dasar.</li>
<li><strong>Tujuan umum:</strong> menjembatani teori aljabar abstrak dan implementasi algoritmik yang efisien, menunjukkan mengapa pendekatan naif gagal akibat ledakan koefisien atau ketergantungan urutan, serta membekali pembaca dengan sertifikat komputasi yang dapat diverifikasi secara eksak.</li>
<li><strong>Hasil belajar:</strong> pembaca mampu memilih representasi polinomial dan algoritma GCD yang tepat sesuai domain koefisien; menjalankan faktorisasi bebas kuadrat, DDF, Cantor-Zassenhaus, serta pengangkatan Hensel dan reduksi LLL; mengisolasi akar riil secara eksak; menghitung basis Gröbner tereduksi dengan kriteria Buchberger; dan menerapkan teori eliminasi untuk menyelesaikan sistem polinomial serta masalah geometri komputasional.</li>
<li><strong>Batas cakupan:</strong> buku ini berfokus pada aljabar komputer eksak untuk polinomial atas medan hingga, bilangan bulat, bilangan rasional, dan medan fungsi rasional. Metode numerik iteratif aproksimasi seperti Newton-Raphson titik mengambang, integrasi simbolik Risch secara penuh, serta paket perangkat lunak komersial tertentu hanya dibahas batas antarmuka dan perbandingannya, bukan sebagai manual penggunaan perangkat lunak.</li>
<li><strong>Daftar rujukan otoritatif:</strong> (1) Joachim von zur Gathen dan Jürgen Gerhard, Modern Computer Algebra, edisi ke-3, Cambridge University Press, 2013; (2) David A. Cox, John Little, dan Donal O'Shea, Ideals, Varieties, and Algorithms, edisi ke-4, Springer, 2015; (3) Keith O. Geddes, Stephen R. Czapor, dan George Labahn, Algorithms for Computer Algebra, Springer, 1992; (4) Bruno Buchberger, Groebner Bases: A Short Introduction for Systems Theorists, EUROCAST 2001 / RISC Linz.</li>
</ul>

<h2>Daftar Bab Buku 38</h2>

<details>
<summary><h2>Bab 1: Gelanggang Polinomial dan Domain Koefisien</h2></summary>
<p><strong>Catatan:</strong> Menetapkan struktur data representasi polinomial, konvensi derajat, serta pembedaan tegas antara koefisien di gelanggang integral R, UFD, dan medan F sebelum operasi pembagian atau faktorisasi dilakukan.</p>
<details>
<summary><h3>A. Representasi padat versus jarang pada polinomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih representasi memori polinomial yang paling efisien sesuai kepadatan suku bukan-nol dan jumlah peubah.</p>
<h4>Poin bahasan</h4>
<p>Struktur vektor padat (dense array) panjang n+1; struktur pasangan jarang (sparse list) berisi hanya suku tak-nol; biaya penjumlahan dan perkalian pada masing-masing representasi; titik impas kepadatan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk polinomial f(x) = sum_{i=0}^n a_i x^i di R[x], representasi padat menyimpan tupel lengkap (a_0, a_1, ..., a_n) dengan ukuran O(n), sedangkan representasi jarang menyimpan himpunan terurut {(e_j, c_j) | c_j != 0} dengan ukuran O(t) di mana t adalah banyaknya suku tak-nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penjumlahan padat memerlukan O(max(deg f, deg g)) operasi, sedangkan penjumlahan jarang memakai penggabungan dua daftar terurut (merge) dalam O(t_f + t_g). Untuk perkalian, representasi jarang membutuhkan O(t_f * t_g) langkah pengurutan dan penggabungan suku sejenis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: polinomial f(x) = 3x^1000 - 2x^50 + 7 dalam representasi padat membutuhkan 1001 slot memori (998 di antaranya bernilai 0), sedangkan representasi jarang hanya menyimpan 3 pasangan: [(1000, 3), (50, -2), (0, 7)]. Latihan: ubah g(x) = x^12 - 4x^3 + 1 ke bentuk jarang lalu jumlahkan dengan h(x) = 4x^3 + 5x^2 - 1. Kunci: [(12, 1), (2, 5)] dengan hanya 2 suku tak-nol.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada representasi univariat dan kerangka dasar multivariat secara konseptual; optimasi manajemen memori tingkat rendah seperti bit-packing atau alokasi arena berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Alat dasar untuk seluruh buku; dipakai langsung oleh B38-01B dan Bab 2 (perkalian cepat). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan array padat untuk polinomial multivariat berderajat tinggi seperti x_1^20 x_2^20 + 1 yang langsung memicu ledakan memori kuadratik atau eksponensial.</p>
</details>

<details>
<summary><h3>B. Derajat, koefisien pemimpin, dan polinomial monik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan derajat, koefisien pemimpin lc(f), dan bentuk monik dari sebarang polinomial tak-nol pada domain yang diberikan.</p>
<h4>Poin bahasan</h4>
<p>Definisi deg(f) sebagai pangkat tertinggi berkoefisien tak-nol; koefisien pemimpin lc(f) = a_n; suku pemimpin lt(f) = a_n x^n; polinomial monik bila lc(f) = 1; sifat derajat hasil kali di domain integral versus gelanggang dengan pembagi nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = sum_{i=0}^n a_i x^i dengan a_n != 0, didefinisikan deg(f) = n, lc(f) = a_n, dan lt(f) = a_n x^n. Polinomial f disebut monik jika a_n = 1. Normalisasi monik di F[x] adalah monic(f) = lc(f)^(-1) * f(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika R adalah domain integral, berlaku deg(f * g) = deg(f) + deg(g) dan deg(f + g) &lt;= max(deg f, deg g), dengan kesamaan pasti jika deg(f) != deg(g). Bila R bukan domain integral (memiliki pembagi nol), deg(f * g) dapat lebih kecil dari deg(f) + deg(g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: di Z_6[x], misalkan f(x) = 2x + 1 (deg 1) dan g(x) = 3x + 2 (deg 1). Hasil kalinya f(x)g(x) = 6x^2 + 7x + 2 ≡ x + 2 (mod 6) berderajat 1, bukan 2, karena 2 * 3 ≡ 0 (mod 6). Latihan: tentukan bentuk monik dari f(x) = 3x^3 + 2x + 4 di F_5[x]. Kunci: invers 3 mod 5 adalah 2, sehingga monic(f) = x^3 + 4x + 3.</p>
<h4>Batas Cakupan</h4>
<p>Sifat penjumlahan derajat eksak hanya berlaku jika koefisien berasal dari domain integral; pada gelanggang modulo bilangan komposit Z_m, pembagi nol harus diperiksa terlebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01A; dipakai oleh B38-02A (pembagian panjang) dan B38-03A (keunikan GCD). Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 2.</p>
</details>

<details>
<summary><h3>C. Polinomial nol versus polinomial konstanta tak-nol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan konvensi deg(0) = -inf dan menjaga agar kondisi henti algoritma pembagian tidak menimbulkan galat batas derajat.</p>
<h4>Poin bahasan</h4>
<p>Konvensi deg(0) = -tak-hingga (atau simbol khusus tak terdefinisi di bawah 0); perbedaan antara konstanta tak-nol (deg = 0) dan elemen nol; implikasi pada syarat sisa deg(r) &lt; deg(g).</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial konstanta c in R - {0} memiliki derajat 0. Polinomial nol 0 tidak memiliki suku tak-nol sehingga ditetapkan deg(0) = -infinity dengan aturan (-infinity) + n = -infinity dan -infinity &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat sisa pembagian f = q*g + r atas F[x] berbunyi: r = 0 atau deg(r) &lt; deg(g). Dengan konvensi deg(0) = -infinity, kedua cabang kondisi dapat diringkas menjadi satu pertidaksamaan konsisten deg(r) &lt; deg(g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: membagi f(x) = x^2 - 1 dengan g(x) = x - 1 menghasilkan q(x) = x + 1 dan r(x) = 0. Karena deg(0) = -infinity &lt; 1 = deg(g), syarat pembagian terpenuhi. Sebaliknya, jika g(x) = 3 (konstanta tak-nol), deg(g) = 0 sehingga satu-satunya sisa yang memenuhi deg(r) &lt; 0 adalah r = 0. Latihan: uji apakah r = 5 valid sebagai sisa pembagian oleh g(x) = 2 di Q[x]. Kunci: tidak valid karena deg(5) = 0 tidak lebih kecil dari deg(2) = 0.</p>
<h4>Batas Cakupan</h4>
<p>Konvensi deg(0) = -1 kadang dipakai pada implementasi integer tertentu, tetapi berbahaya bila g berderajat 0; konvensi -infinity lebih aman secara aljabar.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01B; dipakai dalam pembuktian terminasi Algoritma Euklides di Bab 3. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 2.4.</p>
</details>

<details>
<summary><h3>D. Domain koefisien gelanggang R versus medan F</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan struktur aljabar gelanggang koefisien (gelanggang komutatif, domain integral, UFD, medan) dan implikasinya pada pembagian serta faktorisasi.</p>
<h4>Poin bahasan</h4>
<p>Hierarki struktur koefisien: gelanggang komutatif -&gt; domain integral -&gt; UFD -&gt; PID -&gt; domain Euklides -&gt; medan; mengapa F[x] adalah domain Euklides sedangkan Z[x] bukan PID.</p>
<h4>Definisi &amp; notasi</h4>
<p>Suatu gelanggang R disebut medan jika setiap elemen tak-nol memiliki invers perkalian. Gelanggang polinomial F[x] atas medan F adalah domain Euklides, sedangkan Z[x] hanya merupakan domain faktorisasi tunggal (UFD) dan bukan domain ideal utama (PID).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Di Z[x], ideal I = (2, x) tidak dapat dibangkitkan oleh satu polinomial tunggal karena gcd(2, x) = 1 tidak berada dalam I. Akibatnya, pembagian dengan sisa eksak f = q*g + r tidak selalu ada di Z[x] bila lc(g) bukan unit (+1 atau -1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: membagi f(x) = x^2 + 1 dengan g(x) = 2x di Z[x] tidak menghasilkan q, r di Z[x] dengan deg(r) &lt; 1, karena koefisien x pada q harus 1/2 yang berada di Q, bukan di Z. Di Q[x], q(x) = (1/2)x dan r(x) = 1. Latihan: periksa apakah f(x) = 2x + 2 dan g(x) = 2x - 2 dapat dibagi di Z[x]. Kunci: ya, karena lc(f) habis dibagi lc(g), menghasilkan q = 1 dan r = 4.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada sifat aljabar yang langsung memengaruhi algoritma pembagian dan GCD; teorema abstrak gelanggang Noetherian dibahas tersendiri di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01B; menjadi dasar pembedaan pembagian di F[x] dan pseudodivision di R[x] pada Bab 2. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 2.</p>
</details>

<details>
<summary><h3>E. Konten, bagian primitif, dan Lema Gauss atas UFD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung konten cont(f) dan bagian primitif pp(f) dari polinomial di UFD serta menerapkan Lema Gauss.</p>
<h4>Poin bahasan</h4>
<p>Definisi konten cont(f) sebagai FPB dari seluruh koefisien f; polinomial primitif (cont(f) = 1); bagian primitif pp(f) = f / cont(f); Lema Gauss tentang hasil kali dua polinomial primitif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan D suatu UFD (seperti Z) dan f(x) = sum_{i=0}^n a_i x^i in D[x] tak-nol. Konten f adalah cont(f) = gcd(a_0, a_1, ..., a_n) (unik hingga faktor unit, dipilih positif di Z). Bagian primitifnya adalah pp(f) = f / cont(f).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lema Gauss menyatakan bahwa jika f, g in D[x] keduanya primitif, maka hasil kalinya f * g juga primitif. Secara umum berlaku cont(f * g) = cont(f) * cont(g) dan pp(f * g) = pp(f) * pp(g) hingga faktor unit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = 6x^3 - 12x^2 + 18x - 24 di Z[x], gcd(6, -12, 18, -24) = 6, sehingga cont(f) = 6 dan pp(f) = x^3 - 2x^2 + 3x - 4. Untuk g(x) = 4x + 6, cont(g) = 2 dan pp(g) = 2x + 3. Hasil kali pp(f)*pp(g) = 2x^4 - x^3 + x - 12 memiliki gcd(2, -1, 1, -12) = 1 (primitif). Latihan: hitung cont dan pp dari h(x) = 15x^2 - 25x + 10. Kunci: cont(h) = 5, pp(h) = 3x^2 - 5x + 2.</p>
<h4>Batas Cakupan</h4>
<p>Konten dan bagian primitif memerlukan kemampuan menghitung GCD di domain koefisien D; untuk medan F, konten selalu dianggap 1 atau sebarang skalar unit tak-nol.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01D; dipakai langsung pada pseudodivision (Bab 2), PRS primitif (Bab 4), dan pemetaan faktorisasi Q[x] ke Z[x] (Bab 8). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 6.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Pembagian Euklides dan Aritmetika Polinomial Cepat</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mekanisme pembagian eksak di F[x], pembagian semu di R[x], serta teknik percepatan aritmetika melalui skema Horner, perkalian Karatsuba, FFT/NTT, dan iterasi Newton.</p>
<details>
<summary><h3>A. Algoritma pembagian panjang di F[x]</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan algoritma pembagian panjang atas F[x] serta membuktikan ketunggalan pasangan hasil bagi q dan sisa r.</p>
<h4>Poin bahasan</h4>
<p>Invarian loop pembagian panjang; eliminasi suku pemimpin langkah demi langkah; pembuktian eksistensi dan ketunggalan (q, r); kompleksitas O((deg f - deg g + 1) * deg g).</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan f, g in F[x] dengan g != 0. Terdapat secara unik q, r in F[x] sedemikian sehingga f = q*g + r dengan r = 0 atau deg(r) &lt; deg(g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi q = 0, r = f. Selama r != 0 dan deg(r) &gt;= deg(g): hitung t = (lc(r) / lc(g)) * x^(deg(r) - deg(g)), perbarui q = q + t, r = r - t * g. Setiap iterasi menurunkan deg(r) minimal satu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x]: bagi f(x) = x^3 - 2x + 1 dengan g(x) = x^2 - 1. Langkah 1: t = x, r = (x^3 - 2x + 1) - x(x^2 - 1) = -x + 1. Karena deg(-x + 1) = 1 &lt; 2 = deg(g), loop berhenti dengan q(x) = x dan r(x) = 1 - x. Latihan: bagi f(x) = 2x^3 + 3x^2 + 1 dengan g(x) = 2x + 1 di F_5[x]. Kunci: q(x) = x^2 + x + 2 dan r(x) = 4, sebab (2x+1)(x^2+x+2) + 4 = 2x^3 + 3x^2 + 5x + 6 ≡ 2x^3 + 3x^2 + 1 (mod 5).</p>
<h4>Batas Cakupan</h4>
<p>Algoritma ini menuntut lc(g) memiliki invers di F; pada gelanggang koefisien tanpa invers umum, gunakan pseudodivision (B38-02B).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01B, B38-01C; dipakai di Bab 3 (Algoritma Euklides). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan pembagian saat deg(r) &lt;= deg(g) alih-alih deg(r) &lt; deg(g), sehingga menyisakan suku berderajat sama dengan pembagi.</p>
</details>

<details>
<summary><h3>B. Pembagian semu atau pseudodivision di R[x]</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan pseudodivision di Z[x] atau R[x] untuk memperoleh pseudo-quotient dan pseudo-remainder tanpa keluar dari gelanggang R.</p>
<h4>Poin bahasan</h4>
<p>Faktor pengali lc(g)^(deg(f) - deg(g) + 1); definisi pquo(f, g) dan prem(f, g); menjaga aritmetika tetap dalam bilangan bulat atau UFD.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f, g in R[x] dengan g != 0, deg(f) = m &gt;= deg(g) = n, pseudodivision mencari q, r in R[x] dengan deg(r) &lt; deg(g) sedemikian sehingga lc(g)^(m - n + 1) * f = q * g + r.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada setiap langkah penghapusan suku pemimpin r, alih-alih membagi dengan lc(g), seluruh r dan q dikalikan dengan lc(g): q = lc(g)*q + lc(r)*x^(deg(r)-n) dan r = lc(g)*r - lc(r)*x^(deg(r)-n)*g. Bila langkah berhenti lebih awal karena pembatalan banyak suku, pangkat lc(g) dapat disesuaikan menjadi tepat jumlah iterasi atau tetap m - n + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Z[x]: bagi f(x) = x^2 + 1 dengan g(x) = 2x + 1 (m=2, n=1, pengali 2^(2-1+1) = 4). Langkah 1: r = 2(x^2+1) - x(2x+1) = -x + 2, q = x. Langkah 2: r = 2(-x+2) - (-1)(2x+1) = 5, q = 2x - 1. Cek: 4(x^2 + 1) = (2x - 1)(2x + 1) + 5 = 4x^2 + 4. Latihan: hitung prem(3x^2 + x + 2, 2x - 1) di Z[x]. Kunci: 4*(3x^2+x+2) = (6x+5)(2x-1) + 13, sehingga prem = 13.</p>
<h4>Batas Cakupan</h4>
<p>Pseudodivision dapat menyebabkan koefisien tumbuh sangat cepat; oleh karena itu dalam komputasi GCD di Z[x] harus dikombinasikan dengan ekstraksi konten (Bab 4).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01D, B38-02A; dipakai dalam PRS primitif dan subresultan di Bab 4. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 7.</p>
</details>

<details>
<summary><h3>C. Evaluasi Horner dan evaluasi multipoint</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi polinomial pada satu titik dalam O(n) operasi serta memahami prinsip evaluasi multipoint berbasis pohon sisa.</p>
<h4>Poin bahasan</h4>
<p>Bentuk bersarang Horner; pengurangan jumlah perkalian menjadi tepat n; keterkaitan evaluasi f(alpha) dengan sisa pembagian f(x) mod (x - alpha); pohon subhasil kali (subproduct tree) untuk multipoint evaluation.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = sum_{i=0}^n a_i x^i, skema Horner menuliskannya sebagai f(x) = a_0 + x(a_1 + x(a_2 + ... + x*a_n)...). Evaluasi pada x = c memakai rekurensi b_n = a_n, b_i = a_i + c * b_{i+1} untuk i = n-1 turun ke 0, dengan hasil f(c) = b_0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Metode Horner menggunakan tepat n perkalian dan n penjumlahan. Untuk mengevaluasi f berderajat n-1 di n titik berbeda u_0, ..., u_{n-1}, pohon biner pembagi M_{i,j} = prod_{k=i}^{j-1} (x - u_k) membagi masalah dengan modulo berulang sehingga kompleksitas turun dari O(n^2) ke O(M(n) log n) bila memakai perkalian cepat M(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: evaluasi f(x) = 2x^3 - 6x^2 + 2x - 1 pada x = 3 dengan Horner. b_3 = 2; b_2 = -6 + 3(2) = 0; b_1 = 2 + 3(0) = 2; b_0 = -1 + 3(2) = 5. Selain f(3) = 5, nilai b_3, b_2, b_1 memberi hasil bagi q(x) = 2x^2 + 0x + 2 saat f(x) dibagi (x - 3). Latihan: hitung f(2) untuk f(x) = 3x^3 - x^2 + 4x - 5 dengan Horner. Kunci: b_3=3, b_2=5, b_1=14, f(2)=23.</p>
<h4>Batas Cakupan</h4>
<p>Implementasi paralel atau pipelined tidak selalu cocok dengan Horner karena sifatnya yang berantai sekuensial; untuk evaluasi titik tunggal paralel digunakan metode Estrin.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01A, B38-02A; dipakai dalam algoritma interpolasi cepat dan GCD modular. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 10.1.</p>
</details>

<details>
<summary><h3>D. Perkalian Karatsuba untuk polinomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma bagi-dan-kuasai Karatsuba pada polinomial dan menganalisis kompleksitas waktunya.</p>
<h4>Poin bahasan</h4>
<p>Pemecahan polinomial f = f_0 + f_1 x^k dan g = g_0 + g_1 x^k; reduksi 4 perkalian menjadi 3 melalui identitas silang; kompleksitas O(n^(log_2 3)) sekitar O(n^1.585).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f, g berderajat kurang dari 2k, tuliskan f(x) = f_0(x) + f_1(x)*x^k dan g(x) = g_0(x) + g_1(x)*x^k. Hasil kali f*g = P_0 + (P_2 - P_0 - P_1)*x^k + P_1*x^(2k), di mana P_0 = f_0*g_0, P_1 = f_1*g_1, dan P_2 = (f_0 + f_1)*(g_0 + g_1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rekurensi T(n) = 3*T(n/2) + c*n menghasilkan T(n) = O(n^(log_2 3)) ~ O(n^1.585). Dalam praktik CAS, Karatsuba beralih ke perkalian klasik di bawah ambang batas tertentu (misalnya derajat 16-32) untuk menghindari overhead rekursi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kalikan f(x) = 2x^3 + x^2 + 3x + 4 dan g(x) = x^3 + 2x^2 + x + 1 dengan k = 2. f_0 = 3x+4, f_1 = 2x+1; g_0 = x+1, g_1 = x+2. P_0 = (3x+4)(x+1) = 3x^2+7x+4; P_1 = (2x+1)(x+2) = 2x^2+5x+2; P_2 = (5x+5)(2x+3) = 10x^2+25x+15. Suku tengah P_2 - P_0 - P_1 = 5x^2+13x+9. Jadi f*g = 2x^6 + 5x^5 + 7x^4 + 13x^3 + 12x^2 + 7x + 4. Latihan: hitung suku tengah P_2 - P_0 - P_1 untuk f = x+2, g = 3x+1 dengan k=1. Kunci: f_0=2, f_1=1, g_0=1, g_1=3; P_0=2, P_1=3, P_2=3*4=12, tengah = 12-2-3 = 7, hasil 3x^2 + 7x + 2.</p>
<h4>Batas Cakupan</h4>
<p>Karatsuba memerlukan operasi pengurangan koefisien; oleh karena itu koefisien harus berada di gelanggang (bukan semiring tanpa invers aditif).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01A; dasar perkalian subkuadratik sebelum FFT/NTT (B38-02E). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 8.1.</p>
</details>

<details>
<summary><h3>E. Transformasi Fourier Diskret dan NTT di F_p</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip evaluasi-perkalian titik demi titik-interpolasi melalui DFT/NTT eksak tanpa galat pembulatan bilangan kompleks.</p>
<h4>Poin bahasan</h4>
<p>Akar kesatuan primitif ke-N (omega^N = 1 mod p); syarat p = k*N + 1 dengan N = 2^m; algoritma Cooley-Tukey FFT kupu-kupu; transformasi balik menggunakan omega^(-1) dan N^(-1) mod p.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan N = 2^m lebih besar dari deg(f) + deg(g) dan omega in F_p adalah akar kesatuan primitif ke-N (omega^N ≡ 1 mod p dan omega^(N/2) ≡ -1 mod p). DFT memetakan vektor koefisien a ke nilai evaluasi A_j = sum_{i=0}^{N-1} a_i omega^(i*j) mod p.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkalian f*g dilakukan dalam 3 langkah: (1) hitung DFT(f) dan DFT(g) dalam O(N log N); (2) kalikan titik demi titik C_j = A_j * B_j mod p dalam O(N); (3) hitung invers DFT dengan rumus c_i = N^(-1) * sum_{j=0}^{N-1} C_j omega^(-i*j) mod p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: di F_5 (p = 5 = 1*4 + 1), N = 4 memiliki akar primitif omega = 2 (karena 2^1=2, 2^2=4≡-1, 2^4=16≡1 mod 5). Untuk f(x) = 1 + 2x dan g(x) = 3 + x, vektor panjang 4 adalah [1,2,0,0] dan [3,1,0,0]. Evaluasi pada (1, 2, 4, 3): DFT(f) = [3, 0, 4, 2] mod 5, DFT(g) = [4, 0, 2, 1] mod 5. Hasil kali titik demi titik: [2, 0, 3, 2]. Invers DFT dengan N^(-1) = 4^(-1) ≡ 4 mod 5 dan omega^(-1) = 3 menghasilkan [3, 2, 2, 0] mod 5, yakni 3 + 2x + 2x^2 ≡ (1+2x)(3+x) mod 5. Latihan: tentukan akar primitif ke-4 di F_13. Kunci: 5 (karena 5^2=25≡-1 mod 13, atau 8).</p>
<h4>Batas Cakupan</h4>
<p>NTT mensyaratkan N membagi p - 1; bila p tidak memiliki bentuk tersebut, diperlukan ekstensi atau trik beberapa prima (multi-modular NTT) dengan CRT.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-02D; dipakai untuk pembagian cepat berbasis Newton (B38-02F) dan faktorisasi derajat tinggi. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 8.2.</p>
</details>

<details>
<summary><h3>F. Iterasi Newton untuk invers deret pangkat dan pembagian cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan dan menjalankan iterasi Newton kuadratik untuk menghitung invers deret pangkat terpotong g^(-1) mod x^k.</p>
<h4>Poin bahasan</h4>
<p>Polinomial kebalikan rev_k(f) = x^k * f(1/x); rumus iterasi Newton h_{i+1} = h_i * (2 - f * h_i) mod x^(2^i); pengaitan hasil bagi q = rev(rev_n(f) * rev_m(g)^(-1) mod x^(n-m+1)).</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan f in F[[x]] dengan f(0) = 1 (atau f(0) != 0 dengan h_0 = f(0)^(-1)). Invers deret pangkat f^(-1) mod x^k memenuhi f * h ≡ 1 (mod x^k). Jika f * h_i ≡ 1 (mod x^r), maka h_{i+1} = 2*h_i - f*h_i^2 memenuhi f * h_{i+1} ≡ 1 (mod x^(2r)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti penggandaan presisi: f * h_i - 1 = u * x^r. Kuadratkan: (f*h_i - 1)^2 = f^2*h_i^2 - 2*f*h_i + 1 = 1 - f*(2*h_i - f*h_i^2) = u^2 * x^(2r) ≡ 0 (mod x^(2r)). Dengan perkalian cepat M(n), pembagian polinomial berjalan dalam O(M(n)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: cari invers f(x) = 1 - x - x^2 mod x^4. Langkah 0: h_0 = 1 (mod x^1). Langkah 1 (mod x^2): h_1 = 1*(2 - (1-x-x^2)*1) mod x^2 = 1 + x. Langkah 2 (mod x^4): f*h_1 = (1-x-x^2)(1+x) = 1 - 2x^2 - x^3. Maka h_2 = (1+x)*(2 - (1 - 2x^2 - x^3)) mod x^4 = (1+x)(1 + 2x^2 + x^3) mod x^4 = 1 + x + 2x^2 + 3x^3. Koefisien Fibonacci muncul tepat. Latihan: hitung invers 1 + 2x mod x^4 di Q[[x]]. Kunci: 1 - 2x + 4x^2 - 8x^3.</p>
<h4>Batas Cakupan</h4>
<p>Iterasi Newton menuntut suku konstan f(0) invertible di domain koefisien; untuk pembagian polinomial f/g, polinomial dibalik terlebih dahulu agar lc(g) menjadi suku konstan.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-02A, B38-02E; analog langsung dengan pengangkatan Hensel kuadratik di Bab 8. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 9.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Algoritma Euklides dan Identitas Bezout</h2></summary>
<p><strong>Catatan:</strong> Menetapkan fondasi komputasi pembagi persekutuan terbesar (GCD), keunikan hingga faktor unit, algoritma Euklides diperluas, analisis biaya, serta penerapannya pada invers modular dan dekomposisi pecahan parsial.</p>
<details>
<summary><h3>A. Pembagi persekutuan terbesar dan keunikan hingga faktor unit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan gcd(f, g) secara aljabar dan menormalisasi hasilnya menjadi polinomial monik tunggal.</p>
<h4>Poin bahasan</h4>
<p>Definisi pembagi persekutuan dan sifat maksimalitas terhadap keterbagian; kelas asosiasi dengan faktor unit c in F*; konvensi monik untuk ketunggalan kanonik; kasus khusus gcd(f, 0) dan gcd(0, 0).</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial d in F[x] adalah pembagi persekutuan terbesar dari f, g in F[x] jika (1) d | f dan d | g, serta (2) untuk setiap e yang memenuhi e | f dan e | g berlaku e | d. Di F[x], dua GCD berbeda hanya oleh kelipatan skalar tak-nol (unit di F); dengan mensyaratkan d monik (kecuali d = 0), gcd(f, g) menjadi unik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kasus batas: gcd(0, 0) = 0; untuk f != 0, gcd(f, 0) = monic(f). Sifat asosiatif: gcd(f, g, h) = gcd(gcd(f, g), h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x]: f(x) = 2x^2 - 2 = 2(x-1)(x+1) dan g(x) = 3x^2 - 3x = 3x(x-1). Pembagi persekutuan meliputi (x-1), 5(x-1), -(x-1), dan sebagainya. Bentuk monik tunggalnya adalah gcd(f, g) = x - 1. Latihan: tentukan gcd(2x + 4, 0) di F_5[x]. Kunci: x + 2 (karena invers 2 mod 5 adalah 3, dan 3*(2x+4) = 6x+12 ≡ x+2 mod 5).</p>
<h4>Batas Cakupan</h4>
<p>Pada domain UFD seperti Z[x], unit hanyalah +1 dan -1, sehingga ketunggalan GCD ditetapkan dengan memaksa koefisien pemimpin positif (bukan monik, sebab pembagian koefisien oleh lc tidak selalu berada di Z).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01B, B38-01D; dipakai langsung oleh B38-03B. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 3.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengembalikan sisa tak-nol terakhir dari Algoritma Euklides tanpa menormalisasi koefisien pemimpinnya menjadi 1 di F[x], sehingga hasil gcd(f, g) berubah-ubah tergantung kelipatan.</p>
</details>

<details>
<summary><h3>B. Algoritma Euklides klasik untuk F[x]</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan Algoritma Euklides pada pasangan polinomial di F[x] dan membuktikan invariansi himpunan pembagi persekutuan.</p>
<h4>Poin bahasan</h4>
<p>Barisan sisa r_0 = f, r_1 = g, r_{i+1} = r_{i-1} mod r_i; bukti invarian gcd(r_{i-1}, r_i) = gcd(r_i, r_{i+1}); terminasi dijamin oleh penurunan derajat tegas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Barisan sisa polinomial didefinisikan secara rekursif: r_0 = f, r_1 = g, dan selama r_i != 0, r_{i+1} = r_{i-1} rem r_i. Jika r_{k+1} = 0, maka r_k adalah pembagi persekutuan terbesar sebelum normalisasi monik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti kebenaran: dari r_{i-1} = q_i * r_i + r_{i+1}, setiap pembagi persekutuan r_{i-1} dan r_i juga membagi r_{i+1}; sebaliknya setiap pembagi persekutuan r_i dan r_{i+1} membagi r_{i-1}. Terminasi pasti tercapai karena deg(r_1) &gt; deg(r_2) &gt; ... &gt;= 0 merupakan barisan bilangan bulat non-negatif menurun tegas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_2[x]: f(x) = x^4 + x^3 + 1 dan g(x) = x^3 + x + 1. Pembagian 1: x^4+x^3+1 = (x+1)(x^3+x+1) + x^2. Pembagian 2: x^3+x+1 = x(x^2) + (x+1). Pembagian 3: x^2 = (x+1)(x+1) + 1. Pembagian 4: x+1 = (x+1)(1) + 0. Sisa tak-nol terakhir adalah 1, sehingga f dan g koprima. Latihan: hitung gcd(x^3 - 1, x^2 - 1) di Q[x]. Kunci: r_2 = x - 1, r_3 = 0, jadi gcd = x - 1.</p>
<h4>Batas Cakupan</h4>
<p>Algoritma ini hanya dijamin efisien dalam jumlah operasi medan; pada Q[x], ukuran penyebut dan pembilang pecahan rasional dapat membengkak di tengah iterasi (ditangani di Bab 4).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-02A, B38-03A; diperluas menjadi Euklides Diperluas di B38-03C. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 3.1.</p>
</details>

<details>
<summary><h3>C. Algoritma Euklides Diperluas dan sertifikat Bezout</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung polinomial kofaktor Bezout s dan t sehingga s*f + t*g = gcd(f, g) serta memverifikasi identitasnya.</p>
<h4>Poin bahasan</h4>
<p>Rekurensi s_i dan t_i sejajar dengan r_i; kondisi awal (s_0, t_0) = (1, 0) dan (s_1, t_1) = (0, 1); normalisasi akhir dengan lc(r_k)^(-1); batas derajat kofaktor Bezout.</p>
<h4>Definisi &amp; notasi</h4>
<p>Identitas Bezout untuk f, g in F[x] menyatakan bahwa jika d = gcd(f, g), maka terdapat polinomial s, t in F[x] sedemikian sehingga s*f + t*g = d. Bila d != 0 dan deg(f), deg(g) &gt; 0, terdapat pasangan unik (s, t) yang memenuhi deg(s) &lt; deg(g) - deg(d) dan deg(t) &lt; deg(f) - deg(d).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rekurensi: pada langkah ke-i di mana r_{i+1} = r_{i-1} - q_i * r_i, perbarui s_{i+1} = s_{i-1} - q_i * s_i dan t_{i+1} = t_{i-1} - q_i * t_i. Invarian s_i*f + t_i*g = r_i selalu terjaga pada setiap i. Di akhir, bagi r_k, s_k, t_k dengan lc(r_k).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x]: f(x) = x^2 - 1, g(x) = x - 2. Langkah 1: x^2 - 1 = (x + 2)(x - 2) + 3. Di sini q_1 = x + 2, r_2 = 3. Maka s_2 = 1 - (x+2)(0) = 1 dan t_2 = 0 - (x+2)(1) = -x - 2. Normalisasi dengan 1/3 memberi d = 1, s = 1/3, t = (-x - 2)/3. Cek: (1/3)(x^2 - 1) + ((-x-2)/3)(x - 2) = (x^2 - 1 - (x^2 - 4))/3 = 3/3 = 1. Latihan: cari (s, t) di Q[x] untuk f = x^2 + 1 dan g = x + 1. Kunci: d = 1, s = 1/2, t = (1 - x)/2.</p>
<h4>Batas Cakupan</h4>
<p>Bila hanya salah satu kofaktor (misalnya s saja untuk invers modulo g) yang diperlukan, pelacakan t_i dapat dihilangkan untuk menghemat memori dan operasi.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03B; dipakai pada invers modular (B38-03E) dan pengangkatan Hensel (Bab 8). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 3.2.</p>
</details>

<details>
<summary><h3>D. Analisis kompleksitas Algoritma Euklides untuk F[x]</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung batas atas jumlah operasi aritmetika di F pada Algoritma Euklides klasik dan menjelaskan prinsip percepatan Half-GCD.</p>
<h4>Poin bahasan</h4>
<p>Jumlah langkah terburuk terkait derajat; biaya total penjumlahan kuadratik O(n * m); kasus terburuk pada polinomial mirip Fibonacci atau selisih derajat selalu 1; gambaran singkat Half-GCD O(M(n) log n).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika deg(f) = n &gt;= m = deg(g) &gt;= 0, pembagian pada langkah ke-i membutuhkan O((deg r_{i-1} - deg r_i + 1) * deg r_i) operasi medan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena setiap hasil bagi q_i berderajat deg(r_{i-1}) - deg(r_i), penjumlahan teleskopik dari jumlah operasi seluruh langkah menghasilkan batas atas O((n - m + 1)*m + m^2) = O(n * m) operasi di F. Dengan pendekatan bagi-dan-kuasai berbasis matriks 2x2 (algoritma Half-GCD dari Knuth-Schönhage), kompleksitas turun menjadi O(M(n) log n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila n = m = 1000 di F_p[x], algoritma klasik memerlukan sekitar beberapa juta operasi F_p. Dalam kasus acak atas medan berhingga besar, hampir semua hasil bagi q_i berderajat 1, sehingga jumlah iterasi mendekati m. Latihan: hitung jumlah pembagian panjang untuk f = x^4 + x^3 + 1 dan g = x^3 + x + 1 di F_2[x]. Kunci: 4 pembagian dengan derajat hasil bagi masing-masing 1 (hasil bagi berturut-turut x+1, x, x+1, dan x+1).</p>
<h4>Batas Cakupan</h4>
<p>Analisis O(n * m) hanya menghitung operasi di F; bila F = Q, kompleksitas bit harus memperhitungkan pertumbuhan ukuran pembilang dan penyebut koefisien.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03B, B38-02E; motivasi penggunaan algoritma modular di Bab 4. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 3.3 &amp; 11.</p>
</details>

<details>
<summary><h3>E. Invers modular dan dekomposisi pecahan parsial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung invers polinomial modulo m(x) serta menguraikan fungsi rasional f(x)/(g_1(x)*g_2(x)) menjadi komponen pecahan parsial.</p>
<h4>Poin bahasan</h4>
<p>Syarat eksistensi invers f^(-1) mod m yaitu gcd(f, m) = 1; konstruksi medan perluasan F_p[x]/(m(x)); dekomposisi pecahan parsial dengan identitas Bezout untuk penyebut koprima.</p>
<h4>Definisi &amp; notasi</h4>
<p>Di gelanggang kuosien F[x]/(m(x)), polinomial f(x) memiliki invers perkalian jika dan hanya jika gcd(f, m) = 1. Jika s*f + t*m = 1, maka f^(-1) ≡ s (mod m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dekomposisi pecahan parsial f/(g_1 * g_2) dengan deg(f) &lt; deg(g_1 * g_2) dan gcd(g_1, g_2) = 1: temukan s, t sehingga s*g_1 + t*g_2 = 1. Kalikan dengan f: f = (f*s)*g_1 + (f*t)*g_2, lalu reduksi pembilang modulo g_2 dan g_1: f/(g_1*g_2) = a_1/g_1 + a_2/g_2 dengan a_1 = (f*t) rem g_1 dan a_2 = (f*s) rem g_2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q(x): uraikan (3x + 5) / ((x - 1)(x + 2)). Ambil g_1 = x - 1, g_2 = x + 2. (-1/3)(x - 1) + (1/3)(x + 2) = 1, jadi s = -1/3, t = 1/3. Maka a_1 = ((3x+5)/3) rem (x-1) = 8/3, dan a_2 = (-(3x+5)/3) rem (x+2) = 1/3. Hasil: (8/3)/(x-1) + (1/3)/(x+2). Latihan: cari invers x + 1 modulo x^2 + x + 1 di F_2[x]. Kunci: x (karena x(x+1) = x^2 + x ≡ 1 mod (x^2+x+1) di F_2).</p>
<h4>Batas Cakupan</h4>
<p>Bila penyebut memiliki faktor berpangkat g^k, dekomposisi penuh memerlukan pembagian bertingkat dengan g untuk memecah pembilang atas basis pangkat g.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03C; digunakan langsung di Bab 8 (pengangkatan Hensel) dan Bab 10 (medan perluasan aljabar). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 4.2 &amp; 5.11.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Algoritma GCD Modular, Resultan, dan Subresultan</h2></summary>
<p><strong>Catatan:</strong> Mengatasi masalah ledakan koefisien dalam komputasi GCD polinomial atas Z[x] melalui PRS primitif, teori resultan dan subresultan, reduksi modular modulo bilangan prima, serta rekonstruksi Teorema Sisa Cina.</p>
<details>
<summary><h3>A. Fenomena ledakan koefisien dalam Z[x] dan Q[x]</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi penyebab intermediate expression swell pada Algoritma Euklides di Q[x] dan Z[x] serta mengukur pertumbuhannya.</p>
<h4>Poin bahasan</h4>
<p>Pertumbuhan jumlah digit pada Euklides klasik di Q[x]; pertumbuhan eksponensial koefisien pada pseudodivision berulang di Z[x]; paradoks masukan kecil dengan hasil kecil tetapi langkah tengah raksasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ledakan ekspresi antara (intermediate expression swell) terjadi ketika ukuran representasi (jumlah bit atau digit) dari sisa antara r_i jauh melampaui ukuran masukan f, g maupun keluaran gcd(f, g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pseudo-remainder PRS Euklides naif di Z[x], setiap langkah mengalikan sisa dengan lc(r_i)^(deg r_{i-1} - deg r_i + 1). Jika derajat turun 1 tiap langkah dengan pangkat pengali 2, panjang digit koefisien kira-kira berlipat ganda setiap langkah sehingga tumbuh eksponensial O(2^n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh klasik Knuth: f(x) = x^8 + x^6 - 3x^4 - 3x^3 + 8x^2 + 2x - 5 dan g(x) = 3x^6 + 5x^4 - 4x^2 - 9x + 21 memiliki koefisien maksimal 21 dan gcd(f, g) = 1. Namun bila dijalankan dengan PRS Euklides tanpa ekstraksi konten, sisa r_6 memiliki koefisien mencapai lebih dari 12 digit (ratusan miliar). Latihan: amati langkah awal pseudodivision dari f = 2x^3 + 3x + 1 dan g = 3x^2 + 2x + 5 di Z[x]. Kunci: pengali awal 3^2 = 9 langsung membesarkan koefisien menjadi puluhan.</p>
<h4>Batas Cakupan</h4>
<p>Fenomena ini bukan sekadar masalah efisiensi memori, melainkan dapat membuat komputasi polinomial berderajat 30 di Z[x] tidak selesai secara praktis dengan algoritma naif.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-02B, B38-03B; memotivasi seluruh metode pada B38-04B hingga B38-04G. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 6.12.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka tipe data arbitrary-precision integer (BigInt) sudah cukup menyelesaikan masalah GCD di Z[x], padahal BigInt hanya mencegah overflow sementara waktu eksekusinya tetap meledak.</p>
</details>

<details>
<summary><h3>B. Deret sisa polinomial atau PRS primitif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung GCD di Z[x] menggunakan Primitive Polynomial Remainder Sequence (PRS primitif) secara eksak.</p>
<h4>Poin bahasan</h4>
<p>Definisi PRS primitif: r_{i+1} = pp(prem(r_{i-1}, r_i)); keuntungan penekanan koefisien dibanding PRS naif; biaya komputasi GCD integer di setiap langkah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan f, g in Z[x] primitif. Barisan sisa polinomial primitif (primitive PRS) didefinisikan oleh r_0 = f, r_1 = g, dan r_{i+1} = pp(prem(r_{i-1}, r_i)) selama r_i != 0. Ketika r_{k+1} = 0, maka gcd(f, g) = cont_factor * pp(r_k).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada setiap iterasi, pembagian oleh cont(prem(r_{i-1}, r_i)) menjamin setiap suku sisa berikutnya tetap primitif sehingga faktor skalar raksasa hasil perkalian lc tidak terakumulasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh pada pasangan Knuth (B38-04A) f = x^8 + x^6 - 3x^4 - 3x^3 + 8x^2 + 2x - 5 dan g = 3x^6 + 5x^4 - 4x^2 - 9x + 21: langkah 1 menghasilkan prem = -15x^4 + 3x^2 - 9, yang kontennya adalah 3 sehingga pp = -5x^4 + x^2 - 3. Langkah-langkah berikutnya tetap berkoefisien kecil (r_3 = 13x^2 - 25x + 49, r_4 = -4663x + 6150, hingga konstanta koprima). Latihan: jalankan 1 langkah PRS primitif untuk f = x^3 + 2x + 1 dan g = 2x^2 + 4x + 2. Kunci: 4(x^3+2x+1) = (2x-4)(2x^2+4x+2) + 20x+12, lalu pp(20x+12) = 5x+3.</p>
<h4>Batas Cakupan</h4>
<p>Kelemahan PRS primitif adalah diperlukannya penghitungan GCD integer berulang kali pada setiap koefisien di setiap langkah reduksi.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01E, B38-04A; disempurnakan oleh PRS subresultan (B38-04E). Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 7.2.</p>
</details>

<details>
<summary><h3>C. Matriks Sylvester dan definisi resultan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun matriks Sylvester berukuran (m + n) x (m + n) dan menghitung resultan dua polinomial.</p>
<h4>Poin bahasan</h4>
<p>Struktur blok koefisien f (n baris) dan g (m baris) pada matriks Sylvester Syl(f, g); definisi res(f, g) = det(Syl(f, g)); simetri res(f, g) = (-1)^(m*n) res(g, f).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = sum_{i=0}^m a_i x^i (deg f = m &gt;= 1) dan g(x) = sum_{j=0}^n b_j x^j (deg g = n &gt;= 1) di R[x], matriks Sylvester Syl(f, g) berukuran (m+n) x (m+n) terdiri atas n baris pertama berisi koefisien f yang digeser (a_m, a_{m-1}, ..., a_0, 0, ...) dan m baris berikutnya berisi koefisien g yang digeser (b_n, ..., b_0, 0, ...). Resultan didefinisikan sebagai res(f, g) = det(Syl(f, g)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kasus batas: jika m = 0 atau n = 0 (salah satu konstanta tak-nol), res(a_0, g) = a_0^n dan res(f, b_0) = b_0^m; jika keduanya konstanta, res = 1; jika salah satunya 0, res = 0. Ekspresi resultan dalam akar-akarnya (di medan tutup aljabar): res(f, g) = a_m^n * b_n^m * prod_{i,j} (alpha_i - beta_j).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x^2 - 1 (m=2: [1, 0, -1]) dan g(x) = x - 1 (n=1: [1, -1]). Matriks Sylvester 3x3 adalah baris 1: [1, 0, -1], baris 2: [1, -1, 0], baris 3: [0, 1, -1]. Determinannya = 1(1 - 0) - 0 + (-1)(1 - 0) = 0, menandakan adanya faktor persekutuan (x - 1). Latihan: hitung res(x^2 + 1, x - 2) di Z. Kunci: matriks [[1,0,1],[1,-2,0],[0,1,-2]] memiliki determinan 1*(4-0) + 1*(1-0) = 5.</p>
<h4>Batas Cakupan</h4>
<p>Menghitung determinan Sylvester secara naif berbiaya O((m+n)^3); dalam praktik, resultan dihitung jauh lebih cepat menggunakan PRS subresultan atau evaluasi modular.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01B; dipakai pada uji faktor persekutuan (B38-04D) dan eliminasi multivariat (Bab 19). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 6.3.</p>
</details>

<details>
<summary><h3>D. Resultan sebagai kriteria faktor persekutuan tak-konstan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan resultan untuk menguji apakah dua polinomial memiliki faktor persekutuan tak-konstan atau akar bersama, serta mengeliminasi peubah.</p>
<h4>Poin bahasan</h4>
<p>Teorema res(f, g) = 0 jika dan hanya jika deg(gcd(f, g)) &gt;= 1 di F[x]; hubungan dengan kombinasi Bezout u*f + v*g = res(f, g); aplikasi eliminasi satu peubah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Di F[x] (untuk medan F) dengan deg(f) = m &gt;= 1 dan deg(g) = n &gt;= 1, berlaku res(f, g) = 0 jika dan hanya jika f dan g memiliki faktor persekutuan berderajat minimal 1 di F[x] (ekuivalen dengan memiliki akar bersama di penutup aljabar F).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti ringkas: f dan g memiliki faktor tak-konstan bersama jika dan hanya jika terdapat polinomial tak-nol u, v dengan deg(u) &lt; n dan deg(v) &lt; m sedemikian sehingga u*f + v*g = 0. Persamaan koefisien sistem homogen ini menyatakan vektor koefisien (u, v) berada di ruang nol kanan dari Syl(f, g)^T, yang terjadi jika dan hanya jika det(Syl(f, g)) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh eliminasi: tentukan syarat nilai parameter k agar f(x) = x^2 + k*x + 1 dan g(x) = x^2 - x - 2 memiliki akar bersama. Akar g adalah 2 dan -1. f(2) = 5 + 2k, f(-1) = 2 - k. Karena res(f, g) = 1^2 * 1^2 * f(2)*f(-1) = (5 + 2k)(2 - k) = -2k^2 - k + 10, akar bersama terjadi saat k = -5/2 atau k = 2. Latihan: uji dengan resultan apakah f(x) = x^2 - 4 dan g(x) = x^2 + 4x + 4 memiliki akar bersama. Kunci: res(f, g) = f(-2) = (-2)^2 - 4 = 0, ya memiliki faktor bersama (x + 2).</p>
<h4>Batas Cakupan</h4>
<p>Jika kedua polinomial kehilangan suku tertingginya saat disubstitusi parameter (deg(f) atau deg(g) turun), resultan dengan derajat nominal bisa bernilai nol meskipun secara aljabar akarnya menuju tak-hingga.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-04C; digunakan pada diskriminan (Bab 5) dan teori eliminasi (Bab 19). Rujukan: Cox, Little &amp; O'Shea (2015), Bab 3.6.</p>
</details>

<details>
<summary><h3>E. Teorema subresultan dan PRS subresultan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mekanisme faktor pembagi eksak pada PRS subresultan sehingga koefisien sisa tetap berada di Z[x] dengan pertumbuhan polinomial.</p>
<h4>Poin bahasan</h4>
<p>Determinan submatriks Sylvester (subresultan); faktor pembagi Collins-Brown-Traub beta_i dan psi_i; bukti bahwa pembagian eksak oleh beta_i selalu habis di Z[x]; perbandingan efisiensi dengan PRS primitif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subresultan ke-j dari f dan g adalah polinomial yang koefisiennya berupa determinan submatriks tertentu dari Syl(f, g) setelah menghapus j baris dan kolom terakhir secara sistematis. PRS subresultan menghasilkan barisan r_i yang berasosiasi persis dengan polinomial subresultan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada algoritma PRS subresultan (dengan delta_i = deg(r_{i-1}) - deg(r_i) &gt;= 0, g_i = lc(r_i)): inisialisasi beta_1 = (-1)^(delta_0 + 1), psi_1 = -1. Di setiap langkah: r_{i+1} = prem(r_{i-1}, r_i) / beta_i, lalu perbarui psi_{i+1} = (-g_i)^(delta_{i-1}) * psi_i^(1 - delta_{i-1}) dan beta_{i+1} = -g_i * psi_{i+1}^(delta_i). Pembagian oleh beta_i dijamin habis tanpa sisa di domain integral R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila deg(r_{i-1}) - deg(r_i) = 1 di setiap langkah (kasus normal), delta_i = 1, maka psi_{i+1} = -lc(r_i) dan beta_{i+1} = lc(r_i)^2, persis membagi habis faktor ekstra dari langkah sebelumnya tanpa perlu menghitung GCD integer apapun. Latihan: bandingkan hasil akhir PRS subresultan pada dua polinomial koprima f, g di Z[x] dengan res(f, g). Kunci: sisa konstan terakhir pada PRS subresultan tepat sama dengan res(f, g) hingga faktor tanda.</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian lengkap teorema subresultan melalui determinan berstruktur panjang secara teknis; di buku ini fokus diberikan pada rumus pembaruan psi_i dan beta_i serta penggunaannya yang aman.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-04B, B38-04C; alternatif langsung dari metode modular di B38-04F. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 6.10.</p>
</details>

<details>
<summary><h3>F. Algoritma GCD modular dengan homomorfisme reduksi mod p</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan reduksi modulo prima baik dan uji keterbagian untuk mempercepat komputasi GCD atas bilangan bulat.</p>
<h4>Poin bahasan</h4>
<p>Sifat homomorfisme reduksi phi_p: Z[x] -&gt; F_p[x]; syarat prima baik (p tidak membagi lc(f) dan lc(g)); fenomena prima sial (unlucky prime) yang menaikkan derajat GCD mod p; uji kecocokan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan p bilangan prima yang tidak membagi gcd(lc(f), lc(g)) (atau tidak membagi lc(f) maupun lc(g)). Reduksi f_p = f mod p dan g_p = g mod p di F_p[x] memenuhi sifat: (gcd_Z(f, g)) mod p membagi gcd_{F_p}(f_p, g_p). Akibatnya, deg(gcd_{F_p}(f_p, g_p)) &gt;= deg(gcd_Z(f, g)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prima p disebut sial (unlucky) jika deg(gcd_{F_p}(f_p, g_p)) &gt; deg(gcd_Z(f, g)). Strateginya: pilih beberapa prima p_k, buang prima yang menghasilkan derajat lebih besar dari derajat minimum yang diamati, dan verifikasi pembagian eksak kandidat di Z[x].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x^2 - 1 dan g(x) = x^2 - 4 di Z[x] memiliki gcd_Z(f, g) = 1. Reduksi mod p = 3 menghasilkan f_3 = x^2 - 1 dan g_3 = x^2 - 1 di F_3[x], sehingga gcd_{F_3}(f_3, g_3) = x^2 - 1 (derajat 2 lebih besar dari 0). Di sini p = 3 adalah prima sial karena res(f, g) = 9 habis dibagi 3. Memilih p = 5 memberi f_5 = x^2 - 1 dan g_5 = x^2 - 4 dengan gcd_{F_5} = 1, langsung membuktikan gcd_Z(f, g) = 1. Latihan: periksa apakah p = 2 prima sial untuk f = x^2 + 1 dan g = x^2 + 3. Kunci: ya, karena mod 2 keduanya menjadi x^2 + 1 sehingga gcd mod 2 berderajat 2.</p>
<h4>Batas Cakupan</h4>
<p>Satu prima saja yang menghasilkan derajat lebih dari 0 belum menjamin hasil itu benar di Z[x]; selalu wajib membuang prima berderajat lebih tinggi dan menguji keterbagian kandidat atas Z[x].</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03B, B38-04D; digabungkan dengan Teorema Sisa Cina di B38-04G. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 6.11.</p>
</details>

<details>
<summary><h3>G. Rekonstruksi Teorema Sisa Cina dan batas koefisien Landau-Mignotte</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merekonstruksi koefisien polinomial GCD di Z[x] dari citra modulo beberapa prima menggunakan CRT dan batas Landau-Mignotte.</p>
<h4>Poin bahasan</h4>
<p>Batas Landau-Mignotte untuk koefisien pembagi polinomial; rekonstruksi CRT bertahap (Garner); representasi simetris (-M/2, M/2]; verifikasi akhir pembagian eksak di Z[x].</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema batas Landau-Mignotte menyatakan bahwa jika d(x) | f(x) di Z[x] dengan deg(d) &lt;= k dan ||f||_2 adalah norm Euclidean vektor koefisien f, maka setiap koefisien d dibatasi mutlaknya oleh ||d||_inf &lt;= 2^k * ||f||_2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur GCD modular penuh: (1) ekstrak konten c = gcd(cont(f), cont(g)) dan buat f, g primitif; (2) hitung batas koefisien B = 2 * gcd(lc(f), lc(g)) * LandauMignotteBound(f, g); (3) kumpulkan prima baik p_1, p_2, ... hingga hasil kali M = prod p_i lebih besar dari 2*B; (4) gabungkan koefisien d_i mod p_i (dinormalisasi agar lc ≡ gcd(lc(f), lc(g)) mod p_i) dengan CRT ke rentang simetris (-M/2, M/2]; (5) ambil bagian primitif kandidat d dan uji apakah d | f dan d | g di Z[x].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh CRT simetris: misalkan koefisien konstan sebuah faktor d dijamin berada di [-6, 6] (sehingga butuh M lebih dari 12). Diketahui d_0 ≡ 2 (mod 3) dan d_0 ≡ 0 (mod 5). CRT memberi d_0 ≡ 5 (mod 15). Karena 5 berada di (-7.5, 7.5], nilai di Z adalah 5. Jika d_0 ≡ 11 (mod 15), representasi simetrisnya adalah 11 - 15 = -4. Latihan: rekonstruksi bilangan bulat x di [-15, 15] jika x ≡ 4 (mod 5) dan x ≡ 3 (mod 7). Kunci: x ≡ 24 (mod 35), rentang simetris (-17.5, 17.5] memberi 24 - 35 = -11.</p>
<h4>Batas Cakupan</h4>
<p>Tanpa normalisasi koefisien pemimpin seragam (mengalikan hasil monik mod p dengan lc_bound = gcd(lc(f), lc(g)) mod p), setiap prima dapat menghasilkan kelipatan skalar berbeda sehingga CRT gagal total.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-04F; metode CRT ini juga digunakan kembali di Bab 9 untuk rekonstruksi rasional. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 5 &amp; 7.4.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Turunan Formal dan Faktorisasi Bebas Kuadrat</h2></summary>
<p><strong>Catatan:</strong> Membangun jembatan dari aritmetika polinomial ke faktorisasi melalui konsep turunan aljabar murni, pendeteksian akar berulang di karakteristik nol maupun prima, serta algoritma Yun dan Musser.</p>
<details>
<summary><h3>A. Turunan formal polinomial tanpa limit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung turunan formal f'(x) di sebarang karakteristik dan menggunakan gcd(f, f') untuk mendeteksi faktor berulang.</p>
<h4>Poin bahasan</h4>
<p>Definisi f'(x) = sum_{i=1}^n i * a_i * x^(i-1); aturan Leibniz (f*g)' = f'*g + f*g'; sifat faktor berulang p^k membagi f maka p^(k-1) membagi f'.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f(x) = sum_{i=0}^n a_i x^i in R[x], turunan formalnya adalah f'(x) = sum_{i=1}^n (i * a_i) x^(i-1), dengan i * a_i berarti penjumlahan a_i sebanyak i kali di R.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika f = u^k * v dengan k &gt;= 2 dan u tak tereduksi, maka f' = k * u^(k-1) * u' * v + u^k * v' = u^(k-1) * (k * u' * v + u * v'). Jadi u^(k-1) membagi gcd(f, f'). Jika gcd(f, f') = 1, maka f dipastikan bebas kuadrat (square-free).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x]: f(x) = (x - 1)^2 * (x + 2) = x^3 - 3x + 2. Turunan formalnya f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1). Maka gcd(f, f') = x - 1, yang langsung menangkap faktor berulang dengan pangkat k - 1 = 1. Latihan: uji apakah g(x) = x^4 + x^2 + 1 di Q[x] bebas kuadrat. Kunci: g'(x) = 4x^3 + 2x = 2x(2x^2 + 1); gcd(g, g') = 1 sehingga g bebas kuadrat.</p>
<h4>Batas Cakupan</h4>
<p>Sebaliknya, gcd(f, f') = 1 hanya menjamin tidak ada faktor berulang di penutup aljabar bila char(F) = 0 atau bila u' != 0; pada karakteristik prima p, f'(x) bisa bernilai 0 untuk polinomial tak-konstan.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03B; menjadi fondasi algoritma Yun (B38-05C) dan Musser (B38-05D). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira f'(x) = 0 hanya terjadi untuk polinomial konstanta, yang hanya benar pada karakteristik 0 dan salah pada F_p[x].</p>
</details>

<details>
<summary><h3>B. Karakteristik prima p dan akar p-kadar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani polinomial di F_q[x] dengan f'(x) = 0 dan mengekstrak akar ke-p secara eksak.</p>
<h4>Poin bahasan</h4>
<p>Syarat f'(x) = 0 di F_p[x] yaitu semua eksponen bukan-nol habis dibagi p; sifat Frobenius (a + b)^p = a^p + b^p di karakteristik p; ekstraksi akar ke-p pada koefisien di F_{p^r}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Di F_q[x] dengan q = p^r, turunan formal f'(x) = 0 jika dan hanya jika f(x) = g(x^p) untuk suatu polinomial g in F_q[x] (setiap suku tak-nol berderajat kelipatan p).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena peta Frobenius sigma(c) = c^p adalah automorfisme di F_q, setiap koefisien c_j memiliki akar ke-p unik yaitu c_j^(q/p) = c_j^(p^(r-1)). Khusus untuk medan prima F_p (r = 1), c_j^p = c_j sehingga akar ke-p dari c_j adalah c_j sendiri. Jadi f(x) = sum c_j x^(j*p) = (sum c_j^(p^(r-1)) x^j)^p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_3[x]: f(x) = x^6 + 2x^3 + 1. Turunannya f'(x) = 6x^5 + 6x^2 ≡ 0 (mod 3). Semua pangkat adalah kelipatan 3, dan di F_3 berlaku c^3 = c, sehingga f(x) = (x^2 + 2x + 1)^3 = (x + 1)^6. Contoh lain di F_4 = F_2[a]/(a^2+a+1): untuk x^2 + a, akar ke-2 koefisien a adalah a^2 = a + 1, sehingga x^2 + a = (x + a + 1)^2. Latihan: faktorkan f(x) = x^4 + x^2 + 1 di F_2[x] menjadi pangkat kuadrat. Kunci: f(x) = (x^2 + x + 1)^2.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur ekstraksi akar ke-p berlaku untuk medan berhingga F_q (medan sempurna); atas medan tak-sempurna seperti F_p(t), koefisien t tidak selalu memiliki akar ke-p di medan dasar.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-05A; dipakai langsung oleh algoritma Musser di B38-05D. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.2.</p>
</details>

<details>
<summary><h3>C. Dekomposisi bebas kuadrat Yun di karakteristik 0</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan algoritma Yun pada polinomial di Q[x] untuk memisahkan seluruh faktor berdasarkan multiplisitasnya.</p>
<h4>Poin bahasan</h4>
<p>Definisi dekomposisi bebas kuadrat prod a_i^i dengan a_i bebas kuadrat dan saling koprima; alur variabel w, y, z pada algoritma Yun; alasan mengapa lebih cepat dari metode iteratif naif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dekomposisi bebas kuadrat dari polinomial monik f in F[x] (char F = 0) adalah hasil kali f = prod_{i=1}^k a_i^i sedemikian sehingga setiap a_i bebas kuadrat, gcd(a_i, a_j) = 1 untuk i != j, dan a_k != 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma Yun: (1) g = gcd(f, f'); jika g = 1 kembalikan [f]. (2) w = f / g, y = f' / g, z = y - w', i = 1. (3) Selama w != 1: a_i = gcd(w, z); w = w / a_i; y = z / a_i; z = y - w'; i = i + 1. (4) Kembalikan [a_1, a_2, ..., a_k]. Pada setiap iterasi, pembagian oleh a_i langsung mengeliminasi faktor berderajat tinggi secara berurutan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x]: f(x) = (x - 1)(x + 2)^2 = x^3 + 3x^2 - 4. f' = 3x^2 + 6x = 3x(x + 2). Ambil g = (x + 2) (atau dengan konstanta 3: jika g monik x + 2, pakai y = f' / (lc(f)*g) = x jika f monik? Tepatnya untuk f monik berderajat n, f'/g mempertahankan faktor n: cek w = (x-1)(x+2) = x^2+x-2, y = 3x, w' = 2x+1, z = y - w' = x - 1). Iterasi i=1: a_1 = gcd(w, z) = gcd(x^2+x-2, x-1) = x - 1. Perbarui w = x + 2, y = 1, w' = 1, z = 0. Iterasi i=2: a_2 = gcd(x + 2, 0) = x + 2, w = 1, berhenti! Hasil: a_1 = x - 1, a_2 = x + 2, cocok f = a_1^1 * a_2^2. Latihan: jalankan algoritma Yun untuk f = (x+1)^2 (x-2)^3. Kunci: a_1 = 1, a_2 = x+1, a_3 = x-2.</p>
<h4>Batas Cakupan</h4>
<p>Algoritma Yun mengasumsikan karakteristik 0 (atau minimal char(F) lebih besar dari deg(f)); di karakteristik prima p kecil, suku p * a_p lenyap dalam turunan sehingga memerlukan modifikasi Musser.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-05A; langkah wajib pertama sebelum faktorisasi Hensel di Bab 8. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 8.2.</p>
</details>

<details>
<summary><h3>D. Algoritma bebas kuadrat Musser atas medan berhingga</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan algoritma bebas kuadrat atas F_p[x] dan F_q[x] bahkan ketika terdapat faktor dengan multiplisitas kelipatan p.</p>
<h4>Poin bahasan</h4>
<p>Pemisahan faktor dengan multiplisitas tidak habis dibagi p melalui gcd(f, f'); penanganan sisa bagian berpangkat kelipatan p dengan ekstraksi akar ke-p; penggabungan indeks p*j.</p>
<h4>Definisi &amp; notasi</h4>
<p>Di F_q[x] (char = p), jika f = prod_{i &gt;= 1} a_i^i dengan a_i bebas kuadrat dan saling koprima, maka g = gcd(f, f') memuat faktor a_i^(i-1) untuk i tidak habis dibagi p, dan memuat a_i^i utuh untuk i habis dibagi p.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma Musser versi F_q: (1) Hitung g = gcd(f, f') dan w = f / g. (2) Selama w != 1: y = gcd(w, g); z = w / y (z berisi a_i dengan i mod p != 0); simpan (z, i); perbarui w = y; g = g / y; i = i + 1. (3) Jika g != 1 setelah w = 1, maka g adalah pangkat ke-p sejati: ekstrak g^(1/p) secara Frobenius, panggil rekursif bebas kuadrat pada g^(1/p), dan kalikan setiap multiplisitas hasilnya dengan p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_2[x]: f(x) = (x + 1)^3 * (x^2 + x + 1)^2. Turunan f'(x) = (x + 1)^2 * (x^2 + x + 1)^2, jadi g = gcd(f, f') = (x + 1)^2 * (x^2 + x + 1)^2 dan w = x + 1. i=1: y = x+1, z = 1, w = x+1, g = (x+1)(x^2+x+1)^2; i=2: y = x+1, z = 1, w = x+1, g = (x^2+x+1)^2; i=3: y = 1, z = x+1 (simpan a_3 = x+1), w = 1. Sisa g = (x^2+x+1)^2 diakar-duakan menjadi x^2+x+1 dengan multiplisitas 1*2 = 2. Hasil: a_2 = x^2+x+1, a_3 = x+1. Latihan: uji langkah Musser untuk f(x) = x^4 + x^2 di F_2[x]. Kunci: f = x^2(x+1)^2, f'=0, langsung akar ke-2 menjadi x(x+1) lalu dikalikan multiplisitas 2.</p>
<h4>Batas Cakupan</h4>
<p>Tahap bebas kuadrat wajib dijalankan sebelum algoritma Berlekamp maupun Cantor-Zassenhaus karena keduanya mengasumsikan masukan bebas kuadrat.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-05B, B38-05C; prasyarat langsung Bab 6 dan Bab 7. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.2.</p>
</details>

<details>
<summary><h3>E. Uji multiplisitas dan keterbagian berulang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung multiplisitas akar atau faktor tak tereduksi u dalam f menggunakan pembagian berulang dan turunan tingkat tinggi di karakteristik 0.</p>
<h4>Poin bahasan</h4>
<p>Multiplisitas m_u(f) sebagai pangkat tertinggi u^k | f; metode pembagian berulang; kaitan multiplisitas dengan lenyapnya turunan ke-0 hingga ke-(k-1) di karakteristik 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Suatu polinomial tak-konstan u membagi f dengan multiplisitas k &gt;= 1 jika u^k | f tetapi u^(k+1) tidak membagi f.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara algoritmik di sebarang medan: lakukan pembagian berturut-turut f &lt;- f / u selama sisa pembagian adalah 0; jumlah pembagian sukses adalah k. Pada karakteristik 0 untuk faktor linear (x - alpha), k sama dengan indeks terkecil j sehingga f^(j)(alpha) != 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x]: tentukan multiplisitas u(x) = x^2 + 1 dalam f(x) = x^6 + 2x^4 + x^2. Pembagian 1: f / (x^2+1) = x^4 + x^2 (sisa 0). Pembagian 2: (x^4 + x^2) / (x^2+1) = x^2 (sisa 0). Pembagian 3: x^2 / (x^2+1) bersisa -1 != 0. Jadi multiplisitasnya adalah k = 2. Latihan: tentukan multiplisitas (x - 2) pada f(x) = x^3 - 6x^2 + 12x - 8 memakai turunan di Q[x]. Kunci: f(2)=0, f'(2)=0, f''(2)=0, f^(3)(2)=6 != 0, jadi multiplisitas = 3.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria turunan berulang f^(j)(alpha) = 0 gagal di karakteristik p bila k &gt;= p karena faktor p! pada turunan ke-p lenyap menjadi 0.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-05A, B38-02A; dipakai dalam isolasi akar berulang di Bab 10. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 1.5.</p>
</details>

<details>
<summary><h3>F. Hubungan faktorisasi bebas kuadrat dengan diskriminan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung diskriminan polinomial melalui resultan res(f, f') dan menggunakannya untuk mendeteksi akar ganda.</p>
<h4>Poin bahasan</h4>
<p>Definisi diskriminan disc(f) = (-1)^(n(n-1)/2) * res(f, f') / lc(f); sifat disc(f) = 0 jika dan hanya jika f tidak bebas kuadrat; kasus polinomial kuadratik dan kubik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk polinomial f(x) berderajat n &gt;= 2 dengan koefisien pemimpin a_n, diskriminan didefinisikan sebagai disc(f) = (-1)^(n(n-1)/2) * a_n^(-1) * res(f, f') (pada karakteristik tidak membagi n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kuadratik a*x^2 + b*x + c, rumus ini tereduksi persis menjadi b^2 - 4ac. Untuk kubik tertekan x^3 + p*x + q, disc = -4p^3 - 27q^2. Secara umum, f bebas kuadrat di penutup aljabar F jika dan hanya jika disc(f) != 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = x^3 - 3x + 2 (p = -3, q = 2), disc(f) = -4(-3)^3 - 27(2)^2 = 108 - 108 = 0, langsung mengonfirmasi adanya akar berulang (yakni x = 1 berulang dua kali). Untuk g(x) = x^3 - x + 1 (p = -1, q = 1), disc(g) = -4(-1)^3 - 27(1)^2 = 4 - 27 = -23 != 0, sehingga g bebas kuadrat. Latihan: hitung diskriminan x^3 + 2x + 1. Kunci: -4(2)^3 - 27(1)^2 = -32 - 27 = -59 != 0.</p>
<h4>Batas Cakupan</h4>
<p>Pada karakteristik p, jika p membagi n, maka derajat f' lebih kecil dari n - 1, sehingga definisi res(f, f') perlu memperhatikan konvensi derajat nominal atau digantikan langsung oleh gcd(f, f').</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-04C, B38-05A; dipakai untuk menentukan prima baik dalam pengangkatan Hensel di Bab 8. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.3.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Faktorisasi Polinomial atas Medan Berhingga: Tahap Berbeda Derajat</h2></summary>
<p><strong>Catatan:</strong> Memulai arsitektur faktorisasi modern atas medan berhingga F_q melalui sifat struktur x^(q^d) - x dan algoritma Distinct-Degree Factorization (DDF) beserta uji ketaktereduksian Rabin.</p>
<details>
<summary><h3>A. Struktur medan hingga F_q dan automorfisme Frobenius</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan sifat peta Frobenius x -&gt; x^q dalam cincin kuosien F_q[x]/(f(x)) untuk mereduksi pangkat besar secara efisien.</p>
<h4>Poin bahasan</h4>
<p>Orde medan q = p^r; grup multiplikatif siklik F_q*; identitas (a + b)^q = a^q + b^q di F_q; pangkat modular biner (repeated squaring) di F_q[x]/(f).</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap elemen alpha in F_q memenuhi alpha^q = alpha. Peta Frobenius phi: F_q[x] -&gt; F_q[x] yang memetakan g(x) -&gt; g(x)^q adalah homomorfisme gelanggang, sehingga (g(x) + h(x))^q = g(x)^q + h(x)^q dan g(x)^q = g_q(x^q) di mana koefisien tetap karena c^q = c untuk c in F_q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung x^q mod f(x) saat q sangat besar, digunakan eksponensiasi modular biner dalam O(log q) perkalian polinomial modulo f.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_3[x]/(x^2 + 1): hitung x^3 mod (x^2 + 1). Karena x^2 ≡ -1 ≡ 2 (mod x^2+1), maka x^3 = x * x^2 ≡ 2x (mod x^2 + 1). Dengan demikian x^9 = (x^3)^3 ≡ (2x)^3 = 8x^3 ≡ 2 * 2x = 4x ≡ x (mod x^2 + 1), sesuai fakta x^2 + 1 tak tereduksi di F_3 sehingga x^(3^2) ≡ x. Latihan: hitung x^4 mod (x^2 + x + 1) di F_2[x]. Kunci: x^2 ≡ x+1, maka x^4 ≡ (x+1)^2 = x^2+1 ≡ (x+1)+1 = x.</p>
<h4>Batas Cakupan</h4>
<p>Keringanan komputasi koefisien tetap c^q = c berlaku untuk pangkat q (ukuran seluruh medan), bukan pangkat p jika r lebih dari 1 (karena c^p != c untuk elemen di luar submedan prima F_p).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03E; tulang punggung algoritma DDF di B38-06C. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung x^(q^d) dengan membangun polinomial raksasa berderajat q^d sebelum melakukan modulo f, yang langsung menghabiskan memori secara eksponensial.</p>
</details>

<details>
<summary><h3>B. Polinomial x^(q^d) - x sebagai hasil kali polinomial tak tereduksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dan menggunakan teorema bahwa x^(q^d) - x adalah hasil kali semua polinomial monik tak tereduksi atas F_q yang derajatnya membagi d.</p>
<h4>Poin bahasan</h4>
<p>Teorema Gauss/Fermat di F_q[x]: p | x^(q^d) - x jika dan hanya jika deg(p) membagi d; bebas kuadratnya x^(q^d) - x; jumlah polinomial tak tereduksi berderajat d.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap bilangan bulat positif d &gt;= 1, polinomial x^(q^d) - x in F_q[x] tepat sama dengan hasil kali semua polinomial monik tak tereduksi di F_q[x] yang memiliki derajat membagi d, masing-masing dengan multiplisitas tepat 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti ringkas: turunan formal (x^(q^d) - x)' = -1 != 0, sehingga x^(q^d) - x bebas kuadrat. Jika p(x) tak tereduksi berderajat k, maka F_q[x]/(p) adalah medan F_{q^k}. Unsur x mod p memetakan ke akar p dan berada di F_{q^d} jika dan hanya jika F_{q^k} submedan dari F_{q^d}, yaitu jika dan hanya jika k | d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_2[x] untuk d = 2: pembagi 2 adalah 1 dan 2. Polinomial monik tak tereduksi berderajat 1 adalah x dan x + 1; berderajat 2 adalah x^2 + x + 1. Hasil kalinya: x(x + 1)(x^2 + x + 1) = (x^2 + x)(x^2 + x + 1) = x^4 + x = x^(2^2) - x mod 2. Latihan: daftarkan jumlah faktor tak tereduksi dari x^9 - x di F_3[x] berdasarkan derajatnya. Kunci: tiga faktor linear (x, x+1, x+2) dan tiga faktor kuadratik tak tereduksi (x^2+1, x^2+x+2, x^2+2x+2), total derajat 3*1 + 3*2 = 9.</p>
<h4>Batas Cakupan</h4>
<p>Teorema ini hanya berlaku atas medan berhingga F_q, tidak atas medan tak hingga seperti Q atau R.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-06A; membenarkan kebenaran algoritma DDF di B38-06C. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.2.</p>
</details>

<details>
<summary><h3>C. Algoritma faktorisasi berbeda derajat atau DDF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan algoritma DDF pada polinomial bebas kuadrat di F_q[x] dan memperoleh hasil kali faktor-faktor untuk tiap derajat d.</p>
<h4>Poin bahasan</h4>
<p>Urutan iterasi d = 1, 2, ... hingga deg(h) &lt; 2*d; pembaruan berantai u_d = u_{d-1}^q mod h; pembuangan faktor g_d = gcd(u_d - x, h) dan h = h / g_d; batas berhenti awal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan polinomial monik bebas kuadrat f in F_q[x]. DDF menghasilkan pasangan (g_d, d) di mana g_d adalah hasil kali semua faktor monik tak tereduksi dari f yang berderajat tepat d.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi h = f, u = x, d = 1. Selama deg(h) &gt;= 2*d: perbarui u = u^q mod h; hitung g_d = gcd(u - x, h); jika g_d != 1, simpan (g_d, d) dan perbarui h = h / g_d serta u = u mod h; naikkan d = d + 1. Jika di akhir h != 1, maka h itu sendiri pasti satu polinomial tak tereduksi berderajat deg(h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_2[x]: faktorkan f(x) = x^5 + x^4 + 1 (bebas kuadrat, deg=5). d=1: u = x^2 mod f, gcd(x^2 + x, f) = 1. d=2: u = (x^2)^2 = x^4 mod f, gcd(x^4 + x, x^5 + x^4 + 1) = x^2 + x + 1. Simpan (x^2 + x + 1, 2), perbarui h = f / (x^2 + x + 1) = x^3 + x + 1. Sekarang deg(h) = 3 kurang dari 2*3 = 6, loop berhenti dan sisa h = x^3 + x + 1 disimpan dengan derajat 3. Jadi f = (x^2 + x + 1)(x^3 + x + 1). Latihan: jalankan langkah d=1 DDF untuk f = x^3 + 2x^2 + x + 2 di F_3[x]. Kunci: gcd(x^3 - x, f) = x + 2, sisa h = x^2 + 1 (tak tereduksi berderajat 2).</p>
<h4>Batas Cakupan</h4>
<p>DDF tidak memisahkan dua atau lebih faktor tak tereduksi yang memiliki derajat sama (misalnya hasil kali dua faktor kuadratik); tugas itu dilanjutkan oleh Equal-Degree Factorization (Bab 7).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-06B, B38-05D; diselesaikan oleh Bab 7 (EDF). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.2.</p>
</details>

<details>
<summary><h3>D. Uji ketaktereduksian Rabin berbasis DDF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji apakah suatu polinomial berderajat n di F_q[x] tak tereduksi menggunakan algoritma uji ketaktereduksian Rabin.</p>
<h4>Poin bahasan</h4>
<p>Syarat perlu x^(q^n) ≡ x (mod f); syarat cukup berbasis pembagi prima dari n yaitu gcd(x^(q^(n/p_i)) - x, f) = 1; penghematan komputasi drastis saat n komposit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Rabin: polinomial monik f in F_q[x] berderajat n &gt;= 1 tak tereduksi di F_q[x] jika dan hanya jika: (1) f | (x^(q^n) - x), dan (2) untuk setiap pembagi prima p_i dari n, berlaku gcd(x^(q^(n/p_i)) - x, f) = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti intuisi: kondisi (1) menjamin semua faktor tak tereduksi f memiliki derajat yang membagi n. Jika f tereduksi, ia memiliki minimal satu faktor tak tereduksi berderajat d &lt; n dengan d | n, sehingga d pasti membagi n / p_i untuk paling sedikit satu faktor prima p_i dari n, yang akan tertangkap oleh kondisi (2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: uji ketaktereduksian f(x) = x^6 + x + 1 di F_2[x] (n = 6, faktor prima n adalah 2 dan 3, jadi uji n/2 = 3 dan n/3 = 2). Hitung x^(2^2) mod f = x^4, gcd(x^4 + x, f) = 1. Hitung x^(2^3) mod f = x^3 + x^2, gcd(x^3 + x^2 + x, f) = 1. Terakhir x^(2^6) mod f = x. Kedua syarat terpenuhi, maka x^6 + x + 1 tak tereduksi di F_2[x]. Latihan: sebutkan nilai-nilai eksponen m pada x^(2^m) - x yang harus diuji oleh uji Rabin untuk polinomial berderajat n = 12 di F_2[x]. Kunci: m = 6, m = 4, dan m = 12.</p>
<h4>Batas Cakupan</h4>
<p>Uji Rabin sangat cepat untuk mendeteksi polinomial tak tereduksi (untuk membangkitkan F_{q^n}), tetapi bila hasilnya tereduksi, ia tidak langsung memberikan faktorisasinya seperti DDF.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-06B, B38-06C; dipakai juga saat memvalidasi polinomial minimal di Bab 10. Rujukan: Rabin (1980) / von zur Gathen &amp; Gerhard (2013), Bab 14.9.</p>
</details>

<details>
<summary><h3>E. Optimasi langkah bayi dan raksasa pada DDF</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami mekanisme pengelompokan derajat pada DDF cepat untuk polinomial berderajat besar di F_q[x].</p>
<h4>Poin bahasan</h4>
<p>Komposisi modular g(h(x)) mod f; matriks eksponen langkah bayi x^(q^j) dan langkah raksasa x^(q^(k*m)); pengelompokan gcd dengan hasil kali polinomial selisih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada DDF klasik, komputasi n buah x^(q^d) mod f dan n buah GCD membutuhkan O(n^2 log q) operasi. Dengan memilih m sekitar sqrt(n), polinomial uji dapat dikelompokkan dalam blok m derajat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Strategi baby-step giant-step: hitung x^(q^1), ..., x^(q^m) mod f (baby steps), dan gunakan komposisi modular untuk menghitung H_k = x^(q^(k*m)) mod f (giant steps). Untuk blok k, bentuk polinomial I_k = prod_{j=0}^{m-1} (H_k - x^(q^j)) mod f, lalu lakukan satu GCD besar gcd(I_k, h) untuk menangkap seluruh faktor berderajat dalam blok [(k-1)m+1, km], sebelum dipecah satu per satu hanya jika gcd != 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh konseptual untuk n = 100: alih-alih melakukan 100 kali GCD berderajat penuh, dengan m = 10 hanya diperlukan sekitar 10 langkah bayi, 10 langkah raksasa, dan 10 GCD blok besar; jika suatu blok menghasilkan gcd = 1, ke-10 derajat dalam blok itu gugur sekaligus tanpa GCD individual. Latihan: bila n = 64, berapakah ukuran langkah optimal m = floor(sqrt(n)) untuk menyeimbangkan langkah bayi dan raksasa? Kunci: m = 8.</p>
<h4>Batas Cakupan</h4>
<p>Untuk derajat kecil (n &lt; 50), overhead komposisi modular membuat DDF klasik lebih cepat daripada baby-step giant-step.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-06C; melengkapi optimasi faktorisasi berderajat tinggi di Bab 7. Rujukan: von zur Gathen &amp; Shoup (1992) / von zur Gathen &amp; Gerhard (2013), Bab 14.4.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Faktorisasi Derajat Sama: Algoritma Berlekamp dan Cantor-Zassenhaus</h2></summary>
<p><strong>Catatan:</strong> Memecah hasil keluaran DDF yang merupakan produk faktor tak tereduksi berderajat sama d menjadi faktor-faktor tunggal melalui metode aljabar linear deterministik Berlekamp serta metode probabilistik cepat Cantor-Zassenhaus.</p>
<details>
<summary><h3>A. Aljabar Berlekamp dan matriks Frobenius Q</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun matriks Berlekamp Q berukuran n x n untuk polinomial bebas kuadrat f in F_q[x] berderajat n.</p>
<h4>Poin bahasan</h4>
<p>Definisi subaljabar Berlekamp B = {v in F_q[x]/(f) | v^q ≡ v mod f}; dimensi ruang B sama dengan banyaknya faktor tak tereduksi k; penyusunan baris matriks Q dari x^(i*q) mod f.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f = f_1 * f_2 * ... * f_k in F_q[x] bebas kuadrat berderajat n. Berdasarkan CRT, F_q[x]/(f) isomorfik dengan produk F_q[x]/(f_1) x ... x F_q[x]/(f_k). Suatu polinomial v memenuhi v^q ≡ v (mod f) jika dan hanya jika v ≡ c_j (mod f_j) dengan c_j in F_q untuk setiap j = 1, ..., k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena operasi v -&gt; v^q - v adalah peta F_q-linear di F_q[x]/(f), kita dapat membangun matriks Q berukuran n x n atas F_q di mana baris ke-i (untuk i = 0, ..., n-1) berisi koefisien dari x^(i*q) mod f(x). Dengan demikian, v(x) = sum v_i x^i berada di aljabar Berlekamp B jika dan hanya jika v * (Q - I) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_2[x]: ambil f(x) = x^3 + 1 = (x + 1)(x^2 + x + 1) di F_2[x] (n = 3, k = 2). Hitung x^(0*2) mod f = 1 -&gt; [1, 0, 0]. x^(1*2) mod f = x^2 -&gt; [0, 0, 1]. x^(2*2) mod f = x^4 mod (x^3+1) = x -&gt; [0, 1, 0]. Jadi Q = [[1,0,0],[0,0,1],[0,1,0]], dan Q - I = [[0,0,0],[0,1,1],[0,1,1]] (mod 2). Pangkat (rank) matriks Q - I adalah 1, sehingga dimensi ruang nol kiri adalah 3 - 1 = 2 = k, tepat sama dengan jumlah faktor tak tereduksi. Latihan: tentukan jumlah faktor tak tereduksi jika untuk polinomial bebas kuadrat berderajat 5 atas F_3, rank(Q - I) = 3. Kunci: k = 5 - 3 = 2 faktor.</p>
<h4>Batas Cakupan</h4>
<p>Matriks Berlekamp berukuran n x n atas F_q sangat efisien untuk derajat moderat, tetapi pembangunan matriks Q dan eliminasi Gauss membutuhkan memori O(n^2) dan waktu O(n^3).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-05D, B38-06A; dilanjutkan dengan pemisahan faktor di B38-07B. Rujukan: Berlekamp (1967) / Geddes, Czapor &amp; Labahn (1992), Bab 8.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan matriks Berlekamp pada polinomial f yang belum bebas kuadrat, sehingga jumlah dimensi ruang nol tidak lagi tepat mencerminkan jumlah faktor tak tereduksi berbeda.</p>
</details>

<details>
<summary><h3>B. Ruang nol Q - I dan pemisahan faktor deterministik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan algoritma Berlekamp lengkap untuk memfaktorkan polinomial bebas kuadrat atas medan hingga kecil F_q.</p>
<h4>Poin bahasan</h4>
<p>Eliminasi Gauss pada Q - I; sifat v_1 = 1 selalu ada di basis ruang nol; pemisahan f menggunakan gcd(f, v_j - c) untuk c in F_q; kasus q besar dan versi acak Berlekamp.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan basis {1, v_2, ..., v_k} dari ruang nol (Q - I), polinomial v_2 bersifat tak-konstan sehingga tidak mungkin kongruen dengan konstanta yang sama modulo semua f_j.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena setiap polinomial v in B memenuhi prod_{c in F_q} (v(x) - c) ≡ v(x)^q - v(x) ≡ 0 (mod f(x)), dan faktor-faktor (v - c) saling koprima, maka f(x) = prod_{c in F_q} gcd(f(x), v(x) - c). Untuk q kecil, cukup iterasi semua c in F_q dan pecah faktor secara berulang memakai v_2, v_3, ..., v_k hingga diperoleh k faktor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh lanjutan dari B38-07A untuk f(x) = x^3 + 1 di F_2[x]: ruang nol Q - I = [[0,0,0],[0,1,1],[0,1,1]] dibentang oleh v_1 = [1, 0, 0] (yaitu 1) dan v_2 = [0, 1, 1] (yaitu x + x^2). Untuk v_2 = x^2 + x di F_2: uji c = 0 memberi gcd(x^3 + 1, x^2 + x) = x + 1, dan uji c = 1 memberi gcd(x^3 + 1, x^2 + x + 1) = x^2 + x + 1. Faktorisasi tuntas! Latihan: berapa banyak nilai c yang harus diuji oleh versi deterministik murni jika q = 1000003? Kunci: 1000003 nilai c, yang membuat versi deterministik murni tidak praktis untuk q besar.</p>
<h4>Batas Cakupan</h4>
<p>Loop atas semua c in F_q hanya praktis untuk q kecil; untuk q besar, Berlekamp (1970) memilih kombinasi linear acak dari basis ruang nol dan memakai trik Cantor-Zassenhaus alih-alih menguji semua c.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-07A; dibandingkan langsung dengan Cantor-Zassenhaus di B38-07C. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.8.</p>
</details>

<details>
<summary><h3>C. Algoritma Cantor-Zassenhaus untuk karakteristik ganjil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan polinomial g yang merupakan produk k faktor tak tereduksi berderajat d di F_q[x] (q ganjil) menggunakan algoritma Cantor-Zassenhaus.</p>
<h4>Poin bahasan</h4>
<p>Masukan EDF: g bebas kuadrat dengan semua faktor berderajat sama d; pemanfaatan grup multiplikatif F_{q^d}* berorde genap q^d - 1; peluang keberhasilan pemisahan &gt;= 1/2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan g = f_1 * ... * f_k in F_q[x] (q ganjil) di mana setiap f_j tak tereduksi berderajat d dan k &gt;= 2. Setiap medan F_q[x]/(f_j) isomorfik dengan F_{q^d}, yang grup multiplikatifnya memiliki orde genap q^d - 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menurut kriteria Euler di F_{q^d}*, separuh elemen tak-nol adalah residu kuadratik (memenuhi a^((q^d - 1)/2) = 1) dan separuhnya lagi non-residu (memenuhi a^((q^d - 1)/2) = -1). Dengan memilih polinomial acak a(x) berderajat kurang dari deg(g) secara seragam, nilai a^((q^d - 1)/2) mod f_j bernilai +1 atau -1 secara independen pada setiap komponen CRT dengan peluang hampir 1/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_5[x]: misalkan g(x) = x^2 - 1 = (x - 1)(x + 1) (d = 1, q = 5, (q^d - 1)/2 = 2). Pilih a(x) = x + 2 secara acak. Hitung a(x)^2 - 1 mod g(x): (x + 2)^2 - 1 = x^2 + 4x + 3 ≡ 1 + 4x + 3 = 4x + 4 (mod x^2 - 1). Maka gcd(4x + 4, x^2 - 1) = x + 1, memisahkan g menjadi (x + 1) dan (x - 1). Jika kebetulan terpilih a(x) = x, maka x^2 - 1 ≡ 0 (mod x^2 - 1), sehingga gcd = x^2 - 1 (tidak memisah, ulangi pilihan acak a). Latihan: berapa peluang dua faktor f_1 dan f_2 gagal terpisah pada satu percobaan acak a dengan a != 0 mod f_j? Kunci: 1/2.</p>
<h4>Batas Cakupan</h4>
<p>Cantor-Zassenhaus adalah algoritma Las Vegas: ia selalu menghasilkan faktorisasi yang 100% benar jika berhenti, dan hanya waktu berhentinya yang acak dengan harapan iterasi sangat kecil (kurang dari 2 percobaan rata-rata per pemisahan).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-06C; detail probabilitas dijelaskan pada B38-07D. Rujukan: Cantor &amp; Zassenhaus (1981) / von zur Gathen &amp; Gerhard (2013), Bab 14.3.</p>
</details>

<details>
<summary><h3>D. Pemisahan acak dengan pangkat (q^d - 1)/2 dan analisis peluang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan batas bawah peluang pemisahan 1 - 2^(1-k) &gt;= 1/2 pada Cantor-Zassenhaus serta menghitung kompleksitas harapannya.</p>
<h4>Poin bahasan</h4>
<p>Pengecekan awal gcd(a, g); distribusi seragam a mod f_j via CRT; batas peluang gagal &lt;= 2^(1-k); jumlah percobaan harapan kurang dari log_2(k).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk a(x) dipilih acak seragam dari polinomial berderajat kurang dari n = k*d di F_q[x]: pertama uji h = gcd(a, g). Jika 1 != h != g, pemisahan langsung berhasil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika gcd(a, g) = 1, maka proyeksi (a mod f_1, ..., a mod f_k) terdistribusi seragam dan independen di F_{q^d}* x ... x F_{q^d}*. Peluang setiap komponen menghasilkan pangkat (q^d - 1)/2 sama dengan +1 adalah 1/2, dan sama dengan -1 juga 1/2. Pemisahan h = gcd(a^((q^d-1)/2) - 1, g) gagal hanya jika seluruh k komponen menghasilkan tanda yang sama (+1 semua atau -1 semua), dengan peluang 2 * (1/2)^k = 2^(1-k) &lt;= 1/2 untuk k &gt;= 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh perhitungan peluang: untuk k = 3 faktor berderajat sama, peluang gagal pada satu percobaan acak adalah 2^(1-3) = 1/4, sehingga peluang berhasil memecah g secara non-trivial adalah 3/4 = 75%. Bahkan untuk kasus paling sulit k = 2, peluang berhasil adalah 50% per percobaan, sehingga peluang gagal 10 kali berturut-turut hanyalah 2^(-10) kurang dari 0.001. Latihan: berapa nilai eksponen yang dihitung untuk memisahkan g(x) di F_7[x] dengan d = 2? Kunci: (7^2 - 1)/2 = 24.</p>
<h4>Batas Cakupan</h4>
<p>Jika d = 1 dan q sangat kecil (seperti q = 3) dengan memilih a hanya polinomial linear x + c, ruang pilihannya terbatas; pastikan a dipilih berderajat hingga kd - 1 (atau cek semua c bila q kecil).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-07C; penyesuaian untuk karakteristik 2 dibahas di B38-07E. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.3.</p>
</details>

<details>
<summary><h3>E. Penyesuaian Cantor-Zassenhaus untuk karakteristik 2</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan Cantor-Zassenhaus di F_{2^r}[x] menggunakan peta jejak (trace polynomial) T(a) = a + a^2 + a^4 + ... + a^(2^(r*d - 1)).</p>
<h4>Poin bahasan</h4>
<p>Mengapa (q^d - 1)/2 tidak terdefinisi saat q = 2^r; sifat peta jejak F_{2^m} -&gt; F_2 yang bersifat linear dan memetakan separuh elemen ke 0 dan separuh ke 1; implementasi efisien dengan kuadrat berulang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada medan berkarakteristik 2 dengan q = 2^r, orde grup multiplikatif F_{q^d}* adalah 2^(r*d) - 1 yang selalu ganjil. Sebagai pengganti residu kuadratik, digunakan polinomial jejak (trace) T(y) = sum_{i=0}^{r*d - 1} y^(2^i) atas F_{2^(r*d)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap elemen y in F_{2^(r*d)}, berlaku T(y)^2 + T(y) = y^(2^(r*d)) + y = 0, sehingga T(y) selalu bernilai 0 atau 1 di F_2. Karena T adalah pemetaan F_2-linear surjektif ke F_2, tepat separuh elemen di F_{2^(r*d)} memiliki T(y) = 0 dan separuh lagi T(y) = 1. Untuk memisahkan g, pilih a(x) acak, hitung b(x) = sum_{i=0}^{r*d-1} a^(2^i) mod g, lalu ambil gcd(b, g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di F_2[x] (r = 1): faktorkan g(x) = (x^3 + x + 1)(x^3 + x^2 + 1) = x^6 + x^5 + x^4 + x^3 + x^2 + x + 1. Di sini r = 1, d = 3, sehingga T(a) = a + a^2 + a^4 mod g. Pilih a(x) = x: T(x) = x + x^2 + x^4 mod g. Karena T(x) mod (x^3+x+1) = x + x^2 + (x^2+x) = 0, sedangkan T(x) mod (x^3+x^2+1) = x + x^2 + (x^2+x+1) = 1, maka gcd(T(x), g) = x^3 + x + 1. Latihan: sebutkan suku-suku peta jejak untuk F_2[x] dengan d = 4. Kunci: a + a^2 + a^4 + a^8 mod g.</p>
<h4>Batas Cakupan</h4>
<p>Metode jejak ini juga dapat digeneralisasi ke karakteristik prima p kecil lainnya (menggunakan peta norm atau trace relatif terhadap F_p), meskipun untuk p ganjil metode (q^d - 1)/2 sudah jauh lebih sederhana.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-07D; melengkapi seluruh algoritma faktorisasi atas F_q. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.3.</p>
</details>

<details>
<summary><h3>F. Perbandingan kompleksitas Berlekamp versus Cantor-Zassenhaus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih algoritma EDF yang optimal antara Berlekamp dan Cantor-Zassenhaus sesuai ukuran medan q dan derajat polinomial n.</p>
<h4>Poin bahasan</h4>
<p>Kompleksitas Berlekamp O(n^3 + n^2 * log q) dan varian Black-Box; kompleksitas DDF + Cantor-Zassenhaus O(n^2 * log q) dengan perkalian klasik atau subkuadratik dengan BSGS; kebutuhan memori O(n^2) vs O(n).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk memfaktorkan polinomial berderajat n atas F_q: algoritma Berlekamp deterministik berbiaya O(n^3 + q*n^2) (atau O(n^3 + n^2 log q) pada varian acak) dengan ruang memori O(n^2) untuk menyimpan matriks Q. Sebaliknya, pipeline Musser + DDF + Cantor-Zassenhaus berbiaya rata-rata O(n^2 log q) dengan perkalian standar dan hanya memakai memori O(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan pemilihan praktis di CAS: (1) jika q sangat kecil (seperti F_2, F_3) dan n kecil hingga menengah serta diinginkan hasil deterministik murni, Berlekamp sangat kompetitif; (2) jika q besar (seperti prima 64-bit atau lebih) atau n besar, Cantor-Zassenhaus unggul jauh baik dalam waktu maupun memori O(n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh keputusan: saat memfaktorkan polinomial berderajat n = 200 atas F_p dengan p = 2^31 - 1 (prima Mersenne), matriks Q Berlekamp membutuhkan 40.000 entri dan sekitar 8 juta operasi untuk eliminasi Gauss saja, sedangkan DDF + Cantor-Zassenhaus memakai memori hanya sekitar 200 koefisien dan menyelesaikan faktorisasi jauh lebih cepat. Latihan: mengapa Berlekamp deterministik murni gagal praktis untuk q = 2^61 - 1? Kunci: karena langkah pencarian gcd(f, v - c) untuk semua c in F_q membutuhkan hingga O(q) iterasi.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan berfokus pada kasus univariat standar; algoritma faktorisasi multivariat menggunakan reduksi ke univariat beserta pengangkatan Hensel multivariat.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-07B, B38-07E; menjadi dasar pemilihan prima dan faktorisasi mod p pada Bab 8. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 14.8 &amp; 14.9.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Pengangkatan Hensel dan Faktorisasi atas Z[x] serta Q[x]</h2></summary>
<p><strong>Catatan:</strong> Menjembatani faktorisasi dari F_p[x] kembali ke Z[x] dan Q[x] melalui pengangkatan Hensel linear maupun kuadratik serta rekombinasi Zassenhaus.</p>
<details>
<summary><h3>A. Pemetaan polinomial Q[x] ke Z[x] melalui bagian primitif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah sebarang polinomial di Q[x] ke bentuk primitif bebas kuadrat di Z[x] tanpa mengubah struktur faktor tak tereduksinya.</p>
<h4>Poin bahasan</h4>
<p>Penghilangan penyebut dengan KPK penyebut koefisien; ekstraksi konten menjadi pp(f) in Z[x]; Lema Gauss; pra-pemrosesan bebas kuadrat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menurut Lema Gauss, polinomial primitif f in Z[x] tak tereduksi di Z[x] jika dan hanya jika f tak tereduksi di Q[x]. Untuk f in Q[x], kalikan dengan KPK penyebut lalu bagi kontennya untuk memperoleh f_tilde in Z[x] yang primitif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pipeline persiapan: (1) bersihkan penyebut dan konten dari f in Q[x] untuk mendapat f_0 in Z[x] primitif dengan lc(f_0) positif; (2) jalankan dekomposisi bebas kuadrat Yun (Bab 5) atas Z[x]; (3) faktorkan tiap komponen bebas kuadrat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = (2/3)x^2 - (1/6)x - 1/2 di Q[x], KPK penyebut adalah 6 sehingga 6*f = 4x^2 - x - 3 (primitif). Faktorisasi di Z[x] memberi (4x + 3)(x - 1), yakni (2/3)(x + 3/4)(x - 1) di Q[x]. Latihan: ubah g(x) = (3/4)x^2 + (9/8)x - 3/2 ke bentuk primitif di Z[x]. Kunci: 2x^2 + 3x - 4.</p>
<h4>Batas Cakupan</h4>
<p>Ekuivalensi ketaktereduksian di Z[x] dan Q[x] hanya berlaku untuk polinomial primitif.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01E, B38-05C; langkah awal sebelum B38-08B. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 15.1.</p>
<h4>Kesalahan umum</h4>
<p>Memfaktorkan di Z[x] tanpa membuang konten atau lupa mengembalikan faktor konten di akhir.</p>
</details>

<details>
<summary><h3>B. Pemilihan prima baik untuk reduksi modulo p</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih bilangan prima baik p sehingga p tidak membagi lc(f) dan f mod p tetap bebas kuadrat di F_p[x].</p>
<h4>Poin bahasan</h4>
<p>Syarat prima baik: p tidak membagi lc(f) dan gcd(f mod p, f' mod p) = 1; hubungan dengan disc(f); memilih p berfaktor sedikit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f in Z[x] primitif bebas kuadrat, prima p disebut baik jika p tidak membagi lc(f) dan f mod p bebas kuadrat di F_p[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji p = 2, 3, 5, 7, ... dan tolak p jika lc(f) mod p == 0 atau gcd(f mod p, f' mod p) != 1. Pilih prima baik dengan jumlah faktor paling sedikit di F_p[x] untuk menekan beban rekombinasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = x^4 + 1 di Z[x], di F_2[x] berlaku x^4 + 1 = (x + 1)^4 sehingga p = 2 bukan prima baik. Di F_3[x], gcd(x^4+1, 4x^3) = 1 sehingga p = 3 baik dan menghasilkan (x^2+x+2)(x^2+2x+2). Latihan: uji apakah p = 3 prima baik untuk 3x^2 + x + 1. Kunci: bukan, karena 3 membagi lc(f) = 3.</p>
<h4>Batas Cakupan</h4>
<p>Ketaktereduksian di F_p[x] adalah syarat cukup bagi ketaktereduksian di Z[x], bukan syarat perlu.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-05F, B38-08A; dilanjutkan ke pengangkatan Hensel di B38-08C. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 8.6.</p>
</details>

<details>
<summary><h3>C. Pengangkatan Hensel linear langkah demi langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan pengangkatan Hensel linear dari mod p^i ke mod p^(i+1) menggunakan sertifikat Bezout awal.</p>
<h4>Poin bahasan</h4>
<p>Asumsi gcd(g_0, h_0) = 1 mod p dengan s*g_0 + t*h_0 ≡ 1 (mod p); galat e = (f - g_i * h_i)/p^i mod p; pembaruan g_{i+1}, h_{i+1}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan f in Z[x] monik dan g_0, h_0 monik dengan f ≡ g_0 * h_0 (mod p) dan gcd(g_0, h_0) = 1 mod p. Pengangkatan Hensel linear mengangkat faktor secara unik modulo p^k untuk setiap k &gt;= 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari i ke i+1: hitung e = (f - g_i * h_i) / p^i mod p. Bagi t*e dengan g_0 mod p: t*e = q*g_0 + r_t, ambil delta_g = r_t mod p dan delta_h = (s*e + q*h_0) mod p. Perbarui g_{i+1} = g_i + p^i*delta_g dan h_{i+1} = h_i + p^i*delta_h.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f = x^2 + 5x + 6, p = 3, g_0 = x + 2, h_0 = x, dengan s = 2, t = 1 (2(x+2) + x ≡ 1 mod 3). Untuk mod 9: f - g_0*h_0 = 3x + 6, e = x + 2. t*e = x + 2 memberi q = 1, delta_g = 0, delta_h = (2(x+2)+x) mod 3 = 1. Jadi g_1 = x + 2, h_1 = x + 3. Latihan: mengapa gcd(g_0, h_0) = 1 mod p wajib? Kunci: menjamin eksistensi kofaktor Bezout s dan t.</p>
<h4>Batas Cakupan</h4>
<p>Pengangkatan linear menambah presisi O(1) digit per iterasi; untuk eksponen k besar, gunakan versi kuadratik.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03C, B38-08B; dipercepat di B38-08D. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 15.4.</p>
</details>

<details>
<summary><h3>D. Pengangkatan Hensel kuadratik dan faktorisasi banyak faktor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan pengangkatan Hensel kuadratik untuk dua maupun banyak faktor hingga melampaui batas koefisien target.</p>
<h4>Poin bahasan</h4>
<p>Pembaruan ganda (g, h) dan kofaktor Bezout (s, t) mod p^(2^i); analog iterasi Newton; pohon pengangkatan seimbang untuk r faktor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika g_i*h_i ≡ f (mod m) dan s_i*g_i + t_i*h_i ≡ 1 (mod m) dengan m = p^(2^i), dua tahap koreksi mod m^2 menghasilkan faktor dan kofaktor Bezout baru modulo m^2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengangkat r lebih dari 2 faktor f ≡ f_1 * ... * f_r (mod p), bentuk pohon biner berimbang dengan mengelompokkan separuh kiri (G) dan kanan (H), angkat (G, H) ke mod p^k, lalu rekursi pada G dan H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika batas koefisien menuntut p^k lebih dari 10^50 dan p sekitar 2^31, pengangkatan kuadratik hanya butuh 3 iterasi (31 -&gt; 62 -&gt; 124 -&gt; 248 bit). Latihan: berapa iterasi kuadratik dari mod p^1 untuk mencapai mod p^16? Kunci: 4 iterasi.</p>
<h4>Batas Cakupan</h4>
<p>Bila lc(f) != 1, koefisien pemimpin faktor harus disesuaikan (misalnya memaksa faktor memiliki lc = lc(f) sebelum rekombinasi).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-08C, B38-02F; diikuti rekombinasi Zassenhaus (B38-08E). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 15.4 &amp; 15.5.</p>
</details>

<details>
<summary><h3>E. Rekombinasi Zassenhaus dan batas koefisien Landau-Mignotte</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan pencarian himpunan bagian Zassenhaus dan memverifikasi faktor sejati atas Z[x].</p>
<h4>Poin bahasan</h4>
<p>Pecahnya satu faktor sejati di F_p[x]; batas Landau-Mignotte; uji himpunan bagian ukuran s = 1, ..., floor(r/2) dengan representasi simetris (-p^k/2, p^k/2].</p>
<h4>Definisi &amp; notasi</h4>
<p>Rekombinasi Zassenhaus mencari sub-himpunan S dari {1, ..., r} sedemikian sehingga kandidat u_S = pp(sym_mod_{p^k}(lc(f) * prod_{j in S} f_j)) membagi lc(f) * f di Z[x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji ukuran s = 1, 2, ... hingga 2*s &lt;= |T|: periksa suku konstan terlebih dahulu sebagai penyaring cepat, baru lakukan pembagian penuh di Z[x]. Jika membagi, simpan pp(u_S), bagi f_star, dan hapus S dari T.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x) = x^4 + 1 mod 3 terpecah menjadi (x^2+x+2)(x^2+2x+2) (r = 2). Diangkat ke mod 81, uji s = 1 gagal membagi x^4 + 1 di Z[x], membuktikan x^4 + 1 tak tereduksi di Z[x]. Latihan: berapa banyak uji s = 1 jika r = 5? Kunci: 5 kandidat.</p>
<h4>Batas Cakupan</h4>
<p>Untuk keluarga polinomial tertentu (Swinnerton-Dyer), jumlah kombinasi tumbuh eksponensial O(2^r); kasus ini diatasi di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-04G, B38-08D; disempurnakan oleh Bab 9. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 15.6.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Reduksi Kisi LLL dalam Faktorisasi dan Rekonstruksi Rasional</h2></summary>
<p><strong>Catatan:</strong> Mengatasi hambatan eksponensial rekombinasi Zassenhaus melalui algoritma reduksi kisi LLL dan algoritma van Hoeij, serta memperluas teknik modular ke rekonstruksi bilangan dan fungsi rasional.</p>
<details>
<summary><h3>A. Masalah ledakan kombinatorial pada polinomial Swinnerton-Dyer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penyebab biaya eksponensial Zassenhaus pada polinomial Swinnerton-Dyer.</p>
<h4>Poin bahasan</h4>
<p>Konstruksi S_k(x); sifat pecah menjadi faktor linear atau kuadratik modulo semua prima p; biaya O(2^(n/2)).</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial Swinnerton-Dyer berderajat n = 2^k tak tereduksi di Q[x], tetapi reduksinya di F_q[x] selalu terpecah menjadi faktor berderajat paling tinggi 2 untuk setiap prima q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena r sekitar n/2 faktor lokal muncul di setiap prima, pencarian sub-himpunan Zassenhaus hingga ukuran r/2 memerlukan O(2^(n/2)) percobaan pembagian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: S_2(x) = x^4 - 10x^2 + 1 (polinomial minimal sqrt(2) + sqrt(3)) tak tereduksi di Q[x], tetapi mod 5 pecah menjadi (x^2+2)(x^2+3). Latihan: berapakah derajat S_5(x) untuk 5 prima pertama? Kunci: 2^5 = 32.</p>
<h4>Batas Cakupan</h4>
<p>Mengganti prima p tidak menolong pada keluarga Swinnerton-Dyer karena tidak ada prima p yang membuatnya tetap tak tereduksi.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-08E; memotivasi LLL (B38-09B) dan van Hoeij (B38-09D). Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 15.6 &amp; 16.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka faktorisasi berderajat tinggi di Z[x] selalu cepat dengan Zassenhaus tanpa mekanisme penggabungan berbasis kisi.</p>
</details>

<details>
<summary><h3>B. Kisi bilangan bulat dan basis tereduksi LLL</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami definisi kisi integer, kriteria basis tereduksi-LLL, dan jaminan vektor pendek berwaktu polinomial.</p>
<h4>Poin bahasan</h4>
<p>Kisi L = sum Z * b_i; koefisien Gram-Schmidt mu_{i,j}; syarat reduksi ukuran |mu_{i,j}| &lt;= 1/2 dan kondisi Lovász (3/4)||b_{k-1}*||^2 &lt;= ||b_k* + mu_{k,k-1} b_{k-1}*||^2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi L yang dibentang oleh b_1, ..., b_d in Z^m adalah himpunan kombinasi linear bulat sum c_i b_i (c_i in Z). Basis tereduksi-LLL memenuhi reduksi ukuran dan kondisi Lovász dengan waktu komputasi polinomial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Operasi dasar LLL: reduksi ukuran b_i &lt;- b_i - round(mu_{i,j}) * b_j dan pertukaran b_k, b_{k-1} saat kondisi Lovász dilanggar. Vektor pertama b_1 dijamin memenuhi ||b_1|| &lt;= 2^((d-1)/2) * lambda_1(L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Z^2: basis (19, 30) dan (25, 40) memiliki det = 10. LLL mereduksinya melalui langkah (25,40) - (19,30) = (6,10) dan (19,30) - 3(6,10) = (1,0) menjadi basis tereduksi [(1, 0), (0, 10)]. Latihan: apakah [(1, 0), (0, 10)] tereduksi ukuran? Kunci: ya, karena mu_{2,1} = 0.</p>
<h4>Batas Cakupan</h4>
<p>LLL tidak mencari vektor terpendek mutlak (SVP), tetapi memberi aproksimasi yang cukup kuat dalam waktu polinomial.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: aljabar linier; dipakai pada B38-09C dan B38-09D. Rujukan: Lenstra, Lenstra &amp; Lovász (1982).</p>
</details>

<details>
<summary><h3>C. Hubungan faktor di Z[x] dengan vektor pendek di kisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun kisi dari satu faktor lokal u mod p^k dan menjelaskan bagaimana LLL menemukan faktor sejati berkoefisien kecil.</p>
<h4>Poin bahasan</h4>
<p>Kisi L(u, k, m) dibentang oleh {x^i * u(x)} dan {p^k * x^j}; setiap kelipatan u mod p^k berderajat &lt;= m berada di L; batas p^k dan kompleksitas O(n^12).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika faktor lokal u mod p^k (deg d) membagi faktor sejati g in Z[x] dengan deg(g) &lt;= m, maka vektor koefisien g berada dalam kisi yang dibentang oleh x^i u(x) (0 &lt;= i &lt;= m - d) dan p^k x^j (0 &lt;= j &lt; d).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan p^k cukup besar terhadap batas norm ||f||_2 * ||g||_2, vektor pendek b_1 hasil LLL memberikan g melalui gcd(f, b_1) dalam waktu polinomial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh dimensi kisi: untuk mencari faktor berderajat &lt;= m = 2 dari u = x - 3 mod 25 (d = 1), kisi berdimensi m + 1 = 3 dibentuk oleh [25, 0, 0], [-3, 1, 0], dan [0, -3, 1]. Latihan: berapa dimensi kisi LLL untuk mencari faktor berderajat &lt;= 5? Kunci: 6 dimensi.</p>
<h4>Batas Cakupan</h4>
<p>Kompleksitas O(n^12) dari metode LLL 1982 tergolong lambat di praktik sehingga digantikan oleh metode van Hoeij.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-08C, B38-09B; disempurnakan di B38-09D. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 16.4.</p>
</details>

<details>
<summary><h3>D. Algoritma van Hoeij untuk rekombinasi faktor cepat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami prinsip algoritma van Hoeij yang menjadikan faktorisasi Z[x] cepat dan kebal terhadap kasus Swinnerton-Dyer.</p>
<h4>Poin bahasan</h4>
<p>Vektor biner c in {0, 1}^r; jejak Newton / logaritmik derivatif faktor lokal mod p^k; penyusutan dimensi kisi dari derajat n ke jumlah faktor r.</p>
<h4>Definisi &amp; notasi</h4>
<p>Van Hoeij merepresentasikan himpunan bagian faktor lokal sebagai vektor biner c in {0, 1}^r. Setiap faktor lokal f_j menyumbang vektor jejak akar T_j mod p^k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena faktor sejati berkoefisien kecil memiliki jejak T = sum c_j T_j yang kecil terhadap modulus p^k, menjalankan LLL pada matriks identitas I_r yang ditempeli beberapa kolom jejak T_j mod p^k langsung menemukan vektor kombinasi biner c yang sah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila r = 4 faktor lokal memiliki nilai jejak mod 1000 berupa [312, 455, 688, 120], perhatikan 312 + 688 = 1000 ≡ 0 (mod 1000), sehingga kisi LLL segera mengisolasi vektor pendek (1, 0, 1, 0). Latihan: mengapa van Hoeij lebih cepat dari LLL 1982? Kunci: dimensi kisinya hanya r (jumlah faktor lokal), bukan derajat penuh n.</p>
<h4>Batas Cakupan</h4>
<p>Algoritma van Hoeij merupakan standar baku di sistem aljabar komputer modern (FLINT, Singular, Maple, Magma).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-09A, B38-09B; menutup bab faktorisasi Z[x]. Rujukan: van Hoeij (2002) / von zur Gathen &amp; Gerhard (2013), Bab 15.6.</p>
</details>

<details>
<summary><h3>E. Rekonstruksi bilangan rasional dari kongruensi modular</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah sisa modular u mod M menjadi bilangan rasional tunggal a/b dengan pembilang dan penyebut terbatas.</p>
<h4>Poin bahasan</h4>
<p>Masalah rekonstruksi rasional Wang; syarat ketunggalan 2*A*B &lt; M; eksekusi Euklides Diperluas pada (M, u) berhenti saat r_i &lt;= A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan M &gt; 1, u in {0, ..., M-1}, dan batas 2*A*B &lt; M. Terdapat paling banyak satu a/b in Q dengan gcd(a, b) = 1, |a| &lt;= A, 0 &lt; b &lt;= B sehingga a ≡ b * u (mod M).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan Algoritma Euklides Diperluas pada (r_0, r_1) = (M, u) dengan t_0 = 0, t_1 = 1. Berhenti pada r_i &lt;= A (atau floor(sqrt(M/2))). Ambil a = r_i, b = t_i (sesuaikan tanda b &gt; 0), dan uji |b| &lt;= B serta gcd(a, b) = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pulihkan a/b dengan batas &lt;= 10 dari u = 61 mod 211 (2*10*10 = 200 &lt; 211). Euklides pada (211, 61): 211 = 3*61 + 28 (t=-3); 61 = 2*28 + 5 &lt;= 10 (t = 1 - 2*(-3) = 7). Maka a/b = 5/7 (cek: 7*61 = 427 = 2*211 + 5). Latihan: pulihkan a/b dengan batas &lt;= 5 dari u = 34 mod 101. Kunci: 101=2*34+33 (t=-2), 34=1*33+1 (t=3), hasil 1/3.</p>
<h4>Batas Cakupan</h4>
<p>Jika gcd(b, M) != 1 atau 2*A*B &gt;= M, rekonstruksi dapat gagal atau mengembalikan kandidat tak valid.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03C, B38-04G; berguna di sistem linear simbolik. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 5.10.</p>
</details>

<details>
<summary><h3>F. Aplikasi rekonstruksi fungsi rasional Padé</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merekonstruksi fungsi rasional a(x)/b(x) dari sisa polinomial modulo m(x) melalui Algoritma Euklides Diperluas.</p>
<h4>Poin bahasan</h4>
<p>Syarat ketunggalan deg(a) &lt;= d_a, deg(b) &lt;= d_b dengan d_a + d_b &lt; deg(m); aproksiman Padé untuk m(x) = x^N; kaitan dengan Berlekamp-Massey.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan m, u in F[x] dengan deg(u) &lt; deg(m) dan d_a + d_b &lt; deg(m). Terdapat paling banyak satu a(x)/b(x) dengan gcd(a, b) = 1, deg(a) &lt;= d_a, deg(b) &lt;= d_b sedemikian sehingga a(x) ≡ b(x)*u(x) (mod m(x)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan Algoritma Euklides Diperluas pada (m(x), u(x)) dan berhenti pada langkah pertama saat deg(r_i) &lt;= d_a. Jika deg(t_i) &lt;= d_b dan gcd(r_i, t_i) = 1, kembalikan r_i(x) / t_i(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh Padé: u(x) = 1 + x + 2x^2 + 3x^3 mod x^4 (d_a = 1, d_b = 2, d_a + d_b = 3 &lt; 4). Diperoleh (1 - x - x^2)*(1 + x + 2x^2 + 3x^3) ≡ 1 (mod x^4), sehingga a(x) = 1 dan b(x) = 1 - x - x^2. Latihan: tentukan batas maksimal d_a jika m(x) = x^6 dan d_b = 2. Kunci: d_a &lt;= 3.</p>
<h4>Batas Cakupan</h4>
<p>Pada kasus degenerasi tabel Padé, gcd(r_i, t_i) != 1 dapat terjadi dan menandakan tidak adanya solusi pada derajat tepat tersebut.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-09E, B38-03E. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 5.7 &amp; 5.9.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Aritmetika Aljabar Eksak dan Isolasi Akar Riil</h2></summary>
<p><strong>Catatan:</strong> Membahas representasi bilangan aljabar tanpa pembulatan serta isolasi seluruh akar riil polinomial secara eksak menggunakan deret Sturm dan aturan tanda Descartes.</p>
<details>
<summary><h3>A. Medan perluasan aljabar sederhana F[x]/(m(x))</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun representasi kanonik bilangan aljabar dan melakukan operasi aritmetika eksak di F[x]/(m(x)).</p>
<h4>Poin bahasan</h4>
<p>Polinomial minimal monik tak tereduksi m(x) berderajat d; basis {1, alpha, ..., alpha^(d-1)}; inversi via Euklides Diperluas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika m in F[x] tak tereduksi berderajat d &gt;= 1, maka F[x]/(m(x)) adalah medan perluasan F(alpha) dengan alpha = x mod m. Setiap elemen disajikan secara unik sebagai polinomial berderajat kurang dari d dalam alpha.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penjumlahan dilakukan suku demi suku; perkalian dihitung dengan (u * v) rem m; pembagian u^(-1) dihitung lewat Algoritma Euklides Diperluas pada (u, m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q(sqrt(2)) = Q[x]/(x^2 - 2): (1 + 2x)(3 - x) mod (x^2 - 2) = -1 + 5x. Invers (1 + x) adalah -1 + x karena (1 + x)(-1 + x) = x^2 - 1 ≡ 1 (mod x^2 - 2). Latihan: hitung (a + 1)^3 di F_2[a]/(a^3 + a + 1). Kunci: a^2.</p>
<h4>Batas Cakupan</h4>
<p>Uji ketaktereduksian m(x) wajib dipastikan terlebih dahulu agar F[x]/(m(x)) tidak mengandung pembagi nol.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-03E, B38-08E; dasar B38-10B. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai aproksimasi desimal sqrt(2) ~ 1.4142 dalam uji kesamaan aljabar eksak.</p>
</details>

<details>
<summary><h3>B. Operasi eksak pada bilangan aljabar tanpa pembulatan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan akar riil tertentu dari konjugatnya serta menentukan tanda p(alpha) secara eksak.</p>
<h4>Poin bahasan</h4>
<p>Representasi (m(x), [a, b]) dengan tepat satu akar di [a, b]; pemisahan akar konjugat; penyempitan interval biseksi untuk uji tanda p(alpha).</p>
<h4>Definisi &amp; notasi</h4>
<p>Bilangan aljabar riil alpha direpresentasikan unik oleh (m(x), [a, b]) di mana m in Z[x] primitif tak tereduksi dan interval rasional [a, b] memuat tepat satu akar riil m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji tanda p(alpha): jika m | p maka 0; jika tidak, persempit [a, b] hingga p tidak berakar di [a, b], lalu evaluasi tanda p((a+b)/2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: (x^2 - 2, [1, 2]) menunjuk unik ke +sqrt(2), sedangkan (x^2 - 2, [-2, -1]) ke -sqrt(2). Karena m(3/2) = 1/4 &gt; 0 dan m(1) = -1 &lt; 0, maka +sqrt(2) berada di [1, 3/2] sehingga +sqrt(2) &lt; 3/2 secara eksak. Latihan: beri interval berlebar 1 untuk akar positif x^2 - 5. Kunci: [2, 3].</p>
<h4>Batas Cakupan</h4>
<p>Untuk akar kompleks, interval 1D digantikan oleh kotak persegi panjang di bidang kompleks.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-10A; bergantung pada B38-10C hingga B38-10E. Rujukan: Yap (2000).</p>
</details>

<details>
<summary><h3>C. Deret Sturm dan penghitungan jumlah akar riil pada interval</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun barisan Sturm untuk polinomial bebas kuadrat di Q[x] dan menghitung jumlah akar riil di (a, b].</p>
<h4>Poin bahasan</h4>
<p>Barisan Sturm f_0 = f, f_1 = f', f_{i+1} = -(f_{i-1} rem f_i); variasi tanda V(x); Teorema Sturm: jumlah akar = V(a) - V(b).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f bebas kuadrat, barisan Sturm didefinisikan oleh f_0 = f, f_1 = f', dan f_{i+1} = -(f_{i-1} rem f_i). Variasi tanda V(c) menghitung perubahan tanda berurutan pada (f_0(c), ..., f_k(c)) setelah membuang 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Teorema Sturm: jika a &lt; b bukan akar f, banyaknya akar riil f di (a, b] tepat sama dengan V(a) - V(b).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh pada f(x) = x^3 - 3x + 1: f_0 = x^3 - 3x + 1, f_1 = x^2 - 1 (dibagi faktor positif 3), f_2 = 2x - 1, f_3 = 3/4. Di x = -2: [-1, 3, -5, 3/4] -&gt; V(-2) = 3. Di x = 2: [3, 3, 3, 3/4] -&gt; V(2) = 0. Jumlah akar di (-2, 2] adalah 3 - 0 = 3. Latihan: hitung V(0) - V(2) untuk f yang sama. Kunci: V(0) = 2 (tanda +, -, -, +), sehingga ada 2 akar di (0, 2].</p>
<h4>Batas Cakupan</h4>
<p>Pembagian penyederhanaan koefisien pada barisan Sturm hanya boleh memakai skalar POSITIF agar variasi tanda tidak terbalik.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-05A, B38-03B; dibandingkan dengan Descartes di B38-10D. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 6.</p>
</details>

<details>
<summary><h3>D. Teorema aturan tanda Descartes dan transformasi Möbius</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung variasi tanda koefisien dan memetakan interval (a, b) ke (0, +inf) lewat transformasi Möbius.</p>
<h4>Poin bahasan</h4>
<p>Aturan tanda Descartes var(f); arti var(f) = 0 dan var(f) = 1; transformasi g(y) = (y + 1)^n * f((a*y + b)/(y + 1)).</p>
<h4>Definisi &amp; notasi</h4>
<p>Banyaknya akar riil positif f (beserta multiplisitas) adalah var(f) - 2k untuk suatu k &gt;= 0. Jika var(f) = 0 maka 0 akar positif; jika var(f) = 1 maka tepat 1 akar positif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji interval terbuka (a, b), bentuk g(y) = (y + 1)^n * f((a*y + b)/(y + 1)). Akar x in (a, b) berkorespondensi satu-ke-satu dengan akar y &gt; 0 dari g.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: uji (0, 1) untuk f(x) = x^3 - 3x + 1. Substitusi x = 1/(y+1) memberi g(y) = (y+1)^3 - 3(y+1)^2 + 1 = y^3 - 3y - 1. Koefisien [1, 0, -3, -1] memiliki var(g) = 1, membuktikan tepat satu akar riil di (0, 1). Latihan: berapa akar positif f(x) = x^4 + 2x^2 + 5x + 1? Kunci: var = 0, jadi 0 akar positif.</p>
<h4>Batas Cakupan</h4>
<p>Jika var(g) &gt;= 2, interval harus dibelah lagi pada metode biseksi hingga var turun ke 0 atau 1.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-10C; dasar VCA pada B38-10E. Rujukan: Collins &amp; Akritas (1976).</p>
</details>

<details>
<summary><h3>E. Metode biseksi eksak Vincent-Collins-Akritas (VCA)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan VCA pada polinomial bebas kuadrat di Z[x] untuk memisahkan seluruh akar riil ke dalam interval saling lepas.</p>
<h4>Poin bahasan</h4>
<p>Penskalaan akar ke (0, 1); uji transformasi Möbius; biseksi kiri 2^n f(x/2) dan kanan 2^n f((x+1)/2); pengujian titik tengah rasional.</p>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma VCA mengisolasi seluruh akar riil polinomial bebas kuadrat f in Z[x] ke dalam interval saling lepas yang masing-masing memuat tepat satu akar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada (0, 1): hitung var transformasi Möbius. Jika 0, buang; jika 1, kembalikan interval; jika &gt;= 2, uji f(1/2) == 0, lalu rekursi pada f_kiri(x) = 2^n f(x/2) dan f_kanan(x) = 2^n f((x+1)/2).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh transformasi kiri untuk f(x) = x^2 - 3x + 1 adalah f_kiri(x) = 4(x^2/4 - 3x/2 + 1) = x^2 - 6x + 4. Latihan: tuliskan f_kanan(x) = 2^2 f((x+1)/2) untuk f(x) = x^2 - 2. Kunci: 4((x+1)^2/4 - 2) = x^2 + 2x - 7.</p>
<h4>Batas Cakupan</h4>
<p>VCA wajib menerima masukan bebas kuadrat agar biseksi tidak berulang selamanya pada akar ganda.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-10D, B38-05C. Rujukan: Rouillier &amp; Zimmermann (2004).</p>
</details>

<details>
<summary><h3>F. Akar kompleks dan batas akar Cauchy atau Fujiwara</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung batas radius akar menggunakan ketaksamaan Cauchy dan Fujiwara.</p>
<h4>Poin bahasan</h4>
<p>Batas Cauchy 1 + max |a_i / a_n|; batas Fujiwara 2 * max |a_{n-k} / a_n|^(1/k); konversi ke 2^s untuk VCA.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap akar z in C dari f(x) = sum_{i=0}^n a_i x^i memenuhi |z| &lt;= 1 + max_{0 &lt;= i &lt; n} |a_i / a_n| (Cauchy) dan |z| &lt;= 2 * max_{1 &lt;= k &lt;= n} |a_{n-k} / a_n|^(1/k) (Fujiwara).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas dibulatkan ke atas menjadi 2^s, lalu x = 2^s * u memetakan seluruh akar positif ke (0, 1) dan akar negatif ditangani lewat f(-x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f(x) = x^3 - 1000, Cauchy memberi 1001 sedangkan Fujiwara memberi 2 * 1000^(1/3) = 20, jauh lebih ketat. Latihan: hitung batas Cauchy untuk 2x^3 - 6x + 4. Kunci: 1 + max(3, 2) = 4.</p>
<h4>Batas Cakupan</h4>
<p>Batas ini aman secara universal meskipun tidak selalu paling sempit untuk semua distribusi koefisien.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01B; inisialisasi B38-10E. Rujukan: Yap (2000).</p>
</details>

<details>
<summary><h3>G. Perbandingan representasi aljabar eksak versus aritmetika interval</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih strategi penyaring dua tahap (interval filter + fallback eksak) pada keputusan simbolik dan geometris.</p>
<h4>Poin bahasan</h4>
<p>Wrapping effect pada aritmetika interval; ketidakmampuan memutus tanda saat 0 in [l, u]; penyaringan bertingkat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aritmetika interval memelihara batas [x_low, x_high]. Jika 0 berada di luar interval, tanda ekspresi pasti benar; jika 0 in [l, u], keputusan ditunda ke aritmetika eksak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sistem CAS modern mengevaluasi ekspresi cepat dengan interval titik mengambang terlebih dahulu, dan hanya memanggil isolasi eksak VCA/Sturm saat interval ketidakpastian memuat 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: menguji kolinearitas tiga titik melalui determinan. Jika determinan != 0, interval cepat langsung memutuskan tanda; jika determinan tepat 0, setiap interval float selalu memuat 0 sehingga hanya komputasi eksak yang membuktikan nol sejati. Latihan: mengapa perbandingan |val| &lt; 1e-12 berbahaya? Kunci: dapat keliru menganggap akar yang sangat dekat sebagai akar ganda atau nol.</p>
<h4>Batas Cakupan</h4>
<p>Detail standar IEEE 754 tidak dibahas di sini; fokusnya adalah kebenaran logika keputusan simbolik.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-10B; menutup bagian univariat sebelum Bab 11. Rujukan: Yap (2000).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Polinomial Multivariat, Ideal, dan Varietas Afin</h2></summary>
<p><strong>Catatan:</strong> Membuka bagian kedua buku mengenai aljabar komputasional multivariat dengan memperkenalkan k[x_1, ..., x_n], notasi multi-indeks, ideal, varietas afin, dan masalah keanggotaan ideal.</p>
<details>
<summary><h3>A. Gelanggang k[x_1, ..., x_n] dan notasi multi-indeks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan polinomial multivariat dalam notasi multi-indeks dan menentukan derajat totalnya.</p>
<h4>Poin bahasan</h4>
<p>Monom x^alpha = x_1^(alpha_1) * ... * x_n^(alpha_n); derajat total |alpha| = sum alpha_i; mengapa k[x, y] bukan PID.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk alpha in Z_{&gt;=0}^n, monom x^alpha memiliki derajat total |alpha| = sum_{i=1}^n alpha_i. Polinomial f adalah jumlah berhingga sum a_alpha x^alpha dengan a_alpha in k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n &gt;= 2, k[x_1, ..., x_n] bukan PID dan tidak memiliki pembagian Euklides tunggal tanpa urutan monomial tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x, y, z]: suku 3x^2 y - 5y z^3 + 7 memiliki multi-indeks (2,1,0), (0,1,3), dan (0,0,0) dengan derajat total 4. Latihan: tuliskan multi-indeks 4x^3 z - 2y^2 dalam urutan (x, y, z). Kunci: (3, 0, 1) dan (0, 2, 0).</p>
<h4>Batas Cakupan</h4>
<p>Koefisien diasumsikan berada di medan k.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01A, B38-01D; fondasi Bab 12-20. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 1.1.</p>
<h4>Kesalahan umum</h4>
<p>Memperlakukan k[x, y] seolah-olah PID dengan mencari GCD tunggal untuk ideal &lt;x, y&gt;.</p>
</details>

<details>
<summary><h3>B. Ideal polinomial dan kombinasi polinomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah suatu polinomial merupakan kombinasi polinomial dari pembangkit ideal.</p>
<h4>Poin bahasan</h4>
<p>Syarat subhimpunan ideal; pembangkit &lt;f_1, ..., f_s&gt;; kesamaan ideal pada pembangkit yang berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal I subseteq k[x_1, ..., x_n] tertutup terhadap penjumlahan dan perkalian dengan sebarang h in k[x_1, ..., x_n]. Ideal &lt;f_1, ..., f_s&gt; berisi semua sum h_i f_i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dua himpunan pembangkit berbeda dapat membangkitkan ideal yang persis sama, seperti &lt;x + y, x - y&gt; = &lt;x, y&gt; di Q[x, y].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f = x^2 - y^2 berada di I = &lt;x - y, x + z&gt; karena x^2 - y^2 = (x + y)(x - y) + 0*(x + z). Latihan: tunjukkan &lt;2x^2 + 3y^2 - 11, x^2 - y^2 - 3&gt; = &lt;x^2 - 4, y^2 - 1&gt;. Kunci: kurangkan 2 kali persamaan kedua dari persamaan pertama untuk mendapat 5(y^2 - 1).</p>
<h4>Batas Cakupan</h4>
<p>Pengali h_i adalah polinomial di k[x_1, ..., x_n], bukan sekadar konstanta.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-11A; dilanjutkan ke B38-11C. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 1.4.</p>
</details>

<details>
<summary><h3>C. Varietas afin dan himpunan nol bersama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan varietas afin sistem polinomial dan membuktikan ketergantungannya hanya pada ideal.</p>
<h4>Poin bahasan</h4>
<p>Definisi V(f_1, ..., f_s) subseteq k^n; sifat &lt;f_1, ..., f_s&gt; = &lt;g_1, ..., g_t&gt; =&gt; V(f) = V(g); ketergantungan pada medan k.</p>
<h4>Definisi &amp; notasi</h4>
<p>Varietas afin V(f_1, ..., f_s) adalah himpunan semua titik (a_1, ..., a_n) in k^n di mana seluruh f_i bernilai nol secara bersamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mengganti pembangkit ideal dengan pembangkit lain dari ideal yang sama (misalnya basis Gröbner) menjaga himpunan solusi V(I) tetap identik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: V(x^2 + y^2 - 1, y - 1) = V(x^2, y - 1) = {(0, 1)} di R^2. Latihan: bandingkan V(x^2 + y^2 + 1) di R^2 dan C^2. Kunci: kosong di R^2, tak hingga di C^2.</p>
<h4>Batas Cakupan</h4>
<p>Dua ideal berbeda dapat menghasilkan varietas sama (V(x) = V(x^2)), yang dijelaskan lebih lanjut oleh Nullstellensatz.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-11B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 1.2.</p>
</details>

<details>
<summary><h3>D. Masalah keanggotaan ideal sebagai analog sistem persamaan linear</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan masalah f in &lt;f_1, ..., f_s&gt; dan menjelaskan mengapa pembagian linear atau evaluasi titik tidak cukup.</p>
<h4>Poin bahasan</h4>
<p>Ideal Membership Problem; kasus linear (RREF sebagai basis Gröbner); pembatalan suku berderajat tinggi pada h_i f_i.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan f dan f_1, ..., f_s, tentukan apakah f in &lt;f_1, ..., f_s&gt; dan temukan h_i sehingga f = sum h_i f_i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada kasus linear, eliminasi Gauss (RREF) langsung menyelesaikan keanggotaan ideal; pada kasus non-linear, pembatalan suku berderajat tinggi membuat batas derajat h_i tidak sederhana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x bernilai 0 di setiap akar x^2 = 0, namun x tidak berada dalam &lt;x^2&gt;. Latihan: mengapa tidak cukup membatasi deg(h_i) &lt;= deg(f)? Kunci: suku tinggi h_1 f_1 dan h_2 f_2 dapat saling meniadakan sehingga derajat hasilnya turun.</p>
<h4>Batas Cakupan</h4>
<p>Kompleksitas terburuk keanggotaan ideal umum dapat mencapai ganda-eksponensial.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-11B, B38-11C; dijawab di Bab 14 dan 18. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.1.</p>
</details>

<details>
<summary><h3>E. Kamus awal aljabar dan geometri</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan operasi antar-ideal menjadi operasi antar-varietas dan mendefinisikan ideal pelenyap I(V).</p>
<h4>Poin bahasan</h4>
<p>V(I + J) = V(I) irisan V(J); V(I * J) = V(I irisan J) = V(I) gabungan V(J); ideal pelenyap I(V).</p>
<h4>Definisi &amp; notasi</h4>
<p>Berlaku V(I + J) = V(I) intersect V(J) dan V(I * J) = V(I intersect J) = V(I) union V(J). Ideal pelenyap I(V) memuat semua polinomial yang lenyap di seluruh titik V.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kamus aljabar-geometri membalik arah inklusi: I subseteq J =&gt; V(J) subseteq V(I).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x, y]: V(&lt;x&gt; + &lt;y&gt;) = V(&lt;x, y&gt;) = {(0,0)}, sedangkan V(&lt;x&gt; * &lt;y&gt;) = V(&lt;xy&gt;) adalah gabungan kedua sumbu koordinat. Latihan: tuliskan I({(2, -3)}) di R^2. Kunci: &lt;x - 2, y + 3&gt;.</p>
<h4>Batas Cakupan</h4>
<p>Bijeksi penuh antara ideal radikal dan varietas menuntut medan k tertutup aljabar (Bab 18).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-11C. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 4.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Urutan Monomial dan Sifat Pengurutan Baik</h2></summary>
<p><strong>Catatan:</strong> Menetapkan aturan pengurutan total pada himpunan semua monom x^alpha agar suku pemimpin terdefinisi tunggal dan pembagian multivariat selalu berhenti.</p>
<details>
<summary><h3>A. Aksioma urutan monomial total dan kompatibel perkalian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi apakah suatu aturan pembandingan eksponen memenuhi ketiga aksioma urutan monomial.</p>
<h4>Poin bahasan</h4>
<p>Urutan total; kompatibilitas penjumlahan alpha &gt; beta =&gt; alpha + gamma &gt; beta + gamma; well-ordering.</p>
<h4>Definisi &amp; notasi</h4>
<p>Urutan monomial &gt; pada Z_{&gt;=0}^n adalah urutan total yang kompatibel terhadap penjumlahan dan bersifat well-ordering (setiap himpunan bagian tak-kosong memiliki elemen terkecil).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kombinasi kompatibilitas dan well-ordering memaksa semua monom memenuhi alpha &gt;= (0, ..., 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: membandingkan selisih alpha_1 - alpha_2 melanggar well-ordering karena (0,1) &lt; (0,0). Latihan: jika x^alpha &gt; x^beta, apakah pasti |alpha| &gt;= |beta|? Kunci: tidak, pada lex (x &gt; y) berlaku x &gt; y^5.</p>
<h4>Batas Cakupan</h4>
<p>Well-ordering adalah jaminan utama terminasi algoritma pembagian dan Buchberger.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-11A; dilanjutkan ke B38-12B-D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai urutan parsial keterbagian monom sebagai urutan monomial, padahal ia tidak total.</p>
</details>

<details>
<summary><h3>B. Urutan leksikografis murni atau lex</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengurutkan suku polinomial menggunakan lex dan memahami sifat eliminasinya.</p>
<h4>Poin bahasan</h4>
<p>Entri tak-nol paling kiri dari alpha - beta positif; prioritas x_1 &gt; ... &gt; x_n; kegunaan eliminasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam urutan lex (x_1 &gt; ... &gt; x_n), alpha &gt;_lex beta jika entri tak-nol pertama dari kiri pada alpha - beta bernilai positif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap monom yang memuat x_1 lebih besar daripada seluruh polinomial di k[x_2, ..., x_n].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (x &gt; y &gt; z): x*y^2*z = (1,2,1) &gt;_lex y^5*z^4 = (0,5,4) karena selisih (1,-3,-3) berentri kiri +1. Latihan: urutkan x^2*y, x^2*z, x*y^3, y^10 dalam lex. Kunci: x^2*y &gt; x^2*z &gt; x*y^3 &gt; y^10.</p>
<h4>Batas Cakupan</h4>
<p>Lex menghasilkan basis Gröbner berukuran terbesar dan paling lambat dihitung langsung.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12A. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.2.</p>
</details>

<details>
<summary><h3>C. Urutan leksikografis berderajat atau grlex</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengurutkan monom memakai grlex dan membandingkannya dengan lex.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan |alpha| &gt; |beta| terlebih dahulu; pemecah seri memakai lex.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam grlex, alpha &gt;_grlex beta jika |alpha| &gt; |beta|, atau |alpha| = |beta| dan alpha &gt;_lex beta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Grlex memastikan monom berderajat total lebih tinggi selalu mendominasi monom berderajat lebih rendah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (x &gt; y &gt; z): y^5*z^4 (deg 9) &gt;_grlex x*y^2*z (deg 4). Untuk derajat 3 sama, x^2*z = (2,0,1) &gt;_grlex x*y^2 = (1,2,0). Latihan: urutkan 4xy^2z, 4z^2, -5x^3, 7x^2z^2 dalam grlex. Kunci: 7x^2z^2, 4xy^2z, -5x^3, 4z^2.</p>
<h4>Batas Cakupan</h4>
<p>Untuk n = 2 peubah, grlex identik dengan grevlex.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.2.</p>
</details>

<details>
<summary><h3>D. Urutan leksikografis terbalik berderajat atau grevlex</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengurutkan monom dengan grevlex dan menjelaskan keunggulan komputasionalnya.</p>
<h4>Poin bahasan</h4>
<p>|alpha| &gt; |beta|, atau |alpha| = |beta| dengan entri tak-nol paling KANAN dari alpha - beta NEGATIF.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam grevlex, alpha &gt;_grevlex beta jika |alpha| &gt; |beta|, atau |alpha| = |beta| dan entri tak-nol paling kanan dari alpha - beta bernilai negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Grevlex menghindari kemunculan peubah terakhir x_n pada suku pemimpin, menjaga derajat antara dan ukuran basis tetap kompak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (x &gt; y &gt; z): bandingkan x*y^2 = (1,2,0) dan x^2*z = (2,0,1) (keduanya deg 3). Selisih (-1, 2, -1) berentri paling kanan -1 &lt; 0, sehingga x*y^2 &gt;_grevlex x^2*z (berlawanan dengan grlex!). Latihan: urutkan y^4, x^3*z, x*y^2*z dalam grevlex. Kunci: y^4 &gt; x^3*z &gt; x*y^2*z.</p>
<h4>Batas Cakupan</h4>
<p>Untuk eliminasi, hitung grevlex dahulu lalu konversi ke lex memakai FGLM (Bab 17).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12C. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.2.</p>
</details>

<details>
<summary><h3>E. Representasi matriks untuk urutan monomial umum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun matriks bobot M berentri non-negatif untuk mendefinisikan urutan monomial umum dan urutan eliminasi blok.</p>
<h4>Poin bahasan</h4>
<p>Teorema Robbiano; matriks lex, grlex, grevlex; urutan produk / blok untuk eliminasi himpunan peubah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menurut Teorema Robbiano, setiap urutan monomial dapat dinyatakan oleh matriks A berukuran n x n berperingkat penuh sehingga alpha &gt;_A beta jika dan hanya jika A*alpha &gt;_lex A*beta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan grevlex 3 peubah diwakili matriks [[1,1,1],[1,1,0],[1,0,0]]. Urutan blok eliminasi memadukan dua matriks grevlex sebagai blok diagonal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk (1,2,0) dan (2,0,1), matriks grevlex memetakan ke (3,3,1) dan (3,2,2), sehingga (1,2,0) &gt; (2,0,1). Latihan: susun baris pertama matriks blok eliminasi {x, y} atas {z, w}. Kunci: [1, 1, 0, 0].</p>
<h4>Batas Cakupan</h4>
<p>Baris pertama dengan entri negatif melanggar well-ordering.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12A hingga D. Rujukan: Robbiano (1985).</p>
</details>

<details>
<summary><h3>F. Sifat well-ordering dan ketiadaan rantai turun tak hingga</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan prinsip ketiadaan rantai turun tak hingga untuk membuktikan terminasi algoritma reduksi.</p>
<h4>Poin bahasan</h4>
<p>Descending Chain Condition (DCC); bukti ekuivalensi well-ordering; implikasi pada langkah reduksi lt(r_new) &lt; lt(r_old).</p>
<h4>Definisi &amp; notasi</h4>
<p>Urutan total &gt; adalah well-ordering jika dan hanya jika tidak ada barisan menurun tegas tak hingga alpha(1) &gt; alpha(2) &gt; ... di Z_{&gt;=0}^n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setiap algoritma yang terus menurunkan monom pemimpin sisa dalam urutan &gt; dijamin berhenti dalam langkah berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: meski di lex (x &gt; y) berlaku x &gt; y^100 &gt; y^99 &gt; ... &gt; y &gt; 1, rantai di sebelah kanan y^100 tetap berhingga. Latihan: buat rantai turun 5 langkah di grevlex dari x*y^2. Kunci: x*y^2 &gt; x*y*z &gt; x*z^2 &gt; y^2 &gt; y.</p>
<h4>Batas Cakupan</h4>
<p>Terminasi berhingga tidak menjamin jumlah langkah kecil; pada lex lompatan derajat bisa besar.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12A; dasar pembuktian Bab 14. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.2.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Ideal Suku Pemimpin dan Lema Dickson</h2></summary>
<p><strong>Catatan:</strong> Mempelajari ideal monomial &lt;lt(I)&gt;, membuktikan Lema Dickson, serta menurunkan Teorema Basis Hilbert sebagai jaminan eksistensi basis Gröbner.</p>
<details>
<summary><h3>A. Suku pemimpin, monom pemimpin, dan koefisien pemimpin multivariat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan lc(f), lm(f), dan lt(f) suatu polinomial terhadap urutan monomial yang ditetapkan.</p>
<h4>Poin bahasan</h4>
<p>Definisi multideg(f), lc(f), lm(f), lt(f); sifat perkalian lt(f*g) = lt(f)*lt(g).</p>
<h4>Definisi &amp; notasi</h4>
<p>Terhadap urutan &gt;, multideg(f) adalah eksponen maksimum suku tak-nol f; lc(f) koefisiennya; lm(f) = x^(multideg(f)); dan lt(f) = lc(f)*lm(f).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atas medan k berlaku lt(f * g) = lt(f) * lt(g) dan multideg(f * g) = multideg(f) + multideg(g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh untuk f = 4x*y^2*z + 4z^2 - 5x^3 + 7x^2*z^2 (x &gt; y &gt; z): lex memberi -5x^3, grlex memberi 7x^2*z^2, grevlex memberi 4x*y^2*z. Latihan: tentukan lt(3x^2 - y^3) pada lex dan grlex. Kunci: 3x^2 (lex) dan -y^3 (grlex).</p>
<h4>Batas Cakupan</h4>
<p>Notasi lt(f) selalu terikat pada urutan monomial yang dipilih.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12B-D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.2.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara lm(f) tanpa koefisien dan lt(f) dengan koefisien.</p>
</details>

<details>
<summary><h3>B. Ideal suku pemimpin lt(I) yang dibangkitkan seluruh anggota I</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa &lt;lt(f_1), ..., lt(f_s)&gt; dapat lebih kecil daripada &lt;lt(I)&gt;.</p>
<h4>Poin bahasan</h4>
<p>Definisi &lt;lt(I)&gt;; inklusi &lt;lt(f_1), ..., lt(f_s)&gt; subseteq &lt;lt(I)&gt;; munculnya suku pemimpin baru akibat pembatalan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal suku pemimpin &lt;lt(I)&gt; dibangkitkan oleh semua lt(f) untuk setiap f tak-nol di I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Meskipun &lt;lt(f_1), ..., lt(f_s)&gt; subseteq &lt;lt(I)&gt;, kombinasi polinomial dalam I dapat membatalkan suku pemimpin tertinggi dan memunculkan monom baru di luar ideal pembangkit awal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (grlex, x &gt; y): untuk I = &lt;x^3 - 2xy, x^2y - 2y^2 + x&gt;, kombinasi y*f_1 - x*f_2 = -x^2 berada di I, padahal x^2 tidak habis dibagi x^3 maupun x^2*y. Latihan: pada I = &lt;xy + 1, x - y&gt;, cari suku pemimpin baru dari kombinasi kedua pembangkit. Kunci: (xy+1) - y(x-y) = y^2 + 1 memiliki lt = y^2 di luar &lt;xy, x&gt;.</p>
<h4>Batas Cakupan</h4>
<p>Celah inilah yang menuntut konstruksi basis Gröbner.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-13A, B38-11B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.5.</p>
</details>

<details>
<summary><h3>C. Tangga eksponen dan pembatalan suku pemimpin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan diagram tangga eksponen untuk mendeteksi monom di luar &lt;lt(f_1), ..., lt(f_s)&gt;.</p>
<h4>Poin bahasan</h4>
<p>Keterbagian x^alpha | x^beta jika dan hanya jika alpha &lt;= beta komponen demi komponen; diagram tangga 2D.</p>
<h4>Definisi &amp; notasi</h4>
<p>Monom x^beta berada dalam &lt;x^alpha&gt; jika dan hanya jika beta_i &gt;= alpha_i untuk semua i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembatalan suku pemimpin menghasilkan titik monom baru di kuadran kosong yang mendekati titik asal tangga eksponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk &lt;x^2, xy&gt; di Z_{&gt;=0}^2, seluruh sumbu-y (0, j) serta titik (1, 0) berada di luar tangga. Latihan: sebutkan 3 monom berderajat &lt;= 2 di luar &lt;x^2, xy&gt;. Kunci: 1, x, y, y^2.</p>
<h4>Batas Cakupan</h4>
<p>Lema Dickson menjamin tangga eksponen selalu berhenti berubah setelah langkah berhingga.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-13B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.4.</p>
</details>

<details>
<summary><h3>D. Ideal monomial dan Lema Dickson untuk pembangkit berhingga</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan basis minimal suatu ideal monomial dan membuktikan Lema Dickson.</p>
<h4>Poin bahasan</h4>
<p>Keanggotaan ideal monomial; Lema Dickson (induksi atas n); ketunggalan basis minimal ideal monomial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lema Dickson: setiap ideal monomial I = &lt;x^alpha | alpha in A&gt; subseteq k[x_1, ..., x_n] dapat dibangkitkan oleh himpunan bagian berhingga dari A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Polinomial f berada dalam ideal monomial J jika dan hanya jika setiap suku f habis dibagi oleh paling sedikit satu monom pembangkit J.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: A = {x^i y^j | i + 2j &gt;= 6} memiliki himpunan pembangkit tak hingga, namun dibangkitkan secara minimal oleh 4 monom saja: &lt;y^3, x^2*y^2, x^4*y, x^6&gt;. Latihan: cari pembangkit minimal untuk {x^i y^j | i &gt;= 1 dan j &gt;= 1, atau i &gt;= 3}. Kunci: &lt;xy, x^3&gt;.</p>
<h4>Batas Cakupan</h4>
<p>Lema Dickson hanya berlaku langsung untuk ideal monomial sebelum diperluas ke ideal umum oleh Teorema Basis Hilbert.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-13C; fondasi B38-13E. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.4.</p>
</details>

<details>
<summary><h3>E. Teorema Basis Hilbert dan sifat Noetherian gelanggang polinomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan keberadaan basis Gröbner berhingga untuk setiap ideal di k[x_1, ..., x_n].</p>
<h4>Poin bahasan</h4>
<p>Bukti konstruktif Hilbert melalui &lt;lt(I)&gt;; setiap ideal memiliki basis Gröbner berhingga; ACC pada k[x_1, ..., x_n].</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Basis Hilbert: setiap ideal I subseteq k[x_1, ..., x_n] mempunyai himpunan pembangkit berhingga (dan khusus: mempunyai basis Gröbner berhingga).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena &lt;lt(I)&gt; adalah ideal monomial, Lema Dickson memberi g_1, ..., g_s in I sehingga &lt;lt(g_1), ..., lt(g_s)&gt; = &lt;lt(I)&gt;. Pembagian f in I oleh {g_1, ..., g_s} wajib bersisa 0 sehingga I = &lt;g_1, ..., g_s&gt;.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh implikasi ACC: setiap barisan menaik ideal monomial &lt;lt(G_0)&gt; subsetneq &lt;lt(G_1)&gt; subsetneq ... harus berhenti dalam langkah berhingga. Latihan: apakah sistem tak hingga {x^k + y^k - 1 = 0 | k &gt;= 1} ekuivalen dengan sistem berhingga? Kunci: ya, menurut Teorema Basis Hilbert.</p>
<h4>Batas Cakupan</h4>
<p>Teorema ini hanya berlaku untuk jumlah peubah n yang berhingga.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-13D; menjamin terminasi Buchberger di Bab 16. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.5.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Algoritma Pembagian Multivariat dan Bentuk Normal</h2></summary>
<p><strong>Catatan:</strong> Merumuskan pembagian multivariat atas tupel pembagi terurut, menyingkap ketergantungan sisa pada urutan pembagi, dan mendefinisikan basis Gröbner untuk memulihkan ketunggalan sisa.</p>
<details>
<summary><h3>A. Langkah reduksi dasar atas himpunan pembagi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan satu langkah reduksi multivariat yang sah dan memeriksa penurunan multiderajat.</p>
<h4>Poin bahasan</h4>
<p>Syarat lt(g) | t; top-reduction vs tail-reduction; penurunan tegas multiderajat saat top-reduction.</p>
<h4>Definisi &amp; notasi</h4>
<p>Suku t dari f dapat direduksi oleh g != 0 jika lm(g) membagi monom t, menghasilkan f' = f - (t / lt(g)) * g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat t = lt(f), reduksi memastikan multideg(f') &lt; multideg(f).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (lex, x &gt; y): reduksi x^2*y + x*y^2 + y^2 oleh g = x*y - 1 memberi (x^2*y + x*y^2 + y^2) - x(x*y - 1) = x*y^2 + x + y^2. Latihan: kurangi 2x^2*y + 3x oleh x*y + 1. Kunci: x.</p>
<h4>Batas Cakupan</h4>
<p>Suku yang tidak habis dibagi tidak boleh dibuang, melainkan dipindahkan ke akumulator sisa r.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-13A, B38-12F. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan reduksi begitu lt(p) gagal dibagi tanpa memeriksa atau memindahkan suku tail.</p>
</details>

<details>
<summary><h3>B. Algoritma pembagian multivariat dengan tupel pembagi terurut</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan algoritma pembagian multivariat dan memverifikasi syarat sisa tereduksi.</p>
<h4>Poin bahasan</h4>
<p>Inisialisasi p = f, q_i = 0, r = 0; pemeriksaan berurutan f_1, ..., f_s; invarian multideg(f) &gt;= multideg(q_i f_i).</p>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma menghasilkan q_1, ..., q_s, r sehingga f = sum q_i f_i + r dan tidak ada suku di r yang habis dibagi lt(f_i) mana pun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika ada i terkecil sehingga lt(f_i) | lt(p), kurangkan lt(p)/lt(f_i) * f_i dari p dan tambahkan ke q_i; jika tidak ada, pindahkan lt(p) ke r.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (lex, x &gt; y): bagi x^2*y + x*y^2 + y^2 oleh (x*y - 1, y^2 - 1) menghasilkan q_1 = x + y, q_2 = 1, dan r = x + y + 1. Latihan: bagi x*y^2 - x oleh (x*y + 1, y^2 - 1). Kunci: q_1 = y, q_2 = 0, r = -x - y.</p>
<h4>Batas Cakupan</h4>
<p>Keluaran r bergantung pada urutan tupel F kecuali F adalah basis Gröbner.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-14A, B38-12F. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.3.</p>
</details>

<details>
<summary><h3>C. Ketergantungan sisa pada urutan pembagi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa menukar urutan pembagi dapat mengubah sisa dari tak-nol menjadi nol.</p>
<h4>Poin bahasan</h4>
<p>Contoh kontradiksi (xy + 1, y^2 - 1) vs (y^2 - 1, xy + 1); alasan &lt;lt(F)&gt; != &lt;lt(I)&gt;.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada pembagi non-Gröbner F, sisa r = rem(f, F) bergantung pada urutan elemen F, dan r != 0 tidak menjamin f di luar &lt;F&gt;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika penukaran urutan memberi dua sisa berbeda r_1 != r_2, selisihnya r_1 - r_2 merupakan anggota tak-nol ideal yang suku pemimpinnya gagal dibagi oleh lt(f_i) mana pun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (lex, x &gt; y): f = x*y^2 - x dibagi (x*y + 1, y^2 - 1) memberi r = -x - y, namun dibagi (y^2 - 1, x*y + 1) memberi r = 0! Latihan: tulis -x - y sebagai kombinasi di I. Kunci: x(y^2 - 1) - y(x*y + 1) = -x - y.</p>
<h4>Batas Cakupan</h4>
<p>Masalah ini diselesaikan tuntas oleh basis Gröbner pada B38-14E.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-14B, B38-13B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.3.</p>
</details>

<details>
<summary><h3>D. Bentuk normal dan ketidakunikan pada basis sebarang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan bentuk normal relatif terhadap himpunan F dari bentuk normal kanonik konfluen.</p>
<h4>Poin bahasan</h4>
<p>Relasi reduksi -&gt;_F; sifat Noetherian vs konfluen (Church-Rosser); dua jalur reduksi berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial r adalah bentuk normal terhadap F jika tidak ada sukunya yang dapat direduksi oleh F. Sifat konfluen berarti setiap jalur reduksi dari f menuju bentuk normal tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi multivariat selalu berhenti (Noetherian), tetapi hanya konfluen jika F adalah basis Gröbner.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: F = {xy - 1, x - y} mereduksi xy + 1 menjadi 2 (pakai xy - 1) atau y^2 + 1 (pakai x - y), dua bentuk normal berbeda. Latihan: apa selisih kedua bentuk normal tersebut? Kunci: y^2 - 1 in &lt;F&gt;.</p>
<h4>Batas Cakupan</h4>
<p>Konfluen lokal ekuivalen dengan lenyapnya sisa S-polinomial (Bab 15).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-14C. Rujukan: Buchberger (2001).</p>
</details>

<details>
<summary><h3>E. Definisi basis Gröbner melalui ideal suku pemimpin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan basis Gröbner dan menguji apakah himpunan sederhana memenuhi syarat &lt;lt(G)&gt; = &lt;lt(I)&gt;.</p>
<h4>Poin bahasan</h4>
<p>Definisi &lt;lt(G)&gt; = &lt;lt(I)&gt;; akibat I = &lt;G&gt;; ketergantungan pada urutan &gt;.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subhimpunan berhingga G = {g_1, ..., g_t} subseteq I adalah basis Gröbner bagi I terhadap &gt; jika &lt;lt(g_1), ..., lt(g_t)&gt; = &lt;lt(I)&gt;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara ekuivalen, untuk setiap f in I tak-nol, lt(f) habis dibagi oleh lt(g_i) untuk minimal satu g_i in G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: {x*y + 1, y^2 - 1} bukan basis Gröbner (lex) karena lt(-x-y) = -x tidak terbagi oleh x*y maupun y^2; sedangkan {x + y, y^2 - 1} adalah basis Gröbner. Latihan: apakah setiap ideal utama &lt;f&gt; memiliki {f} sebagai basis Gröbner? Kunci: ya, untuk semua urutan monomial.</p>
<h4>Batas Cakupan</h4>
<p>Basis Gröbner selalu ada menurut Teorema Basis Hilbert, namun bergantung pada urutan monomial.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-13B, B38-13E; menuju B38-14F. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.5.</p>
</details>

<details>
<summary><h3>F. Ketunggalan sisa atau bentuk normal terhadap basis Gröbner</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ketunggalan bentuk normal NF_G(f) dan memakainya untuk uji keanggotaan ideal.</p>
<h4>Poin bahasan</h4>
<p>Teorema Ketunggalan Sisa; bukti kontradiksi r_1 - r_2 in I; kriteria f in I &lt;=&gt; NF_G(f) = 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis Gröbner G bagi I, setiap f memiliki bentuk normal tunggal r = NF_G(f) dengan f - r in I dan tidak ada suku r yang terbagi oleh lt(g_i) mana pun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena r_1 - r_2 in I dan tidak ada sukunya yang terbagi oleh lt(G), haruslah r_1 - r_2 = 0. Jadi f in I jika dan hanya jika NF_G(f) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan G = {x + y, y^2 - 1} (lex), membagi x*y^2 - x dalam urutan mana pun selalu bersisa 0, sedangkan NF_G(x^2 + y^2) = 2 != 0. Latihan: uji keanggotaan x^3 + y^3 pada I = &lt;x + y, y^2 - 1&gt;. Kunci: x^3 + y^3 -&gt; -y^3 + y^3 = 0, jadi anggota I.</p>
<h4>Batas Cakupan</h4>
<p>Hasil bagi q_i tidak dijamin tunggal; hanya sisa r = NF_G(f) yang tunggal.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-14E; dasar Bab 18. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.6.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Polinomial-S dan Kriteria Buchberger</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan polinomial-S untuk membatalkan suku pemimpin pasangan pembangkit dan membuktikan Kriteria Buchberger sebagai syarat perlu dan cukup basis Gröbner.</p>
<details>
<summary><h3>A. Pembatalan suku pemimpin dua polinomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi potensi pembatalan suku pemimpin antara dua polinomial dan mencari kelipatan terkecilnya.</p>
<h4>Poin bahasan</h4>
<p>Penyelarasan dua suku pemimpin menggunakan kelipatan persekutuan; munculnya suku baru berderajat lebih rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika f, g in I tak-nol, kombinasi m_1 * f - m_2 * g (dengan m_1, m_2 suku tunggal) membatalkan suku pemimpin apabila lt(m_1 * f) = lt(m_2 * g).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pembatalan terkecil terjadi ketika monom hasil kali adalah kelipatan persekutuan terkecil lcm(lm(f), lm(g)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (grlex, x &gt; y): untuk f = x^3 - 2xy dan g = x^2*y - 2y^2 + x, lcm(x^3, x^2*y) = x^3*y. Maka y*f - x*g = -x^2, memunculkan lt = -x^2. Latihan: cari pengali minimal untuk membatalkan lt(x*y^2 + 1) dan lt(x^2*y - 3). Kunci: pengali x dan y.</p>
<h4>Batas Cakupan</h4>
<p>Pembatalan hanya terjadi untuk kombinasi dua atau lebih suku; satu polinomial tunggal tidak pernah membatalkan dirinya sendiri.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-13B; diformalkan menjadi polinomial-S di B38-15B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan f dengan seluruh lm(g) alih-alih lcm(lm(f), lm(g))/lm(f), yang menghasilkan faktor persekutuan berlebih.</p>
</details>

<details>
<summary><h3>B. Definisi polinomial-S menggunakan kelipatan persekutuan terkecil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung polinomial-S S(f, g) dari dua polinomial tak-nol terhadap urutan monomial yang ditetapkan.</p>
<h4>Poin bahasan</h4>
<p>Definisi x^gamma = lcm(lm(f), lm(g)); rumus S(f, g) = (x^gamma / lt(f))*f - (x^gamma / lt(g))*g; pembatalan wajib suku pemimpin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan f, g != 0 dan x^gamma = lcm(lm(f), lm(g)) dengan gamma_i = max(alpha_i, beta_i). Polinomial-S didefinisikan sebagai S(f, g) = (x^gamma / lt(f))*f - (x^gamma / lt(g))*g.</p>
<h4>Rumus &amp; prosedur</h4>
<p>S(f, g) selalu berada di &lt;f, g&gt; dan memiliki multiderajat tegas lebih kecil daripada gamma.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (grlex, x &gt; y): f = x^3*y - 2x^2*y^2 + x, g = 3x^4 - y. lcm(x^3*y, x^4) = x^4*y. Maka S(f, g) = x*f - (y/3)*g = (x^4*y - 2x^3*y^2 + x^2) - (x^4*y - (1/3)y^2) = -2x^3*y^2 + x^2 + (1/3)y^2. Latihan: hitung S(x*y + 1, y^2 - 1) dalam lex (x &gt; y). Kunci: lcm = x*y^2, S = y(xy+1) - x(y^2-1) = x + y.</p>
<h4>Batas Cakupan</h4>
<p>Nilai S(f, g) bergantung pada urutan monomial karena lt(f) dan lt(g) bergantung pada urutan tersebut.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-15A, B38-13A; inti teorema B38-15D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.6.</p>
</details>

<details>
<summary><h3>C. Relasi kombinasi syzygy dalam pembatalan suku pemimpin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami mengapa setiap pembatalan multiderajat dalam kombinasi ideal dapat diuraikan atas S-polinomial pasangan.</p>
<h4>Poin bahasan</h4>
<p>Kombinasi bertingkat sum c_i x^(alpha(i)) g_i dengan multiderajat seragam delta; Lema Pembatalan; konsep syzygy suku pemimpin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika sum_{i=1}^s c_i g_i memiliki multideg(g_i) = delta yang sama untuk semua i, tetapi multideg(sum c_i g_i) &lt; delta, maka sum c_i g_i adalah kombinasi linear atas k dari S(g_j, g_l).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Lema ini menjamin bahwa tidak ada 'pembatalan tersembunyi' tiga-arah atau lebih yang tidak tertangkap oleh S-polinomial berpasangan S(g_j, g_l).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila c_1 g_1 + c_2 g_2 + c_3 g_3 membatalkan suku pemimpin x^delta, kita menulisnya secara teleskopik melalui pasangan berurutan S(g_1, g_2) dan S(g_2, g_3). Latihan: mengapa uji pasangan 2-ke-2 cukup tanpa perlu 'triple S-polynomial'? Kunci: karena setiap relasi syzygy ideal monomial dibangkitkan oleh pasangan-pasangan S(g_i, g_j).</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian formal Lema Pembatalan menjadi langkah inti paling teknis dalam membuktikan Kriteria Buchberger.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-15B; menjembatani ke B38-15D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.6.</p>
</details>

<details>
<summary><h3>D. Teorema Kriteria Buchberger untuk keanggotaan basis Gröbner</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji apakah suatu himpunan G adalah basis Gröbner dengan menghitung sisa pembagian seluruh pasangan S(g_i, g_j).</p>
<h4>Poin bahasan</h4>
<p>Teorema Kriteria Buchberger: G basis Gröbner &lt;=&gt; rem(S(g_i, g_j), G) = 0 untuk semua i &lt; j; konversi masalah tak hingga ke uji berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kriteria Buchberger: basis G = {g_1, ..., g_t} dari ideal I adalah basis Gröbner terhadap &gt; jika dan hanya jika untuk setiap pasangan i != j, sisa pembagian S(g_i, g_j) oleh G bernilai 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji G, bentuk C(t, 2) pasangan (g_i, g_j), hitung S(g_i, g_j), lalu bagi oleh G. Jika semua sisa = 0, G terbukti basis Gröbner.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (lex, x &gt; y): uji G = {y - x^2, z - x^3} untuk kurva kubik terpilin dengan urutan y &gt; z &gt; x. lt = {y, z}, S(y-x^2, z-x^3) = z(y-x^2) - y(z-x^3) = y*x^3 - z*x^2, yang dibagi oleh G menjadi x^3(y-x^2) - x^2(z-x^3) + 0 = 0! Jadi G basis Gröbner untuk y &gt; z &gt; x. Latihan: uji apakah {x^2 - y, x^3 - z} basis Gröbner di lex (x &gt; y &gt; z). Kunci: S = x(x^2-y) - (x^3-z) = -xy + z != 0 (sisa -xy + z), jadi bukan basis Gröbner.</p>
<h4>Batas Cakupan</h4>
<p>Komputasi sisa S(g_i, g_j) cukup menggunakan algoritma pembagian standar; urutan elemen dalam G saat membagi tidak masalah jika semua sisa ternyata 0.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-15C, B38-14F; dasar algoritma B38-16A. Rujukan: Buchberger (1965) / Cox, Little &amp; O'Shea (2015), Bab 2.6.</p>
</details>

<details>
<summary><h3>E. Kriteria pembantu Buchberger untuk monom pemimpin koprima</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memangkas perhitungan S-polinomial untuk setiap pasangan pembangkit yang monom pemimpinnya koprima.</p>
<h4>Poin bahasan</h4>
<p>Definisi gcd(lm(f), lm(g)) = 1; bukti langsung S(f, g) tereduksi ke 0 oleh {f, g}; penghematan besar dalam Algoritma Buchberger.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika gcd(lm(f), lm(g)) = 1 (tidak memiliki faktor peubah bersama), maka S(f, g) selalu dapat direduksi menjadi 0 oleh {f, g}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti ringkas: tulis f = lt(f) + r_f dan g = lt(g) + r_g. Karena gcd(lm(f), lm(g)) = 1, maka lcm(lm(f), lm(g)) = lm(f)*lm(g), sehingga S(f, g) = (lm(g)/lc(f))*r_f - (lm(f)/lc(g))*r_g. Identitas aljabar (r_f/lc(f))*g - (r_g/lc(g))*f = S(f, g) langsung memberikan representasi reduksi S(f, g) ke 0 karena setiap suku pada ruas kanan memiliki monom pemimpin yang dibatasi oleh lm(S(f, g)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk f = x + y dan g = y^2 - 1 (lex, x &gt; y), lm(f) = x dan lm(g) = y^2 saling koprima (gcd = 1). S(f, g) = y^2(x+y) - x(y^2-1) = y^3 + x = (y^2-1)*y + (x+y) = 0 mod {f, g}! Latihan: apakah S(x^2*z + 1, y^3 - 2) perlu dihitung? Kunci: tidak, karena gcd(x^2*z, y^3) = 1.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria koprima hanya berlaku bila kedua monom pemimpin tidak berbagi satu pun peubah berpangkat &gt;= 1.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-15D; bagian dari optimasi Gebauer-Möller (Bab 17). Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.9.</p>
</details>

<details>
<summary><h3>F. Kriteria rantai untuk memangkas pasangan kritis redundan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan kriteria rantai untuk mendeteksi pasangan S-polinomial yang secara otomatis bersisa nol.</p>
<h4>Poin bahasan</h4>
<p>Syarat lm(h) | lcm(lm(f), lm(g)); syarat pasangan (f, h) dan (g, h) sudah bersisa nol; pengurangan drastis jumlah reduksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kriteria Rantai Buchberger: jika ada h in G sedemikian sehingga lm(h) membagi lcm(lm(f), lm(g)), dan kedua pasangan S(f, h) serta S(g, h) sudah direduksi ke 0 (atau diproses sebelumnya), maka S(f, g) juga pasti tereduksi ke 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam antrean pasangan kritis, sebelum menghitung S(f, g), periksa semua h != f, g di G; jika lm(h) | lcm(lm(f), lm(g)) dan pasangan (f, h) serta (g, h) telah ditangani, buang (f, g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: misalkan lm(f) = x^2*y, lm(g) = y*z^2, dan ada h dengan lm(h) = x*y*z. Karena lcm(x^2*y, y*z^2) = x^2*y*z^2 habis dibagi x*y*z, jika (f, h) dan (g, h) sudah beres, pasangan (f, g) tidak perlu dihitung. Latihan: bila lm(f)=x^3, lm(g)=x*y^2, dan lm(h)=x*y, apakah lm(h) membagi lcm(lm(f), lm(g))? Kunci: ya, lcm = x^3*y^2 habis dibagi x*y.</p>
<h4>Batas Cakupan</h4>
<p>Jangan membuang pasangan (f, g) dengan kriteria rantai sebelum memastikan (f, h) dan (g, h) benar-benar diproses; pelanggaran urutan ini menyebabkan ketidaklengkapan basis.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-15E; disatukan dalam kriteria Gebauer-Möller di Bab 17. Rujukan: Buchberger (1979) / Geddes, Czapor &amp; Labahn (1992), Bab 10.</p>
</details>

<details>
<summary><h3>G. Contoh penghitungan polinomial-S dan sisa nol versus tak-nol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung S(f, g) dan menjalankan pembagian oleh G untuk membedakan pasangan yang sudah tuntas dari pasangan yang melahirkan elemen basis baru.</p>
<h4>Poin bahasan</h4>
<p>Alur lengkap: hitung lcm -&gt; bentuk S(f, g) -&gt; bagi dengan G -&gt; jika r != 0, tambahkan r ke G.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ketika rem(S(f, g), G) = r != 0, maka r in I dan lt(r) tidak habis dibagi oleh lt(g_i) mana pun di G, sehingga menambahkan r ke G secara tegas memperbesar &lt;lt(G)&gt;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur uji satu pasangan: hitung lcm, susun S(f, g), jalankan algoritma pembagian B38-14B terhadap G. Catat sisa r.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh (grlex, x &gt; y): G = {f_1 = x^3 - 2xy, f_2 = x^2*y - 2y^2 + x}. Hitung S(f_1, f_2) = y*f_1 - x*f_2 = -x^2. Bagi -x^2 oleh G: baik x^3 maupun x^2*y tidak membagi -x^2, jadi r = -x^2 != 0 -&gt; f_3 = -x^2 ditambahkan ke G! Kemudian S(f_1, f_3) = (x^3 - 2xy) + x(-x^2) = -2xy -&gt; tidak terbagi -&gt; f_4 = -2xy ditambahkan! Latihan: pada G baru {f_1, f_2, f_3 = -x^2, f_4 = -2xy}, berapakah sisa S(f_2, f_3)? Kunci: S(x^2*y - 2y^2 + x, -x^2) = (x^2*y - 2y^2 + x) + y(-x^2) = -2y^2 + x (tak terbagi -&gt; f_5 = -2y^2 + x).</p>
<h4>Batas Cakupan</h4>
<p>Semakin kecil koefisien dan derajat, semakin mudah melacak rantai reduksi; untuk sistem &gt; 3 peubah, gunakan grevlex dan bantuan perangkat lunak.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-15D, B38-14B; transisi langsung ke Bab 16. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.7.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Algoritma Buchberger, Terminasi, dan Basis Tereduksi</h2></summary>
<p><strong>Catatan:</strong> Merakit Algoritma Buchberger iteratif, membuktikan terminasinya via Kondisi Rantai Menaik, serta mendefinisikan basis Gröbner minimal dan tereduksi yang bersifat kanonik dan tunggal.</p>
<details>
<summary><h3>A. Struktur dasar Algoritma Buchberger iteratif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan Algoritma Buchberger pada sistem polinomial sederhana hingga seluruh pasangan S-polinomial bersisa nol.</p>
<h4>Poin bahasan</h4>
<p>Inisialisasi G = F dan daftar pasangan B; perulangan ambil pasangan (p, q), hitung r = rem(S(p, q), G); jika r != 0, tambahkan pasangan baru (g, r) ke B dan r ke G.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan F = (f_1, ..., f_s) dan urutan monomial &gt;. Algoritma Buchberger memulai dengan G = F dan himpunan pasangan B = {(f_i, f_j) | i &lt; j}. Selama B tak kosong, ambil (p, q) dari B, hitung r = rem(S(p, q), G). Jika r != 0, tambahkan (g, r) ke B untuk semua g in G, lalu perbarui G = G union {r}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setelah loop selesai (B kosong), seluruh pasangan di G terbukti memiliki rem(S(g_i, g_j), G) = 0, sehingga G adalah basis Gröbner bagi &lt;F&gt; menurut Kriteria Buchberger.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh lengkap (grlex, x &gt; y) untuk F = {x^3 - 2xy, x^2*y - 2y^2 + x}: langkah sebelumnya menghasilkan f_3 = -x^2, f_4 = -2xy, dan f_5 = -2y^2 + x. Pada titik ini, S(f_3, f_4) = S(-x^2, -2xy) = 0; seluruh pasangan lainnya juga mereduksi ke 0 terhadap {f_1, f_2, f_3, f_4, f_5}. Latihan: apa yang terjadi pada G jika ternyata setiap pasangan awal sudah bersisa 0? Kunci: algoritma langsung berhenti dan F itu sendiri sudah merupakan basis Gröbner.</p>
<h4>Batas Cakupan</h4>
<p>Versi dasar ini belum melakukan pemangkasan (minimalisasi dan reduksi akhir), sehingga G sering mengandung pembangkit yang mubazir.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-15D, B38-15G; disempurnakan di B38-16C dan B38-16D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.7.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan pasangan-pasangan baru (g, r) ke antrean B ketika sisa baru r != 0 dimasukkan ke G.</p>
</details>

<details>
<summary><h3>B. Pembuktian terminasi melalui rantai menaik ideal monomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan terminasi Algoritma Buchberger memakai Kondisi Rantai Menaik (ACC) pada gelanggang Noetherian.</p>
<h4>Poin bahasan</h4>
<p>Invarian &lt;lt(G_old)&gt; subsetneq &lt;lt(G_new)&gt; saat r != 0; penerapan Teorema Basis Hilbert / ACC; mengapa penambahan elemen baru pasti berakhir.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada setiap iterasi Algoritma Buchberger di mana sisa r = rem(S(p, q), G) bernilai tak-nol, suku pemimpin lt(r) tidak habis dibagi oleh lt(g) mana pun di G, sehingga &lt;lt(G)&gt; subsetneq &lt;lt(G union {r})&gt;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Karena gelanggang k[x_1, ..., x_n] bersifat Noetherian (B38-13E), setiap rantai menaik tegas ideal monomial &lt;lt(G_0)&gt; subsetneq &lt;lt(G_1)&gt; subsetneq ... wajib berhenti setelah sejumlah berhingga penambahan r. Setelah tidak ada lagi r != 0 yang ditambahkan, antrean pasangan B yang berhingga akan terkuras hingga kosong dan algoritma berhenti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dalam contoh B38-16A, rantai ideal suku pemimpin membesar secara tegas: &lt;x^3, x^2*y&gt; subsetneq &lt;x^3, x^2*y, x^2&gt; subsetneq &lt;x^3, x^2, xy&gt; subsetneq &lt;x^3, x^2, xy, y^2&gt; lalu berhenti! Latihan: mengapa r = 0 tidak memperbesar &lt;lt(G)&gt;? Kunci: karena 0 tidak ditambahkan ke G dan pasangan tersebut cukup dibuang dari B.</p>
<h4>Batas Cakupan</h4>
<p>Bukti terminasi ini tidak memberi batas waktu polinomial; ukuran rantai masih bisa sangat panjang untuk peubah banyak.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-13E, B38-16A. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.7.</p>
</details>

<details>
<summary><h3>C. Basis Gröbner minimal dengan penghapusan pembangkit redundan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah sebarang basis Gröbner G menjadi basis Gröbner minimal.</p>
<h4>Poin bahasan</h4>
<p>Dua syarat basis minimal: (1) lc(g) = 1 untuk semua g in G; (2) tidak ada lt(g_i) yang membagi lt(g_j) untuk i != j; ketidakunikan basis minimal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Basis Gröbner minimal bagi ideal I adalah basis Gröbner G sedemikian sehingga: (1) lc(g) = 1 (monik) untuk setiap g in G, dan (2) untuk setiap g in G, lt(g) tidak berada dalam &lt;lt(G - {g})&gt;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur minimalisasi: (1) hapus setiap g in G jika ada h != g di G yang memenuhi lt(h) | lt(g) (hapus secara berurutan); (2) normalisasi setiap g yang tersisa menjadi monik dengan membagi lc(g).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh dari B38-16A: G = {x^3 - 2xy, x^2*y - 2y^2 + x, -x^2, -2xy, -2y^2 + x}. Perhatikan lt(-x^2) = -x^2 membagi lt(x^3 - 2xy) = x^3 dan juga membagi lt(x^2*y - 2y^2 + x) = x^2*y! Maka dua elemen awal dihapus. Sisa {-x^2, -2xy, -2y^2 + x} dinormalisasi monik menjadi G_min = {x^2, xy, y^2 - (1/2)x}. Latihan: minimalisasi {x^2 - y, x^3 - xy, y^2 - 1} dalam lex (x &gt; y). Kunci: x^2 membagi x^3, sehingga x^3 - xy dihapus, menyisakan {x^2 - y, y^2 - 1}.</p>
<h4>Batas Cakupan</h4>
<p>Basis Gröbner minimal masih belum tunggal: pada {x^2, xy, y^2 - (1/2)x}, kita dapat mengganti x^2 dengan x^2 + c*xy tanpa mengubah lt.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-16A; dilanjutkan ke basis tereduksi di B38-16D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.7.</p>
</details>

<details>
<summary><h3>D. Basis Gröbner tereduksi dan syarat ketunggalan kanonik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi basis Gröbner tereduksi dari basis minimal dan membuktikan ketunggalannya.</p>
<h4>Poin bahasan</h4>
<p>Definisi basis tereduksi: monik, dan tidak ada satu pun SUKU dari g (bukan hanya lt(g)) yang berada di &lt;lt(G - {g})&gt;; prosedur inter-reduksi akhir; Teorema Ketunggalan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Basis Gröbner tereduksi untuk ideal I terhadap urutan monomial &gt; adalah basis Gröbner G yang memenuhi: (1) lc(g) = 1 untuk semua g in G, dan (2) untuk setiap g in G, tidak ada suku dari g (baik pemimpin maupun ekor/tail) yang berada dalam &lt;lt(G - {g})&gt;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari basis minimal G_min, ganti setiap g_i secara berurutan dengan g_i' = rem(g_i, G_min - {g_i}) lalu jadikan monik (sebenarnya sudah monik karena lt(g_i) tidak terbagi oleh lt lain di G_min). Teorema Fundamental: setiap ideal tak-nol I memiliki TEPAT SATU basis Gröbner tereduksi untuk setiap urutan monomial &gt; yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: basis minimal {x^2 + 3xy, xy, y^2 - (1/2)x} belum tereduksi karena suku ekor 3xy pada elemen pertama habis dibagi lt(xy) = xy. Setelah mereduksi x^2 + 3xy terhadap {xy, y^2 - (1/2)x}, diperoleh {x^2, xy, y^2 - (1/2)x} yang merupakan satu-satunya basis Gröbner tereduksi. Latihan: apakah {x^2 - y^2, y^2 - 1} tereduksi dalam lex (x &gt; y)? Kunci: belum, karena suku -y^2 pada x^2 - y^2 habis dibagi y^2; bentuk tereduksinya adalah {x^2 - 1, y^2 - 1}.</p>
<h4>Batas Cakupan</h4>
<p>Ketunggalan basis Gröbner tereduksi menjadikannya 'sidik jari kanonik' untuk menguji apakah dua sistem persamaan polinomial berbeda mendefinisikan ideal yang sama persis (Bab 18).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-16C; dipakai di Bab 18 dan Bab 19. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.7.</p>
</details>

<details>
<summary><h3>E. Pengaruh urutan monomial terhadap ukuran basis Gröbner</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan dampak pemilihan urutan monomial terhadap derajat dan jumlah elemen basis Gröbner.</p>
<h4>Poin bahasan</h4>
<p>Perbandingan empiris ukuran basis lex vs grevlex; contoh ideal berderajat rendah yang basis lex-nya jauh lebih besar; strategi komputasi dua tahap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk satu ideal I yang sama, basis Gröbner tereduksi terhadap grevlex umumnya memiliki derajat dan jumlah suku jauh lebih kecil daripada basis Gröbner tereduksi terhadap lex.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam praktik komputasi simbolik, menghitung basis lex secara langsung sering gagal kehabisan memori; sebagai gantinya, hitung basis grevlex terlebih dahulu lalu ubah ke lex (Bab 17).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh klasik: ideal kurva rasional I = &lt;x - t^4, y - t^3, z - t^2&gt; terhadap urutan t &gt; x &gt; y &gt; z (grevlex) memiliki basis kompak berderajat &lt;= 2, sedangkan pada urutan lex tertentu untuk sistem 4-5 peubah, basis lex dapat melonjak menjadi puluhan suku berderajat tinggi. Latihan: urutan monomial manakah yang hampir selalu paling cepat untuk menghitung basis Gröbner awal? Kunci: grevlex.</p>
<h4>Batas Cakupan</h4>
<p>Keunggulan grevlex atas lex berlaku secara umum di berbagai sistem polinomial, meskipun untuk ideal tertentu yang memang terpisah variabelnya sejak awal, lex dapat sama cepatnya.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12D, B38-16D; memotivasi algoritma FGLM pada Bab 17. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.8.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Strategi Pemangkasan Pasangan Kritis dan Algoritma Modern</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan teknik percepatan komputasi basis Gröbner modern mulai dari kriteria Gebauer-Möller, pemilihan pasangan sugar, konversi basis FGLM, hingga metode aljabar linier F4 dan batas kompleksitas teoretis.</p>
<details>
<summary><h3>A. Kriteria pasangan koprima dan kriteria rantai Gebauer-Möller</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan penyaringan Gebauer-Möller saat menambahkan elemen basis baru r ke G.</p>
<h4>Poin bahasan</h4>
<p>Pembaruan himpunan pasangan B dengan himpunan D_new; penghapusan pasangan lama (g_1, g_2) yang tercakup oleh r baru; peniadaan pasangan koprima secara tepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Prosedur Gebauer-Möller menjaga agar tidak ada pasangan kritis redundan yang tersimpan sekaligus mencegah pembuangan pasangan koprima secara terlalu dini yang dapat merusak kriteria rantai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saat elemen baru t ditambahkan ke G: (1) bentuk pasangan kandidat (g, t) untuk g in G; (2) buang (g_1, t) jika ada g_2 in G dengan lcm(g_2, t) membagi lcm(g_1, t); (3) buang pasangan lama (g_1, g_2) in B jika lm(t) membagi lcm(g_1, g_2) secara ketat terhadap salah satunya; (4) baru setelah itu buang pasangan (g, t) yang lm(g) dan lm(t) koprima.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh urutan penting: bila lm(g_1) = x, lm(g_2) = y, dan lm(t) = x*y, pasangan lama (g_1, g_2) dibuang oleh kriteria rantai apabila lm(t) membagi lcm(lm(g_1), lm(g_2)) dengan syarat lcm(lm(g_1), lm(t)) != lcm(lm(g_1), lm(g_2)) dan lcm(lm(g_2), lm(t)) != lcm(lm(g_1), lm(g_2)); sementara itu, pasangan koprima (x, y) tetap dipakai lebih dulu untuk memangkas pasangan lain sebelum akhirnya dibuang. Latihan: mengapa penyaringan koprima harus dilakukan paling akhir pada langkah Gebauer-Möller? Kunci: karena pasangan koprima yang ber-lcm kecil masih boleh dipakai pada langkah (2) untuk menyingkirkan pasangan lain sebelum dirinya sendiri dibuang!</p>
<h4>Batas Cakupan</h4>
<p>Gebauer-Möller hanya mempercepat pencarian tanpa mengubah ideal atau basis Gröbner tereduksi akhirnya.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-15E, B38-15F; standar di semua implementasi Buchberger modern. Rujukan: Gebauer &amp; Möller (1988) / Becker &amp; Weispfenning (1993).</p>
<h4>Kesalahan umum</h4>
<p>Membuang pasangan koprima sebelum menyaring kriteria rantai sehingga pasangan tak-koprima yang seharusnya bisa dipangkas tetap ikut dihitung.</p>
</details>

<details>
<summary><h3>B. Strategi pemilihan pasangan normal dan sugar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih pasangan kritis berikutnya dari antrean B berdasarkan lcm terkecil atau derajat sugar terkecil.</p>
<h4>Poin bahasan</h4>
<p>Normal selection (memilih pasangan dengan lcm(lm(f), lm(g)) terkecil dalam urutan &gt;); fenomena pembengkakan derajat pada sistem tak-homogen; definisi sugar degree S_f.</p>
<h4>Definisi &amp; notasi</h4>
<p>Strategi Normal memilih pasangan (f, g) in B yang memiliki lcm(lm(f), lm(g)) paling kecil dalam urutan monomial &gt;. Strategi Sugar melacak 'derajat hantu' (sugar) tiap polinomial seolah-olah sistem berasal dari polinomial homogen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi sugar(f) = deg(f). Saat mengalikan monom x^alpha*f, sugar menjadi |alpha| + sugar(f). Saat menjumlahkan atau mengurangi f + g, sugar menjadi max(sugar(f), sugar(g)). Strategi Sugar memilih pasangan dengan sugar(S(f, g)) terkecil (pecah seri dengan normal selection).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada sistem tak-homogen, sebuah suku berderajat tinggi bisa kehilangan suku pemimpinnya akibat pembatalan sehingga lt-nya kecil, membuat strategi Normal tertipu untuk terus memperbesarnya; Sugar tetap mencatat asal derajat tingginya dan mendahulukan pasangan berderajat riil rendah. Latihan: jika sugar(f) = 3 dengan lm(f) = x^2 dan sugar(g) = 2 dengan lm(g) = x*y, berapakah sugar dari S(f, g)? Kunci: lcm = x^2*y, pengali f adalah y (sugar = 1+3 = 4), pengali g adalah x (sugar = 1+2 = 3), jadi sugar(S(f, g)) = max(4, 3) = 4.</p>
<h4>Batas Cakupan</h4>
<p>Pada sistem yang sejak awal homogen, strategi Sugar persis identik dengan strategi Normal pada urutan berderajat.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-17A. Rujukan: Giovini et al. (1991).</p>
</details>

<details>
<summary><h3>C. Penanganan polinomial homogen dan homogenisasi sementara</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghomogenkan sistem polinomial dengan peubah bantu x_0 dan memulihkan basis tak-homogen lewat substitusi x_0 = 1.</p>
<h4>Poin bahasan</h4>
<p>Homogenisasi f^h = x_0^d * f(x_1/x_0, ..., x_n/x_0); sifat bahwa substitusi x_0 = 1 pada basis Gröbner dari I^h menghasilkan basis Gröbner untuk I (pada urutan yang kompatibel).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk f berderajat total d di k[x_1, ..., x_n], homogenisasinya adalah f^h(x_0, x_1, ..., x_n) = x_0^d * f(x_1/x_0, ..., x_n/x_0), di mana setiap suku memiliki derajat total tepat d.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika urutan monomial pada k[x_0, ..., x_n] memperluas urutan berderajat (seperti grevlex dengan x_0 paling kecil), maka menghitung basis Gröbner G^h dari &lt;f_1^h, ..., f_s^h&gt; dan mensubstitusi x_0 = 1 menghasilkan basis Gröbner untuk &lt;f_1, ..., f_s&gt;.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f = x^2 + y - 1 (deg 2) dihomogenkan dengan z menjadi f^h = x^2 + y*z - z^2 (setiap suku deg 2). Latihan: homogenkan g = x^3*y - 2x + 5 memakai peubah bantu h. Kunci: deg(g) = 4, sehingga g^h = x^3*y - 2x*h^3 + 5h^4.</p>
<h4>Batas Cakupan</h4>
<p>Peringatan penting: ideal yang dibangkitkan oleh homogenisasi pembangkit &lt;f_1^h, ..., f_s^h&gt; dapat lebih kecil dari homogenisasi seluruh ideal I^h, namun substitusi x_0 = 1 tetap memulihkan I dengan tepat (hanya saja mungkin masih memunculkan komponen di tak hingga selama proses).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12D, B38-17B; juga menjadi dasar matriks derajat-demi-derajat F4. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 8.2.</p>
</details>

<details>
<summary><h3>D. Perubahan urutan monomial melalui algoritma FGLM</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alur algoritma FGLM dalam mengubah basis Gröbner berdimensi nol dari grevlex ke lex menggunakan aljabar linier pada gelanggang kuosien.</p>
<h4>Poin bahasan</h4>
<p>Syarat ideal berdimensi nol (dim_k k[x]/I berhingga); enumerasi monom tangga dalam urutan lex; uji ketergantungan linear di ruang vektor k[x]/I lewat bentuk normal grevlex.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika ideal I berdimensi nol (memiliki jumlah solusi berhingga di penutup aljabar k), maka ruang vektor kuosien A = k[x_1, ..., x_n]/I berdimensi berhingga D (sama dengan banyaknya monom di luar &lt;lt(G)&gt;).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma FGLM: (1) hitung basis grevlex G_grev; (2) mulai dari monom 1, telusuri monom m secara menaik dalam urutan lex; (3) hitung bentuk normal v = NF_{G_grev}(m) sebagai vektor di ruang berdimensi D; (4) jika v merupakan kombinasi linear vektor basis B yang sudah ada (v = sum c_i v_i), maka m - sum c_i m_i adalah elemen baru basis lex (dan kelipatan m tidak perlu ditelusuri lagi); jika tidak, tambahkan (m, v) ke basis vektor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ide FGLM: pada I = &lt;x^2 - 1, y - x&gt; (dimensi D = 2), basis vektor kuosien grevlex adalah {1, x}. Dalam urutan lex (y &gt; x): uji 1 -&gt; bebas, masuk basis. Uji x -&gt; bebas, masuk basis (D = 2 penuh!). Uji x^2 -&gt; NF = 1 -&gt; menghasilkan relasi x^2 - 1 = 0 (elemen lex 1). Uji y -&gt; NF = x -&gt; menghasilkan relasi y - x = 0 (elemen lex 2). Selesai! Latihan: mengapa FGLM menuntut ideal berdimensi nol? Kunci: karena dimensi ruang vektor k[x]/I harus berhingga agar eliminasi Gauss pada matriks vektor bentuk normal dapat berjalan.</p>
<h4>Batas Cakupan</h4>
<p>Untuk ideal berdimensi positif (D = tak hingga), konversi urutan menggunakan metode Gröbner Walk atau metode Hilbert-driven.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-16E, B38-14F; sangat krusial untuk Bab 19 (eliminasi lex). Rujukan: Faugère, Gianni, Lazard &amp; Mora (1993).</p>
</details>

<details>
<summary><h3>E. Pengenalan konseptual metode matriks F4 dari Faugère</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami arsitektur dasar F4 dan alasan mengapa F4 jauh lebih cepat daripada Buchberger klasik.</p>
<h4>Poin bahasan</h4>
<p>Pemilihan serentak sekumpulan pasangan kritis (biasanya berderajat sama); konstruksi matriks Macaulay dari baris-baris pengali S-polinomial dan reduktor; reduksi eselon baris (RREF) serentak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma F4 (Faugère, 1999) mempertahankan kerangka pasangan kritis Buchberger, tetapi memproses seluruh pasangan kritis berderajat terkecil secara bersamaan dalam satu matriks koefisien (Macaulay matrix) lalu menjalankan eliminasi Gauss.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada setiap iterasi F4: (1) pilih himpunan pasangan P dari antrean; (2) lakukan reduksi simbolik (symbolic preprocessing) untuk mengumpulkan semua monom yang muncul dan semua baris pengali g_i yang diperlukan untuk mereduksi mereka; (3) susun matriks jarang dengan kolom terurut menurut urutan monomial &gt; (dari terbesar ke terkecil); (4) hitung RREF matriks tersebut; baris baru dengan suku pemimpin baru ditambahkan ke basis G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustrasi: bila terdapat 10 pasangan kritis berderajat 5 yang sama-sama mereduksi terhadap pembangkit berderajat 3, Buchberger klasik mengulang pembagian 10 kali secara terpisah, sedangkan F4 membangun satu matriks koefisien berukuran kecil dan mereduksi ke-10 S-polinomial dalam satu kali operasi RREF yang memanfaatkan vektorisasi dan aritmetika linier cepat. Latihan: apa peran kolom terurut menurun pada matriks F4? Kunci: agar setiap baris pada bentuk eselon baris tereduksi langsung menampilkan suku pemimpin dan bentuk normalnya terhadap baris lain.</p>
<h4>Batas Cakupan</h4>
<p>F4 (dan penerusnya F5 yang menambahkan kriteria signature untuk menghindari reduksi ke nol) menjadi mesin utama sistem CAS berkinerja tinggi seperti Magma, Singular, dan Maple.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-17A, B38-17B. Rujukan: Faugère (1999), A new efficient algorithm for computing Gröbner bases (F4).</p>
</details>

<details>
<summary><h3>F. Pengantar kompleksitas ganda-eksponensial dan kasus rata-rata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami batas kompleksitas ganda-eksponensial terburuk Mayr-Meyer dan mengapa banyak sistem terstruktur tetap dapat diselesaikan cepat.</p>
<h4>Poin bahasan</h4>
<p>Konstruksi Mayr-Meyer (derajat elemen basis mencapai 2^(2^n)); perbedaan kompleksitas berdimensi nol (eksponensial tunggal O(d^n) via batas Bézout) vs berdimensi positif; keterkaitan dengan keamanan kriptografi aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Secara terburuk untuk ideal umum di k[x_1, ..., x_n] berderajat &lt;= d, derajat polinomial dalam basis Gröbner dapat mencapai O(d^(2^n)) (ganda-eksponensial dalam jumlah peubah n), sebagaimana dibuktikan oleh konstruksi Mayr-Meyer (1982).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Namun, untuk sistem polinomial berdimensi nol (jumlah solusi terhingga) atau sistem reguler (complete intersection), derajat maksimal pada basis grevlex dibatasi secara jauh lebih jinak oleh batas Macaulay / Bézout (eksponensial tunggal O(n*d) pada derajat maksimalnya).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh kontras: sistem 10 peubah acak berderajat 2 (berdimensi nol dengan 2^10 = 1024 solusi) umumnya dapat diselesaikan oleh F4 dalam hitungan milidetik hingga detik dengan grevlex; sebaliknya, sistem Mayr-Meyer yang dirancang khusus dengan peubah berantai menghasilkan polinomial berderajat ribuan pada n sekitar 10. Latihan: mengapa analisis keamanan kriptosistem multivariat bergantung pada kompleksitas basis Gröbner? Kunci: karena pemecahan kunci atau tanda tangan sering direduksi menjadi penyelesaian sistem polinomial F_q dengan F4/F5.</p>
<h4>Batas Cakupan</h4>
<p>Kompleksitas ganda-eksponensial berarti waktu eksekusi sangat sensitif terhadap jumlah peubah n dan urutan monomial yang dipilih.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-16E, B38-17E. Rujukan: Mayr &amp; Meyer (1982) / von zur Gathen &amp; Gerhard (2013), Bab 21.7.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Keputusan Keanggotaan Ideal, Operasi Ideal, dan Nullstellensatz</h2></summary>
<p><strong>Catatan:</strong> Menerapkan basis Gröbner tereduksi sebagai mesin keputusan eksak untuk keanggotaan ideal, kesamaan ideal, operasi irisan dan kuosien, serta Hilbert Nullstellensatz.</p>
<details>
<summary><h3>A. Uji keanggotaan ideal menggunakan bentuk normal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memutuskan f in I secara algoritmik dan menyusun koefisien representasinya.</p>
<h4>Poin bahasan</h4>
<p>Hitung G = groebner(F); hitung r = NF_G(f); f in I &lt;=&gt; r == 0; pelacakan matriks transformasi untuk memperoleh h_i sehingga f = sum h_i f_i.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan f dan I = &lt;f_1, ..., f_s&gt;. Hitung basis Gröbner G untuk I terhadap sebarang urutan monomial &gt;. Maka f in I jika dan hanya jika NF_G(f) = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika representasi eksplisit f = sum h_i f_i dibutuhkan, catat matriks transformasi pembangkit selama Algoritma Buchberger (setiap g_j in G dinyatakan sebagai kombinasi f_1, ..., f_s) lalu kalikan dengan hasil bagi pembagian f oleh G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: uji apakah f = x^3 - y^3 berada di I = &lt;x - y, y^2 - 1&gt;. Himpunan {x - y, y^2 - 1} sudah merupakan basis Gröbner (lex, x &gt; y) karena lm = {x, y^2} koprima. Reduksi f: x^3 - y^3 -&gt; y^3 - y^3 = 0, sehingga f in I. Latihan: uji apakah x^2 + y^2 berada di &lt;x - y, y^2 - 1&gt;. Kunci: NF = y^2 + y^2 = 2y^2 -&gt; 2 != 0, jadi bukan anggota I.</p>
<h4>Batas Cakupan</h4>
<p>Setiap urutan monomial menghasilkan jawaban ya/tidak yang sama persis untuk keanggotaan ideal f in I.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-14F, B38-16A. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira urutan monomial berbeda dapat mengubah status keanggotaan suatu polinomial di dalam ideal I.</p>
</details>

<details>
<summary><h3>B. Kesamaan dua ideal lewat basis Gröbner tereduksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji kesamaan dua ideal I == J dan inklusi I subseteq J secara eksak.</p>
<h4>Poin bahasan</h4>
<p>Uji I subseteq J dengan mengecek NF_{G_J}(f_i) = 0 untuk semua pembangkit f_i dari I; uji kesamaan I == J dengan membandingkan basis Gröbner tereduksi pada urutan monomial yang SAMA.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua ideal I dan J di k[x_1, ..., x_n] sama persis (I = J) jika dan hanya jika keduanya memiliki basis Gröbner tereduksi yang identik terhadap suatu urutan monomial &gt; yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cara alternatif untuk menguji I subseteq J: hitung basis Gröbner G_J dari J, lalu pastikan NF_{G_J}(f_i) = 0 untuk setiap pembangkit f_i dari I. Lakukan dua arah untuk membuktikan I = J.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bandingkan I = &lt;x + y, x - y&gt; dan J = &lt;x - 2y, 3y&gt; (lex, x &gt; y). Basis tereduksi I adalah {x, y}, dan basis tereduksi J juga {x, y}! Karena identik, I = J. Latihan: uji apakah &lt;x^2 - 1, y - 1&gt; sama dengan &lt;x^2 - y, y - 1&gt;. Kunci: sama, karena basis tereduksi keduanya di lex (x &gt; y) adalah {x^2 - 1, y - 1}.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan langsung basis tereduksi wajib memakai urutan monomial dan urutan peubah yang persis sama untuk I dan J.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-16D, B38-18A. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 2.7.</p>
</details>

<details>
<summary><h3>C. Irisan dua ideal dan pembangkitan basisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung himpunan pembangkit (dan basis Gröbner) dari I intersect J secara algoritmik.</p>
<h4>Poin bahasan</h4>
<p>Konstruksi ideal bantu t*I + (1 - t)*J di k[t, x_1, ..., x_n]; Teorema Eliminasi terhadap t: (t*I + (1 - t)*J) intersect k[x] = I intersect J.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua ideal I = &lt;f_1, ..., f_r&gt; dan J = &lt;g_1, ..., g_s&gt; di k[x_1, ..., x_n], berlaku I intersect J = (t*I + (1 - t)*J) intersect k[x_1, ..., x_n] dengan peubah bantu baru t.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: bentuk ideal K = &lt;t*f_1, ..., t*f_r, (1 - t)*g_1, ..., (1 - t)*g_s&gt; di k[t, x_1, ..., x_n]. Hitung basis Gröbner G_K terhadap urutan eliminasi dengan t &gt; x_1, ..., x_n (misalnya lex atau eliminasi blok). Elemen-elemen dalam G_K yang tidak memuat t membentuk basis Gröbner bagi I intersect J.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh di Q[x, y]: cari irisan I = &lt;x&gt; dan J = &lt;y&gt;. Bentuk K = &lt;t*x, (1 - t)*y&gt; dengan lex (t &gt; x &gt; y). S(t*x, -t*y + y) = y*(t*x) + x*(-t*y + y) = x*y! Jadi basis Gröbner K memuat x*y (tanpa t), sehingga I intersect J = &lt;x*y&gt;. Latihan: hitung &lt;x - 1&gt; intersect &lt;x + 1&gt; di Q[x]. Kunci: &lt;t(x-1), (1-t)(x+1)&gt; memberi basis tanpa t yaitu &lt;(x-1)(x+1)&gt; = &lt;x^2 - 1&gt;.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan peubah bantu t dengan urutan grevlex tanpa blok eliminasi tidak akan mengeliminasi t; t harus berada pada blok yang lebih besar daripada seluruh x_i.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-12E, B38-19B; terhubung langsung dengan teori eliminasi Bab 19. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 4.3.</p>
</details>

<details>
<summary><h3>D. Kuosien ideal dan saturasi terhadap polinomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kuosien ideal (I : &lt;g&gt;) dan saturasi (I : g^inf) untuk menyingkirkan cabang solusi di mana g = 0.</p>
<h4>Poin bahasan</h4>
<p>Definisi I : J = {f | f * J subseteq I}; perhitungan I : &lt;g&gt; lewat (I intersect &lt;g&gt;) dibagi g; perhitungan saturasi lewat (I + &lt;1 - t*g&gt;) intersect k[x].</p>
<h4>Definisi &amp; notasi</h4>
<p>Kuosien ideal didefinisikan sebagai (I : J) = {f in k[x] | f*h in I untuk semua h in J}. Saturasi terhadap g adalah (I : g^inf) = {f in k[x] | ada m &gt;= 1 sehingga f * g^m in I}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk g tunggal: hitung basis {h_1, ..., h_p} dari I intersect &lt;g&gt;; karena setiap h_i in &lt;g&gt;, bagi tiap h_i dengan g untuk memperoleh basis (I : &lt;g&gt;) = &lt;h_1/g, ..., h_p/g&gt;. Untuk saturasi (I : g^inf): hitung basis Gröbner dari &lt;I, 1 - t*g&gt; dengan t dieliminasi, lalu ambil elemen bebas t.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh geometri: misalkan sistem persamaan menghasilkan V(I) di mana x*(y - 1) = 0 dan x^2 - x = 0, yakni I = &lt;x(y-1), x(x-1)&gt;. Untuk membuang cabang degenerasi x = 0, hitung saturasi (I : x^inf) = &lt;I, 1 - t*x&gt; intersect Q[x, y]. Karena 1 - t*x memaksa x invertible, t*x(x-1) + (1-tx)(x-1) = x - 1, dan t*x(y-1) + (1-tx)(y-1) = y - 1. Jadi (I : x^inf) = &lt;x - 1, y - 1&gt;, membuang tepat komponen x = 0! Latihan: hitung (&lt;x*y, x*z&gt; : &lt;x&gt;). Kunci: &lt;y, z&gt;.</p>
<h4>Batas Cakupan</h4>
<p>Dalam pembuktian teorema geometri (Bab 20), saturasi dipakai untuk menyingkirkan kasus degenerasi seperti dua titik berimpit atau segitiga kolinear.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-18C; kunci aplikasi Bab 20. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 4.4.</p>
</details>

<details>
<summary><h3>E. Trik Rabinowitsch untuk keanggotaan ideal radikal dan Nullstellensatz</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji apakah sistem persamaan polinomial tidak memiliki solusi di C^n dan menguji keanggotaan ideal radikal f in sqrt(I).</p>
<h4>Poin bahasan</h4>
<p>Nullstellensatz Lemah: V(I) kosong di C^n &lt;=&gt; 1 in I &lt;=&gt; basis Gröbner tereduksi = {1}; Nullstellensatz Kuat: I(V(I)) = sqrt(I); Trik Rabinowitsch lewat &lt;I, 1 - t*f&gt;.</p>
<h4>Definisi &amp; notasi</h4>
<p>Atas medan tertutup aljabar (seperti C): (1) Nullstellensatz Lemah: V(I) = himpunan kosong jika dan hanya jika 1 in I (basis Gröbner tereduksi I adalah {1}); (2) Nullstellensatz Kuat: f in I(V(I)) jika dan hanya jika f^m in I untuk suatu m &gt;= 1 (yaitu f berada di ideal radikal sqrt(I)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Trik Rabinowitsch untuk menguji f in sqrt(I): tambahkan peubah baru t dan persamaan 1 - t*f = 0. Maka f in sqrt(I) jika dan hanya jika 1 in &lt;I, 1 - t*f&gt; (yaitu basis Gröbner dari &lt;I, 1 - t*f&gt; terhadap sebarang urutan adalah {1}).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: uji apakah f = x + y berada di radikal I = &lt;x^2 + 2xy + y^2, x^2 - y^2&gt;. Bentuk &lt;x^2 + 2xy + y^2, x^2 - y^2, 1 - t(x+y)&gt;. Karena (x+y)^2 = x^2 + 2xy + y^2 in I, kalikan 1 - t(x+y) dengan 1 + t(x+y) menghasilkan 1 - t^2(x+y)^2 ≡ 1 (mod I), sehingga 1 berada dalam ideal baru tersebut! Artinya (x+y) terbukti berada di sqrt(I). Latihan: bagaimana menguji dengan cepat apakah sistem polinomial memiliki solusi kompleks? Kunci: hitung basis Gröbner tereduksi; sistem tak punya solusi kompleks jika dan hanya jika hasilnya {1}.</p>
<h4>Batas Cakupan</h4>
<p>Nullstellensatz Lemah berlaku di medan tertutup aljabar C; di R, sistem x^2 + 1 = 0 tidak punya solusi riil padahal basis Gröbner-nya {x^2 + 1} != {1}.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-11E, B38-18A; dasar pembuktian teorema geometri di Bab 20. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 4.1 &amp; 4.2.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Teori Eliminasi dan Penyelesaian Sistem Polinomial</h2></summary>
<p><strong>Catatan:</strong> Memformalkan eliminasi sistematis peubah dari sistem polinomial non-linear menggunakan Teorema Eliminasi, Teorema Perluasan, substitusi balik segitiga, serta pembandingan dengan resultan multivariat.</p>
<details>
<summary><h3>A. Ideal eliminasi ke-l dalam urutan leksikografis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan ideal eliminasi ke-l dan menafsirkan makna geometrisnya sebagai proyeksi varietas.</p>
<h4>Poin bahasan</h4>
<p>Definisi I_l = I intersect k[x_{l+1}, ..., x_n]; interpretasi eliminasi peubah x_1, ..., x_l; kaitan V(I_l) dengan proyeksi pi_l(V(I)).</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan ideal I subseteq k[x_1, ..., x_n], ideal eliminasi ke-l adalah I_l = I intersect k[x_{l+1}, ..., x_n], yaitu himpunan semua polinomial di I yang hanya melibatkan peubah x_{l+1}, ..., x_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara geometris, setiap titik solusi (a_1, ..., a_n) in V(I) memiliki proyeksi (a_{l+1}, ..., a_n) yang wajib memenuhi seluruh persamaan di I_l, sehingga pi_l(V(I)) subseteq V(I_l).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk I = &lt;x^2 + y^2 - 1, x - y&gt; di Q[x, y], eliminasi x menghasilkan I_1 = I intersect Q[y] = &lt;2y^2 - 1&gt;, yang memberikan semua nilai y yang mungkin untuk solusi sistem. Latihan: jika I = &lt;x - t, y - t^2&gt; di Q[t, x, y], polinomial apa yang ada di I_1 = I intersect Q[x, y]? Kunci: y - x^2 (eliminasi t).</p>
<h4>Batas Cakupan</h4>
<p>Proyeksi pi_l(V(I)) bisa merupakan subhimpunan sejati dari V(I_l) apabila ada solusi parsial di V(I_l) yang gagal diperluas ke peubah x_1, ..., x_l (dijelaskan oleh Teorema Perluasan di B38-19C).</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-11C, B38-12B; langsung dihitung oleh Teorema Eliminasi B38-19B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 3.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap elemen V(I_l) otomatis dapat diangkat kembali menjadi solusi lengkap di V(I).</p>
</details>

<details>
<summary><h3>B. Teorema Eliminasi untuk basis Gröbner lex</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan basis Gröbner lex (atau urutan blok eliminasi) untuk mengekstrak basis ideal eliminasi I_l.</p>
<h4>Poin bahasan</h4>
<p>Teorema Eliminasi: G_l = G intersect k[x_{l+1}, ..., x_n] adalah basis Gröbner untuk I_l; bukti lewat sifat suku pemimpin lex.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Eliminasi: misalkan G adalah basis Gröbner bagi I terhadap urutan lex dengan x_1 &gt; x_2 &gt; ... &gt; x_n. Maka untuk setiap 0 &lt;= l &lt; n, himpunan G_l = G intersect k[x_{l+1}, ..., x_n] merupakan basis Gröbner bagi ideal eliminasi I_l.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti singkat: untuk sebarang tak-nol f in I_l, lt(f) berada di k[x_{l+1}, ..., x_n] dan harus habis dibagi oleh lt(g) untuk suatu g in G. Pada urutan lex, jika lt(g) tidak memuat x_1, ..., x_l, maka seluruh suku lain di g yang lebih kecil dari lt(g) juga tidak mungkin memuat x_1, ..., x_l! Jadi g in G_l.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sistem x^2 + y + z = 1, x + y^2 + z = 1, x^2 + y + z^2 = 1 di lex (x &gt; y &gt; z) memiliki basis Gröbner: g_1 = x + y + z^2 - 1, g_2 = y^2 - y - z^2 + z, g_3 = 2yz^2 + z^4 - z^2, g_4 = z^6 - 4z^4 + 4z^3 - z^2. Di sini G_1 = {g_2, g_3, g_4} adalah basis Gröbner bagi I_1 (eliminasi x), dan G_2 = {g_4} adalah basis Gröbner bagi I_2 (eliminasi x dan y), langsung memberi persamaan univariat dalam z saja! Latihan: mengapa bukti di atas gagal jika kita memakai urutan grlex atau grevlex? Kunci: karena pada grlex, lt(g) = y^3 bisa saja lebih besar daripada suku x*y di dalam g yang masih memuat x.</p>
<h4>Batas Cakupan</h4>
<p>Teorema Eliminasi tetap berlaku jika lex digantikan oleh urutan blok eliminasi (B38-12E) yang menempatkan blok {x_1, ..., x_l} di atas blok {x_{l+1}, ..., x_n}.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-19A, B38-14E; dilanjutkan ke Teorema Perluasan B38-19C. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 3.1.</p>
</details>

<details>
<summary><h3>C. Teorema Perluasan dan syarat koefisien pemimpin konstanta</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi titik solusi parsial yang gagal diperluas (solusi menuju tak hingga) menggunakan koefisien pemimpin polinomial dalam x_1.</p>
<h4>Poin bahasan</h4>
<p>Pernyataan Teorema Perluasan atas medan tertutup aljabar C; penulisan g_i = c_i(x_2, ..., x_n) x_1^(N_i) + ...; kondisi c_i(a_2, ..., a_n) != 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Perluasan (Extension Theorem): misalkan G = {g_1, ..., g_t} adalah basis Gröbner bagi I subseteq C[x_1, ..., x_n] terhadap lex (x_1 &gt; ... &gt; x_n). Untuk tiap g_i in G, tuliskan g_i = c_i(x_2, ..., x_n) * x_1^(N_i) + (suku berderajat x_1 lebih kecil). Jika suatu solusi parsial a' = (a_2, ..., a_n) in V(I_1) bukan merupakan akar bersama dari semua c_i (yaitu (c_1(a'), ..., c_t(a')) tidak semuanya nol), maka terdapat a_1 in C sehingga (a_1, a_2, ..., a_n) in V(I).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Secara geometris, jika semua koefisien pemimpin c_i(a') lenyap sekaligus, maka solusi x_1 'kabur ke tak-hingga' pada titik proyeksi a' tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk I = &lt;x*y - 1, x*z - 1&gt; (lex, x &gt; y &gt; z), basis Gröbner-nya adalah {x*y - 1, y - z}. Di sini I_1 = &lt;y - z&gt;, sehingga solusi parsialnya adalah (y, z) = (a, a) untuk sebarang a in C. Koefisien x pada g_1 = x*y - 1 adalah c_1(y, z) = y. Untuk a != 0, c_1(a, a) = a != 0 sehingga ada x = 1/a. Namun untuk (y, z) = (0, 0) in V(I_1), c_1(0, 0) = 0, sehingga (0, 0) TIDAK dapat diperluas menjadi solusi sistem! Latihan: pada basis {y*x^2 - 1, y^2 - y}, nilai y manakah di V(I_1) yang tidak dapat diperluas ke x? Kunci: y = 0 (karena koefisien pemimpin x^2 adalah y).</p>
<h4>Batas Cakupan</h4>
<p>Teorema Perluasan menuntut medan tertutup aljabar (seperti C); di R, meski c_i(a') != 0, polinomial sisa dalam x_1 bisa saja hanya punya akar kompleks.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-19B; memandu langkah substitusi balik di B38-19D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 3.1.</p>
</details>

<details>
<summary><h3>D. Penyelesaian sistem polinomial segitiga secara substitusi balik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan sistem polinomial berdimensi nol dari basis Gröbner lex melalui substitusi balik berantai.</p>
<h4>Poin bahasan</h4>
<p>Struktur segitiga (triangular form) pada basis lex berdimensi nol; pencarian akar polinomial univariat di x_n; substitusi bertingkat ke G_{n-2}, ..., G_0; pengaitan dengan isolasi akar Bab 10.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada sistem berdimensi nol yang basis Gröbner lex-nya berbentuk {g_1(x_1, ..., x_n), ..., g_k(x_n)}, elemen paling bawah g_k hanya bergantung pada x_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur substitusi balik: (1) temukan semua akar x_n = alpha_n dari polinomial univariat g_k(x_n) = 0 (dengan pemfaktoran atau isolasi VCA Bab 10); (2) substitusikan alpha_n ke dalam G_{n-2} untuk memperoleh polinomial univariat dalam x_{n-1}, hitung gcd-nya bila lebih dari satu persamaan, lalu cari akarnya; (3) ulangi mundur hingga x_1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh dari B38-19B: g_4(z) = z^2(z - 1)^2(z^2 + 2z - 1) = 0 memberi akar z = 0, z = 1, dan z = -1 +- sqrt(2). Substitusi z = 0 ke g_3 = 2yz^2 + z^4 - z^2 memberi 0 = 0 (tidak membatasi y), lalu substitusi ke g_2 = y^2 - y - z^2 + z memberi y^2 - y = 0 sehingga y = 0 atau y = 1. Substitusi (y, z) = (0, 0) ke g_1 = x + y + z^2 - 1 memberi x = 1; dan (1, 0) memberi x = 0. Solusi (1,0,0) dan (0,1,0) ditemukan eksak! Latihan: selesaikan secara substitusi balik basis lex {x + y^2 - 1, y^2 - 4}. Kunci: y = +-2, lalu x = 1 - 4 = -3, solusi (-3, 2) dan (-3, -2).</p>
<h4>Batas Cakupan</h4>
<p>Jika akar univariat bernilai irasional (bilangan aljabar seperti -1 + sqrt(2)), substitusi balik eksak menggunakan aritmetika medan perluasan Q(alpha) dari Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-19C, B38-10E. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 3.1.</p>
</details>

<details>
<summary><h3>E. Dimensi ideal dan karakterisasi sistem berdimensi nol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji apakah suatu ideal berdimensi nol langsung dari himpunan suku pemimpin lt(G) serta menghitung jumlah solusi maksimalnya.</p>
<h4>Poin bahasan</h4>
<p>Kriteria Finiteness Theorem: I berdimensi nol &lt;=&gt; untuk setiap x_i ada pangkat murni x_i^(m_i) in &lt;lt(G)&gt;; jumlah solusi dengan multiplisitas = dim_k k[x]/I.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Keterhinggaan (Finiteness Theorem): atas medan tertutup aljabar C, ideal I subseteq C[x_1, ..., x_n] memiliki himpunan solusi berhingga V(I) (berdimensi nol) jika dan hanya jika untuk setiap peubah x_i (i = 1, ..., n), terdapat paling sedikit satu elemen g in G (basis Gröbner) yang suku pemimpinnya berupa pangkat murni c * x_i^(m_i) (m_i &gt;= 0).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika kondisi ini terpenuhi, himpunan monom di luar &lt;lt(G)&gt; (disebut standar monomial) berjumlah berhingga D = dim_C(C[x]/I), dan banyaknya solusi berbeda di V(I) paling banyak D (tepat D jika I adalah ideal radikal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: G = {x^2 - y, y^2 - 1} (lex, x &gt; y) memiliki lt(G) = {x^2, y^2}. Karena pangkat murni x^2 (untuk x) dan y^2 (untuk y) keduanya muncul di &lt;lt(G)&gt;, maka sistem berdimensi nol! Monom di luar &lt;x^2, y^2&gt; adalah {1, x, y, xy}, berjumlah D = 4 solusi. Sebaliknya, pada {x*y - 1, y - z}, tidak ada suku pemimpin berbentuk pangkat murni x^m maupun z^m, sehingga sistem berdimensi &gt;= 1 (solusi tak hingga). Latihan: tentukan jumlah standar monomial (dimensi kuosien) untuk &lt;lt(G)&gt; = &lt;x^3, x*y, y^2&gt;. Kunci: monom di luarnya adalah {1, x, x^2, y}, jadi D = 4.</p>
<h4>Batas Cakupan</h4>
<p>Untuk menentukan dimensi ideal positif (dim = 1 kurva, dim = 2 permukaan, dst.), diperiksa ukuran maksimal himpunan bagian peubah bebas yang tidak memiliki pangkat murni di &lt;lt(G)&gt;.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-17D, B38-19D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 5.3.</p>
</details>

<details>
<summary><h3>F. Hubungan metode eliminasi Gröbner dengan resultan multivariat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih antara resultan Sylvester dan basis Gröbner saat mengeliminasi peubah dari sistem polinomial.</p>
<h4>Poin bahasan</h4>
<p>Resultan untuk 2 persamaan dalam 1 peubah eliminasi; risiko faktor asing (extraneous factors) pada resultan iteratif; keunggulan basis Gröbner untuk &gt;= 3 persamaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk mengeliminasi satu peubah x dari dua persamaan f(x, y) = 0 dan g(x, y) = 0, resultan Sylvester res_x(f, g) menghasilkan satu polinomial dalam y yang tepat membagi atau membangkitkan bagian utama I_1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Namun untuk sistem dengan 3 persamaan atau lebih dalam beberapa peubah eliminasi, pengambilan resultan secara berpasangan bertahap sering memunculkan faktor akar palsu (extraneous factors) dan mengalami ledakan derajat, sedangkan basis Gröbner lex (atau FGLM) menghasilkan himpunan pembangkit eksak untuk seluruh ideal eliminasi I_l tanpa akar palsu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh perbandingan: untuk mengeliminasi t dari x = t^2, y = t^3, resultan res_t(t^2 - x, t^3 - y) = y^2 - x^3 langsung bekerja sangat cepat dalam satu langkah determinan 5x5. Sebaliknya, untuk tiga persamaan kinematika dengan 2 sudut, basis Gröbner (via grevlex + FGLM) jauh lebih bersih dan bebas faktor asing. Latihan: kapan resultan lebih unggul daripada basis Gröbner? Kunci: saat mengeliminasi tepat 1 peubah dari tepat 2 polinomial berparameter.</p>
<h4>Batas Cakupan</h4>
<p>Resultan multivariat (Macaulay resultant) untuk n+1 polinomial homogen dalam n+1 peubah menjadi alternatif lanjut di luar cakupan pengantar ini.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-04D, B38-19B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 3.5 &amp; 3.6.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Implisitisasi, Robotika Kinematika, dan Pembuktian Teorema Geometri</h2></summary>
<p><strong>Catatan:</strong> Menerapkan teori eliminasi dan saturasi basis Gröbner pada tiga domain terapan klasik: implisitisasi kurva/permukaan parametrik, kinematika robotika, pewarnaan graf, serta pembuktian otomatis teorema geometri.</p>
<details>
<summary><h3>A. Implisitisasi kurva dan permukaan parametrik rasional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah persamaan parametrik polinomial maupun rasional menjadi persamaan implisit eksak.</p>
<h4>Poin bahasan</h4>
<p>Kasus parametrik polinomial lewat eliminasi I_l; kasus parametrik rasional dengan peubah bantu saturasi 1 - y_0 * prod q_i(t) untuk membuang penyebut nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kurva/permukaan parametrik polinomial x_i = f_i(t_1, ..., t_m), persamaan implisit diperoleh langsung dari ideal eliminasi &lt;x_1 - f_1, ..., x_n - f_n&gt; intersect k[x_1, ..., x_n].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk parametrik rasional x_i = p_i(t) / q_i(t), bentuk ideal &lt;q_1(t) x_1 - p_1(t), ..., q_n(t) x_n - p_n(t), 1 - y_0 * lcm(q_i)&gt; lalu eliminasi peubah t dan y_0 (menggunakan saturasi terhadap penyebut agar titik kutub q_i(t) = 0 tidak merusak persamaan implisit).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh parametrik lingkaran rasional: x = (1 - t^2)/(1 + t^2), y = 2t/(1 + t^2). Bentuk ideal &lt;(1 + t^2)x - (1 - t^2), (1 + t^2)y - 2t, 1 - w*(1 + t^2)&gt;. Eliminasi t dan w menghasilkan basis tunggal &lt;x^2 + y^2 - 1&gt;! Tanpa persamaan 1 - w*(1 + t^2), solusi palsu t^2 = -1 akan ikut terbawa. Latihan: cari persamaan implisit dari parametrik polinomial x = t^2, y = t^3 - t. Kunci: eliminasi t dari &lt;x - t^2, y - t^3 + t&gt; memberi y^2 - x*(x - 1)^2 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Pada permukaan parametrik rasional dengan base points (titik di mana p_i = q_i = 0 sekaligus), ideal eliminasi menghasilkan persamaan implisit penutup Zariski terkecilnya.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-18D, B38-19B. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 3.3.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan perkalian silang q_i(t)*x_i - p_i(t) = 0 tanpa menambahkan kendala saturasi 1 - w*q_i(t) = 0, sehingga memunculkan komponen palsu saat q_i(t) = 0.</p>
</details>

<details>
<summary><h3>B. Persamaan kinematika maju dan balik lengan robot planar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah sistem persamaan kinematika trigonometrik menjadi polinomial dan menyelesaikannya untuk masalah kinematika balik.</p>
<h4>Poin bahasan</h4>
<p>Substitusi c_i = cos(theta_i), s_i = sin(theta_i) dengan identitas c_i^2 + s_i^2 - 1 = 0; eliminasi sudut untuk mendapat ruang kerja dan sudut sendi target.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kinematika robotika, setiap sendi putar bersudut theta_i dipolynomialkan dengan memperkenalkan pasangan peubah (c_i, s_i) beserta kendala lingkaran c_i^2 + s_i^2 - 1 = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk lengan planar 2-ruas panjang L_1, L_2 menuju target (x, y): sistemnya adalah L_1 c_1 + L_2 c_{12} = x, L_1 s_1 + L_2 s_{12} = y, c_1^2 + s_1^2 = 1, c_{12}^2 + s_{12}^2 = 1. Menghitung basis Gröbner lex (eliminasi ke salah satu sudut) langsung menghasilkan persamaan kuadratik eksak untuk kedua konfigurasi siku-atas dan siku-bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh L_1 = 3, L_2 = 2, target (x, y) = (4, 1): dari rumus jarak r^2 = 17, persamaan polinomial eliminasi untuk sudut relatif atau cos(theta_1) langsung menjadi persamaan kuadratik tunggal dengan dua akar riil yang mencerminkan dua posisi siku yang sah. Latihan: tuliskan identitas polinomial pengganti sin^2(alpha) + cos^2(alpha) = 1. Kunci: s^2 + c^2 - 1 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Pada lengan 6-DOF spasial penuh, konversi ke polinomial memerlukan matriks rotasi ortogonal atau kuaternion ganda beserta optimasi F4/FGLM karena derajatnya tinggi.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-19D. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 6.1 &amp; 6.2.</p>
</details>

<details>
<summary><h3>C. Pemodelan masalah pewarnaan graf 3-warna dengan ideal polinomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun ideal pewarnaan graf dan menguji apakah sebuah graf dapat diwarnai 3 warna dengan basis Gröbner.</p>
<h4>Poin bahasan</h4>
<p>Simpul x_i memenuhi x_i^3 - 1 = 0 (akar ke-3 kesatuan); sisi (i, j) memenuhi x_i^2 + x_i*x_j + x_j^2 = 0; uji Nullstellensatz Lemah (1 in I).</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap simpul i in V dikaitkan dengan peubah x_i dengan persamaan x_i^3 - 1 = 0 (tiga nilai warna = {1, omega, omega^2}). Untuk setiap sisi (i, j) in E, syarat x_i != x_j dinyatakan secara polinomial oleh (x_i^3 - x_j^3)/(x_i - x_j) = x_i^2 + x_i x_j + x_j^2 = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Graf G dapat diwarnai dengan 3 warna jika dan hanya jika sistem polinomial I_G memiliki solusi di C^|V|, yaitu jika dan hanya jika basis Gröbner dari I_G BUKAN {1}!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: graf segitiga K_3 (3 simpul, semua terhubung): x_1^3 - 1 = 0, x_2^3 - 1 = 0, x_3^3 - 1 = 0, serta tiga persamaan sisi. Basis Gröbner-nya bukan {1} sehingga 3-pewarnaan ada (satu untuk setiap simpul). Jika ditambahkan simpul ke-4 yang terhubung ke ketiganya (graf K_4), basis Gröbner langsung runtuh menjadi {1}, membuktikan K_4 tidak 3-pewarnaan! Latihan: mengapa x_i^2 + x_i x_j + x_j^2 = 0 memaksa x_i != x_j? Kunci: jika x_i = x_j, nilainya menjadi 3*x_i^2 != 0 karena x_i^3 = 1.</p>
<h4>Batas Cakupan</h4>
<p>Karakteristik medan koefisien tidak boleh 3 (pakai Q atau F_p dengan p != 3) agar 3 akar kesatuan berbeda dan 3*x_i^2 != 0.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-18E. Rujukan: De Loera (1995) / Cox, Little &amp; O'Shea (2015).</p>
</details>

<details>
<summary><h3>D. Pembuktian otomatis teorema geometri bidang lewat aljabar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengodekan hipotesis dan konklusi teorema geometri bidang ke dalam polinomial dan membuktikannya lewat Trik Rabinowitsch dan saturasi.</p>
<h4>Poin bahasan</h4>
<p>Penetapan koordinat bebas dan terikat; ideal hipotesis H = &lt;h_1, ..., h_r&gt;; konklusi g; penanganan kondisi non-degenerasi via saturasi atau peubah bantu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Suatu konklusi geometri g = 0 mengikuti secara umum dari hipotesis h_1 = 0, ..., h_r = 0 (di luar kasus degenerasi s != 0) jika g berada dalam radikal (H : s^inf), atau secara ekuivalen 1 in &lt;h_1, ..., h_r, 1 - t*g, 1 - u*s&gt;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pembuktian otomatis: (1) tempatkan koordinat awal secara kanonik (misalnya titik A = (0, 0), B = (u_1, 0)) untuk menghilangkan simetri translasi/rotasi; (2) tuliskan kolinearitas, tegak lurus, dan jarak kuadrat sebagai polinomial h_i; (3) uji apakah 1 in &lt;H, 1 - t*g&gt; (atau dengan saturasi kondisi non-degenerasi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh teorema garis tengah segitiga: misalkan A = (0,0), B = (2a, 0), C = (2b, 2c). Titik tengah AC adalah M = (b, c) dan BC adalah N = (a+b, c). Hipotesis sejajar MN dengan AB adalah selisih ordinat c - c = 0 (terpenuhi identik!), dan panjang kuadrat 4*|MN|^2 - |AB|^2 = 4*a^2 - (2a)^2 = 0! Latihan: tuliskan persamaan polinomial bahwa titik P = (x, y) berjarak sama ke A = (0, 0) dan B = (2a, 0). Kunci: x^2 + y^2 - ((x - 2a)^2 + y^2) = 0, yakni 4a*x - 4a^2 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Jika kasus degenerasi (seperti segitiga kolinear c = 0) ikut diizinkan, konklusi tertentu seperti garis tinggi bertemu di satu titik bisa gagal pada kasus degenerasi tersebut sehingga saturasi kondisi non-degenerasi wajib disertakan.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-18D, B38-18E. Rujukan: Cox, Little &amp; O'Shea (2015), Bab 6.4.</p>
</details>

<details>
<summary><h3>E. Batas numerik dan sensitivitas koefisien eksak dalam pemodelan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa polinomial berkoefisien titik mengambang (float) tidak cocok untuk basis Gröbner klasik dan cara menanganinya.</p>
<h4>Poin bahasan</h4>
<p>Instabilitas suku pemimpin akibat pembulatan 1e-16 menjadi tak-nol; hilangnya pembatalan eksak pada S-polinomial; penggunaan bilangan rasional Q eksak atau parameter simbolik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Buchberger bergantung secara diskret pada apakah suatu koefisien tepat sama dengan 0 atau tidak: sebuah suku sisa 10^(-16) * x^5 yang seharusnya 0 akan diperlakukan sebagai suku pemimpin sah dan merusak seluruh basis Gröbner.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan praktis pemodelan simbolik: selalu pertahankan koordinat, parameter, dan konstanta dalam bilangan rasional eksak Q (atau medan fungsi rasional Q(a, b)), dan baru lakukan evaluasi numerik pada polinomial univariat akhir setelah tahap eliminasi selesai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika kemiringan garis 1/3 dimasukkan sebagai 0.333333, sistem dua garis identik berubah menjadi dua garis berpotongan hampir sejajar dengan basis Gröbner meleset jauh dari solusi sebenarnya. Latihan: apa yang terjadi jika pada F4/Buchberger koefisien 0 berubah menjadi 1e-15? Kunci: koefisien pemimpin 1e-15 dianggap tak-nol, memicu pembagian oleh 1e-15 dan ledakan galat numerik eksponensial.</p>
<h4>Batas Cakupan</h4>
<p>Varian basis Gröbner numerik (border bases / approximate Gröbner bases) memang ada dalam riset lanjut, tetapi berada di luar cakupan algoritma simbolik eksak buku ini.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-10G, B38-20D. Rujukan: Cox, Little &amp; O'Shea (2015) / Stetter (2004).</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Pemetaan Desain, Batas Ekosistem CAS, dan Validasi Algoritma Simbolik</h2></summary>
<p><strong>Catatan:</strong> Menutup buku dengan sintesis arsitektur sistem aljabar komputer (CAS), isu penyederhanaan kanonik, batas integrasi simbolik Risch, validasi silang simbolik-numerik, serta panduan pemilihan algoritma dan pengujian unit.</p>
<details>
<summary><h3>A. Arsitektur sistem aljabar komputer dan struktur data polinomial</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih struktur data polinomial yang tepat (rekursif Z[x_1][x_2]... vs terdistribusi) sesuai operasi simbolik yang dominan.</p>
<h4>Poin bahasan</h4>
<p>Representasi pohon ekspresi umum; bentuk rekursif (CRE / recursive representation) untuk GCD &amp; faktorisasi; bentuk terdistribusi (distributed sparse) terurut untuk basis Gröbner.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam representasi rekursif, polinomial di k[x_1, ..., x_n] disimpan sebagai polinomial univariat dalam x_n yang koefisiennya berada di k[x_1, ..., x_{n-1}]. Dalam representasi terdistribusi, polinomial disimpan sebagai daftar terurut pasangan (koefisien, vektor_eksponen) menurut urutan monomial &gt;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Representasi rekursif unggul untuk pembagian dan GCD bertingkat, sedangkan representasi terdistribusi (terutama dengan pengkodean eksponen terkemas bit-packed) unggul untuk pembagian multivariat dan S-polinomial basis Gröbner.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: polinomial 3x^2 y + 2x y^2 - 5x + 1 dalam bentuk rekursif (x utama) adalah (3y)x^2 + (2y^2 - 5)x + 1, sedangkan dalam bentuk terdistribusi (lex, x &gt; y) adalah [(3,(2,1)), (2,(1,2)), (-5,(1,0)), (1,(0,0))]. Latihan: struktur mana yang lebih cocok untuk menghitung rem(S(f, g), G) dengan cepat? Kunci: representasi terdistribusi terurut.</p>
<h4>Batas Cakupan</h4>
<p>Sistem CAS besar sering menyediakan lapisan konversi otomatis antara representasi ekspresi pohon untuk antarmuka pengguna dan representasi terdistribusi/rekursif untuk mesin aljabar.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-01A, B38-11A. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan Algoritma Buchberger langsung di atas pohon ekspresi umum tanpa menormalisasi ke bentuk terdistribusi.</p>
</details>

<details>
<summary><h3>B. Masalah ekspresi membengkak dan penyederhanaan kanonik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan bentuk normal vs bentuk kanonik serta memahami batas ketakterputuskan (undecidability) penyederhanaan ekspresi umum.</p>
<h4>Poin bahasan</h4>
<p>Definisi bentuk kanonik (setiap ekspresi setara memiliki tepat satu representasi); contoh bentuk kanonik polinomial dan fungsi rasional; Teorema Ketakterputuskan Richardson untuk ekspresi dengan fungsi transenden.</p>
<h4>Definisi &amp; notasi</h4>
<p>Suatu penyederhana S adalah bentuk kanonik pada kelas ekspresi E jika untuk setiap e_1, e_2 in E berlaku e_1 == e_2 secara matematis jika dan hanya jika S(e_1) identik secara sintaktis dengan S(e_2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk polinomial multivariat dan fungsi rasional (dengan gcd pembilang-penyebut = 1 dan penyebut monik), bentuk kanonik ada dan dapat dihitung secara algoritmik. Namun, Teorema Richardson membuktikan bahwa untuk kelas ekspresi yang memuat peubah x, bilangan pi, sin(x), |x|, dan exp(x), masalah menguji apakah suatu ekspresi identik sama dengan 0 adalah tak terputuskan (undecidable)!</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: apakah (x^2 - 1)/(x - 1) - (x + 1) bernilai 0? Dalam bentuk kanonik fungsi rasional (setelah pembatalan GCD), ia tereduksi tepat ke 0. Namun untuk identitas trigonometri-eksponensial kompleks yang melibatkan akar bersarang, tidak ada satu algoritma universal yang mampu selalu memutuskan kesamaan nol. Latihan: apakah basis Gröbner tereduksi merupakan bentuk kanonik untuk sebuah ideal? Kunci: ya, setelah urutan monomial &gt; ditetapkan.</p>
<h4>Batas Cakupan</h4>
<p>Di luar polinomial dan fungsi rasional, sistem CAS memakai aturan heuristik dan penyederhanaan kontekstual alih-alih jaminan kanonik mutlak.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-16D, B38-21A. Rujukan: Richardson (1968) / Geddes, Czapor &amp; Labahn (1992), Bab 3.3.</p>
</details>

<details>
<summary><h3>C. Batas metode aljabar simbolik pada integrasi Risch dan fungsi transenden</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami bagaimana integrasi fungsi rasional bertumpu pada GCD bebas kuadrat serta di mana batas aljabar simbolik berakhir.</p>
<h4>Poin bahasan</h4>
<p>Integrasi fungsi rasional via metode Hermite-Ostrogradsky (bebas kuadrat) dan metode Rothstein-Trager (resultan); gambaran singkat menara medan diferensial pada algoritma Risch; kapan integral tak-elementer muncul.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk mengintegralkan fungsi rasional f(x)/g(x) di Q(x) tanpa memfaktorkan g(x) hingga akar irasional, metode Hermite mereduksi bagian berpangkat banyak cukup memakai dekomposisi bebas kuadrat Yun dan identitas Bezout, sementara metode Rothstein-Trager mengekstrak bagian logaritmik lewat resultan res_x(g, f - t*g').</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma Risch menggeneralisasi ide ini ke menara ekstensi logaritmik dan eksponensial, dan mampu MEMBUKTIKAN kapan suatu integral (seperti exp(-x^2) atau sin(x)/x) tidak memiliki antiturunan elementer. Namun implementasi penuh kasus aljabar campuran pada algoritma Risch amat kompleks dan berada di luar aljabar polinomial dasar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh Hermite/Rothstein-Trager: untuk integral 1/(x^2 + 1)^2 dx, reduksi Hermite memisahkan suku rasional x/(2(x^2+1)) dan sisa 1/2 * integral 1/(x^2+1) dx semata-mata lewat GCD(x^2+1, (x^2+1)') dan Euklides Diperluas tanpa faktorisasi kompleks! Latihan: mengapa algoritma integrasi fungsi rasional menghindari faktorisasi atas C? Kunci: karena koefisien polinomial hasil integrasi dapat ditulis secara minimal dalam medan perluasan aljabar kecil (Rothstein-Trager) tanpa akar aproksimasi.</p>
<h4>Batas Cakupan</h4>
<p>Detail konstruksi medan diferensial penuh dari algoritma Risch tidak dibahas di buku ini; fokusnya adalah menunjukkan bagaimana alat GCD, bebas kuadrat, dan resultan dari Bab 3-5 langsung menggerakkan bagian rasionalnya.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-04C, B38-05C. Rujukan: Geddes, Czapor &amp; Labahn (1992), Bab 11 &amp; 12 / Bronstein (2005).</p>
</details>

<details>
<summary><h3>D. Verifikasi silang antara komputasi simbolik dan uji numerik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pengujian cepat kebenaran keluaran simbolik menggunakan evaluasi titik acak dan pemeriksaan sertifikat aljabar.</p>
<h4>Poin bahasan</h4>
<p>Lema Schwartz-Zippel untuk uji nol probabilistik polinomial multivariat; pengecekan sertifikat eksak (s*f + t*g = d, pembagian balik); validasi akar substitusi balik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lema Schwartz-Zippel: jika P in F[x_1, ..., x_n] adalah polinomial tak-nol berderajat total d dan nilai r_1, ..., r_n dipilih secara acak seragam dari himpunan berhingga S subseteq F, maka peluang P(r_1, ..., r_n) = 0 paling besar adalah d / |S|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam alur kerja komputasi simbolik: (1) uji kesamaan dua ekspresi polinomial raksasa dengan mengevaluasi keduanya di beberapa titik acak modulo prima besar p (misalnya p sekitar 2^31); (2) selalu verifikasi hasil GCD, Bezout, faktorisasi, dan basis Gröbner dengan memeriksa sertifikat eksaknya (perkalian balik atau reduksi S-polinomial ke 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: setelah memfaktorkan polinomial berderajat 20 menjadi prod g_i, daripada langsung percaya, uji apakah deg(prod g_i) = 20, lc cocok, dan evaluasi selisih f(r) - prod g_i(r) mod p di 3 titik acak; peluang bug lolos untuk p = 10^9 + 7 dan d = 20 kurang dari (20 / 10^9)^3. Latihan: berapa peluang maksimal f(r) = 0 secara kebetulan jika deg(f) = 10, f != 0, dan r diambil acak dari {0, ..., 999}? Kunci: 10/1000 = 0.01 (1%).</p>
<h4>Batas Cakupan</h4>
<p>Uji probabilistik Schwartz-Zippel cocok untuk penyaringan cepat dan unit testing; untuk bukti matematis formal akhir tetap wajib memakai verifikasi deterministik eksak.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-02C, B38-03C. Rujukan: von zur Gathen &amp; Gerhard (2013), Bab 6.9.</p>
</details>

<details>
<summary><h3>E. Pemilihan algoritma yang tepat berdasarkan domain koefisien</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih algoritma paling tepat dari seluruh isi buku sesuai sifat masukan (univariat vs multivariat, F_q vs Z vs Q, berdimensi nol vs positif).</p>
<h4>Poin bahasan</h4>
<p>Tabel keputusan domain: F_p[x] (Euklides + DDF + CZ/Berlekamp), Z[x]/Q[x] (GCD modular/subresultan + Yun + Hensel + van Hoeij), multivariat (grevlex + F4/Gebauer-Möller + FGLM).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan algoritma simbolik ditentukan oleh tiga sumbu utama: jumlah peubah (univariat vs multivariat), karakteristik dan struktur domain koefisien (F_p, F_{2^r}, Z, Q), serta tujuan akhir (keanggotaan ideal, faktorisasi, atau solusi numerik eksak).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Panduan ringkas: (1) GCD di F_q[x] pakai Euklides/Half-GCD, sedangkan di Z[x] pakai GCD modular + CRT (atau PRS subresultan untuk derajat kecil); (2) Faktorisasi di F_q[x] pakai Musser + DDF + Cantor-Zassenhaus (atau trace untuk char 2), sedangkan di Z[x] pakai Yun + Hensel kuadratik + van Hoeij; (3) Isolasi akar riil pakai Yun + VCA; (4) Sistem multivariat pakai Buchberger/F4 di grevlex lalu FGLM ke lex bila berdimensi nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh skenario: diberikan sistem 4 persamaan derajat 3 atas Q dengan jumlah solusi terhingga, jalur tercepat adalah menghitung basis Gröbner di grevlex (dengan Gebauer-Möller / F4), mengonversi ke lex lewat FGLM, lalu mengisolasi akar polinomial univariat terakhir dengan VCA. Latihan: jalur algoritma mana yang dipilih untuk memfaktorkan polinomial berderajat 50 atas F_{2^16}? Kunci: Musser (jika belum bebas kuadrat) -&gt; DDF -&gt; Cantor-Zassenhaus versi peta jejak (trace).</p>
<h4>Batas Cakupan</h4>
<p>Panduan ini mencakup kasus aljabar eksak standar; masukan dengan parameter simbolik tak tentu k(a, b)[x] memerlukan penanganan prima baik multivariat atau sistem komprehensif.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: seluruh Bab 1 sampai Bab 20. Rujukan: von zur Gathen &amp; Gerhard (2013); Cox, Little &amp; O'Shea (2015).</p>
</details>

<details>
<summary><h3>F. Panduan audit konsistensi dan pengujian unit implementasi simbolik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun kasus uji batas (edge cases) dan uji invarian aljabar pada perangkat lunak aljabar komputer.</p>
<h4>Poin bahasan</h4>
<p>Kasus batas wajib: polinomial 0, konstanta tak-nol, koefisien 0 di tengah, karakteristik 2 dan 3, polinomial tak bebas kuadrat, Swinnerton-Dyer; uji invarian (s*f + t*g == d, NF_G(S) == 0).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengujian implementasi algoritma simbolik yang andal menguji invarian matematis langsung daripada hanya mencocokkan keluaran contoh tunggal: setiap keluaran harus memenuhi identitas aljabarnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftar periksa invarian uji unit: (1) pembagian: f == q*g + r dan deg(r) &lt; deg(g) (atau tidak ada suku r terbagi lt(G)); (2) Euklides Diperluas: s*f + t*g == d dan d monik/primitif; (3) faktorisasi: prod(f_i^e_i) == f dan setiap faktor lolos uji ketaktereduksian; (4) basis Gröbner: setiap pembangkit awal I mereduksi ke 0 oleh G dan setiap S(g_i, g_j) mereduksi ke 0 oleh G.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh bug klasik yang tertangkap kasus batas: sebuah fungsi pembagian polinomial berjalan benar pada masukan umum, tetapi melempar error pembagian nol saat pembaginya polinomial nol atau gagal berhenti ketika pembaginya konstanta 5 jika konvensi deg(0) tidak diset ke -infinity. Kasus batas wajib lainnya di F_2[x] menangkap bug yang lupa membedakan karakteristik genap pada Cantor-Zassenhaus. Latihan: tuliskan dua uji invarian otomatis untuk fungsi groebner_reduced(F). Kunci: (1) untuk semua f in F, NF_G(f) == 0; (2) untuk semua g_i != g_j in G, NF_G(S(g_i, g_j)) == 0, ditambah cek tidak ada suku g_i yang terbagi lt(g_j) untuk i != j.</p>
<h4>Batas Cakupan</h4>
<p>Pengujian properti aljabar ini melengkapi analisis kompleksitas; meskipun bug tersembunyi di cabang ekstrem seperti Swinnerton-Dyer atau karakteristik 2 jarang muncul di uji acak kecil, memasukkannya ke rangkaian uji menjamin keandalan produksi.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat: B38-21E dan seluruh isi buku. Rujukan: Geddes, Czapor &amp; Labahn (1992); von zur Gathen &amp; Gerhard (2013).</p>
</details>
</details>
