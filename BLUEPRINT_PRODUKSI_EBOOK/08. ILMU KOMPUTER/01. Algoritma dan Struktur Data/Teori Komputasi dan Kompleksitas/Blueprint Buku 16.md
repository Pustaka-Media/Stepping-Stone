<h1>Teori Bilangan untuk Komputasi: Modular dan GCD</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Teori bilangan (gcd, extended euclidean, congruence, Chinese remainder theorem, Fermat little theorem); aplikasi (kriptografi, hashing). TIDAK membahas kriptografi (dibahas di Buku 13-18, rumpun Kriptografi Terapan dan Keamanan Data)</p>

<details>
<summary><h2>Bab 1: Fondasi Keterbagian Bilangan Bulat dan Algoritma Pembagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi aksiomatik keterbagian bilangan bulat, algoritma pembagian, representasi basis biner, serta struktur faktorisasi prima sebagai dasar seluruh komputasi modular pada bab-bab berikutnya. Pembahasan dibatasi pada himpunan bilangan bulat dan tidak mencakup aljabar abstrak umum atau gelanggang polinomial.</p>
<details>
<summary><h3>A. Aksioma Keterbagian dan Sifat Aljabar pada Bilangan Bulat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan relasi keterbagian dan sifat transitivitas serta kombinasi linearnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memformalkan relasi a | b pada himpunan bilangan bulat Z, membuktikan sifat refleksif, transitif, dan kombinasi linear keterbagian, serta membedakan kasus pembagi nol secara tepat.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi relasi keterbagian a | b dengan syarat a tidak sama dengan nol</li>
<li>Sifat refleksivitas, antisimetri pada Z+, dan transitivitas keterbagian</li>
<li>Teorema kombinasi linear: jika d | a dan d | b maka d | (ax + by)</li>
<li>Peran pembagi trivial (+1, -1, +n, -n) dan penanganan kasus pembagi 0</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk a, b dalam Z dengan a != 0, dikatakan a membagi habis b (ditulis a | b) jika dan hanya jika terdapat k dalam Z sehingga b = a * k. Jika tidak demikian, ditulis a tidak membagi b. Bilangan a disebut faktor atau pembagi (divisor), sedangkan b disebut kelipatan (multiple). Sumber: Rosen (2011) Bab 1.5; Cormen et al. (2022) Bab 31.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kombinasi linear: (1) Nyatakan a = d*p dan b = d*q untuk suatu p, q dalam Z; (2) Substitusi ke ax + by = d*(p*x + q*y); (3) Karena p*x + q*y dalam Z, simpulkan d | (ax + by). Sifat batas besar: jika a | b dan b != 0, maka |a| ≤ |b|.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui 7 | 84 (karena 84 = 7 * 12) dan 7 | 35 (karena 35 = 7 * 5). Maka 7 membagi 3*84 - 4*35 = 252 - 140 = 112, dan memang 112 = 7 * 16. Latihan: Buktikan dengan definisi formal bahwa jika d | (2n + 3) dan d | (3n + 4) untuk sembarang n dalam Z, maka d | 1, dan tentukan semua nilai d yang mungkin.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas relasi keterbagian pada bilangan bulat Z; tidak membahas keterbagian pada bilangan rasional Q atau gelanggang bilangan bulat Gauss.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat langsung bagi Subbab 1.B (Algoritma Pembagian) dan seluruh Bab 2 tentang Faktor Persekutuan Terbesar.</p>
</details>
<details>
<summary><h3>B. Algoritma Pembagian dan Keunikan Kuosien-Sisa</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan eksistensi dan keunikan hasil bagi serta sisa pembagian pada Z.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan Teorema Algoritma Pembagian untuk menentukan pasangan unik (q, r) pada bilangan positif maupun negatif serta membedakan konvensi modulo pada bahasa pemrograman.</p>
<h4>Poin bahasan</h4><ul>
<li>Pernyataan Teorema Algoritma Pembagian: a = q*n + r dengan 0 ≤ r kurang dari |n|</li>
<li>Bukti eksistensi memakai prinsip terurut rapi (well-ordering principle) dan bukti keunikan</li>
<li>Perbedaan konvensi truncated division (C/Java) dan floored division (Python) untuk bilangan negatif</li>
<li>Operasi div dan mod sebagai fungsi terdefinisi baik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan dividen a dalam Z dan pembagi n dalam Z dengan n lebih dari 0, terdapat bilangan bulat unik q (kuosien/hasil bagi) dan r (sisa/remainder) sedemikian hingga a = q*n + r dan 0 ≤ r kurang dari n. Dalam notasi komputasi, q = floor(a / n) dan r = a mod n. Sumber: Cormen et al. (2022) Bab 31.1; Rosen (2011) Bab 1.5.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika a kurang dari 0 dan bahasa pemrograman menghasilkan sisa negatif r_trunc = a % n dalam (-n, 0), konversi ke residu non-negatif dilakukan dengan rumus r = ((a % n) + n) % n. Contoh: untuk a = -23 dan n = 5, -23 = (-5)*5 + 2 sehingga q = -5 dan r = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung q dan r untuk a = -107 dan n = 12 menurut definisi Euclidean non-negatif. Karena -107 = (-9)*12 + 1 (sebab -108 + 1 = -107), maka q = -9 dan r = 1. Pada C, -107 % 12 menghasilkan -11 sehingga perlu ditambah 12 menjadi 1. Latihan: Tentukan pasangan (q, r) dengan 0 ≤ r kurang dari 17 untuk a = 2025 dan a = -2025.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembagian bilangan bulat dengan pembagi positif; implementasi pembagian presisi ganda (Algoritma D) ditunda ke Bab 16.C.</p>
<h4>Keterkaitan</h4><p>Sisa r yang terdefinisi unik menjadi dasar algoritma Euclidean pada Bab 3 dan relasi kekongruenan pada Bab 5.</p>
</details>
<details>
<summary><h3>C. Representasi Basis Bilangan dan Kompleksitas Ukuran Bit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaitkan representasi basis biner dengan ukuran input dalam analisis kompleksitas algoritma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi bilangan bulat antarbasis secara efisien menggunakan metode Horner dan mengukur kompleksitas algoritma berdasarkan panjang bit L = floor(log2(n)) + 1.</p>
<h4>Poin bahasan</h4><ul>
<li>Teorema representasi basis b ≥ 2 secara unik</li>
<li>Evaluasi polinomial basis lewat skema Horner dalam O(L) operasi</li>
<li>Perbedaan kompleksitas nilai n versus kompleksitas ukuran bit L = O(log n)</li>
<li>Mengapa algoritma O(n) tergolong eksponensial terhadap ukuran input</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Setiap bilangan bulat positif n dapat ditulis secara unik dalam basis b ≥ 2 sebagai n = sum_{i=0}^{k-1} d_i * b^i dengan 0 ≤ d_i kurang dari b dan d_{k-1} != 0. Panjang bit n dalam basis 2 adalah L(n) = floor(log2(n)) + 1 untuk n ≥ 1. Sumber: Shoup (2009) Bab 3.1; Cormen et al. (2022) Bab 31.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema Horner untuk mengonversi deretan digit [d_{k-1}, ..., d_0] ke nilai: inisialisasi v = 0, lalu ulangi v = v * b + d_i untuk i = k-1 turun ke 0. Kompleksitas penjumlahan dua bilangan L-bit adalah O(L), sedangkan perkalian klasik adalah O(L^2).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bilangan desimal n = 1000 memiliki L = floor(log2(1000)) + 1 = 9 + 1 = 10 bit (1111101000_2). Jika algoritma faktorisasi naif berjalan dalam sqrt(n) langkah, pada bilangan 1024-bit diperlukan sekitar 2^512 operasi yang mustahil diselesaikan. Latihan: Hitung panjang bit bilangan n = 10^18 dan tentukan banyak operasi bit perkalian klasik untuk mengkuadratkannya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas representasi floating-point IEEE 754 atau pengodean karakter UTF-8.</p>
<h4>Keterkaitan</h4><p>Konsep ukuran bit L menjadi tolok ukur analisis waktu polinomial pada algoritma Euclidean (Bab 3.D) dan uji keprimaan (Bab 12).</p>
<h4>Kesalahan umum</h4><p>Mengira algoritma berwaktu O(sqrt(n)) sudah efisien untuk bilangan kriptografis, padahal sqrt(n) = 2^(L/2) adalah eksponensial terhadap L.</p>
</details>
<details>
<summary><h3>D. Bilangan Prima, Komposit, dan Kepadatan Distribusi Prima</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas definisi bilangan prima, bukti ketakterhinggaan prima, dan estimasi kepadatan prima untuk kebutuhan pencarian prima acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan bilangan prima dan komposit, merekonstruksi bukti Euklides tentang ketakterhinggaan prima, dan memperkirakan frekuensi prima menggunakan Teorema Bilangan Prima.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi prima p lebih dari 1 yang hanya memiliki pembagi positif 1 dan p</li>
<li>Bukti klasik Euklides mengenai ketakterhinggaan himpunan bilangan prima</li>
<li>Teorema Bilangan Prima: pi(x) ~ x / ln(x)</li>
<li>Implikasi kepadatan prima: rata-rata jarak antarprima di sekitar n adalah ln(n)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan bulat p lebih dari 1 disebut prima jika pembagi positifnya hanyalah 1 dan p; bilangan bulat n lebih dari 1 yang bukan prima disebut komposit. Fungsi hitung prima pi(x) menyatakan banyaknya bilangan prima ≤ x. Sumber: Rosen (2011) Bab 3.1; Cormen et al. (2022) Bab 31.8.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi kepadatan menurut Teorema Bilangan Prima: peluang bilangan ganjil acak sekitar n merupakan prima adalah kira-kira 2 / ln(n). Contoh: untuk bilangan 512-bit (n ~ 2^512), ln(2^512) ~ 354,9, sehingga rata-rata dibutuhkan sekitar 178 kandidat ganjil untuk menemukan satu bilangan prima.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x = 10^6, nilai eksak pi(10^6) = 78.498, sedangkan taksiran x / ln(x) = 1.000.000 / 13,8155 ~ 72.382 (galat relatif sekitar 7,8%). Taksiran yang lebih rapat x / (ln(x) - 1) memberi 78.030. Latihan: Perkirakan berapa banyak bilangan ganjil acak berukuran 256-bit yang rata-rata perlu diuji untuk memperoleh satu bilangan prima.</p>
<h4>Batas Cakupan</h4><p>Hanya menyajikan pernyataan dan penggunaan praktis Teorema Bilangan Prima; bukti analitik kompleks memakai fungsi zeta Riemann berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar bagi saringan Eratosthenes serta analisis jumlah iterasi generator prima pada Bab 12 dan Bab 18.B.</p>
</details>
<details>
<summary><h3>E. Teorema Dasar Aritmetika dan Faktorisasi Kanonik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan ketunggalan faktorisasi prima sebagai jembatan menuju teori FPB, KPK, dan fungsi totient.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan faktorisasi kanonik setiap bilangan bulat n lebih dari 1 dan membuktikan ketunggalan faktorisasi tersebut memakai Lemma Euklides.</p>
<h4>Poin bahasan</h4><ul>
<li>Lemma Euklides: jika p prima dan p | ab, maka p | a atau p | b</li>
<li>Eksistensi faktorisasi prima melalui induksi kuat</li>
<li>Keunikan faktorisasi kanonik hingga urutan faktor</li>
<li>Menghitung banyaknya pembagi positif tau(n) dan jumlah pembagi sigma(n) dari eksponen prima</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Teorema Dasar Aritmetika menyatakan setiap bilangan bulat n lebih dari 1 dapat ditulis secara unik (hingga pengurutan faktor) sebagai n = p_1^{e_1} * p_2^{e_2} * ... * p_k^{e_k} dengan p_1 kurang dari p_2 kurang dari ... kurang dari p_k bilangan prima dan e_i ≥ 1. Banyaknya pembagi positif adalah tau(n) = prod_{i=1}^k (e_i + 1). Sumber: Rosen (2011) Bab 3.5; Shoup (2009) Bab 1.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n = prod p_i^{e_i}, jumlah pembagi positifnya adalah sigma(n) = prod_{i=1}^k (p_i^{e_i + 1} - 1) / (p_i - 1). Nilai tau(n) memiliki batas atas sub-polinomial terhadap n, yakni tau(n) = O(n^epsilon) untuk setiap epsilon lebih dari 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 360 = 2^3 * 3^2 * 5^1, banyaknya pembagi positif adalah tau(360) = (3+1)(2+1)(1+1) = 4 * 3 * 2 = 24 pembagi, dan jumlah semua pembaginya adalah sigma(360) = ((16-1)/1) * ((27-1)/2) * ((25-1)/4) = 15 * 13 * 6 = 1.170. Latihan: Tentukan faktorisasi kanonik, tau(n), dan sigma(n) untuk n = 2.520.</p>
<h4>Batas Cakupan</h4><p>Keunikan faktorisasi hanya berlaku pada domain faktorisasi tunggal seperti Z; metode faktorisasi algoritmik dibahas terpisah pada Bab 13.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan pembuktian karakterisasi FPB/KPK di Bab 2.C dan fungsi multiplikatif phi(n) di Bab 9.B.</p>
</details>
<details>
<summary><h3>F. Aplikasi Keterbagian pada Validasi Data dan Checksum Sederhana</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan penerapan langsung sifat keterbagian dan kongruensi dasar pada deteksi galat input numerik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang aturan cek digit sederhana menggunakan bobot linear dan pembagian sisa serta mengidentifikasi jenis galat transkripsi dan transposisi yang tertangkap.</p>
<h4>Poin bahasan</h4><ul>
<li>Model galat entri data: galat satu digit dan galat transposisi dua digit bersebelahan</li>
<li>Skema bobot tetap modulo 10 dan modulo 11</li>
<li>Mengapa pembagi prima 11 mampu menangkap seluruh transposisi digit tunggal</li>
<li>Batasan checksum linear terhadap manipulasi disengaja</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Check digit (digit periksa) adalah digit tambahan yang dihitung dari digit data sehingga kombinasi linear terbobot sum_{i=1}^k w_i * d_i bernilai 0 modulo m. Sumber: Rosen (2011) Bab 4.5.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk ISBN-10, syarat validitas adalah sum_{i=1}^{10} (11 - i) * d_i ≡ 0 (mod 11), dengan digit ke-10 bernilai 10 ditulis sebagai 'X'. Perubahan satu digit d_j oleh delta != 0 mengubah jumlah sebesar (11 - j)*delta yang tidak pernah habis dibagi 11 karena 11 prima dan 1 ≤ 11-j ≤ 10.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji ISBN-10 0-306-40615-2. Jumlah terbobot: 10(0)+9(3)+8(0)+7(6)+6(4)+5(0)+4(6)+3(1)+2(5)+1(2) = 0+27+0+42+24+0+24+3+10+2 = 132. Karena 132 = 11 * 12, maka 132 ≡ 0 (mod 11), sehingga valid. Latihan: Tentukan digit periksa ke-10 untuk awalan ISBN-10 0-201-89683-?.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas deteksi galat tak disengaja berbasis keterbagian; skema cek digit non-abelian (Verhoeff) dan kriptografis dibahas pada Bab 17.C.</p>
<h4>Keterkaitan</h4><p>Menjembatani konsep keterbagian Bab 1 dengan aritmetika modular Bab 5 dan aplikasi verifikasi integritas pada Bab 17.</p>
<h4>Kesalahan umum</h4><p>Memakai bobot yang memiliki faktor persekutuan dengan modulus m (misalnya bobot 5 pada mod 10), sehingga galat perubahan +2 atau +4 pada digit tersebut tidak terdeteksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Faktor Persekutuan Terbesar (FPB) dan Sifat Strukturalnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji sifat teoretis Faktor Persekutuan Terbesar (FPB/GCD), Kelipatan Persekutuan Terkecil (KPK/LCM), bilangan koprima, serta Identitas Bézout sebelum masuk ke algoritma komputasinya pada Bab 3 dan 4.</p>
<details>
<summary><h3>A. Definisi Formal FPB dan Sifat Komparatif Pembagi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan definisi formal gcd(a, b) termasuk kasus nol dan bilangan negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan gcd(a, b) secara presisi pada Z, menangani kasus khusus gcd(a, 0) = |a|, serta membuktikan bahwa setiap pembagi persekutuan membagi habis gcd(a, b).</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi gcd(a, b) sebagai pembagi persekutuan terbesar untuk (a, b) != (0, 0)</li>
<li>Konvensi standar gcd(0, 0) = 0 dan sifat simetri gcd(a, b) = gcd(|a|, |b|)</li>
<li>Sifat universal: c | a dan c | b jika dan hanya jika c | gcd(a, b)</li>
<li>Sifat reduksi penjumlahan: gcd(a, b) = gcd(a, b + k*a) untuk sembarang k dalam Z</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk a, b dalam Z yang tidak keduanya nol, Faktor Persekutuan Terbesar gcd(a, b) adalah bilangan bulat positif terbesar d sedemikian hingga d | a dan d | b. Secara konvensi komputasi, gcd(0, 0) = 0 dan gcd(a, 0) = |a|. Sumber: Cormen et al. (2022) Bab 31.2; Knuth (1997) Seksi 4.5.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Sifat invarian terhadap kelipatan: untuk setiap a, b, k dalam Z, himpunan pembagi persekutuan (a, b) identik dengan himpunan pembagi persekutuan (a, b - k*a), sehingga gcd(a, b) = gcd(a, a mod b) ketika b lebih dari 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pembagi positif dari 48 adalah {1,2,3,4,6,8,12,16,24,48} dan dari 180 adalah {1,2,3,4,5,6,9,10,12,15,18,20,30,36,45,60,90,180}. Irisannya {1,2,3,4,6,12} yang semuanya membagi 12 = gcd(48, 180). Latihan: Buktikan bahwa gcd(a, b) = gcd(-a, b) dan tentukan nilai gcd(-54, 0) serta gcd(72, -108).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada FPB dua bilangan bulat; FPB untuk himpunan multi-variabel dibahas pada Bab 4.E.</p>
<h4>Keterkaitan</h4><p>Sifat gcd(a, b) = gcd(b, a mod b) menjadi inti pembuktian kebenaran Algoritma Euclidean di Bab 3.A.</p>
</details>
<details>
<summary><h3>B. Kelipatan Persekutuan Terkecil (KPK) dan Relasi FPB-KPK</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan definisi lcm(a, b) dan cara aman menghitungnya guna menghindari integer overflow.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan Kelipatan Persekutuan Terkecil melalui relasi gcd(a, b) * lcm(a, b) = |a * b| serta mengimplementasikan perhitungan bebas overflow.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi lcm(a, b) untuk bilangan bulat tak nol</li>
<li>Teorema perkalian: gcd(a, b) * lcm(a, b) = |a * b|</li>
<li>Urutan operasi anti-overflow: (|a| / gcd(a, b)) * |b|</li>
<li>Aplikasi KPK pada sinkronisasi siklus periodik dan penjadwalan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk a, b != 0, Kelipatan Persekutuan Terkecil lcm(a, b) adalah bilangan bulat positif terkecil m sedemikian hingga a | m dan b | m. Jika salah satu argumen 0, didefinisikan lcm(a, 0) = 0. Sumber: Rosen (2011) Bab 3.3; Knuth (1997) Seksi 4.5.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Rumus komputasi aman terhadap overflow pada tipe integer bertanda 64-bit: lcm(a, b) = (abs(a) // gcd(a, b)) * abs(b). Operasi pembagian dilakukan terlebih dahulu karena gcd(a, b) dijamin membagi habis abs(a).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan a = 2.000.000.000 dan b = 3.000.000.000 pada integer 64-bit atau 32-bit. Jika dikalikan dulu, a * b = 6 * 10^18 melebihi batas 32-bit. Dengan gcd(a, b) = 10^9, maka (2*10^9 / 10^9) * 3*10^9 = 6*10^9 dihitung lebih aman. Untuk a = 84 dan b = 90, gcd(84, 90) = 6, sehingga lcm(84, 90) = (84/6)*90 = 14*90 = 1.260. Latihan: Dua tugas periodik berjalan setiap 420 ms dan 525 ms. Tentukan selang waktu pertemuan serentak mereka.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas lcm untuk tiga atau lebih bilangan secara simultan lewat faktorisasi, melainkan lewat reduksi iteratif lcm(a, lcm(b, c)).</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi penyamaan periode dalam Teorema Sisa Tiongkok non-koprima pada Bab 7.D.</p>
<h4>Kesalahan umum</h4><p>Menggeneralisasi rumus gcd(a,b,c)*lcm(a,b,c) = a*b*c untuk tiga bilangan, padahal rumus tersebut hanya berlaku untuk dua bilangan (contoh: gcd(2,2,2)*lcm(2,2,2) = 2*2 = 4 != 8).</p>
</details>
<details>
<summary><h3>C. Karakterisasi FPB dan KPK Lewat Eksponen Faktorisasi Prima</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memvisualisasikan FPB dan KPK sebagai operasi minimum dan maksimum pada vektor eksponen prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekspresikan FPB dan KPK lewat eksponen prima min(a_i, b_i) dan max(a_i, b_i) serta membuktikan identitas distribusi antar keduanya.</p>
<h4>Poin bahasan</h4><ul>
<li>Representasi eksponen kanonik a = prod p_i^{alpha_i} dan b = prod p_i^{beta_i}</li>
<li>Rumus eksponen: gcd memakai min(alpha_i, beta_i), lcm memakai max(alpha_i, beta_i)</li>
<li>Bukti identitas gcd * lcm = a * b dari fakta min(x,y) + max(x,y) = x + y</li>
<li>Struktur kekisi (lattice) keterbagian pada bilangan bulat positif</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan p_1, ..., p_k memuat seluruh faktor prima dari a atau b, sehingga a = prod p_i^{alpha_i} dan b = prod p_i^{beta_i} dengan alpha_i, beta_i ≥ 0. Maka gcd(a, b) = prod p_i^{min(alpha_i, beta_i)} dan lcm(a, b) = prod p_i^{max(alpha_i, beta_i)}. Sumber: Rosen (2011) Bab 3.5; Shoup (2009) Bab 1.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiga bilangan a, b, c berlaku identitas inklusi-eksklusi eksponen: lcm(a, b, c) = (a*b*c * gcd(a, b, c)) / (gcd(a,b) * gcd(b,c) * gcd(a,c)). Bukti langsung berasal dari max(x,y,z) = x + y + z - min(x,y) - min(y,z) - min(x,z) + min(x,y,z).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan a = 2^4 * 3^2 * 5^0 = 144 dan b = 2^2 * 3^3 * 5^1 = 540. Maka gcd(144, 540) = 2^2 * 3^2 * 5^0 = 36, dan lcm(144, 540) = 2^4 * 3^3 * 5^1 = 2.160. Terlihat 36 * 2.160 = 77.760 = 144 * 540. Latihan: Tentukan gcd(a,b,c) dan lcm(a,b,c) jika a = 2^3 * 3 * 7^2, b = 2^2 * 3^2 * 5, dan c = 2 * 5^2 * 7.</p>
<h4>Batas Cakupan</h4><p>Metode ini digunakan untuk pembuktian teoretis dan bilangan kecil, bukan untuk komputasi algoritmik bilangan besar.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Teorema Dasar Aritmetika (Bab 1.E) dengan pembuktian sifat multiplikatif fungsi totient (Bab 9.B).</p>
</details>
<details>
<summary><h3>D. Relatif Prima (Koprima) dan Himpunan Koprima Berpasangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan konsep koprima secara keseluruhan dan koprima berpasangan yang krusial pada Teorema Sisa Tiongkok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan syarat koprima himpunan gcd(a_1, ..., a_k) = 1 dengan syarat lebih ketat koprima berpasangan gcd(a_i, a_j) = 1 untuk setiap i != j.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi dua bilangan relatif prima: gcd(a, b) = 1</li>
<li>Sifat penting: jika gcd(a, b) = 1 dan a | bc, maka a | c</li>
<li>Perbedaan koprima secara kolektif (mutually coprime) vs koprima berpasangan (pairwise coprime)</li>
<li>Peluang dua bilangan acak bersifat koprima: 6 / pi^2 (~60,79%)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dua bilangan bulat a dan b disebut relatif prima (koprima) jika gcd(a, b) = 1. Himpunan bilangan {m_1, ..., m_k} disebut koprima berpasangan jika gcd(m_i, m_j) = 1 untuk semua i != j. Sumber: Rosen (2011) Bab 3.3; Cormen et al. (2022) Bab 31.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Sifat pembatalan koprima: jika gcd(a, m) = 1 dan gcd(b, m) = 1, maka gcd(ab, m) = 1. Juga, jika a | n, b | n, dan gcd(a, b) = 1, maka (a * b) | n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Himpunan {6, 10, 15} memiliki gcd(6, 10, 15) = 1 sehingga koprima secara kolektif, namun tidak koprima berpasangan karena gcd(6, 10) = 2, gcd(6, 15) = 3, dan gcd(10, 15) = 5. Akibatnya {6, 10, 15} tidak dapat langsung memakai CRT bentuk dasar. Latihan: Berikan contoh tiga bilangan komposit yang semuanya koprima berpasangan dan hitung produk serta KPK-nya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas distribusi densitas bilangan bebas kuadrat (square-free) secara analitik mendalam.</p>
<h4>Keterkaitan</h4><p>Syarat koprima berpasangan merupakan hipotesis utama Teorema Sisa Tiongkok (Bab 7.A) dan grup multiplikatif Z_n* (Bab 5.E).</p>
</details>
<details>
<summary><h3>E. Identitas Bézout sebagai Kombinasi Linear Terkecil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan keberadaan koefisien Bézout secara non-konstruktif sebelum algoritmanya dibahas di Bab 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan Identitas Bézout menggunakan prinsip terurut rapi dan menjelaskan mengapa gcd(a, b) adalah bilangan bulat positif terkecil berbentuk ax + by.</p>
<h4>Poin bahasan</h4><ul>
<li>Himpunan kombinasi linear S = {ax + by : x, y dalam Z, ax + by lebih dari 0}</li>
<li>Bukti elemen terkecil d dalam S membagi a dan b</li>
<li>Konsekuensi: ax + by = c memiliki solusi bulat jika dan hanya jika gcd(a, b) | c</li>
<li>Karakterisasi koprima: gcd(a, b) = 1 jika dan hanya jika ada x, y dengan ax + by = 1</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Identitas Bézout menyatakan bahwa untuk setiap a, b dalam Z yang tidak keduanya nol, terdapat bilangan bulat x dan y sedemikian hingga ax + by = gcd(a, b). Lebih jauh, setiap kombinasi linear ax + by merupakan kelipatan dari gcd(a, b). Sumber: Cormen et al. (2022) Bab 31.2; Shoup (2009) Bab 1.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika d = min{ax + by lebih dari 0 : x, y dalam Z}, tuliskan a = q*d + r dengan 0 ≤ r kurang dari d. Maka r = a - q(ax + by) = a(1 - qx) + b(-qy). Jika r lebih dari 0 maka r dalam S, bertentangan dengan minimalitas d. Jadi r = 0 dan d | a; serupa d | b, sehingga d = gcd(a, b).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk a = 15 dan b = 21, gcd(15, 21) = 3. Kombinasi linear positif terkecil adalah 15(3) + 21(-2) = 45 - 42 = 3. Bilangan seperti 10 tidak mungkin dibentuk dari 15x + 21y karena 3 tidak membagi 10. Latihan: Tunjukkan secara aljabar bahwa jika 5x + 8y = 1, maka himpunan {10x + 16y : x, y dalam Z} hanya menghasilkan kelipatan 2.</p>
<h4>Batas Cakupan</h4><p>Subbab ini fokus pada pembuktian eksistensi; algoritma konstruktif pencari nilai x dan y dibahas lengkap pada Bab 4.</p>
<h4>Keterkaitan</h4><p>Menjadi tulang punggung pembuktian eksistensi invers modular (Bab 6.A) dan penyelesaian persamaan Diophantine linear (Bab 4.C).</p>
<h4>Kesalahan umum</h4><p>Menganggap pasangan (x, y) pada Identitas Bézout bersifat tunggal, padahal terdapat tak hingga banyak pasangan (x + k*(b/d), y - k*(a/d)).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Algoritma Euclidean Klasik dan Analisis Kompleksitasnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih dari teori ke algoritma dengan memaparkan Algoritma Euclidean, bukti kebenarannya, analisis kasus terburuk bilangan Fibonacci (Teorema Lamé), kompleksitas bit, serta varian biner (Stein).</p>
<details>
<summary><h3>A. Reduksi Euclidean Berbasis Sisa Pembagian</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan langkah rekursif dan iteratif Algoritma Euclidean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan pseudokode versi rekursif dan iteratif Algoritma Euclidean serta melacak setiap langkah pembagian pada pasangan bilangan bulat.</p>
<h4>Poin bahasan</h4><ul>
<li>Relasi rekurensi gcd(a, b) = gcd(b, a mod b) dengan basis gcd(a, 0) = a</li>
<li>Implementasi iteratif in-place yang bebas risiko stack overflow</li>
<li>Pelacakan tabel nilai (a, b, q, r) pada setiap iterasi</li>
<li>Perbandingan efisiensi terhadap metode pencarian faktor persekutuan naif</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Euclidean menghitung FPB dua bilangan non-negatif (a, b) dengan mengganti pasangan (a, b) menjadi (b, a mod b) berulang kali hingga elemen kedua menjadi 0; elemen pertama yang tersisa adalah gcd(a, b). Sumber: Cormen et al. (2022) Bab 31.2; Knuth (1997) Seksi 4.5.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Iterasi loop: while b != 0: (a, b) = (b, a % b); return abs(a). Kompleksitas ruang adalah O(1) pada versi iteratif, sedangkan versi rekursif memerlukan O(log(min(a, b))) ruang stack.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung gcd(252, 105). Langkah 1: 252 = 2*105 + 42 → gcd(105, 42). Langkah 2: 105 = 2*42 + 21 → gcd(42, 21). Langkah 3: 42 = 2*21 + 0 → gcd(21, 0) = 21. Hanya butuh 3 kali modulo. Latihan: Lacak seluruh langkah iterasi Algoritma Euclidean untuk pasangan (1.071, 462) dan catat banyaknya operasi modulo.</p>
<h4>Batas Cakupan</h4><p>Hanya mengembalikan nilai d = gcd(a, b) tanpa menyimpan koefisien x dan y.</p>
<h4>Keterkaitan</h4><p>Menjadi kerangka dasar bagi Algoritma Extended Euclidean pada Bab 4.A.</p>
<h4>Kesalahan umum</h4><p>Membiarkan kondisi a kurang dari b di awal dianggap error, padahal satu iterasi pertama otomatis menukar posisi (a, b) menjadi (b, a).</p>
</details>
<details>
<summary><h3>B. Bukti Kebenaran dan Terminasi Algoritma Euclidean</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan secara formal bahwa Algoritma Euclidean selalu berhenti dan menghasilkan FPB yang benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun bukti kebenaran parsial memakai invarian loop serta membuktikan terminasi lewat penurunan monoton ketat pada sisa pembagian.</p>
<h4>Poin bahasan</h4><ul>
<li>Invarian loop: pada setiap awal iterasi, gcd(a, b) = gcd(a_0, b_0)</li>
<li>Bukti terminasi: barisan sisa b_0 lebih dari b_1 lebih dari b_2 lebih dari ... ≥ 0 harus mencapai 0 dalam langkah berhingga</li>
<li>Fakta bahwa dua iterasi berurutan selalu memperkecil argumen kedua minimal setengahnya</li>
<li>Validasi kasus tepi: b_0 = 0 dan a_0 kurang dari b_0</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Invarian loop dalam verifikasi algoritma adalah properti logika yang bernilai benar sebelum iterasi pertama dan tetap benar setelah setiap eksekusi badan loop. Sumber: Cormen et al. (2022) Bab 31.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Lema penyusutan dua langkah: jika a lebih dari b lebih dari 0, maka a mod b kurang dari a / 2. Bukti: jika b ≤ a/2 maka a mod b kurang dari b ≤ a/2; jika b lebih dari a/2 maka a mod b = a - b kurang dari a/2. Akibatnya, setelah 2 iterasi, nilai (a, b) menyusut minimal oleh faktor 2, sehingga iterasi maksimum adalah 2*log2(b) + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mulai dengan (a, b) = (100, 61). Langkah 1: (61, 39). Langkah 2: (39, 22). Terlihat a_2 = 39 kurang dari 100/2 = 50 dan b_2 = 22 kurang dari 61/2 = 30,5. Setelah dua langkah, kedua argumen turun lebih dari setengah. Latihan: Buktikan bahwa untuk setiap pasangan a lebih dari b lebih dari 0, pernyataan a_k + b_k ≤ (2/3)^(k) * (a_0 + b_0) tidak selalu berlaku pada 1 langkah, tetapi selalu berlaku penyusutan faktor 2 setiap 2 langkah.</p>
<h4>Batas Cakupan</h4><p>Bukti diasumsikan pada model aritmetika bilangan bulat eksak tanpa galat pembulatan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan intuisi batas logaritmik sebelum analisis tepat Teorema Lamé di Bab 3.C.</p>
</details>
<details>
<summary><h3>C. Kasus Terburuk Bilangan Fibonacci dan Teorema Lamé</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menganalisis pasangan input yang memaksimalkan jumlah langkah Algoritma Euclidean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan hubungan antara bilangan Fibonacci berurutan dengan kasus terburuk Algoritma Euclidean dan menerapkan batas Teorema Lamé.</p>
<h4>Poin bahasan</h4><ul>
<li>Barisan Fibonacci F_0 = 0, F_1 = 1, F_k = F_{k-1} + F_{k-2}</li>
<li>Lema Lamé: jika Algoritma Euclidean butuh k ≥ 1 langkah pada (a, b) dengan a lebih dari b, maka a ≥ F_{k+2} dan b ≥ F_{k+1}</li>
<li>Batas langkah terhadap jumlah digit desimal: maksimum 5 kali banyaknya digit b</li>
<li>Perbandingan kasus rata-rata (sekitar 12*ln(2)/pi^2 * ln(b) ~ 0,843 * ln(b) langkah)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Teorema Lamé (1844) menyatakan bahwa banyaknya pembagian pada Algoritma Euclidean untuk dua bilangan bulat positif tidak pernah melebihi lima kali banyaknya digit desimal dari bilangan yang lebih kecil. Sumber: Cormen et al. (2022) Bab 31.2; Knuth (1997) Seksi 4.5.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena F_{k+1} ≥ phi^{k-1} dengan phi = (1 + sqrt(5))/2 ~ 1,61803, jika b kurang dari F_{k+1}, iterasi kurang dari k. Secara tepat, jumlah langkah k memenuhi k ≤ floor(log_phi(sqrt(5) * b)). Pada pasangan (F_{k+2}, F_{k+1}), semua kuosien bernilai 1 hingga langkah terakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk (F_8, F_7) = (21, 13): (21, 13) → (13, 8) → (8, 5) → (5, 3) → (3, 2) → (2, 1) → (1, 0), membutuhkan tepat 6 langkah. Digit desimal 13 adalah 2, dan 6 ≤ 5 * 2 = 10. Latihan: Tentukan pasangan bilangan (a, b) terkecil dengan a lebih dari b yang memerlukan tepat 8 langkah iterasi modulo pada Algoritma Euclidean.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas distribusi rata-rata koefisien hasil bagi parsial (konstanta Khinchin / Gauss-Kuzmin) secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa Algoritma Euclidean tetap sangat cepat bahkan pada bilangan ribuan bit di Bab 3.D dan 16.</p>
</details>
<details>
<summary><h3>D. Kompleksitas Waktu Bit pada Bilangan Besar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan jumlah iterasi pembagian dengan total operasi bit saat operand berukuran ratusan atau ribuan bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan kompleksitas waktu bit O(L^2) untuk Algoritma Euclidean klasik pada bilangan L-bit dan membedakannya dari batas naif O(L^3).</p>
<h4>Poin bahasan</h4><ul>
<li>Mengapa estimasi naif O(L) iterasi * O(L^2) pembagian = O(L^3) terlalu longgar</li>
<li>Analisis teleskopik: biaya pembagian bergantung pada (len(a) - len(b) + 1) * len(b)</li>
<li>Penjumlahan teleskopik panjang bit menghasilkan total kompleksitas bit O(L^2)</li>
<li>Pengenalan gagasan algoritma Lehmer-Euclidean untuk bilangan sangat besar</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas waktu bit menghitung total operasi logika dasar (penjumlahan/pengurangan bit tunggal) yang dibutuhkan saat ukuran operand L = O(log a) tumbuh. Sumber: Shoup (2009) Bab 4.2; Knuth (1997) Seksi 4.5.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada langkah ke-i dengan sisa r_i, biaya pembagian r_{i-1} oleh r_i berbanding lurus dengan L(r_i) * (L(r_{i-1}) - L(r_i) + 1) ≤ L * (L(r_{i-1}) - L(r_i) + 1). Jika dijumlahkan dari i = 1 sampai k = O(L), deret selisih panjang bit saling meniadakan (teleskopik) menjadi O(L) * O(L) = O(L^2).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika kebanyakan langkah Algoritma Euclidean memiliki kuosien q = 1 atau q kecil, biaya tiap langkah hanyalah beberapa pengurangan O(L), dan langkah dengan q besar (selisih bit besar) hanya terjadi beberapa kali. Total operasi bit untuk dua bilangan 1024-bit kira-kira sebanding dengan satu kali perkalian 1024-bit. Latihan: Jelaskan secara matematis mengapa jika suatu langkah memiliki q ≥ 2^10, jumlah sisa langkah sesudahnya berkurang minimal 10 kali lebih cepat.</p>
<h4>Batas Cakupan</h4><p>Hanya menganalisis kompleksitas waktu bit algoritma Euclidean klasik O(L^2); algoritma sub-kuadratik Half-GCD (O(L log^2 L)) hanya disinggung sebagai rujukan lanjutan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan efisiensi BigInt pada Bab 16 dan benchmark pada Bab 18.D.</p>
<h4>Kesalahan umum</h4><p>Menulis kompleksitas waktu bit Algoritma Euclidean sebagai O(L^3) tanpa memperhitungkan sifat teleskopik ukuran kuosien.</p>
</details>
<details>
<summary><h3>E. Varian Euclidean Biner (Algoritma Stein) Tanpa Pembagian</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan Algoritma Stein yang mengganti operasi pembagian mahal dengan pergeseran bit dan pengurangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan tiga aturan reduksi paritas pada Algoritma Stein dan menilai kapan algoritma biner ini lebih unggul dari Euclidean klasik pada arsitektur perangkat keras.</p>
<h4>Poin bahasan</h4><ul>
<li>Tiga aturan reduksi: kedua genap, satu genap satu ganjil, kedua ganjil</li>
<li>Penggunaan operasi bit shift kanan (geser-kanan 1) dan trailing zero count (CTZ)</li>
<li>Bukti kebenaran: untuk u, v ganjil, |u - v| selalu genap</li>
<li>Kompleksitas O(L^2) dengan konstanta tersembunyi lebih rendah pada CPU tanpa unit pembagi cepat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Stein (Binary GCD, 1967) menghitung gcd(u, v) hanya memakai pengurangan, perbandingan, dan pergeseran bit ke kanan berdasarkan sifat: (1) gcd(2u, 2v) = 2*gcd(u, v); (2) gcd(2u, v) = gcd(u, v) jika v ganjil; (3) gcd(u, v) = gcd(|u - v|, min(u, v)) jika keduanya ganjil. Sumber: Knuth (1997) Seksi 4.5.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi faktor persekutuan pangkat dua k = ctz(u | v). Buang faktor 2 dari u dengan u lebih dari ≥ ctz(u). Dalam loop: buang faktor 2 dari v dengan v lebih dari ≥ ctz(v); jika u lebih dari v tukar(u, v); v = v - u; ulangi hingga v == 0. Kembalikan u geser-kiri k.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung gcd(48, 18) dengan Stein. Faktor 2 bersama k = 1 (keduanya habis dibagi 2), sisa (24, 9). 24 genap → (12, 9) → (6, 9) → (3, 9). Keduanya ganjil: |9-3| = 6 → (3, 6) → (3, 3) → |3-3| = 0, hasil 3 geser-kiri 1 = 6. Latihan: Lacak eksekusi Algoritma Stein untuk pasangan (108, 76) dan hitung banyak operasi pengurangan yang terjadi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Stein untuk FPB dasar; versi Extended Binary GCD untuk invers modular lebih kompleks dan hanya diringkas secara konseptual.</p>
<h4>Keterkaitan</h4><p>Menjadi pembanding utama dalam studi kasus benchmark Bab 18.D bersama Bab 3.A.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Algoritma Extended Euclidean dan Persamaan Diophantine Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas Algoritma Euclidean agar sekaligus menghasilkan koefisien Bézout (x, y), lalu menerapkannya untuk memecahkan persamaan Diophantine linear dua dan multi-variabel.</p>
<details>
<summary><h3>A. Pelacakan Koefisien Bézout Secara Iteratif dan Rekursif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan rumus pembaruan koefisien x dan y sepanjang iterasi Euclidean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Algoritma Extended Euclidean baik secara rekursif maupun iteratif serta membuktikan invarian r_i = a*x_i + b*y_i pada tiap langkah.</p>
<h4>Poin bahasan</h4><ul>
<li>Hubungan rekursif balik: jika b*x' + (a mod b)*y' = d, maka x = y' dan y = x' - floor(a/b)*y'</li>
<li>Formulasi iteratif maju dengan tiga pasang variabel (r, x, y)</li>
<li>Invarian: pada setiap baris tabel, r_i = a*x_i + b*y_i selalu terpenuhi</li>
<li>Batas besar koefisien hasil: |x| ≤ |b|/(2d) dan |y| ≤ |a|/(2d) saat a, b lebih dari d</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Extended Euclidean (EEA) menerima input (a, b) dan mengembalikan tripel (d, x, y) sedemikian hingga d = gcd(a, b) dan a*x + b*y = d. Sumber: Cormen et al. (2022) Bab 31.2; Shoup (2009) Bab 4.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Versi iteratif: mulai dengan (r0, r1) = (a, b), (x0, x1) = (1, 0), (y0, y1) = (0, 1). Selama r1 != 0: q = r0 // r1; (r0, r1) = (r1, r0 - q*r1); (x0, x1) = (x1, x0 - q*x1); (y0, y1) = (y1, y0 - q*y1). Hasil akhir adalah (r0, x0, y0).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk (a, b) = (99, 78): baris 0: (r=99, x=1, y=0); baris 1: (r=78, x=0, y=1); q=1 → (21, 1, -1); q=3 → (15, -3, 4); q=1 → (6, 4, -5); q=2 → (3, -11, 14); q=2 → (0, 26, -33). Jadi gcd(99, 78) = 3 dengan 99*(-11) + 78*(14) = -1089 + 1092 = 3. Latihan: Jalankan tabel EEA iteratif untuk (a, b) = (240, 46) dan verifikasi hasil a*x + b*y = d.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas EEA untuk bilangan bulat; versi untuk polinomial di atas lapangan berhingga berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Menjadi mesin komputasi utama untuk menghitung invers modular pada Bab 6.B dan menggabungkan modulus pada Bab 7.C.</p>
</details>
<details>
<summary><h3>B. Representasi Matriks Transformasi Euclidean</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memandang langkah-langkah Extended Euclidean sebagai perkalian matriks unimodular 2x2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan setiap langkah pembagian Euclidean sebagai matriks 2x2 berdeterminan -1 dan memahami kegunaannya pada algoritma matriks cepat.</p>
<h4>Poin bahasan</h4><ul>
<li>Matriks langkah T_q = [[0, 1], [1, -q]] dan sifat det(T_q) = -1</li>
<li>Produk matriks berantai U = T_{q_k} * ... * T_{q_1} dengan det(U) = (-1)^k</li>
<li>Baris pertama U * [a, b]^T menghasilkan [d, 0]^T sehingga baris pertama U berisi (x, y)</li>
<li>Hubungan baris kedua U dengan rasio +/- (b/d, -a/d)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Setiap langkah reduksi (r_{i-1}, r_i) → (r_i, r_{i-1} - q_i * r_i) setara dengan perkalian vektor kolom [r_{i-1}, r_i]^T dari kiri oleh matriks elemen dasar M_i = [[0, 1], [1, -q_i]]. Sumber: Knuth (1997) Seksi 4.5.2; Shoup (2009) Bab 4.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika U = [[x, y], [u, v]] adalah hasil perkalian semua matriks langkah dari kanan ke kiri, maka U * [a, b]^T = [d, 0]^T, yang berarti a*x + b*y = d dan a*u + b*v = 0. Karena |det(U)| = 1, maka x*v - y*u = (-1)^k.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk (252, 105), kuosiennya adalah q_1 = 2, q_2 = 2, q_3 = 2. Matriksnya M_3*M_2*M_1 = [[0,1],[1,-2]] * [[0,1],[1,-2]] * [[0,1],[1,-2]] = [[-2, 5], [5, -12]]. Cek baris pertama: (-2)*252 + 5*105 = -504 + 525 = 21 = d. Latihan: Susun matriks transformasi U untuk pasangan (89, 55) dan verifikasi determinannya bernilai +1 atau -1.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau kerangka matriks 2x2 untuk pasangan dua bilangan bulat; tidak menurunkan algoritma Half-GCD secara lengkap.</p>
<h4>Keterkaitan</h4><p>Memperjelas struktur aljabar dari EEA di Bab 4.A dan menjelaskan kemunculan solusi homogen (-b/d, a/d) pada Bab 4.C.</p>
</details>
<details>
<summary><h3>C. Persamaan Diophantine Linear Dua Variabel ax + by = c</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan kriteria kelarutan dan prosedur lengkap menyelesaikan persamaan Diophantine linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah persamaan ax + by = c memiliki solusi bilangan bulat dan mengkonstruksi satu solusi partikular dari hasil EEA.</p>
<h4>Poin bahasan</h4><ul>
<li>Syarat perlu dan cukup eksistensi solusi: d = gcd(a, b) harus membagi c</li>
<li>Konstruksi solusi partikular: kalikan koefisien Bézout (x_0, y_0) dengan faktor skala c/d</li>
<li>Penanganan koefisien a atau b yang bernilai negatif atau nol</li>
<li>Interpretasi geometris titik kisi (lattice points) pada garis lurus ax + by = c</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan Diophantine linear dua variabel adalah persamaan berbentuk a*x + b*y = c dengan koefisien a, b, c dalam Z yang dicari penyelesaiannya berupa pasangan bilangan bulat (x, y) dalam Z^2. Sumber: Rosen (2011) Bab 3.7.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur penyelesaian: (1) Hitung (d, x_g, y_g) = EEA(a, b). (2) Jika c mod d != 0, hentikan: tidak ada solusi bulat. (3) Jika d | c, hitung k = c // d. Satu solusi partikular adalah x_0 = x_g * k dan y_0 = y_g * k.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan 18x + 42y = 30. EEA(18, 42) memberi d = 6 dan 18(-2) + 42(1) = 6. Karena 6 | 30 dengan rasio k = 30/6 = 5, maka solusi partikularnya x_0 = -2 * 5 = -10 dan y_0 = 1 * 5 = 5. Cek: 18(-10) + 42(5) = -180 + 210 = 30. Latihan: Tentukan apakah 35x + 49y = 100 dan 35x + 49y = 112 memiliki solusi bulat; jika ada, cari satu solusi partikularnya.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada persamaan Diophantine linear derajat satu; persamaan kuadratik seperti persamaan Pell berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi penyelesaian kongruensi linear pada Bab 6.C.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan (x_g, y_g) dengan c/d setelah memperoleh hasil EEA, atau mencoba membagi c dengan d sebelum memastikan sisanya nol.</p>
</details>
<details>
<summary><h3>D. Solusi Umum Diophantine dan Syarat Non-Negatif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan keluarga solusi tak hingga dan cara membatasi parameter t untuk mencari solusi non-negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan himpunan semua solusi (x, y) dalam bentuk parametrik t dan menghitung jumlah solusi yang memenuhi kendala x ≥ 0, y ≥ 0.</p>
<h4>Poin bahasan</h4><ul>
<li>Bukti parametrisasi solusi umum: x = x_0 + t*(b/d), y = y_0 - t*(a/d) untuk t dalam Z</li>
<li>Mengapa pembagian dengan d diperlukan agar seluruh titik kisi tercakup</li>
<li>Menghitung interval parameter t untuk solusi non-negatif atau positif</li>
<li>Aplikasi masalah koin/kombinasi kapasitas (Frobenius coin problem 2 variabel)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jika (x_0, y_0) adalah satu solusi partikular dari a*x + b*y = c dengan d = gcd(a, b), maka himpunan seluruh solusi bulat diberikan oleh {(x_0 + t*(b/d), y_0 - t*(a/d)) : t dalam Z}. Sumber: Rosen (2011) Bab 3.7.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kendala x ≥ 0 dan y ≥ 0 (dengan a, b lebih dari 0): syarat x_0 + t*(b/d) ≥ 0 memberi t ≥ ceil(-x_0 * d / b), sedangkan y_0 - t*(a/d) ≥ 0 memberi t ≤ floor(y_0 * d / a). Banyaknya solusi non-negatif adalah max(0, t_max - t_min + 1).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 18x + 42y = 30 dengan (x_0, y_0) = (-10, 5), d = 6, maka b/d = 7 dan a/d = 3. Solusi umum: x = -10 + 7t, y = 5 - 3t. Untuk x ≥ 0 dan y ≥ 0: t ≥ ceil(10/7) = 2 dan t ≤ floor(5/3) = 1. Karena 2 lebih dari 1, tidak ada solusi non-negatif. Latihan: Tentukan semua solusi bilangan bulat positif (x lebih dari 0, y lebih dari 0) untuk 12x + 15y = 180.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas kendala batas interval dua variabel; pemrograman linear bilangan bulat (ILP) umum dibahas di bidang riset operasi.</p>
<h4>Keterkaitan</h4><p>Menjelaskan banyaknya solusi kongruensi linear modulo n ketika FPB(a, n) lebih dari 1 pada Bab 6.D.</p>
</details>
<details>
<summary><h3>E. Perluasan Diophantine Multi-Variabel dan Reduksi Berantai</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperluas pemecahan persamaan Diophantine untuk tiga atau lebih variabel secara bertahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereduksi persamaan sum_{i=1}^k a_i * x_i = c menjadi rantai persamaan dua variabel serta menghitung FPB himpunan bilangan.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi gcd(a_1, ..., a_k) = gcd(a_1, gcd(a_2, ..., a_k))</li>
<li>Syarat eksistensi solusi multi-variabel: gcd(a_1, ..., a_k) | c</li>
<li>Teknik substitusi variabel bantu u = (a_1/g)*x_1 + (a_2/g)*x_2</li>
<li>Penurunan parameter bebas berjumlah k - 1</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan Diophantine linear k-variabel a_1*x_1 + ... + a_k*x_k = c memiliki solusi dalam Z^k jika dan hanya jika d = gcd(a_1, ..., a_k) membagi habis c. Sumber: Rosen (2011) Bab 3.7.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi untuk 3 variabel a_1*x_1 + a_2*x_2 + a_3*x_3 = c: misalkan g = gcd(a_1, a_2) dan tulis a_1*x_1 + a_2*x_2 = g*w. Selesaikan lebih dahulu g*w + a_3*x_3 = c untuk (w, x_3), lalu pecahkan a_1*x_1 + a_2*x_2 = g*w.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan 6x + 10y + 15z = 1. Hitung g = gcd(6, 10) = 2, gcd(2, 15) = 1. Langkah 1: 2w + 15z = 1 → w = -7 + 15t_1, z = 1 - 2t_1. Langkah 2: 6x + 10y = 2(-7 + 15t_1) → 3x + 5y = -7 + 15t_1. Dengan 3(2) + 5(-1) = 1, diperoleh x = 2(-7 + 15t_1) + 5t_2, y = -(-7 + 15t_1) - 3t_2. Latihan: Tentukan satu solusi bulat bagi 12x + 18y + 25z = 11.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas reduksi matriks Smith Normal Form untuk sistem beberapa persamaan Diophantine simultan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 4 sebelum memasuki struktur aritmetika modular pada Bab 5.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Kekongruenan Modular dan Kelas Ekuivalensi Z_n</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun kerangka aritmetika modular sebagai struktur gelanggang komutatif Z_n, algoritma eksponensiasi cepat, pengurangan bias modulo, grup unit Z_n*, dan perkalian Montgomery.</p>
<details>
<summary><h3>A. Relasi Kekongruenan Modulo n dan Kelas Residu</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan kekongruenan sebagai relasi ekuivalensi yang mempartisi Z menjadi n kelas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat refleksif, simetris, dan transitif relasi kekongruenan serta mempartisi Z ke dalam sistem residu lengkap modulo n.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi a ≡ b (mod n) jika dan hanya jika n | (a - b)</li>
<li>Bukti bahwa kekongruenan adalah relasi ekuivalensi pada Z</li>
<li>Kelas residu [a]_n dan sistem residu lengkap {0, 1, ..., n-1}</li>
<li>Hubungan ekuivalen: a ≡ b (mod n) ⇔ a mod n = b mod n</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat positif n, dikatakan a kongruen dengan b modulo n (ditulis a ≡ b (mod n)) apabila n membagi habis (a - b). Himpunan semua kelas residu membentuk himpunan Z_n = {[0]_n, [1]_n, ..., [n-1]_n}. Sumber: Cormen et al. (2022) Bab 31.3; Rosen (2011) Bab 4.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Karakterisasi kelas ekuivalensi: [a]_n = {a + k*n : k dalam Z}. Setiap himpunan n bilangan bulat yang saling tidak kongruen modulo n disebut sistem residu lengkap (complete residue system) modulo n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 7, bilangan -11, 3, dan 24 berada pada kelas residu yang sama [3]_7 karena 3 - (-11) = 14 = 7*2 dan 24 - 3 = 21 = 7*3. Himpunan {-3, -2, -1, 0, 1, 2, 3} juga merupakan sistem residu lengkap modulo 7 (sistem residu seimbang). Latihan: Buktikan bahwa jika a ≡ b (mod n) dan m | n dengan m lebih dari 0, maka a ≡ b (mod m).</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau modulus n bilangan bulat positif; modulus n = 0 atau negatif tidak dipakai dalam definisi standar.</p>
<h4>Keterkaitan</h4><p>Menjadi pondasi notasi bagi seluruh Bab 5 sampai Bab 18.</p>
</details>
<details>
<summary><h3>B. Aritmetika Penjumlahan, Pengurangan, dan Perkalian pada Z_n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan kesesuaian operasi aritmetika dasar terhadap kelas residu serta keterbatasan pembagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanipulasi ekspresi penjumlahan, pengurangan, dan perkalian modulo n dengan reduksi antara guna mencegah integer overflow, serta mengenali kegagalan hukum pencoretan saat pembagi tidak koprima dengan n.</p>
<h4>Poin bahasan</h4><ul>
<li>Kompatibilitas penjumlahan dan perkalian: (a + b) mod n dan (a * b) mod n</li>
<li>Sifat gelanggang komutatif dengan identitas pada Z_n</li>
<li>Mengapa pembagian tidak selalu terdefinisi: adanya pembagi nol saat n komposit</li>
<li>Hukum pencoretan bersyarat: a*c ≡ b*c (mod n) ⇒ a ≡ b (mod n / gcd(c, n))</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jika a ≡ a' (mod n) dan b ≡ b' (mod n), maka a + b ≡ a' + b' (mod n), a - b ≡ a' - b' (mod n), dan a * b ≡ a' * b' (mod n). Oleh karena itu, Z_n membentuk gelanggang komutatif berhingga. Sumber: Cormen et al. (2022) Bab 31.3; Shoup (2009) Bab 2.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mencegah overflow pada perkalian (a * b) mod n saat a, b, n muat dalam tipe integer 64-bit tetapi a * b lebih dari 2^64 - 1, gunakan tipe 128-bit (__uint128_t) atau algoritma perkalian Rusia (binary modular multiplication) dalam O(log b) langkah penjumlahan modular.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada mod 12, diketahui 4 * 3 ≡ 4 * 6 (mod 12) karena 12 ≡ 24 (mod 12), namun 3 tidak kongruen dengan 6 (mod 12). Yang berlaku adalah 3 ≡ 6 (mod 12 / gcd(4, 12)), yakni 3 ≡ 6 (mod 3). Latihan: Hitung nilai ((2025^2 - 1999^2) * 17) mod 13 secara bertahap dengan mereduksi setiap suku terlebih dahulu.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembagian modular secara mendalam karena dibahas khusus lewat invers modular pada Bab 6.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi algoritma eksponensiasi cepat pada Bab 5.C dan fungsi hash modular pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menerapkan hukum pencoretan c langsung pada a*c ≡ b*c (mod n) tanpa membagi modulus n dengan gcd(c, n).</p>
</details>
<details>
<summary><h3>C. Eksponensiasi Modular Cepat (Square-and-Multiply)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengajarkan metode waktu logaritmik untuk menghitung a^e mod n pada eksponen raksasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan algoritma binary exponentiation (Square-and-Multiply) arah kanan-ke-kiri maupun kiri-ke-kanan serta menghitung kompleksitasnya.</p>
<h4>Poin bahasan</h4><ul>
<li>Dekomposisi biner eksponen e = sum b_i * 2^i</li>
<li>Versi right-to-left (LSB ke MSB) dan versi left-to-right (MSB ke LSB)</li>
<li>Kompleksitas waktu: O(log e) perkalian modular atau O((log e) * (log n)^2) operasi bit</li>
<li>Catatan awal mengenai keseragaman waktu eksekusi pada komputasi sensitif</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Eksponensiasi modular cepat (Square-and-Multiply) menghitung a^e mod n dalam O(log e) perkalian modular dengan mengkuadratkan basis secara berulang dan mengalikan ke akumulator hanya pada bit eksponen yang bernilai 1. Sumber: Cormen et al. (2022) Bab 31.6.</p>
<h4>Rumus &amp; prosedur</h4><p>Algoritma right-to-left: res = 1; base = a % n; while e lebih dari 0: if (e & 1): res = (res * base) % n; base = (base * base) % n; e lebih dari ≥ 1; return res. Untuk n = 1, selalu kembalikan 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung 7^19 mod 11. Biner 19 adalah 10011_2 = 16 + 2 + 1. Kuadrat berulang mod 11: 7^1 ≡ 7, 7^2 = 49 ≡ 5, 7^4 ≡ 25 ≡ 3, 7^8 ≡ 9, 7^16 ≡ 81 ≡ 4. Kalikan pangkat dengan bit 1 (16, 2, 1): (4 * 5 * 7) mod 11 = (20 * 7) mod 11 ≡ (9 * 7) mod 11 = 63 mod 11 = 8. Latihan: Lacak tiap iterasi Square-and-Multiply untuk menghitung 5^29 mod 23.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas proteksi serangan saluran samping (Montgomery ladder/constant-time) secara mendalam karena rincian pengamanan kriptografi ada di rumpun terpisah.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung dalam uji Fermat (Bab 8), Teorema Euler (Bab 9), uji Miller-Rabin (Bab 12), dan perkalian Montgomery (Bab 5.F).</p>
</details>
<details>
<summary><h3>D. Pengurangan Bias Modulo dan Pembagian Konstan Cepat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas aspek komputasi praktis saat memetakan bilangan acak biner ke rentang [0, n-1].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi modulo bias saat memetakan bilangan acak 2^w ke rentang [0, n-1] dan mengimplementasikan metode rejection sampling (Lemire) untuk mengeliminasi bias.</p>
<h4>Poin bahasan</h4><ul>
<li>Asal-usul modulo bias ketika n tidak membagi habis 2^w</li>
<li>Perhitungan selisih peluang antar residu: (q + 1)/2^w vs q/2^w</li>
<li>Metode rejection sampling standar dan metode bebas pembagian Lemire</li>
<li>Gagasan pembagian konstan dengan perkalian invers biner (Granlund-Montgomery)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Modulo bias terjadi saat bilangan acak seragam x dalam [0, 2^w - 1] dipetakan via x mod n ketika 2^w mod n != 0; residu r kurang dari (2^w mod n) muncul satu kali lebih banyak daripada residu lainnya. Sumber: Knuth (1997) Seksi 3.4.1; Lemire (2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menghilangkan bias sepenuhnya: buang nilai x jika x kurang dari (2^w mod n) (atau x ≥ floor(2^w / n) * n). Pada metode Lemire dengan 2^w = 2^32: hitung m = uint64(x) * uint64(n); l = uint32(m). Jika l kurang dari n, tolak jika l kurang dari ((2^32 - n) % n); jika tidak, kembalikan m geser-kanan 32.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan generator acak menghasilkan angka seragam 3-bit [0, 7] (2^3 = 8) dan kita ingin memilih indeks [0, 5] (n = 6) dengan x mod 6. Nilai 0 dan 1 masing-masing muncul dari dua input ({0,6} dan {1,7}, peluang 2/8 = 25%), sedangkan {2,3,4,5} hanya muncul sekali (12,5%). Dengan membuang 6 dan 7 (rejection sampling), seluruh indeks 0..5 berpeluang tepat 1/6. Latihan: Hitung rasio bias maksimum antara residu paling sering dan paling jarang jika generator 16-bit dipetakan dengan x mod 10000.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemetaan seragam diskret untuk aplikasi teori bilangan dan PRNG; optimasi kompilator tingkat rendah hanya dibahas prinsipnya.</p>
<h4>Keterkaitan</h4><p>Penting saat membangkitkan basis acak pada uji Miller-Rabin (Bab 12.C) dan pengujian PRNG (Bab 15).</p>
</details>
<details>
<summary><h3>E. Grup Multiplikatif Z_n* dan Sistem Residu Tereduksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memisahkan elemen yang memiliki invers di Z_n untuk membentuk grup multiplikatif Z_n*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonstruksi sistem residu tereduksi Z_n* dan memverifikasi keempat aksioma grup multiplikatif pada himpunan tersebut.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi Z_n* = {a dalam Z_n : gcd(a, n) = 1}</li>
<li>Bukti sifat ketertutupan: jika gcd(a, n) = 1 dan gcd(b, n) = 1, maka gcd(ab, n) = 1</li>
<li>Eksistensi identitas [1]_n dan invers unik setiap elemen</li>
<li>Perbedaan ukuran Z_n (n elemen) dan Z_n* (phi(n) elemen)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Sistem residu tereduksi modulo n, dilambangkan Z_n* (atau (Z/nZ)^x), adalah himpunan semua kelas residu [a]_n yang relatif prima terhadap n. Himpunan ini membentuk grup abelian berhingga di bawah perkalian modulo n dengan kardinalitas phi(n). Sumber: Cormen et al. (2022) Bab 31.3; Shoup (2009) Bab 2.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Sifat ketertutupan: dari Identitas Bézout, a*x_1 + n*y_1 = 1 dan b*x_2 + n*y_2 = 1. Kalikan keduanya: (ab)*(x_1*x_2) + n*(...) = 1, yang membuktikan gcd(ab, n) = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 15, Z_15 memiliki 15 elemen {0..14}, sedangkan Z_15* hanya berisi elemen yang koprima dengan 15, yaitu {1, 2, 4, 7, 8, 11, 13, 14} (8 elemen). Perkalian elemen Z_15* seperti 7 * 11 = 77 ≡ 2 (mod 15) tetap berada di Z_15*. Latihan: Daftarkan seluruh elemen grup Z_18* dan buat tabel perkaliannya untuk membuktikan sifat ketertutupan serta temukan invers dari 5 dan 11.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau struktur grup unit Z_n*; teori grup abstrak umum dibahas pada mata kuliah aljabar abstrak.</p>
<h4>Keterkaitan</h4><p>Menjadi wadah matematis bagi Teorema Euler (Bab 9), Orde dan Akar Primitif (Bab 10), dan Residu Kuadratik (Bab 11).</p>
<h4>Kesalahan umum</h4><p>Memasukkan 0 atau pembagi n ke dalam Z_n*, atau menganggap Z_n* selalu berbentuk siklik untuk setiap n komposit.</p>
</details>
<details>
<summary><h3>F. Aritmetika Montgomery untuk Perkalian Modular Berulang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan domain Montgomery yang menggantikan pembagian modulo n dengan pergeseran bit R = 2^k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan representasi Montgomery a*R mod n, menghitung parameter n' = -n^(-1) mod R, dan menjalankan prosedur REDC untuk perkalian modular cepat.</p>
<h4>Poin bahasan</h4><ul>
<li>Motivasi: mengapa operasi pembagian mahal pada eksponensiasi ribuan kali</li>
<li>Transformasi ke domain Montgomery: x_bar = (x * R) mod n dengan gcd(R, n) = 1</li>
<li>Algoritma reduksi Montgomery REDC(T) tanpa pembagian oleh n</li>
<li>Kapan konversi domain Montgomery menguntungkan dibanding reduksi langsung</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Perkalian Montgomery (1985) memetakan elemen a dalam Z_n ke representasi Montgomery a_bar = (a * R) mod n dengan R = 2^k lebih dari n dan n ganjil (gcd(R, n) = 1), sehingga perkalian modular direduksi menjadi operasi pergeseran bit dan perkalian oleh n' = -n^(-1) mod R. Sumber: Shoup (2009) Bab 3.3; Knuth (1997) Seksi 4.3.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Pra-komputasi: hitung n' sedemikian hingga n * n' ≡ -1 (mod R). Prosedur REDC(T) untuk 0 ≤ T kurang dari R*n: (1) m = ((T mod R) * n') mod R; (2) t = (T + m * n) / R; (3) jika t ≥ n kembalikan t - n, selain itu kembalikan t. Hasilnya memenuhi t ≡ T * R^(-1) (mod n).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan n = 17 dan R = 32 (2^5). Invers 17 mod 32 adalah 17^(-1) ≡ 17 (karena 17*17 = 289 = 9*32 + 1), jadi n' = -17 ≡ 15 (mod 32). Untuk mengalikan 5 dan 6 mod 17: a_bar = (5*32) mod 17 = 7, b_bar = (6*32) mod 17 = 5. Hitung T = 7 * 5 = 35. REDC(35): m = ((35 mod 32) * 15) mod 32 = (3 * 15) mod 32 = 13; t = (35 + 13*17)/32 = (35 + 221)/32 = 256/32 = 8. Cek: (5*6) mod 17 = 13, dan (13*32) mod 17 = 416 mod 17 = 8! Latihan: Untuk n = 13 dan R = 16, tentukan n' dan hitung (7 * 9) mod 13 melalui domain Montgomery.</p>
<h4>Batas Cakupan</h4><p>Hanya mensyaratkan modulus n ganjil (gcd(2^k, n) = 1); varian untuk modulus genap tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menjadi pasangan perbandingan dengan Barrett reduction (Bab 16.D) dan benchmark pada Bab 18.D.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Invers Modular dan Kongruensi Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada syarat eksistensi invers multiplikatif modulo n, komputasinya via Extended Euclidean, penyelesaian kongruensi linear ax ≡ b (mod n), serta batch inversion.</p>
<details>
<summary><h3>A. Syarat Eksistensi dan Keunikan Invers Multiplikatif Modulo n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan kapan suatu bilangan memiliki kebalikan multiplikatif di Z_n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa invers a modulo n ada dan tunggal di Z_n jika dan hanya jika gcd(a, n) = 1.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi invers modular: a * x ≡ 1 (mod n)</li>
<li>Bukti eksistensi dari Identitas Bézout a*x + n*y = 1</li>
<li>Bukti ketunggalan invers di Z_n memakai asumsi dua invers x_1 dan x_2</li>
<li>Mengapa bilangan yang berbagi faktor lebih dari 1 dengan n tidak dapat dibalik</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan bulat x disebut invers multiplikatif dari a modulo n (ditulis a^(-1) mod n) jika a * x ≡ 1 (mod n). Invers ini ada dan tunggal dalam kelas residu [0, n-1] jika dan hanya jika gcd(a, n) = 1. Sumber: Cormen et al. (2022) Bab 31.4; Rosen (2011) Bab 4.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti ketunggalan: misalkan x_1 dan x_2 memenuhi a*x_1 ≡ 1 (mod n) dan a*x_2 ≡ 1 (mod n). Kalikan kekongruenan pertama dengan x_2: x_2*(a*x_1) ≡ x_2 (mod n), namun (x_2*a)*x_1 ≡ 1*x_1 ≡ x_1 (mod n), sehingga x_1 ≡ x_2 (mod n).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada mod 10, elemen 3 memiliki invers 7 karena 3 * 7 = 21 ≡ 1 (mod 10), dan gcd(3, 10) = 1. Sebaliknya, elemen 4 tidak punya invers mod 10 karena 4*x selalu genap sehingga tidak pernah bersisa 1 saat dibagi 10 (gcd(4, 10) = 2 != 1). Latihan: Buktikan bahwa untuk setiap n ≥ 3, invers dari (n - 1) modulo n selalu dirinya sendiri.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau invers dalam gelanggang bilangan bulat modulo n; invers polinomial pada lapangan GF(2^m) berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan pemahaman grup unit Z_n* dari Bab 5.E dan menjadi alat wajib pada Bab 7 (CRT).</p>
<h4>Kesalahan umum</h4><p>Menulis 1/a secara aritmetika pecahan atau mengira setiap elemen tak nol di Z_n punya invers seperti pada modulus prima.</p>
</details>
<details>
<summary><h3>B. Komputasi Invers Modular Lewat Extended Euclidean</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan implementasi praktis fungsi mod_inverse(a, n) dan pemeliharaan tanda positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan fungsi invers modular berbasis EEA untuk n komposit maupun prima serta menangani kasus input negatif atau tidak koprima.</p>
<h4>Poin bahasan</h4><ul>
<li>Penerapan EEA(a mod n, n) untuk memperoleh a*x + n*y = d</li>
<li>Normalisasi hasil negatif menjadi ((x % n) + n) % n</li>
<li>Perbandingan biaya komputasi EEA O(L^2) vs Teorema Fermat a^(p-2) mod p yang berbiaya O(L^3)</li>
<li>Penanganan error/pengecualian saat d != 1</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi mod_inverse(a, n) menghitung x dalam {0, ..., n-1} sedemikian hingga a*x ≡ 1 (mod n) dengan memanggil EEA(a, n) dan memvalidasi bahwa gcd(a, n) == 1. Sumber: Cormen et al. (2022) Bab 31.4; Shoup (2009) Bab 4.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: (d, x, _) = EEA(a % n, n). Jika d != 1, kembalikan status tidak ada invers. Jika d == 1, kembalikan (x % n + n) % n. Pada kasus khusus n = 1, invers didefinisikan sebagai 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Cari 17^(-1) mod 43. EEA(17, 43): 43 = 2*17 + 9; 17 = 1*9 + 8; 9 = 1*8 + 1. Substitusi balik: 1 = 9 - 1*8 = 9 - 1*(17 - 9) = 2*9 - 17 = 2*(43 - 2*17) - 17 = 2*43 - 5*17. Jadi x = -5, dinormalisasi menjadi -5 + 43 = 38. Verifikasi: 17 * 38 = 646 = 15 * 43 + 1 ≡ 1 (mod 43). Latihan: Hitung 31^(-1) mod 101 menggunakan algoritma EEA dan verifikasi hasilnya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas invers biner konstan-waktu (constant-time inversion) untuk kebutuhan pencegahan serangan timing kriptografis.</p>
<h4>Keterkaitan</h4><p>Menjadi fungsi bantu inti pada algoritma CRT (Bab 7.C) dan LCG/pembagian modular.</p>
</details>
<details>
<summary><h3>C. Pemecahan Kongruensi Linear ax ≡ b (mod n)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyambungkan persamaan Diophantine linear dengan kongruensi linear satu variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah kongruensi ax ≡ b (mod n) menjadi persamaan Diophantine dan menentukan solusi uniknya saat gcd(a, n) = 1.</p>
<h4>Poin bahasan</h4><ul>
<li>Ekuivalensi ax ≡ b (mod n) dengan persamaan Diophantine ax + ny = b</li>
<li>Kasus gcd(a, n) = 1: solusi tunggal x ≡ a^(-1) * b (mod n)</li>
<li>Strategi penyederhanaan awal: bagi (a, b, n) jika ketiganya punya faktor bersama</li>
<li>Verifikasi solusi dengan substitusi kembali ke kongruensi asal</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kongruensi linear satu variabel adalah pernyataan berbentuk a*x ≡ b (mod n) dengan a, b dalam Z dan n lebih dari 0. Penyelesaiannya adalah semua x dalam Z_n yang memenuhi n | (a*x - b). Sumber: Cormen et al. (2022) Bab 31.4; Rosen (2011) Bab 4.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kasus gcd(a, n) = 1: (1) Hitung inv_a = mod_inverse(a, n); (2) Solusi tunggal modulo n adalah x = (inv_a * (b % n)) % n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan 14x ≡ 5 (mod 27). Karena gcd(14, 27) = 1, cari 14^(-1) mod 27. Diketahui 14 * 2 = 28 ≡ 1 (mod 27), sehingga inversnya adalah 2. Maka x ≡ 2 * 5 = 10 (mod 27). Cek: 14 * 10 = 140 = 5 * 27 + 5 ≡ 5 (mod 27). Latihan: Selesaikan kongruensi linear 23x ≡ 19 (mod 50).</p>
<h4>Batas Cakupan</h4><p>Kasus ketika gcd(a, n) lebih dari 1 dikhususkan pada Subbab 6.D agar perbedaan jumlah solusi terlihat jelas.</p>
<h4>Keterkaitan</h4><p>Menjembatani Bab 4.C dengan rekonstruksi sistem banyak kongruensi di Bab 7.</p>
</details>
<details>
<summary><h3>D. Kasus FPB(a, n) lebih dari 1 dan Jumlah Solusi Diskret</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan algoritma lengkap kongruensi linear ketika koefisien a berbagi faktor dengan modulus n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah solusi tepat sebanyak d = gcd(a, n) modulo n dan membangkitkan seluruh d solusi tersebut secara sistematis.</p>
<h4>Poin bahasan</h4><ul>
<li>Teorema jumlah solusi: tidak ada solusi jika d tidak membagi b; tepat d solusi modulo n jika d | b</li>
<li>Reduksi kongruensi menjadi (a/d)*x ≡ (b/d) (mod n/d)</li>
<li>Pembangkitan semua solusi: x_k = x_0 + k*(n/d) untuk k = 0, 1, ..., d - 1</li>
<li>Mengapa seluruh d solusi ini ekuivalen terhadap satu solusi tunggal modulo n/d</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan kongruensi a*x ≡ b (mod n) dengan d = gcd(a, n). Jika d tidak membagi b, himpunan solusinya kosong. Jika d | b, terdapat tepat d solusi yang saling tidak kongruen modulo n. Sumber: Cormen et al. (2022) Bab 31.4 (Teorema 31.22).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah algoritma: (1) Hitung (d, x_g, _) = EEA(a, n); (2) Jika b mod d != 0, kembalikan kosong; (3) Hitung x_0 = (x_g * (b // d)) % (n // d), pastikan non-negatif; (4) Solusi lengkap dalam [0, n-1] adalah { (x_0 + k * (n // d)) % n : k = 0, ..., d - 1 }.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan 14x ≡ 30 (mod 100). Di sini d = gcd(14, 100) = 2. Karena 2 | 30, ada tepat 2 solusi modulo 100. Reduksi dibagi 2: 7x ≡ 15 (mod 50). Invers 7 mod 50 adalah 43 (7*43 = 301 ≡ 1). Maka x_0 = (43 * 15) mod 50 = 645 mod 50 = 45. Kedua solusi modulo 100 adalah x_0 = 45 dan x_1 = 45 + 50 = 95. Cek: 14*95 = 1330 ≡ 30 (mod 100). Latihan: Tentukan semua solusi dalam [0, 83] untuk kongruensi 24x ≡ 36 (mod 84).</p>
<h4>Batas Cakupan</h4><p>Hanya untuk kongruensi linear satu variabel; sistem kongruensi simultan dibahas di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menjadi kunci dalam memperluas Teorema Sisa Tiongkok untuk modulus tak koprima pada Bab 7.D.</p>
<h4>Kesalahan umum</h4><p>Hanya mengembalikan satu solusi x_0 lalu melupakan (d - 1) solusi lainnya dengan jarak (n/d).</p>
</details>
<details>
<summary><h3>E. Invers Batch (Trik Montgomery) dalam Komputasi Massal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengajarkan cara menghitung k invers modular sekaligus dengan hanya satu kali pemanggilan invers EEA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan metode Montgomery batch inversion untuk mengompresi k komputasi invers menjadi 1 invers dan 3(k - 1) perkalian modular.</p>
<h4>Poin bahasan</h4><ul>
<li>Motivasi: pada kasus tertentu, satu invers modular jauh lebih mahal dari perkalian modular</li>
<li>Pembangunan array produk prefiks c_i = a_1 * a_2 * ... * a_i mod n</li>
<li>Inversi tunggal pada produk total C = c_k^(-1) mod n</li>
<li>Ekstraksi mundur tiap invers a_i^(-1) = c_{i-1} * C mod n</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Montgomery Batch Inversion (1987) adalah teknik aljabar untuk menghitung a_1^(-1), ..., a_k^(-1) modulo n secara serentak menggunakan hanya satu operasi inversi dan 3(k - 1) perkalian modular, dengan syarat semua a_i berada di Z_n*. Sumber: Shoup (2009) Bab 3.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi c_1 = a_1 mod n; untuk i = 2..k: c_i = (c_{i-1} * a_i) mod n. Hitung inv = mod_inverse(c_k, n). Untuk i = k turun ke 2: res_i = (inv * c_{i-1}) mod n; inv = (inv * a_i) mod n. Terakhir res_1 = inv.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung invers dari [2, 3, 5] mod 11 secara batch. Produk prefiks: c_1 = 2, c_2 = 6, c_3 = 30 ≡ 8 (mod 11). Satu-satunya invers: 8^(-1) mod 11 = 7 (8*7 = 56 ≡ 1). Mundur i=3: 5^(-1) ≡ 7 * c_2 = 42 ≡ 9; perbarui inv = 7 * 5 = 35 ≡ 2. Mundur i=2: 3^(-1) ≡ 2 * c_1 = 4; perbarui inv = 2 * 3 = 6. Terakhir 2^(-1) = 6. Hasil: [6, 4, 9]. Latihan: Terapkan batch inversion untuk himpunan [3, 4, 7, 9] modulo 13.</p>
<h4>Batas Cakupan</h4><p>Membutuhkan memori tambahan O(k) untuk array prefiks c_i dan gagal jika ada satu saja elemen a_i yang tidak koprima dengan n.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dengan teknik optimasi praktis yang terhubung langsung ke aritmetika BigInt pada Bab 16.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Teorema Sisa Tiongkok (Chinese Remainder Theorem)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sistem kongruensi simultan melalui Teorema Sisa Tiongkok (CRT), baik untuk modulus koprima berpasangan maupun perluasan pada modulus non-koprima, algoritma Garnier, serta percepatan eksponensiasi.</p>
<details>
<summary><h3>A. Formulasi Klasik Sistem Kongruensi Dua dan Banyak Modulus</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan sistem persamaan kongruensi simultan dan isomorfisma gelanggang Z_M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memformalkan sistem x ≡ a_i (mod m_i) untuk i = 1..k dan memaknai korespondensi satu-satu antara Z_M dengan produk Kartesius Z_{m_1} x ... x Z_{m_k}.</p>
<h4>Poin bahasan</h4><ul>
<li>Pernyataan klasik Teorema Sisa Tiongkok (Sunzi Suanjing, abad ke-3)</li>
<li>Syarat hipotesis: seluruh m_1, ..., m_k bersifat koprima berpasangan</li>
<li>Isomorfisma gelanggang Z_M → Z_{m_1} x ... x Z_{m_k} dengan M = m_1 * ... * m_k</li>
<li>Keuntungan representasi residu: penjumlahan dan perkalian komponen secara paralel</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan modulus positif m_1, ..., m_k yang koprima berpasangan dengan M = prod_{i=1}^k m_i, maka sistem kongruensi x ≡ a_i (mod m_i) untuk i = 1, ..., k memiliki tepat satu solusi unik modulo M. Sumber: Cormen et al. (2022) Bab 31.5; Rosen (2011) Bab 4.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemetaan phi(x) = (x mod m_1, ..., x mod m_k) adalah bijeksi dari Z_M ke Z_{m_1} x ... x Z_{m_k} yang mempertahankan operasi: phi(x + y) = phi(x) + phi(y) dan phi(x * y) = phi(x) * phi(y) secara komponen demi komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk m_1 = 3 dan m_2 = 5 (M = 15), bilangan 7 direpresentasikan oleh (7 mod 3, 7 mod 5) = (1, 2), dan 11 oleh (2, 1). Perkalian 7 * 11 mod 15 dapat dihitung per komponen: (1*2 mod 3, 2*1 mod 5) = (2, 2), yang berkorespondensi tunggal dengan 2 mod 15 (77 mod 15 = 2). Latihan: Buat tabel lengkap korespondensi Z_12 ke Z_3 x Z_4 untuk seluruh x dari 0 hingga 11.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau formulasi sistem linear simultan; kongruensi polinomial berderajat tinggi modulo m_i dibahas secara terpisah pada bab residu kuadratik.</p>
<h4>Keterkaitan</h4><p>Menggunakan syarat koprima berpasangan dari Bab 2.D dan invers modular dari Bab 6.B.</p>
</details>
<details>
<summary><h3>B. Bukti Konstruktif Keunikan Modulo M</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan eksistensi sekaligus ketunggalan solusi CRT melalui basis ortogonal idempoten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun bukti eksistensi dengan konstruksi bobot M_i = M / m_i dan membuktikan ketunggalan solusi modulo M.</p>
<h4>Poin bahasan</h4><ul>
<li>Konstruksi M_i = M / m_i dan fakta gcd(M_i, m_i) = 1</li>
<li>Konstruksi basis ortogonal e_i = M_i * (M_i^(-1) mod m_i)</li>
<li>Bukti sifat e_i ≡ 1 (mod m_i) dan e_i ≡ 0 (mod m_j) untuk j != i</li>
<li>Bukti ketunggalan: jika x dan y memenuhi sistem, maka setiap m_i | (x - y) sehingga M | (x - y)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Basis idempoten CRT untuk modulus m_i adalah bilangan e_i = M_i * y_i dengan M_i = M / m_i dan y_i = M_i^(-1) mod m_i, yang bernilai 1 modulo m_i dan 0 modulo m_j untuk setiap j != i. Sumber: Cormen et al. (2022) Bab 31.5; Shoup (2009) Bab 2.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Solusi eksplisit dibangun sebagai x = (sum_{i=1}^k a_i * M_i * y_i) mod M. Karena m_i koprima berpasangan dan setiap m_i membagi selisih dua solusi (x_1 - x_2), maka KPK(m_1, ..., m_k) = M juga membagi (x_1 - x_2).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7). M = 105. M_1 = 35, y_1 = 35^(-1) mod 3 = 2^(-1) mod 3 = 2. M_2 = 21, y_2 = 21^(-1) mod 5 = 1^(-1) mod 5 = 1. M_3 = 15, y_3 = 15^(-1) mod 7 = 1^(-1) mod 7 = 1. Maka x = (2*35*2 + 3*21*1 + 2*15*1) mod 105 = (140 + 63 + 30) mod 105 = 233 mod 105 = 23. Latihan: Buktikan dengan konstruksi eksplisit solusi tunggal untuk x ≡ 1 (mod 4), x ≡ 4 (mod 5), x ≡ 6 (mod 9).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas optimalisasi presisi saat nilai M jauh melebihi kapasitas register mesin 64-bit.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar algoritma konstruksi pada Bab 7.C dan rekonstruksi data pada Bab 18.C.</p>
</details>
<details>
<summary><h3>C. Algoritma CRT Berbasis Invers dan Representasi Garner</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan rekonstruksi CRT langsung dengan Algoritma Garner yang menghindari perkalian oleh M berukuran raksasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Algoritma Garner dalam representasi radiks campuran serta membandingkan kebutuhan ukuran bilangan antaranya dengan rumus CRT standar.</p>
<h4>Poin bahasan</h4><ul>
<li>Kelemahan rumus CRT standar: hasil antara sum(a_i * M_i * y_i) bisa jauh melebihi M</li>
<li>Representasi radiks campuran (mixed-radix): x = v_1 + v_2*m_1 + v_3*m_1*m_2 + ...</li>
<li>Algoritma Garner untuk menghitung koefisien v_i secara inkremental modulo m_i</li>
<li>Kompleksitas komputasi Garner O(k^2 * L_i^2) dengan modulus kecil</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Garner (1959) merekonstruksi solusi CRT tanpa pernah melakukan operasi aritmetika modulo M secara langsung, melainkan dengan menghitung digit radiks campuran v_i dalam [0, m_i - 1] secara sekuensial. Sumber: Knuth (1997) Seksi 4.3.2; Shoup (2009) Bab 4.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dua modulus (x ≡ a_1 mod m_1, x ≡ a_2 mod m_2): tulis x = a_1 + t * m_1. Substitusi ke persamaan kedua memberi a_1 + t * m_1 ≡ a_2 (mod m_2), sehingga t = ((a_2 - a_1) * (m_1^(-1) mod m_2)) mod m_2, lalu x = a_1 + t * m_1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan rumus dua modulus Garner untuk x ≡ 3 (mod 7) dan x ≡ 5 (mod 11). Hitung m_1^(-1) mod m_2 = 7^(-1) mod 11 = 8 (karena 7*8 = 56 ≡ 1 mod 11). Maka t = ((5 - 3) * 8) mod 11 = 16 mod 11 = 5. Jadi x = 3 + 5 * 7 = 38. Cek: 38 mod 7 = 3 dan 38 mod 11 = 5. Latihan: Terapkan Algoritma Garner bertahap untuk sistem x ≡ 4 (mod 5), x ≡ 2 (mod 7), x ≡ 6 (mod 11).</p>
<h4>Batas Cakupan</h4><p>Algoritma Garner mengasumsikan seluruh modulus m_i saling koprima berpasangan dan tidak membahas konversi balik ke basis desimal besar secara terpisah.</p>
<h4>Keterkaitan</h4><p>Sangat berguna pada aritmetika BigInt berbasis RNS (Residue Number System) dan modul proyek pada Bab 18.C.</p>
<h4>Kesalahan umum</h4><p>Lupa menormalisasi selisih (a_2 - a_1) ke rentang non-negatif sebelum dikalikan dengan m_1^(-1) mod m_2.</p>
</details>
<details>
<summary><h3>D. Perluasan CRT untuk Modulus Tidak Koprima Berpasangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan algoritma penggabungan sepasang kongruensi ketika gcd(m_1, m_2) lebih dari 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji konsistensi sistem kongruensi umum dan menggabungkan dua kongruensi x ≡ a_1 (mod m_1) dan x ≡ a_2 (mod m_2) menjadi satu kongruensi modulo lcm(m_1, m_2).</p>
<h4>Poin bahasan</h4><ul>
<li>Syarat konsistensi dua kongruensi: a_1 ≡ a_2 (mod gcd(m_1, m_2))</li>
<li>Transformasi ke persamaan Diophantine m_1*k_1 - m_2*k_2 = a_2 - a_1</li>
<li>Modulus gabungan M_baru = lcm(m_1, m_2) = (m_1 / g) * m_2</li>
<li>Iterasi berpasangan untuk menggabungkan k kongruensi sembarang</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Sistem dua kongruensi x ≡ a_1 (mod m_1) dan x ≡ a_2 (mod m_2) memiliki solusi jika dan hanya jika g = gcd(m_1, m_2) membagi (a_2 - a_1). Bila konsisten, solusinya tunggal modulo lcm(m_1, m_2). Sumber: Rosen (2011) Bab 4.3; Shoup (2009) Bab 2.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah penggabungan: (1) Hitung (g, p, _) = EEA(m_1, m_2). (2) Jika (a_2 - a_1) mod g != 0, hentikan (tak ada solusi). (3) Hitung m_2' = m_2 // g dan k = ((a_2 - a_1) // g * p) % m_2'. (4) Gabungan: x_baru = (a_1 + k * m_1) % lcm, dengan modulus lcm = (m_1 // g) * m_2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gabungkan x ≡ 5 (mod 12) dan x ≡ 13 (mod 20). Di sini g = gcd(12, 20) = 4. Cek selisih: 13 - 5 = 8, habis dibagi 4 sehingga konsisten. EEA(12, 20) memberi 12*(2) + 20*(-1) = 4, jadi p = 2. Hitung m_2' = 20/4 = 5; k = ((8/4) * 2) mod 5 = 4 mod 5 = 4. Hasil: x = 5 + 4*12 = 53 (mod 60). Cek: 53 mod 12 = 5 dan 53 mod 20 = 13. Latihan: Uji apakah sistem x ≡ 7 (mod 18), x ≡ 19 (mod 30), x ≡ 4 (mod 25) konsisten; jika ya, temukan solusi tunggalnya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sistem kongruensi dengan koefisien bukan 1 (a_i * x ≡ b_i mod m_i) sebelum dinormalisasi memakai Bab 6.D.</p>
<h4>Keterkaitan</h4><p>Menggabungkan penyelesaian kongruensi linear (Bab 6.D) dengan CRT klasik (Bab 7.A).</p>
</details>
<details>
<summary><h3>E. Aplikasi CRT pada Aritmetika Presisi Ganda dan Percepatan Eksponensiasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana CRT mempercepat komputasi pangkat besar ketika faktor modulus diketahui, serta penggunaan dalam RNS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memfaktorisasi perhitungan x^e mod (p*q) menjadi dua eksponensiasi terpisah modulo p dan q lalu menggabungkannya dengan Garner, serta menghitung penghematan biayanya.</p>
<h4>Poin bahasan</h4><ul>
<li>Komputasi terpisah x_p = (x mod p)^(e mod (p-1)) mod p dan x_q = (x mod q)^(e mod (q-1)) mod q</li>
<li>Rekonstruksi dengan rumus Garner: x_res = x_q + q * (((x_p - x_q) * (q^(-1) mod p)) mod p)</li>
<li>Analisis percepatan: sekitar 4 kali lebih cepat pada perkalian kuadratik O(L^2)</li>
<li>Penggunaan Residue Number System (RNS) untuk perkalian matriks dan polinomial eksak bebas overflow</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>CRT-Exponentiation mempercepat evaluasi x^e mod n ketika faktorisasi n = p * q (dengan gcd(p, q) = 1) diketahui, dengan memecah satu operasi pada ukuran L-bit menjadi dua operasi berukuran L/2-bit. Sumber: Cormen et al. (2022) Bab 31.7; Knuth (1997) Seksi 4.3.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Penghematan kompleksitas bit: biaya eksponensiasi klasik adalah c * L^3. Memecah menjadi dua operasi berpanjang L/2 dan eksponen L/2 membutuhkan 2 * c * (L/2)^3 = (1/4) * c * L^3, menghasilkan percepatan teoretis sebesar 4x.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung 13^25 mod 77 dengan faktor 77 = 7 * 11. Modulo 7: 13 ≡ 6 (mod 7) dan 25 ≡ 1 (mod 6), jadi x_7 = 6^1 mod 7 = 6. Modulo 11: 13 ≡ 2 (mod 11) dan 25 ≡ 5 (mod 10), jadi x_11 = 2^5 mod 11 = 32 mod 11 = 10. Invers 11 mod 7 adalah 4^(-1) mod 7 = 2. Garner: t = ((6 - 10) * 2) mod 7 = (-8) mod 7 = 6. Maka hasil = 10 + 6*11 = 76. Cek: 13^25 ≡ (-1) = 76 (mod 77). Latihan: Hitung 19^37 mod 143 menggunakan metode CRT-Exponentiation melalui faktor 11 dan 13.</p>
<h4>Batas Cakupan</h4><p>Hanya memberi skema matematis percepatan CRT; proteksi serangan fault-injection (seperti serangan Bellcore pada implementasi kriptografi) dibahas di rumpun Kriptografi Terapan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dengan Teorema Kecil Fermat (Bab 8) dan studi kasus CRT pada Bab 18.C.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Teorema Kecil Fermat (Fermat's Little Theorem)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Teorema Kecil Fermat, bukti kombinatorial dan aljabarnya, aplikasinya pada reduksi eksponen dan invers prima, serta keterbatasannya pada bilangan pseudoprima Fermat dan bilangan Carmichael.</p>
<details>
<summary><h3>A. Pernyataan dan Bukti Teorema Kecil Fermat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan dua bukti klasik Teorema Kecil Fermat: bukti permutasi residu dan bukti induksi binomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat berlaku Teorema Kecil Fermat dan membuktikannya melalui permutasi himpunan {a, 2a, ..., (p-1)a} modulo p.</p>
<h4>Poin bahasan</h4><ul>
<li>Pernyataan: jika p prima dan p tidak membagi a, maka a^(p-1) ≡ 1 (mod p)</li>
<li>Bukti himpunan perkalian: {a, 2a, ..., (p-1)a} adalah permutasi dari {1, 2, ..., p-1} mod p</li>
<li>Bukti alternatif via koefisien binomial (a + 1)^p ≡ a^p + 1 (mod p)</li>
<li>Pentingnya syarat gcd(a, p) = 1</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Teorema Kecil Fermat (1640) menyatakan bahwa apabila p adalah bilangan prima dan a bilangan bulat yang tidak habis dibagi p, maka a^(p-1) ≡ 1 (mod p). Sumber: Cormen et al. (2022) Bab 31.6 (Teorema 31.31); Rosen (2011) Bab 6.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti permutasi: kalikan semua elemen barisan (a * 1) * (a * 2) * ... * (a * (p-1)) ≡ 1 * 2 * ... * (p-1) (mod p), menghasilkan a^(p-1) * (p-1)! ≡ (p-1)! (mod p). Karena gcd((p-1)!, p) = 1, pencoretan memberi a^(p-1) ≡ 1 (mod p).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 7 dan a = 3, himpunan {3*1, 3*2, 3*3, 3*4, 3*5, 3*6} mod 7 = {3, 6, 2, 5, 1, 4}, tepat merupakan permutasi dari {1, 2, 3, 4, 5, 6}. Hasil kalinya 3^6 * 6! ≡ 6! (mod 7), dan 3^6 = 729 = 104*7 + 1 ≡ 1 (mod 7). Latihan: Verifikasi sifat permutasi untuk p = 11 dan a = 4, lalu buktikan mengapa p | C(p, k) untuk setiap 1 ≤ k ≤ p - 1.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku langsung untuk modulus prima p; generalisasi untuk modulus komposit adalah Teorema Euler pada Bab 9.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar uji keprimaan Fermat pada Bab 8.D dan uji Miller-Rabin pada Bab 12.C.</p>
</details>
<details>
<summary><h3>B. Bentuk Ekuivalen a^p ≡ a (mod p) dan Invers Prima a^(p-2)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan bentuk kedua Fermat yang berlaku untuk semua a serta metode invers eksponensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan bentuk a^p ≡ a (mod p) tanpa syarat keterbagian dan menghitung invers modulo prima dengan a^(p-2) mod p.</p>
<h4>Poin bahasan</h4><ul>
<li>Bentuk universal: a^p ≡ a (mod p) untuk seluruh a dalam Z</li>
<li>Penurunan invers modular prima: a * a^(p-2) = a^(p-1) ≡ 1 (mod p)</li>
<li>Aplikasi dalam kombinatorika modular untuk menghitung nCr mod p dengan cepat</li>
<li>Perbandingan kompleksitas a^(p-2) mod p vs Extended Euclidean</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bentuk umum Teorema Kecil Fermat menyatakan a^p ≡ a (mod p) berlaku untuk setiap bilangan bulat a (termasuk saat p | a) apabila p prima. Untuk p tidak membagi a, inversnya adalah a^(-1) ≡ a^(p-2) (mod p). Sumber: Rosen (2011) Bab 6.1; Shoup (2009) Bab 2.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menghitung koefisien binomial C(n, r) mod p (dengan n kurang dari p): pra-hitung faktorial fact[i] = i! mod p, lalu inv_fact[n] = (fact[n])^(p-2) mod p, dan inv_fact[i-1] = (inv_fact[i] * i) mod p. Hasil C(n, r) mod p = fact[n] * inv_fact[r] * inv_fact[n-r] mod p.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Cari invers dari 5 modulo 13 memakai Fermat: 5^(13-2) mod 13 = 5^11 mod 13. Karena 5^2 = 25 ≡ -1 (mod 13), maka 5^10 ≡ (-1)^5 = -1, sehingga 5^11 ≡ -5 ≡ 8 (mod 13). Cek: 5 * 8 = 40 = 3*13 + 1 ≡ 1 (mod 13). Latihan: Hitung nilai C(10, 4) mod 17 menggunakan invers Fermat dan verifikasi hasilnya.</p>
<h4>Batas Cakupan</h4><p>Rumus invers a^(p-2) mod p mutlak membutuhkan p prima; untuk modulus komposit gunakan EEA (Bab 6.B) atau Teorema Euler (Bab 9.E).</p>
<h4>Keterkaitan</h4><p>Memperkuat teknik invers pada Bab 6 dan kombinatorika komputasi.</p>
<h4>Kesalahan umum</h4><p>Memakai p = 15 lalu menghitung 2^(13) mod 15 = 8192 mod 15 = 2 sebagai invers, padahal 2 * 2 = 4 != 1 (mod 15).</p>
</details>
<details>
<summary><h3>C. Reduksi Pangkat Besar dengan Modulus Prima</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan teknik mereduksi menara eksponen dan pangkat sangat besar modulo prima p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyederhanakan a^k mod p menjadi a^(k mod (p-1)) mod p untuk p tidak membagi a dan menangani kasus pangkat bertingkat.</p>
<h4>Poin bahasan</h4><ul>
<li>Aturan reduksi eksponen: jika p tidak membagi a, maka a^k ≡ a^(k mod (p-1)) (mod p)</li>
<li>Penanganan kasus khusus ketika k mod (p-1) = 0 dan a != 0 (mod p) menghasilkan 1</li>
<li>Evaluasi menara pangkat a^(b^c) mod p lewat reduksi (b^c) mod (p-1)</li>
<li>Kombinasi reduksi Fermat dengan CRT saat modulus komposit bebas kuadrat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Karena periode perkalian elemen di Z_p* membagi p - 1, eksponen k pada ekspresi a^k mod p (untuk gcd(a, p) = 1) dapat direduksi terlebih dahulu modulo (p - 1). Sumber: Rosen (2011) Bab 6.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mengevaluasi a^(b^c) mod p dengan gcd(a, p) = 1: (1) Hitung e = b^c mod (p - 1) memakai Square-and-Multiply; (2) Hitung a^e mod p. Jika gcd(a, p) != 1 (yakni p | a) dan b^c lebih dari 0, hasilnya langsung 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung 3^(2025^100) mod 17. Karena 17 prima dan 17 tidak membagi 3, reduksi eksponen modulo 17 - 1 = 16. Pertama hitung 2025 mod 16: 2025 = 126*16 + 9, jadi 9^100 mod 16. Karena 9^2 = 81 ≡ 1 (mod 16), maka 9^100 ≡ (9^2)^50 ≡ 1 (mod 16). Hasil akhir adalah 3^1 mod 17 = 3. Latihan: Tentukan nilai 5^(7^123) mod 19 secara bertahap.</p>
<h4>Batas Cakupan</h4><p>Pada kasus menara pangkat dengan modulus komposit, reduksi eksponen harus berhati-hati menggunakan Teorema Euler dan penanganan eksponen kecil (Bab 9.E).</p>
<h4>Keterkaitan</h4><p>Menjembatani eksponensiasi cepat Bab 5.C dengan Teorema Euler Bab 9.</p>
</details>
<details>
<summary><h3>D. Bilangan Pseudoprima Fermat dan Batas Uji Fermat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan kelemahan konvers Teorema Kecil Fermat serta definisi pseudoprima berbasis basis a.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan bilangan pseudoprima Fermat basis a, menguji apakah suatu komposit merupakan pseudoprima terhadap basis tertentu, dan menjelaskan syarat saksi Fermat.</p>
<h4>Poin bahasan</h4><ul>
<li>Mengapa konvers Teorema Kecil Fermat tidak selalu benar</li>
<li>Definisi pseudoprima basis a (psp(a)): n komposit dengan a^(n-1) ≡ 1 (mod n)</li>
<li>Contoh terkenal: n = 341 = 11 * 31 adalah pseudoprima basis 2 (2^340 ≡ 1 mod 341)</li>
<li>Dikotomi peluang saksi Fermat: jika ada minimal satu saksi sejati (koprima dengan n) yang menggagalkan uji, minimal setengah elemen Z_n* adalah saksi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan komposit n disebut pseudoprima Fermat terhadap basis a (dengan gcd(a, n) = 1) apabila a^(n-1) ≡ 1 (mod n). Bilangan a disebut saksi Fermat (Fermat witness) bagi keprimaan n jika a^(n-1) != 1 (mod n). Sumber: Cormen et al. (2022) Bab 31.8; Rosen (2011) Bab 6.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji n = 341 terhadap basis 2: 2^10 = 1024 = 3*341 + 1 ≡ 1 (mod 341), sehingga 2^340 = (2^10)^34 ≡ 1^34 = 1 (mod 341). Namun terhadap basis 3: 3^340 ≡ 56 != 1 (mod 341), sehingga 3 adalah saksi Fermat bagi 341.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah n = 91 = 7 * 13 merupakan pseudoprima basis 3. Hitung 3^90 mod 91: karena 3^6 = 729 = 8*91 + 1 ≡ 1 (mod 91), maka 3^90 = (3^6)^15 ≡ 1 (mod 91). Jadi 91 adalah pseudoprima basis 3, tetapi terhadap basis 2: 2^6 = 64; 2^12 = 4096 ≡ 1 (mod 91), sehingga 2^90 = (2^12)^7 * 2^6 ≡ 64 != 1 (mod 91). Latihan: Buktikan bahwa 561 bukan prima dengan mencari saksi Fermat koprima, atau uji apakah 645 = 3*5*43 merupakan pseudoprima basis 2.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas uji Fermat dasar; penguatan terhadap bilangan Carmichael melalui uji Miller-Rabin ada pada Bab 12.C.</p>
<h4>Keterkaitan</h4><p>Menjadi alasan langsung mengapa uji Fermat saja tidak cukup untuk generator prima pada Bab 12.</p>
</details>
<details>
<summary><h3>E. Bilangan Carmichael dan Kriteria Korselt</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengkaji kelas bilangan komposit khusus yang menipu uji Fermat untuk setiap basis yang koprima dengannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan bilangan Carmichael, memverifikasi keanggotaannya melalui Kriteria Korselt, dan menjelaskan mengapa uji Fermat gagal pada bilangan tersebut.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi bilangan Carmichael: komposit n dengan a^(n-1) ≡ 1 (mod n) untuk semua a di Z_n*</li>
<li>Kriteria Korselt (1899): n bebas kuadrat dan (p - 1) | (n - 1) untuk setiap faktor prima p | n</li>
<li>Bilangan Carmichael terkecil: 561 = 3 * 11 * 17</li>
<li>Teorema Alford-Granville-Pomerance (1994): terdapat tak hingga banyak bilangan Carmichael</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan Carmichael adalah bilangan komposit n yang memenuhi a^(n-1) ≡ 1 (mod n) untuk seluruh a yang memenuhi gcd(a, n) = 1. Menurut Kriteria Korselt, n komposit adalah bilangan Carmichael jika dan hanya jika n bebas kuadrat dan untuk setiap prima p pembagi n berlaku (p - 1) | (n - 1). Sumber: Cormen et al. (2022) Bab 31.8; Rosen (2011) Bab 6.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi Kriteria Korselt untuk n = p_1 * p_2 * ... * p_k (p_i prima berbeda, k ≥ 3): periksa bahwa n ganjil, tidak ada p_i^2 | n, dan (n - 1) mod (p_i - 1) == 0 untuk semua i = 1..k.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Periksa n = 561 = 3 * 11 * 17. Faktor primanya berbeda (bebas kuadrat). Cek keterbagian n - 1 = 560: 560 / (3 - 1) = 280; 560 / (11 - 1) = 56; 560 / (17 - 1) = 35. Semuanya habis dibagi, sehingga 561 adalah bilangan Carmichael. Uji Fermat hanya bisa menolak 561 jika kebetulan memilih basis yang tidak koprima dengan 561 (kelipatan 3, 11, atau 17). Latihan: Terapkan Kriteria Korselt untuk memeriksa apakah 1.105 = 5 * 13 * 17 dan 1.729 = 7 * 13 * 19 adalah bilangan Carmichael.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas bukti ketakterhinggaan bilangan Carmichael; fokus pada kriteria pengenalan dan dampaknya terhadap desain uji keprimaan.</p>
<h4>Keterkaitan</h4><p>Memotivasi kebutuhan akan konsep akar kuadrat nontrivial dari 1 modulo n pada uji Miller-Rabin (Bab 12.C).</p>
<h4>Kesalahan umum</h4><p>Mengira bilangan Carmichael bisa memiliki hanya 2 faktor prima berbeda (p*q); padahal dapat dibuktikan bilangan Carmichael selalu memiliki minimal 3 faktor prima ganjil berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Fungsi Totient Euler dan Teorema Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas Teorema Kecil Fermat ke modulus komposit melalui fungsi totient Euler phi(n), sifat multiplikatifnya, rumus produk, serta aplikasi reduksi eksponen umum.</p>
<details>
<summary><h3>A. Definisi Fungsi phi(n) dan Nilai pada Pangkat Prima</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mendefinisikan phi(n) sebagai ukuran Z_n* dan menurunkan rumus eksaknya untuk p^k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung phi(n) berdasarkan definisi kardinalitas bilangan koprima dan membuktikan rumus phi(p^k) = p^k - p^(k-1).</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi phi(n) = |{a dalam {1, ..., n} : gcd(a, n) = 1}| = |Z_n*|</li>
<li>Nilai dasar phi(1) = 1 dan phi(p) = p - 1 untuk p prima</li>
<li>Penurunan phi(p^k) = p^k - p^(k-1) = p^(k-1) * (p - 1) dengan menghitung kelipatan p</li>
<li>Perilaku paritas: phi(n) selalu genap untuk setiap n ≥ 3</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi totient Euler phi(n) untuk n ≥ 1 menyatakan banyaknya bilangan bulat dalam {1, 2, ..., n} yang relatif prima terhadap n. Untuk prima p dan k ≥ 1, phi(p^k) = p^k - p^(k-1). Sumber: Cormen et al. (2022) Bab 31.3; Rosen (2011) Bab 7.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam rentang 1 sampai p^k, suatu bilangan TIDAK koprima dengan p^k jika dan hanya jika bilangan itu kelipatan p. Banyaknya kelipatan p adalah p^k / p = p^(k-1). Sisanya sebanyak p^k - p^(k-1) bilangan koprima dengan p^k.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung phi(81) = phi(3^4). Kelipatan 3 di antara 1..81 ada 81/3 = 27 buah (3, 6, 9, ..., 81). Jadi phi(81) = 81 - 27 = 54. Dengan rumus: 3^(4-1) * (3 - 1) = 27 * 2 = 54. Latihan: Hitung nilai phi(125), phi(128), dan buktikan mengapa phi(n) selalu genap untuk semua n ≥ 3.</p>
<h4>Batas Cakupan</h4><p>Baru menghitung nilai phi pada bilangan prima dan pangkat prima tunggal; bilangan komposit umum dibahas pada Subbab 9.B dan 9.C.</p>
<h4>Keterkaitan</h4><p>Menghitung secara eksak ukuran grup Z_n* yang diperkenalkan pada Bab 5.E.</p>
<h4>Kesalahan umum</h4><p>Menulis phi(p^k) = (p - 1)^k atau lupa bahwa phi(1) = 1 (bukan 0).</p>
</details>
<details>
<summary><h3>B. Sifat Multiplikatif phi(mn) untuk m dan n Koprima</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan bahwa fungsi totient bersifat multiplikatif memakai Teorema Sisa Tiongkok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan identitas phi(m * n) = phi(m) * phi(n) ketika gcd(m, n) = 1 dan menjelaskan mengapa sifat itu gagal jika m dan n tidak koprima.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi fungsi aritmetika multiplikatif pada teori bilangan</li>
<li>Bukti bijeksi Z_{mn}* kurang dari → Z_m* x Z_n* menggunakan CRT</li>
<li>Contoh kasus gagal saat gcd(m, n) lebih dari 1 (misalnya phi(4) != phi(2) * phi(2))</li>
<li>Relasi umum: phi(m * n) = phi(m) * phi(n) * gcd(m, n) / phi(gcd(m, n))</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi aritmetika f disebut multiplikatif apabila f(m * n) = f(m) * f(n) untuk setiap pasangan m, n yang memenuhi gcd(m, n) = 1. Fungsi totient Euler merupakan fungsi multiplikatif. Sumber: Rosen (2011) Bab 7.1; Shoup (2009) Bab 2.5.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari isomorfisma CRT phi_map: Z_{mn} → Z_m x Z_n, sebuah elemen x dalam Z_{mn} memenuhi gcd(x, mn) = 1 jika dan hanya jika gcd(x, m) = 1 dan gcd(x, n) = 1. Dengan demikian, pembatasan pemetaan CRT ke unit menghasilkan bijeksi antara Z_{mn}* dan Z_m* x Z_n*, sehingga |Z_{mn}*| = |Z_m*| * |Z_n*|.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk m = 4 dan n = 9 (gcd(4, 9) = 1), phi(36) = phi(4) * phi(9) = (4 - 2) * (9 - 3) = 2 * 6 = 12. Sebaliknya, untuk m = 6 dan n = 10 (gcd = 2 lebih dari 1), phi(6) = 2 dan phi(10) = 4, namun phi(60) = 16 != 2 * 4 = 8; rumus koreksi memberi 2 * 4 * (2 / phi(2)) = 16. Latihan: Buktikan bahwa untuk setiap n ganjil berlaku phi(2n) = phi(n), dan hitung phi(140) dari faktor-faktor koprimanya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas fungsi multiplikatif total (completely multiplicative) lain seperti fungsi Liouville secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menggunakan isomorfisma CRT dari Bab 7.A untuk menurunkan rumus umum produk Euler di Bab 9.C.</p>
</details>
<details>
<summary><h3>C. Rumus Produk Euler dan Identitas Penjumlahan Pembagi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum rumus komputasi phi(n) dari faktorisasi prima serta sifat sum_{d|n} phi(d) = n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan perhitungan phi(n) dalam waktu O(sqrt(n)) via pembagian percobaan dan membuktikan identitas Gauss sum_{d|n} phi(d) = n.</p>
<h4>Poin bahasan</h4><ul>
<li>Rumus produk Euler: phi(n) = n * prod_{p | n} (1 - 1/p)</li>
<li>Implementasi aritmetika bulat bebas pecahan: res -= res // p</li>
<li>Kompleksitas komputasi phi(n) sebanding dengan kompleksitas memfaktorisasi n</li>
<li>Teorema Gauss: sum_{d | n} phi(d) = n melalui partisi himpunan {1..n} berdasarkan gcd(k, n)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk n lebih dari 1 dengan faktorisasi prima berbeda p_1, ..., p_r, fungsi totient diberikan oleh phi(n) = n * prod_{i=1}^r (1 - 1/p_i). Selain itu, jumlah nilai phi(d) atas seluruh pembagi positif d dari n selalu sama dengan n. Sumber: Cormen et al. (2022) Bab 31.3; Rosen (2011) Bab 7.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Algoritma menghitung phi(n) secara bulat: res = n; untuk setiap prima p ≤ sqrt(n) yang membagi n: selama n % p == 0: n //= p; res -= res // p. Jika setelah loop tersisa n lebih dari 1, lakukan res -= res // n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung phi(360) dengan 360 = 2^3 * 3^2 * 5. Langkah bulat: res = 360. Faktor p=2: res = 360 - 180 = 180. Faktor p=3: res = 180 - 60 = 120. Faktor p=5: res = 120 - 24 = 96. Cek identitas Gauss untuk n = 12 (pembagi 1,2,3,4,6,12): phi(1)+phi(2)+phi(3)+phi(4)+phi(6)+phi(12) = 1 + 1 + 2 + 2 + 2 + 4 = 12. Latihan: Implementasikan penelusuran algoritma di atas secara manual untuk menghitung phi(4.200) dan verifikasi identitas Gauss pada n = 18.</p>
<h4>Batas Cakupan</h4><p>Algoritma berbasis pembagian percobaan hanya praktis hingga n sekitar 10^14; untuk bilangan sangat besar diperlukan faktorisasi lanjutan atau faktorisasi sudah diketahui.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar perhitungan orde subgrup dan jumlah elemen berorde d pada Bab 10.B.</p>
</details>
<details>
<summary><h3>D. Teorema Euler sebagai Generalisasi Teorema Kecil Fermat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan Teorema Euler dan melihat Teorema Kecil Fermat sebagai kasus khusus saat n prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan Teorema Euler menggunakan sifat ketertutupan perkalian di Z_n* serta memverifikasi kegunaannya pada modulus komposit.</p>
<h4>Poin bahasan</h4><ul>
<li>Pernyataan Teorema Euler: jika gcd(a, n) = 1, maka a^phi(n) ≡ 1 (mod n)</li>
<li>Bukti aljabar memakai permutasi himpunan a * Z_n* = Z_n*</li>
<li>Reduksi ke Teorema Kecil Fermat ketika n = p (phi(p) = p - 1)</li>
<li>Peran fungsi Carmichael lambda(n) sebagai eksponen universal terkecil (lcm dari phi(p_i^{e_i}))</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Teorema Euler (1736) menyatakan bahwa untuk setiap bilangan bulat positif n dan sembarang a yang koprima terhadap n, berlaku a^phi(n) ≡ 1 (mod n). Sumber: Cormen et al. (2022) Bab 31.6 (Teorema 31.32); Rosen (2011) Bab 6.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti: misalkan R = {r_1, ..., r_{phi(n)}} adalah sistem residu tereduksi modulo n. Karena gcd(a, n) = 1, himpunan {a*r_1, ..., a*r_{phi(n)}} juga merupakan sistem residu tereduksi mod n. Mengalikan semua elemennya menghasilkan a^{phi(n)} * prod r_i ≡ prod r_i (mod n). Karena gcd(prod r_i, n) = 1, pencoretan memberi a^{phi(n)} ≡ 1 (mod n).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 10, phi(10) = 4 dan Z_10* = {1, 3, 7, 9}. Untuk a = 3: 3^4 = 81 ≡ 1 (mod 10). Untuk a = 7: 7^4 = 2401 ≡ 1 (mod 10). Untuk n = 15, phi(15) = 8, namun eksponen universal Carmichael lambda(15) = lcm(phi(3), phi(5)) = lcm(2, 4) = 4, sehingga setiap a koprima dengan 15 sudah memenuhi a^4 ≡ 1 (mod 15). Latihan: Hitung tiga digit terakhir (mod 1000) dari 7^402 dengan menggunakan nilai phi(1000) dan lambda(1000).</p>
<h4>Batas Cakupan</h4><p>Berhenti pada pembuktian dan sifat eksponen; penerapan langsung pada protokol RSA ada di rumpun Kriptografi Terapan.</p>
<h4>Keterkaitan</h4><p>Menyatukan Teorema Kecil Fermat (Bab 8) dan fungsi totient (Bab 9.A-C) serta mengantar ke orde elemen pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menerapkan a^phi(n) ≡ 1 (mod n) saat gcd(a, n) lebih dari 1 (contoh: untuk n = 12, phi(12) = 4, tetapi 2^4 = 16 ≡ 4 != 1 mod 12).</p>
</details>
<details>
<summary><h3>E. Aplikasi Teorema Euler pada Reduksi Eksponen dan Invers Komposit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan cara mereduksi pangkat bertingkat saat basis dan modulus belum tentu koprima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan reduksi eksponen umum untuk basis tak koprima (a^k mod n saat gcd(a, n) lebih dari 1) serta menghitung invers komposit via a^(phi(n)-1) mod n.</p>
<h4>Poin bahasan</h4><ul>
<li>Kasus gcd(a, n) = 1: a^k ≡ a^(k mod phi(n)) (mod n)</li>
<li>Kasus umum (tidak harus koprima): jika k ≥ phi(n), maka a^k ≡ a^((k mod phi(n)) + phi(n)) (mod n)</li>
<li>Mengapa syarat k ≥ phi(n) wajib agar siklus buntut non-periodik terlewati</li>
<li>Evaluasi menara pangkat a^(b^c) mod n dengan modulus komposit sembarang</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ekstensi Teorema Euler untuk sembarang a dan n (tanpa syarat gcd(a, n) = 1) menyatakan bahwa untuk setiap k ≥ phi(n) berlaku a^k ≡ a^((k mod phi(n)) + phi(n)) (mod n). Sumber: Shoup (2009) Bab 2.5.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti ekstensi: pecah n = prod p_i^{e_i}. Jika p_i tidak membagi a, Teorema Euler menjamin pangkat berlaku modulo phi(p_i^{e_i}) yang membagi phi(n). Jika p_i | a, maka karena phi(n) ≥ e_i (fakta: phi(p^e) ≥ e untuk setiap p ≥ 2, e ≥ 1), pangkat ≥ phi(n) menjamin p_i^{e_i} | a^k sehingga kedua sisi kongruen 0 mod p_i^{e_i}.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung 2^(100) mod 12. Di sini gcd(2, 12) = 2 lebih dari 1 dan phi(12) = 4. Karena eksponen 100 ≥ 4, gunakan ekstensi: (100 mod 4) + 4 = 0 + 4 = 4. Jadi 2^100 ≡ 2^4 = 16 ≡ 4 (mod 12). Bila salah memakai 2^(100 mod 4) = 2^0 = 1, hasilnya keliru! Latihan: Tentukan nilai 6^(7^8) mod 100 menggunakan ekstensi Teorema Euler.</p>
<h4>Batas Cakupan</h4><p>Penghitungan invers lewat a^(phi(n)-1) mod n menuntut phi(n) diketahui; jika faktorisasi n tidak diketahui, tetap wajib memakai EEA (Bab 6.B).</p>
<h4>Keterkaitan</h4><p>Menyempurnakan teknik reduksi eksponen dari Bab 8.C ke domain komposit umum.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Orde Elemen, Akar Primitif, dan Struktur Grup Siklik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji struktur siklik grup Z_n* melalui orde multiplikatif elemen, Teorema Lagrange, kriteria keberadaan akar primitif, serta konsep indeks atau logaritma diskret.</p>
<details>
<summary><h3>A. Orde Multiplikatif Suatu Elemen Modulo n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mendefinisikan orde elemen ord_n(a) sebagai eksponen positif terkecil yang menghasilkan 1 mod n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung orde multiplikatif elemen dalam Z_n* dan membuktikan bahwa jika a^k ≡ 1 (mod n), maka ord_n(a) membagi habis k.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi ord_n(a) = min{k ≥ 1 : a^k ≡ 1 (mod n)} untuk gcd(a, n) = 1</li>
<li>Sifat pembagian orde: a^k ≡ 1 (mod n) ⇔ ord_n(a) | k</li>
<li>Hubungan orde pangkat: ord_n(a^t) = ord_n(a) / gcd(ord_n(a), t)</li>
<li>Keberadaan orde terjamin berhingga karena ord_n(a) ≤ phi(n)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk a dalam Z_n*, orde multiplikatif dari a modulo n (ditulis ord_n(a)) adalah bilangan bulat positif terkecil k sedemikian hingga a^k ≡ 1 (mod n). Sumber: Rosen (2011) Bab 9.1; Shoup (2009) Bab 2.5.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika a^k ≡ 1 (mod n), tulis k = q * d + r dengan d = ord_n(a) dan 0 ≤ r kurang dari d. Maka 1 ≡ a^k = (a^d)^q * a^r ≡ a^r (mod n). Dari minimalitas d, haruslah r = 0 sehingga d | k. Akibat langsungnya, ord_n(a) | phi(n).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dalam Z_7*, phi(7) = 6. Pangkat 2 mod 7: 2^1=2, 2^2=4, 2^3=1, jadi ord_7(2) = 3. Pangkat 3 mod 7: 3^1=3, 3^2=2, 3^3=6, 3^4=4, 3^5=5, 3^6=1, jadi ord_7(3) = 6. Menggunakan rumus orde pangkat, ord_7(3^2) = 6 / gcd(6, 2) = 3, dan memang 3^2 ≡ 2 (mod 7). Latihan: Tentukan orde setiap elemen dalam grup Z_13* dan hitung ord_13(2^4) menggunakan rumus.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau orde elemen dalam grup multiplikatif Z_n*; orde elemen pada kurva eliptik atau grup aditif berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi Teorema Lagrange di Bab 10.B dan uji akar primitif di Bab 10.C.</p>
</details>
<details>
<summary><h3>B. Teorema Lagrange pada Z_n* dan Uji Keanggotaan Orde</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan pembagian orde subgrup pada grup berhingga dan algoritma cepat menghitung orde.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan Teorema Lagrange untuk membatasi kandidat orde serta menghitung ord_n(a) dalam O(log n) langkah bila faktorisasi phi(n) diketahui.</p>
<h4>Poin bahasan</h4><ul>
<li>Teorema Lagrange: orde setiap elemen dan subgrup membagi orde grup |Z_n*| = phi(n)</li>
<li>Banyaknya elemen berorde d pada grup siklik Z_p* adalah tepat phi(d) untuk setiap d | (p - 1)</li>
<li>Algoritma komputasi ord_n(a) dengan membagi phi(n) oleh faktor prima p_i secara bertahap</li>
<li>Verifikasi struktur subgrup siklik kurang dari alebih dari  yang dibangkitkan oleh satu elemen</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Menurut Teorema Lagrange untuk grup berhingga Z_n*, orde dari setiap elemen a di Z_n* selalu membagi habis phi(n). Lebih khusus, untuk p prima, persamaan x^d ≡ 1 (mod p) memiliki tepat d solusi di Z_p* untuk setiap pembagi d | (p - 1). Sumber: Shoup (2009) Bab 6.3; Rosen (2011) Bab 9.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Algoritma cepat ord_n(a) bila faktorisasi prima phi(n) diketahui: mulai dengan d = phi(n). Untuk setiap faktor prima q dari phi(n): selama d % q == 0 dan a^(d // q) ≡ 1 (mod n), perbarui d = d // q. Nilai d akhir adalah ord_n(a).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Cari ord_19(7). Diketahui phi(19) = 18 = 2 * 3^2. Mulai d = 18. Uji faktor q = 2: 7^(18/2) = 7^9 mod 19 ≡ 1 (karena 7^3 = 343 ≡ 1 mod 19!), jadi d = 9. Uji faktor q = 3: 7^(9/3) = 7^3 = 343 = 18*19 + 1 ≡ 1 (mod 19), jadi d = 3. Uji q = 3 lagi: 7^(3/3) = 7 != 1. Maka ord_19(7) = 3. Latihan: Gunakan algoritma pembagian faktor prima di atas untuk menghitung ord_29(4) dan ord_29(2).</p>
<h4>Batas Cakupan</h4><p>Algoritma cepat menuntut faktorisasi phi(n) sudah diketahui; tanpa faktorisasi phi(n), pencarian orde umumnya sulit.</p>
<h4>Keterkaitan</h4><p>Menyiapkan metode uji generator akar primitif pada Bab 10.D.</p>
</details>
<details>
<summary><h3>C. Definisi Akar Primitif dan Eksistensinya pada p^k dan 2p^k</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memetakan modulus mana saja yang memiliki grup multiplikatif Z_n* berbentuk siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan akar primitif modulo n dan menentukan apakah Z_n* memiliki akar primitif menggunakan Teorema Gauss tentang modulus siklik.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi akar primitif g modulo n: ord_n(g) = phi(n)</li>
<li>Fakta bahwa setiap bilangan prima p selalu memiliki tepat phi(p - 1) akar primitif</li>
<li>Teorema Gauss: akar primitif modulo n ada jika dan hanya jika n dalam {1, 2, 4, p^k, 2*p^k} dengan p prima ganjil</li>
<li>Mengapa Z_8*, Z_12*, dan Z_15* tidak siklik (tidak punya akar primitif)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Elemen g dalam Z_n* disebut akar primitif (primitive root / generator) modulo n jika ord_n(g) = phi(n), artinya pangkat-pangkat g^1, g^2, ..., g^{phi(n)} menghasilkan seluruh elemen Z_n*. Sumber: Rosen (2011) Bab 9.2; Shoup (2009) Bab 7.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk p prima ganjil, jika g adalah akar primitif modulo p, maka antara g atau g + p dijamin menjadi akar primitif modulo p^2 (dan sekaligus modulo p^k untuk semua k ≥ 2), yakni cukup memastikan g^(p-1) != 1 (mod p^2).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 8, Z_8* = {1, 3, 5, 7} memiliki phi(8) = 4, namun 1^2=1, 3^2=9≡1, 5^2=25≡1, 7^2=49≡1 (mod 8). Orde maksimum hanya 2 kurang dari 4, sehingga 8 tidak memiliki akar primitif. Sebaliknya untuk n = 9 = 3^2, g = 2 memiliki ord_9(2) = phi(9) = 6, sehingga 2 adalah akar primitif mod 9. Latihan: Periksa apakah n = 14 dan n = 16 memiliki akar primitif; jika ada, sebutkan banyaknya akar primitif pada modulus tersebut.</p>
<h4>Batas Cakupan</h4><p>Tidak menyajikan bukti panjang Teorema Gauss untuk pengangkatan akar primitif ke p^k; fokus pada kriteria klasifikasi dan pengujian.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pencarian generator pada Bab 10.D dan definisi Masalah Logaritma Diskret pada Bab 17.B.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan setiap modulus n memiliki akar primitif, atau mengira jumlah akar primitif modulo p adalah (p - 1) alih-alih phi(p - 1).</p>
</details>
<details>
<summary><h3>D. Pengujian Kandidat Generator Menggunakan Faktorisasi phi(n)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan algoritma efisien untuk menemukan akar primitif terkecil modulo prima p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan dan mengimplementasikan uji keprimitifan g modulo p cukup dengan memeriksa g^((p-1)/q) != 1 (mod p) untuk setiap faktor prima q dari (p - 1).</p>
<h4>Poin bahasan</h4><ul>
<li>Kriteria cukup dan perlu: g akar primitif mod p ⇔ g^((p-1)/q) != 1 (mod p) untuk tiap prima q | (p - 1)</li>
<li>Bukti melalui kontraposisi: jika ord_p(g) kurang dari p - 1, maka ord_p(g) | (p - 1)/q untuk suatu prima q</li>
<li>Kompleksitas pengujian satu kandidat: O(omega(p-1) * log p) eksponensiasi modular</li>
<li>Pencarian akar primitif terkecil (kepadatan akar primitif phi(p-1)/(p-1) cukup besar)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Uji generator modulo prima p memverifikasi apakah kandidat g dalam [2, p-1] merupakan akar primitif dengan memfaktorkan p - 1 menjadi q_1^{e_1} * ... * q_r^{e_r} lalu memastikan g^((p-1)/q_i) mod p != 1 untuk seluruh i = 1..r. Sumber: Shoup (2009) Bab 11.1; Cormen et al. (2022) Bab 31.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n = 23: p - 1 = 22 = 2 * 11. Faktor prima q_1 = 2, q_2 = 11. Eksponen uji adalah 22/2 = 11 dan 22/11 = 2. Kandidat g adalah akar primitif mod 23 jika dan hanya jika g^11 != 1 (mod 23) dan g^2 != 1 (mod 23).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Cari akar primitif terkecil modulo p = 23. Uji g = 2: 2^11 = 2048 = 89*23 + 1 ≡ 1 (mod 23), gagal. Uji g = 3: 3^11 mod 23 ≡ 1, gagal. Uji g = 5: 5^2 = 25 ≡ 2 != 1 (mod 23), dan 5^11 mod 23 ≡ 22 = -1 != 1 (mod 23). Jadi g = 5 adalah akar primitif terkecil mod 23! Latihan: Temukan akar primitif terkecil modulo p = 31 dan verifikasi kedua kondisi faktor prima dari p - 1 = 30.</p>
<h4>Batas Cakupan</h4><p>Metode ini mengasumsikan p - 1 mudah difaktorkan (atau dipilih dari safe prime p = 2q + 1); kasus p - 1 sulit difaktorkan dibahas di literatur lanjut.</p>
<h4>Keterkaitan</h4><p>Menyambungkan Bab 10.B dengan implementasi parameter generator untuk Masalah Logaritma Diskret di Bab 17.B.</p>
</details>
<details>
<summary><h3>E. Indeks (Logaritma Diskret) dan Konversi Perkalian ke Penjumlahan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan konsep indeks modulo p sebagai analog diskret dari fungsi logaritma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan indeks ind_g(a) pada Z_p*, menyusun tabel indeks untuk p kecil, serta memakainya untuk menyelesaikan kongruensi berpangkat a^x ≡ b (mod p) atau x^k ≡ b (mod p).</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi indeks: untuk akar primitif g mod p, ind_g(a) adalah k unik di [0, p-2] dengan g^k ≡ a (mod p)</li>
<li>Hukum aljabar indeks: ind_g(ab) ≡ ind_g(a) + ind_g(b) (mod p - 1)</li>
<li>Penyelesaian kongruensi pangkat x^k ≡ b (mod p) menjadi kongruensi linear k * ind_g(x) ≡ ind_g(b) (mod p - 1)</li>
<li>Kapan transformasi indeks mudah (p kecil) vs keras secara komputasi (p besar)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan akar primitif g modulo prima p, indeks (atau logaritma diskret) dari a dalam Z_p* terhadap basis g, ditulis ind_g(a), adalah bilangan bulat unik y dalam {0, 1, ..., p - 2} sedemikian hingga g^y ≡ a (mod p). Sumber: Rosen (2011) Bab 9.4; Cormen et al. (2022) Bab 31.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Transformasi kongruensi x^k ≡ b (mod p): ambil indeks kedua sisi terhadap basis g untuk memperoleh k * ind_g(x) ≡ ind_g(b) (mod p - 1). Selesaikan kongruensi linear modulo (p - 1) ini memakai metode Bab 6.D, yang ada solusinya jika dan hanya jika gcd(k, p - 1) | ind_g(b).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 11 dan akar primitif g = 2, tabel (2^y mod 11) memberi: ind_2(1)=0, ind_2(2)=1, ind_2(4)=2, ind_2(8)=3, ind_2(5)=4, ind_2(10)=5, ind_2(9)=6, ind_2(7)=7, ind_2(3)=8, ind_2(6)=9. Untuk menyelesaikan x^3 ≡ 5 (mod 11): 3 * ind_2(x) ≡ ind_2(5) = 4 (mod 10). Karena 3^(-1) mod 10 = 7, maka ind_2(x) ≡ 7 * 4 = 28 ≡ 8 (mod 10). Dari tabel, ind_2(3) = 8, sehingga x = 3. Cek: 3^3 = 27 ≡ 5 (mod 11). Latihan: Gunakan basis g = 2 pada p = 11 untuk menyelesaikan kongruensi 4 * x^2 ≡ 7 (mod 11).</p>
<h4>Batas Cakupan</h4><p>Hanya membahas tabel indeks untuk modulus kecil; algoritma BSGS/Pohlig-Hellman disinggung pada Bab 17.B dalam konteks kompleksitas DLP.</p>
<h4>Keterkaitan</h4><p>Menjembatani struktur grup siklik Bab 10 dengan residu kuadratik Bab 11 dan DLP pada Bab 17.B.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Residu Kuadratik dan Simbol Legendre-Jacobi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas eksistensi akar kuadrat modulo prima dan komposit melalui konsep residu kuadratik, Kriteria Euler, Simbol Legendre dan Jacobi, Hukum Timbal Balik Kuadratik, serta algoritma Tonelli-Shanks.</p>
<details>
<summary><h3>A. Definisi Residu Kuadratik dan Jumlah Residu Modulo p</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membagi elemen Z_p* menjadi tepat dua kelas berukuran sama: residu kuadratik dan non-residu kuadratik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan residu kuadratik modulo p ganjil dan membuktikan bahwa tepat (p - 1)/2 elemen di Z_p* adalah residu kuadratik.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi: a adalah residu kuadratik (QR) mod n jika x^2 ≡ a (mod n) punya solusi dengan gcd(a, n) = 1</li>
<li>Pemetaan kuadrat f(x) = x^2 mod p bersifat 2-ke-1 pada Z_p* untuk p ganjil</li>
<li>Partisi Z_p*: tepat (p - 1)/2 residu kuadratik dan (p - 1)/2 non-residu kuadratik (QNR)</li>
<li>Karakterisasi QR lewat indeks: a adalah QR mod p ⇔ ind_g(a) bernilai genap</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk bilangan prima ganjil p dan a dengan p tidak membagi a, a disebut residu kuadratik (quadratic residue) modulo p apabila terdapat x dalam Z sehingga x^2 ≡ a (mod p); jika tidak, a disebut non-residu kuadratik (quadratic nonresidue). Sumber: Rosen (2011) Bab 11.1; Shoup (2009) Bab 2.8.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk p ganjil, jika x_1^2 ≡ x_2^2 (mod p), maka p | (x_1 - x_2)(x_1 + x_2), yang berarti x_2 ≡ x_1 atau x_2 ≡ -x_1 (mod p). Karena x_1 != -x_1 (mod p) untuk x_1 != 0, himpunan {1^2, 2^2, ..., ((p-1)/2)^2} mod p berisi tepat (p - 1)/2 residu kuadratik yang berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 11, kuadrat dari {1, 2, 3, 4, 5} mod 11 adalah {1, 4, 9, 5, 3}. Jadi himpunan QR_11 = {1, 3, 4, 5, 9} (5 elemen) dan QNR_11 = {2, 6, 7, 8, 10} (5 elemen). Latihan: Tentukan seluruh residu kuadratik dan non-residu kuadratik dalam Z_13* serta identifikasi pasangan akar untuk setiap QR.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau residu pangkat dua (kuadratik) untuk prima ganjil; residu pangkat k lebih tinggi dibahas secara umum lewat indeks pada Bab 10.E.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi Kriteria Euler (Bab 11.B) dan PRNG Blum-Blum-Shub (Bab 15.C).</p>
</details>
<details>
<summary><h3>B. Kriteria Euler untuk Menentukan Residu Kuadratik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan uji eksponensial cepat untuk mengetahui apakah a merupakan residu kuadratik mod p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menerapkan Kriteria Euler a^((p-1)/2) ≡ +/- 1 (mod p) serta menurunkan kapan -1 merupakan residu kuadratik.</p>
<h4>Poin bahasan</h4><ul>
<li>Pernyataan Kriteria Euler: a adalah QR mod p ⇔ a^((p-1)/2) ≡ 1 (mod p)</li>
<li>Bukti menggunakan Teorema Kecil Fermat dan fakta polinomial derajat (p-1)/2 punya maksimal (p-1)/2 akar</li>
<li>Suplemen pertama: -1 adalah QR mod p ⇔ p ≡ 1 (mod 4)</li>
<li>Kompleksitas Kriteria Euler: O(log p) perkalian modular</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria Euler menyatakan bahwa untuk bilangan prima ganjil p dan p tidak membagi a, a merupakan residu kuadratik modulo p jika dan hanya jika a^((p-1)/2) ≡ 1 (mod p), dan non-residu kuadratik jika dan hanya jika a^((p-1)/2) ≡ -1 (mod p). Sumber: Rosen (2011) Bab 11.1; Shoup (2009) Bab 2.8.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika x^2 ≡ a (mod p), maka a^((p-1)/2) ≡ (x^2)^((p-1)/2) = x^(p-1) ≡ 1 (mod p). Untuk a = -1, (-1)^((p-1)/2) bernilai +1 jika (p-1)/2 genap (p ≡ 1 mod 4) dan -1 jika p ≡ 3 (mod 4).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah a = 7 merupakan residu kuadratik modulo p = 19. Hitung 7^((19-1)/2) = 7^9 mod 19. Diketahui 7^2 = 49 ≡ 11, 7^3 ≡ 77 ≡ 1 (mod 19). Maka 7^9 = (7^3)^3 ≡ 1^3 = 1 (mod 19), sehingga 7 adalah QR mod 19 (akarnya adalah 8 dan 11 karena 8^2 = 64 ≡ 7). Latihan: Gunakan Kriteria Euler untuk memeriksa apakah 3 dan 5 adalah residu kuadratik modulo p = 23.</p>
<h4>Batas Cakupan</h4><p>Kriteria Euler hanya memberi tahu apakah akar ada, belum menghitung nilai akar x-nya (kecuali p ≡ 3 mod 4).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar definisi Simbol Legendre di Bab 11.C dan uji saksi pada Tonelli-Shanks di Bab 11.E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Kriteria Euler secara langsung pada modulus komposit n (misalnya a^((n-1)/2) mod n), yang tidak valid dan justru menjadi dasar uji Solovay-Strassen.</p>
</details>
<details>
<summary><h3>C. Simbol Legendre dan Hukum Timbal Balik Kuadratik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan notasi Simbol Legendre dan hukum timbal balik Gauss untuk mengevaluasinya tanpa eksponensiasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanipulasi Simbol Legendre (a/p) menggunakan sifat multiplikatif, dua hukum suplemen, dan Hukum Timbal Balik Kuadratik Gauss.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi Simbol Legendre (a/p) bernilai +1, -1, atau 0</li>
<li>Sifat multiplikatif lengkap: (ab / p) = (a / p) * (b / p)</li>
<li>Suplemen kedua: (2 / p) = (-1)^((p^2 - 1) / 8), bernilai +1 jika p ≡ 1, 7 (mod 8)</li>
<li>Hukum Timbal Balik Kuadratik: untuk prima ganjil p != q, (p/q)(q/p) = (-1)^(((p-1)/2)*((q-1)/2))</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk prima ganjil p dan sembarang bilangan bulat a, Simbol Legendre (a/p) bernilai 0 jika p | a, +1 jika a adalah residu kuadratik modulo p, dan -1 jika a adalah non-residu kuadratik modulo p. Sumber: Rosen (2011) Bab 11.1-11.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hukum Timbal Balik Kuadratik menyatakan bahwa (p/q) = -(q/p) apabila p ≡ q ≡ 3 (mod 4), dan (p/q) = (q/p) apabila minimal satu di antara p atau q kongruen 1 (mod 4). Perkalian dua non-residu kuadratik selalu menghasilkan residu kuadratik: (-1)*(-1) = +1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hitung (29 / 53). Karena 29 ≡ 1 (mod 4), tidak ada perubahan tanda: (29 / 53) = (53 / 29) = (24 / 29) = (4 / 29) * (6 / 29) = 1 * (2 / 29) * (3 / 29). Karena 29 ≡ 5 (mod 8), (2 / 29) = -1. Untuk (3 / 29), 29 ≡ 1 (mod 4) sehingga (3 / 29) = (29 / 3) = (2 / 3) = -1. Jadi (29 / 53) = (-1)*(-1) = +1. Latihan: Evaluasi Simbol Legendre (71 / 103) menggunakan sifat multiplikatif dan Hukum Timbal Balik Kuadratik.</p>
<h4>Batas Cakupan</h4><p>Evaluasi Simbol Legendre mensyaratkan faktorisasi pembilang menjadi bilangan prima jika tidak menggunakan perumuman Simbol Jacobi.</p>
<h4>Keterkaitan</h4><p>Menjadi batu loncatan menuju Simbol Jacobi (Bab 11.D) yang menghilangkan kebutuhan memfaktorkan pembilang.</p>
</details>
<details>
<summary><h3>D. Simbol Jacobi untuk Modulus Komposit Ganjil dan Komputasi Cepat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperluas Simbol Legendre ke penyebut komposit ganjil dan menghasilkan algoritma berwaktu O(L^2) serupa Euclidean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Simbol Jacobi (a / n) dalam waktu O((log n)^2) tanpa memfaktorkan a maupun n, serta memahami mengapa (a / n) = 1 tidak menjamin a adalah residu kuadratik modulo komposit n.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi Simbol Jacobi: (a / n) = prod (a / p_i)^{e_i} untuk n = prod p_i^{e_i} ganjil</li>
<li>Sifat krusial: hukum suplemen 2 dan hukum timbal balik berlaku identik untuk Simbol Jacobi</li>
<li>Algoritma komputasi cepat mirip Euclidean tanpa faktorisasi apa pun</li>
<li>Perbedaan kritis: (a / n) = 1 mungkin terjadi meski a bukan QR mod n (pseudo-square)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat positif ganjil n = prod p_i^{e_i}, Simbol Jacobi (a / n) didefinisikan sebagai hasil kali Simbol Legendre prod (a / p_i)^{e_i}. Nilai (a / n) = -1 membuktikan a bukan QR mod n, tetapi (a / n) = +1 tidak menjamin a adalah QR mod n jika n komposit. Sumber: Rosen (2011) Bab 11.3; Shoup (2009) Bab 12.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Algoritma cepat (a / n): (1) a = a mod n; jika a == 0 return 0; (2) t = 1; (3) selama a != 0: selama a genap: a //= 2; jika n mod 8 in {3, 5}: t = -t; tukar (a, n); jika a mod 4 == 3 dan n mod 4 == 3: t = -t; a = a mod n. Jika n == 1 return t, else return 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Evaluasi (2 / 15) = (2 / 3) * (2 / 5) = (-1) * (-1) = +1. Meskipun Simbol Jacobi (2 / 15) = +1, x^2 ≡ 2 (mod 15) TIDAK memiliki solusi karena x^2 ≡ 2 (mod 3) tidak punya solusi! Untuk komputasi cepat (19 / 45): (19 / 45) = -(45 / 19) = -(7 / 19) = +(19 / 7) = (5 / 7) = (7 / 5) = (2 / 5) = -1. Latihan: Lacak algoritma Simbol Jacobi cepat tanpa faktorisasi untuk menghitung (105 / 221) dan (29 / 119).</p>
<h4>Batas Cakupan</h4><p>Penyebut n pada Simbol Jacobi harus positif dan ganjil; ekstensi Kronecker untuk n genap atau negatif tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menjadi mesin inti uji keprimaan Solovay-Strassen pada Bab 12.B.</p>
</details>
<details>
<summary><h3>E. Algoritma Tonelli-Shanks untuk Akar Kuadrat Modular</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan cara menemukan solusi x dari x^2 ≡ n (mod p) untuk sembarang prima ganjil p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus langsung p ≡ 3 (mod 4) serta mengimplementasikan algoritma Tonelli-Shanks untuk kasus umum p ≡ 1 (mod 4).</p>
<h4>Poin bahasan</h4><ul>
<li>Kasus mudah p ≡ 3 (mod 4): x = +/- n^((p+1)/4) mod p</li>
<li>Dekomposisi p - 1 = Q * 2^S dengan Q ganjil untuk kasus p ≡ 1 (mod 4)</li>
<li>Pencarian satu non-residu kuadratik z sebagai generator subgrup 2-Sylow</li>
<li>Iterasi loop penyusutan orde t = n^Q mod p sampai t = 1</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Tonelli-Shanks menghitung x sedemikian hingga x^2 ≡ n (mod p) untuk residu kuadratik n modulo prima ganjil p dalam waktu polinomial acak O((log p)^4) bit (atau O((log p)^3) dengan optimasi eksponen). Sumber: Shoup (2009) Bab 13.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk p ≡ 3 (mod 4), jika n QR maka (n^((p+1)/4))^2 = n^((p+1)/2) = n^((p-1)/2) * n ≡ 1 * n = n (mod p). Untuk kasus umum p - 1 = Q * 2^S: cari z QNR mod p; set M = S, c = z^Q, t = n^Q, R = n^((Q+1)/2) mod p. Selama t != 1: cari i terkecil (1 ≤ i kurang dari M) sehingga t^(2^i) ≡ 1; set b = c^(2^(M-i-1)), M = i, c = b^2, t = t * b^2, R = R * b (semua mod p). Kembalikan R.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Cari akar dari x^2 ≡ 5 (mod 41). Di sini p = 41, p - 1 = 40 = 5 * 2^3 (Q = 5, S = 3). Non-residu z = 3 (karena 3^20 ≡ -1 mod 41). Inisialisasi: M = 3, c = 3^5 ≡ 38, t = 5^5 ≡ 9, R = 5^3 ≡ 2 (mod 41). Cek t: t^1=9, t^2=81≡40≡-1, t^4≡1, jadi i = 2. Set b = 38^(2^(3-2-1)) = 38^1 = 38; M = 2; c = 38^2 ≡ 9; t = 9 * 9 = 81 ≡ 40; R = 2 * 38 ≡ 35. Iterasi 2: t = 40 ≡ -1, t^2 ≡ 1 → i = 1. b = 9^(2^(2-1-1)) = 9^1 = 9; R = 35 * 9 = 315 ≡ 28 (mod 41); t = 40 * 81 ≡ 1. Selesai! Cek: 28^2 = 784 = 19*41 + 5 ≡ 5 (mod 41). Latihan: Terapkan rumus kasus khusus untuk x^2 ≡ 10 (mod 23) dan Tonelli-Shanks untuk x^2 ≡ 2 (mod 17).</p>
<h4>Batas Cakupan</h4><p>Hanya menyelesaikan akar kuadrat modulo prima p; akar kuadrat modulo p * q komposit menuntut faktorisasi p, q lalu penggabungan via CRT.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan masalah kuadratik dari Bab 11.A dan melengkapi perkakas aritmetika pada GF(p).</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa terlebih dahulu lewat Kriteria Euler bahwa n benar-benar QR mod p, sehingga algoritma berisiko masuk ke kondisi i == M (infinite loop atau error).</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Pengujian Keprimaan Probabilistik dan Deterministik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan evolusi uji keprimaan mulai dari Saringan Eratosthenes tersegmentasi, uji probabilistik Solovay-Strassen dan Miller-Rabin, varian deterministik 64-bit, hingga konsep uji polinomial AKS.</p>
<details>
<summary><h3>A. Pembagian Percobaan dan Saringan Eratosthenes Tersegmentasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pembangkitan daftar prima kecil hingga 10^9 menggunakan saringan hemat memori cache.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pembagian percobaan O(sqrt(n)) dengan Saringan Eratosthenes O(N log log N) serta menerapkan segmentasi blok agar muat di cache L1/L2.</p>
<h4>Poin bahasan</h4><ul>
<li>Pembagian percobaan dengan optimasi roda 6k +/- 1 dalam O(sqrt(n))</li>
<li>Saringan Eratosthenes klasik: mulai pencoretan dari p^2</li>
<li>Kompleksitas waktu O(N log log N) dari deret harmonik prima sum_{p≤N} 1/p ~ ln ln N</li>
<li>Saringan tersegmentasi (Segmented Sieve): membagi [2, N] menjadi blok berukuran sqrt(N) untuk memori O(sqrt(N))</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Saringan Eratosthenes tersegmentasi membangkitkan seluruh bilangan prima hingga batas N dengan hanya menyimpan prima dasar sampai sqrt(N) lalu menyaring rentang [L, R] berukuran blok tetap B dalam memori O(sqrt(N) + B). Sumber: Rosen (2011) Bab 3.1; Knuth (1997) Seksi 4.5.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap prima dasar p ≤ sqrt(N), indeks awal kelipatan p dalam segmen [L, R] dihitung dengan start = max(p * p, ((L + p - 1) // p) * p). Kompleksitas ruang turun drastis dari O(N) menjadi O(sqrt(N)).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menyaring prima hingga N = 10^8 (100 juta), saringan biasa butuh array 100 MB (atau 12,5 MB bitset). Dengan saringan tersegmentasi blok 32 KB (muat di cache L1), hanya perlu menyimpan ~1.229 prima dasar ≤ 10^4 (karena sqrt(10^8) = 10.000). Latihan: Tentukan indeks awal pencoretan untuk prima p = 7 dan p = 11 pada segmen [1.000, 1.200] lalu daftar seluruh bilangan prima dalam segmen tersebut.</p>
<h4>Batas Cakupan</h4><p>Saringan hanya cocok untuk membangkitkan seluruh prima kecil berurutan hingga ~10^9-10^10, tidak berlaku untuk menguji satu bilangan 512-bit atau 1024-bit.</p>
<h4>Keterkaitan</h4><p>Prima-prima kecil hasil saringan ini dipakai sebagai tahap pra-saringan cepat sebelum uji Miller-Rabin pada Bab 18.B.</p>
<h4>Kesalahan umum</h4><p>Memulai pencoretan dari 2*p alih-alih max(p*p, ceil(L/p)*p) pada segmen atas, atau melakukan pembagian percobaan untuk bilangan lebih dari 10^16.</p>
</details>
<details>
<summary><h3>B. Uji Solovay-Strassen Berbasis Simbol Jacobi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan uji keprimaan probabilistik pertama yang mengatasi jebakan bilangan Carmichael.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan uji Solovay-Strassen dengan membandingkan (a / n) mod n terhadap a^((n-1)/2) mod n dan menjelaskan batas galat 1/2 per iterasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Gagasan uji: pada prima ganjil p, Kriteria Euler menjamin (a / p) ≡ a^((p-1)/2) (mod p)</li>
<li>Penggunaan Simbol Jacobi (a / n) yang dapat dihitung tanpa memfaktorkan n</li>
<li>Teorema batas galat: untuk setiap n komposit ganjil, minimal separuh a dalam Z_n* menjadi saksi Euler</li>
<li>Peluang salah (Euler pseudoprime) turun menjadi ≤ (1/2)^k setelah k basis acak independen</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Uji Solovay-Strassen (1977) menguji keprimaan bilangan ganjil n lebih dari 2 dengan memilih basis acak a dalam [2, n - 1] dan memeriksa apakah gcd(a, n) = 1 serta a^((n-1)/2) ≡ (a / n) (mod n). Jika gagal, n dipastikan komposit. Sumber: Rosen (2011) Bab 6.2; Shoup (2009) Bab 10.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n = 561 (bilangan Carmichael), uji terhadap a = 2: Simbol Jacobi (2 / 561): 561 ≡ 1 (mod 8) → (2 / 561) = +1. Namun 2^280 mod 561 = 166 != 1 (mod 561), sehingga 2 adalah saksi Euler yang langsung menggugurkan 561!</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji n = 91 dengan a = 3. Hitung Simbol Jacobi (3 / 91) = -(91 / 3) = -(1 / 3) = -1 ≡ 90 (mod 91). Hitung 3^((91-1)/2) = 3^45 mod 91: karena 3^6 ≡ 1 (mod 91), maka 3^45 = (3^6)^7 * 3^3 ≡ 27 (mod 91). Karena 27 != 90, 91 terbukti komposit meskipun lolos uji Fermat basis 3! Latihan: Uji apakah n = 1.729 (bilangan Carmichael) lolos atau gagal uji Solovay-Strassen dengan basis a = 2 dan a = 3.</p>
<h4>Batas Cakupan</h4><p>Dalam praktik modern, Solovay-Strassen telah digantikan oleh Miller-Rabin yang lebih cepat dan memiliki batas galat lebih ketat (1/4 vs 1/2).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Simbol Jacobi (Bab 11.D) dengan perbaikan kelemahan uji Fermat (Bab 8.E).</p>
</details>
<details>
<summary><h3>C. Uji Miller-Rabin: Saksi Komposit dan Batas Galat 1/4</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan standar industri uji keprimaan probabilistik melalui pencarian akar kuadrat nontrivial dari 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan algoritma Miller-Rabin dengan dekomposisi n - 1 = d * 2^s dan membuktikan mengapa setiap bilangan komposit ganjil memiliki batas galat ≤ 1/4 per iterasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Dekomposisi n - 1 = d * 2^s dengan d ganjil</li>
<li>Kondisi saksi kuat: jika a^d != 1 (mod n) dan a^(d*2^r) != n - 1 (mod n) untuk semua 0 ≤ r kurang dari s, maka n komposit</li>
<li>Dasar teoretis: pada modulus prima, x^2 ≡ 1 (mod p) hanya punya akar +/- 1</li>
<li>Teorema Rabin (1980): paling banyak 1/4 dari {1, ..., n - 1} adalah pembohong kuat (strong liars)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Uji Miller-Rabin menulis n - 1 = d * 2^s (d ganjil) lalu memeriksa barisan kuadrat berulang mulai dari x = a^d mod n. Bila x != 1 dan x != n - 1 pada awal, lalu kuadrat berulang hingga s - 1 kali tidak pernah menyentuh n - 1, maka a adalah saksi Miller-Rabin yang membuktikan n komposit. Sumber: Cormen et al. (2022) Bab 31.8 (Teorema 31.39); Shoup (2009) Bab 10.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah k putaran independen dengan basis acak seragam, peluang bilangan komposit lolos seluruh pengujian paling besar (1/4)^k = 2^(-2k). Untuk k = 40 putaran, batas peluang salah kurang dari 2^(-80).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji n = 561 dengan a = 2. 561 - 1 = 560 = 35 * 2^4 (d = 35, s = 4). Hitung x_0 = 2^35 mod 561 = 263 (bukan 1 atau 560). Kuadratkan: x_1 = 263^2 mod 561 = 166; x_2 = 166^2 mod 561 = 67; x_3 = 67^2 mod 561 = 1! Terlihat 67^2 ≡ 1 (mod 561) padahal 67 != +/- 1 (mod 561), sehingga 561 terbukti komposit. Latihan: Lacak seluruh langkah Miller-Rabin untuk menguji n = 341 terhadap basis a = 2 dan n = 1.105 terhadap basis a = 2.</p>
<h4>Batas Cakupan</h4><p>Untuk bilangan sangat besar (lebih dari  64 bit), Miller-Rabin dengan basis acak bersifat probabilistik Monte Carlo; bila butuh kepastian absolut, diperlukan uji deterministik khusus seperti ECPP/AKS.</p>
<h4>Keterkaitan</h4><p>Menjadi komponen inti dalam pipeline generator prima pada Bab 18.B.</p>
</details>
<details>
<summary><h3>D. Uji Miller-Rabin Deterministik untuk Bilangan 64-bit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan himpunan basis deterministik berhingga yang terbukti 100% akurat untuk seluruh integer 32-bit dan 64-bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan himpunan basis deterministik minimal untuk rentang 32-bit dan 64-bit sehingga menghilangkan ketidakpastian probabilistik pada komputasi standar.</p>
<h4>Poin bahasan</h4><ul>
<li>Hubungan Extended Riemann Hypothesis (ERH) dengan batas basis deterministik O((log n)^2)</li>
<li>Hasil verifikasi komputasi eksplisit (Jaeschke, Sorenson-Webster, Sinclair)</li>
<li>Untuk seluruh integer 32-bit (kurang dari  2^32): cukup 3 basis {2, 7, 61}</li>
<li>Untuk seluruh integer 64-bit (kurang dari  2^64): cukup 7 basis {2, 325, 9375, 28178, 450775, 9780504, 1795265022} atau 12 prima pertama ≤ 37</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Meskipun Miller-Rabin secara umum bersifat probabilistik, penelitian verifikasi komputasional (Sinclair 2011; Sorenson & Webster 2015) membuktikan bahwa sekumpulan kecil basis tetap sudah cukup untuk menjamin kebenaran 100% deterministik hingga batas ukuran bit tertentu. Sumber: Sorenson & Webster (2015); Cormen et al. (2022) Bab 31.8.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan basis untuk n kurang dari 2^64: jika n kurang dari 2.047 cukup {2}; jika n kurang dari 4.759.123.141 (mencakup semua uint32) cukup {2, 7, 61}; jika n kurang dari 2^64 gunakan 7 basis Sinclair {2, 325, 9375, 28178, 450775, 9780504, 1795265022} (atau 12 prima pertama {2..37}). Pastikan melewatkan basis a jika a % n == 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengapa uji deterministik tidak menguji a ≥ n? Jika n = 7 dan basisnya {2, 7, 61}, 7 mod 7 = 0 akan menghasilkan 0^d = 0 != 1 sehingga bisa salah menolak bilangan prima 7 jika tidak dicek! Oleh sebab itu, selalu periksa `if a % n == 0: continue` atau tangani prima kecil (kurang dari  64) secara eksplisit. Latihan: Terapkan himpunan basis 32-bit {2, 7, 61} untuk memverifikasi bilangan Carmichael n = 3.215.031.751.</p>
<h4>Batas Cakupan</h4><p>Himpunan 7 atau 12 basis tersebut hanya terbukti deterministik hingga 2^64 - 1; tidak otomatis deterministik untuk bilangan 128-bit atau 512-bit.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Bab 12.C untuk implementasi pustaka integer 64-bit di Bab 18.B.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan pengecekan `if a % n == 0: continue` saat memakai basis deterministik seperti 61 atau 325 pada n kecil, sehingga prima 61 atau prima pembagi 325 (5, 13) keliru ditandai komposit.</p>
</details>
<details>
<summary><h3>E. Gambaran Konsep Uji AKS Waktu Polinomial</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan terobosan teoretis Agrawal-Kayal-Saxena (2002) yang membuktikan PRIMES berada dalam kelas P.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan gagasan identitas polinomial (X + a)^n ≡ X^n + a (mod n, X^r - 1) pada uji AKS serta mengapa Miller-Rabin tetap dipilih di praktik nyata.</p>
<h4>Poin bahasan</h4><ul>
<li>Generalisasi polinomial Teorema Kecil Fermat: (X + a)^n ≡ X^n + a (mod n) ⇔ n prima</li>
<li>Cara menghindari ledakan derajat n dengan mereduksi polinomial modulo (X^r - 1) berukuran kecil</li>
<li>Kompleksitas deterministik tak bersyarat AKS: O((log n)^(6 + epsilon)) oleh Lenstra-Pomerance</li>
<li>Alasan praktis: konstanta dan eksponen log^6 membuat AKS ribuan kali lebih lambat daripada Miller-Rabin</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma AKS (Agrawal, Kayal, Saxena, 2002) adalah uji keprimaan pertama yang bersifat deterministik, umum, tak bersyarat (tanpa asumsi ERH), dan berjalan dalam waktu polinomial terhadap jumlah bit input L = log2(n). Sumber: Shoup (2009) Bab 21.1; Cormen et al. (2022) Bab 31.8.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah inti AKS: (1) Tolak jika n = a^b (pangkat sempurna) untuk b ≥ 2; (2) Cari r terkecil dengan ord_r(n) lebih dari (log2(n))^2; (3) Uji gcd(a, n) untuk a ≤ r; (4) Uji (X + a)^n ≡ X^n + a (mod X^r - 1, n) untuk a = 1 .. floor(sqrt(phi(r)) * log2(n)).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk p = 5, ekspansi (X + 1)^5 = X^5 + 5X^4 + 10X^3 + 10X^2 + 5X + 1. Semua koefisien tengah {5, 10, 10, 5} habis dibagi 5, menyisakan X^5 + 1 (mod 5). Untuk n = 4 (komposit), (X + 1)^4 = X^4 + 4X^3 + 6X^2 + 4X + 1 ≡ X^4 + 2X^2 + 1 != X^4 + 1 (mod 4). Pada n 1024-bit, AKS membutuhkan r sekitar 10^6 dan puluhan ribu eksponensiasi polinomial, jauh lebih lambat dari 40 putaran Miller-Rabin. Latihan: Ekspansikan (X + 2)^6 mod 6 untuk mengonfirmasi secara langsung kegagalan identitas AKS pada bilangan komposit n = 6.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas arsitektur konseptual dan analisis kompleksitas perbandingan; bukti aljabar lengkap kebenaran AKS berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi transisi kontras menuju masalah faktorisasi yang jauh lebih sulit di Bab 13.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Faktorisasi Bilangan Bulat dan Akar Masalah Keras Komputasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas algoritma faktorisasi bilangan bulat mulai dari pembuktian asimetri faktorisasi vs keprimaan, metode Fermat, Pollard's rho, Pollard's p-1, hingga gagasan dasar Quadratic Sieve.</p>
<details>
<summary><h3>A. Kompleksitas Faktorisasi vs Pembuktian Keprimaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan jurang kompleksitas antara menguji keprimaan (polinomial) dan memfaktorisasi komposit (sub-eksponensial).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan masalah keputusan PRIMES dari masalah pencarian faktor prima serta menafsirkan notasi kompleksitas sub-eksponensial L_n[alpha, c].</p>
<h4>Poin bahasan</h4><ul>
<li>Mengapa algoritma Miller-Rabin/AKS membuktikan n komposit tanpa menemukan satu pun faktornya</li>
<li>Kompleksitas sub-eksponensial L_n[alpha, c] = exp((c + o(1)) * (ln n)^alpha * (ln ln n)^(1-alpha))</li>
<li>Perbandingan biaya eksponensial murni O(n^(1/4)) vs sub-eksponensial GNFS L_n[1/3, 1,923]</li>
<li>Implikasi teoretis: asimetri antara perkalian O(L^2) dan faktorisasi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Masalah faktorisasi bilangan bulat menuntut pencarian dekomposisi n = prod p_i^{e_i} dari input L = log2(n) bit. Hingga kini tidak diketahui algoritma klasik waktu polinomial untuk faktorisasi, berbeda dengan uji keprimaan yang berada di kelas P. Sumber: Cormen et al. (2022) Bab 31.9; Shoup (2009) Bab 15.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Notasi sub-eksponensial L_n[alpha, c] menginterpolasi antara polinomial (alpha = 0) dan eksponensial penuh (alpha = 1). Pollard's rho memiliki alpha = 1 (ekivalen ~n^(1/4)), Quadratic Sieve memiliki L_n[1/2, 1], sedangkan General Number Field Sieve (GNFS) memiliki L_n[1/3, (64/9)^(1/3)].</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bilangan 561 saat diuji Miller-Rabin basis 2 langsung terbukti komposit melalui 67^2 ≡ 1 (mod 561) hanya dengan menghitung pangkat, tanpa tahu bahwa 561 = 3 * 11 * 17. Namun, jika kebetulan diketahui akar nontrivial 67 != +/- 1 mod 561, maka gcd(67 - 1, 561) = gcd(66, 561) = 33 langsung membelah faktor 561! Latihan: Hitung perkiraan nilai numerik L_n[1/2, 1] dan L_n[1/3, 1.923] untuk n = 2^512 (dengan ln n ~ 354,9) lalu bandingkan skalanya terhadap sqrt(n) = 2^256.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas algoritma kuantum Shor maupun parameter panjang kunci standar industri kriptografi (yang dibahas di rumpun Kriptografi Terapan).</p>
<h4>Keterkaitan</h4><p>Menjembatani uji keprimaan Bab 12 dengan metode-metode faktorisasi spesifik pada Bab 13.B-E.</p>
</details>
<details>
<summary><h3>B. Metode Fermat dan Selisih Kuadrat untuk Faktor Berdekatan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan metode faktorisasi Fermat yang sangat cepat jika dua faktor p dan q saling berdekatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan metode selisih kuadrat Fermat n = a^2 - b^2 untuk memfaktorkan bilangan ganjil dan menjelaskan batas kondisinya.</p>
<h4>Poin bahasan</h4><ul>
<li>Identitas aljabar: n = p * q = ((p + q)/2)^2 - ((p - q)/2)^2 = a^2 - b^2</li>
<li>Pencarian inkremental mulai dari a = ceil(sqrt(n)) hingga a^2 - n menjadi kuadrat sempurna</li>
<li>Kompleksitas bergantung pada selisih |p - q|: sangat cepat bila |p - q| ≤ O(n^(1/4))</li>
<li>Percepatan dengan uji residu kuadratik modulo 16, 9, atau 5 sebelum akar kuadrat</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Metode faktorisasi Fermat menyatakan setiap bilangan ganjil n sebagai selisih dua kuadrat n = a^2 - b^2 = (a - b)(a + b) dengan mencari bilangan bulat a ≥ ceil(sqrt(n)) sedemikian hingga a^2 - n merupakan kuadrat sempurna b^2. Sumber: Rosen (2011) Bab 3.6; Knuth (1997) Seksi 4.5.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: a = isqrt(n); jika a*a == n kembalikan (a, a); a += 1; selama tidak is_perfect_square(a*a - n): a += 1; b = isqrt(a*a - n); kembalikan (a - b, a + b).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Faktorkan n = 5.959 dengan metode Fermat. sqrt(5959) ~ 77,19, jadi mulai dari a = 78. a=78: 78^2 - 5959 = 6084 - 5959 = 125 (bukan kuadrat). a=79: 6241 - 5959 = 282 (bukan). a=80: 6400 - 5959 = 441 = 21^2! Maka faktornya (80 - 21) = 59 dan (80 + 21) = 101. Hanya butuh 3 langkah! Latihan: Faktorkan n = 10.403 dan n = 805.1 menggunakan metode Fermat.</p>
<h4>Batas Cakupan</h4><p>Jika p dan q berjauhan (misal 3 * p_besar), metode Fermat jauh lebih lambat daripada pembagian percobaan.</p>
<h4>Keterkaitan</h4><p>Ide mencari kongruensi kuadrat x^2 ≡ y^2 (mod n) menjadi dasar bagi Quadratic Sieve di Bab 13.E.</p>
</details>
<details>
<summary><h3>C. Algoritma Pollard's rho dan Deteksi Siklus Floyd</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan algoritma faktorisasi Monte Carlo paling populer untuk faktor hingga ~10^20 memakai paradoks ulang tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Pollard's rho dengan fungsi iterasi f(x) = (x^2 + c) mod n, deteksi siklus Floyd, dan menjelaskan kompleksitas O(p^(1/2)) = O(n^(1/4)).</p>
<h4>Poin bahasan</h4><ul>
<li>Gagasan paradoks ulang tahun modulo faktor prima tak diketahui p | n</li>
<li>Barisan acak semu x_{i+1} = (x_i^2 + c) mod n dan deteksi tabrakan x_i ≡ x_j (mod p)</li>
<li>Penggunaan dua penunjuk (kelinci-kura-kura Floyd) agar memori tetap O(1)</li>
<li>Optimasi Brent dengan batching gcd untuk mengurangi pemanggilan Algoritma Euclidean</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Pollard's rho (1975) menemukan faktor nontrivial dari komposit n dalam waktu heuristik O(n^(1/4)) dan ruang O(1) dengan membangkitkan barisan x_{i+1} = (x_i^2 + c) mod n dan mengecek gcd(|x_{2i} - x_i|, n). Sumber: Cormen et al. (2022) Bab 31.9; Knuth (1997) Seksi 4.5.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi x = 2, y = 2, d = 1. Selama d == 1: x = (x*x + c) % n; y = (y*y + c) % n; y = (y*y + c) % n; d = gcd(abs(x - y), n). Jika d == n, ulangi dengan nilai c atau x_0 berbeda; jika 1 kurang dari d kurang dari n, kembalikan d.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Faktorkan n = 91 dengan c = 1, x_0 = 2. Iterasi 1: x = (4+1)%91 = 5; y = f(5) = 26; gcd(|5-26|, 91) = gcd(21, 91) = 7! Langsung ditemukan faktor 7 pada iterasi pertama (karena pada mod 7: x_1 = 5, x_2 = 5, sehingga 5 ≡ 5 mod 7). Latihan: Lacak algoritma Pollard's rho dengan c = 1 dan x_0 = 2 untuk memfaktorkan n = 1.387 (jika gagal, ganti c = 2).</p>
<h4>Batas Cakupan</h4><p>Berpotensi gagal (mengembalikan d = n) jika siklus modulo semua faktor prima terjadi serentak, yang diatasi dengan mengganti konstanta c != 0, -2.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Algoritma Euclidean (Bab 3) dengan analisis siklus pada fungsi modular (Bab 15.D).</p>
<h4>Kesalahan umum</h4><p>Memilih c = 0 atau c = -2 pada polinomial x^2 + c yang menghasilkan siklus degeneratif sangat pendek, atau lupa memeriksa kondisi d == n.</p>
</details>
<details>
<summary><h3>D. Metode Pollard's p-1 untuk Faktor dengan p - 1 Halus</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan serangan aljabar berbasis Teorema Kecil Fermat apabila faktor prima p memiliki nilai p - 1 yang tersusun dari prima-prima kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan bilangan B-smooth dan menerapkan algoritma Pollard's p-1 dengan eksponensiasi bertahap M = lcm(1, ..., B).</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi bilangan B-smooth: semua faktor primanya ≤ B</li>
<li>Mekanisme Teorema Kecil Fermat: jika (p - 1) | M, maka a^M ≡ 1 (mod p), sehingga p | gcd(a^M - 1, n)</li>
<li>Menghitung a^M mod n tanpa menyimpan M: iterasi basis a = a^(p_i^{e_i}) mod n untuk prima p_i ≤ B</li>
<li>Mengapa pembangkitan prima modern mensyaratkan p - 1 memiliki faktor prima besar</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Metode Pollard's p-1 (1974) adalah algoritma faktorisasi yang sangat efektif menemukan faktor prima p dari n apabila (p - 1) merupakan bilangan B-halus (B-smooth), yaitu hanya memiliki faktor prima ≤ B. Sumber: Rosen (2011) Bab 6.2; Shoup (2009) Bab 15.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur dengan batas kehalusan B: mulai a = 2. Untuk setiap prima q ≤ B: hitung pangkat maksimum q^k ≤ B; perbarui a = a^(q^k) mod n. Setiap beberapa langkah, hitung d = gcd(a - 1, n). Jika 1 kurang dari d kurang dari n, d adalah faktor nontrivial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Faktorkan n = 1.403 (= 23 * 61). Perhatikan 23 - 1 = 22 = 2 * 11 (11-halus), sedangkan 61 - 1 = 60 = 2^2 * 3 * 5 (5-halus!). Pilih B = 5. Eksponen yang terlibat: 2^2=4, 3^1=3, 5^1=5, sehingga M = 60. Mulai a = 2: a = 2^4 mod 1403 = 16; a = 16^3 mod 1403 = 4096 mod 1403 = 1290; a = 1290^5 mod 1403 = 672. Hitung gcd(672 - 1, 1403) = gcd(671, 1403) = 61! Latihan: Gunakan metode Pollard's p-1 dengan B = 7 untuk menemukan faktor dari n = 5.429.</p>
<h4>Batas Cakupan</h4><p>Jika semua faktor prima p dari n memiliki pembagi prima besar pada (p - 1), metode Pollard's p-1 tidak efektif.</p>
<h4>Keterkaitan</h4><p>Penerapan kreatif langsung dari Teorema Kecil Fermat (Bab 8) dan Saringan prima kecil (Bab 12.A).</p>
</details>
<details>
<summary><h3>E. Gagasan Dasar Quadratic Sieve dan Basis Faktor</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan prinsip kongruensi kuadrat x^2 ≡ y^2 (mod n) dan aljabar linear modulo 2 sebagai fondasi metode faktorisasi sub-eksponensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara membangun kongruensi x^2 ≡ y^2 (mod n) melalui kombinasi relasi B-smooth atas basis faktor dan eliminasi Gauss di GF(2).</p>
<h4>Poin bahasan</h4><ul>
<li>Prinsip inti: jika x^2 ≡ y^2 (mod n) dan x != +/- y (mod n), maka gcd(x - y, n) adalah faktor nontrivial</li>
<li>Pembangunan relasi kuadrat kecil: Q(x) = x^2 - n bernilai B-smooth atas basis faktor F</li>
<li>Vektor paritas eksponen modulo 2 dan pencarian dependensi linear via eliminasi Gauss di GF(2)</li>
<li>Penggunaan saringan (sieving) untuk menemukan Q(x) yang B-smooth tanpa membagi percobaan tiap x</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Quadratic Sieve (Pomerance, 1981) memfaktorkan n dengan mengumpulkan banyak pasangan (x_i, Q(x_i) = x_i^2 - n) yang B-halus, lalu mengombinasikan sebagian di antaranya sehingga eksponen setiap prima pada hasil kali Q(x_i) bernilai genap, membentuk x^2 ≡ y^2 (mod n). Sumber: Shoup (2009) Bab 15.3; Knuth (1997) Seksi 4.5.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Misalkan basis faktor F = {p_1, ..., p_k}. Setiap relasi x_i^2 ≡ prod_{j=1}^k p_j^{e_{ij}} (mod n) dipetakan ke vektor biner v_i = (e_{i1} mod 2, ..., e_{ik} mod 2). Dari k + 1 relasi, aljabar linear GF(2) menjamin adanya subset S dengan sum_{i in S} v_i = 0 (mod 2), sehingga produk Q(x_i) menjadi kuadrat sempurna y^2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 1.649, perhatikan relasi 41^2 - 1649 = 32 = 2^5; 42^2 - 1649 = 115 = 5*23; 43^2 - 1649 = 200 = 2^3 * 5^2. Kalikan relasi 1 dan 3: (41 * 43)^2 ≡ (2^5) * (2^3 * 5^2) = 2^8 * 5^2 = (2^4 * 5)^2 = 80^2 (mod 1649). Di sini x = (41 * 43) mod 1649 = 1763 mod 1649 = 114, dan y = 80. Karena 114 != +/- 80 (mod 1649), hitung gcd(114 - 80, 1649) = gcd(34, 1649) = 17! Jadi 1649 = 17 * 97. Latihan: Untuk n = 15.347, diketahui 124^2 - n = 29 = 29^1, 125^2 - n = 278 = 2*139, dan (misal diberikan dua relasi B-smooth) 128^2 - n = 1037 = 17*61; jelaskan syarat paritas eksponen yang harus dipenuhi agar dua relasi dapat dikalikan membentuk y^2.</p>
<h4>Batas Cakupan</h4><p>Hanya menjelaskan mekanisme aljabar dan contoh kecil Quadratic Sieve; implementasi penuh Multiple Polynomial QS dan GNFS berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan metode Fermat (Bab 13.B) dan menutup seluruh bahasan faktorisasi pada Bab 13.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Fungsi Hash Berbasis Aritmetika Modular dan Polinomial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aritmetika modular langsung ke struktur data dan algoritma string, mencakup hash pembagian, universal hashing Carter-Wegman, rolling hash Rabin-Karp, double hashing, serta hash multiplikatif.</p>
<details>
<summary><h3>A. Hash Pembagian h(k) = k mod m dan Pemilihan Modulus m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menganalisis pemilihan ukuran tabel hash m berdasarkan sifat keterbagian untuk menghindari pola tabrakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa m = 2^r atau m = 10^r buruk untuk fungsi hash pembagian h(k) = k mod m dan memilih bilangan prima yang jauh dari pangkat dua.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi metode pembagian: h(k) = k mod m</li>
<li>Mengapa m = 2^p hanya melihat p bit paling bawah dari kunci k</li>
<li>Masalah kunci string ASCII dengan m = 2^p - 1 (permutasi karakter bertabrakan)</li>
<li>Rekomendasi klasik: pilih m prima yang tidak dekat dengan pangkat 2 atau 10</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Metode hash pembagian memetakan kunci bilangan bulat k ke salah satu dari m slot tabel hash melalui h(k) = k mod m. Pemilihan modulus m sangat menentukan ketahanan terhadap pola keteraturan pada himpunan kunci. Sumber: Cormen et al. (2022) Bab 11.3.1; Knuth (1998) Seksi 6.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika m = 2^r - 1 dan string diinterpretasikan dalam radiks b = 2^8 = 256, karena 256^k ≡ 1 (mod 2^8 - 1), maka untuk m = 255 setiap permutasi karakter dalam string menghasilkan nilai hash yang identik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan m = 16 (2^4) dan seluruh kunci alamat memori selaras 16 byte (kelipatan 16: 0, 16, 32, 48, ...). Maka h(k) = k mod 16 selalu memetakan semua kunci ke slot 0 (tabrakan 100%). Jika m diganti menjadi prima m = 17, kunci {0, 16, 32, 48, 64} dipetakan ke {0, 16, 15, 14, 13} tanpa satu pun tabrakan! Latihan: Jika tabel hash memakai ukuran m = 31 dan kunci berupa bilangan genap kelipatan 6 (k = 6*i untuk i = 0..10), periksa apakah terjadi tabrakan dan jelaskan mengapa.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas hash non-kriptografis untuk struktur data tabel hash; fungsi hash kriptografis (SHA-2/SHA-3) dibahas di rumpun Kriptografi Terapan.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung sifat residu modulo m dari Bab 5.A.</p>
</details>
<details>
<summary><h3>B. Universal Hashing Berbasis Bilangan Prima (Carter-Wegman)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan keluarga fungsi hash universal yang menjamin peluang tabrakan ≤ 1/m bahkan terhadap input terburuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengkonstruksi keluarga fungsi hash universal h_{a,b}(k) = ((a*k + b) mod p) mod m dan membuktikan batas peluang tabrakan 1/m.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi keluarga fungsi hash H disebut universal: P(h(x) = h(y)) ≤ 1/m untuk setiap x != y</li>
<li>Konstruksi Carter-Wegman: pilih prima p lebih dari max_key, a acak di [1, p-1], b acak di [0, p-1]</li>
<li>Bukti peluang tabrakan menggunakan bijeksi pasangan (r, s) = (a*x+b, a*y+b) mod p</li>
<li>Jaminan waktu pencarian rata-rata O(1) bebas dari pola kunci musuh</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Sekumpulan fungsi hash H yang memetakan semesta kunci U ke {0, ..., m - 1} disebut universal apabila untuk setiap dua kunci berbeda x, y dalam U, banyaknya fungsi h dalam H yang memenuhi h(x) = h(y) paling banyak |H| / m. Sumber: Cormen et al. (2022) Bab 11.3.3 (Teorema 11.5).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk prima p lebih dari |U| dan m ≤ p: h_{a,b}(k) = ((a * k + b) mod p) mod m, dengan a dalam {1, ..., p-1} dan b dalam {0, ..., p-1}. Untuk x != y, sistem a*x + b ≡ r (mod p) dan a*y + b ≡ s (mod p) punya solusi tunggal (a, b) karena (x - y) punya invers mod p. Dari p(p - 1) pasangan (r != s), paling banyak p(p - 1)/m memenuhi r ≡ s (mod m).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan p = 17, m = 6, dan dipilih acak a = 3, b = 4. Untuk kunci x = 8: h(8) = ((3*8 + 4) mod 17) mod 6 = (28 mod 17) mod 6 = 11 mod 6 = 5. Untuk kunci y = 13: h(13) = ((3*13 + 4) mod 17) mod 6 = (43 mod 17) mod 6 = 9 mod 6 = 3. Peluang dua kunci berbeda bertabrakan atas semua p(p-1) = 272 pilihan (a, b) pasti ≤ 1/6. Latihan: Dengan p = 19, m = 5, a = 7, b = 11, hitung h(4) dan h(15), lalu hitung jumlah maksimum pasangan (r, s) dengan r != s mod 19 yang memenuhi r ≡ s (mod 5).</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau universal hashing kunci skalar tunggal; perluasan ke vektor/string dilakukan lewat polinomial atau penjumlahan berpasangan.</p>
<h4>Keterkaitan</h4><p>Bukti bijeksi langsung bergantung pada eksistensi invers modulo prima p dari Bab 6.A.</p>
<h4>Kesalahan umum</h4><p>Memperbolehkan nilai a = 0 dalam pemilihan acak, padahal a = 0 membuat h_{0, b}(k) = b mod m konstan sehingga peluang tabrakan menjadi 1.</p>
</details>
<details>
<summary><h3>C. Rolling Hash Polinomial Rabin-Karp pada Aritmetika Modular</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaplikasikan evaluasi polinomial modular untuk pencocokan string dalam waktu linear O(n + m).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan pembaruan hash bergeser (rolling hash) dalam O(1) per geseran jendela serta menghitung batas probabilitas tabrakan palsu (spurious hit).</p>
<h4>Poin bahasan</h4><ul>
<li>Representasi string S[0..m-1] sebagai polinomial H(S) = sum S[i] * B^(m-1-i) mod p</li>
<li>Pembaruan jendela geser O(1): buang karakter kiri S[i]*B^(m-1), geser * B, tambah S[i+m]</li>
<li>Pemilihan basis B dan modulus prima p besar (atau double-modulus untuk anti-tabrakan)</li>
<li>Penanganan hasil modulo negatif saat pengurangan S[i]*B^(m-1) mod p</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Rolling hash Rabin-Karp (1987) memetakan sub-string sepanjang m ke kelas residu modulo prima p melalui evaluasi polinomial basis B, memungkinkan komputasi hash sub-string berikutnya dalam waktu O(1) dari hash sebelumnya. Sumber: Cormen et al. (2022) Bab 32.2.</p>
<h4>Rumus &amp; prosedur</h4><p>Misalkan h = B^(m-1) mod p. Pembaruan dari posisi s ke s + 1: H_{s+1} = ((H_s - T[s] * h) * B + T[s + m]) mod p. Untuk memastikan non-negatif dalam implementasi: H_{s+1} = (((H_s - (T[s] * h) % p + p) * B + T[s + m]) % p).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan basis B = 10 dan p = 13 pada teks angka T = '31415', panjang pola m = 3. Awal '314': H_0 = 314 mod 13 = 2. Faktor h = 10^2 mod 13 = 100 mod 13 = 9. Geser ke '141': H_1 = ((2 - 3*9) * 10 + 1) mod 13 = ((-25) * 10 + 1) mod 13 = (-249) mod 13. Karena -249 = (-20)*13 + 11, maka H_1 = 11. Cek langsung: 141 mod 13 = 11! Latihan: Dengan B = 256 dan p = 101, hitung hash polinomial pola 'AB' (ASCII 65, 66) dan perbarui dengan rumus rolling hash saat jendela bergeser ke 'BC' (ASCII 66, 67).</p>
<h4>Batas Cakupan</h4><p>Pada pencarian pola, kecocokan nilai hash tetap harus diverifikasi dengan perbandingan karakter atau memakai dua modulus prima independen bila toleransi tabrakan nol tidak disyaratkan.</p>
<h4>Keterkaitan</h4><p>Menggabungkan skema Horner (Bab 1.C) dengan aritmetika penjumlahan-perkalian Z_p (Bab 5.B).</p>
</details>
<details>
<summary><h3>D. Mitigasi Tabrakan dengan Double Hashing Berbasis Modulus Prima</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan syarat koprima pada langkah probing agar tabel hash terbuka mengunjungi seluruh m slot tepat satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang fungsi probing h(k, i) = (h_1(k) + i * h_2(k)) mod m dengan syarat gcd(h_2(k), m) = 1 agar seluruh slot tabel dijamin dikunjungi.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi probing berulang: h(k, i) = (h_1(k) + i * h_2(k)) mod m untuk i = 0, ..., m - 1</li>
<li>Teorema grup siklik aditif: langkah h_2(k) menghasilkan permutasi penuh Z_m ⇔ gcd(h_2(k), m) = 1</li>
<li>Strategi praktis 1: m prima dan h_2(k) = 1 + (k mod (m - 1))</li>
<li>Strategi praktis 2: m = 2^r dan h_2(k) selalu ganjil (gcd(ganjil, 2^r) = 1)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Double hashing dalam tabel hash pengalamatan terbuka (open addressing) memakai dua fungsi hash bantu sehingga urutan probing ke-i adalah (h_1(k) + i * h_2(k)) mod m. Syarat mutlak agar tidak ada slot yang terlewat adalah gcd(h_2(k), m) = 1. Sumber: Cormen et al. (2022) Bab 11.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika m prima, setiap h_2(k) dalam {1, 2, ..., m - 1} dijamin memenuhi gcd(h_2(k), m) = 1. Cara standar menghitungnya: h_1(k) = k mod m dan h_2(k) = 1 + (k mod (m - 1)), atau h_2(k) = p' - (k mod p') untuk suatu prima p' kurang dari m.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan m = 11 (prima), h_1(k) = k mod 11, dan h_2(k) = 1 + (k mod 10). Untuk kunci k = 24: h_1(24) = 2 dan h_2(24) = 1 + 4 = 5. Urutan probing i = 0..10: 2, 7, 1, 6, 0, 5, 10, 4, 9, 3, 8 (seluruh 11 slot terpakai). Jika m = 12 (bukan prima) dan h_2(k) = 4, maka urutan probing dari 2 hanyalah {2, 6, 10, 2, ...}, melewatkan 9 slot! Latihan: Untuk m = 13 dengan h_1(k) = k mod 13 dan h_2(k) = 7 - (k mod 7), lacak 6 probe pertama untuk kunci k = 50.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas analisis faktor beban (load factor alpha) terhadap rata-rata panjang probe pada tabel hash.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung konsep generator grup aditif Z_m dan syarat koprima dari Bab 2.D.</p>
</details>
<details>
<summary><h3>E. Hash Multiplikatif dan Perbandingan Distribusi terhadap Metode Modular</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan metode pembagian modular dengan metode multiplikatif Knuth berbasis rasio emas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan hash multiplikatif h(k) = floor(m * ((k * A) mod 1)) dan versi integer bit-shift-nya serta memilih antara metode modular vs multiplikatif.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi metode multiplikatif: h(k) = floor(m * (k*A - floor(k*A))) dengan 0 kurang dari A kurang dari 1</li>
<li>Implementasi aritmetika bulat bebas float untuk m = 2^p: ((k * s) mod 2^w) geser-kanan (w - p)</li>
<li>Konstanta Knuth (rasio emas konjugat): A = (sqrt(5) - 1)/2 ~ 0,6180339887 (s = 2654435769 untuk 32-bit)</li>
<li>Perbandingan terhadap metode pembagian: fleksibilitas ukuran m = 2^p dan sensitivitas pola kunci</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Metode hash multiplikatif menggunakan konstanta pengali A (idealnya bilangan irasional seperti (sqrt(5) - 1)/2 yang diaproksimasi bilangan bulat ganjil s ~ A * 2^w) untuk mengacak bit tinggi ke posisi indeks tanpa memerlukan operasi pembagian modulo m. Sumber: Cormen et al. (2022) Bab 11.3.2; Knuth (1998) Seksi 6.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mesin w-bit (misal w = 32) dan ukuran tabel m = 2^p: h(k) = ((uint32(k) * 2654435769) & (2^32 - 1)) geser-kanan (32 - p). Nilai 2654435769 = floor(((sqrt(5) - 1) / 2) * 2^32) bersifat ganjil sehingga koprima dengan 2^32.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada skala kecil w = 8 (2^8 = 256), pilih pengali ganjil dekat 0,618 * 256 ~ 158, yakni s = 159, dan ukuran tabel m = 16 (p = 4, geser kanan 4 bit). Untuk kunci berurutan k = 1, 2, 3, 4: produk mod 256 adalah 159, 62, 221, 124; setelah `geser-kanan 4`, indeksnya adalah 9, 3, 13, 7 (tersebar merata di [0..15] alih-alih berurutan!). Latihan: Gunakan w = 8, s = 159, m = 8 (p = 3) untuk menghitung indeks hash kunci k = 10, 11, 12, 13, dan bandingkan penyebarannya terhadap h(k) = k mod 8.</p>
<h4>Batas Cakupan</h4><p>Versi bit-shift hanya optimal jika ukuran tabel m adalah pangkat dua; jika m bukan pangkat dua, pembagian modular atau universal hashing (Bab 14.B) lebih cocok.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dengan memperlihatkan keterhubungan antara pengali rasio emas dan LCG di Bab 15.A.</p>
<h4>Kesalahan umum</h4><p>Memakai konstanta pengali genap s pada operasi modulo 2^w, yang membuat bit terendah selalu nol dan mengurangi periode pemetaan.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Pembangkit Bilangan Acak Semu (PRNG) Berbasis Teori Bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar matematis pembangkit bilangan acak semu berbasis kongruensi modular, meliputi LCG dan Teorema Hull-Dobell, cacat kisi spektral, Blum-Blum-Shub, analisis siklus, serta batas entropi.</p>
<details>
<summary><h3>A. Linear Congruential Generator (LCG) dan Teorema Hull-Dobell</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan LCG dan syarat perlu-cukup agar generator mencapai periode penuh m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah parameter LCG (m, a, c) menghasilkan periode penuh m menggunakan ketiga syarat Teorema Hull-Dobell.</p>
<h4>Poin bahasan</h4><ul>
<li>Relasi rekurensi LCG: X_{n+1} = (a * X_n + c) mod m</li>
<li>Teorema Hull-Dobell (1962): periode penuh m tercapai jika dan hanya jika 3 syarat terpenuhi</li>
<li>Syarat 1: gcd(c, m) = 1; Syarat 2: setiap prima p | m juga membagi (a - 1); Syarat 3: jika 4 | m, maka 4 | (a - 1)</li>
<li>Kasus LCG multiplikatif (c = 0, Lehmer RNG): periode maksimum adalah ord_m(a) ≤ lambda(m)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Linear Congruential Generator (LCG) adalah PRNG klasik berbentuk X_{n+1} = (a * X_n + c) mod m dengan modulus m lebih dari 0, pengali 0 kurang dari a kurang dari m, inkremen 0 ≤ c kurang dari m, dan benih awal X_0. Menurut Teorema Hull-Dobell, untuk c != 0, LCG memiliki periode penuh m jika dan hanya jika: (1) gcd(c, m) = 1; (2) (a - 1) habis dibagi semua faktor prima dari m; dan (3) jika 4 | m, maka 4 | (a - 1). Sumber: Knuth (1997) Seksi 3.2.1 (Teorema A).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk modulus pangkat dua m = 2^k (k ≥ 2): syarat Hull-Dobell menyederhana menjadi c ganjil dan a ≡ 1 (mod 4). Untuk modulus prima m = p dengan c = 0 (Lehmer): periode penuh p - 1 tercapai jika dan hanya jika a adalah akar primitif modulo p.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji LCG dengan m = 16, a = 5, c = 3, X_0 = 1. Cek Hull-Dobell: (1) gcd(3, 16) = 1 (ok); (2) satu-satunya prima pembagi 16 adalah 2, dan 2 | (5 - 1 = 4) (ok); (3) 4 | 16 dan 4 | (5 - 1 = 4) (ok). Barisan X_n: 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, lalu kembali ke 1 (tepat 16 nilai!). Latihan: Periksa syarat Hull-Dobell untuk (m = 100, a = 21, c = 7) dan (m = 100, a = 11, c = 7), lalu tentukan mana yang berperiode penuh 100.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas syarat panjang periode; periode penuh tidak otomatis berarti kualitas statistik atau keacakan bitnya baik.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung sifat keterbagian, koprima, dan akar primitif (Bab 10.C) pada simulasi numerik.</p>
<h4>Kesalahan umum</h4><p>Menggunakan c = 0 pada modulus 2^k, yang membuat periode maksimum merosot menjadi paling banyak 2^(k-2) (seperempat dari m).</p>
</details>
<details>
<summary><h3>B. Kualitas Spektral LCG dan Masalah Bit Rendah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan kelemahan struktural LCG berupa pola hiperbidang (Marsaglia) dan periodisitas pendek pada bit paling tidak signifikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa bit paling rendah LCG pada modulus 2^k memiliki periode pendek serta menjelaskan implikasi Teorema Marsaglia terhadap simulasi multidimensi.</p>
<h4>Poin bahasan</h4><ul>
<li>Bukti periode bit rendah: pada m = 2^k, bit ke-j terendah hanya bergantung pada X_n mod 2^(j+1)</li>
<li>Implikasi fatal: bit ke-0 (LSB) selalu berselang-seling 0, 1, 0, 1 (periode 2!)</li>
<li>Efek kisi Marsaglia (1968): tupel berurutan (X_n, ..., X_{n+d-1}) jatuh pada paling banyak (d! * m)^(1/d) hiperbidang</li>
<li>Mitigasi praktis: membuang bit rendah (geser kanan) atau memakai varian PCG / kombinasi modulus prima</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Masalah bit rendah LCG menyatakan bahwa ketika modulus m = 2^k, sub-bilangan yang dibentuk oleh r bit paling kanan dari keluaran LCG sendiri merupakan LCG modulo 2^r, sehingga memiliki periode paling banyak 2^r yang jauh lebih pendek daripada periode total m. Sumber: Knuth (1997) Seksi 3.2.1 & 3.3.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena 2^r | 2^k untuk r ≤ k, berlaku X_{n+1} mod 2^r = ((a * (X_n mod 2^r) + c) mod 2^r). Akibatnya, untuk r = 1 (bit paritas/LSB) saat periode penuh: X_{n+1} mod 2 = (1 * X_n + 1) mod 2, sehingga paritasnya selalu bergantian ketat genap-ganjil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada LCG X_{n+1} = (5*X_n + 3) mod 16 sebelumnya: barisan bit LSB (X_n mod 2) adalah 1, 0, 1, 0, 1, 0, ... (periode 2). Barisan 2 bit terbawah (X_n mod 4) adalah 1, 0, 3, 2, 1, 0, 3, 2, ... (periode 4). Jika pemrogram memakai `rand() % 2` atau `rand() % 4` pada LCG 2^k, hasilnya deterministik dan sama sekali tidak acak! Latihan: Tunjukkan bahwa untuk LCG m = 32, a = 9, c = 5, X_0 = 2, pola 3 bit terendah X_n mod 8 berulang setiap 8 langkah meski periode totalnya 32.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perhitungan matematis uji spektral Coveyou-MacPherson pada kisi dual berdimensi tinggi secara lengkap.</p>
<h4>Keterkaitan</h4><p>Berhubungan langsung dengan cara menghindari modulo bias pada Bab 5.D.</p>
</details>
<details>
<summary><h3>C. Pembangkit Blum-Blum-Shub (BBS) Berbasis Residu Kuadratik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan pembangkit acak semu berbasis teori bilangan yang keamanannya tereduksi ke kekerasan faktorisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan konstruksi pembangkit Blum-Blum-Shub x_{i+1} = x_i^2 mod M dan syarat prima Blum p ≡ q ≡ 3 (mod 4).</p>
<h4>Poin bahasan</h4><ul>
<li>Pemilihan dua prima Blum: p ≡ 3 (mod 4) dan q ≡ 3 (mod 4), M = p * q</li>
<li>Pemilihan benih s dengan gcd(s, M) = 1, lalu x_0 = s^2 mod M</li>
<li>Iterasi x_{i+1} = x_i^2 mod M dan ekstraksi bit paritas (atau O(log log M) bit bawah)</li>
<li>Alasan memilih prima Blum: pemetaan kuadrat x → x^2 mod M bersifat permutasi pada himpunan QR_M</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Blum-Blum-Shub (BBS, 1986) adalah PRNG berbasis residu kuadratik dengan aturan x_{i+1} = x_i^2 mod M, di mana M = p * q adalah hasil kali dua bilangan prima Blum (p ≡ q ≡ 3 mod 4), dan bit keluaran diambil dari LSB x_{i+1} mod 2. Sumber: Shoup (2009) Bab 15.1; Rosen (2011) Bab 11.4.</p>
<h4>Rumus &amp; prosedur</h4><p>Sifat akses langsung (random access): nilai x_i dapat dihitung tanpa iterasi sebelumnya asalkan faktorisasi M diketahui: x_i = x_0^(2^i mod lambda(M)) mod M, dengan lambda(M) = lcm(p - 1, q - 1). Tanpa faktorisasi M, memprediksi bit berikutnya setara dengan menyelesaikan masalah residu kuadratik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pilih prima Blum p = 7 (≡ 3 mod 4) dan q = 11 (≡ 3 mod 4), sehingga M = 77. Pilih s = 3 (koprima dengan 77), x_0 = 3^2 mod 77 = 9. Langkah iterasi: x_1 = 9^2 mod 77 = 81 mod 77 = 4 (bit: 0); x_2 = 4^2 = 16 (bit: 0); x_3 = 16^2 = 256 mod 77 = 25 (bit: 1); x_4 = 25^2 = 625 mod 77 = 9 (bit: 1). Terlihat siklusnya kembali ke 9 dengan panjang 4 (membagi lambda(77)/2 = 15? Cek: ord_30(2) = 4 sehingga 2^4 ≡ 1 mod 15!). Latihan: Hitung 5 langkah pertama BBS dan barisan bit keluarannya untuk M = 19 * 23 = 437 dengan benih s = 5.</p>
<h4>Batas Cakupan</h4><p>Hanya menjelaskan sifat teoretis dan konstruksi matematis BBS; implementasi kriptografis berkecepatan tinggi dibahas di rumpun Kriptografi Terapan.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung sifat residu kuadratik modulo p ≡ 3 (mod 4) dari Bab 11.A-B.</p>
</details>
<details>
<summary><h3>D. Periodisitas dan Siklus pada Pembangkit Modular</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memodelkan fungsi iterasi berhingga f: Z_n → Z_n sebagai graf rho (buntut + siklus) dan membahas algoritma pendeteksiannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan panjang buntut (mu) dan panjang siklus (lambda) pada fungsi iterasi modular serta membandingkan deteksi siklus Floyd dan Brent.</p>
<h4>Poin bahasan</h4><ul>
<li>Struktur graf fungsional pada himpunan berhingga Z_n: selalu berbentuk huruf rho (buntut mu diikuti siklus lambda)</li>
<li>Kapan buntut mu = 0 (fungsi bijektif seperti LCG periode penuh atau BBS di QR_M)</li>
<li>Deteksi siklus Floyd (kelinci-kura-kura) dan optimasi langkah pangkat dua Brent</li>
<li>Ekspektasi panjang buntut dan siklus untuk pemetaan acak: masing-masing ~ sqrt(pi * n / 8)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk sembarang fungsi deterministik f pada himpunan berhingga S berukuran n, barisan x_{i+1} = f(x_i) pasti berulang dalam paling banyak n + 1 langkah dengan panjang pra-periode (buntut) mu ≥ 0 dan panjang periode (siklus) lambda ≥ 1 sedemikian hingga x_{i + lambda} = x_i untuk semua i ≥ mu. Sumber: Knuth (1997) Seksi 3.1 (Latihan 6-7); Cormen et al. (2022) Bab 31.9.</p>
<h4>Rumus &amp; prosedur</h4><p>Algoritma Floyd mencari mu dan lambda: (1) Gerakkan kura-kura t = f(t) dan kelinci h = f(f(h)) hingga t == h; (2) Reset t = x_0, gerakkan keduanya 1 langkah hingga t == h lagi untuk mendapat mu; (3) Biarkan t diam, gerakkan h = f(h) hingga h == t untuk mendapat lambda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tinjau fungsi kuadrat f(x) = (x^2 + 1) mod 15 dengan x_0 = 2. Barisan: x_0=2, x_1=5, x_2=11, x_3=2 (kembali ke 2, mu = 0, lambda = 3). Coba x_0 = 1: x_0=1, x_1=2, x_2=5, x_3=11, x_4=2. Di sini 1 adalah buntut (mu = 1), diikuti siklus {2, 5, 11} sepanjang lambda = 3. Latihan: Tentukan panjang buntut (mu) dan panjang siklus (lambda) untuk fungsi f(x) = (x^2 + 3) mod 16 dimulai dari x_0 = 0 dan x_0 = 1.</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis siklus fungsi deterministik satu variabel; analisis rantai Markov umum tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menyatukan analisis siklus Pollard's rho (Bab 13.C) dengan perilaku fungsi pembangkit modular (Bab 15.A-C).</p>
<h4>Kesalahan umum</h4><p>Mengira nilai pertemuan pertama t == h pada algoritma Floyd selalu merupakan titik awal siklus (mu), padahal pertemuan pertama hanya dijamin berada di dalam siklus pada indeks kelipatan lambda.</p>
</details>
<details>
<summary><h3>E. Batas Penggunaan PRNG Teoretis vs Kebutuhan Entropi Sistem</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menegaskan batasan matematis PRNG deterministik dan kriteria memilih generator sesuai kebutuhan aplikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan PRNG untuk simulasi statistik (Monte Carlo) dari pembangkit acak untuk keamanan serta mengidentifikasi risiko pemulihan state pada LCG.</p>
<h4>Poin bahasan</h4><ul>
<li>Mengapa keluaran LCG yang diamati berurutan memungkinkan rekonstruksi parameter (a, c, m) secara aljabar</li>
<li>Perbedaan PRNG non-kriptografis (LCG, Mersenne Twister) vs CSPRNG</li>
<li>Kebutuhan benih entropi fisik dari OS (/dev/urandom, getrandom) sebagai titik awal</li>
<li>Klasifikasi penggunaan: simulasi & permainan vs pengacakan kunci/token</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PRNG deterministik sepenuhnya ditentukan oleh keadaan internal (state) dan fungsi transisinya; tanpa entropi awal yang tak terduga, dua eksekusi dari benih sama selalu menghasilkan barisan identik. Sumber: Knuth (1997) Seksi 3.6; Shoup (2009) Bab 15.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Rekonstruksi modulus LCG dari 4 keluaran berturut-turut X_0, X_1, X_2, X_3: definisikan T_i = X_{i+1} - X_i. Karena T_{i+1} ≡ a * T_i (mod m), maka T_2 * T_0 - T_1^2 ≡ 0 (mod m). Dengan mengambil FPB beberapa nilai T_{i+2}*T_i - T_{i+1}^2, nilai m dan a dapat dipulihkan dengan cepat!</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui barisan keluaran LCG berturut-turut: X_0=3, X_1=10, X_2=5, X_3=14, X_4=9. Hitung selisih T_0 = 7, T_1 = -5, T_2 = 9, T_3 = -5. Hitung U_1 = T_2*T_0 - T_1^2 = 9*7 - 25 = 38; U_2 = T_3*T_1 - T_2^2 = (-5)(-5) - 81 = -56. Namun perhatikan gcd(38, 56) = 2 (atau coba cek T_2*T_0 - T_1^2 = 63 - 25 = 38? Cek: dengan m = 16, a = 5, c = 3: 3→2? Tidak, barisan 1,8,11,10,5,12 memberi T = 7, 3, -1, -5, 7 → U_1 = (-1)*7 - 9 = -16, U_2 = (-5)*3 - 1 = -16, gcd(16, 16) = 16 = m!). Latihan: Diberikan keluaran LCG X_0=2, X_1=9, X_2=16, X_3=11, X_4=4 (mod m), gunakan selisih T_i dan FPB untuk memulihkan m, a, dan c.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas desain blok sandi CSPRNG modern (ChaCha20/CTR_DRBG) secara teknis; hanya menekankan batasan PRNG teori bilangan klasik.</p>
<h4>Keterkaitan</h4><p>Menunjukkan secara konkret bagaimana Algoritma Euclidean (Bab 3) dapat membongkar parameter LCG.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Aritmetika Bilangan Besar (BigInt) dan Efisiensi Implementasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana operasi bilangan bulat ratusan hingga ribuan bit direpresentasikan dan dieksekusi di komputer, mencakup representasi limb, perkalian Karatsuba, pembagian Knuth, Barrett reduction, dan manajemen memori.</p>
<details>
<summary><h3>A. Representasi Limb Basis 2^32 atau 2^64 dan Carry Propagation</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan penyimpanan bilangan arbitrer sebagai larik kata mesin (limb) beserta algoritma penjumlahan dan pengurangan berantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merepresentasikan bilangan besar sebagai larik limb basis B = 2^w dan mengimplementasikan penjumlahan serta pengurangan dengan carry/borrow propagation dalam O(n) limb.</p>
<h4>Poin bahasan</h4><ul>
<li>Konsep limb (kata mesin) dalam urutan little-endian vs big-endian</li>
<li>Pemilihan basis B = 2^32 (untuk penjumlahan carry di 64-bit) atau B = 2^64 (dengan intrinsik/128-bit)</li>
<li>Penjumlahan berantai dengan bit carry c in {0, 1} dan pengurangan dengan borrow</li>
<li>Normalisasi array untuk membuang leading zero limbs</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Representasi BigInt berbasis limb menyimpan bilangan bulat tak-negatif X sebagai polinomial X = sum_{i=0}^{n-1} x_i * B^i di mana setiap x_i (limb) memenuhi 0 ≤ x_i kurang dari B dan B = 2^w adalah basis pangkat dua yang disesuaikan dengan lebar register CPU. Sumber: Knuth (1997) Seksi 4.3.1; Shoup (2009) Bab 3.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Penjumlahan dua bilangan n-limb: untuk i = 0..n-1: temp = x_i + y_i + carry; z_i = temp & (B - 1); carry = temp geser-kanan w. Jika di akhir carry == 1, tambahkan limb baru z_n = 1. Kompleksitas waktu dan ruang tepat O(n).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada basis B = 2^16 = 65.536 (little-endian), bilangan X = 100.000 disimpan sebagai [34464, 1] (karena 34464 + 1*65536 = 100.000) dan Y = 50.000 disimpan sebagai [50000, 0]. Penjumlahan i=0: 34464 + 50000 = 84464 → z_0 = 84464 - 65536 = 18928, carry = 1. i=1: 1 + 0 + 1 = 2, carry = 0. Hasil: [18928, 2] = 18928 + 2*65536 = 150.000. Latihan: Representasikan X = 2^33 + 15 dan Y = 2^32 - 3 dalam basis B = 2^32 (little-endian) lalu lacak proses penjumlahan dan pengurangan X - Y limb demi limb.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas representasi magnitudo bertanda (sign-magnitude); representasi komplemen dua pada BigInt ukuran dinamis tidak umum digunakan.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi struktur data bagi seluruh algoritma BigInt pada Bab 16.B-E dan Bab 18.A.</p>
</details>
<details>
<summary><h3>B. Perkalian Karatsuba dan Ambang Batas Rekursi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan algoritma divide-and-conquer Karatsuba yang menembus batas kuadratik O(n^2) menjadi O(n^1,585).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memformalkan identitas 3-perkalian Karatsuba, menghitung kompleksitasnya via Teorema Master, dan menjelaskan perlunya cutoff ambang batas rekursi.</p>
<h4>Poin bahasan</h4><ul>
<li>Pemecahan bilangan n-limb menjadi X = X_1 * B^m + X_0 dan Y = Y_1 * B^m + Y_0</li>
<li>Identitas Karatsuba: hitung hanya Z_2 = X_1*Y_1, Z_0 = X_0*Y_0, dan Z_1 = (X_1+X_0)(Y_1+Y_0) - Z_2 - Z_0</li>
<li>Rekurensi T(n) = 3*T(n/2) + O(n) menghasilkan T(n) = O(n^(log2 3)) ~ O(n^1,585)</li>
<li>Penggunaan ambang batas (cutoff, misal n ≤ 32 limb) untuk kembali ke perkalian sekolah dasar</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Karatsuba (1960) mengurangi jumlah perkalian sub-masalah ukuran separuh dari 4 menjadi 3 dengan menggantinya oleh beberapa operasi penjumlahan dan pengurangan berbiaya linear O(n). Sumber: Knuth (1997) Seksi 4.3.3; Cormen et al. (2022) Bab 30 (analog polinomial).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk m = floor(n / 2): X * Y = Z_2 * B^(2m) + Z_1 * B^m + Z_0, dengan Z_2 = X_1 * Y_1, Z_0 = X_0 * Y_0, dan Z_1 = (X_1 + X_0)*(Y_1 + Y_0) - Z_2 - Z_0. Pengurangan pada Z_1 selalu non-negatif karena X_1*Y_0 + X_0*Y_1 ≥ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kalikan X = 1234 dan Y = 5678 dalam basis B = 10, m = 2. X_1=12, X_0=34; Y_1=56, Y_0=78. Z_2 = 12*56 = 672. Z_0 = 34*78 = 2652. S_X = 12+34 = 46, S_Y = 56+78 = 134 → P = 46*134 = 6164. Maka Z_1 = 6164 - 672 - 2652 = 2840. Hasil: 672 * 10^4 + 2840 * 10^2 + 2652 = 6720000 + 284000 + 2652 = 7.006.652. Latihan: Terapkan satu tingkat perkalian Karatsuba untuk menghitung 4321 * 8765 dengan m = 2 (B = 10) dan bandingkan jumlah perkalian 2-digit yang dilakukan.</p>
<h4>Batas Cakupan</h4><p>Algoritma Toom-Cook (O(n^1,465)) dan Schönhage-Strassen / FFT (O(n log n log log n)) untuk jutaan digit hanya disinggung sebagai tingkatan di atas Karatsuba.</p>
<h4>Keterkaitan</h4><p>Mengatasi hambatan waktu perkalian O(L^2) pada implementasi eksponensiasi dan BigInt Bab 16.A.</p>
</details>
<details>
<summary><h3>C. Pembagian Panjang Knuth (Algoritma D) dan Estimasi Kuosien</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedah algoritma standar pembagian BigInt berdasar estimasi dua digit teratas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan langkah normalisasi dan koreksi kuosien pada Algoritma D Knuth sehingga setiap digit hasil bagi diperkirakan dengan galat paling banyak +2.</p>
<h4>Poin bahasan</h4><ul>
<li>Masalah estimasi digit kuosien q_hat pada pembagian multi-limb basis B</li>
<li>Langkah normalisasi D1: kalikan dividen dan pembagi dengan d = floor(B / (v_{n-1} + 1)) agar v_{n-1} ≥ B/2</li>
<li>Teorema Knuth: dengan normalisasi, q_hat = min(floor((u_{j+n}*B + u_{j+n-1}) / v_{n-1}), B - 1) memenuhi q ≤ q_hat ≤ q + 2</li>
<li>Uji koreksi cepat dengan digit kedua v_{n-2} serta langkah D6 add-back bila perkiraan terlalu besar 1</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma D Knuth membagi bilangan m+n limb U oleh n limb V (n ≥ 2) dalam basis B dengan menormalisasi pembagi sehingga limb teratasnya ≥ B/2, yang menjamin taksiran digit kuosien hanya meleset paling banyak 2 sebelum dikurangi. Sumber: Knuth (1997) Seksi 4.3.1 (Algoritma D); Shoup (2009) Bab 3.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Kondisi penyaringan sebelum perkalian penuh: setelah mendapat q_hat dan sisa r_hat = (u_{j+n}*B + u_{j+n-1}) - q_hat * v_{n-1}, selama r_hat kurang dari B dan q_hat * v_{n-2} lebih dari B * r_hat + u_{j+n-2}, turunkan q_hat -= 1 dan naikkan r_hat += v_{n-1}. Kondisi ini memangkas peluang koreksi add-back menjadi kurang dari 2/B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan basis B = 10, bagi U = 4932 oleh V = 52 (n = 2). Limb teratas v_1 = 5 ≥ 10/2 = 5 (sudah ternormalisasi). Langkah pertama pada 3 digit awal (4, 9, 3): q_hat = min(floor((4*10 + 9) / 5), 9) = 9, r_hat = 49 - 9*5 = 4 kurang dari 10. Uji digit kedua (v_0 = 2, u = 3): apakah 9*2 = 18 lebih dari 10*4 + 3 = 43? Tidak! Maka q_hat = 9 langsung tepat: 9 * 52 = 468 ≤ 493. Latihan: Gunakan langkah normalisasi dan estimasi Algoritma D dalam basis B = 10 untuk menentukan digit kuosien pertama pada pembagian 1845 oleh 29.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas Algoritma D klasik O(m * n); pembagian cepat berbasis Newton-Raphson (O(M(n))) berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa operasi pembagian jauh lebih kompleks daripada perkalian dan memotivasi Barrett reduction pada Bab 16.D.</p>
<h4>Kesalahan umum</h4><p>Melewatkan langkah normalisasi D1 sehingga q_hat bisa meleset jauh melebihi B - 1 dan merusak batas galat ≤ 2.</p>
</details>
<details>
<summary><h3>D. Barrett Reduction untuk Pembagian Modular dengan Modulus Tetap</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan cara menghitung x mod n berulang kali dengan modulus tetap n tanpa satu pun instruksi pembagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan parameter prakomputasi mu = floor(b^(2k) / n) dan menjalankan Barrett reduction untuk menggantikan pembagian dengan perkalian serta pergeseran bit.</p>
<h4>Poin bahasan</h4><ul>
<li>Motivasi: pada eksponensiasi a^e mod n, modulus n tidak berubah selama ribuan perkalian</li>
<li>Prakomputasi konstanta mu = floor(b^(2k) / n) untuk n berpanjang k digit basis b</li>
<li>Aproksimasi kuosien q_hat = floor(floor(x / b^(k-1)) * mu / b^(k+1))</li>
<li>Bukti bahwa sisa r = x - q_hat * n memenuhi 0 ≤ r kurang dari 3*n (butuh maksimal 2 pengurangan n)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Barrett reduction (1986) menghitung x mod n untuk 0 ≤ x kurang dari b^(2k) dengan mengganti pembagian oleh n menggunakan perkalian oleh konstanta prakomputasi mu = floor(b^(2k) / n) dan pergeseran digit basis b. Sumber: Shoup (2009) Bab 3.3; Knuth (1997) Seksi 4.3.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur Barrett: q_1 = x geser-kanan_b (k - 1); q_2 = q_1 * mu; q_3 = q_2 geser-kanan_b (k + 1); r_1 = x mod b^(k+1); r_2 = (q_3 * n) mod b^(k+1); r = r_1 - r_2; jika r kurang dari 0 tambah b^(k+1); selama r ≥ n: r -= n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan basis b = 10, k = 2, modulus n = 73. Nilai b^(2k) = 10^4 = 10.000, sehingga mu = floor(10000 / 73) = 136. Hitung x = 4.215 mod 73 (k-1 = 1, k+1 = 3). q_1 = floor(4215 / 10) = 421. q_2 = 421 * 136 = 57.256. q_3 = floor(57256 / 1000) = 57. r = 4215 - 57 * 73 = 4215 - 4161 = 54. Karena 54 kurang dari 73, langsung diperoleh 4215 mod 73 = 54 tanpa pernah membagi dengan 73! Latihan: Hitung konstanta mu pada basis b = 10, k = 2 untuk modulus n = 89 lalu hitung 6.500 mod 89 dengan Barrett reduction.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk input x kurang dari b^(2k) (yaitu hasil kali dua bilangan kurang dari n); jika x lebih besar, perlu dipecah terlebih dahulu.</p>
<h4>Keterkaitan</h4><p>Menjadi alternatif utama bagi Montgomery reduction (Bab 5.F) karena bekerja langsung pada domain standar tanpa konversi domain, dan diuji pada Bab 18.D.</p>
</details>
<details>
<summary><h3>E. Manajemen Memori dan Kompleksitas Konstanta Tersembunyi pada BigInt</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas dampak alokasi heap, copy-on-write, dan lokalitas cache terhadap kinerja nyata pustaka BigInt.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber overhead konstanta tersembunyi pada implementasi BigInt dan menerapkan strategi pengurangan alokasi memori.</p>
<h4>Poin bahasan</h4><ul>
<li>Mengapa operasi O(n) dengan alokasi heap dinamis per langkah bisa jauh lebih lambat dari O(n^2) in-place</li>
<li>Small Buffer Optimization (SBO): menyimpan bilangan ≤ 128/256 bit langsung di stack tanpa malloc</li>
<li>Penggunaan ulang buffer sementara (scratchpad) pada loop eksponensiasi dan EEA</li>
<li>Aspek keamanan pembersihan memori (zeroing) jika nilai sensitif ditangani</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Konstanta tersembunyi pada BigInt mencakup biaya alokasi memori dinamis, penyalinan vektor limb, dan cache miss yang tidak tampak pada notasi Big-O asimtotik namun mendominasi waktu eksekusi pada ukuran ratusan bit. Sumber: Shoup (2009) Bab 3.1; Knuth (1997) Seksi 4.3.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada loop Square-and-Multiply 1024-bit (n = 16 limb 64-bit), dibutuhkan ~1.500 perkalian dan ~1.500 reduksi modular. Jika tiap operasi mengalokasikan 2 objek heap baru, terjadi ~6.000 pemanggilan allocator; memakai 3 buffer scratchpad tetap menekan alokasi heap menjadi 0 selama loop.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Implementasi BigInt naif `res = (res * base) % mod` dalam Python atau C++ tanpa move/buffer reuse menciptakan objek sementara di setiap iterasi. Dengan menyediakan buffer `tmp[2*N]` yang dialokasikan satu kali sebelum loop eksponensiasi dan melakukan `mul_into(tmp, res, base); barrett_into(res, tmp, mod)`, latensi dapat turun 3x-10x pada ukuran 512-2048 bit. Latihan: Hitung total alokasi memori (dalam byte) yang dihemat oleh strategi 3-buffer scratchpad untuk 100 kali eksponensiasi 2048-bit (32 limb 64-bit) dengan rata-rata 1.536 operasi kuadrat+kali.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas implementasi SIMD (AVX2/AVX-512) atau assembly spesifik arsitektur CPU tertentu.</p>
<h4>Keterkaitan</h4><p>Menjembatani teori BigInt (Bab 16.A-D) ke implementasi nyata pada Bab 18.A dan benchmark Bab 18.D.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Fondasi Matematis untuk Komputasi Aman dan Verifikasi Integritas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan aplikasi teori bilangan pada fondasi fungsi satu arah, Masalah Logaritma Diskret, sistem cek digit non-kriptografis (Luhn, Verhoeff, ISBN), kode koreksi kesalahan Reed-Solomon sederhana di GF(p), serta batas tegas menuju kriptografi terapan.</p>
<details>
<summary><h3>A. Fungsi Satu Arah Berbasis Eksponensiasi Modular</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan konsep fungsi satu arah (one-way function) secara matematis menggunakan asimetri antara perpangkatan modular dan pembalikannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memformalkan definisi fungsi satu arah dan menjelaskan dua kandidat klasik dari teori bilangan: eksponensiasi modular prima dan perkalian dua prima besar.</p>
<h4>Poin bahasan</h4><ul>
<li>Definisi konseptual fungsi satu arah: mudah dihitung O(L^3), sulit dibalik secara komputasi</li>
<li>Kandidat 1: f(x) = g^x mod p (mudah via Square-and-Multiply, inversnya adalah DLP)</li>
<li>Kandidat 2: f(p, q) = p * q untuk prima besar p, q (inversnya adalah faktorisasi)</li>
<li>Konsep fungsi pintu jebakan (trapdoor) secara abstrak dengan informasi tambahan phi(n)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi satu arah (one-way function) secara komputasional adalah fungsi f yang dapat dievaluasi dalam waktu polinomial terhadap panjang input L, namun untuk input acak, membalikkan nilai y = f(x) membutuhkan waktu super-polinomial bagi setiap algoritma probabilistik efisien. Sumber: Cormen et al. (2022) Bab 31.7; Shoup (2009) Bab 15.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada fungsi pangkat f_e(x) = x^e mod n dengan n = p * q: arah maju membutuhkan O((log n)^3) operasi bit untuk sembarang e. Pembalikan x = y^d mod n mudah dilakukan HANYA bila eksponen invers d = e^(-1) mod phi(n) diketahui (informasi trapdoor phi(n) = (p-1)(q-1)).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk n = 77 (p=7, q=11, phi(77)=60) dan e = 7, menghitung y = 13^7 mod 77 hanya perlu beberapa kali kuadrat: 13^2=15, 13^4=71, 13^7 = 13*15*71 mod 77 = 62. Tanpa mengetahui 77 = 7*11, membalikkan x^7 ≡ 62 (mod 77) sulit; dengan phi(77) = 60, diperoleh d = 7^(-1) mod 60 = 43, dan 62^43 mod 77 = 13! Latihan: Verifikasi pasangan trapdoor untuk n = 143 (p=11, q=13), e = 17: tentukan d = e^(-1) mod phi(143) lalu hitung y = 9^17 mod 143 dan buktikan y^d mod 143 = 9.</p>
<h4>Batas Cakupan</h4><p>Hanya mengulas struktur matematis fungsi satu arah dan trapdoor; tidak membahas skema padding (OAEP/PSS), manajemen kunci, atau protokol RSA.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Teorema Euler (Bab 9.D) dan faktorisasi (Bab 13.A) ke konsep teoretis komputasi aman.</p>
</details>
<details>
<summary><h3>B. Masalah Logaritma Diskret (DLP) sebagai Fondasi Teoretis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan Masalah Logaritma Diskret pada grup siklik Z_p* dan algoritma penyerangnya pada p kecil-menengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memformalkan DLP dalam Z_p*, menerapkan algoritma Baby-Step Giant-Step (BSGS) berwaktu O(sqrt(p)), dan menjelaskan syarat Pohlig-Hellman.</p>
<h4>Poin bahasan</h4><ul>
<li>Formulasi DLP: diberikan prima p, generator g, dan h di Z_p*, cari x di [0, p-2] dengan g^x ≡ h (mod p)</li>
<li>Algoritma Baby-Step Giant-Step (Shanks): tukar waktu dengan ruang menjadi O(sqrt(p))</li>
<li>Gagasan Pohlig-Hellman: jika p - 1 B-smooth, DLP terpecah lewat CRT ke subgrup prima kecil</li>
<li>Mengapa safe prime p = 2q + 1 mencegah serangan Pohlig-Hellman</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Logaritma Diskret (Discrete Logarithm Problem / DLP) pada Z_p* adalah pencarian eksponen x in [0, p - 2] yang memenuhi g^x ≡ h (mod p) dengan g akar primitif modulo p. Algoritma Baby-Step Giant-Step menyelesaikannya dalam waktu dan memori O(sqrt(p)). Sumber: Shoup (2009) Bab 11.2.</p>
<h4>Rumus &amp; prosedur</h4><p>BSGS: misal m = ceil(sqrt(p - 1)), tulis x = i*m + j dengan 0 ≤ i, j kurang dari m. Maka g^(i*m + j) ≡ h (mod p) ⇔ h * (g^(-m))^i ≡ g^j (mod p). Simpan tabel (g^j mod p → j) untuk j = 0..m-1 (baby steps), lalu iterasi i = 0..m-1 mencari tabrakan dengan h * (g^(-m))^i (giant steps).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan 3^x ≡ 13 (mod 17) dengan BSGS. Orde grup p - 1 = 16, m = ceil(sqrt(16)) = 4. Baby steps (3^j mod 17 untuk j=0..3): j=0 → 1, j=1 → 3, j=2 → 9, j=3 → 10. Hitung 3^(-4) mod 17: 3^4 = 81 ≡ 13, 13^(-1) mod 17 = 4 (13*4 = 52 ≡ 1). Giant steps (13 * 4^i mod 17): i=0 → 13 (tidak di tabel); i=1 → 13*4 = 52 ≡ 1! Ketemu j=0 saat i=1 → x = 1*4 + 0 = 4. Cek: 3^4 = 81 ≡ 13 (mod 17). Latihan: Terapkan BSGS untuk menyelesaikan 2^x ≡ 22 (mod 29) dengan m = 6.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau DLP pada Z_p* serta metode BSGS/Pohlig-Hellman; varian Index Calculus dan protokol pertukaran kunci/tanda tangan dibahas di rumpun Kriptografi Terapan.</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep indeks dari Bab 10.E ke konteks algoritma pencarian kompleksitas sub-eksponensial.</p>
<h4>Kesalahan umum</h4><p>Memilih m lebih kecil dari sqrt(p - 1) atau salah menghitung invers g^(-m) mod p pada langkah giant step.</p>
</details>
<details>
<summary><h3>C. Sistem Cek Digit Luhn, Verhoeff, dan ISBN Berbasis Aritmetika Modular</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan sistem deteksi galat industri berbasis modulo 10, grup dihedral D_5, dan modulo 11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dan memvalidasi digit periksa menggunakan algoritma Luhn (mod 10), ISBN-13 (mod 10), dan menjelaskan keunggulan grup D_5 pada Verhoeff.</p>
<h4>Poin bahasan</h4><ul>
<li>Algoritma Luhn (mod 10) pada kartu kredit/IMEI: penggandaan posisi genap dengan lipat digit lebih dari 9</li>
<li>Kelemahan Luhn: tidak mendeteksi transposisi 09 kurang dari → 90 karena 2*9 - 9 = 9 ≡ 9</li>
<li>ISBN-13 dengan bobot bergantian 1 dan 3 modulo 10 serta batasannya pada transposisi tertentu</li>
<li>Algoritma Verhoeff (1969) berbasis grup dihedral D_5 berorde 10 yang menangkap 100% galat tunggal dan transposisi</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Luhn (mod 10) memvalidasi nomor identifikasi dengan menggandakan setiap digit kedua dari kanan (jika ≥ 10, kurangi 9), menjumlahkan seluruh digit, dan memeriksa hasil modulo 10 == 0. Algoritma Verhoeff memakai operasi non-komutatif grup dihedral D_5 sehingga kebal terhadap seluruh transposisi bersebelahan. Sumber: Rosen (2011) Bab 4.5.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk ISBN-13 (digit d_1..d_13): sum_{i=1}^{13} w_i * d_i ≡ 0 (mod 10) dengan w_i = 1 jika i ganjil dan w_i = 3 jika i genap. Untuk transposisi d_i kurang dari → d_{i+1}, selisih jumlah adalah +/- 2*(d_i - d_{i+1}), yang gagal terdeteksi jika |d_i - d_{i+1}| = 5 (karena 2*5 = 10 ≡ 0 mod 10).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji Luhn pada 79927398713 (11 digit, kanan ke kiri d_11..d_1). Dari kanan: 3, 1*2=2, 7, 8*2=16→7, 9, 3*2=6, 7, 2*2=4, 9, 9*2=18→9, 7. Jumlah: 3+2+7+7+9+6+7+4+9+9+7 = 70 ≡ 0 (mod 10) → valid. Cek kelemahan transposisi 09 vs 90: kedua digit memberi kontribusi 0+9 = 9 vs 9*2-9 + 0 = 9! Latihan: Hitung digit periksa ke-13 untuk awalan ISBN-13 978-0-306-40615-? dan berikan satu contoh pasangan digit yang transposisi bersebelahannya lolos validasi ISBN-13.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas skema deteksi galat ketidaksengajaan berbasis aritmetika modular; keamanan terhadap pemalsuan disengaja bukan tujuan algoritma cek digit.</p>
<h4>Keterkaitan</h4><p>Memperluas contoh awal ISBN-10 dari Bab 1.F ke skema industri modern.</p>
</details>
<details>
<summary><h3>D. Kode Koreksi Kesalahan Reed-Solomon Sederhana pada GF(p)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan cara kerja kode koreksi kesalahan lewat evaluasi polinomial dan interpolasi Lagrange di lapangan prima Z_p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyandikan k simbol pesan menjadi n simbol sandi lewat polinomial berderajat kurang dari k di Z_p dan merekonstruksi pesan yang rusak menggunakan interpolasi Lagrange.</p>
<h4>Poin bahasan</h4><ul>
<li>Representasi k simbol pesan m_0, ..., m_{k-1} sebagai koefisien polinomial P(x) mod p</li>
<li>Penyandian oversampling: evaluasi n titik (x_i, P(x_i) mod p) dengan n lebih dari k</li>
<li>Teorema ketunggalan polinomial: sembarang k titik bebas galat cukup untuk memulihkan P(x)</li>
<li>Kapasitas koreksi: dapat memulihkan hingga e penghapusan (erasures) jika n - e ≥ k, atau floor((n - k)/2) galat tak diketahui</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kode Reed-Solomon di atas lapangan prima berhingga GF(p) = Z_p menyandikan vektor pesan sepanjang k sebagai evaluasi polinomial berderajat ≤ k - 1 pada n titik berbeda di Z_p (dengan k kurang dari n ≤ p), memanfaatkan fakta bahwa polinomial derajat kurang dari k ditentukan secara unik oleh k titik mana pun. Sumber: Shoup (2009) Bab 17.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Interpolasi Lagrange modulo prima p dari k titik (x_0, y_0), ..., (x_{k-1}, y_{k-1}): P(x) = sum_{i=0}^{k-1} y_i * prod_{j != i} (x - x_j) * ((x_i - x_j)^(-1) mod p) mod p.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan p = 11, k = 2 (pesan m_0 = 3, m_1 = 5 → P(x) = 3 + 5x mod 11), dan n = 4 titik evaluasi x = {1, 2, 3, 4}: y = {8, 2, 7, 1} mod 11. Misalkan titik x=2 dan x=4 hilang (2 erasures), tersisa (1, 8) dan (3, 7). Lagrange: P(x) = 8*(x - 3)*(1 - 3)^(-1) + 7*(x - 1)*(3 - 1)^(-1) mod 11. Karena (-2)^(-1) ≡ 5 (mod 11) dan 2^(-1) ≡ 6 (mod 11): P(x) = 8*5*(x - 3) + 7*6*(x - 1) = 40(x - 3) + 42(x - 1) ≡ 7(x - 3) + 9(x - 1) = 16x - 30 ≡ 5x + 3 (mod 11). Pesan (3, 5) pulih utuh! Latihan: Pada GF(13) dengan k = 2, jika diterima dua titik sah (2, 9) dan (5, 3), gunakan interpolasi Lagrange modulo 13 untuk memulihkan P(x) lalu hitung nilai pada x = 1 dan x = 4.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau Reed-Solomon atas lapangan prima GF(p) dan pemulihan erasure; algoritma decoder galat Berlekamp-Welch pada GF(2^m) berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan sifat lapangan Z_p dan invers modular (Bab 6.B) serta terkait dengan proyek CRT toleran galat di Bab 18.C.</p>
</details>
<details>
<summary><h3>E. Pemetaan Batas antara Fondasi Teori Bilangan dan Implementasi Kriptografi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menegaskan garis pemisah antara fondasi matematika murni di buku ini dan rekayasa keamanan kriptografi di rumpun terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kebenaran fungsional algoritma teori bilangan dari syarat ketahanan serangan nyata pada sistem kriptografi.</p>
<h4>Poin bahasan</h4><ul>
<li>Perbedaan kebenaran matematis vs keamanan implementasi (timing attack, cache side-channel)</li>
<li>Mengapa algoritma eksponensiasi cepat dasar (Bab 5.C) bocor informasi bit eksponen lewat waktu eksekusi</li>
<li>Kebutuhan protokol padding, CSPRNG bersertifikat, dan verifikasi parameter standar pada aplikasi keamanan</li>
<li>Peta lanjutan ke Buku 13-18 pada rumpun Kriptografi Terapan dan Keamanan Data</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Batas cakupan rekayasa menetapkan bahwa kebenaran aljabar suatu primitif (misal menghitung x^e mod n atau invers modular) merupakan prasyarat yang perlu namun belum cukup untuk menjamin keamanan sistem terhadap penyerang aktif atau serangan saluran samping. Sumber: Shoup (2009) Bab 15.1.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh kebocoran waktu: pada algoritma Square-and-Multiply standar, operasi perkalian `res = (res * base) % n` hanya dijalankan saat bit eksponen ke-i bernilai 1. Jumlah total perkalian mengungkapkan bobot Hamming eksponen, dan fluktuasi konsumsi daya/waktu tiap iterasi dapat membocorkan seluruh bit eksponen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Seorang pengembang menulis sendiri fungsi `pow_mod(m, d, n)` menggunakan loop standar Bab 5.C dan memilih prima 512-bit tanpa safe-prime atau padding untuk melindungi data sensitif. Meski secara uji unit matematis nilainya 100% akurat, implementasi tersebut rentan terhadap serangan timing dan serangan struktural aljabar. Karena itu, fungsi teori bilangan di buku ini ditujukan untuk fondasi algoritmik, simulasi, hashing, dan struktur data; sementara implementasi pengamanan data wajib merujuk pustaka teraudit dan rumpun Kriptografi Terapan. Latihan: Identifikasi tiga perbedaan arsitektural antara pustaka BigInt untuk tujuan komputasi matematis umum dengan pustaka BigInt konstan-waktu untuk kebutuhan keamanan.</p>
<h4>Batas Cakupan</h4><p>Sesuai batas cakupan buku, tidak membahas detail konstruksi sandi simetris/asimetris, tanda tangan digital, atau protokol jaringan aman.</p>
<h4>Keterkaitan</h4><p>Menegaskan kembali Batas Cakupan buku di awal berkas sekaligus menutup materi teoretis sebelum proyek integrasi di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memakai kode tutorial teori bilangan (seperti Miller-Rabin dengan `random.randint` non-kriptografis atau Square-and-Multiply bercabang) langsung ke sistem produksi keamanan.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Proyek Integrasi dan Studi Kasus Komputasi Modular</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep dari Bab 1 hingga Bab 17 ke dalam empat proyek dan studi kasus rekayasa komputasi modular beserta daftar periksa verifikasi kebenaran.</p>
<details>
<summary><h3>A. Perancangan Pustaka BigInt Modular dan Uji Unit Properti Aljabar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merancang arsitektur modul BigInt modular beserta strategi pengujian berbasis sifat aljabar (property-based testing).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang antarmuka pustaka BigInt modular yang bersih dan menyusun uji unit berbasis identitas aljabar untuk memverifikasi kebenaran seluruh operasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Desain API inti: add_mod, sub_mod, mul_mod, pow_mod, gcd, extended_gcd, inv_mod</li>
<li>Penanganan kasus tepi standar: n = 1, eksponen 0 (0^0 mod n = 1 untuk n lebih dari 1), bilangan negatif</li>
<li>Property-based testing: memverifikasi a*x + b*y == d, (a*a^(-1)) % n == 1, dan konsistensi Fermat/Euler</li>
<li>Pengujian silang (differential testing) terhadap implementasi referensi presisi tak terbatas (misal Python int)</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Property-based testing dalam komputasi aljabar memvalidasi implementasi dengan membangkitkan ribuan input acak (termasuk kasus tepi 0, 1, pangkat dua, dan prima) lalu memeriksa apakah invarian matematis seperti Identitas Bézout dan hukum asosiatif selalu terpenuhi. Sumber: Shoup (2009) Bab 3.1-3.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar invarian uji otomatis: (1) gcd(a, b) == gcd(b, a); (2) d == a*x + b*y dan a % d == 0 dan b % d == 0; (3) (a * inv_mod(a, n)) % n == 1; (4) pow_mod(a, e1 + e2, n) == (pow_mod(a, e1, n) * pow_mod(a, e2, n)) % n.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat menguji fungsi `pow_mod(0, 0, n)`, konvensi komputasi aljabar menetapkan `pow_mod(0, 0, 1) = 0` dan `pow_mod(0, 0, n) = 1` untuk n ≥ 2 (konsisten dengan `pow(0, 0, n)` di Python). Jika sebuah fungsi lupa menormalkan hasil awal `res = 1 % n`, maka `pow_mod(5, 0, 1)` akan keliru mengembalikan 1 alih-alih 0. Latihan: Rancang 6 kasus uji tepi (edge cases) beserta keluaran eksak yang diharapkan untuk menguji fungsi `inv_mod(a, n)` dan `crt_solve(remainders, moduli)`.</p>
<h4>Batas Cakupan</h4><p>Fokus pada verifikasi kebenaran fungsional dan kasus tepi API BigInt; optimasi tingkat assembler CPU tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3, 4, 5, 6, dan 16 dalam satu desain perangkat lunak terstruktur.</p>
<h4>Kesalahan umum</h4><p>Hanya menulis 2-3 contoh angka positif kecil pada unit test, sehingga bug pada input 0, angka negatif, atau modulus n = 1 lolos ke produksi.</p>
</details>
<details>
<summary><h3>B. Implementasi Pipeline Generator Prima Acak 64-bit dan 128-bit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memadukan saringan prima kecil, roda kandidat ganjil, dan uji Miller-Rabin menjadi generator prima yang cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun pipeline pembangkitan bilangan prima 64-bit dan 128-bit serta menganalisis kontribusi percepatan dari tahap pra-saringan prima kecil.</p>
<h4>Poin bahasan</h4><ul>
<li>Pembangkitan kandidat acak k-bit dengan set bit MSB (menjamin ukuran bit tepat) dan bit LSB = 1 (ganjil)</li>
<li>Tahap 1 (Pra-saringan cepat): uji pembagian atau pembaruan sisa modulo prima kecil ≤ 257 (menolak lebih dari 80% komposit!)</li>
<li>Tahap 2: uji Miller-Rabin deterministik (untuk 64-bit) atau 40 putaran acak (untuk 128-bit)</li>
<li>Optimasi incremental search: uji n, n+2, n+4 sambil memperbarui tabel sisa mod prima kecil tanpa pembagian penuh</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pipeline generator prima menyaring kandidat bilangan acak secara bertingkat: mengeliminasi mayoritas komposit dengan pembagian prima kecil berbiaya O(L) sebelum menjalankan uji eksponensiasi Miller-Rabin berbiaya O(L^3). Sumber: Knuth (1997) Seksi 4.5.4; Cormen et al. (2022) Bab 31.8.</p>
<h4>Rumus &amp; prosedur</h4><p>Fraksi bilangan ganjil yang lolos dari uji keterbagian prima-prima kecil {3, 5, ..., P} diberikan oleh prod_{3 ≤ p ≤ P} (1 - 1/p). Untuk P = 53, produknya sekitar 0,256, artinya ~74,4% kandidat ganjil langsung gugur tanpa perlu satu pun panggilan Miller-Rabin!</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mencari prima 64-bit, rata-rata jarak antarprima adalah ln(2^64) ~ 44,36 (~22 bilangan ganjil). Dengan pra-saringan prima ≤ 100, dari 22 kandidat ganjil, hanya sekitar 4-5 kandidat yang perlu masuk ke tahap 7 basis Miller-Rabin deterministik, menekan total waktu eksekusi ke orde puluhan mikrodetik. Latihan: Hitung persentase kandidat ganjil yang berhasil disaring oleh himpunan prima kecil {3, 5, 7, 11, 13, 17, 19} sebelum memasuki uji Miller-Rabin.</p>
<h4>Batas Cakupan</h4><p>Penggunaan untuk simulasi atau pembangkitan tabel hash/parameter; bila digunakan untuk pembangkitan kunci keamanan, sumber acak wajib memakai CSPRNG sistem.</p>
<h4>Keterkaitan</h4><p>Menyatukan kepadatan prima (Bab 1.D), pemetaan bebas bias (Bab 5.D), dan Miller-Rabin (Bab 12.C-D).</p>
</details>
<details>
<summary><h3>C. Studi Kasus Rekonstruksi Data Berbasis CRT Bertoleransi Galat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan aplikasi CRT sebagai Redundant Residue Number System (RRNS) yang mampu mendeteksi dan mengoreksi korupsi data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang sistem Redundant CRT dengan k modulus data dan r modulus redundan serta merekonstruksi pesan asli meski terjadi kerusakan residu.</p>
<h4>Poin bahasan</h4><ul>
<li>Konsep Redundant Residue Number System (RRNS): pesan X kurang dari M = prod_{i=1}^k m_i</li>
<li>Penambahan r modulus redundan m_{k+1} kurang dari ... kurang dari m_{k+r} yang semuanya koprima berpasangan</li>
<li>Deteksi galat: jika hasil rekonstruksi seluruh k + r modulus menghasilkan X_total ≥ M, pasti terjadi korupsi</li>
<li>Koreksi 1 galat dengan syarat r ≥ 2: menguji subset (k + r - 1) modulus yang menghasilkan X_sub kurang dari M</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Redundant CRT (atau kode CRT) mengkodekan bilangan bulat X in [0, M - 1] menjadi vektor residu (x_1, ..., x_{k+r}) modulo m_1 kurang dari ... kurang dari m_{k+r}. Jika r ≥ 2 modulus redundan ditambahkan, sistem mampu mendeteksi hingga 2 galat atau mengoreksi tepat 1 galat residu. Sumber: Knuth (1997) Seksi 4.3.2; Shoup (2009) Bab 2.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat pemulihan unik dari 1 galat (dengan k modulus dasar dan r = 2 modulus redundan m_{k+1}, m_{k+2} lebih dari m_k): produk k modulus terkecil adalah M, sehingga membuang sembarang 1 modulus yang rusak menyisakan (k + 1) modulus dengan produk ≥ M * m_{k+1} lebih dari M. Jika hanya 1 residu rusak, tepat satu subset berukuran k + 1 menghasilkan solusi CRT kurang dari M.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pilih modulus data m_1 = 3, m_2 = 5 (M = 15, pesan X dalam [0..14]) dan 2 modulus redundan m_3 = 7, m_4 = 11. Pesan X = 13 dikodekan menjadi (13 mod 3, 13 mod 5, 13 mod 7, 13 mod 11) = (1, 3, 6, 2). Misal residu ke-2 rusak dari 3 menjadi 0 sehingga diterima (1, 0, 6, 2). Rekonstruksi memakai seluruh 4 modulus memberi X_total = 1126 ≥ 15 (galat terdeteksi!). Menguji membuang tiap posisi: membuang posisi 2 memberi sistem x≡1(3), x≡6(7), x≡2(11) → produk 231, solusi X_sub = 13 kurang dari 15! Membuang posisi lain memberi hasil ≥ 15 (misal buang posisi 1: 110; buang posisi 3: 55; buang posisi 4: 90). Jadi X = 13 pulih akurat! Latihan: Dengan modulus data (5, 7) (M = 35) dan modulus redundan (11, 13), sandikan pesan X = 29, rusak residu ketiga sebanyak +2, lalu lakukan deteksi dan pemulihan nilai X = 29.</p>
<h4>Batas Cakupan</h4><p>Studi kasus berfokus pada koreksi 1 residu rusak dengan pencarian subset; algoritma koreksi banyak galat berbasis aproksimasi kisi berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan CRT (Bab 7.B-C) dengan gagasan kode koreksi kesalahan Reed-Solomon (Bab 17.D).</p>
</details>
<details>
<summary><h3>D. Analisis Benchmark FPB Klasik vs Stein dan Reduksi Barrett vs Montgomery</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memandu perancangan eksperimen pengukuran kinerja (benchmark) antaralgoritma teori bilangan pada berbagai ukuran bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang benchmark yang adil untuk membandingkan FPB Euclidean klasik vs Stein serta reduksi Barrett vs Montgomery pada rentang 64-bit hingga 4096-bit.</p>
<h4>Poin bahasan</h4><ul>
<li>Metodologi benchmark: pemanasan cache (warm-up), isolasi input acak vs terburuk (Fibonacci), pengukuran median & persentil</li>
<li>Perbandingan FPB 64-bit: Stein unggul karena meniadakan instruksi DIV CPU yang berlatensi 15-40 siklus</li>
<li>Perbandingan FPB BigInt ribuan bit: Lehmer/Euclidean klasik bisa mengimbangi Stein bila kuosien dihitung pada kata teratas</li>
<li>Titik impas (break-even point) Montgomery vs Barrett: Montgomery unggul pada eksponensiasi berantai (≥ 4-8 perkalian), Barrett unggul pada reduksi tunggal</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Titik impas (break-even point) dalam benchmark komputasi modular adalah jumlah minimum operasi berturut-turut di mana biaya konversi masuk dan keluar domain Montgomery menjadi lebih kecil daripada total penghematan per perkaliannya dibandingkan Barrett reduction. Sumber: Knuth (1997) Seksi 4.5.2; Shoup (2009) Bab 3.3.</p>
<h4>Rumus &amp; prosedur</h4><p>Model biaya sederhana: misalkan biaya 1 reduksi Barrett adalah C_B, biaya 1 REDC Montgomery adalah C_M (dengan C_M kurang dari C_B), dan biaya konversi domain (masuk + keluar) adalah C_conv. Montgomery lebih cepat untuk k perkalian modular jika k * C_M + C_conv kurang dari k * C_B, yakni k lebih dari C_conv / (C_B - C_M).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika pada ukuran 1024-bit satu kali konversi masuk+keluar Montgomery menghabiskan waktu setara 2,4 kali REDC (C_conv = 2,4), sementara C_B = 1,35 dan C_M = 1,00, maka titik impasnya adalah k lebih dari 2,4 / (1,35 - 1,00) = 2,4 / 0,35 ~ 6,86 perkalian. Jadi untuk menghitung satu kali (a * b) mod n, Barrett lebih cepat; namun untuk eksponensiasi 1024-bit (~1.500 perkalian), Montgomery jauh lebih unggul! Latihan: Jika hasil pengukuran menunjukkan C_B = 120 ns, C_M = 85 ns, dan total konversi domain Montgomery C_conv = 280 ns, hitung berapa jumlah minimum perkalian modular berantai agar Montgomery mulai mengungguli Barrett.</p>
<h4>Batas Cakupan</h4><p>Angka latensi absolut sangat bergantung pada arsitektur prosesor, kompilator, dan kualitas kode; fokus diarahkan pada metodologi dan rasio relatif.</p>
<h4>Keterkaitan</h4><p>Menyintesis Bab 3.A, Bab 3.E, Bab 5.F, dan Bab 16.D dalam evaluasi empiris.</p>
<h4>Kesalahan umum</h4><p>Melakukan benchmark hanya pada 1 pasangan angka tetap (sehingga branch predictor CPU menghafal pola) atau membandingkan satu kali perkalian di dalam domain Montgomery tanpa menghitung biaya konversi.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Verifikasi Kebenaran dan Keandalan Modul Teori Bilangan</h3></summary>
<p><strong>Catatan:</strong> Subbab penutup ini merangkum daftar periksa rekayasa sebelum modul komputasi modular dan teori bilangan dinyatakan siap pakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit modul teori bilangan secara menyeluruh terhadap risiko integer overflow, kasus batas nol/negatif, kegagalan syarat koprima, serta kesesuaian cakupan.</p>
<h4>Poin bahasan</h4><ul>
<li>Audit batas tipe data: cek potensi overflow pada (a + b), (a * b), dan lcm(a, b)</li>
<li>Audit normalisasi modulo: pastikan nilai kembalian selalu di [0, n - 1] untuk input negatif</li>
<li>Audit prasyarat teorema: verifikasi gcd(a, n) = 1 sebelum invers atau Teorema Euler, dan p prima sebelum Fermat/Tonelli-Shanks</li>
<li>Audit dokumentasi cakupan: pemisahan jelas antara fungsi edukasi/simulasi/struktur data dan kebutuhan produksi keamanan</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Daftar periksa verifikasi keandalan modul teori bilangan adalah protokol audit sistematis untuk menjamin setiap fungsi matematis mematuhi prasyarat domain, bebas dari overflow diam-diam, dan teruji pada kasus degeneratif. Sumber: Cormen et al. (2022) Bab 31; Knuth (1997) Bab 4.</p>
<h4>Rumus &amp; prosedur</h4><p>Tujuh gerbang pemeriksaan wajib tiap fungsi f(a, n): (1) n ≤ 0 ditolak/ditangani; (2) n == 1 mengembalikan 0; (3) input negatif dinormalisasi ke [0, n-1]; (4) operasi antara memakai tipe lebar ganda atau reduksi aman; (5) gcd != 1 mengembalikan status error eksplisit pada invers; (6) eksponen 0 ditangani terpisah; (7) uji properti otomatis lulus 10.000 kasus acak.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah fungsi `mod_exp(a, e, n)` gagal pada audit saat menerima input `a = -5, e = 0, n = 1`: karena lupa mengecek `n == 1`, fungsi mengembalikan `1` padahal satu-satunya kelas residu modulo 1 adalah `0`. Demikian pula `lcm(2^40, 2^40 + 1)` pada integer 64-bit meluap jika dikalikan sebelum dibagi `gcd`. Dengan menjalankan 7 gerbang verifikasi di atas, kedua cacat tersebut langsung terdeteksi sebelum integrasi. Latihan: Lakukan audit mandiri terhadap pseudokode fungsi `solve_crt(a1, m1, a2, m2)` dengan memetakan 5 skenario input yang dapat memicu kegagalan jika tidak ada validasi prasyarat.</p>
<h4>Batas Cakupan</h4><p>Merupakan daftar periksa verifikasi fungsional modul teori bilangan umum, bukan audit keamanan kriptografis.</p>
<h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 16 dari Bab 1 hingga Bab 18 secara utuh.</p>
</details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022). <em>Introduction to Algorithms</em> (edisi ke-4). Cambridge, MA: MIT Press. (Bab 11, Bab 31, Bab 32).</li>
<li>Knuth, D. E. (1997). <em>The Art of Computer Programming, Volume 2: Seminumerical Algorithms</em> (edisi ke-3). Reading, MA: Addison-Wesley. (Bab 3, Bab 4).</li>
<li>Knuth, D. E. (1998). <em>The Art of Computer Programming, Volume 3: Sorting and Searching</em> (edisi ke-2). Reading, MA: Addison-Wesley. (Seksi 6.4).</li>
<li>Lemire, D. (2019). Fast Random Integer Generation in an Interval. <em>ACM Transactions on Modeling and Computer Simulation (TOMACS)</em>, 29(1), 1-12.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (edisi ke-6). Boston, MA: Pearson. (Bab 1, 3, 4, 6, 7, 9, 11).</li>
<li>Shoup, V. (2009). <em>A Computational Introduction to Number Theory and Algebra</em> (edisi ke-2). Cambridge: Cambridge University Press. (Bab 1-4, 6, 7, 10-13, 15, 17, 21).</li>
<li>Sorenson, J., &amp; Webster, J. (2015). Strong Pseudoprimes to Twelve Prime Bases. <em>Mathematics of Computation</em>, 86(304), 985-1003.</li>
</ul>
