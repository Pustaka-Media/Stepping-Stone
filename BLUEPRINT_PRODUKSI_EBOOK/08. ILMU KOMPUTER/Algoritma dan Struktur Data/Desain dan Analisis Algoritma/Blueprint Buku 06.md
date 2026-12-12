<h1>Kompleksitas: Big-O, Omega, dan Theta</h1>
<h2>Daftar Bab Buku 06</h2>
<p><strong>Batas Cakupan:</strong> Kompleksitas algoritma (model RAM, Big-O, Omega, Theta, little-o, little-omega; waktu vs ruang; kasus terbaik, terburuk, rata-rata; rekurensi dan Teorema Master; analisis teramortisasi; struktur data, pengurutan, string, bitwise) serta aplikasi (optimasi kode, hierarki memori, wawancara teknis). TIDAK membahas teori komputabilitas, mesin Turing, maupun P vs NP (Buku 12–16), serta TIDAK membahas perancangan penuh Divide and Conquer (Buku 07), DP (Buku 08), Greedy (Buku 09), Backtracking (Buku 10), atau Graf (Buku 11).</p>
<details>
<summary><h2>Bab 1: Motivasi Analisis Algoritma dan Model Mesin RAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan landasan mengapa kinerja algoritma diukur menggunakan model matematis independen-perangkat-keras (mesin RAM) dan pertumbuhan ukuran masukan n, bukan sekadar waktu jam dinding.</p>
<details>
<summary><h3>A. Keterbatasan Pengukuran Waktu Eksekusi Nyata dan Kebutuhan Model Matematis</h3></summary>
<p><strong>Catatan:</strong> Mengulas pengukuran waktu jam dinding (wall-clock time) dengan penghitungan operasi primitif yang bebas dari pengaruh CPU, kompiler, dan beban sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan tiga faktor perangkat keras dan perangkat lunak yang mendistorsi waktu eksekusi nyata serta merumuskan alasan penggunaan fungsi ukuran masukan T(n).</p>
<h4>Poin bahasan</h4><ul><li>Pengaruh frekuensi prosesor, ukuran cache, dan arsitektur set instruksi terhadap waktu detik.</li><li>Dampak tingkat optimasi kompiler (-O0 vs -O3) dan garbage collector pada bahasa terkelola.</li><li>Konsep invariansi mesin dan skala masukan n sebagai variabel bebas utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Waktu jam dinding t(n) ialah durasi fisik (detik atau milidetik) dari mulai hingga selesainya eksekusi program. Fungsi biaya teoretis T(n) ialah jumlah langkah operasi primitif yang dieksekusi untuk masukan berukuran n ∈ ℕ⁺.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi ukuran masukan n (misal panjang larik atau jumlah digit biner). 2. Hitung frekuensi eksekusi setiap baris kode c_i · f_i(n). 3. Jumlahkan total biaya T(n) = ∑ c_i · f_i(n) tanpa bergantung pada konstanta detik perangkat keras.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah loop penjumlahan 10⁶ bilangan bulat berjalan dalam 1,2 ms pada prosesor 4 GHz dan 4,8 ms pada prosesor 1 GHz, namun keduanya mengeksekusi tepat 1.000.001 perbandingan dan 1.000.000 penjumlahan. Latihan: Ukur rasio waktu dua program dengan T₁(n) = 500n mikrodetik dan T₂(n) = 2n² mikrodetik pada n = 100 dan n = 1.000, lalu tentukan titik balik perpotongannya.</p>
<h4>Batas Cakupan</h4><p>Membatasi pembahasan pada alasan metodologis pemisahan analisis algoritmik dari tolok ukur perangkat keras; teknik profiling memori dan cache dibahas pada Bab 17.</p>
<h4>Keterkaitan</h4><p>Menjadi pijakan awal seluruh buku sebelum memasuki model RAM pada Subbab 1.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §2.2; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.4.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan algoritma A selalu lebih cepat dari B hanya karena uji coba pada n = 50 memberi waktu milidetik yang lebih kecil.</p>
</details>
<details>
<summary><h3>B. Model Komputasi Random Access Machine (RAM)</h3></summary>
<p><strong>Catatan:</strong> Merinci asumsi-asumsi dasar mesin RAM berutas tunggal agar penghitungan langkah algoritma dapat dilakukan secara deterministik dan seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendaftar operasi primitif berbiaya O(1) dalam model RAM serta menghitung total langkah eksekusi suatu potongan kode sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Asumsi eksekusi sekuensial satu instruksi per satuan waktu tanpa paralelisme.</li><li>Daftar operasi berbiaya satuan: aritmetika dasar (+, -, ×, /), perbandingan, penetapan nilai, dan akses indeks memori.</li><li>Asumsi ukuran kata mesin (word size) w ≥ log₂ n agar indeks memori terbaca dalam 1 langkah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model Random Access Machine (RAM) ialah komputer abstrak berprosesor tunggal dengan memori tak terbatas yang diakses secara acak dalam 1 satuan waktu per kata memori.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pecah algoritma menjadi baris instruksi atomik. 2. Berikan bobot biaya 1 pada operasi aritmetika, logika, percabangan, dan akses larik. 3. Kalikan biaya tiap baris dengan banyaknya eksekusi untuk masukan n guna memperoleh T(n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada fungsi pencarian nilai maksimum dalam larik A[1..n]: inisialisasi maks = A[1] dan i = 2 (3 langkah), pengecekan kondisi loop i ≤ n (n langkah), serta pada kasus terburuk isi loop menjalankan perbandingan A[i] &gt; maks (2 langkah), pembaruan maks = A[i] (2 langkah), dan inkremen i++ (1 langkah) masing-masing n - 1 kali, sehingga T_worst(n) = 3 + n + 5(n - 1) = 6n - 2 langkah. Latihan: Hitung jumlah tepat operasi primitif model RAM untuk menghitung rata-rata aritmetika n bilangan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada model RAM konvensional berutas tunggal; model Word RAM lanjutan untuk operasi bitwise dibahas di Bab 16 dan model I/O eksternal di Bab 17.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 1.A dengan menetapkan satuan hitung T(n) yang akan digunakan pada Bab 2 untuk mendefinisikan Big-O. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap panggilan fungsi pustaka seperti pengurutan larik atau pemotongan string berukuran n sebagai operasi tunggal berbiaya 1 di model RAM.</p>
</details>
<details>
<summary><h3>C. Ukuran Masukan n dalam Berbagai Domain Masalah</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara memilih parameter ukuran masukan n yang tepat untuk struktur data larik, matriks, graf, maupun bilangan bulat biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan parameter ukuran masukan n (atau pasangan parameter m, n) secara tepat pada algoritma bilangan, larik, matriks, dan string.</p>
<h4>Poin bahasan</h4><ul><li>Ukuran masukan berupa jumlah elemen n pada larik dan daftar berantai.</li><li>Ukuran masukan dua dimensi n × m pada matriks dan perbandingan dua string.</li><li>Perbedaan krusial antara nilai numerik N dan panjang bit masukannya b = ⌊log₂ N⌋ + 1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran masukan n menyatakan jumlah item data atau jumlah bit yang diperlukan untuk mengodekan masukan. Untuk bilangan bulat positif N, panjang representasi binernya ialah b = ⌊log₂ N⌋ + 1 bit.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jika masukan berupa koleksi elemen terpisah, tetapkan n = |koleksi|. 2. Jika masukan berupa dua himpunan terpisah, gunakan dua variabel n dan m. 3. Untuk algoritma teori bilangan atas N, nyatakan biaya dalam b = log₂ N guna menguji keabsahan polinomial atas ukuran bit.</p>
<h4>Contoh &amp; latihan</h4><p>Algoritma uji keprimaan pembagian berulang sampai √N memakan √N langkah; atas nilai N tampak sublinear, tetapi atas panjang bit b = log₂ N biayanya ialah 2^(b/2), yaitu eksponensial (untuk N = 2⁶⁴, √N = 2³² ≈ 4,29 × 10⁹ langkah). Latihan: Tentukan parameter ukuran masukan yang tepat untuk perkalian matriks A berukuran p × q dengan B berukuran q × r.</p>
<h4>Batas Cakupan</h4><p>Tak membahas pengodean pita mesin Turing maupun reduksi polinomial NP; topik tersebut menjadi cakupan Buku 12–16.</p>
<h4>Keterkaitan</h4><p>Menyambung model RAM di Subbab 1.B ke analisis laju pertumbuhan di Subbab 1.D serta menjadi syarat untuk analisis multi-variabel di Bab 8. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.1; Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008), §0.3.</p>
<h4>Kesalahan umum</h4><p>Menyebut algoritma pembagian berulang √N sebagai algoritma berwaktu polinomial tanpa menyadari bahwa ukuran masukan sebenarnya ialah jumlah bit b = log₂ N.</p>
</details>
<details>
<summary><h3>D. Laju Pertumbuhan Eksponensial vs Polinomial: Studi Kasus Fibonacci</h3></summary>
<p><strong>Catatan:</strong> Mengkontraskan pertumbuhan eksponensial pohon panggilan rekursif naif dengan pertumbuhan linear iteratif pada perhitungan suku Fibonacci ke-n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan jumlah panggilan rekursif F(n) naif yang tumbuh secara eksponensial φⁿ atas versi iteratif berbiaya linear n.</p>
<h4>Poin bahasan</h4><ul><li>Relasi rekurensi bilangan Fibonacci F(n) = F(n-1) + F(n-2) dan rasio emas φ ≈ 1,618.</li><li>Pertumbuhan jumlah operasi rekursif naif yang melebihi 2^(n/2) dan mendekati Θ(φⁿ).</li><li>Reduksi drastis menjadi n-1 penjumlahan dengan menyimpan dua nilai terakhir secara iteratif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pertumbuhan polinomial memiliki bentuk n^c untuk konstanta c &gt; 0, sedangkan pertumbuhan eksponensial berbentuk aⁿ dengan basis a &gt; 1. Rasio emas φ = (1 + √5)/2 ≈ 1,618034.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Rekursif naif: T(n) = T(n-1) + T(n-2) + 1 ≥ 2·T(n-2), sehingga T(n) ≥ 2^(n/2). 2. Iteratif: simpan (a, b) ← (b, a+b) sebanyak n-1 kali dengan biaya total Θ(n) operasi aritmetika kata.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menghitung F(40) = 102.334.155, versi rekursif naif melakukan 331.160.281 pemanggilan fungsi (~1,6 detik di Python), sedangkan loop iteratif hanya melakukan 39 penjumlahan (&lt; 0,01 ms). Latihan: Hitung banyaknya pemanggilan F(0) dan F(1) saat mengevaluasi F(7) secara rekursif naif.</p>
<h4>Batas Cakupan</h4><p>Tak membahas optimasi Dynamic Programming umum ataupun eksponensiasi matriks Fibonacci O(log n) (dibahas di Buku 08 dan Buku 07).</p>
<h4>Keterkaitan</h4><p>Menjembatani intuisi laju pertumbuhan sebelum formalisasi Big-O pada Bab 2 dan pemodelan rekurensi pada Bab 9. Sumber: Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008), §0.2; Kleinberg &amp; Tardos, Algorithm Design (2005), §2.1.</p>
<h4>Kesalahan umum</h4><p>Mengira waktu eksekusi Fibonacci rekursif naif hanya O(2ⁿ) karena setiap simpul bercabang dua, padahal batas ketatnya ialah Θ(φⁿ) dengan φ ≈ 1,618.</p>
</details>
<details>
<summary><h3>E. Metode Eksperimental Doubling Ratio dan Validasi Empiris</h3></summary>
<p><strong>Catatan:</strong> Mengenalkan teknik ilmiah Sedgewick untuk memperkirakan eksponen pertumbuhan b dalam T(n) ≈ a·n^b melalui rasio waktu saat ukuran masukan digandakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai rasio penggandaan T(2n)/T(n) dari data uji coba untuk memperkirakan eksponen polinomial b pada fungsi biaya program.</p>
<h4>Poin bahasan</h4><ul><li>Rumus rasio penggandaan R = T(2n)/T(n) → 2^b untuk fungsi pangkat a·n^b.</li><li>Estimasi eksponen empiris b ≈ log₂(T(2n)/T(n)) dan interpretasinya untuk n besar.</li><li>Rekonsiliasi hasil eksperimen dengan batas teoretis ketika efek cache atau GC muncul.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hukum pangkat empiris memodelkan waktu eksekusi sebagai T(n) = a·n^b untuk konstanta a &gt; 0 dan eksponen b ≥ 0. Rasio penggandaan didefinisikan sebagai R(n) = T(2n)/T(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur waktu rata-rata T(n) untuk n = 1000, 2000, 4000, 8000. 2. Hitung rasio R_k = T(2n_k)/T(n_k). 3. Hitung taksiran eksponen b = log₂(R_k); bila R_k ≈ 4 maka b ≈ 2 (kuadratik), bila R_k ≈ 2 maka b ≈ 1 (linear).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah algoritma Three-Sum mencatat T(1000) = 0,05 s, T(2000) = 0,40 s, dan T(4000) = 3,20 s. Rasio penggandaannya berturut-turut 8,0 dan 8,0, sehingga b = log₂(8,0) = 3,0 (kompleksitas kubik n³). Latihan: Jika T(500) = 12 ms, T(1000) = 26 ms, dan T(2000) = 56 ms, taksir kelas pertumbuhan f(n) memakai nilai log₂ R.</p>
<h4>Batas Cakupan</h4><p>Metode doubling ratio sensitif atas suku logaritmik (n log n memberi rasio sedikit di atas 2) dan tidak menggantikan bukti matematis formal Big-O.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantarkan kebutuhan notasi matematis formal Big-O pada Bab 2 serta analisis cache di Bab 17. Sumber: Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.4; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 1.</p>
<h4>Kesalahan umum</h4><p>Menerapkan uji doubling ratio pada ukuran masukan terlalu kecil (n &lt; 100) di mana overhead inisialisasi program mendominasi waktu ukur.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Notasi Asimtotik Big-O (Batas Atas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan definisi matematis Big-O sebagai himpunan fungsi batas atas asimtotik beserta teknik penentuan konstanta saksi c dan n₀ secara eksak.</p>
<details>
<summary><h3>A. Definisi Formal Big-O dan Makna Konstanta Saksi c dan n₀</h3></summary>
<p><strong>Catatan:</strong> Merumuskan definisi kuantor eksistensial dan universal untuk f(n) = O(g(n)) serta peran pasangan saksi (c, n₀).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menuliskan definisi formal O(g(n)) dengan kuantor yang tepat dan memverifikasi keabsahan pasangan konstanta (c, n₀).</p>
<h4>Poin bahasan</h4><ul><li>Definisi himpunan O(g(n)) = { f(n) : ∃ c &gt; 0, n₀ &gt; 0 sedemikian sehingga ∀ n ≥ n₀ berlaku 0 ≤ f(n) ≤ c·g(n) }.</li><li>Ketidakunikan pasangan (c, n₀): jika satu pasangan berlaku, tak hingga pasangan lain juga berlaku.</li><li>Syarat fungsi non-negatif asimtotik dalam analisis waktu eksekusi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi f(n) berada dalam O(g(n)) apabila terdapat konstanta real positif c &gt; 0 dan ambang bilangan bulat/real n₀ &gt; 0 sehingga bagi semua n ≥ n₀ berlaku 0 ≤ f(n) ≤ c·g(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Nyatakan pertidaksamaan target f(n) ≤ c·g(n). 2. Pilih kandidat c yang lebih besar dari koefisien suku dominan f(n). 3. Selesaikan pertidaksamaan atas n untuk menemukan nilai ambang minimum n₀.</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan 3n + 12 = O(n). Pilih c = 4, lalu cari n₀ agar 3n + 12 ≤ 4n, yang memberi n ≥ 12. Jadi pasangan saksi sah ialah (c = 4, n₀ = 12). Alternatif lain: c = 15 dan n₀ = 1 karena 3(1)+12 = 15 ≤ 15(1). Latihan: Cari dua pasangan (c, n₀) berbeda yang membuktikan 7n + 35 = O(n).</p>
<h4>Batas Cakupan</h4><p>Fokus pada definisi fungsi satu variabel non-negatif untuk n → ∞; notasi batas bawah Omega dibahas di Bab 3 dan fungsi multi-variabel di Bab 8.</p>
<h4>Keterkaitan</h4><p>Mengubah fungsi langkah konkret T(n) dari Bab 1 menjadi kelas asimtotik dan menjadi prasyarat langsung untuk Ω dan Θ pada Bab 3. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Knuth, The Art of Computer Programming, Vol. 1, Ed. 3 (1997), §1.2.11.</p>
<h4>Kesalahan umum</h4><p>Menganggap hanya ada satu pasangan (c, n₀) yang benar, atau memilih c yang bergantung pada n seperti c = n.</p>
</details>
<details>
<summary><h3>B. Pembuktian Polinomial Berderajat d Berada di O(n^d)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan secara sistematis bahwa setiap polinomial berkoefisien positif maupun campuran memenuhi batas atas suku pangkat tertingginya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan bahwa sembarang polinomial P(n) = ∑ a_i·n^i (dari i=0 ke d, a_d &gt; 0) ialah O(n^d) dengan konstruksi c eksplisit.</p>
<h4>Poin bahasan</h4><ul><li>Teknik pengikatan setiap suku |a_i|·n^i ≤ |a_i|·n^d untuk n ≥ 1.</li><li>Penentuan konstanta universal c = ∑ |a_i| dengan n₀ = 1.</li><li>Penanganan koefisien suku berderajat rendah yang bernilai negatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Polinomial berderajat d ialah fungsi P(n) = a_d·n^d + a_{d-1}·n^{d-1} + ... + a_1·n + a_0 dengan a_d &gt; 0 dan koefisien lain a_i ∈ ℝ.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk n ≥ 1, berlaku n^i ≤ n^d bagi setiap 0 ≤ i ≤ d. 2. Gunakan ketaksamaan segitiga: P(n) ≤ ∑ |a_i|·n^i ≤ (∑ |a_i|)·n^d. 3. Tetapkan c = ∑ |a_i| dan n₀ = 1 (atau pastikan n₀ cukup besar bila P(n) bernilai negatif di awal).</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan f(n) = 4n³ - 5n² + 20n + 100 = O(n³). Untuk n ≥ 2, suku 4n³ - 5n² ≥ 0 sehingga f(n) ≥ 0. Batas atas: f(n) ≤ 4n³ + 20n³ + 100n³ = 124n³ untuk n ≥ 2. Maka f(n) = O(n³) dengan c = 124 dan n₀ = 2. Latihan: Tentukan pasangan (c, n₀) untuk membuktikan 2n⁴ - 8n² + 16 = O(n⁴).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup fungsi non-polinomial seperti logaritma atau eksponensial; pembuktian batas bawah polinomial dibahas pada Bab 3.</p>
<h4>Keterkaitan</h4><p>Menerapkan definisi Subbab 2.A pada bentuk fungsi aljabar paling umum dan menyiapkan aturan dominasi suku di Bab 5. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.2.</p>
<h4>Kesalahan umum</h4><p>Membuang suku negatif tanpa mengecek apakah nilai f(n) menjadi negatif pada n = 1, sehingga syarat 0 ≤ f(n) dilanggar.</p>
</details>
<details>
<summary><h3>C. Menyangkal Klaim Big-O melalui Bukti Kontradiksi</h3></summary>
<p><strong>Catatan:</strong> Melatih teknik pembuktian negatif bahwa suatu fungsi tumbuh lebih cepat daripada kandidat batas atasnya, misalnya n² ≠ O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan bahwa f(n) ∉ O(g(n)) dengan menunjukkan setiap pilihan c &gt; 0 selalu gagal pada n yang cukup besar.</p>
<h4>Poin bahasan</h4><ul><li>Negasi logis dari definisi Big-O: ∀ c &gt; 0, ∀ n₀ &gt; 0, ∃ n ≥ n₀ sehingga f(n) &gt; c·g(n).</li><li>Strategi memilih nilai n sebagai fungsi dari c dan n₀, misalnya n = max(n₀, ⌈c⌉ + 1).</li><li>Pembuktian bahwa fungsi eksponensial 2ⁿ ∉ O(n^k) untuk sembarang konstanta k.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan f(n) ≠ O(g(n)) berarti tidak ada konstanta tetap c yang mampu menahan pertumbuhan f(n)/g(n) di bawah c secara permanen saat n → ∞.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Andaikan f(n) = O(g(n)), maka ada c &gt; 0 dan n₀ &gt; 0 dengan f(n) ≤ c·g(n) untuk n ≥ n₀. 2. Susun pertidaksamaan agar n terisolasi di satu sisi. 3. Pilih n_uji = max(n₀, batas_berbasis_c + 1) dan tunjukkan f(n_uji) &gt; c·g(n_uji) sehingga timbul kontradiksi.</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan n² ≠ O(n). Andaikan ada c &gt; 0 dan n₀ &gt; 0 sehingga n² ≤ c·n bagi semua n ≥ n₀. Bagi kedua ruas dengan n &gt; 0 didapat n ≤ c. Pilih n = max(⌈n₀⌉, ⌈c⌉ + 1); maka n ≥ n₀ namun n &gt; c, sehingga n² &gt; c·n (kontradiksi). Latihan: Buktikan dengan cara serupa bahwa 2^(n+1) = O(2ⁿ) benar, sedangkan 3ⁿ ≠ O(2ⁿ).</p>
<h4>Batas Cakupan</h4><p>Pembuktian melalui uji limit rasio lim f(n)/g(n) = ∞ dibahas lebih ringkas pada Bab 4 (notasi little-o).</p>
<h4>Keterkaitan</h4><p>Memperdalam pemahaman kuantor Subbab 2.A sekaligus membuka kebutuhan batas bawah Ω pada Bab 3. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005), §2.2; Rosen, Discrete Mathematics and Its Applications, Ed. 8 (2019), §3.2.</p>
<h4>Kesalahan umum</h4><p>Hanya menguji satu nilai n kecil atau satu konstanta c = 10 untuk mengklaim f(n) ≠ O(g(n)).</p>
</details>
<details>
<summary><h3>D. Kesetaraan Satu Arah Knuth dan Makna Notasi Himpunan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan konvensi standar penulisan f(n) = O(g(n)) yang sebenarnya bermakna keanggotaan himpunan f(n) ∈ O(g(n)), bukan persamaan simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghindari kekeliruan aljabar akibat memperlakukan simbol '=' pada Big-O sebagai persamaan simetris biasa.</p>
<h4>Poin bahasan</h4><ul><li>Makna himpunan: O(g(n)) adalah kelas himpunan fungsi, sehingga f(n) = O(g(n)) berarti f(n) ∈ O(g(n)).</li><li>Makna ekspresi Big-O di sisi kiri maupun di tengah persamaan, seperti 2n² + O(n) = O(n²).</li><li>Konvensi Knuth tentang 'persamaan satu arah' (one-way equality).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan satu arah f(n) = O(g(n)) menyatakan bahwa fungsi f berada dalam himpunan O(g(n)), dan secara umum pernyataan A(n) + O(h(n)) = O(k(n)) berarti untuk setiap pilihan fungsi φ ∈ O(h(n)), terdapat ψ ∈ O(k(n)) sehingga A(n) + φ(n) = ψ(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jangan pernah membalik n = O(n²) menjadi O(n²) = n. 2. Jangan menggabungkan dua pernyataan n = O(n²) dan n² = O(n²) menjadi n = n². 3. Selalu baca tanda '=' di depan O(...) sebagai 'adalah anggota dari'.</p>
<h4>Contoh &amp; latihan</h4><p>Pernyataan 2n² + 3n + 1 = 2n² + O(n) = O(n²) sah karena ada h(n) = 3n + 1 ∈ O(n) yang bila ditambahkan ke 2n² memberi fungsi anggota O(n²). Sebaliknya, menyimpulkan n = n² dari n = O(n²) dan n² = O(n²) ialah sesat pikir. Latihan: Jelaskan mengapa ungkapan 'kompleksitas terbaik ialah minimal O(n log n)' membingungkan secara notasi, dan perbaiki dengan notasi yang tepat.</p>
<h4>Batas Cakupan</h4><p>Tak membahas kalkulus simbolik deret asimtotik tingkat lanjut seperti ekspansi Euler-Maclaurin.</p>
<h4>Keterkaitan</h4><p>Menjembatani penggunaan tanda '=' di Subbab 2.A menuju aturan komposisi aljabar yang sah pada Subbab 2.E dan Bab 5. Sumber: Knuth, The Art of Computer Programming, Vol. 1, Ed. 3 (1997), §1.2.11; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menulis kalimat 'algoritma tercepat minimal O(n)' padahal batas bawah harus dinyatakan dengan Ω(n).</p>
</details>
<details>
<summary><h3>E. Aturan Penjumlahan dan Perkalian dalam Notasi Big-O</h3></summary>
<p><strong>Catatan:</strong> Menurunkan aturan penggabungan dua blok kode berurutan (penjumlahan) dan blok kode bersarang (perkalian) dalam batas atas Big-O.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung batas atas gabungan algoritma sekuensial memakai aturan maksimum dan algoritma bersarang memakai aturan perkalian.</p>
<h4>Poin bahasan</h4><ul><li>Teorema penjumlahan: jika f₁ = O(g₁) dan f₂ = O(g₂), maka f₁ + f₂ = O(max(g₁, g₂)).</li><li>Kasus khusus jumlah berhingga k buah fungsi O(g) tetap O(g), namun jumlah n buah fungsi bisa meningkat.</li><li>Teorema perkalian: jika f₁ = O(g₁) dan f₂ = O(g₂), maka f₁·f₂ = O(g₁·g₂).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk fungsi non-negatif f₁ ∈ O(g₁) dengan saksi (c₁, n₁) dan f₂ ∈ O(g₂) dengan saksi (c₂, n₂), maka untuk n ≥ max(n₁, n₂) berlaku f₁(n) + f₂(n) ≤ (c₁ + c₂)·max(g₁(n), g₂(n)).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Blok berurutan (tahap 1 lalu tahap 2): T_total(n) = O(g₁(n) + g₂(n)) = O(max(g₁(n), g₂(n))). 2. Blok bersarang (tahap 2 di dalam tiap iterasi tahap 1): T_total(n) = O(g₁(n) · g₂(n)).</p>
<h4>Contoh &amp; latihan</h4><p>Program menyortir larik dalam O(n log n) lalu mencari elemen tertentu secara linear dalam O(n) memiliki total O(max(n log n, n)) = O(n log n). Sebaliknya, jika pencarian O(n) dipanggil di dalam loop O(n log n), totalnya O(n² log n). Latihan: Tentukan batas atas Big-O dari penjumlahan f(n) = ∑_{i=1}^{n} O(1) vs ∑_{i=1}^{n} O(i) dan jelaskan mengapa konstanta c tidak boleh diabaikan saat jumlah suku bergantung pada n.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aturan penjumlahan dan perkalian berhingga pada Big-O; aturan umum lintas notasi Ω, Θ, dan o dibahas di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menjadi alat hitung langsung bagi analisis struktur kontrol pada Bab 8 dan analisis program wawancara pada Bab 18. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005), §2.2; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan aturan penjumlahan ∑_{i=1}^{n} O(1) = O(1) secara keliru karena jumlah sukunya n bukan konstanta.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Notasi Omega (Ω) dan Theta (Θ)</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi batas atas Big-O dengan batas bawah asimtotik Omega (Ω) dan batas ketat dua sisi Theta (Θ) beserta teorema ekuivalensinya.</p>
<details>
<summary><h3>A. Definisi Formal Omega (Ω) sebagai Batas Bawah Asimtotik</h3></summary>
<p><strong>Catatan:</strong> Mengenalkan notasi Ω(g(n)) untuk menyatakan pertumbuhan minimum suatu fungsi mulai dari ambang n₀.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan makna batas bawah Ω(g(n)) dari kasus terbaik (best-case) serta membuktikan f(n) = Ω(g(n)) dengan konstanta saksi.</p>
<h4>Poin bahasan</h4><ul><li>Definisi formal Ω(g(n)) = { f(n) : ∃ c &gt; 0, n₀ &gt; 0 sedemikian sehingga ∀ n ≥ n₀ berlaku 0 ≤ c·g(n) ≤ f(n) }.</li><li>Makna praktis Ω dalam menyatakan biaya minimum masalah atau batas bawah kasus terburuk.</li><li>Perbedaan mendasar antara notasi Ω (properti fungsi) dan best-case (skenario masukan).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi f(n) = Ω(g(n)) berarti terdapat konstanta c &gt; 0 dan n₀ &gt; 0 sehingga f(n) tumbuh setidaknya secepat c·g(n) untuk seluruh n ≥ n₀.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis pertidaksamaan target c·g(n) ≤ f(n). 2. Buang suku bernilai positif pada f(n) (atau ikat suku negatif di bawah pecahan suku utama). 3. Tentukan nilai c &gt; 0 dan n₀ yang memenuhi pertidaksamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan 3n² - 10n = Ω(n²). Untuk n ≥ 7, berlaku 10n ≤ 2n² (karena 10 ≤ 2n benar untuk n ≥ 5, dan untuk n ≥ 7 maka 3n² - 10n ≥ 3n² - 2n² = n²). Jadi dengan c = 1 dan n₀ = 7, terbukti 3n² - 10n = Ω(n²). Latihan: Buktikan ½n² - 3n = Ω(n²) dengan menentukan pasangan (c, n₀) yang sah.</p>
<h4>Batas Cakupan</h4><p>Tak membahas pembuktian batas bawah berbasis pohon keputusan (dibahas pada Bab 15 untuk pengurutan).</p>
<h4>Keterkaitan</h4><p>Menjadi pasangan simetris dari Big-O (Bab 2) yang diperlukan untuk membentuk batas ketat Θ pada Subbab 3.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Kleinberg &amp; Tardos, Algorithm Design (2005), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan notasi Ω dengan best-case; padahal sebuah algoritma bisa memiliki worst-case Ω(n²) sekaligus best-case Θ(n).</p>
</details>
<details>
<summary><h3>B. Konvensi Knuth vs Konvensi Hardy-Littlewood untuk Simbol Ω</h3></summary>
<p><strong>Catatan:</strong> Mengurai alasan ilmu komputer memakai definisi Ω versi Knuth (1976) alih-alih definisi analitik klasik Hardy-Littlewood.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan definisi Ω versi Knuth (berlaku bagi semua n ≥ n₀) dan versi Hardy-Littlewood (berlaku untuk tak hingga banyaknya n).</p>
<h4>Poin bahasan</h4><ul><li>Definisi Hardy-Littlewood (1914): ∃ c &gt; 0 sehingga f(n) ≥ c·g(n) untuk tak hingga banyaknya nilai n (ekuivalen f ≠ o(g)).</li><li>Definisi Knuth (1976): ∃ c &gt; 0, n₀ &gt; 0 sehingga f(n) ≥ c·g(n) untuk semua n ≥ n₀.</li><li>Contoh fungsi berosilasi yang membedakan kedua definisi tersebut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam notasi Knuth, f(n) = Ω(g(n)) menuntut keterikatan seragam untuk seluruh n ≥ n₀. Dalam notasi Hardy-Littlewood (teori bilangan), cukup f(n) melampaui c·g(n) pada barisan tak hingga sub-indeks.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji fungsi f(n) dengan nilai berosilasi, misal f(n) = n² untuk n genap dan f(n) = 1 untuk n ganjil. 2. Pada n ganjil, f(n) = 1 tidak pernah ≥ c·n untuk n besar, sehingga menurut Knuth f(n) ≠ Ω(n). 3. Menurut Hardy-Littlewood, f(n) = Ω_HL(n²) karena pada n genap f(n) = n².</p>
<h4>Contoh &amp; latihan</h4><p>Fungsi f(n) = n·(1 + (-1)ⁿ)/2 bernilai n untuk n genap dan 0 untuk n ganjil. Dalam ilmu komputer (Knuth), f(n) ≠ Ω(1) karena pada setiap bilangan ganjil nilainya jatuh ke 0. Latihan: Tunjukkan apakah g(n) = n·|sin(πn/2)| + 1 memenuhi g(n) = Ω(n) menurut definisi Knuth.</p>
<h4>Batas Cakupan</h4><p>Setelah subbab ini, seluruh buku konsisten memakai definisi Ω versi Knuth sebagai standar ilmu komputer.</p>
<h4>Keterkaitan</h4><p>Memperjelas syarat 'untuk semua n ≥ n₀' pada Subbab 3.A dan mencegah kebingungan saat membaca literatur teori bilangan. Sumber: Knuth, The Art of Computer Programming, Vol. 1, Ed. 3 (1997), §1.2.11; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan definisi Hardy-Littlewood dalam pembuktian algoritma lalu menyimpulkan bahwa biaya tetap tinggi pada setiap ukuran masukan n ≥ n₀.</p>
</details>
<details>
<summary><h3>C. Definisi Formal Theta (Θ) sebagai Batas Ketat Asimtotik</h3></summary>
<p><strong>Catatan:</strong> Memformalkan himpunan Θ(g(n)) yang mengapit laju pertumbuhan f(n) dari bawah dan atas dengan dua konstanta positif c₁ dan c₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan f(n) = Θ(g(n)) dengan menemukan tripel konstanta saksi (c₁, c₂, n₀).</p>
<h4>Poin bahasan</h4><ul><li>Definisi Θ(g(n)) = { f(n) : ∃ c₁, c₂, n₀ &gt; 0 sedemikian sehingga ∀ n ≥ n₀ berlaku 0 ≤ c₁·g(n) ≤ f(n) ≤ c₂·g(n) }.</li><li>Interpretasi geometris: kurva f(n) terjepit di antara dua kelipatan konstan g(n) setelah n₀.</li><li>Keunggulan Θ dibanding O ketika menyebut kompleksitas algoritma yang batas atas dan bawahnya bertemu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi f(n) = Θ(g(n)) jika dan hanya jika g(n) ialah batas atas sekaligus batas bawah asimtotik bagi f(n) hingga faktor konstanta c₁ dan c₂ bagi semua n ≥ n₀.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan c₁ agar c₁·g(n) ≤ f(n) untuk n ≥ n₁. 2. Tentukan c₂ agar f(n) ≤ c₂·g(n) untuk n ≥ n₂. 3. Ambil n₀ = max(n₁, n₂) sehingga kedua pertidaksamaan berlaku serentak.</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan ½n² - 3n = Θ(n²). Untuk batas bawah: ½n² - 3n ≥ ¼n² saat ¼n² ≥ 3n atau n ≥ 12, sehingga c₁ = 1/4. Untuk batas atas: ½n² - 3n ≤ ½n² bagi semua n ≥ 0, sehingga c₂ = 1/2. Dengan c₁ = 1/4, c₂ = 1/2, n₀ = 12, terbukti ½n² - 3n = Θ(n²). Latihan: Cari (c₁, c₂, n₀) untuk membuktikan 5n² + 4n - 7 = Θ(n²).</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk fungsi deterministik satu variabel; analisis kasus rata-rata yang memakai Θ dibahas di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menyatukan konsep Big-O (Bab 2) dan Omega (Subbab 3.A) serta mendasari Teorema Ekuivalensi pada Subbab 3.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menulis Insertion Sort memiliki kompleksitas Θ(n²) secara mutlak tanpa menyebut apakah itu worst-case, karena best-case Insertion Sort ialah Θ(n).</p>
</details>
<details>
<summary><h3>D. Teorema Ekuivalensi Θ(g) = O(g) ∩ Ω(g) dan Pembuktiannya</h3></summary>
<p><strong>Catatan:</strong> Membuktikan hubungan himpunan bahwa batas ketat Θ ialah irisan persis antara himpunan batas atas O dan batas bawah Ω.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan dan memanfaatkan teorema f(n) = Θ(g(n)) ⇔ f(n) = O(g(n)) dan f(n) = Ω(g(n)).</p>
<h4>Poin bahasan</h4><ul><li>Bukti arah maju (⇒): mengekstrak (c₂, n₀) untuk O dan (c₁, n₀) untuk Ω dari definisi Θ.</li><li>Bukti arah balik (⇐): menggabungkan (c_O, n_O) dan (c_Ω, n_Ω) menjadi n₀ = max(n_O, n_Ω).</li><li>Strategi pembuktian modular dengan memecah bukti Θ menjadi dua sub-masalah terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Teorema 3.1 (CLRS): Untuk sembarang dua fungsi f(n) dan g(n), berlaku f(n) = Θ(g(n)) jika dan hanya jika f(n) = O(g(n)) dan f(n) = Ω(g(n)).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buktikan batas atas f(n) ≤ c_O·g(n) untuk n ≥ n_O. 2. Buktikan batas bawah f(n) ≥ c_Ω·g(n) untuk n ≥ n_Ω. 3. Simpulkan f(n) = Θ(g(n)) dengan c₁ = c_Ω, c₂ = c_O, dan n₀ = max(n_O, n_Ω).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk fungsi T(n) = ∑_{i=1}^{n} i = n(n+1)/2: batas atas T(n) ≤ ∑_{i=1}^{n} n = n² (c₂ = 1, n ≥ 1); batas bawah dengan mengambil paruh kedua deret T(n) ≥ ∑_{i=⌈n/2⌉}^{n} (n/2) ≥ (n/2)·(n/2) = n²/4 (c₁ = 1/4, n ≥ 2). Maka T(n) = Θ(n²) dengan n₀ = 2. Latihan: Gunakan teknik paruh-deret yang sama untuk membuktikan ∑_{i=1}^{n} i² = Θ(n³).</p>
<h4>Batas Cakupan</h4><p>Tak membahas pembuktian deret memakai integral atau rumus Faulhaber secara umum (dibahas pada Subbab 5.E).</p>
<h4>Keterkaitan</h4><p>Menyederhanakan pembuktian batas ketat Θ dan digunakan secara intensif saat membuktikan kasus Teorema Master di Bab 11. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Kleinberg &amp; Tardos, Algorithm Design (2005), §2.2.</p>
<h4>Kesalahan umum</h4><p>Mengira satu algoritma yang terikat O(n²) dan Ω(n) otomatis ialah Θ(n²) atau Θ(n); syarat teorema menuntut fungsi g(n) yang sama pada kedua sisi.</p>
</details>
<details>
<summary><h3>E. Mengkomunikasikan Batas Ketat vs Batas Atas dalam Praktik Industri</h3></summary>
<p><strong>Catatan:</strong> Membahas kebiasaan industri perangkat lunak yang sering memakai simbol Big-O ketika sebenarnya bermaksud menyebut batas ketat Θ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan penggunaan istilah Big-O dalam percakapan teknis sehari-hari vs ketepatan matematis di dokumen spesifikasi atau riset.</p>
<h4>Poin bahasan</h4><ul><li>Alasan Merge Sort sering disebut 'O(n log n)' padahal batas ketatnya adalah Θ(n log n).</li><li>Situasi di mana menyatakan O(n²) jauh lebih aman dibanding Θ(n²) (misal saat batas bawah belum terbukti ketat).</li><li>Contoh nyata: perbedaan O(n²) worst-case vs Θ(n²) pada Quick Sort tanpa pengacakan pivot.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas longgar (non-tight bound) ialah pernyataan f(n) = O(g(n)) di mana f(n) mungkin jauh lebih kecil daripada g(n), seperti 10n = O(n²). Batas ketat (tight bound) berarti g(n) setara tingkat pertumbuhannya dengan f(n), yakni Θ(g(n)).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah batas atas O(g) juga ialah batas bawah Ω(g) pada skenario yang sama (worst-case). 2. Jika ya, nyatakan sebagai Θ(g) dalam tulisan ilmiah atau tetap O(g) bila konvensi wawancara meminta batas atas paling ketat. 3. Jika belum diketahui batas bawahnya, dilarang menulis Θ(g).</p>
<h4>Contoh &amp; latihan</h4><p>Pada algoritma pencarian biner, skenario terburuknya memakan Θ(log₂ n) langkah, sedangkan skenario terbaiknya (target di tengah) memakan Θ(1) langkah. Menulis 'Binary Search ialah Θ(log n)' tanpa keterangan kasus ialah kurang tepat; yang akurat ialah 'worst-case Θ(log n) dan secara keseluruhan O(log n)'. Latihan: Evaluasi pernyataan 'Bubble Sort teroptimasi berjalan dalam Θ(n²)' dan perbaiki sesuai skenario best-case vs worst-case.</p>
<h4>Batas Cakupan</h4><p>Fokus pada etika pelaporan notasi asimtotik; teknik analisis kasus terbaik/terburuk/rata-rata dibahas di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian tiga notasi utama (O, Ω, Θ) sebelum masuk ke notasi ketat little-o dan little-omega pada Bab 4. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan simbol Θ(g(n)) untuk menggantikan 'waktu maksimum yang mungkin', padahal untuk batas maksimum digunakan O(g(n)).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Notasi Asimtotik Ketat: Little-o (o) dan Little-omega (ω)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan notasi asimtotik tidak ketat/dominasi murni little-o dan little-omega beserta penggunaan uji limit dan aturan L'Hôpital untuk membandingkan fungsi.</p>
<details>
<summary><h3>A. Definisi Formal Little-o (o) dan Perbedaannya dengan Big-O</h3></summary>
<p><strong>Catatan:</strong> Membedakan batas atas yang mungkin ketat (O) dengan batas atas yang tidak ketat secara asimtotik (o), di mana kuantor eksistensial c berubah menjadi universal ∀ c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendefinisikan o(g(n)) memakai kuantor ∀ c &gt; 0 dan membuktikan bahwa fungsi berderajat lebih rendah berada dalam o(fungsi berderajat lebih tinggi).</p>
<h4>Poin bahasan</h4><ul><li>Definisi kuantor: o(g(n)) = { f(n) : ∀ c &gt; 0, ∃ n₀ &gt; 0 sedemikian sehingga ∀ n ≥ n₀ berlaku 0 ≤ f(n) &lt; c·g(n) }.</li><li>Bentuk limit ekuivalen (bila limit ada): lim_{n→∞} f(n)/g(n) = 0.</li><li>Kontras antara 2n² = O(n²) (benar) dan 2n² = o(n²) (salah).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi f(n) = o(g(n)) berarti f(n) menjadi tak berarti dibandingkan g(n) saat n menuju tak hingga, yakni rasio f(n)/g(n) menyusut menuju 0 untuk setiap konstanta pengali c &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk membuktikan f(n) = o(g(n)), hitung L = lim_{n→∞} f(n)/g(n). 2. Jika L = 0, maka f(n) = o(g(n)). 3. Secara kuantor, untuk sembarang c &gt; 0 yang diberikan, tunjukkan n₀(c) sehingga f(n) &lt; c·g(n) bagi semua n ≥ n₀.</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan 5n = o(n²). Diberikan sembarang c &gt; 0, kita butuh 5n &lt; c·n², yakni n &gt; 5/c. Pilih n₀ = ⌊5/c⌋ + 1; maka bagi semua n ≥ n₀ berlaku 5n &lt; c·n². Dengan uji limit: lim_{n→∞} (5n)/(n²) = lim_{n→∞} 5/n = 0. Sebaliknya, 5n² ≠ o(n²) karena lim 5n²/n² = 5 ≠ 0. Latihan: Tentukan nilai ambang n₀ sebagai fungsi dari c untuk membuktikan n·log₂ n = o(n²).</p>
<h4>Batas Cakupan</h4><p>Fokus pada definisi dan pembuktian fungsi satu variabel; penggunaan little-o dalam merumuskan Teorema Master tidak dibahas di sini melainkan di Bab 11.</p>
<h4>Keterkaitan</h4><p>Memperketat konsep batas atas Big-O dari Bab 2 dan menjadi komplemen bagi little-omega pada Subbab 4.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menukar kuantor ∀ c dengan ∃ c sehingga keliru menganggap 3n = o(n) benar karena memilih c = 4.</p>
</details>
<details>
<summary><h3>B. Definisi Formal Little-omega (ω) dan Hubungannya dengan o</h3></summary>
<p><strong>Catatan:</strong> Memformalkan batas bawah asimtotik tak ketat ω(g(n)) dan membuktikan sifat simetri transposnya dengan little-o.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mendefinisikan ω(g(n)) secara formal dan memakai hubungan f(n) = ω(g(n)) ⇔ g(n) = o(f(n)).</p>
<h4>Poin bahasan</h4><ul><li>Definisi kuantor: ω(g(n)) = { f(n) : ∀ c &gt; 0, ∃ n₀ &gt; 0 sedemikian sehingga ∀ n ≥ n₀ berlaku 0 ≤ c·g(n) &lt; f(n) }.</li><li>Bentuk limit: lim_{n→∞} f(n)/g(n) = ∞.</li><li>Simetri transpos: f(n) = ω(g(n)) jika dan hanya jika g(n) = o(f(n)).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi f(n) = ω(g(n)) menyatakan bahwa f(n) mendominasi g(n) secara mutlak saat n → ∞, yaitu f(n) tidak mungkin diikat oleh kelipatan konstan berapa pun dari g(n).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung L = lim_{n→∞} f(n)/g(n) atau L' = lim_{n→∞} g(n)/f(n). 2. Jika L = ∞ (atau L' = 0), maka f(n) = ω(g(n)). 3. Untuk bukti langsung, beri n₀(c) hingga f(n)/g(n) &gt; c bagi semua n ≥ n₀.</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan n²/2 = ω(n). Untuk sembarang c &gt; 0, pertidaksamaan n²/2 &gt; c·n berlaku saat n &gt; 2c, sehingga cukup memilih n₀ = ⌊2c⌋ + 1. Dengan uji limit, lim_{n→∞} (n²/2)/n = lim_{n→∞} n/2 = ∞. Sebaliknya n²/2 ≠ ω(n²) karena rasio limitnya 1/2 ≠ ∞. Latihan: Buktikan bahwa 2ⁿ = ω(n¹⁰⁰) memakai perbandingan limit atau transformasi logaritma.</p>
<h4>Batas Cakupan</h4><p>Tak membahas definisi little-omega bila limit rasio berosilasi tanpa menuju tak hingga.</p>
<h4>Keterkaitan</h4><p>Melengkapi tabel lima notasi asimtotik (O, Ω, Θ, o, ω) bersama Subbab 4.A dan Bab 2–3. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Knuth, The Art of Computer Programming, Vol. 1, Ed. 3 (1997), §1.2.11.</p>
<h4>Kesalahan umum</h4><p>Menulis f(n) = ω(n) untuk fungsi yang masih memiliki kelipatan konstan yang sama seperti 100n.</p>
</details>
<details>
<summary><h3>C. Uji Limit Rasio dan Penerapan Aturan L'Hôpital untuk Perbandingan</h3></summary>
<p><strong>Catatan:</strong> Menggunakan kalkulus limit f(n)/g(n) dan aturan L'Hôpital untuk mengklasifikasikan hubungan dua fungsi ke dalam Θ, o, atau ω secara cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan apakah f(n) berada di o(g), Θ(g), atau ω(g) melalui evaluasi lim_{n→∞} f(n)/g(n) beserta turunan L'Hôpital.</p>
<h4>Poin bahasan</h4><ul><li>Kriteria limit L = lim_{n→∞} f(n)/g(n): L = 0 ⇒ o(g), 0 &lt; L &lt; ∞ ⇒ Θ(g), L = ∞ ⇒ ω(g).</li><li>Aturan L'Hôpital untuk bentuk tak tentu ∞/∞ dengan menurunkan fungsi kontinu f(x) dan g(x).</li><li>Kasus di mana limit tidak ada akibat faktor periodik (misal sin n), sehingga harus kembali ke definisi kuantor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika f dan g terdeferensialkan untuk x cukup besar dan memberi bentuk tak tentu ∞/∞, maka lim_{x→∞} f(x)/g(x) = lim_{x→∞} f'(x)/g'(x) apabila limit ruas kanan ada atau tak hingga.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bentuk rasio f(n)/g(n) dan periksa apakah menuju ∞/∞. 2. Ganti variabel diskret n menjadi kontinu x, lalu turunkan pembilang dan penyebut. 3. Ulangi seperlunya hingga tercapai nilai 0, konstanta positif L, atau ∞.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan f(n) = (ln n)³ dan g(n) = √n. Hitung lim_{x→∞} (ln x)³/x^(1/2) (bentuk ∞/∞). Terapkan L'Hôpital tiga kali: turunan ke-1 memberi [3(ln x)² · (1/x)] / [(1/2)x^(-1/2)] = 6(ln x)²/x^(1/2); turunan ke-2 memberi 24(ln x)/x^(1/2); turunan ke-3 memberi 48/x^(1/2) → 0. Karena limitnya 0, maka (ln n)³ = o(√n). Latihan: Gunakan L'Hôpital untuk membandingkan n^(0,01) dengan (log₂ n)⁵.</p>
<h4>Batas Cakupan</h4><p>Uji limit hanya ialah syarat cukup (bukan syarat perlu) untuk O, Ω, Θ karena fungsi berosilasi tidak memiliki limit.</p>
<h4>Keterkaitan</h4><p>Menyediakan metode hitung praktis bagi perbandingan hierarki pertumbuhan pada Bab 5. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.9.2; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan aturan L'Hôpital tanpa memeriksa apakah rasio f(x)/g(x) benar-benar berbentuk tak tentu ∞/∞ atau 0/0, serta menurunkannya secara keliru pada fungsi faktorial n!.</p>
</details>
<details>
<summary><h3>D. Analogi Hubungan Bilangan Real (&lt;, ≤, =, ≥, &gt;) dan Ketiadaan Trikotomi</h3></summary>
<p><strong>Catatan:</strong> Memetakan lima notasi asimtotik ke relasi urutan bilangan real sekaligus membuktikan tidak berlakunya sifat trikotomi bagi fungsi asimtotik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menginterpretasikan analogi o ↔ &lt;, O ↔ ≤, Θ ↔ =, Ω ↔ ≥, ω ↔ &gt; serta menyusun contoh dua fungsi yang tidak dapat dibandingkan secara asimtotik.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan langsung sifat urutan real ke lima himpunan asimtotik.</li><li>Implikasi himpunan: o(g) ⊂ O(g), ω(g) ⊂ Ω(g), dan O(g) ∩ Ω(g) = Θ(g).</li><li>Fungsi tak terbandingkan (incomparable): n vs n^(1 + sin n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Himpunan fungsi dengan relasi asimtotik hanya membentuk praurutan parsial (partial preorder), bukan urutan total, karena ada pasangan fungsi (f, g) di mana f ≠ O(g) sekaligus f ≠ Ω(g).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji apakah f = O(g) berlaku; jika gagal, uji f = Ω(g). 2. Ambil f(n) = n^(1 + sin n) dan g(n) = n. 3. Saat sin n mendekati +1, f(n) ≈ n² &gt; c·n (gagal O); saat sin n mendekati -1, f(n) ≈ 1 &lt; c·n (gagal Ω).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f(n) = n^(1 + sin(πn/2)) dan g(n) = n: pada n = 4k+1, f(n) = n²; pada n = 4k+3, f(n) = n⁰ = 1. Akibatnya f(n)/g(n) bergantian menjadi n (tak terbatas di atas) dan 1/n (menuju 0). Jadi f(n) bukan O(n) dan bukan Ω(n). Latihan: Periksa apakah pasangan f(n) = 2^(n·(n mod 2)) dan g(n) = 2ⁿ dapat dibandingkan secara asimtotik.</p>
<h4>Batas Cakupan</h4><p>Tak membahas teori orde parsial umum pada aljabar abstrak.</p>
<h4>Keterkaitan</h4><p>Menyintesis seluruh relasi antar-notasi di Bab 2–4 sebelum masuk ke sifat aljabar menyeluruh pada Bab 5. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Knuth, The Art of Computer Programming, Vol. 1, Ed. 3 (1997), §1.2.11.</p>
<h4>Kesalahan umum</h4><p>Berasumsi bahwa jika terbukti f(n) ≠ O(g(n)), maka otomatis pasti berlaku f(n) = Ω(g(n)).</p>
</details>
<details>
<summary><h3>E. Menghindari Perangkap Penskalaan Eksponen dan Logaritma</h3></summary>
<p><strong>Catatan:</strong> Memperlihatkan bagaimana konstanta kecil di dalam pangkat atau basis eksponen mengubah kelas o/ω/Θ secara drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menguji hubungan asimtotik pasangan fungsi eksponensial berbeda basis (2ⁿ vs 3ⁿ) dan logaritma berbeda basis (log₂ n vs log₁₀ n).</p>
<h4>Poin bahasan</h4><ul><li>Konstanta basis logaritma hanya berbeda faktor konstan: log_a n = Θ(log_b n) untuk a, b &gt; 1.</li><li>Konstanta di dalam eksponen memisahkan kelas secara ketat: 2ⁿ = o(2^(2n)) = o(4ⁿ).</li><li>Uji cepat efek penambahan suku konstan pada eksponen: 2^(n+1) = Θ(2ⁿ) namun 2^(2n) = ω(2ⁿ).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Identitas perubahan basis logaritma ialah log_a n = (log_b n)/(log_b a). Karena 1/(log_b a) ialah konstanta positif untuk a, b &gt; 1, basis logaritma tidak memengaruhi kelas Θ.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk rasio logaritma: log_a n / log_b n = 1 / log_b a = konstan ⇒ Θ. 2. Untuk rasio eksponen: aⁿ / bⁿ = (a/b)ⁿ → 0 jika a &lt; b ⇒ aⁿ = o(bⁿ). 3. Untuk pengali di eksponen: f(n) = 2^(c·n) = (2^c)ⁿ.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan 2^(n+5) dan 2ⁿ: rasionya 2^(n+5)/2ⁿ = 2⁵ = 32 (konstanta), sehingga 2^(n+5) = Θ(2ⁿ). Bandingkan 2^(2n) dan 2ⁿ: rasionya 4ⁿ/2ⁿ = 2ⁿ → ∞, sehingga 2^(2n) = ω(2ⁿ). Sedangkan log₂ n / log₁₀ n = log₂ 10 ≈ 3,3219, sehingga log₂ n = Θ(log₁₀ n). Latihan: Klasifikasikan hubungan antara 3^(n/2) dan 2ⁿ ke dalam o, Θ, atau ω.</p>
<h4>Batas Cakupan</h4><p>Tak membahas operasi logaritma iteratif log*(n) atau fungsi Ackermann terbalik (dibahas di Bab 5 dan Bab 14).</p>
<h4>Keterkaitan</h4><p>Menyiapkan kemampuan manipulasi logaritma dan eksponen untuk menyusun hierarki pertumbuhan pada Bab 5. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.3; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.7.</p>
<h4>Kesalahan umum</h4><p>Membuang faktor konstanta di dalam pangkat eksponen sehingga menganggap 2^(2n) sama kelasnya dengan 2ⁿ, atau mengira log₂(2ⁿ) = Θ(log₂ n).</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Sifat Aljabar, Dominasi Fungsi, dan Hierarki Pertumbuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum sifat relasi lima notasi asimtotik, menyusun hierarki lengkap laju pertumbuhan fungsi umum beserta aproksimasi Stirling, dan menyajikan teknik penjumlahan deret.</p>
<details>
<summary><h3>A. Sifat Transitivitas, Refleksivitas, Simetri, dan Simetri Transpos</h3></summary>
<p><strong>Catatan:</strong> Membuktikan keempat sifat aljabar dasar pada himpunan O, Ω, Θ, o, dan ω agar dapat dirangkai dalam pembuktian panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan sifat relasi mana yang berlaku untuk masing-masing dari lima notasi asimtotik dan membuktikannya.</p>
<h4>Poin bahasan</h4><ul><li>Transitivitas berlaku untuk kelima notasi (O, Ω, Θ, o, ω).</li><li>Refleksivitas berlaku hanya untuk O, Ω, dan Θ (gagal pada o dan ω).</li><li>Simetri hanya berlaku pada Θ; simetri transpos berlaku antara (O, Ω) dan antara (o, ω).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simetri transpos berarti f(n) = O(g(n)) ⇔ g(n) = Ω(f(n)), dan f(n) = o(g(n)) ⇔ g(n) = ω(f(n)). Hanya Θ yang membentuk relasi ekuivalensi (refleksif, simetris, transitif).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Transitivitas O: jika f ≤ c₁·g (n ≥ n₁) dan g ≤ c₂·h (n ≥ n₂), maka f ≤ (c₁·c₂)·h untuk n ≥ max(n₁, n₂). 2. Simetri transpos: balikkan c·g(n) ≥ f(n) menjadi (1/c)·f(n) ≤ g(n). 3. Partisi kelas ekuivalensi dibentuk oleh Θ.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui f₁(n) = 4n log n = O(n¹·⁵) dengan (c₁=4, n₁=1) dan f₂(n) = n¹·⁵ = O(n²) dengan (c₂=1, n₂=1). Dari sifat transitivitas langsung disimpulkan 4n log n = O(n²) dengan c = 4·1 = 4 dan n₀ = 1 tanpa membuktikan ulang pertidaksamaan logaritma. Latihan: Buktikan bahwa jika f = O(g) dan g = o(h), maka f = o(h).</p>
<h4>Batas Cakupan</h4><p>Tak membahas komposisi fungsi di dalam argumen fungsi, misalnya f(g(n)) vs f(h(n)).</p>
<h4>Keterkaitan</h4><p>Menyediakan aturan aljabar yang menyederhanakan pembuktian hierarki pada Subbab 5.B dan analisis loop di Bab 8. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.2; Rosen, Discrete Mathematics and Its Applications, Ed. 8 (2019), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menerapkan simetri pada Big-O (mengira n = O(n²) berarti n² = O(n)) atau menganggap f = O(f) berlaku pula untuk little-o.</p>
</details>
<details>
<summary><h3>B. Hierarki Kelas Pertumbuhan dari O(1) hingga O(n!)</h3></summary>
<p><strong>Catatan:</strong> Mengurutkan kelas-kelas kompleksitas baku dalam ilmu komputer disertai makna skala komputasi nyata pada nilai n yang terus membesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengurutkan daftar fungsi campuran berdasarkan relasi little-o secara tepat dari konstanta hingga super-eksponensial.</p>
<h4>Poin bahasan</h4><ul><li>Urutan baku: 1 ≺ log log n ≺ log n ≺ (log n)^c ≺ n^ε (0&lt;ε&lt;1) ≺ n ≺ n log n ≺ n² ≺ n³ ≺ 2ⁿ ≺ n! ≺ nⁿ.</li><li>Aturan umum dominasi: polinomial mendominasi polilogaritma, eksponensial mendominasi polinomial.</li><li>Perbandingan waktu nyata pada komputer 10⁹ operasi/detik untuk n = 10, 100, 1.000, dan 10⁶.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simbol f ≺ g bermakna f(n) = o(g(n)), yaitu g tumbuh secara ketat lebih cepat daripada f saat n → ∞.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan logaritma pada kedua fungsi jika melibatkan pangkat bertingkat (a^b vs c^d). 2. Bandingkan polilogaritma (log n)^a ≺ n^b untuk sembarang a &gt; 0, b &gt; 0. 3. Bandingkan polinomial n^b ≺ cⁿ untuk sembarang b &gt; 0, c &gt; 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada mesin berkecepatan 10⁹ operasi/detik, untuk n = 10⁶: O(log₂ n) butuh ~20 ns, O(n) butuh 1 ms, O(n log₂ n) butuh ~20 ms, sedangkan O(n²) butuh 10¹² operasi (~16,7 menit). Untuk O(2ⁿ), pada n = 50 saja sudah butuh 1,125 × 10¹⁵ operasi (~13 hari). Latihan: Urutkan enam fungsi berikut dari pertumbuhan terlambat ke tercepat: n^(1/3), (log₂ n)⁴, 2^(√(log₂ n)), n·log₂ n, (3/2)ⁿ, 1000·n.</p>
<h4>Batas Cakupan</h4><p>Pembahasan fokus pada fungsi standar algoritma; fungsi sangat lambat seperti α(n) atau log*(n) diuraikan sekilas dan diperdalam di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menjadi peta rujukan utama untuk membandingkan kinerja algoritma pada Bab 14 dan 15. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.3; Kleinberg &amp; Tardos, Algorithm Design (2005), §2.4.</p>
<h4>Kesalahan umum</h4><p>Mengira (log₂ n)¹⁰ tumbuh lebih cepat dari n^(0,01) karena pangkat 10 lebih besar dari 0,01; untuk n sangat besar n^(0,01) selalu menang.</p>
</details>
<details>
<summary><h3>C. Aproksimasi Stirling dan Analisis Pertumbuhan Faktorial log(n!)</h3></summary>
<p><strong>Catatan:</strong> Menurunkan taksiran asimtotik untuk n! dan log(n!) sebagai dasar batas bawah pengurutan perbandingan serta kombinatorika algoritmik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan log(n!) = Θ(n log n) baik memakai pengikatan deret sederhana maupun aproksimasi Stirling.</p>
<h4>Poin bahasan</h4><ul><li>Rumus aproksimasi Stirling: n! = √(2πn) · (n/e)ⁿ · (1 + Θ(1/n)).</li><li>Bukti elementer log(n!) ≤ n log n dan log(n!) ≥ (n/2) log(n/2) = Ω(n log n).</li><li>Kedudukan n! dalam hierarki pertumbuhan: 2ⁿ = o(n!) dan n! = o(nⁿ).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aproksimasi Stirling menyatakan bahwa n! ~ √(2πn)·(n/e)ⁿ saat n → ∞, sehingga log₂(n!) = n log₂ n - n log₂ e + Θ(log n) = Θ(n log n).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Batas atas: n! = 1·2·...·n ≤ nⁿ ⇒ log₂(n!) ≤ n log₂ n. 2. Batas bawah: buang paruh pertama faktor, n! ≥ (n/2)^(n/2) ⇒ log₂(n!) ≥ (n/2) log₂(n/2) = Ω(n log n). 3. Gabungkan keduanya untuk menyimpulkan log₂(n!) = Θ(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 10: 10! = 3.628.800, sedangkan rumus Stirling √(20π)·(10/e)¹⁰ ≈ 3.598.696 (galat relatif hanya 0,83%). Nilai log₂(10!) ≈ 21,79, sementara 10·log₂ 10 ≈ 33,22 dan 5·log₂ 5 ≈ 11,61. Latihan: Tunjukkan bahwa n! = ω(cⁿ) untuk sembarang konstanta c &gt; 1 memakai aproksimasi Stirling.</p>
<h4>Batas Cakupan</h4><p>Tidak menurunkan konstanta √(2π) lewat integral Gauss; fokus pada implikasi asimtotiknya.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan matematis langsung untuk pembuktian batas bawah pohon keputusan Ω(n log n) pada Bab 15. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.3; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 4.</p>
<h4>Kesalahan umum</h4><p>Mengira log(n!) tumbuh seperti O(n) atau O(log n) karena melihat simbol logaritma di depan faktorial.</p>
</details>
<details>
<summary><h3>D. Fungsi Sub-logaritmik: log log n, log*(n), dan Invers Ackermann</h3></summary>
<p><strong>Catatan:</strong> Mengenalkan fungsi pertumbuhan ultra-lambat yang sering muncul pada algoritma pencarian interpolasi, struktur data van Emde Boas, dan Union-Find.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung nilai log*(n) untuk masukan berskala astronomis dan membedakan pertumbuhannya dari O(1) dan O(log n).</p>
<h4>Poin bahasan</h4><ul><li>Definisi log*(n) (iterated logarithm): banyaknya penerapan log₂ hingga hasil ≤ 1.</li><li>Pertumbuhan log log n pada pencarian interpolasi terurut seragam dan pohon van Emde Boas.</li><li>Konsep invers Ackermann α(n) yang nilainya ≤ 4 untuk semua n ≤ 2^(65536).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Logaritma iteratif didefinisikan secara rekursif: log*(n) = 0 jika n ≤ 1, dan log*(n) = 1 + log*(log₂ n) jika n &gt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi log*(n) dengan menghitung menara pangkat 2: 2⁰=1, 2¹=2, 2²=4, 2⁴=16, 2¹⁶=65.536, 2⁶⁵⁵³⁶. 2. Bandingkan posisi n di antara batas menara pangkat untuk menentukan nilai bulat log*(n). 3. Urutan pertumbuhan: 1 ≺ α(n) ≺ log*(n) ≺ log log n ≺ log n.</p>
<h4>Contoh &amp; latihan</h4><p>Hitung log*(65.536): log₂(65536) = 16 (1); log₂(16) = 4 (2); log₂(4) = 2 (3); log₂(2) = 1 (4), jadi log*(65.536) = 4. Untuk n = 10⁸⁰ (perkiraan jumlah atom di alam semesta teramati, di bawah 2⁶⁵⁵³⁶), log*(10⁸⁰) = 5. Latihan: Hitung nilai pasti log*(20.000) dan bandingkan dengan ⌊log₂(log₂ 20.000)⌋.</p>
<h4>Batas Cakupan</h4><p>Tak membahas konstruksi formal fungsi Ackermann dua variabel A(m, n) maupun pembuktian tarif teramortisasi Union-Find (diringkas di Bab 14).</p>
<h4>Keterkaitan</h4><p>Melengkapi ujung kiri hierarki Subbab 5.B dan digunakan pada analisis Union-Find di Bab 14 serta Interpolation Search di Bab 15. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.3; Erickson, Algorithms (2019), §1.1.</p>
<h4>Kesalahan umum</h4><p>Menyamakan O(log*(n)) atau O(α(n)) secara teoretis dengan O(1) konstan; secara asimtotik keduanya tetap menuju tak hingga meski amat lambat.</p>
</details>
<details>
<summary><h3>E. Teknik Penjumlahan Deret dalam Analisis Kompleksitas</h3></summary>
<p><strong>Catatan:</strong> Menyajikan empat teknik baku (deret aritmetika, geometri, harmonik, dan batas integral) untuk menyederhanakan sigma ∑ yang muncul dari loop dan rekursi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengubah penjumlahan deret aritmetika, geometri, harmonik, dan polinomial pangkat k ke dalam bentuk tertutup Θ yang tepat.</p>
<h4>Poin bahasan</h4><ul><li>Deret aritmetika ∑_{i=1}^{n} i = n(n+1)/2 = Θ(n²) dan deret pangkat ∑_{i=1}^{n} i^k = Θ(n^(k+1)).</li><li>Deret geometri ∑_{i=0}^{n} r^i: konvergen Θ(1) jika 0 &lt; r &lt; 1, Θ(n) jika r = 1, dan Θ(rⁿ) jika r &gt; 1.</li><li>Deret harmonik H_n = ∑_{i=1}^{n} 1/i = ln n + γ + O(1/n) = Θ(log n) melalui batas integral.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk fungsi monoton naik f(x), berlaku batas integral ∫_{m-1}^{n} f(x) dx ≤ ∑_{k=m}^{n} f(k) ≤ ∫_{m}^{n+1} f(x) dx; untuk fungsi monoton turun, arah ketaksamaan dibalik.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kenali pola deret: beda tetap (aritmetika), rasio tetap r (geometri), atau pecahan 1/i (harmonik). 2. Untuk deret geometri dengan r &gt; 1, suku terakhir mendominasi total deret; untuk r &lt; 1, suku pertama mendominasi. 3. Untuk bentuk lain ∑ f(k), apit dengan integral ∫ f(x) dx.</p>
<h4>Contoh &amp; latihan</h4><p>Tentukan Θ dari S(n) = ∑_{i=0}^{⌊log₂ n⌋} (n / 2^i). Keluarkan n sebagai faktor: S(n) = n · ∑_{i=0}^{⌊log₂ n⌋} (1/2)^i. Karena r = 1/2 &lt; 1, deret geometri tersebut bernilai antara 1 dan 2, sehingga S(n) = Θ(n). Sebaliknya untuk ∑_{i=1}^{n} 1/i, integral ∫₁ⁿ (1/x) dx = ln n memberi batas Θ(log n). Latihan: Tentukan orde Θ dari ∑_{i=1}^{n} i·2^i memakai metode geser-kurangi atau integral.</p>
<h4>Batas Cakupan</h4><p>Fokus pada deret hingga yang muncul langsung dalam analisis loop (Bab 8) dan pohon rekursi (Bab 10).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dengan peralatan aljabar sigma yang esensial untuk analisis kasus rata-rata (Bab 6) dan struktur kontrol iteratif (Bab 8). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), Lampiran A.1–A.2; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mengira deret geometri naik ∑_{i=0}^{k} 2^i sama dengan Θ(k·2^k) padahal nilainya ialah 2^(k+1) - 1 = Θ(2^k).</p>
</details>
<details>
<summary><h3>F. Penjumlahan Deret Bersarang pada Pohon Rekursi dan Pengurutan</h3></summary>
<p><strong>Catatan:</strong> Melatih teknik menyederhanakan penjumlahan bertingkat ∑∑ yang memadukan suku logaritmik dan geometrik dari analisis pohon serta pengurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi deret campuran ∑ i·(1/2)^i dan ∑ log₂ i menjadi bentuk tertutup Θ(1) maupun Θ(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Deret aritmetika-geometri tak hingga ∑_{i=1}^{∞} i·x^i = x/(1-x)² untuk |x| &lt; 1 (bernilai 2 saat x = 1/2).</li><li>Penjumlahan logaritma ∑_{i=1}^{n} log₂ i = log₂(n!) = Θ(n log n).</li><li>Teknik penukaran urutan penjumlahan (Fubini) untuk menyederhanakan sigma ganda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Deret aritmetika-geometri ialah penjumlahan suku berbentuk (a + i·d)·r^i yang konvergen ke nilai konstan apabila |r| &lt; 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk S = ∑_{i=0}^{∞} i·r^i (|r| &lt; 1), hitung S - r·S untuk menurunkan S = r/(1-r)². 2. Untuk ∑_{i=1}^{n} log₂ i, ubah menjadi log₂(∏ i) = log₂(n!) = Θ(n log n). 3. Terapkan batas atas integral bila suku berpola i^k / 2^i.</p>
<h4>Contoh &amp; latihan</h4><p>Pada analisis waktu rata-rata kedalaman pohon biner acak atau build-heap, muncul deret S = ∑_{i=1}^{∞} i/2^i = 1/2 + 2/4 + 3/8 + 4/16 + ...; dengan x = 1/2, S = (1/2)/(1 - 1/2)² = 2. Untuk ∑_{i=1}^{16} log₂ i = log₂(16!) ≈ 44,25, yang berada di antara 8·log₂ 8 = 24 dan 16·log₂ 16 = 64. Latihan: Hitung nilai eksak deret tak hingga ∑_{i=1}^{∞} i / 3^i memakai rumus x/(1-x)².</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup deret berhingga dan tak hingga elementer; fungsi pembangkit (generating functions) lanjutan dibahas pada literatur kombinatorika analitik.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 5.E dan dipakai langsung untuk membuktikan Build-Heap Θ(n) di Bab 14.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), Lampiran A.1; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mengira ∑_{i=1}^{n} log₂ i bernilai Θ(n) karena tiap suku log₂ i terlihat jauh lebih kecil daripada n.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Analisis Kasus Terbaik, Terburuk, dan Rata-Rata</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan dimensi kasus masukan (best, worst, average) dari dimensi notasi asimtotik (O, Ω, Θ), lengkap dengan analisis probabilistik variabel acak indikator.</p>
<details>
<summary><h3>A. Definisi Formal Best-Case, Worst-Case, dan Average-Case</h3></summary>
<p><strong>Catatan:</strong> Merumuskan fungsi waktu pada seluruh himpunan masukan I_n berukuran n melalui operator min, max, dan ekspektasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan definisi T_best(n), T_worst(n), dan T_avg(n) serta mengidentifikasi masukan ekstremnya pada suatu algoritma.</p>
<h4>Poin bahasan</h4><ul><li>T_worst(n) = max_{x ∈ I_n} t(x) dan T_best(n) = min_{x ∈ I_n} t(x).</li><li>T_avg(n) = ∑_{x ∈ I_n} P(x) · t(x) bergantung pada distribusi probabilitas masukan P(x).</li><li>Alasan rekayasa perangkat lunak memprioritaskan garansi T_worst(n) dalam kontrak sistem.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk himpunan seluruh masukan valid I_n berukuran n dengan fungsi biaya t(x), kompleksitas terburuk ialah nilai maksimum t(x) di I_n, terbaik ialah nilai minimum, dan rata-rata ialah nilai harapan matematis E[t(X)].</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan ruang masukan I_n untuk ukuran n. 2. Identifikasi konfigurasi x_min yang meminimalkan langkah dan x_max yang memaksimalkannya. 3. Nyatakan masing-masing T_best(n) dan T_worst(n) memakai notasi ketat Θ.</p>
<h4>Contoh &amp; latihan</h4><p>Pada fungsi pembanding kesamaan dua larik A[1..n] dan B[1..n] yang langsung berhenti saat menemukan elemen berbeda: jika A[1] ≠ B[1], fungsi berhenti dalam 1 perbandingan sehingga T_best(n) = Θ(1); jika seluruh elemen identik, seluruh n indeks diperiksa sehingga T_worst(n) = Θ(n). Latihan: Tentukan masukan x_min dan x_max beserta orde Θ untuk algoritma pengecekan apakah sebuah larik sudah terurut menaik.</p>
<h4>Batas Cakupan</h4><p>Tak membahas kompleksitas teramortisasi (yang menghitung rata-rata atas urutan operasi terburuk, dibahas di Bab 12–13).</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan notasi Θ dari Bab 3 pada skenario masukan dan menjadi pengantar analisis probabilistik di Subbab 6.B–6.D. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.1.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan simbol Ω untuk best-case dan O untuk worst-case seolah keduanya ialah pasangan definisi yang sama.</p>
</details>
<details>
<summary><h3>B. Analisis Kasus Rata-Rata Pencarian Linear dengan Distribusi Probabilitas</h3></summary>
<p><strong>Catatan:</strong> Menghitung ekspektasi langkah pencarian linear baik saat elemen target pasti ditemukan maupun saat peluang keberadaannya p ∈ [0, 1].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan rumus jumlah perbandingan rata-rata pencarian linear untuk peluang temuan seragam dan peluang ketidakhadiran p.</p>
<h4>Poin bahasan</h4><ul><li>Kasus target pasti ada dengan posisi seragam 1/n: E[C] = (n+1)/2 = Θ(n).</li><li>Kasus target hadir dengan probabilitas p dan absen dengan probabilitas (1-p).</li><li>Sensitivitas T_avg(n) terhadap distribusi tidak seragam (hukum Zipf / 80-20).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Variabel acak X menyatakan jumlah perbandingan hingga pencarian linear berhenti. Nilai harapannya ialah E[X] = ∑_{k=1}^{n} k · P(X = k) + n · P(tidak ditemukan).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Misalkan peluang target ada di larik ialah p, dan peluang tiap posisi 1..n sama besar yaitu p/n. 2. Hitung E[X] = ∑_{k=1}^{n} k·(p/n) + n·(1-p) = p·(n+1)/2 + n·(1-p). 3. Sederhanakan: untuk p = 1 didapat (n+1)/2; untuk p = 1/2 didapat (3n+1)/4.</p>
<h4>Contoh &amp; latihan</h4><p>Pada larik berukuran n = 1.000 dengan peluang target ditemukan p = 0,6 (tersebar merata di tiap posisi) dan peluang gagal 0,4: rata-rata perbandingan E[X] = 0,6·(1001)/2 + 0,4·1000 = 300,3 + 400 = 700,3 perbandingan. Meskipun lebih kecil dari 1.000, pertumbuhannya tetap Θ(n). Latihan: Hitung E[X] bila 80% pencarian selalu menargetkan 10 elemen pertama pada larik berukuran n = 1.000 (dengan p = 1).</p>
<h4>Batas Cakupan</h4><p>Tak membahas struktur pencarian berbasis hashing atau pohon biner seimbang (dibahas di Bab 14 dan 15).</p>
<h4>Keterkaitan</h4><p>Menerapkan deret aritmetika Bab 5.E dan menyiapkan metode variabel acak indikator di Subbab 6.C. Sumber: Rosen, Discrete Mathematics and Its Applications, Ed. 8 (2019), §3.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §5.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan rata-rata pencarian linear ialah (n+1)/2 tanpa memperhitungkan kemungkinan elemen target tidak ada di dalam larik.</p>
</details>
<details>
<summary><h3>C. Variabel Acak Indikator dan Analisis Rata-Rata Insertion Sort</h3></summary>
<p><strong>Catatan:</strong> Mengenalkan alat probabilitas paling ampuh dalam analisis algoritma (linearitas ekspektasi dan variabel indikator) untuk menghitung jumlah inversi rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memakai variabel acak indikator I_{i,j} untuk membuktikan bahwa jumlah inversi rata-rata pada permutasi acak ialah n(n-1)/4.</p>
<h4>Poin bahasan</h4><ul><li>Definisi variabel indikator I_{i,j} = 1 jika (A[i] &gt; A[j]) untuk i &lt; j, dan 0 jika sebaliknya.</li><li>Sifat linearitas ekspektasi E[∑ X_k] = ∑ E[X_k] tanpa menuntut independensi antar-pasangan.</li><li>Hubungan langsung antara jumlah pergeseran Insertion Sort dan total inversi larik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Inversi dalam larik A[1..n] ialah pasangan indeks (i, j) dengan i &lt; j dan A[i] &gt; A[j]. Variabel acak indikator I(E) bernilai 1 bila kejadian E terjadi dan 0 bila tidak, sehingga E[I(E)] = P(E).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Nyatakan total inversi X = ∑_{1≤i&lt;j≤n} I_{i,j}. 2. Pada permutasi acak seragam, peluang A[i] &gt; A[j] ialah tepat 1/2, sehingga E[I_{i,j}] = 1/2. 3. Terapkan linearitas ekspektasi: E[X] = C(n, 2) · (1/2) = n(n-1)/4 = Θ(n²).</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 100 elemen dalam urutan acak seragam, terdapat C(100, 2) = 4.950 pasangan indeks. Ekspektasi jumlah inversinya ialah 4.950 / 2 = 2.475 pergeseran, hampir separuh dari kasus terburuk terurut terbalik (4.950 inversi). Karena 2.475 dan 4.950 sama-sama kuadratik, rata-rata Insertion Sort tetap Θ(n²). Latihan: Hitung jumlah inversi eksak pada larik [5, 2, 4, 1, 3] lalu bandingkan dengan nilai rata-rata n(n-1)/4 untuk n = 5.</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis rata-rata Insertion Sort; analisis rata-rata Quicksort dibahas pada Bab 15.</p>
<h4>Keterkaitan</h4><p>Menjembatani probabilitas diskret ke analisis algoritma pengurutan di Bab 15 tanpa perlu memperhitungkan kovariansi pasangan inversi. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §5.2; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 6.</p>
<h4>Kesalahan umum</h4><p>Berpikir bahwa linearitas ekspektasi tidak berlaku pada pasangan (A[i], A[j]) dan (A[j], A[k]) karena ketiganya saling bergantung secara statistik.</p>
</details>
<details>
<summary><h3>D. Perangkap Asumsi Distribusi Seragam dan Pergeseran Ekspektasi via Pengacakan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan risiko ketergantungan kasus rata-rata pada asumsi masukan dunia nyata dan bagaimana pengacakan internal (randomized algorithms) menjamin kinerja ekspektasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan analisis average-case (bergantung masukan eksternal) dengan analisis expected-time algoritma teracak (bergantung koin acak internal).</p>
<h4>Poin bahasan</h4><ul><li>Kegagalan asumsi seragam: data dunia nyata sering hampir terurut, memiliki banyak duplikat, atau dimanipulasi penyerang.</li><li>Prinsip algoritma teracak: mengacak urutan atau memilih pivot acak memindahkan sumber probabilitas ke dalam algoritma.</li><li>Perbedaan istilah average-case vs expected running time.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas rata-rata (average-case) menghitung ekspektasi atas distribusi masukan luar, sedangkan waktu harapan (expected running time) menghitung ekspektasi atas pilihan acak internal algoritma pada masukan terburuk sekali pun.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi masukan terburuk x_adv yang sengaja disusun penyerang (misal larik terurut terbalik). 2. Tambahkan langkah pengacakan acak seragam (misal Fisher-Yates shuffle O(n) atau pivot acak). 3. Hitung ekspektasi E_acak[T(x_adv, R)] yang tetap efisien bagi semua x_adv.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pencarian tabel hash sederhana tanpa pengacakan fungsi hash, penyerang dapat memasukkan n kunci yang semuanya bertabrakan ke satu slot sehingga setiap pencarian memakan Θ(n). Dengan pengacakan fungsi hash (universal hashing), waktu harapan tiap pencarian turun menjadi Θ(1) untuk sembarang himpunan kunci masukan. Latihan: Jelaskan mengapa Insertion Sort tetap cepat pada data sensor 'hampir terurut' yang hanya berjarak maksimal k posisi dari tempat benarnya (k-sorted array).</p>
<h4>Batas Cakupan</h4><p>Tidak merancang algoritma acak penuh seperti Karger Min-Cut atau Miller-Rabin; fokus pada dampak probabilitas atas jaminan kompleksitas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan analisis probabilistik Subbab 6.C ke penerapan hash table di Bab 14 dan Quicksort teracak di Bab 15. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §5.3; Kleinberg &amp; Tardos, Algorithm Design (2005), §13.5.</p>
<h4>Kesalahan umum</h4><p>Menyebut Quicksort selalu berjalan O(n log n) pada 'kasus nyata' tanpa pengacakan pivot, padahal data terurut dari basis data langsung memicu O(n²).</p>
</details>
<details>
<summary><h3>E. Analisis Kasus pada Algoritma Output-Sensitive dan Early-Exit</h3></summary>
<p><strong>Catatan:</strong> Membahas kelas algoritma yang kompleksitasnya tidak hanya ditentukan ukuran masukan n, tetapi juga oleh ukuran keluaran k atau kondisi berhenti dini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan kompleksitas output-sensitive dalam dua parameter (n, k) serta menganalisis dampak mekanisme early-exit pada best-case.</p>
<h4>Poin bahasan</h4><ul><li>Konsep algoritma output-sensitive: contoh Jarvis March O(n·h) vs Graham Scan O(n log n).</li><li>Analisis mekanisme early-exit pada Bubble Sort (bendera swapped) dan pengecekan graf/larik.</li><li>Menentukan batas ketika k bernilai kecil vs ketika k = Θ(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma output-sensitive ialah algoritma yang waktu eksekusinya bergantung pada ukuran masukan n sekaligus ukuran keluaran k (atau parameter keluaran h), biasanya ditulis sebagai O(f(n, k)).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pisahkan biaya pra-pemrosesan f_pre(n) dan biaya per item keluaran f_out(n, k). 2. Periksa batas bawah dan atas k (misal 1 ≤ k ≤ n). 3. Bandingkan T(n, k) dengan algoritma konvensional T(n) untuk menentukan nilai ambang k.</p>
<h4>Contoh &amp; latihan</h4><p>Algoritma seleksi k elemen terkecil dari n data memakai Min-Heap memakan waktu O(n + k log n) (dengan build-heap O(n) dan k kali ekstraksi O(log n)). Jika k = 5 dan n = 10⁶, biayanya didominasi O(n) (~10⁶ langkah), jauh lebih cepat daripada mengurutkan penuh O(n log n) (~2×10⁷ langkah). Namun jika k = n, biayanya menjadi O(n log n). Latihan: Untuk Bubble Sort dengan flag swapped, hitung jumlah perbandingan tepat pada masukan [1, 2, 3, 4, 5] dan [2, 1, 3, 4, 5].</p>
<h4>Batas Cakupan</h4><p>Tak membahas detail algoritma geometri komputasi secara penuh; fokus pada pemodelan dua parameter (n, k).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dengan memperluas konsep skenario masukan ke skenario keluaran, serta mengantar analisis ruang tambahan di Bab 7. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan parameter k pada analisis output-sensitive sehingga menyimpulkan algoritma O(n·k) selalu lebih lambat atau selalu linear.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Kompleksitas Ruang (Space Complexity) dan Auxiliary Space</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan dimensi memori dari dimensi waktu dengan membedakan total space dan auxiliary space, menghitung kedalaman tumpukan panggilan rekursi, serta menganalisis tukar-menukar ruang-waktu.</p>
<details>
<summary><h3>A. Total Space vs Auxiliary Space dan Definisi Algoritma In-Place</h3></summary>
<p><strong>Catatan:</strong> Membedakan ruang memori yang dipakai oleh masukan asli dengan ruang memori tambahan yang dialokasikan selama eksekusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memisahkan total space dan auxiliary space pada sebuah algoritma serta menentukan apakah algoritma tersebut memenuhi syarat in-place.</p>
<h4>Poin bahasan</h4><ul><li>Total Space = Ruang Masukan + Auxiliary Space (ruang sementara/tambahan).</li><li>Definisi ketat in-place: auxiliary space O(1), dan definisi longgar O(log n) untuk stack rekursi.</li><li>Contoh nyata: Merge Sort butuh O(n) auxiliary space sedangkan Heapsort hanya O(1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Auxiliary space S_aux(n) ialah memori kerja tambahan yang dialokasikan di luar penyimpan data masukan (dan keluaran yang diwajibkan). Algoritma disebut in-place murni bila S_aux(n) = O(1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung ukuran struktur data masukan S_in(n) (misal n elemen = Θ(n)). 2. Hitung seluruh alokasi larik sementara, variabel lokal, dan frame tumpukan rekursi S_aux(n). 3. Laporkan S_aux(n) secara terpisah dari S_total(n) = S_in(n) + S_aux(n).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk membalik urutan larik A[0..n-1]: pendekatan membuat larik baru B berukuran n memakan S_aux = Θ(n) dan S_total = Θ(n). Pendekatan dua penunjuk (kiri = 0, kanan = n-1) menukar elemen langsung memakai 1 variabel temp, sehingga S_aux = Θ(1) walaupun S_total tetap Θ(n). Latihan: Hitung S_in, S_aux, dan S_total untuk perkalian dua matriks n × n yang memberi matriks ketiga C berukuran n × n.</p>
<h4>Batas Cakupan</h4><p>Tak membahas penghitungan ruang pada level byte alokasi bahasa tertentu (dibahas pada Subbab 7.E dan Bab 17).</p>
<h4>Keterkaitan</h4><p>Melengkapi analisis waktu Bab 1–6 dengan dimensi ruang dan menjadi dasar analisis tumpukan rekursi pada Subbab 7.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §2.1; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.4.</p>
<h4>Kesalahan umum</h4><p>Menyebut algoritma penjumlahan elemen larik memakai ruang O(n) padahal ruang tambahannya (auxiliary space) hanya O(1).</p>
</details>
<details>
<summary><h3>B. Menghitung Kompleksitas Ruang Tumpukan Panggilan Rekursif</h3></summary>
<p><strong>Catatan:</strong> Mengurai cara setiap pemanggilan rekursif yang belum selesai menahan satu frame memori di call stack hingga titik balik tercapai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan kompleksitas ruang tumpukan rekursif dari kedalaman maksimum pohon panggilan, bukan dari jumlah total panggilan.</p>
<h4>Poin bahasan</h4><ul><li>Prinsip kedalaman maksimum: hanya jalur aktif dari akar hingga daun saat ini yang berada di stack.</li><li>Perbandingan: rekursi Fibonacci naif memakan O(φⁿ) waktu tetapi hanya O(n) ruang stack.</li><li>Rekursi biner seimbang (Binary Search / Merge Sort) memakan O(log n) ruang stack.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas ruang call stack S_stack(n) sama dengan kedalaman maksimum D_max pohon rekursi dikalikan ukuran satu activation frame O(1) (atau ukuran variabel lokal per frame).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar jalur terdalam dari akar pohon rekursi ke kasus dasar. 2. Hitung panjang jalur D_max (misal n untuk T(n-1), log₂ n untuk T(n/2)). 3. Kalikan D_max dengan memori lokal per panggilan: S_stack(n) = Θ(D_max · S_frame).</p>
<h4>Contoh &amp; latihan</h4><p>Pada fungsi rekursif faktorial(n) yang memanggil faktorial(n-1), terdapat n+1 frame aktif serentak di stack sebelum faktorial(0) kembali, sehingga S_stack = Θ(n). Sebaliknya pada binary_search(A, low, high), setiap langkah membelah rentang menjadi dua, sehingga kedalaman maksimum hanya ⌊log₂ n⌋ + 1 frame dan S_stack = Θ(log n). Latihan: Tentukan S_stack(n) jika setiap pemanggilan rekursif dengan ukuran n juga mengalokasikan larik lokal berukuran n pada rekurensi T(n) = T(n/2) + O(n).</p>
<h4>Batas Cakupan</h4><p>Tak membahas teknik optimasi tail-call elimination oleh kompiler (diringkas pada Subbab 7.C).</p>
<h4>Keterkaitan</h4><p>Menjembatani konsep ruang Subbab 7.A ke pemodelan rekurensi pada Bab 9–10. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.6; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.3.</p>
<h4>Kesalahan umum</h4><p>Menyamakan jumlah total simpul pohon rekursi (misal 2ⁿ simpul pada Fibonacci) dengan penggunaan ruang memori, padahal stack melepaskan frame setiap kali cabang selesai.</p>
</details>
<details>
<summary><h3>C. Rekursi Ekor (Tail Recursion) dan Konversi ke Iterasi O(1) Ruang</h3></summary>
<p><strong>Catatan:</strong> Memperlihatkan bagaimana posisi panggilan rekursif sebagai instruksi terakhir memungkinkan penimpaan frame stack menjadi ruang konstan O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali tail recursion, mengubah rekursi biasa menjadi tail-recursive dengan akumulator, serta mengonversinya menjadi loop iteratif beruang O(1).</p>
<h4>Poin bahasan</h4><ul><li>Syarat tail recursion: panggilan rekursif adalah operasi terakhir tanpa perhitungan tertunda setelahnya.</li><li>Teknik parameter akumulator untuk mengubah faktorial atau Fibonacci ke bentuk ekor.</li><li>Catatan praktis: C/C++/Scheme mendukung TCO, sedangkan Python dan Java tidak menjamin TCO.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tail-Call Optimization (TCO) ialah optimasi kompiler yang mengganti instruksi call-and-return pada panggilan ekor dengan lompatan (jump) langsung memakai frame stack yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah hasil panggilan rekursif langsung dikembalikan tanpa operator tambahan. 2. Jika belum, tambahkan parameter akumulator acc untuk membawa hasil antara ke bawah. 3. Ganti panggilan ekor dengan loop while yang memperbarui parameter secara in-place sehingga S_aux = Θ(1).</p>
<h4>Contoh &amp; latihan</h4><p>Fungsi faktorial(n) = n * faktorial(n-1) bukan tail-recursive karena perkalian n masih tertunda. Dengan akumulator: fact_tail(n, acc) = acc jika n≤1, atau fact_tail(n-1, n*acc). Dalam bahasa dengan TCO, ruang stack turun dari Θ(n) menjadi Θ(1); dalam Python, menulisnya sebagai loop while n &gt; 1 menjamin ruang Θ(1) tanpa risiko StackOverflow pada n = 10⁵. Latihan: Ubah fungsi rekursif pembalik string menjadi bentuk tail-recursive dengan akumulator lalu ke loop O(1).</p>
<h4>Batas Cakupan</h4><p>Tak membahas implementasi stack eksplisit untuk simulasi DFS atau Tree Traversal umum (dibahas pada Buku 11).</p>
<h4>Keterkaitan</h4><p>Menuntaskan pembahasan ruang stack Subbab 7.B dan langsung relevan bagi optimasi wawancara di Bab 18. Sumber: Abelson, Sussman, &amp; Sussman, Structure and Interpretation of Computer Programs, Ed. 2 (1996), §1.2.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §7.1 (Latihan Quicksort Tail-Recursive).</p>
<h4>Kesalahan umum</h4><p>Mengira Python atau Java otomatis melakukan Tail-Call Optimization sehingga menulis rekursi ekor untuk n = 10⁶ dan tetap mengalami stack overflow.</p>
</details>
<details>
<summary><h3>D. Tukar-Menukar Ruang dan Waktu (Space-Time Tradeoff)</h3></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana penambahan memori O(n) atau O(k) berupa tabel pencarian maupun memoization dapat memangkas kompleksitas waktu secara drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi rasio keuntungan waktu vs biaya ruang pada teknik lookup table, caching hasil, dan penghitungan frekuensi.</p>
<h4>Poin bahasan</h4><ul><li>Reduksi waktu O(n²) ke O(n) dengan menaikkan ruang O(1) ke O(n) pada masalah Two-Sum memakai Hash Set.</li><li>Tabel pencarian pra-komputasi (precomputation table) untuk kueri berulang O(1).</li><li>Batas fisik: kapan memori O(n²) atau O(2ⁿ) memicu kehabisan RAM lebih dulu sebelum waktu habis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Space-Time Tradeoff ialah prinsip desain di mana konsumsi waktu T(n) dikurangi dengan meningkatkan konsumsi ruang S(n), atau sebaliknya mengurangi S(n) dengan menghitung ulang nilai secara berkala.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur pasangan biaya awal (T₁(n), S₁(n)). 2. Rancang struktur indeks/cache berbiaya ruang S₂(n) dan hitung waktu barunya T₂(n). 3. Verifikasi apakah S₂(n) masih masuk batas kapasitas RAM target (misal untuk n = 10⁷ integer 64-bit butuh ~80 MB).</p>
<h4>Contoh &amp; latihan</h4><p>Masalah mencari dua elemen berjumlah target S pada larik tak terurut berukuran n = 10⁵: metode dua loop memakai T = Θ(n²) (~10¹⁰ operasi, ~10 detik) dan S_aux = Θ(1); metode Hash Set menyimpan elemen yang sudah lewat memakai T = Θ(n) (~10⁵ operasi, ~2 ms) dengan S_aux = Θ(n) (~3,2 MB). Latihan: Analisis trade-off ruang-waktu antara menyimpan tabel jumlah prefiks (prefix sum) O(n) untuk kueri rentang vs menghitung ulang tiap kueri.</p>
<h4>Batas Cakupan</h4><p>Tak membahas perancangan DP memoization/tabulasi lengkap (cakupan penuh ada di Buku 08).</p>
<h4>Keterkaitan</h4><p>Menghubungkan dimensi ruang Bab 7 dengan struktur Hash Table pada Bab 14 dan pola wawancara Bab 18. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.4; Kleinberg &amp; Tardos, Algorithm Design (2005), §2.4.</p>
<h4>Kesalahan umum</h4><p>Membuat tabel memoization berukuran O(n²) untuk n = 10⁶ sehingga membutuhkan terabyte RAM yang mustahil dialokasikan.</p>
</details>
<details>
<summary><h3>E. Menghitung Overhead Memori Nyata pada Objek dan Struktur Terkait</h3></summary>
<p><strong>Catatan:</strong> Memperhitungkan biaya tersembunyi pointer, header objek, dan padding penyelarasan memori pada struktur data dinamis dibanding larik kontigu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menaksir ukuran memori nyata (dalam byte) dari simpul Linked List, Binary Tree, dan larik primitif pada arsitektur 64-bit.</p>
<h4>Poin bahasan</h4><ul><li>Ukuran pointer 8 byte pada sistem 64-bit serta header objek (16 byte di JVM, 56+ byte PyObject di Python).</li><li>Perbandingan efisiensi ruang: larik int32 (4n byte) vs Doubly Linked List (24n byte di C, &gt; 64n byte di bahasa terkelola).</li><li>Implikasi asimtotik sama-sama Θ(n) namun faktor konstanta memori berbeda 6–15 kali lipat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Overhead memori struktur data ialah rasio antara total byte aktual yang dialokasikan (termasuk pointer, metadata tipe, dan padding penyelarasan 8-byte) atas byte payload data murni.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung ukuran tiap field data dan pointer (8 byte pada 64-bit). 2. Bulatkan ukuran simpul ke kelipatan 8 atau 16 byte terdekat sesuai aturan alignment. 3. Kalikan dengan n dan tambahkan overhead header objek/kontainer.</p>
<h4>Contoh &amp; latihan</h4><p>Menyimpan n = 10⁶ bilangan 32-bit: larik C `int[10⁶]` memakan 4 MB (4 byte/elemen). Doubly Linked List di C dengan `int val` (4B + 4B padding) + 2 pointer (`next`, `prev` masing-masing 8B) memakan 24 byte per simpul + overhead allocator (~8B) = ~32 MB, yaitu 8× lebih boros meski keduanya O(n) ruang. Latihan: Taksir total byte memori untuk pohon biner penuh dengan 1 juta simpul di mana tiap simpul menyimpan `double` (8B) dan dua pointer anak pada sistem 64-bit.</p>
<h4>Batas Cakupan</h4><p>Pembahasan alokasi cache line (64 byte) dan spatial locality diteruskan secara khusus di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dengan jembatan realistis antara kompleksitas ruang teoretis dan rekayasa memori praktis Bab 14 serta Bab 17. Sumber: Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.4; Bryant &amp; O'Hallaron, Computer Systems: A Programmer's Perspective, Ed. 3 (2015), §9.9.</p>
<h4>Kesalahan umum</h4><p>Mengira dua struktur data yang sama-sama O(n) ruang memakan kapasitas RAM yang sebanding saat menyimpan puluhan juta elemen.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Analisis Kompleksitas Struktur Kontrol Iteratif</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik penghitungan eksak jumlah iterasi untuk berbagai pola loop (aritmetika, geometri, segitiga, multi-variabel, harmonik) dan struktur percabangan.</p>
<details>
<summary><h3>A. Loop Tunggal Langkah Aritmetika dan Geometri</h3></summary>
<p><strong>Catatan:</strong> Menganalisis loop dengan kenaikan penjumlahan konstan (i += k) melawan kenaikan perkalian konstan (i *= k atau i /= k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan jumlah iterasi eksak dan kelas Θ untuk loop tunggal berlangkah aritmetika maupun geometri.</p>
<h4>Poin bahasan</h4><ul><li>Loop aritmetika `for (i = 0; i &lt; n; i += c)`: jumlah iterasi ⌈n/c⌉ = Θ(n).</li><li>Loop geometri naik `for (i = 1; i &lt; n; i *= c)` (c &gt; 1): nilai ke-k adalah c^k, berhenti saat c^k ≥ n ⇒ k = ⌈log_c n⌉ = Θ(log n).</li><li>Loop geometri turun `while (n &gt; 0) n /= c`: identik menghasilkan Θ(log n) iterasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Loop geometri ialah struktur pengulangan di mana variabel kontrol berubah oleh faktor pengali atau pembagi konstan c &gt; 1 pada setiap iterasi, memberi barisan nilai eksponensial.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Nyatakan nilai variabel kontrol i sebagai fungsi dari nomor iterasi k (mulai k = 0). 2. Tetapkan syarat berhenti i_k ≥ n (atau ≤ 1). 3. Selesaikan persamaan atas k dan nyatakan dalam Θ.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk loop `i = 1; while (i &lt; n) { sum += i; i *= 3; }` dengan n = 100: nilai i berturut-turut ialah 1, 3, 9, 27, 81, lalu 243 ≥ 100 (berhenti). Terjadi tepat ⌈log₃ 100⌉ = 5 iterasi. Untuk sembarang n, total iterasinya Θ(log₃ n) = Θ(log n). Latihan: Tentukan jumlah iterasi eksak dan kelas Θ dari `i = 2; while (i &lt; n) { i = i * i; }` (kuadrat berulang) untuk n = 256 dan n umum.</p>
<h4>Batas Cakupan</h4><p>Fokus pada loop tunggal tanpa batas dalam yang bergantung pada variabel luar; loop bersarang dibahas di Subbab 8.B dan 8.C.</p>
<h4>Keterkaitan</h4><p>Menerapkan sifat logaritma Bab 4.E pada kode nyata dan mendasari analisis loop bersarang di Subbab 8.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §2.2; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.5.</p>
<h4>Kesalahan umum</h4><p>Mengira loop `for (i = 0; i &lt; n; i += 2)` berkompleksitas O(n/2) alih-alih menyederhanakan konstanta menjadi Θ(n), atau lupa syarat i awal &gt; 0 pada loop perkalian (jika i = 0, terjadi infinite loop).</p>
</details>
<details>
<summary><h3>B. Loop Bersarang Independen vs Dependen (Pola Segitiga)</h3></summary>
<p><strong>Catatan:</strong> Membedakan loop bersarang dengan batas konstan/independen dari loop bersarang yang batas dalamnya bergantung pada indeks loop luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengevaluasi penjumlahan ganda ∑∑ untuk loop bersarang persegi panjang Θ(n·m) maupun segitiga Θ(n²).</p>
<h4>Poin bahasan</h4><ul><li>Loop bersarang independen: perkalian langsung batas luar dan dalam, Θ(n·m) atau Θ(n²).</li><li>Loop segitiga atas/bawah `for i=1..n: for j=1..i`: total iterasi ∑_{i=1}^{n} i = n(n+1)/2 = Θ(n²).</li><li>Pola tiga tingkat `for i=1..n: for j=1..i: for k=1..j`: total iterasi C(n+2, 3) = Θ(n³).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Loop bersarang dependen ialah struktur pengulangan bertingkat di mana batas iterasi atau nilai awal loop dalam ialah fungsi dari indeks loop luarnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis ulang struktur loop bersarang sebagai sigma bertingkat ∑_{i} ∑_{j}. 2. Evaluasi sigma paling dalam lebih dulu sebagai fungsi dari i. 3. Evaluasi sigma terluar memakai rumus deret Bab 5.E.</p>
<h4>Contoh &amp; latihan</h4><p>Hitung biaya eksak pasangan indeks pada loop `for i = 1 to n: for j = i+1 to n: count++`. Untuk tiap i, loop dalam berjalan (n - i) kali. Total eksekusi = ∑_{i=1}^{n} (n - i) = (n-1) + (n-2) + ... + 0 = n(n-1)/2. Untuk n = 10, hasilnya tepat 45 eksekusi; secara asimtotik Θ(n²). Latihan: Evaluasi sigma bertingkat dan tentukan kelas Θ untuk tiga loop bersarang `for i=1..n: for j=1..i: for k=1..j: x++`.</p>
<h4>Batas Cakupan</h4><p>Tak membahas loop dalam yang batasnya bersifat logaritmik atau harmonik (dibahas di Subbab 8.C dan 8.D).</p>
<h4>Keterkaitan</h4><p>Menerapkan deret aritmetika Bab 5.E dan aturan perkalian Bab 2.E pada kode Selection Sort maupun Insertion Sort. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005), §2.4; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.5.</p>
<h4>Kesalahan umum</h4><p>Mengira loop segitiga yang hanya mengeksekusi separuh matriks (n(n-1)/2) memiliki kelas asimtotik lebih rendah dari n².</p>
</details>
<details>
<summary><h3>C. Loop Bersarang Campuran Linear-Logaritmik dan Deret Geometrik Bersarang</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pola loop di mana salah satu tingkat bergerak geometris sementara tingkat lainnya bergerak linear, yang bisa memberi Θ(n log n) maupun Θ(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan loop bersarang bernilai Θ(n log n) dari loop bersarang bernilai Θ(n) akibat deret geometri terikat.</p>
<h4>Poin bahasan</h4><ul><li>Kasus Θ(n log n): `for (i = 1; i &lt;= n; i++) for (j = 1; j &lt;= n; j *= 2)` → ∑_{i=1}^{n} (⌊log₂ n⌋ + 1) = Θ(n log n).</li><li>Kasus Θ(n) mengejutkan: `for (i = 1; i &lt;= n; i *= 2) for (j = 1; j &lt;= i; j++)` → 1 + 2 + 4 + ... + n = Θ(n).</li><li>Kasus Θ(n log n) dependen: `for (i = 1; i &lt;= n; i++) for (j = 1; j &lt;= i; j *= 2)` → ∑_{i=1}^{n} ⌊log₂ i⌋ = Θ(n log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Loop geometrik-linear ialah kombinasi pengulangan dengan satu variabel bertambah secara aditif (+1) dan variabel lain berubah secara multiplikatif (×2 atau ÷2).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis jumlah iterasi loop dalam sebagai fungsi f(i) yang akurat (jangan dibulatkan terlalu dini ke log n jika i berubah-ubah). 2. Jumlahkan ∑ f(i) mengikuti indeks i luar. 3. Periksa apakah jumlah tersebut membentuk deret geometri (memberi Θ(n)) atau penjumlahan logaritma (memberi Θ(n log n)).</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua kode: Kode A `for (i=n; i&gt;0; i/=2) for (j=0; j&lt;i; j++)` memiliki total iterasi n + n/2 + n/4 + ... &lt; 2n = Θ(n). Kode B `for (i=n; i&gt;0; i/=2) for (j=0; j&lt;n; j++)` memiliki loop dalam tetap n pada setiap dari log₂ n tingkat, sehingga totalnya Θ(n log n). Latihan: Hitung jumlah iterasi untuk `for (i=1; i&lt;=n; i*=2) for (j=1; j&lt;=i; j*=2)` dan tentukan kelas Θ-nya.</p>
<h4>Batas Cakupan</h4><p>Tak membahas loop dengan kenaikan pembagi harmonik j += i (dibahas pada Subbab 8.D).</p>
<h4>Keterkaitan</h4><p>Menggunakan deret geometri Bab 5.E dan menjadi dasar pemahaman mengapa algoritma build-heap (Bab 14) berjalan dalam Θ(n). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §6.3; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.6.</p>
<h4>Kesalahan umum</h4><p>Langsung mengalikan batas luar (log n) dengan batas maksimum dalam (n) pada Kode A sehingga keliru melaporkan Θ(n log n) alih-alih Θ(n).</p>
</details>
<details>
<summary><h3>D. Loop Harmonik (∑ 1/i) dan Pola Saringan Eratosthenes</h3></summary>
<p><strong>Catatan:</strong> Menghitung kompleksitas loop bertingkat dengan kenaikan langkah sebesar i (j += i) yang memunculkan deret harmonik Θ(n log n) dan Θ(n log log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis pola pengulangan `for i=1..n: for j=i..n step i` menjadi Θ(n log n) serta pola saringan bilangan prima.</p>
<h4>Poin bahasan</h4><ul><li>Loop pembagi/kelipatan `for i=1..n: for j=i; j&lt;=n; j+=i`: jumlah iterasi ∑_{i=1}^{n} ⌊n/i⌋ = n·H_n = Θ(n log n).</li><li>Pembatasan hanya pada bilangan prima p ≤ √n (Sieve of Eratosthenes): ∑_{p≤n} n/p = Θ(n log log n).</li><li>Penerapan praktis pada praproses pembagi (divisor counting) dan saringan prima.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan harmonik ke-n ialah H_n = ∑_{i=1}^{n} 1/i = ln n + γ + O(1/n), dengan γ ≈ 0,5772 ialah konstanta Euler-Mascheroni.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah langkah loop dalam `j += i` hingga n sebagai ⌊n/i⌋. 2. Keluarkan n dari sigma: n · ∑_{i=1}^{n} 1/i = n·H_n. 3. Substitusi H_n = Θ(log n) untuk memperoleh total Θ(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada algoritma penghitung banyak pembagi tiap bilangan 1..n dengan `for i=1..n: for j=i; j&lt;=n; j+=i: div[j]++`: untuk n = 1.000, total eksekusi ialah ∑_{i=1}^{1000} ⌊1000/i⌋ = 7.069 operasi (bandingkan dengan 1000·ln(1000) ≈ 6.908), sehingga jauh lebih cepat daripada kuadratik (1.000.000) dan berada di Θ(n log n). Latihan: Hitung jumlah iterasi eksak loop harmonik di atas untuk n = 12 dan bandingkan dengan 12·H₁₂.</p>
<h4>Batas Cakupan</h4><p>Tidak membuktikan Teorema Mertens untuk ∑_{p≤n} 1/p = ln ln n + O(1) secara teori bilangan analitik, cukup memakai hasilnya pada saringan prima.</p>
<h4>Keterkaitan</h4><p>Menerapkan hasil deret harmonik Bab 5.E dan memperlihatkan bagaimana algoritma tampak kuadratik ternyata hanya Θ(n log n). Sumber: Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 2; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.6.6.</p>
<h4>Kesalahan umum</h4><p>Melihat dua loop `for` hingga n dan langsung menebak Θ(n²) tanpa memeriksa bahwa langkah j melompat sebesar i, bukan 1.</p>
</details>
<details>
<summary><h3>E. Analisis Percabangan, Pernyataan Break/Continue, dan Multi-Variabel</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan cara mengevaluasi cabang if-else yang tidak seimbang, loop dengan penghentian dini break, serta fungsi dengan dua masukan bebas n dan m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan batas ketat percabangan kondisional serta menghindari kesalahan penggabungan variabel n dan m yang berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Aturan maksimum pada `if (cond) A else B`: worst-case adalah T_cond + max(T_A, T_B).</li><li>Menangani `break` dalam loop bersarang: skenario di mana loop dalam hanya berjalan total O(n) kali (amortisasi sederhana).</li><li>Menjaga variabel independen n dan m: membedakan O(n + m) vs O(n·m) vs O(n log m).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Analisis multi-variabel mempertahankan seluruh parameter ukuran masukan bebas (misal n dan m) dalam satu notasi O(f(n, m)) apabila tidak ada jaminan proporsi tetap antara n dan m.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk `if-else`, evaluasi biaya kondisi C plus maksimum cabang jika mencari worst-case (atau minimum untuk best-case). 2. Jika terdapat `break` yang bergantung pada pointer monoton (misal j tidak pernah direset ke 0), jumlahkan total pergeseran j di seluruh eksekusi. 3. Jangan pernah mengganti O(n + m) menjadi O(n) kecuali diketahui m = O(n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada penggabungan dua larik terurut berukuran n dan m (tahap merge), loop memajukan indeks i (maks n) atau j (maks m) pada tiap langkah. Total iterasinya tepat O(n + m). Jika n = 10⁶ dan m = 5, menuliskan O(n·m) ialah salah besar dan menuliskan O(m) juga salah; bentuk benarnya ialah Θ(n + m). Latihan: Analisis kompleksitas loop `for i=0..n-1: if (i % 2 == 0) { loop O(1) } else { loop O(n) }` dalam worst-case.</p>
<h4>Batas Cakupan</h4><p>Pola pointer monoton penuh untuk reduksi O(n²) → O(n) dibahas lebih lengkap pada teknik Two Pointers dan Sliding Window di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup analisis struktur kontrol iteratif sebelum berpindah ke pemodelan rekursif pada Bab 9. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005), §2.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §2.3.</p>
<h4>Kesalahan umum</h4><p>Menulis kompleksitas operasi dua larik berukuran n dan m sebagai O(n) karena menganggap semua masukan ukurannya n.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Analisis Fungsi Rekursif dan Persamaan Rekurensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menerjemahkan fungsi rekursif menjadi persamaan rekurensi T(n), menyelesaikannya lewat metode substitusi (induksi), dan mengatasi jebakan penguatan hipotesis.</p>
<details>
<summary><h3>A. Menyusun Relasi Rekurensi T(n) dari Kode Rekursif</h3></summary>
<p><strong>Catatan:</strong> Memetakan biaya kerja lokal non-rekursif f(n), jumlah cabang rekursif a, serta ukuran submasalah baru menjadi persamaan T(n) yang lengkap dengan kasus dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menerjemahkan sembarang fungsi rekursif ke dalam persamaan rekurensi T(n) beserta syarat batas T(1) = Θ(1).</p>
<h4>Poin bahasan</h4><ul><li>Tiga komponen rekurensi: biaya kerja di tingkat saat ini f(n), jumlah panggilan rekursif a, dan ukuran submasalah.</li><li>Bentuk pembagian T(n) = a·T(n/b) + f(n) vs pengurangan T(n) = a·T(n - c) + f(n).</li><li>Konvensi pengabaian lantai ⌊n/b⌋ dan langit-langit ⌈n/b⌉ dalam analisis asimtotik awal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan rekurensi ialah fungsi yang mendefinisikan nilai T(n) secara implisit dalam nilai T(k) pada masukan lebih kecil k &lt; n, disertai nilai awal untuk kasus dasar (base case).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung biaya seluruh instruksi non-rekursif (loop, partisi, penggabungan) sebagai f(n). 2. Hitung banyaknya panggilan rekursif dan ukuran argumennya. 3. Tuliskan T(n) = ∑ T(ukuran_submasalah) + f(n) untuk n &gt; n_dasar, dan T(n) = Θ(1) untuk n ≤ n_dasar.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah fungsi `cari_maks(A, low, high)` membagi larik menjadi dua separuh `mid = (low+high)//2`, memanggil diri sendiri pada separuh kiri dan kanan, lalu melakukan 1 perbandingan `max(kiri, kanan)`. Di sini ada 2 panggilan berukuran n/2 dan kerja lokal Θ(1), sehingga T(n) = 2T(n/2) + Θ(1) untuk n &gt; 1 dan T(1) = Θ(1). Latihan: Susun relasi rekurensi T(n) untuk fungsi yang membagi larik menjadi 3 bagian seukuran n/3 dan melakukan loop pemindaian Θ(n) sebelum memanggil rekursi hanya pada 2 bagian.</p>
<h4>Batas Cakupan</h4><p>Tak membahas algoritma Divide-and-Conquer (seperti Strassen atau FFT) yang menjadi fokus Buku 07.</p>
<h4>Keterkaitan</h4><p>Menghubungkan analisis blok kode Bab 8 ke teknik penyelesaian rekurensi pada Subbab 9.B–9.E dan Bab 10–11. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.1–§4.2; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 2.</p>
<h4>Kesalahan umum</h4><p>Lupa memasukkan biaya penggabungan (seperti loop O(n) saat menyalin hasil) ke dalam suku f(n), atau mengabaikan kasus dasar T(1).</p>
</details>
<details>
<summary><h3>B. Metode Substitusi (Induksi Matematika) untuk Membuktikan Batas</h3></summary>
<p><strong>Catatan:</strong> Menguraikan langkah pembuktian matematis paling ketat untuk memverifikasi dugaan solusi rekurensi melalui induksi kuat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan batas atas O(g(n)) dan batas bawah Ω(g(n)) suatu rekurensi dengan langkah basis dan langkah induktif yang sah.</p>
<h4>Poin bahasan</h4><ul><li>Langkah 1: Tebak bentuk solusi asimtotik (misal T(n) ≤ c·n log n).</li><li>Langkah 2: Asumsikan hipotesis berlaku untuk semua k &lt; n (khususnya ⌊n/2⌋ atau n-1).</li><li>Langkah 3: Buktikan berlaku untuk n dan verifikasi kasus dasar dengan memilih c cukup besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode substitusi memakai induksi matematika kuat: menebak bentuk fungsi batas (dengan konstanta tak tentu c) lalu membuktikan bahwa konstanta c yang sama bertahan saat disubstitusikan ke relasi rekurensi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis hipotesis induktif eksplisit T(k) ≤ c·g(k) bagi semua n_dasar ≤ k &lt; n. 2. Substitusi ke persamaan T(n) dan pisahkan suku sisa residual: T(n) ≤ c·g(n) - residual. 3. Pastikan residual ≥ 0 untuk n ≥ n₀ dan pilih c agar kasus dasar terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Buktikan T(n) = 2T(⌊n/2⌋) + n memenuhi T(n) = O(n log₂ n). Tebak T(k) ≤ c·k log₂ k untuk k &lt; n. Substitusi: T(n) ≤ 2·c·⌊n/2⌋·log₂(⌊n/2⌋) + n ≤ c·n·log₂(n/2) + n = c·n·(log₂ n - 1) + n = c·n log₂ n - (c - 1)n. Agar - (c - 1)n ≤ 0, cukup pilih c ≥ 1. Untuk basis, T(1) = 1 menyebabkan log₂ 1 = 0, sehingga kita mulai induksi dari n = 2 dan n = 3 dengan memilih c ≥ 2 (T(2) = 4 ≤ 2·2·1 = 4, T(3) = 5 ≤ 2·3·log₂ 3 ≈ 9,5). Latihan: Buktikan T(n) = T(n-1) + n memenuhi T(n) ≤ c·n² dengan metode substitusi.</p>
<h4>Batas Cakupan</h4><p>Metode ini hanya memverifikasi tebakan yang sudah ada; cara menemukan tebakan awal dibahas di Bab 10 (pohon rekursi).</p>
<h4>Keterkaitan</h4><p>Mengandalkan kekuatan pembuktian induksi formal dan dilengkapi teknik perbaikan hipotesis pada Subbab 9.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.3; Kleinberg &amp; Tardos, Algorithm Design (2005), §5.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan simbol O(n log n) di dalam hipotesis induktif alih-alih konstanta eksplisit c, sehingga secara tidak sadar membiarkan c membesar di setiap tingkat induksi.</p>
</details>
<details>
<summary><h3>C. Teknik Pengurangan Suku Orde Rendah saat Hipotesis Induksi Gagal</h3></summary>
<p><strong>Catatan:</strong> Mengatasi kebuntuan umum pada metode substitusi ketika T(n) ≤ c·g(n) + sisa gagal ditutup hanya dengan memperbesar konstanta c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memperkuat hipotesis induktif dengan mengurangkan suku orde lebih rendah (-d) agar langkah induksi berhasil.</p>
<h4>Poin bahasan</h4><ul><li>Gejala kegagalan: pada T(n) = 2T(⌊n/2⌋) + 1, tebakan T(n) ≤ c·n menghasilkan c·n + 1 &gt; c·n.</li><li>Kesalahan fatal: menulis c·n + 1 = O(n) di tengah langkah induksi.</li><li>Solusi penguatan: ubah hipotesis menjadi T(k) ≤ c·k - d sehingga konstanta -d menyerap suku +1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penguatan hipotesis induktif ialah teknik memperketat batas atas dugaan (misal dari c·n menjadi c·n - d dengan d &gt; 0) sehingga syarat induksi yang lebih kuat justru memberi suku sisa yang membatalkan kelebihan konstanta.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jika substitusi T(n) ≤ c·g(n) + h(n) gagal oleh sisa positif h(n), tebak T(k) ≤ c·g(k) - d·h(k). 2. Substitusikan ke dalam setiap panggilan rekursif (bila ada a panggilan, hasilkan -a·d·h). 3. Pilih d agar selisihnya menelan +h(n) dan menyisakan bentuk ≤ c·g(n) - d·h(n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada T(n) = 2T(⌊n/2⌋) + 1: tebakan T(k) ≤ c·k gagal karena memberi 2c(n/2) + 1 = cn + 1. Ubah tebakan menjadi T(k) ≤ c·k - d. Substitusi memberi T(n) ≤ 2(c·⌊n/2⌋ - d) + 1 ≤ cn - 2d + 1. Agar cn - 2d + 1 ≤ cn - d, kita hanya butuh d ≥ 1. Dengan d = 1 dan c cukup besar untuk kasus dasar (misal T(1) = 1 ≤ c - 1 ⇒ c ≥ 2), bukti berhasil! Latihan: Terapkan teknik pengurangan suku orde rendah untuk membuktikan T(n) = T(⌊n/2⌋) + T(⌈n/2⌉) + 1 = O(n).</p>
<h4>Batas Cakupan</h4><p>Hanya untuk rekurensi dengan gangguan suku orde rendah; rekurensi tak seimbang dibahas di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan metode substitusi Subbab 9.B agar bebas dari celah logika induksi. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.3; Erickson, Algorithms (2019), §1.7.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa tebakan O(n) salah hanya karena c·n + 1 tidak ≤ c·n, lalu menaikkan tebakan secara tidak perlu menjadi O(n log n).</p>
</details>
<details>
<summary><h3>D. Teknik Perubahan Variabel (Change of Variables) pada Rekurensi Non-Standar</h3></summary>
<p><strong>Catatan:</strong> Mengubah rekurensi dengan argumen akar kuadrat T(√n) atau pembagian logaritmik menjadi bentuk linear standar lewat substitusi m = log₂ n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelesaikan rekurensi berargumen √n atau 2^(k/2) dengan melakukan substitusi variabel m = log₂ n.</p>
<h4>Poin bahasan</h4><ul><li>Transformasi n = 2^m sehingga √n = 2^(m/2) dan m = log₂ n.</li><li>Pendefinisian fungsi baru S(m) = T(2^m) untuk mengonversi T(√n) menjadi S(m/2).</li><li>Pemulihan kembali solusi S(m) ke dalam variabel asli n.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perubahan variabel ialah pemetaan aljabar n = φ(m) yang mengubah argumen rekursif non-linear (seperti √n) menjadi pembagian atau pengurangan linear pada variabel baru m.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan n = 2^m (atau m = log₂ n). 2. Ganti setiap kemunculan n di persamaan dengan 2^m dan definisikan S(m) = T(2^m). 3. Selesaikan rekurensi S(m) memakai metode standar, lalu substitusi balik m = log₂ n.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan T(n) = 2T(√n) + log₂ n. Misalkan m = log₂ n sehingga n = 2^m dan √n = 2^(m/2). Maka T(2^m) = 2·T(2^(m/2)) + m. Definisikan S(m) = T(2^m), didapat S(m) = 2S(m/2) + m. Ini ialah rekurensi standar berpola Merge Sort yang solusinya S(m) = Θ(m log₂ m). Kembalikan m = log₂ n sehingga T(n) = Θ(log₂ n · log₂(log₂ n)). Latihan: Gunakan perubahan variabel m = log₂ n untuk menyelesaikan T(n) = T(√n) + 1.</p>
<h4>Batas Cakupan</h4><p>Tak membahas rekurensi berkoefisien tak konstan; rekurensi berbentuk S(m) selanjutnya diselesaikan oleh Teorema Master di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menghubungkan metode substitusi Bab 9 dengan jangkauan Teorema Master pada Bab 11. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.3; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengganti suku non-rekursif f(n) = log₂ n menjadi m saat mentransformasikan persamaan ke S(m), atau lupa mengembalikan m ke log₂ n di akhir.</p>
</details>
<details>
<summary><h3>E. Rekurensi Pengurangan Linier (T(n-1), T(n-c)) dan Pola Eksponensial</h3></summary>
<p><strong>Catatan:</strong> Menganalisis persamaan rekurensi di mana ukuran masukan berkurang secara aditif (bukan dibagi), dari biaya polinomial hingga ledakan eksponensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan rekurensi pengurangan tunggal T(n) = T(n-1) + f(n) (polinomial) dengan rekurensi pengurangan bercabang T(n) = 2T(n-1) + 1 (eksponensial).</p>
<h4>Poin bahasan</h4><ul><li>Pola tunggal T(n) = T(n-1) + c ⇒ Θ(n); T(n) = T(n-1) + n ⇒ Θ(n²).</li><li>Pola bercabang ganda T(n) = 2T(n-1) + 1 (Menara Hanoi) ⇒ 2ⁿ - 1 = Θ(2ⁿ).</li><li>Mengapa penurunan ukuran sekadar -1 dengan 2 cabang meledak menjadi eksponensial, sedangkan pembagian /2 dengan 2 cabang tetap Θ(n log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rekurensi pengurangan (chip-and-conquer) ialah persamaan berbentuk T(n) = a·T(n - c) + f(n) dengan a ≥ 1 dan konstanta pengurang c &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jika a = 1: T(n) = T(n_0) + ∑_{k=1}^{n/c} f(n - kc), sehingga jika f(n) = Θ(n^d) maka T(n) = Θ(n^(d+1)). 2. Jika a &gt; 1: tinggi pohon ialah n/c dan jumlah daun mencapai a^(n/c), sehingga T(n) = Θ(a^(n/c) · f_daun).</p>
<h4>Contoh &amp; latihan</h4><p>Pada teka-teki Menara Hanoi, memindahkan n cakram memerlukan T(n) = 2T(n-1) + 1 langkah dengan T(1) = 1. Ekspansi memberi T(n) = 2^(n-1) + ... + 2 + 1 = 2ⁿ - 1. Untuk n = 64 cakram, butuh 2⁶⁴ - 1 ≈ 1,84 × 10¹⁹ langkah. Sebaliknya, pada pencarian biner T(n) = T(n/2) + 1, ukuran dibagi 2 sehingga untuk n = 64 hanya butuh 7 langkah. Latihan: Tentukan bentuk tertutup dan kelas Θ untuk T(n) = T(n - 2) + n dengan T(0) = 0.</p>
<h4>Batas Cakupan</h4><p>Tak membahas metode persamaan karakteristik untuk rekurensi homogen derajat tinggi seperti T(n) = 5T(n-1) - 6T(n-2) secara penuh.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar visualisasi pohon pada Bab 10 di mana perbedaan antara a=1, a=2 pengurangan, dan a=2 pembagian terlihat jelas. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §2.6; Levitin, Introduction to the Design and Analysis of Algorithms, Ed. 3 (2012), §2.4.</p>
<h4>Kesalahan umum</h4><p>Mencoba menerapkan Teorema Master pada T(n) = 2T(n-1) + 1, padahal Teorema Master hanya berlaku untuk pembagian n/b, bukan pengurangan n - c.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Metode Pohon Rekursi dan Metode Iterasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan teknik visualisasi pohon rekursi dan ekspansi aljabar (metode iterasi/telescoping) untuk menemukan kandidat solusi rekurensi, termasuk pohon tak seimbang.</p>
<details>
<summary><h3>A. Konstruksi Pohon Rekursi Seimbang dan Penjumlahan Biaya per Tingkat</h3></summary>
<p><strong>Catatan:</strong> Menguraikan langkah menggambar pohon rekursi untuk menentukan biaya tiap tingkat, tinggi pohon, dan jumlah daun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membangun pohon rekursi dari T(n) = aT(n/b) + f(n), menghitung jumlah simpul serta biaya tiap tingkat, dan menjumlahkannya.</p>
<h4>Poin bahasan</h4><ul><li>Tingkat 0 (akar) berbiaya f(n); tingkat i memiliki a^i simpul dengan ukuran masing-masing n/b^i.</li><li>Kedalaman pohon h = log_b n; jumlah daun tepat a^(log_b n) = n^(log_b a).</li><li>Tiga pola jumlah per tingkat: menyusut secara geometris (akar dominan), konstan per tingkat, atau membesar secara geometris (daun dominan).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pohon rekursi ialah pohon berakar di mana setiap simpul merepresentasikan biaya kerja lokal (non-rekursif) dari satu submasalah dalam rantai panggilan rekursif.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar tingkat 0 hingga tingkat 2 untuk mengamati pola ukuran dan jumlah cabang. 2. Tulis rumus biaya tingkat ke-i: C_i = a^i · f(n/b^i). 3. Tentukan tingkat daun h = log_b n dan jumlahkan ∑_{i=0}^{h-1} C_i + Θ(n^(log_b a)).</p>
<h4>Contoh &amp; latihan</h4><p>Pada T(n) = 3T(n/4) + c·n²: tingkat 0 berbiaya c·n²; tingkat 1 punya 3 simpul berukuran n/4 dengan total biaya 3c(n/4)² = (3/16)c·n²; tingkat i berbiaya (3/16)^i · c·n². Jumlah total biaya tingkat dalam hingga daun h = log₄ n membentuk deret geometri dengan rasio r = 3/16 &lt; 1, yang terikat oleh (1 / (1 - 3/16))·c·n² = (16/13)·c·n² = O(n²). Karena biaya akar sudah c·n², maka T(n) = Θ(n²). Latihan: Gambar 3 tingkat pertama pohon rekursi T(n) = 4T(n/2) + n dan hitung total biayanya.</p>
<h4>Batas Cakupan</h4><p>Pohon rekursi berfungsi memberi tebakan kuat; verifikasi ketat atas pembulatan lantai/langit-langit tetap memakai metode substitusi (Bab 9).</p>
<h4>Keterkaitan</h4><p>Menyediakan intuisi visual di balik tiga kasus Teorema Master pada Bab 11. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.4; Erickson, Algorithms (2019), §1.7.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan biaya seluruh daun Θ(n^(log_b a)) ketika biaya per tingkat membesar menuju daun.</p>
</details>
<details>
<summary><h3>B. Analisis Pohon Rekursi Tak Seimbang (Cabang Berbeda Ukuran)</h3></summary>
<p><strong>Catatan:</strong> Memecahkan rekurensi berpemecahan asimetris seperti T(n) = T(n/3) + T(2n/3) + c·n memakai jalur terpendek dan jalur terpanjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menaksir batas atas dan batas bawah pohon rekursi tak seimbang dengan melacak kedalaman cabang terpendek serta terpanjang.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa T(n) = T(n/3) + T(2n/3) + c·n tidak dapat memakai Teorema Master standar.</li><li>Menentukan batas tinggi minimum h_min = log₃ n (cabang 1/3) dan maksimum h_max = log_{3/2} n (cabang 2/3).</li><li>Total biaya tiap tingkat penuh tetap c·n, sehingga O(n log_{3/2} n) = O(n log n) dan Ω(n log₃ n) = Ω(n log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pohon rekursi tak seimbang terjadi ketika submasalah pada tingkat yang sama memiliki ukuran berbeda (misal α·n dan (1-α)·n untuk 0 &lt; α &lt; 1/2), sehingga daun berhenti pada kedalaman yang berbeda-beda.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah biaya di tingkat penuh (sebelum cabang terpendek mencapai ukuran 1). 2. Batas bawah: kalikan biaya per tingkat dengan kedalaman terpendek h_min. 3. Batas atas: perpanjang tingkat hingga kedalaman terpanjang h_max dan kalikan biaya tingkat penuh (sebagai batas atas aman).</p>
<h4>Contoh &amp; latihan</h4><p>Pada T(n) = T(n/3) + T(2n/3) + n: tingkat 0 = n; tingkat 1 = n/3 + 2n/3 = n; tingkat 2 = n/9 + 2n/9 + 2n/9 + 4n/9 = n. Setiap tingkat penuh berjumlah n hingga cabang kiri (n/3^k) habis pada k = log₃ n, dan semua cabang habis pada cabang kanan (n·(2/3)^m = 1) di m = log_{3/2} n ≈ 1,71·log₂ n. Jadi T(n) = Ω(n log n) dan O(n log n), sehingga T(n) = Θ(n log n). Latihan: Analisis pohon tak seimbang T(n) = T(n/5) + T(4n/5) + n dengan menentukan h_min dan h_max.</p>
<h4>Batas Cakupan</h4><p>Tak membahas pembuktian analitis metode Akra-Bazzi untuk rekurensi tak seimbang umum dengan suku f(n) non-linear secara penuh.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa Quicksort dengan pembagian partisi tetap 9:1 atau 99:1 tetap berjalan dalam Θ(n log n) (Bab 15). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.4 &amp; §7.2; Kleinberg &amp; Tardos, Algorithm Design (2005), §5.2.</p>
<h4>Kesalahan umum</h4><p>Mengira pohon tak seimbang seperti pembagian 1:9 selalu memberi kompleksitas kuadratik Θ(n²), padahal selama rasio pembagian tetap konstan (α &lt; 1), kedalamannya tetap Θ(log n).</p>
</details>
<details>
<summary><h3>C. Metode Iterasi (Ekspansi Berulang) dan Teknik Telescoping</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan persamaan rekurensi murni secara aljabar dengan membuka T(n) langkah demi langkah hingga menyentuh kasus dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu melakukan ekspansi berulang selama k langkah, menemukan pola umum suku ke-k, lalu menyelesaikan k untuk mencapai kasus dasar.</p>
<h4>Poin bahasan</h4><ul><li>Membuka T(n) menjadi T(n/b) lalu T(n/b²) sampai k langkah umum.</li><li>Menyederhanakan deret teleskopik T(n) - T(n-1) = f(n) untuk menghasilkan jumlah langsung.</li><li>Kapan metode iterasi lebih bersih daripada menggambar pohon (khususnya saat a = 1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode iterasi menyelesaikan rekurensi dengan mengganti suku T(...) di ruas kanan berulang kali dengan definisi rekurensinya sendiri hingga diperoleh bentuk deret eksplisit dari i = 0 ke batas akhir k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ekspansi 3 langkah pertama secara teliti tanpa menggabungkan angka agar pola koefisien terlihat. 2. Tulis bentuk umum setelah k langkah. 3. Tetapkan argumen T(...) = 1 untuk mencari nilai k, lalu evaluasi deret yang tersisa.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan T(n) = 2T(n/2) + n dengan T(1) = 1 memakai metode iterasi: langkah 1: 2[2T(n/4) + n/2] + n = 4T(n/4) + 2n; langkah 2: 4[2T(n/8) + n/4] + 2n = 8T(n/8) + 3n; langkah k: 2^k · T(n/2^k) + k·n. Saat n/2^k = 1, didapat k = log₂ n. Maka T(n) = n·T(1) + n·log₂ n = n + n log₂ n = Θ(n log n). Latihan: Gunakan metode iterasi untuk menyelesaikan T(n) = 3T(n/3) + n/2 dengan T(1) = 1.</p>
<h4>Batas Cakupan</h4><p>Pada cabang ganda yang koefisiennya rumit, ekspansi teks rentan salah hitung sehingga lebih disarankan memakai pohon rekursi (Subbab 10.A).</p>
<h4>Keterkaitan</h4><p>Menjadi alternatif aljabar atas gambar pohon pada Subbab 10.A dan langsung dipakai pada kasus khusus di luar Teorema Master di Bab 11. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.4; Rosen, Discrete Mathematics and Its Applications, Ed. 8 (2019), §8.1.</p>
<h4>Kesalahan umum</h4><p>Terlalu cepat mengalikan koefisien angka (misal menulis 2×3 = 6 dan 6+3 = 9) sehingga pola pangkat dan deret geometri menjadi tersembunyi.</p>
</details>
<details>
<summary><h3>D. Rekurensi dengan Penjumlahan Riwayat Penuh (Full-History Recurrence)</h3></summary>
<p><strong>Catatan:</strong> Memecahkan rekurensi yang bergantung pada seluruh nilai sebelumnya T(0) + T(1) + ... + T(n-1), memakai teknik pengurangan T(n) - T(n-1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghilangkan operator sigma ∑ dari persamaan rekurensi riwayat penuh dengan mengurangkan persamaan untuk n dan (n - 1).</p>
<h4>Poin bahasan</h4><ul><li>Contoh klasik: T(n) = 1 + ∑_{i=0}^{n-1} T(i) (menghasilkan pertumbuhan eksponensial 2ⁿ).</li><li>Contoh kasus rata-rata Quicksort: T(n) = c·n + (2/n) ∑_{k=0}^{n-1} T(k).</li><li>Langkah eliminasi sigma lewat selisih n·T(n) - (n-1)·T(n-1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rekurensi riwayat penuh ialah persamaan T(n) yang ruas kanannya memuat penjumlahan atas semua submasalah lebih kecil dari 0 atau 1 hingga n - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kalikan persamaan bila perlu agar koefisien di depan ∑ bebas dari n (misal kalikan n menjadi n·T(n)). 2. Tulis persamaan yang sama untuk n - 1. 3. Kurangkan kedua persamaan sehingga seluruh suku ∑ saling meniadakan kecuali satu suku T(n-1).</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan T(n) = 1 + ∑_{i=0}^{n-1} T(i) untuk n ≥ 1 dengan T(0) = 1. Untuk n ≥ 2, tulis T(n-1) = 1 + ∑_{i=0}^{n-2} T(i). Kurangkan keduanya: T(n) - T(n-1) = T(n-1), yang berarti T(n) = 2·T(n-1)! Dengan T(1) = 1 + T(0) = 2, didapat T(n) = 2ⁿ untuk n ≥ 1. Latihan: Gunakan teknik pengurangan yang sama untuk menyederhanakan T(n) = n + (1/n) ∑_{i=0}^{n-1} T(i) hingga sigma hilang.</p>
<h4>Batas Cakupan</h4><p>Penyelesaian penuh deret harmonik Quicksort rata-rata dibahas terapan di Bab 15.</p>
<h4>Keterkaitan</h4><p>Memperluas metode iterasi Subbab 10.C ke kasus riwayat penuh yang sering muncul dalam analisis algoritma teracak dan DP. Sumber: Erickson, Algorithms (2019), §1.7; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §7.4.2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan koefisien 1/n sebelum mengurangkan T(n) dengan T(n-1), sehingga suku sigma tidak saling menghapus.</p>
</details>
<details>
<summary><h3>E. Rekonsiliasi Pohon Rekursi dengan Bukti Induksi untuk Pembulatan Lantai/Langit-Langit</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara menggabungkan tebakan intuitif dari pohon rekursi dengan bukti induksi ketat agar efek pembulatan ⌊n/b⌋ dan ⌈n/b⌉ tidak merusak batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi hasil tebakan pohon rekursi yang mengabaikan pembulatan ke dalam bukti induksi yang tetap sah untuk ⌊n/b⌋ dan ⌈n/b⌉.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa pohon rekursi mengasumsikan n = b^k (pangkat eksak b).</li><li>Dampak ⌈n/2⌉ ≤ n/2 + 1 pada rekurensi seperti T(n) = T(⌊n/2⌋) + T(⌈n/2⌉) + n.</li><li>Strategi membuktikan T(n) ≤ c·n log n - d·n agar suku +1 dari ⌈n/2⌉ tertelan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Asumsi kelancaran (smoothness) menyatakan bahwa untuk fungsi f(n) yang tumbuh secara wajar dan monoton, mengabaikan ⌊·⌋ dan ⌈·⌉ pada argumen rekursi tidak mengubah kelas asimtotik Θ hasil akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cari bentuk tertutup kandidat lewat pohon rekursi atau iterasi dengan asumsi n = b^k. 2. Terapkan metode substitusi (Subbab 9.B–9.C) memakai batas ⌈n/b⌉ &lt; n/b + 1. 3. Jika konstanta sisa +1 muncul, perkuat hipotesis induksi agar bukti tetap sah bagi semua n ∈ ℕ⁺.</p>
<h4>Contoh &amp; latihan</h4><p>Pada T(n) = T(⌊n/2⌋) + T(⌈n/2⌉) + n, pohon rekursi untuk n = 2^k memberi Θ(n log n). Pada induksi umum, gunakan hipotesis T(k) ≤ c·k log₂ k - d·k. Karena ⌈n/2⌉ ≤ (n+1)/2, substitusinya memberi tambahan ≤ c·log₂ n - d yang dapat diredam dengan memilih d cukup besar relatif atas c dan konstanta dasar. Latihan: Tunjukkan secara numerik bahwa untuk T(n) = 2T(⌊n/2⌋) + n dengan T(1) = 1, nilai T(2) = 4, T(5) = 13, dan T(10) = 36 tetap ≤ 2·10·log₂ 10 ≈ 66,44.</p>
<h4>Batas Cakupan</h4><p>Tak membahas bukti lengkap Teorema Akra-Bazzi untuk fungsi tidak mulus.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dengan menyatukan pohon rekursi (Bab 10) dan substitusi (Bab 9) sebagai persiapan formal menuju Teorema Master pada Bab 11. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.6; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan hasil pohon rekursi untuk n = 2^k lalu langsung mengklaim hal yang sama berlaku bagi fungsi berosilasi atau tak monoton tanpa memeriksa kondisi kelancaran.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Teorema Master dan Batasannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan Teorema Master sebagai alat tercepat untuk menyelesaikan rekurensi pembagian T(n) = aT(n/b) + f(n), mencakup ketiga kasusnya serta kasus-kasus di luar jangkauannya.</p>
<details>
<summary><h3>A. Pernyataan Formal Teorema Master dan Peran Eksponen Kritis log_b a</h3></summary>
<p><strong>Catatan:</strong> Mengenalkan bentuk baku T(n) = aT(n/b) + f(n) dan memaknai nilai n^(log_b a) sebagai biaya total daun pohon rekursi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi parameter a, b, dan f(n) dari suatu rekurensi serta menghitung eksponen kritis c_krit = log_b a.</p>
<h4>Poin bahasan</h4><ul><li>Syarat mutlak Teorema Master: a ≥ 1 (konstan), b &gt; 1 (konstan), dan f(n) positif secara asimtotik.</li><li>Makna n^(log_b a): jumlah daun pohon rekursi yang menjadi tolok ukur pembanding terhadap f(n).</li><li>Prinsip pertarungan biaya: apakah pekerjaan di akar f(n) kalah, seimbang, atau menang terhadap jumlah daun n^(log_b a).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk rekurensi T(n) = a·T(n/b) + f(n) dengan konstanta a ≥ 1 dan b &gt; 1, fungsi pembanding utama ialah fungsi polinomial kritis n^(log_b a).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan a dan b ialah konstanta dengan a ≥ 1 dan b &gt; 1. 2. Hitung n^(log_b a). 3. Bandingkan laju pertumbuhan f(n) atas n^(log_b a) secara polinomial (selisih faktor n^ε atau faktor log^k n) untuk memilih Kasus 1, 2, atau 3.</p>
<h4>Contoh &amp; latihan</h4><p>Pada T(n) = 8T(n/2) + n²: nilai a = 8, b = 2, f(n) = n². Eksponen kritisnya ialah log₂ 8 = 3, sehingga fungsi pembanding daun ialah n³. Karena f(n) = n² jauh lebih kecil dari n³ (selisih faktor n¹), biaya didominasi oleh daun (Kasus 1). Sebaliknya pada T(n) = 2T(n/2) + n², nilai n^(log₂ 2) = n¹ jauh lebih kecil dari f(n) = n² (Kasus 3). Latihan: Hitung n^(log_b a) untuk T(n) = 9T(n/3) + n, T(n) = 7T(n/2) + n², dan T(n) = 4T(n/2) + n².</p>
<h4>Batas Cakupan</h4><p>Hanya menjelaskan kerangka umum dan pemetaan eksponen kritis; rincian syarat ketat tiap kasus dibahas di Subbab 11.B–11.D.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi temuan pola pohon rekursi dari Bab 10 ke dalam satu kerangka teorema terpadu. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.5; Kleinberg &amp; Tardos, Algorithm Design (2005), §5.2.</p>
<h4>Kesalahan umum</h4><p>Mencoba memakai Teorema Master ketika a bukan konstanta (misal a = 2ⁿ atau a = n), atau ketika b ≤ 1.</p>
</details>
<details>
<summary><h3>B. Kasus 1 Teorema Master: Dominasi Daun (Polinomial Lebih Kecil)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa syarat 'polinomial lebih kecil' f(n) = O(n^(log_b a - ε)) yang membuat biaya total pohon didominasi oleh tingkat daun Θ(n^(log_b a)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan berlakunya Kasus 1 dengan menentukan konstanta ε &gt; 0 dan menyimpulkan T(n) = Θ(n^(log_b a)).</p>
<h4>Poin bahasan</h4><ul><li>Syarat resmi Kasus 1: ∃ konstanta ε &gt; 0 sedemikian sehingga f(n) = O(n^(log_b a - ε)).</li><li>Mengapa selisih faktor polinomial n^ε wajib ada (sekadar f(n) = o(n^(log_b a)) tidak cukup!).</li><li>Kesimpulan langsung: T(n) = Θ(n^(log_b a)).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kasus 1 Teorema Master berlaku apabila biaya akar f(n) tumbuh secara polinomial lebih lambat daripada n^(log_b a) dengan selisih pangkat minimal ε &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung c_krit = log_b a. 2. Cari nilai ε &gt; 0 sehingga f(n) ≤ c · n^(c_krit - ε) untuk n besar. 3. Jika ada, nyatakan T(n) = Θ(n^(c_krit)).</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan T(n) = 9T(n/3) + n·log₂ n. Di sini a = 9, b = 3, sehingga n^(log₃ 9) = n². Fungsi f(n) = n log₂ n lebih kecil dari n²; pilih ε = 0,5, maka n^(2 - 0,5) = n^(1,5). Karena n log₂ n = O(n^(1,5)), syarat Kasus 1 terpenuhi dengan ε = 0,5, sehingga T(n) = Θ(n²). Latihan: Terapkan Kasus 1 pada T(n) = 4T(n/2) + n·√n dengan menentukan nilai ε yang sah.</p>
<h4>Batas Cakupan</h4><p>Kasus di mana f(n) = n^(log_b a) / log n tidak memenuhi syarat ε &gt; 0 dan dibahas pada Subbab 11.E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 11.A dan berpasangan dengan Kasus 2 (Subbab 11.C) serta Kasus 3 (Subbab 11.D). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.5; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.6.</p>
<h4>Kesalahan umum</h4><p>Menerapkan Kasus 1 pada T(n) = 2T(n/2) + n / log n hanya karena n / log n = o(n), padahal selisihnya bukan faktor polinomial n^ε.</p>
</details>
<details>
<summary><h3>C. Kasus 2 Teorema Master (Termasuk Perluasan Faktor Logaritmik CLRS Ed. 4)</h3></summary>
<p><strong>Catatan:</strong> Membahas Kasus 2 standar f(n) = Θ(n^(log_b a)) serta versi umum di CLRS Edisi ke-4 yang menangani faktor pengali log^k n untuk k ≥ 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyelesaikan rekurensi seimbang yang mengandung faktor log^k n dengan menaikkan pangkat logaritma menjadi log^(k+1) n.</p>
<h4>Poin bahasan</h4><ul><li>Kasus 2 klasik (k = 0): f(n) = Θ(n^(log_b a)) menghasilkan T(n) = Θ(n^(log_b a) · log n).</li><li>Perluasan CLRS Ed. 4: jika f(n) = Θ(n^(log_b a) · log^k n) dengan k ≥ 0, maka T(n) = Θ(n^(log_b a) · log^(k+1) n).</li><li>Penjelasan intuitif: setiap dari log_b n tingkat menyumbang biaya setara Θ(n^(log_b a) · log^k n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kasus 2 Teorema Master berlaku ketika biaya kerja lokal f(n) setara secara polinomial dengan jumlah daun n^(log_b a) hingga faktor polilogaritma (lg n)^k untuk konstanta k ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung n^(log_b a). 2. Periksa apakah f(n) = Θ(n^(log_b a) · (log₂ n)^k) untuk suatu k ≥ 0. 3. Kalikan f(n) dengan satu faktor log₂ n lagi: T(n) = Θ(n^(log_b a) · (log₂ n)^(k+1)).</p>
<h4>Contoh &amp; latihan</h4><p>Pertimbangkan T(n) = 2T(n/2) + n·log₂ n. Di sini n^(log₂ 2) = n¹, sehingga f(n) = n·log₂ n = Θ(n¹ · (log₂ n)¹) dengan k = 1. Berdasarkan perluasan Kasus 2, solusinya naik satu pangkat logaritma menjadi T(n) = Θ(n · (log₂ n)²). Untuk T(n) = T(n/2) + 1 (pencarian biner), a = 1, b = 2, n^(log₂ 1) = n⁰ = 1, k = 0, sehingga T(n) = Θ(log n). Latihan: Selesaikan T(n) = 4T(n/2) + n²·(log₂ n)² memakai perluasan Kasus 2.</p>
<h4>Batas Cakupan</h4><p>Tak membahas kasus k &lt; 0 (misal k = -1 pada n / log n), yang dibahas pada Subbab 11.E.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan analisis banyak algoritma Divide-and-Conquer seimbang (Buku 07) sekaligus memperluas versi dasar di buku-buku lama. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.5; Erickson, Algorithms (2019), §1.7.</p>
<h4>Kesalahan umum</h4><p>Mengira T(n) = 2T(n/2) + n log n termasuk Kasus 3 karena n log n &gt; n, padahal n log n tidak lebih besar secara polinomial (n^ε) dari n.</p>
</details>
<details>
<summary><h3>D. Kasus 3 Teorema Master: Dominasi Akar dan Syarat Keteraturan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa syarat 'polinomial lebih besar' f(n) = Ω(n^(log_b a + ε)) sekaligus syarat keteraturan (regularity condition) a·f(n/b) ≤ c·f(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menguji dua syarat Kasus 3 — batas bawah polinomial dan kondisi keteraturan c kurang dari 1 — lalu menyimpulkan T(n) = Θ(f(n)).</p>
<h4>Poin bahasan</h4><ul><li>Syarat 1 (dominasi polinomial): ∃ ε &gt; 0 sehingga f(n) = Ω(n^(log_b a + ε)).</li><li>Syarat 2 (keteraturan): ∃ konstanta c kurang dari 1 dan n₀ sehingga a·f(n/b) ≤ c·f(n) untuk semua n ≥ n₀.</li><li>Makna syarat keteraturan: memastikan total biaya menyusut secara geometris dari akar menuju daun.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kasus 3 Teorema Master menyatakan bahwa jika f(n) mendominasi n^(log_b a) secara polinomial dan memenuhi syarat keteraturan a·f(n/b) ≤ c·f(n) untuk suatu c kurang dari 1, maka biaya akar mendominasi seluruh pohon: T(n) = Θ(f(n)).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung c_krit = log_b a dan tunjukkan ε &gt; 0 agar f(n) = Ω(n^(c_krit + ε)). 2. Substitusi f(n/b) ke ketaksamaan a·f(n/b) ≤ c·f(n). 3. Cari nilai konstanta c kurang dari 1 yang berlaku untuk n cukup besar, lalu simpulkan T(n) = Θ(f(n)).</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan T(n) = 3T(n/4) + n log₂ n. Di sini log₄ 3 ≈ 0,792. Ambil ε = 0,2 sehingga n^(0,792 + 0,2) = n^(0,992); jelas n log₂ n = Ω(n^(0,992)). Uji keteraturan: 3·(n/4)·log₂(n/4) ≤ (3/4)·n log₂ n, sehingga c = 3/4 &lt; 1 berlaku bagi semua n ≥ 4. Jadi Kasus 3 terpenuhi dan T(n) = Θ(n log n). Latihan: Uji apakah T(n) = 2T(n/2) + n² memenuhi kedua syarat Kasus 3 dengan menentukan ε dan c.</p>
<h4>Batas Cakupan</h4><p>Kasus ketika syarat keteraturan gagal akibat osilasi f(n) jarang muncul dalam praktik tetapi penting dipahami pada Subbab 11.E.</p>
<h4>Keterkaitan</h4><p>Melengkapi tiga pilar Teorema Master dan memberi alasan matematis mengapa c kurang dari 1 menjamin konvergensi deret geometri pohon di Bab 10. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.5; Kleinberg &amp; Tardos, Algorithm Design (2005), §5.2.</p>
<h4>Kesalahan umum</h4><p>Melewatkan pemeriksaan syarat keteraturan a·f(n/b) ≤ c·f(n) atau menganggap syarat c kurang dari 1 selalu otomatis terpenuhi untuk setiap fungsi f(n).</p>
</details>
<details>
<summary><h3>E. Celah Antar-Kasus dan Kasus di Luar Jangkauan Teorema Master</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan celah sempit antara Kasus 1–2 dan Kasus 2–3, disertai teknik penyelesaian cadangan (pohon rekursi atau Akra-Bazzi) saat Teorema Master tidak berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali rekurensi yang jatuh di celah Teorema Master (seperti f(n) = n / log n) dan menyelesaikannya dengan pohon rekursi atau metode iterasi.</p>
<h4>Poin bahasan</h4><ul><li>Celah Kasus 1–2: T(n) = 2T(n/2) + n / log₂ n (kurang dari n hanya sebesar faktor log n, bukan n^ε).</li><li>Celah Kasus 2–3: fungsi berosilasi f(n) = n·(2 - cos n) yang melanggar syarat keteraturan.</li><li>Penyelesaian T(n) = 2T(n/2) + n / log₂ n lewat penjumlahan deret harmonik menghasilkan Θ(n log log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Celah Teorema Master ialah wilayah himpunan fungsi f(n) yang tidak memenuhi selisih polinomial n^ε atas n^(log_b a) maupun bentuk Θ(n^(log_b a) · log^k n) dengan k ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jika semua tiga kasus Teorema Master gagal (misal tidak ada ε &gt; 0 dan k &lt; 0), hentikan pemakaian Teorema Master. 2. Gunakan pohon rekursi atau iterasi untuk menulis biaya tingkat ke-i: a^i · f(n/b^i). 3. Evaluasi jumlah ∑ dari i = 0 ke log_b n memakai integral atau deret harmonik.</p>
<h4>Contoh &amp; latihan</h4><p>Selesaikan T(n) = 2T(n/2) + n / log₂ n. Kasus 1 gagal karena (n/log n)/n^(1-ε) = n^ε/log n → ∞ untuk tiap ε &gt; 0. Kasus 2 gagal karena k = -1 &lt; 0. Dengan pohon rekursi: tingkat ke-i berjumlah n / log₂(n/2^i) = n / (log₂ n - i). Menjumlahkan untuk i = 0 hingga log₂ n - 1 memberi n · ∑_{j=1}^{log₂ n} 1/j = n · H_{log₂ n} = Θ(n log log n). Latihan: Periksa kasus mana (jika ada) yang berlaku pada T(n) = 4T(n/2) + n² / log₂ n, lalu selesaikan dengan pohon rekursi.</p>
<h4>Batas Cakupan</h4><p>Tak membahas pembuktian penuh Teorema Akra-Bazzi; hanya menunjukkan bahwa ia mencakup rekurensi tak seimbang dan celah logaritmik.</p>
<h4>Keterkaitan</h4><p>Menutup blok rekurensi (Bab 9–11) dan memastikan pembaca tahu batas alat Teorema Master sebelum beralih ke Analisis Teramortisasi di Bab 12. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §4.5–§4.6; Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 2.</p>
<h4>Kesalahan umum</h4><p>Memaksa jawaban Teorema Master pada T(n) = 2T(n/2) + n / log n dengan menjawab Θ(n) atau Θ(n log n), padahal jawaban benarnya ialah Θ(n log log n).</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Analisis Teramortisasi — Metode Agregat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan analisis teramortisasi untuk barisan n operasi berurutan pada skenario terburuk melalui metode agregat, lengkap dengan tiga studi kasus klasik.</p>
<details>
<summary><h3>A. Motivasi Analisis Teramortisasi vs Rata-Rata Probabilistik</h3></summary>
<p><strong>Catatan:</strong> Membedakan rata-rata atas barisan operasi pada skenario terburuk (amortized) dari rata-rata atas distribusi probabilitas masukan (average-case).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan mengapa analisis teramortisasi memberikan jaminan deterministik atas barisan n operasi tanpa asumsi probabilitas apa pun.</p>
<h4>Poin bahasan</h4><ul><li>Tidak ada unsur probabilitas atau pengacakan: biaya total T_seq(n) berlaku untuk barisan terburuk sekali pun.</li><li>Mengapa mengalikan biaya operasi tunggal termahal dengan n menghasilkan batas atas yang terlalu pesimistis.</li><li>Tiga metode baku amortisasi: Metode Agregat (Bab 12), Akuntansi, dan Potensial (Bab 13).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Biaya teramortisasi (amortized cost) per operasi dalam barisan n operasi ialah batas atas rata-rata biaya total T(n)/n pada barisan masukan terburuk yang mungkin terjadi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung total biaya aktual T_total(n) untuk menjalankan sebarang barisan n operasi mulai dari struktur kosong. 2. Bagi dengan jumlah operasi n: c_amort = T_total(n) / n. 3. Pastikan T_total(n) tidak bergantung pada peluang masukan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah layanan log mengirim batch ke disk setiap 100 permintaan: 99 permintaan berbiaya 1 ms dan permintaan ke-100 berbiaya 100 ms. Mengalikan 100 permintaan × 100 ms memberi taksiran pesimistis 10.000 ms, padahal total aktualnya selalu 99(1) + 100 = 199 ms (~1,99 ms teramortisasi per permintaan) pada skenario apa pun. Latihan: Jelaskan perbedaan mendasar antara 'average-case O(1) pada Hash Table' dan 'amortized O(1) pada Dynamic Array push'.</p>
<h4>Batas Cakupan</h4><p>Bab 12 hanya mempraktikkan metode agregat; metode akuntansi dan fungsi potensial dibahas khusus pada Bab 13.</p>
<h4>Keterkaitan</h4><p>Menjembatani analisis kasus Bab 6 menuju teknik amortisasi deterministik untuk struktur data pada Bab 14. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.1; Erickson, Algorithms (2019), §1.8.</p>
<h4>Kesalahan umum</h4><p>Mengira operasi teramortisasi O(1) berarti setiap operasi tunggal dijamin selesai dalam waktu konstan (sebuah operasi tunggal tetap bisa memakan O(n) pada kasus tertentu).</p>
</details>
<details>
<summary><h3>B. Metode Agregat pada Operasi Stack dengan MULTIPOP(S, k)</h3></summary>
<p><strong>Catatan:</strong> Menganalisis tumpukan yang mendukung PUSH, POP, dan MULTIPOP(S, k) untuk membuktikan biaya total barisan n operasi hanyalah O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan bahwa meskipun satu MULTIPOP(S, k) berbiaya O(n), barisan sembarang n operasi PUSH/POP/MULTIPOP hanya berbiaya total O(n) atau O(1) teramortisasi.</p>
<h4>Poin bahasan</h4><ul><li>Operasi PUSH(S, x) dan POP(S) berbiaya 1; MULTIPOP(S, k) memanggil POP sebanyak min(k, |S|) kali.</li><li>Analisis naif: n operasi × biaya terburuk O(n) = O(n²).</li><li>Analisis agregat: setiap elemen yang masuk lewat PUSH hanya dapat di-POP paling banyak satu kali.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode agregat menentukan batas atas T(n) atas total biaya dari barisan n operasi, lalu menetapkan biaya teramortisasi setiap operasi sama dengan T(n)/n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Batasi jumlah maksimum elemen yang pernah masuk ke stack selama n operasi (maksimal n kali PUSH). 2. Setiap elemen hanya dapat dikeluarkan (via POP atau MULTIPOP) paling banyak satu kali. 3. Total biaya ≤ n (PUSH) + n (total POP) = 2n, sehingga biaya teramortisasi = 2n/n = O(1).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan dilakukan barisan 100 operasi: 99 kali PUSH berturut-turut (biaya 99) diikuti 1 kali MULTIPOP(S, 100) yang mengeluarkan 99 elemen (biaya 99). Total biaya aktual = 198, atau rata-rata 1,98 per operasi — jauh di bawah taksiran naif 100² = 10.000. Latihan: Jika ditambahkan operasi DOUBLE_PUSH(S, x, y) yang memasukkan 2 elemen sekaligus berbiaya 2, hitung batas atas biaya teramortisasi per operasi.</p>
<h4>Batas Cakupan</h4><p>Metode agregat memberi tarif seragam yang sama bagi semua jenis operasi; pembedaan tarif per jenis operasi dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menjadi contoh kanonik pertama metode agregat sebelum pencacah biner di Subbab 12.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.1; Kleinberg &amp; Tardos, Algorithm Design (2005), §13.1.</p>
<h4>Kesalahan umum</h4><p>Lupa syarat bahwa sebuah elemen tidak dapat di-POP tanpa pernah di-PUSH terlebih dahulu saat memulai dari stack kosong.</p>
</details>
<details>
<summary><h3>C. Metode Agregat pada Pencacah Biner k-Bit (INCREMENT)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa menaikkan pencacah biner k-bit sebanyak n kali dari 0 hanya membalik total kurang dari 2n bit, yaitu O(1) teramortisasi per INCREMENT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung frekuensi pembalikan bit ke-i selama n kali INCREMENT dan menjumlahkannya menjadi deret geometri terikat &lt; 2n.</p>
<h4>Poin bahasan</h4><ul><li>Bit ke-0 (LSB) berubah setiap 1 kali INCREMENT (n kali); bit ke-1 setiap 2 kali (⌊n/2⌋); bit ke-i setiap 2^i kali.</li><li>Penjumlahan total perubahan bit: ∑_{i=0}^{k-1} ⌊n / 2^i⌋ &lt; n · ∑_{i=0}^{∞} (1/2)^i = 2n.</li><li>Biaya teramortisasi per operasi INCREMENT adalah 2n/n = O(1), meskipun 1 INCREMENT bisa membalik semua k bit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada pencacah biner A[0..k-1] yang diinisialisasi ke 0, satu operasi INCREMENT membalik bit bernilai 1 berurutan dari indeks 0 hingga menemukan bit 0 pertama lalu mengubahnya menjadi 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung berapa kali bit posisi i berubah selama n INCREMENT berurutan: ⌊n / 2^i⌋. 2. Jumlahkan untuk i = 0 sampai ⌊log₂ n⌋: ∑ ⌊n / 2^i⌋ &lt; 2n. 3. Bagi total dengan n untuk memperoleh O(1) teramortisasi.</p>
<h4>Contoh &amp; latihan</h4><p>Jalankan n = 16 kali INCREMENT dari 00000 ke 10000: bit-0 dibalik 16 kali, bit-1 dibalik 8 kali, bit-2 dibalik 4 kali, bit-3 dibalik 2 kali, bit-4 dibalik 1 kali. Total pembalikan bit = 16 + 8 + 4 + 2 + 1 = 31 bit (&lt; 2 × 16 = 32), sehingga rata-rata tepat 31/16 = 1,9375 bit per operasi. Latihan: Hitung total pembalikan bit eksak untuk n = 12 kali INCREMENT dari 0000 dan bandingkan dengan batas 2n.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan hanya operasi INCREMENT (penambahan 1); jika operasi DECREMENT dicampur bebas, batas O(1) bisa rusak tanpa representasi biner redundan.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan deret geometri Bab 5.E dalam analisis amortisasi dan disempurnakan lewat metode akuntansi pada Bab 13. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.1; Erickson, Algorithms (2019), §1.8.</p>
<h4>Kesalahan umum</h4><p>Melihat bahwa dari 01111 ke 10000 membalik 5 bit lalu menyimpulkan n operasi butuh O(n·k) = O(n log n) pembalikan bit.</p>
</details>
<details>
<summary><h3>D. Metode Agregat pada Ekspansi Tabel Dinamis (Dynamic Array Doubling)</h3></summary>
<p><strong>Catatan:</strong> Mengurai alasan `vector::push_back` di C++ atau `list.append` di Python dengan strategi penggandaan kapasitas (2×) memiliki biaya teramortisasi O(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan bahwa n kali penyisipan ke tabel dinamis dengan penggandaan kapasitas total menyalin elemen kurang dari 2n kali.</p>
<h4>Poin bahasan</h4><ul><li>Biaya operasi ke-i: c_i = i jika i - 1 adalah pangkat dua (salin i - 1 elemen + sisip 1), atau 1 jika tidak.</li><li>Total biaya untuk n sisipan: n + ∑_{j=0}^{⌊log₂(n-1)⌋} 2^j &lt; n + 2n = 3n.</li><li>Bandingkan dengan penambahan kapasitas konstan (+c): total biaya menjadi Θ(n²) atau Θ(n) per sisipan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel dinamis ialah larik yang mengalokasikan blok memori baru berukuran 2× kapasitas lama dan menyalin seluruh elemen saat kapasitas penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pisahkan biaya tiap sisipan menjadi 1 (sisipan dasar) + biaya penyalinan saat penuh. 2. Ekspansi terjadi pada ukuran 1, 2, 4, ..., 2^m ≤ n, dengan total salinan ∑ 2^j &lt; 2n. 3. Total biaya &lt; n + 2n = 3n, sehingga teramortisasi ≤ 3 = O(1).</p>
<h4>Contoh &amp; latihan</h4><p>Sisipkan n = 17 elemen ke tabel dinamis berkapasitas awal 1: salinan terjadi saat ukuran mencapai 1, 2, 4, 8, dan 16 (total salinan = 1+2+4+8+16 = 31). Ditambah 17 penulisan elemen baru, total biaya = 48 (&lt; 3×17 = 51), yaitu 2,82 satuan per sisipan. Sebaliknya, jika kapasitas hanya ditambah +1 tiap penuh, 17 sisipan memakan 1+2+...+17 = 153 satuan (Θ(n²)). Latihan: Hitung total biaya penyalinan untuk n = 33 sisipan jika faktor ekspansi diubah menjadi 3× kapasitas lama.</p>
<h4>Batas Cakupan</h4><p>Fokus pada operasi penyisipan (ekspansi); kombinasi penyisipan dan penghapusan (kontraksi tabel) membutuhkan fungsi potensial di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menjelaskan kinerja struktur data Dynamic Array pada Bab 14 dan disempurnakan pada analisis potensial Subbab 13.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.4; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.3.</p>
<h4>Kesalahan umum</h4><p>Mengira menggandakan kapasitas membuang ruang memori secara eksponensial; ruang terbuang pada saat apa pun maksimal hanya 50% (tetap Θ(n)).</p>
</details>
<details>
<summary><h3>E. Keterbatasan Metode Agregat pada Operasi Campuran dan Ketidakseimbangan Tarif</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan situasi di mana metode agregat sulit menghitung jumlah global karena urutan operasi saling berinteraksi secara kompleks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengidentifikasi kapan metode agregat tidak memadai untuk memisahkan tarif antar-operasi berbeda dan memerlukan metode akuntansi atau potensial.</p>
<h4>Poin bahasan</h4><ul><li>Kelemahan agregat: hanya menghasilkan satu angka rata-rata global T(n)/n untuk semua jenis operasi.</li><li>Contoh kasus: struktur data yang mencampur operasi murah (PUSH) dan mahal (ekspansi + kontraksi sekaligus).</li><li>Kebutuhan pelacakan saldo kredit atau tingkat energi tersimpan di dalam struktur data.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keterbatasan metode agregat ialah ketidakmampuannya menetapkan biaya teramortisasi yang berbeda bagi jenis operasi yang berlainan dalam satu struktur data serta ketergantungannya pada rumus penjumlahan tertutup global.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji apakah barisan operasi memiliki dua operasi berlawanan (misal INSERT dan DELETE) yang dapat diulang di dekat ambang batas. 2. Jika penjumlahan global sulit dituliskan sebagai satu sigma sederhana, beralihlah ke pelacakan kredit lokal (Akuntansi) atau fungsi keadaan struktur (Potensial).</p>
<h4>Contoh &amp; latihan</h4><p>Jika sebuah tabel dinamis menyusut kapasitasnya menjadi separuh segera setelah terisi kurang dari 1/2 (bukan 1/4), barisan silih berganti INSERT dan DELETE pada batas kapasitas 2^k memicu ekspansi dan kontraksi terus-menerus berbiaya Θ(n) per langkah sehingga totalnya Θ(n²). Untuk menganalisis kapan batas aman (misal 1/4) berhasil, metode agregat sangat sulit dan kita perlu fungsi potensial. Latihan: Tunjukkan barisan 8 operasi INSERT/DELETE yang memicu 4 kali realokasi jika ambang kontraksi diletakkan tepat di 50%.</p>
<h4>Batas Cakupan</h4><p>Penyelesaian tuntas untuk ambang 1/4 dikerjakan pada Subbab 13.D.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dan memotivasi langsung penggunaan metode Akuntansi dan Potensial pada Bab 13. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.2–§16.4; Goodrich, Tamassia, &amp; Goldwasser, Data Structures and Algorithms in Python (2013), §5.3.</p>
<h4>Kesalahan umum</h4><p>Mencoba memaksa metode agregat pada dua operasi berlawanan tanpa membuktikan bahwa biaya berulang tidak dapat dipicu secara periodik.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Analisis Teramortisasi — Metode Akuntansi dan Potensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan metode Akuntansi (kredit prabayar) dan metode Potensial (energi keadaan) untuk menganalisis struktur data yang memadukan operasi murah dan mahal.</p>
<details>
<summary><h3>A. Prinsip Kredit Prabayar pada Metode Akuntansi (Banker's Method)</h3></summary>
<p><strong>Catatan:</strong> Menetapkan tarif berbeda ĉ_i per jenis operasi di mana selisih lebih ĉ_i - c_i disimpan sebagai kredit di atas item struktur data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menetapkan tarif biaya teramortisasi ĉ_i per operasi serta membuktikan syarat invarian bahwa total kredit selalu non-negatif.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan ∑_{i=1}^{n} ĉ_i ≥ ∑_{i=1}^{n} c_i sepanjang waktu jika saldo kredit tak pernah negatif.</li><li>Penerapan pada Stack (PUSH = 2, POP = 0, MULTIPOP = 0): tiap PUSH menyisakan 1 kredit di elemen.</li><li>Penerapan pada pencacah biner (set bit ke 1 = 2 kredit, reset bit ke 0 = 0 biaya teramortisasi).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada metode akuntansi, setiap operasi ke-i dikenai biaya teramortisasi ĉ_i. Jika ĉ_i &gt; c_i (biaya aktual), selisihnya disimpan sebagai kredit; jika ĉ_i &lt; c_i, kekurangan dibayar dari saldo kredit yang telah terkumpul.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tarif ĉ untuk setiap jenis operasi. 2. Tunjukkan di mana kredit disimpan (misal pada tiap elemen baru atau tiap bit bernilai 1). 3. Buktikan bahwa untuk setiap transisi, saldo kredit total ≥ 0, sehingga ∑ ĉ_i ≥ ∑ c_i.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pencacah biner k-bit, tetapkan biaya teramortisasi ĉ = 2 untuk INCREMENT. Saat mengubah satu bit dari 0 menjadi 1, bayar 1 satuan untuk biaya aktual dan simpan 1 kredit di bit tersebut. Saat INCREMENT berikutnya mereset bit 1 menjadi 0, biaya aktual 1 dibayar oleh kredit yang tersimpan di bit itu! Karena setiap INCREMENT mengubah paling banyak satu bit 0 → 1, saldo kredit tak pernah negatif dan biaya teramortisasi tetap 2 = O(1). Latihan: Rancang skema tarif ĉ untuk operasi Queue yang diimplementasikan dengan dua Stack (enqueue, dequeue) dan buktikan kreditnya selalu ≥ 0.</p>
<h4>Batas Cakupan</h4><p>Metode akuntansi bergantung pada intuisi lokasi penyimpanan kredit; untuk struktur data kompleks lebih sistematis memakai fungsi potensial (Subbab 13.B).</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti keterbatasan metode agregat di Bab 12.E dan menyiapkan landasan matematis fungsi potensial di Subbab 13.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.2; Erickson, Algorithms (2019), §1.8.</p>
<h4>Kesalahan umum</h4><p>Membiarkan saldo kredit menjadi negatif sementara waktu lalu berharap operasi berikutnya akan menutup utang — hal ini melanggar syarat batas atas untuk prefiks barisan.</p>
</details>
<details>
<summary><h3>B. Fungsi Potensial Φ(D_i) dan Persamaan Telescoping Energi</h3></summary>
<p><strong>Catatan:</strong> Memformalkan analisis teramortisasi sebagai fungsi keadaan struktur data Φ(D_i) layaknya energi potensial fisika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu merumuskan fungsi potensial Φ(D_i) yang memenuhi Φ(D_i) ≥ Φ(D_0) dan menghitung biaya teramortisasi ĉ_i = c_i + Φ(D_i) - Φ(D_{i-1}).</p>
<h4>Poin bahasan</h4><ul><li>Rumus dasar: ĉ_i = c_i + Φ(D_i) - Φ(D_{i-1}).</li><li>Penjumlahan teleskopik: ∑_{i=1}^{n} ĉ_i = ∑_{i=1}^{n} c_i + Φ(D_n) - Φ(D_0).</li><li>Syarat kecukupan: selama Φ(D_n) ≥ Φ(D_0) (biasanya Φ(D_0) = 0 dan Φ(D_i) ≥ 0), maka ∑ ĉ_i ≥ ∑ c_i.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi potensial Φ memetakan setiap keadaan struktur data D_i ke bilangan real Φ(D_i) yang mengukur 'energi tersimpan' siap pakai guna membiayai operasi mahal di masa depan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih fungsi keadaan Φ(D) hingga Φ(D_0) = 0 dan Φ(D_i) ≥ 0 bagi semua i. 2. Hitung perubahan potensial ΔΦ = Φ(D_i) - Φ(D_{i-1}) untuk setiap kasus operasi. 3. Hitung ĉ_i = c_i + ΔΦ dan tunjukkan batas atas konstan (atau logaritmik).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Stack dengan MULTIPOP, definisikan Φ(S) = |S| (jumlah elemen). Untuk PUSH: c_i = 1, ΔΦ = 1, maka ĉ_i = 1 + 1 = 2. Untuk POP: c_i = 1, ΔΦ = -1, maka ĉ_i = 1 - 1 = 0. Untuk MULTIPOP(S, k) yang mengeluarkan k' = min(k, |S|) elemen: c_i = k', ΔΦ = -k', maka ĉ_i = k' - k' = 0. Karena |S| ≥ 0 selalu terpenuhi, semua operasi berbiaya teramortisasi ≤ 2 = O(1). Latihan: Terapkan metode potensial pada pencacah biner dengan mendefinisikan Φ(B) = banyaknya bit bernilai 1, lalu hitung ĉ_i saat t bit 1 direset dan 1 bit 0 diset.</p>
<h4>Batas Cakupan</h4><p>Tak membahas fungsi potensial pada Fibonacci Heap atau Splay Tree secara rinci (cakupan lanjutan di Buku 01–05 Struktur Data Lanjutan).</p>
<h4>Keterkaitan</h4><p>Mengabstraksi kredit prabayar Subbab 13.A menjadi alat aljabar bersih yang dipakai pada analisis tabel dinamis di Subbab 13.C–13.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.3; Kleinberg &amp; Tardos, Algorithm Design (2005), §13.2.</p>
<h4>Kesalahan umum</h4><p>Memilih fungsi potensial yang dapat bernilai lebih kecil dari Φ(D_0) di tengah barisan operasi, sehingga ∑ ĉ_i tidak lagi menjadi batas atas sah bagi ∑ c_i.</p>
</details>
<details>
<summary><h3>C. Analisis Potensial untuk Ekspansi Tabel Dinamis</h3></summary>
<p><strong>Catatan:</strong> Membuktikan biaya teramortisasi O(1) pada penyisipan tabel dinamis memakai fungsi potensial Φ(T) = 2·num(T) - size(T).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi mengapa Φ(T) = 2·num - size tetap non-negatif dan memberi ĉ_i ≤ 3 baik saat ekspansi terjadi maupun tidak.</p>
<h4>Poin bahasan</h4><ul><li>Definisi faktor beban (load factor) α(T) = num(T) / size(T) yang selalu ≥ 1/2 setelah penyisipan pertama.</li><li>Kasus tanpa ekspansi: c_i = 1, ΔΦ = 2(num_i - num_{i-1}) = 2 ⇒ ĉ_i = 3.</li><li>Kasus dengan ekspansi: num_{i-1} = size_{i-1}, size_i = 2·size_{i-1}, c_i = num_i ⇒ ΔΦ = 2 - size_{i-1} ⇒ ĉ_i = 3.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk tabel dinamis T dengan jumlah elemen num(T) dan kapasitas teralokasi size(T), fungsi potensial ekspansi didefinisikan sebagai Φ(T) = 2·num(T) - size(T).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan selalu berlaku α(T) ≥ 1/2 sehingga Φ(T) ≥ 0. 2. Evaluasi ĉ_i saat tidak ada ekspansi (size_i = size_{i-1}). 3. Evaluasi ĉ_i saat ekspansi (size_{i-1} = num_{i-1}, size_i = 2·size_{i-1}, num_i = num_{i-1} + 1).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan tabel berkapasitas size = 8 dan penuh num = 8 (Φ = 2·8 - 8 = 8). Ketika elemen ke-9 masuk: kapasitas digandakan menjadi 16, 8 elemen lama disalin plus 1 baru ditulis sehingga biaya aktual c = 9. Potensial baru Φ' = 2·9 - 16 = 2. Maka perubahan ΔΦ = 2 - 8 = -6, sehingga biaya teramortisasi ĉ = 9 + (-6) = 3! Latihan: Jika tabel diperbesar 1,5× (bukan 2×) setiap penuh, tentukan koefisien k pada Φ(T) = k·num(T) - size(T) dan biaya teramortisasi ĉ-nya.</p>
<h4>Batas Cakupan</h4><p>Fungsi Φ(T) = 2·num - size hanya aman bila tidak ada penghapusan yang membuat α &lt; 1/2; kasus penghapusan dibahas di Subbab 13.D.</p>
<h4>Keterkaitan</h4><p>Menyajikan bukti alternatif yang lebih modular daripada metode agregat pada Subbab 12.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.4; Goodrich, Tamassia, &amp; Goldwasser, Data Structures and Algorithms in Python (2013), §5.3.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa tepat setelah tabel berekspansi dari penuh, num_i = size_i/2 + 1 sehingga faktor beban tetap sedikit di atas 1/2 dan Φ tetap positif.</p>
</details>
<details>
<summary><h3>D. Ekspansi dan Kontraksi Tabel Dinamis pada Ambang Seperempat (1/4)</h3></summary>
<p><strong>Catatan:</strong> Memecahkan masalah histeresis kontraksi tabel dinamis dengan menyusutkan kapasitas ke separuh hanya saat beban turun di bawah 1/4, memakai fungsi potensial bercabang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis operasi campuran INSERT dan DELETE dengan fungsi potensial bercabang CLRS untuk membuktikan biaya teramortisasi O(1).</p>
<h4>Poin bahasan</h4><ul><li>Aturan kontraksi aman: gandakan ke 2× saat α = 1; susutkan ke ½× hanya saat α &lt; 1/4.</li><li>Fungsi potensial bercabang: Φ(T) = 2·num - size jika α ≥ 1/2, dan Φ(T) = size/2 - num jika α &lt; 1/2.</li><li>Bukti Φ(T) = 0 tepat setelah ekspansi maupun tepat setelah kontraksi (di titik α = 1/2).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Histeresis ambang ialah jarak penyangga antara titik ekspansi (α = 1) dan titik kontraksi (α = 1/4) yang menjamin minimal n/4 operasi penghapusan atau penyisipan setelah realokasi sebelum realokasi berikutnya mungkin terjadi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi analisis ke dua rezim faktor beban α ≥ 1/2 dan α &lt; 1/2. 2. Pada DELETE saat α_{i-1} &lt; 1/2 dengan kontraksi (size_i = size_{i-1}/2, num_{i-1} = size_{i-1}/4): hitung c_i = num_i + 1 dan ΔΦ. 3. Tunjukkan ĉ_i ≤ 3 untuk INSERT maupun DELETE di kedua rezim.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan size = 16 dan num = 4 (α = 1/4, Φ = 16/2 - 4 = 4). Satu operasi DELETE membuat num = 3 (&lt; 16/4), memicu kontraksi menjadi size' = 8. Biaya aktual c = 3 + 1 = 4 (atau 3 salinan + 1 hapus). Setelah kontraksi, num' = 3 dan size' = 8 (α' = 3/8 &lt; 1/2), sehingga Φ' = 8/2 - 3 = 1. Jadi ΔΦ = 1 - 4 = -3 dan ĉ = 4 + (-3) = 1 (atau 2 tergantung konvensi hapus). Latihan: Hitung biaya teramortisasi INSERT ketika tabel berada di rezim α &lt; 1/2, misal num = 5 dan size = 16.</p>
<h4>Batas Cakupan</h4><p>Tak membahas implementasi realokasi inkremental real-time (mengalokasikan blok di latar belakang agar worst-case per operasi tetap O(1)).</p>
<h4>Keterkaitan</h4><p>Menyelesaikan tantangan terbuka yang diangkat di Bab 12.E sekaligus memperlihatkan puncak ketajaman metode potensial. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.4; Erickson, Algorithms (2019), §1.8.</p>
<h4>Kesalahan umum</h4><p>Memakai satu rumus linier Φ(T) = 2·num - size untuk kedua rezim sehingga Φ bernilai negatif ketika α &lt; 1/2.</p>
</details>
<details>
<summary><h3>E. Panduan Memilih Metode Agregat, Akuntansi, atau Potensial</h3></summary>
<p><strong>Catatan:</strong> Mengulas kelebihan ketiga teknik analisis teramortisasi dan menyajikan pohon keputusan praktis untuk memilih metode yang paling efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih metode analisis teramortisasi yang paling ringkas dan aman sesuai karakteristik barisan operasi struktur data.</p>
<h4>Poin bahasan</h4><ul><li>Metode Agregat: terbaik bila semua operasi sejenis atau ada satu jumlah global yang jelas.</li><li>Metode Akuntansi: terbaik bila kredit melekat alami pada objek/item fisik di struktur data.</li><li>Metode Potensial: terbaik untuk operasi campuran dengan banyak jenis transisi keadaan dan ambang batas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ketiga metode analisis teramortisasi (agregat, akuntansi, potensial) setara dalam kekuatan pembuktian, tetapi berbeda pada sudut pandang pembukuan dan kemudahan aljabar.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek apakah total biaya n operasi langsung terlihat lewat penjumlahan sigma (pakai Agregat). 2. Jika tidak, cek apakah tiap item membawa 'tabungan' sendiri saat masuk (pakai Akuntansi). 3. Jika operasi saling membalikkan keadaan seperti insert/delete atau rotasi pohon, rumuskan ukuran ketidakseimbangan sebagai Φ(D) (pakai Potensial).</p>
<h4>Contoh &amp; latihan</h4><p>Pada masalah implementasi Queue memakai dua Stack (Inbox dan Outbox): dengan Metode Agregat, tiap elemen maksimal di-push ke Inbox (1), di-pop dari Inbox (1), di-push ke Outbox (1), dan di-pop dari Outbox (1) ⇒ total ≤ 4n ⇒ O(1). Dengan Metode Potensial, Φ = |Inbox| memberi ĉ_enqueue = 2 dan ĉ_dequeue = 0. Keduanya sah, tetapi untuk kasus ini Agregat maupun Potensial sama ringkasnya. Latihan: Pilih metode terbaik untuk menganalisis struktur data 'Min-Stack' dengan operasi push, pop, dan get_min dalam O(1), lalu buktikan.</p>
<h4>Batas Cakupan</h4><p>Menutup bahasan inti analisis teramortisasi sebelum berpindah ke katalog kompleksitas struktur data pada Bab 14.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 12 dan Bab 13 sebagai satu kesatuan teknik amortisasi yang digunakan di Bab 14. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §16.1–§16.3; Skiena, Algorithm Design Manual Ed. 3 (2020), §3.1.</p>
<h4>Kesalahan umum</h4><p>Berusaha membuktikan biaya teramortisasi untuk barisan yang dimulai dari struktur data yang sudah terisi penuh (Φ(D_0) ≠ 0) tanpa menyertakan suku Φ(D_0) pada batas total biaya.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Kompleksitas Operasi Struktur Data Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kompleksitas waktu (terbaik, rata-rata, terburuk, teramortisasi) dan kompleksitas ruang untuk operasi dasar pada struktur data inti tanpa merancang ulang implementasinya.</p>
<details>
<summary><h3>A. Array Statis, Dynamic Array, dan Linked List (Singly vs Doubly)</h3></summary>
<p><strong>Catatan:</strong> Mengulas matriks biaya akses indeks, penyisipan awal/tengah/akhir, dan penghapusan antara memori kontigu dan memori berpenunjuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membandingkan kompleksitas operasi akses acak, sisip, dan hapus pada Array Statis, Dynamic Array, Singly Linked List, dan Doubly Linked List.</p>
<h4>Poin bahasan</h4><ul><li>Akses indeks ke-i: Θ(1) pada Array berkat aritmetika pointer `base + i·size`, vs Θ(n) pada Linked List.</li><li>Sisip/hapus di awal: Θ(n) pada Array (menggeser n elemen) vs Θ(1) pada Linked List.</li><li>Sisip/hapus di akhir: O(1) teramortisasi pada Dynamic Array (O(n) worst-case saat resize) vs Θ(1) pada Linked List dengan tail pointer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Akses acak (random access) ialah kemampuan membaca atau menulis elemen pada sembarang indeks i dalam waktu O(1) terlepas dari nilai i dan ukuran struktur n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi lokasi operasi (kepala, tengah pada indeks i, atau ekor). 2. Periksa apakah pointer ke simpul target sudah tersedia atau harus dicari lebih dulu. 3. Hitung apakah elemen lain perlu digeser (Array) atau cukup memindah pointer (Linked List).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Doubly Linked List dengan pointer `tail` dan referensi langsung ke simpul tengah `node_x`: menghapus `node_x` hanya butuh 4 pembaruan pointer dalam Θ(1), sedangkan pada Singly Linked List (tanpa pointer ke simpul sebelumnya) menghapus `node_x` di akhir masih butuh penelusuran dari `head` selama Θ(n). Latihan: Susun tabel matriks 4×5 berisi kompleksitas akses, sisip depan, sisip akhir, hapus depan, dan hapus akhir untuk Array, Dynamic Array, Singly LL, dan Doubly LL.</p>
<h4>Batas Cakupan</h4><p>Tak membahas kode implementasi rinci struktur data berantai (cakupan penuh ada pada Buku 01–05 Struktur Data).</p>
<h4>Keterkaitan</h4><p>Menerapkan hasil amortisasi tabel dinamis Bab 12–13 dan menyiapkan landasan analisis cache pada Bab 17. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020), §3.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §10.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap menghapus simpul terakhir pada Singly Linked List dengan pointer `tail` berbiaya O(1), padahal pointer `tail` tetap butuh simpul sebelum-terakhir yang pencariannya O(n).</p>
</details>
<details>
<summary><h3>B. Stack, Queue, Deque, dan Operasi Terkait Min/Max</h3></summary>
<p><strong>Catatan:</strong> Menganalisis kompleksitas operasi LIFO/FIFO berbasis larik sirkular maupun daftar berantai, serta cara menjaga get_min() tetap Θ(1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memverifikasi biaya Θ(1) pada Stack, Queue (circular buffer), dan Deque, serta menghindari jebakan O(n) pada Queue berbasis array biasa.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa `dequeue` pada array standar (memakai `pop(0)` di Python) berbiaya Θ(n), sedangkan circular buffer berbiaya Θ(1).</li><li>Operasi Stack/Deque dengan auxiliary stack untuk mendukung `get_min()` dalam Θ(1) waktu dan Θ(n) ruang.</li><li>Implikasi penggunaan `collections.deque` dibanding `list` untuk antrean FIFO berkinerja tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Buffer sirkular (circular buffer) ialah larik berkapasitas N dengan dua indeks `head` dan `tail` yang bergerak modulo N sehingga operasi penambahan dan penghapusan di kedua ujung tetap Θ(1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung indeks maju secara sirkular dengan `(idx + 1) % N`. 2. Pastikan pengubahan ukuran (resize) tetap menggandakan kapasitas agar operasi tetap O(1) teramortisasi. 3. Untuk antrean prioritas, beralihlah ke Heap (Subbab 14.D).</p>
<h4>Contoh &amp; latihan</h4><p>Memproses n = 100.000 pesan memakai `list.pop(0)` di Python memakan ∑_{i=1}^{100000} (100000 - i) ≈ 5 × 10⁹ pergeseran elemen (~2,5 detik), sedangkan memakai `deque.popleft()` memakan tepat 100.000 operasi O(1) (~8 milidetik). Latihan: Rancang analisis waktu dan ruang untuk mengimplementasikan `get_max()` dalam Θ(1) pada struktur Queue.</p>
<h4>Batas Cakupan</h4><p>Tak membahas implementasi lock-free concurrent queue.</p>
<h4>Keterkaitan</h4><p>Melanjutkan perbandingan Array vs Linked List dari Subbab 14.A dan langsung relevan dengan jebakan wawancara di Bab 18. Sumber: Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §10.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan `array.shift()` (JavaScript) atau `list.pop(0)` (Python) di dalam loop BFS/antrean dan mengira operasinya O(1), sehingga algoritma linear berubah diam-diam menjadi O(n²).</p>
</details>
<details>
<summary><h3>C. Hash Table: Kasus Rata-Rata O(1) vs Kasus Terburuk O(n)</h3></summary>
<p><strong>Catatan:</strong> Menganalisis ketergantungan kinerja tabel hash pada faktor beban α = n/m, fungsi hash seragam, serta biaya teramortisasi rehashing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan kompleksitas ekspektasi O(1 + α) pada hash table berantai/probing dari kasus terburuk O(n) saat seluruh kunci bertabrakan.</p>
<h4>Poin bahasan</h4><ul><li>Asumsi Simple Uniform Hashing: setiap kunci berpeluang sama 1/m masuk ke tiap slot.</li><li>Pencarian dengan chaining: gagal Θ(1 + α), berhasil Θ(1 + α), dengan α = n/m dijaga konstan ≤ 0,75–1.</li><li>Rehashing berkala saat α melampaui ambang batas: O(n) terburuk tunggal, O(1) teramortisasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor beban (load factor) α pada tabel hash dengan n elemen tersimpan dan m slot ember ialah α = n / m.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi waktu hitung fungsi hash untuk kunci sepanjang L bit/karakter: Θ(L) (bukan O(1) bila string panjang!). 2. Pada α = O(1), panjang rantai rata-rata ialah α = O(1). 3. Pada kasus terburuk semua n kunci di satu slot, pencarian menjadi Θ(n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada tabel hash berisi n = 1.000.000 string sepanjang rata-rata L = 50 karakter dengan m = 2.000.000 slot (α = 0,5): rata-rata jumlah perbandingan per kueri ialah 1 + 0,5 = 1,5 slot, namun penghitungan hash dan perbandingan string tetap memakan Θ(L) = 50 langkah karakter. Jika seluruh kunci memiliki nilai hash sama (serangan HashDoS), pencarian jatuh ke Θ(n·L). Latihan: Pada open addressing linear probing dengan α = 0,8, hitung perkiraan rata-rata jumlah probe untuk pencarian gagal menurut rumus Knuth ½(1 + 1/(1-α)²).</p>
<h4>Batas Cakupan</h4><p>Tak membahas detail algoritma kriptografi hash (SHA-256) maupun rancangan Cuckoo Hashing secara mendalam.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan analisis probabilistik Bab 6.D dan amortisasi ekspansi Bab 12.D pada struktur kamus paling populer di industri. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §11.2–§11.4; Kleinberg &amp; Tardos, Algorithm Design (2005), §13.6.</p>
<h4>Kesalahan umum</h4><p>Menganggap akses Hash Map selalu O(1) mutlak tanpa memperhitungkan panjang kunci string L dan risiko tabrakan O(n) pada kasus terburuk.</p>
</details>
<details>
<summary><h3>D. Binary Heap dan Pembuktian Build-Heap Berbiaya Linear Θ(n)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa operasi `insert` dan `extract-min` berbiaya O(log n), sementara membangun heap dari larik acak lewat `heapify` bawah-ke-atas hanya berbiaya Θ(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan kompleksitas Θ(n) algoritma Floyd Build-Heap memakai deret ∑ h / 2^h dan membedakannya dari penyisipan berulang O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Operasi tunggal `insert` (sift-up) dan `extract-min` (sift-down): maksimal setinggi pohon ⌊log₂ n⌋ = O(log n).</li><li>Pendekatan naif membangun heap (n kali `insert`): ∑_{i=1}^{n} log i = Θ(n log n).</li><li>Pendekatan bottom-up `build-heap`: jumlah simpul di ketinggian h adalah ≤ ⌈n / 2^(h+1)⌉, total biaya ∑_{h=0}^{⌊log n⌋} (n / 2^(h+1)) · O(h) = O(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Binary Heap ialah pohon biner hampir lengkap yang disimpan dalam larik dan memenuhi sifat heap (nilai induk ≤ atau ≥ nilai anak-anaknya).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan identitas deret tak hingga ∑_{h=0}^{∞} h · x^h = x / (1 - x)². 2. Substitusi x = 1/2 sehingga ∑ h / 2^h = (1/2) / (1/4) = 2. 3. Kalikan dengan faktor n/2 untuk membuktikan biaya total Build-Heap ≤ 2n = Θ(n).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 1.048.575 (2²⁰ - 1) elemen: membangun heap lewat n kali `insert` dari atas melakukan hingga ~19 juta perbandingan, sedangkan `build-heap` bottom-up membiarkan 524.288 daun (ketinggian 0) diam, menggeser 262.144 simpul maksimal 1 tingkat, 131.072 simpul maksimal 2 tingkat, dst., dengan total maksimal ≤ 2n ≈ 2,1 juta langkah (Θ(n)). Latihan: Hitung jumlah pertukaran maksimum eksak pada `build-heap` bottom-up untuk pohon lengkap dengan n = 31 simpul.</p>
<h4>Batas Cakupan</h4><p>Tak membahas Fibonacci Heap maupun Binomial Heap secara implementatif.</p>
<h4>Keterkaitan</h4><p>Menerapkan teknik penjumlahan deret Bab 5.E dan loop geometrik Bab 8.C serta digunakan pada Heapsort di Bab 15. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §6.1–§6.3; Kleinberg &amp; Tardos, Algorithm Design (2005), §2.5.</p>
<h4>Kesalahan umum</h4><p>Mengira membangun heap dari larik tak terurut selalu membutuhkan waktu O(n log n) karena ada n simpul yang masing-masing diproses dengan `heapify` O(log n).</p>
</details>
<details>
<summary><h3>E. Binary Search Tree (Seimbang vs Miring) dan Union-Find O(α(n))</h3></summary>
<p><strong>Catatan:</strong> Mengkontraskan kompleksitas BST tak seimbang O(n) dengan pohon seimbang O(log n) serta menganalisis tarif hampir-konstan O(α(n)) pada Union-Find.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menjelaskan mengapa BST memerlukan penyeimbangan AVL/Red-Black agar kueri tetap Θ(log n) serta efek optimasi path compression pada Union-Find.</p>
<h4>Poin bahasan</h4><ul><li>BST standar pada masukan terurut terdegenerasi menjadi Linked List berheight h = n - 1 ⇒ O(n).</li><li>Pohon seimbang (AVL, Red-Black): tinggi h ≤ 2·log₂(n + 1) ⇒ pencarian, sisip, hapus dijamin Θ(log n).</li><li>Union-Find dengan Union-by-Rank saja: O(log n) terburuk; ditambah Path Compression: O(α(n)) teramortisasi per operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tinggi pohon berakar h ialah jumlah tepi pada jalur terpanjang dari akar ke daun. Struktur data Union-Find (Disjoint Set) mengelola partisi himpunan saling lepas lewat operasi `find` dan `union`.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pada BST, nyatakan semua biaya pencarian/sisip/hapus sebagai Θ(h). 2. Untuk pohon seimbang, buktikan h = Θ(log n). 3. Untuk m operasi Union-Find atas n elemen dengan rank + path compression, total biayanya ialah O(m · α(n)).</p>
<h4>Contoh &amp; latihan</h4><p>Menyisipkan 1.000.000 angka berurutan 1..10⁶ ke BST tanpa penyeimbangan memberi tinggi pohon 999.999 (Θ(n) per kueri, sangat lambat dan berisiko stack overflow), sedangkan Red-Black Tree menjaga tinggi maksimal 2·log₂(10⁶ + 1) ≈ 40 tingkat (Θ(log n)). Pada Union-Find dengan 10⁶ elemen, α(10⁶) = 4, sehingga hampir setara O(1) secara praktis. Latihan: Tunjukkan urutan penyisipan 7 angka {1,2,3,4,5,6,7} ke BST kosong yang memberi tinggi minimum h = 2 vs tinggi maksimum h = 6.</p>
<h4>Batas Cakupan</h4><p>Tak membahas algoritma rotasi AVL/Red-Black maupun aplikasi Kruskal MST (dibahas di Buku 11).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dengan menghubungkan fungsi ultra-lambat α(n) dari Bab 5.D ke struktur data nyata sebelum membahas algoritma pengurutan di Bab 15. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §13.1 &amp; §19.3–§19.4; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.5 &amp; §3.3.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan setiap operasi Binary Search Tree otomatis O(log n) tanpa memastikan adanya mekanisme penyeimbangan tinggi pohon.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Analisis Kompleksitas Algoritma Pencarian dan Pengurutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kompleksitas algoritma pencarian dan pengurutan klasik, membuktikan batas bawah Ω(n log n) pohon keputusan, serta menganalisis pengurutan non-perbandingan.</p>
<details>
<summary><h3>A. Batas Bawah Pohon Keputusan Ω(n log n) untuk Pengurutan Perbandingan</h3></summary>
<p><strong>Catatan:</strong> Membuktikan batas teoretis mendasar bahwa tidak ada algoritma pengurutan berbasis perbandingan yang dapat berjalan lebih cepat dari Ω(n log n) di kasus terburuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyusun bukti batas bawah pohon keputusan memakai jumlah permutasi n! dan aproksimasi Stirling.</p>
<h4>Poin bahasan</h4><ul><li>Model pohon keputusan biner: simpul dalam = perbandingan a_i ≤ a_j; daun = salah satu dari n! permutasi.</li><li>Syarat tinggi pohon h agar dapat menampung seluruh daun: 2^h ≥ n!.</li><li>Penurunan h ≥ log₂(n!) = Ω(n log n) menggunakan Bab 5.C.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pohon keputusan (decision tree) untuk algoritma pengurutan perbandingan ialah pohon biner penuh yang memodelkan seluruh kemungkinan urutan perbandingan elemen untuk masukan berukuran n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah daun minimal yang harus ada untuk membedakan semua urutan masukan: L ≥ n!. 2. Gunakan sifat pohon biner tinggi h memiliki maksimal 2^h daun: 2^h ≥ n!. 3. Ambil logaritma basis 2: h ≥ log₂(n!) = Ω(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mengurutkan n = 5 elemen, ada 5! = 120 kemungkinan permutasi. Karena 2⁶ = 64 &lt; 120 ≤ 128 = 2⁷, setiap algoritma berbasis perbandingan membutuhkan setidaknya h = ⌈log₂(120)⌉ = 7 perbandingan pada kasus terburuk (tidak mungkin dilakukan hanya dalam 6 perbandingan). Latihan: Tentukan jumlah perbandingan minimum teoretis untuk mengurutkan 4 elemen dan 6 elemen memakai batas ⌈log₂(n!)⌉.</p>
<h4>Batas Cakupan</h4><p>Batas bawah Ω(n log n) hanya berlaku bagi algoritma yang semata-mata mengandalkan perbandingan antar-elemen, tidak berlaku bagi pengurutan berbasis kunci digit (Subbab 15.D).</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung hasil log(n!) dari Bab 5.C dan menjelaskan mengapa Merge Sort dan Heapsort bersifat optimal secara asimtotik. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §8.1; Kleinberg &amp; Tardos, Algorithm Design (2005), §5.2.</p>
<h4>Kesalahan umum</h4><p>Mengklaim bahwa tidak ada algoritma pengurutan apa pun yang bisa berjalan dalam O(n), padahal Counting Sort dan Radix Sort mampu menembus Ω(n log n) karena tidak membandingkan pasangan elemen.</p>
</details>
<details>
<summary><h3>B. Perbandingan Kompleksitas Waktu &amp; Ruang Pengurutan Kuadratik vs Log-Linear</h3></summary>
<p><strong>Catatan:</strong> Mengulas Selection Sort, Insertion Sort, Merge Sort, dan Heapsort dari sisi kasus terbaik, rata-rata, terburuk, serta kebutuhan auxiliary space.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memilih algoritma pengurutan yang tepat berdasarkan kendala waktu terburuk, memori ekstra O(1) vs O(n), dan kondisi hampir terurut.</p>
<h4>Poin bahasan</h4><ul><li>Insertion Sort: best Θ(n), avg/worst Θ(n²), aux space O(1), adaptif pada data hampir terurut.</li><li>Selection Sort: selalu Θ(n²) di best, avg, dan worst karena tetap mencari minimum tiap iterasi.</li><li>Merge Sort: selalu Θ(n log n), aux space Θ(n); Heapsort: selalu Θ(n log n), aux space O(1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma pengurutan adaptif ialah algoritma yang mempercepat eksekusinya (misal menuju O(n)) ketika masukan sudah sebagian terurut, sedangkan algoritma in-place membatasi ruang tambahan di O(1) atau O(log n).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi kendala memori: jika S_aux = O(1) wajib, eliminasi Merge Sort standar. 2. Evaluasi kendala worst-case: jika Θ(n²) dilarang mutlak, gunakan Heapsort atau Merge Sort (atau Introsort). 3. Evaluasi ukuran n kecil (&lt; 32) atau data hampir terurut: Insertion Sort unggul karena faktor konstanta kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sistem tertanam dengan RAM sangat terbatas yang menyortir n = 500.000 catatan sensor dengan garansi waktu ketat, Merge Sort butuh tambahan ~4 MB untuk salinan larik (Θ(n)), sedangkan Heapsort menyelesaikan dalam Θ(n log n) waktu dengan hanya ~3 variabel tambahan (Θ(1) ruang). Latihan: Jelaskan mengapa pada masukan sudah terurut [1..10000], Insertion Sort melakukan 9.999 perbandingan sedangkan Selection Sort melakukan 49.995.000 perbandingan.</p>
<h4>Batas Cakupan</h4><p>Tak membahas rincian implementasi rekursif Merge Sort (dibahas di Buku 07).</p>
<h4>Keterkaitan</h4><p>Menyintesis analisis struktur kontrol (Bab 8), Teorema Master (Bab 11), dan analisis ruang (Bab 7) pada domain pengurutan. Sumber: Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §2.1–§2.4; Skiena, Algorithm Design Manual Ed. 3 (2020), §4.1–§4.5.</p>
<h4>Kesalahan umum</h4><p>Memilih Selection Sort untuk data hampir terurut karena mengira semua algoritma kuadratik berkinerja O(n) pada data yang sudah terurut.</p>
</details>
<details>
<summary><h3>C. Analisis Kasus Terburuk Θ(n²) vs Ekspektasi Θ(n log n) pada Quicksort</h3></summary>
<p><strong>Catatan:</strong> Membedah kesenjangan tajam antara kasus terburuk partisi timpang Quicksort dengan jaminan ekspektasi Θ(n log n) saat pivot dipilih secara acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menurunkan rekurensi kasus terburuk Quicksort T(n) = T(n-1) + Θ(n) serta membuktikan mengapa pemilihan pivot acak menjamin ekspektasi Θ(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Partisi selalu terburuk (0 dan n-1): T(n) = T(n-1) + Θ(n) = Θ(n²), dengan ruang stack O(n).</li><li>Partisi selalu proporsional (misal 1:99): tetap T(n) = T(n/100) + T(99n/100) + Θ(n) = Θ(n log n).</li><li>Pivot acak: peluang membandingkan elemen berjarak k di urutan terurut adalah 2 / (k + 1), menghasilkan ∑∑ 2/(j - i + 1) = Θ(n log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partisi seimbang secara proporsional terjadi bila pivot selalu membagi larik ke ukuran paling banyak α·n dan (1-α)·n untuk konstanta tetap 0 &lt; α ≤ 1/2.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk pivot acak, urutkan elemen secara konseptual z₁ &lt; z₂ &lt; ... &lt; z_n. 2. Elemen z_i dan z_j dibandingkan tepat jika salah satu dari keduanya dipilih sebagai pivot pertama dari himpunan {z_i, ..., z_j}, berpeluang 2/(j - i + 1). 3. Jumlahkan E[C] = ∑_{i=1}^{n-1} ∑_{j=i+1}^{n} 2/(j - i + 1) ≤ 2n·H_n = Θ(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada larik berukuran n = 10.000 yang sudah terurut menaik, memilih elemen terakhir sebagai pivot memicu 49.995.000 perbandingan (Θ(n²)) dan kedalaman stack 10.000 frame. Dengan memilih pivot secara acak seragam, ekspektasi jumlah perbandingannya turun menjadi ≈ 2·10000·ln(10000) ≈ 184.206 perbandingan dan kedalaman stack ekspektasi O(log n). Latihan: Tunjukkan memakai pohon rekursi (Bab 10.B) bahwa jika partisi bergantian antara kasus terbaik (n/2, n/2) dan terburuk (0, n-1), kompleksitasnya tetap Θ(n log n).</p>
<h4>Batas Cakupan</h4><p>Tak membahas detail skema partisi Hoare vs Lomuto secara koding penuh (dibahas di Buku 07).</p>
<h4>Keterkaitan</h4><p>Menerapkan linearitas ekspektasi (Bab 6.C), pohon tak seimbang (Bab 10.B), dan deret harmonik (Bab 5.E) pada algoritma pengurutan paling penting di industri. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §7.2–§7.4; Kleinberg &amp; Tardos, Algorithm Design (2005), §13.5.</p>
<h4>Kesalahan umum</h4><p>Mengira ruang tumpukan rekursi terburuk Quicksort ialah O(log n); tanpa tail-call elimination pada partisi lebih kecil, stack terburuknya ialah O(n).</p>
</details>
<details>
<summary><h3>D. Pengurutan Linear Non-Perbandingan: Counting Sort dan Radix Sort</h3></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana pemanfaatan sifat bilangan bulat rentang terbatas k atau jumlah digit d menembus batas bawah Ω(n log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis kompleksitas Θ(n + k) pada Counting Sort dan Θ(d·(n + k)) pada Radix Sort serta menentukan kapan keduanya kalah dari Θ(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Counting Sort: butuh waktu Θ(n + k) dan ruang ekstra Θ(n + k) untuk kunci bulat di [0..k].</li><li>Ambang efisiensi Counting Sort: linear Θ(n) hanya jika k = O(n); jika k = n² maka menjadi Θ(n²).</li><li>Radix Sort berbasis d digit basis b: biaya Θ(d·(n + b)); untuk bilangan 32-bit b = 2⁸ memberi d = 4 pass Θ(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pengurutan non-perbandingan memakai nilai numerik atau digit kunci langsung sebagai alamat indeks larik pencacah alih-alih membandingkan pasangan elemen secara relatif.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi rentang nilai kunci k (Counting Sort) atau jumlah digit d dan basis b (Radix Sort). 2. Pada Radix Sort untuk nilai maksimal U, pilih b ≈ n sehingga d = ⌈log_n U⌉ dan total biaya Θ((n + b)·log_b U). 3. Periksa syarat agar d·(n + b) &lt; n log n.</p>
<h4>Contoh &amp; latihan</h4><p>Mengurutkan n = 100.000 bilangan bulat dalam rentang 0..10⁹: Counting Sort langsung membutuhkan larik pencacah berukuran 10⁹ (~4 GB RAM, sangat tidak layak karena k ≫ n). Sebaliknya, Radix Sort basis b = 2¹⁶ = 65.536 hanya butuh d = 2 putaran dengan larik pencacah 65.536 elemen (~256 KB), memberi biaya 2·(100.000 + 65.536) ≈ 331 ribu langkah — jauh lebih cepat dari n log₂ n ≈ 1,66 juta langkah. Latihan: Tentukan nilai rentang kunci k = f(n) di mana Counting Sort mulai lebih lambat secara asimtotik daripada Merge Sort.</p>
<h4>Batas Cakupan</h4><p>Tak membahas Bucket Sort pada distribusi seragam kontinu [0, 1) secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menjelaskan pengecualian atas batas bawah Subbab 15.A dan menegaskan pentingnya analisis multi-parameter (n, k, d). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §8.2–§8.3; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §5.1.</p>
<h4>Kesalahan umum</h4><p>Mengatakan Radix Sort selalu O(n) tanpa menyebut bahwa jumlah digit d = Ω(log n) jika seluruh n kunci harus unik.</p>
</details>
<details>
<summary><h3>E. Binary Search Θ(log n) vs Interpolation Search O(log log n)</h3></summary>
<p><strong>Catatan:</strong> Mengulas pencarian biner yang buta atas distribusi nilai dengan pencarian interpolasi yang memanfaatkan proporsi nilai pada data terdistribusi seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan batas ketat pencarian biner Θ(log n) serta memahami kondisi tercapainya O(log log n) vs kasus terburuk Θ(n) pada Interpolation Search.</p>
<h4>Poin bahasan</h4><ul><li>Binary Search: T(n) = T(n/2) + Θ(1) ⇒ worst/avg Θ(log n), best Θ(1), ruang iteratif O(1).</li><li>Batas bawah pencarian berbasis perbandingan pada larik terurut adalah Ω(log n).</li><li>Interpolation Search: pada distribusi seragam rata-rata O(log log n), tetapi pada distribusi eksponensial jatuh ke Θ(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Interpolation Search memperkirakan posisi kunci target x di antara A[low] dan A[high] lewat rumus proporsi linier pos = low + ⌊((x - A[low])·(high - low)) / (A[high] - A[low])⌋.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Binary Search membagi rentang tepat 1/2 tiap langkah → maksimal ⌊log₂ n⌋ + 1 perbandingan. 2. Interpolation Search pada data seragam mengecilkan rentang n menjadi ~√n per langkah: T(n) = T(√n) + 1 ⇒ Θ(log log n) (sesuai Bab 9.D!). 3. Pada data miring (misal pangkat dua), posisi tebakan hanya maju +1 per langkah ⇒ Θ(n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada buku telepon digital berisi n = 10⁹ entri yang terdistribusi seragam, Binary Search butuh maksimal 30 langkah (log₂ 10⁹ ≈ 29,9), sedangkan Interpolation Search rata-rata hanya butuh log₂(log₂ 10⁹) ≈ 5 langkah. Namun jika data berisi [1, 2, 3, ..., 999, 10⁹] dan targetnya 998, Interpolation Search menebak indeks 0 dan bergeser +1 sebanyak ~998 kali (Θ(n)). Latihan: Hitung langkah pertama dan kedua tebakan indeks Interpolation Search mencari nilai 25 pada larik [10, 20, 30, 40, 50, 60, 70, 80, 90, 100].</p>
<h4>Batas Cakupan</h4><p>Tak membahas Exponential Search atau Ternary Search pada fungsi unimodal.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kembali solusi rekurensi T(√n) + 1 dari Bab 9.D dan menutup Bab 15 sebelum beralih ke pemrosesan string dan bit pada Bab 16. Sumber: Sedgewick &amp; Flajolet, Analysis of Algorithms Ed. 2 (2013), Bab 1 &amp; 3; Skiena, Algorithm Design Manual Ed. 3 (2020), §4.9.</p>
<h4>Kesalahan umum</h4><p>Memakai Interpolation Search pada data berdistribusi miring atau memiliki nilai pencilan ekstrem sehingga kinerjanya jauh lebih buruk dari Binary Search.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Kompleksitas Pemrosesan String dan Operasi Bitwise</h2></summary>
<p><strong>Catatan:</strong> Bab ini membongkar biaya tersembunyi pada manipulasi string (immutability), operasi bilangan besar di luar word mesin, operasi bitwise O(1), dan jebakan backtracking regex.</p>
<details>
<summary><h3>A. Biaya Tersembunyi Konkatenasi String dalam Loop O(n²) vs StringBuilder O(n)</h3></summary>
<p><strong>Catatan:</strong> Mengurai alasan menggabungkan string berulang dengan operator `+` pada bahasa bertipe string immutable (Java, Python, C#, JS) memakan waktu kuadratik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan kompleksitas Θ(n²) konkatenasi berulang string immutable serta reduksinya menjadi Θ(n) memakai buffer dinamis.</p>
<h4>Poin bahasan</h4><ul><li>Sifat immutable string: setiap operasi `s = s + c` mengalokasikan string baru dan menyalin seluruh karakter sebelumnya.</li><li>Total karakter tersalin untuk n penambahan panjang 1: 1 + 2 + ... + n = n(n+1)/2 = Θ(n²).</li><li>Solusi StringBuilder / `''.join(list)`: menampung fragmen di dynamic array lalu menyalin sekali di akhir ⇒ Θ(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>String immutable ialah objek teks yang isinya tidak dapat diubah di tempat setelah diciptakan, sehingga setiap penggabungan atau pemotongan memberi salinan memori baru.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Misalkan panjang string bertambah k karakter di tiap dari m iterasi. 2. Total penyalinan pada konkatenasi langsung ialah ∑_{i=1}^{m} i·k = Θ(m²·k). 3. Dengan buffer dinamis (StringBuilder), total biaya teramortisasi menjadi Θ(m·k).</p>
<h4>Contoh &amp; latihan</h4><p>Menggabungkan n = 100.000 karakter satu per satu dengan `s += ch` (tanpa optimasi khusus kompiler) menyalin sekitar 5 × 10⁹ karakter (Θ(n²)), sedangkan memasukkan ke list lalu memanggil `''.join(parts)` di akhir hanya menyalin 100.000 karakter dua kali (Θ(n)). Latihan: Hitung jumlah total karakter yang disalin jika Anda menggabungkan 1.000 potongan string yang masing-masing panjangnya 10 karakter secara berurutan memakai `+`.</p>
<h4>Batas Cakupan</h4><p>Tak membahas optimasi khusus CPython untuk kasus `s += ...` dengan reference count 1 yang tidak portabel antar-bahasa maupun dalam ekspresi kompleks.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan deret aritmetika Bab 5.E dan dynamic array Bab 12.D pada masalah pemrograman sehari-hari. Sumber: Gayle Laakmann McDowell, Cracking the Coding Interview, Ed. 6 (2015), Bab 1; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §5.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap `s = s + char` selalu berbiaya O(1) seperti `list.append(char)`.</p>
</details>
<details>
<summary><h3>B. Perbandingan String, Pencocokan Pola Naif O(n·m), dan Rolling Hash</h3></summary>
<p><strong>Catatan:</strong> Menganalisis kompleksitas operasi dasar pembandingan dua string serta pencocokan pola substring pada teks panjang n dengan pola panjang m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menentukan biaya terburuk dan terbaik perbandingan string, pencocokan pola naif O((n-m+1)·m), serta peran rolling hash dalam memangkas ke rata-rata O(n + m).</p>
<h4>Poin bahasan</h4><ul><li>Pembandingan dua string panjang m dan n: best Θ(1) (beda di huruf pertama), worst Θ(min(m, n)).</li><li>Pencocokan pola naif: worst-case Θ((n - m + 1)·m) saat teks `'AAAA...A'` dicocokkan dengan `'AAAB'`.</li><li>Rolling hash (Rabin-Karp): menghitung hash jendela baru dalam O(1), rata-rata O(n + m), terburuk O(n·m).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rolling hash ialah fungsi hash yang nilai hash untuk jendela geser T[i+1..i+m] dapat diperbarui dalam waktu O(1) dari nilai hash T[i..i+m-1] dengan mengurangkan suku karakter keluar dan menambahkan suku karakter masuk.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pembandingan string berbiaya O(min(|s₁|, |s₂|)). 2. Pencocokan naif menggeser jendela (n - m + 1) kali × m perbandingan = O(n·m). 3. Rolling hash polinomial: H_{i+1} = (d·(H_i - T[i]·d^{m-1}) + T[i+m]) mod q dalam Θ(1) per geseran.</p>
<h4>Contoh &amp; latihan</h4><p>Mencari pola panjang m = 1.000 di dalam teks sepanjang n = 1.000.000 di mana keduanya terdiri dari huruf `'A'` dan diakhiri `'B'` pada pola: metode naif melakukan ~10⁶ × 1000 = 10⁹ perbandingan karakter. Metode Rabin-Karp dengan modulus prima besar membandingkan angka hash dalam O(1) per posisi dan hanya memverifikasi string utuh saat hash cocok, sehingga berjalan dalam ~10⁶ langkah (O(n + m)). Latihan: Hitung jumlah perbandingan karakter eksak algoritma pencocokan naif saat mencari pola `'AAAB'` (m=4) di dalam teks `'AAAAAAAAAA'` (n=10).</p>
<h4>Batas Cakupan</h4><p>Tak membahas pembangunan tabel fungsi prefiks KMP maupun algoritma Boyer-Moore secara penuh.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teknik hashing Bab 14.C ke pemrosesan teks dan teknik Sliding Window pada Bab 18. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §32.1–§32.2; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.5.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap pernyataan `if (str1 == str2)` selalu memakan waktu O(1) di dalam analisis kompleksitas pengurutan string.</p>
</details>
<details>
<summary><h3>C. Kompleksitas Operasi Bitwise pada Model Word RAM</h3></summary>
<p><strong>Catatan:</strong> Menganalisis operasi manipulasi bit (`&amp;`, `|`, `^`, `&lt;&lt;`, `&gt;&gt;`) dalam model Word RAM berlebar kata w = Θ(log n) serta trik penghitungan bit aktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan operasi bitwise berbiaya O(1) pada bilangan 64-bit dengan algoritma penghitungan bit berbiaya O(w) vs O(popcount).</p>
<h4>Poin bahasan</h4><ul><li>Operasi dasar `&amp;`, `|`, `^`, `~`, geser bit, dan `n &amp; (n - 1)` (hapus bit-1 terendah) berbiaya O(1) di Word RAM.</li><li>Menghitung jumlah bit 1 (popcount) dengan loop geser kanan: O(w) = O(log n) untuk nilai N.</li><li>Algoritma Brian Kernighan `while (n) { n &amp;= n - 1; count++; }`: hanya butuh Θ(k) dengan k = jumlah bit 1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model Word RAM mengasumsikan prosesor beroperasi pada kata memori berukuran w bit (biasanya w = 32 atau 64, dengan w ≥ log₂ n) sehingga operasi logika dan aritmetika per kata selesai dalam 1 siklus O(1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji apakah bilangan bulat N ≤ 2^w dapat ditampung dalam 1 word mesin. 2. Operasi logika tingkat-word berbiaya Θ(1). 3. Pengulangan bergantung bit berbiaya Θ(w) jika memeriksa semua bit, atau Θ(k) jika melompati bit 0 dengan trik Kernighan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk bilangan N = 2³⁰ = 1.073.741.824 (hanya memiliki 1 bit aktif): loop `n &gt;&gt;= 1` memeriksa semua 31 bit hingga 0 (31 iterasi), sedangkan loop Brian Kernighan `n &amp;= (n - 1)` langsung menghapus bit ke-30 pada iterasi pertama dan berhenti (1 iterasi)! Jika N berlebar 64-bit, uji pangkat dua `(N &gt; 0) &amp;&amp; ((N &amp; (N - 1)) == 0)` murni Θ(1). Latihan: Lacak langkah demi langkah `n &amp;= (n - 1)` untuk n = 44 (biner 101100) dan hitung jumlah iterasinya.</p>
<h4>Batas Cakupan</h4><p>Tak membahas instruksi perangkat keras khusus seperti CPU `POPCNT` maupun paralelisme bit SWAR tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan model RAM Bab 1.B ke level word dan menyiapkan analisis aritmetika presisi ganda pada Subbab 16.D. Sumber: Warren, Hacker's Delight, Ed. 2 (2012), §5.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan logika O(1) word RAM untuk bilangan ribuan digit (seperti RSA 2048-bit atau `BigInteger`) yang melampaui lebar word w = 64.</p>
</details>
<details>
<summary><h3>D. Operasi Bilangan Besar k-Bit (BigInteger): Penjumlahan Θ(k) dan Perkalian Θ(k²)</h3></summary>
<p><strong>Catatan:</strong> Membongkar asumsi bahwa aritmetika `+` dan `×` selalu O(1) ketika bilangan tumbuh hingga ribuan atau jutaan bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis kompleksitas waktu penjumlahan k-bit Θ(k) dan perkalian klasik k-bit Θ(k²), serta memahami dampaknya pada perhitungan faktorial atau Fibonacci besar.</p>
<h4>Poin bahasan</h4><ul><li>Penjumlahan dua bilangan k-bit (atau d digit): loop tunggal membawa carry ⇒ Θ(k) waktu dan ruang.</li><li>Perkalian sekolah dua bilangan k-bit: k kali pergeseran dan penjumlahan ⇒ Θ(k²).</li><li>Mengapa menghitung F(n) secara iteratif bukan Θ(n) operasi bit, melainkan Θ(n²) karena F(n) memiliki Θ(n) bit!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aritmetika presisi arbitrer (BigInteger) merepresentasikan bilangan N yang melebihi word mesin sebagai larik sepanjang k = Θ(log N) kata/bit, sehingga setiap operasi dasar menskalakan atas k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan jumlah bit maksimum k dari nilai yang diproses pada iterasi ke-i. 2. Penjumlahan ke-i berbiaya Θ(k_i); perkalian ke-i berbiaya Θ(k_i²). 3. Jumlahkan biaya bit di seluruh iterasi (misal ∑_{i=1}^{n} Θ(i) = Θ(n²) untuk Fibonacci iteratif).</p>
<h4>Contoh &amp; latihan</h4><p>Bilangan Fibonacci ke-n bernilai F(n) ≈ φⁿ / √5, sehingga panjang bitnya ialah k_n = log₂ F(n) ≈ 0,694·n bit. Saat menghitung F(100.000) secara iteratif di Python (memakai BigInteger), penjumlahan ke-i memakan Θ(i) operasi bit! Total biaya bit menjadi ∑_{i=1}^{100000} Θ(i) = Θ(n²), bukan Θ(n). Latihan: Hitung kompleksitas waktu dalam satuan operasi bit untuk menghitung n! (faktorial) secara iteratif `res = res * i` dari i = 1 hingga n (ingat panjang bit n! ialah Θ(n log n)).</p>
<h4>Batas Cakupan</h4><p>Tidak menurunkan algoritma perkalian Karatsuba Θ(k^(1,585)) maupun FFT Schönhage-Strassen Θ(k log k log log k) (cakupan Buku 07).</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti peringatan ukuran masukan bit pada Bab 1.C dan menjadi pengingat penting saat menganalisis bilangan raksasa di Python/Java. Sumber: Dasgupta, Papadimitriou, &amp; Vazirani, Algorithms (2008), §1.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §31.1.</p>
<h4>Kesalahan umum</h4><p>Melaporkan algoritma iteratif `F(n)` atau `n!` berjalan dalam waktu Θ(n) tanpa menyatakan bahwa itu hanya berlaku jika F(n) atau n! muat dalam 1 word mesin 64-bit.</p>
</details>
<details>
<summary><h3>E. Kompleksitas Ekspresi Reguler (Regex): NFA Linear vs Backtracking Eksponensial</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan fenomena Catastrophic Backtracking (ReDoS) yang mengubah pencocokan regex dari O(n) pada mesin DFA/NFA menjadi O(2ⁿ) pada mesin backtracking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali pola regex ambigu (seperti `(a+)+b`) yang memicu kompleksitas eksponensial O(2ⁿ) pada mesin regex backtracking (Python/JS/Java) dan cara menghindarinya.</p>
<h4>Poin bahasan</h4><ul><li>Pendekatan mesin Thompson NFA/DFA: menjamin waktu pencocokan O(n·m) (atau O(n) setelah kompilasi DFA).</li><li>Pendekatan backtracking (PCRE, Python `re`, JS): mencoba setiap kombinasi pemecahan kuantifier bersarang saat gagal.</li><li>Pola berbahaya `(a+)+b` terhadap string `'aaaa...ac'`: ada 2^(n-1) cara memecah n huruf `'a'`, menyebabkan waktu O(2ⁿ).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Catastrophic backtracking (Regular Expression Denial of Service / ReDoS) ialah kondisi di mana mesin pencocokan regex berbasis backtracking mengeksplorasi jumlah jalur kegagalan eksponensial akibat kuantifier ambigu yang saling tumpang tindih.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa keberadaan kuantifier bersarang pada kelas karakter tumpang tindih, misal `(x+)+` atau `(a|aa)+`. 2. Pada masukan panjang n karakter `'a'` tanpa akhiran cocok, hitung banyaknya partisi biner n karakter = 2^(n-1) cabang. 3. Ganti dengan pola deterministik tanpa ambiguitas (atau atomic group) agar kembali ke Θ(n).</p>
<h4>Contoh &amp; latihan</h4><p>Menguji pola `^(a+)+$` pada string berisi n = 30 huruf `'a'` diikuti `'!'` (`'a'*30 + '!'`) memaksa mesin backtracking mencoba sekitar 2²⁹ ≈ 536 juta kombinasi pemecahan sebelum menyimpulkan tidak cocok (hang beberapa detik hingga menit), sedangkan dengan pola sederhana `^a+$` mesin langsung gagal dalam 30 langkah (Θ(n)). Latihan: Hitung banyaknya jalur kegagalan pada pola `(a|a?)+b` untuk masukan `'aaa...ac'` sepanjang n huruf `'a'`.</p>
<h4>Batas Cakupan</h4><p>Tak membahas teori konversi Regex → NFA → DFA (dibahas pada Buku 12–16 Teori Komputasi).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dengan contoh nyata bagaimana fitur bahasa tingkat tinggi dapat menyembunyikan kompleksitas eksponensial di produksi. Sumber: Cox, Regular Expression Matching Can Be Simple And Fast (2007, https://swtch.com/~rsc/regexp/regexp1.html); Friedl, Mastering Regular Expressions, Ed. 3 (O'Reilly, 2006), Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua operasi pencocokan regex pada teks berukuran n berjalan dalam waktu linear O(n).</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Optimasi Kode Praktis, Faktor Konstanta, dan Hierarki Memori</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani kesenjangan antara analisis asimtotik teoretis dan kinerja mesin nyata akibat faktor konstanta, hierarki cache CPU, branch prediction, dan I/O disk.</p>
<details>
<summary><h3>A. Kapan Faktor Konstanta Mengalahkan Big-O pada Ukuran Masukan Kecil</h3></summary>
<p><strong>Catatan:</strong> Menganalisis titik impas (crossover point) antara algoritma berkonstanta kecil namun asimtotik tinggi atas algoritma asimtotik rendah berkonstanta besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung titik potong n* antara dua fungsi biaya T₁(n) dan T₂(n) serta merancang algoritma hibrida seperti Timsort/Introsort.</p>
<h4>Poin bahasan</h4><ul><li>Contoh klasik: Insertion Sort (2n²) vs Merge Sort (50n log₂ n) — pada n &lt; 160, Insertion Sort menang!</li><li>Konsep algoritma galaktik (galactic algorithms) yang unggul secara asimtotik namun baru menang pada n &gt; 10¹⁰⁰.</li><li>Strategi hibrida di pustaka standar: beralih ke Insertion Sort saat ukuran sub-larik ≤ 16–32.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik impas (crossover point) n* ialah ukuran masukan terkecil di mana algoritma dengan kelas pertumbuhan asimtotik lebih rendah secara konsisten mengalahkan algoritma berkonstanta lebih kecil bagi semua n &gt; n*.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Modelkan biaya nyata kedua algoritma beserta konstanta dominannya: T₁(n) = c₁·g₁(n) dan T₂(n) = c₂·g₂(n). 2. Selesaikan persamaan T₁(n) = T₂(n) secara numerik atau aljabar untuk memperoleh n*. 3. Terapkan algoritma berkonstanta kecil untuk n ≤ n* dan algoritma asimtotik unggul untuk n &gt; n*.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan Insertion Sort mengeksekusi T₁(n) = 2n² instruksi dan Merge Sort mengeksekusi T₂(n) = 40n log₂ n instruksi. Pada n = 32: T₁(32) = 2.048 sedangkan T₂(32) = 40·32·5 = 6.400 (Insertion Sort 3,1× lebih cepat!). Titik impas terjadi di sekitar n* ≈ 144 (2·144 = 288 dan 40·log₂ 144 ≈ 286,8). Karena itu Timsort (Python/Java) memakai Insertion Sort untuk sub-blok n ≤ 32. Latihan: Tentukan titik impas n* antara algoritma A dengan T_A(n) = 100n·log₂ n dan algoritma B dengan T_B(n) = 0,5n².</p>
<h4>Batas Cakupan</h4><p>Tak membahas algoritma perkalian matriks Coppersmith-Winograd secara rinci.</p>
<h4>Keterkaitan</h4><p>Menghubungkan motivasi empiris Bab 1.E dan perbandingan algoritma Bab 15.B ke rekayasa pustaka standar modern. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §1.2 &amp; §2.3; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.2.</p>
<h4>Kesalahan umum</h4><p>Membuang algoritma O(n²) untuk potongan data berukuran n = 10 elemen di dalam loop dalam dan menggantinya dengan struktur data kompleks ber-overhead besar.</p>
</details>
<details>
<summary><h3>B. Hierarki Memori, Cache Line, dan Lokalitas Spasial/Temporal</h3></summary>
<p><strong>Catatan:</strong> Mengurai alasan dua algoritma dengan jumlah operasi RAM identik Θ(n²) dapat berbeda kecepatan 10–50 kali lipat akibat perbedaan cache miss.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu memprediksi pola akses memori yang meminimalkan cache miss pada penelusuran matriks baris-utama (row-major) vs kolom-utama (column-major).</p>
<h4>Poin bahasan</h4><ul><li>Latensi akses nyata: register/L1 cache (~1 ns), L2 (~4 ns), L3 (~15 ns), RAM utama (~100 ns — 100× lebih lambat!).</li><li>Cache line 64 byte: membaca 1 int32 ikut memuat 15 int32 berikutnya ke cache secara gratis.</li><li>Matriks C/Python (row-major): penelusuran `A[i][j]` berurutan pada `j` memicu n²/16 cache miss vs n² cache miss pada akses kolom-utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lokalitas spasial ialah kecenderungan program mengakses alamat memori yang berdekatan secara fisik dalam waktu dekat; lokalitas temporal ialah kecenderungan mengakses kembali alamat memori yang sama berulang kali.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan ukuran baris cache B (umumnya 64 byte, memuat B/s elemen berukuran s byte). 2. Jika akses berurutan sejalan dengan tata letak memori (stride-1), jumlah cache miss untuk N elemen ialah N / (B/s). 3. Jika akses melompat sejauh stride ≥ B (misal per kolom matriks besar), jumlah cache miss melonjak menjadi N.</p>
<h4>Contoh &amp; latihan</h4><p>Menjumlahkan matriks `int32` berukuran 4.096 × 4.096 (64 MB, melebihi L3 cache): kedua versi loop memiliki kompleksitas RAM identik Θ(n²). Namun penelusuran baris-utama (`for i: for j: sum += M[i][j]`) hanya memicu 4096² / 16 ≈ 1,05 juta cache miss (~12 ms), sedangkan penelusuran kolom-utama (`for j: for i: sum += M[i][j]`) memicu hingga 16,78 juta cache miss (~250 ms — 20× lebih lambat!). Latihan: Jelaskan mengapa perkalian matriks dengan loop berurutan `i-k-j` jauh lebih ramah cache daripada urutan standar `i-j-k`.</p>
<h4>Batas Cakupan</h4><p>Tak membahas perhitungan matematis model cache-oblivious (misal fungsi B-tree eksternal dibahas ringkas di Subbab 17.C).</p>
<h4>Keterkaitan</h4><p>Menjelaskan kesenjangan asumsi akses seragam pada model RAM (Bab 1.B) dan alasan keunggulan Array atas Linked List (Bab 14.A). Sumber: Bryant &amp; O'Hallaron, Computer Systems: A Programmer's Perspective, Ed. 3 (2015), §6.2–§6.5; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.4.</p>
<h4>Kesalahan umum</h4><p>Menganggap dua algoritma berorde Θ(n²) pasti berkecepatan setara tanpa memeriksa pola akses memori berurutan vs acak.</p>
</details>
<details>
<summary><h3>C. Model Memori Eksternal (I/O Complexity) dan Ukuran Blok B</h3></summary>
<p><strong>Catatan:</strong> Mengenalkan analisis biaya perpindahan blok halaman disk I/O untuk data yang melebihi kapasitas RAM utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menghitung kompleksitas I/O dalam satuan blok berukuran B untuk pemindaian sekuensial O(N/B) dan pencarian B-Tree O(log_B N).</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan biaya: akses disk/SSD jauh lebih mahal daripada operasi CPU, sehingga metrik utamanya adalah jumlah transfer blok I/O.</li><li>Pemindaian sekuensial N rekaman: Θ(N/B) I/O; pencarian biner biasa: Θ(log₂ N) I/O vs B-Tree: Θ(log_B N) I/O.</li><li>Mengapa basis data memakai B-Tree (faktor cabang B ≈ 100–1000) ketimbang Binary Search Tree.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model I/O (Aggarwal-Vitter) mengukur kompleksitas dalam jumlah transfer halaman berukuran B elemen antara memori internal berkapasitas M dan penyimpanan eksternal tak terbatas.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah elemen yang muat dalam 1 blok halaman B (misal halaman 4 KB / 32 byte per rekaman = 128 rekaman). 2. Untuk pencarian terindeks, ubah basis logaritma pohon menjadi B: I/O = ⌈log_B N⌉. 3. Untuk pengurutan eksternal, biayanya ialah Θ((N/B) · log_{M/B}(N/B)).</p>
<h4>Contoh &amp; latihan</h4><p>Menyimpan N = 10⁹ rekaman di disk dengan ukuran blok B = 1.000 rekaman per halaman: Binary Search Tree membutuhkan log₂(10⁹) ≈ 30 kali pembacaan disk acak (30 I/O), sedangkan B-Tree berorde 1.000 hanya membutuhkan ⌈log₁₀₀₀(10⁹)⌉ = 3 kali pembacaan disk (10× lebih sedikit I/O). Latihan: Hitung jumlah pembacaan blok I/O pada External Merge Sort untuk N = 10⁸ rekaman jika RAM M = 10⁶ rekaman dan blok B = 1.000 rekaman.</p>
<h4>Batas Cakupan</h4><p>Tak membahas algoritma B+Tree konurensi atau transaksi ACID basis data (cakupan rumpun Basis Data).</p>
<h4>Keterkaitan</h4><p>Memperluas kesadaran hierarki memori dari cache CPU (Subbab 17.B) ke penyimpanan disk dan melengkapi Bab 14.E (BST). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022), §18.1; Aggarwal &amp; Vitter, The Input/Output Complexity of Sorting and Related Problems (Communications of the ACM, 1988, DOI 10.1145/48529.48535).</p>
<h4>Kesalahan umum</h4><p>Menerapkan model RAM O(log₂ N) langsung pada kueri basis data berjuta-juta baris di disk tanpa memfaktorisasi ukuran halaman blok B.</p>
</details>
<details>
<summary><h3>D. Dampak Branch Prediction dan Overhead Alokasi Memori Dinamis</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana cabang bersyarat yang tak terprediksi dan ribuan panggilan `malloc`/`new` di dalam loop dalam memperlambat program secara drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengenali biaya misprediksi cabang (branch misprediction) serta overhead alokasi objek berulang di dalam inner loop.</p>
<h4>Poin bahasan</h4><ul><li>Pipeline CPU modern (14–20 tahap): salah tebak `if` membuang seluruh instruksi ter-pipeline (~15–20 siklus penalti).</li><li>Fenomena klasik StackOverflow: memproses larik terurut dengan `if (A[i] &gt;= 128)` jauh lebih cepat dari larik acak.</li><li>Overhead alokasi heap (`malloc`/`new`/GC): pre-alokasi kapasitas awal (`reserve`/`ArrayList(n)`) menghilangkan realokasi dan tekanan GC.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Branch misprediction penalty ialah hilangnya siklus CPU ketika unit prediktor cabang gagal menebak arah lompatan kondisional `if-else` dan harus mengosongkan pipeline instruksi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur apakah kondisi `if` di dalam loop sangat acak (~50% benar, ~50% salah). 2. Pertimbangkan pendekatan branchless (operasi bitwise atau pengurutan awal bila sesuai) untuk menghilangkan cabang tak terprediksi. 3. Pindahkan alokasi memori sementara (`new Vector`, buffer) ke luar loop dan gunakan ulang (reuse).</p>
<h4>Contoh &amp; latihan</h4><p>Menjumlahkan elemen ≥ 128 pada larik acak berukuran 32.768 elemen dalam loop 100.000 kali: karena data acak memicu ~50% misprediksi cabang, eksekusi memakan ~11 detik. Jika larik diurutkan lebih dulu (O(n log n) sekali di awal), prediktor cabang menebak 100% akurat di hampir seluruh iterasi sehingga total waktu turun menjadi ~2 detik! Latihan: Tunjukkan cara menulis ulang `if (x &lt; 0) x = -x;` atau akumulasi bersyarat `if (x &gt;= 128) sum += x;` ke bentuk branchless tanpa percabangan.</p>
<h4>Batas Cakupan</h4><p>Tak membahas arsitektur mikro CPU tingkat lanjut (out-of-order execution atau SIMD vectorization) secara mendalam.</p>
<h4>Keterkaitan</h4><p>Melengkapi analisis konstanta Subbab 17.A–17.B dan mendasari teknik membaca profiler pada Subbab 17.E. Sumber: Bryant &amp; O'Hallaron, Computer Systems: A Programmer's Perspective, Ed. 3 (2015), §4.5 &amp; §5.11; Sedgewick &amp; Wayne, Algorithms, Ed. 4 (2011), §1.4.</p>
<h4>Kesalahan umum</h4><p>Melakukan optimasi mikro pada loop luar yang hanya berjalan 10 kali, padahal seluruh alokasi objek dan misprediksi cabang terjadi di loop terdalam.</p>
</details>
<details>
<summary><h3>E. Rekonsiliasi Hasil Profiler dengan Analisis Kompleksitas Asimtotik</h3></summary>
<p><strong>Catatan:</strong> Mengajarkan alur kerja profesional: mengukur bottleneck lewat profiler terlebih dahulu sebelum mengoptimasi, lalu memverifikasi apakah perlambatan berasal dari Big-O atau konstanta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membedakan bottleneck asimtotik (kurva waktu naik non-linear seiring n) dari bottleneck konstanta lewat data profiler dan flame graph.</p>
<h4>Poin bahasan</h4><ul><li>Aturan emas optimasi: ukur (profile) pada skala produksi sebelum menulis ulang kode.</li><li>Membaca dua sinyal profiler: fungsi yang memakan waktu total terbesar (hotspot) vs fungsi yang skalanya memburuk terhadap n.</li><li>Uji dua ukuran n (misal n dan 4n) di profiler untuk membedakan masalah O(n²) dari overhead I/O atau deserialisasi O(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Profiling ialah pengukuran dinamis program selama eksekusi untuk merekam distribusi waktu CPU (inclusive vs self time) serta alokasi memori pada setiap fungsi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Rekam waktu self-time fungsi terpanas pada beban masukan n₁ dan n₂ = 4·n₁. 2. Hitung rasio pertumbuhan waktu fungsi tersebut: jika ~4× berarti O(n) (optimasi konstanta/I/O), jika ~16× berarti O(n²) (wajib ubah algoritma/struktur data). 3. Prioritaskan perbaikan bottleneck asimtotik pada jalur panas (hot path).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah API memproses 1.000 item dalam 200 ms, di mana profiler menunjukkan 150 ms (75%) habis di deserialisasi JSON dan 20 ms (10%) di pencarian duplikat O(n²). Namun saat beban naik 10× menjadi 10.000 item, deserialisasi naik 10× ke 1,5 detik, sedangkan pencarian duplikat melonjak 100× ke 2,0 detik (menjadi bottleneck dominan baru!). Mengganti pencarian ke Hash Set memangkas 2,0 detik menjadi ~2 ms. Latihan: Diberikan laporan profiler untuk n = 10³ (Fungsi X: 10 ms, Fungsi Y: 40 ms) dan n = 10⁴ (Fungsi X: 1.000 ms, Fungsi Y: 400 ms), tentukan fungsi mana yang berkelas kuadratik dan harus diprioritaskan.</p>
<h4>Batas Cakupan</h4><p>Tak membahas penggunaan alat profiler spesifik bahasa tertentu (seperti perf, cProfile, atau pprof) secara teknis.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dengan menyatukan pengukuran empiris (Bab 1.E) dan teori asimtotik (Bab 2–16) sebelum memasuki studi kasus wawancara pada Bab 18. Sumber: Gregg, Systems Performance: Enterprise and the Cloud, Ed. 2 (2020), §2.5; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.1.</p>
<h4>Kesalahan umum</h4><p>Mengoptimasi bagian kode yang hanya menyumbang 2% waktu total hanya karena terlihat tidak elegan, atau hanya memprofile pada n kecil.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Analisis Kompleksitas dalam Wawancara Teknis dan Studi Kasus Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum pola-pola transformasi kompleksitas yang paling sering diuji dalam wawancara rekayasa perangkat lunak serta kerangka komunikasi analisis waktu dan ruang.</p>
<details>
<summary><h3>A. Pola Two Pointers dan Sliding Window: Reduksi O(n²) ke O(n)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa dua loop bersarang `while` pada teknik Two Pointers dan Sliding Window hanya berbiaya total Θ(n) melalui analisis potensi pergeseran pointer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu membuktikan kompleksitas waktu O(n) pada algoritma Two Pointers dan Sliding Window dengan melacak total pergeseran pointer `left` dan `right`.</p>
<h4>Poin bahasan</h4><ul><li>Invarian monotonisitas: pointer `left` dan `right` hanya bergerak maju (tidak pernah mundur).</li><li>Setiap elemen maksimal disentuh 2 kali (1× masuk lewat `right`, 1× keluar lewat `left`) ⇒ total ≤ 2n langkah = Θ(n).</li><li>Contoh klasik: panjang sub-larik terpendek berjumlah ≥ S dan substring terpanjang tanpa karakter berulang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sliding Window ialah teknik menjaga rentang indeks [left..right] yang memenuhi syarat tertentu dengan menggeser `right` untuk memperluas dan `left` untuk menyusutkan jendela secara monoton.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi batas maksimum pergerakan pointer `right` (maks n kali). 2. Identifikasi batas maksimum pergerakan pointer `left` (maks n kali, tak pernah melewati `right` maupun mundur). 3. Jumlahkan total iterasi loop luar + loop dalam ≤ 2n = Θ(n) meski ada `while` di dalam `for`.</p>
<h4>Contoh &amp; latihan</h4><p>Mencari panjang minimal sub-larik positif berjumlah ≥ 7 pada [2, 3, 1, 2, 4, 3]: `right` maju dari 0 ke 5 (6 langkah) dan di dalamnya loop `while (sum &gt;= 7)` memajukan `left` secara total hanya dari 0 ke 5 (5 langkah, memberi panjang minimal 2 pada [4, 3]). Total eksekusi `while` di seluruh program hanyalah 5 kali, bukan 6 × 6 = 36 kali, sehingga kompleksitasnya Θ(n) waktu dan Θ(1) ruang. Latihan: Analisis jumlah langkah tepat loop luar + dalam pada masalah 'Container With Most Water' dengan dua pointer dari ujung kiri dan kanan.</p>
<h4>Batas Cakupan</h4><p>Pola ini mensyaratkan sifat monoton (misal bilangan non-negatif untuk jumlah ≥ S); jika ada bilangan negatif, perlu prefix sum + deque/hash.</p>
<h4>Keterkaitan</h4><p>Menerapkan ide amortisasi (Bab 12) dan penghapusan syarat redundan pada struktur kontrol (Bab 8.E). Sumber: Gayle Laakmann McDowell, Cracking the Coding Interview, Ed. 6 (2015), Bab 6; Halim, Halim, &amp; Effendy, Competitive Programming 4, Book 1 (2020), §2.2.</p>
<h4>Kesalahan umum</h4><p>Melihat adanya `while` di dalam loop `for` pada Sliding Window lalu langsung melaporkan kompleksitasnya O(n²).</p>
</details>
<details>
<summary><h3>B. Reduksi Ruang O(n) Menjadi O(1) dengan Teknik In-Place dan Floyd Cycle</h3></summary>
<p><strong>Catatan:</strong> Memperlihatkan cara memangkas kompleksitas ruang tambahan dari linier menjadi konstan memakai penunjuk lambat-cepat (tortoise-hare) dan penandaan indeks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menganalisis kompleksitas waktu O(n) dan ruang O(1) pada deteksi siklus Floyd serta teknik modifikasi tanda larik in-place.</p>
<h4>Poin bahasan</h4><ul><li>Deteksi siklus pada Linked List: Hash Set memakan O(n) ruang, sedangkan pointer lambat (+1) dan cepat (+2) memakan O(1) ruang.</li><li>Bukti waktu O(n) pada Floyd Cycle: setelah masuk siklus sepanjang L, jarak keduanya berkurang 1 per langkah sehingga bertemu dalam ≤ L langkah.</li><li>Penandaan indeks negatif (`A[abs(x)] *= -1`) untuk mencari elemen hilang/duplikat pada rentang [1..n] dalam O(1) ruang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Tortoise and Hare (Floyd) mendeteksi siklus pada barisan fungsi iteratif memakai dua pointer berkecepatan 1 dan 2 langkah per iterasi dengan memori konstan Θ(1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak awal sebelum masuk siklus (μ langkah). 2. Setelah keduanya berada di dalam siklus sepanjang λ, pointer cepat mengejar pointer lambat tepat 1 langkah per iterasi, sehingga bertemu maksimal dalam λ langkah. 3. Total waktu = Θ(μ + λ) = O(n) dan ruang tambahan Θ(1).</p>
<h4>Contoh &amp; latihan</h4><p>Pada daftar berantai berjumlah 1.000 simpul dengan ekor 200 simpul dan siklus 800 simpul: Hash Set butuh 1.000 entri pointer (~24 KB) agar selesai dalam ≤ 1.000 langkah. Pointer lambat-cepat langsung mendeteksi pertemuan di dalam siklus paling lama setelah 200 + 800 = 1.000 langkah hanya memakai 2 variabel pointer (16 byte, Θ(1) ruang). Latihan: Analisis kompleksitas waktu dan ruang algoritma pencarian angka duplikat tunggal pada larik berisi n+1 angka dari [1..n] memakai teknik Floyd Cycle.</p>
<h4>Batas Cakupan</h4><p>Teknik penandaan negatif mengubah larik masukan; jika masukan bersifat read-only, gunakan metode Floyd atau pengembalian tanda.</p>
<h4>Keterkaitan</h4><p>Menerapkan definisi in-place Bab 7.A dan space-time tradeoff terbalik (Bab 7.D) pada soal wawancara klasik. Sumber: Knuth, The Art of Computer Programming, Vol. 2, Ed. 3 (1997), §3.1 (Latihan 6); Cormen dkk., Intro. Algorithms Ed. 4 (2022), §10.2.</p>
<h4>Kesalahan umum</h4><p>Mengira pointer cepat bisa melompati pointer lambat selamanya di dalam siklus tanpa pernah bertemu.</p>
</details>
<details>
<summary><h3>C. Menghindari Jebakan Kompleksitas Tersembunyi pada Fungsi Pustaka Bawaan</h3></summary>
<p><strong>Catatan:</strong> Mengungkap operasi satu baris di Python, Java, dan C++ yang tampak O(1) tetapi diam-diam berbiaya O(n) atau O(k) saat dipanggil di dalam loop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu mengaudit satu baris kode tingkat tinggi untuk mendeteksi operasi tersembunyi seperti array slicing, copy-by-value, dan pengecekan keanggotaan linear.</p>
<h4>Poin bahasan</h4><ul><li>Pemotongan larik `arr[a:b]` (Python/Go/JS slice): menyalin k = b - a elemen ⇒ O(k), bukan O(1)!</li><li>Operator `x in list` (Python) vs `x in set`: O(n) linear vs O(1) rata-rata.</li><li>Pengiriman vektor/string by-value di C++ (tanpa `&amp;`) ke fungsi rekursif ⇒ menyalin O(n) di tiap panggilan!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jebakan kompleksitas tersembunyi ialah panggilan fungsi standar atau operator bahasa tingkat tinggi yang menulis satu baris ringkas namun mengeksekusi loop berbiaya O(n) atau O(k) di balik layar.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa setiap operator koleksi (`in`, `+`, `slice`, `sort`, `min/max`) di dalam loop atau rekursi. 2. Ganti pemotongan salinan `arr[mid:]` pada rekursi dengan indeks `(low, high)` agar kerja per tingkat turun dari O(n) ke O(1). 3. Gunakan referensi konstan (`const &amp;`) saat mengirim struktur data ke fungsi pembantu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Binary Search rekursif di Python yang ditulis `binary_search(arr[:mid], target)`: setiap pemanggilan menyalin separuh larik, sehingga rekurensinya menjadi T(n) = T(n/2) + n = Θ(n) — menghancurkan keunggulan O(log n) menjadi linear! Dengan menggantinya ke `binary_search(arr, low, high, target)`, rekurensinya kembali ke T(n) = T(n/2) + 1 = Θ(log n). Latihan: Analisis kompleksitas sebenarnya dari kode `for x in arr: if x in arr[i+1:]: return True` dan perbaiki agar menjadi O(n).</p>
<h4>Batas Cakupan</h4><p>Tak membahas slice zero-copy pada Go atau `std::span`/`string_view` C++20 secara spesifik di luar dampaknya pada kompleksitas salinan.</p>
<h4>Keterkaitan</h4><p>Menggabungkan kesadaran model RAM (Bab 1.B), biaya string (Bab 16.A), dan rekurensi (Bab 9.A) dalam audit kode nyata. Sumber: Gayle Laakmann McDowell, Cracking the Coding Interview, Ed. 6 (2015), Bab 6; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.5.</p>
<h4>Kesalahan umum</h4><p>Menulis rekursi pencarian biner atau quicksort dengan memotong sub-larik `arr[left:right]` dan mengira biayanya tetap O(log n) atau O(n log n) tanpa biaya penyalinan.</p>
</details>
<details>
<summary><h3>D. Analisis Algoritma Multi-Tahap dan Gabungan Parameter (N, K, M, L)</h3></summary>
<p><strong>Catatan:</strong> Melatih ketelitian menggabungkan kompleksitas algoritma yang terdiri dari beberapa tahap berurutan dengan banyak parameter masukan berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyederhanakan ekspresi multi-tahap dengan mempertahankan seluruh variabel bebas yang tidak saling mendominasi secara pasti.</p>
<h4>Poin bahasan</h4><ul><li>Studi kasus: mengelompokkan N kata sepanjang rata-rata L karakter ke dalam anagram menggunakan pengurutan per kata.</li><li>Tahap 1: mengurutkan tiap kata O(L log L) × N kata = O(N·L log L); tahap 2: memasukkan ke Hash Map O(N·L).</li><li>Jika N buah kata juga diurutkan antar-kata (O(N log N) perbandingan × O(L) panjang kata): total O(N·L·(log L + log N)).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas multi-parameter menjaga simbol setiap dimensi masukan yang independen (seperti jumlah item N, panjang item L, jumlah kueri Q, ukuran alfabet Σ) tanpa menyatukannya menjadi satu huruf n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pecah solusi menjadi Tahap 1, Tahap 2, ..., Tahap k. 2. Nyatakan biaya waktu dan ruang tiap tahap dalam parameter lokalnya masing-masing. 3. Jumlahkan seluruh tahap dan hilangkan hanya suku yang pasti didominasi oleh suku lain (misal N·L didominasi oleh N·L log L).</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan N = 10.000 string dengan panjang masing-masing L = 200 karakter, lalu kita mencari Top-K string paling sering muncul (K = 10): memasukkan N string ke Hash Map memakan Θ(N·L) (~2 × 10⁶ operasi); menyaring Top-K dengan Min-Heap berukuran K memakan Θ(N log K) perbandingan string × O(L) atau pointer O(1) ≈ Θ(N log K). Total waktu = Θ(N·L + N log K) dan ruang tambahan = Θ(N·L + K). Latihan: Analisis kompleksitas waktu dan ruang dalam N, M, dan L untuk mencari irisan dua daftar string berukuran N dan M dengan panjang kata rata-rata L.</p>
<h4>Batas Cakupan</h4><p>Tak membahas kompleksitas graf berparameter (V, E) (cakupan penuh ada pada Buku 11).</p>
<h4>Keterkaitan</h4><p>Menyintesis aturan penjumlahan (Bab 2.E) dan analisis multi-variabel (Bab 8.E) pada soal desain sistem wawancara. Sumber: Gayle Laakmann McDowell, Cracking the Coding Interview, Ed. 6 (2015), Bab 6; Cormen dkk., Intro. Algorithms Ed. 4 (2022), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menulis kompleksitas pengurutan N buah string sepanjang L sebagai O(N log N), melupakan faktor pengali L pada setiap pembandingan dua string.</p>
</details>
<details>
<summary><h3>E. Kerangka Komunikasi Sistematis Analisis Kompleksitas di Wawancara Teknis</h3></summary>
<p><strong>Catatan:</strong> Menyajikan protokol terstruktur 4 langkah untuk menjelaskan kompleksitas waktu dan ruang secara meyakinkan, jujur, dan akurat di hadapan pewawancara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mampu menyampaikan analisis Big-O waktu dan ruang secara terstruktur: definisi variabel, turunan per tahap, penyederhanaan, dan justifikasi trade-off.</p>
<h4>Poin bahasan</h4><ul><li>Langkah 1: Definisikan variabel secara eksplisit (misal 'n adalah panjang larik, m adalah panjang pola').</li><li>Langkah 2: Jelaskan biaya tiap komponen/loop/rekursi dan bedakan waktu vs auxiliary space (termasuk call stack).</li><li>Langkah 3: Nyatakan batas ketat (O/Θ) untuk worst-case, dan sebutkan jika ada asumsi rata-rata atau teramortisasi.</li><li>Langkah 4: Kaitkan dengan batasan soal (misal n ≤ 10⁵ butuh ≤ O(n log n)) dan tawarkan alternatif trade-off ruang-waktu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Protokol pelaporan kompleksitas ialah penyampaian analitis terstruktur yang mengaitkan setiap suku dalam ekspresi Big-O dengan bagian kode spesifik serta batasan ukuran masukan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sebutkan arti setiap huruf parameter sebelum menyebut angka Big-O. 2. Turunkan waktu dari dalam ke luar (atau dari pohon rekursi: jumlah simpul × biaya per simpul). 3. Selalu laporkan auxiliary space termasuk ruang tumpukan rekursi dan ruang penyimpan hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh jawaban wawancara ideal untuk masalah 'Merge K Sorted Lists' (total N simpul dari K daftar): 'Misalkan K ialah jumlah daftar dan N ialah total seluruh simpul. Menggunakan Min-Heap berukuran maksimal K, setiap operasi push/pop heap memakan O(log K). Karena seluruh N simpul masuk dan keluar heap tepat satu kali, kompleksitas waktunya ialah Θ(N log K). Untuk ruang tambahan, heap hanya menampung maksimal 1 simpul dari tiap daftar sehingga auxiliary space-nya ialah Θ(K) di luar daftar keluaran.' Latihan: Susun skrip penjelasan 4 langkah untuk menjelaskan kompleksitas waktu dan ruang solusi berbasis Hash Map vs Sorting pada masalah pencocokan anagram.</p>
<h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Buku 06; pembaca yang siap memperdalam teknik desain algoritma tingkat lanjut diarahkan ke Buku 07–11.</p>
<h4>Keterkaitan</h4><p>Menyintesis seluruh 17 bab sebelumnya — dari RAM model hingga cache, amortisasi, dan pola wawancara — menjadi keterampilan komunikasi siap pakai. Sumber: Gayle Laakmann McDowell, Cracking the Coding Interview, Ed. 6 (2015), Bab 6; Skiena, Algorithm Design Manual Ed. 3 (2020), §2.1–§2.4.</p>
<h4>Kesalahan umum</h4><p>Langsung melontarkan 'O(n log n) waktu dan O(1) ruang' di akhir wawancara tanpa mendefinisikan apa itu n atau melupakan ruang tumpukan rekursi O(log n).</p>
</details>
</details>
