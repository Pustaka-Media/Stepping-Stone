<h1>Divide and Conquer: Merge Sort hingga FFT</h1>
<h2>Daftar Bab Buku 07</h2>
<p><strong>Batas Cakupan:</strong> Paradigma desain algoritma Divide and Conquer (prinsip dekomposisi-rekombinasi, Binary Search, Merge Sort, penghitungan inversi, Quicksort, Quickselect dan BFPRT, eksponensiasi cepat, perkalian Karatsuba, perkalian matriks Strassen, Closest Pair of Points, Convex Hull, Centroid Decomposition, evaluasi-interpolasi polinomial, DFT, FFT Cooley-Tukey, Number Theoretic Transform, serta paralelisme Fork-Join dan CDQ). TIDAK membahas pembuktian formal notasi asimtotik atau Teorema Master secara umum (Buku 06), dan TIDAK membahas Dynamic Programming penuh (Buku 08), Greedy (Buku 09), Backtracking (Buku 10), atau Graf umum (Buku 11).</p>
<details>
<summary><h2>Bab 1: Paradigma Divide and Conquer: Prinsip Dekomposisi, Kasus Dasar, dan Rekombinasi</h2></summary>
<p><strong>Catatan:</strong> Membangun kerangka desain Divide and Conquer (divide, conquer, combine), syarat independensi submasalah, pemilihan kasus dasar hibrida, serta bukti kebenaran induksi struktural.</p>
<details>
<summary><h3>A. Tiga Tahap Divide, Conquer, dan Combine</h3></summary>
<p><strong>Catatan:</strong> Membedah anatomi tiga fase Divide and Conquer serta memetakan biaya kerja pada fase pemecahan dan penggabungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan masalah komputasi ke tiga tahap eksplisit: Divide, Conquer, dan Combine.</p>
<h4>Poin bahasan</h4><ul><li>Divide: memecah masukan berukuran n jadi a submasalah berukuran n/b.</li><li>Conquer: menyelesaikan submasalah rekursif hingga menyentuh kasus dasar.</li><li>Combine: menyatukan hasil submasalah jadi solusi masalah awal dalam biaya f(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Divide and Conquer (D&amp;C) ialah skema rekursif yang mempartisi instans masalah P(n) jadi a instans lebih kecil P₁(n/b), ..., P_a(n/b) dengan b &gt; 1 dan menggabungkan solusinya lewat fungsi C(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Uji kondisi dasar n ≤ n₀, kembalikan solusi langsung. 2) Bagi masukan jadi a bagian beririsan kosong (atau terkontrol). 3) Panggil rekursi pada tiap bagian. 4) Jalankan prosedur Combine(S₁, ..., S_a) berbiaya f(n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada pencarian nilai maksimum larik A[1..8] = [14, 3, 27, 9, 42, 18, 5, 31]: Divide membelah jadi [14, 3, 27, 9] dan [42, 18, 5, 31]; Conquer memberi maks_kiri = 27 dan maks_kanan = 42; Combine memilih max(27, 42) = 42 dalam 1 perbandingan. Total perbandingan ialah 7 (= n - 1). Latihan: Rancang tahap Divide-Conquer-Combine mencari nilai minimum dan maksimum serentak pada n = 8 elemen dengan 10 perbandingan (3n/2 - 2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada arsitektur desain tiga tahap.</p>
<h4>Keterkaitan</h4><p>Menyambung analisis rekurensi Buku 06, memetakan anatomi D&C sebagai dasar pemisahan 1.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3 &amp; §4; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §2.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua biaya algoritma berasal dari fase Divide padahal pada Merge Sort dan Closest Pair fase Combine justru menentukan kompleksitas.</p>
</details>
<details>
<summary><h3>B. Independensi Submasalah vs Overlapping Subproblems</h3></summary>
<p><strong>Catatan:</strong> Membedakan submasalah saling lepas pada Divide and Conquer dari submasalah tumpang tindih yang menuntut Dynamic Programming.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendiagnosis kapan dekomposisi rekursif tetap efisien tanpa memoization dan kapan terjadi ledakan eksponensial.</p>
<h4>Poin bahasan</h4><ul><li>Syarat submasalah saling lepas (disjoint) pada pohon rekursi D&amp;C.</li><li>Perbandingan pohon rekursi Merge Sort vs pohon rekursi Fibonacci naif.</li><li>Kapan D&amp;C mengalami pemanggilan berulang pada instans identik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dua submasalah bersifat independen jika himpunan indeks atau parameter keadaannya tidak beririsan, hingga solusi tiap submasalah bisa dihitung tanpa membaca atau menyimpan hasil submasalah saudara.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gambarkan graf ketergantungan submasalah. 2) Hitung jumlah simpul unik vs total simpul pohon rekursi. 3) Jika jumlah simpul unik jauh lebih kecil dari total pemanggilan (rasio eksponensial), gunakan Dynamic Programming; jika tidak, D&amp;C memadai.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Merge Sort untuk n = 8, semua 15 simpul pohon rekursi mengolah irisan indeks larik yang berbeda (submasalah unik = 15). Sebaliknya pada Fibonacci naif F(6), F(2) dipanggil 5 kali dan total pemanggilan mencapai 2·F(7) - 1 = 25 untuk hanya 7 submasalah unik. Latihan: Periksa apakah penghitungan koefisien binomial C(n, k) = C(n-1, k-1) + C(n-1, k) cocok memakai D&amp;C murni untuk n = 30, k = 15.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kriteria pemilihan paradigma.</p>
<h4>Keterkaitan</h4><p>Menyambung kerangka 1.A, membedakan submasalah lepas vs DP (Buku 08) sebelum kasus dasar 1.C. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §5.1 &amp; §6.1; Erickson, Algorithms (2019) Bab 1 &amp; Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menerapkan D&amp;C murni tanpa tabel pada relasi yang punya tumpang tindih submasalah hingga waktu eksekusi membengkak dari polinomial ke eksponensial.</p>
</details>
<details>
<summary><h3>C. Pemilihan Kasus Dasar dan Cutoff Hibrida</h3></summary>
<p><strong>Catatan:</strong> Menentukan ukuran ambang n₀ tempat algoritma rekursif beralih ke algoritma iteratif sederhana untuk memangkas overhead pemanggilan fungsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung penghematan jumlah pemanggilan rekursif lewat strategi cutoff n₀ dan menganalisis dampaknya.</p>
<h4>Poin bahasan</h4><ul><li>Biaya stack frame pada simpul daun pohon rekursi.</li><li>Peralihan Merge Sort dan Quicksort ke Insertion Sort pada n ≤ n₀.</li><li>Penentuan empiris nilai n₀ (umumnya 16 hingga 64) lewat ukuran cache.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cutoff hibrida ialah modifikasi kondisi dasar D&amp;C dari n ≤ 1 jadi n ≤ n₀, di mana submasalah berukuran ≤ n₀ diselesaikan memakai algoritma iteratif berkonstanta kecil seperti Insertion Sort.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jumlah daun pohon biner ukuran n dengan cutoff n₀ berkurang dari n jadi ≈ n/n₀. 2) Proporsi simpul internal yang dihilangkan ialah sekitar (n₀ - 1)/n₀ dari total panggilan. 3) Pilih n₀ di bawah titik impas antara biaya kuadratik lokal dan overhead rekursi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada larik n = 1.024, Merge Sort murni (cutoff 1) melakukan 2·1.024 - 1 = 2.047 pemanggilan fungsi. Dengan cutoff n₀ = 32 memakai Insertion Sort, pohon rekursi berhenti pada 1.024 / 32 = 32 daun, hingga total pemanggilan fungsi turun jadi 2·32 - 1 = 63 kali (penghematan 96,9% panggilan fungsi!). Latihan: Hitung jumlah pemanggilan fungsi tersisa untuk n = 4.096 jika cutoff ditetapkan n₀ = 16.</p>
<h4>Batas Cakupan</h4><p>Fokus pada desain kondisi dasar rekursif.</p>
<h4>Keterkaitan</h4><p>Berangkat dari 1.B, cutoff kasus dasar mengoptimalkan konstanta sebelum uji keseimbangan 1.D. Sumber: Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) §2.2 &amp; §2.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3 soal 2.3-7.</p>
<h4>Kesalahan umum</h4><p>Pakai cutoff terlalu besar (misalnya n₀ = 1.000) yang justru memunculkan perilaku kuadratik Θ(n₀²) yang mendominasi waktu eksekusi.</p>
</details>
<details>
<summary><h3>D. Dekomposisi Seimbang vs Tidak Seimbang</h3></summary>
<p><strong>Catatan:</strong> Membandingkan efisiensi dekomposisi simetris (n/2, n/2) dengan dekomposisi asimetris atau decrease-and-conquer (1 dan n-1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi dampak keseimbangan ukuran submasalah atas tinggi pohon rekursi dan ruang call stack.</p>
<h4>Poin bahasan</h4><ul><li>Dekomposisi seimbang: tinggi pohon ⌊log₂ n⌋ + 1 dengan biaya seimbang tiap tingkat.</li><li>Dekomposisi miring konstan: T(n) = T(n/3) + T(2n/3) + c·n tetap Θ(n log n).</li><li>Dekomposisi ekstrem (1 dan n-1): tinggi pohon n dan degradasi jadi Θ(n²).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dekomposisi punya rasio keseimbangan α ∈ (0, 1/2] jika setiap submasalah berukuran minimal α·n dan maksimal (1 - α)·n pada setiap langkah rekursif.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk rasio tetap α, kedalaman maksimum pohon ialah log_{1/(1-α)} n. 2) Pada α = 1/10 (pembelahan 1:9), tinggi maksimum = log_{10/9} n ≈ 21,85·log₁₀ n. 3) Jika ukuran submasalah mengecil aditif (n - 1), kedalaman jadi n.</p>
<h4>Contoh &amp; latihan</h4><p>Pada larik n = 1.000: pembelahan seimbang (1:1) memberi tinggi pohon ⌈log₂ 1000⌉ = 10; pembelahan asimetris (1:9) memberi panjang jalur terpanjang log_{10/9}(1000) ≈ 65 tingkat (masih logaritmik, kerja total O(n log n)); sementara pembelahan (1 dan n-1) memberi tinggi 1.000 dan kerja 1000·1001/2 = 500.500. Latihan: Tentukan kedalaman maksimum pohon rekursi untuk n = 1.024 jika setiap langkah membagi masukan dengan rasio 1:3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada dampak struktur pemecahan masalah.</p>
<h4>Keterkaitan</h4><p>Melengkapi 1.C, rasio partisi menentukan tinggi pohon rekursi yang dibuktikan di 1.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.4 &amp; §7.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §5.4.</p>
<h4>Kesalahan umum</h4><p>Menyangka pembelahan tidak simetris seperti 1:9 selalu menurunkan kinerja jadi kuadratik padahal rasio proporsional tetap menjaga tinggi O(log n).</p>
</details>
<details>
<summary><h3>E. Kerangka Pembuktian Induksi Struktural pada Algoritma Rekursif</h3></summary>
<p><strong>Catatan:</strong> Menetapkan metode verifikasi kebenaran algoritma Divide and Conquer memakai induksi kuat atas ukuran masukan n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun bukti formal kebenaran fungsional algoritma D&amp;C dengan hipotesis induksi pada submasalah lebih kecil.</p>
<h4>Poin bahasan</h4><ul><li>Basis induksi: verifikasi keluaran pada semua kasus dasar n ≤ n₀.</li><li>Hipotesis induksi kuat: asumsikan algoritma benar untuk semua k &lt; n.</li><li>Langkah induktif: buktikan prosedur Combine memberi solusi valid untuk ukuran n.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Induksi struktural (atau induksi kuat atas ukuran masukan n) membuktikan properti kebenaran P(n) dengan menunjukkan P(n₀) benar dan (∀ k &lt; n, P(k)) ⇒ P(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Nyatakan prekondisi dan paskondisi fungsi F(X). 2) Buktikan F(X) memenuhi paskondisi saat |X| ≤ n₀. 3) Tunjukkan setiap pemanggilan rekursif F(X_i) memenuhi |X_i| &lt; |X| (terminasi) dan prekondisi. 4) Buktikan Combine menjamin paskondisi pada |X| = n.</p>
<h4>Contoh &amp; latihan</h4><p>Membuktikan kebenaran fungsi pow(x, n) dengan pembelahan n/2: Basis n = 0 mengembalikan 1 = x⁰. Asumsikan pow(x, ⌊n/2⌋) mengembalikan x^⌊n/2⌋ untuk semua 0 ≤ k &lt; n. Jika n genap, 2·⌊n/2⌋ = n hingga h·h = x^⌊n/2⌋·x^⌊n/2⌋ = xⁿ; jika n ganjil, 2·⌊n/2⌋ + 1 = n hingga x·h·h = xⁿ. Latihan: Susun bukti induksi kuat untuk algoritma pencarian nilai puncak pada larik unimodal.</p>
<h4>Batas Cakupan</h4><p>Membatasi bukti pada kebenaran fungsional algoritma D&amp;C.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dari 1.D, induksi struktural ini menjadi alat bukti standar untuk Bab 2 dan Bab 3. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §5.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3.</p>
<h4>Kesalahan umum</h4><p>Lupa membuktikan bahwa ukuran setiap submasalah berkurang ketat (k &lt; n), yang bisa memicu rekursi tak berhenti seperti pada n = 1 saat membagi ⌈n/2⌉.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Binary Search dan Varian Pencarian Biner</h2></summary>
<p><strong>Catatan:</strong> Menguasai pencarian biner standar dengan invarian loop ketat, pencarian batas bawah/atas, pencarian pada larik terputar, serta Parametric Search dan Ternary Search.</p>
<details>
<summary><h3>A. Binary Search Standar dan Invarian Loop</h3></summary>
<p><strong>Catatan:</strong> Merancang implementasi Binary Search bebas bug off-by-one dengan mendefinisikan interval pencarian tertutup atau setengah-terbuka konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menulis Binary Search tanpa infinite loop atau kesalahan batas indeks serta membuktikannya lewat invarian loop.</p>
<h4>Poin bahasan</h4><ul><li>Konvensi interval tertutup [lo, hi] vs setengah-terbuka [lo, hi).</li><li>Penghitungan titik tengah bebas integer overflow: mid = lo + (hi - lo) // 2.</li><li>Pemeliharaan invarian bahwa target (jika ada) selalu berada di rentang aktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Binary Search ialah algoritma pencarian pada larik terurut menaik A[0..n-1] yang membuang setengah ruang pencarian pada tiap iterasi lewat perbandingan elemen tengah A[mid] atas target x.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan lo = 0, hi = n - 1 (interval tertutup). 2) Selama lo ≤ hi: hitung mid = lo + (hi - lo) // 2. 3) Jika A[mid] == x, kembalikan mid; jika A[mid] &lt; x, set lo = mid + 1; selainnya set hi = mid - 1. 4) Kembalikan -1 jika loop berakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Mencari x = 23 pada A = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91] (n = 10): Iterasi 1: lo=0, hi=9, mid=4, A[4]=16 &lt; 23 → lo=5. Iterasi 2: lo=5, hi=9, mid=7, A[7]=56 &gt; 23 → hi=6. Iterasi 3: lo=5, hi=6, mid=5, A[5]=23 == 23 → ditemukan pada indeks 5 dalam 3 perbandingan. Latihan: Lacak nilai (lo, hi, mid) mencari x = 20 yang tiada pada larik yang sama hingga loop berhenti.</p>
<h4>Batas Cakupan</h4><p>Fokus pada larik terurut satu dimensi di memori utama.</p>
<h4>Keterkaitan</h4><p>Menerapkan induksi 1.E pada satu cabang aktif, invarian ini diperluas ke pencarian rentang 2.B. Sumber: Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) §1.1; Bentley, Programming Pearls Ed. 2 (2000) Kolom 4 &amp; 9.</p>
<h4>Kesalahan umum</h4><p>Menulis mid = (lo + hi) // 2 yang rentan integer overflow pada larik besar, atau menulis lo = mid (tanpa +1) pada interval tertutup hingga loop macet saat hi = lo + 1.</p>
</details>
<details>
<summary><h3>B. Lower Bound, Upper Bound, dan Pencarian Rentang</h3></summary>
<p><strong>Catatan:</strong> Pakai predikat monotonik untuk menemukan indeks kemunculan pertama, kemunculan terakhir, dan frekuensi elemen pada larik berduplikat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan lower_bound dan upper_bound menghitung rentang kemunculan elemen dalam waktu Θ(log n).</p>
<h4>Poin bahasan</h4><ul><li>Definisi lower_bound(x): indeks terkecil i hingga A[i] ≥ x.</li><li>Definisi upper_bound(x): indeks terkecil i hingga A[i] &gt; x.</li><li>Penghitungan jumlah kemunculan x jadi upper_bound(x) - lower_bound(x).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada larik terurut A[0..n-1], lower_bound(x) mengembalikan min({i ∈ [0, n-1] : A[i] ≥ x} ∪ {n}), sementara upper_bound(x) mengembalikan min({i ∈ [0, n-1] : A[i] &gt; x} ∪ {n}).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Set lo = 0, hi = n (interval setengah-terbuka [lo, hi)). 2) Selama lo &lt; hi: mid = lo + (hi - lo) // 2. 3) Untuk lower_bound: jika A[mid] &lt; x maka lo = mid + 1, else hi = mid. 4) Untuk upper_bound: jika A[mid] ≤ x maka lo = mid + 1, else hi = mid.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [1, 3, 3, 3, 5, 7, 9] (n = 7), mencari x = 3: lower_bound(3) menyempitkan [0, 7) → [0, 3) → [0, 1) → [1, 1) → lo = 1 (A[1] = 3). upper_bound(3) menyempitkan [0, 7) → [4, 7) → [4, 5) → [4, 4) → lo = 4 (A[4] = 5). Frekuensi angka 3 ialah 4 - 1 = 3 kali. Latihan: Gunakan lower_bound dan upper_bound mencari banyaknya elemen pada rentang [4, 8] di A.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas pencarian rentang pada larik statis terurut.</p>
<h4>Keterkaitan</h4><p>Memperluas invarian 2.A untuk duplikat, menjadi dasar pencarian larik terputar/bitonik di 2.C. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §4.9; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3 soal 2.3-6.</p>
<h4>Kesalahan umum</h4><p>Melakukan linear scan ke kiri dan kanan setelah menemukan satu kemunculan x, yang merusak kompleksitas dari O(log n) jadi O(n) saat semua elemen larik bernilai sama.</p>
</details>
<details>
<summary><h3>C. Binary Search pada Larik Terputar dan Puncak Bitonik</h3></summary>
<p><strong>Catatan:</strong> Memodifikasi keputusan cabang Binary Search saat keterurutan global terpotong oleh satu titik rotasi atau pembalikan arah monotonisitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan separuh bagian yang pasti terurut pada larik terputar serta menemukan puncak pada larik unimodal/bitonik.</p>
<h4>Poin bahasan</h4><ul><li>Properti larik terputar: salah satu dari A[lo..mid] atau A[mid..hi] selalu terurut penuh.</li><li>Penanganan kasus khusus saat elemen duplikat hadir pada larik terputar.</li><li>Pencarian elemen puncak lokal dan puncak bitonik memakai perbandingan A[mid] vs A[mid+1].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Larik terputar (rotated sorted array) ialah hasil pergeseran siklis larik terurut menaik sebanyak k posisi. Larik bitonik ialah larik yang naik ketat hingga indeks puncak p lalu turun ketat setelahnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada larik terputar tanpa duplikat: jika A[lo] ≤ A[mid], paruh kiri terurut; cek apakah target x ∈ [A[lo], A[mid]). Jika ya hi = mid - 1, selainnya lo = mid + 1. 2) Pada puncak bitonik: jika A[mid] &lt; A[mid+1], puncak di kanan (lo = mid + 1); selainnya hi = mid.</p>
<h4>Contoh &amp; latihan</h4><p>Mencari x = 0 pada A = [4, 5, 6, 7, 0, 1, 2]: lo=0, hi=6, mid=3 (A[3]=7). Karena A[0]=4 ≤ A[3]=7, paruh kiri [4,5,6,7] terurut. Target 0 ∉ [4, 7), maka lo = 4. Iterasi berikut: lo=4, hi=6, mid=5 (A[5]=1); A[4]=0 ≤ A[5]=1 dan 0 ∈ [0, 1), maka hi = 4; mid=4 menemukan A[4]=0. Latihan: Tunjukkan mengapa skenario terburuk pencarian pada [1, 1, 1, 0, 1] dengan duplikat bisa jatuh ke O(n).</p>
<h4>Batas Cakupan</h4><p>Fokus pada tepat satu titik rotasi atau satu puncak global.</p>
<h4>Keterkaitan</h4><p>Memakai teknik interval 2.B, syarat partisi dimodifikasi menuju Parametric Search di 2.D. Sumber: McDowell, Cracking the Coding Interview Ed. 6 (2015, CareerCup) Bab 10 soal 10.3; Kleinberg &amp; Tardos, Algorithm Design (2005) Bab 5 latihan.</p>
<h4>Kesalahan umum</h4><p>Lupa memakai tanda ≤ pada syarat A[lo] ≤ A[mid] hingga gagal ketika sub-rentang hanya tersisa dua elemen (lo == mid).</p>
</details>
<details>
<summary><h3>D. Binary Search on Answer (Parametric Search)</h3></summary>
<p><strong>Catatan:</strong> Mengubah masalah optimasi min-max atau max-min jadi fungsi keputusan monotonik yang dicari batas transisinya lewat Binary Search.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan fungsi predikat check(mid) yang bersifat monotonik menyelesaikan masalah optimasi pada domain nilai jawaban.</p>
<h4>Poin bahasan</h4><ul><li>Syarat monotonisitas predikat: False, ..., False, True, ..., True.</li><li>Pemisahan antara ruang jawaban [L, R] dan fungsi verifikasi O(n).</li><li>Kompleksitas total Θ(n log(R - L)) pada instans alokasi kapasitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Binary Search on Answer (Parametric Search) ialah teknik mencari nilai optimal v* dengan melakukan Binary Search pada rentang nilai jawaban [L, R] sambil mengevaluasi predikat keputusan P(v) pada setiap kandidat v.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan batas bawah L dan batas atas R dari nilai jawaban yang mungkin. 2) Rancang fungsi P(v) berbiaya O(n) yang mengembalikan True jika v layak. 3) Jika P(mid) True (mencari nilai minimum yang layak), simpan ans = mid dan geser hi = mid - 1; selainnya lo = mid + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Membagi larik beban [7, 2, 5, 10, 8] ke k = 2 sub-larik berurutan agar jumlah maksimum sub-larik sekecil mungkin (Split Array Largest Sum): L = max = 10, R = sum = 32. Uji mid = 21: [7, 2, 5] (14) dan [10, 8] (18) → 2 bagian (layak). Uji mid = 15: perlu 3 bagian → gagal. Uji mid = 18: [7, 2, 5] (14) dan [10, 8] (18) → layak. Uji mid = 17: gagal. Jawaban optimal ialah 18 dalam ⌈log₂ 23⌉ = 5 langkah verifikasi. Latihan: Tentukan ukuran minimum kapasitas kapal untuk mengirim paket [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] dalam 5 hari.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku saat fungsi kelayakan bersifat monotonik penuh.</p>
<h4>Keterkaitan</h4><p>Mengabstraksikan predikat 2.C ke ruang jawaban, melengkapi Ternary Search 2.E dan DP Buku 08. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §5.1–§5.2; Erickson, Algorithms (2019) Bab 1.</p>
<h4>Kesalahan umum</h4><p>Memilih batas awal L = 0 padahal solusi tidak mungkin lebih kecil dari elemen maksimum masukan, atau menetapkan R terlalu kecil hingga solusi optimal terlewat.</p>
</details>
<details>
<summary><h3>E. Ternary Search untuk Fungsi Unimodal dan Exponential Search</h3></summary>
<p><strong>Catatan:</strong> Memperluas pencarian biner ke optimasi fungsi unimodal kontinu/diskret lewat Ternary Search serta pencarian pada larik tak terbatas lewat Exponential Search.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mencari ekstremum fungsi unimodal dengan Ternary Search dan mencari target di larik tak terbatas dalam O(log i).</p>
<h4>Poin bahasan</h4><ul><li>Prinsip pembagian tiga bagian [lo, m₁, m₂, hi] pada fungsi unimodal.</li><li>Kompleksitas Ternary Search: pemangkasan 1/3 ruang per iterasi (log_{3/2} n).</li><li>Exponential Search: fase lompatan 2^k dilanjutkan Binary Search di [2^(k-1), 2^k].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ternary Search membagi domain [lo, hi] di m₁ = lo + (hi - lo)/3 dan m₂ = hi - (hi - lo)/3 untuk mengeliminasi sepertiga selang yang tidak mungkin memuat ekstremum fungsi unimodal f(x). Exponential Search menemukan batas atas posisi i dalam ⌈log₂ i⌉ langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada Ternary Search (mencari maksimum): jika f(m₁) &lt; f(m₂), geser lo = m₁; selainnya hi = m₂. 2) Untuk domain kontinu dengan toleransi ε, jalankan iterasi sebanyak ⌈log_{3/2}((R - L)/ε)⌉ kali (atau tetap 100 iterasi). 3) Exponential Search: gandakan indeks i = 1, 2, 4, ... hingga A[i] ≥ x, lalu Binary Search pada [i/2, min(i, n-1)].</p>
<h4>Contoh &amp; latihan</h4><p>Mencari nilai minimum f(x) = x² - 6x + 13 pada selang [0, 10]: Iterasi 1: m₁ = 3,33 (f = 4,11), m₂ = 6,67 (f = 17,44). Karena f(m₁) &lt; f(m₂), buang [6,67, 10] hingga selang menyusut jadi [0, 6,67]. Setelah 50 iterasi, panjang selang jadi 10·(2/3)⁵⁰ ≈ 1,56·10⁻⁸ dan x konvergen ke 3,0000000 (f = 4). Latihan: Hitung jumlah iterasi Ternary Search untuk mencapai presisi 10⁻⁹ pada selang [0, 1000].</p>
<h4>Batas Cakupan</h4><p>Ternary Search gagal jika fungsi punya bagian datar (plateau) di mana f(m₁) == f(m₂) di luar titik ekstremum.</p>
<h4>Keterkaitan</h4><p>Melengkapi 2.D dengan pencarian tiga-bagian dan eksponensial sebelum masuk Merge Sort Bab 3. Sumber: Bentley &amp; Yao, Information Processing Letters 5(3) (1976) untuk Unbounded Binary Search; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3 &amp; §4.</p>
<h4>Kesalahan umum</h4><p>Memakai Ternary Search pada fungsi diskret berduplikat datar di mana f(m₁) == f(m₂) bisa membuang bagian yang sebenarnya memuat nilai optimal.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Merge Sort: Pengurutan Stabil, Analisis, dan Varian Praktis</h2></summary>
<p><strong>Catatan:</strong> Mengurai mekanisme Merge Sort rekursif, bukti stabilitas pengurutan, varian bottom-up iteratif bebas rekursi, Natural Merge Sort, serta External K-Way Merge Sort.</p>
<details>
<summary><h3>A. Mekanisme Divide dan Merge Dua Arah</h3></summary>
<p><strong>Catatan:</strong> Merinci proses pembelahan larik jadi dua bagian seimbang dan penggabungan linear dua sub-larik terurut pakai buffer sementara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri eksekusi Merge Sort langkah demi langkah serta menghitung biaya waktu dan ruangnya.</p>
<h4>Poin bahasan</h4><ul><li>Pembelahan rekursif pada titik tengah q = ⌊(p + r) / 2⌋.</li><li>Prosedur Merge(A, p, q, r) memakai dua pointer i dan j pada larik bantu L dan R.</li><li>Kompleksitas waktu Θ(n log n) di semua kasus dan ruang tambahan Θ(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Merge Sort ialah algoritma pengurutan berbasis D&amp;C yang membagi A[p..r] jadi A[p..q] dan A[q+1..r], mengurutkan keduanya rekursif, lalu menggabungkan keduanya dalam waktu Θ(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika p ≥ r, kembali. 2) q = p + (r - p) // 2. 3) MergeSort(A, p, q) dan MergeSort(A, q+1, r). 4) Salin kedua sub-larik ke L[1..n₁] dan R[1..n₂], lalu pilih elemen terkecil di antara L[i] dan R[j] ke A[k] untuk setiap k = p..r.</p>
<h4>Contoh &amp; latihan</h4><p>Mengurutkan A = [38, 27, 43, 3, 9, 82, 10]: Pembelahan kiri memberi [38, 27] → [27, 38] dan [43, 3] → [3, 43], digabung jadi [3, 27, 38, 43]. Paruh kanan [9, 82, 10] → [9, 82] dan [10], digabung jadi [9, 10, 82]. Penggabungan akhir memberi [3, 9, 10, 27, 38, 43, 82] dalam 14 perbandingan total (5 di kiri + 3 di kanan + 6 saat penggabungan akhir = 14). Latihan: Hitung jumlah perbandingan maksimal dan minimal saat menggabungkan dua larik terurut tiap berukuran 4.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Merge Sort standar berbasis larik.</p>
<h4>Keterkaitan</h4><p>Berbeda dari Bab 2, Merge Sort menggabung dua cabang penuh sebagai dasar bukti stabilitas 3.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3.1; Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) §2.2.</p>
<h4>Kesalahan umum</h4><p>Mengalokasikan larik sementara di fungsi Merge pada setiap panggilan rekursif alih-alih satu kali di awal, yang memicu overhead alokasi memori O(n log n).</p>
</details>
<details>
<summary><h3>B. Bukti Kebenaran dan Stabilitas Merge Sort</h3></summary>
<p><strong>Catatan:</strong> Membuktikan invariansi penggabungan serta syarat ketaksamaan L[i] ≤ R[j] yang menjamin sifat pengurutan stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan kebenaran prosedur Merge dan menjaga stabilitas urutan relatif elemen bernilai sama.</p>
<h4>Poin bahasan</h4><ul><li>Invarian loop pada Merge: A[p..k-1] memuat k - p elemen terkecil terurut.</li><li>Syarat stabilitas: saat L[i] == R[j], wajib mengambil L[i] dulu.</li><li>Penggunaan elemen sentinel (∞) vs pemeriksaan batas indeks eksplisit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma pengurutan bersifat stabil jika untuk setiap pasangan elemen dengan kunci sama (key(x) == key(y)) dan x muncul sebelum y pada masukan awal, posisi x tetap mendahului y pada keluaran terurut.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada langkah pembandingan di Merge, gunakan syarat `if L[i] ≤ R[j]: A[k] = L[i]; i += 1` (bukan `&lt;`). 2) Karena semua elemen di L berada di posisi awal lebih kiri daripada R, mendahulukan L[i] saat kunci setara mempertahankan urutan relatif.</p>
<h4>Contoh &amp; latihan</h4><p>Mengurutkan catatan [(2, 'A'), (1, 'B'), (2, 'C'), (1, 'D')] lewat kunci angka: sub-larik kiri jadi [(1, 'B'), (2, 'A')] dan kanan [(1, 'D'), (2, 'C')]. Saat Merge membandingkan (1, 'B') dan (1, 'D'), syarat `≤` memilih (1, 'B') lebih dulu. Hasil akhir [(1, 'B'), (1, 'D'), (2, 'A'), (2, 'C')] mempertahankan B sebelum D dan A sebelum C. Latihan: Tunjukkan urutan akhir yang rusak stabilitasnya jika syarat diubah jadi `&lt;`.</p>
<h4>Batas Cakupan</h4><p>Fokus pada stabilitas pengurutan di memori utama.</p>
<h4>Keterkaitan</h4><p>Mengukuhkan merge 3.A lewat bukti stabilitas, memungkinkan varian iteratif hemat-memori di 3.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3.1 &amp; §8.1; Knuth, TAOCP Vol. 3 Ed. 2 (1998) §5.2.4.</p>
<h4>Kesalahan umum</h4><p>Memakai perbandingan ketat L[i] &lt; R[j] saat menggabungkan objek komposit (misalnya saat mengurutkan tabel lewat dua kolom berurutan), hingga stabilitas rusak.</p>
</details>
<details>
<summary><h3>C. Merge Sort Bottom-Up Iteratif dan Optimasi Memori</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan rekursi dengan menggabungkan blok berukuran 1, 2, 4, 8 iteratif serta mengurangi penyalinan lewat pertukaran peran buffer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan Merge Sort bottom-up dan teknik ping-pong buffer untuk menghilangkan separuh operasi salin.</p>
<h4>Poin bahasan</h4><ul><li>Loop luar menggandakan ukuran sub-larik sz = 1, 2, 4, ..., &lt; n.</li><li>Penghindaran overhead call stack rekursif (ruang stack jadi O(1)).</li><li>Optimasi ping-pong buffer dan pemeriksaan A[mid] ≤ A[mid+1] untuk melewati Merge.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Merge Sort bottom-up ialah implementasi iteratif yang menganggap larik jadi n sub-larik terurut berukuran 1, lalu berulang kali menggabungkan pasangan sub-larik bersebelahan berukuran sz hingga sz ≥ n.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk sz = 1, 2, 4, ... sementara sz &lt; n: untuk lo = 0, lo + 2·sz, ... sementara lo &lt; n - sz: tetapkan mid = lo + sz - 1 dan hi = min(lo + 2·sz - 1, n - 1). 2) Jika A[mid] ≤ A[mid+1], lewati Merge. 3) Selain itu panggil Merge(A, aux, lo, mid, hi).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [5, 2, 4, 7, 1, 3, 2, 6] (n = 8): Pass sz=1 memberi [2,5 | 4,7 | 1,3 | 2,6]. Pass sz=2 memberi [2,4,5,7 | 1,2,3,6]. Pass sz=4 menggabungkan keduanya jadi [1,2,2,3,4,5,6,7]. Jika A sudah terurut [1..8], syarat A[mid] ≤ A[mid+1] melewatkan semua 7 pemanggilan Merge hingga waktu jadi Θ(n)! Latihan: Lacak indeks (lo, mid, hi) pada setiap pass untuk n = 7.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas pengurutan di RAM; varian paralel GPU/multicore dibahas pada Bab 18.</p>
<h4>Keterkaitan</h4><p>Mengubah rekursi 3.B menjadi iterasi bottom-up, diadaptasi untuk mendeteksi run alami di 3.D. Sumber: Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) §2.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa membungkus batas atas `hi` dengan `min(lo + 2*sz - 1, n - 1)` ketika n bukan pangkat dua, yang memicu akses indeks di luar batas larik.</p>
</details>
<details>
<summary><h3>D. Natural Merge Sort dan Timsort-Style Run Merging</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan urutan parsial (runs) yang sudah ada pada data nyata untuk memangkas jumlah pass penggabungan hingga O(n) pada data hampir terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi monotonic runs dan menjelaskan strategi penggabungan seimbang ala Timsort.</p>
<h4>Poin bahasan</h4><ul><li>Ekstraksi natural runs terurut (termasuk membalikkan run menurun ketat).</li><li>Penjaminan panjang minimum run (minrun) lewat Binary Insertion Sort.</li><li>Invarian tumpukan panjang run (X &gt; Y + Z dan Y &gt; Z) agar penggabungan tetap seimbang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Natural Merge Sort mendeteksi segmen-segmen maksimal yang sudah terurut (runs) pada masukan awal, lalu menggabungkan runs itu bertahap hingga tersisa satu run tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pindai masukan untuk mendeteksi run terurut; jika run menurun ketat, balikkan elemennya. 2) Perpanjang run pendek hingga mencapai minrun ∈ [32, 64]. 3) Dorong panjang run ke stack; selama invarian A &gt; B + C atau B &gt; C dilanggar untuk 3 run teratas (A, B, C), gabungkan B dengan min(A, C).</p>
<h4>Contoh &amp; latihan</h4><p>Pada larik hampir terurut [10, 20, 30, 5, 15, 25, 40, 50, 35, 30] (n = 10), deteksi run menemukan 3 run alami: [10, 20, 30], [5, 15, 25, 40, 50], dan [35, 30] (dibalik jadi [30, 35]). Alih-alih 4 pass dari ukuran 1, hanya dibutuhkan 2 kali penggabungan untuk menyatukan semua 10 elemen. Latihan: Tunjukkan barisan panjang run yang memaksa skema naif menggabungkan run tak seimbang jika invarian tumpukan diabaikan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip deteksi run dan keseimbangan merge.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan penggabungan 3.C pada run terurut, gagasannya diskalakan ke berkas eksternal di 3.E. Sumber: Knuth, TAOCP Vol. 3 Ed. 2 (1998) §5.2.4; Peters, Timsort Description (Python Core, 2002) &amp; Auger dkk., ESA (2018).</p>
<h4>Kesalahan umum</h4><p>Membalikkan run yang menurun tidak ketat (memuat elemen sama) yang justru melanggar sifat stabilitas pengurutan.</p>
</details>
<details>
<summary><h3>E. External Merge Sort K-Way untuk Data Melebihi RAM</h3></summary>
<p><strong>Catatan:</strong> Merancang strategi pengurutan berkas raksasa di disk pakai fase pembentukan run di RAM dan penggabungan K-arah dengan Min-Heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung jumlah pass I/O disk pada External Merge Sort serta merancang K-Way Merge memakai Min-Heap.</p>
<h4>Poin bahasan</h4><ul><li>Pemecahan berkas ukuran N halaman jadi ⌈N/M⌉ sorted runs di RAM berkapasitas M.</li><li>Penggabungan K = B - 1 run serentak (1 halaman buffer keluaran) memakai Min-Heap.</li><li>Kompleksitas I/O disk: 2N · (1 + ⌈log_{B-1}(N/M)⌉) transfer halaman.</li></ul>
<h4>Definisi &amp; notasi</h4><p>External K-Way Merge Sort ialah perluasan Merge Sort ketika ukuran data N melebihi kapasitas memori utama M, hingga fase Combine dilakukan multi-arah dengan meminimalkan baca-tulis blok disk B.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Baca M halaman sekaligus, urutkan di RAM, tulis jadi R = ⌈N/M⌉ runs ke disk. 2) Pada tiap pass, gabungkan hingga K = B - 1 runs pakai Min-Heap berukuran K yang menyimpan elemen terdepan tiap run. 3) Jumlah pass penggabungan ialah ⌈log_K(R)⌉.</p>
<h4>Contoh &amp; latihan</h4><p>Mengurutkan berkas N = 1.000.000 halaman dengan RAM M = 1.000 halaman dan buffer penggabungan K = 100 jalur: Fase 1 memberi R = 1.000.000 / 1.000 = 1.000 sorted runs (2 juta I/O). Fase 2 menggabungkan 1.000 runs dengan fan-in K = 100 butuh ⌈log₁₀₀(1.000)⌉ = 2 pass penggabungan (tiap 2 juta I/O), total = 6 juta I/O halaman. Latihan: Hitung pengurangan jumlah pass penggabungan jika kapasitas buffer ditingkatkan jadi K = 1.000.</p>
<h4>Batas Cakupan</h4><p>Fokus pada model I/O eksternal satu disk.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dengan penskalaan run 3.D ke k-way, membuka hitung inversi di Bab 4. Sumber: Silberschatz, Korth, &amp; Sudarshan, Database System Concepts Ed. 7 (2019, McGraw-Hill) §15.4; Aggarwal &amp; Vitter, Communications of the ACM 31(9) (1988).</p>
<h4>Kesalahan umum</h4><p>Melakukan penggabungan 2-arah (2-way) di disk yang memicu ⌈log₂(1.000)⌉ = 10 pass alih-alih 2 pass pada K = 100, hingga waktu I/O melambung 5 kali lipat.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Aplikasi Merge Sort: Menghitung Inversi dan Penggabungan Terstruktur</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan fase Combine pada Merge Sort untuk memecahkan masalah penghitungan inversi, pasangan terbalik terbobot, kontur Skyline 2D, dan query rentang statis.</p>
<details>
<summary><h3>A. Definisi Pasangan Inversi dan Reduksi via Merge</h3></summary>
<p><strong>Catatan:</strong> Memformalkan ukuran ketidakterurutan larik jadi jumlah pasangan inversi dan menghitungnya akurat saat penggabungan dua sub-larik terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mempartisi inversi jadi inversi kiri, inversi kanan, dan split inversions, lalu menghitung split inversions dalam waktu linear.</p>
<h4>Poin bahasan</h4><ul><li>Definisi inversi: pasangan indeks (i, j) dengan i &lt; j dan A[i] &gt; A[j].</li><li>Batas maksimum inversi: n(n - 1)/2 pada larik terurut menurun.</li><li>Mekanisme hitung saat R[j] dipilih lebih dulu: tambahkan (n₁ - i) ke pencacah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan barisan A[0..n-1], pasangan (i, j) disebut inversi jika i &lt; j namun A[i] &gt; A[j]. Jumlah inversi mengukur jarak larik dari keadaan terurut (jumlah pertukaran elemen bersebelahan minimal pada Insertion Sort).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Inv(A) = Inv(L) + Inv(R) + SplitInv(L, R). 2) Saat prosedur Merge menyalin L[0..n₁-1] dan R[0..n₂-1] yang keduanya sudah terurut, setiap kali R[j] &lt; L[i], maka R[j] lebih kecil daripada semua elemen tersisa L[i..n₁-1], hingga menambah (n₁ - i) inversi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [2, 4, 1, 3, 5]: paruh kiri [2, 4] punya 0 inversi, paruh kanan [1, 3, 5] punya 0 inversi. Saat menggabungkan L = [2, 4] (n₁ = 2) dan R = [1, 3, 5]: 1 &lt; 2 → pilih 1, tambah (2 - 0) = 2 inversi; pilih 2 (i=1); 3 &lt; 4 → pilih 3, tambah (2 - 1) = 1 inversi; pilih 4, pilih 5. Total inversi = 0 + 0 + 3 = 3, yaitu (2,1), (4,1), dan (4,3). Latihan: Hitung jumlah inversi pada permutasi [5, 3, 2, 4, 1] dengan penelusuran Merge.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penghitungan inversi via D&amp;C.</p>
<h4>Keterkaitan</h4><p>Memodifikasi langkah Combine 3.A untuk menghitung inversi, diperluas ke inversi lokal di 4.B. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §5.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3 soal 2-4.</p>
<h4>Kesalahan umum</h4><p>Menambahkan hanya 1 (bukan n₁ - i) saat R[j] &lt; L[i], atau memakai kondisi R[j] ≤ L[i] yang salah menghitung elemen bernilai sama jadi inversi.</p>
</details>
<details>
<summary><h3>B. Penghitungan Inversi Global vs Inversi Lokal dan Aplikasi Pemeringkatan</h3></summary>
<p><strong>Catatan:</strong> Membedakan inversi global dari inversi lokal bersebelahan serta menerapkan metrik korelasi peringkat Kendall tau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan kesamaan dua daftar peringkat pengguna (collaborative filtering) jadi masalah penghitungan inversi.</p>
<h4>Poin bahasan</h4><ul><li>Inversi lokal: indeks i dengan A[i] &gt; A[i+1] (hanya O(n) pengecekan).</li><li>Relasi antara jarak Kendall tau dan jumlah inversi permutasi komposisi.</li><li>Kapan semua inversi global tepat sama dengan inversi lokal (syarat |A[i] - i| ≤ 1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak Kendall tau antara dua permutasi peringkat π₁ dan π₂ atas n objek ialah jumlah pasangan objek yang urutan relatifnya berlawanan, yang setara dengan jumlah inversi setelah memetakan elemen sesuai urutan π₁.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Petakan setiap nilai di π₂ jadi indeks posisinya di π₁ hingga memberi larik indeks B. 2) Hitung jumlah inversi pada B memakai Merge Sort dalam Θ(n log n). 3) Normalisasi jarak Kendall tau: τ_dist = Inv(B) / [n(n - 1)/2].</p>
<h4>Contoh &amp; latihan</h4><p>Pengguna 1 memberi peringkat film [A, B, C, D, E] (0, 1, 2, 3, 4) dan Pengguna 2 memberi [B, A, D, E, C] → larik indeks B = [1, 0, 3, 4, 2]. Split &amp; Merge memberi 3 inversi: (1,0), (3,2), dan (4,2). Jarak ketidakcocokan ternormalisasi ialah 3 / (5·4/2) = 3/10 = 0,30. Latihan: Buktikan bahwa pada permutasi [0..n-1], jumlah inversi global sama dengan inversi lokal jika dan hanya jika tiada elemen yang bergeser lebih dari 1 posisi.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas pemeringkatan penuh tanpa nilai seri (ties).</p>
<h4>Keterkaitan</h4><p>Mengontraskan inversi global 4.A dan lokal, syaratnya diperumum ke Reverse Pairs pada 4.C. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §5.3; Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) §2.5.</p>
<h4>Kesalahan umum</h4><p>Mengira dua daftar dengan jumlah inversi lokal yang sama pasti punya tingkat kemiripan urutan global yang sama.</p>
</details>
<details>
<summary><h3>C. Reverse Pairs dan Kondisi Ketaksamaan Terbobot</h3></summary>
<p><strong>Catatan:</strong> Memisahkan langkah penghitungan kondisi ketaksamaan A[i] &gt; 2·A[j] dari langkah penggabungan terurut agar tetap berjalan dalam Θ(n log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memecah fase Combine jadi dua sapuan linear terpisah ketika kondisi hitung berbeda dari kondisi pengurutan.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa kondisi A[i] &gt; 2·A[j] tak bisa digabung langsung ke loop perbandingan Merge.</li><li>Sapuan Two-Pointer linear pada L dan R yang sudah terurut sebelum Merge.</li><li>Penanganan bilangan negatif dan pencegahan integer overflow saat mengalikan 2·A[j].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reverse Pair ialah pasangan indeks (i, j) dengan i &lt; j dan A[i] &gt; 2·A[j]. Karena A[i] ≤ 2·A[j] tidak menjamin A[i] ≤ A[j], penghitungan harus dipisahkan dari pengurutan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Rekursi ke kiri dan kanan hingga keduanya terurut. 2) Sapuan hitung: set j = 0; untuk setiap i di L, majukan j selama j &lt; n₂ dan L[i] &gt; 2·R[j], lalu tambahkan j ke total. 3) Jalankan Merge standar lewat L[i] ≤ R[j] agar sub-larik tetap terurut untuk tingkat atas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [2, 4, 3, 5, 1]: paruh kiri [2, 4, 3] → terurut [2, 3, 4] (0 reverse pair), paruh kanan [5, 1] → terurut [1, 5] (5 &gt; 2·1 → 1 reverse pair). Pada penggabungan [2, 3, 4] dan [1, 5]: untuk 2 (2 ≤ 2·1 → +0), untuk 3 (3 &gt; 2·1 → j=1, +1), untuk 4 (4 &gt; 2·1 → +1). Total reverse pairs = 1 + 0 + 2 = 3, yaitu (5,1), (3,1), dan (4,1). Latihan: Lacak kasus dengan bilangan negatif [-5, -5] untuk membuktikan mengapa pengecekan harus memakai 64-bit integer.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketaksamaan linear monotonik A[i] &gt; c·A[j] + d dengan c &gt; 0.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi syarat 4.B menjadi ketaksamaan berbobot, lalu diterapkan ke Skyline 2D di 4.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §2.3 &amp; §4; Laaksonen, Competitive Programmer's Handbook (2018) Bab 3 &amp; Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mencoba menghitung A[i] &gt; 2·A[j] sambil melakukan Merge dalam satu loop yang sama, hingga elemen R[j] di antara A[i]/2 dan A[i] terlewat atau terhitung ganda.</p>
</details>
<details>
<summary><h3>D. Skyline Problem: Penggabungan Kontur Bangunan 2D</h3></summary>
<p><strong>Catatan:</strong> Memecah himpunan gedung persegi panjang jadi dua bagian dan menggabungkan dua garis kontur (skyline) dalam waktu linear seperti Merge Sort.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan masalah geometri Skyline 2D dengan paradigma D&amp;C dan menulis prosedur penggabungan kontur O(n).</p>
<h4>Poin bahasan</h4><ul><li>Representasi gedung (L_i, R_i, H_i) dan format titik kunci kontur (x, h).</li><li>Kasus dasar 1 gedung: [(L, H), (R, 0)].</li><li>Prosedur Merge Skyline: melacak tinggi aktif terkini h₁ dan h₂ lalu mengambil max(h₁, h₂).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Skyline menerima daftar n bangunan berbentuk persegi panjang yang bertumpu pada sumbu-x dengan koordinat [L_i, R_i] dan tinggi H_i, lalu memberi daftar titik sudut minimum yang membentuk siluet luar gabungan semua bangunan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika n == 1, kembalikan [(L, H), (R, 0)]. 2) Bagi daftar jadi paruh kiri dan kanan, hitung S₁ dan S₂ rekursif. 3) Gabungkan S₁ dan S₂ dengan pointer i, j serta tinggi aktif h₁ = 0, h₂ = 0: pilih titik dengan x terkecil, perbarui h₁ atau h₂, hitung tinggi baru max_h = max(h₁, h₂), dan tambahkan (x, max_h) hanya jika max_h berbeda dari tinggi titik sebelumnya.</p>
<h4>Contoh &amp; latihan</h4><p>Gedung 1: [2, 9, 10] → S₁ = [(2,10), (9,0)]; Gedung 2: [3, 7, 15] → S₂ = [(3,15), (7,0)]. Merge: x=2 (h₁=10, h₂=0 → (2,10)); x=3 (h₂=15 → (3,15)); x=7 (h₂=0 → max(10,0)=10 → (7,10)); x=9 (h₁=0 → (9,0)). Hasil kontur = [(2,10), (3,15), (7,10), (9,0)]. Latihan: Gabungkan hasil di atas dengan gedung ke-3 [5, 12, 12] langkah demi langkah.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pendekatan D&amp;C Θ(n log n).</p>
<h4>Keterkaitan</h4><p>Mengalihkan merge 4.C ke kontur bangunan 2D, sebelum disimpan permanen di Merge Sort Tree 4.E. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §5.1; Manber, Introduction to Algorithms: A Creative Approach (1989) §5.6.</p>
<h4>Kesalahan umum</h4><p>Lupa menyaring titik dengan tinggi berulang atau memproses koordinat x yang sama dari S₁ dan S₂ terpisah tanpa memperbarui h₁ dan h₂ serentak, hingga memunculkan lonjakan palsu.</p>
</details>
<details>
<summary><h3>E. Merge Sort Tree untuk Query Rentang Terurut</h3></summary>
<p><strong>Catatan:</strong> Menyimpan semua daftar terurut pada setiap simpul pohon rekursi Merge Sort untuk menjawab query cacah rentang statis dalam O(log² n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun Merge Sort Tree berbiaya ruang Θ(n log n) dan menjawab query jumlah elemen ≤ k pada sub-rentang [L, R].</p>
<h4>Poin bahasan</h4><ul><li>Struktur pohon: setiap simpul [l, r] menyimpan salinan terurut A[l..r].</li><li>Konstruksi berbiaya waktu dan ruang Θ(n log n).</li><li>Query rentang [L, R] lewat O(log n) simpul kanonik disertai Binary Search O(log n) per simpul.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Merge Sort Tree ialah pohon biner lengkap statis di atas larik A[0..n-1] di mana setiap simpul merepresentasikan suatu interval dan menyimpan elemen-elemen interval itu dalam urutan terurut.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bangun simpul daun dengan [A[i]]; simpul induk diperoleh dengan Merge(anak_kiri, anak_kanan). 2) Untuk query banyaknya elemen ≤ k pada [L, R]: jika rentang simpul termuat penuh di [L, R], kembalikan upper_bound(simpul, k); selainnya jumlahkan hasil rekursi anak kiri dan kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [5, 1, 8, 3, 7, 2] (n = 6): Akar [0..5] menyimpan [1, 2, 3, 5, 7, 8]; anak kiri [0..2] menyimpan [1, 5, 8]; anak kanan [3..5] menyimpan [2, 3, 7]. Untuk query banyak elemen ≤ 4 pada rentang [1..4]: dekomposisi mengenai [1..1] ([1]), [2..2] ([8]), dan [3..4] ([3, 7]). Penjumlahan upper_bound memberi 1 + 0 + 1 = 2 elemen (yakni 1 dan 3). Latihan: Hitung total ruang elemen yang disimpan pada Merge Sort Tree untuk n = 16.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk larik statis tanpa pembaruan titik.</p>
<h4>Keterkaitan</h4><p>Menyimpan riwayat merge 4.D untuk query rentang, melengkapi pelacakan indeks asli di 4.F. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 9; de Berg dkk., Comp. Geometry Ed. 3 (2008) §5.3–§5.4.</p>
<h4>Kesalahan umum</h4><p>Memakai Merge Sort Tree saat ada operasi pembaruan nilai larik, yang memaksa pembangunan ulang atau penyisipan O(n) hingga lebih lambat dari Fenwick/Wavelet Tree.</p>
</details>
<details>
<summary><h3>F. Count of Smaller Numbers After Self dengan Indeks Asli</h3></summary>
<p><strong>Catatan:</strong> Menghitung banyaknya elemen di sebelah kanan yang lebih kecil untuk setiap elemen larik sekaligus pakai Merge Sort berbasis pasangan indeks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melacak perpindahan posisi setiap elemen lewat pasangan (nilai, indeks_asli) untuk mengisi larik hasil hitung per elemen.</p>
<h4>Poin bahasan</h4><ul><li>Kebutuhan larik count[0..n-1] per indeks asli (bukan sekadar total global).</li><li>Pengurutan pasangan (A[idx], idx) agar indeks asli tetap terlacak saat elemen berpindah.</li><li>Penambahan jumlah elemen kanan yang sudah terlewati (right_count) ke count[L[i].idx].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan larik A[0..n-1], masalah Count of Smaller Numbers After Self meminta larik hasil C[0..n-1] di mana C[i] = |{j : j &gt; i dan A[j] &lt; A[i]}|.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buat larik pasangan P[i] = (A[i], i). 2) Pada prosedur Merge(P, lo, mid, hi): inisialisasi right_smaller = 0. 3) Jika R[j].val &lt; L[i].val: ambil R[j] dan naikkan right_smaller += 1. 4) Jika L[i].val ≤ R[j].val: ambil L[i] dan tambahkan count[L[i].idx] += right_smaller. 5) Saat R habis dan L bersisa, tambahkan right_smaller ke semua sisa L.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [5, 2, 6, 1] → P = [(5,0), (2,1), (6,2), (1,3)]: Paruh kiri [(5,0), (2,1)] jadi [(2,1), (5,0)] dengan count[0] += 1 (dari 2). Paruh kanan [(6,2), (1,3)] jadi [(1,3), (6,2)] dengan count[2] += 1 (dari 1). Penggabungan akhir [(2,1), (5,0)] dan [(1,3), (6,2)]: ambil (1,3) (right_smaller=1); ambil (2,1) → count[1] += 1; ambil (5,0) → count[0] += 1; ambil (6,2). Hasil akhir count = [2, 1, 1, 0]. Latihan: Telusuri proses untuk A = [4, 3, 2, 1].</p>
<h4>Batas Cakupan</h4><p>Membatasi solusi pada metode Merge Sort dengan indeks asli Θ(n log n).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dari query 4.E dengan indeks asli, sebelum beralih ke partisi in-place Bab 5. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §5.3; Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) §2.2 &amp; §2.5.</p>
<h4>Kesalahan umum</h4><p>Memakai syarat R[j].val ≤ L[i].val alih-alih `&lt;` saat menaikkan right_smaller, hingga elemen bernilai sama di sebelah kanan ikut terhitung jadi lebih kecil.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Quicksort: Partisi Lomuto, Hoare, dan Tiga-Arah</h2></summary>
<p><strong>Catatan:</strong> Membedah algoritma Quicksort mulai dari skema partisi Lomuto dan Hoare, Randomized Quicksort, partisi tiga-arah untuk duplikat, hingga Dual-Pivot dan Introsort.</p>
<details>
<summary><h3>A. Skema Partisi Lomuto dan Invarian Daerah</h3></summary>
<p><strong>Catatan:</strong> Memformalkan partisi satu-arah Lomuto dengan pivot di ujung kanan dan membuktikan kebenaran empat wilayah invarian selama iterasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri partisi Lomuto serta memahami alasan mengapa partisi ini melakukan lebih banyak pertukaran dibanding Hoare.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan pivot x = A[hi] dan pemeliharaan indeks batas i.</li><li>Empat daerah invarian: ≤ x di [lo..i], &gt; x di [i+1..j-1], belum diproses [j..hi-1], pivot di [hi].</li><li>Degradasi Θ(n²) jika semua elemen larik bernilai sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partisi Lomuto memindahkan elemen-elemen A[lo..hi] di sekitar pivot x = A[hi] pakai satu penunjuk batas i hingga pada akhir loop, x ditempatkan pada posisi final q = i + 1 dengan A[lo..q-1] ≤ x &lt; A[q+1..hi].</p>
<h4>Rumus &amp; prosedur</h4><p>1) x = A[hi], i = lo - 1. 2) Untuk j = lo hingga hi - 1: jika A[j] ≤ x, maka i += 1 dan tukar A[i] ↔ A[j]. 3) Tukar A[i+1] ↔ A[hi], lalu kembalikan i + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [2, 8, 7, 1, 3, 5, 6, 4] (pivot x = 4): i=-1. j=0 (2≤4): i=0, [2,8,7,1,3,5,6,4]. j=1,2 (8,7&gt;4). j=3 (1≤4): i=1, tukar A[1]↔A[3] → [2,1,7,8,3,5,6,4]. j=4 (3≤4): i=2, tukar A[2]↔A[4] → [2,1,3,8,7,5,6,4]. j=5,6 (&gt;4). Akhir: tukar A[3]↔A[7] → [2,1,3,4,7,5,6,8], q = 3 dalam 4 pertukaran. Latihan: Hitung jumlah pertukaran yang dilakukan partisi Lomuto pada larik identik [5, 5, 5, 5, 5].</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme partisi in-place Lomuto.</p>
<h4>Keterkaitan</h4><p>Berkebalikan dengan Bab 3, Quicksort memindahkan kerja ke partisi Lomuto sebelum Hoare di 5.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §7.1; Bentley, Programming Pearls Ed. 2 (2000) Kolom 11.</p>
<h4>Kesalahan umum</h4><p>Memakai partisi Lomuto pada data yang sudah terurut atau penuh elemen identik tanpa pengacakan/tiga-arah hingga kedalaman rekursi mencapai n.</p>
</details>
<details>
<summary><h3>B. Skema Partisi Hoare dan Efisiensi Pertukaran</h3></summary>
<p><strong>Catatan:</strong> Mempelajari partisi dua-ujung asli karya C.A.R. Hoare yang memangkas jumlah pertukaran hingga tiga kali lebih sedikit daripada Lomuto.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan partisi Hoare beserta batas panggilan rekursif yang tepat (lo..p dan p+1..hi).</p>
<h4>Poin bahasan</h4><ul><li>Dua pointer i dan j bergerak dari ujung kiri dan kanan saling mendekat.</li><li>Mengapa elemen pivot bisa ikut berpindah dan tidak harus berada tepat di indeks kembalian p.</li><li>Perbandingan rata-rata pertukaran: Hoare n/6 vs Lomuto n/2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partisi Hoare memindai A[lo..hi] dari dua arah memakai pivot x = A[lo] (atau acak) hingga pointer i menemukan elemen ≥ x dan j menemukan elemen ≤ x, lalu menukarnya sampai i ≥ j, menjamin ∀ u ≤ j &lt; v: A[u] ≤ x ≤ A[v].</p>
<h4>Rumus &amp; prosedur</h4><p>1) x = A[lo]; i = lo - 1; j = hi + 1. 2) Loop: naikkan i selama A[i] &lt; x; turunkan j selama A[j] &gt; x. 3) Jika i ≥ j, kembalikan j. 4) Tukar A[i] ↔ A[j]. 5) Rekursi pada Quicksort(A, lo, j) dan Quicksort(A, j + 1, hi).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [5, 3, 8, 4, 2, 7, 1, 6] (x = A[0] = 5): i=0 (5≥5), j=6 (1≤5) → tukar → [1, 3, 8, 4, 2, 7, 5, 6]. Berikutnya i=2 (8≥5), j=4 (2≤5) → tukar → [1, 3, 2, 4, 8, 7, 5, 6]. Berikutnya i=4 (8≥5), j=3 (4≤5), sebab i ≥ j berhenti dan kembalikan j = 3. Partisi [1, 3, 2, 4] ≤ 5 dan [8, 7, 5, 6] ≥ 5 selesai hanya dalam 2 pertukaran! Latihan: Buktikan mengapa memilih x = A[hi] pada Hoare dengan rekursi (lo, j) dan (j+1, hi) bisa memicu infinite loop.</p>
<h4>Batas Cakupan</h4><p>Fokus pada partisi Hoare dua-arah; optimasi sentinel dan branchless partitioning dibahas pada sistem berkinerja tinggi.</p>
<h4>Keterkaitan</h4><p>Mengatasi pertukaran berlebih Lomuto 5.A, partisi Hoare dianalisis dengan pivot acak pada 5.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §7.1 soal 7-1; Hoare, The Computer Journal 5(1) (1962) &amp; Sedgewick &amp; Wayne Ed. 4 §2.3.</p>
<h4>Kesalahan umum</h4><p>Memanggil rekursi Quicksort(A, lo, j-1) pada partisi Hoare (meniru Lomuto), yang memicu elemen A[j] terlewat dan hasil tidak terurut.</p>
</details>
<details>
<summary><h3>C. Randomized Quicksort dan Analisis Nilai Harapan Perbandingan</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa pemilihan pivot acak menghilangkan pola masukan patologis dan menjamin waktu harapan Θ(n log n) untuk semua masukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung jumlah perbandingan yang diharapkan pada Randomized Quicksort memakai peubah acak indikator.</p>
<h4>Poin bahasan</h4><ul><li>Penukaran acak A[rand(lo, hi)] dengan pivot sebelum partisi.</li><li>Probabilitas elemen z_i dan z_j dibandingkan tepat 2 / (j - i + 1).</li><li>Derivasi E[X] = 2n·H_n ≈ 1,386·n log₂ n perbandingan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Randomized Quicksort memilih indeks pivot seragam acak dari rentang aktif [lo, hi] di setiap panggilan rekursif, hingga ekspektasi waktu eksekusi tidak bergantung pada urutan masukan awal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Misalkan z₁ &lt; z₂ &lt; ... &lt; z_n ialah elemen terurut. 2) z_i dan z_j dibandingkan jika dan hanya jika salah satunya terpilih jadi pivot pertama di himpunan {z_i, ..., z_j}, dengan peluang 2 / (j - i + 1). 3) E[X] = Σ_{i=1}^{n-1} Σ_{j=i+1}^n 2/(j - i + 1) ≤ 2n · Σ_{k=2}^n (1/k) &lt; 2n ln n ≈ 1,386 n log₂ n.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 100 elemen berbeda, batas atas ekspektasi perbandingan menurut 2n(ln n) ialah 2·100·ln(100) ≈ 921 perbandingan, atau memakai rumus eksak 2(n+1)H_n - 4n = 202·(5,187) - 400 ≈ 648 perbandingan (jauh di bawah kasus terburuk n(n-1)/2 = 4.950). Latihan: Hitung probabilitas dua elemen terkecil z₁ dan z₂ dibandingkan langsung dalam Randomized Quicksort untuk n = 10.</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis ekspektasi perbandingan Quicksort.</p>
<h4>Keterkaitan</h4><p>Menghilangkan bias input terurut 5.B lewat acak, lalu ditangani duplikat tiga-arah di 5.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §7.3 &amp; §7.4.2; Kleinberg &amp; Tardos, Algorithm Design (2005) §13.5.</p>
<h4>Kesalahan umum</h4><p>Mengira pengacakan larik satu kali di awal (shuffle) tetap rentan atas pola jahat tertentu saat membandingkan banyak duplikat, padahal keduanya tetap butuh penanganan duplikat.</p>
</details>
<details>
<summary><h3>D. Partisi Tiga-Arah (Dutch National Flag) untuk Kunci Duplikat</h3></summary>
<p><strong>Catatan:</strong> Memecah larik jadi tiga zona (&lt; pivot, == pivot, &gt; pivot) hingga semua elemen yang sama dengan pivot langsung selesai pada satu tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan 3-Way Quicksort Dijkstra untuk mempercepat pengurutan hingga Θ(n) saat jumlah kunci unik sedikit.</p>
<h4>Poin bahasan</h4><ul><li>Tiga pointer lt, i, gt menjaga invarian empat zona: &lt; v, == v, belum diperiksa, &gt; v.</li><li>Pemangkasan semua blok tengah [lt..gt] dari panggilan rekursi berikut.</li><li>Kompleksitas adaptif entropi-optimal Θ(n·H) dengan H ialah entropi frekuensi kunci.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partisi Tiga-Arah (masalah Bendera Belanda oleh Dijkstra) membagi A[lo..hi] di sekitar pivot v jadi A[lo..lt-1] &lt; v, A[lt..gt] == v, dan A[gt+1..hi] &gt; v, lalu hanya merekursi ke [lo..lt-1] dan [gt+1..hi].</p>
<h4>Rumus &amp; prosedur</h4><p>1) lt = lo, i = lo + 1, gt = hi, v = A[lo]. 2) Selama i ≤ gt: jika A[i] &lt; v tukar A[lt]↔A[i], lt+=1, i+=1; jika A[i] &gt; v tukar A[i]↔A[gt], gt-=1 (i tetap!); jika A[i] == v, i+=1. 3) Rekursi pada [lo, lt-1] dan [gt+1, hi].</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [4, 2, 4, 8, 4, 1, 4, 4] (v = 4): lt=0, i=1, gt=7. i=1 (2&lt;4) → tukar lt=0,1 → [2,4,4,8,4,1,4,4], lt=1, i=2. i=2 (4==4) → i=3. i=3 (8&gt;4) → tukar gt=7 → [2,4,4,4,4,1,4,8], gt=6 (i tetap 3). i=3,4 (4==4) → i=5. i=5 (1&lt;4) → tukar lt=1 → [2,1,4,4,4,4,4,8], lt=2, i=6. i=6 (4==4) → i=7 &gt; gt. Lima angka 4 terkunci di [2..6] sekaligus! Latihan: Hitung biaya 3-Way Quicksort pada larik berukuran 10⁶ yang hanya berisi nilai 0, 1, dan 2.</p>
<h4>Batas Cakupan</h4><p>Fokus pada partisi tiga-arah satu pivot.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan partisi 5.C untuk kunci duplikat, lalu digabung ke Dual-Pivot dan Introsort 5.E. Sumber: Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) §2.3; Bentley &amp; McIlroy, Software—Practice and Experience 23(11) (1993).</p>
<h4>Kesalahan umum</h4><p>Menaikkan indeks `i` setelah menukar `A[i]` dengan `A[gt]` pada cabang `A[i] &gt; v`, padahal elemen pindahan dari `A[gt]` belum pernah diperiksa.</p>
</details>
<details>
<summary><h3>E. Dual-Pivot Quicksort dan Introsort (Fallback ke Heapsort)</h3></summary>
<p><strong>Catatan:</strong> Mempelajari optimasi standar pustaka industri: Dual-Pivot Quicksort (Java) serta Introsort (C++ std::sort) yang menjamin batas terburuk O(n log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan alasan efisiensi cache pada Dual-Pivot Quicksort serta mekanisme batas kedalaman rekursi pada Introsort.</p>
<h4>Poin bahasan</h4><ul><li>Dual-Pivot Yaroslavskiy: membagi larik jadi 3 partisi dengan 2 pivot p₁ ≤ p₂.</li><li>Pengurangan lalu lintas cache memory dan perbandingan (sekitar 1,9n ln n, namun cache miss 20% lebih rendah).</li><li>Introsort Musser: beralih ke Heapsort jika kedalaman rekursi melewati 2·⌊log₂ n⌋.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Introsort (Introspective Sort) ialah algoritma hibrida yang memulai pengurutan dengan Quicksort, memantau kedalaman rekursi hingga batas 2·⌊log₂ n⌋, dan beralih ke Heapsort jika batas terlampaui serta Insertion Sort pada sub-larik kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan depth_limit = 2·⌊log₂ n⌋. 2) Jika ukuran sub-larik ≤ 16, jalankan Insertion Sort. 3) Jika depth_limit == 0, jalankan Heapsort pada sub-larik aktif. 4) Selainnya pilih pivot Median-of-Three, partisi, dan rekursi dengan depth_limit - 1 (lakukan tail-call optimization pada paruh terbesar).</p>
<h4>Contoh &amp; latihan</h4><p>Pada C++ std::sort untuk n = 1.024.000 elemen, depth_limit = 2·⌊log₂(1.024.000)⌋ = 2·19 = 38. Pada masukan biasa, kedalaman rekursi Quicksort rata-rata hanya ~20 hingga Heapsort tidak pernah dipanggil; namun pada masukan jahat (killer sequence) yang memicu partisi 1:n-1, pada tingkat ke-38 Introsort langsung beralih ke Heapsort hingga total waktu tetap terjaga di O(n log n). Latihan: Hitung batas kedalaman Introsort untuk n = 10⁶ dan jelaskan mengapa tail-call pada sub-larik lebih kecil menjaga stack ruang di O(log n).</p>
<h4>Batas Cakupan</h4><p>Fokus pada desain arsitektur Dual-Pivot dan Introsort.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dengan pengaman Introsort 5.D, membuka partisi yang sama untuk seleksi Bab 6. Sumber: Musser, Software—Practice and Experience 27(8) (1997) untuk Introsort; Wild &amp; Nebel, ESA (2012) &amp; Sedgewick &amp; Wayne Ed. 4 §2.3.</p>
<h4>Kesalahan umum</h4><p>Melakukan rekursi biasa pada kedua cabang tanpa tail-call elimination pada cabang terbesar, yang memungkinkan penggunaan stack frame membengkak hingga O(n).</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Seleksi Linear: Quickselect dan Median of Medians (BFPRT)</h2></summary>
<p><strong>Catatan:</strong> Memecahkan masalah pencarian elemen terkecil ke-k (Order Statistics) dalam waktu rata-rata dan kasus terburuk Θ(n) tanpa mengurutkan semua larik.</p>
<details>
<summary><h3>A. Masalah Order Statistics dan Quickselect Acak</h3></summary>
<p><strong>Catatan:</strong> Memodifikasi Quicksort dengan hanya menelusuri satu cabang partisi yang memuat peringkat k target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan Randomized Quickselect untuk menemukan elemen terkecil ke-k dalam waktu ekspektasi Θ(n).</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan fundamental dari Quicksort: hanya 1 panggilan rekursif (Decrease-and-Conquer).</li><li>Penyesuaian peringkat k saat masuk ke partisi kanan: k' = k - (rank_pivot).</li><li>Aplikasi langsung: pencarian median, persentil, dan Top-K elemen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah seleksi meminta elemen dengan peringkat ke-k (1 ≤ k ≤ n) pada himpunan A[lo..hi]. Quickselect mempartisi A di sekitar pivot acak jadi indeks q; jika q == target, selesai, jika tak hanya menelusuri satu sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih pivot acak dan partisi A[lo..hi] hingga pivot berada di indeks q. 2) Hitung peringkat lokal m = q - lo + 1. 3) Jika k == m, kembalikan A[q]; jika k &lt; m, rekursi pada Quickselect(A, lo, q - 1, k); selainnya rekursi pada Quickselect(A, q + 1, hi, k - m).</p>
<h4>Contoh &amp; latihan</h4><p>Mencari elemen terkecil ke-4 (k = 4) pada A = [9, 3, 7, 1, 8, 2, 5]: Misal pivot terpilih 5 → partisi memberi [3, 1, 2, 5, 9, 7, 8] dengan q = 3 (m = 4). Karena k == m (4 == 4), jawabannya langsung ditemukan yaitu 5. Jika sebelumnya dicari k = 6, maka rekursi hanya masuk ke kanan [9, 7, 8] dengan peringkat baru k' = 6 - 4 = 2. Latihan: Lacak pencarian median (k = 5) pada larik [12, 4, 19, 7, 2, 15, 8, 21, 10] dengan pivot indeks tengah.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas seleksi pada larik di memori utama.</p>
<h4>Keterkaitan</h4><p>Mengadaptasi partisi Bab 5 ke satu cabang saja, kinerja rata-rata vs terburuknya dikaji di 6.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §9.1–§9.2; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §2.4.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangi k dengan jumlah elemen partisi kiri + 1 (k - m) saat melompat ke sub-larik kanan, hingga hasil mengarah ke peringkat yang salah.</p>
</details>
<details>
<summary><h3>B. Analisis Kasus Rata-Rata vs Kasus Terburuk Quickselect</h3></summary>
<p><strong>Catatan:</strong> Menurunkan rekurensi ekspektasi waktu linear Θ(n) pada Quickselect acak dan membandingkannya dengan kasus terburuk Θ(n²).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan matematis mengapa ekspektasi biaya Quickselect hanya linear sementara Quicksort n log n.</p>
<h4>Poin bahasan</h4><ul><li>Rekurensi kasus seimbang: T(n) = T(n/2) + c·n = 2c·n = Θ(n) (deret geometri).</li><li>Analisis formal via fase: peluang pivot mendarat di seperempat tengah [n/4, 3n/4] ialah 1/2.</li><li>Kasus terburuk Θ(n²) jika pivot selalu minimum atau maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dengan pivot acak, ukuran submasalah pada Quickselect menyusut minimal oleh faktor 3/4 dengan peluang 1/2 pada setiap langkah, memberi ekspektasi jumlah operasi linear 4c·n.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Deret geometri ideal: n + n/2 + n/4 + ... = 2n. 2) Untuk analisis acak ketat: bagi eksekusi ke fase k saat ukuran berada di [(3/4)^(k+1) n, (3/4)^k n]. Ekspektasi langkah dalam satu fase ialah 2, hingga E[T(n)] ≤ Σ_{k=0}^∞ 2·c·(3/4)^k n = 8c·n = O(n) (dan analisis lebih ketat memberi 3,39n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 1.000.000 elemen, Quicksort melakukan rata-rata ~27,7 juta perbandingan, sementara Quickselect rata-rata hanya butuh sekitar 3,4 juta perbandingan (tidak lebih dari ~4n). Namun pada larik terurut tanpa pengacakan dengan memilih ujung kanan mencari elemen terkecil (k=1), perbandingan membengkak jadi 10⁶·10⁶/2 ≈ 5·10¹¹! Latihan: Buktikan dengan substitusi bahwa T(n) ≤ (1/n)·Σ_{q=1}^n T(max(q-1, n-q)) + c·n berorde O(n).</p>
<h4>Batas Cakupan</h4><p>Membatasi analisis pada kunci unik atau penanganan duplikat via 3-way partition.</p>
<h4>Keterkaitan</h4><p>Menjelaskan celah O(n) vs O(n²) Quickselect 6.A, mendorong pivot deterministik BFPRT di 6.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §9.2; Kleinberg &amp; Tardos, Algorithm Design (2005) §13.5.</p>
<h4>Kesalahan umum</h4><p>Mengira T(n) = T(n/2) + n juga memberi O(n log n) seperti T(n) = 2T(n/2) + n, padahal hanya ada 1 cabang hingga jumlah kerja per tingkat menyusut geometris.</p>
</details>
<details>
<summary><h3>C. Algoritma Blum-Floyd-Pratt-Rivest-Tarjan (BFPRT) Grup-5</h3></summary>
<p><strong>Catatan:</strong> Menjamin batas waktu kasus terburuk Θ(n) pada seleksi deterministik pakai teknik pemecahan grup berukuran 5 dan pencarian median dari median.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menguraikan 5 tahap algoritma Median of Medians (BFPRT) operasional dan deterministik.</p>
<h4>Poin bahasan</h4><ul><li>Pembagian n elemen jadi ⌈n/5⌉ kelompok berukuran 5.</li><li>Pencarian median tiap kelompok langsung (Insertion Sort 5 elemen).</li><li>Pemanggilan rekursif Select untuk menemukan median x* dari himpunan median.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma BFPRT (Blum, Floyd, Pratt, Rivest, Tarjan, 1973) ialah prosedur seleksi deterministik yang memilih pivot x* jadi median dari median kelompok-kelompok berukuran 5 agar partisi dijamin tidak pernah ekstrem.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bagi n elemen jadi ⌊n/5⌋ grup penuh beranggota 5 (dan sisa ≤ 4). 2) Urutkan tiap grup untuk mendapatkan ⌈n/5⌉ nilai median. 3) Panggil rekursif x* = Select(medians, ⌈⌈n/5⌉ / 2⌉). 4) Partisi larik awal di sekitar x* hingga x* berada di indeks m. 5) Rekursi pada sisi kiri atau kanan lewat nilai k vs m.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan 15 elemen: Grup 1=[12, 3, 7, 9, 1] (median=7), Grup 2=[15, 8, 2, 14, 6] (median=8), Grup 3=[11, 4, 10, 13, 5] (median=10). Kumpulan median = [7, 8, 10] memberi pivot x* = 8. Partisi atas x* = 8 menempatkan 7 elemen &lt; 8 di kiri ([1, 3, 7, 2, 6, 4, 5]), pivot 8 di tengah (indeks ke-8), dan 7 elemen &gt; 8 di kanan. Jika dicari k = 5, hanya sub-larik kiri (7 elemen) yang diteruskan. Latihan: Mengapa ukuran grup 3 gagal memberi waktu linear O(n) sementara grup 5 dan 7 berhasil?</p>
<h4>Batas Cakupan</h4><p>Fokus pada grup standar berukuran 5; varian optimasi konstanta seperti Alexandrescu (Adaptive Quickselect) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menggantikan pivot acak 6.B dengan grup-5 BFPRT, jaminan keseimbangannya dibuktikan di 6.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §9.3; Blum dkk., Journal of Computer and System Sciences 7(4) (1973).</p>
<h4>Kesalahan umum</h4><p>Mengurutkan semua larik median dengan Quicksort O(n log n) alih-alih memanggil fungsi Select rekursif, yang merusak jaminan waktu linear kasus terburuk.</p>
</details>
<details>
<summary><h3>D. Bukti Ketaksamaan 3n/10 dan Kompleksitas Θ(n) Terburuk</h3></summary>
<p><strong>Catatan:</strong> Membuktikan geometris bahwa pivot Median of Medians menjamin minimal 3n/10 elemen berada di tiap sisi partisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan relasi rekurensi T(n) ≤ T(⌈n/5⌉) + T(7n/10 + 6) + c·n dan membuktikannya berorde O(n).</p>
<h4>Poin bahasan</h4><ul><li>Penghitungan grup yang mediannya ≥ x*: paling sedikit setengah dari ⌈n/5⌉ grup.</li><li>Setiap grup itu menyumbang minimal 3 elemen ≥ x* (kecuali grup x* dan grup sisa).</li><li>Bukti bahwa 1/5 + 7/10 = 9/10 &lt; 1 hingga total ukuran submasalah menyusut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada matriks 5 × ⌈n/5⌉ yang diurutkan per kolom dan diurutkan lewat baris tengahnya (x*), kuadran kanan-bawah berisi elemen-elemen yang dijamin ≥ x*, sementara kuadran kiri-atas dijamin ≤ x*.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Banyak elemen ≥ x* minimal 3·(⌈(1/2)⌈n/5⌉⌉ - 2) ≥ 3n/10 - 6. 2) Oleh sebab itu, sisi terbesar setelah partisi berukuran maksimal n - (3n/10 - 6) = 7n/10 + 6. 3) Relasi rekurensi: T(n) ≤ T(⌈n/5⌉) + T(7n/10 + 6) + c·n. 4) Karena (1/5) + (7/10) = 9/10 &lt; 1, substitusi T(n) ≤ a·n memberi T(n) ≤ 20c·n = Θ(n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 100 elemen (20 grup beranggota 5): separuh dari 20 grup ialah 10 grup; kurangi 2 grup (grup x* dan antisipasi sisa pada n tak habis dibagi 5) tersisa 8 grup × 3 = 24 elemen (atau tepat 10×3 - 6 = 24 untuk n=100 dengan grup utuh menyumbang minimal 9×3 + 2 = 29 elemen &gt; x* (atau 30 elemen termasuk x*)). Sisi terburuk hanya menyisakan ≤ 70 + 6 = 76 elemen. Dengan grup ukuran 3, proporsinya jadi 1/3 + 2/3 = 1 yang gagal menyusutkan total kerja jadi linear (jadi O(n log n))! Latihan: Hitung jumlah koefisien total pada ukuran grup 7 dan periksa apakah kurang dari 1.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bukti ukuran grup 5; analisis konstanta tepat pada batas bawah perbandingan (sekitar 2,95n) tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Membuktikan waktu Θ(n) terburuk BFPRT 6.C, mendasari seleksi berbobot dan k-terdekat di 6.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §9.3; Erickson, Algorithms (2019) §1.8.</p>
<h4>Kesalahan umum</h4><p>Lupa mengecualikan grup yang berisi x* dan grup terakhir yang mungkin beranggota kurang dari 5 elemen saat menghitung batas bawah 3n/10.</p>
</details>
<details>
<summary><h3>E. Aplikasi Seleksi: Weighted Median dan K-Closest Elements</h3></summary>
<p><strong>Catatan:</strong> Menerapkan seleksi linear untuk menemukan median berbobot (meminimalkan jarak berbobot 1D) serta menemukan K titik terdekat dari suatu pusat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelesaikan masalah Weighted Median dan K-Closest Elements dalam waktu Θ(n) pakai seleksi berulang.</p>
<h4>Poin bahasan</h4><ul><li>Definisi Weighted Median x_k: Σ_{x_i &lt; x_k} w_i &lt; 1/2 dan Σ_{x_i &gt; x_k} w_i ≤ 1/2.</li><li>Pencarian Weighted Median via D&amp;C: temukan median tak berbobot, jumlahkan bobot kiri/kanan, lalu buang separuh.</li><li>K-Closest Points to Origin / Target dalam Θ(n) dengan Quickselect atas jarak kuadrat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan n titik x₁, ..., x_n dengan bobot positif w₁, ..., w_n (Σ w_i = 1), Weighted Median ialah nilai x_k yang membagi bobot total tepat di ambang 1/2 dan ialah solusi optimal fasilitas lokasi 1D (Post Office Problem).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika n ≤ 2, pilih langsung. 2) Cari median x_m (lewat nilai x) memakai Select Θ(n). 3) Partisi jadi L (&lt; x_m) dan R (&gt; x_m); hitung W_L = Σ_{x ∈ L} w dan W_R = Σ_{x ∈ R} w. 4) Jika W_L &lt; 1/2 dan W_R ≤ 1/2, kembalikan x_m. 5) Jika W_L ≥ 1/2, tambahkan w_m ke x_m atau buang R dan rekursi pada L (dengan target bobot tetap); selainnya tambahkan W_L + w_m ke elemen batas R atau kurangi ambang bobot dan rekursi pada R.</p>
<h4>Contoh &amp; latihan</h4><p>Titik x = [10, 35, 5, 20] dengan bobot w = [0,1, 0,3, 0,2, 0,4]: Median x ialah 20 (atau 10); pada x_m = 20: W_L (untuk 5, 10) = 0,2 + 0,1 = 0,3 &lt; 0,5 dan W_R (untuk 35) = 0,3 ≤ 0,5. Kedua syarat terpenuhi, hingga Weighted Median ialah x = 20 (total jarak berbobot: 0,2·15 + 0,1·10 + 0,4·0 + 0,3·15 = 8,5, minimum di antara semua titik). Latihan: Rancang algoritma Θ(n) mencari K elemen terdekat atas suatu target T di larik tak terurut.</p>
<h4>Batas Cakupan</h4><p>Fokus pada dimensi 1D untuk Weighted Median (yang identik dengan Post Office 1D).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dengan aplikasi seleksi 6.D, beralih ke D&C aljabar perpangkatan di Bab 7. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §9 soal 9-2 (Weighted Median); Skiena, Algorithm Design Manual Ed. 3 (2020) §4.10.</p>
<h4>Kesalahan umum</h4><p>Membuang bobot elemen median w_m begitu saja saat membuang separuh elemen pada Weighted Median tanpa menggabungkan bobotnya ke elemen pivot, yang menggeser titik keseimbangan 0,5.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Perpangkatan Cepat dan Eksponensiasi Matriks</h2></summary>
<p><strong>Catatan:</strong> Memangkas kompleksitas perpangkatan skalar, perpangkatan modular, serta perpangkatan matriks persegi dari linear O(n) jadi logaritmik O(log n) memakai Binary Exponentiation.</p>
<details>
<summary><h3>A. Binary Exponentiation (Exponentiation by Squaring) Iteratif dan Rekursif</h3></summary>
<p><strong>Catatan:</strong> Mengurai representasi biner eksponen n menghitung xⁿ dalam tepat ⌊log₂ n⌋ pengkuadratan dan paling banyak popcount(n) perkalian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan Binary Exponentiation baik rekursif maupun iteratif dengan ruang tambahan O(1).</p>
<h4>Poin bahasan</h4><ul><li>Dekomposisi eksponen: xⁿ = (x^(n/2))² untuk n genap dan x·(x^((n-1)/2))² untuk n ganjil.</li><li>Versi iteratif berdasar bit LSB dari n (n &amp; 1 dan n &gt;&gt;= 1).</li><li>Kompleksitas jumlah operasi aritmetika Θ(log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Binary Exponentiation (Exponentiation by Squaring) ialah teknik D&amp;C yang menghitung aⁿ dengan menguadratkan basis berulang dan mengalikan hasil akumulator hanya pada bit eksponen bernilai 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Set res = 1, base = a. 2) Selama n &gt; 0: jika (n &amp; 1) == 1, set res = res · base. 3) Set base = base · base dan n = n &gt;&gt; 1. 4) Kembalikan res.</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung 3¹³ (13 = 1101₂): Awal res=1, base=3, n=13. Bit 0 (1): res=1·3=3, base=3²=9, n=6. Bit 1 (0): res=3, base=9²=81, n=3. Bit 2 (1): res=3·81=243, base=81²=6.561, n=1. Bit 3 (1): res=243·6.561=1.594.323, n=0. Total hanya 3 pengkuadratan + 3 perkalian hasil (6 operasi) alih-alih 12 perkalian beruntun. Latihan: Lacak nilai (res, base, n) menghitung 2¹⁹ (19 = 10011₂).</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan perkalian dua skalar berbiaya O(1) (fixed-width integer).</p>
<h4>Keterkaitan</h4><p>Mengubah pola bagi-dua Bab 2 menjadi pemangkatan biner, langsung diterapkan ke modulo di 7.B. Sumber: Knuth, TAOCP Vol. 2 Ed. 3 (1997) §4.6.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.6.</p>
<h4>Kesalahan umum</h4><p>Menulis pemanggilan rekursif `pow(x, n//2) * pow(x, n//2)` dua kali tanpa menyimpannya ke variabel sementara `half`, yang mengubah kompleksitas dari O(log n) kembali jadi O(n).</p>
</details>
<details>
<summary><h3>B. Modular Exponentiation untuk Kriptografi dan Aritmetika Besar</h3></summary>
<p><strong>Catatan:</strong> Menerapkan reduksi modulo m di setiap langkah pengkuadratan dan perkalian guna mencegah integer overflow pada perhitungan aⁿ mod m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung aⁿ mod m untuk eksponen berukuran sangat besar serta menerapkan Teorema Kecil Fermat untuk penyederhanaan eksponen.</p>
<h4>Poin bahasan</h4><ul><li>Sifat distributif modulo: (A · B) mod m = ((A mod m) · (B mod m)) mod m.</li><li>Pencegahan overflow 64-bit saat m ≤ 10⁹ (atau memakai 128-bit integer untuk m ≤ 10¹⁸).</li><li>Peran utama dalam pertukaran kunci Diffie-Hellman dan enkripsi/dekripsi RSA.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modular Exponentiation menghitung aⁿ mod m dalam waktu O(log n) operasi modular, memastikan hasil antara tidak pernah melampaui m² - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Set res = 1 % m, base = a % m. 2) Selama n &gt; 0: jika n ganjil, res = (res * base) % m; base = (base * base) % m; n &gt;&gt;= 1. 3) Jika p prima dan a ≢ 0 (mod p), maka aⁿ mod p = a^(n mod (p-1)) mod p.</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung 5¹¹⁷ mod 19: Karena 19 prima, 5¹⁸ ≡ 1 (mod 19), hingga 117 mod 18 = 9. Cukup hitung 5⁹ mod 19 (9 = 1001₂): base=5 (res=5), base=25≡6, base=36≡17, base=289≡4 (res=5·4 mod 19 = 1). Jadi 5¹¹⁷ mod 19 = 1. Verifikasi: 5⁹ = 1.953.125 = 102.796 · 19 + 1. Latihan: Hitung 7²⁵⁶ mod 13 bertahap dengan Binary Exponentiation dan bandingkan dengan reduksi Fermat.</p>
<h4>Batas Cakupan</h4><p>Fokus pada algoritma modular exponentiation klasik.</p>
<h4>Keterkaitan</h4><p>Menyisipkan modulo di tiap kuadrat 7.A, sebelum memperluas operator skalar ke matriks di 7.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.6; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §1.2.2.</p>
<h4>Kesalahan umum</h4><p>Melakukan `% m` hanya di akhir fungsi setelah menghitung aⁿ utuh, yang langsung memicu integer overflow atau ledakan ukuran BigInteger.</p>
</details>
<details>
<summary><h3>C. Matrix Exponentiation untuk Relasi Rekurensi Linear</h3></summary>
<p><strong>Catatan:</strong> Mengubah relasi rekurensi linear berkoefisien konstan berorde k jadi perkalian matriks k×k berpangkat n dalam waktu O(k³ log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun matriks transisi M berukuran k×k menghitung suku ke-n relasi rekurensi linear seperti Fibonacci dalam O(log n).</p>
<h4>Poin bahasan</h4><ul><li>Konstruksi matriks transisi pendamping (companion matrix) dari persamaan rekurensi.</li><li>Penerapan Binary Exponentiation pada perkalian matriks asosiatif.</li><li>Kompleksitas O(k³ log n) untuk orde k (jauh lebih cepat daripada O(n) saat n = 10¹⁸).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk rekurensi linear homogen f(n) = c₁f(n-1) + c₂f(n-2) + ... + c_k f(n-k), vektor keadaan V_n = [f(n), ..., f(n-k+1)]ᵀ memenuhi V_n = M^(n-k+1) · V_{k-1} dengan M berdimensi k×k.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Susun baris ke-1 matriks M dari koefisien [c₁, c₂, ..., c_k], dan letakkan 1 pada sub-diagonal M[i][i-1] = 1 (baris i ≥ 2). 2) Hitung P = M^(n-1) memakai Binary Exponentiation matriks dengan identitas I_k. 3) Kalikan P dengan vektor basis V₀.</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung Fibonacci F(10) (F(0)=0, F(1)=1) dengan M = [[1, 1], [1, 0]]: M² = [[2, 1], [1, 1]], M⁴ = [[5, 3], [3, 2]], M⁸ = [[34, 21], [21, 13]]. Untuk F(10), hitung M⁹ = M⁸ · M = [[55, 34], [34, 21]]. Maka [F(10), F(9)]ᵀ = M⁹ · [1, 0]ᵀ = [55, 34]ᵀ, memberi F(10) = 55 dalam 4 perkalian matriks 2×2. Latihan: Susun matriks transisi 3×3 untuk Tribonacci T(n) = T(n-1) + T(n-2) + T(n-3) dan hitung T(6).</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk rekurensi linear berkoefisien konstan.</p>
<h4>Keterkaitan</h4><p>Mengangkat pangkat biner 7.B ke matriks untuk rekurensi linear, lalu ke graf unit di 7.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 23; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.6 &amp; §4.</p>
<h4>Kesalahan umum</h4><p>Salah mengindeks pangkat matriks (menghitung Mⁿ alih-alih M^(n-1) atas vektor [F(1), F(0)]ᵀ) hingga memberi F(n+1) (off-by-one).</p>
</details>
<details>
<summary><h3>D. Aplikasi Eksponensiasi Matriks pada Keterjangkauan Graf Berbobot-Unit</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat aljabar matriks ketetanggaan A yang dipangkatkan k menghitung banyaknya jalur tepat sepanjang k langkah pada graf berarah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan masalah penghitungan lintasan sepanjang k langkah dan lintasan terpendek k-langkah memakai semiring (min, +).</p>
<h4>Poin bahasan</h4><ul><li>Makna entri (A^k)[u][v]: jumlah tepat walk sepanjang k dari simpul u ke v.</li><li>Generalisasi ke semiring min-plus: C[i][j] = min_m(A[i][m] + B[m][j]).</li><li>Kompleksitas O(V³ log k) untuk k hingga 10¹⁸ pada graf berukuran V ≤ 100.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan matriks ketetanggaan A berukuran V×V pada graf berarah, hasil pangkat A^k lewat perkalian matriks standar menghitung banyaknya lintasan sepanjang tepat k, sementara lewat perkalian semiring (min, +) menghitung bobot lintasan minimum tepat k sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk menghitung jumlah jalur tepat k langkah: hitung A^k mod p dengan Binary Exponentiation matriks dalam O(V³ log k). 2) Untuk bobot minimum tepat k sisi: ganti operasi (×, +) dengan (+, min) dan matriks identitasnya dengan diagonal 0 serta entri lain +∞.</p>
<h4>Contoh &amp; latihan</h4><p>Graf berarah 3 simpul (1→2, 2→3, 3→1, 1→3) punya A = [[0,1,1],[0,0,1],[1,0,0]]. Hitung banyaknya walk tepat k = 4 langkah dari simpul 1 ke simpul 3: A² = [[1,0,1],[1,0,0],[0,1,1]], lalu A⁴ = A²·A² = [[1,1,2],[1,0,1],[1,1,1]]. Entri A⁴[1][3] = 2 (yakni 1→2→3→1→3 dan 1→3→1→2→3). Latihan: Gunakan semiring (min, +) pada graf berbobot positif 3 simpul mencari biaya minimum tepat 4 langkah dari simpul 1 ke 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada graf berjumlah simpul kecil (V ≤ 200) dengan panjang langkah k besar.</p>
<h4>Keterkaitan</h4><p>Memakai pangkat matriks 7.C pada graf (melengkapi Buku 11), lalu diperumum ke permutasi 7.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §23.1 (All-Pairs Shortest Paths via Repeated Squaring); Laaksonen (2018) Bab 23.</p>
<h4>Kesalahan umum</h4><p>Memakai matriks identitas standar (diagonal 1, lainnya 0) pada semiring (min, +) padahal elemen netral penjumlahan pada semiring (min, +) ialah +∞, bukan 0.</p>
</details>
<details>
<summary><h3>E. Repeated Squaring pada Permutasi dan Polinomial</h3></summary>
<p><strong>Catatan:</strong> Memperluas eksponensiasi biner ke operasi asosiatif non-numerik seperti komposisi permutasi k kali dan perpangkatan polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan skema Binary Exponentiation pada semigrup umum (komposisi permutasi dalam O(n log k)).</p>
<h4>Poin bahasan</h4><ul><li>Syarat sah Binary Exponentiation: operasi biner bersifat asosiatif dan punya elemen identitas.</li><li>Komposisi permutasi P^k(x) dalam O(n log k) jadi alternatif pelacakan siklus.</li><li>Evaluasi nilai jumlah deret geometri matriks I + M + M² + ... + M^(k-1) via D&amp;C.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk sembarang himpunan dengan operasi biner asosiatif ∘ dan identitas e, menghitung x^k (komposisi k kali) bisa dilakukan dalam Θ(log k) aplikasi operasi ∘ memakai Binary Exponentiation.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk permutasi P[1..n]: komposisi (A ∘ B)[i] = A[B[i]] berbiaya O(n). Hitung P^k dalam O(n log k). 2) Untuk deret matriks S(k) = Σ_{i=0}^{k-1} M^i: jika k genap, S(k) = (I + M^(k/2)) · S(k/2); jika k ganjil, S(k) = I + M · S(k - 1).</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan permutasi P = [2, 3, 1, 5, 4] (1-based) dan ingin mencari keadaan larik setelah k = 5 aplikasi (5 = 101₂): Identitas I = [1, 2, 3, 4, 5]. P² = P∘P = [3, 1, 2, 4, 5], P⁴ = P²∘P² = [2, 3, 1, 4, 5]. Hasil P⁵ = P⁴∘P = [3, 1, 2, 5, 4] hanya dalam 3 komposisi alih-alih 5. Latihan: Buktikan bahwa pembelahan deret matriks S(2m) = (I + M^m)·S(m) menghitung jumlah m suku pertama + m suku berikut tepat sekali dalam O(V³ log k).</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur aljabar asosiatif berhingga.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dengan perluasan 7.D ke permutasi dan polinomial, menuju perkalian besar Bab 8. Sumber: Knuth, TAOCP Vol. 2 Ed. 3 (1997) §4.6.3; Skiena, Algorithm Design Manual Ed. 3 (2020) §5.5.</p>
<h4>Kesalahan umum</h4><p>Mencoba menerapkan Repeated Squaring pada operasi non-asosiatif (misalnya pengurangan atau pembagian berantai), yang memberi jawaban keliru.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Perkalian Bilangan Bulat Besar dan Algoritma Karatsuba</h2></summary>
<p><strong>Catatan:</strong> Melampaui batas kuadratik O(n²) perkalian sekolah lewat trik Gauss dan algoritma Karatsuba O(n^1,585), hingga generalisasi Toom-Cook dan ambang crossover praktis.</p>
<details>
<summary><h3>A. Batas Perkalian Klasik O(n²) dan Ide Trik Gauss pada Kompleks</h3></summary>
<p><strong>Catatan:</strong> Memperlihatkan mengapa perkalian dua bilangan n-digit sekolah memakan Θ(n²) operasi dan bagaimana trik aljabar Gauss menghemat satu perkalian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merekonstruksi trik 3-perkalian Gauss untuk bilangan kompleks dan memahami kaitannya dengan dekomposisi bilangan besar.</p>
<h4>Poin bahasan</h4><ul><li>Biaya perkalian panjang (grade-school): n² perkalian satu-digit dan O(n²) carry.</li><li>Perkalian (a + bi)(c + di) = (ac - bd) + (ad + bc)i butuh 4 perkalian riil naif.</li><li>Reduksi Gauss jadi 3 perkalian: p₁ = ac, p₂ = bd, p₃ = (a + b)(c + d), lalu ad + bc = p₃ - p₁ - p₂.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perkalian dua bilangan n-digit dalam basis B klasik butuh Θ(n²) perkalian digit dasar. Trik Gauss mereduksi 4 perkalian sub-komponen jadi 3 perkalian dengan mengorbankan tambahan beberapa penjumlahan/pengurangan O(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung P₁ = a · c. 2) Hitung P₂ = b · d. 3) Hitung P₃ = (a + b) · (c + d). 4) Bagian riil = P₁ - P₂, bagian imajiner = P₃ - P₁ - P₂.</p>
<h4>Contoh &amp; latihan</h4><p>Mengalikan (3 + 4i)(5 + 2i) dengan trik Gauss: P₁ = 3·5 = 15; P₂ = 4·2 = 8; P₃ = (3+4)(5+2) = 7·7 = 49. Bagian riil = 15 - 8 = 7; bagian imajiner = 49 - 15 - 8 = 26, hingga hasilnya 7 + 26i (cocok dengan 15 + 6i + 20i - 8 = 7 + 26i) hanya dengan 3 perkalian! Latihan: Tunjukkan pengurangan persentase perkalian skalar jika trik Gauss diterapkan satu tingkat pada perkalian dua matriks kompleks.</p>
<h4>Batas Cakupan</h4><p>Fokus pada fondasi aljabar penghematan perkalian.</p>
<h4>Keterkaitan</h4><p>Mengulas batas kuadratik dan trik Gauss sebelum mereduksi 4 perkalian menjadi 3 di Karatsuba 8.B. Sumber: Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §2.1; Kleinberg &amp; Tardos, Algorithm Design (2005) §5.5.</p>
<h4>Kesalahan umum</h4><p>Mengira trik Gauss mengubah kompleksitas perkalian dua bilangan kompleks skalar asimtotik (tetap O(1)), padahal penghematan baru berdampak asimtotik ketika diterapkan rekursif pada bilangan n-digit.</p>
</details>
<details>
<summary><h3>B. Algoritma Karatsuba: Mengurangi 4 Perkalian Menjadi 3</h3></summary>
<p><strong>Catatan:</strong> Menerapkan pemecahan bilangan n-digit jadi paruh atas dan paruh bawah hingga rekurensi T(n) = 3T(n/2) + Θ(n) turun ke Θ(n^log₂ 3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan persamaan Karatsuba beserta kompleksitas Θ(n^1,585) dan melacaknya pada bilangan desimal/biner.</p>
<h4>Poin bahasan</h4><ul><li>Representasi X = x₁·B^m + x₀ dan Y = y₁·B^m + y₀ dengan m = ⌊n/2⌋.</li><li>Tiga panggilan rekursif: z₂ = x₁y₁, z₀ = x₀y₀, dan z₁ = (x₁ + x₀)(y₁ + y₀) - z₂ - z₀.</li><li>Rekurensi T(n) = 3T(n/2) + c·n memberi Θ(n^(log₂ 3)) ≈ Θ(n^1,585).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Karatsuba (1962) mengalikan dua bilangan bulat n-digit dengan memecah tiap bilangan jadi 2 blok setengah panjang, lalu menghitung 3 produk rekursif alih-alih 4 dan menyusun kembali hasilnya dengan pergeseran digit dan penjumlahan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bagi X = x₁·10^m + x₀ dan Y = y₁·10^m + y₀ (m = ⌊n/2⌋). 2) z₂ = Karatsuba(x₁, y₁). 3) z₀ = Karatsuba(x₀, y₀). 4) z_mid = Karatsuba(x₁ + x₀, y₁ + y₀); z₁ = z_mid - z₂ - z₀. 5) Kembalikan z₂·10^(2m) + z₁·10^m + z₀.</p>
<h4>Contoh &amp; latihan</h4><p>Mengalikan X = 1234 dan Y = 5678 (n = 4, m = 2, B^m = 100): x₁=12, x₀=34, y₁=56, y₀=78. z₂ = 12·56 = 672; z₀ = 34·78 = 2.652; z_mid = (12+34)(56+78) = 46·134 = 6.164; z₁ = 6.164 - 672 - 2.652 = 2.840. Gabungkan: 672·10.000 + 2.840·100 + 2.652 = 6.720.000 + 284.000 + 2.652 = 7.006.652 (eksak sama dengan 1234 × 5678). Latihan: Lakukan 1 tingkat rekursi Karatsuba untuk mengalikan bilangan biner 1011₂ × 1101₂.</p>
<h4>Batas Cakupan</h4><p>Fokus pada algoritma Karatsuba standar; perkalian asimtotik lebih cepat via FFT dibahas pada Bab 16.E.</p>
<h4>Keterkaitan</h4><p>Merealisasikan trik 8.A pada bilangan 2-bagian, lalu ditangani panjang tak-sama dan carry 8.C. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §5.5; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §2.1.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa (x₁ + x₀) dan (y₁ + y₀) bisa memberi bilangan dengan (m + 1) digit akibat carry, yang jika diabaikan bisa merusak pembelahan rekursif berikut.</p>
</details>
<details>
<summary><h3>C. Implementasi Karatsuba untuk Digit Tak-Sama Panjang dan Penanganan Carry</h3></summary>
<p><strong>Catatan:</strong> Mengatasi kasus praktis saat panjang kedua bilangan berbeda, menjaga pergeseran radix dalam basis 2³² atau 10⁹, serta merapikan carry berantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang representasi larik limb (digit besar) yang aman atas panjang masukan berbeda dan propagasi carry.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan m = ⌊max(len(X), len(Y)) / 2⌋ dengan zero-padding implisit pada bilangan lebih pendek.</li><li>Pemakaian basis besar (10⁹ atau 2³⁰) per elemen larik (limb) untuk menghemat iterasi.</li><li>Penundaan normalisasi carry hingga penggabungan akhir z₂·B^(2m) + z₁·B^m + z₀.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Limb ialah satu unit kata mesin (misalnya 30-bit atau 9-digit desimal) dalam representasi bilangan bulat presisi sembarang. Zero-padding implisit menyelaraskan kedua bilangan pada titik belah m tanpa mengalokasikan nol fisik.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan m = max(len(X), len(Y)) // 2. 2) Potong x₀ = X[0..min(m, len(X))-1], x₁ = X[m..] (kosong → [0]). 3) Jalankan 3 panggilan rekursif. 4) Kurangi z_mid dengan z₂ + z₀ aman (dijamin non-negatif sebab (x₁+x₀)(y₁+y₀) ≥ x₁y₁ + x₀y₀). 5) Lakukan normalisasi carry satu sapuan linear.</p>
<h4>Contoh &amp; latihan</h4><p>Mengalikan X = 123456 (6 digit) dan Y = 78 (2 digit): m = ⌊6/2⌋ = 3. Maka x₁ = 123, x₀ = 456, y₁ = 0, y₀ = 78. Langsung terlihat z₂ = 123·0 = 0, z₀ = 456·78 = 35.568, z_mid = (123+456)·(0+78) = 579·78 = 45.162, z₁ = 45.162 - 0 - 35.568 = 9.594. Hasil = 9.594·1000 + 35.568 = 9.629.568 (= 123456 × 78). Latihan: Rancang prosedur pengurangan dua larik limb tanpa memberi nilai negatif pada z_mid - z₂ - z₀.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aritmetika bilangan bulat non-negatif (tanda diproses terpisah di luar fungsi inti).</p>
<h4>Keterkaitan</h4><p>Menjembatani Karatsuba 8.B ke implementasi carry, sebelum pemecahan 3-bagian Toom-3 di 8.D. Sumber: Knuth, TAOCP Vol. 2 Ed. 3 (1997) §4.3.1 &amp; §4.3.3; Skiena, Algorithm Design Manual Ed. 3 (2020) §5.5.</p>
<h4>Kesalahan umum</h4><p>Memilih m = min(len(X), len(Y)) // 2 saat panjang X jauh lebih besar dari Y, yang menyisakan x₁ sangat panjang dan menggagalkan penyusutan asimtotik (sebaiknya pecah X jadi blok seukuran Y jika len(X) ≫ len(Y)).</p>
</details>
<details>
<summary><h3>D. Generalisasi Toom-Cook (Toom-3) dan Kompleksitas O(n^1,465)</h3></summary>
<p><strong>Catatan:</strong> Memecah bilangan jadi 3 blok (Toom-3) dan pakai evaluasi-interpolasi polinomial pada 5 titik untuk menurunkan jumlah perkalian rekursif dari 9 jadi 5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan cara kerja Toom-3 lewat evaluasi pada titik {0, 1, -1, -2, ∞} dan menurunkan kompleksitas O(n^(log₃ 5)).</p>
<h4>Poin bahasan</h4><ul><li>Pemodelan X(t) = x₂t² + x₁t + x₀ dan Y(t) = y₂t² + y₁t + y₀ (polinomial berderajat 2).</li><li>Produk W(t) = X(t)·Y(t) berderajat 4, ditentukan unik oleh 5 titik evaluasi.</li><li>Rekurensi Toom-3: T(n) = 5T(n/3) + O(n) → Θ(n^(log₃ 5)) ≈ Θ(n^1,465).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Toom-Cook (Toom-k) menggeneralisasi Karatsuba (Toom-2) dengan memecah setiap operan jadi k bagian, mengevaluasi polinomial pada 2k - 1 titik, melakukan 2k - 1 perkalian rekursif, lalu menginterpolasi koefisien hasil.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bagi X dan Y jadi 3 blok seukuran m = ⌈n/3⌉. 2) Evaluasi X(t) dan Y(t) di t ∈ {0, 1, -1, -2, ∞}. 3) Hitung 5 produk rekursif W(t_i) = X(t_i)·Y(t_i). 4) Interpolasi 5 koefisien w₀..w₄ dengan operasi penjumlahan, penggeseran bit, dan pembagian eksak oleh 2 dan 3. 5) Evaluasi W(B^m).</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan jumlah perkalian rekursif untuk n = 3¹⁰ = 59.049 digit: perkalian sekolah butuh (3¹⁰)² ≈ 3,49·10⁹ langkah; Karatsuba butuh ≈ 3¹⁵,⁸⁵ ≈ 3,66·10⁷ langkah; sementara Toom-3 butuh 5¹⁰ = 9.765.625 langkah (3,7× lebih sedikit dari Karatsuba dan 357× lebih sedikit dari metode sekolah sebelum menghitung overhead interpolasi). Latihan: Turunkan matriks evaluasi Toom-3 untuk t ∈ {0, 1, -1, -2, ∞} dan verifikasi bahwa determinannya tak nol.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Toom-3; Toom-4 ke atas jarang dipakai terpisah sebab konstanta interpolasi yang cepat membesar sebelum digantikan FFT.</p>
<h4>Keterkaitan</h4><p>Memperluas evaluasi-interpolasi 8.C ke Toom-3, lalu dibandingkan ambang crossover-nya di 8.E. Sumber: Knuth, TAOCP Vol. 2 Ed. 3 (1997) §4.3.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30 (pengantar polinomial).</p>
<h4>Kesalahan umum</h4><p>Pakai pembagian floating-point pada tahap interpolasi Toom-3 (pembagian oleh 3 atau 6), yang bisa merusak ketepatan bilangan bulat; pembagian harus dilakukan jadi pembagian bilangan bulat eksak.</p>
</details>
<details>
<summary><h3>E. Ambang Crossover Karatsuba vs Perkalian Sekolah</h3></summary>
<p><strong>Catatan:</strong> Menganalisis titik impas praktis antara perkalian sekolah O(n²) berkonstanta kecil dan Karatsuba/Toom-3 pada pustaka aritmetika seperti GMP dan Python.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan cutoff hibrida optimal serta memahami hierarki algoritma perkalian multi-tingkat pada pustaka produksi.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa Karatsuba lebih lambat pada bilangan kecil (overhead alokasi &amp; penjumlahan).</li><li>Hierarki praktis GMP/CPython: Schoolbook → Karatsuba → Toom-3 → Schönhage-Strassen/FFT.</li><li>Dampak ukuran word 64-bit dan instruksi CPU MUL/ADC atas titik crossover.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik crossover ialah ukuran jumlah limb n* tempat biaya aktual algoritma tingkat lanjut (seperti Karatsuba) mulai lebih kecil dari algoritma berordo lebih tinggi namun berkonstanta lebih rendah (seperti perkalian sekolah).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Modelkan biaya sekolah T_S(n) = c₁·n² dan Karatsuba T_K(n) = 3·T_K(n/2) + c₂·n. 2) Pada CPython (basis 2³⁰), KARATSUBA_CUTOFF ditetapkan pada 70 digit (≈ 2.100 bit). 3) Pada GNU MP (GMP), batas sekolah-ke-Karatsuba sekitar 20–40 limb 64-bit, Karatsuba-ke-Toom3 sekitar 100–150 limb, dan ke FFT di atas ribuan limb.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan T_S(n) = n² operasi dasar dan satu langkah Karatsuba menambah overhead 12n penjumlahan/alokasi. Untuk n = 16: T_S(16) = 256, sementara T_K(16) = 3·(8²) + 12·16 = 192 + 192 = 384 (sekolah 1,5× lebih cepat!). Pada n = 64: T_S(64) = 4.096 vs 1 tingkat Karatsuba 3·(32²) + 12·64 = 3.072 + 768 = 3.840 (Karatsuba mulai unggul di sekitar n* ≈ 48). Latihan: Hitung titik crossover jika overhead linear Karatsuba ditekan dari 12n jadi 6n.</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis biaya tingkat algoritma dan arsitektur CPU umum.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dengan ambang crossover 8.D, mengantar trik aljabar serupa pada matriks di Bab 9. Sumber: Granlund &amp; GMP Development Team, GNU MP Manual §15.1 (Multiplication Algorithms); Sedgewick &amp; Flajolet, An Introduction to the Analysis of Algorithms Ed. 2 (2013) §1.</p>
<h4>Kesalahan umum</h4><p>Menjalankan rekursi Karatsuba sampai n = 1 digit (1-bit/1-digit), yang membuat program puluhan kali lebih lambat dibandingkan berhenti di cutoff n₀ ≈ 32–70 limb.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Perkalian Matriks Cepat dan Algoritma Strassen</h2></summary>
<p><strong>Catatan:</strong> Memecah perkalian matriks blok 2×2 dan mempelajari konstruksi 7 produk matriks Strassen yang mematahkan batas kubik O(n³) jadi O(n^2,807).</p>
<details>
<summary><h3>A. Dekomposisi Blok 2×2 dan 8 Perkalian Rekursif Naif</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan mengapa memecah matriks n×n jadi blok (n/2)×(n/2) dengan 8 panggilan rekursif tetap memberi kompleksitas kubik Θ(n³).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan perkalian matriks blok dan membuktikan bahwa dekomposisi 8-cabang tidak mengurangi orde waktu asimtotik.</p>
<h4>Poin bahasan</h4><ul><li>Partisi matriks A dan B berukuran n×n jadi empat kuadran berukuran (n/2)×(n/2).</li><li>Delapan perkalian submatriks untuk C₁₁, C₁₂, C₂₁, C₂₂ plus 4 penjumlahan Θ(n²).</li><li>Rekurensi T(n) = 8T(n/2) + Θ(n²) → Θ(n^(log₂ 8)) = Θ(n³).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perkalian matriks blok 2×2 mempartisi C = A·B jadi C_ij = A_{i1}·B_{1j} + A_{i2}·B_{2j} untuk i, j ∈ {1, 2}, yang butuh 8 perkalian matriks berdimensi setengahnya dan 4 penjumlahan matriks.</p>
<h4>Rumus &amp; prosedur</h4><p>1) C₁₁ = A₁₁B₁₁ + A₁₂B₂₁. 2) C₁₂ = A₁₁B₁₂ + A₁₂B₂₂. 3) C₂₁ = A₂₁B₁₁ + A₂₂B₂₁. 4) C₂₂ = A₂₁B₁₂ + A₂₂B₂₂. 5) Lewat Teorema Master dengan a = 8, b = 2, n^(log₂ 8) = n³ mendominasi f(n) = Θ(n²), hingga T(n) = Θ(n³).</p>
<h4>Contoh &amp; latihan</h4><p>Pada matriks 4×4, dekomposisi 1 tingkat memecah masalah jadi 8 perkalian matriks 2×2 (tiap butuh 8 perkalian skalar → 64 perkalian skalar) ditambah 4 penjumlahan matriks 2×2 (16 penjumlahan skalar). Jumlah total perkalian skalar tetap 4³ = 64, persis sama dengan tiga loop bersarang i-j-k. Latihan: Hitung jumlah total penjumlahan skalar pada 2 tingkat rekursi blok 2×2 untuk n = 4 dan bandingkan dengan n²(n - 1) = 48.</p>
<h4>Batas Cakupan</h4><p>Fokus pada dekomposisi rekursif di memori utama.</p>
<h4>Keterkaitan</h4><p>Memperluas pemecahan blok Bab 8 ke matriks 2×2 (8 produk) sebelum reduksi Strassen di 9.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.1; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §2.5.</p>
<h4>Kesalahan umum</h4><p>Menyangka pembagian blok D&amp;C otomatis lebih cepat asimtotik dari tiga loop klasik padahal jumlah perkalian submasalah masih 8.</p>
</details>
<details>
<summary><h3>B. Algoritma Strassen: 7 Produk Matriks P₁–P₇</h3></summary>
<p><strong>Catatan:</strong> Menurunkan 10 matriks penjumlahan/pengurangan S₁–S₁₀ dan 7 produk P₁–P₇ karya Volker Strassen untuk menyusun C₁₁, C₁₂, C₂₁, C₂₂ tanpa perkalian ke-8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menuliskan ke-7 produk matriks Strassen dan membuktikan aljabar bahwa kombinasinya memberi C = A·B eksak.</p>
<h4>Poin bahasan</h4><ul><li>Penghapusan 1 cabang rekursif (dari 8 jadi 7) dengan menambah penjumlahan matriks.</li><li>Definisi 7 produk P₁ sampai P₇ dari kombinasi blok A_ij dan B_ij.</li><li>Rekonstruksi C₁₁ = P₅ + P₄ - P₂ + P₆, C₁₂ = P₁ + P₂, C₂₁ = P₃ + P₄, C₂₂ = P₅ + P₁ - P₃ - P₇.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Strassen (1969) ialah algoritma D&amp;C yang menghitung perkalian matriks n×n memakai hanya 7 perkalian submatriks berukuran (n/2)×(n/2) dan 18 penjumlahan/pengurangan matriks (n/2)×(n/2).</p>
<h4>Rumus &amp; prosedur</h4><p>1) P₁ = A₁₁(B₁₂ - B₂₂); P₂ = (A₁₁ + A₁₂)B₂₂; P₃ = (A₂₁ + A₂₂)B₁₁; P₄ = A₂₂(B₂₁ - B₁₁); P₅ = (A₁₁ + A₂₂)(B₁₁ + B₂₂); P₆ = (A₁₂ - A₂₂)(B₂₁ + B₂₂); P₇ = (A₁₁ - A₂₁)(B₁₁ + B₁₂). 2) C₁₁ = P₅ + P₄ - P₂ + P₆; C₁₂ = P₁ + P₂; C₂₁ = P₃ + P₄; C₂₂ = P₅ + P₁ - P₃ - P₇.</p>
<h4>Contoh &amp; latihan</h4><p>Mengalikan A = [[1, 3], [7, 5]] dan B = [[6, 8], [4, 2]] (n = 2): P₁ = 1(8-2) = 6; P₂ = (1+3)2 = 8; P₃ = (7+5)6 = 72; P₄ = 5(4-6) = -10; P₅ = (1+5)(6+2) = 48; P₆ = (3-5)(4+2) = -12; P₇ = (1-7)(6+8) = -84. Rekonstruksi: C₁₁ = 48 + (-10) - 8 + (-12) = 18; C₁₂ = 6 + 8 = 14; C₂₁ = 72 + (-10) = 62; C₂₂ = 48 + 6 - 72 - (-84) = 66. Hasil [[18, 14], [62, 66]] cocok 100% dengan perkalian langsung! Latihan: Buktikan aljabar bahwa P₅ + P₁ - P₃ - P₇ menyederhana tepat jadi A₂₁B₁₂ + A₂₂B₂₂.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas perkalian matriks persegi atas gelanggang komutatif atau tak-komutatif (Strassen tetap sah sebab hanya mengandalkan distributivitas dan asosiatif, tanpa komutativitas perkalian!).</p>
<h4>Keterkaitan</h4><p>Menurunkan 8 produk 9.A menjadi 7 via P₁–P₇, yang kompleksitas dan overhead-nya dihitung di 9.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.2; Strassen, Numerische Mathematik 13 (1969).</p>
<h4>Kesalahan umum</h4><p>Menukar urutan perkalian A_ij dengan B_kl saat menulis P₁–P₇ dengan asumsi komutatif (A·B = B·A), yang gagal total jika elemen blok berupa matriks.</p>
</details>
<details>
<summary><h3>C. Analisis Kompleksitas O(n^log₂ 7) ≈ O(n^2,807) dan Overhead Penjumlahan</h3></summary>
<p><strong>Catatan:</strong> Menghitung eksponen asimtotik log₂ 7 serta mengevaluasi beban memori dan konstanta 18 penjumlahan blok pada ukuran matriks menengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan T(n) = 7T(n/2) + Θ(n²) serta menghitung ukuran n minimum agar Strassen melampaui perkalian kubik.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan rekurensi T(n) = 7T(n/2) + 18(n/2)² → Θ(n^(log₂ 7)) ≈ Θ(n^2,8074).</li><li>Perbandingan pertumbuhan: pada n = 1.024, 7¹⁰ = 2,82·10⁸ vs 8¹⁰ = 1,07·10⁹ (3,8× lebih sedikit perkalian).</li><li>Overhead ruang tambahan: varian standar butuh ruang sementara untuk S₁..S₁₀ dan P₁..P₇.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Eksponen perkalian matriks ω pada Strassen ialah log₂ 7 ≈ 2,80735. Jumlah total operasi aritmetika (perkalian + penjumlahan) memenuhi T(n) = 7·T(n/2) + (18/4)n².</p>
<h4>Rumus &amp; prosedur</h4><p>1) Substitusi berulang hingga n = 1 memberi 7^(log₂ n) + 18·(n²/4)·Σ_{i=0}^{log₂ n - 1} (7/4)^i. 2) Jumlah deret geometri dengan rasio 7/4 memberikan suku dominan 7·n^(log₂ 7) - 6n². 3) Untuk meminimalkan ruang tambahan, gunakan jadwal Winograd (15 penjumlahan) atau evaluasi berurutan yang hanya memakai 2–3 matriks bantu.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan perkalian kubik memakai 2n³ operasi (n³ perkalian + n³ penjumlahan), sementara Strassen murni (tanpa cutoff) memakai 7n^(2,807) - 6n² ≈ 7n^2,807 operasi. Titik impas teoritis 2n³ = 7n^2,807 tercapai di n^(0,193) ≈ 3,5 ⇒ n ≈ 660! Dengan cutoff ke perkalian kubik di n₀ = 64, titik impas nyata di CPU modern turun ke n ≈ 128–512. Latihan: Hitung penghematan persentase operasi skalar Strassen dengan cutoff n₀ = 64 pada matriks n = 2.048.</p>
<h4>Batas Cakupan</h4><p>Fokus pada algoritma Strassen dan varian Winograd.</p>
<h4>Keterkaitan</h4><p>Menganalisis O(n^2,807) dari 7 produk 9.B, sebelum menangani matriks non-pangkat-dua di 9.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.2; Higham, Accuracy and Stability of Numerical Algorithms Ed. 2 (2002, SIAM) Bab 23.</p>
<h4>Kesalahan umum</h4><p>Pakai Strassen pada matriks kecil n = 16 atau n = 32, di mana biaya 18 penjumlahan matriks dan alokasi memori jauh lebih lambat daripada perkalian kubik bervektorisasi AVX.</p>
</details>
<details>
<summary><h3>D. Penanganan Ukuran Matriks Non-Pangkat-Dua (Padding vs Peeling)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan strategi static zero-padding ke 2^k terdekat dengan dynamic peeling pada dimensi ganjil untuk mencegah pemborosan memori dan komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menangani matriks berdimensi sembarang m×k dan k×p pakai Strassen tanpa pemborosan kuadratik.</p>
<h4>Poin bahasan</h4><ul><li>Static padding ke pangkat 2 terdekat (kelemahan: ukuran 1025 membengkak ke 2048).</li><li>Dynamic padding per tingkat: hanya tambah 1 baris/kolom nol saat dimensi ganjil.</li><li>Dynamic peeling: jalankan Strassen pada submatriks genap (n-1)×(n-1) dan hitung sisa 1 baris/kolom terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dynamic peeling membagi matriks berdimensi ganjil n×n jadi blok genap (n-1)×(n-1) yang diproses rekursif oleh Strassen, ditambah perkalian matriks-vektor O(n²) untuk baris dan kolom ke-n.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada static padding ke N = 2^⌈log₂ n⌉, faktor pemborosan waktu maksimum mencapai (2)^2,807 ≈ 7× (saat n = 2^k + 1). 2) Pada dynamic peeling: A = [[A₀₀, a₀₁], [a₁₀, a₁₁]]; hitung A₀₀·B₀₀ dengan Strassen dan tambahkan suku koreksi outer product a₀₁·b₁₀ serta produk matriks-vektor dalam Θ(n²).</p>
<h4>Contoh &amp; latihan</h4><p>Pada matriks berukuran n = 1.025 × 1.025: static padding memaksa ukuran naik jadi 2.048 × 2.048, memicu 2.048^2,807 / 1.025^2,807 ≈ 7,0× kerja sia-sia! Sebaliknya dynamic peeling hanya memproses 1.024 × 1.024 lewat Strassen dan menghitung baris/kolom ke-1.025 dengan 2·1.024² ≈ 2,1 juta operasi (overhead &lt; 0,1%). Latihan: Hitung persentase pemborosan memori akibat static padding pada matriks persegi berukuran 513 × 513.</p>
<h4>Batas Cakupan</h4><p>Fokus pada matriks persegi atau hampir persegi.</p>
<h4>Keterkaitan</h4><p>Mengatasi dimensi ganjil Strassen 9.C lewat padding/peeling, lalu uji stabilitas BLAS di 9.E. Sumber: Huss-Lederman dkk., ACM TOMS 22(4) (1996) (Algorithm 762: Implementation of Strassen's Algorithm); Cormen dkk. Ed. 4 §4.2.</p>
<h4>Kesalahan umum</h4><p>Melakukan static zero-padding penuh hingga 2^k di awal untuk dimensi seperti 2.050 × 2.050 yang menghabiskan 4× lipat RAM dan 7× lipat waktu komputasi.</p>
</details>
<details>
<summary><h3>E. Kestabilan Numerik dan Hibrida Strassen-Klasik di BLAS</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi galat pembulatan floating-point pada Strassen yang punya kestabilan lebih lemah dibanding perkalian klasik serta solusi pemakaiannya di BLAS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan trade-off antara kecepatan asimtotik Strassen dan batas galat floating-point norm-wise.</p>
<h4>Poin bahasan</h4><ul><li>Perkalian klasik memenuhi batas galat elemen-per-elemen |fl(AB) - AB| ≤ γ_n |A||B|.</li><li>Strassen hanya memenuhi batas galat norm-wise ||fl(AB) - AB|| ≤ c·u·||A||·||B|| (tidak element-wise).</li><li>Masalah pembatalan angka (catastrophic cancellation) saat mengurangkan blok berskala kontras.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketidakstabilan elemen-per-elemen pada Strassen muncul sebab penjumlahan dan pengurangan blok A₁₁ + A₂₂ bisa mencampur elemen berskala besar dan kecil sebelum perkalian, hingga galat pembulatan merambat ke entri bernilai kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada algoritma klasik: |Ĉ_ij - C_ij| ≤ n·u·(|A||B|)_ij. 2) Pada Strassen: ||Ĉ - C||_∞ ≤ O(n^(log₂ 12)·u)·||A||_∞·||B||_∞. 3) Batasi kedalaman rekursi Strassen (misalnya hanya 2–3 tingkat teratas) dan panggil DGEMM klasik di daun.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan A = [[10¹⁶, 1], [1, 1]] dan B = [[1, 1], [1, 1]] pada presisi double (ε ≈ 2,2·10⁻¹⁶). Entri C₂₂ seharusnya 1·1 + 1·1 = 2. Pada Strassen, P₅ melibatkan (A₁₁ + A₂₂) = 10¹⁶ + 1, yang di floating-point 64-bit terbulatkan jadi 10¹⁶ (angka 1 hilang!). Akibatnya C₂₂ = P₅ + P₁ - P₃ - P₇ memberi nilai meleset di sekitar 0 atau 2 ± 16! Latihan: Uji aljabar mana saja entri C_ij yang kehilangan presisi saat elemen A₁₁ jauh lebih besar daripada blok lainnya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis kestabilan numerik tingkat konseptual.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dengan hibrida BLAS Strassen 9.D, beralih ke D&C geometri 2D di Bab 10. Sumber: Higham, Accuracy and Stability of Numerical Algorithms Ed. 2 (2002, SIAM) §23.2; Brent, Journal of the ACM 17(3) (1970).</p>
<h4>Kesalahan umum</h4><p>Menerapkan Strassen tanpa pembatasan kedalaman pada matriks jarang (sparse) atau matriks dengan rentang magnitudo ekstrem (ill-conditioned), yang merusak akurasi hasil.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Geometri Komputasional I: Closest Pair of Points</h2></summary>
<p><strong>Catatan:</strong> Memecahkan masalah pencarian pasangan titik terdekat di bidang 2D dalam waktu O(n log n) lewat pembelahan bidang vertikal, lemah strip 2δ, dan presorting koordinat Y.</p>
<details>
<summary><h3>A. Formulasi Closest Pair di Bidang 2D dan Kegagalan Proyeksi 1D</h3></summary>
<p><strong>Catatan:</strong> Merumuskan masalah pasangan titik terdekat Euclidean serta menunjukkan mengapa proyeksi ke satu sumbu gagal mempersempit kandidat di ruang 2D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendefinisikan masalah Closest Pair 2D dan menjelaskan mengapa jarak 1D tidak cukup untuk mengurutkan jarak 2D.</p>
<h4>Poin bahasan</h4><ul><li>Brute force memeriksa semua n(n - 1)/2 pasangan dalam Θ(n²).</li><li>Masalah 1D mudah diselesaikan dalam Θ(n log n) hanya dengan mengurutkan dan cek tetangga bersebelahan.</li><li>Mengapa pada 2D, dua titik yang berdekatan di sumbu-x bisa terpisah jauh di sumbu-y (dan sebaliknya).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan himpunan P = {p₁, ..., p_n} di ℝ², masalah Closest Pair meminta pasangan titik berbeda (p_i, p_j) yang meminimalkan jarak Euclidean d(p_i, p_j) = √((x_i - x_j)² + (y_i - y_j)²).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada kasus 1D: urutkan x₁ ≤ ... ≤ x_n, lalu ambil min_{i} (x_{i+1} - x_i). 2) Pada kasus 2D: bisa terjadi n titik tersusun vertikal pada garis x = 0 dengan y = 1..n hingga jarak x mereka 0 semua, atau tersebar di sumbu x dan y hingga tiada satu urutan proyeksi 1D yang mempertahankan ketetanggaan.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan 4 titik: A=(0, 100), B=(0, 200), C=(0, 300), D=(0,1, 100). Jika hanya diurutkan menurut x, urutannya A, B, C, D dengan jarak x antara A dan D bernilai 0,1, namun A dan D terpisah 3 indeks di larik (melewati B dan C) meskipun A dan D ialah pasangan terdekat (d = 0,1). Pada kasus n titik di x = 0 yang diselingi titik di x = ε, dua titik terdekat di y bisa terpisah sejauh Ω(n) posisi pada proyeksi x. Latihan: Berikan contoh 6 titik di mana pasangan terdekatnya bukan tetangga bersebelahan baik pada urutan x maupun urutan y.</p>
<h4>Batas Cakupan</h4><p>Fokus pada metrik jarak Euclidean L₂ di bidang 2D.</p>
<h4>Keterkaitan</h4><p>Memindahkan D&C dari aljabar Bab 9 ke geometri 2D, menunjukkan gagalnya proyeksi 1D ke 10.B. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §5.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §33.4.</p>
<h4>Kesalahan umum</h4><p>Mencoba menghitung jarak tiap titik hanya ke k tetangga terdekat di urutan x (misal k = 2), yang mudah digagalkan ketika banyak titik punya koordinat x sama atau sangat berdekatan.</p>
</details>
<details>
<summary><h3>B. Dekomposisi Garis Vertikal x_mid dan Batas δ = min(δ_L, δ_R)</h3></summary>
<p><strong>Catatan:</strong> Membagi bidang dengan garis vertikal x = x_mid jadi dua paruh Q dan R, lalu mempersempit kandidat pasangan lintas-batas ke koridor strip selebar 2δ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memformalkan tahap Divide dan penyaringan kandidat strip pada algoritma Closest Pair 2D.</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan P jadi paruh kiri Q (n/2 titik) dan paruh kanan R (n/2 titik).</li><li>Rekursi memperoleh jarak terdekat lokal δ_L di Q dan δ_R di R, lalu δ = min(δ_L, δ_R).</li><li>Syarat mutlak pasangan lintas-batas (q ∈ Q, r ∈ R) lebih dekat dari δ: |x_q - x_mid| &lt; δ dan |x_r - x_mid| &lt; δ.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Strip S ialah himpunan semua titik p ∈ P dengan jarak horizontal atas garis pemisah x_mid kurang dari δ = min(δ_L, δ_R), yaitu S = {p ∈ P : |p.x - x_mid| &lt; δ}.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika n ≤ 3, hitung jarak semua pasangan langsung. 2) Bagi P di titik tengah x_mid jadi Q dan R. 3) Hitung δ_L = ClosestPair(Q), δ_R = ClosestPair(R), δ = min(δ_L, δ_R). 4) Kumpulkan semua titik p dengan |p.x - x_mid| &lt; δ ke strip S.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan Q punya pasangan terdekat berjarak δ_L = 5 dan R punya δ_R = 4, hingga δ = min(5, 4) = 4. Jika garis pemisah berada di x_mid = 10, maka hanya titik dengan 6 &lt; x &lt; 14 yang dimasukkan ke strip S. Titik di x = 3 tidak mungkin berpasangan dengan titik mana pun di R (x ≥ 10) dengan jarak &lt; 4 sebab selisih x saja sudah ≥ 7 &gt; 4. Latihan: Tunjukkan apa yang terjadi jika beberapa titik punya koordinat x tepat sama dengan x_mid.</p>
<h4>Batas Cakupan</h4><p>Fokus pada partisi garis vertikal; varian acak O(n) berbasis grid hashing (Rabin) tidak dicakup.</p>
<h4>Keterkaitan</h4><p>Memperbaiki 10.A memakai pembelah x_mid dan δ, menyisakan pemeriksaan irisan strip di 10.C. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §5.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §33.4.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan garis x_mid membagi koordinat x ketat (padahal dua titik bisa punya x sama) hingga titik ber-x sama terlempar ke sisi berbeda dan tidak diperiksa dengan benar.</p>
</details>
<details>
<summary><h3>C. Lemah Strip Lebar 2δ dan Bukti Maksimal 7 Titik Pembanding</h3></summary>
<p><strong>Catatan:</strong> Membuktikan lemma geometris krusial bahwa setiap titik di strip S yang terurut menurut y cukup dibandingkan dengan maksimal 7 titik berikut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan geometris dengan metode pigeonhole kotak δ/2 × δ/2 mengapa pemeriksaan strip berjalan dalam waktu O(n).</p>
<h4>Poin bahasan</h4><ul><li>Pengisian kotak 2δ × δ di atas titik p_i: dibagi jadi 8 sub-kotak berukuran (δ/2) × (δ/2).</li><li>Maksimal 1 titik per sub-kotak sebab diagonalnya (δ/2)√2 = δ/√2 &lt; δ.</li><li>Kesimpulan: maksimal 7 titik lain bisa berada dalam jangkauan y kurang dari δ di atas p_i.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lemma Keterbatasan Strip menyatakan bahwa jika strip S diurutkan lewat koordinat y menaik, maka untuk setiap titik S[i], titik S[j] (j &gt; i) yang punya jarak &lt; δ dari S[i] pasti memenuhi j - i ≤ 7.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tinjau persegi panjang lebar 2δ (x ∈ [x_mid - δ, x_mid + δ]) dan tinggi δ (y ∈ [S[i].y, S[i].y + δ]). 2) Bagi jadi 8 persegi berukuran (δ/2) × (δ/2) (4 di kiri x_mid, 4 di kanan x_mid). 3) Jarak dua titik dalam satu sub-kotak maksimal (δ/2)√2 ≈ 0,707δ &lt; δ, hingga tiap sub-kotak kiri hanya bisa dihuni ≤ 1 titik dari Q dan tiap sub-kotak kanan ≤ 1 titik dari R. 4) Total titik maksimal di 8 kotak ialah 8 (termasuk S[i] sendiri), menyisakan maksimal 7 titik pembanding.</p>
<h4>Contoh &amp; latihan</h4><p>Andaikan S berisi 200 titik pada x = x_mid ± δ/2 yang terurut menurut y. Untuk titik ke-0 di y = 10 dan δ = 4, algoritma hanya memeriksa S[1] hingga S[7] dan langsung berhenti (`break`) begitu S[j].y - S[0].y ≥ 4. Total perbandingan jarak di semua strip S paling banyak 7·|S| = 1.400 kali alih-alih 200·199/2 = 19.900 kali! Latihan: Buktikan mengapa jangkauan pembanding cukup 7 titik dan bahkan bisa diperketat jadi 6 titik (atau 15 jika memakai kotak δ × 2δ).</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku jika δ = min(δ_L, δ_R) sudah dipatuhi oleh semua pasangan internal di tiap sisi kiri dan kanan.</p>
<h4>Keterkaitan</h4><p>Membuktikan batas 7 titik pada strip 2δ dari 10.B, dengan pengurutan Y yang dipercepat di 10.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §33.4; Kleinberg &amp; Tardos, Algorithm Design (2005) §5.4.</p>
<h4>Kesalahan umum</h4><p>Membandingkan titik S[i] dengan semua titik S[j] di strip ketika syarat |S[j].y - S[i].y| &lt; δ lupa diberhentikan (break), yang mengembalikan kompleksitas fase Combine ke O(n²).</p>
</details>
<details>
<summary><h3>D. Teknik Presorting Y-Coordinate agar Kompleksitas O(n log n) Murni</h3></summary>
<p><strong>Catatan:</strong> Menghindari pengurutan ulang O(n log n) di setiap pemanggilan rekursif dengan mempertahankan daftar Py yang sudah terurut y pakai penyaringan linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan implementasi O(n log² n) yang mengurutkan ulang strip dengan implementasi O(n log n) murni lewat presorting.</p>
<h4>Poin bahasan</h4><ul><li>Jebakan umum: memanggil sort(S, key=y) di setiap rekursi memberi T(n) = 2T(n/2) + O(n log n) = O(n log² n).</li><li>Solusi presorting: urutkan Px (lewat x) dan Py (lewat y) satu kali di awal.</li><li>Pemeliharaan Py_L dan Py_R linear O(n) saat membelah di x_mid.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Presorting Y-Coordinate ialah teknik menyiapkan larik Px (terurut x) dan Py (terurut y) sebelum rekursi dimulai, lalu memecah Py jadi Py_L dan Py_R dalam waktu Θ(n) pada tiap simpul pohon rekursi hingga fase Combine hanya berbiaya Θ(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Di awal: Px = sort(P, x), Py = sort(P, y) dalam O(n log n). 2) Di tiap panggilan rekursif: pisahkan Py jadi Py_L (titik yang masuk Q) dan Py_R (titik yang masuk R) pakai himpunan atau indeks urutan Px dalam O(n). 3) Bangun strip Sy langsung dari Py dengan menyaring |p.x - x_mid| &lt; δ hingga Sy otomatis terurut y! 4) Rekurensi T(n) = 2T(n/2) + O(n) = O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 1.048.576 titik (2²⁰): mengurutkan ulang strip di tiap simpul rekursi memakan ~400 juta operasi (faktor log² n = 400), sementara memelihara Py linear (atau melakukan Merge Sort menurut y di fase naik) hanya memakan ~20 juta operasi (faktor log n = 20) — 20 kali lebih cepat teoretis! Latihan: Tunjukkan cara alternatif menggabungkan Py_L dan Py_R bottom-up saat kembali dari rekursi (mirip Merge Sort) tanpa perlu himpunan penanda Q.</p>
<h4>Batas Cakupan</h4><p>Fokus pada implementasi deterministik O(n log n).</p>
<h4>Keterkaitan</h4><p>Menghilangkan sort ulang 10.C lewat presorting Y, sebelum menganalisis dimensi d ≥ 3 di 10.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §33.4; Kleinberg &amp; Tardos, Algorithm Design (2005) §5.4.</p>
<h4>Kesalahan umum</h4><p>Memisahkan Py hanya dengan uji `p.x ≤ x_mid` ketika beberapa titik punya koordinat x tepat sama dengan x_mid, yang memicu ketidakcocokan ukuran antara Px_L dan Py_L.</p>
</details>
<details>
<summary><h3>E. Generalisasi Closest Pair ke Dimensi d ≥ 3</h3></summary>
<p><strong>Catatan:</strong> Memperluas strategi pemisahan hiperplane dan kotak strip dari 2D ke ruang 3D serta dimensi d konstan, beserta batas kutukan dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis perubahan konstanta jumlah tetangga strip di ruang 3D dan memahami kapan D&amp;C kehilangan keunggulan pada d besar.</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan ruang dengan hiperplane x_d = c dan slab ketebalan 2δ.</li><li>Proyeksi titik di slab ke dimensi (d - 1) dan batas pengemasan kubus (δ/√d).</li><li>Pertumbuhan konstanta pembanding eksponensial atas d (curse of dimensionality).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada ruang ℝ^d, masalah Closest Pair membagi titik lewat hiperplane (d-1)-dimensi lalu mencari pasangan di slab selebar 2δ pakai rekursi pada dimensi d - 1 atau pengemasan sub-kubus sisi δ/√d.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Di ℝ³: sub-kubus bersisi δ/2 punya diagonal (δ/2)√3 ≈ 0,866δ &lt; δ, hingga tiap sub-kubus berisi maksimal 1 titik dan jumlah tetangga pembanding meningkat dari 7 (di 2D) jadi sekitar 31–63 titik (atau dianalisis via proyeksi 2D berulang: T₃(n) = 2T₃(n/2) + O(n log n) = O(n log² n)).</p>
<h4>Contoh &amp; latihan</h4><p>Pada ruang 3D (d = 3) dengan kubus sisi δ/2: slab 2δ × δ × δ terbagi jadi 4 × 2 × 2 = 16 kubus di sisi kiri dan 16 kubus di kanan (di atas z_i), hingga ada paling banyak 31 kandidat di atas z_i (atau ~15 titik dalam bola jarak δ). Namun untuk d = 20, jumlah sub-kubus sisi δ/√20 tumbuh eksponensial ~ (2√20)^20, membuat brute force O(d·n²) jauh lebih cepat daripada D&amp;C untuk n ≤ 10⁶! Latihan: Hitung diagonal sub-kubus sisi δ/2 di ruang 4D (d = 4) dan periksa apakah masih &lt; δ.</p>
<h4>Batas Cakupan</h4><p>Fokus pada dimensi d kecil dan tetap (d = 2 atau 3).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dengan perluasan 10.D ke dimensi tinggi, melanjutkan geometri ke Convex Hull Bab 11. Sumber: Bentley &amp; Shamos, Proceedings of the 8th STOC (1976) (Divide-and-Conquer in Multidimensional Space); Preparata &amp; Shamos, Computational Geometry (1985) §5.4.</p>
<h4>Kesalahan umum</h4><p>Pakai pembagian sub-kubus sisi δ/2 pada dimensi d = 4 tanpa memeriksa diagonalnya: (δ/2)√4 = δ, yang berarti dua titik berjarak tepat δ di sudut berlawanan bisa berada di satu kubus!</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Geometri Komputasional II: Convex Hull Divide and Conquer</h2></summary>
<p><strong>Catatan:</strong> Merancang algoritma Convex Hull berbasis D&amp;C lewat Quickhull serta Merge Hull (Upper dan Lower Tangent), lengkap dengan Rotating Calipers dan Half-Plane Intersection.</p>
<details>
<summary><h3>A. Masalah Convex Hull dan Strategi Quickhull</h3></summary>
<p><strong>Catatan:</strong> Pakai pendekatan mirip Quicksort pada bidang 2D dengan memilih titik ekstrem, membentuk segitiga pemisah, dan membuang titik-titik interior.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menelusuri algoritma Quickhull untuk membangun Convex Hull 2D serta membedakan kasus rata-rata dan kasus terburuknya.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan titik kiri-terjauh A dan kanan-terjauh B jadi garis pembagi awal.</li><li>Pencarian titik C terjauh dari garis AB memakai luas bertanda (cross product).</li><li>Pembuangan semua titik di segitiga ABC dan rekursi pada sisi luar AC dan CB.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Convex Hull (selubung cembung) dari himpunan titik P di ℝ² ialah poligon cembung terkecil yang memuat semua titik di P. Quickhull mencari simpul hull rekursif dengan membuang titik interior segitiga.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Temukan titik x-min (A) dan x-max (B); bagi sisa titik ke S₁ (kiri garis berarah AB) dan S₂ (kiri BA). 2) Pada FindHull(S, P, Q): jika S kosong kembali; pilih titik C ∈ S yang memaksimalkan |(C - P) × (Q - P)|. 3) Buang titik di ΔPCQ; rekursi pada titik di sebelah kiri PC dan CQ.</p>
<h4>Contoh &amp; latihan</h4><p>Titik P = {(0,0), (4,0), (2,3), (2,1), (1,1), (3,1)}: A=(0,0), B=(4,0). Di atas AB: titik terjauh C=(2,3) dengan cross product |(2,3)×(4,0)| = 12 (luas = 6). Titik (2,1), (1,1), dan (3,1) berada di ΔABC hingga langsung dibuang. Sisi kiri AC dan kanan CB kosong, memberi hull [(0,0), (4,0), (2,3)]. Latihan: Bangun himpunan 6 titik di sepanjang paraboloid/lingkaran yang memaksa Quickhull bekerja dalam waktu kuadratik Θ(n²).</p>
<h4>Batas Cakupan</h4><p>Fokus pada Quickhull di bidang 2D; algoritma inkremental Graham Scan dan Andrew Monotone Chain tidak jadi fokus utama di buku ini.</p>
<h4>Keterkaitan</h4><p>Melanjutkan geometri Bab 10 ke Convex Hull lewat Quickhull sebelum penggabungan deterministik 11.B. Sumber: Preparata &amp; Shamos, Computational Geometry (1985) §3.3; Barber, Dobkin, &amp; Huhdanpaa, ACM TOMS 22(4) (1996) (The Quickhull Algorithm).</p>
<h4>Kesalahan umum</h4><p>Salah tanda pada uji orientasi cross product (CW vs CCW) hingga algoritma justru membuang titik-titik terluar dan mempertahankan titik interior.</p>
</details>
<details>
<summary><h3>B. Penggabungan Dua Convex Hull Terurut (Upper dan Lower Tangent)</h3></summary>
<p><strong>Catatan:</strong> Mempelajari tahap Combine pada Merge Hull (Preparata-Hong) untuk menemukan garis singgung atas dan bawah antara dua poligon cembung terpisah dalam waktu O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan prosedur walking tangent untuk menggabungkan Convex Hull kiri dan kanan linear.</p>
<h4>Poin bahasan</h4><ul><li>Prasyarat: titik diurutkan menurut x hingga hull kiri H_L dan kanan H_R terpisah vertikal.</li><li>Penemuan Upper Tangent (u_L, u_R) dengan menaikkan sisi kanan searah jarum jam dan kiri berlawanan jarum jam.</li><li>Penemuan Lower Tangent (l_L, l_R) simetris, lalu membuang rantai simpul interior.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Garis singgung atas (Upper Tangent) antara dua selubung cembung terpisah H_L dan H_R ialah garis yang lewat satu simpul u_L ∈ H_L dan satu simpul u_R ∈ H_R sedemikian hingga semua titik H_L ∪ H_R terletak di bawah atau pada garis itu.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Mulai dari titik kanan-terjauh i di H_L dan kiri-terjauh j di H_R. 2) Selama sisi (H_L[i], H_R[j], H_R[j-1]) berbelok ke kiri (atau di atas garis): majukan j searah jarum jam di H_R; selama sisi berbelok ke kanan atas H_L[i+1]: majukan i berlawanan jarum jam di H_L. Ulangi sampai kedua pointer berhenti. 3) Lakukan prosedur simetris untuk Lower Tangent.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan H_L = [(0,0), (2,2), (1,4)] (kanan-terjauh i=(2,2)) dan H_R = [(4,1), (6,3), (5,0)] (kiri-terjauh j=(4,1)). Cek garis (2,2)–(4,1): titik berikut di H_R (di atas) ialah (6,3) di atas garis (2,2)–(4,1) → geser j ke (6,3). Sekarang cek (2,2)–(6,3): titik (1,4) di H_L berada di atas garis (6,3)–(2,2) → geser i ke (1,4). Kini semua titik H_L dan H_R di bawah garis (1,4)–(6,3) → Upper Tangent ditemukan! Latihan: Lanjutkan langkah mencari Lower Tangent untuk pasangan H_L dan H_R yang sama.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan kedua selubung cembung H_L dan H_R terpisah linear lewat koordinat x.</p>
<h4>Keterkaitan</h4><p>Mengganti partisi 11.A dengan merge dua hull via tangent, yang kompleksitasnya dikaji di 11.C. Sumber: Preparata &amp; Hong, Communications of the ACM 20(2) (1977); O'Rourke, Computational Geometry in C Ed. 2 (1998, Cambridge University Press) §3.8.</p>
<h4>Kesalahan umum</h4><p>Menangani titik kolinear pada garis singgung tanpa membuang titik antara yang tepat pada segmen garis singgung, hingga menyisakan simpul redundan.</p>
</details>
<details>
<summary><h3>C. Analisis Waktu O(n log n) pada Merge Hull vs O(nh) pada Quickhull</h3></summary>
<p><strong>Catatan:</strong> Membandingkan jaminan batas terburuk O(n log n) pada Merge Hull atas kompleksitas keluaran-sensitif O(nh) dan kasus terburuk O(n²) pada Quickhull.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan efisiensi Merge Hull dan Quickhull pada distribusi titik berbentuk lingkaran vs titik di persegi.</p>
<h4>Poin bahasan</h4><ul><li>Rekurensi Merge Hull: T(n) = 2T(n/2) + Θ(n) → dijamin Θ(n log n) di semua kasus.</li><li>Analisis Quickhull: O(n log n) rata-rata pada titik acak seragam, namun Θ(n²) jika semua titik di busur konveks.</li><li>Perbandingan dengan Chan's Algorithm O(n log h) yang menggabungkan D&amp;C dengan Jarvis March.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Merge Hull menjamin kompleksitas kasus terburuk Θ(n log n) sebab setiap pointer tangent hanya berjalan mengelilingi keliling H_L dan H_R paling banyak sekali per tahap penggabungan. Quickhull bersifat sensitif atas jumlah simpul hull h namun rentan degradasi jika partisi tak seimbang.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada Merge Hull: pengurutan awal x memakan O(n log n); tiap tingkat pohon rekursi menggabungkan total n simpul dalam Θ(n) pada kedalaman log₂ n. 2) Pada Quickhull: jika semua n titik berada pada setengah lingkaran dan setiap pemilihan titik terjauh C membagi S jadi 1 dan n - 2, maka T(n) = T(n - 2) + O(n) = Θ(n²).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 100.000 titik yang tersebar seragam di persegi satuan, hampir 99,9% titik terbuang pada 2 tingkat pertama Quickhull (sebab h ≈ O(log n) ≈ 17 simpul), hingga Quickhull sering berjalan hanya dalam ~2n langkah (lebih cepat dari Merge Hull!). Namun jika 100.000 titik berada pada keliling lingkaran (h = 100.000), Merge Hull tetap selesai dalam ~1,7·10⁶ langkah sementara Quickhull dengan partisi buruk bisa melambat drastis. Latihan: Jelaskan bagaimana Chan's Algorithm membagi n titik jadi ⌈n/m⌉ grup berukuran m lalu menggabungkannya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis kompleksitas 2D; algoritma Quickhull 3D punya kompleksitas kasus terburuk O(n²) sebab ukuran hull 3D bisa O(n).</p>
<h4>Keterkaitan</h4><p>Membandingkan O(n log n) Merge Hull 11.B vs O(nh) Quickhull, sebelum mencari diameter di 11.D. Sumber: de Berg dkk., Comp. Geometry Ed. 3 (2008) §1.1 &amp; §11; Chan, Discrete &amp; Computational Geometry 16(4) (1996).</p>
<h4>Kesalahan umum</h4><p>Pakai Quickhull pada input terstruktur yang semua titiknya terletak di batas kurva cembung dalam aplikasi kritis waktu-nyata tanpa jaminan batas terburuk.</p>
</details>
<details>
<summary><h3>D. Titik Terjauh (Diameter Convex Hull) dengan Rotating Calipers Pasca-Hull</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan Convex Hull hasil D&amp;C untuk menemukan pasangan titik terjauh (Diameter himpunan titik) dalam waktu O(n) pakai metode Rotating Calipers.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan mengapa pasangan titik terjauh pasti berada pada simpul Convex Hull dan mencarinya dengan dua pointer berlawanan.</p>
<h4>Poin bahasan</h4><ul><li>Bukti bahwa diameter himpunan titik P selalu dicapai oleh pasangan simpul antipodal pada Convex Hull(P).</li><li>Gerakan dua kaliper sejajar (two pointers i dan j) mengelilingi poligon cembung.</li><li>Kompleksitas total: O(n log n) untuk hull + O(n) untuk Rotating Calipers.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diameter dari himpunan titik P ialah jarak Euclidean maksimum max_{p, q ∈ P} d(p, q). Pasangan antipodal ialah dua simpul poligon cembung yang bisa diapit oleh dua garis sejajar tanpa memotong interior poligon.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bangun Convex Hull H dengan h simpul berurut CCW. 2) Untuk setiap sisi e = (H[i], H[i+1]), majukan pointer j selama luas segitiga Δ(H[i], H[i+1], H[j+1]) &gt; Δ(H[i], H[i+1], H[j]). 3) Perbarui ans = max(ans, d(H[i], H[j]), d(H[i+1], H[j])). 4) Karena j hanya berputar mengelilingi H maksimal 1–2 putaran, biaya langkah ini Θ(h).</p>
<h4>Contoh &amp; latihan</h4><p>Pada persegi satuan H = [(0,0), (1,0), (1,1), (0,1)]: i=0 sisi (0,0)-(1,0), j maju ke (1,1) (luas 0,5) lalu bandingkan dengan (0,1) (luas 0,5). Jarak d((0,0), (1,1)) = √2 ≈ 1,414 dan d((1,0), (0,1)) = √2. Semua h = 4 simpul diperiksa dalam O(h) langkah setelah hull terbentuk. Latihan: Tunjukkan mengapa fungsi jarak dari suatu sisi ke simpul-simpul poligon cembung bersifat unimodal, hingga pointer j tidak pernah perlu mundur.</p>
<h4>Batas Cakupan</h4><p>Fokus pada diameter 2D; pencarian diameter pada dimensi 3D butuh teknik berbeda di luar O(n log n) sederhana.</p>
<h4>Keterkaitan</h4><p>Memakai Rotating Calipers di atas hull 11.C untuk diameter, berpasangan dengan half-plane di 11.E. Sumber: Shamos, Computational Geometry (PhD Thesis, Yale University, 1978); Toussaint, IEEE MELECON (1983) (Solving Geometric Problems with the Rotating Calipers).</p>
<h4>Kesalahan umum</h4><p>Mencoba menerapkan Ternary Search atau Rotating Calipers langsung pada titik acak tanpa membangun Convex Hull dulu, atau lupa kondisi modulasi `(j + 1) % h`.</p>
</details>
<details>
<summary><h3>E. Perpotongan Setengah-Bidang (Half-Plane Intersection) via Divide and Conquer</h3></summary>
<p><strong>Catatan:</strong> Memecah himpunan n pertidaksamaan linear 2D (a_i x + b_i y ≤ c_i) jadi dua bagian dan menggabungkan dua poligon cembung perpotongannya dalam O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan irisan n setengah-bidang 2D jadi masalah D&amp;C berbiaya Θ(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Representasi setengah-bidang jadi daerah sebelah kiri garis berarah.</li><li>Irisan dua poligon cembung berjumlah m dan k sisi selalu berupa poligon cembung dengan ≤ m + k sisi.</li><li>Algoritma irisan dua poligon cembung dalam waktu O(m + k) lewat pemindaian garis horizontal atau advancing edges.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Half-Plane Intersection mencari daerah layak (feasible region) berupa poligon cembung (terbatas atau tak terbatas) yang memenuhi semua n pertidaksamaan linear a_i x + b_i y ≤ c_i serentak.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bagi n setengah-bidang jadi H₁ dan H₂ tiap berukuran n/2. 2) Rekursi memberi dua daerah cembung C₁ = ∩ H₁ dan C₂ = ∩ H₂. 3) Hitung irisan C₁ ∩ C₂ dalam waktu O(|C₁| + |C₂|) dengan dua pointer menyusuri batas poligon (atau dua sapuan horizontal). 4) Rekurensi T(n) = 2T(n/2) + O(n) = Θ(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan 4 pertidaksamaan membentuk kotak: x ≥ 0, x ≤ 5, y ≥ 0, y ≤ 4. Paruh pertama {x ≥ 0, x ≤ 5} memberi pita vertikal 0 ≤ x ≤ 5; paruh kedua {y ≥ 0, y ≤ 4} memberi pita horizontal 0 ≤ y ≤ 4. Penggabungan memotong keempat sisi pada titik sudut (0,0), (5,0), (5,4), dan (0,4) membentuk persegi panjang 5×4 dalam waktu linear. Latihan: Tunjukkan bagaimana mendeteksi bahwa irisan dua setengah-bidang memberi himpunan kosong (infeasible).</p>
<h4>Batas Cakupan</h4><p>Fokus pada dimensi 2D; pemrograman linear 2D berwaktu O(n) acak (Seidel) tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 lewat dualitas half-plane dari 11.D, sebelum masuk dekomposisi pohon di Bab 12. Sumber: de Berg dkk., Comp. Geometry Ed. 3 (2008) §4.2; Preparata &amp; Shamos, Computational Geometry (1985) §7.2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan batas daerah tak terbatas (unbounded) pada paruh rekursi awal; sebaiknya bungkus semua bidang dengan bounding box raksasa [-M, M]² di awal agar semua poligon selalu tertutup.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Divide and Conquer pada Pohon dan Struktur Hierarkis</h2></summary>
<p><strong>Catatan:</strong> Menerapkan paradigma pemecahan-dan-penggabungan pada struktur pohon biner maupun pohon umum, mulai dari rekonstruksi pohon, Cartesian Tree, RMQ Sparse Table, hingga Centroid Decomposition.</p>
<details>
<summary><h3>A. Konstruksi Balanced BST dari Larik Terurut</h3></summary>
<p><strong>Catatan:</strong> Mengubah larik terurut A[0..n-1] jadi Binary Search Tree seimbang sempurna dengan memilih elemen tengah jadi akar rekursif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun pohon biner seimbang dengan tinggi ⌊log₂ n⌋ dalam waktu Θ(n) dari larik atau linked list terurut.</p>
<h4>Poin bahasan</h4><ul><li>Pemilihan akar mid = lo + (hi - lo) // 2 untuk menjamin selisih tinggi sub-pohon ≤ 1.</li><li>Rekursi pada [lo..mid-1] jadi anak kiri dan [mid+1..hi] jadi anak kanan.</li><li>Varian pada Singly Linked List terurut dengan simulasi Inorder Traversal Θ(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konstruksi Balanced BST dari larik terurut menaruh elemen tengah di akar dan memetakan dua sub-larik tersisa ke sub-pohon kiri dan kanan hingga setiap simpul memenuhi sifat BST sekaligus tinggi total O(log n).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada larik: jika lo &gt; hi kembalikan null; mid = lo + (hi - lo)//2; node = Node(A[mid]); node.left = build(lo, mid-1); node.right = build(mid+1, hi). 2) Pada linked list: hitung panjang n, bangun kiri pada n//2 simpul pertama sambil memajukan pointer list global, buat akar, lalu bangun kanan pada n - n//2 - 1 simpul.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [1, 2, 3, 4, 5, 6, 7] (n = 7): mid=3 → akar 4. Kiri [1, 2, 3] → akar 2, anak 1 dan 3. Kanan [5, 6, 7] → akar 6, anak 5 dan 7. Terbentuk pohon seimbang sempurna setinggi 2 dengan tepat 7 pemanggilan fungsi (Θ(n)). Jika memakai linked list dan mencari titik tengah lewat slow-fast pointer di tiap level, biayanya naik jadi Θ(n log n), sementara metode inorder pointer global menjaganya tetap Θ(n). Latihan: Telusuri simulasi inorder pointer pada linked list 1 → 2 → 3 → 4 → 5.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembangunan pohon statis sekali jadi.</p>
<h4>Keterkaitan</h4><p>Mengalihkan D&C dari ruang 2D Bab 11 ke Balanced BST dari larik terurut, lalu rekonstruksi 12.B. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §3.4 &amp; §5; McDowell, Cracking the Coding Interview Ed. 6 (2015, CareerCup) Bab 4 soal 4.2.</p>
<h4>Kesalahan umum</h4><p>Memakai pencarian tengah linear di setiap rekursi pada linked list yang menurunkan kinerja dari Θ(n) ke Θ(n log n).</p>
</details>
<details>
<summary><h3>B. Rekonstruksi Pohon Biner dari Traversal Preorder dan Inorder</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan elemen pertama Preorder jadi akar untuk membelah larik Inorder jadi sub-pohon kiri dan kanan rekursif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merekonstruksi struktur pohon biner unik dari pasangan traversal (Preorder + Inorder) atau (Postorder + Inorder) dalam waktu Θ(n).</p>
<h4>Poin bahasan</h4><ul><li>Akar sub-pohon selalu ialah elemen terdepan pada Preorder (atau terakhir pada Postorder).</li><li>Pencarian posisi akar di Inorder membelah Inorder jadi sub-pohon kiri (ukuran L) dan kanan.</li><li>Penggunaan Hash Map nilai → indeks Inorder untuk memangkas pencarian dari O(n) jadi O(1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan dua barisan traversal pohon biner dengan nilai simpul unik, kombinasi Preorder (Akar-Kiri-Kanan) dan Inorder (Kiri-Akar-Kanan) unik menentukan topologi pohon biner.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Simpan indeks setiap nilai di Inorder ke peta `pos[val]`. 2) Fungsi build(pre_l, pre_r, in_l, in_r): ambil akar = Pre[pre_l], cari idx = pos[akar]. 3) Ukuran kiri left_sz = idx - in_l. 4) Anak kiri dibangun dari Pre[pre_l+1 .. pre_l+left_sz] &amp; In[in_l .. idx-1]; anak kanan dari sisa rentang.</p>
<h4>Contoh &amp; latihan</h4><p>Preorder = [3, 9, 20, 15, 7], Inorder = [9, 3, 15, 20, 7]: Akar = 3, posisi di Inorder = 1 → left_sz = 1. Anak kiri memakai Pre[1..1]=[9] dan In[0..0]=[9] (daun 9). Anak kanan memakai Pre[2..4]=[20, 15, 7] dan In[2..4]=[15, 20, 7] → akar 20 dengan daun kiri 15 dan kanan 7. Total biaya Θ(n) dengan Hash Map. Latihan: Mengapa pasangan Preorder dan Postorder saja tidak cukup menentukan pohon biner unik pada simpul beranak tunggal?</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan semua label simpul berbeda (unik).</p>
<h4>Keterkaitan</h4><p>Memakai pemilihan akar 12.A untuk rekonstruksi Preorder/Inorder, berlanjut ke nilai maks di 12.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §10.3 &amp; §12.1; Skiena, Algorithm Design Manual Ed. 3 (2020) §3.4.</p>
<h4>Kesalahan umum</h4><p>Mencari indeks akar pada Inorder dengan loop linear di setiap simpul, yang membuat pohon miring (skewed tree) berjalan dalam waktu Θ(n²).</p>
</details>
<details>
<summary><h3>C. Maximum Binary Tree (Cartesian Tree) via Divide and Conquer</h3></summary>
<p><strong>Catatan:</strong> Membangun Cartesian Tree dari larik A[0..n-1] dengan membelah larik pada indeks elemen maksimum dan merekursi ke kiri dan kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonstruksi Cartesian Tree dengan pendekatan D&amp;C serta mengenali sifat heap-ordered dan inorder-preserving-nya.</p>
<h4>Poin bahasan</h4><ul><li>Properti Cartesian Tree: traversal Inorder mengembalikan larik A, sementara setiap simpul ≥ anaknya (Max-Heap).</li><li>D&amp;C dasar: cari max(A[lo..hi]) dalam O(hi - lo) → Θ(n log n) rata-rata, Θ(n²) jika larik terurut.</li><li>Optimasi ke Θ(n) dengan Monotonic Stack atau Sparse Table RMQ untuk pencarian maksimum O(1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cartesian Tree atas larik A[0..n-1] ialah pohon biner dengan akar berisi elemen maksimum (atau minimum) pada A[0..n-1] di indeks m, sub-pohon kiri berupa Cartesian Tree dari A[0..m-1], dan sub-pohon kanan dari A[m+1..n-1].</p>
<h4>Rumus &amp; prosedur</h4><p>1) Basis lo &gt; hi → null. 2) Cari indeks m = argmax_{lo ≤ i ≤ hi} A[i]. 3) Buat simpul A[m], lalu sambungkan anak kiri build(lo, m-1) dan anak kanan build(m+1, hi). 4) Untuk menjamin O(n) terburuk pada larik terurut, gunakan Monotonic Decreasing Stack yang memelihara tulang punggung kanan pohon.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [3, 2, 1, 6, 0, 5]: Maksimum = 6 (indeks 3) → akar 6. Kiri [3, 2, 1] punya maksimum 3 (indeks 0) → kanan [2, 1] maksimum 2 → kanan 1. Kanan akar 6 ialah [0, 5] → maksimum 5 → kiri 0. Traversal Inorder pohon ini memberi [3, 2, 1, 6, 0, 5] persis sama dengan A! Latihan: Hitung jumlah perbandingan jika larik masukan ialah [1, 2, 3, ..., 1000] dengan metode D&amp;C tanpa stack.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konstruksi statis; penggunaan Treap acak untuk struktur data dinamis tidak dicakup.</p>
<h4>Keterkaitan</h4><p>Mengganti akar 12.B dengan elemen maks menjadi Cartesian Tree, mendasari reduksi LCA ke RMQ 12.D. Sumber: Vuillemin, Communications of the ACM 23(4) (1980) (A Unifying Look at Data Structures); Bender &amp; Farach-Colton, LATIN (2000).</p>
<h4>Kesalahan umum</h4><p>Mengira kompleksitas D&amp;C Cartesian Tree selalu O(n log n) tanpa menyadari bahwa masukan yang sudah terurut menaik/menurun memberi pohon miring berbiaya Θ(n²).</p>
</details>
<details>
<summary><h3>D. Lowest Common Ancestor (LCA) dan Euler Tour + RMQ Sparse Table</h3></summary>
<p><strong>Catatan:</strong> Mereduksi masalah Lowest Common Ancestor pada pohon berakar jadi Range Minimum Query (RMQ) memakai Euler Tour serta D&amp;C di atas blok (Sparse Table).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengonversi pohon jadi larik Euler Tour dan menjawab query LCA dalam O(1) setelah praproses O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Pencatatan barisan simpul (2n - 1 elemen) dan kedalaman (depth) selama DFS Euler Tour.</li><li>Reduksi LCA(u, v): simpul dengan kedalaman minimum di antara kemunculan pertama u dan v.</li><li>Sparse Table untuk RMQ: membagi rentang jadi dua blok tumpang tindih berukuran 2^k.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lowest Common Ancestor (LCA) dari simpul u dan v pada pohon berakar T ialah simpul terdalam yang ialah leluhur bagi u sekaligus v. Lewat Euler Tour, LCA(u, v) jadi simpul ber-depth terkecil pada interval [first[u], first[v]].</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jalankan DFS Euler Tour mencatat `euler[0..2n-2]` dan `depth[0..2n-2]` serta indeks kemunculan pertama `first[u]`. 2) Bangun Sparse Table `st[k][i]` yang menyimpan indeks minimum pada rentang panjang 2^k dari i dengan DP O(n log n). 3) Query [L, R]: k = ⌊log₂(R - L + 1)⌋, kembalikan argmin(st[k][L], st[k][R - 2^k + 1]).</p>
<h4>Contoh &amp; latihan</h4><p>Pohon berakar di 1 dengan anak 2, 3 dan simpul 2 punya anak 4, 5: Euler Tour = [1, 2, 4, 2, 5, 2, 1, 3, 1], Depth = [0, 1, 2, 1, 2, 1, 0, 1, 0]. Kemunculan pertama: first[4]=2, first[5]=4, first[3]=7. Untuk LCA(4, 5): rentang [2..4] di Euler punya depth [2, 1, 2], minimumnya 1 pada simpul 2. Untuk LCA(4, 3): rentang [2..7] punya depth [2, 1, 2, 1, 0, 1], minimumnya 0 pada simpul 1. Latihan: Bangun tabel Sparse Table untuk barisan depth berpanjang 9 itu.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Sparse Table O(n log n) ruang dan O(1) query.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Euler Tour dan Sparse Table dengan 12.C untuk LCA O(1), sebelum centroid di 12.E. Sumber: Bender &amp; Farach-Colton, LATIN (2000) (The LCA Problem Revisited); Laaksonen, Competitive Programmer's Handbook (2018) Bab 18.</p>
<h4>Kesalahan umum</h4><p>Lupa menukar L dan R ketika `first[u] &gt; first[v]` sebelum melakukan query RMQ pada interval [L, R].</p>
</details>
<details>
<summary><h3>E. Centroid Decomposition pada Pohon Tak-Berarah untuk Query Jarak</h3></summary>
<p><strong>Catatan:</strong> Mengeneralisasi pemecahan tengah larik ke pohon umum dengan mencari Centroid (simpul pemisah yang menjamin tiap komponen tersisa berukuran ≤ n/2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menemukan Centroid pohon dalam Θ(n) dan pakai pohon dekomposisi berdiameter ≤ log₂ n menghitung jumlah lintasan berjarak K.</p>
<h4>Poin bahasan</h4><ul><li>Definisi Centroid: simpul c yang bila dihapus menyisakan semua sub-pohon beranggota ≤ ⌊n/2⌋.</li><li>Algoritma pencarian Centroid dengan menghitung ukuran sub-pohon dan berjalan menuju anak terberat.</li><li>Tinggi Centroid Tree paling banyak ⌊log₂ n⌋, memberi kompleksitas total O(n log n) atau O(n log² n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Centroid Decomposition ialah D&amp;C pada pohon tak-berarah T beranggota n simpul yang memilih centroid c (setiap komponen T \ {c} berukuran ≤ n/2), memproses semua lintasan yang melewati c, lalu menghapus c dan merekursi pada tiap komponen tersisa.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung `sz[u]` pada komponen aktif. 2) Mulai dari akar komponen, jika ada anak v dengan `sz[v] &gt; n/2`, pindah ke v; jika tidak ada, simpul saat ini ialah centroid c. 3) Untuk menghitung pasangan simpul berjarak K: kumpulkan jarak semua simpul di sub-pohon anak c satu per satu, cocokkan dengan peta frekuensi jarak dari anak-anak c sebelumnya, lalu tandai c telah dihapus dan rekursi ke tetangga c.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pohon garis 1–2–3–4–5–6–7 (n = 7): Centroid pertama ialah 4 (memecah jadi komponen [1,2,3] ukuran 3 ≤ 3 dan [5,6,7] ukuran 3 ≤ 3). Pada tingkat 2, centroid [1,2,3] ialah 2 dan [5,6,7] ialah 6. Pohon Centroid punya kedalaman hanya 2 (≤ log₂ 7)! Untuk mencari pasangan berjarak K = 3 yang melewati 4: anak kiri memberi jarak {1, 2, 3} dan anak kanan memberi jarak {1, 2, 3}, hingga pasangan berjarak 3 ialah (3,6) dan (2,5), ditambah (1,4) dan (4,7) ke centroid sendiri. Latihan: Tunjukkan bahwa setiap pohon beranggota n ≥ 1 selalu punya paling sedikit 1 dan paling banyak 2 centroid.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pohon tanpa pembaruan topologi dinamis (statis).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dengan Centroid Decomposition (melengkapi Buku 11), membuka interval di Bab 13. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 18 &amp; Bab 29; Jordan, Journal für die reine und angewandte Mathematik 70 (1869) (teorema centroid pohon).</p>
<h4>Kesalahan umum</h4><p>Lupa menghitung ulang ukuran sub-pohon `sz[u]` setelah menghapus centroid c pada tingkat sebelumnya, atau tidak mengecualikan simpul yang sudah dihapus saat mengecek `sz[v] &gt; total_sz/2`.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Masalah Sub-Larik Maksimum dan Divide-on-Interval</h2></summary>
<p><strong>Catatan:</strong> Menerapkan pemecahan berbasis titik tengah dan titik minimum pada larik satu dimensi serta ekspresi menyelesaikan Maximum Subarray, Segment Tree Merging, Histogram, dan Pemecahan String.</p>
<details>
<summary><h3>A. Maximum Subarray Sum (Divide and Conquer O(n log n) vs Kadane)</h3></summary>
<p><strong>Catatan:</strong> Memecah pencarian jumlah sub-larik kontigu maksimum ke kasus kiri, kanan, dan melintasi titik tengah (crossing midpoint) dalam Θ(n log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan algoritma D&amp;C Maximum Subarray serta membandingkannya dengan algoritma Kadane Θ(n).</p>
<h4>Poin bahasan</h4><ul><li>Tiga kandidat lokasi sub-larik optimal: seluruhnya di kiri, seluruhnya di kanan, atau melintasi mid.</li><li>Penghitungan max_crossing_subarray dalam Θ(n) dengan menyapu ke kiri dari mid dan ke kanan dari mid+1.</li><li>Mengapa pendekatan D&amp;C tetap penting meski Kadane O(n): dasar untuk query rentang dinamis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan larik A[lo..hi], Maximum Subarray Problem mencari sub-larik kontigu A[i..j] (lo ≤ i ≤ j ≤ hi) dengan jumlah elemen terbesar. Pada D&amp;C, solusi lintas-tengah memaksimalkan jumlah akhiran kiri ditambah awalan kanan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika lo == hi, kembalikan A[lo]. 2) Hitung L = MaxSub(lo, mid) dan R = MaxSub(mid+1, hi). 3) Hitung C_L = max_{lo ≤ i ≤ mid} Σ_{k=i}^{mid} A[k] dan C_R = max_{mid+1 ≤ j ≤ hi} Σ_{k=mid+1}^{j} A[k]. 4) Kembalikan max(L, R, C_L + C_R). Rekurensi: T(n) = 2T(n/2) + Θ(n) = Θ(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [-2, 1, -3, 4, -1, 2, 1, -5, 4] (n = 9, mid = 4): Paruh kiri [-2, 1, -3, 4, -1] memberi max = 4 ([4]); paruh kanan [2, 1, -5, 4] memberi max = 4 ([4]). Lintas tengah dari mid=4 (-1): akhiran kiri terbaik = (-1) + 4 = 3 ([4, -1]); awalan kanan terbaik = 2 + 1 = 3 ([2, 1]). Maka lintas tengah = 3 + 3 = 6 ([4, -1, 2, 1]), yang mengalahkan 4 dan 4! Latihan: Lacak nilai akhir untuk A = [-5, -2, -8, -1, -4] (semua elemen negatif) dan pastikan jawabannya -1.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan D&amp;C dan alasan konseptualnya.</p>
<h4>Keterkaitan</h4><p>Beralih dari pohon Bab 12 ke interval 1D Maximum Subarray, polanya diperumum ke Segment Tree 13.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.1 (edisi 3) &amp; §4; Bentley, Programming Pearls Ed. 2 (2000) Kolom 8.</p>
<h4>Kesalahan umum</h4><p>Menginisialisasi penampung jumlah C_L dan C_R dengan 0 alih-alih -∞, yang memberi jawaban keliru 0 ketika semua elemen larik bernilai negatif.</p>
</details>
<details>
<summary><h3>B. Generalisasi Crossing-Midpoint untuk Query Rentang (Segment Tree Node Merging)</h3></summary>
<p><strong>Catatan:</strong> Mengangkat logika penggabungan Maximum Subarray D&amp;C jadi empat atribut simpul Segment Tree agar query sub-larik maksimum rentang [L, R] berjalan dalam O(log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang struktur simpul Segment Tree yang menggabungkan dua blok bersebelahan dalam O(1).</p>
<h4>Poin bahasan</h4><ul><li>Empat atribut per simpul: total_sum, max_prefix, max_suffix, max_subarray.</li><li>Aturan penggabungan node L dan R asosiatif dalam O(1).</li><li>Aplikasi langsung untuk query rentang dinamis dengan pembaruan titik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simpul penggabungan rentang menyimpan tupel (sum, pref, suff, best) untuk interval A[l..r], yang memungkinkan penggabungan dua interval bersebelahan asosiatif dalam O(1) tanpa memindai ulang elemen.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Daun tunggal A[i] dengan nilai v: (sum=v, pref=v, suff=v, best=v). 2) Gabungan L dan R: res.sum = L.sum + R.sum; res.pref = max(L.pref, L.sum + R.pref); res.suff = max(R.suff, R.sum + L.suff); res.best = max(L.best, R.best, L.suff + R.pref).</p>
<h4>Contoh &amp; latihan</h4><p>Gabungkan blok kiri L = [4, -1] → (sum=3, pref=4, suff=3, best=4) dengan blok kanan R = [2, 1, -5] → (sum=-2, pref=3, suff=-2, best=3): res.sum = 3 + (-2) = 1; res.pref = max(4, 3 + 3) = 6; res.suff = max(-2, -2 + 3) = 1; res.best = max(4, 3, 3 + 3) = 6! Semua atribut konsisten dengan sub-larik [4, -1, 2, 1]. Latihan: Terapkan rumus yang sama jika elemen ke-3 diubah dari 2 jadi -10.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme penggabungan asosiatif D&amp;C.</p>
<h4>Keterkaitan</h4><p>Memperluas node merging crossing-midpoint 13.A ke Segment Tree, sebelum min-index split di 13.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 9; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4.</p>
<h4>Kesalahan umum</h4><p>Hanya menyimpan `best` dan `sum` tanpa `pref` dan `suff`, hingga tiada informasi tentang bagian yang menyentuh batas sambungan antara L dan R.</p>
</details>
<details>
<summary><h3>C. Largest Rectangle in Histogram via Divide and Conquer (Min-Index Split)</h3></summary>
<p><strong>Catatan:</strong> Memecah histogram di indeks batang terpendek H[m] dan mengambil maksimum antara luas penuh H[m]·(hi - lo + 1) dan hasil rekursif kiri serta kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memecahkan Largest Rectangle in Histogram dengan D&amp;C serta mempercepat pencarian minimumnya memakai Segment Tree atau RMQ jadi O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Observasi kunci: persegi panjang terbesar pasti punya tinggi sama dengan salah satu batang terpendek pada rentangnya.</li><li>Pembelahan di indeks minimum m: area melewati m ialah H[m] · (hi - lo + 1).</li><li>Kompleksitas: Θ(n²) jika mencari min linear pada data terurut, turun ke Θ(n log n) dengan RMQ Segment Tree.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk larik tinggi batang H[0..n-1], persegi panjang terbesar di interval [lo, hi] ialah nilai maksimum dari tiga pilihan: luas berdasar batang terpendek H[m] sepanjang interval penuh, solusi di [lo, m-1], atau solusi di [m+1, hi].</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika lo &gt; hi kembalikan 0; jika lo == hi kembalikan H[lo]. 2) Temukan indeks m = argmin_{lo ≤ i ≤ hi} H[i] memakai RMQ O(log n) (atau O(1) dengan Sparse Table). 3) Kembalikan max(H[m] · (hi - lo + 1), solve(lo, m - 1), solve(m + 1, hi)).</p>
<h4>Contoh &amp; latihan</h4><p>Pada H = [2, 1, 5, 6, 2, 3] (n = 6): Batang terpendek global ialah H[1] = 1 → luas penuh 1·6 = 6. Kiri [0..0] ([2]) memberi 2. Kanan [2..5] ([5, 6, 2, 3]) punya minimum H[4] = 2 → luas 2·4 = 8; sub-kiri [2..3] ([5, 6]) punya min H[2] = 5 → luas 5·2 = 10; sub-kanan [5..5] ([3]) → 3. Maksimum global = 10. Latihan: Tunjukkan barisan H yang memaksa D&amp;C tanpa RMQ berjalan dalam waktu Θ(n²).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pendekatan D&amp;C Θ(n log n).</p>
<h4>Keterkaitan</h4><p>Mengubah belah tengah 13.B menjadi belah di indeks terpendek, mirip dekomposisi ekspresi 13.D. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §5.1; Laaksonen, Competitive Programmer's Handbook (2018) Bab 8 &amp; Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mencari indeks minimum H[m] dengan pemindaian linear di setiap panggilan rekursif pada masukan menaik [1, 2, ..., n], yang memicu T(n) = T(n-1) + O(n) = Θ(n²).</p>
</details>
<details>
<summary><h3>D. Different Ways to Add Parentheses dan Dekomposisi Operator Ekspresi</h3></summary>
<p><strong>Catatan:</strong> Memecah string ekspresi aritmetika pada setiap posisi operator (+, -, *) untuk memberi semua kemungkinan nilai tanda kurung lewat kombinasi Cartesian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan enumerasi hasil pengelompokan tanda kurung jadi D&amp;C atas titik belah operator.</p>
<h4>Poin bahasan</h4><ul><li>Setiap operator di posisi k jadi operator akar terakhir yang dievaluasi.</li><li>Rekursi memberi himpunan nilai kiri L dan kanan R, lalu menggabungkan semua pasangan (l op r).</li><li>Jumlah total cara pengelompokan mengikuti bilangan Catalan C_m = (2m)! / ((m+1)! m!).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan ekspresi aritmetika dengan m operator biner, membelah ekspresi di setiap operator memberi semua pohon sintaks ekspresi (expression trees) yang valid tanpa membuang duplikasi hasil.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika ekspresi hanya berisi angka, kembalikan [int(expr)]. 2) Untuk tiap indeks i dengan expr[i] ∈ {'+', '-', '*'}: hitung L = diffWays(expr[0..i-1]) dan R = diffWays(expr[i+1..end]). 3) Untuk setiap l ∈ L dan r ∈ R, tambahkan hasil (l op r) ke daftar jawaban.</p>
<h4>Contoh &amp; latihan</h4><p>Ekspresi "2*3-4*5" (3 operator): Belah di '*' pertama → L=[2], R=eval("3-4*5")={-17, -5} → {2·(-17), 2·(-5)} = {-34, -10}. Belah di '-' → L={6}, R={20} → {-14}. Belah di '*' terakhir → L=eval("2*3-4")={2, -2}, R=[5] → {10, -10}. Gabungan semua 5 cara (C₃ = 5): [-34, -14, -10, -10, 10]. Latihan: Tambahkan memoization (peta substring → daftar nilai) dan hitung jumlah submasalah unik untuk m = 10 operator.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip dekomposisi operator D&amp;C.</p>
<h4>Keterkaitan</h4><p>Mengadaptasi belah-operator 13.C untuk tanda kurung (terkait DP Buku 08), berlanjut ke string 13.E. Sumber: Erickson, Algorithms (2019) Bab 1 &amp; Bab 3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.2 (Matrix-Chain sebagai pembanding DP).</p>
<h4>Kesalahan umum</h4><p>Pakai set untuk menyimpan hasil antara di tiap level rekursi (yang menghilangkan jumlah kemunculan nilai sama dari dua cara pengelompokan berbeda).</p>
</details>
<details>
<summary><h3>E. Longest Substring with At Least K Repeating Characters</h3></summary>
<p><strong>Catatan:</strong> Pakai karakter yang frekuensi kemunculannya kurang dari K jadi pemisah wajib (split points) dalam strategi D&amp;C pada string.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan mengapa karakter berfrekuensi &lt; K tidak mungkin muncul di substring valid mana pun dan menyelesaikan masalah dalam O(26·n) = O(n).</p>
<h4>Poin bahasan</h4><ul><li>Hitung frekuensi semua huruf (maksimal 26 karakter alfabet) di interval [lo, hi].</li><li>Karakter dengan frekuensi ∈ [1, K-1] membelah string jadi segmen-segmen kandidat.</li><li>Kedalaman rekursi terbatas maksimal 26 tingkat sebab setiap tingkat menghilangkan ≥ 1 huruf unik!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan string s dan bilangan bulat k, masalah ini mencari panjang substring terpanjang di mana setiap huruf yang muncul di substring itu punya frekuensi minimal k.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika hi - lo &lt; k, kembalikan 0. 2) Hitung peta frekuensi `cnt` pada s[lo..hi]. 3) Cari indeks `mid` pertama dengan `0 &lt; cnt[s[mid]] &lt; k`. Jika tidak ada, semua s[lo..hi] valid → kembalikan hi - lo. 4) Jika ada, lewati semua blok karakter tak valid berurutan, lalu kembalikan max(solve(lo, mid), solve(next_valid, hi)).</p>
<h4>Contoh &amp; latihan</h4><p>Pada s = "ababbc", k = 2: frekuensi {'a':2, 'b':3, 'c':1}. Huruf 'c' hanya muncul 1 &lt; 2 kali, hingga pasti memutus string di indeks 5. Rekursi ke kiri "ababb" (frekuensi {'a':2, 'b':3}, semua ≥ 2) langsung valid sepanjang 5! Rekursi kanan kosong (0). Maksimum = 5. Pada alfabet 26 huruf, rekursi paling dalam 26 tingkat hingga total kerja ≤ 26n = O(n). Latihan: Telusuri algoritma pada s = "aaabbcc" dengan k = 3.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan ukuran alfabet Σ konstan (misal 26 huruf kecil ASCII).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dengan pemisahan pembatas pola 13.D pada string, mengantar polinomial di Bab 14. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) §5.1; Laaksonen, Competitive Programmer's Handbook (2018) Bab 26.</p>
<h4>Kesalahan umum</h4><p>Memanggil fungsi D&amp;C hanya pada belahan pertama lalu lupa melanjutkan pencarian ke sisa segmen setelah rentang karakter berfrekuensi &lt; k jika pakai loop `for` terpisah.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Polinomial, Konvolusi, dan Evaluasi-Interpolasi</h2></summary>
<p><strong>Catatan:</strong> Membangun jembatan aljabar menuju FFT: membandingkan representasi koefisien vs point-value polinomial, interpolasi Lagrange, konvolusi diskret, dan pencocokan string dengan wildcard.</p>
<details>
<summary><h3>A. Representasi Koefisien vs Representasi Point-Value Polinomial</h3></summary>
<p><strong>Catatan:</strong> Membandingkan biaya operasi penjumlahan, evaluasi, dan perkalian polinomial antara bentuk vektor koefisien dan himpunan pasangan titik-nilai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memetakan biaya operasi polinomial pada kedua representasi dan menjelaskan strategi konversi cepat di antara keduanya.</p>
<h4>Poin bahasan</h4><ul><li>Representasi koefisien: A(x) = Σ_{j=0}^{n-1} a_j x^j (penjumlahan O(n), perkalian Θ(n²)).</li><li>Representasi point-value: {(x₀, y₀), ..., (x_{n-1}, y_{n-1})} dengan titik x_k berbeda.</li><li>Perkalian point-wise pada point-value hanya berbiaya Θ(n) jika tersedia ≥ 2n - 1 titik!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Polinomial berderajat &lt; n bisa dinyatakan unik baik oleh vektor n koefisiennya (a₀, ..., a_{n-1}) maupun oleh n pasangan titik-nilai {(x_k, A(x_k))}_{k=0}^{n-1} untuk n nilai x_k yang berlainan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Evaluasi tunggal via skema Horner: A(x₀) = a₀ + x₀(a₁ + x₀(a₂ + ...)) dalam Θ(n). 2) Perkalian dua polinomial berderajat &lt; n memberi polinomial berderajat &lt; 2n - 1, hingga butuh minimal 2n titik pada representasi point-value: C(x_k) = A(x_k)·B(x_k) dalam Θ(n).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan A(x) = 1 + 2x dan B(x) = 3 + 4x (n = 2, hasil derajat 2 butuh ≥ 3 titik, ambil x ∈ {0, 1, 2}): A → {(0, 1), (1, 3), (2, 5)} dan B → {(0, 3), (1, 7), (2, 11)}. Perkalian point-wise C → {(0, 3), (1, 21), (2, 55)}. Cocok dengan C(x) = (1+2x)(3+4x) = 3 + 10x + 8x²: C(2) = 3 + 20 + 32 = 55! Latihan: Mengapa memakai hanya 2 titik {0, 1} gagal merepresentasikan hasil perkalian dua polinomial linear?</p>
<h4>Batas Cakupan</h4><p>Fokus pada polinomial satu peubah atas lapangan riil/kompleks atau medan hingga.</p>
<h4>Keterkaitan</h4><p>Membuka jalur FFT lewat dualitas koefisien dan point-value yang dijamin interpolasi di 14.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.1; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §2.6.</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi A(x) dan B(x) hanya pada n titik (bukan 2n titik) sebelum mengalikan point-wise, hingga derajat hasil perkalian 2n - 2 tak bisa diinterpolasi kembali unik.</p>
</details>
<details>
<summary><h3>B. Teorema Unik Interpolasi Lagrange dan Biaya O(n²)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan ketunggalan polinomial interpolasi berderajat &lt; n lewat n titik berbeda serta menurunkan rumus polinomial basis Lagrange berbiaya Θ(n²).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun polinomial interpolasi Lagrange dari n titik dan menjelaskan mengapa interpolasi titik sembarang belum cukup cepat untuk perkalian polinomial.</p>
<h4>Poin bahasan</h4><ul><li>Teorema Ketunggalan: matriks Vandermonde V(x₀, ..., x_{n-1}) selalu tak-singular jika x_i berbeda.</li><li>Rumus Lagrange: A(x) = Σ_{k=0}^{n-1} y_k · Π_{j≠k} (x - x_j) / (x_k - x_j).</li><li>Biaya evaluasi titik sembarang Θ(n²) dan interpolasi Lagrange Θ(n²).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Interpolasi ialah proses memulihkan vektor koefisien (a₀, ..., a_{n-1}) dari n pasangan titik-nilai {(x_k, y_k)}. Teorema Dasar Aljabar menjamin tepat satu polinomial berderajat ≤ n - 1 yang lewat n titik berbeda itu.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Basis polinomial Lagrange ke-k: L_k(x) = Π_{j≠k} (x - x_j)/(x_k - x_j) bernilai 1 di x_k dan 0 di semua x_j (j ≠ k). 2) A(x) = Σ_{k=0}^{n-1} y_k L_k(x). 3) Menghitung semua koefisien dari rumus ini butuh Θ(n²) operasi.</p>
<h4>Contoh &amp; latihan</h4><p>Dari hasil C → {(0, 3), (1, 21), (2, 55)} pada subbab 14.A: L₀(x) = (x-1)(x-2)/((0-1)(0-2)) = (x²-3x+2)/2; L₁(x) = x(x-2)/((1-0)(1-2)) = -(x²-2x); L₂(x) = x(x-1)/2 = (x²-x)/2. Maka C(x) = 3·L₀ + 21·L₁ + 55·L₂ = (3/2 - 21 + 55/2)x² + (-9/2 + 42 - 55/2)x + 3 = 8x² + 10x + 3. Latihan: Hitung determinan matriks Vandermonde 3×3 untuk titik {0, 1, 2} guna membuktikan keterbalikan sistem persamaan linearnya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada metode interpolasi eksak pada titik umum.</p>
<h4>Keterkaitan</h4><p>Membuktikan keunikan interpolasi 14.A berbiaya O(n²), yang perkaliannya menjadi konvolusi di 14.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.1; Burden &amp; Faires, Numerical Analysis Ed. 10 (2015) §3.1.</p>
<h4>Kesalahan umum</h4><p>Pakai titik evaluasi sembarang (seperti x = 0, 1, 2, ..., n-1) dalam skema perkalian polinomial dengan harapan mendapat O(n log n), padahal konversi koefisien ↔ point-value pada titik umum tetap Θ(n²).</p>
</details>
<details>
<summary><h3>C. Konvolusi Diskret untuk Perkalian Polinomial dan Sinyal</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kesetaraan antara perkalian koefisien dua polinomial dengan operasi konvolusi diskret (a * b)[k] pada pemrosesan sinyal dan probabilitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memformalkan perkalian polinomial jadi konvolusi linear dan menggunakannya menghitung distribusi jumlah dua peubah acak.</p>
<h4>Poin bahasan</h4><ul><li>Definisi konvolusi diskret: c_k = Σ_{j=0}^k a_j · b_{k-j}.</li><li>Visualisasi pergeseran dan perkalian silang (flip-and-slide) dua barisan.</li><li>Aplikasi pada penjumlahan dua peubah acak diskret independen Z = X + Y.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konvolusi diskret dari dua vektor a = (a₀, ..., a_{n-1}) dan b = (b₀, ..., b_{m-1}) ialah vektor c berukuran n + m - 1 dengan komponen c_k = Σ_{i+j=k} a_i b_j.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bentuk fungsi pembangkit (generating function) A(x) = Σ a_i x^i dan B(x) = Σ b_j x^j. 2) Koefisien x^k pada hasil kali C(x) = A(x)·B(x) tepat sama dengan c_k = (a * b)[k]. 3) Secara naif butuh Θ(nm) operasi, namun lewat transformasi cepat (Bab 16) turun jadi Θ((n+m) log(n+m)).</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung distribusi jumlah mata dua dadu seimbang: setiap dadu direpresentasikan oleh polinomial P(x) = (1/6)(x¹ + x² + x³ + x⁴ + x⁵ + x⁶). Konvolusi P(x)·P(x) memberi koefisien x⁷ (jumlah 7) sebesar (6/36) = 1/6, dan koefisien x² atau x¹² sebesar 1/36. Untuk k dadu, cukup hitung (P(x))^k via Binary Exponentiation + FFT! Latihan: Hitung vektor konvolusi dari a = [1, 2, 3] dan b = [4, 5] langsung dan cocokkan dengan perkalian (1 + 2x + 3x²)(4 + 5x).</p>
<h4>Batas Cakupan</h4><p>Fokus pada konvolusi linear 1D terbatas.</p>
<h4>Keterkaitan</h4><p>Menyamakan perkalian polinomial 14.B dengan konvolusi diskret, dipakai untuk wildcard string 14.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.1; Kleinberg &amp; Tardos, Algorithm Design (2005) §5.6.</p>
<h4>Kesalahan umum</h4><p>Lupa membalikkan salah satu vektor saat mengubah korelasi silang (cross-correlation: Σ a_{i+k} b_i) jadi konvolusi (Σ a_j b_{k-j}).</p>
</details>
<details>
<summary><h3>D. Masalah Pencocokan Pola String dengan Wildcard via Konvolusi</h3></summary>
<p><strong>Catatan:</strong> Mengubah masalah pencocokan pola string yang memuat karakter wildcard '?' jadi penjumlahan kuadrat jarak yang dihitung cepat lewat konvolusi polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memodelkan Wildcard String Matching ke bentuk konvolusi Θ(n log n) tanpa terpengaruh jumlah wildcard.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa algoritma KMP klasik gagal ketika pola memuat karakter '?' yang cocok dengan huruf apa saja.</li><li>Pemetaan karakter ke bilangan bulat positif (a→1, ..., z→26) dan wildcard '?' → 0.</li><li>Fungsi skor kecocokan di posisi s: S(s) = Σ_{j=0}^{m-1} P[j]·(T[s+j] - P[j])² == 0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan teks T berpanjang n dan pola P berpanjang m (di mana P dan/atau T bisa memuat wildcard '?' yang cocok dengan karakter apa pun), posisi s cocok jika Σ_{j=0}^{m-1} P'[j]·T'[s+j]·(T'[s+j] - P'[j])² = 0 (dengan '?' dipetakan ke 0).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ekspansi suku: P'[j](T'[s+j] - P'[j])² = P'[j]·T'[s+j]² - 2·P'[j]²·T'[s+j] + P'[j]³. 2) Jika T juga boleh memuat wildcard, kalikan dengan T'[s+j]: T'[s+j]·P'[j]·(T'[s+j] - P'[j])² = T'³P' - 2T'²P'² + T'P'³. 3) Balikkan vektor P' jadi P_rev hingga tiap suku penjumlahan jadi konvolusi diskret, diselesaikan dengan 3 kali FFT.</p>
<h4>Contoh &amp; latihan</h4><p>Teks T = "abac" (T' = [1, 2, 1, 3]) dan pola P = "a?c" (P' = [1, 0, 3], P_rev = [3, 0, 1]). Uji posisi s = 0 ("aba"): S(0) = 1·(1-1)² + 0·(2-0)² + 3·(1-3)² = 0 + 0 + 12 = 12 ≠ 0 (tidak cocok). Uji posisi s = 1 ("bac"): S(1) = 1·(2-1)² + 0 + 3·(3-3)² = 1 ≠ 0. Jika T = "axc" (T'=[1,24,3]), S(0) = 1·(0) + 0·(24²) + 3·(0) = 0 (cocok!). Latihan: Ekspansi rumus konvolusi 3 suku untuk T = "a?b" dan P = "?c" dan verifikasi bahwa S(s) = 0 tepat di indeks cocok.</p>
<h4>Batas Cakupan</h4><p>Fokus pada wildcard karakter tunggal '?'.</p>
<h4>Keterkaitan</h4><p>Menerapkan konvolusi 14.C pada string, memperlihatkan batas O(n²) yang memotivasi 14.E. Sumber: Fischer &amp; Paterson, SIAM-AMS Proceedings 7 (1974) (String-Matching and Other Products); Erickson, Algorithms (2019) / catatan kuliah FFT.</p>
<h4>Kesalahan umum</h4><p>Memakai korelasi sederhana Σ (T[s+j] - P[j]) tanpa menguadratkan selisihnya, yang memicu kesalahan +2 dan -2 saling meniadakan hingga memberi kecocokan palsu!</p>
</details>
<details>
<summary><h3>E. Keterbatasan Perkalian Polinomial Naif dan Kebutuhan Transformasi Cepat</h3></summary>
<p><strong>Catatan:</strong> Merangkum bottleneck O(n²) pada pemilihan titik riil sembarang dan memotivasi pemilihan titik evaluasi khusus (akar kesatuan kompleks) yang membelah masalah simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan syarat aljabar yang dibutuhkan titik evaluasi (x₀, ..., x_{n-1}) agar proses evaluasi dan interpolasi turun dari Θ(n²) ke Θ(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Pemecahan polinomial A(x) = A_even(x²) + x·A_odd(x²).</li><li>Jika titik evaluasi berpasangan (±x₀, ±x₁, ...), jumlah titik unik menyusut setengah (x_k²) di tingkat rekursi berikut!</li><li>Mengapa bilangan riil gagal melanjutkan pembelahan ±x ke tingkat ke-2 (x² selalu positif), hingga butuh bilangan kompleks.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk membelah evaluasi polinomial berderajat n di n titik rekursif jadi dua submasalah berukuran n/2, himpunan titik X = {x₀, ..., x_{n-1}} harus memenuhi sifat simetri kuadrat: himpunan {x² : x ∈ X} hanya punya n/2 elemen unik.</p>
<h4>Rumus &amp; prosedur</h4><p>1) A(x) = A_even(x²) + x·A_odd(x²) dan A(-x) = A_even(x²) - x·A_odd(x²). 2) Pada tingkat 1, pasang titik ±x_k cukup mengevaluasi A_even dan A_odd di x_k². 3) Agar bisa terus membelah log₂ n kali hingga n = 1, akar-akar kuadrat berulang dari 1 harus ada — yaitu akar-akar kompleks ke-n dari kesatuan (nth roots of unity).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan dipilih n = 4 titik riil simetris {+2, -2, +1, -1}: pada tingkat 1, himpunan kuadratnya menyusut jadi {4, 1} (hanya 2 titik!). Namun pada tingkat 2, himpunan kuadrat dari {4, 1} tidak berpasangan ± lagi (keduanya positif), hingga pembelahan terhenti. Sebaliknya, memilih {1, -1, i, -i}: kuadratnya ialah {1, -1} (masih berpasangan ±1!), dan kuadrat berikut ialah {1}! Latihan: Tentukan himpunan 8 bilangan kompleks yang tetap tertutup dan simetris berpasangan hingga 3 tingkat pengkuadratan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada motivasi desain titik evaluasi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dengan analisis hambatan 14.D, mengantar titik akar kesatuan kompleks di Bab 15. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.2; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §2.6.</p>
<h4>Kesalahan umum</h4><p>Mencoba membangun FFT hanya dengan himpunan bilangan riil, yang aljabar mustahil mencapai kedalaman pembelahan log₂ n sebab persamaan x² = -1 tidak punya akar riil.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Akar Kesatuan Kompleks dan Discrete Fourier Transform (DFT)</h2></summary>
<p><strong>Catatan:</strong> Memformalkan akar kesatuan kompleks ke-n, matriks Vandermonde DFT dan inversnya, Teorema Konvolusi di domain frekuensi, serta isu presisi floating-point.</p>
<details>
<summary><h3>A. Akar Kesatuan Ke-n (ω_n = e^(2πi/n)) dan Halving Lemma</h3></summary>
<p><strong>Catatan:</strong> Mengurai sifat aljabar akar kesatuan kompleks termasuk Cancellation Lemma dan Halving Lemma yang jadi fondasi matematis algoritma FFT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan Halving Lemma dan Cancellation Lemma untuk akar kesatuan ke-n (n genap).</p>
<h4>Poin bahasan</h4><ul><li>Definisi utama: ω_n = e^(2πi/n) = cos(2π/n) + i·sin(2π/n) dan ke-n akarnya ω_n^0, ..., ω_n^(n-1).</li><li>Cancellation Lemma: ω_{dn}^{dk} = ω_n^k untuk bilangan bulat d &gt; 0.</li><li>Halving Lemma: kuadrat dari n akar kesatuan ke-n memberi tepat n/2 akar kesatuan ke-(n/2).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Akar kesatuan kompleks ke-n (nth root of unity) ialah bilangan kompleks ω yang memenuhi ωⁿ = 1. Akar primitif utama ke-n ialah ω_n = e^(2πi/n), dan semua n akarnya berada tepat pada lingkaran satuan kompleks dengan jarak sudut seragam 2π/n.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cancellation Lemma: ω_{dn}^{dk} = (e^(2πi/(dn)))^{dk} = e^(2πik/n) = ω_n^k. 2) Halving Lemma (untuk n genap): (ω_n^k)² = ω_{n/2}^k dan (ω_n^{k + n/2})² = ω_n^{2k + n} = ω_n^{2k}·1 = ω_{n/2}^k, serta ω_n^{k + n/2} = -ω_n^k.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 4, ω₄ = e^(2πi/4) = i, hingga akarnya: ω₄⁰ = 1, ω₄¹ = i, ω₄² = -1, ω₄³ = -i. Kuadrat dari keempat akar itu: 1² = 1, i² = -1, (-1)² = 1, (-i)² = -1 → tepat 2 akar kesatuan ke-2 yakni {1, -1} = {ω₂⁰, ω₂¹}, tiap muncul tepat dua kali! Untuk n = 8, ω₈ = (1 + i)/√2 memenuhi ω₈⁴ = -1. Latihan: Buktikan bahwa untuk n = 8, kuadrat dari semua 8 akar kesatuan ke-8 memberi tepat 4 akar kesatuan ke-4.</p>
<h4>Batas Cakupan</h4><p>Fokus pada akar kesatuan kompleks atas lapangan ℂ.</p>
<h4>Keterkaitan</h4><p>Menjawab kebutuhan titik evaluasi Bab 14 via akar kesatuan dan Halving Lemma menuju matriks 15.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.2; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008) §2.6.</p>
<h4>Kesalahan umum</h4><p>Salah menyederhanakan ω_n^{n/2} jadi 1 (padahal ω_n^{n/2} = e^(πi) = -1), yang merusak tanda negatif pada langkah butterfly FFT.</p>
</details>
<details>
<summary><h3>B. Definisi Matriks Vandermonde untuk DFT dan Inverse DFT</h3></summary>
<p><strong>Catatan:</strong> Memformalkan Discrete Fourier Transform (DFT) jadi perkalian vektor koefisien dengan matriks Vandermonde V_n berentri (ω_n)^{kj}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menuliskan transformasi DFT maju dan balik dalam bentuk matriks Vandermonde serta membuktikan ortogonalitas baris-kolomnya.</p>
<h4>Poin bahasan</h4><ul><li>Definisi DFT: y_k = A(ω_n^k) = Σ_{j=0}^{n-1} a_j · ω_n^{kj} untuk k = 0, ..., n - 1.</li><li>Matriks DFT V_n berdimensi n×n dengan entri V_n[k, j] = ω_n^{kj}.</li><li>Matriks Invers DFT: V_n⁻¹ punya entri (1/n)·ω_n^{-kj}.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Discrete Fourier Transform (DFT) dari vektor koefisien a = (a₀, ..., a_{n-1})ᵀ ialah vektor nilai y = DFT_n(a) = V_n · a yang merepresentasikan evaluasi polinomial A(x) pada ke-n akar kesatuan kompleks.</p>
<h4>Rumus &amp; prosedur</h4><p>1) DFT Maju: y_k = Σ_{j=0}^{n-1} a_j · ω_n^{kj}. 2) Inverse DFT (IDFT): a_j = (1/n) · Σ_{k=0}^{n-1} y_k · ω_n^{-kj}. 3) Sifat uniter berskala: (1/√n)·V_n ialah matriks uniter (V_n · V_n* = n·I_n).</p>
<h4>Contoh &amp; latihan</h4><p>Hitung DFT_4 dari vektor a = [1, 2, 0, 0] (polinomial 1 + 2x) dengan ω₄ = i: y₀ = 1 + 2(1) = 3; y₁ = 1 + 2(i) = 1 + 2i; y₂ = 1 + 2(-1) = -1; y₃ = 1 + 2(-i) = 1 - 2i. Jadi DFT_4([1, 2, 0, 0]) = [3, 1 + 2i, -1, 1 - 2i]. Cek IDFT untuk a₁: (1/4)·(3·1 + (1+2i)(-i) + (-1)(-1) + (1-2i)(i)) = (1/4)·(3 + 2 - i + 1 + i + 2) = 8/4 = 2 (eksak!). Latihan: Hitung DFT_4 dari vektor [0, 1, 0, -1] dengan perkalian matriks V₄.</p>
<h4>Batas Cakupan</h4><p>Pakai konvensi normalisasi 1/n penuh di Inverse DFT (konvensi CLRS).</p>
<h4>Keterkaitan</h4><p>Menyusun titik 15.A ke matriks Vandermonde untuk DFT dan inversnya, lalu Teorema Konvolusi 15.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.2; Strang, Introduction to Linear Algebra Ed. 5 (2016) §8.3.</p>
<h4>Kesalahan umum</h4><p>Lupa faktor pembagi 1/n atau salah arah tanda eksponen (memakai +kj bukan -kj) saat melakukan Inverse DFT.</p>
</details>
<details>
<summary><h3>C. Teorema Konvolusi (Convolution Theorem) di Domain Frekuensi</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa konvolusi siklis dua vektor di domain waktu/koefisien setara dengan perkalian elemen-per-elemen (Hadamard) di domain frekuensi DFT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu pakai Teorema Konvolusi untuk mengubah perkalian polinomial berderajat &lt; n jadi transformasi maju, perkalian titik, dan transformasi balik.</p>
<h4>Poin bahasan</h4><ul><li>Persamaan Teorema Konvolusi: DFT_{2n}(a * b) = DFT_{2n}(a) ⊙ DFT_{2n}(b).</li><li>Perbedaan konvolusi siklis panjang n vs konvolusi linear dengan zero-padding hingga 2n.</li><li>Alur 3 langkah: Evaluasi O(n log n) → Perkalian titik O(n) → Interpolasi O(n log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Teorema Konvolusi Diskret menyatakan bahwa untuk sembarang dua vektor a, b ∈ ℂⁿ yang dipad-nol jadi panjang 2n (atau kelipatan 2 terdekat ≥ n_a + n_b - 1), konvolusi linear a * b memenuhi a * b = DFT_{2n}⁻¹(DFT_{2n}(a) ⊙ DFT_{2n}(b)).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan N = 2^⌈log₂(deg(A) + deg(B) + 1)⌉. 2) Pad vektor a dan b dengan angka 0 hingga panjang N. 3) Hitung Y_a = FFT(a, N) dan Y_b = FFT(b, N). 4) Hitung Y_c[k] = Y_a[k] · Y_b[k] untuk semua k = 0..N-1. 5) Hitung c = IFFT(Y_c, N).</p>
<h4>Contoh &amp; latihan</h4><p>Mengalikan A(x) = 1 + 2x dan B(x) = 3 + 4x memakai N = 4: a = [1, 2, 0, 0] → Y_a = [3, 1+2i, -1, 1-2i]; b = [3, 4, 0, 0] → Y_b = [7, 3+4i, -1, 3-4i]. Perkalian titik Y_c: Y_c[0]=21, Y_c[1]=(1+2i)(3+4i) = -5+10i, Y_c[2]=(-1)(-1)=1, Y_c[3]=-5-10i. IFFT([21, -5+10i, 1, -5-10i]) memberi [3, 10, 8, 0], yakni 3 + 10x + 8x²! Latihan: Tunjukkan apa yang terjadi (aliasing/wrap-around) jika A dan B di atas dikalikan memakai N = 2 tanpa zero-padding.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konvolusi siklis dan linear 1D.</p>
<h4>Keterkaitan</h4><p>Membuktikan konvolusi menjadi perkalian titik di domain DFT 15.B, berpasangan dengan invers 15.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.1–§30.2; Kleinberg &amp; Tardos, Algorithm Design (2005) §5.6.</p>
<h4>Kesalahan umum</h4><p>Melakukan FFT langsung pada ukuran N = max(len(a), len(b)) tanpa padding ke N ≥ len(a) + len(b) - 1, hingga koefisien berderajat ≥ N membungkus kembali (wrap-around aliasing) ke koefisien rendah.</p>
</details>
<details>
<summary><h3>D. Pembuktian Lemah Penjumlahan Geometri untuk Invers DFT</h3></summary>
<p><strong>Catatan:</strong> Membuktikan aljabar bahwa perkalian matriks V_n⁻¹ · V_n tepat sama dengan matriks identitas I_n pakai jumlah deret geometri akar kesatuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan sifat inversi DFT dalam beberapa baris aljabar pakai identitas penjumlahan akar kesatuan.</p>
<h4>Poin bahasan</h4><ul><li>Summation Lemma: untuk bilangan bulat k dan n ≥ 1, Σ_{j=0}^{n-1} (ω_n^k)^j bernilai n jika n | k, dan 0 jika n ∤ k.</li><li>Bukti kasus n ∤ k pakai rumus deret geometri (xⁿ - 1)/(x - 1).</li><li>Evaluasi entri (V_n⁻¹ · V_n)_{j, j'} = (1/n) · Σ_{k=0}^{n-1} ω_n^{k(j' - j)} = δ_{j, j'}.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Summation Lemma menyatakan bahwa jumlah pangkat ke-0 hingga ke-(n-1) dari suatu akar kesatuan ke-n yang bukan 1 selalu tepat sama dengan nol sebab akar-akar itu tersebar simetris mengelilingi titik asal bidang kompleks.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika k mod n == 0, maka ω_n^k = 1 hingga Σ_{j=0}^{n-1} 1 = n. 2) Jika k mod n ≠ 0, maka ω_n^k ≠ 1, dan Σ_{j=0}^{n-1} (ω_n^k)^j = ((ω_n^k)ⁿ - 1) / (ω_n^k - 1) = (1 - 1) / (ω_n^k - 1) = 0. 3) Pada perkalian V_n⁻¹ · V_n, selisih j' - j ∈ [-(n-1), n-1] habis dibagi n jika dan hanya jika j' == j.</p>
<h4>Contoh &amp; latihan</h4><p>Uji Summation Lemma pada n = 4, k = 1: 1 + i + (-1) + (-i) = 0. Uji pada n = 4, k = 2: 1 + (-1) + 1 + (-1) = 0. Uji pada n = 4, k = 3: 1 + (-i) + (-1) + i = 0. Uji pada n = 4, k = 4: 1 + 1 + 1 + 1 = 4. Oleh sebab itu hanya elemen diagonal (j' = j) dari V₄⁻¹·V₄ yang bernilai (1/4)·4 = 1, sementara semua elemen di luar diagonal bernilai 0. Latihan: Buktikan bahwa untuk setiap polinomial berkoefisien riil, hasil DFT-nya memenuhi simetri konjugat y_{n-k} = conj(y_k).</p>
<h4>Batas Cakupan</h4><p>Membatasi bukti pada DFT berukuran n berhingga.</p>
<h4>Keterkaitan</h4><p>Melengkapi 15.C dengan bukti invers DFT via deret geometri, sebelum cek galat pembulatan 15.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.2 (Teorema 30.7 &amp; Lemma 30.6); Oppenheim &amp; Schafer, Discrete-Time Signal Processing Ed. 3 (2009) Bab 8.</p>
<h4>Kesalahan umum</h4><p>Pakai rumus deret geometri (xⁿ - 1)/(x - 1) tanpa memisahkan kasus x = 1 (n | k), yang memicu pembagian 0/0.</p>
</details>
<details>
<summary><h3>E. Presisi Floating-Point Kompleks dan Kesalahan Pembulatan</h3></summary>
<p><strong>Catatan:</strong> Menganalisis galat pembulatan IEEE-754 double precision saat melakukan perkalian polinomial bilangan bulat besar via FFT kompleks serta teknik pembulatan aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperkirakan batas galat numerik FFT kompleks dan menentukan kapan harus beralih ke NTT atau pemecahan basis (split-radix/15-bit).</p>
<h4>Poin bahasan</h4><ul><li>Batas galat relatif FFT panjang N dengan presisi mesin u (≈ 2,2·10⁻¹⁶): O(u · log₂ N).</li><li>Mengapa koefisien hasil polinomial berkoefisien 10⁹ gagal jika langsung di-FFT dengan double 53-bit mantissa.</li><li>Solusi praktis: pembulatan `round(real(c_k))` dan pemecahan angka jadi blok 15-bit (split-FFT).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Karena sin(2π/N) dan cos(2π/N) bernilai irasional di luar kelipatan 90°, komputasi FFT di IEEE-754 double (53 bit mantissa, maksimal bilangan bulat eksak 2⁵³ ≈ 9·10¹⁵) menimbulkan galat pembulatan sebanding dengan M²·N·u.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika koefisien masukan ≤ M dan panjang N, nilai maksimum konvolusi bisa mencapai N·M². 2) Agar galat pembulatan &lt; 0,5 (aman dibulatkan ke bilangan bulat terdekat), disyaratkan N·M² · O(log N) · 2⁻⁵³ &lt; 0,5. 3) Untuk M = 10⁹ dan N = 10⁵, N·M² = 10²³ ≫ 2⁵³ (overflow mantissa!); atasi dengan memecah tiap koefisien 30-bit jadi A_low + 2¹⁵·A_high (M_baru = 32.768).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan dua polinomial berkoefisien maksimal M = 10⁵ dan N = 10⁵: hasil maksimum N·M² = 10¹⁵ &lt; 9·10¹⁵, hingga galat pembulatan berada di sekitar ~0,1 (masih bisa dibulatkan dengan `llround(z.real)`). Namun bila M = 10⁶ dan N = 10⁵, N·M² = 10¹⁷ &gt; 2⁵³, hingga bit-bit terendah koefisien hasil hilang! Dengan memecah M = 10⁶ ke basis 2¹⁰ (1024), hasil maksimum turun ke 10⁵·1024² ≈ 10¹¹ ≪ 2⁵³, memberi ketepatan bilangan bulat 100%. Latihan: Hitung ukuran blok B optimal jika N = 2²⁰ dan koefisien maksimum 10⁹ dengan modulo 10⁹ + 7.</p>
<h4>Batas Cakupan</h4><p>Fokus pada error numerik konvolusi bilangan bulat di IEEE-754 double.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dengan evaluasi galat floating-point 15.D, membuka FFT Cooley-Tukey di Bab 16. Sumber: Higham, Accuracy and Stability of Numerical Algorithms Ed. 2 (2002, SIAM) §24.1; Press dkk., Numerical Recipes Ed. 3 (2007, Cambridge) §12.2.</p>
<h4>Kesalahan umum</h4><p>Melakukan cast `int(z.real)` (truncation ke bawah) alih-alih `round(z.real)` pada hasil IFFT, hingga nilai eksak 5,0 yang terbaca 4,999999999999999 terpotong jadi 4!</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Fast Fourier Transform (FFT): Cooley-Tukey dan Implementasi Iteratif</h2></summary>
<p><strong>Catatan:</strong> Menurunkan algoritma FFT Cooley-Tukey rekursif dan iteratif in-place dengan permutasi bit-reversal serta menerapkannya pada perkalian bilangan bulat asimtotik cepat.</p>
<details>
<summary><h3>A. Dekomposisi Koefisien Genap-Ganjil (Decimation-in-Time) Cooley-Tukey</h3></summary>
<p><strong>Catatan:</strong> Memecah polinomial A(x) berderajat &lt; n (n = 2^k) jadi polinomial berindeks genap A^[0] dan berindeks ganjil A^[1] guna memotong evaluasi jadi separuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menuliskan dekomposisi rekursif Cooley-Tukey FFT dan membuktikan kompleksitas Θ(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan A(x) = A^[0](x²) + x · A^[1](x²).</li><li>Evaluasi serentak untuk y_k dan y_{k + n/2} dari nilai A^[0](ω_{n/2}^k) dan A^[1](ω_{n/2}^k).</li><li>Rekurensi T(n) = 2T(n/2) + Θ(n) = Θ(n log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma FFT Cooley-Tukey (1965, Decimation-in-Time) mempartisi vektor koefisien a berukuran n (pangkat 2) jadi subvektor elemen genap a_even dan ganjil a_odd, menghitung DFT_{n/2} keduanya rekursif, lalu menggabungkan dengan faktor twiddle ω_n^k.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika n == 1, kembalikan [a₀]. 2) Hitung y^[0] = FFT(a_even) dan y^[1] = FFT(a_odd). 3) Tetapkan ω_n = e^(2πi/n) dan ω = 1. 4) Untuk k = 0..(n/2 - 1): y[k] = y^[0][k] + ω · y^[1][k]; y[k + n/2] = y^[0][k] - ω · y^[1][k]; ω = ω · ω_n.</p>
<h4>Contoh &amp; latihan</h4><p>Hitung FFT_4 dari a = [1, 2, 3, 4]: a_even = [1, 3] → FFT_2([1, 3]) = [1+3, 1-3] = [4, -2]. a_odd = [2, 4] → FFT_2([2, 4]) = [2+4, 2-4] = [6, -2]. Gabungkan dengan ω₄ = i: k=0 (ω=1): y[0]=4+1·6=10, y[2]=4-1·6=-2. k=1 (ω=i): y[1]=-2+i(-2)=-2-2i, y[3]=-2-i(-2)=-2+2i. Hasil = [10, -2-2i, -2, -2+2i]. Verifikasi y[0] = 1+2+3+4 = 10, y[2] = 1-2+3-4 = -2 (eksak!). Latihan: Hitung FFT_4 dari a = [1, 0, -1, 0] memakai rekursi Cooley-Tukey.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Radix-2 Cooley-Tukey (n = 2^k).</p>
<h4>Keterkaitan</h4><p>Memakai Halving Lemma Bab 15 untuk membagi koefisien genap-ganjil FFT menuju butterfly di 16.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.3; Cooley &amp; Tukey, Mathematics of Computation 19 (1965).</p>
<h4>Kesalahan umum</h4><p>Memperbarui faktor twiddle dengan perkalian berulang `w *= w_n` tanpa reset tiap level atau pada N sangat besar hingga galat sudut terakumulasi (lebih akurat menghitung `cos(2πk/n) + i·sin(2πk/n)` atau tabel lookup per tahap).</p>
</details>
<details>
<summary><h3>B. Operasi Butterfly dan Pengurangan Kompleksitas ke Θ(n log n)</h3></summary>
<p><strong>Catatan:</strong> Memvisualisasikan diagram sinyal kupu-kupu (butterfly) yang hanya pakai satu perkalian kompleks dan dua penjumlahan/pengurangan untuk memperbarui sepasang elemen sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung jumlah tepat operasi butterfly pada tiap tahap FFT dan menjelaskan ketergantungan datanya.</p>
<h4>Poin bahasan</h4><ul><li>Diagram butterfly: masukan (u, t = ω·v) memberi keluaran (u + t, u - t).</li><li>Jumlah tahap = log₂ n; setiap tahap mengeksekusi n/2 operasi butterfly.</li><li>Total perkalian kompleks = (n/2)·log₂ n (misal untuk n = 1.024 hanya 5.120 kali vs 1.048.576 pada DFT matriks).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Operasi Butterfly ialah unit komputasi dasar FFT yang mengambil dua bilangan kompleks A[k] dan A[k + m/2], mengalikan yang kedua dengan faktor twiddle ω, lalu menimpa pasangan itu in-place dengan A[k] + ω·A[k+m/2] dan A[k] - ω·A[k+m/2].</p>
<h4>Rumus &amp; prosedur</h4><p>1) Misalkan u = A[k + j] dan t = ω · A[k + j + m/2]. 2) A[k + j] = u + t. 3) A[k + j + m/2] = u - t. 4) Pada ukuran n = 2^s, ada s tahap dengan tiap n/2 butterfly, hingga total tepat (n/2)·log₂ n perkalian kompleks dan n·log₂ n penjumlahan kompleks.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 8 (3 tahap): setiap tahap menjalankan 8/2 = 4 butterfly (total 12 butterfly = 12 perkalian kompleks dan 24 penjumlahan kompleks). Pada DFT matriks naif untuk n = 8, dibutuhkan 8² = 64 perkalian dan 56 penjumlahan. Untuk n = 2²⁰ = 1.048.576, DFT matriks butuh ~1,1·10¹² operasi sementara FFT hanya butuh ~10,5·10⁶ perkalian kompleks (percepatan lebih dari 100.000×!). Latihan: Gambar diagram aliran sinyal butterfly 3 tahap untuk n = 8 dan lacak jalur data dari a₅ ke y₃.</p>
<h4>Batas Cakupan</h4><p>Fokus pada butterfly Radix-2 Decimation-in-Time.</p>
<h4>Keterkaitan</h4><p>Mengurangi rekursi 16.A ke Θ(n log n) via butterfly, yang pengaksesannya diratakan bit-reversal 16.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.3; Oppenheim &amp; Schafer, Discrete-Time Signal Processing Ed. 3 (2009) §9.3.</p>
<h4>Kesalahan umum</h4><p>Menimpa A[k + j] dengan u + t sebelum membaca nilai A[k + j] lama menghitung u - t (lupa menyimpan nilai lama dalam variabel sementara `u` dan `t`).</p>
</details>
<details>
<summary><h3>C. Permutasi Bit-Reversal dan FFT Iteratif In-Place</h3></summary>
<p><strong>Catatan:</strong> Mengganti rekursi Cooley-Tukey (yang boros alokasi vektor baru di tiap panggilan) jadi tiga loop bersarang in-place memakai permutasi pembalikan bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung urutan daun pohon rekursi FFT lewat permutasi bit-reversal dalam Θ(n) dan menulis implementasi FFT iteratif in-place.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa urutan daun pada pohon rekursi genap-ganjil tepat sama dengan pembalikan bit indeks biner.</li><li>Penghitungan larik `rev[i]` dalam O(n): `rev[i] = (rev[i >> 1] >> 1) | ((i & 1) << (log_n - 1))`.</li><li>Tiga loop bersarang FFT iteratif: tahap panjang len = 2, 4, ..., n; blok k; offset j.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Permutasi Bit-Reversal memetakan setiap indeks i ∈ [0, 2^s - 1] dalam biner s-bit ke indeks rev(i) yang diperoleh dengan membalik urutan bit-nya. Menyusun ulang larik masukan menurut rev(i) memungkinkan semua tahap butterfly dijalankan in-place dari bawah ke atas.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Susun `rev[0] = 0`; untuk i = 1..n-1: `rev[i] = (rev[i >> 1] >> 1) | ((i & 1) << (s - 1))`. 2) Untuk tiap i &lt; rev[i], tukar A[i] ↔ A[rev[i]]. 3) Untuk s = 1..log₂ n (m = 2^s): untuk k = 0, m, 2m, ... &lt; n: ω = 1; untuk j = 0..(m/2 - 1): lakukan butterfly pada (k+j, k+j+m/2) dan perbarui ω = ω · ω_m.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 8 (3 bit): 0(000)→0(000), 1(001)→4(100), 2(010)→2(010), 3(011)→6(110), 4(100)→1(001), 5(101)→5(101), 6(110)→3(011), 7(111)→7(111). Urutan daun jadi [a₀, a₄, a₂, a₆, a₁, a₅, a₃, a₇]! Tahap 1 (m=2) menggabungkan pasangan (a₀,a₄), (a₂,a₆), (a₁,a₅), (a₃,a₇); Tahap 2 (m=4) menggabungkan blok ukuran 4; Tahap 3 (m=8) menggabungkan semua larik. Latihan: Tentukan permutasi bit-reversal untuk n = 16 dan buktikan rumus DP `rev[i]` berbiaya Θ(n).</p>
<h4>Batas Cakupan</h4><p>Fokus pada FFT iteratif single-thread in-place.</p>
<h4>Keterkaitan</h4><p>Mengubah butterfly 16.B menjadi loop in-place bit-reversal, sebelum membalik ke Inverse FFT 16.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.3 (Iterative-FFT); Press dkk., Numerical Recipes Ed. 3 (2007) §12.2.</p>
<h4>Kesalahan umum</h4><p>Menukar A[i] dan A[rev[i]] untuk semua i dari 0 hingga n - 1 tanpa syarat `if i &lt; rev[i]`, yang membatalkan pertukaran sebab tiap pasangan tertukar dua kali!</p>
</details>
<details>
<summary><h3>D. Inverse FFT dan Normalisasi 1/n untuk Rekonstruksi Polinomial</h3></summary>
<p><strong>Catatan:</strong> Pakai kembali fungsi FFT yang sama menghitung Inverse FFT cukup dengan membalik tanda sudut (atau mengambil konjugat kompleks) lalu membagi n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan FFT dan IFFT dalam satu fungsi terpadu berparameter `invert = True/False`.</p>
<h4>Poin bahasan</h4><ul><li>Kesamaan struktural IFFT dan FFT: cukup ganti sudut +2π/m jadi -2π/m.</li><li>Alternatif via konjugat kompleks: IFFT(y) = (1/n) · conj(FFT(conj(y))).</li><li>Pembagian 1/n di akhir setelah semua tahap butterfly selesai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Inverse FFT ialah algoritma Cooley-Tukey yang menjalankan butterfly dengan akar kesatuan konjugat ω_n⁻¹ = e^(-2πi/n) dan menskalakan setiap elemen hasil akhir dengan faktor 1/n.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada fungsi `fft(A, invert)`: atur sudut `ang = (2π / len) * (-1 if invert else 1)`. 2) Jalankan loop bit-reversal dan butterfly yang persis sama. 3) Jika `invert == True`, bagi setiap elemen A[i] dengan n.</p>
<h4>Contoh &amp; latihan</h4><p>Melanjutkan hasil FFT_4 pada Subbab 16.A: y = [10, -2-2i, -2, -2+2i]. Jalankan IFFT dengan sudut negatif (ω₄⁻¹ = -i): setelah bit-reversal [10, -2, -2-2i, -2+2i], tahap m=2 memberi [8, 12, -4, -4i]; tahap m=4 memberi [4, 8, 12, 16]. Bagi semua elemen dengan n = 4 memberi [1, 2, 3, 4], kembali tepat ke vektor awal! Latihan: Buktikan aljabar identitas conj(FFT(conj(y))) / n = IFFT(y).</p>
<h4>Batas Cakupan</h4><p>Fokus pada IFFT skala 1/n; penanganan hasil riil dengan trik pengemasan dua polinomial riil ke satu FFT kompleks (P + iQ) hanya disinggung jadi optimasi 2×.</p>
<h4>Keterkaitan</h4><p>Mengadaptasi FFT 16.C dengan akar konjugat dan 1/n, langsung dipakai untuk bilangan besar di 16.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.2–§30.3; Sedgewick &amp; Flajolet, An Introduction to the Analysis of Algorithms Ed. 2 (2013).</p>
<h4>Kesalahan umum</h4><p>Membagi elemen dengan 2 di setiap tahap butterfly (memang setara 1/n di akhir), namun lupa melakukannya pada kondisi n bukan kelipatan standar atau saat memakai fungsi gabungan.</p>
</details>
<details>
<summary><h3>E. Penerapan FFT untuk Perkalian Bilangan Bulat Besar</h3></summary>
<p><strong>Catatan:</strong> Menerapkan konvolusi FFT pada larik digit bilangan bulat n-bit dengan propagasi carry linear guna melampaui batas Karatsuba dan Toom-3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengalikan dua bilangan bulat raksasa pakai FFT dan menangani propagasi carry benar.</p>
<h4>Poin bahasan</h4><ul><li>Pemodelan bilangan basis B jadi polinomial A(B) = Σ a_j B^j.</li><li>Perkalian dua polinomial koefisien digit lewat FFT → perkalian titik → IFFT.</li><li>Sapuan carry linear dari digit terendah ke tertinggi: digit = c_k % B, carry = c_k // B.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perkalian bilangan bulat berbasis FFT memandang representasi basis-B dari bilangan bulat n-digit jadi polinomial berderajat &lt; n, menghitung konvolusi koefisien via FFT, lalu menormalkan carry dari indeks terendah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pecah bilangan X dan Y dalam basis B (misal B = 10⁴ atau 10³ agar koefisien maksimal B²·N aman di double) jadi vektor koefisien terbalik (LSB di indeks 0). 2) Hitung vektor konvolusi c = IFFT(FFT(a) ⊙ FFT(b)) dan bulatkan ke bilangan bulat terdekat. 3) Untuk k = 0..N-1: c[k] += carry; carry = c[k] // B; c[k] %= B.</p>
<h4>Contoh &amp; latihan</h4><p>Mengalikan X = 123 dan Y = 456 dengan basis B = 10: a = [3, 2, 1, 0, 0, 0, 0, 0], b = [6, 5, 4, 0, 0, 0, 0, 0] (N = 8). Konvolusi polinomial memberi c = [18, 27, 28, 13, 4, 0, 0, 0]. Normalisasi carry basis 10: k=0 (18 → 8, carry 1); k=1 (27+1=28 → 8, carry 2); k=2 (28+2=30 → 0, carry 3); k=3 (13+3=16 → 6, carry 1); k=4 (4+1=5, carry 0). Hasil terbalik = 56.088 (= 123 × 456)! Latihan: Hitung batas maksimum panjang digit N jika memakai basis B = 10⁴ pada IEEE-754 double (2⁵³).</p>
<h4>Batas Cakupan</h4><p>Fokus pada perkalian FFT di atas IEEE-754 (praktis O(n log n) hingga batas presisi) atau NTT; detail algoritma Schönhage-Strassen O(n log n log log n) dan Harvey-van der Hoeven O(n log n) teoritis tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dengan aplikasi FFT/IFFT 16.D pada bilangan besar, menuju aritmetika modular Bab 17. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30 soal 30-1; Schönhage &amp; Strassen, Computing 7 (1971).</p>
<h4>Kesalahan umum</h4><p>Memakai basis B terlalu besar (misal B = 10⁹) dengan FFT bilangan kompleks double, yang langsung menghancurkan presisi konvolusi akibat batas mantissa 53 bit.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Number Theoretic Transform (NTT) dan Aplikasi FFT Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Mengganti bilangan kompleks pada FFT dengan aritmetika modular di medan hingga ℤ_p (Number Theoretic Transform) untuk konvolusi eksak bebas galat, serta meninjau aplikasi di DSP dan Ring-LWE.</p>
<details>
<summary><h3>A. Aritmetika Modular dan Primitive Root of Unity di Medan Hingga ℤ_p</h3></summary>
<p><strong>Catatan:</strong> Memetakan konsep akar kesatuan kompleks e^(2πi/n) ke akar kesatuan modular g^((p-1)/n) mod p pada grup multiplikatif siklik ℤ_p*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan akar kesatuan ke-n pada aritmetika modulo prima p serta membuktikan bahwa Halving Lemma dan Summation Lemma tetap berlaku.</p>
<h4>Poin bahasan</h4><ul><li>Syarat eksistensi akar kesatuan ke-n di ℤ_p: n harus membagi habis (p - 1).</li><li>Konstruksi dari akar primitif g (primitive root modulo p): ω_n = g^((p - 1)/n) mod p.</li><li>Invers perkalian: ω_n⁻¹ = ω_n^(p - 2) mod p dan invers n ialah n^(p - 2) mod p.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada medan prima ℤ_p, elemen g ialah akar primitif jika orde g dalam grup multiplikatif ℤ_p* ialah p - 1. Jika n | (p - 1), maka ω_n = g^((p-1)/n) mod p memenuhi ω_nⁿ ≡ 1 (mod p) dan ω_n^k ≢ 1 untuk 0 &lt; k &lt; n.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Syarat perlu dan cukup: p = c·2^k + 1 (untuk FFT berukuran N = 2^s ≤ 2^k). 2) ω_N = g^((p - 1) / N) mod p. 3) Pada Inverse NTT, ganti ω_N dengan ω_N⁻¹ mod p dan kalikan hasil akhir dengan N⁻¹ = N^(p - 2) mod p.</p>
<h4>Contoh &amp; latihan</h4><p>Tinjau p = 17 = 1·2⁴ + 1 (akar primitif g = 3) dan ukuran N = 4 (4 | 16): ω₄ = 3^(16/4) mod 17 = 3⁴ mod 17 = 81 mod 17 = 13. Verifikasi pangkat 13 mod 17: 13¹ = 13, 13² = 169 ≡ 16 ≡ -1, 13³ ≡ -13 ≡ 4, 13⁴ ≡ 52 ≡ 1 (mod 17)! Jumlah semua akarnya: 1 + 13 + 16 + 4 = 34 ≡ 0 (mod 17), membuktikan Summation Lemma berlaku eksak! Latihan: Cari ω₈ mod 17 dan invers perkalian dari 8 modulo 17.</p>
<h4>Batas Cakupan</h4><p>Fokus pada medan prima ℤ_p di mana p berbentuk c·2^k + 1.</p>
<h4>Keterkaitan</h4><p>Mengatasi galat FFT Bab 16 dengan memindah akar ke medan ℤ_p, bergantung prima NTT di 17.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.4 &amp; §30; Pollard, Mathematics of Computation 25 (1971) (Fast Fourier Transform in a Finite Field).</p>
<h4>Kesalahan umum</h4><p>Memilih sembarang bilangan prima seperti p = 10⁹ + 7 untuk NTT langsung tanpa memperhatikan bahwa 10⁹ + 6 = 2 · 500.000.003 hanya habis dibagi 2¹ (tidak mendukung ukuran 2^s untuk s ≥ 2!).</p>
</details>
<details>
<summary><h3>B. NTT-Friendly Primes (998244353) dan Keunggulan Bebas Galat Floating-Point</h3></summary>
<p><strong>Catatan:</strong> Mengenal bilangan prima populer berorde-2 tinggi (seperti 998244353 = 119·2²³ + 1) dan membandingkan akurasi serta kecepatannya atas FFT kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu pakai 998244353 atau kombinasi CRT tiga-prima NTT untuk konvolusi bilangan bulat eksak hingga panjang jutaan.</p>
<h4>Poin bahasan</h4><ul><li>Anatomi 998244353 = 119 · 2²³ + 1 dengan akar primitif g = 3 (mendukung hingga N = 2²³ ≈ 8,38 juta).</li><li>Prima lain: 469762049 = 7·2²⁶ + 1 (g=3) dan 167772161 = 5·2²⁵ + 1 (g=3).</li><li>Keunggulan: nol galat pembulatan, operasi integer CPU murni, dan hasil langsung mod p.</li></ul>
<h4>Definisi &amp; notasi</h4><p>NTT-Friendly Prime ialah bilangan prima p = c·2^k + 1 dengan k cukup besar (umumnya k ≥ 20) yang memungkinkan FFT hingga ukuran N = 2^k sepenuhnya di aritmetika bilangan bulat 32/64-bit tanpa floating-point.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk p = 998244353 (&lt; 2³⁰): ω_N = 3^((p-1)/N) mod p; perkalian (a * b) % p aman di tipe int64 tanpa overflow (p² &lt; 10¹⁸ &lt; 2⁶³). 2) Jika diperlukan hasil konvolusi eksak di luar mod 998244353 (misal mod 10⁹+7), jalankan NTT dengan 3 prima NTT berbeda lalu gabungkan lewat Chinese Remainder Theorem (CRT).</p>
<h4>Contoh &amp; latihan</h4><p>Pada ukuran N = 8 dengan p = 998244353 (g = 3): ω₈ = 3^(998244352 / 8) mod 998244353 = 3^124780544 mod 998244353 = 372528824 (dengan ω₈⁴ ≡ 998244352 ≡ -1). Perkalian polinomial hingga 4 juta suku dengan koefisien ratusan juta memberi nilai modulo 998244353 yang 100% eksak tanpa satu pun kesalahan pembulatan! Latihan: Verifikasi faktorisasi 998244353 - 1 = 119 · 2²³ dan hitung nilai ω₄ = 3^(119·2²¹) mod 998244353.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prima 32-bit standar; implementasi optimasi Barrett/Montgomery reduction untuk mempercepat operasi `% p` dibahas jadi praktik sistem.</p>
<h4>Keterkaitan</h4><p>Memilih prima 998244353 agar akar 17.A eksak bebas galat, lalu konvolusi modulo p di 17.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 23; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.5 (CRT) &amp; §30.</p>
<h4>Kesalahan umum</h4><p>Menghitung `a * b % p` dengan tipe 32-bit `int` pada C++/Java saat p = 998244353, yang langsung mengalami overflow sebab hasil kali mencapai ~10¹⁸.</p>
</details>
<details>
<summary><h3>C. Implementasi Perkalian Polinomial Modulo p dengan NTT</h3></summary>
<p><strong>Catatan:</strong> Menyusun kode iteratif NTT yang identik strukturnya dengan FFT Cooley-Tukey dan menguji kebenarannya pada contoh numerik modulo prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan fungsi `ntt(a, invert)` in-place dan mengalikan dua polinomial modulo 998244353 dalam Θ(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Penggantian fungsi trigonometri `cos/sin` dengan `mod_pow(g, (p-1)/len, p)`.</li><li>Butterfly modular: `u = a[i+j]`, `v = a[i+j+len/2] * w % p`, `a[i+j] = (u+v)%p`, `a[i+j+len/2] = (u-v+p)%p`.</li><li>Aplikasi pada konvolusi binomial, penghitungan koefisien ekspansi, dan operasi deret pangkat formal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perkalian polinomial modulo p memakai NTT mengikuti pola evaluasi-perkalian-interpolasi yang identik dengan FFT kompleks, mengganti semua operasi aritmetika ℂ dengan operasi di ℤ_p.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada tiap tahap `len = 2, 4, ..., N`: hitung `wlen = pow_mod(g, (p-1)/len, p)`, dan jika `invert`, ambil `wlen = pow_mod(wlen, p-2, p)`. 2) Lakukan butterfly modular untuk tiap blok dan offset. 3) Jika `invert`, kalikan semua entri dengan `inv_n = pow_mod(N, p-2, p)`.</p>
<h4>Contoh &amp; latihan</h4><p>Mengalikan A(x) = 1 + 2x dan B(x) = 3 + 4x di ℤ₁₇ dengan N = 4, ω₄ = 13 (ω₄⁻¹ = 4, 4⁻¹ mod 17 = 13): NTT(a) = [3, 1+2·13, 1+2·16, 1+2·4] mod 17 = [3, 10, 16, 9]. NTT(b) = [7, 3+4·13, 3+4·16, 3+4·4] mod 17 = [7, 4, 16, 2]. Perkalian titik: [21, 40, 256, 18] mod 17 = [4, 6, 1, 1]. INTT mengembalikan [3, 10, 8, 0] mod 17 (yakni 3 + 10x + 8x²). Latihan: Hitung hasil kuadrat (1 + x + x²)² mod 17 memakai N = 8 pada ℤ₁₇.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perkalian polinomial biasa; invers polinomial dan eksponensial polinomial via Newton's method + NTT hanya disinggung jadi aplikasi lanjutan.</p>
<h4>Keterkaitan</h4><p>Mengubah konvolusi FFT Bab 16 memakai prima 17.B, lalu dibandingkan dengan aplikasi DSP di 17.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 23 &amp; Bab 29; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.3.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan `+ p` sebelum `% p` pada pengurangan `(u - v + p) % p` di bahasa seperti C++/Java yang mengembalikan sisa bagi negatif untuk angka negatif.</p>
</details>
<details>
<summary><h3>D. Aplikasi FFT pada Pemrosesan Sinyal Digital (Filter Frekuensi dan Korelasi Silang)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan FFT untuk memetakan sinyal audio/waktu ke spektrum frekuensi, menerapkan filter low-pass/band-pass, dan menghitung korelasi silang cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu pakai FFT untuk memfilter derau frekuensi tinggi serta mendeteksi pergeseran waktu (time delay) antar dua sinyal.</p>
<h4>Poin bahasan</h4><ul><li>Transformasi sinyal waktu diskret x[n] jadi spektrum frekuensi X[k] beserta resolusi frekuensi k·f_s / N.</li><li>Penerapan filter ideal atau jendela (windowing) langsung di domain frekuensi lalu IFFT.</li><li>Penghitungan Cross-Correlation R_xy[m] = Σ x[n]·y[n+m] dalam Θ(N log N) via conj(FFT(x)) ⊙ FFT(y).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam Pemrosesan Sinyal Digital (DSP), FFT mengubah sinyal diskret dari domain waktu ke domain frekuensi hingga operasi penyaringan (konvolusi dengan respons impuls filter) dan korelasi silang berubah jadi perkalian titik berbiaya Θ(N log N).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bin frekuensi ke-k (0 ≤ k ≤ N/2) berkorespondensi dengan frekuensi f_k = k · (f_s / N) Hz, dengan f_s frekuensi sampling. 2) Untuk filter low-pass batas f_c: nolkan komponen X[k] dan konjugatnya X[N-k] untuk f_k &gt; f_c (atau kalikan dengan respons filter H[k]). 3) Cross-Correlation: balikkan satu sinyal atau gunakan R_xy = IFFT(conj(FFT(x)) ⊙ FFT(y)).</p>
<h4>Contoh &amp; latihan</h4><p>Sinyal audio disampel pada f_s = 8.000 Hz selama 1 detik (N = 8.192 setelah zero-padding). Resolusi tiap bin frekuensi ialah 8.000 / 8.192 ≈ 0,977 Hz. Untuk membuang dengungan listrik 60 Hz dan derau di atas 1.000 Hz, semua bin dengan k &gt; 1.024 (dan simetri N - k) dinolkan sebelum IFFT. Untuk sinyal panjang 1 juta sampel dan kernel filter 10.000 ketukan, metode overlap-add FFT ribuan kali lebih cepat dari konvolusi langsung 10¹⁰ operasi! Latihan: Hitung bin frekuensi yang memuat komponen 440 Hz pada f_s = 44.100 Hz dan N = 4.096.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip algoritmik FFT untuk DSP.</p>
<h4>Keterkaitan</h4><p>Mengontraskan konvolusi eksak 17.C dengan aplikasi DSP sinyal kontinu, sebelum Ring-LWE di 17.E. Sumber: Oppenheim &amp; Schafer, Discrete-Time Signal Proc. Ed. 3 (2009) §8.7 &amp; §9.1; Press dkk., Numerical Recipes Ed. 3 (2007) §13.1.</p>
<h4>Kesalahan umum</h4><p>Menolkan hanya bin k &gt; k_cutoff pada separuh awal [0..N/2] tanpa menolkan bin frekuensi negatif yang bersesuaian [N - k_cutoff..N-1], yang merusak sifat riil sinyal keluaran IFFT.</p>
</details>
<details>
<summary><h3>E. Kriptografi Berbasis Kisi (Ring-LWE) dan Peran NTT</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana standar kriptografi pasca-kuantum (seperti ML-KEM / Kyber dan ML-DSA / Dilithium) mengandalkan NTT untuk perkalian polinomial di gelanggang R_q = ℤ_q[x]/(xⁿ + 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memahami alasan pemakaian gelanggang negacyclic xⁿ + 1 dan cara NTT mempercepat perkalian polinomial pada kriptografi pasca-kuantum.</p>
<h4>Poin bahasan</h4><ul><li>Perkalian polinomial dalam Ring-LWE atas gelanggang modulo xⁿ + 1 (negacyclic convolution).</li><li>Prima standar ML-KEM (Kyber): q = 3329 = 13·2⁸ + 1, n = 256 (punya akar ke-256? Tidak, akar primitif ke-256 = akar ke-512 tiada penuh, hingga dipakai incomplete NTT 7-lapis!).</li><li>Keunggulan NTT: waktu konstan (tahan side-channel timing attack) dan sangat cepat di perangkat tersemat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada kriptografi berbasis kisi (Lattice-Based Cryptography), operasi terberat ialah mengalikan dua polinomial berderajat &lt; n di gelanggang R_q = ℤ_q[x]/(xⁿ + 1). Negacyclic NTT memakai akar ke-2n (ψ dengan ψ² = ω_n) untuk melakukan perkalian langsung modulo xⁿ + 1 tanpa zero-padding 2n.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kalikan koefisien a_j dengan ψ^j (pre-twisting) hingga perkalian di ℤ_q[x]/(xⁿ + 1) tereduksi jadi konvolusi siklis biasa di ℤ_q[x]/(xⁿ - 1). 2) Pada ML-KEM (q = 3329, n = 256): sebab 256 | (3329 - 1) namun 512 ∤ 3328, NTT dihentikan pada polinomial kuadratik linear (7 tingkat butterfly, menyisakan 128 polinomial derajat 1).</p>
<h4>Contoh &amp; latihan</h4><p>Pada standar NIST FIPS 203 (ML-KEM / Kyber), n = 256 dan q = 3329 (3328 = 2⁸ · 13). Perkalian sekolah dua polinomial derajat 255 butuh 256² = 65.536 perkalian modular. Dengan NTT 7-lapis, transformasi hanya memakan 7 × 128 = 896 butterfly (~900 perkalian), ditambah 128 perkalian derajat-1 (640 perkalian), memangkas biaya komputasi hingga ~25× lebih cepat dan berjalan dalam waktu konstan! Latihan: Verifikasi bahwa 17 ialah akar primitif ke-256 modulo 3329 (17²⁵⁶ ≡ 1 mod 3329 dan 17¹²⁸ ≡ -1 mod 3329).</p>
<h4>Batas Cakupan</h4><p>Fokus pada peran algoritmik NTT di Ring-LWE.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dengan peran NTT 17.C pada kriptografi Ring-LWE, membuka D&C paralel di Bab 18. Sumber: NIST FIPS 203 (ML-KEM Standard, 2024); Lyubashevsky, Peikert, &amp; Regev, EUROCRYPT (2010) &amp; JACM 60(6) (2013).</p>
<h4>Kesalahan umum</h4><p>Pakai konvolusi siklis biasa (modulo xⁿ - 1) alih-alih negacyclic (modulo xⁿ + 1) dalam implementasi Ring-LWE, yang memicu dekripsi kunci publik gagal total.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Divide and Conquer Paralel, Offline, dan Masalah Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Mempelajari paralelisme Fork-Join pada Divide and Conquer (Parallel Merge Sort), teknik CDQ Divide and Conquer untuk query 3D offline, Divide and Conquer Optimization, serta sintesis pemilihan paradigma.</p>
<details>
<summary><h3>A. Model Fork-Join (Spawn/Sync), Work, Span, dan Hukum Brent</h3></summary>
<p><strong>Catatan:</strong> Menganalisis algoritma D&amp;C paralel pakai metrik Work T₁ (kerja total sekuensial) dan Span T_∞ (lintasan kritis terpanjang) dengan batas penjadwalan Brent.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung Work, Span, dan Parallelism (T₁ / T_∞) untuk algoritma Divide and Conquer paralel.</p>
<h4>Poin bahasan</h4><ul><li>Kata kunci model Fork-Join: `spawn` (jalankan cabang paralel) dan `sync` (tunggu semua cabang selesai).</li><li>Definisi Work T₁ (waktu di 1 prosesor) dan Span T_∞ (waktu di prosesor tak terbatas).</li><li>Hukum Brent: T_P ≥ max(T_∞, T₁ / P) dan T_P ≤ T₁ / P + T_∞.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam model multithreaded Fork-Join, Work (T₁) ialah jumlah semua operasi pada DAG komputasi, sementara Span (T_∞) ialah panjang jalur terpanjang dari awal hingga akhir DAG. Rasio T₁ / T_∞ disebut tingkat paralelisme (parallelism).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada dua cabang paralel berukuran n/2: T₁(n) = 2·T₁(n/2) + Work_combine(n); T_∞(n) = T_∞(n/2) + Span_combine(n) (pakai `max` alih-alih `2×` pada cabang!). 2) Hukum Brent menjamin penjadwal rakus pada P prosesor selesai dalam T_P ≤ T₁/P + T_∞.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Merge Sort paralel dengan fungsi Merge sekuensial: T₁(n) = 2T₁(n/2) + Θ(n) = Θ(n log n). Namun sebab Merge sekuensial punya Span Θ(n), maka T_∞(n) = T_∞(n/2) + Θ(n) = Θ(n)! Paralelismenya hanya T₁ / T_∞ = Θ(log n): meskipun diberi 1.000 CPU, Merge Sort ini maksimal hanya bisa dipercepat ~log₂ n kali sebab bottleneck tahap Merge terakhir! Latihan: Hitung Work dan Span untuk penjumlahan elemen larik berukuran n memakai pohon biner paralel.</p>
<h4>Batas Cakupan</h4><p>Fokus pada model DAG Fork-Join abstrak (Cilk/OpenMP/TBB).</p>
<h4>Keterkaitan</h4><p>Memformalkan model paralel Fork-Join (Work/Span) sebagai kerangka analisis P-MergeSort di 18.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §26.1 (Multithreaded Algorithms); Blelloch, ACM Computing Surveys (1996).</p>
<h4>Kesalahan umum</h4><p>Memparalelkan panggilan rekursif Merge Sort namun tetap menjalankan prosedur `Merge` sekuensial, lalu mengira program akan mendapat speedup P× di P core CPU.</p>
</details>
<details>
<summary><h3>B. Parallel Merge Sort dan Parallel Merge (P-Merge) dengan Span O(log² n)</h3></summary>
<p><strong>Catatan:</strong> Memparalelkan tahap Combine (Merge) sendiri pakai Binary Search titik tengah hingga Span total Parallel Merge Sort turun dari Θ(n) ke Θ(log³ n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merancang algoritma P-Merge berbasis D&amp;C dengan Span O(log² n) dan menerapkannya ke Parallel Merge Sort.</p>
<h4>Poin bahasan</h4><ul><li>Ide P-Merge(A, B): pilih elemen tengah x = A[mid₁] dari larik terpanjang A.</li><li>Cari posisi sisip x di larik kedua B memakai Binary Search (mid₂ = lower_bound(B, x)).</li><li>Tulis x ke output[mid₁ + mid₂], lalu `spawn` P-Merge(A_kiri, B_kiri) dan P-Merge(A_kanan, B_kanan) paralel!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parallel Merge (P-Merge) menggabungkan dua larik terurut berukuran total n dengan membelah larik lebih panjang di tengah, membelah larik kedua lewat Binary Search O(log n), dan menggabungkan kedua pasang bagian lebih kecil paralel.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan |A| ≥ |B| (tukar jika perlu); jika |A| == 0 kembali. 2) mid₁ = |A| // 2, x = A[mid₁], mid₂ = lower_bound(B, x). 3) Tulis C[mid₁ + mid₂] = x. 4) Jalankan paralel P-Merge(A[0..mid₁-1], B[0..mid₂-1]) dan P-Merge(A[mid₁+1..], B[mid₂..]). 5) Span P-Merge: T_∞^merge(n) ≤ T_∞^merge(3n/4) + O(log n) = Θ(log² n); Work tetap Θ(n). 6) Span P-MergeSort: T_∞(n) = T_∞(n/2) + Θ(log² n) = Θ(log³ n)!</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 1.048.576 (log₂ n = 20): dengan Merge sekuensial, paralelisme maksimal ialah ~20. Dengan P-Merge, Work tetap Θ(n log n) namun Span turun jadi ~log³(n) = 8.000, memberi paralelisme Θ(n / log² n) ≈ 2.600! Pada 64 atau 128 core CPU, percepatan mendekati linear jadi mungkin sebab setiap tingkat Merge terpecah bebas. Latihan: Buktikan bahwa ukuran submasalah terbesar pada P-Merge tidak pernah melebihi 3n/4 hingga Span-nya tepat Θ(log² n).</p>
<h4>Batas Cakupan</h4><p>Fokus pada P-Merge klasik di memori bersama.</p>
<h4>Keterkaitan</h4><p>Menerapkan Work/Span 18.A pada Parallel Merge Sort ber-span O(log² n), menuju offline CDQ di 18.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §26.3 (Multithreaded Merge Sort); JaJa, Introduction to Parallel Algorithms (1992) §3.4.</p>
<h4>Kesalahan umum</h4><p>Membagi kedua larik A dan B di titik tengah tiap (mid₁ = |A|/2, mid₂ = |B|/2) tanpa Binary Search, padahal elemen di A_kiri bisa lebih besar dari B_kanan hingga hasil gabungan terpecah tidak benar.</p>
</details>
<details>
<summary><h3>C. CDQ Divide and Conquer untuk Query 3-Dimensi Offline</h3></summary>
<p><strong>Catatan:</strong> Memecah masalah dominasi parsial 3-dimensi (x_i ≤ x_j, y_i ≤ y_j, z_i ≤ z_j) memakai pengurutan x, D&amp;C atas waktu/indeks (CDQ), pengurutan y, dan Fenwick Tree di sumbu z.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerapkan teknik CDQ Divide and Conquer (Chen Danqi) menyelesaikan masalah 3D partial order dan query offline dalam O(n log² n).</p>
<h4>Poin bahasan</h4><ul><li>Urutkan semua titik menurut koordinat pertama x global.</li><li>Pada CDQ(lo, hi): selesaikan [lo, mid] dan [mid+1, hi], lalu hitung pengaruh titik kiri (x lebih kecil) ke titik kanan (x lebih besar).</li><li>Saat fase Combine: urutkan kiri dan kanan menurut y, sapu dengan Two-Pointer sambil memakai Fenwick Tree atas koordinat z.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CDQ Divide and Conquer (dinamai dari Chen Danqi, 2008) ialah teknik D&amp;C offline yang mengeliminasi satu dimensi (atau waktu pembaruan) dengan hanya memperhitungkan kontribusi paruh kiri [lo, mid] atas paruh kanan [mid+1, hi] pada fase Combine.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Urutkan tupel menurut (x, y, z) dan gabungkan tupel identik dengan bobot frekuensi. 2) Pada CDQ(lo, hi): panggil CDQ(lo, mid) dan CDQ(mid+1, hi). 3) Kedua paruh kini terurut menurut y (atau diurutkan ulang). 4) Pakai pointer i pada kiri dan j pada kanan: selama y_L[i] ≤ y_R[j], tambahkan bobot L[i] ke Fenwick Tree di z_L[i]; lalu tambahkan query_prefix(z_R[j]) ke jawaban R[j]. 5) Bersihkan perubahan Fenwick Tree dari L tanpa memset penuh!</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan 4 titik (x, y, z): A=(1, 2, 3), B=(2, 1, 4), C=(2, 3, 4), D=(3, 4, 5). Setelah urut x: [A, B | C, D]. Pada Combine: L=[A(1,2,3), B(2,1,4)] terurut y → [B(2,1,4), A(1,2,3)]; R=[C(2,3,4), D(3,4,5)]. Sapu y: untuk C(y=3), B(y=1≤3) masukkan z=4 (+1) dan A(y=2≤3) masukkan z=3 (+1); query Fenwick(z≤4) = 2 (A dan B mendominasi C!). Untuk D(y=4): query Fenwick(z≤5) = 2 (ditambah C dari rekursi R sendiri = 3). Total biaya O(n log² n) dan ruang hanya O(n)! Latihan: Tunjukkan cara mengonversi masalah Dynamic Point Update + Range Sum 2D jadi masalah 3D (waktu, x, y) yang diselesaikan CDQ.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk masalah offline (semua query diketahui di muka) atau operasi yang bisa didekomposisi independen atas urutan pembaruan.</p>
<h4>Keterkaitan</h4><p>Memakai gagasan sort parsial 18.B dan Bab 4 untuk query 3D CDQ, berlanjut ke optimasi DP di 18.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 9 &amp; Bab 29; Chen Danqi, IOI China National Team Essay (2008).</p>
<h4>Kesalahan umum</h4><p>Memakai `memset` semua Fenwick Tree berukuran M pada setiap pemanggilan CDQ(lo, hi), yang menaikkan kompleksitas jadi O(n · M), padahal cukup membatalkan penambahan elemen L[i] satu per satu.</p>
</details>
<details>
<summary><h3>D. Divide and Conquer Optimization pada DP (Monotonicity of Split Point — Batas vs Buku 08)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat monotonisitas titik belah optimal opt(i, j) ≤ opt(i, j+1) untuk memangkas transisi DP dari O(n²) jadi O(n log n) lewat prosedur rekursif D&amp;C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengimplementasikan optimasi Divide and Conquer pada transisi DP 1D-1D dengan syarat pertidaksamaan segiempat (quadrangle inequality).</p>
<h4>Poin bahasan</h4><ul><li>Bentuk transisi target: dp[i][j] = min_{k &lt; j} (dp[i-1][k] + C(k+1, j)).</li><li>Syarat sah: opt(i, j) bersifat monotonik atas j (opt(i, j) ≤ opt(i, j+1)).</li><li>Fungsi rekursif `compute(l, r, optL, optR)`: hitung mid = (l+r)//2, cari optM di [optL, min(mid-1, optR)], lalu rekursi ke kiri dan kanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Divide and Conquer Optimization ialah teknik pemrograman di mana tabel DP baris ke-i dihitung bukan berurutan j = 1..n, tapi dengan memecah rentang indeks j pakai titik tengah mid serta mempersempit batas pencarian k jadi [optL, optR].</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada fungsi `solve(l, r, optL, optR)`: jika l &gt; r kembali; mid = (l + r) // 2. 2) Evaluasi semua k ∈ [optL, min(mid - 1, optR)] untuk menemukan nilai minimum `dp_cur[mid]` beserta indeks terbaik `optM`. 3) Panggil `solve(l, mid - 1, optL, optM)` dan `solve(mid + 1, r, optM, optR)`. Biaya per lapisan i turun dari O(n²) ke O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada partisi larik berukuran n = 8 jadi 1 lapisan DP dengan optL = 0, optR = 7: saat memproses mid = 4, dicoba k ∈ [0, 3] (4 kandidat). Misalkan ditemukan optM = 2. Maka paruh kiri [0, 3] hanya perlu mencari k di [0, 2] (3 kandidat), dan paruh kanan [5, 7] hanya perlu mencari k di [2, 7] (6 kandidat). Jumlah pencarian k per tingkat pohon rekursi berjumlah maksimal n + (optR - optL) = O(n), hingga total 3 tingkat = O(n log n)! Latihan: Periksa apakah biaya kuadrat jumlah C(a, b) = (Σ_{t=a}^b A[t])² memenuhi quadrangle inequality.</p>
<h4>Batas Cakupan</h4><p>Fokus murni pada mekanisme algoritma pemecahan rentang `solve(l, r, optL, optR)` jadi aplikasi D&amp;C; teori perancangan formulasi DP berlapis dan bukti lengkap quadrangle inequality dibahas di Buku 08.</p>
<h4>Keterkaitan</h4><p>Menunjukkan batas D&C dengan DP (Buku 08) pada titik-pisah monoton, sebelum sintesis di 18.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 29; Yao, SIAM Journal on Algebraic Discrete Methods 3(4) (1982) (Quadrangle Inequality).</p>
<h4>Kesalahan umum</h4><p>Menerapkan D&amp;C Optimization pada fungsi biaya C(a, b) yang tidak memenuhi monotonisitas titik belah, hingga jawaban optimal pada mid+1 justru berada di sebelah kiri optM.</p>
</details>
<details>
<summary><h3>E. Sintesis Pemilihan Strategi: Kapan Divide and Conquer Unggul atas Brute Force dan DP</h3></summary>
<p><strong>Catatan:</strong> Menyusun peta keputusan terpadu untuk memilih Divide and Conquer, membedakannya dari Brute Force, Greedy, maupun Dynamic Programming pada masalah dunia nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaudit suatu masalah baru dan memutuskan apakah struktur masalah cocok diselesaikan dengan Divide and Conquer beserta batas efisiensinya.</p>
<h4>Poin bahasan</h4><ul><li>Tiga sinyal kuat kecocokan D&amp;C: submasalah saling lepas, bisa digabung cepat (O(n) atau O(log n)), dan ukuran menyusut proporsional.</li><li>Tabel pemetaan 18 teknik inti Buku 07 (Binary Search, Merge Sort, Quicksort, BFPRT, Karatsuba, Strassen, Closest Pair, FFT/NTT).</li><li>Sinyal peringatan beralih: submasalah berulang (→ DP Buku 08) atau pilihan lokal tanpa penggabungan (→ Greedy Buku 09).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan paradigma algoritmik menuntut analisis struktur submasalah: D&amp;C unggul ketika masalah terpecah jadi bagian independen berukuran proporsional dengan biaya penggabungan jauh di bawah biaya kombinasi semua pasangan brute force.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek apakah masukan terurut/unimodal → Binary/Ternary Search O(log n). 2) Cek apakah perlu pengurutan/inversi/geometri 2D → Merge Sort / Closest Pair / Merge Hull O(n log n). 3) Cek apakah melibatkan perkalian berderajat tinggi atau konvolusi → Karatsuba / Strassen / FFT / NTT. 4) Cek apakah submasalah beririsan berulang → beralih ke DP (Buku 08).</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan keputusan pada 3 kasus berbeda untuk n = 100.000: (a) Mengalikan dua polinomial derajat 100.000 → konvolusi saling bebas → FFT O(n log n) (~3·10⁶ op vs 10¹⁰ brute force). (b) Mencari pasangan titik terdekat di peta 2D → dekomposisi strip vertikal → Closest Pair O(n log n) (~2·10⁶ op vs 5·10⁹ brute force). (c) Mencari jarak edit dua string panjang 10.000 → submasalah (i, j) tumpang tindih masif → tolak D&amp;C murni dan gunakan DP (Buku 08). Latihan: Klasifikasikan 5 masalah berikut ke paradigma paling tepat (D&amp;C, DP, atau Greedy): (1) Strassen, (2) Knapsack 0/1, (3) Closest Pair 2D, (4) Huffman Coding, (5) Penghitungan Inversi.</p>
<h4>Batas Cakupan</h4><p>Menutup bahasan Divide and Conquer; perancangan lengkap Dynamic Programming, Greedy, Backtracking, dan Graf dilanjutkan berturut-turut pada Buku 08, 09, 10, dan 11.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 07 dengan sintesis keunggulan D&C Bab 1–18 atas Brute Force, DP (Buku 08), dan Greedy (Buku 09). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §4 &amp; §30; Kleinberg &amp; Tardos, Algorithm Design (2005) §5–§6.</p>
<h4>Kesalahan umum</h4><p>Memaksakan D&amp;C pada masalah optimasi dengan ketergantungan tumpang tindih hanya demi menghindari tabel DP, atau sebaliknya memakai tabel DP pada masalah geometri/konvolusi yang sebenarnya murni D&amp;C.</p>
</details>
</details>
